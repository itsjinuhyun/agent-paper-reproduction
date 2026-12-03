# Optimizing Statistical Machine Translation for Text Simplification (TACL 2016)

Full paper text (including references and appendices), extracted automatically from the PDF (https://aclanthology.org/Q16-1029/). Extraction may have layout artifacts (two-column text, tables flattened).

Optimizing Statistical Machine Translation for Text Simplification
Wei Xu1 , Courtney Napoles2 , Ellie Pavlick1 , Quanze Chen1 and Chris Callison-Burch1
1
Computer and Information Science Department
University of Pennsylvania
{xwe, epavlick, cquanze, ccb}@seas.upenn.edu
2
Department of Computer Science
Johns Hopkins University
courtneyn@jhu.edu

Abstract
Most recent sentence simplification systems
use basic machine translation models to learn
lexical and syntactic paraphrases from a manually simplified parallel corpus. These methods are limited by the quality and quantity of
manually simplified corpora, which are expensive to build. In this paper, we conduct an indepth adaptation of statistical machine translation to perform text simplification, taking
advantage of large-scale paraphrases learned
from bilingual texts and a small amount of
manual simplifications with multiple references. Our work is the first to design automatic metrics that are effective for tuning and
evaluating simplification systems, which will
facilitate iterative development for this task.

1

Introduction

The goal of text simplification is to rewrite an input
text so that the output is more readable. Text simplification has applications for reducing input complexity for natural language processing (Siddharthan
et al., 2004; Miwa et al., 2010; Chen et al., 2012b)
and providing reading aids for people with limited language skills (Petersen and Ostendorf, 2007;
Watanabe et al., 2009; Allen, 2009; De Belder and
Moens, 2010; Siddharthan and Katsos, 2010) or language impairments such as dyslexia (Rello et al.,
2013), autism (Evans et al., 2014), and aphasia (Carroll et al., 1999).
It is widely accepted that sentence simplification
can be implemented by three major types of oper-

ations: splitting, deletion and paraphrasing (Feng,
2008). The splitting operation decomposes a long
sentence into a sequence of shorter sentences. Deletion removes less important parts of a sentence. The
paraphrasing operation includes reordering, lexical
substitutions and syntactic transformations. While
sentence splitting (Siddharthan, 2006; Petersen and
Ostendorf, 2007; Narayan and Gardent, 2014; Angrosh et al., 2014) and deletion (Knight and Marcu
2002; Clarke and Lapata 2006; Filippova and Strube
2008; Filippova et al. 2015; Rush et al. 2015; and
others) have been intensively studied, there has been
considerably less research on developing new paraphrasing models for text simplification — most previous work has used off-the-shelf statistical machine
translation (SMT) technology and achieved reasonable results (Coster and Kauchak, 2011a,b; Wubben
et al., 2012; Štajner et al., 2015). However, they have
either treated the judgment technology as a black
(Coster and Kauchak, 2011a,b; Narayan and Gardent, 2014; Angrosh et al., 2014; Štajner et al., 2015)
or they have been limited to modifying only one aspect of it, such as the translation model (Zhu et al.,
2010; Woodsend and Lapata, 2011) or the reranking
component (Wubben et al., 2012).
In this paper, we present a complete adaptation
of a syntax-based machine translation framework to
perform simplification. Our methodology poses text
simplification as a paraphrasing problem: given an
input text, rewrite it subject to the constraints that
the output should be simpler than the input, while
preserving as much meaning of the input as possible, and maintaining the well-formedness of the
text. Going beyond previous work, we make di-

401
Transactions of the Association for Computational Linguistics, vol. 4, pp. 401–415, 2016. Action Editor: Stefan Riezler.
Submission batch: 10/2015; Revision batch: 2/2016; Published 7/2016.
c 2016 Association for Computational Linguistics. Distributed under a CC-BY 4.0 license.

rect modifications to four key components in the
SMT pipeline:1 1) two novel simplification-specific
tunable metrics; 2) large-scale paraphrase rules automatically derived from bilingual parallel corpora,
which are more naturally and abundantly available
than manually simplified texts; 3) rich rule-level
simplification features; and 4) multiple reference
simplifications collected via crowdsourcing for tuning and evaluation. In particular, we report the
first study that shows promising correlations of automatic metrics with human evaluation. Our work
answers the call made in a recent TACL paper (Xu
et al., 2015) to address problems in current simplification research — we amend human evaluation criteria, develop automatic metrics, and generate an
improved multiple reference dataset.
Our work is primarily focused on lexical simplification (rewriting words or phrases with simpler versions), and to a lesser extent on syntactic rewrite
rules that simplify the input. It largely ignores the
important subtasks of sentence splitting and deletion. Our focus on lexical simplification does not affect the generality of the presented work, since deletion or sentence splitting could be applied as pre- or
post-processing steps.

2

Background

Xu et al. (2015) laid out a series of problems that
are present in current text simplification research,
and argued that we should deviate from the previous
state-of-the-art benchmarking setup.
First, the Simple English Wikipedia data has dominated simplification research since 2010 (Zhu et al.,
2010; Siddharthan, 2014), and is used together with
Standard English Wikipedia to create parallel text
to train MT-based simplification systems. However, recent studies (Xu et al., 2015; Amancio and
Specia, 2014; Hwang et al., 2015; Štajner et al.,
2015) showed that the parallel Wikipedia simplification corpus contains a large proportion of inadequate (not much simpler) or inaccurate (not aligned
or only partially aligned) simplifications. It is one of
the leading reasons that existing simplification systems struggle to generate simplifying paraphrases
and leave the input sentences unchanged (Wubben
1
Our code and data are made available at: https://
github.com/cocoxu/simplification/

402

et al., 2012). Previously researchers attempted some
quick fixes by adding phrasal deletion rules (Coster
and Kauchak, 2011a) or reranking n-best outputs
based on their dissimilarity to the input (Wubben
et al., 2012). In contrast, we exploit data with improved quality and enlarged quantity, namely, largescale paraphrase rules automatically derived from
bilingual corpora and a small amount of manual
simplification data with multiple references for tuning parameters. We then systematically design new
tuning metrics and rich simplification-specific features into a syntactic machine translation model to
enforce optimization towards simplicity. This approach achieves better simplification performance
without relying on a manually simplified corpus to
learn paraphrase rules, which is important given the
fact that Simple Wikipedia and the newly released
Newsela simplification corpus (Xu et al., 2015) are
only available for English.
Second, previous evaluation used in the simplification literature is uninformative and not comparable across models due to the complications between
the three different operations of paraphrasing, deletion, and splitting. This, combined with the unreliable quality of Simple Wikipedia as a gold reference
for evaluation, has been the bottleneck for developing automatic metrics. There exist only a few studies (Wubben et al., 2012; Štajner et al., 2014) on automatic simplification evaluation using existing MT
metrics which show limited correlation with human
assessments. In this paper, we restrict ourselves to
lexical simplification, where we believe MT-derived
evaluation metrics can best be deployed. Our newly
proposed metric is the first automatic metric that
shows reasonable correlation with human evaluation on the text simplification task. We also introduce multiple references to make automatic evaluation feasible.
The most related work to ours is that of Ganitkevitch et al. (2013) on sentence compression, in
which compression of word and sentence lengths
can be more straightforwardly implemented in features and the objective function in the SMT framework. We want to stress that sentence simplification is not a simple extension of sentence compression, but is a much more complicated task, primarily
because high-quality data is much harder to obtain
and the solution space is more constrained by word

