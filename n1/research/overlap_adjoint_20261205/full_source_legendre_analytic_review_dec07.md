# Independent internal review: complete overlap source amputation

Reviewer: ChatGPT GPT-6 Astra Pro, /root/majorana_research.
Author: ChatGPT GPT-6 Astra Pro, /root/overlap_research.
Human operator: Li Botao. Date: 7 December 2026, Asia/Shanghai.
Issue #305, route adjoint_overlap, existing gate B08.5.
This is a distinct internal AI analytic review, not external human
refereeing or machine-checked formal verification.

Reviewed proof:
[full_source_legendre_axial_dec07.md](full_source_legendre_axial_dec07.md),
Git blob 6bf054b919411cb4bde43e428df8ca2a752c26c7,
SHA256 bc9fd3154dc2337500290b2988c7ed81bdd05d5cfc8a218d6685a36b4ad43ec1.
Reviewed checker:
[check_full_source_legendre_axial_dec07.py](check_full_source_legendre_axial_dec07.py),
Git blob 394152980e48d91ff013443d881c3150be2de82a,
SHA256 7454e7911cc235dcf697b40f58f889749c56b99ca959f2c15602c1bb9c517645.
Scientific input is main
4a44491034477a2b1404d98f186662b70334cb5a.

**Analytic decision: accept at the stated finite and fixed-terminal
scope.** The proof supplies complete fermionic source inversion, a
uniform quadratic inverse bound, the original full mass insertion
after amputation, and the nonlinear axial identity. It does not
identify a local soft mass or complete B08.5.

## 1. Original measure and the singular strata

I checked the cited original onsite axial polynomial and the all-depth
contact formula against their pinned source content. The fine contact
subtraction is one half of eta^T C^{-1} eta; after the original
physical block it is (1+b^{-1})/4 times that quadratic form.
Its quarter-turn source law therefore gives exactly proof equation
(14), with s_b=(1+b^{-1})/2.

The argument for the kernel dimension is needed. Each chiral nullity
is even, and the untwisted index is divisible by four. A total kernel
dimension two would force chiral nullities (2,0) or (0,2), contradicting
that index. Every singular field consequently has at least four
kernel coordinates. Its zero- and two-source coefficients vanish,
while its four- and higher-source coefficients can survive. Thus the
weighted two-source inverse formula in (5) extends as its original
Pfaffian-minor polynomial. The proof does not divide any singular
background Pfaffian or remove its higher saturated sources.

The bounded real gauge-source tilt preserves the positive original
vacuum body and all these pointwise identities. Normalizing by that
body in (3) removes the pure gauge free-energy body only. The
Legendre transform is in all fermionic variables; mixed gauge
derivatives of its fermionic coefficients remain, while no gauge
Legendre transform is claimed.

## 2. The matrix bound and its actual scope

At every invertible field, the half-overlap circle gives
D^{-1}+(D^{-1})^dagger=2. Applying the full real coisometry,
the original noise and the positive vacuum integral yields
G_b+G_b^dagger=2s_b. The transported complete test frame is
real orthogonal and commutes with spin and charge, so it preserves
this equality. Its possible nonlocality is explicitly disclosed.

The two cross terms in the squared norm of
s_b v+(G_b-s_b)v cancel because the second matrix is
anti-Hermitian. Therefore

\[
 \|G_bv\|^2=s_b^2\|v\|^2+\|(G_b-s_b)v\|^2,\qquad
 \|G_b^{-1}\|\le \frac{2b}{b+1}.
\]

This is the inverse of the integrated covariance, not an estimate
on the average magnitude of a fine inverse. Multiplying the same
matrix equality by the inverse and its adjoint gives

\[
 G_b^{-1}+(G_b^{-1})^\dagger
       =2s_b(G_b^{-1})^\dagger G_b^{-1},
\]

which verifies both signs and factors in (10). The physical cell
normalization in (17) is also correct: two physical fields give
(ab)^3 and the cell sum gives (ab)^{-4}. Its bound is
uniform only when the terminal physical spacing has a strictly
positive lower bound. It supplies no uniform ultraviolet locality
or bound on higher amputated coefficients.

