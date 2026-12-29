# A one-site criterion for the separated magnetic scalar

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Adjoint overlap, U15–U18. Li Botao, operator. OpenAI Codex GPT-6
/root, calculation and formalization, 29 December 2026 UTC.
Input [6ddcdc68](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/6ddcdc68e20c63e2008bd77066dd2c03883ca6ce).
[Lean sources and replay](MagneticScatter/README.md).

## 1. The two-site inequality

Fix a configuration $U$ of nonzero gauge density on the periodic
magnetic torus P. For lattice sites $i,j$ and a common nonnegative
window $h$, [windowWeight](MagneticScatter/ScatterGauge.lean) is the
array
$$
 W_{ij}=h(i)h(j)
 \sum_{\substack{\alpha,\gamma\in\{0,1,2\}\\\text{adjoint colors}}}
 \mathrm{pairEntry}(U,(i,\alpha),(j,\gamma)).
$$
The arguments of $h$ are the two unit-torus positions. Write $w_i$
for the sum over the second site, $T$ for the sum of all $w_i$, and
$W(f,g)$ for the sum of $f(i)g(j)W_{ij}$ over both sites. These
indices label entries of an array. The entries are symmetric and
nonnegative. At $h=1$, [Sector §5](overlap_magnetic_sector_dec29.md)
gives
$$
 T W(f,f)\le W(f,1)^2.
$$
For this unwindowed form take $W(h,h)>0$, hence $W(h,1)>0$.
Applying the inequality to $W(h,1)f-W(f,1)h$ gives
$$
\begin{aligned}
 W(h,1)^2[W(h,h)W(f,f)-W(f,h)^2]
 &\le -[W(h,1)W(f,h)-W(f,1)W(h,h)]^2 .
\end{aligned}
$$
For $W(h,h)=0$ the bracket is already nonpositive. Substituting
$hf$ for $f$ proves the same inequality for the windowed array.
See [crossed_covariance](MagneticScatter/ScatterWindow.lean).

Let $e_i$ be the indicator of site $i$. For $T>0$ the form
$W(f,1)W(g,1)-T W(f,g)$ is positive semidefinite. Apply its
Cauchy inequality to $f=w_j e_i-w_i e_j$ and $g=e_k$.
Then $W(f,1)=0$, and the diagonal entries of $W$ are nonnegative.
[ScatterContrast](MagneticScatter/ScatterContrast.lean) gives
$$
 T(w_j W_{ik}-w_i W_{jk})^2
 \le -W(f,f) w_k^2
 \le 2w_iw_j W_{ij}w_k^2 .
$$
For $w_iw_jw_k>0$, add the square
$[T(w_j W_{ik}+w_i W_{jk})-2w_iw_jw_k]^2$ to the nonnegative
difference of the outer terms multiplied by $T$. Divide by
$2w_iw_jw_k$ to obtain
$$
 2T(w_jW_{ik}+w_iW_{jk})
 \le T W_{ij}w_k + 2T^2\frac{W_{ik}W_{jk}}{w_k}+2w_iw_jw_k.
$$
A zero row sum kills that entire row and column. Omit zero rows
from the division. Sum over $k$, cancel $2Tw_iw_j$ and divide by
$T$. For $T=0$ both sides vanish. Thus
[independent_step](MagneticScatter/ScatterTwo.lean) proves
$$
 2w_iw_j\le T\left(W_{ij}+
   2\sum_{\substack{k:\, w_k>0\\\text{lattice sites}}}
    \frac{W_{ik}W_{jk}}{w_k}\right).                                    \tag{1}
$$

## 2. The one-site integral

Use the sup distance of the eight circle coordinates of
[ScatterEmbedding](MagneticScatter/ScatterEmbedding.lean), sine and
cosine of $2\pi$ times each unit coordinate. For radius $r\ge0$ set
$$
\begin{aligned}
 \mathrm{outsidePair}(r)
  &=\sum_{\substack{i,j:\,\mathrm{dist}(i,j)>r\\\text{lattice sites}}} W_{ij},\\
 \mathrm{leastOutside}(r)
  &=\min_{k\text{ a site}}\;
    \sum_{\substack{j:\,\mathrm{dist}(k,j)>r\\\text{lattice sites}}} w_j .
