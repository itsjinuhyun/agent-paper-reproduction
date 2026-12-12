Certified Robustness to Adversarial Word Substitutions

Robin Jia

Aditi Raghunathan
Kerem Göksel
Percy Liang
Computer Science Department, Stanford University
{robinjia,aditir,kerem,pliang}@cs.stanford.edu

Abstract
… made

x1

State-of-the-art NLP models can often be
fooled by adversaries that apply seemingly
innocuous label-preserving transformations
(e.g., paraphrasing) to input text. The number of possible transformations scales exponentially with text length, so data augmentation cannot cover all transformations of an input. This paper considers one exponentially
large family of label-preserving transformations, in which every word in the input can
be replaced with a similar word. We train
the first models that are provably robust to all
word substitutions in this family. Our training procedure uses Interval Bound Propagation (IBP) to minimize an upper bound on the
worst-case loss that any combination of word
substitutions can induce. To evaluate models’
robustness to these transformations, we measure accuracy on adversarially chosen word
substitutions applied to test examples. Our
IBP-trained models attain 75% adversarial accuracy on both sentiment analysis on IMDB
and natural language inference on SNLI. In
comparison, on IMDB, models trained normally and ones trained with data augmentation
achieve adversarial accuracy of only 8% and
35%, respectively.

1

Input reviewaaa
x
one of the
best

x2

x3

x4

x5

films…

x6

CNN

Positive

CNN

Negative

Substitution words
made
of
accomplished one
the
delivered
S(x, 2) S(x, 3) S(x, 4)

S(x, 1)

best
better
finest
nicest
good

S(x, 5)

Perturbed reviewaaa
x̃
…delivered one of the better

x̃1

x̃2

x̃3

x̃4

x̃5

films
movies
film
cinema

S(x, 6)

movies…

x̃6

Figure 1: Word substitution-based perturbations in sentiment analysis. For an input x, we consider perturbations x̃, in which every word xi can be replaced with
any similar word from the set S(x, i), without changing the original sentiment. Models can be easily fooled
by adversarially chosen perturbations (e.g., changing
“best” to “better”, “made” to “delivered”, “films” to
“movies”), but the ideal model would be robust to all
combinations of word substitutions.

Introduction

Machine learning models have achieved impressive accuracy on many NLP tasks, but they are
surprisingly brittle. Adding distracting text to the
input (Jia and Liang, 2017), paraphrasing the text
(Iyyer et al., 2018; Ribeiro et al., 2018), replacing
words with similar words (Alzantot et al., 2018),
or inserting character-level “typos” (Belinkov and
Bisk, 2017; Ebrahimi et al., 2017) can significantly degrade a model’s performance. Such perturbed inputs are called adversarial examples, and
have shown to break models in other domains as
well, most notably in vision (Szegedy et al., 2014;

Goodfellow et al., 2015). Since humans are not
fooled by the same perturbations, the widespread
existence of adversarial examples exposes troubling gaps in models’ understanding.
In this paper, we focus on the word substitution
perturbations of Alzantot et al. (2018). In this setting, an attacker may replace every word in the input with a similar word (that ought not to change
the label), leading to an exponentially large number of possible perturbations. Figure 1 shows an
example of these word substitutions. As demonstrated by a long line of work in computer vision,
it is challenging to make models that are robust to
very large perturbation spaces, even when the set
of perturbations is known at training time (Goodfellow et al., 2015; Athalye et al., 2018; Raghunathan et al., 2018; Wong and Kolter, 2018).
Our paper addresses two key questions. First,
is it possible to guarantee that a model is robust
against all adversarial perturbations of a given in-

4129
Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing
and the 9th International Joint Conference on Natural Language Processing, pages 4129–4142,
Hong Kong, China, November 3–7, 2019. c 2019 Association for Computational Linguistics

put? Existing methods that use heuristic search
to attack models (Ebrahimi et al., 2017; Alzantot
et al., 2018) are slow and cannot provide guarantees of robustness, since the space of possible perturbations is too large to search exhaustively. We
obtain guarantees by leveraging Interval Bound
Propagation (IBP), a technique that was previously applied to feedforward networks and CNNs
in computer vision (Dvijotham et al., 2018). IBP
efficiently computes a tractable upper bound on
the loss of the worst-case perturbation. When this
upper bound on the worst-case loss is small, the
model is guaranteed to be robust to all perturbations, providing a certificate of robustness. To
apply IBP to NLP settings, we derive new interval bound formulas for multiplication and softmax
layers, which enable us to compute IBP bounds for
LSTMs (Hochreiter and Schmidhuber, 1997) and
attention layers (Bahdanau et al., 2015). We also
extend IBP to handle discrete perturbation sets,
rather than the continuous ones used in vision.
Second, can we train models that are robust in
this way? Data augmentation can sometimes mitigate the effect of adversarial examples (Jia and
Liang, 2017; Belinkov and Bisk, 2017; Ribeiro
et al., 2018; Liu et al., 2019), but it is insufficient when considering very large perturbation
spaces (Alzantot et al., 2018). Adversarial training strategies from computer vision (Madry et al.,
2018) rely on gradient information, and therefore
do not extend to the discrete perturbations seen in
NLP. We instead use certifiably robust training, in
which we train models to optimize the IBP upper
bound (Dvijotham et al., 2018).
We evaluate certifiably robust training on two
tasks—sentiment analysis on the IMDB dataset
(Maas et al., 2011) and natural language inference on the SNLI dataset (Bowman et al.,
2015). Across various model architectures (bagof-words, CNN, LSTM, and attention-based), certifiably robust training consistently yields models
which are provably robust to all perturbations on a
large fraction of test examples. A normally-trained
model has only 8% and 41% accuracy on IMDB
and SNLI, respectively, when evaluated on adversarially perturbed test examples. With certifiably
robust training, we achieve 75% adversarial accuracy for both IMDB and SNLI. Data augmentation fares much worse than certifiably robust training, with adversarial accuracies falling to 35% and
71%, respectively.

2

Setup

We consider tasks where a model must predict a
label y ∈ Y given textual input x ∈ X . For
example, for sentiment analysis, the input x is a
sequence of words x1 , x2 , . . . , xL , and the goal
is to assign a label y ∈ {−1, 1} denoting negative or positive sentiment, respectively. We use
z = (x, y) to denote an example with input x and
label y, and use θ to denote parameters of a model.
Let f (z, θ) ∈ R denote some loss of a model with
parameters θ on example z. We evaluate models
on f 0-1 (z, θ), the zero-one loss under model θ.
2.1

Perturbations by word substitutions

