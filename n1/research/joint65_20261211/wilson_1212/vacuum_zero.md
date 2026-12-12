# Wilson vacuum charge annihilation at nonnegative bare mass, including zero

Human operator Li Botao (李博滔). ChatGPT GPT-6, internal AI worker
`/root/wilson`. Issues #270 and #134. Wilson–Majorana F10,
with C14, D01 and E09 implications. Input main
e0db2ff6877dbcad0645d7fe72ad54e410580f7c and the
[localized-current theorem](README.md), (1), (2), (8), (11).
The outstanding estimate is decay of the actual reflected current
on the physical ground sector at arbitrarily large separation.
A volume factor from a global exceptional set would invalidate the
infinite-volume step here.

## 1. Scope and result

Use exactly $0\le m\le1/2592$, $0<g\le1$,
$\beta=4/g^2$, and the complete gauge-integrated Wilson–Majorana
regulator of the cited theorem. Space is periodic and time is
antiperiodic for the gluino. The fermion determinant is the original
oriented Pfaffian, with no extra field. The Euclidean separation $d$
is an integer in lattice steps. In a box take all four periods at
least $2d$, and read the two times at temporal distance $d$.
All bounds are independent of the actual periods. They persist
when first taking infinite time and then the spatial limit along
the common subsequence of the localized-current theorem.

For every $P>0$ there are finite $C_P,u_P$ independent of $g,m,d$
and the periods such that, for any two spatial sites and every pair
of spin components, the original bare separated two-current coefficient
has absolute value at most
\[
 C_P (1+\beta)^{u_P} d^{-P}.                                 \tag{13}
\]
The statement holds for $d\ge3$, with all periods also at least eight.
It holds even for the gauge integral of the absolute **undivided**
cofactor divided by the original physical partition. No uniform
spectral gap is used. In contrast to the earlier
[low-band proof](../../wilson_low_band/README.md), the exceptional
event costs only a neighborhood of one insertion. In particular
$d$ may be fixed before taking the temporal and spatial box limits.

For every spinor, all its reflected adjoints, all nonnegative integers
$r$ and all smooth compact real-time profiles $h$, put
$h_R(t)=R^{-1}h(t/R)$, $b=R/a\ge1$. For any fixed compact smooth
spatial profile rescaled by $R$ in (1),
\[
 \boxed{\displaystyle
 \|(1+aH)^r Q_{\alpha,R}(h_R)\Omega\|^2
 \le \frac{C_{P,r,h,\chi}}{g^2a}(1+\beta)^{u_P} b^{-P}
 \qquad(P>0).}                                               \tag{14}
\]
The exponents and constants may increase from (13).
This proves annihilation in every energy graph norm on the actual
ground vector at fixed spacing as the radius grows. It also proves
vanishing on sequences of these infinite-box states as $a\downarrow0$
with $\beta\le C(1+|\log a|)$, fixed physical $R>0$ or larger, even
after any fixed polynomial loss in $a^{-1}$. There is no identification
of Hilbert spaces at different spacings in this norm statement.

The result concerns the specified bare trajectory and original
canonical current. In fact **all** its smooth physically smeared
single-current excitations collapse on this trajectory as described
in §4. Such collapse cannot supply a nontrivial physical SUSY current
by a mere multiplicative normalization of polynomial cost. Neither the
unknown negative Ward root nor additive operator mixing is addressed.

## 2. The endpoint estimate at arbitrary box size

Here $D=D_W(m)$ and
$K=\operatorname{Re}D_W(0)=\frac12\sum_\mu(T_\mu-1)^\dagger(T_\mu-1)$
are the spacetime matrices, **distinct** from the transfer convolution.
Use the normalized original positive measure $\mu_m$ of
[the conditional-density theorem, (1)–(19)](../../stage35_followup_20261124/sources/conditional_density_and_full_sources.md).
For a side-$L$ cube of vertices let $\lambda_L$ be the bottom of its
internal-edge free-boundary adjoint form. The earlier proof gives
\[
\begin{aligned}
 M(g)&=\frac{e\pi^2 4^{27}49^6}{32}
          \left(1+\frac{48\sqrt3}{g^2}\right)^3,\qquad
 p_L=L^3(3L-4),\qquad s_L=4(L-1)L^3,\\
 \Pr_{\mu_m}(\lambda_L\le t)&\le M(g)^{s_L}(1024L^6 t)^{p_L},\\
 \mathbb E_{\mu_m}\lambda_L^{-k}
 &\le M(g)^{s_L}\frac{p_L}{p_L-k}(1024L^6)^k,\qquad 0<k<p_L .
\end{aligned}                                                 \tag{15}
\]
Only the internal links occur in (15). A translated cube, smaller
than each period, has the same edge count and Haar bound.
A seam on an internal edge is removed in the **form estimate** by
the sign coboundary on the lifted cube as in the overlapping-cube
proof cited above. The actual operator still has its seam. The proof
uses at most six plaquettes per link and polynomial degree at most
24, also on rectangular tori. Global tiling and equal periods are
unnecessary.

