"""Run one reproduction attempt: one paper x one condition (baseline | repair).

Each run:
  1. starts a fresh Docker container (the paper's folder is mounted read-only at /paper)
  2. clones the repo to /work/repo (optionally at a fixed commit)
  3. optionally applies an injected fault (a shell script run inside /work/repo)
  4. runs mini-swe-agent with the condition's prompt
  5. reads /work/result.json, scores it against the target, and logs everything under runs/

Examples:
  python run.py papers/<paper_id> --condition baseline
  python run.py papers/<paper_id> --condition repair --fault faults/<fault>.sh
  python run.py papers/<paper_id> --condition baseline --supplied   # also mount supplied/<paper_id> at /supplied
  python run.py papers/<paper_id> --condition baseline --tip tips/<paper_id>.md   # Phase 3: add a 'Previous attempt' block
"""

import argparse
import csv
import json
import os
import re
import shlex
import time
from datetime import datetime
from pathlib import Path

os.environ.setdefault("MSWEA_SILENT_STARTUP", "1")

import yaml  # noqa: E402
from minisweagent import package_dir  # noqa: E402
from minisweagent.agents.default import DefaultAgent  # noqa: E402
from minisweagent.environments.docker import DockerEnvironment  # noqa: E402

ROOT = Path(__file__).parent
LOCAL_PROVIDERS = {"ollama", "ollama_chat", "hosted_vllm", "lm_studio"}
DEFAULT_MODEL = "anthropic/claude-haiku-5-5"  # project model: same for every run (direct Anthropic API since Dec 7; OpenRouter before)
CONTAINER_ENV = {"PAGER": "cat", "MANPAGER": "cat", "LESS": "-R", "PIP_PROGRESS_BAR": "off", "TQDM_DISABLE": "1"}


class KillOnTimeoutDockerEnvironment(DockerEnvironment):
    """DockerEnvironment whose command timeout actually stops the command.

    The stock class only stops *waiting* (it kills `docker exec` on the host), so the command keeps
    running inside the container. Here each command runs under coreutils `timeout` inside the
    container, which kills the command's whole process group when the limit is reached.
    """

    def execute(self, action: dict, cwd: str = "", *, timeout: int | None = None) -> dict:
        limit = timeout or self.config.timeout
        wrapped = f"timeout -k 10 {limit} bash -lc {shlex.quote(action.get('command', ''))}"
        # host-side wait is a bit longer, so the in-container kill fires first
        output = super().execute({**action, "command": wrapped}, cwd, timeout=limit + 30)
        if output["returncode"] in (124, 137):
            output["output"] += f"\n[command killed: exceeded the {limit} s timeout]"
        return output


def load_task(paper_dir: Path) -> dict:
    task = yaml.safe_load((paper_dir / "task.yaml").read_text())
    for key in ("id", "repo_url", "target", "target_value", "tolerance"):
        if key not in task:
            raise SystemExit(f"{paper_dir}/task.yaml is missing '{key}'")
    if not (paper_dir / "paper.md").exists():
        raise SystemExit(f"{paper_dir}/paper.md is missing")
    return task


def make_model(args, task):
    model_cfg = yaml.safe_load((package_dir / "config" / "default.yaml").read_text())["model"]
    provider = args.model.split("/")[0]
    # Paid APIs: fail loudly if cost can't be computed, so the $ budget check never sees a silent $0.
    # Local models have no price table, so ignore cost errors there.
    model_cfg["cost_tracking"] = "ignore_errors" if provider in LOCAL_PROVIDERS else "default"
    model_cfg["model_kwargs"]["max_tokens"] = 16000  # room for thinking + reply; avoids cut-off replies
    # Sampling (temperature etc.) is left at each model's default.

    if provider == "openrouter":
        # OpenRouter's own API: it returns the billed cost of each call, so no local price table is needed.
        from minisweagent.models.openrouter_textbased_model import OpenRouterTextbasedModel

        model_cfg["model_kwargs"].pop("drop_params", None)  # litellm-only option
        model_name = args.model.removeprefix("openrouter/")
        if model_name.startswith("anthropic/"):
            # Served by Anthropic itself, never a fallback host, so every run hits the same server.
            model_cfg["model_kwargs"]["provider"] = {"only": ["anthropic"], "allow_fallbacks": False}
            # Prompt caching: the agent resends its whole history each step; caching only lowers the price.
            model_cfg["set_cache_control"] = "default_end"
        return OpenRouterTextbasedModel(model_name=model_name, **model_cfg)

    from minisweagent.models.litellm_textbased_model import LitellmTextbasedModel

    if provider == "anthropic":
        model_cfg["set_cache_control"] = "default_end"  # same prompt caching as the OpenRouter path

    return LitellmTextbasedModel(model_name=args.model, **model_cfg)


