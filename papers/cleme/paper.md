# CLEME: Debiasing Multi-reference Evaluation for Grammatical Error Correction (EMNLP 2023)

Full paper text (including references and appendices), extracted automatically from the PDF (https://aclanthology.org/2023.emnlp-main.378/). Extraction may have layout artifacts (two-column text, tables flattened).

CLEME: Debiasing Multi-reference Evaluation for
Grammatical Error Correction
Jingheng Ye1∗, Yinghui Li1∗ , Qingyu Zhou2 , Yangning Li1,3 ,
Shirong Ma1 , Hai-Tao Zheng1,3†, Ying Shen4
1
Tsinghua Shenzhen International Graduate School, Tsinghua University
2
OPPO Research Institute, 3 Peng Cheng Laboratory
4
School of Intelligent Systems Engineering, Sun-Yat Sen University
{yejh22,liyinghu20}@mails.tsinghua.edu.cn
Abstract

ERRANT
Source Nowadays the technologies were improved a lot compared for the last century.

Evaluating the performance of Grammatical Error Correction (GEC) systems is a challenging
task due to its subjectivity. Designing an evaluation metric that is as objective as possible is crucial to the development of GEC task. However,
mainstream evaluation metrics, i.e., referencebased metrics, introduce bias into the multireference evaluation by extracting edits without
considering the presence of multiple references.
To overcome this issue, we propose ChunkLEvel Multi-reference Evaluation (CLEME),
designed to evaluate GEC systems in the multireference evaluation setting. CLEME builds
chunk sequences with consistent boundaries for
the source, the hypothesis and references, thus
eliminating the bias caused by inconsistent edit
boundaries. Furthermore, we observe the consistent boundary could also act as the boundary
of grammatical errors, based on which the F0.5
score is then computed following the correction
independence assumption. We conduct experiments on six English reference sets based on
the CoNLL-2014 shared task. Extensive experiments and detailed analyses demonstrate
the correctness of our discovery and the effectiveness of CLEME. Further analysis reveals
that CLEME is robust to evaluate GEC systems
across reference sets with varying numbers of
references and annotation styles 1 .

1

technologies

have

Nowadays

technology

has

Hyp.

Nowadays

technologies have improved a lot compared with the last century.

improved a lot compared

improved a lot compared

Ref. 1

Nowadays

Ref. 2
Hyp.

with the last century.

for

the last century.

to

the last century.

technologies have

improved a lot compared

Nowadays

technology has

improved a lot compared with the last century.

Nowadays

technologies have

improved a lot compared with the last century.

Figure 1: A comparison of edits automatically extracted
by ERRANT and CLEME. An orange block is an edit.

Introduction

indicates equal contribution.
Corresponding author:
Hai-Tao Zheng.
(E-mail:
zheng.haitao@sz.tsinghua.edu.cn)
1
All the source codes of CLEME are released at https://
github.com/THUKElab/CLEME.
†

the last century.

Nowadays

Ref. 2

CLEME (Ours)
Source Nowadays the technologies were improved a lot compared

Grammatical Error Correction (GEC) is a task
that involves making local substitutions to correct grammatical errors in a given ungrammatical
text (Bryant et al., 2022; Ma et al., 2022; Ye et al.,
2022; Ma et al., 2023). The practical value of GEC
in daily life has led to increasing attention being
paid to this task (Li et al., 2021, 2022a,b; Kaneko
∗

to

Ref. 1

et al., 2022; Li et al., 2023; Ye et al., 2023a,b;
Zhang et al., 2023). However, it is intractable to
evaluate GEC systems due to the highly subjective
nature of the task and the low inter-annotator agreement (IAA) (Choshen and Abend, 2018). Therefore, most datasets improve compatibility by incorporating multiple references to guarantee a more
realistic evaluation of the model performance.
There are two broad categories of GEC metrics:
reference-based and reference-less. Referencebased metrics evaluate GEC systems by comparing their hypotheses and human-annotated references in terms of edits (Dahlmeier and Ng,
2012; Bryant et al., 2017) or n-grams (Napoles
et al., 2015). Reference-less metrics are proposed to evaluate GEC systems without references.
However, Deutsch et al. (2022) demonstrate that
reference-less metrics are inherently biased and
limited in their ability to evaluate generated text.
Therefore, we focus on reference-based metrics,
which can evaluate in an interpretable manner, thus
providing useful insights for model analysis.
Figure 1 illustrates how existing reference-based
metrics, such as ERRANT, extract the edit and then
compute the F0.5 score by comparing hypotheses
and references. However, these metrics often fail
to consider multiple references, which can result in
bias during multi-reference evaluation. We argue
that this bias arises because the current approach
rewards equally good corrections unfairly. For in-

6174
Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, pages 6174–6189
December 6-10, 2023 ©2023 Association for Computational Linguistics

stance, the ungrammatical phrase the technologies
were is equally well-corrected by both Ref. 1 and
Ref. 2. However, if a hypothesis aligns with Ref.
1’s corrections (i.e., [the → ϵ] and [were → have],
TP=2), it will be rewarded less than the corrections of Ref. 2 (i.e., [the → ϵ], [technologies →
technology] and [were → has], TP=3).
In this paper, we propose Chunk-LEvel Multireference Evaluation (CLEME), which enables
unbiased F0.5 scores for GEC multi-reference evaluation. Inspired by (Gotou et al., 2020), CLEME
transforms the source, the hypothesis and all the
references into chunk sequences with consistent
boundaries, thereby eliminating the bias in GEC
multi-reference evaluation.
Existing metrics assume that corrections of grammatical errors are dependent. That is, whenever
there is more than one reference for a source, the
metrics try each reference in turn, and then the
highest score is taken as the final score. However,
we observe that grammatical errors corrections in
terms of chunks can be considered approximately
independent. For example, the ungrammatical
phrases the technologies were and for shown in
Figure 1 can be corrected independently, i.e., the
correction of the technologies were has no bearing
on the correction of for. Based on this observation,
we compute F0.5 scores following the assumption
that corrections of grammatical errors are independent. Specifically, we iterate through the chunks
of a hypothesis and consider a chunk correct if it
matches any of the corresponding chunks in the
references. In this case, the hypothesis in Figure 1
would be rewarded 2TP, rather than 1TP and 1FP,
which is the traditional case. To demonstrate the effectiveness and robustness of CLEME, we conduct
experiments on six English reference sets with varying numbers of references and annotation styles,
either calculating the F0.5 score at the corpus- or
sentence-level.
In summary, our contributions are three folds:
(1) We propose CLEME, a reference-based metric
that evaluates GEC systems at the chunk-level,
aiming to provide unbiased F0.5 scores for
GEC multi-reference evaluation.
(2) We observe that the corrections of grammatical errors in terms of chunks are approximately independent. Therefore, we propose to
compute F0.5 scores based on the correction
independence assumption.

(3) Extensive experiments and human evaluation
are conducted to confirm the effectiveness and
robustness of our approach.

2

Preliminary Study

2.1

Consistent Boundaries

We determine consistent chunk-level boundaries
by chunk partition process to debias the multireference evaluation, as depicted in Figure 2. We
first extract the edit sets of the hypothesis and references, and then merge the overlapping edits into
a chunk. It’s worth noting that the source, hypothesis and references are all segmented into chunk
sequences with the same number of chunks, regardless of the number of their tokens. This process
is straightforward since we can locate and examine all possible corrections of an erroneous chunk.
For example, the chunk by the can be corrected in
two ways, i.e., with in Ref. 1 and through in Ref.
2. The resulting chunks fall into three categories:
1) unchanged chunks, which contain the same
text segments as the source sentence, 2) corrected
chunks, which consist of non-empty text segments
different from the source sentence, and 3) dummy
chunks are empty chunks.
2.2

Boundaries of Grammatical Errors

Figure 2 illustrates the merging of overlapping edits
into either corrected or dummy chunks, which are
then separated by unchanged chunks. This raises
the question, are chunk boundaries the boundaries
of grammatical errors?
Dataset. To answer the question, we conduct experiments on BN-10GEC (Bryant and Ng, 2015).
The dataset comprises 1,312 source sentences that
are identical to the CoNLL-2014 test data (Ng et al.,
2014). Each source sentence is associated with 10
references annotated by 10 native English speakers,
including two official annotators of CoNLL-2014,
the first author of the paper, and seven freelancers
recruited via an online recruitment website.
Experiment Setup. For each source sentence,
we sample 9 references and run the chunk partition process described in Section 2.1. The resulting chunk sequences are determined collectively
by all 9 references. The edits of the remaining
reference {e1 , · · · , eM } are then used to calculate
the following three statistics: 1) The In-CorrectedChunk (ICC) ratio indicates the proportion of edits
included by corrected/dummy chunks of the other

6175

references. An edit is included by a chunk if the
interval of the edit falls within that of the chunk.
2) The In-Unchanged-Chunk (IUC) ratio gives the
proportion of edits included by unchanged chunks
of the other references. 3) The Cross-Chunk (CC)
ratio computes the proportion of edits that extend
beyond the original boundaries. These statistics are
calculated as follows:

