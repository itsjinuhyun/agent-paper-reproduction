# PySBD: Pragmatic Sentence Boundary Disambiguation (NLP-OSS @ EMNLP 2020)

Full paper text (including references and appendices), extracted automatically from the PDF (https://aclanthology.org/2020.nlposs-1.15/). Extraction may have layout artifacts (two-column text, tables flattened).

PySBD: Pragmatic Sentence Boundary Disambiguation

Nipun Sadvilkar
Mark Neumann
Episource LLC
Allen Institute for Artificial Intelligence
nipun.sadvilkar@episource.com
markn@allenai.org

Abstract

to disambiguate these edge case scenarios and be
robust to known textual variation.
Our contributions in this paper are describing
an open-source, freely available tool for pragmatic
sentence boundary disambiguation. In particular,
we describe the implementation details of PySBD,
evaluate it in comparison to other open source SBD
tools and discuss it’s natural extensibility due to
it’s rule based nature.

In this paper, we present a rule-based sentence
boundary disambiguation Python package that
works out-of-the-box for 22 languages. We
aim to provide a realistic segmenter which can
provide logical sentences even when the format and domain of the input text is unknown.
In our work, we adapt the Golden Rules Set
(a language specific set of sentence boundary
exemplars) originally implemented as a ruby
gem pragmatic segmenter1 which we ported
to Python with additional improvements and
functionality. PySBD passes 97.92% of the
Golden Rule Set examplars for English, an
improvement of 25% over the next best open
source Python tool.

1

2

Introduction

Sentence Boundary Disambiguation (SBD), also
known as sentence boundary detection, is a key
underlying task for natural language processing. In
many NLP pipelines, gold standard SBD often assumed, and acts as a primary input to downstream
NLP tasks such as machine translation, named entity recognition and coreference resolution. However, in real world scenarios, text occurs in a variety
of input modalities, such as HTML forms, PDFs
and word processing doccument formats.
Although SBD is considered to be a simple problem, it becomes more complex in other domains
due to unorthodox use of punctuation symbols. For
example, drug names in medical documents, case
citations in legal text and references in academic
articles all use punctuation in ways which are uncommon in newswire documents. Simple SBD
approaches for English web text (treating - “?!:;.”
- as end of sentence markers) covers a majority
of cases, but an ideal SBD system should be able
1
https://github.com/diasks2/pragmatic_
segmenter

Related Work

Sentence segmentation methods can be broadly divided into 3 approaches: i) rules-based, requiring
hand crafted rules/heuristics; ii) Supervised machine learning, requiring annotated datasets, and
iii) Unsupervised machine learning, requiring distributional statistics derived from raw text.
(Palmer and Hearst, 1997) use decision trees and
neural networks in a supervised, feature based SBD
model, requiring part of speech information and
training data. (Kiss and Strunk, 2006) design punkt,
an unsupervised SBD model centered around the
observation that abbreviations are the main confounders for rule based sentence boundary models. Although it is unsupervised, punkt requires the
computation of various co-occurence and distributional statistics of a relevant corpora; as PySBD is
rule-based, it does not require a initial corpus of
text. (Evang et al., 2013) cast SBD as a character
sequence labelling problem and use features from
a recurrent neural network language model to train
a CRF labelling model.
Many SBD papers reject rule-based approaches
due to non-robustness, maintainability and performance. We reject these conclusions, and instead
focus on the positive features of rule-based systems
- namely that their errors are interpretable, rules can
be adjusted incrementally and their performance is
often on-par with learnt statistical models.

110
Proceedings of Second Workshop for NLP Open Source Software (NLP-OSS), pages 110–114
Virtual Conference, November 19, 2020. c 2020 Association for Computational Linguistics

Issues with benchmarks on PTB/WSJ corpora
SBD systems have historically been benchmarked
on the Wall Street Journal/Penn Treebank corpora
(Read et al., 2012). The majority of the sentences
found in the Penn Tree Bank are sentences that
end with a regular word followed by a period, testing the same sentence boundary cases repeatedly.
In the Brown Corpus 90% of potential sentence
boundaries come after a regular word. Although
the Wall Street Journal corpus is richer with numerical values, abbreviations and only 53% according to (Gale and Church, 1993) of sentences end
with a regular word followed by a period (Mikheev,
2002).
Given that commonly used training/evaluation
corpora do not contain a particularly large amount
of sentence marker variation, we use a Golden
Rule Set to enumerate edge cases observed in sentence boundaries. The Golden Rule Set contains 48
hand-constructed rules, designed to cover sentence
boundaries across a variety of domains. The GRS
is interpretable (each rule targets a specific type of
sentence boundary) and easy to extend with new
examples of particular sentence boundary markers.