For each point $x$ take one side-two cube containing it. Almost
surely every such cube has strictly positive internal energy by
(15), since a finite box has finitely many sites. Thus $K>0$
almost surely: a vector of zero energy would vanish on every cube.
This is true also under bare Haar by the unweighted cube estimate.
Consequently singular fields have zero Haar measure, and the
original polynomial minors are integrated without dropping any
nonzero-measure stratum. The undivided polynomials still define the
insertions on the zero sets.

For any complete site vector $v_x$ supported at $x$ the variational
identity for a positive matrix gives
\[
 \langle v_x,K^{-1}v_x\rangle
 =\sup_{\phi\ne0}\frac{|\langle v_x,\phi\rangle|^2}
                         {\langle\phi,K\phi\rangle}
 \le\frac{\|v_x\|^2}{\lambda_2(x)} .
\]
Here $\lambda_2(x)$ refers to the chosen cube. Only its internal
energy was used. Since
$\operatorname{Re}(K^{-1/2}D K^{-1/2})\ge1$, its inverse has norm
at most one. Therefore for the full $12$ by $12$ site blocks
\[
 \|(D^{-1})_{xy}\|
 \le [\lambda_2(x)\lambda_2(y)]^{-1/2},\qquad
 \left(\mathbb E\|(D^{-1})_{xy}\|^2\right)^{1/2}
 \le B(g):=\left[M(g)^{32}\frac{16}{14}(1024\cdot2^6)^2\right]^{1/2}.
                                                               \tag{16}
\]
The second inequality uses Cauchy–Schwarz with $k=2$ in (15), even
for overlapping cubes. This controls endpoints at arbitrary separation
without an inverse of the least eigenvalue over the whole torus.

## 3. Localizing the inverse while retaining the complete integral

Choose $L\ge2$ fixed and $d\ge16L$. Center a four-dimensional cube
$\Lambda$ of side $\ell=L\lfloor d/(2L)\rfloor$ as closely as possible
on $x$. It is strictly smaller than every period, $y$ lies outside,
and $x$ is at distance at least $d/8$ from its inner boundary.
Tile only this cube by side-$L$ cubes. Set $t=d^{-1/4}$. By (15) the
event that any one tile has $\lambda_L\le t$ has probability at most
\[
 d^4 M(g)^{s_L}(1024L^6)^{p_L}d^{-p_L/4}.                      \tag{17}
\]
On that event use (16) in Cauchy–Schwarz. Its entire contribution
to $\mathbb E\|(D^{-1})_{xy}\|$ is bounded by
$B(g)d^{2-p_L/8} M(g)^{s_L/2}(1024L^6)^{p_L/2}$.

On the complement let $D_\Lambda$ be the principal block, used only
in the resolvent identity. The real part of this matrix dominates
$t$ by summing the internal tile forms. Its norm is below nine:
each full hopping axis is the direct sum of a forward and a backward
unitary on complementary spin projectors, so $\|D\|\le 8+m$ and
restriction cannot increase it. The exact finite expansion, with
$q=\lfloor d/32\rfloor$, is
\[
 \begin{split}
 D_\Lambda^{-1}
 &=\frac1{81}\sum_{j=0}^{q-1}
     (1-D_\Lambda^\dagger D_\Lambda/81)^j D_\Lambda^\dagger\\
 &\quad +(1-D_\Lambda^\dagger D_\Lambda/81)^q D_\Lambda^{-1}.
 \end{split}                                                   \tag{18}
\]
Indeed multiplication on the right by $D_\Lambda$ telescopes.
The finite polynomial has range at most $2q-1<d/8$. Each
inner-boundary block from $x$ is therefore bounded by
\[
 t^{-1}(1-t^2/81)^q\le d^{1/4}\exp(-\sqrt d/5184),
\]
since $q\ge d/64$ for $d\ge32$. The full column equation on $\Lambda$
has zero right side as $y$ is exterior. Hence
\[
 (D^{-1})_{xy}=-\sum_{\substack{u\in\Lambda,\ z\notin\Lambda\\u,z\ {\rm neighbors}}}
     (D_\Lambda^{-1})_{xu}D_{uz}(D^{-1})_{zy}.
\]
Each crossing has norm at most one and there are at most $8d^4$
terms. Use (16) without conditioning on the good event for the last
factor. Adding both portions proves
\[
 \mathbb E\|(D^{-1})_{xy}\|
 \le B(g)\left[
 8d^{17/4} e^{-\sqrt d/5184}
 + d^{2-p_L/8} M(g)^{s_L/2}(1024L^6)^{p_L/2}\right].           \tag{19}
\]
For a given power $P$ choose $p_L\ge8(P+2)$. For $d<16L$ use
(16), increasing the constant by $(16L)^P$.
Since $M(g)\le C(1+\beta)^3$, (13) follows with
$u_P=48+3s_L/2$. The complete two-row contraction is
$D^{-1}C^{-1}$ with the original color, spin and source order.
The clover multipliers are uniformly bounded on compact links.
They may depend on the whole neighborhood, including temporal
links, because the estimate preceded gauge integration. The
adjoint components are the reflected rows of §2 of the companion
proof. All four components and both electric and magnetic factors
are covered. Equations (16)–(19) select regions of the integral
only for estimates. The complete physical operator and denominator
are unchanged on each region.