Item

Number (perc.)

Length

Sentences
References
Edits
Unchanged Chunks
Corrected/Dummy Chunks
ICC
IUC
CC

1,312
13,120
36,677
93,469 (77.63%)
26,948 (22.37%)
33,251 (90.66%)
2,837 (7.74%)
589 (1.61%)

23.0
22.9
1.0
2.5
2.4
-

Table 1: Statistics of the BN-10GEC dataset.

M

ICC =

1 X
f1 (ei ),
M i=1
M
X

(1)

1
f2 (ei ),
M i=1

(2)

CC = 1 − ICC − IUC,

(3)

IUC =

where M is the number of edits from the remaining reference. If the edit ei is included in a corrected/dummy chunk, the function f1 (ei ) returns 1,
otherwise 0. Likewise, if the edit ei is included in
an unchanged chunk, the function f2 (ei ) returns 1,
otherwise 0. We sample 9 different references for
chunk partition in each run and repeatedly calculate
the statistics using the remaining reference.
Results. As shown in Table 1, the number of
corrected and dummy chunks are less than that
of edits since overlapping edits are merged into a
chunk. A total of 90.66% edits are included by
the corrected/dummy chunks, which suggests the
grammatical errors to be corrected have been considered by the other references. However, only
7.74% edits are included by corrected chunks, indicating that these edits may be over-corrected since
the other references believe no grammatical errors
needed correction. Interestingly, 1.61% edits cross
the chunk boundaries, suggesting that the chunk
boundaries are stable enough to serve as the boundaries of grammatical errors to some extent. Additionally, human evaluation in Section 4.2 could be
used as another argument to support this conclusion. Therefore, we have the following assumption.
Correction independence assumption:

3

Method

3.1

Chunk Evaluation

As shown in Figure 2, each chunk consists of edit
operation(s), start index, end index, and correct tokens. Conventional reference-based metrics such
as MaxMatch (M2 ) and ERRANT compute F0.5
scores based on the correction dependence assumption. They evaluate the performance for each reference separately and select the one that yields
the best result for the source sentence. CLEMEdependent also computes F0.5 scores in this way
by treating corrected/dummy chunks as edits. On
the other hand, CLEME-independent is proposed
to compute F0.5 scores based on the correction
independence assumption. A corrected/dummy
chunk from the hypothesis is considered correct
if it matches one of the corresponding chunks from
the references. It is worth noting that CLEME is
able to fully inherit pre-classified errors from ERRANT, where each corrected/dummy chunk may
consist of multiple error with different types.
3.2

Length Weighting

The average length of chunks is much longer than
that of edits shown in Table 1, resulting in the unfairness of chunk evaluation if a longer chunk is
rewarded equally with a shorter one. Therefore,
we add length weighting to the chunk evaluation.
The intuition of length weighting is to compensate
for long chunk matching. The weights of True
Positives (TPs), False Positives (FPs), and False
Negatives (FNs) are computed as follows:2

grammatical error corrections are independent.

That is, the correction of a grammatical error
does not impact the correction of other grammatical
errors. With this assumption, F0.5 scores can be
calculated using an alternate method, which will
be introduced in Section 3.

2

wTP = clip




α1
, cmin , cmax , (4)
1 + (α1 − 1) exp(ℓ − x)

wFP = clip




α2
, cmin , cmax ,
1 + (α2 − 1) exp(x − ℓ)

(5)

We do not apply length weighting to TNs since it is unnecessary for F0.5 scores.

6176

0

Ref. 1

People build a relationship with others with
social media .

Edits

Chunks

ins, 2, 2, a

ins, 2, 3,
a relationship
del, rep, 5, 7,
with

del, 5, 6, ∅
rep, 6, 7, with
Ref. 2

People build relationships with others through
social media .

rep, 2, 3,
relationships

Souce

Hyp.

People tend to build relationships with others
with social media .

1

delete, 6, 7, ∅

rep, del, 5, 7,
through

ins, 1, 1,
tend to

ins, 1, 1,
tend to

rep, 2, 3,
relationships

rep, 2, 3,
relationships

del, 5, 6, ∅

Edit Extraction

Ref. 2

relationships

Hyp.

tend to

with

√

relationships

1
𝑃 = = 0.33
3

7

10

a relationship

with others

with

social media .

People

build

relationships

with others

through

social media .

People

build

relationship

with others

by the

social media .

build

relationships

with others

with

social media .

tend to

Edit Merge

Corrected Chunk

Dummy Chunk

Unchanged Chunk

Correction Independence Assumption

√

Ref. 1

a relationship

with

through

Ref. 2

relationships

through

with

Hyp.

tend to

relationships

2
𝑃 = = 0.67
3

1
𝑅 = = 0.50
2

𝐹0.5 = (1 + 0.52 ) ∙

5

build

Correction Dependence Assumption
a relationship

3

People

People

del, rep, 5, 7,
with

rep, 6, 7, with

Ref. 1

2

rep, 2, 3,
relationships

rep, 5, 6,
through
People build relationship
with others by the social
media .

1

𝑃∙𝑅
= 0.36
0.52 ∙ 𝑃 + 𝑅

𝐹0.5 = (1 + 0.52 ) ∙

√

with

√

2
𝑅 = = 1.00
2
𝑃∙𝑅
= 0.71
0.52 ∙ 𝑃 + 𝑅

Figure 2: Overview of our approach CLEME. CLEME first 1) extracts edits of the hypothesis and the references, 2)
merges the overlapping edits into chunks, and then 3) computes the F0.5 scores based on two different assumptions.

= clip



where α1 , α2 and α3 are scale factors for TPs, FPs
and FNs respectively, x is the length of the chunk,
ℓ is the average length of chunks, and the function
clip(v, a, b) clips the value v between a and b. The
curves of length weighting are depicted in Figure 3.
Formally, given a system corrected/dummy chunk
set C H and a gold corrected/dummy chunk set
C R , we apply length weighting on each chunk to
compute precision, recall and F0.5 as follows:
P =

3.0


α3
, cmin , cmax , (6)
1 + (α3 − 1) exp(ℓ − x)

P

wcTP

c∈C H ∩C R
P
,
wcTP +
wcFP
c∈C H ∩C R
c∈C H \C R

P

P

wcTP
c∈C H ∩C R
P
P
R=
,
wcTP +
wcFN
c∈C H ∩C R
c∈C R \C H
Fβ = (1 + β 2 ) ·

P ·R
,
(β 2 · P ) + R

(7)

(9)

where β = 0.5 is usually used, which weighs precision twice as much as recall.

2.0
1.5
1.0
0.5
0.0

0

1

2
3
4
Length of Chunk x

5

6

Figure 3: Curves of length weighting with different α
for ℓ = 2. All the curves pass through the point (ℓ, 1.0).
A curve with a larger scale factor has a greater slope.

3.3
(8)

α1 = 2
α1 = 3
α1 = 5
α2 = 2
α2 = 3
α2 = 5

2.5
Length Weight w

w

FN

Corpus-level v.s. Sentence-level

We compute F0.5 scores of GEC systems at both
corpus-level and sentence-level following (Gong
et al., 2022). Corpus-level metrics compute an
F0.5 score over the entire dataset. Sentence-level
metrics compute an F0.5 score over each sentence
of the dataset and evaluate GEC systems by us-

6177

ing the average F0.5 score. CLEME-dependent
and CLEME-independent are corpus-level metrics, and their sentence-level variants are respectively SentCLEME-dependent and SentCLEMEindependent. Both levels of the GEC metric are
developed to provide more user-friendly options.
Sentence-level metrics should be used if consistent evaluation weight for each sample is desired.
This ensures that the evaluation result of each sample has the same influence on the final score. On
the other hand, if harder samples containing more
edits should have larger weight, then corpus-level
metrics should be used instead.

4

ing corpus- and sentence-level variants 3 :
• GLEU and SentGLEU (Napoles et al., 2015)
are n-gram based metrics, which reward hypothesis n-grams that overlap with the reference but not the source and penalize hypothesis n-grams that overlap with the source but
not the reference.
• M2 and SentM2 (Dahlmeier and Ng, 2012)
dynamically extract the hypothesis edits with
the maximum overlap of gold annotations.
• ERRANAT and SentERRANT (Bryant et al.,
2017) extract edits by utilizing a linguisticallyenhanced alignment algorithm.

Experiments

