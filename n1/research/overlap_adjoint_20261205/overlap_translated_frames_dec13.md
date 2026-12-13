# The norm of the original overlap block projection averaged over fine translations

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, derivation
and diagnostics. 12 December 2026, Los Angeles.
Input main **8841cf324f9c797b953dd56893a973d2abd99705**.
[Exact blocking §§1–3](uv20_exact_blocking.md)
**f1c9be16f985bef85869c7c86f04981537aa3ca4**.
[Many-line estimate (1)](many_line_cancellation_dec12.md)
**9d13ac721afe9b4e173afa9430683a304a91c39b** and
[coefficient laws (1), (7)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/f1bdb3b2c080a8cce7deff7c4cdb87c084bf6128/n1/research/overlap_adjoint_20261205/overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**.

## 1. One operator for the whole fine space

Use the original adjoint thermal half overlap, $\beta/\log N$
in a compact positive interval, $N=32\cdot3^i$, $V=N^4$.
Take any ternary width $b=3^h$, $0\le h\le i$, and write
$n=N/b$. With $Q_{b,x}$ the actual transported coisometry
at fine origin $x$, let

$$
 P_{b,x}=Q_{b,x}^T Q_{b,x},\qquad
 \overline P_b=\frac1V\sum_{x\ {\rm fine\ origins}}P_{b,x},
 \qquad r_b=\left\lceil\frac{V\beta^{-1/220}}b\right\rceil .
$$

Each $P_{b,x}$ is an orthogonal projection on the **same**
fine space of $12V$ coordinates. Their average is a positive
contraction. Translate the hierarchical paths with
their cells, putting the thermal sign on crossings of the
fixed time seam. Equivalently translate the seam with the
grid and conjugate back by the prescribed site signs.
Signs on output roots cancel in $P_{b,x}$.

Use any of the following positive laws, always with all
original links and the unaltered collar.

* The physical gauge marginal at $0\le m\le1$.
* The homogeneous mass-coefficient law $\mathbb P^{(j)}$
  for every integer $0\le j\le j_{\rm f}(1/2)$ of the
  coefficient proof.
* The original massless terminal top divided by its own
  integral, with its source origin held fixed, as in
  [the terminal comparison §2](full_terminal_haar_dec12.md)
  **e3c12f78d3b3c29bb815af8a47605907b6b4899a**.

Write $\|T\|_{L^r}=(\mathbb E\|T\|_{\rm op}^r)^{1/r}$
for the moment of the operator norm. Uniformly in these
laws, widths and all sufficiently large $N$,

$$
 \boxed{\displaystyle
        \|\overline P_b\|_{L^{r_b}}
              \le C n^2\beta^{-1/440}\log\beta .}                    \tag{1}
$$

Thus a single event controls the fraction of squared norm
retained on average over origins for **all** fine unit
vectors, even if they depend arbitrarily on the field.
The operator norm is taken after averaging projections,
before taking the gauge expectation. Averaging the norms
of the separate projections would give one.

All three laws have the centered-product bound
$\exp(C V\beta^{-221/220}-c q L/\beta)$ for $q$ separately
Haar-centered products with $L\ge C\beta$ selected links
each under the stated many-line hypotheses. No translation
invariance of the law is used in (1).

## 2. Off-diagonal child blocks and a selected word

It suffices to prove, for $b=3\ell$ with
$n^2\beta^{-1/440}\log\beta<1$,

$$
 \left\|\overline P_b-3^{-4}\overline P_\ell\right\|_{L^{r_b}}
                          \le C n^2\beta^{-1/440}\log\beta .          \tag{2}
$$

In this range $n\le\beta^{1/880}$, so $\ell$ dominates all
fixed powers of $\beta$. In each parent $X$, let $Y,Z$
denote distinct offsets in $\{0,1,2\}^4$ in units of $\ell$.
Write $Q_Y,Q_Z$ for the corresponding twelve-row maps
at width $\ell$ for this parent and origin. The upper
step has coefficient $1/9$ per child and orthogonal
transport $g_Y$ from each child root to its parent root.
The diagonal terms of $P_{b,x}$ over all cells are
exactly $3^{-4}P_{\ell,x}$. The remaining terms, apart
from the common $3^{-4}$, are

$$
                        Q_Y^T g_Y^T g_Z Q_Z .                        \tag{3}
$$

There are just $81\cdot80$ choices of ordered offsets.
Fix one choice, interchanging the two and taking the
transpose if necessary, so $Y_\mu<Z_\mu$ on a chosen
axis $\mu$. In the upper path to $Z$ designate the
positive length-$\ell$ edge in direction $\mu$ starting
at longitudinal child coordinate $Y_\mu$. It occurs
exactly once by coordinatewise monotonicity. No such
edge occurs in the upper path to $Y$. Its fundamental
product is the word for this parent. Its adjoint matrix,
or the transpose of that matrix, occurs once in (3).
Its normalized Haar integral is zero since there is
no invariant adjoint vector.

Fix a base origin and take the set of $p=(\ell/3)^3$
additional fine shifts with zero $\mu$ component and
every transverse component in $\{0,3,\ldots,\ell-3\}$.
Index these shifts by $x$ for the rest of §§2–4.
In every designated word of every parent and shift
select its last $L$ links. Distinct shifts put the
selected lines at distance at least three in at least
one transverse coordinate modulo $\ell$. At one shift,
different parents use disjoint segments, on the same
line or on lines separated by at least $\ell$.
No selected links share a plaquette. The upper paths
use lines through child grid points. Therefore each
selected link occurs only in its designated word
among the upper paths in this fixed choice of offsets.
This uses the spacing of the transverse shifts and
the disjoint parent interiors.

To control the two lower paths write $z_\mu$ for the
fine longitudinal displacement from the root of child
$Y$ and put $g=\ell-1-z_\mu$. Restrict the input
columns of $Q_Y$ to $g\ge L$ in a term of the expansion.
No surviving path uses a selected link: the last $L$
possible longitudinal link starts are avoided for
**all** shifts, since the longitudinal grids coincide.
The other child $Z$ is strictly later in that coordinate
and stays in its own interval. This argument works
cyclically, including at a cell crossing the seam.
It does not require $Y$ to be the starting child of
the designated word in the transverse coordinates.

## 3. A matrix moment for the transverse translations

Use an interval of gaps $L\le g<\min(2L,\ell)$.
Write $S_x$ for the sum of (3) over the $n^4$ parents
at shift $x$ with this restriction on $Q_Y$. Divide
$S_x$ temporarily by $\sqrt{L/\ell}$ and call the
result $T_x$. Each parent summand has norm at most one.
Indeed a charge row has coefficient $\ell^{-2}$ times
an orthogonal matrix at each site, and the restricted
row map times its transpose is at most $(L/\ell)1$.
Different parents have disjoint input and output
supports, so $\|T_x\|_{\rm op}\le1$. Each summand is
linear in the entries of the adjoint of its designated
word, with coefficients measurable in the common
exterior of **all** selected links.

For $\ell\beta^{-1/220}\le L\le\ell$ we claim

$$
 \left\|\frac1p\sum_{x\ {\rm shifts}} T_x\right\|_{L^{r_b}}
       \le C n^2\sqrt{\frac{\ell}{L}
                                \beta^{-1/220}\log\beta}.             \tag{4}
$$

Take integers
$k_0=\lceil A V\beta^{-1/220}/L\rceil$ and
$q=\lceil k_0\log\beta\rceil$, with fixed sufficiently
large $A$. Then $2q\ge r_b$ and

$$
      c\beta^{-1/220}\le \frac{2q}{p}
            \le C n^4\frac{\ell}{L}\beta^{-1/220}\log\beta .          \tag{5}
$$

For $2q\ge p$ use the trivial norm bound. Otherwise
expand the trace of the $q$th power of the averaged
matrix times its adjoint. This dominates its operator
norm to power $2q$. It averages over length-$2q$ ordered
tuples of shifts, with alternating matrix and adjoint.
For each tuple expand the parent sums. A nonzero
product requires consecutive parent supports to meet.
Once one parent is fixed, a next translated grid has
at most $2^4$ cells meeting it. Consequently at most
$n^4 16^{2q}$ parent tuples are needed. Each trace
is bounded by $12V$.

If at least $k_0$ slots have a shift occurring exactly
once, there are at least $k_0$ designated words each
occurring just once. At fixed remaining links the
normalized trace of this product is centered in
**each** of these words. Indeed it is linear in its
single adjoint matrix or transpose and bounded by one
even for arbitrary fundamental word arguments.
For repeated shifts keep their selected links among
the exterior arguments of this application. The
many-line estimate gives, after division by $12V$,

$$
      \exp(C V\beta^{-221/220}-c k_0 L/\beta)
                          \le \exp(-c' k_0 L/\beta).
$$

In the other tuples at least $q-k_0/2$ slots repeat
an earlier shift. To see this, each nonsingleton class
of size $h$ gives $h-1\ge h/2$ repeats. In a uniform
tuple sampled with replacement the conditional chance
of a repeat at any given step is at most $2q/p$.
A union bound over sets of repeat positions gives
the following total bound on the moment:

$$
 12V n^4 16^{2q}
 \left[e^{-c' k_0 L/\beta}
        +2^{2q}(2q/p)^{q-k_0/2}\right].                              \tag{6}
$$

After the $2q$th root the dimension factor
$(12V n^4)^{1/(2q)}$ is bounded since
$q\ge c N^3\beta^{-1/220}$.
The exponential term is at most
$e^{-c'' L/(\beta\log\beta)}$ up to that constant.
This is smaller than $\sqrt{2q/p}$ for large $N$.
The other term costs at most $C\sqrt{2q/p}$ because
$k_0/q\le1/\log\beta$ and
$\log(p/(2q))\le C\log\beta$ by (5).
Monotonicity of probability norms proves (4).

## 4. Restoring every column and iterating

Start with $L_0=\lceil\ell\beta^{-1/220}\rceil$.
The omitted interval $0\le g<L_0$ gives operator
norm at most $\sqrt{L_0/\ell}$ for every shift,
with the same disjoint parent argument. Use (4) on
each $L=2^h L_0<\ell$, $h$ a nonnegative integer,
restoring the factor $\sqrt{L/\ell}$. Each averaged
term now costs at most
$C n^2\beta^{-1/440}\sqrt{\log\beta}$ in $L^{r_b}$.
There are at most $C\log\beta$ intervals.

The output spaces for different intervals are
orthogonal even after the transverse average.
Their longitudinal coordinates modulo $b$ lie in
disjoint sets, fixed by the offset $Y_\mu$, gap
interval and base origin. Thus the squared operator
norm of their sum is at most the sum of the squared
operator norms, by applying them to any unit column.
The triangle inequality in $L^{r_b/2}$ gives cost
$C n^2\beta^{-1/440}\log\beta$ in $L^{r_b}$ for all
gaps together. Every column has now been restored.
Average also over all base origins. For each transverse
shift this gives exactly the full origin average.
The triangle inequality and the fixed count of
ordered offsets prove (2).

Iterate (2) with successive widths $b/3^a$ and
periods $3^a n$. The available moment order increases
as the width decreases. Stop at the first period
with $(3^a n)^2\beta^{-1/440}\log\beta\ge1$,
which occurs by width one. The terminal norm is at
most one. At depth $a$ the error after multiplication
by $3^{-4a}$ is at most
$C\,3^{-2a} n^2\beta^{-1/440}\log\beta$,
also bounding the terminal term at the stopping depth.
This geometric sum proves (1).

## 5. What the matrix norm controls

For any field-dependent positive matrix $A$ of trace
at most one on the fine space,

$$
 \frac1V\sum_{x\ {\rm fine\ origins}}\operatorname{Tr}(A P_{b,x})
                \le\|\overline P_b\|_{\rm op} .                     \tag{7}
$$

This is simultaneous at each field. In particular
the probability that some such average exceeds
$e C n^2\beta^{-1/440}\log\beta$ is at most
$e^{-r_b}$ by (1) and Markov's inequality. Under a
translation-invariant law and for a matrix transforming
by conjugation under the same signed translations as
$D$, all expectations on the left coincide. The estimate
then holds in expectation at a specified origin.
Even conditioning on a translation-invariant event of
probability at least $e^{-r_b}$ costs at most an
additional factor $e$, by Hölder. Under a pinned top
law (7) controls only the origin average. Taking
$A$ to depend on the tested origin separately in
each term of (7) would invalidate the argument.

[Exact checks](check_overlap_translated_frames_dec13.py)
cover the hierarchy, transverse separation, gap
partition, common exterior, collision count and powers.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
