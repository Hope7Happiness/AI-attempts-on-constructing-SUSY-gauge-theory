# A uniform small-field operator for the complete averaged Wilson–Majorana block

**24 November 2026. Fixed-chart operator theorem, submitted for separate
scope review. It does not close C11 by itself: the intrinsic curved-background
chart interface is not proved in this note. The later curved-reference
lemmas are separate evidence. This is also not a statement that the interacting
trajectory stays in the input class.**

## 1. Which exact map and which obligation

The map is the normalized compact kernel in averaged_compact_block.md,
with side three and \(\kappa=1\), together with the original normalized
physical Majorana kernel. It can be inserted while retaining the old
ordered-product Haar variables and then integrating those auxiliary
variables. The original Wilson measure and every original source coefficient
remain identical. The new coarse Haar marginal is generally different
from the old one and is retained as part of the output density. The local
norm in this note controls the full density relative to product Haar,
not the density divided by that new marginal.

The statement below is an operator estimate on an explicitly defined
current-scale class. It does not assume that its outputs belong to that
same class. Establishing a running interaction, mass and coupling for which
that happens is the subsequent induction obligation. In particular the
theorem never resets a generated higher-fermion term to zero.

Fix a flat chart center, including its commuting compact holonomies and
arbitrary root gauge rotations. At each cell use the exact increasing-
coordinate forest gauge change. All removed forest coordinates are retained
as compact Haar orbit variables. The physical density and all original
source rows are transformed by that change.

## 2. The declared critical input class

At scale \(j\) write the full density relative to current Haar and Majorana
measure, in this chart, as the exact expression
\[
 \exp\left[-\frac1{2g^2}(u,H_j u)
            -\frac12\lambda^TC D_j\lambda+V_j(u,\lambda)\right].
                                                               \tag{1}
\]
The scalar normalization outside (1), if any, is retained exactly.
Here \(H_j\) is the actual repeated free gauge family of the new kernel,
and \(D_j\) is the actual repeated free Wilson–Majorana family.
Their kernels include all modes and all aliases. The interaction \(V_j\)
includes its scalar term and every even fermion degree, as well as all
declared original marks. A small current mass coefficient is permitted
inside this interaction. Neither a physical Dirac inverse nor a quadratic
ansatz for the complete density is assumed.

Choose a positive exponent \(a\) so small that
\[
 64a<\min(\tau,\theta,1),
                                                               \tag{2}
\]
where \(\tau\) is the explicit gauge conditional decay rate in
averaged_free_locality.md and \(\theta\) is the fermionic rate in the
preceding free-family proof. Use the stronger connected coefficient norm
of non_gaussian_majorana_interface.md with enough reserved exponents:
take its parameter to be \(4a\), hence input support weight \(e^{32a|Y|}\).
All original source marks retain their declared positive radii.
The canonical exterior norm includes a supremum over all retained compact
forest and root-orbit parameters before their final Haar contraction. It is
not assumed invariant under their unitary action. Original gauge-dependent
source rows retain their complete analytic marked coefficient norm. Only
the universal source Gaussian before such a substitution is independent of
the fluctuating gauge coordinates; a substituted gauge-dependent source
factor remains in the gauge integral.
Set \(h_\chi=2\), choose a positive universal local source radius \(h_\eta\),
and take the input Majorana radius
\[
 h=1+\sqrt{4374\pi^2}+
       K_G(\sqrt3 K_Qh_\chi+h_\eta),                              \tag{3}
\]
with \(K_G,K_Q\) given there at exponent \(3a\).

The current interaction must have norm at most \(\epsilon\) on fine-link
coordinate radius
\[
 s=3g^{7/8},\qquad s\le1/480.                                   \tag{4}
\]
This is a concrete analytic condition on its complete coefficients. It is
stronger than merely bounding the scalar body or its fourth derivative.
It has no hidden volume-dependent parameter. In particular it contains
the unchanged free reference when \(V_j=0\).

The scalar reference in (1) need not be globally defined in one logarithm
chart. Equation (1) is required on the stated local chart domains;
the exact compact density outside them still exists and is integrated
in the complete original block.

## 3. Exact conditional quadratic completion and the GOOD set

Let
\[
 G_j^{\,g}=(H_j|_{\rm forest}+B_3^\dagger B_3)^{-1},
 \qquad u_*=G_j^{\,g}B_3^\dagger\bar u .
\]
The superscript only distinguishes this complete bosonic covariance from
the Majorana inverse. The previous gauge proof gives
\[
 \|G_j^{\,g}(e,e')\|\le5447350464\,e^{-\tau{\rm dist}(e,e')}.       \tag{5}
