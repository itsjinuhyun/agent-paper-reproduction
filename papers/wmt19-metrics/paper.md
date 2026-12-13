Results of the WMT19 Metrics Shared Task:
Segment-Level and Strong MT Systems Pose Big Challenges
Qingsong Ma
Tencent-CSIG, AI Evaluation Lab

Johnny Tian-Zheng Wei
UMass Amherst, CICS

qingsong.mqs@gmail.com

jwei@umass.edu

Ondřej Bojar
Charles University, MFF ÚFAL

Yvette Graham
Dublin City University, ADAPT

bojar@ufal.mff.cuni.cz

graham.yvette@gmail.com

isons. The WMT Metrics Shared Task1 annually serves as a venue to validate the use of
existing metrics (including baselines such as
BLEU), and to develop new ones; see Koehn
and Monz (2006) through Ma et al. (2018).
In the setup of our Metrics Shared Task,
an automatic metric compares an MT system’s output translations with manual reference translations to produce: either (a)
system-level score, i.e. a single overall score
for the given MT system, or (b) segment-level
scores for each of the output translations, or
both.
This year we teamed up with the organizers
of the QE Task and hosted “QE as a Metric” as
a joint task. In the setup of the Quality Estimation Task (Fonseca et al., 2019), no humanproduced translations are provided to estimate
the quality of output translations. Quality estimation (QE) methods are built to assess MT
output based on the source or based on the
translation itself. In this task, QE developers
were invited to perform the same scoring as
standard metrics participants, with the exception that they refrain from using a reference
translation in production of their scores. We
then evaluate the QE submissions in exactly
the same way as regular metrics are evaluated, see below. From the point of view of
correlation with manual judgements, there is
no difference in metrics using or not using references.
The source, reference texts, and MT system outputs for the Metrics task come from
the News Translation Task (Barrault et al.,
2019, which we denote as Findings 2019). The
texts were drawn from the news domain and
involve translations of English (en) to/from

Abstract
This paper presents the results of the
WMT19 Metrics Shared Task.
Participants were asked to score the outputs of the translations systems competing in the WMT19 News Translation
Task with automatic metrics. 13 research
groups submitted 24 metrics, 10 of which
are reference-less “metrics” and constitute
submissions to the joint task with WMT19
Quality Estimation Task, “QE as a Metric”. In addition, we computed 11 baseline
metrics, with 8 commonly applied baselines (BLEU, SentBLEU, NIST, WER,
PER, TER, CDER, and chrF) and 3 reimplementations (chrF+, sacreBLEU-BLEU,
and sacreBLEU-chrF). Metrics were evaluated on the system level, how well a given
metric correlates with the WMT19 official manual ranking, and segment level,
how well the metric correlates with human
judgements of segment quality. This year,
we use direct assessment (DA) as our only
form of manual evaluation.

1

Introduction

To determine system performance in machine
translation (MT), it is often more practical
to use an automatic evaluation, rather than
a manual one. Manual/human evaluation can
be costly and time consuming, and so an automatic evaluation metric, given that it sufficiently correlates with manual evaluation, can
be useful in developmental cycles. In studies
involving hyperparameter tuning or architecture search, automatic metrics are necessary
as the amount of human effort implicated in
manual evaluation is generally prohibitively
large. As objective, reproducible quantities,
metrics can also facilitate cross-paper compar-

1
http://www.statmt.org/wmt19/metrics-task.
html

62
Proceedings of the Fourth Conference on Machine Translation (WMT), Volume 2: Shared Task Papers (Day 1) pages 62–90
Florence, Italy, August 1-2, 2019. c 2019 Association for Computational Linguistics

Czech (cs), German (de), Finnish (fi), Gujarati (gu), Kazakh (kk), Lithuanian (lt), Russian (ru), and Chinese (zh), but excluding csen (15 language pairs). Three other language
pairs not including English were also manually evaluated as part of the News Translation
Task: German→Czech and German↔French.
In total, metrics could participate in 18 language pairs, with 10 target languages.
In the following, we first give an overview of
the task (Section 2) and summarize the baseline (Section 3) and submitted (Section 4) metrics. The results for system- and segment-level
evaluation are provided in Sections 5.1 and
5.2, respectively, followed by a joint discussion
Section 6.

2

The exceptions are German→Czech where
both sides are translations from English and
German↔French which followed last years’
practice. Last year and the years before, the
dataset consisted of two halves, one originating in the source language and one in the target language. This however lead to adverse
artifacts in MT evaluation.
2.2 System Outputs
The results of the Metrics Task are affected
by the actual set of MT systems participating
in a given translation direction. On one hand,
if all systems are very close in their translation quality, then even humans will struggle
to rank them. This in turn will make the task
for MT metrics very hard. On the other hand,
if the task includes a wide range of systems
of varying quality, correlating with humans
should be generally easier, see Section 6.1 for
a discussion on this. One can also expect that
if the evaluated systems are of different types,
they will exhibit different error patterns and
various MT metrics can be differently sensitive to these patterns.
This year, all MT systems included in the
Metrics Task come from the News Translation
Task (see Findings 2019). There are however
still noticeable differences among the various
language pairs.

Task Setup

This year, we provided task participants with
one test set for each examined language pair,
i.e. a set of source texts (which are commonly
ignored by MT metrics), corresponding MT
outputs (these are the key inputs to be scored)
and a reference translation (held out for the
participants of “QE as a Metric” track).
In the system-level, metrics aim to correlate with a system’s score which is an average over many human judgments of segment
translation quality produced by the given system. In the segment-level, metrics aim to
produce scores that correlate best with a human ranking judgment of two output translations for a given source segment (more on
the manual quality assessment in Section 2.3).
Participants were free to choose which language pairs and tracks (system/segment and
reference-based/reference-free) they wanted to
take part in.
2.1

• Unsupervised MT Systems.
The
German→Czech research systems were
trained in an unsupervised fashion, i.e.
without the access to parallel CzechGerman texts (except for a couple of
thousand sentences used primarily for validation). We thus expect the research
German-Czech systems to be “more creative” and depart further away from the
references. The online systems in this
language directions are however standard
MT systems so the German-Czech evaluation could be to some extent bimodal.

Source and Reference Texts

The source and reference texts we use are
newstest2019 from this year’s WMT News
Translation Task (see Findings 2019). This
set contains approximately 2,000 sentences for
each translation direction (except Gujarati,
Kazakh and Lithuanian which have approximately 1,000 sentences each, and German
to/from French which has 1701 sentences).
The reference translations provided in newstest2019 were created in the same direction as the MT systems were translating.

• EU Election. The French↔German
translation was focused on a sub-domain
of news, namely texts related EU Election. Various MT system developers may
have invested more or less time to the domain adaptation.
• Regular News Tasks Systems. These
63

are all the other MT systems in the
evaluation; differing in whether they are
trained only on WMT provided data
(“Constrained”, or “Unconstrained”) as
in the previous years. All the freely available web services (online MT systems) are
deemed unconstrained.

golden truth expressed as relative rankings, see
Section 2.3.2.
The exact methods used to calculate correlations of participating metrics with the golden
truth are described below, in the two sections
for system-level evaluation (Section 5.1) and
segment-level evaluation (Section 5.2).

Overall, the results are based on 233 systems
across 18 language pairs.2

2.3.1 System-level Golden Truth: DA

2.3

For the system-level evaluation, the collected
continuous DA scores, standardized for each
annotator, are averaged across all assessed segments for each MT system to produce a scalar
rating for the system’s performance.
The underlying set of assessed segments is
different for each system. Thanks to the fact
that the system-level DA score is an average
over many judgments, mean scores are consistent and have been found to be reproducible
(Graham et al., 2013). For more details see
Findings 2019.

Manual Quality Assessment

Direct Assessment (DA, Graham et al., 2013,
2014a, 2016) was employed as the source of the
“golden truth” to evaluate metrics again this
year. The details of this method of human
evaluation are provided in Findings 2019.
The basis of DA is to collect a large number
of quality assessments (a number on a scale of
1–100, i.e. effectively a continuous scale) for
the outputs of all MT systems. These scores
are then standardized per annotator.
In the past years, the underlying manual scores were reference-based (human judges
had access to the same reference translation
as the MT quality metric). This year, the official WMT19 scores are reference-based (or
“monolingual”) for some language pairs and
reference-free (or “bilingual”) for others.3
Due to these different types of golden truth
collection, reference-based language pairs are
in a closer match with the standard referencebased metrics, while the reference-free language pairs are better fit for the “QE as a
metric” subtask.
Note that system-level manual scores are
different than those of the segment-level. Since
for segment-level evaluation, collecting enough
DA judgements for each segment is infeasible,
so we resort to converting DA judgements to

2.3.2 Segment-level Golden Truth:
daRR
Starting from Bojar et al. (2017), when WMT
fully switched to DA, we had to come up with a
solid golden standard for segment-level judgements. Standard DA scores are reliable only
when averaged over sufficient number of judgments.4
Fortunately, when we have at least two DA
scores for translations of the same source input, it is possible to convert those DA scores
into a relative ranking judgement, if the difference in DA scores allows conclusion that
one translation is better than the other. In
the following, we denote these re-interpreted
DA judgements as “daRR”, to distinguish
it clearly from the relative ranking (“RR”)
golden truth used in the past years.5

2

4

This year, we do not use the artificially constructed
“hybrid systems” (Graham and Liu, 2016) because the
confidence on the ranking of system-level metrics is sufficient even without hybrids.
3
Specifically, the reference-based language pairs
were those where the anticipated translation quality
was lower or where the manual judgements were obtained with the help of anonymous crowdsourcing.
Most of these cases were translations into English (fien, gu-en, kk-en, lt-en, ru-en and zh-en) and then the
language pairs not involving English (de-cs, de-fr and
fr-de). The reference-less (bilingual) evaluations were
those where mainly MT researchers themselves were
involved in the annotations: en-cs, en-de, en-fi, en-gu,
en-kk, en-lt, en-ru, en-zh.

For segment-level evaluation, one would need to
collect many manual evaluations of the exact same segment as produced by each MT system. Such a sampling
would be however wasteful for the evaluation needed by
WMT, so only some MT systems happen to be evaluated for a given input sentence. In principle, we would
like to return to DA’s standard segment-level evaluation in future, where a minimum of 15 human judgements of translation quality are collected per translation and combined to get highly accurate scores for
translations, but this would increase annotation costs.
5
Since the analogue rating scale employed by DA is
marked at the 0-25-50-75-100 points, we use 25 points
as the minimum required difference between two system scores to produce daRR judgements. Note that we

64

DA>1

Ave

DA pairs

daRR

de-en
fi-en
gu-en
kk-en
lt-en
ru-en
zh-en

2,000
1,996
1,016
1,000
1,000
1,999
2,000

16.0
9.5
11.0
11.0
11.0
11.9
10.1

239,220
83,168
55,880
55,000
55,000
131,766
95,174

85,365
38,307
31,139
27,094
21,862
46,172
31,070

en-cs
en-de
en-fi
en-gu
en-kk
en-lt
en-ru
en-zh

1,997
1,997
1,997
998
998
998
1,997
1,997

9.1
19.1
8.1
6.9
9.0
9.0
8.7
9.8

75,560
347,109
59,129
21,854
37,032
36,435
69,503
87,501

27,178
99,840
31,820
11,355
18,172
17,401
24,334
18,658

de-cs
de-fr
fr-de

1,997
1,605
1,224

8.5
4.1
3.0

65,039
12,055
4,258

35,793
4,862
1,369

shown in Table 1 due to combinatorial advantage of extracting daRR judgements from
all possible pairs of translations of the same
source input. We see that only German-French
and esp. French-German can suffer from insufficient number of these simulated pairwise
comparisons.
The daRR judgements serve as the golden
standard for segment-level evaluation in
WMT19.

3 Baseline Metrics
In addition to validating popular metrics, including baselines metrics serves as comparison
and prevents “loss of knowledge” as mentioned
by Bojar et al. (2016).
Moses scorer6 is one of the MT evaluation
tools that aggregated several useful metrics
over the time. Since Macháček and Bojar
(2013), we have been using Moses scorer to
provide most of the baseline metrics and kept
encouraging authors of well-performing MT
metrics to include them in Moses scorer.7
The baselines we report are:

