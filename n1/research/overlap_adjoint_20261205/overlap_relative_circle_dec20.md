# From a diagonal determinant to independent slabs

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **eaca3d64be76d40d22a4b2b896387c53ae7ffec1**.

Use the determinant expansion of [relative volume §§1–2](overlap_relative_volume_dec20.md)
at **573cd1a622bef524649753d74f64d84d5298833e**.
We allow any fixed integer $q\ge2$ and an exponentially
small diagonal. All constants in this proof may depend on
$q$ and on the two fixed constants $C_0,C_1$ below.

## 1. Finite statement

Let $P$ be a rank-$D$ orthogonal projection. A sample $A$
supplies trace class operators $\Delta_i(A)$, $1\le i\le q$,
each of trace norm at most $K$, and a list $t(A)$ with
$$
  |t_j(A)|\le r_j\le1/2,\qquad
          \sum_{\substack{j\\\mathrm{variables}}}r_j^{1/q}\le L .
$$
Use the polydisc assumptions of relative volume §1 for a
bounded operator $M$ now depending on $q$ lists, with
$\|M\|\le C_0$. For $q$ samples $A_1,\ldots,A_q$ evaluate
$M$ at their lists in order and write
$$
 X_i=P\Delta_i(A_i) M P,\qquad
 F(A_1,\ldots,A_q)=\det\nolimits_P
             \left(1+\sum_{\substack{1\le i\le q\\\mathrm{slabs}}}X_i\right).
$$
Assume $|F(A,\ldots,A)|\ge e^{-C_1 H}$ for every sample,
where $H=1+K+L$. Then with independent draws from the
same probability law,
$$
 \boxed{\displaystyle
       \mathbb E |F(A_1,\ldots,A_q)|^{1/2}
                \ge \exp[-C H(1+\log(1+D/H))].}                    \tag{1}
$$
The value of $M$ on the diagonal need not equal its value
at other tuples.

## 2. Complementary row lists

Cycle the determinant as in relative volume (2), obtaining
a matrix of $q$ by $q$ blocks. Row group $i$ has $X_i$
in every position, plus identity in position $i$.
Expand in successive row groups. The list for group $i$
contains all its $D$-column minors with exactly $k_i$
columns outside its own group, $0\le k_i\le D$. The list
has length $\binom{D}{k_i}\binom{(q-1)D}{k_i}$.
A tuple contributes only if the column sets form a
partition, with the permutation sign of the concatenation.

For fixed $k_i$, denote this multilinear signed sum by
$\mathcal C$ on arbitrary lists $a_i$. Then
$$
         |\mathcal C(a_1,\ldots,a_q)|
                    \le\prod_{\substack{i\\\mathrm{slabs}}}
                               (q-1)^{k_i/2}\|a_i\|_2 .             \tag{2}
$$
Indeed label by $S_{ij}$ the subset of group $i$ columns
assigned to group $j\ne i$. Sum over independent subset
labels on the ordered edges. At vertex $i$ include zero
unless its outgoing sets are disjoint with total size
$k_i$, and its incoming sets have total size $k_i$.
Use its list entry for the remaining own columns and the
incoming columns. Thus every partition occurs exactly once.
Discard signs. Each edge label occurs in exactly two
nonnegative factors. Summing that label by Cauchy–Schwarz
replaces those factors by their partial Euclidean norms.
Repeat for every edge. Counting the outgoing choices for
one fixed entry duplicates it $(q-1)^{k_i}$ times in
the squared norm, proving (2).

In list $i$ keep $t(A_i)$ fixed and expand all other
variables. Choose a constant $b\ge 2\sqrt{q-1}$.
Multiply every outside column by $b$. The row matrix is
now an isometry in row convention plus an addition of
trace norm at most $C_0 K\sqrt{1+(q-1)b^2}$.
The same volume and Cauchy estimates as in relative
volume §2 bound the Euclidean norm of every Taylor
coefficient in the original list by
$$
                              b^{-k_i} e^{C_q K}.                   \tag{3}
$$
Here and below $C_q$ may include $C_0$. Expand independently
at all vertices. Write $\alpha_{ij}$ for the multi-index of
variables from slab $j$ used by list $i$, $i\ne j$. For a
fixed tuple of $k_i,\alpha_{ij}$, move the monomial factors
to their own samples. Thus the vector at vertex $j$ is
its coefficient from (3) times the scalar
$\prod_{i\ne j} t(A_j)^{\alpha_{ij}}$.

