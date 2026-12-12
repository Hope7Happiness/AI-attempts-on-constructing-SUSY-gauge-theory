# Common bare parameters across volumes and a simultaneous limit of the two thermal laws

Li Botao (李博滔), operator. ChatGPT GPT-6 /root, internal AI author.
Input 96521ccab2fe4edeb7b144998da93f2a101f5bf7. Issues #270 and #305.
B09 on Wilson–Majorana, overlap B02/B03/B09/B10, distributional input
for both routes. Each normalized reading uses its own action, spin basis,
reflection, unmodified measure and regulator. All claims here are for
the unfluxed thermal problem. The scaling limit obtained below is free.
The proof concerns simultaneous limits at sufficiently small coupling,
with no lower bound on that coupling in terms of the spacing.

## 1. Quantifiers and the two actual calibrations

In the length unit of the [volume fit](../../overlap_adjoint_20261205/fixed_distance_ward_volume.md)
take inverse spacing $n=32\cdot3^j$, $j\ge1$. Take physical side $L$
a positive integer, period $N=nL$ in each direction. There are
$J(n)\to\infty$, $1\le J(n)\le n$, and a single choice $0<g_n<e^{-n}$
independent of $L$ for which all the following assertions hold. At
each $n$ they hold on the full window $1\le L\le J(n)$, eventually
in $n$ for the asymptotic statements. The same $g_n$ is used on both
routes. The dimensionless Wilson mass is one value depending only on $n$,
the overlap mass is zero. The limits include every fixed physical
box, and **any** simultaneous $L=L(n)\to\infty$ in the window.

First use [the compact Wilson theorem (1)–(3)](../../wilson_compact_ward_root/README.md).
For the full $\chi$ at $L=1$, $t=n/3$, choose the exact simple root
$m_{*,n}(g)$ in $[-M/n^4,0]$ with $M>\beta_\chi$ fixed as in that
theorem. Take this same bare mass on all boxes at that spacing.
For $O=\chi,\chi^E,\chi^B$ on each box test both $t=n/3$ and $t=N/3$.
The actual quotient is
$$
 \mathfrak m=(s_2\tau_1-s_1\tau_2)/(c_1\tau_2-c_2\tau_1).