choice and grammar. Our work is also related to
other tunable metrics designed to be very simple and
light-weight to ensure fast repeated computation for
tuning bilingual translation models (Liu et al., 2010;
Chen et al., 2012a). To the best of our knowledge,
no tunable metric has been attempted for simplification, except for BLEU. Nor do any evaluation metrics exist for simplification, although there are several designed for other text-to-text generation tasks:
grammatical error correction (Napoles et al., 2015;
Felice and Briscoe, 2015; Dahlmeier and Ng, 2012),
paraphrase generation (Chen and Dolan, 2011; Xu
et al., 2012; Sun and Zhou, 2012), and conversation
generation (Galley et al., 2015). Another line of related work is lexical simplification that focuses on
finding simpler synonyms of a given complex word
(Yatskar et al., 2010; Biran et al., 2011; Specia et al.,
2012; Horn et al., 2014).

3

Adapting Machine Translation for
Simplification

We adapt the machinery of statistical machine translation to the task of text simplification by making
changes in the following four key components:
3.1 Simplification-specific Objective Functions
In the statistical machine translation framework, one
crucial element is to design automatic evaluation
metrics to be used as training objectives. Training algorithms, such as MERT (Och, 2003) or PRO
(Hopkins and May, 2011), then directly optimize the
model parameters such that the end-to-end simplification quality is optimal. Unfortunately, previous
work on text simplification has only used BLEU for
tuning, which is insufficient as we show empirically
in Section 4. We propose two new light-weight metrics instead: FKBLEU that explicitly measures readability and SARI that implicitly measures it by comparing against the input and references.
Unlike machine translation metrics which do not
compare against the (foreign) input sentence, it is
necessary to compare simplification system outputs
against the inputs to assess readability changes. It
is also important to keep tunable metrics as simple
as possible, since they are repeatedly computed during the tuning process for hundreds of thousands of
candidate outputs.
403

FKBLEU
Our first metric combines a previously proposed
metric for paraphrase generation, iBLEU (Sun and
Zhou, 2012), and the widely used readability metric,
Flesch-Kincaid Index (Kincaid et al., 1975). iBLEU
is an extension of the BLEU metric to measure diversity as well as adequacy of the generated paraphrase output. Given a candidate sentence O, human
references R and input text I, iBLEU is defined as:
iBLEU = α × BLEU(O, R)

(1)

−(1 − α) × BLEU(O, I).

where α is a parameter taking balance between adequacy and dissimilarity, and set to 0.9 empirically as
suggested by Sun and Zhou (2012).
Since the text simplification task aims at improving readability, we include the Flesch-Kincaid Index
(FK) which estimates the readability of text using
cognitively motivated features (Kincaid et al., 1975):


#words
FK = 0.39 ×
(2)
#sentences


#syllables
+11.8 ×
− 15.59
#words
with a lower value indicating higher readability.2 We
adapt FK to score individual sentences and change it
so that it counts punctuation tokens as well as word,
and counts each punctuation token as one syllable.
This prevents it from arbitrarily deleting punctuation.
FK measures readability assuming that the text is
well-formed, and therefore is insufficient alone as
a metric for generating or evaluating automatically
generated sentences. Combining FK and iBLEU
captures both a measure of readability and adequacy.
The resulting objective function, FKBLEU, is defined as a geometric mean of the iBLEU and the FK
difference between input and output sentences:
FKBLEU = iBLEU(I, R, O) × FKdiff(I, O)
FKdiff = sigmoid(FK(O) − FK(I))

(3)

Sentences with higher FKBLEU values are better
simplifications with higher readability.
2

The FK coefficients were derived via multiple regression
applied to the reading compression test scores of 531 Navy personnel reading training manuals. These values are typically
used unmodified, as we do here.

SARI
We design a second new metric SARI that principally compares system output against references
and against the input sentence. It explicitly measures the goodness of words that are added, deleted
and kept by the systems (Figure 1).
We reward addition operations, where system output O was not in the input I but occurred in any of
the references R, i.e. O ∩ I ∩ R. We define n-gram
precision p(n) and recall r(n) for addition operations as follows:3

padd (n) =

P

radd (n) =

P

g∈O min

P



#g (O ∩ I), #g (R)

g∈O #g (O ∩ I)





min
#
(O
∩
I),
#
(R)
g
g
g∈O
P
g∈O #g (R ∩ I)

Input that is retained
in the references,
but was deleted by
the system

Input

Input that is unchanged by
system and which is not in
the reference
Overlap
between all 3
System
output

Input that was
Human
correctly deleted by
references
the system, and
replaced by content
from the references

Potentially
incorrect
system output

Figure 1: Metrics that evaluate the output of monolingual
text-to-text generation systems can compare system output against references and against the input sentence, unlike in MT metrics which do not compare against the (foreign) input sentence. The different regions of this Venn
diagram are treated differently with our SARI metric.

(4)

where #g (·) is a binary indicator of occurrence of ngrams g in a given set (and is a fractional indicator
in some later formulas) and
#g (O ∩ I) = max(#g (O) − #g (I), 0)
#g (R ∩ I) = max(#g (R) − #g (I), 0)

Therefore, in the example below, the addition of unigram now is rewarded in both padd (n) and radd (n),
while the addition of you in OUTPUT-1 is penalized
in padd (n):
I NPUT: About 95 species are currently accepted .
R EF -1: About 95 species are currently known .
R EF -2: About 95 species are now accepted .
R EF -3: 95 species are now accepted .
O UTPUT-1: About 95 you now get in .
O UTPUT-2: About 95 species are now agreed .
O UTPUT-3: About 95 species are currently agreed.
The corresponding SARI scores of these three toy
outputs are 0.2683, 0.7594, 0.5890, which match
with intuitions about their quality. To put it in
perspective, the BLEU scores are 0.1562, 0.6435,
0.6435 respectively. BLEU fails to distinguish between OUTPUT-2 and OUTPUT-3 because matching any one of references is credited the same. Not
all the references are necessarily complete simplifications, e.g. REF-1 doesn’t simplify the word
3