\]
Its weighted scalar-entry row and column sums, and those of
\(G_j^{\,g}B_3^\dagger\), are bounded by fixed constants obtained by summing
the displayed exponential and using the row and column bounds 3 and
\(1/27\) for \(B_3\). Let \(B_g\ge1\) be either such common scalar-entry
weighted bound at exponent \(32a\), multiplied by four. This defines
\(B_g\) explicitly through (5) and convergent lattice sums; it contains
neither volume nor \(j\).

Write
\[
 u=u_*+g\phi,\quad R=g^{-1/8},\quad r=g^{-1/16},\quad
 |\bar u_{e,\text{coordinate}}|\le\frac{gR}{4B_g},\quad
 {\rm GOOD}=\prod_{e\ {\rm nonforest}}\{|\phi_e|_{\mathbb R^3}\le R\}.
                                                               \tag{6}
\]
There are 244 complete nonforest link variables per cell.
The actual exact gauge/Haar integral is restricted to precisely the set (6);
it is a product of ordinary three-dimensional balls in its independent
coordinates. Its complement is retained as another term in the full block.

On the enlarged complex component radius \(|\phi|\le2R\), (5)–(6) give
a fine-link coefficient radius at most \(2gR+gR/4<s\).
This margin also controls the redistribution of supports under the
exponentially local mean. The quadratic completion is exactly
\[
 \frac1{2g^2}(u,H_ju)+\frac1{2g^2}\|\bar u-B_3u\|^2
 =\frac12(\phi,(G_j^{\,g})^{-1}\phi)
      +\frac1{2g^2}(\bar u,H_{j+1}\bar u).                        \tag{7}
\]
The definition of \(H_{j+1}\) is the exact Gaussian pushforward, so (7)
does not replace an effective Hessian by a new Wilson Hessian.

All measure prefactors remain exact: the coordinate factor \(g^3/(16\pi^2)\)
per nonforest SU(2) link, its full Haar Jacobian, the complete Gaussian
determinant from (7), the constant
\(e^{4/g^2}/Z(4/g^2)\) per coarse link, the full fine Majorana Pfaffian,
and the complete retained/source reference Gaussian in equation (2) of
non_gaussian_majorana_interface.md.

## 4. Uniform control of every nonlinear term

The exact kernel normalization theorem gives, per coarse link,
\[
 324000\,s^3/g^2+5400s^2                                       \tag{8}
\]
for its entire remainder after the quadratic term in (7). Its support
is contained in two adjacent 81-site cells. Every fine site belongs to
at most eight such coarse-edge supports. Thus its rooted coefficient
norm at exponent \(32a\) is at most
\[
 8e^{5184a}(324000\,s^3/g^2+5400s^2).
                                                               \tag{9}
\]
The full Haar logarithm for an individual link obeys
\[
 \left\|\log\left[\frac{\sin(|u|/2)}{|u|/2}\right]^2\right\|_s
 \le s^2\quad(s\le1/2).                                       \tag{10}
\]
For example the sine series gives a norm at most \(s^2/4\) for its
ratio minus one; square it and use the convergent logarithm series.
At most eight oriented incident link supports meet a site, so the
rooted Haar cost is at most \(8e^{64a}s^2\).

The complete non-Gaussian fermion integral in the preceding note supplies
a connected analytic logarithm for \(V_j\), including its scalar term.
At its parameter \(4a\), put
\[
 \epsilon_f=\frac{A_{\rm sub}(a)A_f(4a)\epsilon}{1-8B_f(4a)\epsilon}.
                                                               \tag{11}
\]
Require \(8B_f(4a)\epsilon\le1/2\). The exact constants in (11) are those
of that note. The input support weight \(32a\) becomes \(4a\) after the
fermionic logarithm and \(2a\) after full source substitution. Its input
fermion radius is exactly (3), while the retained output radius is two;
propagating that radius loss is part of the later induction.

Substitution of \(u_*+g\phi\), including every bosonic source path,
has a fixed root-conversion factor. A conservative choice is
\[
 A_g=\frac{128}{a}e^{2a}
       \left(\frac{1+e^{-a}}{1-e^{-a}}\right)^4.                 \tag{12}
\]
Indeed each substituted coordinate has total weighted radius at most
three quarters of its input radius. If a coefficient of bosonic degree
\(n\) has to be rooted on one of its new mean paths, its extra factor
is bounded by \(n(3/4)^n\le\sum_{n\ge1}n(3/4)^n=12\).
The endpoint-distance sum is the displayed fourth power; the finite
coordinate and orientation counts are covered by 128, while the spare
support exponent covers any root already on an original support.
This is a support norm conversion, not a volume estimate.