Call the tuple label $d$, and use the weight
$$
 w_d=\prod_{\substack{1\le i\le q\\\mathrm{slabs}}}2^{-k_i}
          \prod_{\substack{i\ne j\\\mathrm{ordered\ slab\ pairs}}}
                              r^{\alpha_{ij}}.
$$
Equations (2) and (3) bound the term by $e^{C_q K} w_d$.
Moreover
$$
 \sum_{\substack{d\\\mathrm{expansion\ terms}}} w_d^{1/q}
 \le (1-2^{-1/q})^{-q}
       \prod_{\substack{j\\\mathrm{variables}}}
                     (1-r_j^{1/q})^{-q(q-1)}
 \le e^{C_q(1+L)} .                                                  \tag{4}
$$
Use $-\log(1-x)\le x/(1-2^{-1/q})$ in this range.
The absolute convergence justifies the countable expansion
by finite restriction. As in the two-row proof this is a
bilinear or multilinear determinant expansion, with no
complex conjugation of the entries.

## 3. Projection in the sample variable

On any finite list of samples use normalized counting measure
$\nu$ on their labels. Let $P_0$ project in $L^2(\nu)$ on
the constants and all scalar components of the single-sample
vectors just constructed with $w_d\ge e^{-C_2 H}$.
Each is a function of just one sample label. The number of
retained terms is at most $e^{C_2 H/q+C_q(1+L)}$ by (4).
In them $k_i\le C_2 H/\log2$. The binomial estimate of
relative volume §3 therefore gives
$$
                R=\operatorname{rank}P_0
                           \le \exp[C H(1+\log(1+D/H))].           \tag{5}
$$

Apply $P_0$ in every variable and write $F_0=P_0^{\otimes q}F$.
It fixes each retained term. For every term, before **or**
after projection, the integral on the sample diagonal of
its absolute value to power $2/q$ is at most
$e^{2C_q K/q}w_d^{2/q}$. Indeed (2) applies pointwise to
the projected vectors. Hölder with $q$ equal exponents
uses only the $L^2(\nu)$ norm of each vector. Projection
component by component can only decrease this norm, and
(3) with its moved monomial bounds the original norm.
Since $2/q\le1$, subadditivity and (4) give
$$
 \begin{aligned}
 \int |(F-F_0)(A,\ldots,A)|^{2/q}\,d\nu(A)
 &\le 2 e^{2C_q K/q}
     \sum_{\substack{d\\w_d<e^{-C_2 H}}}w_d^{2/q}\\
 &\le 2\exp[2C_q K/q+C_q(1+L)-C_2 H/q]
                \le\tfrac12 e^{-2 C_1 H/q}
 \end{aligned}                                                       \tag{6}
$$
for large fixed $C_2$. This estimates the projection of the
discarded terms as well as their original diagonal values.

For an orthonormal basis of $\operatorname{ran}P_0$, let
$h(A)$ be the sum of squared moduli of all basis values
at $A$. It integrates to $R$. In the product basis,
Cauchy–Schwarz bounds $|F_0(A,\ldots,A)|$ by
$h(A)^{q/2}\|F\|_{L^2(\nu^{\otimes q})}$. Therefore
$$
 \tfrac12 e^{-2C_1 H/q}
   \le\int |F_0(A,\ldots,A)|^{2/q}\,d\nu(A)
   \le R\,\|F\|_{L^2(\nu^{\otimes q})}^{2/q}.
$$
The first inequality is the input diagonal bound and (6).
For lists drawn independently from the stated probability,
average the resulting lower bound on the squared norm.
Let the list length tend to infinity. The fraction of
tuples with a repeated label tends to zero, and
$|F|\le e^{q C_0 K}$ by its trace norm estimate. All
distinct labels have the desired independent expectation.
This proves the squared lower bound, and
$|F|^2\le e^{3q C_0 K/2}|F|^{1/2}$ proves (1).

The [exact checks](check_overlap_relative_circle_dec20.py)
test the signed partitions, the two occurrences of every
edge label, projection on deterministic sample spaces,
and the diagonal exponent at several values of $q$.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
