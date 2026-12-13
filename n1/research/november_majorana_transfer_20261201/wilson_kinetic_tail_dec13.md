# Wilson kinetic tails below the coupling scale on every torus

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D02 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**b3dac2a6c3e748c02bf2d9060ae0e1ae5aaeeb51**.

## 1. Small eigenvalue counting

Use the [directional estimate (1)–(2)](wilson_directional_density_dec13.md)
**b574f516b343ed9c6510fe7e71ab0f5848de77fd**. Keep its entire class of
polynomial norm weights, including any fixed undivided
source array in the coordinate basis. Write $D_\beta$ for
(1) there. Work on an $N^4$ torus, $N\ge2$, $V=N^4$,
and denote by $K$ the full zero-mass Hermitian part of
$D_W$, the half sum of the eight-neighbor covariant
edge squares with each undirected bond counted once
using its positive orientation. Include spin multiplicity.
Use periodic gauge links and any unitary scalar spin seam
phases for this estimate. The physical choice has only
antiperiodic time. Write $\lambda_{\min}(K)$ for the least
eigenvalue, and count eigenvalues with multiplicity.

For $0<\epsilon\le\epsilon_0=2^{-24}/D_\beta$, set
$R=\min(N,\lfloor1/(32\sqrt\epsilon)\rfloor)$. Then