\end{aligned}
$$
For any site $k$, distance greater than $2r$ requires distance
greater than $r$ to $k$ for at least one endpoint. This gives
$\mathrm{outsidePair}(2r)\le 2\,\mathrm{leastOutside}(r)$.
For the sum over distant pairs in (1) the left side is at least
$2T\,\mathrm{leastOutside}(2r)$. In the second term of the right
side apply the same triangle inequality through $k$ and use
$$
 \sum_{\substack{j\\\text{lattice sites}}}
 \frac{W_{ik}W_{jk}}{w_k}=W_{ik}\qquad (w_k>0).
$$
This bounds the right side by
$T(1+2\cdot2)\mathrm{outsidePair}(r)$.
[ScatterBall](MagneticScatter/ScatterBall.lean) includes $T=0$.

For the fine regulator $b$, the coefficient `b.mass` is (5) of
[Source §4](overlap_magnetic_source_dec28.md). Apply the same
operation to both quantities,
$$
 F\longmapsto
 \frac{\mathrm{b.mass}^2}{\mathcal Z_P}
  \int \mathrm{twistedGauge}(\beta,U) F(U)\,d\mathrm{linkMeasure}(U).
$$
The images are `outsideMass` and `escapeMass` respectively. The
minimum is inside this integral. It is measurable as a finite
minimum and integrable by the bound at half the radius.
[ScatterIntegral](MagneticScatter/ScatterIntegral.lean) gives
$$
\begin{aligned}
 \mathrm{outsideMass}(b,h,2r)&\le2\,\mathrm{escapeMass}(b,h,r),\\
 2\,\mathrm{escapeMass}(b,h,2r)&\le5\,\mathrm{outsideMass}(b,h,r).
\end{aligned}                                                         \tag{2}
$$
The original denominator $\mathcal Z_P$ is integrated separately.
In particular the minimizing site can depend on the configuration
and the cutoff.

## 3. Short charts and the two limits

A short pair has both supports in a common periodic coordinate
box of radius less than $1/4$ with unique lifts. Separation means
their product of supports misses every period diagonal. For each
rational center $z$ and rational radii $0<\rho<R<1/4$ use
[the smooth window](MagneticScatter/ScatterPlateau.lean)
$$
 \prod_{\substack{\mu\in\{0,1,2,3\}\\\text{axes}}}
 \mathrm{smoothTransition}\left(
 \frac{\cos(2\pi(y^\mu-z^\mu))-\cos(2\pi R)}
      {\cos(2\pi\rho)-\cos(2\pi R)}\right).
$$
It is one in the inner box, zero outside the outer box.
[ScatterAtlas](MagneticScatter/ScatterAtlas.lean) proves each
short pair is preserved by one of these countably many windows.

For every such $h$ and $r=1/(m+1)$, $m\ge0$, integrate the
restricted pair weights at distances $>r$ against an arbitrary
continuous test on the two closed unit cubes. The resulting
positive functional `cutRead` has norm `outsideMass`. Divide by
$1+\mathrm{outsideMass}$ for weak-star compactness in the dual
unit ball. Simultaneously take one depth subsequence at all
retained physical periods and one period subsequence for the
resulting limits. [select_cuts](MagneticScatter/ScatterSelection.lean)
keeps the full sector coordinates of [Sector §4](overlap_magnetic_sector_dec29.md)
on the same selection. This argument uses no interacting estimate.

For a limiting functional with mass $s<1$ recover the limit of
`cutRead` by dividing the functional by $1-s$. This also holds at
every sufficiently late retained period before its outer limit.
If $s=1$, any test with positive limiting functional has divergent
reading. Such a positive test exists among smooth separated
products. Indeed the continuous test
$\min(1,\mathrm{dist}/r)$ has integral $s$, so for $s>0$ a support
point off the diagonal admits disjoint periodic bump neighborhoods.
Multiplication by the window puts both in the same short chart.
The full nonnegative product dominates its restricted reading.
See [ScatterSupport](MagneticScatter/ScatterSupport.lean) and
[ScatterTraces](MagneticScatter/ScatterTraces.lean).

Write “eventually” for all sufficiently late periods and, at each
such period, all sufficiently large depths. Equations (2) and the
arbitrarily small restricted radii give the two equivalences of
[ScatterLocal](MagneticScatter/ScatterLocal.lean).

* Every smooth nonnegative short separated pair has a finite
  successive limit if and only if, for every window and every
  $r>0$, `escapeMass` is eventually bounded above. The bound may
  depend on the window and radius. Under this condition all
  continuous real short separated pairs have successive limits.
