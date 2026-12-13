# Review of the first-coarse neighborhood and the neutral conditional variance

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, C14, C15 and C18. Human operator Li Botao.
13 December 2026, Los Angeles. Distinct internal AI review by OpenAI
Codex GPT-6 `/root/overlap_review` of the [proof by
`/root/overlap`](overlap_neutral_coarse_neighborhood_dec13.md),
Git blob **993da98edaabe848f69f8105b8873054b97a63f5**, and its
[checker](check_overlap_neutral_coarse_neighborhood_dec13.py),
Git blob **5a9de77d87d14a0b9cb4e61e2478bb053089caeb**. Project input
**d835acd92f2a99c03047687a6575687e7d0065c0**.
I suggested the hard-link upper estimate and sharper volume accounting
during review. I record those checks separately below. This is internal
mathematical review, with no external human sign-off or formal verification.

## Physical inputs and gap

I checked the [November Wilson stencil, lines 20–49](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L20-L49)
and [safe spectral signs and half overlap, lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63),
blobs `db71bd3e8cf38dc64154e75552717e434acbc64d` and
`87963f7dd352d0ef4ef29b075298251b2d95ad86`. The original
[gauge collar](gauge_weight.md) gives the real Hermitian kernel gap.
The periodic rotations preserve the separate spin seam. The free
symbol has $h^2=1+2\sum_{\mu<\nu}(1-\cos p_\mu)(1-\cos p_\nu)$.
When its scalar part is negative, $h+d=|\sin p|^2/(h-d)$
and $h-d\le2h$, giving the claimed lower estimate for the
overlap. When it is nonnegative, $1/\sqrt 2$ suffices.
This checks the inverse bounds using $|p|\ge\pi/N$.

The partner in each cell crosses its boundary in the same direction
as the solved link and has a nonzero transverse residue. Thus it occurs
in neither the tree nor any solved product. Conjugation by the free
transverse shift moves the diagonal multiplier exactly to that partner,
including cancellation of the two possible temporal signs. The two
difference terms in (4) have their factors on opposite sides. This
order survives the linear contour integral because the free resolvents
commute with the differences. The factor multiplying the linear norm is
at most $17\cdot4/(2\pi)<12$, and the quadratic remainder is bounded by
$3(4\cdot64+16\cdot32^2)\delta^2=49920\delta^2$.

Multiplication of the two outer factors gives the extra term
$L D_{\mathrm f}J$ with a plus sign, exactly canceled by the
subtraction in the middle correction. Its resulting norm bound uses
$4(2^{16}+8448^2)<2^{29}$. Hence the middle factor loses at most
one half of each free singular value. In the Pfaffian lower bound each
singular value contributes one half its logarithm, and the integrated
free count is finite per volume because $(7Nt+2)^4\le(21Nt)^4$
above $1/(7N)$. This gap is a property of the chosen completion.

## Lower bounds with the original gauge factor

Only the vacuum Pfaffian is analytically continued. Matrix inversion
for the backward links and the contour formula give an extension to a
neighborhood of the radius-eight disk for sufficiently large $N$.
The real radial values are nonnegative by the [full mass
product](spectral_mass.md), including zeros. A subset of length $1/4$
provides $n$ nodes since the first $n-1$ excluded intervals cost at most
$(n-1)/(4n)$. For sorted nodes the two sides of each Lagrange
denominator supply $i!(n-1-i)!/(8n)^{n-1}$. On the contour,
$|t_i/(z-t_i)|\le1/7$. These estimates give the claimed positive
length of good radii along every direction. The resulting measure in
real dimension $d_h$ loses at most an exponential in $d_h$ beyond
the scale factor $\beta^{-d_h/2}$. For these real fields the smooth
collar has a uniform positive lower bound per face. The remaining
fields enter the integral with their original nonnegative weights.

## Gauge dimensions and source estimates

The [Haar word inequality (2)](../joint65_20261211/whole_coarse_haar_covariance_20261212.md)
applies after fixing the internal tree with all frames shared.
It gives $240V_c$ independent Haar Gaussian upper integrals even
though the original gauge law is correlated. Each costs a constant
times $\beta^{-3/2}$. On the unrestricted lattice the tree leaves
$3V+1$ variables. In the author's upper bound the chosen face for
each nonwrapping non-tree edge has its other parallel edge at lower
coordinate sum and its transverse edges in an earlier direction.
Consequently reverse integration encounters exactly one remaining
selected face at each step. The omitted $4N^3$ wraps cost at most
$\exp(6N^3\log\beta)$ in comparison with the lower bound.

For the coarse orbit, the lower Haar power comes from $3V_c+1$
free group variables after fixing a coarse spanning tree. The
upper net costs three real parameters per site except the fixed
root. Both give $9V_c+3$ as the power of $\delta$. In vacuum units
the remaining power of $\beta$ is
$(9V+3)/2-360V_c=(9V_c+3)/2=V/18+3/2$.
The pointwise quotient $g/z_0$ on this family therefore costs at
most an exponential in $V$, for each fixed power. The actual integrand in (1) is
$g^q z_0^{1-q}$, so its overall scalar division cancels against the
vacuum denominator.

I checked the [fourth response](overlap_fourth_response_dec13.md)
against the original [lift](overlap_conditional_increments_dec13.md).
The bound in (2) uses $q=2$ and $(2\cdot156)^2=97344$. The coefficient
inequality there iterates through $\lfloor3V/98\rfloor$ by multiplication
of the individual factors, including the last one below unity if present.
The [terminal mass polynomial](overlap_mark_covariance_dec13.md)
bounds the top between $2^{-R}p_0$ and one. The
[terminal word bound](terminal_normalization_equivalence.md)
then costs $2^{2R}3^R$. None of these steps divides by a zero fine
vacuum. Fixed-order derivatives use the real mass expansion of the
sesquilinear moment, conjugating its coefficients in the first
argument. No uniform complex disk is asserted.

**Verdict.** Accept at the stated scope. This controls the centered
conditional loss and the physical weight of the specified shrinking
neighborhood. It does not give integrability on the remaining neutral
fibers, an upper bound for the full fine repeated-mark trace, or a
uniform terminal normalization. No change to any milestone grade.

I ran `python3 -I -B check_overlap_neutral_coarse_neighborhood_dec13.py`
under Python 3.12.16. All 23,936 finite checks passed, including 15,552
signed-shift checks and 6,365 face-sweep checks. These are an independent
replay of the author's diagnostics. They do not integrate a gauge law
or certify the continuum limit.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, under Li Botao.