3

Implementation

PySBD is divided into four high level components:
The Segmenter, Processor, Language and Cleaner
sub-modules.
The Segmenter class is the public API to PySBD.
It allows a user to set up a Segmenter in their language of choice, as well as specify additional options such as text cleaning and char span functionality. The Segmenter requires a two character ISO
639-1 code2 to process input text. Text extracted
from a PDF or obtained from OCR systems typically contains unusually formatted text, such as
line breaks in the middle of sentences. This can
be handled with the doc type option, or for more
aggressive text cleaning, the clean functionality
performs additional pre-filtering of the input text,
removing repeated and unnecessary punctuation.
The Processor contains the sentence segmentation logic, using rules to segment the input text.
The Processor contains several groups of sentence
segmentation rules, some of which are universal
across languages, and some of which are language
specific. These are grouped as follows:
• Common
2
https://en.wikipedia.org/wiki/List_
of_ISO_639-1_codes

• Standard
• ListItemReplacer
• AbbreviationReplacer
• ExclamationWords
• BetweenPunctuation
The Processor identifies sentence boundaries by
manipulating input text in 3 stages. Firstly, rules
are applied to alter the input text by adding intermediate unicode characters as placeholders to signify
that particular pieces of punctuation are not sentence boundaries. The segment stage identifies true
sentence boundaries by bypassing unicode characters and segments text into sentences using a much
simpler regex rule. Finally, the manipulated text is
transformed into original text form by replacing the
unicode placeholders with their original characters.
The Language holds all the languages supported
by PySBD. Each language is built on top of two
sub-components - Common and Standard - involving basic rules prevalent across languages. Common rules encompass the main sentence boundary
regexes; AM-PM regexes handle numerically expressed time periods; number regexes handle period/newline characters before or after single/multidigit numbers and additional rules handle quotation, parenthesis, and numerical references within
the input text. The Standard rule set contains regex
patterns to handle single/double punctuation, geolocation references, fileformat mentions and ellipsis
in input text. The ListItemReplacer rule set handles
itemized, ordered/unordered lists; the AbbreviationReplacer contains language specific common
abbreviations. Finally, the ExclaimationWords and
BetweenPunctuation rules handle language specific
exclamations and more complicated punctuation
cases.
In practice, text encountered in the wild is noisy,
containing extraneous line breaks, unicode characters, uncommon spacing and hangovers from document structure. In order to handle this, PySBD
provides an optional component to handle such
texts. The Cleaner is passed as an option through
the top-level Segmenter component and provides
text cleaning rules for cases like irregular newline
characters, tables of contents, URLs, HTML tags
and text involving no space between sentences. As
the text cleaning rules perform a destructive operation, this feature is incompatible with the char span
functionality, as mapping back to character indices
within the original text is no longer possible.

111

4

Experimental Setup

Data Contrary to the WSJ, Brown and GENIA
datasets mentioned in (Read et al., 2012), we use
language specific Golden Rules Sets for our experiments. There are total 22 Golden Rules sets for following languages - English, Marathi, Hindi, Bulgarian, Español (Spanish), Russian, Arabic, Amharic,
Armenian, Persian, Urdu, Polish, Chinese, Dutch,
Danish, French, Italian, Greek, Burmese, Japanese,
Deutsch (Germen), Kazakh.
The Golden Rules Sets are devised by considering possible sentence boundaries per language as
well as considering different domains. For example the English language GRS is comprised of 48
golden rules3 from formal and informal domains
to cover a wide variety of phenomena. For example, news articles are grammatically and punctually
correct; scientific literature often involves numbers,
abbreviations and bibliography references, and Informal domain like Web Text - E-mail, Social media text involves irregular punctuation and ellipses.
To ensure our rules-based system built with respect
to the Golden Rules Set generalizes well in the real
world, we have also performed a benchmark comparison on the GENIA corpus (Kim et al., 2003),
a dataset of linguistic annotations on top of the abstracts of biomedical papers. The GENIA corpus
provides both raw and segmented abstracts, which
we use as natural data for our evaluation.
Setup We evaluate PySBD and other segmentation tools on two corpora - the English Golden
Rules Set and GENIA corpus.

5

Comparison to alternatives