newstest2019
Table 1: Number of judgements for DA converted
to daRR data; “DA>1” is the number of source
input sentences in the manual evaluation where at
least two translations of that same source input
segment received a DA judgement; “Ave” is the
average number of translations with at least one
DA judgement available for the same source input
sentence; “DA pairs” is the number of all possible pairs of translations of the same source input
resulting from “DA>1”; and “daRR” is the number of DA pairs with an absolute difference in DA
scores greater than the 25 percentage point margin.

BLEU and NIST The metrics BLEU
(Papineni et al., 2002) and NIST
(Doddington, 2002) were computed
using
mteval-v13a.pl8
from
the
OpenMT
Evaluation
Campaign.
The tool includes its own tokenization.
We run mteval with the flag
--international-tokenization.9
TER, WER, PER and CDER. The metrics TER (Snover et al., 2006), WER,
PER and CDER (Leusch et al., 2006)
were produced by the Moses scorer, which
is used in Moses model optimization.
We used the standard tokenizer script as
available in Moses toolkit for tokenization.

From the complete set of human assessments collected for the News Translation Task,
all possible pairs of DA judgements attributed
to distinct translations of the same source were
converted into daRR better/worse judgements. Distinct translations of the same
source input whose DA scores fell within 25
percentage points (which could have been
deemed equal quality) were omitted from the
evaluation of segment-level metrics. Conversion of scores in this way produced a large set
of daRR judgements for all language pairs,

sentBLEU. The metric sentBLEU is computed using the script sentence-bleu,
a part of the Moses toolkit. It is a
6

https://github.com/moses-smt/mosesdecoder/
blob/master/mert/evaluator.cpp
7
If you prefer standard BLEU, we recommend sacreBLEU (Post, 2018a), found at https://github.com/
mjpost/sacreBLEU.
8
http://www.itl.nist.gov/iad/mig/tools/
9
International tokenization is found to perform
slightly better (Macháček and Bojar, 2013).

rely on judgements collected from known-reliable volunteers and crowd-sourced workers who passed DA’s
quality control mechanism. Any inconsistency that
could arise from reliance on DA judgements collected
from low quality crowd-sourcing is thus prevented.

65

66

Baselines

Metrics

IBM1-morpheme
IBM1-pos4gram
LP
LASIM
UNI
UNI+
USFD
USFD-TL
YiSi-2
YiSi-2_srl

BEER
BERTr
characTER
EED
ESIM
LEPORa
LEPORb
Meteor++_2.0 (syntax)
Meteor++_2.0 (syntax+copy)
PReP
WMDO
YiSi-0
YiSi-1
YiSi-1_srl

sentBLEU
BLEU
NIST
WER
TER
PER
CDER
chrF
chrF+
sacreBLEU-BLEU
sacreBLEU-chrF

Metric

LM log probs., ibm1 lexicon
LM log probs., ibm1 lexicon
contextual word emb., MT log prob.
contextual word embeddings
?
?
?
?
semantic similarity
semantic similarity

char. n-grams, permutation trees
contextual word embeddings
char. edit distance, edit types
char. edit distance, edit types
learned neural representations
surface linguistic features
surface linguistic features
word alignments
word alignments
psuedo-references, paraphrases
word mover distance
semantic similarity
semantic similarity
semantic similarity

n-grams
n-grams
n-grams
Levenshtein distance
edit distance, edit types
edit distance, edit types
edit distance, edit types
character n-grams
character n-grams
n-grams
n-grams

Features

yes
yes
?
?
?
?

yes

yes

Learned?
Papineni et al. (2002)
Doddington (2002)
Leusch et al. (2006)
Snover et al. (2006)
Leusch et al. (2003)
Leusch et al. (2006)
Popović (2015)
Popović (2017)
Post (2018a)
Post (2018a)

−
•
•
•
•
•
•
⊘
⊘
•
•
⊘
⊘
⊘
⊘
⊘
⊘
⊘
⊘
⊘
⊘
⊘
⊘
⊘
⊘
⊘
⊘
⊘
⊘
⊘
⊘
⊘
⊘
⊘
⊘

•
−
−
−
−
−
−
•
•
−
−
•
•
•
•
•
•
•
•
•
•
•
•
•
•
•
•
•
•
•
•
•
•
•
•

Dublin City University, ADAPT (Popovic, 2012)
Dublin City University, ADAPT (Popovic, 2012)
Univ. of Tartu (Yankovskaya et al., 2019)
Univ. of Tartu (Yankovskaya et al., 2019)
?
?
Univ. of Sheffield
Univ. of Sheffield
NRC (Lo, 2019)
NRC (Lo, 2019)

Univ. of Amsterdam, ILCC (Stanojević and Sima’an, 2015)
Univ. of Melbourne (Mathur et al., 2019)
RWTH Aachen Univ. (Wang et al., 2016a)
RWTH Aachen Univ. (Stanchev et al., 2019)
Univ. of Melbourne (Mathur et al., 2019)
Dublin City University, ADAPT (Han et al., 2012, 2013)
Dublin City University, ADAPT (Han et al., 2012, 2013)
Peking University (Guo and Hu, 2019)
Peking University (Guo and Hu, 2019)
Tokyo Metropolitan Univ. (Yoshimura et al., 2019)
Imperial College London (Chow et al., 2019a)
NRC (Lo, 2019)
NRC (Lo, 2019)
NRC (Lo, 2019)

Citation/Participant

Scoring Level
Seg
Sys

http://github.com/chikiulo/YiSi

http://github.com/chikiulo/YiSi

−
−
−
−
?
?
?
?

http://github.com/chikiulo/YiSi

http://github.com/chikiulo/YiSi

http://github.com/chikiulo/YiSi

−

http://github.com/kokeman/PReP

−
−

http://github.com/poethan/LEPOR

http://github.com/poethan/LEPOR

http://github.com/nitikam/mteval-in-context

http://github.com/rwth-i6/ExtendedEditDistance

http://github.com/rwth-i6/CharacTER

http://github.com/nitikam/mteval-in-context

http://github.com/stanojevic/beer

http://github.com/mjpost/sacreBLEU

http://github.com/mjpost/sacreBLEU

http://github.com/m-popovic/chrF

http://github.com/m-popovic/chrF

(mosesdecoder) mert/evaluator

(mosesdecoder) mert/evaluator

(mosesdecoder) mert/evaluator

(mosesdecoder) mert/evaluator

(mosesdecoder) scripts/generic/mteval-v13a.pl

(mosesdecoder) scripts/generic/mteval-v13a.pl

(mosesdecoder) mert/sentence-bleu

Availability

Table 2: Participants of WMT19 Metrics Shared Task. “•” denotes that the metric took part in (some of the language pairs) of the segment- and/or system-level
evaluation. “⊘” indicates that the system-level scores are implied, simply taking arithmetic (macro-)average of segment-level scores. “−” indicates that the metric
didn’t participate the track (Seg/Sys-level). A metric is learned if it is trained on a QE or metric evaluation dataset (i.e. pretraining or parsers don’t count, but
training on WMT 2017 metrics task data does). For the baseline metrics available in the Moses toolkit, paths are relative to http://github.com/moses-smt/
mosesdecoder/.

QE Systems

4 Submitted Metrics

smoothed version of BLEU for scoring
at the segment-level. We used the standard tokenizer script as available in Moses
toolkit for tokenization.

Table 2 lists the participants of the WMT19
Shared Metrics Task, along with their metrics
and links to the source code where available.
We have collected 24 metrics from a total of 13
research groups, with 10 reference-less “metrics” submitted to the joint task “QE as a Metrich” with WMT19 Quality Estimation Task.
The rest of this section provides a brief summary of all the metrics that participated.

chrF and chrF+. The metrics chrF and
chrF+ (Popović, 2015, 2017) are computed using their original Python implementation, see Table 2.
We ran
chrF++.py with the parameters -nw 0 -b
3 to obtain the chrF score and with
-nw 1 -b 3 to obtain the chrF+ score.
Note that chrF intentionally removes all
spaces before matching the n-grams, detokenizing the segments but also concatenating words.10

4.1 BEER
BEER (Stanojević and Sima’an, 2015) is a
trained evaluation metric with a linear model
that combines sub-word feature indicators
(character n-grams) and global word order features (skip bigrams) to achieve a language agnostic and fast to compute evaluation metric.
BEER has participated in previous years of
the evaluation task.

sacreBLEU-BLEU and sacreBLEUchrF. The metrics sacreBLEU-BLEU
and sacreBLEU-chrF (Post, 2018a)
are re-implementation of BLEU and chrF
respectively. We ran sacreBLEU-chrF
with the same parameters as chrF, but
their scores are slightly different. The signature strings produced by sacreBLEU
for BLEU and chrF respectively are
BLEU+case.lc+lang.de-en+numrefs.1+
smooth.exp+tok.intl+version.1.3.6
and
chrF3+case.mixed+lang.de-en
+numchars.6+numrefs.1+space.False+
tok.13a+version.1.3.6.

4.2 BERTr
BERTr (Mathur et al., 2019) uses contextual
word embeddings to compare the MT output
with the reference translation.
The BERTr score of a translation is the
average recall score over all tokens, using a relaxed version of token matching
based on BERT embeddings: namely, computing the maximum cosine similarity between the embedding of a reference token against any token in the MT output. BERTr uses bert_base_uncased embeddings for the to-English language pairs,
and bert_base_multilingual_cased embeddings for all other language pairs.

The baselines serve in system and segmentlevel evaluations as customary: BLEU, TER,
WER, PER, CDER, sacreBLEU-BLEU
and sacreBLEU-chrF for system-level only;
sentBLEU for segment-level only and chrF
for both.
Chinese word segmentation is unfortunately
not supported by the tokenization scripts mentioned above. For scoring Chinese with baseline metrics, we thus pre-processed MT outputs and reference translations with the script
tokenizeChinese.py11 by Shujian Huang,
which separates Chinese characters from each
other and also from non-Chinese parts.

4.3 CharacTER
CharacTER (Wang et al., 2016b,a), identical to the 2016 setup, is a character-level metric inspired by the commonly applied translation edit rate (TER). It is defined as the minimum number of character edits required to adjust a hypothesis, until it completely matches
the reference, normalized by the length of the
hypothesis sentence. CharacTER calculates
the character-level edit distance while performing the shift edit on word level. Unlike
the strict matching criterion in TER, a hypothesis word is considered to match a reference word and could be shifted, if the edit dis-

10
We originally planned to use the chrF implementation which was recently made available in Moses
Scorer but it mishandles Unicode characters for now.
11
http://hdl.handle.net/11346/WMT17-TVXH

67

tance between them is below a threshold value.
The Levenshtein distance between the reference and the shifted hypothesis sequence is
computed on the character level. In addition,
the lengths of hypothesis sequences instead of
reference sequences are used for normalizing
the edit distance, which effectively counters
the issue that shorter translations normally
achieve lower TER.
Similarly to other character-level metrics,
CharacTER is generally applied to nontokenized outputs and references, which also
holds for this year’s submission with one exception. This year tokenization was carried
out for en-ru hypotheses and references before calculating the scores, since this results in
large improvements in terms of correlations.
For other language pairs, no tokenizer was
used for pre-processing.
4.4

4.6 hLEPORb_baseline,
hLEPORa_baseline
The submitted metric hLEPOR_baseline is
a metric based on the factor combination of
length penalty, precision, recall, and position
difference penalty. The weighted harmonic
mean is applied to group the factors together
with tunable weight parameters. The systemlevel score is calculated with the same formula
but with each factor weighted using weight estimated at system-level and not at segmentlevel.
In this submitted baseline version, hLEPOR_baseline was not tuned for each language pair separately but the default weights
were applied across all submitted language
pairs. Further improvements can be achieved
by tuning the weights according to the development data, adding morphological information and applying n-gram factor scores into
it (e.g. part-of-speech, n-gram precision and
n-gram recall that were added into LEPOR
in WMT13.). The basic model factors and
further development with parameters setting
were described in the paper (Han et al., 2012)
and (Han et al., 2013).
For sentence-level score, only hLEPORa_baseline was submitted with scores
calculated as the weighted harmonic mean
of all the designed factors using default
parameters.
For
system-level
score,
both
hLEPORa_baseline
and
hLEPORb_baseline were submitted, where
hLEPORa_baseline is the the average
score of all sentence-level scores, and hLEPORb_baseline is calculated via the same
sentence-level hLEPOR equation but replacing each factor value with its system-level
counterpart.

EED