4.1 Correlations with Human Judgments
Dataset. To verify the effectiveness of CLEME,
we measure correlations between reference-based
metrics and human judgments on multiple English
reference sets, including CoNLL-2014 (Grundkiewicz et al., 2015), BN-10GEC (Bryant and Ng,
2015) and SN-8GEC (Sakaguchi et al., 2016). All
the reference sets are based on CoNLL-2014 (Ng
et al., 2014), consisting of 1,312 source sentences.
SN-8GEC collected 8 references sets of annotations from both experts and non-experts, including
4 sets of minimal edits and 4 sets of fluency edits
(2 by experts and 2 by non-experts). Reference sets
statistics are reported in Appendix A.
The human judgments for the outputs of 13 GEC
systems (including the unchanged source text) are
presented by (Grundkiewicz et al., 2015), where
eight native speaker were asked to rank the output
of all the systems from best to worst. Two system
ranking lists are generated using Expected Wins
(EW) (Macháček and Bojar, 2013) and TrueSkill
(TS) (Sakaguchi et al., 2014) respectively.
Experiment Settings. Following (Gong et al.,
2022; Chollampatt and Ng, 2018), we compute the
Pearson γ and Spearman correlation coefficient ρ
between reference-based metrics and human judgments based on corpus-level ranking. We tune the
hyperparameters on CoNLL-2014 and keep the hyperparameters on the other reference sets, in order
to demonstrate the adaptability of our approach.
The detailed hyperparameters of CLEME are reported in Appendix B.
Evaluation Metrics. We compare our approach
with the following reference-based metrics, includ-

• PT-M2 and SentPT-M2 (Gong et al., 2022)
are recently proposed reference and PLMbased GEC metric, which score edits using
the knowledge of pre-trained language model.
Additionally, CLEME can evaluate GEC systems by accuracy scores, which is usually not implemented by conventional reference-based metrics.
Please refer to Appendix C for the introduction and
analyses of evaluating GEC systems by accuracy.
Results. Table 2 reports the correlations between
reference-based metrics and human judgments. For
the corpus-level metrics, GLEU achieves the highest correlations on BN-10GEC and NE-fluency reference sets. However, GLEU suffers from negative
correlations on NE-Minimal, which is caused by
low-quality annotations 4 of NE-Minimal, indicating that GLEU may not be a robust metric, consistent with the findings of (Sakaguchi et al., 2016).
ERRANT performs slightly better than M2 on most
reference sets, while PT-M2 is a strong corpus-level
metric, which achieves the highest or comparable
correlations on all reference sets at the cost of more
than 10× running time than other reference-based
metrics. Our proposed CLEME-dependent and
CLEME-independent make better use of consistent
chunk boundaries, thus performing slightly better
than M2 and ERRANT on most reference sets. Notably, CLEME-independent achieves comparable
performance to CLEME-dependent, showing the
3

We do not experiment with I-measure (Felice and Briscoe,
2015) due to its negative correlation and high computing
complexity (Grundkiewicz et al., 2015).
4
The phenomenon exists on all sentence-level metrics. We
remove unchanged references from some reference sets to
avoid it.

6178

Metric
M2
GLEU
ERRANT
PT-M2
CLEME-dependent (Ours)
CLEME-independent (Ours)
SentM2
SentGLEU
SentERRANT
SentPT-M2
SentCLEME-dependent (Ours)
SentCLEME-independent (Ours)

γ
ρ
γ
ρ
γ
ρ
γ
ρ
γ
ρ
γ
ρ
γ
ρ
γ
ρ
γ
ρ
γ
ρ
γ
ρ
γ
ρ

CoNLL-2014

BN-10GEC

E-Minimal

E-Fluency

NE-Minimal

EW

TS

EW

TS

EW

TS

EW

TS

EW

TS

NE-Fluency
EW

TS

0.623
0.687
0.701
0.467
0.642
0.659
0.693
0.758
0.648
0.709
0.649
0.709
0.871
0.731
0.784
0.720
0.870
0.742
0.949
0.907
0.876
0.824
0.868
0.725

0.672
0.720
0.750
0.555
0.688
0.698
0.737
0.769
0.691
0.742
0.691
0.731
0.864
0.758
0.828
0.775
0.846
0.747
0.938
0.874
0.844
0.808
0.857
0.758

0.547
0.648
0.678
0.754
0.586
0.637
0.650
0.690
0.602
0.692
0.609
0.692
0.567
0.593
0.756
0.769
0.885
0.786
0.602♣
0.626♣
0.915
0.835
0.855♣
0.659♣

0.610
0.692
0.761
0.806
0.644
0.698
0.706
0.824
0.656
0.747
0.659
0.747
0.646
0.648
0.826
0.824
0.896
0.830
0.682♣
0.670♣
0.913
0.874
0.876♣
0.714♣

0.597
0.654
0.533
0.577
0.578
0.742
0.626
0.709
0.594
0.797
0.593
0.791
0.805♣
0.806♣
0.742♣
0.764♣
0.768♣
0.775♣
0.831♣
0.808♣
0.806♣
0.775♣
0.821♣
0.775♣

0.650
0.703
0.513
0.511
0.631
0.786
0.667
0.736
0.644
0.813
0.643
0.802
0.836♣
0.845♣
0.773♣
0.797♣
0.803♣
0.819♣
0.855♣
0.819♣
0.838♣
0.819♣
0.856♣
0.819♣

0.590
0.654
0.693
0.710
0.594
0.720
0.621
0.758
0.589
0.714
0.587
0.731
0.655
0.731
0.785
0.791
0.806
0.813
0.689
0.797
0.849
0.824
0.841
0.808

0.659
0.709
0.771
0.757
0.663
0.775
0.681
0.802
0.654
0.775
0.653
0.791
0.732
0.764
0.846
0.846
0.732
0.764
0.763
0.841
0.886
0.863
0.877
0.846

0.575
0.577
-0.044
-0.005
0.585
0.747
0.630
0.736
0.595
0.786
0.601
0.797
0.729♣
0.797♣
0.723♣
0.764♣
0.710♣
0.780♣
0.770♣
0.813♣
0.742♣
0.797♣
0.782♣
0.819♣

0.634
0.648
-0.113
-0.055
0.637
0.797
0.675
0.758
0.643
0.835
0.647
0.841
0.785♣
0.846♣
0.762♣
0.830♣
0.765♣
0.841♣
0.822♣
0.857♣
0.795♣
0.846♣
0.831♣
0.874♣

0.582
0.648
0.674
0.725
0.597
0.753
0.620
0.758
0.612
0.720
0.611
0.714
0.621
0.632
0.778
0.768
0.793
0.830
0.648
0.742
0.876
0.791
0.852
0.762

0.649
0.703
0.767
0.819
0.659
0.797
0.682
0.802
0.673
0.791
0.672
0.786
0.699
0.687
0.848
0.846
0.847
0.857
0.725
0.786
0.921
0.846
0.896
0.825

Table 2: Overview of correlations between mainstream GEC metrics and human judgments. We highlight the
highest score in bold and the second-highest score with underlines. SN-8GEC consists of four reference sets, i.e.,
E-Minimal, E-Fluency, NE-Minimal and NE-Fluency. ♣ We remove unchanged reference sentences for higher
correlations due to low-quality annotations. Otherwise, negative correlations are possible.

effectiveness of computing F0.5 scores based on the
correction independence assumption.
The majority of the sentence-level metrics outperform their corpus-level counterparts because
they weigh samples equally, which is in line with
the bias of human annotation. Despite the strong
performance of PT-M2 , SentPT-M2 achieves lower
correlations on BN-10GEC, E-Fluency and NEFluency compared to other sentence-level metrics.
It suggests that scoring edits using pre-trained language models may not generalize well to unseen
reference sets for sentence-level metrics. Our approach aligns better with human judgments than
existing reference-based metrics for most reference sets. Specifically, SentCLEME-dependent performs best on BN-10GEC and NE-Fluency, and performs on a par with the best metric on E-Fluency,
indicating it is more suitable for fluent reference
sets. This phenomenon aligns with our intuition
since fluent editing is more likely to follow the
correction dependence assumption. In contrast,
SentCLEME-independent achieves higher correlations on E-Minimal and NE-Minimal, as we would
expect from minimal editing that is more likely
to follow the correction independence assumption.
These results suggests that reference sets may have
a preference towards one of the correction assump-

tions. Additionally, our approach achieves higher
correlations on (N)E-Fluency rather than (N)EMinimal, while SentM2 and SentERRANT perform worse on E-Fluency than E-Minimal. This
is because CLEME evaluates GEC systems using
longer chunks rather than scrappy edits, which
could better reflect whether a grammatical error is
fluently corrected. Overall, our approach achieves
higher or comparable correlations on sentencelevel than existing reference-based methods.
4.2

Human Evaluation

Experiments have shown the effectiveness of evaluating GEC systems based on the correction independence assumption. In this section, we aim to
demonstrate whether the correction independence
assumption makes sense for humans. We define
the correction independence of a pair of chunks
as the irrelevance of the correction of one chunk
to the correction of the other. A simple case is
presented in Appendix E. To evaluate this assumption, we conduct human evaluation experiments
on 1,000 sentences randomly sampled from BN10GEC (Bryant and Ng, 2015). Three annotators
were asked to judge whether a pair of chunks is
correction-independent.
Table 3 reports the ratio of correction indepen-

6179

Pearson Correlation γ

1.0

1.0

GLEU
SentGLEU
ERRANT
SentERRANT
CLEME-dependent
CLEME-independent
SentCLEME-dependent
SentCLEME-independent

0.8

0.8

0.6

