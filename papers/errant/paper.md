# Automatic Annotation and Evaluation of Error Types for Grammatical Error Correction (ACL 2017)

Full paper text (including references and appendices), extracted automatically from the PDF (https://aclanthology.org/P17-1074/). Extraction may have layout artifacts (two-column text, tables flattened).

Automatic Annotation and Evaluation of Error Types
for Grammatical Error Correction
Christopher Bryant

Mariano Felice
Ted Briscoe
ALTA Institute
Computer Laboratory
University of Cambridge
Cambridge, UK
{cjb255, mf501, ejb}@cl.cam.ac.uk

Abstract

to non-native learners. Given that different corpora are also annotated according to different standards, we also attempted to standardise existing
datasets under a common error type framework.
Our approach consists of two main steps. First,
we automatically extract the edits between parallel original and corrected sentences by means of a
linguistically-enhanced alignment algorithm (Felice et al., 2016) and second, we classify them according to a new, rule-based framework that relies solely on dataset-agnostic information such as
lemma and part-of-speech. We demonstrate the
value of our approach, which we call the ERRor
ANnotation Toolkit (ERRANT)1 , by carrying out
a detailed error type analysis of each system in
the CoNLL-2014 shared task on grammatical error correction (Ng et al., 2014).
It is worth mentioning that despite an increased interest in GEC evaluation in recent years
(Dahlmeier and Ng, 2012; Felice and Briscoe,
2015; Bryant and Ng, 2015; Napoles et al., 2015;
Grundkiewicz et al., 2015; Sakaguchi et al., 2016),
ERRANT is the only toolkit currently capable of
producing error types scores.

Until now, error type performance for
Grammatical Error Correction (GEC) systems could only be measured in terms of
recall because system output is not annotated. To overcome this problem, we introduce ERRANT, a grammatical ERRor
ANnotation Toolkit designed to automatically extract edits from parallel original
and corrected sentences and classify them
according to a new, dataset-agnostic, rulebased framework. This not only facilitates
error type evaluation at different levels of
granularity, but can also be used to reduce
annotator workload and standardise existing GEC datasets. Human experts rated
the automatic edits as “Good” or “Acceptable” in at least 95% of cases, so we applied ERRANT to the system output of the
CoNLL-2014 shared task to carry out a detailed error type analysis for the first time.

1

Introduction

Grammatical Error Correction (GEC) systems are
often only evaluated in terms of overall performance because system hypotheses are not annotated. This can be misleading however, and a system that performs poorly overall may in fact outperform others at specific error types. This is significant because a robust specialised system is actually more desirable than a mediocre general system. Without an error type analysis however, this
information is completely unknown.
The main aim of this paper is hence to rectify this situation and provide a method by which
parallel error correction data can be automatically
annotated with error type information. This not
only facilitates error type evaluation, but can also
be used to provide detailed error type feedback

2

Edit Extraction

The first stage of automatic annotation is edit extraction. Specifically, given an original and corrected sentence pair, we need to determine the start
and end boundaries of any edits. This is fundamentally an alignment problem:
We took a guide tour on
center city
.
We took a guided tour of the city
center .

Table 1: A sample alignment between an original
and corrected sentence (Felice et al., 2016).
1

https://github.com/chrisjbryant/errant

793
Proceedings of the 55th Annual Meeting of the Association for Computational Linguistics, pages 793–805
Vancouver, Canada, July 30 - August 4, 2017. c 2017 Association for Computational Linguistics
https://doi.org/10.18653/v1/P17-1074

The first attempt at automatic edit extraction
was made by Swanson and Yamangil (2012), who
simply used the Levenshtein distance to align parallel original and corrected sentences. As the
Levenshtein distance only aligns individual tokens however, they also merged all adjacent nonmatches in an effort to capture multi-token edits.
Xue and Hwa (2014) subsequently improved on
Swanson and Yamangil’s work by training a maximum entropy classifier to predict whether edits
should be merged or not.
Most recently, Felice et al. (2016) proposed a new method of edit extraction using a
linguistically-enhanced alignment algorithm supported by a set of merging rules. More specifically, they incorporated various linguistic information, such as part-of-speech and lemma, into the
cost function of the Damerau-Levenshtein2 algorithm to make it more likely that tokens with similar linguistic properties aligned. This approach
ultimately proved most effective at approximating
human edits in several datasets (80-85% F1 ), and
so we use it in the present study.

ment errors depending on whether tokens were
inserted, deleted or substituted. Finally, we extended our approach to classify errors that are
not well-characterised by POS, such as Spelling
or Word Order, and ultimately assigned all error
types based solely on automatically-obtained, objective properties of the data.
In total, we wrote roughly 50 rules. While many
of them are very straightforward, significant attention was paid to discriminating between different
kinds of verb errors. For example, despite all having the same correction, the following sentences
contain different types of common learner errors:

3

To handle these cases, we hence wrote the following ordered rules:

(a) He IS asleep now.
(b) He iss asleep now.
(c) He has asleep now.

[iss → is]: spelling
[has → is]: verb

(d) He being asleep now. [being → is]: form
(e) He was asleep now.
(f) He are asleep now.

Automatic Error Typing

Having extracted the edits, the next step is to assign them error types. While Swanson and Yamangil (2012) did this by means of maximum
entropy classifiers, one disadvantage of this approach is that such classifiers are biased towards
their particular training corpora. For example, a
classifier trained on the First Certificate in English
(FCE) corpus (Yannakoudakis et al., 2011) is unlikely to perform as well on the National University of Singapore Corpus of Learner English (NUCLE) (Dahlmeier and Ng, 2012) or vice versa, because both corpora have been annotated according
to different standards (cf. Xue and Hwa (2014)).
Instead, a dataset-agnostic error type classifier is
much more desirable.
3.1

[IS → is]: orthography

[was → is]: tense
[are → is]: SVA

1. Are the lower case forms of both sides of the
edit the same? (a)
2. Is the original token a real word? (b)
3. Do both sides of the edit have the same
lemma? (c)
4. Is one side of the edit a gerund (VBG) or participle (VBN)? (d)
5. Is one side of the edit in the past tense
(VBD)? (e)
6. Is one side of the edit in the 3rd person
present tense (VBZ)? (f)

A Rule-Based Error Type Framework

While the final three rules could certainly be reordered, we informally found the above sequence
performed best during development. It is also
worth mentioning that this is a somewhat simplified example and that there are additional rules to
discriminate between auxiliary verbs, main verbs
and multi verb expressions. Nevertheless, the
above case exemplifies our approach, and a more
complete description of all rules is provided with
the software.

To solve this problem, we took inspiration from
Swanson and Yamangil’s (2012) observation that
most error types are based on part-of-speech
(POS) categories, and wrote a rule to classify an
edit based only on its automatic POS tags. We
then added another rule to similarly differentiate between Missing, Unnecessary and Replace2
Damerau-Levenshtein is an extension of Levenshtein
that also handles transpositions; e.g. AB→BA

794

Code
ADJ

Meaning
Adjective

ADJ:FORM
ADV
CONJ
CONTR
DET

Adjective Form
Adverb
Conjunction
Contraction
Determiner

MORPH
NOUN

Morphology
Noun

NOUN:INFL
NOUN:NUM
NOUN:POSS

Noun Inflection
Noun Number
Noun Possessive

ORTH

Orthography

OTHER
PART
PREP
PRON
PUNCT
SPELL
UNK
VERB

Other
Particle
Preposition
Pronoun
Punctuation
Spelling
Unknown
Verb

VERB:FORM

Verb Form

VERB:INFL
VERB:SVA

Verb Inflection
Subject-Verb Agreement

VERB:TENSE
WO

Verb Tense
Word Order

Description / Example
big → wide
Comparative or superlative adjective errors.
goodest → best, bigger → biggest, more easy → easier
speedily → quickly
and → but
n’t → not
the → a
Tokens have the same lemma but nothing else in common.
quick (adj) → quickly (adv)
person → people
Count-mass noun errors.
informations → information
cat → cats
friends → friend’s
Case and/or whitespace errors.
Bestfriend → best friend
Errors that do not fall into any other category (e.g. paraphrasing).
at his best → well, job → professional
(look) in → (look) at
of → at
ours → ourselves
!→.
genectic → genetic, color → colour
The annotator detected an error but was unable to correct it.
ambulate → walk
Infinitives (with or without “to”), gerunds (-ing) and participles.
to eat → eating, dancing → danced
Misapplication of tense morphology.
getted → got, fliped → flipped
(He) have → (He) has
Includes inflectional and periphrastic tense, modal verbs and passivization.
eats → ate, eats → has eaten, eats → can eat, eats → was eaten
only can → can only

Table 2: The list of 25 main error categories in our new framework with examples and explanations.
3.2

A Dataset-Agnostic Classifier

sentence is POS tagged, lemmatized, stemmed and
dependency parsed. We use spaCy3 v1.7.3 for all
but the stemming, which is performed by the Lancaster Stemmer in NLTK.4 Since fine-grained POS
tags are often too detailed for the purposes of error
evaluation, we also map spaCy’s Penn Treebank
style tags to the coarser set of Universal Dependency tags.5 We use the latest Hunspell GB-large
word list6 to help classify non-word errors. The
marked-up tokens in an edit span are then input to
the classifier and an error type is returned.

One of the key strengths of a rule-based approach is that by being dependent only on automatic mark-up information, our classifier is entirely dataset independent and does not require labelled training data. This is in contrast with machine learning approaches which not only learn
dataset specific biases, but also presuppose the existence of sufficient quantities of training data.
A second significant advantage of our approach
is that it is also always possible to determine
precisely why an edit was assigned a particular
error category. In contrast, human and machine
learning classification decisions are often much
less transparent.
Finally, by being fully deterministic, our approach bypasses bias effects altogether and should
hence be more consistent.
3.3

3.4

Error Categories

The complete list of 25 error types in our new
framework is shown in Table 2. Note that most
of them can be prefixed with ‘M:’, ‘R:’ or ‘U:’,
depending on whether they describe a Missing,
Replacement, or Unnecessary edit, to enable
3

https://spacy.io/
http://www.nltk.org/
5
http://universaldependencies.org/tagset-conversion/
en-penn-uposf.html
6
https://sourceforge.net/projects/wordlist/files/speller/
2017.01.22/
4

Automatic Markup

The prerequisites for our rule-based classifier are
that each token in both the original and corrected
795

Rater
1
2
3
4
5
OVERALL

evaluation at different levels of granularity (see
Appendix A for all valid combinations). This
means we can choose to evaluate, for example, only replacement errors (anything prefixed
by ‘R:’), only noun errors (anything suffixed
with ‘NOUN’) or only replacement noun errors
(‘R:NOUN’). This flexibility allows us to make
more detailed observations about different aspects
of system performance.
One caveat concerning error scheme design is
that it is always possible to add new categories
for increasingly detailed error types; for instance,
we currently label [could → should] a tense error,
when it might otherwise be considered a modal
error. The reason we do not call it a modal error, however, is because it would then become
less clear how to handle other cases such as [can
→ should] and [has eaten → should eat], which
might be considered a more complex combination
of modal and tense error. As it is impractical to
create new categories and rules to differentiate between such narrow distinctions however, our final
framework aims to be a compromise between informativeness and practicality.
3.5

Good
92.0%
89.5%
83.0%
84.5%
82.5%
86.3%

Acceptable
4.0%
6.5%
13.0%
11.0%
15.5%
10.0%

Bad
4.0%
4.0%
4.0%
4.5%
2.0%
3.7%

Table 3: The percent distribution for how each expert rated the appropriateness of the predicted error types. E.g. Rater 3 considered 83% of all predicted types to be “Good”.
Ng, 2015) and so we were more interested in overall judgements than specific disagreements.
The results from this evaluation are shown in
Table 3. Significantly, all 5 raters considered at
least 95% of the predicted error types to be either “Good” or “Acceptable”, despite the degree
of noise introduced by automatic edit extraction.
Furthermore, whenever raters judged an edit as
“Bad”, this could usually be traced back to a
POS or parse error; e.g. [ring → rings] might
be considered a NOUN:NUM or VERB:SVA error depending on whether the POS tagger considered both sides of the edit nouns or verbs. Interannotator agreement was also good at 0.724 κf ree
(Randolph, 2005).
In contrast, although incomparable on account
of the different metric and error scheme, the best
results using machine learning were between 5070% F1 (Felice et al., 2016). Ultimately however,
we believe the high scores awarded by the raters
validates the efficacy of our rule-based approach.