* Within that class some smooth nonnegative short separated pair
  has positive limit if and only if, for one window, one $r>0$
  and one $c>0$, `escapeMass` is eventually at least $c$.

No upper estimate on the unit pair is used. At the original fine
cutoff, [short_finite_witness](MagneticScatter/ScatterWitness.lean)
applies (2) to the fixed mesh pair of
[Limit §6](overlap_magnetic_limit_dec29.md). Its profiles lie in
$[0,1]$, so at one fixed window and radius
$$
 0<\mathrm{localFloor}
 \le \Re\frac{\mathcal Z_P(f,g)}{\mathcal Z_P}
 \le 2\,\mathrm{escapeMass}(b,h,r).
$$
The first inequality retains the factor $[5832(Mn)^3]^{-4n^4}$
for microscopic side $n$. It provides no uniform lower bound.

## 4. Recovering the scalar on the prescribed sequence

Now keep the original history $D$ of regulators and its nontrivial
filter. For the physical application the filter is `inOrder`
of [RawOrder](MagneticTest/RawOrder.lean) with eventual even sides.
No subsequence from §3 is used. Write $d$ for the fixed physical
side of P. For mesh side $m+3$ let
$V_m=d^4/(m+3)^4$, the physical volume of a mesh cell.
[measuredCells](MagneticScatter/ScatterCenters.lean) assumes the
following local comparison. On every compact set away from period
diagonals there are errors $\delta_m\to0$ such that for every
sufficiently large $m$, eventually in the original history, all
mesh centers $z$ in that set obey
$$
 \left|\mathrm{cellReading}(D(t),m,i,j)-\Re k_m(z)V_m^2\right|
 \le\delta_m(1+|\Re k_m(z)|)V_m^2.                                  \tag{3}
$$
Here $i,j$ index the two mesh cells with center pair $z$. The left
reading is the real part for the original two mass columns.
Convergence of the corresponding complex readings at each fixed
retained mesh suffices for (3) by finiteness. The converse is
unneeded.

Use the local product-shell Ward hypothesis
[CoverMotion](MagneticGrid/CoverMotion.lean) on $k$. The derivatives
vanish in each admitted chart, and connectedness followed by the
finite covering argument makes $k_m$ eventually constant on each
such compact set, with value at a fixed separated $z_0$. Write
$x_m=|\Re k_m(z_0)|$. The readings are nonnegative. Taking absolute
values inside the difference in (3) gives the lower and upper
coefficients $(1-\delta_m)x_m-\delta_m$ and
$(1+\delta_m)x_m+\delta_m$.

For nonnegative continuous periodic separated $f,g$, use their
lower and upper mesh interpolants from
[MeshSample](MagneticTest/MeshSample.lean). Their nonzero
coefficient pairs have centers in a fixed compact subset away
from all period diagonals, by [buffer_point](MagneticTest/MeshSupport.lean).
For each interpolant take the product of its two physical masses.
The lower and upper products $a_m,b_m$ converge to
$$
 M=\mathrm{profileMass}(S,f)\,\mathrm{profileMass}(S,g),\qquad
 \mathrm{profileMass}(S,f)=d^4\int_{[0,1]^4} f(y)\,d^4y .
$$
Let $q(t)$ be the real reading for $f,g$ on $D(t)$.
The finite positive coefficient sums and monotonicity give
[the bracket](MagneticScatter/ScatterSlope.lean)
$$
 ((1-\delta_m)x_m-\delta_m)a_m\le q(t)
 \le ((1+\delta_m)x_m+\delta_m)b_m                                  \tag{4}
$$
eventually for each sufficiently large $m$. The inner threshold
may depend on $m$.

Choose the pair of §3 with $M>0$. Let $R$ be the infimum of all
eventual upper bounds of $q$. The set is nonempty by (4) for
one fixed $m$. Each eventual lower bound is at most every eventual
upper bound because their two eventual sets intersect. In particular
$R$ lies in every late bracket, giving
$$
 \frac{R/b_m-\delta_m}{1+\delta_m}\le x_m
 \le\frac{R/a_m+\delta_m}{1-\delta_m},\qquad
 \lim_{m\to\infty}x_m=R/M .                                         \tag{5}