0.6
1

2

3

4 5 6 7 8
Number of References

9

2

10

Annotator

6
Scale Factor α

A1
A2
A3

90.85%
93.55%
91.14%

Annotator

Cohen’s-κ

A1 v.s. A2
A1 v.s. A3
A2 v.s. A3

38.66%
43.10%
39.34%

8

10

Text

FP

FN

It has improved compared for the last century.
It has improved compared between the last century.
ERRANT
It has improved compared to the century.
It has improved compared with the century.
CLEME
It has improved compared to the century.
It has improved compared with the century.

1
1

1
1

1
1

0
0

Ratio of Correction Independence
Source
Hyp.
Ref. 1
Ref. 2
Ref. 1
Ref. 2

Table 3: A comparison of correction independence
annotations across three annotators.

dence and Cohen’s-κ (Cohen, 1960) inter-annotator
agreement (IAA) across the three annotators. Results show that more than 90% pairs of chunks
are correction-independent for all the annotators,
indicating that it is reasonable to evaluate GEC
systems based on the correction independence assumption. Moreover, considering the subjectivity
of GEC task, the IAA statistics show that it is relatively easy to judge whether a pair of chunks is
correction-independent, compared with the previous study (Bryant and Ng, 2015) 5 .

Analysis

5.1 False Negative
We observe that the number of false negatives
(FNs) identified by CLEME is significantly lower
than that of ERRANT. This difference can be attributed to the distinct definitions used by each
system. While ERRANT considers FNs as edits in the reference that do not match those made
in the hypothesis, CLEME identifies FNs as corrected/dummy chunks in the reference that do not
match the chunks in the hypothesis. We argue the
definition of ERRANT is problematic, as it tends to
5

4

Figure 5: Effect of scale factors on BN-10GEC.

Figure 4: Effect of references number on BN-10GEC.

5

CLEME-dependent
CLEME-independent
SentCLEME-dependent
SentCLEME-independent

Bryant and Ng (2015) attempted to compute IAA at the sentence level. Three raters were asked simply to decide whether
200 sentences were correct or not. The authors reported IAA
of just 0.16, 0.4 and 0.23.

Table 4: Cases of ERRANT and CLEME. ERRANT
gives FP=1 and FN=1 since the hypothesis does not
match one of the edits of references. CLEME gives only
FP=1 since the hypothesis tries to correct the error.

overestimate FN counts in grammatical error correction (GEC) systems, which is evident from the
examples presented in Table 4. On the other hand,
CLEME’s definition also includes true negatives
(TNs), making it possible to calculate accuracy.
5.2

Ablation Study

We present ablation analyses of our approaches on
BN-10GEC - we have similar findings on other
reference sets. We report Pearson correlations γ
using Expected Wins ranking. The trend is similar
for Spearson correlations and TrueSkill ranking.
Number of References. Since CLEME is designed for multi-reference evaluation, it degrades
to conventional reference-based metrics such as
M2 and ERRANT when only one reference is
available. Here we demonstrate how correlations
change against an increasing number of available
references. The results reported in Figure 4 indicate that the correlations of corpus-level metrics do
not change significantly with the increasing number of available references. However, except for
SentGLEU, correlations of sentence-level metric
are consistently higher than corpus-level metrics,
and steadily increase with more references. Therefore, we recommend evaluating GEC systems using sentence-level metrics rather than corpus-level

6180

Source
Hyp.
Ref. 1
Ref. 2

Chunk 1
On the other hand , if there are
On the other hand , if there are
On the other hand , if there are
On the other hand , if there are

Source
Hyp.
Ref. 1
Ref. 2

Chunk 1
On
On
On
On

Source
Hyp.
Ref. 1
Ref. 2

Chunk 1
Especially for the
Especially for the
Especially for unmarried
This is especially the case for

Chunk 2

the

Chunk 2
ways can
ways that can
ways that can
things that can

Chunk 3
help us to control
help us to control
help us to control
help us to control

Chunk 4
or
and
or
and

Chunk 3
one hand , we do not want this potential danger
one hand , we do not want this potential danger
one hand , we do not want this potential danger
one hand , we do not want this potential danger
Chunk 2
young people
young people
young people
young people

Chunk 5
cure the disease , we can
cure the disease , we can
cure the disease , we can
cure the disease , we can

Chunk 6
going .
go .
go .
go .

Chunk 4
causing firghtenning affects in
causing frightening affects in
having frightening effects in
to have frightening effects on

Chunk 5
our lives .
our lives .
our lives .
our lives .

Chunk 3
without marrige , if he/she is
without marriage , if the latter is
marrige who are
who are unmarried , if he/she is

Chunk 4
known to have some genetic risk .
known to have some genetic risk .
known to have some genetic risk .
known to have some genetic risk .

Table 5: Cases of chunk partition. These tables are automatically generated by CLEME. More cases from multiple
datasets and language are provided in Appendix F.

metrics for the multi-reference evaluation setting.

Reference-based Metrics

Parameter Sensitivity Analysis. The scale factors introduced in Section 3.2 dictate how much
the weights of chunks change with their length. We
report the corrections for various scale factors, as
shown in Figure 5. The results demonstrate that
CLEME is resilient to hyperparameter selection.

M2 (Dahlmeier and Ng, 2012)
GLEU (Napoles et al., 2015)
ERRANT (Bryant et al., 2017)
CLEME (Ours)

Granularity

Score

Deterministic

Phrase-level Edit
N-gram
Phrase-level Edit
Chunk-level Edit

Fβ
Weighted Precision
Fβ
Fβ

•
◦
•
•

Table 6: A comparison of mainstream reference-based
GEC metrics. GLEU is indeterministic since it involves
sampling operation.

5.3 Case Study

experiments.

Table 5 presents additional examples of CLEME.
In the top group, chunk 2 and chunk 4 of the hypothesis respectively match those of Ref. 1 and
Ref. 2. In this case, CLEME-dependent gives
TP=1 and FP=1, while CLEME-independent gives
TP=2. In the second group, the hypothesis exactly
corrects the ungrammatical word firghtenning in
chunk 4. However, it cannot be rewarded since the
entire chunk is not corrected. In the bottom group,
two given references have made extensive modifications, with an unchanged chunk young people.
Evaluating hypotheses in terms of chunks is generally more challenging than fragmented edits, but it
provides a more comprehensive diagnosis.
Even though there are larger grammatical errors spanning a significant portion of a sentence,
CLEME would not necessarily collapse, i.e., producing one single correction chunk spanning the
entire sentence. If collapse happens, the quality of
the reference set should be checked first. This is
because that collapse happens only if the input sentences of chunk partition are completely different,
resulting in a trivial chunk partition result, which is
an extreme case that has not been observed in our

6

Related Work

6.1

Reference-based Metrics

Reference-based metrics score GEC systems under
the guidance of manually written references. M2
scorer (Dahlmeier and Ng, 2012) determines an
optimal edit sequence between a source sentence
and a system hypothesis that achieves the highest
overlap with the gold-standard annotation. The performance of each system is then represented using
the F0.5 score. However, optimality in terms of
overlap does not guarantee optimality in GEC evaluation. Bryant et al. (2017) showed that M2 scorer
exploits its dynamic edit boundary prediction to
artificially maximize true positives and minimize
false positives, thus producing slightly inflated
scores. Therefore, (Bryant et al., 2017) proposed
ERRANT, which improves edit extraction using a
linguistically-enhanced alignment algorithm and
merging rules, improving the alignment of tokens
with similar linguistic properties. Despite its effectiveness, ERRANT is language-dependent and bias
still exists in multi-reference evaluation. Inspired
by BLEU (Papineni et al., 2002) in NMT, Napoles

6181

