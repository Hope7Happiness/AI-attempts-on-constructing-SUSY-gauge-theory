# Local exponential moments for the signed Wilson commutators

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
16 December 2026, UTC. Input main
**663477021a165941173251130af3282fbbb93757**.

## 1. The list estimate

Keep the periodic $SU(2)$ gauge links with product
probability Haar $dU$, inverse coupling $\beta=4/g^2$,
side $N$, volume $V=N^4$ and fundamental plaquette
deficit $E_f=1-\operatorname{tr}_{\mathbf 2} U_f/2$.
The pure law $\mathbb P_{\rm g}$ has density
$\exp(-\beta\sum_{f\ {\rm faces}}E_f)/Z_{\rm g}$
against $dU$. This result concerns that law before
the signed Majorana comparison.

Use [the Wilson remainder (3)–(5)](../joint65_20261211/averaged_curvature_count_dec12.md)
**4c5a5a08ba7912aea4124441828933f82f5d63ab**.
In [November Gap, WilsonFrame, self_inc, lap_pair_err and cross_bound](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L216)
**db71bd3e8cf38dc64154e75552717e434acbc64d**
the unitary shifts commute with the spin matrices.
Keep the actual twelve spin and adjoint color
coordinates, real seams and their unitary phase
interpolations. With $H_m=\mathrm{chir}\,D_W(m)$,
$K=\operatorname{Re}D_W(0)$ and $\mathcal K$ the
sum of the pair remainders there,

$$
        H_m^2\ge m^2 1+2(1+m)K+\mathcal K .
$$

We shall test $\mathcal K$ before replacing the
individual commutators by their norms.

Take $\ell=1+\log\beta$. For large $\beta$ use the
largest power $H$ of two at most $\beta^{1/12}$,
$2H\mid N$. Take any positive integer
$s$ with $32s\mid H$. Consider a list of $j$ lifted
rectangles $Q$ with $s$ through $8s$ sites per axis,
each site in at most $b_0$ rectangles, counting
repetitions. For each $Q$ write $v_Q$ for its
site count, $E_Q$ for the sum of its internal face
deficits. In $\mathcal K_Q$ use any fixed sublist
of path differences from $\mathcal K$ with both
paths inside $Q$. Count an original occurrence at
most once. One may take the Hermitian part after
selection. Include reflected copies with reversed
links and reflected frame. Each term interchanges
two steps around one elementary face, with at most
one further common step. Backtracks count in testing
support.

Remove the flat seam by site phases on $Q$, fix its
increasing-coordinate tree and let $\overline{\mathcal K}_Q$
be the compression onto constant columns in this
frame, embedding each column with factor $v_Q^{-1/2}$.
The squared Hilbert–Schmidt norm is independent of
the root frame and seam. For sufficiently large fixed
$A_0$ let

$$
     Y_Q=v_Q\|\overline{\mathcal K}_Q\|_{\rm HS}^2
                    + E_Q\mathbf1_{\{\beta E_Q>A_0 v_Q\}} .
$$

There are positive constants $c,C$ independent of
the rectangles, $s,\beta,N$ and the list length
such that

$$
 \boxed{\displaystyle
 \log \mathbb E_{\rm g}\exp\left(
      c\beta\sum_{Q\ {\rm listed}}Y_Q\right)
                  \le Cj(1+s^4\ell/H).}                              \tag{1}
$$

Constants may depend on $b_0$ and $A_0$. In particular
the entropy per rectangle in (1) can stay bounded
while $s$ tends to infinity. A comparison using only
charts of side $s$ would give an error of order
$s^3\ell$ per rectangle.

## 2. Repetition inside a larger open chart

First use only the compressed term of $Y_Q$. Tile by
closed cells of $D=32s$ bonds per axis. In each axis
choose one of the two grid offsets $0,D/2$ so that
the projection of a given $Q$ is strictly inside one
interval. Indeed two grid points from the different
offsets are at least $D/2$ apart. Assign each rectangle
to one of these sixteen grids. For one grid the
number assigned to any one cell is at most
$b_0 D^4/s^4$, by counting interior sites with
multiplicity. Split into that many lists with at
most one mark in each cell.

