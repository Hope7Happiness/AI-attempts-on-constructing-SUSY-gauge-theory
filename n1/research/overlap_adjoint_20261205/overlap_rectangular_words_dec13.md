# Rectangular overlap words with a common input trace

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root,
proof and exact diagnostics. 13 December 2026, Los Angeles.
Input main **d835acd92f2a99c03047687a6575687e7d0065c0**.

## 1. Estimate for all subspaces of the fine field

Keep the three full probability laws and separated words
of [the centered estimate (1)–(6)](overlap_sign_variance_dec13.md)
**e6f834fd697e2ae401ebe5343cc22cca387a9234**,
with the [Gaussian comparison of §2](overlap_trace_signs_dec13.md)
**1e03771a36a76d845320f71224e99c9e764d6a64**.
This uses the thermal adjoint half overlap with positive
Majorana exponent, periodic gauge and spatial spin,
antiperiodic time spin and original collar,
$N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a fixed compact
positive interval, $s=\beta^{-221/220}$, $\eta=\beta s$.
There are $1\le M\le Vs$ words with $L\ge C\beta$
selected links each, satisfying the stated disjointness
and exterior hypotheses. The real entries $G_j$ are
bounded by one and centered in the respective Haar words.
As there, put $k_0=\lceil A V\eta/L\rceil$ with the same
sufficiently large constant $A$.

At fixed unselected links take rectangular matrices $T_j$
from the fine space to a space of at most $12V$ coordinates.
The output is an orthogonal sum of blocks. Each $T_j$ maps
into one block. Within one block require
$T_i T_j^\dagger=0$ for distinct words. With
$\|\cdot\|_{\rm HS}$ the Hilbert–Schmidt norm and other
matrix norms the operator norm, assume

$$
     \|T_j\|_{\rm HS}^2\le12,\qquad
     \sum_{j\ {\rm words}}T_j T_j^\dagger\le h1,\qquad
     H=\sum_{j\ {\rm words}}T_j^\dagger T_j ,
$$

where $h>0$ is deterministic. Write
$B(z)=\sum_{j\ {\rm words}}z_j T_j$. For $1\le K\le12V$,
use all positive contractions $F$ of trace at most $K$.
Then there are absolute constants, apart from the fixed
constants in the word hypotheses, such that for $1\le q\le V$

$$
 \boxed{\displaystyle
 \left\|\sup_F\left[
      \|B(G)F^{1/2}\|_{\rm HS}
                   - C_0\sqrt{\operatorname{Tr}(FH)}\right]
                                                 \right\|_{L^q}
   \le C\left(\sqrt{K h}\log(2V)+\sqrt{k_0+q}\right).}                \tag{1}
$$

The supremum includes zero. The term subtracted uses the
actual input square $H$, with no logarithm, no factor $K$
and the same $F$ as the first term. This will allow
averaging over fine origins and repeating the estimate at a
smaller width. In the scalar cost on the right it is the
**output** bound $h$ that is multiplied by $K$.

## 2. Gaussian estimate after rescaling the input

We use the following consequence of the trace calculation
in centered estimate §3. Let $g_j$ be independent standard
real Gaussians. If $A_j$ are rectangular with total input
and output dimension $d$ and

$$
   v=\max\left(\left\|\sum_{j\ {\rm words}}A_j^\dagger A_j\right\|,
               \left\|\sum_{j\ {\rm words}}A_j A_j^\dagger\right\|\right),
$$

then for $v>0$ and $t\ge0$,

$$
 \Pr\left(\left\|\sum_{j\ {\rm words}}g_j A_j\right\|>t\right)
    \le d e^{-t^2/(2v)},\qquad
 \mathbb E\left\|\sum_{j\ {\rm words}}g_j A_j\right\|^2
    \le 2v(1+\log d).                                                \tag{2}
$$

Indeed use the Hermitian dilation with off-diagonal
blocks $A_j,A_j^\dagger$, multiplying it by $\theta>0$
in the Gaussian exponential there. The sum of the
dilation squares is at most $v1$ before multiplication.
The largest eigenvalue of the dilated sum is the operator
norm. Testing a leading vector after subtracting the
compensator gives the tail $d\exp(-\theta t+\theta^2v/2)$.
Optimize and integrate the minimum of one and that tail.
At $v=0$ every matrix vanishes.

Take $\lambda=h\log^2(2V)$ and $W=(H+\lambda1)^{-1/2}$.
Write $R_j=T_jW$, $X=B(g)W$. Then

$$
 \sum_{j\ {\rm words}}R_j^\dagger R_j=W H W\le1,\qquad
 \sum_{j\ {\rm words}}R_j R_j^\dagger\le(h/\lambda)1,\qquad
                    \mathbb E\|X\|^2\le C\log(2V).
$$