Our goal is to build models that are robust to labelpreserving perturbations. In this work, we focus
on perturbations where words of the input are substituted with similar words. Formally, for every
word xi , we consider a set of allowed substitution
words S(x, i), including xi itself. We use x̃ to denote a perturbed version of x, where each word
x̃i is in S(x, i). For an example z = (x, y), let
Bperturb (z) denote the set of all allowed perturbations of z:
Bperturb (z) = {(x̃, y) : x̃i ∈ S(x, i) ∀i}.

(1)

Figure 1 provides an illustration of word substitution perturbations. We choose S(x, i) so that x̃ is
likely to be grammatical and have the same label
as x (see Section 5.1).
2.2

Robustness to all perturbations

Let F(z, θ) denote the set of losses of the network
on the set of perturbed examples defined in (1):
F(z, θ) = {f (z̃, θ) : z̃ ∈ Bperturb (z)}.

(2)

We define the robust loss as max F(z, θ), the loss
due to worst-case perturbation. A model is robust at z if it classifies all inputs in the perturbation set correctly, i.e., the robust zero-one loss
max F 0-1 (z, θ) = 0. Unfortunately, the robust
loss is often intractable to compute, as each word
can be perturbed independently. For example, reviews in the IMDB dataset (Maas et al., 2011)
have a median of 1031 possible perturbations and
max of 10271 , far too many to enumerate. We
instead propose a tractable upper bound by constructing a set O(z, θ) ⊇ F(z, θ). Note that

4130

max O0-1 (z, θ) = 0 ⇒ max F 0-1 (z, θ) = 0
⇔ robust at z.

(3)

Therefore, whenever max O0-1 (z, θ) = 0, this
fact is sufficient to certify robustness to all perturbed examples Bperturb (z). However, since
O0-1 (z, θ) ⊇ F 0-1 (z, θ), the model could be robust even if max O0-1 (z, θ) 6= 0.

3

Certification via Interval Bound
Propagation

We now show how to use Interval Bound Propagation (IBP) (Dvijotham et al., 2018) to obtain
a superset O(z, θ) of the losses of perturbed inputs F(z, θ), given z, θ, and Bperturb (z). For notational convenience, we drop z and θ. The key
idea is to compute upper and lower bounds on the
activations in each layer of the network, in terms
of bounds computed for previous layers. These
bounds propagate through the network, as in a
standard forward pass, until we obtain bounds on
the final output, i.e., the loss f . While IBP bounds
may be loose in general, Section 5.2 shows that
training networks to minimize the upper bound on
f makes these bounds much tighter (Gowal et al.,
2018; Raghunathan et al., 2018).
Formally, let g i denote a scalar-valued function
of z and θ (e.g., a single activation in one layer of
the network) computed at node i of the computation graph for a given network. Let dep(i) be the
set of nodes used to compute g i in the computation
graph (e.g., activations of the previous layer). Let
G i denote the set of possible values of g i across all
examples in Bperturb (z). We construct an interval
Oi = [`i , ui ] that contains all these possible values of g i , i.e., Oi ⊇ G i . Oi is computed from the
intervals Odep(i) = {Oj : j ∈ dep(i)} of the dependencies of g i . Once computed, Oi can then be
used to compute intervals on nodes that depend on
i. In this way, bounds propagate through the entire
computation graph in an efficient forward pass.
We now discuss how to compute interval
bounds for NLP models and word substitution perturbations. We obtain interval bounds for model
inputs given Bperturb (z) (Section 3.1), then show
how to compute Oi from Odep(i) for elementary
operations used in standard NLP models (Section 3.2). Finally, we use these bounds to certify
robustness and train robust models.
3.1

Bounds for the input layer

Previous work (Gowal et al., 2018) applied IBP
to continuous image perturbations, which are
naturally represented with interval bounds (Dvi-

Figure 2: Bounds on the word vector inputs to the neural network. Consider a word (sentence of length one)
x = a with the set of substitution words S(x, 1) =
{a, b, c, d, e}. (a) IBP constructs axis-aligned bounds
around a set of word vectors. These bounds may be
loose, especially if the word vectors are pre-trained and
fixed. (b) A different word vector space can give tighter
IBP bounds, if the convex hull of the word vectors is
better approximated by an axis-aligned box.

jotham et al., 2018). We instead work with discrete word substitutions, which we must convert
into interval bounds Oinput in order to use IBP.
Given input words x = x1 , . . . , xL , we assume
that the model embeds each word as g input =
[φ(x1 ), . . . , φ(xL )] ∈ RL×d , where φ(xi ) ∈ Rd is
the word vector for word xi . To compute Oinput ⊇
G input , recall that each input word xi can be replaced with any x̃i ∈ S(x, i). So, for each coordinate j ∈ {1, . . . , d}, we can obtain an interval
input
input input
input
bound Oij = [`ij , uij ] for gij by computing the smallest axis-aligned box that contains all
the word vectors:
input

`ij

=

input

min φ(w)j , uij

w∈S(x,i)

= max φ(w)j .
w∈S(x,i)

(4)
Figure 2 illustrates these bounds. We can view
this as relaxing a set of discrete points to a convex
set that contains all of the points. Section 4.2 discusses modeling choices to make this box tighter.
3.2

Interval bounds for elementary functions

Next, we describe how to compute the interval of
a node i from intervals of its dependencies. Gowal
et al. (2018) show how to efficiently compute interval bounds for affine transformations (i.e., linear layers) and monotonic elementwise nonlinearities (see Appendix 3). This suffices to compute interval bounds for feedforward networks and
CNNs. However, common NLP model components like LSTMs and attention also rely on softmax (for attention), element-wise multiplication
(for LSTM gates), and dot product (for computing
attention scores). We show how to compute interval bounds for these new operations. These building blocks can be used to compute interval bounds

4131

not only for LSTMs and attention, but also for any
model that uses these elementary functions.
For ease of notation, we drop the superscript
i on g i and write that a node computes a result
z res = g(z dep ) where z res ∈ R and z dep ∈ Rm for
m = |dep(i)|. We are given intervals Odep such
dep
dep
dep dep
that zj ∈ Oj = [`j , uj ] for each coordinate
j and want to compute Ores = [`res , ures ].

3.3

Classification models typically output a single
logit for binary classification, or k logits for k-way
classification. The final loss f (z, θ) is a function
of the logits s(x). For standard loss functions, we
can represent this function in terms of elementwise monotonic functions (Appendix 3) and the
elementary functions described in Section 3.2.

Softmax layer. The softmax function is often
used to convert activations into a probability distribution, e.g., for attention. Gowal et al. (2018)
uses unnormalized logits and does not handle softmax operations. Formally, let z res represent the
normalized score of the word at position c. We

1. Zero-one loss: f (z, θ) = I[max(s(x)) = y]
involves a max operation followed by a step
function, which is monotonic.
2. Cross entropy: For multi-class, f (z, θ) =
softmax(s(x)). In the binary case, f (z, θ) =
σ(s(x)), where the sigmoid function σ is
monotonic.

dep

have z res = Pmexp(zc )dep . The value of z res is

j=1 exp(zj )
dep
largest when zc takes its largest value and all

other words take the smallest value:

Final layer

Thus, we can compute bounds on the loss
O(z, θ) = [`final , ufinal ] from bounds on the logits.