def setup_container(env: DockerEnvironment, task: dict, fault: Path | None) -> list[dict]:
    """Clone the repo (and inject a fault). Returns the setup log. Not shown to the agent."""
    log = []
    clone = (
        "(command -v git >/dev/null || (apt-get update -qq && apt-get install -y -qq git >/dev/null)) && "
        f"git clone --quiet {task['repo_url']} /work/repo"
    )
    if task.get("commit"):
        clone += f" && cd /work/repo && git checkout --quiet {task['commit']}"
    steps = [("clone", clone)]
    if fault:
        steps.append(("fault", f"cd /work/repo && bash -s <<'FAULT_EOF'\n{fault.read_text()}\nFAULT_EOF"))
    # Same for every run, fault or not: fold the working tree into HEAD and drop the remote and reflog,
    # so an injected fault can't be read off `git diff`, `git log` or `git diff origin/...`.
    # Afterwards `git diff` shows only the agent's own changes.
    steps.append((
        "snapshot",
        "cd /work/repo && git add -A && "
        "git -c user.email=x -c user.name=x commit -q --amend --no-edit --allow-empty && "
        "git remote remove origin && git reflog expire --expire=now --all && git gc -q --prune=now",
    ))
    for name, cmd in steps:
        out = env.execute({"command": cmd}, timeout=900)
        log.append({"step": name, "returncode": out["returncode"], "output": out["output"][-2000:]})
        if out["returncode"] != 0:
            raise RuntimeError(f"setup step '{name}' failed:\n{out['output'][-2000:]}")
    return log


def score(result: dict | None, task: dict) -> dict:
    value = (result or {}).get("value")
    if not isinstance(value, (int, float)):
        return {"reproduced": False, "abs_diff": None}
    diff = abs(value - task["target_value"])
    return {"reproduced": diff <= task["tolerance"], "abs_diff": round(diff, 4)}