Within a list use [pure reflection as in energy boxes (6)](wilson_energy_boxes_dec15.md)
**b1bcef7376f87e88649e32644270481923556a33**
and [trace Hölder (5)](../joint65_20261211/wilson_thermal_tails_dec12.md)
**bdd92061d8a44a6f38bc55222cb440319b45cd2e**.
There are $N/D$ slabs in each axis, an even integer
since $D$ divides $H$ and $2H$ divides $N$.
Slab multiplication and the
Schatten inequality with exponent $N/D$ in each
direction bound the marked expectation by the product
of fully repeated expectations to power $D^4/V$,
one per initially marked cell. Unmarked cells give
one. The reflected functions are exponentials of
the same squared norms on reflected path lists.
Each cell has its own gauge variables, with only
the usual common boundary links.

For one such repeated array partition the sites
into cubes of $H$ consecutive sites, starting at
grid planes and using the left endpoints. Every
mark lies inside one such open cube. There are
$k=(H/D)^4$ marks in each cube and their supports
are disjoint. We compare the entire array to
the pure partition only after this repetition.

## 3. Simultaneous compression in one chart

Write $E_{\rm box}$ for the internal energy of an
$H$-cube, $X$ for the off-tree logarithms there
with tree values zero, $BX$ for the internal linear
curl. Use the increasing tree, the fundamental
operator norm on the algebra and the open mass

$$
 G=\int e^{-\beta\|BX\|_2^2/2}
      \prod_{e\ {\rm off\ tree}}\frac{d^3X_e}{2\pi^2}.
$$

By [open charts (2)–(4)](../joint65_20261211/creutz_response_dec12.md)
**a9e8d13e15d12ecf0e5cbad2e574240345787795**,
with the Wilson collar quotient identically one,

$$
 Z_{\rm g}\ge G^{V/H^4}\exp(-CV\ell/H).
$$

Indeed its proof allows this partition since
$\beta^{1/12}/2<H\le\beta^{1/12}$, uses at most
$CH^3$ boundary coordinates per box and no special
period after the partition. The covariance bound
$CH/\beta$ for each log coordinate and the penalty
$\beta^3/2$ times the boundary squared norm give
the lower comparison at log cost $CH^3\ell$ per
box including the crossing Haar balls. Gauge fixing
within the boxes preserves product Haar on remaining
links.

For the upper integral note that everywhere

$$
 v_Q\|\overline{\mathcal K}_Q\|_{\rm HS}^2\le C E_Q .                \tag{2}
$$

Indeed each face occurs a bounded number of times,
its represented chord is at most $\sqrt{8E_f}$
and the compression is a sum with coefficients
bounded by $C/v_Q$. Use Cauchy–Schwarz and fixed
spin-color dimension. Thus a sufficiently small
positive tilt by $\beta$ times the sum of the
compressed terms spends at most a quarter of the
internal action. On $\beta E_{\rm box}>A H^4$ for
sufficiently large fixed $A$, (2) of open charts
bounds the tilted integral by $G e^{-c_A H^4}$.
This uses the independent face coordinates on the
open box and does not require a small link there.

In the remaining chart the large tree gives
$\max_e |X_e|\le d=C_A H^{5/2}/\sqrt\beta$.
A face difference in this frame is the adjoint Lie
algebra image of its linear curl up to orientation
and an error bounded by $C d^2$. The extra common
step cancels at first order. To pass to the small
tree, take its root frame to agree with the large
one at its root. At either endpoint the frame change
then differs from identity by at most $C H d$, by
telescoping along its tree path. Multiplying the
**whole difference** on the two ends consequently
costs at most $C H d\sqrt{E_f}$ in addition. This
also covers reflected trees. Treat all matrix entries
as a real Euclidean output with the Hilbert–Schmidt
norm. Stack the compressed outputs as a single vector,