dep

ures =

exp(uc )
.
P
dep
dep
exp(uc ) +
exp(`j )

(5)

j6=c

We obtain a similar expression for `res . Note that
`res and ures can each be computed in a forward
pass, with some care taken to avoid numerical instability (see Appendix A.2).
Element-wise multiplication and dot product.
Models like LSTMs incorporate gates which perform element-wise multiplication of two activadep dep
dep dep
tions. Let z res = z1 z2 where z res , z1 , z2 ∈
R. The extreme values of the product occur at one
of the four points corresponding to the products of
the extreme values of the inputs. In other words,
dep dep

dep dep

dep dep

dep dep

C = {`1 `2 , `1 u2

u1 `2 , u1 u2 }


res
` = min C
ures = max C .

(6)

Propagating intervals through multiplication
nodes therefore requires four multiplications.
Dot products between activations are often used
to compute attention scores.1 The dot product
dep
dep
(z1 )> z2 is just the sum of the element-wise
dep
dep
product z1
z2 . Therefore, we can bound the
dot product by summing the bounds on each eledep
dep
ment of z1
z2 , using the formula for elementwise multiplication.

3.4

Certifiably Robust Training with IBP

Finally, we describe certifiably robust training, in
which we encourage robustness by minimizing the
upper bound on the worst-case loss (Dvijotham
et al., 2018; Gowal et al., 2018). Recall that for an
example z and parameters θ, ufinal (z, θ) is the upper bound on the loss f (z, θ). Given a dataset D,
we optimize a weighted combination of the normal
loss and the upper bound ufinal ,
X
min
(1 − κ)f (z, θ) + κ ufinal (z, θ),
(7)
θ

z∈D

where 0 ≤ κ ≤ 1 is a scalar hyperparameter.
As described above, we compute ufinal in a modular fashion: each layer has an accompanying
function that computes bounds on its outputs given
bounds on its inputs. Therefore, we can easily apply IBP to new architectures. Bounds propagate
through layers via forward passes, so the entire objective (7) can be optimized via backpropagation.
Gowal et al. (2018) found that this objective was
easier to optimize by starting with a smaller space
of allowed perturbations, and make it larger during
training. We accomplish this by artificially shrinkinput
input input
ing the input layer intervals Oij = [`ij , uij ]
towards the original value φ(xi )j by a factor of :
`ij

input

← φ(xi )j − (φ(xi )j − `ij )

input

← φ(xi )j + (uij

uij

input

input

− φ(xi )j ).

1

This is distinct from an affine transformation, because
both vectors have associated bounds; in an affine layer, the
input has bounds, but the weight matrix is fixed.

Standard training corresponds to  = 0. We train
for T init epochs while linearly increasing  from 0

4132

to 1, and also increasing κ from 0 up to a maximum value of κ? , We then train for an additional
T final epochs at κ = κ? and  = 1.
To summarize, we use IBP to compute an upper
bound on the model’s loss when given an adversarially perturbed input. This bound is computed
in a modular fashion. We efficiently train models
to minimize this bound via backpropagation.

are trained on cross entropy loss. Implementation
details are provided in Appendix A.4.
Word vector layer. The choice of word vectors
affects the tightness of our interval bounds. We
choose to define the word vector φ(w) for word w
as the output of a feedforward layer applied to a
fixed pre-trained word vector φpre (w):
φ(w) = ReLU(g word (φpre (w))),

4

Tasks and models

Now we describe the tasks and model architectures on which we run experiments. These models
are all built from the primitives in Section 3.
4.1

Tasks

Following Alzantot et al. (2018), we evaluate on
two standard NLP datasets: the IMDB sentiment
analysis dataset (Maas et al., 2011) and the Stanford Natural Language Inference (SNLI) dataset
(Bowman et al., 2015). For IMDB, the model is
given a movie review and must classify it as positive or negative. For SNLI, the model is given
two sentences, a premise and a hypothesis, and
is asked whether the premise entails, contradicts,
or is neutral with respect to the hypothesis. For
SNLI, the adversary is only allowed to change the
hypothesis, as in Alzantot et al. (2018), though it
is possible to also allow changing the premise.
4.2

Models

IMDB. We implemented three models for
IMDB. The bag-of-words model (B OW) averages
the word vectors for each word in the input, then
passes this through a two-layer feedforward network with 100-dimensional hidden state to obtain
a final logit. The other models are similar, except
they run either a CNN or bidirectional LSTM on
the word vectors, then average their hidden states.
All models are trained on cross entropy loss.
SNLI We implemented two models for SNLI.
The bag-of-words model (B OW) encodes the
premise and hypothesis separately by summing
their word vectors, then feeds the concatenation of
these encodings to a 3-layer feedforward network.
We also reimplement the Decomposable Attention
model (Parikh et al., 2016), which uses attention
between the premise and hypothesis to compute
richer representations of each word in both sentences. These context-aware vectors are used in
the same way B OW uses the original word vectors to generate the final prediction. Both models

(8)

where g word is a learned linear transformation.
Learning g word with certifiably robust training encourages it to orient the word vectors so that the
convex hull of the word vectors is close to an
axis-aligned box. Note that g word is applied before bounds are computed via (4).2 Applying g word
after the bound calculation would result in looser
interval bounds, since the original word vectors
φpre (w) might be poorly approximated by interval
bounds (e.g., Figure 2a), compared to φ(w) (e.g.,
Figure 2b). Section 5.7 confirms the importance
of adding g word . We use 300-dimensional GloVe
vectors (Pennington et al., 2014) as our φpre (w).

5

Experiments

5.1

Setup

Word substitution perturbations. We base our
sets of allowed word substitutions S(x, i) on the
substitutions allowed by Alzantot et al. (2018).
They demonstrated that their substitutions lead to
adversarial examples that are qualitatively similar
to the original input and retain the original label,
as judged by humans. Alzantot et al. (2018) define the neighbors N (w) of a word w as the n = 8
nearest neighbors of w in a “counter-fitted” word
vector space where antonyms are far apart (Mrkšić
et al., 2016).3 The neighbors must also lie within
some Euclidean distance threshold. They also use
a language model constraint to avoid nonsensical perturbations: they allow substituting xi with
x̃i ∈ N (xi ) if and only if it does not decrease the
log-likelihood of the text under a pre-trained language model by more than some threshold.
We make three modifications to this approach.
First, in Alzantot et al. (2018), the adversary applies substitutions one at a time, and the neighborhoods and language model scores are computed
2
Equation (4) must be applied before the model can combine information from multiple words, but it can be delayed
until after processing each word independently.
3
Note that the model itself classifies using a different
set of pre-trained word vectors; the counter-fitted vectors are
only used to define the set of allowed substitution words.

4133

relative to the current altered version of the input.
This results in a hard-to-define attack surface, as
changing one word can allow or disallow changes
to other words. It also requires recomputing language model scores at each iteration of the genetic
attack, which is inefficient. Moreover, the same
word can be substituted multiple times, leading
to semantic drift. We define allowed substitutions
relative to the original sentence x, and disallow repeated substitutions. Second, we use a faster language model that allows us to query longer contexts; Alzantot et al. (2018) use a slower language
model and could only query it with short contexts.
Finally, we use the language model constraint only
at test time; the model is trained against all perturbations in N (w). This encourages the model to be
robust to a larger space of perturbations, instead of
specializing for the particular choice of language
model. See Appendix A.3 for further details.
Analysis of word neighbors. One natural question is whether we could guarantee robustness by
having the model treat all neighboring words the
same. We could construct equivalence classes of
words from the transitive closure of N (w), and
represent each equivalence class with one embedding. We found that this would lose a significant
amount of information. Out of the 50,000 word
vocabulary, 19,122 words would be in the same
equivalence class, including the words “good”,
“bad”, “excellent”, and “terrible.” Of the remaining words, 24,389 (79%) have no neighbors.
Baseline training methods. We compare certifiably robust training (Section 3) with both standard training and data augmentation, which has
been used in NLP to encourage robustness to
various types of perturbations (Jia and Liang,
2017; Belinkov and Bisk, 2017; Iyyer et al., 2018;
Ribeiro et al., 2018). In data augmentation, for
each training example z, we augment the dataset
with K new examples z̃ by sampling z̃ uniformly
from Bperturb (z), then train on the normal cross
entropy loss. For our main experiments, we use
K = 4. We do not use adversarial training (Goodfellow et al., 2015) because it would require running an adversarial search procedure at each training step, which would be prohibitively slow.
Evaluation of robustness. We wish to evaluate
robustness of models to all word substitution perturbations. Ideally, we would directly measure robust accuracy, the fraction of test examples z for

which the model is correct on all z̃ ∈ Bperturb (z).
However, evaluating this exactly involves enumerating the exponentially large set of perturbations, which is intractable. Instead, we compute
tractable upper and lower bounds:
1. Genetic attack accuracy: Alzantot et al. (2018)
demonstrate the effectiveness of a genetic algorithm that searches for perturbations z̃ that
cause model misclassification. The algorithm
maintains a “population” of candidate z̃’s and
repeatedly perturbs and combines them. We
used a population size of 60 and ran 40 search
iterations on each example. Since the algorithm
does not exhaustively search over Bperturb (z),
accuracy on the perturbations it finds is an upper bound on the true robust accuracy.
2. Certified accuracy: To complement this upper
bound, we use IBP to obtain a tractable lower
bound on the robust accuracy. Recall from Section 3.3 that we can use IBP to get an upper
bound on the zero-one loss. From this, we
obtain a lower bound on the robust accuracy
by measuring the fraction of test examples for
which the zero-one loss is guaranteed to be 0.
Experimental details. For IMDB, we split
the official train set into train and development subsets, putting reviews for different
movies into different splits (matching the original train/test split). For SNLI, we use the official
train/development/test split. We tune hyperparameters on the development set for each dataset. Hyperparameters are reported in Appendix A.4.
5.2

Main results

Table 1 and Table 2 show our main results for
IMDB and SNLI, respectively. We measure accuracy on perturbations found by the genetic attack (upper bound on robust accuracy) and IBPcertified accuracy (lower bound on robust accuracy) on 1000 random test examples from IMDB,4
and all 9824 test examples from SNLI. Across
many architectures, our models are more robust
to perturbations than ones trained with data augmentation. This effect is especially pronounced
on IMDB, where inputs can be hundreds of words
long, so many words can be perturbed. On
IMDB, the best IBP-trained model gets 75.0% accuracy on perturbations found by the genetic at4
We downsample the test set because the genetic attack is
slow on IMDB, as inputs can be hundreds of words long.

4134

Standard training
B OW
CNN
LSTM
Robust training
B OW
CNN
LSTM
Data augmentation
B OW
CNN
LSTM

Genetic attack
(Upper bound)

IBP-certified
(Lower bound)

9.6
7.9
6.9

0.8
0.1
0.0

70.5
75.0
64.7

68.9
74.2
63.0

34.6
35.2
33.0

3.5
0.3
0.0

80
Genetic search accuracy

System

Table 1: Robustness of models on IMDB. We report accuracy on perturbations obtained via the genetic attack
(upper bound on robust accuracy), and certified accuracy obtained using IBP (lower bound on robust accuracy) on 1000 random IMDB test set examples. For
all models, robust training vastly outperforms data augmentation (p < 10−63 , Wilcoxon signed-rank test).
System
Normal training
B OW
D ECOMPATTN
Robust training
B OW
D ECOMPATTN
Data augmentation
B OW
D ECOMPATTN

60
40
20
0
78

Robust training
Data augmentation
Normal training
80

82
84
Clean accuracy

86

88

Figure 3: Trade-off between clean accuracy and genetic attack accuracy for CNN models on IMDB. Data
augmentation cannot achieve high robustness. Certifiably robust training yields much more robust models,
though at the cost of some clean accuracy. Lines connect Pareto optimal points for each training strategy.

Genetic attack
(Upper bound)

IBP-certified
(Lower bound)

40.5
40.3

2.3
1.4

we show on synthetic data that robustly trained
LSTMs can learn long-range dependencies.

75.0
73.7

72.7
72.4

5.3

68.5
70.8

7.7
1.4

Table 2: Robustness of models on the SNLI test set.
For both models, robust training outperforms data augmentation (p < 10−10 , Wilcoxon signed-rank test).

tack, whereas the best data augmentation model
gets 35.2%. Normally trained models are even
worse, with adversarial accuracies below 10%.
Certified accuracy. Certifiably robust training yields models with tight guarantees on
robustness—the upper and lower bounds on robust
accuracy are close. On IMDB, the best model is
guaranteed to be correct on all perturbations of
74.2% of test examples, very close to the 75.0%
accuracy against the genetic attack. In contrast, for
data augmentation models, the IBP bound cannot
guarantee robustness on almost all examples. It
is possible that a stronger attack (e.g., exhaustive
search) could further lower the accuracy of these
models, or that the IBP bounds are loose.
LSTM models can be certified with IBP, though
they fare worse than other models. IBP bounds
may be loose for RNNs because of their long computation paths, along which looseness of bounds
can get amplified. Nonetheless, in Appendix A.7,

Clean versus robust accuracy

Robust training does cause a moderate drop in
clean accuracy (accuracy on unperturbed test examples) compared with normal training. On
IMDB, our normally trained CNN model gets 89%
clean accuracy, compared to 81% for the robustly
trained model. We also see a drop on SNLI: the
normally trained B OW model gets 83% clean accuracy, compared to 79% for the robustly trained
model. Similar drops in clean accuracy are also
seen for robust models in vision (Madry et al.,
2017). For example, the state-of-the-art robust
model on CIFAR10 (Zhang et al., 2019) only has
85% clean accuracy, but comparable normallytrained models get > 96% accuracy.
We found that the robustly trained models
tend to underfit the training data—on IMDB, the
CNN model gets only 86% clean training accuracy, lower than the test accuracy of the normally
trained model. The model continued to underfit
when we increased either the depth or width of
the network. One possible explanation is that the
attack surface adds a lot of noise, though a large
enough model should still be able to overfit the
training set. Better optimization or a tighter way to
compute bounds could also improve training accuracy. We leave further exploration to future work.
Next, we analyzed the trade-off between clean
and robust accuracy by varying the importance

4135

Robust training
Data augmentation
Normal training

60

Frequency

50
40
30
20
10
0

0

5

10
15
Number of words perturbed

20

Figure 4: Number of words perturbed by the genetic
attack to cause errors by CNN models on 1000 IMDB
development set examples. Certifiably robust training
reduces the effect of many simultaneous perturbations.

placed on perturbed examples during training.
We use accuracy against the genetic attack as
our proxy for robust accuracy, rather than IBPcertified accuracy, as IBP bounds may be loose
for models that were not trained with IBP. For
data augmentation, we vary K, the number of augmented examples per real example, from 1 to 64.
For certifiably robust training, we vary κ? , the
weight of the certified robustness training objective, between 0.01 and 1.0. Figure 3 shows tradeoff curves for the CNN model on 1000 random
IMDB development set examples. Data augmentation can increase robustness somewhat, but cannot reach very high adversarial accuracy. With
certifiably robust training, we can trade off some
clean accuracy for much higher robust accuracy.
5.4

5.6

Runtime considerations

IBP enables efficient computation of ufinal (z, θ),
but it still incurs some overhead. Across model
architectures, we found that one epoch of certifiably robust training takes between 2× and 4×
longer than one epoch of standard training. On
the other hand, IBP certificates are much faster to
compute at test time than genetic attack accuracy.
For the robustly trained CNN IMDB model, computing certificates on 1000 test examples took 5
seconds, while running the genetic attack on those
same examples took over 3 hours.
5.5

correct on the perturbation found by the genetic
attack. We refer to such cases as robustness errors.
We focused on the CNN IMDB models trained
normally, robustly, and with data augmentation.
We found that robustness errors of the robustly
trained model mostly occurred when it was not
confident in its original prediction. The model had
> 70% confidence in the correct class for the original input in only 14% of robustness errors. In contrast, the normally trained and data augmentation
models were more confident on their robustness
errors; they had > 70% confidence on the original
example in 92% and 87% of cases, respectively.
We next investigated how many words the genetic attack needed to change to cause misclassification, as shown in Figure 4. For the normally trained model, some robustness errors involved only a couple changed words (e.g., “I’ve
finally found a movie worse than . . . ” was classified negative, but the same review with “I’ve finally discovered a movie worse than. . . ” was classified positive), but more changes were also common (e.g., part of a review was changed from “The
creature looked very cheesy” to “The creature
seemed supremely dorky”, with 15 words changed
in total). Surprisingly, certifiably robust training
nearly eliminated robustness errors in which the
genetic attack had to change many words: the genetic attack either caused an error by changing a
couple words, or was unable to trigger an error
at all. In contrast, data augmentation is unable
to cover the exponentially large space of perturbations that involve many words, so it does not prevent errors caused by changing many words.

Error analysis

We examined development set examples on which
models were correct on the original input but in-

Training schedule

We investigated the importance of slowly increasing  during training, as suggested by Gowal et al.
(2018). Fixing  = 1 during training led to a 5
point reduction in certified accuracy for the CNN.
On the other hand, we found that holding κ fixed
did not hurt accuracy, and in fact may be preferable. More details are shown in Appendix A.5.
5.7

Word vector analysis

We determined the importance of the extra feedforward layer g word that we apply to pre-trained
word vectors, as described in Section 4.2. We
compared with directly using pre-trained word
vectors, i.e. φ(w) = φpre (w). We also tried using g word but applying interval bounds on φpre (w),
then computing bounds on φ(w) with the IBP for-

4136

mula for affine layers. In both cases, we could
not train a CNN to achieve more than 52.2% certified accuracy on the development set. Thus, transforming pre-trained word vectors and applying interval bounds after is crucial for robust training.
In Appendix A.6, we show that robust training
makes the intervals around transformed word vectors smaller, compared to the pre-trained vectors.

6

Related Work and Discussion

Recent work on adversarial examples in NLP has
proposed various classes of perturbations, such
as insertion of extraneous text (Jia and Liang,
2017), word substitutions (Alzantot et al., 2018),
paraphrasing (Iyyer et al., 2018; Ribeiro et al.,
2018), and character-level noise (Belinkov and
Bisk, 2017; Ebrahimi et al., 2017). These works
focus mainly on demonstrating models’ lack of robustness, and mostly do not explore ways to increase robustness beyond data augmentation. Data
augmentation is effective for narrow perturbation
spaces (Jia and Liang, 2017; Ribeiro et al., 2018),
but only confers partial robustness in other cases
(Iyyer et al., 2018; Alzantot et al., 2018). Ebrahimi
et al. (2017) tried adversarial training (Goodfellow
et al., 2015) for character-level perturbations, but
could only use a fast heuristic attack at training
time, due to runtime considerations. As a result,
their models were still be fooled by running a more
expensive search procedure at test time.
Provable defenses have been studied for simpler NLP models and attacks, particularly for tasks
like spam detection where real-life adversaries try
to evade detection. Globerson and Roweis (2006)
train linear classifiers that are robust to adversarial feature deletion. Dalvi et al. (2004) analyzed
optimal strategies for a Naive Bayes classifier and
attacker, but their classifier only defends against a
fixed attacker that does not adapt to the model.
Recent work in computer vision (Szegedy et al.,
2014; Goodfellow et al., 2015) has sparked renewed interest in adversarial examples. Most
work in this area focuses on L∞ -bounded perturbations, in which each input pixel can be changed
by a small amount. The word substitution attack
model we consider is similar to L∞ perturbations,
as the adversary can change each input word by
a small amount. Our work is inspired by work
based on convex optimization (Raghunathan et al.,
2018; Wong and Kolter, 2018) and builds directly
on interval bound propagation (Dvijotham et al.,

2018; Gowal et al., 2018), which has certified robustness of computer vision models to L∞ attacks.
Adversarial training via projected gradient descent
(Madry et al., 2018) has also been shown to improve robustness, but assumes that inputs are continuous. It could be applied in NLP by relaxing
sets of word vectors to continuous regions.
This work provides certificates against word
substitution perturbations for particular models.
Since IBP is modular, it can be extended to
other model architectures on other tasks. It is
an open question whether IBP can give nontrivial bounds for sequence-to-sequence tasks like
machine translation (Belinkov and Bisk, 2017;
Michel et al., 2019). In principle, IBP can handle
character-level typos (Ebrahimi et al., 2017; Pruthi
et al., 2019), though typos yield more perturbations per word than we consider in this work. We
are also interested in handling word insertions and
deletions, rather than just substitutions. Finally,
we would like to train models that get state-ofthe-art clean accuracy while also being provably
robust; achieving this remains an open problem.
In conclusion, state-of-the-art NLP models are
accurate on average, but they still have significant
blind spots. Certifiably robust training provides
a general, principled mechanism to avoid such
blind spots by encouraging models to make correct predictions on all inputs within some known
perturbation neighborhood. This type of robustness is a necessary (but not sufficient) property of
models that truly understand language. We hope
that our work is a stepping stone towards models
that are robust against an even wider, harder-tocharacterize space of possible attacks.

Acknowledgments
This work was supported by NSF Award Grant no.
1805310 and the DARPA ASED program under
FA8650-18-2-7882. R.J. is supported by an NSF
Graduate Research Fellowship under Grant No.
DGE-114747. A.R. is supported by a Google PhD
Fellowship and the Open Philanthropy Project AI
Fellowship. We thank Allen Nie for providing
the pre-trained language model, and thank Peng
Qi, Urvashi Khandelwal, Shiori Sagawa, and the
anonymous reviewers for their helpful comments.

Reproducibility
All code, data, and experiments are available on
Codalab at https://bit.ly/2KVxIFN.

4137

References
M. Alzantot, Y. Sharma, A. Elgohary, B. Ho, M. Srivastava, and K. Chang. 2018. Generating natural
language adversarial examples. In Empirical Methods in Natural Language Processing (EMNLP).
A. Athalye, N. Carlini, and D. Wagner. 2018. Obfuscated gradients give a false sense of security: Circumventing defenses to adversarial examples. arXiv
preprint arXiv:1802.00420.
D. Bahdanau, K. Cho, and Y. Bengio. 2015. Neural
machine translation by jointly learning to align and
translate. In International Conference on Learning
Representations (ICLR).
Y. Belinkov and Y. Bisk. 2017. Synthetic and natural
noise both break neural machine translation. arXiv
preprint arXiv:1711.02173.
S. Bowman, G. Angeli, C. Potts, and C. D. Manning.
2015. A large annotated corpus for learning natural
language inference. In Empirical Methods in Natural Language Processing (EMNLP).
C. Chelba, T. Mikolov, M. Schuster, Q. Ge, T. Brants,
P. Koehn, and T. Robinson. 2013. One billion word
benchmark for measuring progress in statistical language modeling. arXiv preprint arXiv:1312.3005.
N. Dalvi, P. Domingos, Mausam, S. Sanghai, and
D. Verma. 2004. Adversarial classification. In International Conference on Knowledge Discovery and
Data Mining (KDD).
K. Dvijotham, S. Gowal, R. Stanforth, R. Arandjelovic, B. O’Donoghue, J. Uesato, and P. Kohli.
2018. Training verified learners with learned verifiers. arXiv preprint arXiv:1805.10265.

M. Iyyer, J. Wieting, K. Gimpel, and L. Zettlemoyer.
2018. Adversarial example generation with syntactically controlled paraphrase networks. In North
American Association for Computational Linguistics (NAACL).
R. Jia and P. Liang. 2017. Adversarial examples for
evaluating reading comprehension systems. In Empirical Methods in Natural Language Processing
(EMNLP).
D. Kingma and J. Ba. 2014. Adam: A method
for stochastic optimization.
arXiv preprint
arXiv:1412.6980.
N. F. Liu, R. Schwartz, and N. A. Smith. 2019. Inoculation by fine-tuning: A method for analyzing challenge datasets. In North American Association for
Computational Linguistics (NAACL).
A. L. Maas, R. E. Daly, P. T. Pham, D. Huang, A. Y. Ng,
and C. Potts. 2011. Learning word vectors for sentiment analysis. In Association for Computational
Linguistics (ACL).
A. Madry, A. Makelov, L. Schmidt, D. Tsipras, and
A. Vladu. 2017. Towards deep learning models
resistant to adversarial attacks (published at ICLR
2018). arXiv.
A. Madry, A. Makelov, L. Schmidt, D. Tsipras, and
A. Vladu. 2018. Towards deep learning models resistant to adversarial attacks. In International Conference on Learning Representations (ICLR).
P. Michel, X. Li, G. Neubig, and J. M. Pino. 2019. On
evaluation of adversarial perturbations for sequenceto-sequence models. In North American Association
for Computational Linguistics (NAACL).

J. Ebrahimi, A. Rao, D. Lowd, and D. Dou. 2017. Hotflip: White-box adversarial examples for text classification. arXiv preprint arXiv:1712.06751.

N. Mrkšić, D. Ó Séaghdha, B. Thomson, M. Gašić,
L. Rojas-Barahona, P. Su, D. Vandyke, T. Wen, and
S. Young. 2016. Counter-fitting word vectors to linguistic constraints. In North American Association
for Computational Linguistics (NAACL).

A. Globerson and S. Roweis. 2006. Nightmare at test
time: robust learning by feature deletion. In International Conference on Machine Learning (ICML),
pages 353–360.

A. Parikh, O. Täckström, D. Das, and J. Uszkoreit.
2016. A decomposable attention model for natural
language inference. In Empirical Methods in Natural Language Processing (EMNLP).

I. J. Goodfellow, J. Shlens, and C. Szegedy. 2015. Explaining and harnessing adversarial examples. In
International Conference on Learning Representations (ICLR).

J. Pennington, R. Socher, and C. D. Manning. 2014.
GloVe: Global vectors for word representation. In
Empirical Methods in Natural Language Processing
(EMNLP), pages 1532–1543.

S. Gowal, K. Dvijotham, R. Stanforth, R. Bunel,
C. Qin, J. Uesato, T. Mann, and P. Kohli. 2018.
On the effectiveness of interval bound propagation
for training verifiably robust models. arXiv preprint
arXiv:1810.12715.

D. Pruthi, B. Dhingra, and Z. C. Lipton. 2019. Combating adversarial misspellings with robust word
recognition. In Association for Computational Linguistics (ACL).

S. Hochreiter and J. Schmidhuber. 1997. Long shortterm memory. Neural Computation, 9(8):1735–
1780.

A. Raghunathan, J. Steinhardt, and P. Liang. 2018.
Certified defenses against adversarial examples. In
International Conference on Learning Representations (ICLR).

4138

M. T. Ribeiro, S. Singh, and C. Guestrin. 2018. Semantically equivalent adversarial rules for debugging NLP models. In Association for Computational
Linguistics (ACL).
C. Szegedy, W. Zaremba, I. Sutskever, J. Bruna, D. Erhan, I. Goodfellow, and R. Fergus. 2014. Intriguing
properties of neural networks. In International Conference on Learning Representations (ICLR).

way. We will do this by showing how to handle
log-softmax layers. Note that since softmax is just
exponentiated log-softmax, and exponentiation is
monotonic, bounds on log-softmax directly yield
bounds on softmax.
Let z dep denote a vector of length m, let c be
an integer ∈ {1, . . . , m}, and let z res represent the
log-softmax score of index c, i.e.

E. Wong and J. Z. Kolter. 2018. Provable defenses
against adversarial examples via the convex outer
adversarial polytope. In International Conference
on Machine Learning (ICML).
H. Zhang, Y. Yu, J. Jiao, E. P. Xing, L. E. Ghaoui, and
M. I. Jordan. 2019. Theoretically principled tradeoff between robustness and accuracy. In International Conference on Machine Learning (ICML).

A

Supplemental material

A.1

Additional interval bound formulas

Gowal et al. (2018) showed how to compute interval bounds for affine transformations and monotonic element-wise functions. Here, we review
their derivations, for completeness.
Affine transformations. Affine transformations
are the building blocks of neural networks. Suppose z res = a> z dep + b for weight a ∈ Rm and
bias b ∈ R. z res is largest when positive entries of
a are multiplied with udep and negative with `dep :
ures = 0.5(a + |a|)> udep + 0.5(a − |a|)> `dep + b
|
{z
}
|
{z
}
positive

negative

= µ + r,

(9)

where µ = 0.5a> (`dep + udep ) + b and r =
0.5|a|> (u − l). A similar computation yields that
`res = µ − r. Therefore, the interval Ores can
be computed using two inner product evaluations:
one with a and one with |a|.
Monotonic scalar functions. Activation functions such as ReLU, sigmoid and tanh are monotonic. Suppose z res = σ(z dep ) where z res , z dep ∈
R, i.e. the node applies an element-wise function
to its input. The intervals can be computed trivially since z res is minimized at `dep and maximized
at udep .
`res = σ(`dep ), ures = σ(udep ).
A.2

dep

exp(zc )
z res = log Pm
dep
j=1 exp(zj )
= zcdep − log

dep

exp(zj ).

(12)

j=1
dep

Given interval bounds `j ≤ zj ≤ uj for each j,
we show how to compute upper and lower bounds
on z res . For any vector v, we assume access to a
subroutine that computes
X
logsumexp(v) = log
exp(vi )
i

stably.
The standard way to compute this
is to normalize v by subtracting maxi (vi ) before taking exponentials, then add it back at
the end. logsumexp is a standard function
in libraries like PyTorch. We will also rely
on the fact that if v is the concatenation
of vectors u and w, then logsumexp(v) =
logsumexp([logsumexp(u), logsumexp(w)]).
Upper bound. The upper bound ures is achieved
dep
by having the maximum value of zc , and minimum value of all others. This can be written as:

u

res

exp(udep
= udep
c − log
c )+


X

.
exp(`dep
j )

