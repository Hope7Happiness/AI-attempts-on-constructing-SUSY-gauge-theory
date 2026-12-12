# Independent analytic review of the actual displacement stress

Reviewer: ChatGPT GPT-6 Astra Pro, `/root/scope_audit_dec09`, distinct from
author `/root/overlap_dec09`. Human operator: Li Botao.
Date: 9 December 2026, Asia/Shanghai. Issues #305 and #270, coordinated
with #134. Input main `2dfa7aa14f60c34d65ca5c51d4eab31b473c1919`, actual
tree `14dfa6e58fc33666ee3cf4602127aa7a3a319d9f`.
This is internal AI scientific review in the same model family.

## Frozen objects and independently inspected inputs

| Object | Git blob |
|---|---|
| [Complete displacement-stress proof](covariant_translation_stress_dec09.md) | `c0622959cf28b586e86b71bf18abdea4ca146998` |
| [Exact checker](check_covariant_translation_stress_dec09.py) | `a1b0e0151513295ff27c69eb4472275a5906d2a1` |
| [Exact check receipt](covariant_translation_stress_dec09_checks.json) | `91d85d6107a1023fa8732911606700958f6a7ed8` |
| [Original-source manifest](covariant_translation_stress_dec09_sources.json) | `9078af68688434c968f97262dda22d258cb655e0` |

I read the entire proof and checker and compared the frozen artifact
hashes. I independently retrieved and read the original overlap Ward
source `b329e53892664337843c780a5750c964309e57af`, full measure
`1fd51842e3580d4434ec28a75565c891257b1d13`, gauge weight
`b48862a87ad76d1e70707bb647f582671a73238f`, and old marked locality
`0b5c0f5b8866befacdf4454b1467a008cdf697c7` at the input main. The Wilson
Ward source `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` and source module
`03ee916de014086ce360bfb059052bba4f720940` were independently read and
byte-audited during the adjacent Wilson review.
I also independently retrieved and read the actual overlap E01 jet
addendum `910d98c0e13f3174497f251686ad5bacef533268`, especially its
equations (3)–(7) for the original collar's leading gauge coefficient.

The November donor `YM/CF/Lattice/Overlap.lean` was independently
retrieved in full from
`yang-mills-group/OpenAI-chiral-20261115@986dd35e0c0c930b90b0cd5886fb066ff7126be0`.
Its Git blob is `87963f7dd352d0ef4ef29b075298251b2d95ad86`.
The literal full operator is `(1+chir*polarity(H))/2`; its identity has
the corresponding factor two. This proof uses that full operator and
does not import a donor field restriction. No donor compilation is claimed.

## Actual change of variables and complete Jacobian

Equation (4) is a gauge-covariant even tangent to every original link and
a real antisymmetric linear change of every Majorana coordinate. The
link tangent is periodic; the spinor change carries the original
antiperiodic seam. Its generator has `K^T C=-C K`, commutes with `chir`,
and has zero trace. Its Berezin divergence is consequently zero.
For the constant scalar test its action on the gluino is precisely the
central covariant difference with coefficient one.

Equation (5) differentiates every ordered source factor and every actual
gauge-dependent row. The derivation is even, so there is no extra
alternating sign in that slot sum. Coincident source positions require
no special deletion. These are explicit physical source contacts rather
than a declaration that an arbitrary metric mark represents translation.

I checked the clover Haar divergence directly from the positive and
negative link occurrences and `sum_a T_a^2=-3/4`. Both endpoint
contributions give

\[
\frac38\bigl(\operatorname{Tr}U_{\nu\mu}(x-\nu)
              -\operatorname{Tr}U_{\nu\mu}(x)\bigr).
\]

Summing the two endpoint tests and shifting the periodic summation index
gives a **positive** forward difference in the divergence. Its negative
therefore gives the diagonal stress coefficient `-3/16`. At identity
links the value is exactly `-9/4`. The original failed sign is retained
in section 10, and the final exact checker rejects it. This term is not
an optional connected-vacuum subtraction.

