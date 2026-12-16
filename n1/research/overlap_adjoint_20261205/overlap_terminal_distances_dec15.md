# The shortest pair distance controls every physical Gram volume

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18
at D01, D02 and E11. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
15 December 2026, Los Angeles. Input main
**8609bef29759ff6a5b72832e53b27aed12bca160**.

## 1. A bound that vanishes on every coincidence

Use the [transported physical average](separation_moment_physical_source.md)
**a34fe8964a5e2ba9e52cfbdc2a5ccd330cc7bc30**
and [the existing two-position comparison (4)](separated_exact_kernel.md)
**264350192687f81c9174a643d2170d17ba06767e**.
The earlier bound uses one marginal pair at exponent
$4n$ for $n$ quaternionic lines. Here we keep all $n$
positions, remove every collision simultaneously and
use exponent eight on the shortest distance.

On $V=N^4$ sites with $N=32b$, $b=3^j$, $j\ge1$, let
$Q_b$ transport all spin and adjoint color coordinates
unitarily to the terminal cell frames and sum within each
cell with coefficient $b^{-2}$. Let $E$ be any isometric
inclusion of a paired subspace of quaternionic dimension
$n\ge2$. Write $P_x$ for the site projection,
$A_x=E^*P_x E$ and $\tau=\operatorname{Tr}_{\mathbb C}/2$
on this subspace. For a positive quaternionic Hermitian
matrix write $\det_{\mathbb H}$ for the product of its
eigenvalues counted once per quaternionic line, the
nonnegative square root of its complex determinant.

As in [the position law §§2–4](overlap_chiral_positions_dec15.md)
**c480bc750f47d20342d9b38fca2e3aedcc6e1d87**,
the polynomial $\det_{\mathbb H}(\sum_{x\ {\rm sites}}z_x A_x)$
gives the joint probabilities of the site counts as
its coefficients. It is evaluated first at positive
strengths $z_x$. Order the positions uniformly given
the counts, writing $X_1,\ldots,X_n$ for their physical
coordinates. The expectation $\mathbb E_E$ below is
in this **original** law. For each pair let

$$
 q_{ij}=\sum_{\ell\ {\rm axes}}
          (2-2\cos(2\pi(X_i-X_j)_\ell)),\qquad
 \delta=\min_{i<j}q_{ij} .
$$

Then for a constant depending only on $n$ and the fixed
terminal geometry,

$$
 \boxed{\displaystyle
 \max_x\tau A_x\le1\quad\Longrightarrow\quad
 \det_{\mathbb H}(E^*Q_b^*Q_bE)
       \le C_n\mathbb E_E\min(1,\delta^4) .}                         \tag{1}
$$

In fact one can replace the minimum in (1) by the smaller
quantity

$$
 \Psi_n(X)=\min_{\substack{\theta_{ij}=\theta_{ji}\ge0\ (i\ne j)\\
           \sum_{j\ne i\ {\rm labels}}\theta_{ij}\le4\ {\rm for\ each}\ i}}
                        \prod_{i<j} q_{ij}^{\theta_{ij}} .            \tag{2}
$$

Set $\Psi_n=0$ at repetitions. Else the minimum is over
a compact set with continuous objective. Selecting no
edge or a single edge of weight four gives
$\Psi_n\le\min(1,\delta^4)$ and ensures continuity also
at collisions. Selecting all edges with weight $4/(n-1)$
gives another bound $\Psi_n\le(\prod_{i<j}q_{ij})^{4/(n-1)}$.
One may also select disjoint pairs of weight four.
The minimum can depend on the tuple.

## 2. Choice and removal of auxiliary site weights

Omit sites with $A_x=0$ and choose positive $h_x$ on the
remaining sites with $\sum_{x\ {\rm sites}}h_x=V$.
For $B=\sum_{x\ {\rm sites}} A_x/h_x$ one has

$$
       E^*Q_b^*Q_b E\le (V/b^4)B=32^4 B .                            \tag{3}
$$

Indeed for a column $u$ the norm of $Q_b E u$ is at
most $b^{-2}\sum_{x\ {\rm sites}}\|(Eu)(x)\|$ by
unitarity. Weighted Cauchy–Schwarz proves (3) on squaring.

Minimize $\det_{\mathbb H} B$ over the stated simplex.
It has an interior minimizer since $B\ge1/V$ in operator
order, while a vanishing weight at a retained site makes
its largest eigenvalue diverge. At a minimizer use the
new paired isometry $\widetilde E$ with site blocks
$h_x^{-1/2}P_x E B^{-1/2}$ and zero on omitted sites.
Its site compressions are
$\widetilde A_x=B^{-1/2}A_x B^{-1/2}/h_x$. Differentiation
of half the complex log determinant gives

$$
 \partial_{h_x}\log\det_{\mathbb H}B
 =-\frac{\tau\widetilde A_x}{h_x},\qquad
             \tau\widetilde A_x=\frac{n h_x}{V}.                     \tag{4}
$$

