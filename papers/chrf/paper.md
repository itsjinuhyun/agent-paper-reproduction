# chrF: character n-gram F-score for automatic MT evaluation (WMT 2015)

Full paper text (including references and appendices), extracted automatically from the PDF (https://aclanthology.org/W15-3049/). Extraction may have layout artifacts (two-column text, tables flattened).

CHR F: character n-gram F-score for automatic MT evaluation

Maja Popović
Humboldt University of Berlin
Germany
maja.popovic@hu-berlin.de

Abstract

morpheme-based F-score, it takes into account
some morpho-syntactic phenomena. Apart from
that, in contrast to the related metrics, it is simple, it does not require any additional tools and/or
knowledge sources, it is absolutely language independent and also tokenisation independent.
The CHR F scores were calculated for
all available translation outputs from the
WMT 12
(Callison-Burch et al.,
2012),
WMT 13 (Bojar et al., 2013) and WMT 14 (Bojar et
al., 2014) shared tasks, and then compared with
human rankings. System-level correlation coefficients are calculated for all data, segment-level
correlations only for WMT 14 data. The scores
were calculated for all available target languages,
namely English, Spanish, French, German, Czech,
Russian and Hindi.

We propose the use of character n-gram
F-score for automatic evaluation of machine translation output. Character ngrams have already been used as a part of
more complex metrics, but their individual
potential has not been investigated yet. We
report system-level correlations with human rankings for 6-gram F1-score (CHR F)
on the WMT 12, WMT 13 and WMT 14 data
as well as segment-level correlation for 6gram F1 (CHR F) and F3-scores (CHR F3)
on WMT 14 data for all available target languages. The results are very promising,
especially for the CHR F3 score – for translation from English, this variant showed
the highest segment-level correlations outperforming even the best metrics on the
WMT 14 shared evaluation task.

1

2

CHR F score

The general formula for the CHR F score is:

Introduction

Recent investigations have shown that character
level n-grams play an important role for automatic evaluation as a part of more complex metrics such as MT E R ATER (Parton et al., 2011) and
BEER (Stanojević and Sima’an, 2014a; Stanojević
and Sima’an, 2014b). However, they have not
been investigated as an individual metric so far.
On the other hand, the n-gram based F-scores,
especially the linguistically motivated ones based
on Part-of-Speech tags and morphemes (Popović,
2011), are shown to correlate very well with human judgments clearly outperforming the widely
used metrics such as BLEU and TER.
In this work, we propose the use of the Fscore based on character n-grams, i.e. the CHR F
score. We believe that this score has a potential as a stand-alone metric because it is shown to
be an important part of the previously mentioned
complex measures, and because, similarly to the

CHR P · CHR R
2
CHR Fβ = (1 + β ) 2
β · CHR P + CHR R

(1)

where CHR P and CHR R stand for character ngram precision and recall arithmetically averaged
over all n-grams:
• CHR P
percentage of n-grams in the hypothesis
which have a counterpart in the reference;
• CHR R
percentage of character n-grams in the reference which are also present in the hypothesis.
and β is a parameter which assigns β times more
importance to recall than to precision – if β = 1,
they have the same importance.
392

Proceedings of the Tenth Workshop on Statistical Machine Translation, pages 392–395,
Lisboa, Portugal, 17-18 September 2015. c 2015 Association for Computational Linguistics.

3

Experiments on WMT 12, WMT 13 and
WMT 14 test data

3.1

Experiments

(Papineni et al., 2002), TER (Snover et al., 2006)
and METEOR (Banerjee and Lavie, 2005) are
shown in Table 2. It can be seen that the CHR F
score is comparable or better than the other metrics, especially the CHR F3 score.
Table 3 presents the percentage of translation outputs where the particular F-score metric
(WORD F, CHR F and CHR F3) has higher correlation (no ties) than the particular standard metric
(BLEU, TER and METEOR). It can be seen that
the WORD F score outperforms BLEU and TER for
about 60% of documents, however METEOR only
in less than 40%. Standard CHR F is better than
METEOR for half of the documents, and better than
BLEU and TER for 68% of the documents thus
being definitely more promising than the wordbased metrics. Finally, CHR F3 score outperforms
all standard metric for about 70-80% of texts, thus
being the most promising variant.

As a first step, we carried out several experiments
regarding n-gram length. Since the optimal n
for word-based measures is shown to be n = 4,
MT E R ATER used up to 10-gram and BEER up to
6-gram, we investigated those three variants. In
addition, we investigated a dynamic n calculated
for each sentence as the average word length. The
best correlations are obtained for 6-gram, therefore we carried out further experiments only on
them.
Apart from the n-gram length, we investigated
the influence of the space treating it as an additional character. However, taking space into account did not yield any improvement regarding the
correlations and therefore has been abandoned.
words
characters
+space

Segment-level correlations
The segment-level quality of metrics is measured
using Kendall’s τ rank correlation coefficient. It
measures the metric’s ability to predict the results
of the manual pairwise comparison of two systems. The τ coefficients were calulated only on
the WMT 14 data using the official WMT 14 script,
and the obtained WMT 14 variant is reported for
the WORD F score, both CHR F scores, as well as
for the best ranked metrics in the shared evaluation task.
Table 4 shows the τ coefficients for translation into English (above) and for translation
from English (below). For translation into English, it can be seen that the CHR F3 score is
again the most promising F-score. Furthermore,
it can be seen that the correlations for both CHR F
scores are close to the two best ranked metrics
(DISCOTK PARTY and BEER) and the METEOR
metrics, which is very well ranked too. For translation from English, the CHR F3 score yields the
highest average correlation, and the CHR F score is
comparable with the best ranked BEER metric.

This is an example.
Thisisanexample.
This is an example.

Table 1: Example of an English sentence with
its corresponding character sequences without and
with taking the space into account.
In the last stage of our current experiments, we
have compared two β values on the WMT 14 data:
the standard CHR F with β = 1 i.e. the harmonic
mean of precision and recall, as well as CHR F3
where β = 3, i.e. the recall has three times more
weight. The number 3 has been taken arbitraly as
a preliminary value, and the CHR F3 is tested only
on WMT 14 data – more systematic experiments in
this direction should be carried out in the future
work.
3.2

Correlations with human rankings

System-level correlations
The evaluation metrics were compared with human rankings on the system-level by means
of Spearman’s correlation coefficients ρ for the
WMT 12 and WMT 13 data and Pearson’s correlation coefficients r for the WMT 14 data. Spearman’s rank correlation coefficient is equivalent to
Pearson correlation on ranks, and it makes fewer
assumptions about the data.
Average system-level correlations for CHR F
score(s) together with the word n-gram F-score
WORD F and the three mostly used metrics BLEU

4

Conclusions

The results presented in this paper show that
the character n-gram F-score CHR F represents
a promising metric for automatic evaluation
of machine translation output for several reasons: it is language-independent, tokenisationindependent and it shows good correlations with
human judgments both on the system- as well as
393

year
2014 (r)
2013 (ρ)
2012 (ρ)

WORD F

CHR F

0.810
0.874
0.659

0.805
0.873
0.696

CHR F3

0.857
/
/

BLEU

TER

METEOR

0.845
0.835
0.671

0.814
0.791
0.682

0.822
0.876
0.690

Table 2: Average system-level correlations on WMT 14 (Pearson’s r), WMT 13 and WMT 12 data (Spearman’s ρ) for word 4-gram F1 score, character 6-gram F1 score and character 6-gram F3 score together
with the three mostly used metrics BLEU, TER and METEOR.

rank>
BLEU
TER
METEOR

WORD F

64.3
60.7
39.3

CHR F

67.9
67.9
50.0

CHR F3

80.0
70.0
70.0

Table 3: rank> for three F-scores (WORD F, CHR F and CHR F3) in comparison with three standard metrics
(BLEU, TER and METEOR) – percentage of translation outputs where the given F-score metrics has higher
correlation than the given standard metric.

Kendall’s τ
WORD F
CHR F
CHR F3
DISCOTK PARTY
BEER
METEOR

Kendall’s τ
WORD F
CHR F
CHR F3
BEER
METEOR

fr-en
0.356
0.402
0.391
0.433
0.417
0.406

de-en
0.258
0.318
0.332
0.380
0.337
0.334

hi-en
0.276
0.395
0.394
0.434
0.438
0.420

cs-en
0.200
0.253
0.278
0.328
0.284
0.282

ru-en
0.262
0.320
0.322
0.355
0.333
0.329

avg.
0.270
0.338
0.343
0.386
0.362
0.354

en-fr
0.251
0.296
0.304
0.292
0.280

en-de
0.205
0.247
0.269
0.268
0.238

en-hi
0.202
0.253
0.294
0.250
0.264

en-cs
0.281
0.331
0.331
0.344
0.318

en-ru
0.381
0.443
0.457
0.440
0.427

avg.
0.264
0.314
0.331
0.319
0.306

Table 4: Segment-level Kendall’s τ correlations on WMT 14 data for WORD F, CHR F and CHR F3 score
together with the best performing metrics on the shared evaluation task.

394

on the segment-level, especially the CHR F3 variant. Therefore both of the CHR F scores were submitted to the WMT 15 shared metrics task. In future work, different β values should be investigated, as well as different weights for particular
n-grams. Apart from this, CHR F is so far tested on
only one non-European language (Hindi) – application on more languages using different writing
systems such as Arabic, Chinese, etc. has to be
explored systematically.

Findings of the 2012 Workshop on Statistical Machine Translation. In Proceedings of the Seventh
Workshop on Statistical Machine Translation (WMT12), page 1051, Montral, Canada, June. Association
for Computational Linguistics.
Kishore Papineni, Salim Roukos, Todd Ward, and WeiJing Zhu. 2002. BLEU: a Method for Automatic
Evaluation of Machine Translation. In Proceedings of the 40th Annual Meeting of the Association
for Computational Linguistics (ACL 02), pages 311–
318, Philadelphia, PA, July.
Kristen Parton, Joel Tetreault, Nitin Madnani, and Martin Chodorow. 2011. E-Rating Machine Translation. In Proceedings of the Sixth Workshop on Statistical Machine Translation (WMT-11), pages 108–
115, Edinburgh, Scotland.

Acknowledgments
This publication has emanated from research
supported by QTL EAP project (Quality Translation by Deep Language Engineering Approach)
– ECs FP7 (FP7/2007-2013) under grant agreement number 610516, QT21 project funded by
the European Union’s Horizon 2020 research
and innovation programme under grant number
645452, and T RA MOOC project (Translation for
Massive Open Online Courses) partially funded
by the European Commission under H2020-ICT2014/H2020-ICT-2014-1 under grant agreement
number 644333. Special thanks to Miloš Stanojević for suggesting experiments with the β parameter.

Maja Popović. 2011. Morphemes and POS tags for
n-gram based evaluation metrics. In Proceedings
of the Sixth Workshop on Statistical Machine Translation (WMT-11), pages 104–107, Edinburgh, Scotland, July.
Matthew Snover, Bonnie Dorr, Richard Schwartz, Linnea Micciulla, and John Makhoul. 2006. A Study of
Translation Error Rate with Targeted Human Annotation. In Proceedings of the 7th Conference of the
Association for Machine Translation in the Americas (AMTA 06), pages 223–231, Boston, MA, August.
Miloš Stanojević and Khalil Sima’an. 2014a. BEER:
BEtter Evaluation as Ranking. In Proceedings of
the Ninth Workshop on Statistical Machine Translation (WMT-14), pages 414–419, Baltimore, Maryland, June.

References
Satanjeev Banerjee and Alon Lavie. 2005. METEOR:
An Automatic Metric for MT Evaluation with Improved Correlation with Human Judgements. In
Proceedings of the ACL 05 Workshop on Intrinsic
and Extrinsic Evaluation Measures for MT and/or
Summarization, pages 65–72, Ann Arbor, MI, June.

Miloš Stanojević and Khalil Sima’an. 2014b. Fitting
Sentence Level Translation Evaluation with Many
Dense Features. In Proceedings of the 2014 Conference on Empirical Methods in Natural Language
Processing (EMNLP-14), pages 202–206, Doha,
Qatar, October. Association for Computational Linguistics.

Ondřej Bojar, Christian Buck, Chris Callison-Burch,
Christian Federmann, Barry Haddow, Philipp
Koehn, Christof Monz, Matt Post, Radu Soricut,
and Lucia Specia. 2013. Findings of the 2013
Workshop on Statistical Machine Translation. In
Proceedings of the Eighth Workshop on Statistical
Machine Translation (WMT-13), pages 1–44, Sofia,
Bulgaria, August.
Ondřej Bojar, Christian Buck, Christian Federmann,
Barry Haddow, Philipp Koehn, Johannes Leveling,
Christof Monz, Pavel Pecina, Matt Post, Herve
Saint-Amand, Radu Soricut, Lucia Specia, and Aleš
Tamchyna. 2014. Findings of the 2014 Workshop
on Statistical Machine Translation. In Proceedings
of the Ninth Workshop on Statistical Machine Translation (WMT-14), page 1258, Baltimore, Maryland,
USA, June.
Chris Callison-Burch, Philipp Koehn, Christof Monz,
Matt Post, Radu Soricut, and Lucia Specia. 2012.

395