The total analytic interaction for the gauge Gaussian therefore has norm
bounded by the explicitly finite quantity
\[
 \mathcal E(g,\epsilon)=A_g\left[
 \epsilon_f+8e^{5184a}(324000\,s^3/g^2+5400s^2)
                         +8e^{64a}s^2\right],\qquad s=3g^{7/8}.
                                                               \tag{13}
\]
It tends to zero as \(g\) and \(\epsilon\) tend to zero. Every constant
in (13) was chosen before the lattice volume and step label.

## 5. The gauge integration, with its full exterior coefficient algebra

Apply the even-exterior version of Lohmann's product-ball cluster theorem,
proved coefficientwise in the preceding stage's
[cluster_application.md](../../stage35_20261124/gauge/connected_integration/cluster_application.md).
The underlying primary theorem is
[arXiv:1411.1107](https://arxiv.org/pdf/1411.1107), Theorems 1 and 4
and Propositions 3–6.

Its covariance now is \(G_j^{\,g}\), with a uniform gap from
averaged_free_locality.md and exponential row and column sums from (5).
The reciprocal lower covariance eigenvalue is uniformly bounded as well:
the kinetic kernel has the explicit holomorphic bound \(M_H\), hence an
absolute row sum bounded by
\[
 4M_H\left(\frac{1+e^{-\sigma}}{1-e^{-\sigma}}\right)^4,
\]
and \(B_3^\dagger B_3\) adds at most \(1/9\).
These are precisely fixed positive covariance data for the theorem.
The geometry has at most four link midpoints per lattice site.

The cutoff is the actual product of balls (6), the enlarged analytic
radius is \(2R\), and the derivative parameter is \(v_1=g^{1/8}\).
Use the dimensionless coarse variable \(4B_g\bar u/(gR)\) at radius one.
There is no hidden shrinking coarse radius in the external-theorem constants.

Factor the full value of the analytic interaction at \(\phi=0\) exactly,
including all scalar and external fermion terms. Apply the fluctuation
theorem to its difference from that value; a sufficient majorant is
\(2\mathcal E(g,\epsilon)\). Choose \(\epsilon>0\) and \(g>0\) so that
\(2\mathcal E(g,\epsilon)\le1\), the covariance-dependent stability condition
holds, and the explicit inequalities (23), (26), (31) and the displayed
small-\(v_1\) condition in Lohmann Section 6.1 all hold with the fixed
covariance data just supplied. Together with (2), (4), and (11), these
are inequalities in explicit constants, \(g\), and \(\epsilon\);
none depends on volume or \(j\). Their common domain contains
\(0<g\le g_0,\ 0\le\epsilon\le\epsilon_0\) for some positive constants,
since the radius ratio diverges, \(v_1\) tends to zero, and (13) can be
made arbitrarily small.

The explicit common rectangle is checked in [lohmann_domain_audit.md](lohmann_domain_audit.md);
there is no omitted condition requiring \(\epsilon\) to vanish with \(g\)
for this particular fixed-chart estimate.

The result is an absolutely convergent connected representation of the
actual GOOD integral, in the full even exterior/source norm with positive
support exponent. Its scalar logarithm, complete fine Pfaffian and all
retained/source coefficients are included. The explicit norm estimate is
Lohmann Proposition 6 evaluated at these data; the same algebraic estimates
hold coefficientwise because the even exterior norm is submultiplicative.
All sphere-boundary terms from the balls remain in that theorem.

The compact forest orbit variables are then integrated with their actual
normalized Haar measures. This contracts the coefficient bounds; source rows
are transformed by their original unitary parallel transport. The estimate
holds in each fixed flat chart with identical constants.

## 6. The initial Wilson density belongs to this domain

This check prevents the input condition from being an empty reformulation of
the desired integration theorem. At \(j=0\), \(H_0=\operatorname{curl}^\dagger
\operatorname{curl}\) and \(D_0=D_W(0)\). The complete original Wilson density
has an interaction consisting of its entire gauge Taylor remainder, its
entire gauge–fermion bilinear perturbation, and its current mass term.

A plaquette contains four link factors. At component radius \(s\) its trace
majorant is \(e^{6s}\). Subtracting its exact quadratic term gives a Wilson
action remainder at most \(288s^3\) per plaquette if \(6s\le1/2\).
At most 24 plaquettes contain a fixed site. The full gauge–fermion difference
has eight neighboring hopping blocks, each bounded by \(e^{3s}-1\);
a complete twelve-by-twelve block has at most 144 scalar entries.
Thus a sufficient exact rooted bound at the input support weight is
\[
 \epsilon_{\rm bare}\le
 6912 e^{128a}\frac{s^3}{g^2}
 +1152 e^{64a}h^2(e^{3s}-1)
 +72e^{32a}|m|h^2.                              \tag{14}
\]
The hopping normalization is the existing one, and its overall factors
remain outside the exact map. No Majorana component is omitted in the
coefficient count.

For \(s=3g^{7/8}\), the first term in (14) is
\(186624e^{128a}g^{5/8}\), and the second tends to zero with \(g\).
Consequently the bare zero-mass Wilson density enters the class for
all sufficiently small \(g\). A nonzero current mass also enters whenever
the last explicit term fits the same bound \(\epsilon_0\).
This does not prove that the interacting critical mass is zero or supply
its counterterm trajectory.

## 7. The exact scope boundary

What has been proved as an operator statement is a uniform current-scale
GOOD integration estimate for the exact new compact block on the explicit
complete input class (1)–(6). It includes nonlinear averaging, its
normalization, the Haar measure, every generated Majorana degree, the
full scalar normalization and arbitrary original source coefficients
within their stated analytic norms.

The output is the actual blocked density with its new Haar marginal;
it is not declared to be a fresh Wilson action. The bounds are compatible
with the C10 projective exterior norm because the stronger input and
output coefficient norms dominate it. The old C10 contractivity proof
for deterministic fibers is not applied to this new marginal.

Still to be proved: propagation of membership in the input class along a
tuned interacting trajectory, the needed localization and counterterms,
patching fields outside the fixed local charts, and control of the compact
complement. Those are genuine remaining induction and large-field
obligations. They cannot be inferred from the operator theorem itself.


## 8. Exact reference-density bridge

Let \(f_j(U,\lambda)\) denote the complete physical density relative to
product Haar and \(d_C\lambda\), including its scalar normalization.
In the companion theorem
[exact_reference_transport.md](../kernel_normalization/exact_reference_transport.md),
the same finite measure is represented by \(\rho_j\) relative to
\(\pi_j(U)dU\,d\gamma_0(\lambda)\). Their exact relation is
\[
 f_j(U,\lambda)
 =\pi_j(U)\,2^{-6V}e^{-\lambda^TC\lambda}\rho_j(U,\lambda),
 \qquad
 \pi_j(U)\rho_j(U,\lambda)
 =2^{6V}e^{\lambda^TC\lambda}f_j(U,\lambda).
\]
The local connected norm here is defined directly from \(f_j\) after
extracting the specified free reference. The output of the exact integral
is \(f_{j+1}\) with its new marginal still included. No division by
\(\pi_{j+1}\) appears in this norm or in the local bound.

This is a valid stronger companion on full Haar densities: all source
coefficients are coefficients of that same exact density, its canonical
exterior coefficient norm dominates the C10 projective exterior norm, and
the physical integral is exactly the one controlled by the proof. The
separate global C10 norm of \(\rho_j\) is transported by the exact backward
probability law in the companion theorem. The two statements coexist; the
local bound here does not assert a local logarithm or uniform pointwise bound
for \(\pi_j\), nor transfer a cell-factorized theorem to it.

## 9. Curved-background chart gap and unchanged scoring guardrail

All flat holonomies and root gauge rotations are included, but that does
not supply an intrinsic chart for every genuinely curved coarse field
with small plaquettes. The input/output statements above are for actual
partial integrals in each fixed chart. Changing the flat center changes
the physical product-ball cutoff. Equality of the unrestricted measure
under coordinate change alone therefore does not identify two such GOOD
outputs on an overlap. Their difference is a real boundary/complement
contribution.

The frozen C11 assessment explicitly excludes completion from a
restricted-chart bound. Accordingly this note remains a substantive
partial result unless a separately proved local small-curvature atlas,
its nonlinear reconstruction, and its full-source overlap treatment are
provided for the actual block. No assignment of those missing good-field
interfaces to a later induction is made merely to award C11 points.