Table 1 summarizes accuracy of PySBD and the alternative Python SBD modules on English Golden
Rules Set and the GENIA corpus. The supervised machine learning based sentence segmenters,
stanza (Qi et al., 2020) and spacy dependency parsing (spacy dep) (Honnibal and Montani, 2017) are
slower compared to other python modules and
seem to segment incorrectly when text contains
mixed case words or abrupt punctuation within
words, which is prevalent in biomedical domain.
Inability to generalise on out of domain corpora is
a main drawback of using supervised learning for
SBD.

Tool

GRS

GENIA

blingfire
syntok
spaCy
spacy dep
stanza
NLTK
PySBD

75.00
68.75
52.08
54.17
72.92
56.25
97.92

86.95
80.90
76.80
39.20
63.40
87.95
97.00

Table 1: Accuracy (%) of PySBD compared to other
open source SBD packages with respect to the English
Golden Rule Set and the GENIA corpus.

NLTK’s (Bird, 2006) PunktSentenceTokenizer
is based on an unsupervised algorithm (Kiss and
Strunk, 2006) and fails to segment text containing
brackets, itemized text and abbreviations as sentence boundaries. In contrast, practically all the
modules following a rules-based approach - blingfire (Bling Team, 2020), syntok (Leitner, 2020) and
PySBD - appear to be faster and more accurate on
both corpora. Blingfire and syntok modules struggle when text has decimal numbers, abbreviations,
brackets and mixed cased words prior to or following the true sentence boundary. Lastly, the 3%
drop in PySBD’s accuracy on the GENIA corpus
is caused by splitting itemized text into segments,
whereas the GENIA abstracts contain single sentences with multiple bulleted lists. We feel that this
segmentation choice comes down to preference,
and both are equally valid.
Table 2 shows the runtime performance of each
module on the entire text of “The Adventures of
Sherlock Holmes” 4 , which contains 10K lines and
100K words. The experiment was performed on
Intel Core i5 processor running at 2.9 GHz clock
speed. Blingfire module is the fastest since it is
extremely performance oriented (at cost of reduced
maintainability/extensibility). Although PySBD
is slower than several alternatives, it is considerably faster than running full pipelines and is a good
choice for users who require high accuracy segmentations. Our comparisons cover a variety of different implementations (C++, Cython, Pytorch), approaches (model-based, distributional, rule-based)
and are representative of practical choices for an
NLP practitioner.

3
https://s3.amazonaws.com/
tm-town-nlp-resources/golden_rules.txt

4
http://www.gutenberg.org/files/1661/
1661-0.txt

112

Tool

Speed(ms)

Language

Accuracy (%)

blingfire
syntok
spaCy
spacy dep
stanza
NLTK
PySBD

85.24
1764.11
1523.20
26850.69
48383.46
780.49
9483.96

Amharic
Arabic
Armenian
Bulgarian
Burmese
Chinese
Danish
Deutsch
Dutch
French
Greek
Hindi
Italian
Japanese
Kazakh
Marathi
Persian
Polish
Russian
Spanish
Urdu

80.95%
70.40%
63.75%
93.35%
48.05%
85.35%
91.40%
80.95%
91.40%
91.90%
91.05%
88.50%
90.55%
96.45%
63.20%
92.60%
84.95%
55.48%
88.55%
92.65%
77.55%

Table 2: Speed benchmark on the entire text of “The
adventures of Sherlock Holmes” for PySBD compared
to other open source SBD packages.

6

Discussion

6.1

Package Development

We use Test-driven Development (TDD) whilst
developing, first write a test for one of the rule
from Golden Rules Set that fails intentionally, before writing functional code to pass the test. The
approach used by our python module is rulesbased. We employ Python’s standard library module called re5 which provides regular expression
(regex) matching operations for text processing.
6.2

Non-destructive Segmentation

Our module does non-destructive sentence tokenization, as when dealing with noisy text, character offsets into the original documents are often desirable. The indices are obtained after postprocess
stage by mapping post-processed sentence start indices into the original input text. Upon enabling
this feature, the output format is a list of TextSpan
objects containing sentence, start and end character
indices. The character spans makes it easy to navigate to any sentence within the unaltered original
text.
6.3

Table 3: Accuracy of PySBD’s multilingual modules
on the OPUS-100 multilingual corpus test sets, containing 2000 sentences per language. Each language module build with respect to its own GRS.

Multilingual Implementation