et al. (2015) proposed GLEU, an n-gram based metric for GEC evaluation. To remedy the shortcoming
that F0.5 is unable to differentiate a do-nothing system and a bad system unless TP > 0, I-measure (Felice and Briscoe, 2015) generates an exact (global
optimal) alignment using a three-way alignment algorithm and computes weighted accuracy to score
GEC systems in terms of relative textual improvement. The comparison of reference-based GEC
metrics is shown in Table 6.
6.2 Reference-less Metrics
To avoid the prerequisite of references for GEC
evaluation, recent works focus on scoring GEC
systems without human-annotated references. Inspired by quality estimation in neural machine
translation, Napoles et al. (2016) propose three
Grammaticality-Based Metrics (GBMs), which are
calculated by a benchmark GEC system or a pretrained ridge regression model. Asano et al. (2017)
extend GBMs by introducing three assessment
criteria for Grammaticality, Fluency and Meaning preservation (GFM). SOME (Yoshimura et al.,
2020) further improves GFM by optimizing each
Grammaticality, Fluency and Meaning preservation
metric to more closely correlate with human judgements. Scribendi Score (Islam and Magnani, 2021)
overcomes the limitations of SOME, requiring neither a benchmark GEC system nor fine-tuning. IMPARA (Maeda et al., 2022) comprises a quality
estimator (QE) and similarity estimator (SE) based
on BERT (Devlin et al., 2019), which evaluate the
quality of GEC output and semantic similarity of
two sentences, respectively.
Although recent reference-less metrics may be
highly consistent with human judgments, they always suffer from the lack of interpretability and
robustness (Bryant et al., 2022), which are crucial
factors for GEC evaluation. Additionally, evaluating GEC systems by leveraging pre-trained or
fine-tuned language models could pose potential
risks. Efficiency of reference-less metrics that rely
on language models is also critical if they are used
for GEC benchmarks.
6.3 Meta Evaluation Methods
It is intractable to determine the best GEC metric.
A reasonable GEC metric should take into account
multiple factors, including correlation with human
judgments, interpretability and efficiency. Inspired
by WMT human evaluation campaigns (CallisonBurch et al., 2008), 13 system outputs (includ-

ing the unchanged source) from the CoNLL-2014
shared task (Ng et al., 2014) were ranked based on
human rankings collected by two ranking methods:
Expected Wins (EW) and TrueSkill (TS) (Grundkiewicz et al., 2015). Sakaguchi et al. (2016) collected 8 (2 × 2 × 2) annotations (minimal and fluency, expert and non-expert, with two corrections
each), revealing that GEC metrics work differently
across reference sets. Napoles et al. (2019) explored how GEC metrics operate in new domains
(formal and informal writing by native English
speakers). They constructed a multi-reference GEC
test set called GMEG-Data and a new ensemble
metric GMEG-Metric.

7

Conclusion

This paper proposes CLEME, a reference-based
GEC metric that aim to provide unbiased F0.5
scores for multi-reference evaluation. We explore
evaluating GEC systems based on either the correction dependence assumption or the correction independence assumption. Several possible approaches
can be suggested to further improve CLEME. For
example, developing (1) a GEC metric that adaptively combines dependent and independent assumptions, and (2) a weighting strategy by utilizing
the knowledge of pre-trained model. In the future,
we would like to develop CLEME for all languages
and admonstrate the effectiveness of CLEME on
other languages. It is also worthwhile to explore
accuracy-based metrics.

Limitations
Although CLEME can be extended to other languages, we have not tested its effectiveness in
any language other than English. Furthermore,
all the reference sets used in our experiments are
based on the CoNLL-2014 shared task, a secondlanguage dataset. To demonstrate the robustness of
our approaches, further experiments on evaluation
datasets with multiple text domains are required.
We believe that introducing the correction independence assumption perspective into GEC datasets of
other languages and domains could lead to more
in-depth analysis and exploration.
While recent PLM-based metrics have shown
superior correlations compared to reference-based
metrics, including ours on some reference sets, our
approach enables the evaluation of GEC systems
in an interpretable manner, which is a significant
advantage over reference-less metrics. We leave the

6182

exploration of incorporating the PLM’s knowledge
into CLEME for future work.

Ethics Statement
In this paper, we verify the effectiveness of our proposed approach using CoNLL-2014, BN-10GEC,
and SN-8GEC reference sets, all of which are from
publicly available datasets or resources on legitimate websites without sensitive data involved. All
the baselines used in our experiments are also publicly available GEC metrics and we have cited the
corresponding authors. We confirm that all datasets
and baselines used in our experiments are consistent with their intended use.
Additionally, we conduct human evaluation experiments to show the rationality of correction independence assumption. To do so, three postgraduate students specializing in foreign linguistics and
applied linguistics were employed as part-time annotators. Each annotator could complete the entire
annotation process within approximately 6 working
hours. All annotators were paid for their work, with
an average salary of approximately $5 per hour.

Acknowledgements
This research is supported by National Natural Science Foundation of China (Grant No.62276154),
Research Center for Computer Network (Shenzhen) Ministry of Education, the Natural Science
Foundation of Guangdong Province (Grant No.
2023A1515012914), Basic Research Fund of Shenzhen City (Grant No. JCYJ20210324120012033
and JSGG20210802154402007), the Major Key
Project of PCL for Experiments and Applications
(PCL2021A06), and Overseas Cooperation Research Fund of Tsinghua Shenzhen International
Graduate School (HW2021008).

References
Hiroki Asano, Tomoya Mizumoto, and Kentaro Inui.
2017. Reference-based metrics can be replaced with
reference-less metrics in evaluating grammatical error correction systems. In Proceedings of the Eighth
International Joint Conference on Natural Language
Processing (Volume 2: Short Papers), pages 343–
348, Taipei, Taiwan. Asian Federation of Natural
Language Processing.
Christopher Bryant, Mariano Felice, and Ted Briscoe.
2017. Automatic annotation and evaluation of error
types for grammatical error correction. In Proceedings of the 55th Annual Meeting of the Association for
Computational Linguistics (Volume 1: Long Papers),

pages 793–805, Vancouver, Canada. Association for
Computational Linguistics.
Christopher Bryant and Hwee Tou Ng. 2015. How far
are we from fully automatic high quality grammatical
error correction? In Proceedings of the 53rd Annual
Meeting of the Association for Computational Linguistics and the 7th International Joint Conference
on Natural Language Processing (Volume 1: Long
Papers), pages 697–707, Beijing, China. Association
for Computational Linguistics.
Christopher Bryant, Zheng Yuan, Muhammad Reza
Qorib, Hannan Cao, Hwee Tou Ng, and Ted Briscoe.
2022. Grammatical error correction: A survey of the
state of the art. arXiv preprint arXiv:2211.05166.
Chris Callison-Burch, Cameron Fordyce, Philipp Koehn,
Christof Monz, and Josh Schroeder. 2008. Further
meta-evaluation of machine translation. In Proceedings of the Third Workshop on Statistical Machine
Translation, pages 70–106, Columbus, Ohio. Association for Computational Linguistics.
Martin Chodorow, Markus Dickinson, Ross Israel, and
Joel Tetreault. 2012. Problems in evaluating grammatical error detection systems. In Proceedings of
COLING 2012, pages 611–628, Mumbai, India. The
COLING 2012 Organizing Committee.
Shamil Chollampatt and Hwee Tou Ng. 2018. A reassessment of reference-based grammatical error correction metrics. In Proceedings of the 27th International Conference on Computational Linguistics,
pages 2730–2741, Santa Fe, New Mexico, USA. Association for Computational Linguistics.
Leshem Choshen and Omri Abend. 2018. Automatic
metric validation for grammatical error correction.
In Proceedings of the 56th Annual Meeting of the
Association for Computational Linguistics (Volume
1: Long Papers), pages 1372–1382, Melbourne, Australia. Association for Computational Linguistics.
Jacob Cohen. 1960. A coefficient of agreement for
nominal scales. Educational and psychological measurement, 20(1):37–46.
Daniel Dahlmeier and Hwee Tou Ng. 2012. Better
evaluation for grammatical error correction. In Proceedings of the 2012 Conference of the North American Chapter of the Association for Computational
Linguistics: Human Language Technologies, pages
568–572, Montréal, Canada. Association for Computational Linguistics.
Daniel Deutsch, Rotem Dror, and Dan Roth. 2022. On
the limitations of reference-free evaluations of generated text. arXiv preprint arXiv:2210.12563.
Jacob Devlin, Ming-Wei Chang, Kenton Lee, and
Kristina Toutanova. 2019. BERT: Pre-training of
deep bidirectional transformers for language understanding. In Proceedings of the 2019 Conference of
the North American Chapter of the Association for

6183

Computational Linguistics: Human Language Technologies, Volume 1 (Long and Short Papers), pages
4171–4186, Minneapolis, Minnesota. Association for
Computational Linguistics.
Mariano Felice and Ted Briscoe. 2015. Towards a standard evaluation method for grammatical error detection and correction. In Proceedings of the 2015
Conference of the North American Chapter of the
Association for Computational Linguistics: Human
Language Technologies, pages 578–587, Denver, Colorado. Association for Computational Linguistics.
Peiyuan Gong, Xuebo Liu, Heyan Huang, and Min
Zhang. 2022. Revisiting grammatical error correction evaluation and beyond. arXiv preprint
arXiv:2211.01635.
Takumi Gotou, Ryo Nagata, Masato Mita, and Kazuaki
Hanawa. 2020. Taking the correction difficulty into
account in grammatical error correction evaluation.
In Proceedings of the 28th International Conference
on Computational Linguistics, pages 2085–2095,
Barcelona, Spain (Online). International Committee
on Computational Linguistics.
Roman Grundkiewicz, Marcin Junczys-Dowmunt, and
Edward Gillian. 2015. Human evaluation of grammatical error correction systems. In Proceedings of
the 2015 Conference on Empirical Methods in Natural Language Processing, pages 461–470.
Md Asadul Islam and Enrico Magnani. 2021. Is this the
end of the gold standard? a straightforward referenceless grammatical error correction metric. In Proceedings of the 2021 Conference on Empirical Methods
in Natural Language Processing, pages 3009–3015,
Online and Punta Cana, Dominican Republic. Association for Computational Linguistics.
Masahiro Kaneko, Sho Takase, Ayana Niwa, and Naoaki
Okazaki. 2022. Interpretability for language learners
using example-based grammatical error correction.
In Proceedings of the 60th Annual Meeting of the
Association for Computational Linguistics (Volume
1: Long Papers), pages 7176–7187, Dublin, Ireland.
Association for Computational Linguistics.
Yinghui Li, Haojing Huang, Shirong Ma, Yong Jiang,
Yangning Li, Feng Zhou, Hai-Tao Zheng, and Qingyu
Zhou. 2023. On the (in)effectiveness of large language models for chinese text correction. CoRR,
abs/2307.09007.
Yinghui Li, Shirong Ma, Qingyu Zhou, Zhongli Li,
Li Yangning, Shulin Huang, Ruiyang Liu, Chao Li,
Yunbo Cao, and Haitao Zheng. 2022a. Learning from
the dictionary: Heterogeneous knowledge guided
fine-tuning for Chinese spell checking. In Findings
of the Association for Computational Linguistics:
EMNLP 2022, pages 238–249, Abu Dhabi, United
Arab Emirates. Association for Computational Linguistics.