Classifier Evaluation

As our new error scheme is based solely on automatically obtained properties of the data, there
are no gold standard labels against which to evaluate classifier performance. For this reason, we instead carried out a small-scale manual evaluation,
where we simply asked 5 GEC researchers to rate
the appropriateness of the predicted error types for
200 randomly chosen edits in context (100 from
FCE-test and 100 from CoNLL-2014) as “Good”,
“Acceptable” or “Bad”. “Good’ meant the chosen
type was the most appropriate for the given edit,
“Acceptable” meant the chosen type was appropriate, but probably not optimum, while “Bad” meant
the chosen type was not appropriate for the edit.
Raters were warned that the edit boundaries had
been determined automatically and hence might
be unusual, but that they should focus on the
appropriateness of the error type regardless of
whether they agreed with the boundary or not.
It is worth stating that the main purpose of
this evaluation was not to evaluate the specific
strengths and weaknesses of the classifier, but
rather ascertain how well humans believed the predicted error types characterised each edit. GEC is
known to be a highly subjective task (Bryant and

4

Error Type Scoring

Having described how to automatically annotate
parallel sentences with ERRANT, we now also
have a method to annotate system hypotheses; this
is the first step towards an error type evaluation.
Since no scorer is currently capable of calculating
error type performance however (Dahlmeier and
Ng, 2012; Felice and Briscoe, 2015; Napoles et al.,
2015), we instead built our own.
Fortunately, one benefit of explicitly annotating system hypotheses is that it makes evaluation
much more straightforward. In particular, for each
sentence, we only need to compare the edits in the
hypothesis against the edits in each respective reference and measure the overlap. Any edit with the
same span and correction in both files is hence a
796

true positive (TP), while unmatched edits in the
hypothesis and references are false positives (FP)
and false negatives (FN) respectively. These results can then be grouped by error type for the purposes of error type evaluation.
Finally, it is worth noting that this scorer is
much simpler than other scorers in GEC which
typically incorporate edit extraction or alignment
directly into their algorithms. Our approach, on
the other hand, treats edit extraction and evaluation as separate tasks.
4.1

Team
AMU
CAMB
CUUI
IITB
IPN
NTHU
PKU
POST
RAC
SJTU
UFC
UMC

Gold Reference vs. Auto Reference

Before evaluating an automatically annotated hypothesis against its reference, we must also address another mismatch: namely that hypothesis edits must be extracted and classified automatically, while reference edits are typically extracted and classified manually using a different
framework. Since evaluation is now reduced to
a straightforward comparison between two files
however, it is especially important that the hypothesis and references are both processed in the same
way. For instance, a hypothesis edit [have eating
→ has eaten] will not match the reference edits
[have → has] and [eating → eaten] because the
former is one edit while the latter is two edits, even
though they equate to the same thing.
To solve this problem, we can reprocess the references in the same way as the hypotheses. In
other words, we can apply ERRANT to the references such that each reference edit is subject to the
same automatic extraction and classification criteria as each hypothesis edit. While it may seem unorthodox to discard gold reference information in
favour of automatic reference information, this is
necessary to minimise the difference between hypothesis and reference edits and also standardise
error type annotations.
To show that automatic references are feasible
alternatives to gold references, we evaluated each
team in the CoNLL-2014 shared task using both
types of reference with the M2 scorer (Dahlmeier
and Ng, 2012), the de facto standard of GEC
evaluation, and our own scorer. Table 4 hence
shows that there is little difference between the
overall scores for each team, and we formally
validated this hypothesis for precision, recall
and F0.5 by means of bootstrap significance
testing (Efron and Tibshirani, 1993). Ultimately,
we found no statistically significant difference

M2 Scorer
Gold
Auto
35.01 35.05
37.33 37.34
36.79 37.59
5.90
5.96
7.09
7.68
29.92 29.77
25.32 25.38
30.88 31.01
26.68 26.88
15.19 15.22
7.84
7.89
25.37 25.45

Our Scorer
Gold
Auto
31.95 32.25
33.39 34.01
33.32 34.64
5.67
5.74
5.86
6.14
25.62 25.66
23.40 23.60
27.54 27.99
22.83 23.15
14.85 14.89
7.84
7.89
23.08 23.52

Table 4: Overall scores for each team in CoNLL2014 using gold and auto references with both the
M2 scorer and our simpler edit comparison approach. All scores are in terms of F0.5 .
between automatic and gold references (1,000
iterations, p > .05) which leads us to conclude
that our automatic references are qualitatively as
good as human references.
4.2

Comparison with the M2 Scorer

Despite using the same metric, Table 4 also shows
that the M2 scorer tends to produce slightly higher
F0.5 scores than our own. This initially led us to
believe that our scorer was underestimating performance, but we subsequently found that instead
the M2 scorer tends to overestimate performance
(cf. Felice and Briscoe (2015) and Napoles et al.
(2015)).
In particular, given a choice between matching
[have eating → has eaten] from Annotator 1 or
[have → has] and [eating → eaten] from Annotator 2, the M2 scorer will always choose Annotator 2 because two true positives (TP) are worth
more than one. Similarly, whenever the scorer
encounters two false positives (FP) within a certain distance of each other,7 it merges them and
treats them as one false positive; e.g. [is a cat
→ are a cats] is selected over [is → are] and [cat
→ cats] even though these edits are best handled
separately. In other words, the M2 scorer exploits
its dynamic edit boundary prediction to artificially
maximise true positives and minimise false positives and hence produce slightly inflated scores.
7
The distance is controlled by the max unchanged words
parameter which is set to 2 by default.

797

Type
Missing
Replacement
Unnecessary

P
43.94
37.22
-

AMU
R
14.32
26.92
-

F0.5
31.08
34.57
-

P
45.96
37.53
25.51

CAMB
R
F0.5
29.71 41.43
28.12 35.18
27.47 25.88

P
26.37
45.90
34.20

CUUI
R
F0.5
18.16 24.18
22.98 38.27
33.33 34.02

P
15.38
29.85
46.15

IITB
R
0.59
1.49
1.53

Type
Missing
Replacement
Unnecessary

P
2.86
9.87
0.00

IPN
R
0.29
3.86
0.00

F0.5
1.04
7.53
0.00

P
34.33
27.61
34.76

NTHU
R
F0.5
11.39 24.47
19.15 25.37
15.97 28.14

P
33.33
29.62
0.00

PKU
R
4.37
18.33
0.00

F0.5
14.34
26.37
0.00

P
31.14
33.16
26.32

POST
R
F0.5
13.13 24.44
19.33 29.01
32.84 27.40

Type
Missing
Replacement
Unnecessary

P
1.52
29.41
0.00

RAC
R
0.27
20.82
0.00

F0.5
0.79
27.17
0.00

P
62.50
50.54
17.65

SJTU
R
F0.5
4.44 17.28
3.43 13.47
11.36 15.89

UFC
R
2.64
-

F0.5
11.52
-

P
40.08
34.71
16.86

UMC
R
23.57
9.70
17.17

P
72.00
-

F0.5
2.56
6.22
6.77

F0.5
35.16
22.90
16.92

Table 5: Precision, recall and F0.5 for Missing, Unnecessary, and Replacement errors for each team.
A dash indicates the team’s system did not attempt to correct the given error type (TP+FP = 0).

5

CoNLL-2014 Shared Task Analysis

to delete tokens (Junczys-Dowmunt and Grundkiewicz, 2014). AMU’s result is especially remarkable given that their system still came 3rd
overall despite this limitation.
In contrast, CUUI’s classifier approach (Rozovskaya et al., 2014) was the most successful
at correcting not only unnecessary token errors,
but also replacement token errors, while CAMB’s
hybrid MT approach (Felice et al., 2014) significantly outperformed all others in terms of missing token errors. It would hence make sense to
combine these two approaches, and indeed recent
research has shown this improves overall performance (Rozovskaya and Roth, 2016).

To demonstrate the value of ERRANT, we applied
it to the data produced in the CoNLL-2014 shared
task (Ng et al., 2014). Specifically, we automatically annotated all the system hypotheses and official reference files.8 Although ERRANT can be
applied to any dataset of parallel sentences, we
chose to evaluate on CoNLL-2014 because it represents the largest collection of publicly available
GEC system output. For more information about
the systems in CoNLL-2014, we refer the reader
to the shared task paper.
5.1

Edit Operation

In our first category experiment, we simply investigated the performance of each system in terms
of Missing, Replacement and Unnecessary edits.
The results are shown in Table 5 with additional
information in Appendix B, Table 10.
The most surprising result is that five teams
(AMU, IPN, PKU, RAC, UFC) failed to correct
any unnecessary token errors at all. This is noteworthy because unnecessary token errors account
for roughly 25% of all errors in the CoNLL-2014
test data and so failing to address them significantly limits a system’s maximum performance.
While the reason for this is clear in some cases,
e.g. UFC’s rule-based system was never designed
to tackle unnecessary tokens (Gupta, 2014), it is
less clear in others, e.g. there is no obvious reason why AMU’s SMT system failed to learn when
8

5.2

General Error Types

Table 6 shows precision, recall and F0.5 for each
of the error types in our proposed framework for
each team in CoNLL-2014. As some error types
are more common than others, we also provide the
TP, FP and FN counts used to make this table in
Appendix B, Table 11.
Overall, CAMB was the most successful team
in terms of error types, achieving the highest Fscore in 10 (out of 24) error categories, followed
by AMU, who scored highest in 6 categories. All
but 3 teams (IITB, IPN and POST) achieved the
best score in at least 1 category, which suggests
that different approaches to GEC complement different error types. Only CAMB attempted to correct at least 1 error from every category.
Other interesting observations we can make
from this table include:

http://www.comp.nus.edu.sg/∼nlp/conll14st.html

798

ADJ
ADJ:FORM
ADV
CONJ
CONTR
DET
MORPH
NOUN
NOUN:INFL
NOUN:NUM
NOUN:POSS
ORTH
OTHER
PART
PREP
PRON
PUNCT
SPELL
VERB
VERB:FORM
VERB:INFL
VERB:SVA
VERB:TENSE
WO

P
R
F0.5
P
R
F0.5
P
R
F0.5
P
R
F0.5
P
R
F0.5
P
R
F0.5
P
R
F0.5
P
R
F0.5
P
R
F0.5
P
R
F0.5
P
R
F0.5
P
R
F0.5
P
R
F0.5
P
R
F0.5
P
R
F0.5
P
R
F0.5
P
R
F0.5
P
R
F0.5
P
R
F0.5
P
R
F0.5
P
R
F0.5
P
R
F0.5
P
R
F0.5
P
R
F0.5

AMU
4.88
6.67
5.15
55.56
62.50
56.82
6.67
2.94
5.32
6.25
7.69
6.49
29.17
100.00
33.98
33.33
14.09
26.18
55.56
48.91
54.09
20.90
12.39
18.37
60.00
85.71
63.83
49.42
56.14
50.63
20.00
14.29
18.52
60.00
11.11
31.91
20.34
6.92
14.65
71.43
20.83
48.08
47.56
16.05
34.15
41.18
9.72
25.00
25.00
3.52
11.26
76.92
63.83
73.89
18.84
8.23
14.98
34.92
23.40
31.79
100.00
100.00
100.00
49.09
27.55
42.45
20.55
8.72
16.16
-

CAMB
9.09
13.89
9.77
75.00
60.00
71.43
11.54
20.45
12.64
0.00
0.00
0.00
40.00
33.33
38.46
36.16
43.03
37.35
59.15
47.73
56.45
25.27
19.49
23.86
60.00
66.67
61.22
44.20
53.74
45.83
66.67
10.53
32.26
66.67
40.00
58.82
23.60
10.03
18.57
33.33
15.38
27.03
41.44
35.66
40.14
20.37
13.41
18.46
60.47
15.48
38.24
77.55
41.76
66.20
15.12
8.33
13.00
36.36
25.00
33.33
100.00
100.00
100.00
44.05
32.74
41.20
26.27
17.51
23.88
38.89
33.33
37.63

CUUI
100.00
33.33
71.43
0.00
0.00
0.00
46.15
85.71
50.85
30.92
51.91
33.64
55.88
20.88
41.85
0.00
0.00
0.00
50.00
71.43
53.19
44.06
59.49
46.47
73.81
59.62
70.45
10.34
0.83
3.14
25.00
4.76
13.51
33.33
13.49
25.76
0.00
0.00
0.00
37.21
10.60
24.77
0.00
0.00
0.00
68.75
24.18
50.23
54.80
71.85
57.53
70.00
4.12
16.67
0.00
0.00
0.00

IITB
0.00
0.00
0.00
100.00
40.00
76.92
0.00
0.00
0.00
21.43
0.92
3.92
28.57
5.41
15.38
28.57
2.20
8.40
41.18
3.87
14.06
0.00
0.00
0.00
75.00
1.44
6.70
0.00
0.00
0.00
100.00
1.85
8.62
0.00
0.00
0.00
0.00
0.00
0.00
0.00
0.00
0.00
50.00
1.12
5.15
66.67
1.25
5.81
66.67
14.29
38.46

IPN
0.00
0.00
0.00
0.00
0.00
0.00
0.00
0.00
0.00
0.00
0.00
0.00
0.00
0.00
0.00
0.00
0.00
0.00
1.16
1.39
1.20
4.35
2.17
3.62
25.00
16.67
22.73
14.38
11.28
13.63
3.45
4.55
3.62
2.33
0.31
1.01
0.00
0.00
0.00
11.11
1.69
5.26
0.00
0.00
0.00
25.00
4.23
12.61
7.69
0.74
2.66
8.77
5.75
7.94
100.00
50.00
83.33
24.56
14.58
21.60
3.70
0.61
1.84
-

NTHU
0.00
0.00
0.00
33.33
37.50
34.09
0.00
0.00
0.00
0.00
0.00
0.00
36.03
28.46
34.21
27.87
21.52
26.32
0.00
0.00
0.00
100.00
33.33
71.43
44.05
47.62
44.72
0.00
0.00
0.00
1.37
0.58
1.07
16.67
21.74
17.48
10.71
12.35
11.01
50.00
2.82
11.49
44.83
8.97
24.90
0.00
0.00
0.00
0.00
0.00
0.00
35.11
35.11
35.11
100.00
50.00
83.33
50.56
67.16
53.19
31.25
2.98
10.78
-

PKU
66.67
7.14
25.00
100.00
28.57
66.67
0.00
0.00
0.00
29.35
7.85
18.96
20.80
30.59
22.22
0.00
0.00
0.00
62.50
62.50
62.50
29.39
42.54
31.33
14.29
5.26
10.64
28.57
6.90
17.54
14.29
0.58
2.49
100.00
1.54
7.25
44.17
71.29
47.81
14.29
0.70
2.94
30.77
35.56
31.62
50.00
50.00
50.00
56.25
18.75
40.18
9.38
3.66
7.14
-

POST
0.00
0.00
0.00
50.00
14.29
33.33
33.33
57.14
36.36
26.09
49.41
28.81
27.78
12.50
22.32
10.00
1.92
5.43
66.67
57.14
64.52
31.05
56.20
34.10
0.00
0.00
0.00
49.32
64.29
51.72
10.00
1.13
3.90
21.74
2.17
7.76
27.27
4.62
13.76
27.27
6.34
16.42
68.63
71.43
69.17
0.00
0.00
0.00
25.00
3.45
11.11
100.00
50.00
83.33
32.69
17.35
27.78
20.00
2.31
7.91
0.00
0.00
0.00

RAC
12.50
3.57
8.33
8.00
40.00
9.52
0.00
0.00
0.00
0.00
0.00
0.00
0.00
0.00
0.00
32.69
21.25
29.51
10.53
1.92
5.56
66.67
66.67
66.67
29.00
36.45
30.23
0.00
0.00
0.00
16.57
49.12
19.10
0.00
0.00
0.00
0.00
0.00
0.00
5.00
1.52
3.42
0.00
0.00
0.00
73.98
85.85
76.09
0.00
0.00
0.00
34.41
32.65
34.04
100.00
100.00
100.00
35.56
31.07
34.56
22.78
20.57
22.30
0.00
0.00
0.00

SJTU
0.00
0.00
0.00
4.76
3.03
4.27
0.00
0.00
0.00
66.67
40.00
58.82
43.88
12.54
29.25
100.00
2.74
12.35
0.00
0.00
0.00
0.00
0.00
0.00
54.29
10.27
29.23
25.00
4.55
13.16
0.00
0.00
0.00
50.00
9.52
27.03
36.59
7.18
20.11
0.00
0.00
0.00
5.00
0.96
2.72
0.00
0.00
0.00
28.57
4.65
14.08
59.09
13.83
35.71
14.81
2.45
7.38
-

UFC
40.00
5.00
16.67
0.00
0.00
0.00
81.58
29.25
60.08
100.00
0.63
3.05
-

UMC
0.00
0.00
0.00
100.00
60.00
88.24
8.77
12.50
9.33
0.00
0.00
0.00
28.57
33.33
29.41
36.21
23.66
32.74
43.75
15.91
32.41
27.78
9.90
20.41
44.29
16.94
33.48
50.00
5.00
17.86
50.00
17.24
36.23
11.58
3.15
7.54
20.00
11.11
17.24
20.53
13.36
18.54
22.92
13.92
20.30
43.02
23.13
36.71
100.00
1.37
6.49
16.33
5.37
11.59
31.11
16.09
26.22
60.00
15.00
37.50
31.25
12.05
23.70
41.18
35.00
39.77

Table 6: Precision, recall and F0.5 for each team and error type. A dash indicates the team’s system did
not attempt to correct the given error type (TP+FP = 0). The highest F-score for each type is highlighted.
799

Type
M:DET
R:DET
U:DET
DET

P
43.20
19.33
43.75
36.16

CAMB
R
F0.5
51.77 44.68
35.37 21.26
39.90 42.92
43.03 37.35

Type
M:DET
R:DET
U:DET
DET

P
23.86
27.03
36.19
30.92

CUUI
R
45.00
24.39
66.37
51.91

Team
AMU
CAMB
CUUI
IITB
IPN
NTHU
PKU
POST
RAC
SJTU
UFC
UMC

F0.5
26.34
26.46
39.81
33.64

Table 7: Detailed breakdown of Determiner errors
for two teams.

R
5.33
17.06
3.67
0.94
0.47
0.00
1.40
2.82
2.82
0.47
9.82

F0.5
11.79
24.32
9.48
4.15
1.51
0.00
5.73
7.48
2.93
1.99
16.47

Table 8: Each team’s performance at correcting
multi-token edits; i.e. there are at least two tokens
on one side of the edit.

• Despite the prevalence of spell checkers
nowadays, many teams did not seem to employ them; this would have been an easy way
to boost overall performance.

While CAMB’s hybrid MT approach achieved
a higher score than CUUI’s classifier overall, our
more detailed evaluation reveals that CUUI actually outperformed CAMB at Replacement Determiner errors. We also learn that CAMB scored
twice as highly on M:DET and U:DET than it did
on R:DET and that CUUI’s significantly higher
U:DET recall was offset by a lower precision. Ultimately, this shows that even though one approach
might be better than another overall, different approaches may still have complementary strengths.

• Although several teams built specialised classifiers for DET and PREP errors, CAMB’s
hybrid MT approach still outperformed
them. This might be because the classifiers
were trained using a different error type
framework however.
• CUUI’s classifiers significantly outperformed all other approaches at ORTH and
VERB:FORM errors. This suggests classifiers are well-suited to these error types.

5.4

Multi Token Errors

Another benefit of explicitly annotating all hypothesis edits is that edit spans become fixed; this
means we can evaluate system performance in
terms of edit size. Table 8 hence shows the overall performance for each team at correcting multitoken edits, where a multi-token edit is an edit
that has at least two tokens on either side. In the
CoNLL-2014 test set, there are roughly 220 such
edits (about 10% of all edits).
In general, teams did not do well at multi-token
edits. In fact only three teams achieved scores
greater than 10% F0.5 and all of them used MT
(AMU, CAMB, UMC). This is significant because
recent work has suggested that the main goal of
GEC should be to produce fluent-sounding, rather
than just grammatical sentences, even though this
often requires complex multi-token edits (Sakaguchi et al., 2016). If no system is particularly
adept at correcting multi-token errors however, robust fluency correction will likely require more sophisticated methods than are currently available.

• Although UFC’s rule-based approach was
the best at VERB:SVA errors, CUUI’s
classifier was not very far behind.
• Only AMU managed to correct any CONJ
errors.
• Content word errors (i.e. ADJ, ADV, NOUN
and VERB) were unsurprisingly very
difficult for all teams.
5.3

P
16.90
27.22
15.69
28.57
3.33
0.00
25.00
12.77
2.96
10.00
19.82

Detailed Error Types

In addition to analysing general error types, the
modular design of our framework also allows us to
evaluate error type performance at an even greater
level of detail. For example, Table 7 shows the
breakdown of Determiner errors for two teams using different approaches in terms of edit operation.
Note that this is a representative example of detailed error type performance, as an analysis of all
error type combinations for all teams would take
up too much space.
800

50

tomatically annotate parallel error correction data
with explicit edit spans and error type information.
ERRANT can be used to not only facilitate a detailed error type evaluation in GEC, but also to
standardise existing error correction corpora and
reduce annotator workload. We release ERRANT
with this paper.
Our approach makes use of previous work to
align sentences based on linguistic intuition and
then introduces a new rule-based framework to
classify edits. This framework is entirely dataset
independent, and relies only on automatically
obtained information such as POS tags and
lemmas. A small-scale evaluation of our classifier
found that each rater considered >95% of the
predicted error types as either “Good” (85%) or
“Acceptable” (10%).
We demonstrated the value of ERRANT by carrying out a detailed evaluation of system error
type performance for all teams in the CoNLL2014 shared task on Grammatical Error Correction. We found that different systems had different strengths and weaknesses which we hope researchers can exploit to further improve general
performance.

Detection
Correction

40

F0.5

30
20

0

AMU
CAMB
CUUI
IITB
IPN
NTHU
PKU
POST
RAC
SJTU
UFC
UMC

10

Figure 1: The difference between detection and
correction scores for each team overall.
5.5

Detection vs. Correction

Another important aspect of GEC that is seldom
reported in the literature is that of error detection;
i.e. the extent to which a system can identify erroneous tokens in text. This can be calculated by
comparing the edit overlap between the hypothesis
and reference files regardless of the proposed correction in a manner similar to Recognition evaluation in the HOO shared tasks for GEC (Dale and
Kilgarriff, 2011).
Figure 1 hence shows how each team’s score
for detection differed in relation to their score for
correction. While CAMB scored highest for detection overall, it is interesting to note that CUUI
ultimately performed slightly better than CAMB
at correction. This suggests CUUI was more successful at correcting the errors they detected than
CAMB. In contrast, IPN and PKU are notable for
detecting significantly more errors than they were
able to correct. Nevertheless, a system’s ability to
detect errors, even if it is unable to correct them, is
still likely to be valuable information to a learner
(Rei and Yannakoudakis, 2016).
Finally, although we do not do so here, our
scorer is also capable of providing a detailed error type breakdown for detection.

6

References
Christopher Bryant and Hwee Tou Ng. 2015. How
far are we from fully automatic high quality grammatical error correction? In Proceedings of the
53rd Annual Meeting of the Association for Computational Linguistics and the 7th International Joint
Conference on Natural Language Processing (Volume 1: Long Papers). Association for Computational Linguistics, Beijing, China, pages 697–707.
http://www.aclweb.org/anthology/P15-1068.
Daniel Dahlmeier and Hwee Tou Ng. 2012. Better evaluation for grammatical error correction.
In Proceedings of the 2012 Conference of the
North American Chapter of the Association for
Computational Linguistics: Human Language
Technologies. Association for Computational
Linguistics, Montréal, Canada, pages 568–572.
http://www.aclweb.org/anthology/N12-1067.
Robert Dale and Adam Kilgarriff. 2011.
Helping Our Own: The HOO 2011 pilot shared
task.
In Proceedings of the 13th European
Workshop on Natural Language Generation.
Association for Computational Linguistics, Stroudsburg, PA, USA, ENLG ’11, pages 242–249.
http://dl.acm.org/citation.cfm?id=2187681.2187725.

Conclusion

Bradley Efron and Robert J. Tibshirani. 1993. An Introduction to the Bootstrap. Chapman & Hall, New
York.

In this paper, we described ERRANT, a grammatical ERRor ANnotation Toolkit designed to au801

Christopher Bryant. 2014. The CoNLL-2014 shared
task on grammatical error correction. In Proceedings of the Eighteenth Conference on Computational Natural Language Learning: Shared
Task. ACL, Baltimore, Maryland, USA, pages
1–14.
http://aclweb.org/anthology/W/W14/W141701.pdf.

Mariano Felice and Ted Briscoe. 2015. Towards a standard evaluation method for grammatical error detection and correction. In Proceedings of the 2015
Conference of the North American Chapter of the
Association for Computational Linguistics: Human
Language Technologies. Association for Computational Linguistics, Denver, Colorado, pages 578–
587. http://www.aclweb.org/anthology/N15-1060.

Justus J. Randolph. 2005.
Free-marginal multirater kappa: An alternative to Fleiss’ fixedmarginal multirater kappa.
Joensuu University Learning and Instruction Symposium
http://files.eric.ed.gov/fulltext/ED490661.pdf.

Mariano Felice, Christopher Bryant, and Ted Briscoe.
2016. Automatic extraction of learner errors in
ESL sentences using linguistically enhanced alignments. In Proceedings of COLING 2016, the 26th
International Conference on Computational Linguistics: Technical Papers. The COLING 2016 Organizing Committee, Osaka, Japan, pages 825–835.
http://aclweb.org/anthology/C16-1079.

Marek Rei and Helen Yannakoudakis. 2016. Compositional sequence labeling models for error
detection in learner writing.
In Proceedings
of the 54th Annual Meeting of the Association for Computational Linguistics (Volume 1:
Long Papers). Association for Computational Linguistics, Berlin, Germany, pages 1181–1191.
http://www.aclweb.org/anthology/P16-1112.

Mariano Felice, Zheng Yuan, Øistein E. Andersen, Helen Yannakoudakis, and Ekaterina Kochmar. 2014.
Grammatical error correction using hybrid systems
and type filtering. In Proceedings of the Eighteenth
Conference on Computational Natural Language
Learning: Shared Task. Association for Computational Linguistics, Baltimore, Maryland, pages 15–
24. http://www.aclweb.org/anthology/W14-1702.

Alla Rozovskaya, Kai-Wei Chang, Mark Sammons,
Dan Roth, and Nizar Habash. 2014. The IllinoisColumbia system in the CoNLL-2014 shared
task. In Proceedings of the Eighteenth Conference on Computational Natural Language Learning: Shared Task. Association for Computational
Linguistics, Baltimore, Maryland, pages 34–42.
http://www.aclweb.org/anthology/W14-1704.

Roman Grundkiewicz, Marcin Junczys-Dowmunt, and
Edward Gillian. 2015. Human evaluation of grammatical error correction systems. In Proceedings of
the 2015 Conference on Empirical Methods in Natural Language Processing. Association for Computational Linguistics, Lisbon, Portugal, pages 461–470.
http://aclweb.org/anthology/D15-1052.

Alla Rozovskaya and Dan Roth. 2016.
Grammatical error correction: Machine translation and
classifiers.
In Proceedings of the 54th Annual Meeting of the Association for Computational Linguistics. Association for Computational
Linguistics, Berlin, Germany, pages 2205–2215.
http://aclweb.org/anthology/P16-1208.

Anubhav Gupta. 2014. Grammatical error detection using tagger disagreement. In Proceedings
of the Eighteenth Conference on Computational Natural Language Learning:
Shared
Task. Association for Computational Linguistics, Baltimore, Maryland, pages 49–52.
http://www.aclweb.org/anthology/W14-1706.

Keisuke Sakaguchi, Courtney Napoles, Matt Post,
and Joel Tetreault. 2016. Reassessing the goals
of grammatical error correction: Fluency instead
of grammaticality.
Transactions of the Association for Computational Linguistics 4:169–182.
https://tacl2013.cs.columbia.edu/ojs/index.php/tacl/
article/view/800.

Marcin Junczys-Dowmunt and Roman Grundkiewicz.
2014. The AMU system in the CoNLL-2014
shared task: Grammatical error correction by dataintensive and feature-rich statistical machine translation. In Proceedings of the Eighteenth Conference on Computational Natural Language Learning: Shared Task. Association for Computational
Linguistics, Baltimore, Maryland, pages 25–33.
http://www.aclweb.org/anthology/W14-1703.

Ben Swanson and Elif Yamangil. 2012. Correction
detection and error type selection as an ESL educational aid. In Proceedings of the 2012 Conference of the North American Chapter of the Association for Computational Linguistics: Human
Language Technologies. Association for Computational Linguistics, Montréal, Canada, pages 357–
361. http://www.aclweb.org/anthology/N12-1037.

Courtney Napoles, Keisuke Sakaguchi, Matt Post, and
Joel Tetreault. 2015. Ground truth for grammatical error correction metrics. In Proceedings of the
53rd Annual Meeting of the Association for Computational Linguistics and the 7th International Joint
Conference on Natural Language Processing (Volume 2: Short Papers). Association for Computational Linguistics, Beijing, China, pages 588–593.
http://www.aclweb.org/anthology/P15-2097.

Huichao Xue and Rebecca Hwa. 2014. Improved
correction detection in revised ESL sentences. In
Proceedings of the 52nd Annual Meeting of the
Association for Computational Linguistics (Volume
2: Short Papers). Association for Computational
Linguistics, Baltimore, Maryland, pages 599–604.
http://www.aclweb.org/anthology/P14-2098.

Hwee Tou Ng, Siew Mei Wu, Ted Briscoe, Christian Hadiwinoto, Raymond Hendy Susanto, and

802

Helen Yannakoudakis, Ted Briscoe, and Ben Medlock. 2011. A new dataset and method for automatically grading ESOL texts. In Proceedings
of the 49th Annual Meeting of the Association
for Computational Linguistics: Human Language
Technologies. Association for Computational Linguistics, Portland, Oregon, USA, pages 180–189.
http://www.aclweb.org/anthology/P11-1019.

803

Morphology Tier

Other

Part Of Speech

Complete list of valid error code combinations

Token Tier

A

Type
Adjective
Adverb
Conjunction
Determiner
Noun
Particle
Preposition
Pronoun
Punctuation
Verb
Contraction
Morphology
Orthography
Other
Spelling
Word Order
Adjective Form
Noun Inflection
Noun Number
Noun Possessive
Verb Form
Verb Inflection
Verb Agreement
Verb Tense

Missing
M:ADJ
M:ADV
M:CONJ
M:DET
M:NOUN
M:PART
M:PREP
M:PRON
M:PUNCT
M:VERB
M:CONTR
M:OTHER
M:NOUN:POSS
M:VERB:FORM
M:VERB:TENSE

Operation Tier
Unnecessary
U:ADJ
U:ADV
U:CONJ
U:DET
U:NOUN
U:PART
U:PREP
U:PRON
U:PUNCT
U:VERB
U:CONTR
U:OTHER
U:NOUN:POSS
U:VERB:FORM
U:VERB:TENSE

Replacement
R:ADJ
R:ADV
R:CONJ
R:DET
R:NOUN
R:PART
R:PREP
R:PRON
R:PUNCT
R:VERB
R:CONTR
R:MORPH
R:ORTH
R:OTHER
R:SPELL
R:WO
R:ADJ:FORM
R:NOUN:INFL
R:NOUN:NUM
R:NOUN:POSS
R:VERB:FORM
R:VERB:INFL
R:VERB:SVA
R:VERB:TENSE

Table 9: There are 55 total possible error types. This table shows all of them except UNK, which
indicates an uncorrected error. A dash indicates an impossible combination.

B

TP, FP and FN counts for various CoNLL-2014 results
Type
Missing
Replacement
Unnecessary

TP
58
428
0

AMU
FP
FN
74
347
722 1162
0
412

TP
131
477
125

CAMB
FP
FN
154
310
794 1219
365
330

TP
77
381
158

CUUI
FP
FN
215
347
449 1277
304
316

TP
2
20
6

IITB
FP
FN
11
336
47 1320
7
385

Type
Missing
Replacement
Unnecessary

TP
1
53
0

IPN
FP
FN
34
339
484 1319
2
389

TP
46
299
65

NTHU
FP
FN
88
358
784 1262
122
342

TP
16
279
0

PKU
FP
FN
32
350
663 1243
1
397

TP
52
312
155

POST
FP
FN
115
344
629 1302
434
317

Type
Missing
Replacement
Unnecessary

TP
1
325
0

RAC
FP
FN
65
368
780 1236
5
407

TP
15
47
45

SJTU
FP
FN
9
323
46 1325
210
351

TP
0
36
0

UFC
FP
FN
0
339
14 1326
0
381

TP
99
143
74

UMC
FP
FN
148
321
269 1331
365
357

Table 10: True Positive, False Positive and False Negative counts for each team in terms of Missing,
Replacement and Unnecessary edits. The total number of edits may vary for each system, as this depends
on the individual references that are chosen during evaluation. These results were used to make Table 5.

804

ADJ
ADJ:FORM
ADV
CONJ
CONTR
DET
MORPH
NOUN
NOUN:INFL
NOUN:NUM
NOUN:POSS
ORTH
OTHER
PART
PREP
PRON
PUNCT
SPELL
VERB
VERB:FORM
VERB:INFL
VERB:SVA
VERB:TENSE
WO

TP
FP
FN
TP
FP
FN
TP
FP
FN
TP
FP
FN
TP
FP
FN
TP
FP
FN
TP
FP
FN
TP
FP
FN
TP
FP
FN
TP
FP
FN
TP
FP
FN
TP
FP
FN
TP
FP
FN
TP
FP
FN
TP
FP
FN
TP
FP
FN
TP
FP
FN
TP
FP
FN
TP
FP
FN
TP
FP
FN
TP
FP
FN
TP
FP
FN
TP
FP
FN
TP
FP
FN

AMU
2
39
28
5
4
3
1
14
33
1
15
12
7
17
0
52
104
317
45
36
47
14
53
99
6
4
1
128
131
100
3
12
18
3
2
24
24
94
323
5
2
19
39
43
204
7
10
65
5
15
137
60
18
34
13
56
145
22
41
72
2
0
0
27
28
71
15
58
157
0
0
12

CAMB
5
50
31
6
2
4
9
69
35
0
18
15
2
3
4
179
316
237
42
29
46
23
68
95
6
4
3
122
154
105
2
1
17
14
7
21
38
123
341
4
8
22
92
130
166
11
43
71
26
17
142
38
11
53
13
73
143
24
42
72
2
0
0
37
47
76
31
87
146
7
11
14

CUUI
0
0
30
3
0
6
0
1
36
0
0
14
6
7
1
231
516
214
19
15
72
0
5
109
5
5
2
141
179
96
0
0
20
31
11
21
3
26
358
1
3
20
34
68
218
0
1
63
16
27
135
0
1
74
0
0
165
22
10
69
0
0
2
97
80
38
7
3
163
0
10
14

IITB
0
3
23
2
0
3
0
1
32
0
0
12
0
0
5
3
11
324
4
10
70
2
5
89
0
0
6
7
10
174
0
0
18
0
0
21
0
8
329
0
0
19
3
1
205
0
5
57
2
0
106
0
1
68
0
6
133
0
1
87
0
0
2
1
1
88
2
1
158
2
1
12

IPN
0
2
23
0
1
5
0
1
33
0
1
12
0
1
5
0
13
325
1
85
71
2
44
90
1
3
5
22
131
173
0
0
19
1
28
21
1
42
322
0
0
21
0
2
207
1
8
58
0
16
114
3
9
68
1
12
135
5
52
82
1
0
1
14
43
82
1
26
163
0
0
12

NTHU
0
3
25
3
6
5
0
2
35
0
1
13
0
0
5
107
190
269
17
44
62
0
9
102
2
0
4
100
127
110
0
0
22
0
1
27
2
144
345
5
25
18
30
250
213
2
2
69
13
16
132
0
2
74
0
12
152
33
61
61
1
0
1
90
88
44
5
11
163
0
0
11

PKU
2
1
26
2
0
5
0
1
37
0
0
12
0
0
5
27
65
317
26
99
59
0
29
103
5
3
3
97
233
131
1
6
18
2
5
27
2
12
343
0
0
21
0
0
219
1
0
64
0
0
123
72
91
29
1
6
141
32
72
58
1
1
1
18
14
78
6
58
158
0
0
12

POST
0
4
33
1
1
6
0
0
41
0
0
15
4
8
3
210
595
215
10
26
70
2
18
102
4
2
3
136
302
106
0
1
21
36
37
20
4
36
349
0
0
20
5
18
225
3
8
62
9
24
133
70
32
28
0
4
164
3
9
84
1
0
1
17
35
81
4
16
169
0
2
12

RAC
1
7
27
2
23
3
0
4
37
0
0
13
0
1
5
0
9
346
17
35
63
2
17
102
4
2
2
78
191
136
0
38
20
28
141
29
0
52
346
0
0
19
0
3
215
1
19
65
0
29
129
91
32
15
0
5
151
32
61
66
2
0
0
32
58
71
36
122
139
0
1
12

SJTU
0
8
20
0
0
5
1
20
32
0
6
13
2
1
3
43
55
300
2
0
71
0
16
93
0
1
6
19
16
166
1
3
21
0
0
24
0
11
323
2
2
19
15
26
194
0
22
62
1
19
103
0
0
70
0
17
139
4
10
82
0
0
2
13
9
81
4
23
159
0
0
11

UFC
0
0
20
0
0
5
0
0
33
0
0
12
0
0
5
0
0
327
4
6
76
0
0
92
0
0
6
0
0
178
0
0
20
0
0
21
0
0
327
0
0
17
0
0
206
0
0
62
0
0
109
0
0
70
0
0
131
0
0
82
0
1
2
31
7
75
1
0
159
0
0
11

UMC
0
21
26
3
0
2
5
52
35
0
26
14
2
5
4
88
155
284
14
18
74
10
26
91
0
0
6
31
39
152
1
1
19
5
5
24
11
84
338
2
8
16
31
120
201
11
37
68
37
49
123
1
0
72
8
41
141
14
31
73
0
0
2
15
10
85
20
44
146
7
10
13

Table 11: True Positive, False Positive and False Negative counts for each error type for each team.
These results were used to make Table 6.
805

