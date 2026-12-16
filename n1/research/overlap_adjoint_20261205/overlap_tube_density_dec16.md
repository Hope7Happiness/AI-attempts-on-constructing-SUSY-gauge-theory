# The continuum density of the weighted position hierarchy on the holonomy tube

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18
at D01, D02 and E11. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
16 December 2026, UTC. Input main
**9cb19ba623008afe624e87358c7712ce1859dd82**.

## 1. The statement in physical coordinates

Use [the tube comparison (1)–(4)](overlap_tube_positions_dec16.md)
**a8f74e55a535320f451027a31822b9b42fe18e2f** at
**ec60e23751276a4344bb03ab59cb9acff65373d9**.
Take the massless adjoint half overlap $D$, periodic
gauge and spatial spin, antiperiodic time, positive
Majorana exponent with charge $C$, smooth gauge
collar and $\beta/\log N$ in a fixed compact positive
interval. Use $N=32b$, $b=3^i\ge3$, $V=N^4$,
$x_b=2/(b+1)$. In the noncommuting tube
$\exp(\mathrm i H_\mu/N)\exp Y_e$ take the full
marked ball $|H|\le A$, with $Y_e=0$ at the four
marked bonds and $\|Y_e\|\le M/N^2$. At fixed $Y$
retain the original Haar and gauge integral over
the ball in units of its vacuum $Z_0(Y)$.

For $k_+,k_-$ fixed counts, $k=k_++k_-\ge1$, use
the actual ordered centered measure $\mu_N$ and
tree weight $w_N$ of [tree moments (1)–(3)](overlap_tree_moments_dec15.md)
**7fd558e7fbb2558c5ee66525e2478a86408f71f9** restricted
to that ball. Each individual factor is
$\lambda^TCP_i\lambda/2-1$ for a chiral line
projection $P_i$. All colors at each specified
site are summed, with strength $x_b^k$ on the
undivided coefficient. Use $\mu_{N,\rm f}$ for
the same measure at free links in free vacuum units.

On the unit four-torus with fundamental cube
$[0,1)^4$, let $X^{(N)}$ be the lower grid
corner of a point $X$, applied to every slot of
a tuple. Denote the step density of $w_N\mu_N$ by

$$
    f_{N,Y}(X)=V^k w_N(X^{(N)})\,
                      \mu_N(\{X^{(N)}\}).
$$

Use $f_{N,\rm f}$ for its free counterpart.
The density spreads the actual mass over each
product cell, including the cells with repeated
sites. Integration uses product Lebesgue probability.

For two continuum positions let $r(X,Y)$ denote
the four-axis chord of tree moments clipped at one
with **no** mesh floor. For the rest of this note
$Y$ in a pair of positions is a coordinate argument,
separate from the fixed transverse link data.
Set $w(r)=r^4(1+\log(1/r))^2$ for $r>0$ and
$w(0)=0$. Write $W$ for the corresponding minimum
tree product, one for a single point.

For $n\in\mathbb Z^3\times(\mathbb Z+1/2)$ let
$\not n$ denote Euclidean Clifford multiplication
in the original Wilson numerator. With color identity
implicit, the continuum matrix away from coincidence is

$$
  T(X,Y)=-\frac{64\mathrm i}{\pi}
       \sum_{n\ {\rm thermal\ labels}}
        e^{2\pi\mathrm i n\cdot(X-Y)}\frac{\not n}{|n|^2}.          \tag{1}
$$

The sum uses smooth dyadic cutoffs as justified below.
For $k_+=k_-=m\ge1$, form the $m$ by $m$ quaternionic
matrix of entries of $T_{+-}(X_i,X_{m+j})$ on the
chosen color lines. Define

$$
 f(X)= W(X)\sum_{\rm color\ lists}
      \left|\det_{\mathbb C}
          \big[T_{+-}(X_i,X_{m+j})\big]_{1\le i,j\le m}
      \right| .                                                      \tag{2}
$$

Use zero for unequal counts and assign zero on all
diagonals, which have Lebesgue measure zero. There
is no ordering factorial. Then $f$ is integrable
and for all sufficiently large $N$,

$$
 \boxed{\begin{aligned}
   \|f_{N,\rm f}-f\|_{L^1}
                 &\le C_k(1+\log N)^{3/2}/N,\\
   \sup_Y\|f_{N,Y}-f\|_{L^1}
                 &\le C_{A,M,k}/\log\log N .
 \end{aligned}}                                                       \tag{3}
$$

This is convergence of the step densities for the
weighted measures. It also gives the same rate on
sets at a fixed positive distance from the diagonals
for the unweighted step densities, with constants
depending on that distance.

## 2. The free matrix on all distance scales