EED (Stanchev et al., 2019) is a characterbased metric, which builds upon CDER. It
is defined as the minimum number of operations of an extension to the conventional edit
distance containing a “jump” operation. The
edit distance operations (insertions, deletions
and substitutions) are performed at the character level and jumps are performed when a
blank space is reached. Furthermore, the coverage of multiple characters in the hypothesis
is penalised by the introduction of a coverage
penalty. The sum of the length of the reference and the coverage penalty is used as the
normalisation term.
4.5

ESIM

Enhanced Sequential Inference Model (ESIM;
Chen et al., 2017; Mathur et al., 2019) is a
neural model proposed for Natural Language
Inference that has been adapted for MT evaluation. It uses cross-sentence attention and sentence matching heuristics to generate a representation of the translation and the reference,
which is fed to a feedforward regressor. The
metric is trained on singly-annotated Direct
Assessment data that has been collected for
evaluating WMT systems: all WMT 2018 toEnglish data for the to-English language pairs,
and all WMT 2018 data for all other language
pairs.

4.7 Meteor++_2.0 (syntax),
Meteor++_2.0 (syntax+copy)
Meteor++ 2.0 (Guo and Hu, 2019) is
a metric based on Meteor (Denkowski and
Lavie, 2014) that takes syntactic-level paraphrase knowledge into consideration, where
paraphrases may sometimes be skip-grams.
i.e. (protect...from, protect...against). As
the original Meteor-based metrics only pay
attention to consecutive string matching,
68

they perform badly when reference-hypothesis
pairs contain skip n-gram paraphrases. Meteor++ 2.0 extracts the knowledge from the
Paraphrase Database (PPDB; Bannard and
Callison-Burch, 2005) and integrates it into
Meteor-based metrics.
4.8

aggregating the idf-weighted lexical semantic
similarities based on the contextual embeddings extracted from BERT and optionally incorporating shallow semantic structures (denoted as YiSi-1_srl).
YiSi-0 is the degenerate version of YiSi-1
that is ready-to-deploy to any language. It
uses longest common character substring to
measure the lexical similarity.
YiSi-2 is the bilingual, reference-less version
for MT quality estimation, which uses the contextual embeddings extracted from BERT to
evaluate the crosslingual lexical semantic similarity between the input and MT output. Like
YiSi-1, YiSi-2 can exploit shallow semantic
structures as well (denoted as YiSi-2_srl).

PReP

PReP (Yoshimura et al., 2019) is a method for
filtering pseudo-references to achieve a good
match with a gold reference.
At the beginning, the source sentence is
translated with some off-the-shelf MT systems to create a set of pseudo-references.
(Here the MT systems were Google Translate
and Microsoft Bing Translator.) The pseudoreferences are then filtered using BERT (Devlin et al., 2019) fine-tuned on the MPRC
corpus (Dolan and Brockett, 2005), estimating the probability of the paraphrase between
gold reference and pseudo-references. Thanks
to the high quality of the underlying MT systems, a large portion of their outputs is indeed
considered as a valid paraphrase.
The final metric score is calculated simply with SentBLEU with these multiple references.
4.9

4.11 QE Systems
In addition to the submitted standard metrics,
10 quality estimation systems were submitted
to the “QE as a Metric” track. The submitted
QE systems are evaluated in the same settings
as metrics to facilitate comparison. Their descriptions can be found in the Findings of the
WMT 2019 Shared Task on Quality Estimation (Fonseca et al., 2019).

5 Results

WMDO

We discuss system-level results for news task
systems in Section 5.1. The segment-level results are in Section 5.2.

WMDO (Chow et al., 2019b) is a metric based
on distance between distributions in the semantic vector space. Matching in the semantic space has been investigated for translation
evaluation, but the constraints of a translation’s word order have not been fully explored.
Building on the Word Mover’s Distance metric
and various word embeddings, WMDO introduces a fragmentation penalty to account for
fluency of a translation. This word order extension is shown to perform better than standard WMD, with promising results against
other types of metrics.
4.10

5.1 System-Level Evaluation
As in previous years, we employ the Pearson
correlation (r) as the main evaluation measure
for system-level metrics. The Pearson correlation is as follows:
∑n
r = √∑

i=1 (Hi − H)(Mi − M )

n
2
i=1 (Hi − H)

√∑

(1)

n
2
i=1 (Mi − M )

where Hi are human assessment scores of all
systems in a given translation direction, Mi
are the corresponding scores as predicted by
a given metric. H and M are their means,
respectively.
Since some metrics, such as BLEU, aim to
achieve a strong positive correlation with human assessment, while error metrics, such as
TER, aim for a strong negative correlation we
compare metrics via the absolute value |r| of a

YiSi-0, YiSi-1, YiSi-1_srl, YiSi-2,
YiSi-2_srl

YiSi (Lo, 2019) is a unified semantic MT quality evaluation and estimation metric for languages with different levels of available resources.
YiSi-1 is a MT evaluation metric that measures the semantic similarity between a machine translation and human references by
69

de-en

fi-en

gu-en

kk-en

lt-en

ru-en

zh-en

n

16

12

11

11

11

14

15

Correlation

|r|

|r|

|r|

|r|

|r|

|r|

|r|

0.906
0.926
0.849
0.890
0.898
0.917
0.916
0.903
0.941
−
−
0.887
0.896
0.813
0.883
0.575
0.813
0.910
0.874
0.863
0.872
0.902
0.949
0.950

0.993
0.984
0.982
0.988
0.990
0.992
0.992
0.994
0.971
−
−
0.995
0.995
0.986
0.991
0.614
0.985
0.990
0.984
0.983
0.987
0.993
0.989
0.989

0.952
0.938
0.834
0.876
0.922
0.955
0.947
0.976
0.885
−
−
0.909
0.900
0.930
0.910
0.773
0.834
0.952
0.890
0.861
0.983
0.993
0.924
0.918

0.986
0.990
0.946
0.967
0.953
0.978
0.976
0.980
0.986
0.975
0.975
0.974
0.971
0.942
0.737
0.776
0.946
0.969
0.799
0.793
0.998
0.991
0.994
0.994

0.947
0.948
0.961
0.975
0.955
0.940
0.940
0.929
0.989
−
0.906
0.928
0.927
0.944
0.947
0.494
0.955
0.935
0.960
0.961
0.900
0.927
0.981
0.983

0.915
0.971
0.879
0.892
0.923
0.945
0.945
0.950
0.968
−
−
0.950
0.952
0.925
0.922
0.782
0.873
0.919
0.917
0.911
0.942
0.958
0.979
0.978

0.942
0.974
0.899
0.917
0.943
0.956
0.956
0.949
0.988
0.947
0.947
0.948
0.952
0.921
0.952
0.592
0.903
0.955
0.840
0.820
0.943
0.937
0.979
0.977

0.345
0.740
−
0.339
−
−
0.247
−
−
0.474
−
−
0.846
0.930
−
0.850
0.924
−
0.796
0.642
0.566
0.804
−
−
newstest2019

−
−
−
−
−
−
0.324
−

0.487
−
−
−
−
−
0.442
−

−
−
0.310
0.488
0.805
0.808
0.339
−

−
−
−
−
−
−
0.940
0.947

BEER
BERTr
BLEU
CDER
CharacTER
chrF
chrF+
EED
ESIM
hLEPORa_baseline
hLEPORb_baseline
Meteor++_2.0(syntax)
Meteor++_2.0(syntax+copy)
NIST
PER
PReP
sacreBLEU.BLEU
sacreBLEU.chrF
TER
WER
WMDO
YiSi-0
YiSi-1
YiSi-1_srl
QE as a Metric:
ibm1-morpheme
ibm1-pos4gram
LASIM
LP
UNI
UNI+
YiSi-2
YiSi-2_srl

Table 3: Absolute Pearson correlation of to-English system-level metrics with DA human assessment in
newstest2019; correlations of metrics not significantly outperformed by any other for that language pair
are highlighted in bold.

70

en-cs

en-de

en-fi

en-gu

en-kk

en-lt

en-ru

en-zh

n

11

22

12

11

11

12

12

12

Correlation

|r|

|r|

|r|

|r|

|r|

|r|

|r|

|r|

BEER
BLEU
CDER
CharacTER
chrF
chrF+
EED
ESIM
hLEPORa_baseline
hLEPORb_baseline
NIST
PER
sacreBLEU.BLEU
sacreBLEU.chrF
TER
WER
YiSi-0
YiSi-1
YiSi-1_srl

0.990
0.897
0.985
0.994
0.990
0.991
0.993
−
−
−
0.896
0.976
0.994
0.983
0.980
0.982
0.992
0.962
−

0.983
0.921
0.973
0.986
0.979
0.981
0.985
0.991
−
−
0.321
0.970
0.969
0.976
0.969
0.966
0.985
0.991
0.991

0.989
0.969
0.978
0.968
0.986
0.986
0.987
0.957
−
−
0.971
0.982
0.966
0.980
0.981
0.980
0.987
0.971
−

0.829
0.737
0.840
0.910
0.841
0.848
0.897
−
0.841
0.841
0.786
0.839
0.736
0.841
0.865
0.861
0.863
0.909
−

0.971
0.852
0.927
0.936
0.972
0.974
0.979
0.980
0.968
0.968
0.930
0.921
0.852
0.967
0.940
0.939
0.974
0.985
−

0.982
0.989
0.985
0.954
0.981
0.982
0.975
0.989
−
0.980
0.993
0.985
0.986
0.966
0.994
0.991
0.974
0.963
−

0.977
0.986
0.993
0.985
0.943
0.950
0.967
0.989
−
−
0.988
0.981
0.977
0.985
0.995
0.994
0.953
0.992
−

0.803
0.901
0.905
0.862
0.880
0.879
0.856
0.931
−
−
0.884
0.895
0.801
0.796
0.856
0.875
0.861
0.951
0.948

QE as a Metric:
ibm1-morpheme
ibm1-pos4gram
LASIM
LP
UNI
UNI+
USFD
USFD-TL
YiSi-2
YiSi-2_srl

0.871
−
−
−
0.028
−
−
−
0.324
−

0.870
0.393
0.871
0.569
0.841
−
0.224
0.091
0.924
0.936

0.084
−
−
−
−
−
−
−
0.907
−
−
−
−
−
−
−
0.696
0.314
−
−
newstest2019

−
−
−
−
−
−
−
−
0.339
−

0.810
−
−
−
−
−
−
−
0.055
−

−
−
0.823
0.661
0.919
0.918
0.857
0.771
0.766
−

−
−
−
−
−
−
−
−
0.097
0.118

Table 4: Absolute Pearson correlation of out-of-English system-level metrics with DA human assessment
in newstest2019; correlations of metrics not significantly outperformed by any other for that language
pair are highlighted in bold.

71

fi-en

gu-en
Meteor.._2.0.syntax.copy.
Meteor.._2.0.syntax.
EED
BEER
YiSi.0
chrF.
chrF
PER
CharacTER
sacreBLEU.chrF
YiSi.1_srl
YiSi.1
CDER
WMDO
NIST
sacreBLEU.BLEU
TER
BERTr
WER
BLEU
ESIM
UNI
UNI.
ibm1.morpheme
YiSi.2
PReP

kk-en

lt-en

ru-en

en-cs

en-de

ESIM
YiSi.1
YiSi.1_srl
CharacTER
EED
YiSi.0
BEER
chrF.
chrF
sacreBLEU.chrF
CDER
PER
sacreBLEU.BLEU
TER
WER
YiSi.2_srl
YiSi.2
BLEU
LASIM
ibm1.morpheme
UNI
LP.1
ibm1.pos4gram
NIST
USFD
USFD.TL

en-gu

BEER
EED
YiSi.0
chrF
chrF.
PER
TER
sacreBLEU.chrF
WER
CDER
YiSi.1
NIST
BLEU
CharacTER
sacreBLEU.BLEU
ESIM
UNI
YiSi.2
ibm1.morpheme

en-kk

CharacTER
YiSi.1
EED
TER
YiSi.0
WER
chrF.
sacreBLEU.chrF
chrF
hLEPORa_baseline
hLEPORb_baseline
CDER
PER
BEER
NIST
BLEU
sacreBLEU.BLEU
YiSi.2

BEER
EED
YiSi.0
chrF
chrF.
PER
TER
sacreBLEU.chrF
WER
CDER
YiSi.1
NIST
BLEU
CharacTER
sacreBLEU.BLEU
ESIM
UNI
YiSi.2
ibm1.morpheme

en-lt

YiSi.1
ESIM
EED
chrF.
YiSi.0
chrF
BEER
hLEPORa_baseline
hLEPORb_baseline
sacreBLEU.chrF
TER
WER
CharacTER
NIST
CDER
PER
sacreBLEU.BLEU
BLEU
YiSi.2