## 4. From the physical transfer to annihilation

For one fixed spin component at one spatial site, let $\nu$ be the
positive energy measure of $S_{0,\alpha}(0)\Omega$ as in (11).
The same argument holds for any reflected component or any $\mu$.
Its total mass is bounded by an absolute constant by (8).
Equation (11) for the single site and (13) imply
\[
 \int e^{-d aE}\,d\nu(E)\le C_P(1+\beta)^{u_P}d^{-P},
 \qquad d\ge3.
\]
For $0<s\le1/4$ choose $d=\lfloor1/s\rfloor\ge3$.
On $aE\le s$ the exponential is at least $e^{-1}$ and $d\ge1/(2s)$.
Consequently
\[
 \nu(aE\le s)\le e\,2^P C_P(1+\beta)^{u_P}s^P .
\]
For larger $s$ increase the constant using the total mass. For the
single-site time smearing the squared graph norm before dimensional
factors is
\[
 \int (1+aE)^{2r}
 \left|\int h(t)e^{itb aE}\,dt\right|^2d\nu(E).
\]
The integrand is at most $C_{k,r,h}(1+baE)^{-k}$ by integration
by parts for any $k>0$. For any $p>0$ use the preceding estimate
with $P=p$ on $baE\le1$ and on $2^{j-1}<baE\le2^j$.
The resulting bound is
\[
 C_{k,r,h,p}(1+\beta)^{u_p}b^{-p}
 \left(1+2^k\sum_{j\ge1}2^{-(k-p)j}\right)
\]
for $k>p$. The spatial sum costs at most $C_\chi b^3$ by the
triangle inequality on vectors, since the single-site estimate
is translation invariant. Squaring and taking $p=P+6$ proves
(14) with exponent $u_{P+6}$ from (19).

With $a\downarrow0$ and fixed physical time width one may take any
fixed smooth compact spacetime test in place of a factorized test.
Its time derivatives have uniformly bounded integrals on the fixed
spatial support. The sitewise argument uses $b=1/a$ in fixed physical
units and at most $C a^{-3}$ spatial sites. The factor $a^{-1}g^{-2}$
in the squared norm is the same as in (14). Taking $p$ arbitrarily
large pays this factor, every fixed inverse power and any finite
power of $\log(1/a)$. In particular this holds with $m=0$ on the
logarithmic running family and also for nonnegative masses varying
with the spacing. This is a decoupling obstruction on those sequences.
A physical limit with a nonzero separated canonical supercurrent
state must evade at least one hypothesis, for example by leaving
this mass interval or by using additional renormalized mixing terms.

These are vacuum statements in ground representations at each fixed
spacing. They do not identify the physical stress tensor or show
that the interacting continuum vacuum has the requisite SUSY algebra.
A fixed-width time test while sending only the spatial radius to
infinity is outside (14). The graded action on arbitrary excited
states also remains open.

## 5. Stronger exponential bound and a spectral threshold for the current

The weighted-path argument in this section was independently suggested
by ChatGPT GPT-6 agents `/root` and `/root/second`.
It strengthens the local Dirichlet estimate above. Use any $\beta\ge4$,
$0\le m\le1/2592$ on any rectangular thermal torus with all periods
at least eight. In (20)–(21) the sites are arbitrary and $d$ may be
any nonnegative integer at most the full spacetime graph distance,
the sum of the four minimal periodic coordinate distances. In
particular their maximum works. Only the later use of (11) needs
a temporal separation of at least three. Now let $\lambda_2(x)$
be the eigenvalue on the cube with **corner** $x$ and offsets zero
or one in each of the four axes. A single-site trial vector at its
corner gives $\lambda_2(x)\le2$. Set
\[
 v_x=\lambda_2(x)/8,\qquad t=2^{-142} M(g)^{-2}.
\]
Every edge occurs in eight translated cube forms (the three transverse
coordinates have two choices each), so summing the cube inequalities
and keeping the contribution at their corners gives
$K\ge\operatorname{diag}_x(v_x1_{12})$. In this section $v$ denotes
that diagonal matrix. The full $D$ has real part at least $v$.