$$
This does not assume convergence of the reading of the chosen
pair. [ScatterBracket](MagneticScatter/ScatterBracket.lean) now
applies (4) to any such pair, taking one sufficiently fine mesh
for each desired accuracy before passing along the original history.
Subtract positive and negative parts in each column. Write $y$
for the common limit in (5). [ScatterSigned](MagneticScatter/ScatterSigned.lean)
gives for all continuous real periodic separated tests
$$
 \lim_t\frac{\mathcal Z_P(f,g)}{\mathcal Z_P}
 = y\,\mathrm{profileMass}(S,f)\,\mathrm{profileMass}(S,g).
$$

The remaining identification uses [LocalComparison](MagneticScatter/ScatterNeutral.lean).
It retains the two approximations of the same charged tests by the
original field and its rotated contact, the Ward move, chiral zero
and closed shells of [MeshNeutral](MagneticTest/MeshNeutral.lean).
At each fixed sufficiently small scale and rotation its periodic
comparison approximates $\xi$ plus the contact reading within
$\varepsilon/2$ by a separated unit product. Pass to the limit in
that bound using the preceding equality. The same $\varepsilon/2$
bounds the difference from $y$. The existing neutral projection
then gives $y=\xi$. In particular $\Im\xi=0$ and $\Re\xi\ge0$.
The cell comparison and the physical Ward and matching hypotheses
remain inputs.

## 5. The exact alternative and the spectral consequence

For a short smooth window $h$ and $r>0$, the closed set
$\mathrm{dist}\ge r/2$ is compact. At each point take a separated
product of nonnegative smooth bumps positive there. Multiply it
by two divided by its value at the point. The open sets on which
these weighted products exceed one have a finite subcover.
For this finite family $P$ write $p.\mathrm{price}$ for the
multiplier and $p.\mathrm{left},p.\mathrm{right}$ for the two
profiles. By [ScatterMajorant](MagneticScatter/ScatterMajorant.lean)
and (2),
$$
 2\,\mathrm{escapeMass}(b,h,r)
 \le 5\sum_{\substack{p\in P\\\text{cover products}}}
 p.\mathrm{price}\,
 \Re\frac{\mathcal Z_P(h\,p.\mathrm{left},h\,p.\mathrm{right})}{\mathcal Z_P}.
$$
The family is fixed before the history. The limit of the sum is
$\Re\xi\,\mathrm{shellPrice}(S,h,P)$ where
$$
 \mathrm{shellPrice}(S,h,P)=
 \sum_{\substack{p\in P\\\text{cover products}}}
 p.\mathrm{price}\,
 \mathrm{profileMass}(S,h\,p.\mathrm{left})\,
 \mathrm{profileMass}(S,h\,p.\mathrm{right}).
$$
Thus $\xi=0$ forces `escapeMass` to tend to zero at **every**
short window of §3 and every positive radius. Conversely if
$\Re\xi>0$, the fixed pair of §3 has positive limit by §4, so one
window and radius have an eventual lower bound $c>0$. The same
finite cover for this window and radius gives
$$
 0<\frac{2c}{5\,\mathrm{shellPrice}(S,h,P)}\le\Re\xi .                 \tag{6}
$$
In particular the denominator in (6) is strictly positive by
the preceding inequality before division.
[common_dichotomy](MagneticScatter/ScatterDichotomy.lean) makes
failure of convergence to zero sufficient. It need only fail
along a cofinal set for a single window and radius.

Under this failure and the continuum inputs of
[gap_of_escape_fields](MagneticScatter/ScatterGap.lean),
the vacuum value $v$ obeys $v^2=\xi$, $\Im v=0$, $2v\ne0$.
The theorem uses the same point fields, charges, stress law,
cyclicity, covariant action, scalar reading, compact fields,
expansion and weights as [MeshGap](MagneticTest/MeshGap.lean).
Its conclusion for the supplied sector with energy generator $H$,
vacuum $\Omega$ and energy cut $P_{d_0}$ uses **one** $d_0>0$,
$$
 H\Omega=0,\qquad HP_{d_0}=0,\qquad
 P_{d_0}u=\langle\Omega,u\rangle\Omega,\qquad
 p\in\operatorname{supp}P,\ p\ne0\ \Longrightarrow\
 p^0\ge0,\quad (p^0)^2-\|\mathbf p\|^2\ge d_0^2 .
$$
No separate terminal marked upper or lower estimate is used in
this implication. The noncollapse estimate for the actual
interacting law, (3), the common physical comparison, and the
construction of the required continuum data on the four-axis
antiperiodic trajectory are unresolved.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