In the rare case when the denominator is 0 in calculating
precision p or recall r, we simply set the value of p and r to 0.

404

currently, which gives BLEU too much latitude for
matching the input.
Words that are retained in both the system output and references should be rewarded. When multiple references are used, the number of references
in which an n-gram was retained matters. It takes
into account that some words/phrases are considered
simple and are unnecessary (but still encouraged) to
be simplified. We use R0 to mark the n-gram counts
over R with fractions, e.g. if a unigram (word about
in above example) occurs in 2 out of the total r references, then its count is weighted by 2/r in computation of precision and recall:


#g (I ∩ O), #g (I ∩ R0 )
P
pkeep (n) =
g∈I #g (I ∩ O)


P
0
g∈I min #g (I ∩ O), #g (I ∩ R )
P
rkeep (n) =
0
g∈I #g (I ∩ R )
P

g∈I min

(5)

where

#g (I ∩ O) = min #g (I), #g (O)



#g (I ∩ R0 ) = min #g (I), #g (R)/r



For deletion, we only use precision because overdeleting hurts readability much more significantly
than not deleting:
pdel (n)

where

=

P



#g (I∩O),#g (I∩R0 )
P
g∈I #g (I∩O)

g∈I min


#g (I ∩ O) = max #g (I) − #g (O), 0

#g (I ∩ R0 ) = max #g (I) − #g (R)/r, 0

(6)



Lexical
Phrasal
Syntactic

[RB]
[NN]
[JJ]
[VP]
[VP/PP]
[VP/S]
[NP/VP]
[NP]
[NP]

solely
objective
undue
accomplished
make a significant contribution
is generally acknowledged that
the manner in which NN
NNP ’s population
NNP ’s JJ legislation

→
→
→
→
→
→
→
→
→

only
goal
unnecessary
carried out
contribute greatly
is widely accepted that
the way NN
the people of NNP
the JJ law of NNP

Table 1: Example paraphrase rules in the Paraphrase Database (PPDB) that result in simplifications of the input. The
rules are synchronous context-free grammar (SCFG) rules where uppercase indicates non-terminal symbols. Nonterminals can be complex symbols like VP/S which indicates that the rule forms a verb phrase (VP) missing a sentence
(S) to its right. The final syntactic rule both simplifies and reorders the input phrase.

The precision of what is kept also reflects the sufficiency of deletions. The n-gram counts are also
weighted in R0 to compensate n-grams, such as the
word currently in the example, that are not considered as required simplification by human editors.
Together, in SARI, we use arithmetic average of
n-gram precisions Poperation and recalls Roperation :
SARI = d1 Fadd + d2 Fkeep + d3 Pdel

(7)

where d1 = d2 = d3 = 1/3 and
Poperation =

1
k

1
Roperation =
k
Foperation =

X

poperation (n)

n=[1,...,k]

X

roperation (n)

n=[1,...,k]

2 × Poperation × Roperation
Poperation + Roperation

operation ∈ [del, keep, add]
where k is the highest n-gram order and set to 4 in
our experiments.
3.2 Incorporating Large-Scale Paraphrase
Rules
Another challenge for text simplification is generating an ample set of rewrite rules that potentially simplify an input sentence. Most early work has relied
on either hand-crafted rules (Chandrasekar et al.,
1996; Carroll et al., 1999; Siddharthan, 2006; Vickrey and Koller, 2008) or dictionaries like WordNet
(Devlin et al., 1999; Kaji et al., 2002; Inui et al.,
2003). Other more recent studies have relied on
405

the parallel Normal-Simple Wikipedia Corpus to automatically extract rewrite rules (Zhu et al., 2010;
Woodsend and Lapata, 2011; Coster and Kauchak,
2011b; Wubben et al., 2012; Narayan and Gardent, 2014; Siddharthan and Angrosh, 2014; Angrosh et al., 2014). This technique does manage to
learn a small number of transformations that simplify. However, we argue that because the size of the
Normal-Simple Wikipedia parallel corpus is quite
small (108k sentence pairs with 2 million words),
the diversity and coverage of patterns that can be
learned is actually quite limited.
In this paper we will leverage the large-scale Paraphrase Database (PPDB)4 (Ganitkevitch et al., 2013;
Pavlick et al., 2015) as a rich source of lexical,
phrasal and syntactic simplification operations. It
is created by extracting English paraphrases from
bilingual parallel corpora using a technique called
“bilingual pivoting” (Bannard and Callison-Burch,
2005). The PPDB is represented as a synchronous
context-free grammar (SCFG), which is commonly
used as the formalism for syntax-based machine
translation (Zollmann and Venugopal, 2006; Chiang,
2007; Weese et al., 2011). Table 1 shows some example paraphrase rules in the PPDB.
PPDB employs 1000 times more data (106 million sentence pairs with 2 billion words) than the
Normal-Simple Wikipedia parallel corpus. The English portion of PPDB contains over 220 million
paraphrase rules, consisting of 8 million lexical,
73 million phrasal and 140 million syntactic para4

http://paraphrase.org

phrase patterns. The key differences between the
paraphrase rules from PPDB and the transformations learned by the naive application of SMT to
the Normal-Simple Wikipedia parallel corpus, are
that the PPDB paraphrases are much more diverse.
For example, PPDB contains 214 paraphrases for
ancient including antique, ancestral, old, age-old,
archeological, former, antiquated, longstanding, archaic, centuries-old, and so on. However, there is
nothing inherent in the rule extraction process to say
which of the PPDB paraphrases are simplifications.
In this paper, we model the task by incorporating
rich features into each rule and let SMT advances
in decoding and optimization determine how well a
rule simplifies an input phrase. An alternative way
of using PPDB for simplification would be to simply discard any of its rules which did not result in
a simplified output, possibly using a simple supervised classifier (Pavlick and Callison-Burch, 2016).
3.3 Simplification-specific Features for
Paraphrase Rules
Designing good features is an essential aspect of
modeling. For each input sentence i and its candidate output sentence j, a vector of feature functions
ϕ
~ = {ϕ1 ...ϕN } are combined with a weight vector
w
~ in a linear model to obtain a single score hw~ :
hw~ (i, j) = w
~ ·ϕ
~ (i, j)

(8)

In SMT, typical feature functions are phrase translation probabilities, word-for-word lexical translation probabilities, a rule application penalty (which
governs whether the system prefers fewer longer
phrases or a greater number of shorter phrases), and
a language model probability. Together these features are what the model uses to distinguish between
good and bad translations. For monolingual translation tasks, previous research suggests that features
like paraphrase probability and distributional similarity are potentially helpful in picking out good
paraphrases (Chan et al., 2011) and for text-to-text
generation (Ganitkevitch et al., 2012b). While these
two features quantify how good a paraphrase rule is
in general, they do not indicate how good the rule is
for a specific task, like simplification.
For each paraphrase rule, we use all the 33 features that were distributed with PPDB 1.0 and add
406

