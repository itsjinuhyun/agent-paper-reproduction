# BM25S: Orders of magnitude faster lexical search via eager sparse scoring (arXiv 2024)

Full paper text (including references and appendices), extracted automatically from the PDF (https://arxiv.org/abs/2407.03618). Extraction may have layout artifacts (two-column text, tables flattened).

BM25S: Orders of magnitude faster lexical search via eager sparse scoring
Xing Han Lù
McGill University and Mila Quebec AI Institute
xing.han.lu@mail.mcgill.ca

was previously explored in BM25-PT6 , which precomputes BM25 scores using PyTorch and multiplies them with a bag-of-word encoding of the
query via sparse matrix multiplication.
This work expands upon the initial idea proposed
by the BM25-PT project by significantly simplifying the implementation and introducing a strategy
to generalize to other variants of the original BM25.
Unlike BM25-pt, BM25S does not rely on PyTorch,
and instead uses Scipy’s sparse matrix implementation. Whereas BM25-PT multiplies bag-of-words
with the document matrix, BM25S instead slices relevant indices and sums across the token-dimension,
removing the need of matrix multiplications.
At the implementation level, BM25S also introduces a simple but fast Python-based tokenizer that
combines Scikit-Learn’s text splitting (Pedregosa
et al., 2011), Elastic’s stopword list7 , and (optionally) integrates a C-based implementation of the
Snowball stemmer (Bouchet-Valat, 2014). This
achieves a better performance compared to subword tokenizers (Kudo and Richardson, 2018) used
by BM25-PT. Finally, it implements top-k retrieval
using an average O(n) time complexity when selecting the K most relevant documents from a set
of n scores associated with each document.

arXiv:2407.03618v1 [cs.IR] 4 Jul 2024

Abstract
We introduce BM25S, an efficient Python-based
implementation of BM25 that only depends on
Numpy1 and Scipy2 . BM25S achieves up to a
500x speedup compared to the most popular
Python-based framework by eagerly computing BM25 scores during indexing and storing
them into sparse matrices. It also achieves considerable speedups compared to highly optimized Java-based implementations, which are
used by popular commercial products. Finally, BM25S reproduces the exact implementation of five BM25 variants based on Kamphuis et al. (2020) by extending eager scoring to non-sparse variants using a novel score
shifting method. The code can be found at
https://github.com/xhluca/bm25s

1

Background

Sparse lexical search algorithms, such as the BM25
family (Robertson et al., 1995) remain widely used
as they do not need to be trained, can be applied to
multiple languages, and are generally faster, especially when using highly efficient Java-based implementations. Those Java implementations, usually
based on Lucene3 , are accessible inside Python
via the Pyserini reproducibility toolkit (Lin et al.,
2021), and through HTTP by using the Elasticsearch web client4 . The Lucene-based libraries
are known to be faster than existing Python-based
implementations, such as Rank-BM255 .
This work shows that it is possible to achieve a
significant speedup compared to existing Pythonbased implementations by introducing two improvements: eagerly calculating all possible scores
that can be assigned to any future query token
when indexing a corpus, and storing those calculations inside sparse matrices to enable faster slicing and summations. The idea of sparse matrices

2

Implementation

The implementation described below follows the
study by Kamphuis et al. (2020).
Calculation of BM25 Many variants of BM25
exist, which could lead to significant confusion
about the exact scoring method used in a given
implementation (Kamphuis et al., 2020). By default, we use the scoring method proposed by
Lucene. Thus, for a given query Q (tokenized into
q1 , . . . , q|Q| ) and document D from collection C,

1

https://numpy.org/
https://scipy.org/
3
https://lucene.apache.org/
4
https://www.elastic.co/elasticsearch
5
https://github.com/dorianbrown/rank_bm25
2

6

https://github.com/jxmorris12/bm25_pt
https://www.elastic.co/guide/en/
elasticsearch/guide/current/stopwords.html
7

1

format (scipy.sparse.csc_matrix)9 , which provides an efficient conversion between the coordinate and CSC format. Since we slice and sum
alongside the column dimension, this implementation is the optimal choice among sparse matrix implementations. In practice, we replicate the sparse
operations directly using Numpy array.

we compute the following score8 :
B(Q, D) =

|Q|
X

S(qi , D)

i=1

=

|Q|
X
i=1

IDF(qi , C)

TF(qi , D)
D

Tokenization To split the text, we use the same
Regular Expression pattern used by Scikit-Learn
(Pedregosa et al., 2011) for their own tokenizers,
which is r"(?u)\b\w\w+\b". This pattern conveniently parses words in UTF-8 (allowing coverage of various languages), with \b handling word
boundaries. Then, if stemming is desired, we can
stem all words in the vocabulary, which can be
used to look up the stemmed version of each word
in the collection. Finally, we build a dictionary
mapping each unique (stemmed) word to an integer
index, which we use to convert the tokens into their
corresponding index, thus significantly reducing
memory usage and allowing them to be used to
slice Scipy matrices and Numpy arrays.



where D = TF(t, D) + k1 1 − b + b L|D|
, Lavg
avg
is the average length of documents in corpus C
(calculated in number of tokens), TF(qi , D) is the
term frequency of token qi within the set of tokens
in D. The IDF is the inverse document frequency,
which is calculated as:


|C| − DF(qi , C) + 0.5
IDF(qi , C) = ln
+1
DF(qi , C) + 0.5
Where document frequency DF(qi , C) is the number of documents in C containing qi . Although
B(Q, D) depends on the query, which is only given
during retrieval, we show below how to reformulate the equation to eagerly calculate the TF and
IDF during indexing.

Top-k selection Upon computing scores for all
documents in a collection, we can complete the
search process by selecting the top-k most relevant
elements. A naive approach to this would be to
sort the score vector and select the last k elements;
instead, we take the partition of the array, selecting only the last k documents (unordered). Using
an algorithm such as Quickselect (Hoare, 1961),
we can accomplish this in an average time complexity of O(n) for n documents in the collection,
whereas sorting requires O(n log n). If the user
wishes to receive the top-k results in order, sorting
the partitioned documents would take an additional
O(k log k), which is a negligible increase in time
complexity assuming k ≪ n. In practice, BM25S
allows the use of two implementations: one based
in numpy, which leverages np.argpartition, and
another in jax, which relies on XLA’s top-k implementation. Numpy’s argpartition uses10 the
introspective selection algorithm (Musser, 1997),
which modifies the quickselect algorithm to ensure
that the worst-case performance remains in O(n).
Although this guarantees optimal time complexity,
we observe that JAX’s implementation achieves
better performance in practice.

Eager index-time scoring Let’s now consider all
tokens in a vocabulary V , denoted by t ∈ V . We
can reformulate S(t, D) as:
S(t, D) = TF(t, D) · IDF(t, C)

1
D

When t is a token that is not present in document
D, then TF(t, D) = 0, leading to S(t, D) = 0
as well. This means that, for most tokens in vocabulary V , we can simply set the relevance score
to 0, and only compute values for t that are actually in the document D. This calculation can be
done during the indexing process, thus avoiding
the need to compute S(qi , D) at query time, apart
from straightforward summations.
Assigning Query Scores Given our sparse matrix of shape |V |×|C|, we can use the query tokens
to select relevant rows, leaving us a matrix of shape
|Q| × |C|, which we can then sum across the column dimension, resulting in a single |C|-dimension
vector (representing the score of the score of each
document for the query).
Efficient Matrix Sparsity We implement a
sparse matrix in Compressed Sparse Column (CSC)
8

9

https://docs.scipy.org/doc/scipy/reference/
generated/scipy.sparse.csc_matrix.html
10
https://numpy.org/doc/stable/reference/
generated/numpy.argpartition.html

We follow notations by Kamphuis et al. (2020)

2

Dataset

BM25S

ES

PT

Rank

ArguAna
Climate-FEVER
CQADupstack
DBPedia
FEVER
FiQA
HotpotQA
MSMARCO
NFCorpus
NQ
Quora
SCIDOCS
SciFact
TREC-COVID
Touche-2020

573.91
13.09
170.91
13.44
20.19
507.03
20.88
12.20
1196.16
41.85
183.53
767.05
952.92
85.64
60.59

13.67
4.02
13.38
10.68
7.45
16.96
7.11
11.88
45.84
12.16
21.80
17.93
20.81
7.34
13.53

110.51
OOM
OOM
OOM
OOM
20.52
OOM
OOM
256.67
OOM
6.49
41.34
184.30
3.73
OOM

2.00
0.03
0.77
0.11
0.06
4.46
0.04
0.07
224.66
0.10
1.18
9.01
47.60
1.48
1.10

present in any given document D, their value in the
score matrix will be 0). Then, during retrieval, we
can simply compute S θ (qi ) for each query qi ∈ Q,
and sum it up to get a single scalar that we can add
to the final score (which would not affect the rank).
More formally, for an empty document ∅, we
define S θ (t) = S(t, ∅) as the nonoccurrence score
for token t. Then, the differential score S ∆ (t, D)
is defined as:
S ∆ (t, D) = S(t, D) − S θ (t)
Then, we reformulate the BM25 (B) score as:
B(Q, D) =

