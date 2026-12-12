# One spatial limit for all bounded local overlap words with an explicit reflection error

Li Botao (李博滔), operator. ChatGPT GPT-6 /root, AI author.
Issue #305, B07 and B02/B03, adjoint overlap.
Input 96521ccab2fe4edeb7b144998da93f2a101f5bf7.

## 1. Statement and mass scope

For inverse spacing $n=32\cdot3^j$, choose **any** dimensionless mass
$0<m_n\le n^{-2}$. This gives $0<n m_n\le1/n$ in engineering units.
No statement about an interacting renormalized mass is intended.
There are sufficiently large finite $\beta_n$, an even thermal period
$T_n>8n^2$, and a lower spatial size $S_n>8n^2$ such that for every
even cubic spatial side $S\ge S_n$ the following bounds hold. $\beta_n$
can simultaneously satisfy all small-coupling requirements of the
[massless window](joint.md). The mass in this theorem is positive
at **every** fixed spacing. We prove no infinite-spatial-volume
compactness at identically zero mass.

Use the original [temporal forms (1)–(12)](../../overlap_adjoint_20261205/sources20_temporal_forms.md)
with the literal November sign, positive exponent, $D_m=m+(1-m)D$,
antiperiodic spin and periodic gauge links. Take the union of the
gauge-invariant subalgebras on finite spatial regions times the thermal
circle. The coefficients are arbitrary bounded Borel functions of the
links there, and the spinors are any ordered polynomials on those
sites. Impose invariance on the entire polynomial. All contacts use
the actual product, or equivalently [the whole chart](compatibility.md).
Use $A(P)$ for the sum of sup norms of the coefficients in the ordered
monomial basis and $d$ for maximum degree. For every word,
$$
 |\langle P\rangle_{m_n}|\le A(P)m_n^{-d/2}.
 \tag{1}
$$
For a gauge-invariant positive-half polynomial with $P,\Theta P$
supported in the cube of radius $n^2$ about the cut at $1/2$,
$$
 \langle\Theta P\,P\rangle_{m_n}\ \ge -e^{-4n^2} A(P)^2 .
 \tag{2}
$$
For the rest use $-m_n^{-d}A(P)^2$ by (1). Both apply to sums with
arbitrary independent profiles, using the sum of absolute weighted
budgets. This covers every fixed compact physical support eventually,
and every finite number of integer shifts in the positive half.
In particular (2) vanishes uniformly on $A(P)\le e^{n^2}$. A
coefficient with larger cost must retain that cost. The theorem
concerns bounded physical words, including both parities and both
chiralities, and does not assert a bound independent of source norm.

At each $n$ one common subsequence $S\to\infty$ gives a limit on
this entire algebra. All displayed estimates persist. No choice
of the spatial subsequence depends on the source. We first prove
the asymptotic approximation needed for (2).

## 2. Local total variation, first with positive mass held fixed

Fix any $0<m\le1$. Let $\beta\to\infty$ with all four periods even
and at least $\beta$; there is no upper aspect-ratio constraint.
For **each fixed finite nonwrapping rectangular patch** the local link
marginal under the normalized massive vacuum differs from the one under
the normalized pure gauge law by a quantity tending to zero in total
variation. This stronger mode of convergence is needed for bounded
tests with no common modulus of continuity.

First verify weak convergence of scaled tree coordinates to the same
Gaussian law. We use the proof of the [open-box comparison](../../overlap_adjoint_20261205/open_box_pressure.md)
and [local loop law](../../overlap_adjoint_20261205/running_local_wilson_law.md),
with the following changes to their hypotheses. Tile each axis
independently in lengths between $\lfloor\beta^{1/32}\rfloor$ and
twice that value. The bounds on discarded faces, crossing cost and
rank difference are volume times a constant divided by this length.
The proof of the box comparison (1)–(3) only uses this partition,
$\beta\to\infty$ and that the periods admit the partition. For the
periodic projection limit take rectangular Fourier sums instead:
the curl projector is bounded, smooth off zero and the fraction inside
a ball of radius $\epsilon$ is at most $C(\epsilon+1/\min(S,T))^4$.
Thus the Lipschitz concentration proof through the pure-gauge
exponential bound in the loop law holds with these periods.

For precision, the vacuum change to fixed $m$ costs subexponential
weight in **volume** about a common scalar. The positive Pfaffian has
logarithm
$$
 \tfrac14\operatorname{Tr}\log(D_m^\dagger D_m),
 \qquad m^2 I\le D_m^\dagger D_m\le I .