Put $D_0$ for the free overlap and $K_0=D_0^{-1}-1$.
Use the full step matrix
$T_N(X,Y)=x_b V K_0(X^{(N)},Y^{(N)})$.
By [the free symbol](free_anchor.md)
**a6630ce6ec7a0ac0f3a639699374b2165152c787**
and [the thermal covariance convention](holonomy_tube_limiting_covariance.md)
**988ae78ab1a6a4fc137c8cc6944e317d923c44e3**,
its Fourier coefficients at grid arguments are
$x_b K_0(2\pi n/N)$ on the principal cube of
momenta. Indeed the site kernel carries $1/V$,
and $D_0(p)$ has linear part $\mathrm i\not p/2$.
Since $Nx_b=64N/(N+32)$ this gives precisely the
coefficient of (1) in the limit. Identity subtraction
is the prescribed centered contact. No charge
matrix is needed in this minor.

Write $r=r(X,Y)$, $s=\max(r,1/N)$. The needed
pointwise estimates in matrix norm are

$$
 \begin{aligned}
 \|T_N(X,Y)\|&\le C s^{-3},&
       \|T(X,Y)\|&\le C r^{-3}\quad(r>0),\\
 \|T_N(X,Y)-T(X,Y)\|&\le C N^{-1}r^{-4}\qquad(r\ge1/N).
 \end{aligned}                                                       \tag{4}
$$

Choose a smooth radial function $\phi$ equal to
one through radius one and zero from radius two.
Use the initial cutoff $\phi(n)$ and the bands
$\phi(n/(2t))-\phi(n/t)$ for $t=1,2,4,\ldots$.
For a common low portion include bands through
the largest such $t\le cN$ with $c>0$ fixed
sufficiently small. On $t\le|n|\le4t$ the smooth
extensions of the coefficients obey, for coordinate
derivatives of order $0\le a\le6$,

$$
 \begin{aligned}
   \|\partial^a[x_b K_0(2\pi n/N)]\|&\le C_a t^{-1-a},\\
   \left\|\partial^a\left[
      x_b K_0(2\pi n/N)+\frac{64\mathrm i}{\pi}
                              \frac{\not n}{|n|^2}\right]\right\|
                                      &\le C_a N^{-1}t^{-a}.
 \end{aligned}                                                       \tag{5}
$$

To see the derivative gain use $n=t u$ on the
fixed annulus. With $v=t/N$, the matrix
$D_0(2\pi v u)/v$ extends smoothly to
$\mathrm i\pi\not u$ by the analytic free
symbol. It stays invertible with all required
inverse derivatives bounded on this compact
annulus for small $v$. Its inverse differs from
the inverse at zero by at most $C_a v$ in each
$u$ derivative. Multiply by $Nx_b/t$, subtract
$x_b1$ and use $|Nx_b-64|\le C/N$. This proves
(5) also after differentiating the band cutoff.
For the initial finite set there is no zero label
and the bounds hold at order zero with $t=1$.

In the difference of the sums use the common phase
at $X-Y$. The discrete coefficient acquires the
factor $\exp(2\pi\mathrm i n\cdot\Delta)$ with
$\Delta=(X^{(N)}-X)-(Y^{(N)}-Y)$ of length at most
$4/N$. Subtracting one from this factor costs at
most $C t/N$ through six derivatives in $u$.
Thus the second bound of (5) still applies.

The absolute sum over one band costs $C t^3$
for either matrix and $C t^4/N$ for the difference.
Each bound gains the factor $C(1+t r)^{-6}$.
In fact multiply the sum by
$(1-e^{2\pi\mathrm i(X-Y)_\ell})^6$ on a maximizing
axis. Shifting labels by integers leaves the thermal
label set invariant and gives the sum with sixth
differences. The integral of the sixth derivative
over a unit six-cube bounds each such difference
by the indicated zeroth order bound per label
times $C t^{-6}$, on at most $C t^4$ labels.
The maximizing absolute chord component is at
least $r/2$. Combine with the absolute sum bound.
The same proof applies to every continuum band
by homogeneity. It proves convergence of (1)
away from coincidences. Smooth cutoffs give the
same function there, by this estimate on the last
bands or by testing the Fourier distribution on
smooth functions supported off the diagonals.

The remaining discrete multiplier is smooth across
the momentum cube boundaries, since the omitted
low cutoff was supported strictly inside the cube
and the remainder vanishes in a fixed neighborhood
of zero. Its derivatives in $n$ have order bounds
$C_a N^{-1-a}$, with periodic extension of the
multiplier. Use cyclic summation by parts at the
grid argument. A shift by $N$ labels leaves the
grid phase unchanged, including in the thermal
direction. The result is bounded by
$C N^3(1+N r)^{-6}$ since the grid chord differs
from $r$ by at most $C/N$. The continuum bands
above the common range cost at most
$C N^{-3}r^{-6}$ for $r\ge1/N$ by summing their
bounds. There both high estimates are at most
$C N^{-1}r^{-4}$. Summing the lower bands with
the split at $t=1/r$ proves (4). The step bound
for $r\le1/N$ follows by summing absolute band
bounds. The paired line structure and chirality
of (1) follow by the pointwise limit of $T_N$.

