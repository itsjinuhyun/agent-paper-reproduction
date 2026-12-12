# CharacTer: Translation Edit Rate on Character Level (WMT 2016)

Full paper text (including references and appendices), extracted automatically from the PDF (https://aclanthology.org/W16-2342/). Extraction may have layout artifacts (two-column text, tables flattened).

CharacT ER: Translation Edit Rate on Character Level
Weiyue Wang, Jan-Thorsten Peter, Hendrik Rosendahl, Hermann Ney
Human Language Technology and Pattern Recognition, Computer Science Department
RWTH Aachen University, 52056 Aachen, Germany
<surname>@i6.informatik.rwth-aachen.de

Abstract

metric not only provides the most reliable basis for
machine translation systems, but also can be applied as the optimizing criterion in the parameter
tuning step like B LEU. Thus, a good evaluation
metric should demonstrate accuracy, universality
and applicability.
In order to evaluate the applicability of different evaluation metrics, the correlation with human
judgement is calculated. Currently the most common techniques for calculating the correlation between human and automatic evaluations are the
Spearman’s rank correlation coefficient (Spearman, 1904) and the Pearson product-moment correlation coefficient (Pearson, 1895).
In the recent past, several groups have reported
further evaluation metrics, such as B EER (Stanojević and Sima’an, 2014) and CHR F (Popović,
2015), which actually outperformed the classic
B LEU and T ER metrics on Spearman and Pearson
correlation with human judgement. In this work,
we propose a novel translation edit rate on character level (CharacT ER), which achieves a better correlation on the system-level for four different morphologically rich languages compared to
B EER and CHR F. In addition, we also found that
if we apply the hypothesis sentence length instead
of reference sentence length to normalize the edit
distance, the correlations of T ER and CharacT ER
are improved by up to 9% on different languages.

Recently, the capability of character-level
evaluation measures for machine translation output has been confirmed by several
metrics. This work proposes translation
edit rate on character level (CharacT ER),
which calculates the character level edit
distance while performing the shift edit
on word level. The novel metric shows
high system-level correlation with human
rankings, especially for morphologically
rich languages. It outperforms the strong
CHR F by up to 7% correlation on different metric tasks. In addition, we apply the hypothesis sentence length for normalizing the edit distance in CharacT ER,
which also provides significant improvements compared to using the reference
sentence length.

1

Introduction

The approaches for automatic evaluation of machine translation facilitated the development of
statistical machine translation. They provide objective evaluation criteria for the translation results, and avoid the tedious and expensive manual
evaluation. Currently the most commonly applied
evaluation measures are the Bilingual Evaluation
Understudy (B LEU) (Papineni et al., 2002) and the
Translation Edit Rate (T ER) (Snover et al., 2006)
evaluation indicators. Most of the researchers use
B LEU and T ER as the primary metrics for evaluating their translation hypotheses.
The aim of the machine translation evaluation
is to properly and objectively reflect the achievements and the functionality of machine translation.
Through the evaluation, the developers of machine
translation systems can learn the problems of the
system and keep improving them. The evaluation

2

Related Work

The most related work is the widely applied T ER
metric (Snover et al., 2006), which evaluates the
amount of necessary editing to adjust a hypothesis
so that it is accurately equal to a reference translation. Compared to the Word Error Rate (W ER),
T ER introduced a shift edit on top of the Levenshtein distance, since in many languages different
sequence orders are allowed. A hypothesis with
505

Proceedings of the First Conference on Machine Translation, Volume 2: Shared Task Papers, pages 505–510,
Berlin, Germany, August 11-12, 2016. c 2016 Association for Computational Linguistics

another sequence order is not necessarily a bad
translation. The T ER is calculated by normalizing the total cost of edits over the entire sentence.
The CharacT ER inherits the word-level shift technique applied in T ER and splits the shifted words
into characters to calculate the edit distance.
This work is mainly motivated by (Popović,
2015), who proposed to apply character n-grams
for automatic machine translation evaluation and
achieved promising correlations. In this work, we
will demonstrate that the T ER on character level
can also show a good performance, especially for
morphologically rich languages, in which T ER
may miss matches due to various suffixes.
In addition to T ER and CHR F, several other
works are dedicated to the measurement of lexical
similarity. These include, the commonly applied
B LEU metric (Papineni et al., 2002), which calculates the geometric mean of the n-gram precision
in a hypothesis based on a reference, and the M E TEOR metric (Lavie and Agarwal, 2007), which
computes unigram overlaps between hypothesis
and reference sequences considering stem matches
and synonyms. The correlation of further evaluation metrics such as NIST (Doddington, 2002) and
B EER (Stanojević and Sima’an, 2014) with human
judgement are also presented in Section 4.

3

based on searching matched phrases between hypothesis and reference. Since the alphabet size in
each language is very limited compared to the vocabulary size, characters are more likely to match
each other than words, and thus the shift edit on
the character level may corrupt words into meaningless pieces (Figure 1).
Besides the misplacement, the computational
time is another big issue for directly applying T ER
on the character level. On the word level, we
go through the hypothesis and compare the current word with each word in the reference. If a
matched word is found at a different position in
the reference, the succeeding words of the current
word will be iteratively compared, in order to discover the longest matched phrases. This procedure becomes expensive on character level. The
much higher matching probability of characters
compared to words will result in many computations. For instance, for the example sentence in
Figure 1, the computational time of the C ER is 44
times as much as that of the T ER.
In order to counter these issues, we applied a
heuristic to calculate the translation edit rate on
character level. Instead of shifting characters, we
adopt the shift edit on word level as for calculating
the T ER. Then the shifted hypothesis sequence is
split into characters and the Levenshtein distance
is computed. In this way the computational time
only increases by about 10% in our experiments.
Note that here we consider the spaces in each sentence as extra characters, unlike in CHR F, since
the correlation scores (Table 1) confirm the utility
of this variant. We applied two different shift or
phrase matching criteria: Two words are considered to be matched if

Character Level Edit Rate

Similar to T ER, CharacT ER is specified as the
minimum number of character edits required to
adjust a hypothesis, so that it absolutely matches
the reference, normalized by the length of the hypothesis sentence (Equation 1). Note that here we
apply the hypothesis instead of reference sentence
length for normalization.
CharacT ER =

3.1

1. they are exactly the same,

shift cost + edit distance
(1)
#characters in the hypothesis sentence

2. or the edit distance between them is below a
threshold value.

Shift Edit

The first variant is the same as the phrase matching criterion in T ER. In the second variant, the
aim of introducing the threshold is to capture
word pairs with the same stem, like code and
codes. For the example in Figure 1, if we set a
distance threshold to be 1, the shifted hypothesis
sentence will be:
saudis the denied this week
information published in the new
your times
where saudis and the changed their positions

Unlike in speech or handwriting recognition, the
Character Error Rate (C ER) was not widely applied in machine translation. That is mainly because the shift edit is introduced for the translation
metric, which is not necessary in speech recognition. In the calculation of T ER, a greedy search
is applied to discover the batch of shifts, by picking out the shift which most decreases the edit distance over and over again, until no more advantageous shifts exist. In other words, the shift edit is
506

ref :

saudi arabia denied this week information published in the american new york
times

hyp :

this week the saudis denied information published in the new york times

TE R :

the saudis denied this week information published in the new york times

CE R :

saudittis denied nhis week formation published in the nehew york times

Figure 1: The hypothesis sentence after shift edit according to T ER and C ER technique. The characters
marked with red color are the ones which are misplaced by the character level shift edit.
tences:

resulting in a smaller edit distance in this case.
Based on the fact that the tolerance should be
the same for long and short words, we applied
absolute distances instead of ratios. For instance,
if we use an error rate of 0.2 as the threshold
value, words eat and eats are not considered
to be matched, while words translation and
transition will be matched. This issue can be
fixed if we use an absolute edit distance equal to 1
as the threshold.

ref : this is actually an estimate
hyp1 : this is in fact an estimate
hyp2 : indeed this is an estimate
Compared to the reference sentence, the edit distances of both hyp1 and hyp2 are 2. Normalizing
over the reference length results in T ER = 52 = 0.4
for both hypotheses, whereas using the hypothesis
length provides different results for them, equal to
0.33 and 0.4 respectively.
We also used other normalizer, such as the average, maximum or minimum length of reference
and hypothesis sentence. We also calculated a
CharacT ER based on the entire data set, for which
we sum up the edit distances of all sentences and
also normalize the sum over the number of characters in the whole data set. According to our experimental results (Table 1) of the human correlation
scores, normalizing using hypothesis length outperforms the other options, which is the case in
all conducted experiments for both T ER and our
CharacT ER. We suppose that human prefers the
longer one, if two translations have equal quality. In addition, we note that in our translation experiments the default T ER setup is heavily influenced by the hypothesis length: With the
same B LEU score, a shorter translation normally
achieves lower T ER. The normalization over the
hypothesis sentence length can effectively counter
this issue.

Another variant is the shift cost. In the calculation of T ER, the shift of one entire phrase
has a cost of 1, no matter how far this phrase
moves. This penalty would be too mild for
CharacT ER, since the costs of insertions, deletions and substitutions become much larger on
character level. Thus, we apply the average
word length of the shifted phrase as the cost.
For instance, the shift cost of phrase the day
before yesterday will be 3+3+6+9
= 5.25.
4
We also tried other possible costs, such as a fixed
value or average word length of the whole data set.
The experimental results are shown in Section 4.1.
3.2

Normalization

Both W ER and T ER techniques utilize a normalization over the reference sentence length by default, because the length of reference sentences
stays unchanged, while different systems provide different translations with different hypothesis sentence lengths. In this case, the same edit distance of two hypotheses to the reference also indicates that they have the same T ER, and the length
of different translations is not taken into consideration. In this work we take advantage of other
normalization alternatives.

4

Experiments

The evaluation metrics are correlated with human
rankings by means of Spearman’s rank correlation
coefficient for the WMT13 task (Macháček and
Bojar, 2013) and Pearson product-moment correlation coefficient for the WMT14 task (Macháček
and Bojar, 2014) and WMT15 task (Stanojević et
al., 2015) on the system level. Through the experiments we aim to investigate the following points:

First we used the hypothesis sentence length for
the normalization. That means, with the same edit
distance, the longer hypothesis results in a smaller
error rate. For instance, let us consider the following reference and corresponding hypothesis sen-

• What is the most suitable threshold value to
507

identify the phrase matching?
• What shift cost should we apply?

• Which normalizer performs better?

• How does CharacT ER perform compared to
other metrics?
4.1

Comparison of different variants

First of all we would like to find out which is the
best variant of the CharacT ER. We conduct experiments on different shift costs and normalizers
as described in Section 3, the correlation scores
on different metric tasks are shown in Table 1.
basic setup indicates the default setup of our
metric, namely using the average length of the
shifted words as the shift cost, considering only
the exactly same words or phrases as matching and
normalizing by length of each reference sentence.
Other variants have the following meaning:

T ER
+ hyp

WMT13
en-*
*-en
0.824 0.805
0.842 0.894

WMT14
en-*
*-en
0.795 0.852
0.860 0.853

basic setup
+ w/o space
+ threshold 1
+ threshold 2
+ shift 1
+ shift 3
+ shift 5
+ average
+ max
+ hyp
+ whole
+ threshold 1

0.857
0.837
0.880
0.867
0.836
0.849
0.839
0.917
0.908
0.925
0.927
0.934

0.833
0.833
0.882
0.865
0.820
0.830
0.836
0.871
0.849
0.908
0.896
0.916

0.832
0.796
0.839
0.822
0.813
0.824
0.818
0.913
0.918
0.928
0.931
0.928

0.868
0.847
0.876
0.855
0.847
0.860
0.866
0.928
0.918
0.930
0.916
0.938

Table 1: Average correlations on WMT13 (Spearman) and WMT14 (Pearson) tasks for different
variants of CharacT ER. en-* indicates the average correlation for translations out of English,
while *-en the translations into English. The best
results in each direction are in bold.

w/o space leaving out spaces in sentences
threshold the threshold edit distance to identify

word matching
shift the shift cost of a phrase

• threshold value 1 to identify word matching

average normalization over the average length

of hypothesis and reference sentences

• average length of shifted words as shift cost

max normalization

over the maximum
length of hypothesis and reference
sentences

• hypothesis sentence length for normalization
• spaces in each sentence as extra characters

hyp normalization over length of the hy-

pothesis sentence

4.2

whole sum and normalization at the data set

Comparison with other metrics

In this part the comparisons among different evaluation metrics are conducted. The correlations on
different language pairs for the CharacT ER metric
along with the three mostly applied metrics B LEU,
T ER and M ETEOR, as well as the well-performing
metrics for the corresponding tasks, are demonstrated in Table 2. The CharacT ER metric performs quite well for out of English direction, especially on English→Russian, English→German
and English→French tasks. On average we get
up to 7% improvement compared to other strong
metrics. It is noteworthy that on the WMT14
English→German task the CharacT ER still provides a strong correlation, while other automatic
metrics are negatively influenced by a large number of engaged systems of comparable quality.
Additionally we list the best performing metrics
in the WMT16 metrics task (Bojar et al., 2016)
in Table 3. CharacT ER surpasses other strong

level instead of the sentence level
We also conducted experiments on other variants
and variant combinations, such as other threshold
values or shift costs. Only the variants with relative high correlation are presented in Table 1.
First of all, using the hypothesis sentence
length as normalizer provides considerable improvements for both CharacT ER and T ER. Thus,
we initiate to apply the hypothesis sentence length
for normalizing not only our CharacT ER but also
the widely-used T ER. Besides that, using an edit
distance threshold also achieves significant improvements, while other configuration variants do
not seem to be helpful. Thus on the following
demonstrated experiments as well as on the shared
metric task 2016, the configuration of CharacT ER
is organized as follows (the row with a cyan background in Table 1):
508

WMT13
CharacT ER
CHR F31
SIMPBLEU2
B LEU
T ER
M ETEOR

en-fr
0.944
0.914
0.924
0.917
0.912
0.924

en-de
0.926
0.919
0.925
0.832
0.854
0.879

en-es
0.916
0.758
0.830
0.764
0.753
0.780

en-cs
0.926
0.895
0.867
0.895
0.860
0.937

en-ru
0.957
0.820
0.710
0.657
0.538
0.569

avg.
0.934
0.861
0.851
0.813
0.783
0.818

fr-en
0.966
0.984
0.978
0.989
0.951
0.984

de-en
0.952
0.980
0.936
0.902
0.833
0.961

es-en
0.953
0.986
0.923
0.895
0.825
0.979

cs-en
0.938
0.991
0.909
0.936
0.800
0.964

ru-en
0.830
0.889
0.798
0.695
0.581
0.789

avg.
0.928
0.966
0.909
0.883
0.798
0.935

WMT14
CharacT ER
CHR F3
NIST3
B LEU
T ER
M ETEOR

en-fr
0.957
0.937
0.941
0.937
0.954
0.941

en-hi
0.965
0.976
0.981
0.973
0.829
0.975

en-cs
0.974
0.978
0.985
0.976
0.978
0.976

en-ru
0.933
0.919
0.927
0.915
0.931
0.923

avg.∗
0.958
0.952
0.958
0.950
0.923
0.953

en-de
0.757
0.425
0.200
0.216
0.324
0.263

fr-en
0.976
0.971
0.955
0.952
0.952
0.975

de-en
0.957
0.938
0.811
0.832
0.775
0.927

hi-en
0.927
0.597
0.784
0.956
0.618
0.457

cs-en
0.986
0.974
0.983
0.909
0.976
0.980

ru-en
0.844
0.816
0.800
0.789
0.809
0.805

avg.
0.938
0.859
0.867
0.888
0.826
0.829

WMT15
CharacT ER
CHR F3
B EER4
B LEU
T ER
M ETEOR

en-fr
0.942
0.932
0.961
0.948
0.948
0.959

en-fi
0.854
0.878
0.808
0.602
0.614
0.760

en-de
0.955
0.848
0.879
0.573
0.564
0.650

en-cs
0.970
0.977
0.962
0.936
0.917
0.953

en-ru
0.982
0.946
0.970
0.841
0.883
0.892

avg.
0.941
0.916
0.916
0.780
0.785
0.843

fr-en
0.988
0.979
0.979
0.975
0.979
0.982

fi-en
0.888
0.903
0.965
0.929
0.872
0.950

de-en
0.972
0.956
0.946
0.865
0.890
0.953

cs-en
0.960
0.968
0.983
0.957
0.907
0.983

ru-en
0.884
0.898
0.971
0.851
0.907
0.976

avg.
0.939
0.941
0.969
0.915
0.911
0.969

Table 2: System-level correlations of automatic evaluation metrics and the official WMT human scores.
The best results in each direction are in bold. We calculated the CharacT ER and CHR F3 scores and cited
the other scores from the WMT metric papers (Macháček and Bojar, 2013; Macháček and Bojar, 2014;
Stanojević et al., 2015).
∗ English→German scores are not included in the averages of the WMT14 metrick task.
1 CHR F3 (Popović, 2015)
2 SIMPBLEU-RECALL (Song et al., 2013)
3 NIST (Doddington, 2002)
4 B EER (Stanojević and Sima’an, 2014)
WMT16
CharacT ER
MPEDA
CHR F3
U OW.R E VA L
B EER
WORD F3

en-cs
0.779
0.977
0.935
0.972
0.989

en-de
0.915
0.684
0.745
0.732
0.768

en-fi
0.933
0.944
0.974
0.940
0.901

en-ro
0.959
0.786
0.818
0.947
0.931

en-ru
0.954
0.856
0.936
0.906
0.836

en-tr
0.930
0.860
0.916
0.956
0.714

cs-en
0.997
0.996
0.991
0.993
0.996
0.991

de-en
0.985
0.956
0.958
0.949
0.949
0.898

fi-en
0.921
0.967
0.946
0.958
0.964
0.786

ro-en
0.970
0.938
0.915
0.919
0.908
0.909

ru-en
0.955
0.986
0.981
0.990
0.986
0.955

tr-en
0.799
0.972
0.918
0.977
0.981
0.803

Table 3: The preliminary results of the WMT16 metrics task: Absolute Pearson correlation of out-ofEnglish and to-English system-level metric scores. All results are cited from (Bojar et al., 2016).
metrics on half of the language pairs. It performs especially well for English↔German and
English↔Romanian. The results in Table 2 and
3 show that the CharacT ER outperforms all other
metrics on English→German by a large margin.

5

CharacT ER represents a metric with high human
correlations on the system-level, especially for the
morphologically rich languages, which benefits
from the character level information. We show
the promising performance, while the concept is
simple and straightforward. It is also noteworthy
that the hypothesis sentence length is a better normalizer for both T ER and CharacT ER compared
to the reference sentence length. As future work,

Conclusions

The experimental results showed in this paper exhibit that the translation edit rate on character level
509

we would like to apply CharacT ER as optimization
criterion and conduct more experiments on nonEuropean languages such as Chinese and Arabic.

of translation edit rate with targeted human annotation. In Proceedings of the Conference of the Association for Machine Translation in the Americas,
pages 223–231, Cambridge, MA, USA, August.

Acknowledgments

Xingyi Song, Trevor Cohn, and Lucia Specia. 2013.
BLEU deconstructed: Designing a better MT evaluation metric. In Proceedings of the 14th International Conference on Intelligent Text Processing and
Computational Linguistics, Samos, Greece, March.

This paper has received funding from the European Union’s Horizon 2020 research and innovation programme under grant agreement no 645452
(QT21).

Charles Spearman. 1904. The Proof and Measurement
of Association between Two Things. The American
Journal of Psychology, 15:72–101, January.

References

Miloš Stanojević and Khalil Sima’an. 2014. BEER:
BEtter Evaluation as Ranking. In Proceedings of the
Ninth Workshop on Statistical Machine Translation,
pages 414–419, Baltimore, MA, USA, June.

Ondřej Bojar, Yvette Graham, Amir Kamran, and
Miloš Stanojević. 2016. Results of the WMT16
Metrics Shared Task.
In Proceedings of the
First Conference on Statistical Machine Translation,
Berlin, Germany, August.

Miloš Stanojević, Amir Kamran, Philipp Koehn, and
Ondřej Bojar, 2015. Results of the WMT15 Metrics
Shared Task. Association for Computational Linguistics.

George Doddington. 2002. Automatic Evaluation
of Machine Translation Quality Using N-gram Cooccurrence Statistics. In Proceedings of the Second International Conference on Human Language
Technology Research, pages 128–132, San Diego,
CA, USA, March.
Alon Lavie and Abhaya Agarwal. 2007. METEOR:
An automatic metric for mt evaluation with high levels of correlation with human judgments. In Proceedings of the ACL 2007 Workshop on Statistical Machine Translation, pages 228–231, Prague,
Czech Republic, June.
Matouš Macháček and Ondřej Bojar. 2013. Results of
the WMT13 metrics shared task. In Proceedings of
the Eighth Workshop on Statistical Machine Translation, pages 45–51, Sofia, Bulgaria, August.
Matouš Macháček and Ondřej Bojar. 2014. Results of
the WMT14 metrics shared task. In Proceedings of
the Ninth Workshop on Statistical Machine Translation, pages 293–301, Baltimore, MA, USA, June.
Kishore Papineni, Salim Roukos, Todd Ward, and WeiJing Zhu. 2002. BLEU: A Method for Automatic
Evaluation of Machine Translation. In Proceedings
of the 40th Annual Meeting on Association for Computational Linguistics, pages 311–318, Philadelphia,
PA, USA, July.
Karl Pearson. 1895. Notes on Regression and Inheritance in the Case of Two Parents. In Proceedings
of the Royal Society of London, volume 58, pages
240–242, London, UK, June.
Maja Popović. 2015. CHRF: Character n-gram
F-Score for Automatic MT Evaluation. In Proceedings of the Tenth Workshop on Statistical Machine Translation, pages 392–395, Lisboa, Portugal,
September.
Matthew Snover, Bonnie Dorr, Richard Schwartz, Linnea Micciulla, and John Makhoul. 2006. A study

510