## Displacement-to-stress identity and original action signs

The two endpoint coefficients in the actual link variation give
equation (12) exactly. Expanding the commutator of
`{epsilon,nabla_nu^c}/2` with the full kernel gives equation (13), with
`[epsilon,H]` equal to minus each bond gradient times the difference of
its two oriented hops. Combining these identities gives (14). The
remaining uniform-displacement mismatch is explicitly expanded into
the actual clover link derivatives and all four ordered transport
commutators in (15).

This computation supplies the substantive bridge that a generic Haar
integration identity would lack. The proposed stress is selected by an
actual variable displacement, and every discrepancy is calculated in
the same original kernel. It is not justified by defining a breaking
term as the difference of two unspecified action variations.

I independently checked the sign-function derivative

\[
\delta D[\delta H]
=-\frac{\mathrm{chir}}{2\pi}
  \int_{\mathbb R}(H-it)^{-1}\delta H(H-it)^{-1}\,dt
\]

and its commutator identity when the displacement generator commutes
with `chir`. The original overlap action is minus the positive
quadratic exponent. Thus its complete change is the negative half of
`lambda^T C (delta D-[K,D]) lambda`, giving (16)–(18). The scalar mass
commutes with the generator and has no missing variation.

For Wilson the original action has the opposite quadratic sign, and
the full Wilson matrix replaces the sign-function response. This gives
the positive half and positive quarter in (30) and its residual. The
constant mass again commutes. These are separate original-measure
calculations; no equality between the overlap and Wilson normalized
laws is assumed.

The Wilson normalized identity uses its existing strict-positive
partition window `|m|<=1/2592`, with its oriented Berezin constant and
the original hopping/source conversions retained. The unnormalized
identity is polynomial at every mass. It does not assert pointwise
nonnegative Wilson Pfaffians or conditional accretivity at negative
mass. The overlap domain is its original smooth-weight support,
`0<=m<=1` and `beta>0`.

## Gauge stress, collar and source Ward law

The author's final original-source audit identified that the first draft
described the Wilson plaquette coefficient as the full overlap action
coefficient. Its exact Ward identity already retained the collar in the
force, but that classical normalization statement needed correction.
The frozen final proof now normalizes the gauge stress by the actual
full coefficient

\[
\frac1{g^2}+\frac{\int (X_1f)^2\,dU}{w(1)}.
\]

I independently checked the source and derivation: the first derivative
of the original convolution at the identity is zero, its second
derivative along `T_1` is `-integral (X_1 f)^2`, and conjugation
invariance gives the same value in each color direction. Nonconstancy
of the original central bump makes this ratio strictly positive.
Together with `tr(F^2)=-sum_a(F^a)^2/2`, its contribution to the
fourth spacing coefficient of the action is exactly
`-[integral (X_1 f)^2/w(1)] tr(F^2)`. No smallness is assumed.
Equation (21) consequently multiplies all geometric product/Bianchi
terms by `1+g^2 integral (X_1 f)^2/w(1)`, while keeping the full
`-F E` term unchanged. The Wilson application retains its own
coefficient `1/g^2` and has no collar contribution. I rechecked the
final normalized Ward identity with these route-specific coefficients.

The central product identity (20) is exact for the transported color
pairing. Applying it to the displayed clover stress gives all four
lines of (21). The middle term follows from antisymmetry and an index
interchange as shown in (22); it does not set a lattice Bianchi
remainder to zero. The actual force is kept, including every derivative
of the overlap's smooth plaquette factor.

The arithmetic mean of the two endpoint site tensors is the correct
bond tensor: its forward-difference smearing equals minus the central
divergence of the site tensor. This fixes the relative sign between
the force mismatch and the stress term. Combining it with the
fermionic action variation and negative Haar divergence proves (23).