NLP research predominantly focuses on developing dataset and methods for English language despite the many benefits of working on other languages (Ruder, 2020). An advantage of PySBD’s
rule-based approach is straightforward extension
to new languages. PySBD has support for 22 languages spanning many language families, each having its own Golden Rules Set. Adding support for
a new language involves adding language specific
rules to the Golden Rules Set and adding language
specific punctuation markers to a new language

module. This modular language support allows
PySBD to be maintained in a community driven
way by open source NLP practitioners. For example, we extended the original Ruby pragmatic
segmeter by adding support for Marathi by forming
the Golden Rules and identifying Marathi language
specific sentence syntax, punctuations and abbreviations resulting in a usable module within 1 hour
of work. If you would like to contribute to the
PySBD module by updating existing GRS or by
adding support for new language then refer to our
contributing guidelines6 to get you started.
We benchmarked PySBD on the OPUS-100 parallel multilingual corpus, covering 100 languages
(Tiedemann, 2012). We used the test sets of 21
of the languages excluding English which contain
2000 sentences per language (Due to unavailability
of the test set for Armenian, we used its train set,
containing 7000 sentences). Due to noisy nature
of OPUS (on inspection, multiple sentences were
present on individual lines in the test sets) and lack

5
https://docs.python.org/3/library/re.
html

6
https://github.com/nipunsadvilkar/
pySBD/blob/master/CONTRIBUTING.md

113

of language specific knowledge to form rules and
abbreviation list we observed weak performance
in a few languages like Burmese, Polish, Kazakh,
Armenian, etc. Shortcomings of such languages
can be improved in community driven way by collaborating with multilingual NLP practitioners.

7

Conclusion

In this paper, we have described PySBD, a pragmatic sentence boundary disambiguation model.
PySBD is open source, has over 98% test coverage
and integrates easily with existing natural language
processing pipelines. PySBD currently supports 22
languages, and is easily extensible, with 57 projects
depending on it at the time of writing. Although
slower than some alternatives implemented in low
level languages such as C++, PySBD successfully
disambiguates 97% of sentence boundaries in a
Golden Rule Set and is robust across domains and
noisy text.

References
Steven Bird. 2006. Nltk: The natural language toolkit.
ArXiv, cs.CL/0205028.
Beyond Language Understanding Bling Team, Microsoft. 2020. Blingfire : A lightning fast finite state machine and regular expression manipulation library. https://github.com/microsoft/
BlingFire/tree/master/ldbsrc/sbd.
Kilian Evang, Valerio Basile, Grzegorz Chrupała, and
Johan Bos. 2013. Elephant: Sequence labeling for
word and sentence segmentation. In Proceedings of
the 2013 Conference on Empirical Methods in Natural Language Processing, pages 1422–1426, Seattle,
Washington, USA. Association for Computational
Linguistics.
William A. Gale and Kenneth W. Church. 1993. A
program for aligning sentences in bilingual corpora.
Computational Linguistics, 19(1):75–102.
Matthew Honnibal and Ines Montani. 2017. spaCy 2:
Natural language understanding with Bloom embeddings, convolutional neural networks and incremental parsing. https://github.com/explosion/
spaCy. To appear.
Jin-Dong Kim, Tomoko Ohta, Yuka Tateisi, and
Jun’ichi Tsujii. 2003. Genia corpus - a semantically
annotated corpus for bio-textmining. Bioinformatics, 19 Suppl 1:i180–2.
Tibor Kiss and Jan Strunk. 2006. Unsupervised multilingual sentence boundary detection. Computational Linguistics, 32(4):485–525.

114

Florian Leitner. 2020. Syntok : Text tokenization
and sentence segmentation (segtok v2). https:
//github.com/fnl/syntok.
Andrei Mikheev. 2002. Periods, capitalized words, etc.
Computational Linguistics, 28(3):289–318.
David D. Palmer and Marti A. Hearst. 1997. Adaptive multilingual sentence boundary disambiguation.
Computational Linguistics, 23(2):241–267.
Peng Qi, Yuhao Zhang, Yuhui Zhang, Jason Bolton,
and Christopher D. Manning. 2020. Stanza: A
python natural language processing toolkit for many
human languages. In ACL.
Jonathon Read, Rebecca Dridan, Stephan Oepen, and
Lars Jørgen Solberg. 2012. Sentence boundary detection: A long solved problem? Computational
Linguistics, pages 985–994.
Sebastian Ruder. 2020.
Why You Should Do
NLP Beyond English.
http://ruder.io/
nlp-beyond-english.
Jörg Tiedemann. 2012. Parallel data, tools and interfaces in opus. In LREC.