1≤j≤m,j6=c

(13)

While we could directly compute this expression,
it is difficult to vectorize. Instead, with some rearranging, we get
dep
dep
ures = udep
c − log exp(uc ) − exp(`c ) +

m
X

!
exp(`dep
j ) .

j=1

(14)

The second term is the logsumexp of

(10)

Numerical stability of softmax

m
X

(11)

dep
log exp(udep
c ) − exp(`c )



(15)

and

In this section, we show how to compute interval
bounds for softmax layers in a numerically stable
4139

logsumexp(`dep ).

(16)

Since we know how to compute logsumexp, this
reduces to computing (15). Note that (15) can be
rewritten as

dep
dep
udep
(17)
c + log 1 − exp(`c − uc )

word can be replaced many times, leading to semantic drift. We instead pre-compute the allowed
substitutions S(x, i) at index i based on the original x. We define S(x, i) as the set of x̃i ∈ N (xi )
such that

dep

logP (xi−W :i−1 , x̃i , xi+1:i+W ) ≥

by adding and subtracting uc . To compute this
quantity, we consider two cases:
dep

dep

1. uc  `c . Here we use the fact that stable methods exist to compute log1p(x) =
log(1 + x) for x close to 0. We compute the
desired value as
dep
dep
udep
c + log 1p(− exp(`c − uc )),
dep

dep

since exp(`c − uc ) will be close to 0.
dep

dep

2. uc close to `c .
Here we use the
fact that stable methods exist to compute
expm1(x) = exp(x) − 1 for x close to 0.
We compute the desired value as
dep
dep
udep
c + log(− expm1(`c − uc )),
dep

