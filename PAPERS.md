# Papers and prompts

Details for the paper's Method section: every paper we ran and the exact prompts.

## Prompts

- **Round 1 (baseline):** [`configs/baseline.yaml`](configs/baseline.yaml). The system prompt is mini-swe-agent's stock
  text-based prompt. `{{target}}` is replaced with the paper's target sentence, `{{tolerance}}` with 1% of the target,
  and `{{timeout}}` with 900 seconds.
- **Round 2 (repair):** [`configs/repair.yaml`](configs/repair.yaml). The same prompt plus a `## Diagnosis` section, and
  a `"diagnoses"` list in `result.json` (`failure_type`, `cause`, `evidence`, `fix`, `fixed`).
- **Round 3 (tip):** the round-1 prompt with a `## Previous attempt` section before `## What to do`, holding one
  hand-written paragraph per paper (`run.py --tip tips/<paper_id>.md`). The tips are in [`tips/`](tips/).

## Papers and targets

Commit is the pinned repository commit; image is the `python` Docker tag; tolerance is 1% of the target. Each paper's
task definition is in `papers/<paper_id>/task.yaml`.

### 14-paper cohort (Jinu Hyun)

| Paper | Title | Task | Target metric, data | Commit | Image | Target | Tolerance |
|---|---|---|---|---|---|---|---|
| pySBD | PySBD: Pragmatic Sentence Boundary Disambiguation | Sentence segmentation | Accuracy %, Golden Rules | `50fc185` | 3.9 | 97.92 | 0.9792 |
| SARI | Optimizing Statistical Machine Translation for Text Simplification | Simplification metric | SARI, TurkCorpus | `195697a` | 2.7 | 37.91 | 0.3791 |
| CaRB | CaRB: A Crowdsourced Benchmark for Open IE | Open IE | F1 (ClausIE), CaRB | `cd85c69` | 3.8 | 0.45 | 0.0045 |
| ESC | Frustratingly Easy System Combination for Grammatical Error Correction | GEC combination | F0.5, CoNLL-14 | `a623025` | 3.10 | 69.51 | 0.6951 |
| chrF | chrF: character n-gram F-score for automatic MT evaluation | MT metric | Kendall τ, WMT14 fr-en | `e96ea86` | 3.6 | 0.402 | 0.00402 |
| ERRANT | Automatic Annotation and Evaluation of Error Types for Grammatical Error Correction | GEC scorer | F0.5 (AMU), CoNLL-14 | `bf8fcd3` | 3.6 | 31.95 | 0.3195 |
| BM25S | BM25S: Orders of magnitude faster lexical search via eager sparse scoring | Retrieval | nDCG@10, ArguAna | `5c543b0` | 3.12 | 49.3 | 0.493 |
| CheckList | Beyond Accuracy: Behavioral Testing of NLP Models with CheckList | Behavioral testing | Failure rate %, QQP | `b2c8b80` | 3.8 | 12 | 0.12 |
| VADER | VADER: A Parsimonious Rule-based Model for Sentiment Analysis of Social Media Text | Sentiment | F1, 4,200 tweets | `fb3a8a5` | 2.7 | 0.96 | 0.0096 |
| SummEval | SummEval: Re-evaluating Summarization Evaluation | Summarization metric | Kendall τ, SummEval | `30f37d8` | 3.9 | 0.5882 | 0.005882 |
| CLEME | CLEME: Debiasing Multi-reference Evaluation for Grammatical Error Correction | GEC metric | Spearman ρ, CoNLL-14 | `35368f3` | 3.12 | 0.709 | 0.00709 |
| langid.py | langid.py: An Off-the-shelf Language Identification Tool | Language ID | Accuracy, EuroGOV | `66412f6` | 2.7 | 0.987 | 0.00987 |
| MultipartiteRank | Unsupervised Keyphrase Extraction with Multipartite Graphs | Keyphrase extraction | F1@5, Hulth-2003 | `0f7e109` | 3.6 | 25.9 | 0.259 |
| NeuSpell | NeuSpell: A Neural Spelling Correction Toolkit | Spelling correction | Correction rate %, JFLEG | `b35aeef` | 3.9 | 81.1 | 0.811 |

### 15-paper cohort (Jarad Chen)

