# The anomaly-corrected quartic on unrestricted first-block gauge data

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap B08.5 and C15–C17.
Human operator Li Botao. OpenAI Codex GPT-6 /root/chiral, 16 December 2026.
Input main `125b45d224da4b2048b0c9db72365ae645ed1376`.

Use [the chiral sum rule (1)–(4)](overlap_quartic_chiral_flow_dec16.md)
at $b=3$, $\beta\ge960^2$. Retain **all** coarse links with their
original probability from the lifted density body
$3^{-6V_c}\operatorname{Pf}(C[D+Q^*Q])\,d\mu_\beta$. Here $V_c$ counts
the coarse cells. Use $M,V$ conditional on the coarse links. In tree
coordinates $Q$ is constant, and site frames cancel in the retained
kernel by gauge covariance. The original fine frames remain integrated.
Write $\mathbb E$ for the whole lifted probability,
$d$ for periodic coarse graph distance, and $\|\cdot\|_{\rm HS}$
for the Hilbert–Schmidt norm. Define
$$
 \tau=2^{-22},\qquad
 h_\beta=\frac{22000+12\log(\beta)/V_c}{\beta},\qquad
 L_*=(6\cdot312^2)^2\cdot192\cdot1536.
$$
For arbitrary cells $X,Y$ we claim
$$
 \boxed{\displaystyle
  \mathbb E\|V_{XY}\|_1\le
        32L_* h_\beta e^{-\tau d(X,Y)/8}.}                        \tag{1}
$$
The norm on the left is trace norm of the twelve-by-twelve block.
Thus this controls the actual combination of the traced logarithmic
four-gluino term and index covariance in the chiral identity. It
also controls arbitrary gauge-dependent unitary dressings of the
two endpoints. It does not require a gauge-dependent inverse on
the massless kernel.

Draw two conditionally independent hard copies $U,U'$ at common coarse
links and original site frames. Use $\Delta$ for their difference.
The [whole-coarse Haar proof (10)–(11)](../joint65_20261211/whole_coarse_haar_covariance_20261212.md)
gives
$$
 \mathbb E\sum_e\|U_e-U'_e\|^2\le1536V_c h_\beta ,
$$
with fundamental operator chords. For any real coarse function $f$
with nearest-neighbor differences at most one, use the exponential
similarity of §4 of the chiral sum rule. Its deterministic bounds
use only the original collar and first-lift gap, valid for both
copies. Each oriented hopping block has spin rank two and at most
three colors, with adjoint chord at most twice the fundamental chord
and similarity factor at most two. The two orientations have distinct
matrix positions on the fine periods of at least six. Hence
$$
 \|(\Delta H)^f\|_{\rm HS}^2\le
 2\cdot6\cdot16\sum_e\|U_e-U'_e\|^2.
$$
The ordered resolvent differences with both endpoints weighted give
$\|(\Delta D)^f\|_{\rm HS}\le(4/\sqrt2)\|(\Delta H)^f\|_{\rm HS}$,
$\|(\Delta A)^f\|_{\rm HS}\le2\cdot312^2\|(\Delta D)^f\|_{\rm HS}$.
In particular
$$
 \mathbb E\sum_{X,Z} e^{2\tau(f(Z)-f(X))}
            \|(\Delta A)_{ZX}\|_{\rm HS}^2\le L_*V_c h_\beta.       \tag{2}
$$

For each of the four coordinate circles, choose $f$ to be its distance
to a uniformly translated origin, independent of the gauge variables.
For displacement of length $d$, one coordinate displacement has
length $l\ge d/4$. Write $m$ for that circle's period and choose
orientation so the displacement is positive. When $l<m/4$, all
starting coordinates in $[0,m/2-l]$ have distance increase $l$.
When $l\ge m/4$, starting coordinates $x\in[0,l/4]$ have distance
increase at least $l/2$: even after the turn at $m/2$ the increase
is $m-l-2x\ge l/2$. The fraction of integer starting points is
at least $1/16$ in both cases. Thus for a uniformly chosen coordinate
and origin the expected exponential factor in (2) is at least
$e^{\tau d/4}/64$. Coarse translation invariance of the pair law
restores the thermal seam by site signs, which leave each block norm
unchanged. Applying (2) and removing the common $V_c$ yields for
every column cell $X$
$$
 \mathbb E\sum_Z e^{\tau d(X,Z)/4}
             \|(A-M)_{ZX}\|_{\rm HS}^2\le32 L_*h_\beta .           \tag{3}
$$
The factor one half comes from conditional independence of the two
copies. This bound also holds with the squared norm replaced by the
**sum** of squared increments of conditional means along any nested
sequence starting at the coarse links, by entrywise orthogonality.
The positive conditional identity
$V_{XY}=E[\sum_Z(A-M)_{ZX}^*(A-M)_{ZY}]$ now gives (1): apply
the trace norm product inequality, split
$e^{\tau d(X,Y)/8}$ across both factors by the triangle inequality
and use Cauchy–Schwarz in $Z$ and the full gauge probability.

This annealed estimate controls fluctuations around the actual
conditional mean. The bound on the mean relative to the free theory
in (5) of the companion note still requires identity coarse links.
The physical vacuum after the last Berezin integral has a different
weight. Neither an all-depth physical normalization nor locality of
the uncontracted four-point function follows.

Run `python3 -I -B check_overlap_quartic_full_fiber_dec16.py`
for exact discrete checks of the weighting argument and constants.