dep

may be close to 0.

dep

− `c

since `c − uc

We use case 1 if uc
otherwise.5

dep

> log 2, and case 2

Lower bound. The lower bound `res is achieved
dep
by having the minimum value of zc , and the
maximum value of all others. This can be written
as:

res

`

exp(`dep
= `dep
c − log
c )+


X

.
exp(udep
j )

1≤j≤m,j6=c

(18)

The second term is just a normal logsumexp,
which is easy to compute. To vectorize the implementation, it helps to first compute the logsumexp
dep
of everything except `c , and then logsumexp
dep
that with `c .
A.3

Attack surface differences

In Alzantot et al. (2018), the adversary applies replacements one at a time, and the neighborhoods
and language model scores are computed relative
to the current altered version of the input. This results in a hard-to-define attack surface, as the same
5

See
https://cran.r-project.org/web/
packages/Rmpfr/vignettes/log1mexp-note.
pdf for further explanation.

log P (xi−W :i+W ) − δ

(19)

where probabilities are assigned by a pre-trained
language model, and the window radius W and
threshold δ are hyperparameters. We use W =
6 and δ = 5. We also use a different language model6 from Alzantot et al. (2018) that
achieves perplexity of 50.79 on the One Billion
Word dataset (Chelba et al., 2013). Alzantot et al.
(2018) use a different, slower language model,
which compels them to use a smaller window radius of W = 1.
A.4