Yinghui Li, Qingyu Zhou, Yangning Li, Zhongli Li,
Ruiyang Liu, Rongyi Sun, Zizhen Wang, Chao Li,
Yunbo Cao, and Hai-Tao Zheng. 2022b. The past mistake is the future wisdom: Error-driven contrastive
probability optimization for Chinese spell checking.
In Findings of the Association for Computational
Linguistics: ACL 2022, pages 3202–3213, Dublin,
Ireland. Association for Computational Linguistics.
Zuchao Li, Kevin Parnow, Masao Utiyama, Eiichiro
Sumita, and Hai Zhao. 2021. MiSS: An assistant for
multi-style simultaneous translation. In Proceedings
of the 2021 Conference on Empirical Methods in Natural Language Processing: System Demonstrations,
pages 1–10, Online and Punta Cana, Dominican Republic. Association for Computational Linguistics.
Shirong Ma, Yinghui Li, Haojing Huang, Shulin Huang,
Yangning Li, Hai-Tao Zheng, and Ying Shen. 2023.
Progressive multi-task learning framework for chinese text error correction. CoRR, abs/2306.17447.
Shirong Ma, Yinghui Li, Rongyi Sun, Qingyu Zhou,
Shulin Huang, Ding Zhang, Li Yangning, Ruiyang
Liu, Zhongli Li, Yunbo Cao, Haitao Zheng, and Ying
Shen. 2022. Linguistic rules-based corpus generation for native Chinese grammatical error correction. In Findings of the Association for Computational Linguistics: EMNLP 2022, pages 576–589,
Abu Dhabi, United Arab Emirates. Association for
Computational Linguistics.
Matouš Macháček and Ondřej Bojar. 2013. Results of
the WMT13 metrics shared task. In Proceedings of
the Eighth Workshop on Statistical Machine Translation, pages 45–51, Sofia, Bulgaria. Association for
Computational Linguistics.
Koki Maeda, Masahiro Kaneko, and Naoaki Okazaki.
2022. IMPARA: Impact-based metric for GEC using parallel data. In Proceedings of the 29th International Conference on Computational Linguistics,
pages 3578–3588, Gyeongju, Republic of Korea. International Committee on Computational Linguistics.
Courtney Napoles, Maria Nădejde, and Joel Tetreault.
2019. Enabling robust grammatical error correction
in new domains: Data sets, metrics, and analyses.
Transactions of the Association for Computational
Linguistics, 7:551–566.
Courtney Napoles, Keisuke Sakaguchi, Matt Post, and
Joel Tetreault. 2015. Ground truth for grammatical
error correction metrics. In Proceedings of the 53rd
Annual Meeting of the Association for Computational
Linguistics and the 7th International Joint Conference on Natural Language Processing (Volume 2:
Short Papers), pages 588–593, Beijing, China. Association for Computational Linguistics.
Courtney Napoles, Keisuke Sakaguchi, and Joel
Tetreault. 2016. There’s no comparison: Referenceless evaluation metrics in grammatical error correction. In Proceedings of the 2016 Conference on

6184

Empirical Methods in Natural Language Processing, pages 2109–2115, Austin, Texas. Association
for Computational Linguistics.
Courtney Napoles, Keisuke Sakaguchi, and Joel
Tetreault. 2017. JFLEG: A fluency corpus and benchmark for grammatical error correction. In Proceedings of the 15th Conference of the European Chapter of the Association for Computational Linguistics:
Volume 2, Short Papers, pages 229–234, Valencia,
Spain. Association for Computational Linguistics.
Hwee Tou Ng, Siew Mei Wu, Ted Briscoe, Christian
Hadiwinoto, Raymond Hendy Susanto, and Christopher Bryant. 2014. The CoNLL-2014 shared task
on grammatical error correction. In Proceedings of
the Eighteenth Conference on Computational Natural Language Learning: Shared Task, pages 1–14,
Baltimore, Maryland. Association for Computational
Linguistics.
Kishore Papineni, Salim Roukos, Todd Ward, and WeiJing Zhu. 2002. Bleu: a method for automatic evaluation of machine translation. In Proceedings of the
40th annual meeting of the Association for Computational Linguistics, pages 311–318.
Keisuke Sakaguchi, Courtney Napoles, Matt Post, and
Joel Tetreault. 2016. Reassessing the goals of grammatical error correction: Fluency instead of grammaticality. Transactions of the Association for Computational Linguistics, 4:169–182.
Keisuke Sakaguchi, Matt Post, and Benjamin
Van Durme. 2014. Efficient elicitation of annotations for human evaluation of machine translation. In
Proceedings of the Ninth Workshop on Statistical Machine Translation, pages 1–11, Baltimore, Maryland,
USA. Association for Computational Linguistics.
Jingheng Ye, Yinghui Li, Yangning Li, and Hai-Tao
Zheng. 2023a. Mixedit: Revisiting data augmentation and beyond for grammatical error correction.
Jingheng Ye, Yinghui Li, Shirong Ma, Rui Xie, Wei
Wu, and Hai-Tao Zheng. 2022. Focus is what you
need for chinese grammatical error correction. CoRR,
abs/2210.12692.
Jingheng Ye, Yinghui Li, and Haitao Zheng. 2023b.
System report for CCL23-eval task 7: THU KELab
(sz) - exploring data augmentation and denoising for
Chinese grammatical error correction. In Proceedings of the 22nd Chinese National Conference on
Computational Linguistics (Volume 3: Evaluations),
pages 262–270, Harbin, China. Chinese Information
Processing Society of China.
Ryoma Yoshimura, Masahiro Kaneko, Tomoyuki Kajiwara, and Mamoru Komachi. 2020. SOME:
Reference-less sub-metrics optimized for manual
evaluations of grammatical error correction. In
Proceedings of the 28th International Conference
on Computational Linguistics, pages 6516–6522,
Barcelona, Spain (Online). International Committee
on Computational Linguistics.

Ding Zhang, Yinghui Li, Qingyu Zhou, Shirong Ma,
Yangning Li, Yunbo Cao, and Hai-Tao Zheng. 2023.
Contextual similarity is more valuable than character similarity: An empirical study for chinese spell
checking. In ICASSP 2023 - 2023 IEEE International Conference on Acoustics, Speech and Signal
Processing (ICASSP), pages 1–5.
Yue Zhang, Zhenghua Li, Zuyi Bao, Jiacheng Li,
Bo Zhang, Chen Li, Fei Huang, and Min Zhang. 2022.
MuCGEC: a multi-reference multi-source evaluation
dataset for Chinese grammatical error correction. In
Proceedings of the 2022 Conference of the North
American Chapter of the Association for Computational Linguistics: Human Language Technologies,
pages 3118–3130, Seattle, United States. Association
for Computational Linguistics.

A

Statistics of Reference Sets

Table 7 presents the statistics of all reference sets involved in our experiments, including In-CorrectedChunk (ICC) ratio, Unchanged-Chunk (IUC) ratio
and Cross-Chunk (CC) ratio. It is worth noting
that all reference sets exhibit a low CC ratio with
varying ICC and IUC ratios, indicating the rationality and feasibility of evaluating GEC systems
following the correction independence assumption.

B

Hyperparameters

The hyperparameters of our proposed CLEME consist of scale factors α and thresholds. We tune the
hyperparameters on CoNLL-2014 and keep them
on the other reference sets to demonstrate the adaptability of our method. The hyperparameters of
CLEME are listed in Table 8.

C

Evaluate by Accuracy

Conventional reference-based metrics such as MaxMatch (M2 ) and ERRANT are unable to calculate accuracy because they do not define True
Negatives (TNs) 6 . In order to implement the
computation of accuracy, CLEME defines TNs
as hypothesis unchanged chunks that match the
chunks of references. Similar to F0.5 , accuracy can be computed based on correction dependence or independence assumptions in both
corpus- and sentence-level, resulting in four new
variants: 1) CLEME-dependent-acc, 2) CLEMEindependent-acc, 3) SentCLEME-dependentacc, and 4) SentCLEME-independent-acc.
6

