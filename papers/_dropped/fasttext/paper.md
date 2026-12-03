# Bag of Tricks for Efficient Text Classification (EACL 2017)

Excerpt: sections 2 (Model architecture) and 3.1 (Sentiment analysis, with Tables 1-2), extracted from the ACL Anthology PDF (https://aclanthology.org/E17-2068/) and put back in reading order. Section 3.2 (tag prediction on YFCC100M) is omitted. Text extraction may have minor layout artifacts.

2 Model architecture

A simple and efficient baseline for sentence classification is to represent sentences as bag of words (BoW) and train a linear classifier, e.g., a logistic regression or an SVM (Joachims, 1998; Fan et al., 2008). However, linear classifiers do not share parameters among features and classes. This possibly limits their generalization in the context of large output space where some classes have very few examples. Common solutions to this problem are to factorize the linear classifier into low rank matrices (Schütze, 1992; Mikolov et al., 2013) or to use multilayer neural networks (Collobert and Weston, 2008; Zhang et al., 2015).

Figure 1 shows a simple linear model with rank constraint. The first weight matrix A is a look-up table over the words. The word representations are then averaged into a text representation, which is in turn fed to a linear classifier. The text representation is an hidden variable which can be potentially be reused. This architecture is similar to the cbow model of Mikolov et al. (2013), where the middle word is replaced by a label. We use the softmax function f to compute the probability distribution over the predefined classes. For a set of N documents, this leads to minimizing the negative log-likelihood over the classes:

    - (1/N) * sum_{n=1..N} y_n log(f(B A x_n)),

where x_n is the normalized bag of features of the n-th document, y_n the label, A and B the weight matrices. This model is trained asynchronously on multiple CPUs using stochastic gradient descent and a linearly decaying learning rate.

Figure 1: Model architecture of fastText for a sentence with N ngram features x_1, ..., x_N. The features are embedded and averaged to form the hidden variable.

2.1 Hierarchical softmax

When the number of classes is large, computing the linear classifier is computationally expensive. More precisely, the computational complexity is O(kh) where k is the number of classes and h the dimension of the text representation. In order to improve our running time, we use a hierarchical softmax (Goodman, 2001) based on the Huffman coding tree (Mikolov et al., 2013). During training, the computational complexity drops to O(h log2(k)).

The hierarchical softmax is also advantageous at test time when searching for the most likely class. Each node is associated with a probability that is the probability of the path from the root to that node. If the node is at depth l + 1 with parents n_1, ..., n_l, its probability is

    P(n_{l+1}) = prod_{i=1..l} P(n_i).

This means that the probability of a node is always lower than the one of its parent. Exploring the tree with a depth first search and tracking the maximum probability among the leaves allows us to discard any branch associated with a small probability. In practice, we observe a reduction of the complexity to O(h log2(k)) at test time. This approach is further extended to compute the T-top targets at the cost of O(log(T)), using a binary heap.

2.2 N-gram features

Bag of words is invariant to word order but taking explicitly this order into account is often computationally very expensive. Instead, we use a bag of n-grams as additional features to capture some partial information about the local word order. This is very efficient in practice while achieving comparable results to methods that explicitly use the order (Wang and Manning, 2012).

We maintain a fast and memory efficient mapping of the n-grams by using the hashing trick (Weinberger et al., 2009) with the same hashing function as in Mikolov et al. (2011) and 10M bins if we only used bigrams, and 100M otherwise.

3 Experiments

We evaluate fastText on two different tasks. First, we compare it to existing text classifers on the problem of sentiment analysis. Then, we evaluate its capacity to scale to large output space on a tag prediction dataset. Note that our model could be implemented with the Vowpal Wabbit library, but we observe in practice, that our tailored implementation is at least 2-5x faster.

3.1 Sentiment analysis

Datasets and baselines. We employ the same 8 datasets and evaluation protocol of Zhang et al. (2015). We report the n-grams and TFIDF baselines from Zhang et al. (2015), as well as the character level convolutional model (char-CNN) of Zhang and LeCun (2015), the character based convolution recurrent network (char-CRNN) of (Xiao and Cho, 2016) and the very deep convolutional network (VDCNN) of Conneau et al. (2016). We also compare to Tang et al. (2015) following their evaluation protocol. We report their main baselines as well as their two approaches based on recurrent networks (Conv-GRNN and LSTM-GRNN).

Results. We present the results in Figure 1. We use 10 hidden units and run fastText for 5 epochs with a learning rate selected on a validation set from {0.05, 0.1, 0.25, 0.5}. On this task, adding bigram information improves the performance by 1-4%. Overall our accuracy is slightly better than char-CNN and char-CRNN and, a bit worse than VDCNN. Note that we can increase the accuracy slightly by using more n-grams, for example with trigrams, the performance on Sogou goes up to 97.1%. Finally, Figure 3 shows that our method is competitive with the methods presented in Tang et al. (2015). We tune the hyperparameters on the validation set and observe that using n-grams up to 5 leads to the best performance. Unlike Tang et al. (2015), fastText does not use pre-trained word embeddings, which can be explained the 1% difference in accuracy.

Table 1: Test accuracy [%] on sentiment datasets. FastText has been run with the same parameters for all the datasets. It has 10 hidden units and we evaluate it with and without bigrams. For char-CNN, we show the best reported numbers without data augmentation.

| Model                            | AG   | Sogou | DBP  | Yelp P. | Yelp F. | Yah. A. | Amz. F. | Amz. P. |
|----------------------------------|------|-------|------|---------|---------|---------|---------|---------|
| BoW (Zhang et al., 2015)         | 88.8 | 92.9  | 96.6 | 92.2    | 58.0    | 68.9    | 54.6    | 90.4    |
| ngrams (Zhang et al., 2015)      | 92.0 | 97.1  | 98.6 | 95.6    | 56.3    | 68.5    | 54.3    | 92.0    |
| ngrams TFIDF (Zhang et al., 2015)| 92.4 | 97.2  | 98.7 | 95.4    | 54.8    | 68.5    | 52.4    | 91.5    |
| char-CNN (Zhang and LeCun, 2015) | 87.2 | 95.1  | 98.3 | 94.7    | 62.0    | 71.2    | 59.5    | 94.5    |
| char-CRNN (Xiao and Cho, 2016)   | 91.4 | 95.2  | 98.6 | 94.5    | 61.8    | 71.7    | 59.2    | 94.1    |
| VDCNN (Conneau et al., 2016)     | 91.3 | 96.8  | 98.7 | 95.7    | 64.7    | 73.4    | 63.0    | 95.7    |
| fastText, h = 10                 | 91.5 | 93.9  | 98.1 | 93.8    | 60.4    | 72.0    | 55.8    | 91.2    |
| fastText, h = 10, bigram         | 92.5 | 96.8  | 98.6 | 95.7    | 63.9    | 72.3    | 60.2    | 94.6    |

Training time. Both char-CNN and VDCNN are trained on a NVIDIA Tesla K40 GPU, while our models are trained on a CPU using 20 threads. Table 2 shows that methods using convolutions are several orders of magnitude slower than fastText. While it is possible to have a 10x speed up for char-CNN by using more recent CUDA implementations of convolutions, fastText takes less than a minute to train on these datasets. The GRNNs method of Tang et al. (2015) takes around 12 hours per epoch on CPU with a single thread. Our speed-up compared to neural network based methods increases with the size of the dataset, going up to at least a 15,000x speed-up.

Table 2: Training time for a single epoch on sentiment analysis datasets compared to char-CNN and VDCNN (fastText column only; h = 10, bigram): AG 1s, Sogou 7s, DBpedia 2s, Yelp P. 3s, Yelp F. 4s, Yah. A. 5s, Amz. F. 9s, Amz. P. 10s.