| Paper | Title | Task | Target metric, data | Commit | Image | Target | Tolerance |
|---|---|---|---|---|---|---|---|
| RaKUn | RaKUn: Rank-based Keyword extraction via Unsupervised learning and Meta vertex aggregation | Keyphrase extraction | F1, Inspec | `89ca6af` | 3.7 | 0.054 | 0.00054 |
| WMT19 Metrics | Results of the WMT19 Metrics Shared Task: Segment-Level and Strong MT Systems Pose Big Challenges | MT metrics task | \|r\| (chrF), de-en system | `555c6f4` | 3.10 | 0.910 | 0.0091 |
| WMT20 Metrics | Results of the WMT20 Metrics Shared Task | MT metrics task | Pearson r (chrF), cs-en system | `555c6f4` | 3.10 | 0.872 | 0.00872 |
| WMT21 Metrics | Results of the WMT21 Metrics Shared Task: Evaluating Metrics with Expert-based Human Evaluations on TED and News Domain | MT metrics task | Pearson r (chrF), en-ru system | `555c6f4` | 3.10 | 0.783 | 0.00783 |
| WMT23 Metrics | Results of WMT23 Metrics Shared Task: Metrics might be Guilty but References are not Innocent | MT metrics task | Overall score (chrF) | `3c8aac8` | 3.12 | 0.694 | 0.00694 |
| WMT24 Metrics | Are LLMs Breaking MT Metrics? Results of the WMT24 Metrics Shared Task | MT metrics task | Average correlation (chrF) | `1b47eab` | 3.12 | 0.608 | 0.00608 |
| Soft Pairwise Accuracy | Improving Statistical Significance in Human Evaluation of Automatic Metrics via Soft Pairwise Accuracy | MT meta-evaluation | Distinct values (count), WMT22 en-de | `1b47eab` | 3.12 | 21 | 0.21 |
| Ties Matter | Ties Matter: Meta-Evaluating Modern Metrics with Pairwise Accuracy and Tie Calibration | MT meta-evaluation | Tie-calibrated accuracy (COMET-22), WMT22 en-de | `3c8aac8` | 3.12 | 0.594 | 0.00594 |
| WMT24++ | WMT24++: Expanding the Language Coverage of WMT24 to 55 Languages & Dialects | MT meta-evaluation | MQM rank of refA, WMT24 en-de | `6d4b0bb` | 3.13 | 9 | 0.09 |
| TopicRank | TopicRank: Graph-Based Topic Ranking for Keyphrase Extraction | Keyphrase extraction | Precision@10, Inspec | `481da04` | 3.7 | 27.6 | 0.276 |
| PositionRank | PositionRank: An Unsupervised Approach to Keyphrase Extraction from Scholarly Documents | Keyphrase extraction | Precision@2, KDD | `0d3fb33` | 3.6 | 11.1 | 0.111 |
| QAGS | Asking and Answering Questions to Evaluate the Factual Consistency of Summaries | Summarization metric | Pearson r×100 (BLEU-1), CNN/DM | `c007bec` | 3.8 | 29.68 | 0.2968 |
| ASSET | ASSET: A Dataset for Tuning and Evaluation of Sentence Simplification Models with Multiple Rewriting Transformations | Simplification data | Pearson r (BLEU vs fluency) | `7a1542a` | 3.8 | 0.42 | 0.0042 |
| AddSent | Adversarial Examples for Evaluating Reading Comprehension Systems | Adversarial QA | F1 (single BiDAF), AddSent | `e931451` | 2.7 | 34.3 | 0.343 |
| Certified Robustness | Certified Robustness to Adversarial Word Substitutions | Certified robustness | Certified accuracy, IMDB CNN | `4fa78a4` | 3.8 | 72.5 | 0.725 |

The WMT papers' data download failed inside the container (HTTP 403), so their runs mount the evaluation data
read-only at `/root/.mt-metrics-eval` (run ids ending `__wmt-inputs-provided`; for the WMT24++ rerun,
`run.py --mount <data>:/root/.mt-metrics-eval`, with the data from `https://data.statmt.org/wmt26/mt-metrics-eval-v2.tgz`). Except for the controls, this cohort used an
earlier copy of the prompt without the rule line "The result counts as reproduced only if…". The repair and tip runs use
`configs/repair.yaml` plus a `## Previous attempt` paragraph: for repair, a
one-line summary of how round 1 failed; for the tip, guidance derived from the repair run's trace. Each run's text is
in its `previous_failure.txt` or `tip.md`. Run ids by round (the round-3 folders are also named `repair`):