The derivatives agree on the simplex by stationarity
and the traces sum to $n$. In particular the new
one-position probabilities are $h_x/V$. Take a site
with maximal $h_x$. Since $B\ge1/\max_y h_y$, its new
trace is at most its original trace. By (4) this is a
maximal new trace. Hence **all** new traces are at
most one.

The [distinct cells bound (2)](overlap_distinct_sites_dec15.md)
**b32234ecea10049d93de219db08070f7c940e07b**
at **93da907258df042776b5be09364ccbf1cde8d337**
applies to this paired frame with cells the individual
sites. Its proof uses only the stable determinant
polynomial and the means at most one. Thus under
$\widetilde E$ all positions are distinct with
probability at least $e^{-n}$. For each tuple let $x_i$
be the site at position $X_i$. Determinant congruence
and coefficient comparison give for every test $F$

$$
 \mathbb E_E F
    =\det_{\mathbb H} B\;
       \mathbb E_{\widetilde E}
         \left[F\prod_{i=1}^n h_{x_i}\right] .                       \tag{5}
$$

Indeed the new count polynomial is the old one
evaluated at $z_x/h_x$ divided by $\det_{\mathbb H}B$.
The same uniform ordering is used on both sides.

## 3. The four-dimensional count

Use $a=e^{-n}/(12n^2)$. In the new law the probability
of some $h_{x_i}<a$ is at most $na$, by the marginal
and the number of sites. For two specified labels their
joint law is bounded by $n/(n-1)$ times the product
of these marginals, by the position law's two-label
identity and $\tau(\widetilde A_x\widetilde A_y)\ge0$.

For two independent draws with probabilities $h_x/V$
the chance of **distinct** sites $x,y$ with
$h_x h_y q_{xy}^4<a^2$ is at most $10a$, where
$q_{xy}$ is the squared chord between the sites.
To prove this first fix $x$ and count $y$ with
$h_y\le h_x$. For an integer $j\ge0$ consider

$$
  2^{-j-1}h_x<h_y\le2^{-j}h_x,\qquad
  \sqrt{q_{xy}}< R,\qquad R^4=\frac{a\,2^{(j+1)/2}}{h_x}.
$$

The product inequality implies this chord restriction
in that weight interval. There are at most $V R^4$
distinct neighbors within chord $R$. Indeed for
$NR\le4$ there are none. Otherwise each circle
displacement is less than $R/4$ and the number is at
most $(1+NR/2)^4\le(NR)^4$. Thus the marginal mass
in this interval is at most
$R^4 2^{-j}h_x=a\,2^{(1-j)/2}$. The sum over all
$j\ge0$ is $(2+2\sqrt2)a<5a$. Average over $x$ and
use both orientations. This proves the bound.

The probability under $\widetilde E$ that all positions
are distinct and satisfy simultaneously

$$
          h_{x_i}\ge a,\qquad h_{x_i}h_{x_j}q_{ij}^4\ge a^2
                       \quad(i<j)
$$

is therefore at least
$e^{-n}-na-10a\binom n2 n/(n-1)\ge e^{-n}/2$.
On this event raise each pair inequality to
$\theta_{ij}/4$ and multiply. For every label $i$
use $h_{x_i}\ge a$ for the remaining exponent
$1-\sum_{j\ne i\ {\rm labels}}\theta_{ij}/4$.
It follows that $\Psi_n\prod_{i=1}^n h_{x_i}\ge a^n$.
Equation (5) now gives the sharpened form of (1),

$$
 \det_{\mathbb H}(E^*Q_b^*Q_b E)
 \le 32^{4n}\det_{\mathbb H}B
 \le 2e^n(32^4/a)^n\mathbb E_E\Psi_n .                              \tag{6}
$$

No independence of the actual positions or comparison
between different gauge fields is used.

## 4. The exponent on general paired planes

The eighth power of the shortest chord in (1) cannot
be increased on this class even with the trace restriction.
For any fixed $2\le n\le6\cdot32^4$ choose $n$ orthogonal
terminal quaternionic coordinate lines, the first two in
one cell. Use the identity gauge field and transport each
line back within its cell. For the first two use disjoint
sets of sixteen sites each in a fixed cube of side four
in that cell, for $b\ge9$. On each such set use constant
amplitude $1/4$. For every other line use the full cell
with amplitude $b^{-2}$. All columns are orthogonal
also sitewise, because lines in a common cell are
orthogonal. Their site traces sum at each site to at
most $1/16+6/b^4<1$.

Each of the first two physical Gram eigenvalues is
$16/b^4$, and all others are one. The count polynomial
factors into the product of the single-line generating
functions. Every sampled tuple contains a point in
each of the two fixed sets, so
$\sqrt\delta\le12\pi/N$ by their cube diameter. For
any exponent $s>8$, the left side of (1) is $256/b^8$
while $\mathbb E_E\delta^{s/2}\le(12\pi/N)^s$.
Consequently no cutoff-independent constant works at
that exponent on general planes. No claim of optimality
on exact overlap eigenvectors follows.

[Exact checks](check_overlap_terminal_distances_dec15.py)
test stationarity, reweighting, the four-dimensional
count, simultaneous edge powers and the concentrated
planes.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