Experimental details

We do not run training for a set number of epochs
but do early stopping on the development set instead. For normal training, we early stop on normal development set accuracy. For training with
data augmentation, we early stop on the accuracy
on the augmented development set. For certifiably
robust training, we early stop on the certifiably robust accuracy on the development set. We use the
Adam optimizer (Kingma and Ba, 2014) to train
all models.
On IMDB, we restrict the model to only use the
50, 000 words that are in the vocabulary of the
counter-fitted word vector space of Mrkšić et al.
(2016). This is because perturbations are not allowed for any words not in this vocabulary, i.e.
N (w) = {w} for w ∈
/ V . Therefore, the model
is strongly incentivized to predict based on words
outside of this set. While this is a valid way to
achieve high certified accuracy, it is not a valid robustness strategy in general. We simply delete all
words that are not in the vocabulary before feeding
the input to the model.
For SNLI, we use 100-dimensional hidden state
for the B OW model and a 3-layer feedforward network. These values were chosen by a hyperparameter search on the dev set. For D ECOMPATTN,
we use a 300-dimensional hidden state and a 2layer feedforward network on top of the contextaware vectors. These values were chosen to match
Parikh et al. (2016).

4140

6

https://github.com/windweller/l2w

System
IMDB, BOW
IMDB, CNN
IMDB, LSTM
SNLI, B OW
SNLI, D ECOMPATTN