9 new features for simplification purposes:5 length
in characters, length in words, number of syllables,
language model scores, and fraction of common English words in each rule. These features are computed for both sides of a paraphrase pattern, the word
with the maximum number of syllables on each side
and the difference between the two sides, when it is
applicable. We use language models built from the
Gigaword corpus and the Simple Wikipedia corpus
collected by Kauchak (2013). We also use a list of
3000 most common US English words compiled by
Paul and Bernice Noll.6
3.4

Creating Multiple References

Like with machine translation, where there are many
equally good translations, in simplification there
may be several ways of simplifying a sentence. Most
previous work on text simplification only uses a single reference simplification, often from the Simple
Wikipedia. This is undesirable since the Simple
Wikipedia contains a large proportion of inadequate
or inaccurate simplifications (Xu et al., 2015) .
In this study, we collect multiple human reference
simplifications that focus on simplification by paraphrasing rather than deletion or splitting. We first
selected the Simple-Normal sentence pairs of similar length (≤ 20% differences in number of tokens)
from the Parallel Wikipedia Simplification (PWKP)
corpus (Zhu et al., 2010) that are more likely to be
paraphrase-only simplifications. We then asked 8
workers on Amazon Mechanical Turk to rewrite a
selected sentence from Normal Wikipedia (a subset
of PWKP) into a simpler version while preserving
its meaning, without losing any information or splitting sentence. We removed bad workers by manual inspection on the worker’s first several submissions on the basis of a recent study (Gao et al., 2015)
on crowdsourcing translation that suggests Turkers’
performance stays consistent over time and can be
reliably predicted by their first few translations.
In total, we collected 8 reference simplifications
for 2350 sentences, and randomly split them into
2000 sentences for tuning, 350 for evaluation. Many
crowdsourcing workers were able to provide simplifications of good quality and diversity (see Table 2
5

We release the data with details for each feature.
http://www.manythings.org/vocabulary/
lists/l/noll-about.php
6

for an example and Table 4 for the manual quality
evaluation). Having multiple references allows us to
develop automatic metrics similar to BLEU to take
advantage of the variation across many people’s simplifications. We leave more in-depth investigations
on crowdsourcing simplification (Pellow and Eskenazi, 2014a,b) for future work.
3.5 Tuning Parameters
Like in statistical machine translation, we set the
weights of the linear model w
~ in the Equation (8)
so that the system’s output is optimized with respect to the automatic evaluation metric on the 2000
sentence development set. We use the pairwise
ranking optimization (PRO) algorithm (Hopkins and
May, 2011) implemented in the open-source Joshua
toolkit (Ganitkevitch et al., 2012a; Post et al., 2013)
for tuning.
Specifically, we train the system to distinguish a
good candidate output j from a bad candidate j 0 ,
measured by an objective function o (Section 3.1),
for an input sentence i:
o(i, j) >o(i, j 0 ) ⇐⇒ hw~ (i, j) > hw~ (i, j 0 )
⇐⇒ hw~ (i, j) − hw~ (i, j 0 ) > 0

⇐⇒ w
~ ·ϕ
~ (i, j) − w
~ ·ϕ
~ (i, j 0 ) > 0

(9)

⇐⇒ w
~ · (~
ϕ(i, j) − ϕ
~ (i, j 0 )) > 0

Thus, the optimization reduces to a binary classification problem. Each training instance is the difference vector ϕ
~ (i, j) − ϕ
~ (i, j 0 )) of a pair of candidates, and its training label is positive or negative
depending on whether the value of o(i, j) − o(i, j 0 )
is positive or negative. The candidates are generated
according to hw~ at each iteration, and sampled for
making the training tractable. We use different metrics: BLEU, FKBLEU and SARI as objectives.

4

Experiments and Analyses

We implemented all the proposed adaptations into
the open source syntactic machine translation decoder Joshua (Post et al., 2013),7 and conducted
the experiments with PPDB and the dataset of 2350
sentences collected in Section 3.4. Most recent
7

http://joshua-decoder.org/ We augment its latest version to include the text-to-text generation functionality
described in this paper.

407

Paraphrase Rule
principal → key
principal → main
principal → major
principal → chief
principal → core
principal → principal
principal → top
principal → senior
principal → lead
principal → primary
principal → prime
principal → keynote
able-bodied → valid
able-bodied → sound
able-bodied → healthy
able-bodied → able-bodied
able-bodied → job-ready
able-bodied → employable
able-bodied → non-disabled

Trans. Model Score
4.515
4.514
4.358
3.205
3.025
2.885
2.600
2.480
2.377
2.171
1.432
-0.795
6.435
5.838
4.446
3.372
1.611
-0.363
-2.207

Table 3: Qualitative analysis of candidate paraphrases
ranked by the translation model in SBMT (PPDB +
SARI), showing that the model is optimized towards simplicity in addition to the correctness of paraphrases. The
final simplifications (in bold) are chosen in conjunction
with the language model to fit the context and further bias
towards more common n-grams.

end-to-end sentence simplification systems use a
basic phrase-based MT model trained on parallel
Wikipedia data using the Moses decoder (Štajner
et al., 2015, and others). One of the best systems
is PBMT-R by Wubben et al. (2012), which reranks
Moses’ n-best outputs based on their dissimilarity to
the input to promote simplification. We also build a
baseline by using BLEU as the tuning metric in our
adapted MT framework. We conduct both human
and automatic evaluation to demonstrate the advantage of the proposed simplification systems. We also
show the effectiveness of the two new metrics in tuning and automatic evaluation.
4.1

Qualitative Analysis

Table 2 shows a representative example of the simplification results. The PBMT-R model failed to
learn any good substitutions for the word ablebodied or the phrase are required to from the manually simplified corpora of limited size. In contrast,
our proposed method can make use of more para-

Sentence
Normal Wikipedia
Simple Wikipedia
Mechanical Turk #1
Mechanical Turk #2
PBMT-R (Wubben et al., 2012)
SBMT (PPDB + BLEU)
SBMT (PPDB + FKBLEU)
SBMT (PPDB + SARI)

Jeddah is the principal gateway to Mecca, Islam’s holiest city, which able-bodied Muslims
are required to visit at least once in their lifetime.
Jeddah is the main gateway to Mecca, the holiest city of Islam, where able-bodied Muslims
must go to at least once in a lifetime.
Jeddah is the main entrance to Mecca, the holiest city in Islam, which all healthy Muslims
need to visit at least once in their life.
Jeddah is the main entrance to Mecca, Islam’s holiest city, which pure Muslims are required to visit at least once in their lifetime.
Jeddah is the main gateway to Mecca, Islam’s holiest city, which able-bodied Muslims are
required of Muslims at least once in their lifetime.
Jeddah is the main door to Mecca, Islam’s holiest city, which sound Muslims are to go to
at least once in their life.
Jeddah is the main gateway to Mecca, Islam’s holiest city, which sound Muslims must
visit at least once in their life.
Jeddah is the main gateway to Mecca, Islam’s holiest city, which sound Muslims have to
visit at least once in their life.