$$
 \boxed{\begin{aligned}
 \frac{\mathbb E\#\{\lambda(K)\le\epsilon\}}{12V}
    &\le (2^{23} D_\beta\epsilon)^{R^4/16},\\
 \Pr(\lambda_{\min}(K)\le\epsilon)
    &\le (V/R^4)(2^{23}D_\beta\epsilon)^{R^4/16}.
 \end{aligned}}                                                        \tag{1}
$$

The same estimates hold with singular values of $D_W(m)$,
$m\ge0$, in place of the eigenvalues of $K$. Indeed on
the span of the first $j$ right singular vectors in increasing
order the real part of the form is at most the $j$-th
singular value times the norm squared, and dominates $K$.

Partition each axis into intervals of $R$ through $2R$
sites by absorbing the remainder, starting just after the
seam. This is possible with $R\ge2$ and includes $R=N$.
Only edges between successive sites inside these intervals
are used for lower bounds. All other squares remain
nonnegative. A rectangular box $B$ of $n_B$ sites then
contains

$$
     M=\prod_{\mu\ {\rm axes}}\lfloor L_\mu/2\rfloor
              \ge n_B/81
$$

disjoint side-two vertex cubes, for its side lengths
$L_\mu$. Call such a cube bad if $\lambda_2\le64\epsilon$.

If the bottom of the internal form of $B$ is at most
$\epsilon$, take a corresponding vector $v$ with squared
norm $n_B$ and put $h(x)=|v(x)|$ in the spin-color norm.
With $\bar h$ its mean on $B$, the scalar bound in
[residual boxes §2](wilson_residual_boxes_dec13.md)
**ad298f044deb59396fd87f373906ca20657f378a**
gives

$$
 \|h-1\|_2^2\le2\|h-\bar h\|_2^2
  \le 8R^2\sum_{(x,y)\ {\rm internal\ edges}}|h(x)-h(y)|^2
  \le16R^2\epsilon n_B\le n_B/64 .
$$

The middle inequality also follows by telescoping along
each line, applying Cauchy–Schwarz and summing the four
orthogonal successive averaging losses. The last edge
estimate is the reverse triangle inequality after unitary
transport. If at least half the cubes are good, they cover
at least $8n_B/81>n_B/16$ sites. Hence the norm of $v$
on them exceeds $(1/4-1/8)\sqrt{n_B}$. Their individual
forms, repeated on every spin and extended to complex
vectors, contribute in total more than $\epsilon n_B$.
This contradicts the choice of $v$.

Each bad cube costs at most $(2^{22}D_\beta\epsilon)^{16}$
conditionally on all other links by the directional
estimate. The events use disjoint internal link lists.
Successive conditioning and the subset union bound give,
uniformly in the exterior of $B$,

$$
 \Pr\{\text{internal minimum of }B\le\epsilon\}
   \le 2^M(2^{22}D_\beta\epsilon)^{8M}
   \le(2^{23}D_\beta\epsilon)^{n_B/16}.
$$

The direct sum of internal forms is at most $K$.
The eigenvalue count of that sum costs at most $12 n_B$
per indicated box and zero elsewhere. Sum the expectations,
or sum the probabilities over at most $V/R^4$ boxes, to
obtain (1). These comparisons concern the physical
matrix before integration. No links are fixed in its action.

## 2. Orders growing with the cutoff

Write $R_0$ for $R$ at $\epsilon_0$ and $s=R_0^4/16$.
For every $0<k<s$ the inverse moment of the minimum is
bounded by

$$
 \boxed{\displaystyle
 \mathbb E\,\lambda_{\min}(K)^{-k}
 \le \epsilon_0^{-k}\left[1+
 \frac{V}{R_0^4}\,2^{-s}\frac{k}{s-k}\right].}                         \tag{2}
$$

For the expectation of $\operatorname{Tr}(K^{-k})/(12V)$
the same bound holds with $1$ in place of $V/R_0^4$.
The part of this normalized trace from eigenvalues at most
$\epsilon_0$ alone costs at most
$\epsilon_0^{-k}2^{-s}s/(s-k)$.
Indeed (1) has power at least $s$ with base
$\epsilon/(2\epsilon_0)$. Integrate from zero to
$\epsilon_0$ against $k\epsilon^{-k-1}d\epsilon$, keeping
the boundary term at $\epsilon_0$ for the low part.
Both statements include the full singular-value analogues
for $m\ge0$.

On $\beta/\log N$ in a compact positive interval, $s$ is
between fixed positive multiples of $\beta^2$ eventually.
Thus for $1\le k\le s/2$ the operator inverse costs at most
$(C\beta)^k$ in expectation of its $k$-th power, while
the probability of any kinetic violation at $\epsilon_0$
is at most $e^{-c\beta^2}$. Here and below $c,C$ are
positive and independent of the cutoff. The displayed
order range follows from $s$, even though the exponent
in (1) grows further at smaller thresholds.

For example, on the original nonnegative mass probability
and at any degree $2k$ with $1\le k\le s/2$, the normalized
integral of the absolute undivided Majorana coefficient
on $2k$ arbitrary rows of Euclidean lengths at most
$r_1,\ldots,r_{2k}$ is bounded by

$$
                 (C\beta)^k\prod_{i=1}^{2k}r_i .                     \tag{3}
$$

This holds also with the supremum over the allowed lists
inside the gauge integral. Use the [ordered coefficient
formula §1](wilson_exterior_edge_dec13.md)
**f3d78af4382a42ef9dcbe48d0dbc83b989024a2d**.
On unit rows the squared Pfaffian is the determinant
of the compression by the row matrix and its transpose.
The two exterior volumes of the rows are each at most
one by Gram's inequality, so the square root costs at
most $\|D_W(m)^{-1}\|^k$. Multiply back the row lengths.
The singular set has Haar measure zero by (1) with
$p=1$, including at mass zero. The original undivided
polynomial defines the value everywhere. For the negative
mass absolute vacuum or absolute minors, (1)–(2) for
$K$ still hold. They do not supply the signed normalization
or the Dirac inverse there. The stronger signed result in
[exterior restoration (1)](wilson_defect_exterior_dec13.md)
**0c714bb29691da2bb622e73988fe60d271efcd0e**
uses a residual involving $D_W(0)$ in addition to $K$.

[Exact checks](check_wilson_kinetic_tail_dec13.py)
cover finite tilings, averaging, exponents and the
integrated thresholds.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