CharacTER
YiSi.1
EED
TER
YiSi.0
WER
chrF.
sacreBLEU.chrF
chrF
hLEPORa_baseline
hLEPORb_baseline
CDER
PER
BEER
NIST
BLEU
sacreBLEU.BLEU
YiSi.2
YiSi.1
ESIM
EED
chrF.
YiSi.0
chrF
BEER
hLEPORa_baseline
hLEPORb_baseline
sacreBLEU.chrF
TER
WER
CharacTER
NIST
CDER
PER
sacreBLEU.BLEU
BLEU
YiSi.2

en-fi

ESIM
YiSi.1
YiSi.1_srl
CharacTER
EED
YiSi.0
BEER
chrF.
chrF
sacreBLEU.chrF
CDER
PER
sacreBLEU.BLEU
TER
WER
YiSi.2_srl
YiSi.2
BLEU
LASIM
ibm1.morpheme
UNI
LP.1
ibm1.pos4gram
NIST
USFD
USFD.TL

sacreBLEU.BLEU
CharacTER
EED
YiSi.0
chrF.
BEER
chrF
CDER
sacreBLEU.chrF
WER
TER
PER
YiSi.1
BLEU
NIST
ibm1.morpheme
YiSi.2
UNI
sacreBLEU.BLEU
CharacTER
EED
YiSi.0
chrF.
BEER
chrF
CDER
sacreBLEU.chrF
WER
TER
PER
YiSi.1
BLEU
NIST
ibm1.morpheme
YiSi.2
UNI

ESIM
YiSi.1
YiSi.1_srl
BERTr
chrF.
chrF
sacreBLEU.chrF
PER
Meteor.._2.0.syntax.copy.
EED
Meteor.._2.0.syntax.
hLEPORb_baseline
hLEPORa_baseline
YiSi.2_srl
WMDO
CharacTER
BEER
YiSi.2
YiSi.0
NIST
CDER
sacreBLEU.BLEU
BLEU
TER
WER
PReP

ESIM
YiSi.1
YiSi.1_srl
BERTr
chrF.
chrF
sacreBLEU.chrF
PER
Meteor.._2.0.syntax.copy.
EED
Meteor.._2.0.syntax.
hLEPORb_baseline
hLEPORa_baseline
YiSi.2_srl
WMDO
CharacTER
BEER
YiSi.2
YiSi.0
NIST
CDER
sacreBLEU.BLEU
BLEU
TER
WER
PReP

en-ru

en-zh
TER
WER
CDER
YiSi.1
ESIM
NIST
BLEU
CharacTER
sacreBLEU.chrF
PER
sacreBLEU.BLEU
BEER
EED
YiSi.0
chrF.
chrF
UNI
UNI.
USFD
LASIM
USFD.TL
YiSi.2
LP.1

TER
WER
CDER
YiSi.1
ESIM
NIST
BLEU
CharacTER
sacreBLEU.chrF
PER
sacreBLEU.BLEU
BEER
EED
YiSi.0
chrF.
chrF
UNI
UNI.
USFD
LASIM
USFD.TL
YiSi.2
LP.1

TER
NIST
WER
ESIM
BLEU
sacreBLEU.BLEU
CDER
PER
BEER
chrF.
chrF
hLEPORb_baseline
EED
YiSi.0
sacreBLEU.chrF
YiSi.1
CharacTER
ibm1.morpheme
YiSi.2
TER
NIST
WER
ESIM
BLEU
sacreBLEU.BLEU
CDER
PER
BEER
chrF.
chrF
hLEPORb_baseline
EED
YiSi.0
sacreBLEU.chrF
YiSi.1
CharacTER
ibm1.morpheme
YiSi.2

YiSi.1
YiSi.1_srl
BERTr
ESIM
YiSi.0
Meteor.._2.0.syntax.copy.
Meteor.._2.0.syntax.
EED
chrF
chrF.
WMDO
NIST
CharacTER
PER
sacreBLEU.chrF
TER
BEER
WER
CDER
BLEU
sacreBLEU.BLEU
UNI.
UNI
PReP
LP.1
YiSi.2
LASIM

WMDO
YiSi.1
YiSi.1_srl
YiSi.0
BERTr
ESIM
BEER
EED
chrF
chrF.
hLEPORa_baseline
hLEPORb_baseline
Meteor.._2.0.syntax.
Meteor.._2.0.syntax.copy.
sacreBLEU.chrF
CDER
CharacTER
BLEU
sacreBLEU.BLEU
NIST
TER
WER
PReP
PER
YiSi.2

zh-en

YiSi.1
YiSi.1_srl
BERTr
ESIM
YiSi.0
Meteor.._2.0.syntax.copy.
Meteor.._2.0.syntax.
EED
chrF
chrF.
WMDO
NIST
CharacTER
PER
sacreBLEU.chrF
TER
BEER
WER
CDER
BLEU
sacreBLEU.BLEU
UNI.
UNI
PReP
LP.1
YiSi.2
LASIM

ESIM
YiSi.1_srl
YiSi.1
CDER
BLEU
WER
TER
sacreBLEU.BLEU
CharacTER
BERTr
PER
BEER
NIST
chrF.
chrF
sacreBLEU.chrF
EED
Meteor.._2.0.syntax.
Meteor.._2.0.syntax.copy.
YiSi.0
hLEPORb_baseline
WMDO
PReP
ibm1.morpheme
YiSi.2
ESIM
YiSi.1_srl
YiSi.1
CDER
BLEU
WER
TER
sacreBLEU.BLEU
CharacTER
BERTr
PER
BEER
NIST
chrF.
chrF
sacreBLEU.chrF
EED
Meteor.._2.0.syntax.
Meteor.._2.0.syntax.copy.
YiSi.0
hLEPORb_baseline
WMDO
PReP
ibm1.morpheme
YiSi.2

WMDO
YiSi.1
YiSi.1_srl
YiSi.0
BERTr
ESIM
BEER
EED
chrF
chrF.
hLEPORa_baseline
hLEPORb_baseline
Meteor.._2.0.syntax.
Meteor.._2.0.syntax.copy.
sacreBLEU.chrF
CDER
CharacTER
BLEU
sacreBLEU.BLEU
NIST
TER
WER
PReP
PER
YiSi.2

YiSi.0
WMDO
EED
chrF
sacreBLEU.chrF
BEER
chrF.
BERTr
NIST
YiSi.1
CharacTER
YiSi.1_srl
PER
Meteor.._2.0.syntax.
Meteor.._2.0.syntax.copy.
TER
ESIM
CDER
WER
BLEU
sacreBLEU.BLEU
PReP
YiSi.2
YiSi.0
WMDO
EED
chrF
sacreBLEU.chrF
BEER
chrF.
BERTr
NIST
YiSi.1
CharacTER
YiSi.1_srl
PER
Meteor.._2.0.syntax.
Meteor.._2.0.syntax.copy.
TER
ESIM
CDER
WER
BLEU
sacreBLEU.BLEU
PReP
YiSi.2

Meteor.._2.0.syntax.copy.
Meteor.._2.0.syntax.
EED
BEER
YiSi.0
chrF.
chrF
PER
CharacTER
sacreBLEU.chrF
YiSi.1_srl
YiSi.1
CDER
WMDO
NIST
sacreBLEU.BLEU
TER
BERTr
WER
BLEU
ESIM
UNI
UNI.
ibm1.morpheme
YiSi.2
PReP

YiSi.1_srl
YiSi.1
ESIM
BERTr
chrF
chrF.
sacreBLEU.chrF
BEER
EED
YiSi.0
CharacTER
Meteor.._2.0.syntax.copy.
CDER
Meteor.._2.0.syntax.
PER
TER
WMDO
WER
UNI.
BLEU
UNI
sacreBLEU.BLEU
NIST
YiSi.2_srl
YiSi.2
PReP
LP.1
ibm1.morpheme
ibm1.pos4gram
LASIM

YiSi.1_srl
YiSi.1
ESIM
BERTr
chrF
chrF.
sacreBLEU.chrF
BEER
EED
YiSi.0
CharacTER
Meteor.._2.0.syntax.copy.
CDER
Meteor.._2.0.syntax.
PER
TER
WMDO
WER
UNI.
BLEU
UNI
sacreBLEU.BLEU
NIST
YiSi.2_srl
YiSi.2
PReP
LP.1
ibm1.morpheme
ibm1.pos4gram
LASIM

YiSi.1
YiSi.1_srl
ESIM
CDER
BLEU
PER
NIST
chrF
chrF.
WER
CharacTER
YiSi.0
EED
TER
BEER
sacreBLEU.BLEU
sacreBLEU.chrF
YiSi.2_srl
YiSi.2
YiSi.1
YiSi.1_srl
ESIM
CDER
BLEU
PER
NIST
chrF
chrF.
WER
CharacTER
YiSi.0
EED
TER
BEER
sacreBLEU.BLEU
sacreBLEU.chrF
YiSi.2_srl
YiSi.2

de-en

Figure 1: System-level metric significance test results for DA human assessment for into English and
out-of English language pairs (newstest2019): Green cells denote a statistically significant increase in
correlation with human assessment for the metric in a given row over the metric in a given column
according to Williams test.

72

given metric’s correlation with human assessment.
5.1.1

an adaptation of the conventional Kendall’s
Tau coefficient. Since we do not have a total order ranking of all translations, it is not
possible to apply conventional Kendall’s Tau
(Graham et al., 2015).
Our Kendall’s Tau-like formulation, τ , is as
follows:

System-Level Results

Tables 3, 4 and 5 provide the system-level correlations of metrics evaluating translation of
newstest2019. The underlying texts are part
of the WMT19 News Translation test set (newstest2019) and the underlying MT systems are
all MT systems participating in the WMT19
News Translation Task.
As recommended by Graham and Baldwin (2014), we employ Williams significance
test (Williams, 1959) to identify differences
in correlation that are statistically significant.
Williams test is a test of significance of a difference in dependent correlations and therefore suitable for evaluation of metrics. Correlations not significantly outperformed by any
other metric for the given language pair are
highlighted in bold in Tables 3, 4 and 5.
Since pairwise comparisons of metrics may
be also of interest, e.g. to learn which metrics
significantly outperform the most widely employed metric BLEU, we include significance
test results for every competing pair of metrics
including our baseline metrics in Figure 1 and
Figure 2.
This year, the increased number of systems
participating in the news tasks has provided a
larger sample of system scores for testing metrics. Since we already have sufficiently conclusive results on genuine MT systems, we do
not need to generate hybrid system results as
in Graham and Liu (2016) and past metrics
tasks.
5.2

τ=

|Concordant| − |Discordant|
|Concordant| + |Discordant|

(2)

Human

where Concordant is the set of all human comparisons for which a given metric suggests the
same order and Discordant is the set of all
human comparisons for which a given metric
disagrees. The formula is not specific with respect to ties, i.e. cases where the annotation
says that the two outputs are equally good.
The way in which ties (both in human and
metric judgement) were incorporated in computing Kendall τ has changed across the years
of WMT Metrics Tasks. Here we adopt the
version used in WMT17 daRR evaluation.
For a detailed discussion on other options, see
also Macháček and Bojar (2014).
Whether or not a given comparison of a pair
of distinct translations of the same source input, s1 and s2 , is counted as a concordant
(Conc) or disconcordant (Disc) pair is defined
by the following matrix:

s1 < s2
s1 = s2
s1 > s2

s1 < s2
Conc
−
Disc

Metric
s1 = s2
Disc
−
Disc

s1 > s2
Disc
−
Conc

In the notation of Macháček and Bojar
(2014), this corresponds to the setup used in
WMT12 (with a different underlying method
of manual judgements, RR):

Segment-Level Evaluation

Segment-level evaluation relies on the manual judgements collected in the News Translation Task evaluation. This year, again we
were unable to follow the methodology outlined in Graham et al. (2015) for evaluation of
segment-level metrics because the sampling of
sentences did not provide sufficient number of
assessments of the same segment. We therefore convert pairs of DA scores for competing translations to daRR better/worse preferences as described in Section 2.3.2.
We measure the quality of metrics’ segmentlevel scores against the daRR golden truth using a Kendall’s Tau-like formulation, which is

Human

WMT12
<
=
>

<
1
X
-1

Metric
= >
-1 -1
X X
-1 1