$$
The [November mass readout, lines 61–66](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/MassiveCompletion/PCACReadout.lean#L61-L66)
needs the nonzero denominator. Here the input is the signed thermal
two-projection determinant, with both current stencils. For each
fixed $L$, $t/N$ is exactly $1/(3L)$ or $1/3$. Over the indicated
mass interval $z=Nm$ satisfies $|z|\le ML/n^3$. The ordered limit in
the compact theorem is uniform on $|z|\le1$. Consequently for any
integer $h\ge1$, all sufficiently large $n$ work for all $1\le L\le h$
and all the finitely many tests, after $g$ is taken sufficiently
small at that $n$. Specifically one can require
$$
 N^9\delta/g^4\ge d_h>0,\qquad
 |N\mathfrak m-z|\le 1/h,\qquad
 |n\mathfrak m|\le M/n^3+1/(hL).
 \tag{1}
$$
Take $d_h$ one quarter of the minimum of the finitely many strictly
positive limiting determinants at $z=0$, using continuity there.
The compact convergence at fixed $N$ on this interval follows also
from polynomial convergence of the minor coefficients and the nonzero
limiting denominators. We may require $|n^4 m_{*,n}(g)+\beta_\chi|\le1/h$
by (3) at side one. Take increasing thresholds for $h$, chosen at
least $h$, and set $J(n)$ to the last threshold index reached.
This yields (1) with $h=J(n)$. The finite number of initial spacings
before the first threshold may be dropped. No equality of finite-cutoff
roots for the three probes is assumed.

For overlap require the [two residue inequalities](../../overlap_adjoint_20261205/fixed_distance_ward_volume.md)
$c_2/g^2<0$, $\tau_1/g^2>0$ for every integer $3\le t<N/2$,
by further decreasing the upper threshold on $g$ for this finite list.
The exact massless equations $c_1=s_2=\tau_2=0$ then give $\delta>0$
and $n\mathfrak m=0$. The source proof uses quaternionic multiplicity
and index divisibility on singular fields. One can simultaneously
avoid zero determinants at all the other finite $L$ for the overlap
fit: at each $n$ discard the countable union of isolated zeros of the
nonidentically zero entire undivided readings in $4/g^2$. The residue
argument applies for even $N$ divisible by six, since the only spatial
mode singled out is $(2\pi/N,0,0)$. The extra exclusions never exhaust
an interval. We make no Wilson assertion outside the window.

## 2. The source and positivity estimates use that same choice

The [canonical Wilson functional](../../stage35_followup_20261124/sources/wilson_source_compatibility.md)
applies since $M/n^4\le1/2592$ eventually. It gives strict positivity
of the thermal denominator, the hopping-variable Jacobian and the
exact physical trace with diagonal contacts, despite possible signed
backgrounds. The transfer reflection applies on its own slice algebra.
For overlap take the [weighted prelimit comparison](comparison.md).
For every $N=nL$ in the window require $E_0<z/2$ there and the bound
(3) with $A=e^{N^2},k=N$ at most $e^{-N^2}$ in magnitude. Here $z$
in that comparison is the free Pfaffian. These are finitely many
additional small-coupling conditions. In particular at fixed physical
source degree, engineering rescaling and all polynomial site sums,
the negative part vanishes before any use of continuum reconstruction.
The prelimit temporal norm and signed shift are (3), (7)–(12) of
[the temporal forms](../../overlap_adjoint_20261205/sources20_temporal_forms.md),
or the action-weighted coefficient bound (1) of the comparison. For
the latter, time sums have the sum of the absolute profile weights as
operator bound. The pure expectation $H_k$ and (2) there also bound
the actual functional by $A H_k\|M(1)\|_2/z$ plus the displayed error.
At fixed $N$ these formulas control the full exterior algebra.

For the two routes impose one more finite list at each $n$. Work in
adjoint frames using paths to one root, and make singlet contractions.
Require the normalized expectation of each coordinate word in
$F/g,\lambda$ of total length at most $N$, with paths of length at most
$N^3$, to differ by at most $e^{-N^2}$ from its fixed-box central law.
Include repeats, reflected paths and all orders. Equivalently average
the open residual indices over global color at the root. For reflection
of two singlets connect their roots by an auxiliary path. The invariant
contraction of each singlet is unchanged. This is a finite list even
without a bound on the number of entries equal to a given coordinate
other than the length restriction.

For overlap the assertion follows from the
[central theorem §§1–4](../graded_1212/ward/central_holonomies.md).
For Wilson use exactly the same gauge charts with collar factor one.
In the proof off the central charts, Wilson minors and their mass
derivatives are uniformly bounded for each fixed $N$ and $|m|\le M/n^4$
by polynomiality on a compact set. In the charts their limit is the
free thermal minor at that mass. All terms in the mass polynomial
converge separately under the same Gaussian domination, hence convergence
is uniform on this interval. The free denominator is strictly positive:
in the temporal antiperiodic grid with even $N$ the imaginary kinetic
vector has nonzero time component, hence the free operator is invertible
for real mass, and the orientation is positive at large positive mass.
Its minimum is positive at each fixed box. Thus the approximation here
is to the free Wick law at the **actual** $m_{*,n}(g)$, independent of
the same constant-field mixture and Gaussian periodic curls as on the
overlap route. In particular the choice of the root after specifying
the joint thresholds causes no circular estimate.

All these constraints hold on a punctured interval with the countable
exclusions in §1. This proves existence of the simultaneous choices.
A fixed total polynomial cost in $N$ times $e^{-N^2}$ tends to zero.
Hence the approximations apply also after any fixed number of finite
differences, engineering rescalings and sums over all insertion sites.
There is no finite-degree truncation in the limiting hierarchy.

## 3. Quantum identities and boundaries

The Wilson links in the action are nearest-neighbor shifts. For overlap
the [range error (33)–(34)](../../overlap_adjoint_20261205/sources20_temporal_forms.md)
is $512(1023/1024)^p$ at range $1+2p$ on the full support. Both apply
on every chosen box. Use the [Wilson current identity (19)–(22)](../../stage30_20261124/wilson/ward/current_and_ward.md)
and the [overlap Majorana transformation §7](../../overlap_adjoint_20261205/measure_and_chiral.md)
without removing the Wilson breaking or the overlap Jacobian. More
explicitly, let $A$ in this paragraph denote the infinitesimal matrix
$i\alpha\gamma_5$ on Wilson and $i\alpha\,\mathrm{chir}(1-D)$ on
overlap, where $\alpha$ is a site multiplication. For a polynomial $P$
let $\delta P$ replace one spinor at a time by $A\lambda$, summing
all slots in order. With $D$ now the corresponding operator including
its bare mass, the change $\lambda\mapsto e^{uA}\lambda$ gives
$$
 0=\left\langle\delta P-\operatorname{Tr}(A)P
 \ \pm\ \tfrac12 P\,\lambda^T(A^T CD+CD A)\lambda\right\rangle .
$$
The plus is overlap and the minus Wilson. The three terms are respectively
the derivative of the insertion, of $\det(e^{uA})^{-1}$ and of the
quadratic exponential. On Wilson the trace is zero. At constant $\alpha$
the bracket is $2i\alpha C\gamma_5(m+W)$, since the gamma derivative
anticommutes with $\gamma_5$ and the scalar Wilson term $W$ commutes.
On overlap at constant $\alpha$ the bracket is
$i\alpha C(\mathrm{chir}\,D+D\,\mathrm{chir}-2D\,\mathrm{chir}\,D)=0$
by the full sign square, leaving the trace term. For nonconstant
$\alpha$ the displayed matrix formula retains its order. This identity
is polynomial before taking any quotient. All saturated sectors and
marked contacts remain. [Overlap normalized blocking §4](../../overlap_adjoint_20261205/uv20_exact_blocking.md)
and the Wilson compatibility theorem transport an entire marked
polynomial, including its lower-degree terms. Neither argument allows
one to replace the transported product by a product of separately
transported insertions.

Gauge time is periodic with its holonomy integrated. Spin time is
antiperiodic for every numerator and denominator, with the signed seam
moved out of any fixed compact chart when taking the whole-space
limit. A periodic spin prescription would compute the parity-inserted
Wilson trace or a different overlap polynomial. No such quantity
divides a reading. Our infinite-volume prescription is the expanding
window or the iterated fixed-physical-torus limit below. The separate
[spatial theorem](spatial.md) uses a positive mass.

## 4. Simultaneous spacetime limits, including elementary contacts

Use $n^2 F/g$, $n^{3/2}\lambda$, and $n^{-4}$ per integrated site.
The constant curvature $B$ in the central calculation survives at
finite physical side. Its entire law after scaling depends only on
$L$, since the Gaussian scale in each conditional range is $N^{-2}$
and the angular mixture is independent of $N$ after rescaling its six
variables. In particular
$$
 \mathbb E\|n^2 B\|^{2k}=L^{-4k}\prod_{i=0}^{k-1}(6+2i).
$$
Keep it at fixed $L$. It vanishes in each positive moment at infinite
side. The other clover covariance is the periodic double curl in
[the symbol calculation §3](../graded_1212/tangent.md), including both
four-leaf averages, zero at zero frequency. Write $p$ for physical
frequency on the $2\pi/L$ grid with the temporal half-step for
spinors, $k=p/n$ in the lattice zone. Each pair has Fourier sum
weight $L^{-4}$ and symbol given by the dimensionless double curl
or the following spin matrices:
$$
 \frac1n
 \frac{ i\sum_\mu\gamma_\mu\sin k_\mu-m-\sum_\mu(1-\cos k_\mu)}
 {(m+\sum_\mu(1-\cos k_\mu))^2+\sum_\mu\sin^2 k_\mu}\,C,\qquad
 \frac1n\left(1-\frac{i\sum_\mu\gamma_\mu\sin k_\mu}
 {\sqrt{b^2+\sum_\mu\sin^2 k_\mu}+b}\right) C,\qquad
 b=-1+\sum_\mu(1-\cos k_\mu).
$$
Indeed Wilson uses $(CD_W)^{-1}=-D_W^{-1}C$, while overlap uses
$-(CD)^{-1}=D^{-1}C$. The engineering factors leave $n^4/N^4$
for curl and $n^3/N^4$ for spin. Away from $p=0$ the limits are the
continuum double curl of $\delta_{\mu\nu}/|p|^2$, and respectively
$i\gamma\cdot p\,C/|p|^2$ and $-2i\gamma\cdot p\,C/|p|^2$.
The double curl is bounded by a constant. Both spinors are bounded
by $C'/|p|$ throughout the grid: near zero use
$\sum\sin^2 k_\mu\ge c|k|^2$ and the norm of the Wilson inverse,
and for overlap use $\omega^2-b^2=\sum\sin^2 k_\mu$ with
$\omega=\sqrt{b^2+\sum\sin^2 k_\mu}$. Outside a fixed ball use
compactness and absence of other zeroes at mass zero. In particular
$n|m|\le M/n^3$ and $n|m|/|p|\le ML/(\pi n^3)$ on the thermal grid.

For a joint smooth compact test of $d$ slots in a coordinate chart
there is no need to exclude coincidences. Expand each finite Wick
pairing and integrate all sites. There is one frequency per paired
edge, assigned with opposite signs at its two endpoints, and zero
for the constant slots. For each edge apply discrete summation by
parts $r$ times in the largest frequency component at one endpoint.
The multiplier has modulus $2n|\sin(p_j/(2n))|\ge 2|p_j|/\pi$.
Bound directly if $|p|\le1$. Distinct edges use distinct slots, so
for a test supported in a fixed compact product box the absolute
sampled transform is bounded by
$$
 C_{d,r,\mathrm{supp}}\max_{|\nu|\le rd}\|\partial^\nu f\|_\infty
 \prod_{\rm edges}(1+|p|)^{-r}.
$$
Each scaled difference is bounded by the matching derivative using
the integral over its unit-step interpolation. For torus tests use
periodic or signed charts and a finite partition. Each differentiated
field adds at most one power of $|p|$ per derivative. Taking
$r=6+$ the total derivative order makes all pair sums uniformly
absolutely convergent: a shell of radius $R\ge\pi/L$ has at most
$C(1+LR)^4$ frequencies up to $2R$. The small-radius dyadic sums
are bounded by constants times $R^3$ for spin, $R^4$ for curl.
On a fixed compact annulus use ordinary sample convergence and
uniform symbol convergence. This proves convergence in distributions,
with coincident elementary contacts, both at fixed $L$ and along every
expanding window. In the latter case $L^{-4}\sum_p$ converges to
$\int d^4p/(2\pi)^4$ on the annulus. All Wick signs are those of
the original ordered words. The uniform estimate is for independent
field slots. It does not restrict a singular distribution to a
composite diagonal.

There is also pointwise convergence with scaled differences at mutually
separated physical positions. On a smooth dyadic frequency shell of
radius $R$, the spin symbol has derivatives of order $j$ bounded by
$C_j R^{-1-j}$ and the curl by $C_j R^{-j}$, with one extra $R$ per
field derivative. For Wilson divide the sine and mass terms by $R/n$
on the rescaled annulus. The mass parameter there is $nm/R$, bounded
as above. For overlap use the rationalization just given. The smooth
remaining periodic zone has $R=n$ and the same estimates. For a
separation $x$ in the centered cell take a component
$|x_i|\ge |x|/2$. In the frequency sum a one-step difference gives
a factor $|e^{2\pi i x_i/L}-1|\ge4|x_i|/L$. For $R$ above a fixed
multiple (depending on the number $j$ of differences) of the mesh,
the differenced multiplier is bounded by the derivative bound times
$(2\pi/L)^j$ by repeated integration. The excluded first shells obey
the absolute bound and $R|x|$ is bounded there. Periodic wrap has no
boundary term since positions are lattice points. Thus the absolute
shell contribution is at most
$$
 C_j R^{d'}(1+R|x|)^{-j}
$$
with $d'=3$ for spin and $4$ for curl, plus derivative order. Summing
the tails with $j>d'$ and then passing on compact annuli proves the
claim. Separated products of local currents use this argument because
each current has one spinor and one curvature with no internal pairing.
Their free-space current actions are computed in [the Wilson proof](action/README.md)
and [the overlap proof](../graded_1212/algebra/README.md).

For positive-time products of separately smeared fields contracted
as singlets within each half, use paths and clover leaves inside their
own half. The overlap bound in §2 passes to the limit. On Wilson one
can take slice words and their transfer products, or use the resulting
whole-space kernels directly with the reflected positive spin projection
of [the Wilson calculation](action/README.md) and the transverse curls
of [the overlap calculation §4](../graded_1212/tangent.md). These
whole-space checks also cover electric curls. All results retain the
distinct field normalizations. They give no common interacting scale,
uniform conditioning on the prescribed logarithmic trajectory,
or coincident multi-current renormalization.