$$
For a given $\epsilon>0$ approximate the logarithm uniformly on
$[m^2,1]$ by a fixed polynomial, then replace $D$ and $D^\dagger$
in that polynomial by [finite range polynomials (33)–(34)](../../overlap_adjoint_20261205/sources20_temporal_forms.md).
The errors in normalized trace are at most $\epsilon$ by taking
successive errors sufficiently small, since the dimension is $12V$
and a product difference telescopes. Each approximate diagonal
trace is a bounded continuous function of finitely many closed
adjoint paths. If all nearby plaquette chords are below a sufficiently
small constant it differs from the identity-link value by at most
$\epsilon$ by finite plaquette fillings. The fraction of exceptional
sites is bounded by a constant depending on this approximation times
the mean squared plaquette chord. Where that mean is at most
$\beta^{-1/2}$ the normalized log Pfaffian therefore differs from
its free value by at most $3\epsilon+o(1)$. On the complement the
pure probability is at most
$\exp(-c V\sqrt\beta+C V(1+\log\beta))$: remove the peak, bound
the numerator by the Wilson exponential and bound the denominator
below with every link in a ball of radius $1/\beta$ about identity.
The Pfaffian is between $m^{6V}$ and one. Thus for an event of pure
probability at most $e^{-c'V}$ the tilted probability tends to zero,
by choosing $6\epsilon<c'$ and handling the exceptional set separately.
This transfers the loop concentration with $m$ held fixed. Translation
invariance includes the signed movement of the time seam.

Fix a rooted tree of the patch. Each remaining tree-gauged link is
a closed path at the root. The joint law is invariant under common
conjugation, so one may average each bounded Lipschitz test over that
rotation before the preceding argument. It follows that all
$\sqrt\beta\log U_e$ off the tree in this frame converge weakly to
the common Gaussian, using a principal identity chart. The omitted
chart probability tends to zero by tightness of the scaled chords,
and the difference between the scaled log and scaled chord tends to
zero in probability by the quadratic Taylor estimate on compact
scaled sets. The Gaussian is nondegenerate: a linear combination
of the fundamental cycles has one unique off-tree edge per cycle.
A nonzero combination has nonzero Fourier current on a positive
measure set, so the covariance (1) of the loop law is strictly positive.

To upgrade to total variation, work in tree gauge with the unscaled
tree rotations integrated out. This exact Haar change on the patch
extends by rotating all incident links. Tree rotations are independent
Haar variables by gauge invariance for both laws. Use a smooth cutoff
equal to one on the patch when its scaled off-tree logs and all scaled
plaquette chords incident to the patch are bounded by $R$, with support
in the corresponding bounds $2R$, and use the identity chart. The
removed mass tends uniformly to zero as $R\to\infty$ after the large
$\beta$ limit, by the preceding tightness for finitely many loops.
The retained marginal density in scaled logs has bounded $L^1$ norm
of each first derivative, uniformly at fixed $R,m$. Indeed varying
one scaled coordinate costs at most $C/\sqrt\beta$ in original link
length. On the support, differentiation of the Wilson exponential
costs at most $C\beta(2R/\sqrt\beta)/\sqrt\beta$, that of the smooth
collar divided by itself costs at most $C/\sqrt\beta$ near identity,
and the [one-link log Pfaffian bound §4](../../overlap_adjoint_20261205/marked_locality.md)
costs at most $C(1-m)/(m\sqrt\beta)$, zero for the pure gauge law.
Only the affected plaquettes have to be near identity. The logarithmic
Haar derivative is bounded in this chart. Cutoff derivatives are
bounded by $C_R$ times the original density after multiplication
by that density. Integrating all other variables proves the assertion.
The fixed number of derivatives and coordinate ball here can depend
on the patch. A smooth radial cutoff can be taken in squared chord
coordinates.

These bounds imply $L^1$ precompactness: translation through $h$ costs
at most $C_{R,m}|h|$ in $L^1$ by integration of the derivative, so
convolution at radius $\epsilon$ costs at most $C_{R,m}\epsilon$.
The convolutions for fixed $\epsilon$ are bounded equicontinuous on
a fixed compact set and have a finite uniform net. Restore the small
discarded mass and use the common weak limit to identify every limit
point. Equivalently restrict to the principal chart with a vanishing
exceptional part and apply this argument to any diverging sequence.
Thus the scaled densities of the two laws approach one another in
$L^1$. Undoing the scale and restoring the identical independent
Haar rotations proves the asserted link comparison. No limit
interchange uniform down to $m=0$ was used.

## 3. Actual source coefficients and positive comparison on a patch

Fix an integer $n$ and its positive $m_n$ for this argument. Take the
cube in (2), with one tree in each half joined as in
[comparison §2](comparison.md). With this tree fixed, the local
massive covariance converges in probability in this frame to the
identity-link massive covariance of the **same box**, as
$\beta\to\infty$ and every period is at least $\beta$. To see this,
write $D_m^{-1}=(D_m^\dagger D_m)^{-1}D_m^\dagger$, approximate the
reciprocal on $[m_n^2,1]$ by a polynomial and then use the range
polynomials as in §2. Each fixed local matrix entry in the frame is
a finite sum of transported paths, closed by the chosen stems. Their
adjoint matrices tend to identity by the loop estimate. Any larger
finite patch used for the approximation is eventually nonwrapping.
Take the temporal seam away from this patch, keeping signed continuation
at the opposite boundary. The uniform inverse bound is $1/m_n$.
Consequently the expectations of absolute differences for all local
Pfaffian contractions tend to zero, by finite expansion and uniform
boundedness. This use of an inverse is legitimate **only at positive
mass**, where it is an identity for the original positive Pfaffian
times the Wick contraction. No sectors are discarded.

Choose the auxiliary joint law as in comparison §2 on the original
finite torus, but with the **massive** free thermal Wick factor. The
proof there works unchanged by the [massive thermal sign](positive/README.md).
The gauge cut and the far-cut projection work on rectangular periods.
Extend the local half trees to spanning trees of their halves, without
changing any local path. In calculating a patch coefficient, subtract
first the free Wick contraction in the same tree frame, still integrated
against the actual gauge marginal. Its integrated error tends to zero
by the preceding argument. Then change that marginal to the pure one
by §2 at cost bounded by its total variation norm times $m_n^{-d/2}$
for degree $d$, by the Gram bound for unit rows. The frame rotations
keep the row norms one. Both bounds are uniform over scalar coefficient
functions of modulus at most one, even if they oscillate with $\beta$.
There are only finitely many monomials in the patch at that $n$.
Choose a threshold on $\beta_n$ so the maximum of the sum of these
two errors per monomial is below $e^{-4n^2}$ for all periods at least
$\beta_n$. Take even $T_n,S_n\ge\beta_n$ larger than $8n^2$ and fix
$T_n$ as $S$ varies. The positive comparison then proves (2) because
$A(\Theta P\,P)\le A(P)^2$. The same estimates apply to any fixed
translate after moving the tree and thermal signs. In particular the
whole positive-half product is compared, with its normalization.
Equation (1) is the actual massive Gram bound, including coincident
words. These thresholds involve $m_n$ but give one choice at that
spacing for every spatial side in the sequence.

### Strengthening for the original test norm and the uncapped current

One can impose both of the following refinements on the **same**
thresholds. Let $D_n$ in this paragraph count the spin-color coordinates
in the patch, and use (3)–(5) of the temporal forms with $\mu=m_n$.
Require the per-monomial error above to be at most
$2^{-2D_n}e^{-4n^2}$. The number of exterior monomials on the patch
is $2^{D_n}$. Every coefficient is bounded by the pointwise exterior
Euclidean norm and therefore
$
 A(P)\le2^{D_n}\sup_U\|P(U)\|_2\le2^{D_n}\|P\|_{m_n}.
$
This gives (2) with $\|P\|_{m_n}$ in place of $A(P)$.
Uniform local approximation in that norm by words supported in the
patch (or a small remainder in that norm on the full half) is controlled
by the actual bound (6) of the temporal forms.

Moreover allow at most **one** extra untruncated $F/g$ per half
in every term, counting its bounded tensor coefficient but omitting
that curvature from $A$. The comparison then contains up to two
scaled clovers per monomial. Here is the required weighted tightness
argument. Hold $m_n>0$ and $n$ fixed as in §2. For the original weight
with the peak removed, change the Wilson exponent from $-\beta E$
to $-(1-t)\beta E$, where $E=\sum_p(1-\operatorname{Tr}U_p/2)$,
$|t|\le1/2$. The collar is unchanged. Use the same open boxes at
both exponents. The log of the pure partition per site differs from
the sum of the open Gaussian logs divided by $V$ by $o(1)$, by the
upper and lower comparisons in §2 (the Gaussian precisions change
by a factor in $[1/2,3/2]$). The corresponding log Pfaffian tilt per
site differs from its value on the free field by $o(1)$ by the
same trace approximation and exceptional-set estimate. This term
cancels between exponents. There are $3(4V-\#\text{crossing links}
-V+\#\text{boxes})$ real Gaussian coordinates. Consequently
$
 V^{-1}\log\mathbb E e^{t\beta E}\longrightarrow
 -\tfrac92\log(1-t)
$
for the massive and pure laws alike. Take secant slopes at
$\pm t$ and let $t\downarrow0$ to obtain
$\mathbb E(\beta E)/V\to9/2$ for both. Translation invariance in
each orientation and the scaled loop law give lower limiting means
$3/4$ for each of the six deficits at a site: truncate the squared
chord, use its Gaussian variance $1/2$ per color in the operator-norm
basis, and then remove that truncation. Since $6(3/4)=9/2$, each
mean converges. The tail expectation of the excess above a fixed
threshold thus converges to the Gaussian excess expectation by
subtraction of truncated means. This proves uniform integrability
of the scaled squared chords, and hence of the squared clover lengths
by the four-term triangle inequality and $g=2/\sqrt\beta$.

The product of two scaled lengths on the event that one exceeds
$R$ is bounded by the larger squared length on that event. In the
actual and comparison laws the Wick contractions remain bounded by
a finite constant at the fixed $m_n$. First remove the tails at
arbitrarily small integrated cost and then apply the bounded
comparison to the truncated coefficients. This gives convergence
of the per-monomial weighted error, uniformly for all additional
bounded Borel tests, so the same smaller threshold can be imposed
for this finite list of slots too. The positive comparison evaluates
the original, untruncated words. The entropy argument below still
applies since $g_n>0$ is held fixed in that step. In particular,
the actual clover current with factor $n^{7/2}/g_n$ is covered in
one insertion per half. No corresponding high-moment claim is made
here for arbitrarily many uncapped curvatures.

## 4. The same subsequence for Borel coefficients and all contacts

Hold $n,\beta_n,m_n,T_n$ fixed. The full normalized gauge law has
relative entropy at most $C_{\beta_n,m_n}S^3T_n$ with respect to
product Haar. In fact after removing the peak the density before
normalization is at most one, and the partition is bounded below by
$\exp(-C_{\beta_n,m_n} S^3T_n)$ using the same identity-link balls
as in §2 and $m_n^{6S^3T_n}$. For any given finite spatial block
times the thermal circle, pack at least $c_{\rm block} S^3$ disjoint
spatial translates for all sufficiently large $S$. The sum of their
marginal entropies is no greater than the full entropy: project to the
union, then subtract the nonnegative entropy relative to the product
of the marginals. By translation invariance every marginal thus has
entropy at most $C_{\beta_n,m_n}T_n/c_{\rm block}$. Its density $f$
is uniformly integrable, since
$$
 \int_{\{f>B\}}f\le
 \frac{C_{\beta_n,m_n}T_n/c_{\rm block}+1/e}{\log B},\qquad B>1 .
$$
Each signed or complex measure of an ordered spin coefficient on
those links has a density bounded in modulus by $m_n^{-d/2}f$.
Take a diagonal subsequence on a countable uniformly dense set of
continuous tests on each finite block, all coordinate monomials
and the countably many blocks. Every bounded Borel test on that
block can be approximated in Haar $L^1$ by continuous functions with
the same sup bound, by regularity and truncation. Splitting at $f=B$
shows that these approximations work **uniformly** along the
subsequence. This proves simultaneous convergence against all bounded
Borel coefficients, with countably additive marginals (uniform
absolute continuity also passes to the limit).

Each algebraic identity on overlapping blocks, grading, reflected
adjoint, time seam, normalization and lattice translation passes
through this one limit by applying it to the entire word on a
containing block. The chart composition is a finite identity there.
The spatially approximable norm completion in the temporal forms also
extends by (1) or their projective bound (6), using uniform approximation
at fixed $n$. No spatial subsequence asserts uniqueness, a continuous
time generator or a nonzero interacting scale. In particular, (2)
is a bound in a specified norm and region. It does not apply at that
small cost to singularly amplified plaquette derivatives of arbitrary
size, or to words whose supports move to thermal infinity.
