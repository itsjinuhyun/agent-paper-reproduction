# Agent reproduction harness

Runs mini-swe-agent (v2.4.6) on one paper's repo inside a fresh Docker container, then scores the result.

## Setup (once)
1. Start Docker Desktop.
2. `uv venv --python 3.11 .venv && uv pip install --python .venv/bin/python mini-swe-agent==2.4.6`
3. Store your OpenRouter key (it prompts for it; never commit it): `.venv/bin/mini-extra config set OPENROUTER_API_KEY`

## Check the plumbing (no API key needed)
```
.venv/bin/python run.py papers/_smoke --condition baseline --smoke
```

## Real run
```
.venv/bin/python run.py papers/<paper_id> --condition baseline
.venv/bin/python run.py papers/<paper_id> --condition repair
.venv/bin/python run.py papers/<paper_id> --condition repair --fault faults/<fault>.sh
```
Model: Claude Haiku 5.5 via OpenRouter (`openrouter/anthropic/claude-haiku-5.5`) is the default. Use it for every run;
don't pass `--model`. Fixed in `run.py`: served by Anthropic only (no fallback host), prompt caching on (lowers cost
only), sampling and effort at the model's defaults. Cost per call comes from OpenRouter's bill. Earlier baselines on
Claude Sonnet 5.5 are kept in `runs/results.csv` as a second-model comparison. gpt-oss-120b was tried and dropped
(rushed at medium effort, over 10 min per run at high effort).

## Adding a paper
Make `papers/<paper_id>/` with two files:

- `task.yaml`: `id`, `repo_url`, `commit` (pin it), `image` (e.g. `python:3.7`), `target` (sentence shown to the agent,
  e.g. "Table 2 reports 87.3 macro-F1 on SST-2 test"), `target_value` (87.3), `tolerance` (e.g. 1.0)
- `paper.md`: the paper's full text (see rules below)

## Layout
| Path | What |
|---|---|
| `configs/baseline.yaml` | Prompt for the baseline condition |
| `configs/repair.yaml` | Same prompt + required DIAGNOSIS block. Keep the rest identical to baseline |
| `faults/*.sh` | Injected faults; run inside `/work/repo` after cloning, then hidden from git |
| `runs/<run_id>/` | `trajectory.json` (full agent log), `result.json`, `summary.json`, `agent_diff.patch`, `setup_log.json` |
| `runs/results.csv` | One row per run, for analysis |
| `papers/_dropped/` | Papers removed from the set (reasons in the tracker's exclusion log) |
| `sources/` | Original PDFs of the papers |

Limits: $20 total across all runs (`--budget`); per run 50 steps, $1.00, 1 hour; 15 min per command (the command is
killed at the limit and the agent continues). These are safety nets sized well above observed runs (5–29 steps),
so a run that hits one is labeled "hit limit" and checked by hand, not counted as a failure to reproduce (change with
`--step-limit`, `--cost-limit`, or `command_timeout` in task.yaml). The $20 check only counts runs logged on your own
machine, so agree on a per-person limit.

## Project rules for adding papers
- **Inclusion (all must hold):** (1) the target number is produced by Python code; (2) runs on a CPU laptop: no GPU,
  neural models only if saved outputs ship or a base-size model runs on a small test set, downloads < ~5 GB;
  (3) no separate server or outside service; (4) code and data were publicly linked without sign-up (dead links stay in);
  (5) one target per paper: main results table, the paper's own method, first column. Excluded papers and reasons are
  logged in the tracker.
- **Commit:** the last commit on or before the paper's publication date; if the code was uploaded later, the first
  commit that contains the code.
- **Image:** `python:2.7` if the code at that commit is Python 2 only; otherwise the newest Python 3 release out at the
  commit date.
- **Target / tolerance:** the tracker's target; tolerance = 1% of the target value (e.g. 97.92 → ±0.9792).
- **paper.md:** the full paper text, references and appendices included, extracted automatically with `pdftotext`.
  No hand-picking of sections. The source PDFs are in `sources/` (not shown to the agent).