The key differences between the evaluation
used in WMT14–WMT16 and evaluation used
in WMT17–WMT19 were (1) the move from
RR to daRR and (2) the treatment of ties. In
the years 2014-2016, ties in metrics scores were
not penalized. With the move to daRR, where
the quality of the two candidate translations
73

de-cs

de-fr

fr-de

n

11

11

10

Correlation

|r|

|r|

|r|

0.978
0.941
0.864
0.965
0.974
0.972
0.982
0.980
0.941
0.959
0.954
0.875
0.869
0.975
0.890
0.872
0.978
0.973
−

0.941
0.891
0.949
0.928
0.931
0.936
0.940
0.950
0.814
0.814
0.916
0.857
0.891
0.952
0.956
0.956
0.952
0.969
−

0.848
0.864
0.852
0.849
0.864
0.848
0.851
0.942
−
−
0.862
0.899
0.869
0.882
0.895
0.894
0.820
0.908
0.912

0.355
−
0.606
newstest2019

0.509
0.085
0.721

0.625
0.478
0.530

BEER
BLEU
CDER
CharacTER
chrF
chrF+
EED
ESIM
hLEPORa_baseline
hLEPORb_baseline
NIST
PER
sacreBLEU-BLEU
sacreBLEU-chrF
TER
WER
YiSi-0
YiSi-1
YiSi-1_srl
QE as a Metric:
ibm1-morpheme
ibm1-pos4gram
YiSi-2

Table 5: Absolute Pearson correlation of system-level metrics for language pairs not involving English
with DA human assessment in newstest2019; correlations of metrics not significantly outperformed by
any other for that language pair are highlighted in bold.

de-fr

YiSi.1
WER
TER
YiSi.0
sacreBLEU.chrF
ESIM
CDER
BEER
EED
chrF.
chrF
CharacTER
NIST
BLEU
sacreBLEU.BLEU
PER
hLEPORb_baseline
hLEPORa_baseline
YiSi.2
ibm1.morpheme
ibm1.pos4gram

EED
ESIM
YiSi.0
BEER
sacreBLEU.chrF
chrF
YiSi.1
chrF.
CharacTER
hLEPORb_baseline
NIST
BLEU
hLEPORa_baseline
TER
PER
WER
sacreBLEU.BLEU
CDER
YiSi.2
ibm1.morpheme

fr-de
YiSi.1
WER
TER
YiSi.0
sacreBLEU.chrF
ESIM
CDER
BEER
EED
chrF.
chrF
CharacTER
NIST
BLEU
sacreBLEU.BLEU
PER
hLEPORb_baseline
hLEPORa_baseline
YiSi.2
ibm1.morpheme
ibm1.pos4gram

EED
ESIM
YiSi.0
BEER
sacreBLEU.chrF
chrF
YiSi.1
chrF.
CharacTER
hLEPORb_baseline
NIST
BLEU
hLEPORa_baseline
TER
PER
WER
sacreBLEU.BLEU
CDER
YiSi.2
ibm1.morpheme

ESIM
YiSi.1_srl
YiSi.1
PER
TER
WER
sacreBLEU.chrF
sacreBLEU.BLEU
chrF
BLEU
NIST
CDER
EED
CharacTER
BEER
chrF.
YiSi.0
ibm1.morpheme
YiSi.2
ibm1.pos4gram
ESIM
YiSi.1_srl
YiSi.1
PER
TER
WER
sacreBLEU.chrF
sacreBLEU.BLEU
chrF
BLEU
NIST
CDER
EED
CharacTER
BEER
chrF.
YiSi.0
ibm1.morpheme
YiSi.2
ibm1.pos4gram

de-cs

Figure 2: System-level metric significance test results for DA human assessment in newstest2019 for
German to Czech, German to French and French to German; green cells denote a statistically significant
increase in correlation with human assessment for the metric in a given row over the metric in a given
column according to Williams test.

74

de-en

fi-en

gu-en

kk-en

lt-en

ru-en

zh-en

Human Evaluation
n

daRR
85,365

daRR
38,307

daRR
31,139

daRR
27,094

daRR
21,862

daRR
46,172

daRR
31,070

BEER
BERTr
CharacTER
chrF
chrF+
EED
ESIM
hLEPORa_baseline
Meteor++_2.0(syntax)
Meteor++_2.0(syntax+copy)
PReP
sentBLEU
WMDO
YiSi-0
YiSi-1
YiSi-1_srl

0.128
0.142
0.101
0.122
0.125
0.120
0.167
−
0.084
0.094
0.030
0.056
0.096
0.117
0.164
0.199

0.283
0.331
0.253
0.286
0.289
0.281
0.337
−
0.274
0.273
0.197
0.233
0.281
0.271
0.347
0.346

0.260
0.291
0.190
0.256
0.257
0.264
0.303
−
0.237
0.244
0.192
0.188
0.260
0.263
0.312
0.306

0.421
0.421
0.340
0.389
0.394
0.392
0.435
0.372
0.395
0.402
0.386
0.377
0.420
0.402
0.440
0.442

0.315
0.353
0.254
0.301
0.303
0.298
0.359
−
0.291
0.287
0.193
0.262
0.300
0.289
0.376
0.380

0.189
0.195
0.155
0.180
0.182
0.176
0.201
−
0.156
0.163
0.124
0.125
0.162
0.178
0.217
0.222

0.371
0.399
0.337
0.371
0.374
0.376
0.396
0.339
0.370
0.367
0.267
0.323
0.362
0.355
0.426
0.431

−0.074
0.009
−
−0.153
−
−
−0.024
−
−
−0.096
−
−
0.022
0.202
−
0.015
0.211
−
0.068
0.126 −0.001
0.068
−
−
newstest2019

−
−
−
−
−
−
0.096
−

0.069
−
−
−
−
−
0.075
−

−
−
0.022
−0.035
0.084
0.089
0.053
−

−
−
−
−
−
−
0.253
0.246

QE as a Metric:
ibm1-morpheme
ibm1-pos4gram
LASIM
LP
UNI
UNI+
YiSi-2
YiSi-2_srl

Table 6: Segment-level metric results for to-English language pairs in newstest2019: absolute Kendall’s
Tau formulation of segment-level metric scores with DA scores; correlations of metrics not significantly
outperformed by any other for that language pair are highlighted in bold.

75

en-cs

en-de

en-fi

en-gu

en-kk

en-lt

en-ru

en-zh

Human Evaluation
n

daRR
27,178

daRR
99,840

daRR
31,820

daRR
11,355

daRR
18,172

daRR
17,401

daRR
24,334

daRR
18,658

BEER
CharacTER
chrF
chrF+
EED
ESIM
hLEPORa_baseline
sentBLEU
YiSi-0
YiSi-1
YiSi-1_srl

0.443
0.349
0.455
0.458
0.431
−
−
0.367
0.406
0.475
−

0.316
0.264
0.326
0.327
0.315
0.329
−
0.248
0.304
0.351
0.368

0.514
0.404
0.514
0.514
0.508
0.511
−
0.396
0.483
0.537
−

0.537
0.500
0.534
0.538
0.568
−
0.463
0.465
0.539
0.551
−

0.516
0.351
0.479
0.491
0.518
0.510
0.390
0.392
0.494
0.546
−

0.441
0.311
0.446
0.448
0.425
0.428
−
0.334
0.402
0.470
−

0.542
0.432
0.539
0.543
0.546
0.572
−
0.469
0.535
0.585
−

0.232
0.094
0.301
0.296
0.257
0.339
−
0.270
0.266
0.355
0.361

QE as a Metric:
ibm1-morpheme
ibm1-pos4gram
LASIM
LP
UNI
UNI+
USFD
USFD-TL
YiSi-2
YiSi-2_srl

−0.135
−
−
−
0.060
−
−
−
0.069
−

−0.003
−0.123
0.147
−0.119
0.129
−
−0.029
−0.037
0.212
0.236

−0.005
−
−
−
−
−
−
−
0.351
−
−
−
−
−
−
−
0.239
0.147
−
−
newstest2019

−
−
−
−
−
−
−
−
0.187
−

−0.165
−
−
−
−
−
−
−
0.003
−

−
−
−0.24
−0.158
0.226
0.222
0.136
0.191
−0.155
−

−
−
−
−
−
−
−
−
0.044
0.034

Table 7: Segment-level metric results for out-of-English language pairs in newstest2019: absolute
Kendall’s Tau formulation of segment-level metric scores with DA scores; correlations of metrics not
significantly outperformed by any other for that language pair are highlighted in bold.

de-cs

de-fr

fr-de

Human Evaluation
n

daRR
35,793

daRR
4,862

daRR
1,369

BEER
CharacTER
chrF
chrF+
EED
ESIM
hLEPORa_baseline
sentBLEU
YiSi-0
YiSi-1
YiSi-1_srl

0.337
0.232
0.326
0.326
0.345
0.331
0.207
0.203
0.331
0.376
−

0.293
0.251
0.284
0.284
0.301
0.290
0.239
0.235
0.296
0.349
−

0.265
0.224
0.275
0.278
0.267
0.289
−
0.179
0.277
0.310
0.299

0.048
−0.013
−
−0.074
0.199
0.186
newstest2019

−0.053
−0.097
0.066

QE as a Metric:
ibm1-morpheme
ibm1-pos4gram
YiSi-2

is deemed substantially different and no ties
in human judgements arise, it makes sense to
penalize ties in metrics’ predictions in order to
promote discerning metrics.
Note that the penalization of ties makes our
evaluation asymmetric, dependent on whether
the metric predicted the tie for a pair where
humans predicted <, or >. It is now important to interpret the meaning of the comparison identically for humans and metrics. For
error metrics, we thus reverse the sign of the
metric score prior to the comparison with human scores: higher scores have to indicate better translation quality. In WMT19, the original authors did this for CharacTER.
To summarize, the WMT19 Metrics Task
for segment-level evaluation:
• ensures that error metrics are first converted to the same orientation as the human judgements, i.e. higher score indicating higher translation quality,

Table 8: Segment-level metric results for language
pairs not involving English in newstest2019: absolute Kendall’s Tau formulation of segment-level
metric scores with DA scores; correlations of metrics not significantly outperformed by any other for
that language pair are highlighted in bold.

• excludes all human ties (this is already
implied by the construction of daRR
from DA judgements),
76

de-en

fi-en

gu-en

YiSi−1_srl
ESIM
YiSi−1
BERTr
BEER
chrF+
chrF
EED
YiSi−0
CharacTER
WMDO
Meteor++_2.0(syntax+copy)
Meteor++_2.0(syntax)
YiSi−2
YiSi−2_srl
sentBLEU
PReP
UNI
UNI+
LASIM
ibm1−morpheme
LP
ibm1−pos4gram

kk-en

lt-en

ru-en

YiSi.1_srl
YiSi.1
ESIM
BERTr
BEER
chrF.
chrF
YiSi.0
EED
Meteor.._2.0.syntax.copy.
WMDO
Meteor.._2.0.syntax.
CharacTER
sentBLEU
PReP
UNI.
UNI
YiSi.2
LASIM
LP

en-cs

en-de

YiSi−1_srl
YiSi−1
BERTr
ESIM
EED
chrF+
BEER
chrF
Meteor++_2.0(syntax)
Meteor++_2.0(syntax+copy)
WMDO
YiSi−0
hLEPORa_baseline
CharacTER
sentBLEU
PReP
YiSi−2
YiSi−2_srl

chrF+
chrF
BEER
EED
YiSi−0
sentBLEU
CharacTER
YiSi−2
UNI

en-gu
EED

YiSi−1

chrF+

YiSi−1

EED

BEER

YiSi−0

BEER

YiSi.2

CharacTER

hLEPORa_baseline

chrF

chrF.

sentBLEU

ESIM

YiSi.0

BEER

BEER
CharacTER
YiSi−2

YiSi.2_srl

YiSi.2

BEER

YiSi−2_srl
CharacTER

YiSi.1
ESIM
EED
chrF.
BEER
chrF
YiSi.0
sentBLEU
CharacTER
UNI
UNI.
USFD.TL
USFD
YiSi.2
LP
LASIM

ibm1.morpheme

YiSi.2

sentBLEU

ibm1−morpheme

EED

EED

YiSi−2

YiSi−0

YiSi.0

CharacTER

sentBLEU

sentBLEU

sentBLEU

chrF+

chrF.

YiSi−0

chrF

chrF

EED

ESIM

ESIM

ESIM

YiSi−1

YiSi.1

BEER

YiSi−1_srl

YiSi.1_srl

chrF

CharacTER