def spent_so_far() -> float:
    """Total API cost of all logged runs (runs/results.csv)."""
    path = ROOT / "runs" / "results.csv"
    if not path.exists():
        return 0.0
    with path.open() as f:
        return sum(float(row["cost_usd"] or 0) for row in csv.DictReader(f))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("paper_dir", type=Path)
    ap.add_argument("--condition", choices=["baseline", "repair"], required=True)
    ap.add_argument("--model", default=os.getenv("MSWEA_MODEL_NAME", DEFAULT_MODEL))
    ap.add_argument("--fault", type=Path, help="shell script run inside /work/repo after cloning")
    ap.add_argument("--supplied", action="store_true",
                    help="mount supplied/<paper_id> (materials missing from the release) read-only at /supplied")
    ap.add_argument("--tip", type=Path,
                    help="Phase 3: text file whose contents go in a '## Previous attempt' block before '## What to do'")
    ap.add_argument("--step-limit", type=int)
    ap.add_argument("--cost-limit", type=float)
    ap.add_argument("--budget", type=float, default=float(os.getenv("PROJECT_BUDGET_USD", "20")),
                    help="total USD across all runs in runs/results.csv; refuse to start once reached")
    args = ap.parse_args()
    if not args.model:
        raise SystemExit("pass --model (a litellm model name) or set MSWEA_MODEL_NAME")

    spent = spent_so_far()
    print(f"[budget] spent ${spent:.2f} of ${args.budget:.2f}")

    paper_dir = args.paper_dir.resolve()
    task = load_task(paper_dir)
    agent_cfg = yaml.safe_load((ROOT / "configs" / f"{args.condition}.yaml").read_text())["agent"]
    tip = args.tip.read_text().strip() if args.tip else ""
    if tip:
        # Same block as configs/round3.yaml on Jarad's branch; the tip is passed as a template variable
        anchor = "## What to do"
        if agent_cfg["instance_template"].count(anchor) != 1:
            raise SystemExit(f"--tip: expected one '{anchor}' in configs/{args.condition}.yaml")
        agent_cfg["instance_template"] = agent_cfg["instance_template"].replace(
            anchor, "## Previous attempt\n{{tip}}\n\nUse this information to guide your attempt to compute the target metric.\n\n" + anchor)
    if args.step_limit is not None:
        agent_cfg["step_limit"] = args.step_limit
    if args.cost_limit is not None:
        agent_cfg["cost_limit"] = args.cost_limit
    remaining = args.budget - spent
    if remaining < 0.05:
        raise SystemExit(f"[budget] stopped: ${spent:.2f} already spent of ${args.budget:.2f}")
    # never let one run overshoot the total budget
    agent_cfg["cost_limit"] = min(agent_cfg["cost_limit"], remaining)

    fault_name = args.fault.stem if args.fault else "none"
    materials = "supplied" if args.supplied else "original"
    supplied_dir = ROOT / "supplied" / task["id"]
    if args.supplied and not supplied_dir.is_dir():
        raise SystemExit(f"--supplied: no folder {supplied_dir}")
    condition_label = args.condition + ("-supplied" if args.supplied else "") + ("-tip" if tip else "")
    run_id = f"{task['id']}__{condition_label}__{fault_name}__{datetime.now():%Y%m%d-%H%M%S}"
    # one folder per model, e.g. runs/claude-haiku-5.5/<run_id>; Anthropic's id "claude-haiku-5-5"
    # and OpenRouter's "claude-haiku-5.5" are the same model, so both go in the same folder
    model_dir = re.sub(r"-(\d+)-(\d+)$", r"-\1.\2", args.model.split("/")[-1])
    out_dir = ROOT / "runs" / model_dir / run_id
    out_dir.mkdir(parents=True)
    print(f"[run] {run_id}")

    env = KillOnTimeoutDockerEnvironment(
        image=task.get("image", "python:3.9"),
        cwd="/work",
        env=CONTAINER_ENV,
        timeout=task.get("command_timeout", 900),
        pull_timeout=900,
        run_args=["--rm", "-v", f"{paper_dir}:/paper:ro"]
        + (["-v", f"{supplied_dir}:/supplied:ro"] if args.supplied else []),
    )
    started = time.time()
    try:
        setup_log = setup_container(env, task, args.fault)
        agent = DefaultAgent(make_model(args, task), env, output_path=out_dir / "trajectory.json", **agent_cfg)
        target = task["target"]
        if args.supplied:
            target += (" Materials missing from the original release are provided read-only at /supplied;"
                       " /supplied/SOURCE.md says what they are.")
        exit_info = agent.run(task=target, target=target, tolerance=task["tolerance"], tip=tip)

        raw = env.execute({"command": "cat /work/result.json"})["output"]
        try:
            result = json.loads(raw)
        except json.JSONDecodeError:
            result = None
        diff = env.execute({"command": "cd /work/repo && git status --short && git diff | head -c 20000"})["output"]
    finally:
        env.cleanup()

    summary = {
        "run_id": run_id,
        "paper": task["id"],
        "condition": args.condition,
        "fault": fault_name,
        "materials": materials,
        "model": args.model,
        "exit_status": exit_info.get("exit_status"),
        "steps": agent.n_calls,
        "cost_usd": round(agent.cost, 4),
        "minutes": round((time.time() - started) / 60, 1),
        "target_value": task["target_value"],
        "reported_value": (result or {}).get("value"),
        **score(result, task),
        "n_diagnoses": len((result or {}).get("diagnoses", [])),
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2))
    (out_dir / "result.json").write_text(json.dumps(result, indent=2) if result else raw)
    (out_dir / "setup_log.json").write_text(json.dumps(setup_log, indent=2))
    if tip:
        (out_dir / "tip.md").write_text(tip + "\n")
    (out_dir / "agent_diff.patch").write_text(diff)

    results_csv = ROOT / "runs" / "results.csv"
    new_file = not results_csv.exists()
    if not new_file:
        with results_csv.open() as f:
            header = next(csv.reader(f))
        if header != list(summary):
            raise SystemExit(f"results.csv columns {header} do not match {list(summary)}; summary.json was saved")
    with results_csv.open("a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(summary))
        if new_file:
            w.writeheader()
        w.writerow(summary)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