Table 2: Example human reference simplifications and automatic simplification system outputs. The bold font highlights the parts of the sentence that are different from the original version in the Normal Wikipedia, and strikethrough
denotes deletions.

phrases learned from the more abundant bilingual
texts. It improves method applicability to languages
other than English, for which no simpler version of
Wikipedia is available.
Our proposed approach also provides an intuitive way to inspect the ranking of candidate paraphrases in the translation model. This is done by
scoring each rule in PPDB by Equation 8 using the
weights optimized in the tuning process, as in Table 3. It shows that our proposed method is capable
of capturing the notion of simplicity using a small
amount of parallel tuning data. It correctly ranks key
and main as good simplifications for principal. Its
choices are not always perfect as it prefers sound
over healthy for able-bodied. The final simplification outputs are generated according to both the
translation model and the language model trained
on the Gigaword corpus to take into account context
and further bias towards more common n-grams.
4.2 Quantitative Evaluation of Simplification
Systems
For the human evaluation, participants were shown
the original English Wikipedia sentence as a reference and asked to judge a set of simplifications
that were displayed in random order. They evaluated a simplification from each system, the Simple Wikipedia version, and a Turker simplification.
Judges rated each simplification on two 5-point
408

scales of meaning retention and grammaticality (0
is the worst and 4 is the best). We also ask participants to rate Simplicity Gain (Simplicity+) by counting how many successful lexical or syntactic paraphrases occurred in the simplification. We found this
makes the judgment easier and that it is more informative than rating the simplicity directly on 5-point
scale, since the original sentences have very different readability levels to start with. More importantly,
using simplicity gain avoids over-punishment of errors, which are already penalized for poor meaning
retention and grammaticality, and thus reduces the
bias towards very conservative models. We collect
judgments on these three criteria from five different
annotators and report the average scores.
Table 4 shows that our best system, a syntacticbased MT system (SBMT) using PPDB as the
source of paraphrase rules and tuning towards the
SARI metric, achieves better performance in all
three simplification measurements than the state-ofthe-art system PBMT-R. The relatively small values of simplicity gain, even for the two human references (Simple Wikipedia and Mechanical Turk),
clearly show the major challenge of simplification,
which is the need of not only generating paraphrases
but also ensuring the generated paraphrases are simpler while fitting the contexts. Although many researchers have noticed this difficulty, PBMT-R is
one of the few that tried to address it by promoting

Normal Wikipedia
Simple Wikipedia
Mechanical Turk
PBMT-R (Wubben et al., 2012)
SBMT (PPDB + BLEU)
SBMT (PPDB + FKBLEU)
SBMT (PPDB + SARI)

Grammar
4.00
3.72
3.70
3.18
4.00
3.30
3.50

Meaning
4.00
3.24
3.36
2.83
4.00
3.05
3.16

Simplicity+
0.00
1.03
1.35
0.47
0.00
0.48
0.65

#tokens
23
22
19
20
23
21
23

#chars
125
116
104
108
125
107
118

Edit Dist.
0.00
6.69
8.25
5.96
0.00
4.03
3.98

Table 4: Human evaluation (Grammar, Meaning, Simplicity+) and basic statistics of our proposed systems (SBMTs)
and baselines. PBMT-R is an reimplementation of the state-of-the-art system by Wubben et al. (2012). Newly proposed
metrics FKBLEU and SARI show advantages for tuning.
Normal Wikipedia
Simple Wikipedia
Mechanical Turk
PBMT-R (Wubben et al., 2012)
SBMT (PPDB + BLEU)
SBMT (PPDB + FKBLEU)
SBMT (PPDB + SARI)

FK
12.88
11.25
10.80
11.10
12.88
10.75
10.90

BLEU
99.05
66.75
100.0
63.12
99.05
74.48
72.36

iBLEU
78.41
53.53
74.31
48.91
78.41
58.10
58.15

FKBLEU
62.48
61.75
73.60
59.00
62.48
66.68
66.57

SARI
26.05
38.42
43.71
33.77
26.05
34.18
37.91

Table 5: Automatic evaluation of different simplification systems. Most systems achieve similar FK readability scores
as human. The SARI metric ranks all 5 different systems and 3 human references in the same order as human assessment. Tuning towards BLEU with all 8 references results in identical transformation (same as Normal Wikipedia),
as this can get a near-perfect BLEU score of 99.05 (out of 100).

outputs that are dissimilar to the input. Our best system is able to make more effective paraphrases (better Simplicity+) while introducing less errors (better
Grammar and Meaning).
Table 5 shows the automatic evaluation. An encouraging fact is that SARI metric ranks all 5 different systems and 3 human references in the same
order as human assessment. Most systems achieve
similar FK readability as human editors, using fewer
words or words with fewer syllables. Tuning towards BLEU with all 8 references results in no transformation (same as input), as this can get a nearperfect BLEU score of 99.05 (out of 100).
Table 6 shows the computation time for different
metrics. SARI is only slightly slower than BLEU
but achieves much better simplification quality.
BLEU
FKBLEU
SARI

Time (milliseconds)
0.12540908
1.2527733
0.15506646

Table 6: Average computation time of different metrics
per candidate sentence.
409

4.3

Correlation of Automatic Metrics with
Human Judgments

Table 7 shows the correlation of automatic metrics
with human judgment. There are several interesting
observations.
First, simplicity is essential in measuring the
goodness of simplification. However, none of the
existing metrics (i.e. FK, BLEU, iBLEU) demonstrate any significant correlation with the simplicity
scores rated by humans, same as noted in previous
work (Wubben et al., 2012; Štajner et al., 2014). In
contrast, our two new metrics, FKBLEU and SARI,
achieve a much better correlation with humans in
simplicity judgment while still capturing the notion
of grammaticality and meaning preservation. This
explains why they are more suitable than BLEU to
be used in training the simplification models. In
particular, SARI provides a balanced and integrative
measurement of system performance that can assist
iterative development. To date, developing advanced
simplification systems has been a difficult and timeconsuming process, since it is impractical to run new

Spearman’s ρ
FK
BLEU
BLEU
iBLEU
iBLEU
FKBLEU
SARI

ref.
none
single
multiple
single
multiple
multiple
multiple

Grammar
- 0.002 (≈ .976)
0.366 (<.001)
0.589 (<.001)
0.313 (<.001)
0.492 (<.001)
0.349 (<.001)
0.342 (<.001)

