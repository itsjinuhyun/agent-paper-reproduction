# Agent Paper Reproduction

**Question:** can an AI coding agent reproduce a published NLP result on its own, and when it fails, why?

Each paper comes with its public code and one reported target number. An agent gets the code and
the paper's text in a fresh Docker container and tries to produce that number. It counts as reproduced if it lands
within 1% of the target.

**Phases**
1. **Baseline:** the agent tries with no hints.
2. **Repair:** only for failed papers. Same prompt, plus a required diagnosis before each fix (in the 15-paper
   cohort, also a one-line note on how round 1 failed). Each failed paper also gets a second plain baseline run
   (the control), to tell a real improvement from luck.
3. **Tip:** only for papers still failing after Phase 2. A hand-written `## Previous attempt` block (what the last
   attempt did, the likely cause, a next step), passed with `--tip <file>`.

A paper leaves once it is reproduced.

Every failure is labeled by hand: **agent** (it made a mistake), **paper** (missing or wrong information), or
**setup** (dead links, broken dependencies). Labels are in `runs/labels.csv`. If any run reproduced the paper, its failures are labelled agent.

## Results (Claude Haiku 5.5, 40 papers in three cohorts: 14, 15 and 11)
| Round | Runs | Papers reproduced |
|---|---|---|
| 1. Baseline | 40 | 19 |
| 2. Repair | 21 | 7 (cumulative 26) |
| 2. Control (plain rerun) | 21 | 2 |
| 3. Tip | 14 | 3 counted (cumulative 29) |

29 of 40 papers were reproduced at least once, for $0.98 in total over 96 runs. Repair passed 5 papers that the
plain control did not. EASSE's tip run matched the number but is not counted, because the agent picked the scoring
variant that matched. Round-1 failure labels: 10 agent, 10 paper, 1 setup; all failure labels are in
`runs/labels.csv`. Per-paper values are in `runs/results.csv` and the paper (Table 2).

`runs/` holds only the runs the paper uses: 31 for the 14-paper cohort, 37 for the 15-paper cohort, and 28 for the
11-paper cohort (96 in all). Runs that the provider blocked or that crashed on an API error were rerun once and
their folders removed, as were the Sonnet 5.5 pilot runs and the 11-paper cohort's runs with an older prompt; all of
these are in git history. The 15-paper cohort's run ids per round are listed in `PAPERS.md`.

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
.venv/bin/python run.py papers/<paper_id> --condition baseline --tip tips/<paper_id>.md
```
Each run takes 1 to 10 minutes and costs about $0.01. Pull before running and push your `runs/` afterwards, so nobody
repeats a run.

**Blocked runs:** Anthropic's safety filter sometimes refuses by mistake (the run ends with `RepeatedFormatError`
and `refusal` in its log). Rerun it once with the same prompt, and leave the blocked run out of all counts, costs and
tables.

**Limits per run:** 50 steps, $1, 1 hour, and 15 minutes per command (the command is stopped and the agent goes on).
A run that hits a limit without a result counts as a failure.

## Layout
| Path | What |
|---|---|
| `papers/<id>/task.yaml` | Repo, commit, Docker image, target number and tolerance |
| `papers/<id>/paper.md` | The paper's full text, which the agent can read |
| `configs/baseline.yaml`, `configs/repair.yaml` | Instructions for the agent; identical except the diagnosis part |
| `runs/<model>/<run_id>/` | One folder per run, grouped by model (e.g. `runs/claude-haiku-5.5/`): full agent log, result, score, the agent's code changes |
| `runs/results.csv` | One row per run, all models (see the `model` column) |
| `runs/labels.csv` | Hand label (agent / paper / setup), subtype and evidence for each failed run; joins on `run_id`. Subtypes include agent `gave_up`, `one_reading`, `wrong_choice`, `fabricated`, `wrong_unit`; paper `missing_data`, `underspecified`, `code_differs`, `code_changed`, `code_missing`; setup `dead_link`. A contributing cause goes in the evidence |
| `tips/<id>.md` | Phase 3 tips for the 14- and 11-paper cohorts (the 15-paper cohort's are in each run's `tip.md` or `previous_failure.txt`) |
| `sources/` | Original PDFs (not shown to the agent) |

## Rules for adding a paper
- **Include only if:** the number comes from Python code; it runs on a laptop CPU (downloads < ~5 GB); no outside
  service is needed; code and data were public without sign-up.
- **Target:** one reported number the released code should produce, usually from a main results table. Tolerance = 1% of it.
- **Commit:** the last commit on or before the publication date (or the first commit with code, if uploaded later).
- **Image:** `python:2.7` for Python 2 code, otherwise the newest Python 3 at the commit date.
- **paper.md:** the full text from `pdftotext`, nothing removed.