An exception is I-measure (Felice and Briscoe, 2015), which
adopts an extended version of the Writer-Annotation-System
evaluation scheme (Chodorow et al., 2012).

6185

Item

CoNLL-2014

BN-10GEC

E-Minimal

E-Fluency

NE-Minimal

NE-Fluency

# Sents (Length)
# Refs (Length)
# Edits (Length)
# Unchanged Chunks (Length)
# Corrected/Dummy Chunks (Length)
ICC (Number)
IUC (Number)
CC (Number)

1,312 (23.0)
2,624 (22.8)
5,937 (1.0)
11,174 (4.8)
4,994 (1.3)
51.05% (3,031)
45.61% (2,708)
3.34% (198)

1,312 (23.0)
13,120 (22.9)
36,677 (1.0)
93,496 (2.5)
26,948 (2.4)
90.66% (33,251)
7.74% (2,837)
1.61% (589)

1,312 (23.0)
2,624 (23.2)
4,500 (1.0)
8,887 (6.3)
3,963 (1.2)
62.47% (2,811)
36.6% (1,647)
0.93% (42)

1,312 (23.0)
2,624 (22.8)
8,373 (1.1)
12,823 (3.8)
6,305 (1.7)
52.69% (4,412)
42.51% (3,559)
4.8% (402)

1,312 (23.0)
2,624 (23.0)
4,964 (0.9)
10,748 (5.1)
4,221 (1.2)
43.84% (2,176)
54.3% (2,698)
1.81% (90)

1,312 (23.0)
2,624 (22.2)
11,033 (1.2)
14,086 (2.9)
6,892 (2.6)
43.32% (4,780)
48.92% (5,397)
7.76% (856)

Table 7: Statistics of CoNLL-2014 (Ng et al., 2014), BN-10GEC (Bryant and Ng, 2015) and SN-8GEC (Sakaguchi
et al., 2016) reference sets. We use ERRANT (Bryant et al., 2017) for edit extraction.
Configuration
Scale factor of TPs α1
Scale factor of FPs α2
Scale factor of FNs α3
Scale factor of TNs α4
Threshold of TPs
Threshold of FPs
Threshold of FNs
Threshold of TNs

CLEME-dependent(-acc)
2
2
2
(0.75, 1.25)
(0.75, 1.25)
(0.75, 1.25)
(1.00, 1.00)

CLEME-independent(-acc)
2
2
2
(0.75, 1.25)
(0.75, 1.25)
(0.75, 1.25)
(1.00, 1.00)

SentCLEME-dependent(-acc)
10
10
(1.00, 10.00)
(0.25, 10.00)
(1.00, 1.00)
(1.00, 1.00)

SentCLEME-independent(-acc)
10
10
(2.50, 10.00)
(0.25, 1.00)
(1.00, 1.00)
(1.00, 1.00)

Table 8: Hyperparameter values used in our experiments.

The results of human correlations are reported in
Table 9. Accuracy-based metrics perform very differently at the corpus- and sentence-level, which is
similar to the findings (Napoles et al., 2016, 2019).
Surprisingly, two accuracy-based corpus-level metrics, i.e., CLEME-dependent-acc and CLEMEindependent-acc, result in negative correlations
on all reference sets. However, their sentencelevel variants, i.e., SentCLEME-dependent-acc and
SentCLEME-independent-acc, perform well and
achieve the highest correlations on some reference
sets. Regarding the disparity between the performance of accuracy-based metrics and F0.5 -based
metrics at the sentence level, one notable difference is their stability or robustness on reference
sets with varying numbers of references and annotation styles. F0.5 -based metrics are more robust to different reference sets, where SentCLEME(in)dependent achieves comparable correlations
with the best metric on all reference sets. However,
the performance of accuracy-based metrics lags far
behind other metrics on some reference sets (BN10GEC, E-Minimal and NE-Fluency). A deeper
investigation into this phenomenon is needed to understand the instability of accuracy-based metrics.
We leave the exploration and further analysis of
accuracy-based metric for future work.

D

Detailed Analysis

Table 10 reports the detailed evaluation results of
13 systems on CoNLL-2014. The reason behind the
lower TP and FP counts of CLEME as compared

to ERRANT is attributed to the chunk partition
process, where overlapping edits are merged into
chunks. It is worth noting that the FN counts of
CLEME are significantly lower than those of ERRANT because of their distinct definition. While
ERRANT considers FNs as the edits of references
that are not identical to hypotheses, CLEME defines them as the corrected/dummy chunks of references that do not exactly match the chunks of
hypotheses. We believe that the definition of ERRANT could be problematic, as it has a tendency to
overestimate the FN counts of GEC systems. This
may result in an underestimated Recall rate in turn.
-dependent v.s. -independent. Comparing the
Precision and Recall of (Sent)CLEME-independent
to those of (Sent)CLEME-dependent, it is observed
that the former has a slightly higher value. This
is because (Sent)CLEME-independent has the potential to overestimate the performance of GEC
systems, whereas (Sent)CLEME-dependent could
result in underestimating the same. It is noteworthy
that both metrics provide an upper bound and lower
bound for GEC performance, respectively.
Corpus-level v.s. Sentence-level. The precision,
recall, and F0.5 scores of sentence-level metrics are
considerably higher than those of corpus-level variants. There might be several factors contributing
to this difference, but one possible explanation is
that precision and recall values get affected by a
limited number of challenging samples that contain
numerous corrected/dummy chunks.

6186

Metric
M2
GLEU
ERRANT
CLEME-dependent (Ours)
CLEME-independent (Ours)
CLEME-dependent-acc (Ours)
CLEME-independent-acc (Ours)
SentM2
SentGLEU
SentERRANT
SentCLEME-dependent (Ours)
SentCLEME-independent (Ours)
SentCLEME-dependent-acc (Ours)
SentCLEME-independent-acc (Ours)

γ
ρ
γ
ρ
γ
ρ
γ
ρ
γ
ρ
γ
ρ
γ
ρ
γ
ρ
γ
ρ
γ
ρ
γ
ρ
γ
ρ
γ
ρ
γ
ρ

CoNLL-2014

BN-10GEC

E-Minimal

E-Fluency

NE-Minimal

NE-Fluency

EW

TS

EW

TS

EW

TS

EW

TS

EW

TS

EW

TS

0.623
0.687
0.701
0.467
0.642
0.659
0.648
0.709
0.649
0.709
-0.261
-0.407
-0.175
-0.176
0.871
0.731
0.784
0.720
0.870
0.742
0.876
0.824
0.868
0.725
0.828
0.813
0.900♣
0.830♣

0.672
0.720
0.750
0.555
0.688
0.698
0.691
0.742
0.691
0.731
-0.342
-0.478
-0.262
-0.264
0.864
0.758
0.828
0.775
0.846
0.747
0.844
0.808
0.857
0.758
0.857
0.841
0.920♣
0.849♣

0.547
0.648
0.678
0.754
0.586
0.637
0.602
0.692
0.609
0.692
-0.288
-0.445
-0.206
-0.341
0.567
0.593
0.756
0.769
0.885
0.786
0.915
0.835
0.855♣
0.659♣
0.650
0.682
0.604♣
0.363♣

0.610
0.692
0.761
0.806
0.644
0.698
0.656
0.747
0.659
0.747
-0.371
-0.516
-0.284
-0.418
0.646
0.648
0.826
0.824
0.896
0.830
0.913
0.874
0.876♣
0.714♣
0.719
0.740
0.555♣
0.303♣

0.597
0.654
0.533
0.577
0.578
0.742
0.594
0.797
0.593
0.791
-0.222
-0.335
-0.195
-0.291
0.805♣
0.806♣
0.742♣
0.764♣
0.768♣
0.775♣
0.806♣
0.775♣
0.821♣
0.775♣
0.808♣
0.830♣
0.693♣
0.588♣

0.650
0.703
0.513
0.511
0.631
0.786
0.644
0.813
0.643
0.802
-0.313
-0.423
-0.283
-0.379
0.836♣
0.845♣
0.773♣
0.797♣
0.803♣
0.819♣
0.838♣
0.819♣
0.856♣
0.819♣
0.838♣
0.852♣
0.637♣
0.544♣

0.590
0.654
0.693
0.710
0.594
0.720
0.589
0.714
0.587
0.731
-0.216
-0.347
-0.105
-0.132
0.655
0.731
0.785
0.791
0.806
0.813
0.849
0.824
0.841
0.808
0.679
0.731
0.840♣
0.857♣

0.659
0.709
0.771
0.757
0.663
0.775
0.654
0.775
0.653
0.791
-0.302
-0.437
-0.189
-0.231
0.732
0.764
0.846
0.846
0.732
0.764
0.886
0.863
0.877
0.846
0.740
0.786
0.891♣
0.890♣

0.575
0.577
-0.044
-0.005
0.585
0.747
0.595
0.786
0.601
0.797
-0.370
-0.429
-0.335
-0.429
0.729♣
0.797♣
0.723♣
0.764♣
0.710♣
0.780♣
0.742♣
0.797♣
0.782♣
0.819♣
0.757♣
0.853♣
0.791♣
0.654♣