Meaning
0.136 (<.010)
0.459 (<.001)
0.701 (<.001)
0.397 (<.001)
0.609 (<.001)
0.410 (<.001)
0.397 (<.001)

Simplicity+
0.147 (<.010)
0.151 (<.005)
0.111 (<.050)
0.149 (<.005)
0.141 (<.010)
0.235 (<.001)
0.343 (<.001)

Table 7: Correlations (and two-tailed p-values) of metrics against the human ratings at sentence-level (also see Figure
3). In this work, we propose to use multiple (eight) references and two new metrics: FKBLEU and SARI. For all three
criteria of simplification quality, SARI correlates reasonably with human judgments. In contrast, previous works use
only a single reference. Existing metrics BLEU and iBLEU show higher correlations on grammaticality and meaning
preservation using multiple references, but fail to measure the most important aspect of simplification – simplicity.

human evaluation every time a new model is built or
parameters are adjusted.
Second, the correlation of automatic metrics with
human judgment of grammaticality and meaning
preservation is higher than any reported before
(Wubben et al., 2012; Štajner et al., 2014). It validates our argument that constraining simplification
to only paraphrasing reduces the complication from
deletion and splitting, and thus makes automatic
evaluation more feasible. Using multiple references
further improves the correlations.
4.4 Why Does BLEU Correlate Strongly with
Meaning/Grammar, and SARI with
Simplicity?
Here we look more deeply at the correlations of
BLEU and SARI with human judgments. Our SARI
metric has highest correlation with human judgments of simplicity, but BLEU exhibits higher correlations on grammaticality and meaning preservation.
BLEU was designed to evaluate bilingual translation systems. It measures the n-gram precision of
a system’s output against one or more references.
BLEU ignores recall (and compensates for this with
its brevity penalty). BLEU prefers an output that is
not too short and contains only n-grams that appear
in any reference. The role of multiple references
in BLEU is to capture allowable variations in translation quality. When applied to monolingual tasks
like simplification, BLEU does not take into account
anything about the differences between the input and
the references. In contrast, SARI takes into account
both precision and recall, by looking at the difference between the references and the input sentence.
410

Figure 2: A scatter plot of BLEU scores vs. SARI scores
for the individual sentences in our test set. The metrics’
scores for many sentences substantially diverge. Few of
the sentences that scored perfectly in BLEU receive a
high score from SARI.

In this work, we use multiple references to capture
many different ways of simplifying the input.
Unlike bilingual translation, the more references
created for the monolingual simplification task the
more n-grams of the original input will be included
in the references. That means, with more references,
outputs that are close or identical to the input will get
high BLEU. Outputs with few changes also receive
high Grammar/Meaning scores from human judges;
but these do not necessarily get high SARI score nor
are they good simplifications. BLEU therefore tends
to favor conservative systems that do not make many
changes, while SARI penalizes them. This can be

SARI vs. Grammar

SARI vs. Meaning

SARI vs. Simplicity

4

Human Score

3

2

1

0
0.1

0.2

0.3

0.4

0.5

0.6

0.7 0.1

0.2

0.3

0.4

0.5

0.6

0.7 0.1

0.0

0.2

0.4

0.6

0.8

1.0

1.2 0.0

0.2

0.4

0.6

0.8

1.0

1.2 0.0

BLEU vs. Grammar

BLEU vs. Meaning

0.2

0.3

0.4

0.5

0.6

0.7

0.2

0.4

0.6

0.8

1.0

1.2

BLEU vs. Simplicity

4

Human Rating

Human Score

3

2

1

0

Automatic Score

Automatic Score

Automatic Score

Figure 3: Scatter plots of automatic metrics against human scores for individual sentences.

seen in Figure 2 where sentences with a BLEU score
of 1.0 receive a range of scores from SARI.
The scatter plots in Figure 3 further illustrate the
above analysis. These plots emphasize the correlation of high human scores on meaning/grammar for
systems that make few changes (which BLEU rewards, but SARI does not). The tradeoff is that conservative outputs with few or no changes do not result in increased simplicity. SARI correctly rewards
systems that make changes that simplify the input.

5

Conclusions and Future Work

In this paper, we presented an effective adaptation
of statistical machine translation techniques. We
find the approach promising in suggesting two new
directions: designing tunable metrics that correlate with human judgements and using simplicityenriched paraphrase rules derived from larger data
than the Normal-Simple Wikipedia dataset. For future work, we think it might be possible to design
a universal metric that works for multiple text-totext generation tasks (including sentence simplification, compression and error correction), at the same
411

time using the same idea of comparing system output against multiple references and against the input.
The metric could possibly include tunable parameters or weighted human judgments on references to
accommodate different tasks. Finally, we are also
interested in designing neural translation models for
the simplification task.

Acknowledgments
The authors would like to thank Juri Ganitkevitch,
Jonny Weese, Kristina Toutanova, Matt Post, and
Shashi Narayan for valuable discussions. We also
thank action editor Stefan Riezler and three anonymous reviewers for their thoughtful comments. This
material is based on research sponsored by the NSF
under grant IIS-1430651 and the NSF GRFP under
grant 1232825. The views and conclusions contained in this publication are those of the authors
and should not be interpreted as representing official policies or endorsements of the NSF or the U.S.
Government. This research is also supported by the
Alfred P. Sloan Foundation, and by Facebook via a
student fellowship and a faculty research award.

References
Allen, D. (2009). A study of the role of relative
clauses in the simplification of news texts for
learners of English. System, 37(4):585–599.
Amancio, M. A. and Specia, L. (2014). An analysis
of crowdsourced text simplifications. In Proceedings of the 3rd Workshop on Predicting and Improving Text Readability for Target Reader Populations (PITR).
Angrosh, M., Nomoto, T., and Siddharthan, A.
(2014). Lexico-syntactic text simplification and
compression with typed dependencies. In Proceedings of the 14th Conference of the European Chapter of the Association for Computational Linguistics (EACL).
Bannard, C. and Callison-Burch, C. (2005). Paraphrasing with bilingual parallel corpora. In Proceedings of the 43rd Annual Meeting of the Association for Computational Linguistics (ACL).
Biran, O., Brody, S., and Elhadad, N. (2011).
Putting it simply: A context-aware approach to
lexical simplification. In Proceedings of the 49th
Annual Meeting of the Association for Computational Linguistics: Human Language Technologies (ACL-HLT).
Carroll, J., Minnen, G., Pearce, D., Canning, Y., Devlin, S., and Tait, J. (1999). Simplifying text for
language-impaired readers. In Proceedings of the
14th Conference of the 9th European Conference
for Computational Linguistics (EACL).
Chan, T. P., Callison-Burch, C., and Van Durme,
B. (2011). Reranking bilingually extracted paraphrases using monolingual distributional similarity. In Proceedings of the Workshop on Geometrical Models of Natural Language Semantics
(MTTG).
Chandrasekar, R., Doran, C., and Srinivas, B.
(1996). Motivations and methods for text simplification. In Proceedings of the 16th Conference
on Computational linguistics (COLING).
Chen, B., Kuhn, R., and Larkin, S. (2012a). PORT:
A precision-order-recall MT evaluation metric for
tuning. In Proceedings of the 50th Annual Meeting of the Association for Computational Linguistics (ACL).
412