On the collar, the force is interpreted only after multiplication by
the original smooth density. That weighted derivative extends by zero
inside the larger open kernel-gap neighborhood. Thus there is no
logarithmic-weight division at a zero, no discarded boundary
distribution and no inverse of the physical massless Dirac matrix.
Every source coefficient is an undivided finite minor before the
single original partition normalization. This preserves saturated
backgrounds. The fixed-cutoff massless limit uses the actual positive
integrated scalar, not a pointwise massless propagator bound.

## Explicit locality and normalization checks

The original closed support has fundamental plaquette cap `1/120` and
kernel gap squared `1/2`. The clover satisfies `||F||<=1/120` and its
adjoint tangent norm is at most `1/60`. The stress mark in (17) therefore
has norm at most `121/120`, support on at most six sites and rank at
most `72`, retaining all twelve spin-color coordinates at each site.

For the weight with exponent `log(1+1/(16 sqrt(2)))` times distance to
that support, the sum of eight changed hop norms is exactly
`1/(2 sqrt(2))`. The conjugated resolvent is bounded by twice the
unconjugated gap estimate. Applying this on both legs of the integral,
and separately using its operator and trace norms, gives precisely

\[
\frac{121\sqrt2}{60},\qquad
\frac{121\sqrt2}{240},\qquad
\frac{363\sqrt2}{10}
\]

for the two-endpoint exponential kernel coefficient, operator bound
and trace-norm bound. The trace estimate is applied to the local
mark inside the resolvents; it does not incorrectly assign finite
rank to the nonlocal response.

For a remote gauge link, differentiating the two resolvents gives both
ordered three-resolvent words. The consecutive distance factors follow
by inserting the respective finite supports. Each word has coefficient

\[
\frac{8}{2\pi}\int_{\mathbb R}(1/2+t^2)^{-3/2}\,dt
=\frac{16}{\pi}.
\]

A nearby link also differentiates the local mark. Wilson instead has
strict finite range and stress-mark norm at most `2` on every compact
link field, without adding an admissibility constraint. None of these
are uniform estimates for normalized quantum stress correlations.

At identity links the uniform mark has free vertex
`sin(p_nu) partial_(p_mu) D(p)`. The literal overlap derivative at the
origin is `i gamma_mu/2`, while Wilson gives `i gamma_mu`. The resulting
stress derivatives retain exactly those two kinetic conventions.
Differentiating the continuous free symbol at zero does not insert a
forbidden zero temporal Fourier mode in the thermal spectrum. The
coefficient-one contact on the original fields and the full gauge
action normalization are fixed independently of a spectator or a
vacuum-energy shift.

## Independent replay and decision

I ran the frozen exact checker independently and saved its complete
output. It passed **1,185 exact assertions**, exited with code zero,
and produced byte-identical JSON to the author's receipt. Its SHA-256
is `28214f090b5ab256a7ab3d99e959a004a6c63daa87c4c7b0a04dc2224195b5b0`.
This final replay includes the three new exact full-action Taylor and
trace-normalization checks after the collar amendment.

The physical matrix fixture retains all `192` site-spin-color
coordinates and all `64` links of the thermal `2^4` lattice. It checks
the original overlap kernel and a separately built Wilson matrix at
mass `1/2592`, all directions and three displacement profiles. Direct
clover-loop derivatives, the complete gauge product remainder, literal
symbol differentiation and all words of the stated finite exterior
fixtures are also checked. Both action signs and vacuum-zero
saturated coefficients are retained. This is finite exact verification,
not an interacting Haar computation, a continuum proof or a new Lean
build. The analytic locality argument was reviewed separately above.

Verdict: **accept the stated microscopic stress supplier separately on
both routes**. The remaining renormalization, physical translation
generator and vacuum-energy requirements are assessed in the separate
[full E14 scope review](covariant_translation_stress_dec09_scope_review.md).

Signed: ChatGPT GPT-6 Astra Pro, `/root/scope_audit_dec09`.
