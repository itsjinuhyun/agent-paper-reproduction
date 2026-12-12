# Papers, prompts and screening

Details for the paper's Method section: every paper we ran, the exact prompts, and the candidates we rejected.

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

| Paper | Task | Target metric, data | Commit | Image | Target | Tolerance |
|---|---|---|---|---|---|---|
| pySBD | Sentence segmentation | Accuracy %, Golden Rules | `50fc185` | 3.9 | 97.92 | 0.9792 |
| SARI | Simplification metric | SARI, TurkCorpus | `195697a` | 2.7 | 37.91 | 0.3791 |
| CaRB | Open IE | F1 (ClausIE), CaRB | `cd85c69` | 3.8 | 0.45 | 0.0045 |
| ESC | GEC combination | F0.5, CoNLL-14 | `a623025` | 3.10 | 69.51 | 0.6951 |
| chrF | MT metric | Kendall τ, WMT14 fr-en | `e96ea86` | 3.6 | 0.402 | 0.00402 |
| ERRANT | GEC scorer | F0.5 (AMU), CoNLL-14 | `bf8fcd3` | 3.6 | 31.95 | 0.3195 |
| BM25S | Retrieval | nDCG@10, ArguAna | `5c543b0` | 3.12 | 49.3 | 0.493 |
| CheckList | Behavioral testing | Failure rate %, QQP | `b2c8b80` | 3.8 | 12 | 0.12 |
| VADER | Sentiment | F1, 4,200 tweets | `fb3a8a5` | 2.7 | 0.96 | 0.0096 |
| SummEval | Summarization metric | Kendall τ, SummEval | `30f37d8` | 3.9 | 0.5882 | 0.005882 |
| CLEME | GEC metric | Spearman ρ, CoNLL-14 | `35368f3` | 3.12 | 0.709 | 0.00709 |
| langid.py | Language ID | Accuracy, EuroGOV | `66412f6` | 2.7 | 0.987 | 0.00987 |
| Multipartite | Keyphrase extraction | F1@5, Hulth-2003 | `0f7e109` | 3.6 | 25.9 | 0.259 |
| NeuSpell | Spelling correction | Correction rate %, JFLEG | `b35aeef` | 3.9 | 81.1 | 0.811 |

### 15-paper cohort (Jarad Chen)

TODO (Jarad): add your 15 papers.

### 11-paper cohort (Natiq Khan)

| Paper | Task | Target metric, data | Commit | Image | Target | Tolerance |
|---|---|---|---|---|---|---|
| SacreBLEU | MT metric | BLEU, WMT17 en-de | `6561d7f` | 3.7 | 26.6 | 0.266 |
| Counter-fitting | Word vectors | Spearman ρ, SimLex-999 | `886b7b8` | 2.7 | 0.74 | 0.0074 |
| NBSVM | Sentiment | Accuracy %, IMDB | `83c752b` | 2.7 | 91.87 | 0.9187 |
| SBERT | Sentence embed. | ρ×100, STSb | `3fcae03` | 3.8 | 77.03 | 0.7703 |
| pkuseg | Word segmentation | F1, PKU (SIGHAN05) | `bb74548` | 3.7 | 92.68 | 0.9268 |
| CharacTER | MT metric | Spearman ρ, WMT13 en-fr | `c9ffbfe` | 3.5 | 0.944 | 0.00944 |
| GLEU | GEC metric | Pearson r, CoNLL-14 | `a82310a` | 2.7 | 0.542 | 0.00542 |
| Retrofitting | Word vectors | ρ×100, MEN-3k | `e0193cc` | 2.7 | 75.1 | 0.751 |
| EASSE | Simplification metric | SARI, TurkCorpus | `7f2a962` | 3.8 | 37.27 | 0.3727 |
| I-measure | GEC metric | I %, CoNLL-14 (CUUI) | `fc79fdf` | 2.7 | −2.18 | 0.0218 |
| MoverScore | MT metric | \|r\|, WMT17 cs-en | `2f3d3cc` | 3.8 | 0.670 | 0.0067 |

## Rejected candidates

### 11-paper cohort

These six papers were considered for this cohort but rejected during screening, before any runs in it; they are not
among the 40.

- **VecMap:** the data host returns 404 and the mirror 403.
- **SimAlign:** its evaluation script was added after publication, and the gold alignments require accepting a license.
- **BERTScore:** no reproduction scripts at publication time.
- **JFLEG:** the system outputs are not published.
- **SIF:** the STS datasets are not in the repository.
- **Davidson et al. (hate speech):** no results table, and the reported scores appear to come from the training data.

### 14- and 15-paper cohorts

TODO (Jinu, Jarad): dropped papers and reasons.