Chen, D. L. and Dolan, W. B. (2011). Collecting
highly parallel data for paraphrase evaluation. In
Proceedings of the 49th Annual Meeting of the Association for Computational Linguistics (ACL).
Chen, H.-B., Huang, H.-H., Chen, H.-H., and
Tan, C.-T. (2012b). A simplification-translationrestoration framework for cross-domain SMT applications. In Proceedings of the 24th International Conference on Computational Linguistics
(COLING).
Chiang, D. (2007). Hierarchical phrase-based translation. Computational Linguistics, 33(2):201–
228.
Clarke, J. and Lapata, M. (2006). Models for
sentence compression: A comparison across domains, training requirements and evaluation measures. In Proceedings of the 21st International
Conference on Computational Linguistics and
44th Annual Meeting of the Association for Computational Linguistics (ACL-COLING).
Coster, W. and Kauchak, D. (2011a). Learning to
simplify sentences using Wikipedia. In Proceedings of the Workshop on Monolingual Text-To-Text
Generation.
Coster, W. and Kauchak, D. (2011b). Simple English Wikipedia: A new text simplification task.
In Proceedings of the 49th Annual Meeting of the
Association for Computational Linguistics: Human Language Technologies (ACL-HLT).
Dahlmeier, D. and Ng, H. T. (2012). Better evaluation for grammatical error correction. In Proceedings of the 2012 Conference of the North
American Chapter of the Association for Computational Linguistics: Human Language Technologies (NAACL-HLT).
De Belder, J. and Moens, M.-F. (2010). Text simplification for children. In Proceedings of the SIGIR
Workshop on Accessible Search Systems.
Devlin, S., Tail, J., Canning, Y., Carroll, J., Minnen, G., and Pearce, D. (1999). The application
of assistive technology in facilitating the comprehension of newspaper text by aphasic people. Assistive Technology on the Threshold of the New
Millennium, page 160.
Evans, R., Orasan, C., and Dornescu, I. (2014).
An evaluation of syntactic simplification rules

for people with autism.
In Proceedings of
the 3rd Workshop on Predicting and Improving
Text Readability for Target Reader Populations
(PITR).
Felice, M. and Briscoe, T. (2015). Towards a standard evaluation method for grammatical error detection and correction. In Proceedings of the
2015 Conference of the North American Chapter
of the Association for Computational Linguistics
(NAACL).
Feng, L. (2008). Text simplification: A survey. The
City University of New York, Technical Report.
Filippova, K., Alfonseca, E., Colmenares, C. A.,
Kaiser, L., and Vinyals, O. (2015). Sentence compression by deletion with LSTMs. In Proceedings
of the 2015 Conference on Empirical Methods in
Natural Language Processing (EMNLP).
Filippova, K. and Strube, M. (2008). Dependency
tree based sentence compression. In Proceedings
of the Fifth International Natural Language Generation Conference (INLG).
Galley, M., Brockett, C., Sordoni, A., Ji, Y., Auli,
M., Quirk, C., Mitchell, M., Gao, J., and Dolan,
B. (2015). deltaBLEU: A discriminative metric
for generation tasks with intrinsically diverse targets. In Proceedings of the 53rd Annual Meeting
of the Association for Computational Linguistics
(ACL).
Ganitkevitch, J., Cao, Y., Weese, J., Post, M., and
Callison-Burch, C. (2012a). Joshua 4.0: Packing,
PRO, and paraphrases. In Proceedings of the Seventh Workshop on Statistical Machine Translation
(WMT).
Ganitkevitch, J., Van Durme, B., and CallisonBurch, C. (2012b). Monolingual distributional
similarity for text-to-text generation. In Proceedings of the First Joint Conference on Lexical and
Computational Semantics (*SEM).
Ganitkevitch, J., Van Durme, B., and CallisonBurch, C. (2013).
PPDB: The paraphrase
database. In Proceedings of the 2013 Conference
of the North American Chapter of the Association
for Computational Linguistics (NAACL).
Gao, M., Xu, W., and Callison-Burch, C. (2015).
Cost optimization in crowdsourcing translation.
413

In Proceedings of the 2015 Conference of the
North American Chapter of the Association for
Computational Linguistics (NAACL).
Hopkins, M. and May, J. (2011). Tuning as ranking. In Proceedings of the Conference on Empirical Methods in Natural Language Processing
(EMNLP).
Horn, C., Manduca, C., and Kauchak, D. (2014).
Learning a lexical simplifier using Wikipedia. In
Proceedings of the 52th Annual Meeting of the Associatioin for Computational Linguistics (ACL).
Hwang, W., Hajishirzi, H., Ostendorf, M., and Wu,
W. (2015). Aligning sentences from Standard
Wikipedia to Simple Wikipedia. In Proceedings of the 2015 Conference of the North American Chapter of the Association for Computational
Linguistics (NAACL).
Inui, K., Fujita, A., Takahashi, T., Iida, R., and
Iwakura, T. (2003). Text simplification for reading assistance: A project note. In Proceedings of
the 2nd International Workshop on Paraphrasing
(IWP).
Kaji, N., Kawahara, D., Kurohash, S., and Sato, S.
(2002). Verb paraphrase based on case frame
alignment. In Proceedings of the 40th Annual
Meeting on Association for Computational Linguistics (ACL).
Kauchak, D. (2013). Improving text simplification
language modeling using unsimplified text data.
In Proceedings of the 2013 Conference of the Association for Computational Linguistics (ACL).
Kincaid, J. P., Fishburne Jr, R. P., Rogers, R. L., and
Chissom, B. S. (1975). Derivation of new readability formulas (automated readability index, fog
count and Flesch reading ease formula) for Navy
enlisted personnel. Technical report, Defence
Technical Information Center (DTIC) Document.
Knight, K. and Marcu, D. (2002). Summarization
beyond sentence extraction: A probabilistic approach to sentence compression. Artificial Intelligence.
Liu, C., Dahlmeier, D., and Ng, H. T. (2010).
TESLA: Translation evaluation of sentences with
linear-programming-based analysis. In Proceedings of the Joint Fifth Workshop on Statistical Machine Translation and Metrics (MATR).