$$
 \begin{aligned}
 (\sqrt{v_Q}\,\overline{\mathcal K}_Q)_{Q\ {\rm in\ box}}
    &=A_{\rm box}BX+\mathcal R,\qquad \|A_{\rm box}\|\le C,\\
 \beta\|\mathcal R\|^2
    &\le C\beta\left(H^4 d^4+H^2d^2 E_{\rm box}\right)
      \le C_A H^4(H^{10}/\beta+H^7/\beta)\le C_A H^2 .
 \end{aligned}                                                       \tag{3}
$$

For the first bound each individual block has
coefficients at most $C/\sqrt{v_Q}$ on at most
$C v_Q$ face components and the inputs are disjoint
between blocks. For the second, sum the squared
error using Cauchy–Schwarz as in (2). In particular
the number $k$ of outputs does not multiply the
operator norm in (3).

By open charts (3) the density on the chart is
bounded by the Gaussian at precision
$\beta(1-C/H)$ at log cost $C H^3$ including the
change of mass and the Haar density. Under this
normalized Gaussian, $\sqrt{\beta}\,BX$ has covariance
$(1-C/H)^{-1}$ times the projection onto the range
of the curl, since $B$ is injective in the tree
frame. The linear part of (3) after multiplying by
$\sqrt\beta$ has covariance bounded by $C_1 1$
on at most $288k$ real coordinates. For
$4c C_1\le1/2$ the mean of the exponential of
$2c$ times its squared norm is at most $2^{144k}$
by diagonalization. Use the doubled square bound
in (3) before extending the Gaussian integral to
the whole vector space. Including the other chart
gives the one-box upper bound $G\exp(C H^3+C k)$.

Drop crossing Wilson factors, multiply the last
bounds and divide by the lower bound above. For
one fully repeated mark the log expectation is at
most $C V(\ell/H+D^{-4})$. The power $D^4/V$
gives $C(1+s^4\ell/H)$ per initial mark. Ordinary
Hölder over the bounded number of lists reduces
the tilt by a fixed factor. This proves the
compressed part of (1).

## 4. Large energies and sparse lists

For a sublist of $i$ rectangles let $F$ be the
union of their internal faces. Their total energy
with repetitions is at most $b_0\sum_{f\in F\ {\rm faces}}E_f$.
By energy boxes (6), choosing $c'>0$ sufficiently
small, the expectation

$$
 \mathbb E_{\rm g}\prod_{Q\ {\rm in\ sublist}}
    e^{c'\beta E_Q}\mathbf1_{\{\beta E_Q>A_0 v_Q\}}
 \le \exp\left(C_2 |F|-c'A_0
                    \sum_{Q\ {\rm in\ sublist}}v_Q\right)\le e^{-i}.
$$

Here $2c'b_0$ is at most the constant of that
moment and $|F|\le6\sum_{Q\ {\rm in\ sublist}}v_Q$.
Expanding the product using $1+e^{c'\beta E_Q}$
with the indicator on the second summand gives
a log cost at most $j$. Cauchy–Schwarz combines
this with §3, proving (1).

For example suppose $u>0$ satisfies both
$\beta u^2 s^4/\ell\to\infty$ and
$\beta u^2 H/\ell\to\infty$. For any fixed $\lambda>0$
the event that **every** listed rectangle has
$\|\overline{\mathcal K}_Q\|_{\rm HS}>\lambda u$
has pure probability at most

$$
                   \exp(-c_\lambda j\beta u^2s^4) .                 \tag{4}
$$

Apply exponential Markov to (1). The exponent
dominates any fixed multiple of $j\log\beta$.
The same conclusion holds if at any listed rectangle
one permits instead $\beta E_Q>A_0 v_Q$, provided
$\beta u^2$ is bounded above, by the second term
of $Y_Q$. All claims are uniform for deterministic
lists. A field-dependent choice of witnesses must
also pay for their number.

[Exact diagnostics](check_wilson_curvature_moments_dec16.py)
test the reflection grids, tree changes, covariance
and exponent comparisons.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