κ
0.8
0.8
0.8
0.5
0.5

Learning Rate
1 × 10−3
1 × 10−3
1 × 10−3
5 × 10−4
1 × 10−4

Dropout Prob.
0.2
0.2
0.2
0.1
0.1

Weight Decay
1 × 10−4
1 × 10−4
1 × 10−4
1 × 10−4
0

Gradient Norm Clip Val.
0.25
0.25
0.25
0.25
0.25

T init
40
40
20
35
50

Table 3: Training hyperparameters for training the models. The same hyperparameters were used for all training
settings(plain, data augmentation, robust training)

Our implementation of the Decomposable Attention follows the original described in (Parikh
et al., 2016) except for a few differences listed below;

System
BOW
→ Fixed 
→ Fixed κ
→ Fixed  and κ
CNN
→ Fixed 
→ Fixed κ
→ Fixed  and κ
LSTM
→ Fixed 
→ Fixed κ
→ Fixed  and κ

• We do not normalize GloVe vectors to have
norm 1.
• We do not hash out-of-vocabulary words to
randomly generated vectors that we train, instead we omit them.
• We do randomly generate a null token vector
that we then train. (Whether the null vector is
trained is unspecified in the original paper).
• We use the Adam optimizer (with a learning
rate of 1 × 10−4 ) instead of AdaGrad.