Miwa, M., Saetre, R., Miyao, Y., and Tsujii, J.
(2010). Entity-focused sentence simplification for
relation extraction. In Proceedings of the 23rd
International Conference on Computational Linguistics (COLING).
Napoles, C., Sakaguchi, K., Post, M., and Tetreault,
J. (2015). Ground truth for grammatical error
correction metrics. In Proceedings of the 53rd
Annual Meeting of the Association for Computational Linguistics (ACL).
Narayan, S. and Gardent, C. (2014). Hybrid simplification using deep semantics and machine translation. In Proceedings of the 52nd Annual Meeting of the Association for Computational Linguistics (ACL).
Och, F. J. (2003). Minimum error rate training in
statistical machine translation. In Proceedings of
the 41st Annual Meeting on Association for Computational Linguistics (ACL).
Pavlick, E., Bos, J., Nissim, M., Beller, C., Durme,
B. V., and Callison-Burch, C. (2015). Adding semantics to data-driven paraphrasing. In Proceedings of the 53rd Annual Meeting of the Association for Computational Linguistics (ACL).
Pavlick, E. and Callison-Burch, C. (2016). Simple
PPDB: A paraphrase database for simplification.
In The 54th Annual Meeting of the Association for
Computational Linguistics (ACL).
Pellow, D. and Eskenazi, M. (2014a). An open
corpus of everyday documents for simplification
tasks. In Proceedings of the 3rd Workshop on Predicting and Improving Text Readability for Target
Reader Populations (PITR).
Pellow, D. and Eskenazi, M. (2014b). Tracking human process using crowd collaboration to enrich
data. In Proceedings of Second AAAI Conference on Human Computation and Crowdsourcing
(HCOMP).
Petersen, S. E. and Ostendorf, M. (2007). Text simplification for language learners: A corpus analysis. In Proceedings of Workshop on Speech and
Language Technology for (SLaTE).
Post, M., Ganitkevitch, J., Orland, L., Weese, J.,
Cao, Y., and Callison-Burch, C. (2013). Joshua
5.0: Sparser, better, faster, server. In Proceed414

ings of the Eighth Workshop on Statistical Machine Translation (WMT).
Rello, L., Baeza-Yates, R. A., and Saggion, H.
(2013). The impact of lexical simplification by
verbal paraphrases for people with and without
dyslexia. In Proceedings of the 14th International Conference on Intelligent Text Processing
and Computational Linguistics (CICLing).
Rush, A. M., Chopra, S., and Weston, J. (2015).
A neural attention model for abstractive sentence
summarization. In Proceedings of the 2015 Conference on Empirical Methods in Natural Language Processing (EMNLP).
Siddharthan, A. (2006). Syntactic simplification and
text cohesion. Research on Language and Computation, 4(1):77–109.
Siddharthan, A. (2014). A survey of research on
text simplification. Special issue of International
Journal of Applied Linguistics, 165(2).
Siddharthan, A. and Angrosh, M. (2014). Hybrid
text simplification using synchronous dependency
grammars with hand-written and automatically
harvested rules. In Proceedings of the 25th International Conference on Computational Linguistics (COLING).
Siddharthan, A. and Katsos, N. (2010). Reformulating discourse connectives for non-expert readers.
In Proceedings of the 2010 Annual Conference of
the North American Chapter of the Association
for Computational Linguistics: Human Language
Technologies (NAACL-HLT).
Siddharthan, A., Nenkova, A., and McKeown, K.
(2004). Syntactic simplification for improving
content selection in multi-document summarization. In Proceedings of the 20th International
Conference on Computational Linguistics (COLING).
Specia, L., Jauhar, S. K., and Mihalcea, R. (2012).
SemEval-2012 task 1: English lexical simplification. In Proceedings of the Sixth International
Workshop on Semantic Evaluation (SemEval).
Štajner, S., Béchara, H., and Saggion, H. (2015). A
deeper exploration of the standard PB-SMT approach to text simplification and its evaluation. In
Proceedings of the 53rd Annual Meeting of the
Association for Computational Linguistics (ACL).

Štajner, S., Mitkov, R., and Saggion, H. (2014). One
step closer to automatic evaluation of text simplification systems. In Proceedings of the 3rd Workshop on Predicting and Improving Text Readability for Target Reader Populations (PITR).

Unsupervised extraction of lexical simplifications
from Wikipedia. In Proceedings of the 2010 Annual Conference of the North American Chapter
of the Association for Computational Linguistics:
Human Language Technologies (ACL-HLT).

Sun, H. and Zhou, M. (2012). Joint learning of a
dual SMT system for paraphrase generation. In
Proceedings of the 50th Annual Meeting of the Association for Computational Linguistics (ACL).

Zhu, Z., Bernhard, D., and Gurevych, I. (2010). A
monolingual tree-based translation model for sentence simplification. In Proceedings of the 23rd
International Conference on Computational Linguistics (COLING).

Vickrey, D. and Koller, D. (2008). Sentence simplication for semantic role labeling. In Proceedings of the 46th Annual Meeting of the Association for Computational Linguistics: Human Language Technologies (ACL-HLT).
Watanabe, W. M., Junior, A. C., Uzêda, V. R.,
Fortes, R. P. d. M., Pardo, T. A. S., and Aluı́sio,
S. M. (2009). Facilita: Reading assistance
for low-literacy readers. In Proceedings of the
27th ACM International Conference on Design of
Communication (SIGDOC).
Weese, J., Ganitkevitch, J., Callison-Burch, C., Post,
M., and Lopez, A. (2011). Joshua 3.0: Syntaxbased machine translation with the thrax grammar
extractor. In Proceedings of the Sixth Workshop
on Statistical Machine Translation (WMT).
Woodsend, K. and Lapata, M. (2011). Learning to
simplify sentences with quasi-synchronous grammar and integer programming. In Proceedings of
the Conference on Empirical Methods in Natural
Language Processing (EMNLP).
Wubben, S., van den Bosch, A., and Krahmer, E.
(2012). Sentence simplification by monolingual
machine translation. In Proceedings of the 50th
Annual Meeting of the Association for Computational Linguistics (ACL).
Xu, W., Callison-Burch, C., and Napoles, C. (2015).
Problems in current text simplification research:
New data can help. Transactions of the Association for Computational Linguistics (TACL),
3:283–297.
Xu, W., Ritter, A., Dolan, B., Grishman, R., and
Cherry, C. (2012). Paraphrasing for style. In Proceedings of the 24th International Conference on
Computational Linguistics (COLING).
Yatskar, M., Pang, B., Danescu-Niculescu-Mizil, C.,
and Lee, L. (2010). For the sake of simplicity:
415

Zollmann, A. and Venugopal, A. (2006). Syntax
augmented machine translation via chart parsing.
In Proceedings of the Workshop on Statistical Machine Translation (WMT).

416