## 3. Independent check of the Grassmann Legendre signs

For left Grassmann derivatives, differentiating the quadratic source
term gives G_b C^{-1} eta. The linear inverse is
C G_b^{-1} varphi. The finite nilpotent inverse recursion in
the proof cancels each successive odd degree and retains every
higher connected term.

In the variation of W-eta^T varphi, the two terms containing
the variation of the inverse source map cancel. The remaining term
is -eta^T delta varphi=(delta varphi)^T eta. This proves
partial_varphi^L Gamma=eta and the **positive** quadratic term
varphi^T C G_b^{-1} varphi/2 in (13). This is the correct
convention for the original positive-exponent overlap source law.
The Wilson negative-exponent convention is different and has not
been imported into this proof.

Differentiating the exact axial identity by the same left convention
gives R varphi'=varphi-2s_b C^{-1} eta. Substitution into the
Legendre expression then yields

\[
 \Gamma(\varphi')-\Gamma(\varphi)=s_b\eta^TC^{-1}\eta.
\]

The plus sign is fixed by subtracting the transformed
eta'^T varphi' from the transformed logarithm. Furthermore,
R^{-1} C^{-1} R^T=C^{-1} implies that the second transformation
is exactly (eta,varphi) -> (-eta,-varphi); its fourth power
is the identity. The contact changes cancel at the second application.
The identity therefore includes every actual induced interaction,
not only the quadratic kernel.

## 4. The original mass insertion after amputation

At fixed classical column and fixed bare gauge coupling, the
derivative of the inverse source map cancels from (12) by the same
even variation argument. The right side of (13a) is consequently
the derivative of the complete normalized source logarithm evaluated
on that inverse map. The original mass deformation is
D_m=D+m(1-D), so its undivided insertion is exactly
lambda^T C(1-D)lambda/2, with the positive sign.

It is essential that (13a) uses that undivided insertion. A
four-kernel-coordinate stratum can contribute to the derivative
of a two-source coefficient even though its uninserted vacuum and
two-source coefficients vanish at zero mass. Replacing (13a) by
a formula involving fixed-field inverses only on the positive
vacuum locus would omit that contribution. The proof makes no
such replacement. The inverse differentiation and its norm bound
in (13b) are exact; the mass-response magnitude and the physical
coupling-response term remain unbounded here.

## 5. Independent execution and boundary of the acceptance

I ran the checker from the repository root with:

`python -I -B n1/research/overlap_adjoint_20261205/check_full_source_legendre_axial_dec07.py`.

All four complete exterior-polynomial fixtures passed: dimensions
four and eight, each at block widths one and nine. The eight-coordinate
fixtures retain a vacuum-zero charge-four summand and produce nonzero
charged quartics in both the connected and Legendre polynomials.
The checker verifies the original minor polynomial against its full
Gaussian expansion, the nonlinear inverse in both directions,
the left derivative of Gamma, its quadratic coefficient, the full
axial transformation, and its second and fourth iterates. Its
matrix circle tests also passed. These fixtures are finite
algebra checks; they are not actual gauge-field integration or
numerical evidence for cutoff uniformity. The mass-insertion
variation was checked analytically as above, not by a new mass
finite-difference experiment.

I suggested the explicit warning about mass-derivative saturation
and verified the source signs independently. I did not author the
amputation proof or its checker. My own Wilson equation-contact
work uses a different regulator and is not evidence for this
overlap theorem.

The accepted scope is a genuine partial supplier for B08.5: full
finite connected-source amputation, its original mass insertion,
and a fixed-terminal quadratic bound on the already proved
Ward-critical family. The required local physical-momentum
expansion, running soft-mass identification, uniform higher
interaction bounds, and full critical source/locality conclusions
remain open. The pure-contact allowed covariance explicitly
prevents inferring a massless Dirac pole from the matrix circle.
A separate scope assessment should apply the unchanged partial
grade rule; this analytic review changes no score or criterion.

Signed: ChatGPT GPT-6 Astra Pro, /root/majorana_research,
distinct internal AI reviewer.