0.634
0.648
-0.113
-0.055
0.637
0.797
0.643
0.835
0.647
0.841
-0.453
-0.516
-0.420
-0.516
0.785♣
0.846♣
0.762♣
0.830♣
0.765♣
0.841♣
0.795♣
0.846♣
0.831♣
0.874♣
0.811♣
0.894♣
0.763♣
0.626♣

0.582
0.648
0.674
0.725
0.597
0.753
0.612
0.720
0.611
0.714
-0.430
-0.473
-0.328
-0.451
0.621
0.632
0.778
0.768
0.793
0.830
0.876
0.791
0.852
0.762
0.557
0.655
0.756♣
0.747♣

0.649
0.703
0.767
0.819
0.659
0.797
0.673
0.791
0.672
0.786
-0.513
-0.555
-0.412
-0.522
0.699
0.687
0.848
0.846
0.847
0.857
0.921
0.846
0.896
0.825
0.641
0.702
0.822♣
0.819♣

Table 9: Overview of correlations between reference-based metrics and human judgments. We highlight the highest
score in bold and the second-highest score with underlines. ♣ We remove unchanged reference sentences for higher
correlations due to low-quality annotations. Otherwise, negative correlations are possible.

Metric

ERRANT

CLEME-dependent

SentCLEME-dependent

CLEME-independent

SentCLEME-independent

TP
FP
FN
P
R
F0.5

AMU
483
795
1934
37.79
19.98
32.08

CAMB
725
1329
1886
35.30
27.77
33.48

CUUI
607
985
1946
38.13
23.78
34.02

IITB
28
65
2064
30.11
1.34
5.68

INPUT
0
0
2070
100.0
0.00
0.00

IPN
52
488
2078
9.63
2.44
6.06

NTHU
409
991
1976
29.21
17.15
25.61

PKU
294
697
2007
29.67
12.78
23.46

POST
508
1152
1985
30.60
20.38
27.81

RAC
319
794
2044
28.66
13.50
23.40

SJTU
104
261
2036
28.49
4.86
14.44

UFC
36
14
2069
72.00
1.71
7.81

UMC
311
774
2020
28.66
13.34
23.31

TP
w/o LW
FP
w/o LW
FN
w/o LW
TN
P
R
F0.5
P
R
F0.5

314
382
872
815
1182
1345
6312
26.45
20.97
25.14
63.05
48.87
36.24

482
588
1392
1303
987
1132
6347
25.74
32.84
26.90
41.07
59.94
32.94

379
471
1034
964
1169
1333
6245
26.81
24.48
26.31
57.60
51.21
37.39

17
22
72
67
1564
1751
6313
19.29
1.09
4.45
95.27
32.37
31.51

0
0
0
0
1592
1782
6308
100.0
0.00
0.00
100.0
31.33
31.33

33
39
529
488
1445
1634
6412
5.85
2.22
4.41
67.45
36.07
23.25

266
330
975
905
1191
1366
6295
21.42
18.23
20.69
55.17
49.71
32.24

195
246
776
709
1259
1426
6314
20.06
13.39
18.24
63.62
44.84
32.56

333
412
1246
1144
1158
1333
6449
21.07
22.31
21.31
53.26
50.61
33.34

203
254
782
782
1278
1453
6310
20.60
13.71
18.72
65.05
44.57
32.37

69
85
292
272
1471
1657
6324
19.02
4.45
11.50
82.90
36.06
31.93

24
32
19
18
1583
1772
6280
56.40
1.52
6.85
98.70
32.15
32.30

213
216
844
788
1266
1439
6377
20.14
14.40
18.65
61.78
44.43
31.46

TP
w/o LW
FP
w/o LW
FN
w/o LW
TN
P
R
F0.5
P
R
F0.5

318
388
864
809
928
1029
6629
26.90
25.53
26.61
65.36
57.20
42.00

488
596
1382
1295
701
778
6701
26.11
41.06
28.16
45.39
70.15
39.63

392
487
1016
948
884
984
6597
27.85
30.71
28.38
60.92
60.76
43.76

17
22
72
67
1362
1497
6567
19.29
1.25
4.97
95.27
36.87
35.49

0
0
0
0
1393
1530
6560
100.0
0.00
0.00
100.0
35.29
35.29

33
39
529
488
1246
1382
6664
5.85
2.57
4.66
67.51
40.56
25.90

272
338
965
897
937
1045
6617
22.00
22.52
22.10
57.44
58.08
38.13

196
248
773
707
1022
1129
6611
20.23
16.10
19.24
65.03
52.20
37.43

339
420
1236
1136
883
990
6793
21.50
27.72
22.51
56.26
59.83
39.38

204
255
781
781
1025
1135
6628
20.69
16.59
19.71
66.65
52.14
37.04

69
85
292
272
1266
1398
6583
19.02
5.14
12.35
83.17
41.31
36.25

24
32
19
18
1372
1506
6546
56.40
1.75
7.77
98.70
36.59
36.48

214
262
843
787
1026
1136
6680
20.22
17.23
19.54
63.36
51.94
36.59

Table 10: Detailed evaluation results across 13 GEC systems on CoNLL-2014.

6187

Chunk 1
Source
Ref. 1
Ref. 2
Ref. 3
Ref. 4
Ref. 5
Ref. 6
Ref. 7
Ref. 8
Ref. 9
Ref. 10

If
If
If
If
If
If
If
If
If
If
If

Chunk 2

family do

Chunk 3
not
not
not
not
not
not
not
not
not
not
not

Chunk 4

Chunk 5

Chunk 6

Chunk 7

their family then
their family then
their family then
from your family then
their family , then
their family then
their family
their family then
their family ,
help then
their family , then

who else
who else
who else
who else
who else
who else
who else
who else
who else
who else
who else

that are
will be
would be
is
will be
will be
would be
will be
is
would be
is

willing to do that ?
willing to do that ?
willing to do that ?
willing to do that ?
willing to do that ?
willing to do that ?
willing to do that ?
willing to do that ?
willing to do that ?
willing to do that ?
willing to do that ?

Table 11: A case of correction independence. We apply chunk partition to the source and all the references.

Source
Ref. 1
Ref. 2
Ref. 3
Ref. 4

Source
Ref. 1
Ref. 2
Ref. 3
Ref. 4

Chunk 1
One person if do n’t
If a person does n’t
If one person does not
If one person does n’t
If one person does n’t

Source
Ref. 1
Ref. 2
Ref. 3

Source
Ref. 1
Ref. 2
Ref. 3
Ref. 4

Chunk 1
所以
所以
所以

Chunk 1
For not
Not for
Do not
Car not for
Can not

Chunk 2
have good health
have good health
have good health
have good health
have good health

Chunk 1
今天
今天

Chunk 3
店
店
店
店

Chunk 3
car
with a car
in the car
the car

Chunk 3
that means
,
, that means they could lose
, that means they could lose
, that means

Chunk 2
听天气预报说
听天气预报说
听天气预报说
听天气预报说

Chunk 2
我从小到现在在这些快餐
我从小到现在在这些快餐
我从小到现在在这些快餐
我从小到现在在这些快餐
我从小到现在在这些快餐

Chunk 2
use
use
use
use
use

Chunk 3
今
今
今

Chunk 4
天
天
天
天

Chunk 4
吃饭的机会很少
吃饭的机会很少
吃饭的机会很少
吃饭的机会很少
吃饭的机会很少

Chunk 4
.
.
.
.
.

Chunk 4
so many things
so many things
so many things
so many things
so many things

Chunk 5
还有天气
天气
气还会变
天气还会变

Chunk 5
。
。
。
，所以
，所以

Chunk 5
they could lost
could be lost

they could lost

Chunk 6
.
.
.
.
.

Chunk 6
冷。
冷。
冷。
冷。

Chunk 6
对我来说每
对我来说每
对我来说每
对我来说每
对我来说每

Chunk 7
次
顿
次吃
次吃
顿

Chunk 8
饭都很重要。
饭都很重要。
饭都很重要。
饭都很重要。
饭都很重要。

Table 12: More cases of chunk partition. These tables are automatically generated by CLEME. The first two cases
are from JELEG-dev, and the next two cases are from MuCGEC-dev.

6188

E

Correction Independence

We introduce the term correction independence
to describe a pair of chunks where the correction
of each chunk is not related to the correction of
the other, as illustrated in Table 11. Specifically,
chunk 2 and chunk 4 are considered correctiondependent because the correction of chunk 2 family
do from Ref.9 must be matched with the correction
of chunk 4 help then from Ref.9. However, chunk
6 is correction-independent with chunk 2 (or 4)
since the correction of chunk 6 has no impact on
the correction of chunk 2 (or 4).

F

More cases

We list more cases in Table 12, which involve
JFLEG (Napoles et al., 2017) for English, and
MuCGEC (Zhang et al., 2022) for Chinese.

6189