For fixed gauge background with all $v_x>0$ assign every unoriented
nearest-neighbor edge $xz$ length $\min(v_x,v_z)/32$. Write $f(x)$
for the minimum path length from $y$ to $x$. Then $f(y)=0$ and
$|f(x)-f(z)|\le\min(v_x,v_z)/32$ on each edge. The diagonal
conjugation of the complete operator obeys
\[
 \begin{aligned}
 &\left\|\left[v^{-1/2}(e^fD e^{-f}-D)v^{-1/2}\right]_{xz}\right\|
 \le\frac{2|f(x)-f(z)|}{\sqrt{v_x v_z}}\le\frac1{16},
 \qquad x,z\ {\rm neighbors},\\
 &\|v^{-1/2}(e^fD e^{-f}-D)v^{-1/2}\|\le 8/16.
 \end{aligned}
\]
The hopping blocks have norm one including the seam, all other
differences vanish, and the last line uses both row and column sums
of block norms. The real part of $v^{-1/2}e^fD e^{-f}v^{-1/2}$
is therefore at least $1/2$. Inverting yields
\[
 \|(D^{-1})_{xy}\|\le\frac{2 e^{-f(x)}}{\sqrt{v_xv_y}}.
                                                               \tag{20}
\]

For any vertex, condition on the entire exterior of its cube's
internal links. The same conditional bound used in (15) gives
\[
 \Pr(v_x<t\mid\text{exterior})
 \le M(g)^{32}(2^{19}t)^{16}=2^{-1968}.
\]
Call such a vertex bad. For a prescribed simple path of $n$ edges,
a set of at least $n/4$ bad vertices contains at least $n/324$
vertices with pairwise vertex-disjoint cubes. Indeed each chosen
anchor rules out at most $3^4=81$ anchors including itself.
For a prescribed subset of indices perform this greedy selection
using the path only. Iterating the conditional estimate gives a
bound $(2^{-1968})^{n/324}$ on the probability that the entire
subset is bad. This does not require independence. There are at most
$2^{n+1}$ subsets and at most $8^n$ paths of length $n$ starting at
$y$. A minimizing path is simple by strict positivity. If fewer
than $n/4$ vertices are bad, more than half the edges have both
endpoints good and the length is at least $nt/64$. Thus for graph
distance at least $d$,
\[
 \Pr(f(x)<dt/64)
 \le \sum_{n\ge d} 8^n 2^{n+1} 2^{-1968n/324}
 \le \frac83 4^{-d}.
\]
On the complementary event (20) and (16)'s endpoint moments give
an expectation at most $16 B(g)e^{-dt/64}$. On the exceptional
event use (16) directly in Cauchy–Schwarz. Altogether
\[
 \boxed{\displaystyle
 \mathbb E_{\mu_m}\|(D^{-1})_{xy}\|
 \le B(g)\left(16e^{-dt/64}+\sqrt{8/3}\,2^{-d}\right).}       \tag{21}
\]
The same estimate times the finite Clifford and clover coefficient
bound applies to (13). It costs no volume factor even at $m=0$.
The two mechanisms (19) and (21) use different exceptional events.

For the positive measure in §4, (21) implies exactly
\[
 \mathbf1_{[0,t/64)}(aH)\,S_{\mu,\alpha}(x)\Omega=0
\]
for every original component and reflected adjoint. In fact for
$s<t/64$ the spectral mass through $s$ is at most
$C B(g)(16e^{-d(t/64-s)}+\sqrt{8/3}\,e^{-d(\log 2-s)})$
for arbitrary $d$ by the first line of (11). Let $d$ grow, then
take the union of those intervals. This is a spectral exclusion
for the **current applied to the vacuum** at each spacing. No mass
gap for all physical states is asserted. In physical energy units
the threshold is $2^{-148}/(a M(g)^2)$. On the stated logarithmic
trajectory it tends to infinity, since $M(g)\le C(1+\beta)^3$.
Thus the preceding decoupling conclusion holds already below any
fixed finite physical energy at sufficiently fine spacing. The
positive real-part step specifically uses $m\ge0$. No inference
is made for a negative critical mass.

Run from the repository root:

```sh
python3 -I -B n1/research/joint65_20261211/wilson_1212/check_vacuum_zero.py
```

The checker addresses geometry, the finite resolvent, cofactor
identity and exponents. The gauge expectations and spectral limits
require the proof.

