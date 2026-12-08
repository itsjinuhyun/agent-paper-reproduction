# Agent Paper Reproduction

**Question:** can an AI coding agent reproduce a published NLP result on its own, and when it fails, why?

Each paper comes with its public code and one target number from its main results table. An agent gets the code and
the paper's text in a fresh Docker container and tries to produce that number. It counts as reproduced if it lands
within 1% of the target.

**Phases**
1. **Baseline:** the agent tries with no hints.
2. **Repair:** only for failed papers. Same prompt, plus a required diagnosis before each fix. Each failed paper also
   gets a second plain baseline run, to tell a real improvement from luck.
3. **Tip:** only for papers still failing after Phase 2. Baseline prompt plus a hand-written `## Previous attempt`
   block (what the last attempt did, the likely cause, a next step), passed with `--tip tips/<paper_id>.md`.

Every failure is labeled by hand: **agent** (it made a mistake), **paper** (missing or wrong information), or
**setup** (dead links, broken dependencies, provider blocks). Labels go in `runs/labels.csv`. Before calling a failure setup or paper, check whether another
model reproduced the same paper: if any run did, the cause was the agent.

## How it works
- **Agent:** [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) v2.4.6, unmodified. It only has a terminal:
  each step, the model writes one shell command, sees the output, and decides the next one.
- **Model:** Claude Haiku 5.5, the same for every run. Don't pass `--model`. Runs before Dec 7 went through OpenRouter (`openrouter/anthropic/claude-haiku-5.5`); OpenRouter then restricted the account, so later runs use the Anthropic API directly (`anthropic/claude-haiku-5-5`). Same model, same folder.
- **`run.py`:** starts the container, clones the paper's code at a fixed commit, runs the agent, scores the number
  it reports, and logs everything to `runs/`.

## Setup (once)
1. Install and start [Docker Desktop](https://www.docker.com/products/docker-desktop/).
2. Install [uv](https://docs.astral.sh/uv/), then:
   ```
   uv venv --python 3.11 .venv && uv pip install --python .venv/bin/python mini-swe-agent==2.4.6
   ```
3. Store the Anthropic key (it prompts for it; never commit it):
   ```
   .venv/bin/mini-extra config set ANTHROPIC_API_KEY
   ```

## Running
```
.venv/bin/python run.py papers/<paper_id> --condition baseline
.venv/bin/python run.py papers/<paper_id> --condition repair
```
Add `--supplied` to also mount `supplied/<paper_id>/` read-only at `/supplied` and tell the agent about it. Use it
only for papers whose materials are missing from the release (see `supplied/README.md`). These runs are logged with
`materials` = `supplied` in `results.csv` and `-supplied` in the run id; all other runs are `original`.
Each run takes 1 to 10 minutes and costs about $0.01. Pull before running and push your `runs/` afterwards, so nobody
repeats a run.

**Blocked runs:** Anthropic's safety filter sometimes refuses by mistake (the run ends with `RepeatedFormatError`
and `refusal` in its log). Rerun it once. If it is blocked again, label it a setup failure.

**Limits per run:** 50 steps, $1, 1 hour, and 15 minutes per command (the command is stopped and the agent goes on).
A run that hits a limit is checked by hand, not counted as a failure.

## Layout
| Path | What |
|---|---|
| `papers/<id>/task.yaml` | Repo, commit, Docker image, target number and tolerance |
| `papers/<id>/paper.md` | The paper's full text, which the agent can read |
| `configs/baseline.yaml`, `configs/repair.yaml` | Instructions for the agent; identical except the diagnosis part |
| `faults/` | Unused: fault injection was dropped (`run.py --fault` still works) |
| `runs/<model>/<run_id>/` | One folder per run, grouped by model (e.g. `runs/claude-haiku-5.5/`): full agent log, result, score, the agent's code changes |
| `runs/results.csv` | One row per run, all models (see the `model` column) |
| `runs/labels.csv` | Hand label (agent / paper / setup), subtype and evidence for each failed run; joins on `run_id`. Subtypes: agent `gave_up`, `one_reading`, `wrong_choice`, `wrong_method`, `fabricated`; paper `missing_data`, `underspecified`; setup `dead_link`, `broken_dependency`, `api_block`. A contributing cause goes in the evidence |
| `supplied/<id>/` | Materials missing from a paper's release, found by us (kept out of `/paper` on purpose) |
| `sources/` | Original PDFs (not shown to the agent) |

## Rules for adding a paper
- **Include only if:** the number comes from Python code; it runs on a laptop CPU (downloads < ~5 GB); no outside
  service is needed; code and data were public without sign-up.
- **Target:** one number from the main results table, the paper's own method, first column. Tolerance = 1% of it.
- **Commit:** the last commit on or before the publication date (or the first commit with code, if uploaded later).
- **Image:** `python:2.7` for Python 2 code, otherwise the newest Python 3 at the commit date.
- **paper.md:** the full text from `pdftotext`, nothing removed.