IBP-certified
(Lower bound)
68.8
46.6
69.8
66.3
72.5
67.6
74.5
65.3
62.5
43.7
63.0
62.0

Table 4: Effects of holding  and κ fixed during training. All numbers are on 1000 randomly chosen IMDB
development set examples.

• We use a batch size of 256 instead of 4.
• We use a dropout probability of 0.1 instead
of 0.2

word w with |N (w)| > 1, and for both the pretrained vectors φpre (·) and transformed vectors
φ(·), we compute

• We do not use the intra-sentence attention
module.
A.5

Training schedule

i=1

In Table 4, we show the effect of holding  or κ
fixed during training, as described in Section 5.6.
All numbers are on 1000 randomly chosen examples from the IMDB development set. Slowly
increasing  is important for good performance.
Slowly increasing κ is actually slightly worse than
holding κ = κ∗ fixed during training, despite earlier experiments we ran suggesting the opposite.
Here we only report certified accuracy, as all models are trained with certifiably robust training, and
certified accuracy is much faster to compute for
development purposes.
A.6

d


1X1
uword
− `word
w
w
d
σi

Word vector bound sizes

To better understand the effect of g word , we
checked whether g word made interval bound boxes
around neighborhoods N (w) smaller. For each

where `word
and uword
are the interval bounds
w
w
pre
around either {φ (w̃) : w̃ ∈ N (w)} or {φ(w̃) :
w̃ ∈ N (w)}, and σi is the standard deviation
across the vocabulary of the i-th coordinate of the
embeddings. This quantity measures the average
width of the IBP bounds for the word vectors of
w and its neighbors, normalized by the standard
deviation in each coordinate. On 78.2% of words
with |N (w)| > 1, this value was smaller for the
transformed vectors learned by the CNN on IMDB
with robust training, compared to the GloVe vectors. For same model with normal training, the
value was smaller only 54.5% of the time, implying that robust training makes the transformation
produce tighter bounds. We observed the same
pattern for other model architectures as well.

4141

A.7

Certifying long-term memory

We might expect that LSTMs are difficult to certify with IBP, due to their long computation paths.
To test whether robust training can learn recurrent
models that track state across many time steps, we
created a toy binary classification task where the
input is a sequence of words x1 , . . . , xL , and the
label y is 1 if x1 = xL and 0 otherwise. We trained
an LSTM model that reads the input left-to-right,
and tries to predict y with a two-layer feedforward
network on top of the final hidden state. To do
this task, the model must encode the first word in
its state and remember it until the final timestep; a
bag of words model cannot do this task. For perturbations, we allow replacing every middle word
x2 , . . . , xL−1 with any word in the vocabulary.
We use robust training on 4000 randomly generated examples, where the length of each example is sampled uniformly between 3 and 10. The
model obtains 100% certified accuracy on a test set
of 1000 examples, confirming that robust training
can learn models that track state across many time
steps.
For this experiment, we found it important to
first train for multiple epochs with no certified
objective, before increasing  and κ. Otherwise,
the model gets stuck in bad local optima. We
trained for 50 epochs using the normal objective,
50 epochs increasing  towards 1 and κ towards
0.5, then 17 final epochs (determined by early
stopping) with these final values of  and κ.7 We
leave further exploration of these learning schedule tactics to future work. We also found it necessary to use a larger LSTM—we used one with
300-dimensional hidden states.

7

Note that this dataset is much smaller than IMDB and
SNLI, so each epoch corresponds to many fewer parameter
updates.

4142

