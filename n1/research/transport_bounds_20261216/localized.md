# A lower bound on the pair diagonals and a restriction on local subtractions

Li Botao (李博滔), operator. OpenAI Codex GPT-6 /root, with the
boundary estimate suggested by /root/scope. 16 December 2026.
[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, C14 at D02. Input main
26b129885a391399e506eb9781f6badb5f4d6e26.

Keep the [ordered separated moments](critical_power.md), including the
thermal adjoint half overlap, full smooth collar, periodic links and
space, antiperiodic spin time, positive exponent, original massless
division, $N=32b$, $b=3^i\ge3$, $x_b=2/(b+1)$ and $\beta/\log N$
in a fixed positive compact interval. At each fixed order $2j$, write
$A_{2j}^{\rm sep}(F)$ for the same quadratic tree sum with an extra
continuous nonnegative function $F$ of the **ordered** positions.
Let $W_j$ be the minimum tree product on $j$ points of the unit
four-torus, now with the squared chord clipped above at one and
no mesh floor. Take $W_1=1$. For a partition $\pi$ of the $2j$
slots into unordered pairs, put the same position $y_a$ in the two
slots of pair $a$, giving $X_\pi(y)$. The enumeration of pairs is
immaterial under integration. Use ordinary unit-volume Lebesgue measure.

$$
 \boxed{\displaystyle
 \liminf_{N\to\infty}
 \frac{A_{2j}^{\rm sep}(F)}{(\log\beta)^j}
 \ \ge\ 98304^j\sum_{\pi}
    \int F(X_\pi(y)) W_j(y)\,d^{4j}y .}                              \tag{1}
$$

This is a one-sided bound on nonnegative tests. It gives no matching
upper bound or signed distributional limit. The $j=1$ statement
places at least $98304$ units of the normalized quadratic moment
per unit volume on the diagonal. For $F=1$, $j=2$, the bound is
$3\cdot98304^2$ times the torus integral of the clipped squared
chord from the origin. The proof keeps only invertible fields on
one common event. The undivided contributions from outside that
event are nonnegative.

## 1. Local cost of a new pair

Work on the common event in [pair growth §§1–2](pair_growth.md)
on the support of the vacuum. Use precisely its $K,K_m,L,L_m,J$,
$m=u_0\log\beta$, $s=\lceil Nm\rceil/N$, $X_\mu$ and $\mathcal D$.
Take a fixed half-open coordinate cube $E$ of positive volume
$|E|$ and now let $Q$ retain that cube alone. All old sites lie
outside it. The number of its crossing bonds is at most $C N^3$.
For any old list $Y$ with nonzero reading, the Schur correction
has rank bounded in terms of $j$ alone. Thus the compression
proof there gives
$$
 \mathcal D(L_m-QK_mQ)
 \le C_j\left[\frac{1}{N^2m^2}+\frac{u_0^2}{m^2}
                     +\frac{1}{\sqrt N u_0m^2}\right].
$$
The right side tends to zero independently of the list and field.

The [growing character comparison (3)](critical_power_review.md)
before taking norms holds after projecting its output rows by $Q$.
The free squared row sum is constant in the site, as shown in
[pair growth §1](pair_growth.md). The fraction of retained sites
differs from $|E|$ by at most $C/N$. Consequently
$$
 \left|\left(\frac{\sum_\mu\|Q[X_\mu,K_m]\|_{\rm HS}^2}{Vs^2}
       \right)^{1/2}
 -\left(\frac{\#(E\cap N^{-1}\mathbb Z^4)}{V}
               [96\log(1/m)+O(1)]\right)^{1/2}\right|
 \le C(u_0/s)\sqrt{\log(2/m)} .
$$
Here the site count uses one fundamental torus cell.
Since $X_\mu$ commutes with $Q$,
$$
 \|Q[X_\mu,K_m]\,(1-Q)\|_{\rm HS}
 \le 2\|QK_m(1-Q)\|_{\rm HS}
 \le 2\|[Q,K_m]\|_{\rm HS}\le C N^{3/2}/m^2 .
$$
Dividing by $s\sqrt V$ costs at most $C/(\sqrt N m^3)$, tending
to zero. The remaining block is the commutator with $QK_mQ$.
As $\mathcal D(L)\ge\mathcal D(L_m)$ and
$2\log(1/m)=\log\beta-3\log\log\beta$, it follows uniformly that
$$
                  \mathcal D(L)^2\ge (48|E|-o(1))\log\beta .
$$

For a specified plus-minus orientation, sum both new slots over
all colors and distinct sites in $E$. The last step of
[pair growth §3](pair_growth.md) gives
$$
 x_b^2\sum_{i,j'\ \mathrm{in}\ E}
 t_{ij'}^2 B(Y,i,j')\ \ge\
 B(Y)\frac{(N x_b)^2}{4}\mathcal D(L)^2 .
$$
The prime distinguishes the last line from the pair count.
The reverse assignment has the same sum by interchanging the slots.
The quaternionic norm factor is already included. The two assignments
therefore supply at least
$(98304|E|-o(1))\log\beta$ times $B(Y)$, since $64^2\cdot48/2=98304$.
This also holds at $B(Y)=0$ by positivity. For the empty prefix
use $B(\varnothing)=p_0$. All bounds are uniform over any fixed
finite partition, before taking a finer partition.

## 2. Counting boxes and trees

Partition the torus into half-open cubes of side $1/M$. For each
pairing enumerate its pairs by increasing first slot. Put the two
members of each pair in one cube. Require the minimum clipped chord
between any two of the selected cubes to exceed twice the maximum
within-cube chord. This leaves at most $C_j M^{4(j-1)}$ excluded
ordered cube choices for large $M$, since each cube has only a
bounded number of neighbors within that distance. For $j=1$
there is no exclusion.

Each admissible list identifies its pairing uniquely by cube occupancy.
Permuting the slots to append the pairs in order costs no sign because
the insertions are even. The minimum product tree contains all
within-pair edges. Indeed replacing the first edge out of one endpoint
on the path to its partner strictly reduces the product if the pair
edge is absent. There are no exact coincidences in the restricted sum.
After contracting those edges the remaining product is bounded below
by $W_j$ with each edge length replaced by the infimum between the two
cubes. Call this number $W_{\rm boxes}$. The original product is
therefore at least $W_{\rm boxes}\prod_{\{a,c\}\in\pi}t_{ac}^2$.
Taking the infimum of $F$ over the ordered product of these cubes,
apply §1 to the last pair and proceed backwards. At fixed $M$
the vacuum probability of the common event tends to one. Dividing
by $(\log\beta)^j$ and taking the lower limit gives at least
$$
 98304^j \sum_{\pi}\sum_{\rm admissible\ boxes}
 M^{-4j} W_{\rm boxes}\inf F .
$$
No factor of $j!$ occurs because the slot rule already orders the pairs.
Each edge cost is uniformly continuous, and there are only finitely
many trees at fixed $j$. The infimum construction thus converges
uniformly to the pointwise tree cost on the corresponding cells.
Uniform continuity of $F$ and the vanishing volume of the excluded
cells give (1) as $M$ tends to infinity.

## 3. Which purely local subtractions fail

Consider the original **unweighted** ordered measure at strength
$x_b$, now allowing coincident sites as well. Fix $j$ open cubes with
disjoint closures and diameters in chord distance less than one.
In each choose a nonnegative smooth function $f_a$ supported in
its interior with $\int f_a^2>0$. Test the measure against
$$
 \prod_{a=1}^j
 f_a(X_{2a-1}) f_a(X_{2a})\,q_{2a-1,2a},
 \qquad
 q_{bc}=\sum_\mu[2-2\cos(2\pi(X_b-X_c)_\mu)] .
$$
In each occupied cube the chord square here agrees with $t^2$
at different sites. Restrict within each cube to an arbitrarily
fine fixed subpartition, keeping only pairs in a common subcube
and distinct sites. Apply §1 successively with the infimum of $f_a$
on each subcube squared, then pass to the integral as in §2.
The lower limit after division by $(\log\beta)^j$ is at least
$98304^j\prod_a\int f_a^2$.

The test and its first derivatives vanish on every pair diagonal.
More precisely, in the normal coordinate given by the difference
within a designated pair it has a zero of order at least two,
also after any derivatives tangential to that diagonal. Near a
cross-pair coincidence it vanishes identically by the disjoint
supports. Hence no sum of delta distributions on pair diagonals
and their first normal derivatives, even with tangential
distribution coefficients depending on the cutoff, can give
bounded readings of this unweighted family. This includes exact
lattice coincidence terms acting by restriction of the test.
It does not treat distinct-site finite differences, a different
source rescaling, or subtractions involving second derivatives.
No sufficiency of any particular renormalization follows.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
