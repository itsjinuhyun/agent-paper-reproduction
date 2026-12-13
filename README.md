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
**setup** (dead links, broken dependencies). Labels go in `runs/labels.csv`. Before calling a failure setup or paper, check whether another
model reproduced the same paper: if any run did, the cause was the agent.

## Results (Claude Haiku 5.5, Dec 6-7)
| Phase | Papers | Reproduced |
|---|---|---|
| 1. Baseline | all 14 | 7 (pysbd, xu-sari, carb, esc, chrf, errant, bm25s) |
| 2. Repair | 7 failed | 4 (checklist, vader, summeval, cleme) |
| 2. Plain rerun (control) | 7 failed | 1 (summeval) |
| 3. Tip | 3 still failing | 1 (langid) |

12 of 14 papers were reproduced at least once. Never reproduced: multipartite (best 25.62 vs 25.9, tolerance 0.259)
and neuspell-sclstm (81.92 or 83.00 vs 81.1, depending on which of the repo's scoring paths is used).
Phase 1 failure labels: 5 agent, 2 paper. All 18 labels are in `runs/labels.csv`.

`runs/` holds only the runs the paper uses: 31 for the 14-paper cohort, 38 for the 15-paper cohort, and 28 for the
11-paper cohort (97 in all). Runs that the provider blocked or that crashed on an API error were rerun once and
their folders removed, as were the Sonnet 5.5 pilot runs and runs with an older prompt (no tolerance line); all of
these are in git history. One blocked run could not be rerun: WMT24++'s round 1, which needed WMT evaluation data
that is no longer downloadable. The 15-paper cohort's run ids per round are listed in `PAPERS.md`.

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
A run that hits a limit is checked by hand, not counted as a failure.

## Layout
| Path | What |
|---|---|
| `papers/<id>/task.yaml` | Repo, commit, Docker image, target number and tolerance |
| `papers/<id>/paper.md` | The paper's full text, which the agent can read |
| `configs/baseline.yaml`, `configs/repair.yaml` | Instructions for the agent; identical except the diagnosis part |
| `runs/<model>/<run_id>/` | One folder per run, grouped by model (e.g. `runs/claude-haiku-5.5/`): full agent log, result, score, the agent's code changes |
| `runs/results.csv` | One row per run, all models (see the `model` column) |
| `runs/labels.csv` | Hand label (agent / paper / setup), subtype and evidence for each failed run; joins on `run_id`. Subtypes: agent `gave_up`, `one_reading`, `wrong_choice`, `wrong_method`, `fabricated`; paper `missing_data`, `underspecified`; setup `dead_link`, `broken_dependency`, `api_block`. A contributing cause goes in the evidence |
| `tips/<id>.md` | Phase 3 tips, one per paper still failing after Phase 2 |
| `sources/` | Original PDFs (not shown to the agent) |

## Rules for adding a paper
- **Include only if:** the number comes from Python code; it runs on a laptop CPU (downloads < ~5 GB); no outside
  service is needed; code and data were public without sign-up.
- **Target:** one reported number the released code should produce, usually from a main results table. Tolerance = 1% of it.
- **Commit:** the last commit on or before the publication date (or the first commit with code, if uploaded later).
- **Image:** `python:2.7` for Python 2 code, otherwise the newest Python 3 at the commit date.
- **paper.md:** the full text from `pdftotext`, nothing removed.