## 3. Changing the matrix and the tree

Use the paired determinant bounds of tube positions
(2) for $m$ labels of each chirality, with the plus
and minus positions integrated independently and
color lines summed by counting. Use $d(T)$ for the
square root of the absolute complex determinant of
the array of the corresponding $T_{+-}$ entries,
and likewise for $T_N$. For the moment keep the
continuum tree $W$.

Write $g(r)=\sqrt{w(r)}=r^2(1+\log(1/r))$, with
$g(0)=0$. For one pair the measure of $r\le u<1$
is at most $C u^4$ by the chord inequality. It
follows from (4) by summing dyadic shells that

$$
 \begin{aligned}
  \|g(r)T\|_2+\|g(s)T_N\|_2 &\le C,\\
  \|g(r)(T_N-T)\|_2
      &\le C N^{-1}(1+\log N)^{3/2}.
 \end{aligned}                                                       \tag{6}
$$

The norms use the two positions with the fixed
matrix dimension. Indeed the first squared costs
per shell with radius $u\ge1/N$ are at most
$C u^2(1+\log(1/u))^2$. For the second squared
cost use $C N^{-2}(1+\log(1/u))^2$ per shell.
The smaller radii contribute at most
$C N^{-2}(1+\log N)^2$ in either calculation by
$r^{-3}$ for $T$ and $N^3$ for $T_N$.
Use tube positions (2) and $r\le s$ to get the
second rate in (6) for
$\|\sqrt W(d(T_N)-d(T))\|_2$ on all labels.

Now write $W_N=w_N(X^{(N)})$.
For any edge let $r_N$ be its clipped grid chord
with mesh floor. Both $r_N$ and $r$ are at most
$C s$ and $|r_N-r|\le C/N$. Their edge roots
are at most $C g(s)$ and

$$
     |g(r_N)-g(r)|\le C N^{-1}s(1+\log(1/s)).
$$

Indeed $g'(v)=v(1+2\log(1/v))$ for $v>0$ and
its supremum through $\min(1,Cs)$ has this
bound without the factor $N^{-1}$.
Consequently (4) and the same shell sum give

$$
       \|(g(r_N)-g(r))T_N\|_2
                      \le C N^{-1}(1+\log N)^{3/2}.                  \tag{7}
$$

To control a change of minimizing tree, fix one
perfect matching $\mathcal M$ from expanding
$d(T_N)$ by columns. Replace the edge roots in
$\sqrt W$ by the grid roots one at a time.
As a function of one edge root $z$ this minimum
is $\min(c_1,c_2 z)$, allowing $c_1=+\infty$.
The coefficient $c_2$ is bounded above by the
product of the roots on $\mathcal M$ other than
the changing edge. Indeed the matching together
with that edge is acyclic, since it is either
already in the matching or joins two different
matched pairs. Complete the forest with edge roots
at most one.

Multiply the resulting difference bound by the
product of the entry norms on $\mathcal M$.
For a changed edge in $\mathcal M$ use (7) on
that pair and the first bound of (6) on all
other pairs. For any other changed edge use its
uniform difference bound $C/N$ and (6) on
every pair. Each matching integrates by independent
pairs. Sum over edges and permutations as in
tube positions (2). This proves

$$
  \|\sqrt{W_N}\,d(T_N)-\sqrt W\,d(T)\|_2
                 \le C_m N^{-1}(1+\log N)^{3/2}.                    \tag{8}
$$

Both separate norms are bounded by (6) and the
matching estimate. The proof retains mesh terms
also when an edge changes from a contact at the
grid point to positive length in its product cell.

## 4. Ordered densities

By the full centered minor the free density is
the color sum of $W_N d(T_N)^2$ for equal counts.
Multiplying each entry by $x_b V$ accounts for
$(x_b V)^{2m}$ in the complex determinant, as
required by the original ordered strength and
the cell volume. Distinct colors at equal sites
are included. At unequal counts the free density
vanishes by the selection rule. Cauchy–Schwarz
in (8) proves the first line of (3) and integrability
in (2). The step density construction preserves
the sum of absolute differences of lattice masses.
Tube positions (1) gives the second line of (3).
On a set separated from every diagonal both tree
products are bounded below for large $N$ and differ
uniformly by at most $C_k/N$ by the single-edge
estimate. This proves the unweighted assertion.

The convergence includes any common positive-measure
transverse subset after averaging with the restricted
vacuum. The limit in (2) is the **free** centered
position density of these restricted readings.
Neither its convergence on the full gauge integral
nor an interacting continuum hierarchy follows.

[Exact diagnostics](check_overlap_tube_density_dec16.py)
test the symbol, signed aliases, tree replacements,
multiple contacts and the shell powers.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