Table 1: To calculate the throughput, we calculate the number
of queries per second (QPS) that each model can process
for each task in the public section of the BEIR leaderboard;
instances achieve over 50 QPS are shown in bold. We compare
BM25S, BM25-PT (PT), Elasticsearch (ES) and Rank-BM25
(Rank). OOM indicates failure due to out-of-memory issues.

S(qi , D)

i=1

=

|Q| 
X


S(qi , D) − S θ (qi ) + S θ (qi )

i=1

=

Multi-threading We implement optional multithreading capabilities through pooled executors11
to achieve further speed-up during retrieval.

|Q| 
X


S ∆ (qi , D) + S θ (qi )

i=1

=

|Q|
X

∆

S (qi , D) +

i=1

Alternative BM25 implementations Above, we
describe how to implement BM25S for one variant of BM25 (namely, Lucene). However, we
can easily extend the BM25S method to many variants of BM25; the sparsity can be directly applied
to Robertson’s original design (Robertson et al.,
1995), ATIRE (Trotman et al., 2014), and Lucene.
For other models, a modification of the scoring
described above is needed.
2.1

|Q|
X

|Q|
X

S θ (qi )

i=1

P|Q|

∆
where
i=1 S (qi , D) can be efficiently computed using the differential sparse score matrix
(the same way as ATIRE, Lucene and Robertson)
P|Q|
in scipy. Also, i=1 S θ (qi ) only needs to be
computed once for the query Q, and can be subsequently applied to every retrieved document to
obtain the exact scores.