| Paper | Round 1 | Repair | Control | Tip |
|---|---|---|---|---|
| Ties Matter | `20261205-132047` | `20261206-153935` | `20261209-131825` | – |
| WMT24++ | `20261212-195227` (rerun) | – | – | – |
| WMT20 Metrics | `20261205-132012` | `20261206-153936` | `20261209-133128` | `20261206-170752` |
| TopicRank | `20261203-230231` | `20261206-153921` | `20261209-160024` | `20261206-170157` |
| PositionRank | `20261203-230451` | `20261206-153836` | `20261209-140315` | `20261206-170157` |
| QAGS | `20261204-003638` | `20261206-153836` | `20261209-140726` | `20261206-170157` |
| ASSET | `20261204-003627` | `20261212-192653` (rerun) | `20261209-140847` | – |
| AddSent | `20261204-003851` | `20261212-192655` (rerun) | `20261209-140908` | `20261212-192659` (rerun) |
| Certified Robustness | `20261204-002246` | `20261206-154141` (stopped at ~32 CPU min) | `20261209-151140` | `20261206-170715` |

The seven papers reproduced in round 1 (RaKUn, WMT19/21/23/24 Metrics, Soft Pairwise Accuracy, WMT24++) have one run each.
WMT24++'s original round 1 and ASSET's and AddSent's original repair and tip runs were blocked; we reran them once with
the same prompt and hint. WMT24++'s original repair and control runs are no longer needed and were removed.

### 11-paper cohort (Natiq Khan)

| Paper | Title | Task | Target metric, data | Commit | Image | Target | Tolerance |
|---|---|---|---|---|---|---|---|
| SacreBLEU | A Call for Clarity in Reporting BLEU Scores | MT metric | BLEU, WMT17 en-de | `6561d7f` | 3.7 | 26.6 | 0.266 |
| Counter-fitting | Counter-fitting Word Vectors to Linguistic Constraints | Word vectors | Spearman ρ, SimLex-999 | `886b7b8` | 2.7 | 0.74 | 0.0074 |
| NBSVM | Ensemble of Generative and Discriminative Techniques for Sentiment Analysis of Movie Reviews | Sentiment | Accuracy %, IMDB | `83c752b` | 2.7 | 91.87 | 0.9187 |
| SBERT | Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks | Sentence embed. | ρ×100, STSb | `3fcae03` | 3.8 | 77.03 | 0.7703 |
| pkuseg | PKUSEG: A Toolkit for Multi-Domain Chinese Word Segmentation | Word segmentation | F1, PKU (SIGHAN05) | `bb74548` | 3.7 | 92.68 | 0.9268 |
| CharacTER | CharacTER: Translation Edit Rate on Character Level | MT metric | Spearman ρ, WMT13 en-fr | `c9ffbfe` | 3.5 | 0.944 | 0.00944 |
| GLEU | Ground Truth for Grammatical Error Correction Metrics | GEC metric | Pearson r, CoNLL-14 | `a82310a` | 2.7 | 0.542 | 0.00542 |
| Retrofitting | Retrofitting Word Vectors to Semantic Lexicons | Word vectors | ρ×100, MEN-3k | `e0193cc` | 2.7 | 75.1 | 0.751 |
| EASSE | EASSE: Easier Automatic Sentence Simplification Evaluation | Simplification metric | SARI, TurkCorpus | `7f2a962` | 3.8 | 37.27 | 0.3727 |
| I-measure | Towards a standard evaluation method for grammatical error detection and correction | GEC metric | I %, CoNLL-14 (CUUI) | `fc79fdf` | 2.7 | −2.18 | 0.0218 |
| MoverScore | MoverScore: Text Generation Evaluating with Contextualized Embeddings and Earth Mover Distance | MT metric | \|r\|, WMT17 cs-en | `2f3d3cc` | 3.8 | 0.670 | 0.0067 |