The last inequality uses (2) at $d\le24V$. With $X'$
an independent copy, conditional Jensen gives

$$
 \mathbb E\|X^\dagger X-W H W\|
   \le \mathbb E\|X^\dagger X-X'^\dagger X'\|
   \le 2\mathbb E\|X^\dagger X'\| .                                \tag{3}
$$

Indeed the rotation to $(X+X')/\sqrt2,(X-X')/\sqrt2$
preserves the joint law and changes the difference of
squares to the sum of the two cross products.

Condition on $X$ and apply (2) to $A_j=X^\dagger R_j$.
One square sum is at most $(h/\lambda) X^\dagger X$.
For the other, let $P$ project onto any one output block.
In that block the **original** terms have disjoint inputs
in the sense assumed in §1, so

$$
 \|PX\|^2\le \lambda^{-1}\|P B(g)B(g)^\dagger P\|
        \le(h/\lambda)\max_{j\ {\rm words}}g_j^2 .
$$

This calculation does not assume disjointness survives
multiplication by $W$. Since each $R_j$ maps to just
one block,

$$
 \sum_{j\ {\rm words}} R_j^\dagger X X^\dagger R_j
  \le(h/\lambda)\max_{j\ {\rm words}}g_j^2\, W H W .
$$

The mean of the maximum is at most $C\log(2V)$ by (2)
on the diagonal matrix of the $M$ Gaussians. Thus (2)–(3)
and scalar Cauchy give

$$
          \mathbb E\|X^\dagger X-W H W\|
             \le C\sqrt{h/\lambda}\log(2V)\le C .                    \tag{4}
$$

Consequently with probability at least $1/2$,
$X^\dagger X\le C_1^2 1$ for a deterministic $C_1$.
Conjugate by $W^{-1}$ and test on $F$.
Simultaneously for all those $F$,

$$
       \|B(g)F^{1/2}\|_{\rm HS}
           \le C_1\sqrt{\operatorname{Tr}(FH)}+C_1\sqrt{K\lambda}
                                                                         \tag{5}
$$

on this Gaussian event.

## 3. Returning to the original probability

Let $f(z)$ be the supremum inside (1) at input $z$
with $C_1$ from (5) in place of $C_0$.
It is convex and nonnegative. In the Hilbert–Schmidt
product all $T_j$ are orthogonal. For different output
blocks this is immediate, and for the same block it
follows by taking the trace in the hypothesis.
Thus for real $z,z'$,

$$
 |f(z)-f(z')|\le\|B(z-z')\|_{\rm HS}
                       \le\sqrt{12}\,\|z-z'\|_2 .
$$

Here the last norm is Euclidean. By the Gaussian rotation
calculation cited in §1, at either sign of real $t$,

$$
             \mathbb E e^{t(f(g)-\mathbb E f(g))}\le e^{C t^2}.
$$

Its lower tail and (5) give
$\mathbb E f(g)\le C_1\sqrt{K\lambda}+C$.
For independent fair signs $\epsilon$, the Gaussian
conditional mean given its signs is $\sqrt{2/\pi}\,\epsilon$.
Use conditional Jensen on $\exp(t f)$ with $t>0$.
For $a=\sqrt{\pi/2}$ this gives for $u\ge1$

$$
 \Pr_{\rm fair}\!\left(
    \sup_F[\|B(\epsilon)F^{1/2}\|_{\rm HS}
              -a C_1\sqrt{\operatorname{Tr}(FH)}]
             > C(\sqrt{K\lambda}+\sqrt u)\right)\le e^{-u}.
$$

Indeed the supremum here is $a f(\epsilon/a)$.
This rescaling of the penalty is needed even though
$B$ is linear. The resulting absolute coefficient
$a C_1$ is the constant called $C_0$ in (1).

Use the auxiliary signs of conditional means $G_j$
and apply centered estimate (5) to this exterior-dependent
event. With $u=C'(k_0+y)$ for sufficiently large $C'$
and $y\ge0$, its probability is at most $e^{-y}+e^{-Vs}$.
The supremum at sign inputs is bounded by $\sqrt{12M}$
by orthogonality. Thus the $L^q$ cost from the second
tail is at most $\sqrt{12M}\,e^{-Vs/q}\le C\sqrt q$
since $M\le Vs$. Integrating the first tail costs
$C(\sqrt{K\lambda}+\sqrt{k_0+q})$ by the integer
factorial bound on the exponential moments of order
$\lceil q/2\rceil$. All suprema are measurable by
continuity in the compact set of tests. Conditional Jensen
on the nonnegative convex supremum returns to $G$,
proving (1).

[Exact checks](check_overlap_rectangular_words_dec13.py)
test the two variance sums, the role of the unscaled
block condition, the rotation and the conditional sign
comparison. No independence is asserted for the original
gauge words. The pressure cost in the many-line input
remains present in $k_0$.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