3

Extending sparsity via non-occurrence
adjustments

Benchmarks

Throughput For benchmarking, we use the publicly available datasets from the BEIR benchmark
(Thakur et al., 2021). Results in Table 1 show that
BM25S is substantially faster than Rank-BM25, as
it achieves over 100x higher throughput in 10 out
of the 14 datasets; in one instance, it achieves a
500x speedup. Further details can be found in Appendix A.

For BM25L (Lv and Zhai, 2011), BM25+ (Lv and
Zhai, 2011) and TFl◦δ◦p ×IDF (Rousseau and Vazirgiannis, 2013), we notice that when T F (t, D) = 0,
the value of S(t, D) will not be zero; we denote
this value as a scalar12 S θ (t), which represents the
score of t when it does not occur in document D.
Clearly, constructing a |V | × |C| dense matrix
would use up too much memory13 . Instead, we
can still achieve sparsity by subtracting S θ (t) from
each token t and document D in the score matrix
(since most tokens t in the vocabulary will not be

Impact of Tokenization We further examine the
impact of tokenization on each model in Table 2
by comparing BM25S Lucene with k1 = 1.5 and
b = 0.75 (1) without stemming, (2) without stop
words, and (3) with neither, and (4) with both. On
average, adding a Stemmer improves the score on
average, wheareas the stopwords have minimal impact. However, on individual cases, the stopwords
can have a bigger impact, such as in the case of
Trec-COVID (TC) and ArguAna (AG).

11

Using concurrent.futures.ThreadPoolExecutor
We note that it is not an |D|-dimensional array since it
does not depend on D, apart from the document frequency of
t, which can be represented with a |V |-dimensional array.
13
For example, we would need 1.6TB of RAM to store
a dense matrix of 2M documents with 200K words in the
vocabulary.
12

3

Stop

Stem

Avg.

AG

CD

CF

DB

FQ

FV

HP

MS

NF

NQ

QR

SD

SF

TC

WT

Eng.
Eng.
None
None

None
Snow.
None
Snow.

38.4
39.7
38.3
39.6

48.3 29.4 13.1 27.0
49.3 29.9 13.6 29.9
46.8 29.6 13.6 26.6
47.7 30.2 13.9 29.5

23.3
25.1
23.2
25.1

48.2
48.1
48.8
48.7

56.3
56.9
56.9
57.5

21.2
21.9
21.1
21.7

30.6
32.1
30.6
32.0

27.3
28.5
27.8
29.1

74.8
80.4
74.2
79.7

15.4
15.8
15.2
15.6

66.2
68.7
66.1
68.5

59.5
62.3
58.3
61.6

35.8
33.1
35.9
33.4

Table 2: NDCG@10 results of different tokenization schemes (including and excluding stopwords and the Snowball
stemmer) on all BEIR dataset (Appendix A provides a list of datasets). We notice that including both stopwords and
stemming modestly improves the performance of the BM25 algorithm.
k1

b

Variant

Avg.

AG

SD

SF

TC

1.5
1.5
1.5
1.5

0.75
0.75
0.75
0.75

BM25PT
PSRN
R-BM25
Elastic

–
40.0*
39.6
42.0

44.9 –
–
– 22.5 –
–
– 31.9 – 75.1 14.7
48.4 – 14.2 30.0 25.3 50.0 57.6 22.1 32.6 28.6 80.6 15.6
49.5 29.6 13.6 29.9 25.3 49.3 58.1 21.1 32.1 28.5 80.3 15.8
47.7 29.8 17.8 31.1 25.3 62.0 58.6 22.1 34.4 31.6 80.6 16.3

67.8
68.8
68.5
69.0

58.0 –
63.4 33.5
60.1 32.9
68.0 35.4

CD

CF

DB

FQ

FV

HP

MS

NF

NQ

QR

WT

1.5 0.75 Lucene
0.9 0.4 Lucene
1.2 0.75 Lucene

39.7 49.3 29.9 13.6 29.9 25.1 48.1 56.9 21.9 32.1 28.5 80.4 15.8 68.7 62.3 33.1
41.1 40.8 28.2 16.2 31.9 23.8 63.8 62.9 22.8 31.8 30.5 78.7 15.0 67.6 58.9 44.2
39.9 48.7 30.1 13.7 30.3 25.3 50.3 58.5 22.6 31.8 29.1 80.5 15.6 68.0 61.0 33.2

1.2
1.2
1.2
1.2

39.9
39.9
39.5
39.9

0.75
0.75
0.75
0.75

ATIRE
BM25+
BM25L
Robertson

48.7
48.7
49.6
49.2

30.1
30.1
29.8
29.9

13.7
13.7
13.5
13.7

30.3
30.3
29.4
30.3

25.3
25.3
25.0
25.4

50.3
50.3
46.6
50.3

58.5
58.5
55.9
58.5

22.6
22.6
21.4
22.6

31.8
31.8
32.2
31.9

29.1
29.1
28.1
29.2

80.5
80.5
80.3
80.4

15.6
15.6
15.8
15.5

68.1
68.1
68.7
68.3

61.0
61.0
62.9
59.0

33.2
33.2
33.0
33.8

Table 3: Comparison of different variants and parameters on all BEIR dataset (Appendix A provides a list of
datasets). Following the recommended range of k1 ∈ [1.2, 2] by Schütze et al. (2008), we try both k1 = 1.5 and
k1 = 1.2 with b = 0.75. Additionally, we use k1 = 0.9 and b = 0.4 following the parameters recommend in BEIR.
We additionally benchmark five of the BM25 variants described in Kamphuis et al. (2020). *note that Pyserini’s
average results are estimated, as the experiments for CQADupStack (CD) did not terminate due to OOM errors.

4

Comparing model variants In Table 3, we compare many implementation variants, including commercial (Elasticsearch) offerings and reproducibility toolkits (Pyserini). We notice that most implementations achieve an average be between 39.7 and
40, with the exception of Elastic which achieves
a marginally higher score. The variance can be
attributed to the difference in the tokenization
scheme; notably, the subword tokenizer used in
BM25-PT likely lead to the difference in the results,
considering the implementation is a hybrid between
ATIRE and Lucene, both of which achieve better
results with a word-level tokenizer. Moreover, although Elasticsearch is built on top of Lucene, it
remains an independent commercial product, and
the documentations14 do not clearly describe how
they are splitting the text15 , and whether they incorporate additional processing beyond the access to a
Snowball stemmer and the removal of stopwords.

Conclusion

We provide a novel method for calculating BM25
scores, BM25S, which also offers fast tokenization
out-of-the-box and efficient top-k selection during
querying, minimizes dependencies and makes it
usable directly inside Python. As a result, BM25S
naturally complements previous implementations:
BM25-pt can be used with PyTorch, Rank-BM25
allows changing parameters k1 during inference,
and Pyserini provides a large collection of both
sparse and dense retrieval algorithm, making it
the best framework for reproducible retrieval research. On the other hand, BM25S remains focused
on sparse and mathematically accurate implementations of BM25 that leverage the eager sparse scoring methods, with optional Python dependencies
like PyStemmer for stemming and Jax for top-k
selection. By minimizing dependencies, BM25S
becomes a good choice in scenarios where storage might be limited (e.g. for edge deployments)
and can be used in the browser via WebAssembly frameworks like Pyodide16 and Pyscript17 . We
believe our fast and accurate implementation will

14
https://www.elastic.co/guide/en/
elasticsearch/reference/current/index.html
15
https://www.elastic.co/guide/en/
elasticsearch/reference/current/split-processor.
html

16
17

4

https://pyodide.org
https://pyscript.net/

make lexical search more accessible to a broader
audience.

C. A. R. Hoare. 1961. Algorithm 65: find. Commun.
ACM, 4(7):321–322.

Limitations

Chris Kamphuis, Arjen P De Vries, Leonid Boytsov,
and Jimmy Lin. 2020. Which bm25 do you mean? a
large-scale reproducibility study of scoring variants.
In Advances in Information Retrieval: 42nd European Conference on IR Research, ECIR 2020, Lisbon,
Portugal, April 14–17, 2020, Proceedings, Part II 42,
pages 28–34. Springer.

A customized Python-based tokenizer (also known
as analyzer) was created for BM25S, which allows
the use of stemmer and stopwords. By focusing on
a readable, extensible and fast implementation, it
may not achieve the highest possible performance.
When reporting benchmarks results in research papers, it is worth considering different lexical search
implementations in addition to BM25S.
Additionally, in order to ensure reproducibility and accessibility, our experiments are all performed on free and readily available hardware (Appendix A). As a result, experiments that are less
memory efficient terminated with OOM errors.

Taku Kudo and John Richardson. 2018. Sentencepiece:
A simple and language independent subword tokenizer and detokenizer for neural text processing. In
Conference on Empirical Methods in Natural Language Processing.
Tom Kwiatkowski, Jennimaria Palomaki, Olivia Redfield, Michael Collins, Ankur Parikh, Chris Alberti,
Danielle Epstein, Illia Polosukhin, Jacob Devlin, Kenton Lee, et al. 2019. Natural questions: a benchmark
for question answering research. Transactions of the
Association for Computational Linguistics, 7:453–
466.

Acknowledgements
The author thanks Andreas Madsen and Marius
Mosbach for helpful discussions.

Jimmy J. Lin, Xueguang Ma, Sheng-Chieh Lin, JhengHong Yang, Ronak Pradeep, Rodrigo Nogueira, and
David R. Cheriton. 2021. Pyserini: A python toolkit
for reproducible information retrieval research with
sparse and dense representations. Proceedings of
the 44th International ACM SIGIR Conference on
Research and Development in Information Retrieval.

References
Alexander Bondarenko, Matthias Hagen, Martin Potthast, Henning Wachsmuth, Meriem Beloucif, Chris
Biemann, Alexander Panchenko, and Benno Stein.
2020. Touché: First shared task on argument retrieval. In Advances in Information Retrieval: 42nd
European Conference on IR Research, ECIR 2020,
Lisbon, Portugal, April 14–17, 2020, Proceedings,
Part II 42, pages 517–523. Springer.

Yuanhua Lv and ChengXiang Zhai. 2011. Adaptive
term frequency normalization for bm25. In International Conference on Information and Knowledge
Management.
Macedo Maia, Siegfried Handschuh, André Freitas,
Brian Davis, Ross McDermott, Manel Zarrouk, and
Alexandra Balahur. 2018. Www’18 open challenge:
Financial opinion mining and question answering.
Companion Proceedings of the The Web Conference
2018.

Milan Bouchet-Valat. 2014. Snowball stemmers based
on the c libstemmer utf-8 library.
Daniel Fernando Campos, Tri Nguyen, Mir Rosenberg,
Xia Song, Jianfeng Gao, Saurabh Tiwary, Rangan
Majumder, Li Deng, and Bhaskar Mitra. 2016. Ms
marco: A human generated machine reading comprehension dataset. ArXiv, abs/1611.09268.

David R Musser. 1997. Introspective sorting and selection algorithms. Software: Practice and Experience,
27(8):983–993.

Arman Cohan, Sergey Feldman, Iz Beltagy, Doug
Downey, and Daniel S. Weld. 2020. Specter:
Document-level representation learning using citation-informed transformers.
ArXiv,
abs/2004.07180.

Fabian Pedregosa, Gaël Varoquaux, Alexandre Gramfort, Vincent Michel, Bertrand Thirion, Olivier
Grisel, Mathieu Blondel, Gilles Louppe, Peter Prettenhofer, Ron Weiss, Ron J. Weiss, J. Vanderplas,
Alexandre Passos, David Cournapeau, Matthieu
Brucher, Matthieu Perrot, and E. Duchesnay. 2011.
Scikit-learn: Machine learning in python. ArXiv,
abs/1201.0490.

Thomas Diggelmann, Jordan L. Boyd-Graber, Jannis
Bulian, Massimiliano Ciaramita, and Markus Leippold. 2020. Climate-fever: A dataset for verification
of real-world climate claims. ArXiv, abs/2012.00614.

Kirk Roberts, Tasmeer Alam, Steven Bedrick, Dina
Demner-Fushman, Kyle Lo, Ian Soboroff, Ellen M.
Voorhees, Lucy Lu Wang, and William R. Hersh.
2020. Trec-covid: rationale and structure of an information retrieval shared task for covid-19. Journal
of the American Medical Informatics Association :
JAMIA, 27:1431 – 1436.

Faegheh Hasibi, Fedor Nikolaev, Chenyan Xiong, Krisztian Balog, Svein Erik Bratsberg, Alexander Kotov,
and Jamie Callan. 2017. Dbpedia-entity v2: A test
collection for entity search. Proceedings of the 40th
International ACM SIGIR Conference on Research
and Development in Information Retrieval.

5

BEIR Datasets BEIR (Thakur et al., 2021)
contains the following datasets: Arguana (AG;
Wachsmuth et al., 2014), Climate-FEVER (CF;
Diggelmann et al., 2020), DBpedia-Entity (DB;
Hasibi et al., 2017), FEVER (FV; Thorne et al.,
2018), FiQA (FQ; Maia et al., 2018), HotpotQA
(HP; Yang et al., 2018), MS MARCO (MS; Campos et al., 2016), NQ (NQ; Kwiatkowski et al.,
2019), Quora (QR)19 , SciDocs (SD; Cohan et al.,
2020), SciFact (SF; Wadden et al., 2020), TRECCOVID (TC; Roberts et al., 2020), Touche-2020
(WT; Bondarenko et al., 2020).

Stephen E Robertson, Steve Walker, Susan Jones,
Micheline M Hancock-Beaulieu, Mike Gatford, et al.
1995. Okapi at trec-3. Nist Special Publication Sp,
109:109.
François Rousseau and Michalis Vazirgiannis. 2013.
Composition of tf normalizations: new insights on
scoring functions for ad hoc ir. Proceedings of the
36th international ACM SIGIR conference on Research and development in information retrieval.
Hinrich Schütze, Christopher D Manning, and Prabhakar Raghavan. 2008. Introduction to information
retrieval, volume 39. Cambridge University Press
Cambridge.
Nandan Thakur, Nils Reimers, Andreas Rücklé, Abhishek Srivastava, and Iryna Gurevych. 2021. Beir:
A heterogeneous benchmark for zero-shot evaluation
of information retrieval models. In Thirty-fifth Conference on Neural Information Processing Systems
Datasets and Benchmarks Track (Round 2).
James Thorne,
Andreas Vlachos,
Christos
Christodoulopoulos, and Arpit Mittal. 2018.
FEVER: a large-scale dataset for fact extraction and
VERification. In NAACL-HLT.
Andrew Trotman, Antti Puurula, and Blake Burgess.
2014. Improvements to bm25 and language models examined. Proceedings of the 19th Australasian
Document Computing Symposium.
Henning Wachsmuth, Martin Trenkmann, Benno Stein,
Gregor Engels, and Tsvetomira Palakarska. 2014. A
review corpus for argumentation analysis. In Conference on Intelligent Text Processing and Computational Linguistics.
David Wadden, Shanchuan Lin, Kyle Lo, Lucy Lu
Wang, Madeleine van Zuylen, Arman Cohan, and
Hannaneh Hajishirzi. 2020. Fact or fiction: Verifying
scientific claims. In EMNLP.
Zhilin Yang, Peng Qi, Saizheng Zhang, Yoshua Bengio, William W. Cohen, Ruslan Salakhutdinov, and
Christopher D. Manning. 2018. Hotpotqa: A dataset
for diverse, explainable multi-hop question answering. In Conference on Empirical Methods in Natural
Language Processing.

A

Appendix

Hardware To calculate the queries per second,
we run our experiments using a single-threaded
approach. In the interest of reproducibility, our
experiments can be reproduced on Kaggle’s free
CPU instances18 , which are equipped with a Intel
Xeon CPU @ 2.20GHz and 30GB of RAM. This
setup reflects consumer devices, which tend have
fewer CPU cores and rarely exceed 32GB of RAM.
19

18

https://quoradata.quora.com/
First-Quora-Dataset-Release-Question-Pairs

https://www.kaggle.com/

6