en-zh
YiSi−1
ESIM
EED
chrF+
BEER
chrF
YiSi−0
sentBLEU
CharacTER
UNI
UNI+
USFD−TL
USFD
YiSi−2
LP
LASIM

chrF+

EED

EED

en-ru
YiSi−1

YiSi.0

sentBLEU

YiSi.1

YiSi.2

sentBLEU

hLEPORa_baseline

UNI

YiSi.2

chrF

YiSi−2

BEER

YiSi−2
CharacTER

CharacTER

YiSi−2

chrF.

hLEPORa_baseline

YiSi.0

hLEPORa_baseline

UNI

EED

sentBLEU

YiSi.1

sentBLEU

ibm1.morpheme

sentBLEU

EED

YiSi.0

CharacTER

chrF

ESIM

BEER

chrF

CharacTER

en-lt

chrF

chrF+

chrF

CharacTER

ibm1−morpheme

ESIM

YiSi−0

BEER

YiSi−0

BEER

ESIM

chrF+

EED

chrF.

en-kk

YiSi−1

ESIM

YiSi.1

YiSi.1_srl
YiSi.1
ESIM
chrF.
chrF
BEER
EED
YiSi.0
CharacTER
sentBLEU
YiSi.2_srl
YiSi.2
LASIM
UNI
ibm1.morpheme
USFD
USFD.TL
LP
ibm1.pos4gram

UNI

ibm1.morpheme

YiSi.2

CharacTER

YiSi.0

sentBLEU

chrF

EED

BEER

chrF.

YiSi.1

YiSi.1_srl
YiSi.1
BERTr
ESIM
EED
chrF.
BEER
chrF
Meteor.._2.0.syntax.
Meteor.._2.0.syntax.copy.
WMDO
YiSi.0
hLEPORa_baseline
CharacTER
sentBLEU
PReP
YiSi.2
YiSi.2_srl

ibm1−morpheme

chrF

chrF.

YiSi−1_srl
YiSi−1
ESIM
chrF+
chrF
BEER
EED
YiSi−0
CharacTER
sentBLEU
YiSi−2_srl
YiSi−2
LASIM
UNI
ibm1−morpheme
USFD
USFD−TL
LP
ibm1−pos4gram

YiSi−1

en-fi

YiSi.1

YiSi−1_srl
YiSi−1
ESIM
BERTr
BEER
chrF+
chrF
YiSi−0
EED
Meteor++_2.0(syntax+copy)
WMDO
Meteor++_2.0(syntax)
CharacTER
sentBLEU
PReP
UNI+
UNI
YiSi−2
LASIM
LP

YiSi−1_srl
YiSi−1
ESIM
BERTr
BEER
chrF+
chrF
WMDO
EED
Meteor++_2.0(syntax)
YiSi−0
Meteor++_2.0(syntax+copy)
sentBLEU
CharacTER
PReP
YiSi−2
ibm1−morpheme
YiSi.1_srl
YiSi.1
ESIM
BERTr
BEER
chrF.
chrF
WMDO
EED
Meteor.._2.0.syntax.
YiSi.0
Meteor.._2.0.syntax.copy.
sentBLEU
CharacTER
PReP
YiSi.2
ibm1.morpheme

YiSi.1_srl
YiSi.1
ESIM
BERTr
BEER
WMDO
YiSi.0
Meteor.._2.0.syntax.copy.
Meteor.._2.0.syntax.
chrF.
EED
chrF
PReP
sentBLEU
hLEPORa_baseline
CharacTER
YiSi.2

YiSi−1_srl
YiSi−1
ESIM
BERTr
BEER
WMDO
YiSi−0
Meteor++_2.0(syntax+copy)
Meteor++_2.0(syntax)
chrF+
EED
chrF
PReP
sentBLEU
hLEPORa_baseline
CharacTER
YiSi−2

zh-en

YiSi−1
YiSi−1_srl
ESIM
BERTr
EED
YiSi−0
WMDO
BEER
chrF+
chrF
Meteor++_2.0(syntax+copy)
Meteor++_2.0(syntax)
PReP
CharacTER
sentBLEU
YiSi−2
YiSi.1
YiSi.1_srl
ESIM
BERTr
EED
YiSi.0
WMDO
BEER
chrF.
chrF
Meteor.._2.0.syntax.copy.
Meteor.._2.0.syntax.
PReP
CharacTER
sentBLEU
YiSi.2

YiSi.1_srl
ESIM
YiSi.1
BERTr
BEER
chrF.
chrF
EED
YiSi.0
CharacTER
WMDO
Meteor.._2.0.syntax.copy.
Meteor.._2.0.syntax.
YiSi.2
YiSi.2_srl
sentBLEU
PReP
UNI
UNI.
LASIM
ibm1.morpheme
LP
ibm1.pos4gram

YiSi.1
YiSi.1_srl
ESIM
BERTr
chrF.
chrF
BEER
WMDO
EED
Meteor.._2.0.syntax.
Meteor.._2.0.syntax.copy.
YiSi.0
CharacTER
sentBLEU
UNI.
UNI
PReP
YiSi.2
ibm1.morpheme

YiSi−1
YiSi−1_srl
ESIM
BERTr
chrF+
chrF
BEER
WMDO
EED
Meteor++_2.0(syntax)
Meteor++_2.0(syntax+copy)
YiSi−0
CharacTER
sentBLEU
UNI+
UNI
PReP
YiSi−2
ibm1−morpheme

Figure 3: daRR segment-level metric significance test results for into English and out-of English language
pairs (newstest2019): Green cells denote a significant win for the metric in a given row over the metric
in a given column according bootstrap resampling.

77

de-cs

de-fr

fr-de
YiSi−1
EED
YiSi−0
BEER
ESIM
chrF+
chrF
CharacTER
hLEPORa_baseline
sentBLEU
YiSi−2
ibm1−morpheme
ibm1−pos4gram

EED
BEER
ESIM
YiSi−0
chrF+
chrF
CharacTER
hLEPORa_baseline
sentBLEU
YiSi−2

YiSi.1
EED
YiSi.0
BEER
ESIM
chrF.
chrF
CharacTER
hLEPORa_baseline
sentBLEU
YiSi.2
ibm1.morpheme
ibm1.pos4gram

YiSi.2

sentBLEU

ibm1.morpheme

chrF

hLEPORa_baseline

chrF.

CharacTER

YiSi.0

EED

ESIM

YiSi.1

BEER

ibm1−morpheme

YiSi−1
YiSi−1_srl
ESIM
chrF+
YiSi−0
chrF
EED
BEER
CharacTER
sentBLEU
YiSi−2
ibm1−morpheme
ibm1−pos4gram
YiSi.1
YiSi.1_srl
ESIM
chrF.
YiSi.0
chrF
EED
BEER
CharacTER
sentBLEU
YiSi.2
ibm1.morpheme
ibm1.pos4gram

YiSi−1

Figure 4: daRR segment-level metric significance test results for German to Czech, German to French
and French to German (newstest2019): Green cells denote a significant win for the metric in a given row
over the metric in a given column according bootstrap resampling.

sacreBLEU-BLEU

• counts metric’s ties as a Discordant pairs.
We employ bootstrap resampling (Koehn,
2004; Graham et al., 2014b) to estimate confidence intervals for our Kendall’s Tau formulation, and metrics with non-overlapping
95% confidence intervals are identified as having statistically significant difference in performance.

201816141210 8 6 4
Figure 5: Pearson correlations of sacreBLEUBLEU for English-German system-level evaluation for all systems (left) down to only top 4 systems (right). The y-axis spans from -1 to +1, baseline metrics for the language pair in grey.

5.2.1 Segment-Level Results
Results of the segment-level human evaluation
for translations sampled from the News Translation Task are shown in Tables 6, 7 and 8,
where metric correlations not significantly outperformed by any other metric are highlighted
in bold. Head-to-head significance test results
for differences in metric performance are included in Figures 3 and 4.

6

hard, even for human assessors. On the other
hand, if the systems are spread across a wide
performance range, it will be easier for metrics
to correlate with human judgements.
To provide a more reliable view, we created
plots of Pearson correlation when the underlying set of MT systems is reduced to top n
ones. One sample such plot is in Figure 5, all
language pairs and most of the metrics are in
Appendix A.
As the plot documents, the official correlations reported in Tables 3 to 5 can lead to
wrong conclusions. sacreBLEU-BLEU correlates at .969 when all systems are considered,
but as we start considering only the top n systems, the correlation falls relatively quickly.
With 10 systems, we are below .5 and when
only the top 6 or 4 systems are considered,
the correlation falls even to the negave values. Note that correlations point estimates
(the value in the y-axis) become noiser with
the decreasing number of the underlying MT
systems.
Figure 6 explains the situation and illus-

Discussion

This year, human data was collected from
reference-based evaluations (or “monolingual”) and reference-free evaluations (or
“bilingual”).
The reference-based (monolingual) evaluations were obtained with the
help of anonymous crowdsourcing, while
the reference-less (bilingual) evaluations were
mainly from MT researchers who committed
their time contribution to the manual evaluation for each submitted system.
6.1

Stability across MT Systems

The observed performance of metrics depends
on the underlying texts and systems that participate in the News Translation Task (see Section 2). For the strongest MT systems, distinguishing which system outputs are better is
78

0.5

For QE systems, we noticed that in some instances, QE systems have upward correlation
trends when other metrics and baselines have
downward trends. For instance, LP, UNI, and
UNI+ in the de-en language pair, YiSi-2 in
en-kk, and UNI and UNI+ in ru-en. These
results suggest that QE systems such as UNI
and UNI+ perform worse on judging systems
of wide ranging quality, but better for top performing systems, or perhaps for systems closer
in quality.
If our method of human assessment is sound,
we should believe that BLEU, a widely applied metric, is no longer a reliable metric for
judging our best systems. Future investigations are needed to understand when BLEU
applies well, and why BLEU is not effective
for output from our state of the art models.
Metrics and QE systems such as BERTr,
ESIM, YiSi that perform well at judging
our best systems often use more semantic
features compared to our n-gram/char-gram
based baselines. Future metrics may want to
explore a) whether semantic features such as
contextual word embeddings are achieving semantic understanding and b) whether semantic understanding is the true source of a metric’s performance gains.
It should be noted that some language pairs
do not show the strong degrading pattern with
top-n systems this year, for instance en-cs, engu, en-ru, or kk-en. English-Chinese is particularly interesting because we see a clear trend
towards better correlations as we reduce the
set of underlying systems to the top scoring
ones.

0.45

SacreBLEU-BLEU

0.4
0.35

0.3

Top 4
Top 6
Top 8

0.25

Top 10
Top 12

0.2

Top 15
All systems

0.15
-2

-1.5

-1

-0.5

0

0.5

DA

Figure 6

trates the sensitivity of the observed correlations to the exact set of systems. On the full
set of systems, the single outlier (the worstperforming system called en_de_task) helps
to achieve a great positive correlation. The
majority of MT systems however form a cloud
with Pearson correlation around .5 and the top
4 systems actually exhibit a negative correlation of the human score and sacreBLEUBLEU.
In Appendix A, baseline metrics are plotted
in grey in all the plots, so that their trends can
be observed jointly. In general, most baselines
have similar correlations, as most baselines use
similar features (n-gram or word-level features,
with the exception of chrF). In a number of
language pairs (de-en, de-fr, en-de, en-kk, lten, ru-en, zh-en), baseline correlations tend towards 0 (no correlation) or even negative Pearson correlation. For a widely applied metric
such as sacreBLEU-BLEU, our analysis reveals weak correlation in comparing top stateof-the-art systems in these language pairs, especially in en-de, de-en, ru-en, and zh-en.
We will restrict our analysis to those language pairs where the baseline metrics have an
obvious downward trend (de-en, de-fr, en-de,
en-kk, lt-en, ru-en, zh-en). Examining the topn correlation in the submitted metrics (not including QE systems), most metrics show the
same degredation in correlation as the baselines. We note BERTr as the one exception
consistently degrading less and retaining positive correlation compared to other submitted
metrics and baselines, in the language pairs
where it participated.

6.2 Overall Metric Performance
6.2.1 System-Level Evaluation
In system-level evaluation, the series of YiSi
metrics achieve the highest correlations in several language pairs and it is not significantly
outperformed by any other metrics (denoted
as a “win” in the following) for almost all language pairs.
The new metric ESIM performs best on 5
language languages (18 language pairs) and
obtains 11 “wins” out of 16 language pairs in
which ESIM participated.
The metric EED performs better for language pairs out-of English and excluding En79

