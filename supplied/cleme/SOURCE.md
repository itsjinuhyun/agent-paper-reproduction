# Supplied material (not part of the original release)

`ew_human_scores.tsv`: the CoNLL-2014 human Expected Wins (EW) scores, copied by hand from
Table 3b of Grundkiewicz et al. (2015), "Human Evaluation of Grammatical Error Correction Systems",
EMNLP 2015, https://aclanthology.org/D15-1052.pdf. The CLEME paper cites this ranking but neither the
paper nor the repo includes the scores.

Check: Spearman rho between these scores and CLEME-dependent corpus F0.5 for the 13 systems
(values from run cleme__baseline__none__20261206-155411) is 0.7088; the paper reports 0.709.