glish compared to into-English language pairs,
achieving 7 out of 11 “wins” there.
6.2.2

6.3 Dependence on Implementation
As it already happened in the past, we had
multiple implementations for some metrics,
BLEU and chrF in particular.
The detailed configuration of BLEU and
sacreBLEU-BLEU differ and hence their
scores and correlation results are different.
chrF and sacreBLEU-chrF use the same
parameters and should thus deliver the same
scores but we still observe some differences,
leading to different correlations. For instance
for German-French Pearson correlation, chrF
obtains 0.931 (no win) but sacreBLEUchrF reaches 0.952, tying for a win with other
metrics.
We thus fully support the call for clarity by
Post (2018b) and invite authors of metrics to
include their implementations either in Moses
scorer or sacreBLEU to achieve a long-term
assessment of their metric.

Segment-Level Evaluation

For segment-level evaluation, most language
pairs are quite discerning, with only one or
two metrics taking the “winner” position (of
not being significantly surpassed by others).
Only French-German differs, with all metrics
performing similarly except the significantly
worse sentBLEU.
YiSi-1_srl stands out as the “winner” for
all language pairs in which it participated.
The excluded language pairs were probably
due to the lack of semantic information required by YiSi-1_srl. YiSi-1 participated
all language pairs and its correlations are comparable with those of YiSi-1_srl.
ESIM obtain 6 “winners” out of all 18 languages pairs.

7 Conclusion

Both YiSi and ESIM are based on neural networks (YiSi via word and phrase embeddings, as well as other types of available
resources, ESIM via sentence embeddings).
This is a confirmation of a trend observed last
year.
6.2.3

This paper summarizes the results of WMT19
shared task in machine translation evaluation,
the Metrics Shared Task. Participating metrics were evaluated in terms of their correlation with human judgement at the level of
the whole test set (system-level evaluation),
as well as at the level of individual sentences
(segment-level evaluation).
We reported scores for standard metrics requiring the reference as well as quality estimation systems which took part in the track “QE
as a metric”, joint with the Quality Estimation
task.
For system-level, best metrics reach over
0.95 Pearson correlation or better across several language pairs. As expected, QE systems are visibly in all language pairs but they
can also reach high system-level correlations,
up to .947 (Chinese-English) or .936 (EnglishGerman) by YiSi-1_srl or over .9 for multiple language pairs by UNI.
An important caveat is that the correlations
are heavily affected by the underlying set of
MT systems. We explored this by reducing
the set of systems to top-n ones for various ns
and found out that for many language pairs,
system-level correlations are much worse when
based on only the better performing systems.
With both good and bad MT systems partic-

QE Systems as Metrics

Generally, correlations for the standard
reference-based metrics are obviously better
than those in “QE as a Metric” track, both
when using monolingual and bilingual golden
truth.
In system-level evaluation, correlations for
“QE as a Metric” range from 0.028 to 0.947
across all language pairs and all metrics but
they are very unstable. Even for a single
metric, take UNI for example, the correlations range from 0.028 to 0.930 across language
pairs.
In segment-level evaluation, correlations for
QE metrics range from -0.153 to 0.351 across
all language pairs and show the same instability across language pairs for a given metric.
In either case, we do not see any pattern
that could explain the behaviour, e.g. whether
the manual evaluation was monolingual or
bilingual, or the characteristics of the given
language pair.
80

ipating in the news task, the metrics results
can be overly optimistic compared to what we
get when evaluating state-of-the-art systems.
In terms of segment-level Kendall’s τ results, the standard metrics correlations varied
between 0.03 and 0.59, and QE systems obtained even negative correlations.
The results confirm the observation from the
last year, namely metrics based on word or
sentence-level embeddings (YiSi and ESIM),
achieve the highest performance.

– From Fragmented Tools and Data Sets to an
Integrated Ecosystem”, pages 27–34, Portorose,
Slovenia.
Ondřej Bojar, Yvette Graham, and Amir Kamran.
2017. Results of the WMT17 metrics shared
task. In Proceedings of the Second Conference on Machine Translation, Volume 2: Shared
Tasks Papers, Copenhagen, Denmark. Association for Computational Linguistics.
Qian Chen, Xiaodan Zhu, Zhen-Hua Ling, Si Wei,
Hui Jiang, and Diana Inkpen. 2017. Enhanced
lstm for natural language inference. In Proceedings of the 55th Annual Meeting of the Association for Computational Linguistics (Volume 1:
Long Papers), pages 1657–1668.

Acknowledgments
Results in this shared task would not be possible without tight collaboration with organizers of the WMT News Translation Task. We
would like to thank Marcin Junczys-Dowmunt
for the suggestion to examine metrics performance across varying subsets of MT systems,
as we did in Appendix A.
This study was supported in parts by the
grants 19-26934X (NEUREM3) of the Czech
Science Foundation, ADAPT Centre for Digital Content Technology (www.adaptcentre.
ie) at Dublin City University funded under the SFI Research Centres Programme
(Grant 13/RC/2106) co-funded under the
European Regional Development Fund, and
Charles University Research Programme “Progres” Q18+Q48.

Julian Chow, Pranava Madhyastha, and Lucia
Specia. 2019a. Wmdo: Fluency-based word
mover’s distance for machine translation evaluation. In Proceedings of Fourth Conference on
Machine Translation.
Julian Chow, Lucia Specia, and Pranava Madhyastha. 2019b. WMDO: Fluency-based Word
Mover’s Distance for Machine Translation Evaluation. In Proceedings of the Fourth Conference
on Machine Translation, Florence, Italy. Association for Computational Linguistics.
Michael Denkowski and Alon Lavie. 2014. Meteor
Universal: Language Specific Translation Evaluation for Any Target Language. In Proceedings
of the Ninth Workshop on Statistical Machine
Translation, pages 376–380, Baltimore, Maryland, USA. Association for Computational Linguistics.
Jacob Devlin, Ming-Wei Chang, Kenton Lee, and
Kristina Toutanova. 2019. BERT: Pre-training
of deep bidirectional transformers for language
understanding. In Proceedings of the 2019 Conference of the North American Chapter of the
Association for Computational Linguistics: Human Language Technologies, Volume 1 (Long
and Short Papers), pages 4171–4186, Minneapolis, Minnesota. Association for Computational
Linguistics.

References
Colin Bannard and Chris Callison-Burch. 2005.
Paraphrasing with bilingual parallel corpora. In
Proceedings of the 43rd Annual Meeting on Association for Computational Linguistics, ACL ’05,
pages 597–604, Stroudsburg, PA, USA. Association for Computational Linguistics.
Loïc Barrault, Ondřej Bojar, Marta R. Costajussà, Christian Federmann, Mark Fishel,
Yvette Graham, Barry Haddow, Matthias Huck,
Philipp Koehn, Shervin Malmasi, Christof
Monz, Mathias Müller, Santanu Pal, Matt
Post, and Marcos Zampieri. 2019. Findings of
the 2019 Conference on Machine Translation
(WMT19). In Proceedings of the Fourth Conference on Machine Translation, Florence, Italy.
Association for Computational Linguistics.

George Doddington. 2002. Automatic Evaluation of Machine Translation Quality Using Ngram Co-occurrence Statistics. In Proceedings
of the Second International Conference on Human Language Technology Research, HLT ’02,
pages 138–145, San Francisco, CA, USA. Morgan Kaufmann Publishers Inc.
William B. Dolan and Chris Brockett. 2005. Automatically constructing a corpus of sentential
paraphrases. In Proceedings of the Third International Workshop on Paraphrasing (IWP2005).

Ondřej Bojar, Christian Federmann, Barry Haddow, Philipp Koehn, Matt Post, and Lucia Specia. 2016. Ten Years of WMT Evaluation Campaigns: Lessons Learnt. In Proceedings of the
LREC 2016 Workshop “Translation Evaluation

Erick Fonseca, Lisa Yankovskaya, André F. T.
Martins, Mark Fishel, and Christian Federmann. 2019. Findings of the WMT 2019 Shared

81

Task on Quality Estimation. In Proceedings of
the Fourth Conference on Machine Translation,
Florence, Italy. Association for Computational
Linguistics.

Aaron L.-F. Han, Derek F. Wong, and Lidia S.
Chao. 2012. Lepor: A robust evaluation metric
for machine translation with augmented factors.
In Proceedings of the 24th International Conference on Computational Linguistics (COLING
2012), pages 441–450. Association for Computational Linguistics.

Yvette Graham and Timothy Baldwin. 2014. Testing for Significance of Increased Correlation with
Human Judgment. In Proceedings of the 2014
Conference on Empirical Methods in Natural
Language Processing (EMNLP), pages 172–176,
Doha, Qatar. Association for Computational
Linguistics.

Aaron L.-F. Han, Derek F. Wong, Lidia S. Chao,
Liangye He, Yi Lu, Junwen Xing, and Xiaodong
Zeng. 2013. Language-independent model for
machine translation evaluation with reinforced
factors. In Machine Translation Summit XIV,
pages 215–222. International Association for
Machine Translation.

Yvette Graham, Timothy Baldwin, Alistair Moffat, and Justin Zobel. 2013. Continuous Measurement Scales in Human Evaluation of Machine Translation. In Proceedings of the 7th Linguistic Annotation Workshop & Interoperability
with Discourse, pages 33–41, Sofia, Bulgaria. Association for Computational Linguistics.

Philipp Koehn. 2004. Statistical significance tests
for machine translation evaluation. In Proc. of
Empirical Methods in Natural Language Processing, pages 388–395, Barcelona, Spain. Association for Computational Linguistics.

Yvette Graham, Timothy Baldwin, Alistair Moffat, and Justin Zobel. 2014a. Is Machine Translation Getting Better over Time? In Proceedings of the 14th Conference of the European
Chapter of the Association for Computational
Linguistics, pages 443–451, Gothenburg, Sweden. Association for Computational Linguistics.

Philipp Koehn and Christof Monz. 2006. Manual
and Automatic Evaluation of Machine Translation Between European Languages. In Proceedings of the Workshop on Statistical Machine Translation, StatMT ’06, pages 102–121,
Stroudsburg, PA, USA. Association for Computational Linguistics.

Yvette Graham, Timothy Baldwin, Alistair Moffat, and Justin Zobel. 2016. Can machine translation systems be evaluated by the crowd alone.
Natural Language Engineering, FirstView:1–28.

Gregor Leusch, Nicola Ueffing, and Hermann Ney.
2003. A novel string-to-string distance measure
with applications to machine translation evaluation. In Proceedings of Mt Summit IX, pages
240–247.

Yvette Graham and Qun Liu. 2016. Achieving Accurate Conclusions in Evaluation of Automatic
Machine Translation Metrics. In Proceedings of
the 15th Annual Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies, San Diego, CA. Association for Computational Linguistics.

Gregor Leusch, Nicola Ueffing, and Hermann Ney.
2006. CDER: Efficient MT Evaluation Using
Block Movements. In In Proceedings of EACL,
pages 241–248.
Chi-kiu Lo. 2019. YiSi - a Unified Semantic MT
Quality Evaluation and Estimation Metric for
Languages with Different Levels of Available Resources. In Proceedings of the Fourth Conference
on Machine Translation, Florence, Italy. Association for Computational Linguistics.

Yvette Graham, Nitika Mathur, and Timothy
Baldwin. 2014b. Randomized significance tests
in machine translation. In Proceedings of the
ACL 2014 Ninth Workshop on Statistical Machine Translation, pages 266–274. Association
for Computational Linguistics.

Qingsong Ma, Ondřej Bojar, and Yvette Graham.
2018. Results of the WMT18 metrics shared
task: Both characters and embeddings achieve
good performance. In Proceedings of the Third
Conference on Machine Translation, Volume 2:
Shared Task Papers, Brussels, Belgium. Association for Computational Linguistics.

Yvette Graham, Nitika Mathur, and Timothy Baldwin. 2015. Accurate Evaluation of
Segment-level Machine Translation Metrics. In
Proceedings of the 2015 Conference of the North
American Chapter of the Association for Computational Linguistics Human Language Technologies, Denver, Colorado.

Matouš Macháček and Ondřej Bojar. 2014. Results of the WMT14 metrics shared task. In
Proceedings of the Ninth Workshop on Statistical Machine Translation, pages 293–301, Baltimore, MD, USA. Association for Computational
Linguistics.

Yinuo Guo and Junfeng Hu. 2019. Meteor++
2.0: Adopt Syntactic Level Paraphrase Knowledge into Machine Translation Evaluation. In
Proceedings of the Fourth Conference on Machine Translation, Florence, Italy. Association
for Computational Linguistics.

Matouš Macháček and Ondřej Bojar. 2013. Results
of the WMT13 Metrics Shared Task. In Proceed-

82

ings of the Eighth Workshop on Statistical Machine Translation, pages 45–51, Sofia, Bulgaria.
Association for Computational Linguistics.

Weiyue Wang, Jan-Thorsten Peter, Hendrik
Rosendahl, and Hermann Ney. 2016a. Character: Translation edit rate on character level. In
ACL 2016 First Conference on Machine Translation, pages 505–510, Berlin, Germany.

Nitika Mathur, Tim Baldwin, and Trevor Cohn.
2019. Putting evaluation in context: Contextual
embeddings improve machine translation evaluation. In Proc. of ACL (short papers). To appear.

Weiyue Wang, Jan-Thorsten Peter, Hendrik
Rosendahl, and Hermann Ney. 2016b. CharacTer: Translation Edit Rate on Character Level.
In Proceedings of the First Conference on Machine Translation, Berlin, Germany. Association
for Computational Linguistics.

Kishore Papineni, Salim Roukos, Todd Ward, and
Wei-Jing Zhu. 2002. BLEU: A Method for Automatic Evaluation of Machine Translation. In
Proceedings of the 40th Annual Meeting on Association for Computational Linguistics, ACL ’02,
pages 311–318.

Evan James Williams. 1959. Regression analysis,
volume 14. Wiley New York.
Elizaveta Yankovskaya, Andre Tättar, and Mark
Fishel. 2019. Quality Estimation and Translation Metrics via Pre-trained Word and Sentence
Embeddings. In Proceedings of the Fourth Conference on Machine Translation, Florence, Italy.
Association for Computational Linguistics.

Maja Popovic. 2012. Morpheme- and POS-based
IBM1 and language model scores for translation
quality estimation. In Proceedings of the Seventh Workshop on Statistical Machine Translation, WMT@NAACL-HLT 2012, June 7-8,
2012, Montréal, Canada, pages 133–137.

Ryoma Yoshimura, Hiroki Shimanaka, Yukio Matsumura, Hayahide Yamagishi, and Mamoru Komachi. 2019. Filtering Pseudo-References by
Paraphrasing for Automatic Evaluation of Machine Translation. In Proceedings of the Fourth
Conference on Machine Translation, Florence,
Italy. Association for Computational Linguistics.

Maja Popović. 2015. chrF: character n-gram Fscore for automatic MT evaluation. In Proceedings of the Tenth Workshop on Statistical Machine Translation, Lisboa, Portugal. Association
for Computational Linguistics.
Maja Popović. 2017. chrF++: words helping character n-grams. In Proceedings of the Second
Conference on Machine Translation, Volume 2:
Shared Tasks Papers, Copenhagen, Denmark.
Association for Computational Linguistics.
Matt Post. 2018a. A call for clarity in reporting
BLEU scores. In Proceedings of the Third Conference on Machine Translation: Research Papers, pages 186–191, Belgium, Brussels. Association for Computational Linguistics.
Matt Post. 2018b. A call for clarity in reporting
bleu scores. In Proceedings of the Third Conference on Machine Translation, Belgium, Brussels. Association for Computational Linguistics.
Matthew Snover, Bonnie Dorr, Richard Schwartz,
Linnea Micciulla, and John Makhoul. 2006. A
study of translation edit rate with targeted human annotation. In In Proceedings of Association for Machine Translation in the Americas,
pages 223–231.
Peter Stanchev, Weiyue Wang, and Hermann Ney.
2019. EED: Extended Edit Distance Measure
for Machine Translation. In Proceedings of the
Fourth Conference on Machine Translation, Florence, Italy. Association for Computational Linguistics.
Miloš Stanojević and Khalil Sima’an. 2015. BEER
1.1: ILLC UvA submission to metrics and tuning task. In Proceedings of the Tenth Workshop
on Statistical Machine Translation, Lisboa, Portugal. Association for Computational Linguistics.

83

A

Correlations for Top-N Systems

A.1

de-cs

1 BEER

CharacTER

EED

ESIM

LEPORa

NIST

PER

TER

YiSi-0

YiSi-2

ibm1-morpheme

sacreBLEU-BLEU

sacreBLEU-chrF

0
1
1 LEPORb
0
1
1 YiSi-1
0
1

9 8

A.2

6

4 9 8

de-en

1 BEER

6

4 9 8

6

4 9 8

6

4 9 8

6

BERTr

CharacTER

EED

LP

Meteor++_2.0

Meteor++_2.0(+copy)NIST

PReP

TER

UNI

UNI+

YiSi-0

YiSi-1

YiSi-1_srl

YiSi-2

ibm1-morpheme

ibm1-pos4gram

sacreBLEU-BLEU

sacreBLEU-chrF

4

ESIM

0
1
1 LASIM
0
1
1 PER
0
1
1 WMDO
0
1
1 YiSi-2_srl
0
1

14 12 10 8 6 4 14 12 10 8 6 4 14 12 10 8 6 4 14 12 10 8 6 4 14 12 10 8 6 4

A.3

de-fr

1 BEER

CharacTER

EED

ESIM

LEPORa

NIST

PER

TER

YiSi-0

YiSi-2

ibm1-morpheme

ibm1-pos4gram

sacreBLEU-BLEU

0
1
1 LEPORb
0
1
1 YiSi-1
0
1
1 sacreBLEU-chrF

9 8

6

4 9 8

6

0
1

9 8

6

4
84

4 9 8

6

4 9 8

6

4

A.4

en-cs

1 BEER

CharacTER

EED

NIST

PER

UNI

YiSi-0

YiSi-1

YiSi-2

sacreBLEU-BLEU

sacreBLEU-chrF

9 8

0
1
1 TER
0
1
1 ibm1-morpheme

6

4 9 8

6

4

0
1

9 8

A.5

6

4 9 8

6

4 9 8

6

4

CharacTER

EED

ESIM

LASIM

NIST

PER

TER

UNI

USFD-TL

YiSi-0

YiSi-1

YiSi-1_srl

YiSi-2_srl

ibm1-morpheme

ibm1-pos4gram

sacreBLEU-BLEU

en-de

1 BEER
0
1
1 LP
0
1
1 USFD
0
1
1 YiSi-2
0
1
1 sacreBLEU-chrF

201816141210 8 6 4 201816141210 8 6 4 201816141210 8 6 4 201816141210 8 6 4

0
1

201816141210 8 6 4

A.6

en-fi

1 BEER

CharacTER

EED

ESIM

NIST

TER

UNI

YiSi-0

YiSi-1

ibm1-morpheme

sacreBLEU-BLEU

sacreBLEU-chrF

10

0
1
1 PER
0
1
1 YiSi-2
0
1

10

8

6

4 10

8

6

4 10

8

6
85

4 10

8

6

4

8

6

4

A.7

en-gu

1 BEER

CharacTER

EED

LEPORa

LEPORb

PER

TER

YiSi-0

YiSi-1

sacreBLEU-BLEU

sacreBLEU-chrF

9 8

0
1
1 NIST
0
1
1 YiSi-2

6

4 9 8

6

4

6

4

0
1

9 8

A.8

6

4 9 8

6

4 9 8

6

4

CharacTER

EED

ESIM

LEPORa

NIST

PER

TER

YiSi-0

YiSi-2

sacreBLEU-BLEU

sacreBLEU-chrF

9 8

en-kk

1 BEER
0
1
1 LEPORb
0
1
1 YiSi-1
0
1

9 8

A.9

6

4 9 8

6

4 9 8

6

4 9 8

6

4

CharacTER

EED

ESIM

LEPORb

PER

TER

YiSi-0

YiSi-1

ibm1-morpheme

sacreBLEU-BLEU

sacreBLEU-chrF

10

en-lt

1 BEER
0
1
1 NIST
0
1
1 YiSi-2
0
1

10

8

6

4 10

8

6

4 10

8

6
86

4 10

8

6

4

8

6

4

A.10 en-ru
1 BEER

CharacTER

EED

ESIM

LASIM

NIST

PER

TER

UNI

USFD

USFD-TL

YiSi-0

YiSi-1

sacreBLEU-BLEU

sacreBLEU-chrF

10

0
1
1 LP
0
1
1 UNI+
0
1
1 YiSi-2

8

6

4 10

8

6

4

6

4

0
1

10

8

6

4 10

8

6

4 10

8

6

4

A.11 en-zh
1 BEER

CharacTER

EED

ESIM

NIST

TER

YiSi-0

YiSi-1

YiSi-1_srl

YiSi-2_srl

sacreBLEU-BLEU

sacreBLEU-chrF

10

0
1
1 PER
0
1
1 YiSi-2

8

0
1

10

8

6

4 10

8

6

4 10

8

6

4 10

8

6

4

A.12 fi-en
1 BEER

BERTr

CharacTER

EED

ESIM

Meteor++_2.0(+copy)NIST

PER

PReP

UNI

UNI+

WMDO

YiSi-0

YiSi-1_srl

YiSi-2

ibm1-morpheme

sacreBLEU-BLEU

0
1
1 Meteor++_2.0
0
1
1 TER
0
1
1 YiSi-1
0
1
1 sacreBLEU-chrF

10

8

6

4 10

8

6

0
1

10

8

6

4
87

4 10

8

6

4 10

8

6

4

A.13 fr-de
1 BEER

CharacTER

EED

ESIM

NIST

TER

YiSi-0

YiSi-1

YiSi-1_srl

ibm1-morpheme

ibm1-pos4gram

sacreBLEU-BLEU

sacreBLEU-chrF

0
1
1 PER
0
1
1 YiSi-2
0
1

8

6

4 8

6

4 8

6

4 8

6

4 8

6

4

A.14 gu-en
1 BEER

BERTr

CharacTER

EED

ESIM

Meteor++_2.0(+copy)NIST

PER

PReP

WMDO

YiSi-0

YiSi-1

YiSi-1_srl

sacreBLEU-BLEU

sacreBLEU-chrF

9 8

0
1
1 Meteor++_2.0
0
1
1 TER
0
1
1 YiSi-2

6

4 9 8

6

4

0
1

9 8

6

4 9 8

6

4 9 8

6

4

A.15 kk-en
1 BEER

BERTr

CharacTER

EED

ESIM

LEPORb

Meteor++_2.0

Meteor++_2.0(+copy)NIST

PReP

TER

WMDO

YiSi-0

YiSi-1_srl

YiSi-2

sacreBLEU-BLEU

sacreBLEU-chrF

0
1
1 LEPORa
0
1
1 PER
0
1
1 YiSi-1
0
1

9 8

6

4 9 8

6

4 9 8

6
88

4 9 8

6

4 9 8

6

4

A.16 lt-en

1 BEER

BERTr

CharacTER

EED

ESIM

Meteor++_2.0

Meteor++_2.0(+copy)NIST

PER

TER

WMDO

YiSi-0

YiSi-1

YiSi-2

ibm1-morpheme

sacreBLEU-BLEU

sacreBLEU-chrF

0
1
1 LEPORb
0
1
1 PReP
0
1
1 YiSi-1_srl
0
1

9 8

6

4 9 8

6

4 9 8

6

4 9 8

6

4 9 8

BERTr

CharacTER

EED

LP

Meteor++_2.0

Meteor++_2.0(+copy)NIST

PReP

TER

UNI

UNI+

YiSi-0

YiSi-1

YiSi-1_srl

YiSi-2

sacreBLEU-chrF

12 10

6

4

A.17 ru-en

1 BEER

ESIM

0
1
1 LASIM
0
1
1 PER
0
1
1 WMDO
0
1
1 sacreBLEU-BLEU

8

0
1

12 10

8

6

4 12 10

8

6

4
89

6

4 12 10

8

6

4 12 10

8

6

4

A.18 zh-en
1 BEER

BERTr

CharacTER

EED

ESIM

LEPORb

Meteor++_2.0

Meteor++_2.0(+copy)NIST

PReP

TER

WMDO

YiSi-0

YiSi-1_srl

YiSi-2

YiSi-2_srl

sacreBLEU-BLEU

0
1
1 LEPORa
0
1
1 PER
0
1
1 YiSi-1
0
1
1 sacreBLEU-chrF

1312 10 8

6

4 1312 10 8

0
1

1312 10 8

6

4

90

6

4 1312 10 8

6

4 1312 10 8

6

4

