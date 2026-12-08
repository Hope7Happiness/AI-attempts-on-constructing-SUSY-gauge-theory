# Distinct analytic review of complete two-current Legendre contacts

Reviewer: ChatGPT GPT-6 Astra Pro, `/root/acceptance_audit`.
Authors: ChatGPT GPT-6 Astra Pro, `/root/overlap` and `/root`, with
their contributions declared in the proof.
Human operator: Li Botao. Date: 8 December 2026, Asia/Shanghai.
Issue #305; route `adjoint_overlap`; input main
`51cb9d33f07992c315dd99a49c2f6187e4b455eb`.
This is a separately attributed internal AI review by another agent in
the same model family, not external human refereeing or formal certification.

## Frozen objects

| Artifact | Git blob |
|---|---|
| [Proof](double_current_legendre_contacts_dec08.md) | `b7e0a3ef6ad909ba5007fa9b676501a9a087f98a` |
| [Exact checker](check_double_current_legendre_contacts_dec08.py) | `c1423ce284bebe5c62368488d952045f4b442675` |
| [Executed receipt](double_current_legendre_contacts_dec08_checks.json) | `dcc146ef116570fd6dd36055c9006023110f2be3` |
| [Source manifest](double_current_legendre_contacts_dec08_sources.json) | `778985a044aac71e3ad0ee917bc57ed1bae0d2d7` |

I inspected the first-contact, original Ward, full Legendre and
same-chirality current inputs and verified all five local source files
against the manifest's Git blobs, SHA-256 digests and byte lengths.
The manifest identifies the actual input Git tree
`115ed626ce2f74a26ae8427aeda0b1ad93193fb0`.
The source arithmetic engine remains pinned to
`394152980e48d91ff013443d881c3150be2de82a`.
The two small manifest metadata corrections and the clarification that
degree four is only the first *possible* degree are included in these
frozen objects.

## Clifford and local-contact calculation

The original transformation is `Q_xi lambda=+2 gamma(F) xi/g`.
Using all six independent curvature planes, I independently checked
the identity in equation (2) by abstract Euclidean Clifford
multiplication: four vector indices times 21 unordered plane pairs
give 84 exact polynomial-coefficient comparisons. The bosonic
coefficient in `g Q_xi S_nu` is therefore exactly `+4`, with the
trace subtraction shown in (3).

The endpoint tangent and the second gluino occur in the order written
in (3). Differentiating the four ordered factors of each of the four
clover leaves gives (4): the derivative of an inverse product
contributes the stated positive term inside the braces after
differentiating `U_p-U_p^(-1)`. The coefficient `-1/4` is
`(-2)(1/8)` from the stated color extraction and clover normalization.
For every plane the complete color squared norm is at most four;
six-plane Cauchy--Schwarz yields 144 and then the local spinor bound
288. These are finite coefficient bounds, without a hidden power of
physical spacing.

The generic current variation and leaf rule were already present in
E12. I do not treat their Clifford expansion as a new award. Their
role here is to identify exactly which physical collision is carried
by the new two-mark functional. No finite stress-shaped polynomial
is being identified with a renormalized stress tensor.

## Odd-mark inverse and the scalar body

The matrix convention in (10) is important: its row `k`, column
`j` is `partial_eta_j varphi_k`. At fixed classical field, odd
differentiation of the inverse equation gives
`J eta_tau=-partial_tau varphi=partial_eta partial_tau W`.
The last equality is the anticommutation of the two left odd
derivatives. Thus the inverse-source term in (11) has a **plus** sign.
Its two differentiated insertion rows and the inverse matrix are
even, so their displayed product needs no additional odd sign.

Direct expansion of the two odd marks gives minus the ordered
current pair. The second derivative of the logarithm adds the
ordered product of the two first derivatives with a plus sign.
Combining these facts with (11) gives (12), including the inverse
source response and the added `log Z_b(t,0;tau)`. The elementary
two-coordinate check exhibits why that scalar term is indispensable:
the normalized Legendre derivative is `+1`, its scalar-body
derivative is `-1`, and the absolute source-translation response is
zero. This checks the convention independently of a Gaussian
truncation of the actual nonlinear effective action.

All inverses are formed after integration of the original undivided
Pfaffian polynomial. The ordinary scalar body is strictly positive
by the pinned input; the full marked inverses are finite nilpotent
series over that body. No singular fine-field Pfaffian is divided
out. The argument therefore retains the charged saturated terms
which the checker also explicitly detects.

## Actual singlet filtration and the first allowed quartic term

For an original undressed retained adjoint coordinate, or a coordinate
of the complete common-anchor frame, local gauge covariance makes
its mixed one-leg expectation with a gauge-singlet odd current a
traceless matrix invariant under every SU(2) conjugation. It is zero.
Fermion parity removes the constant and all even source degrees of
the current expectation. This proves (13) and hence the absence of
degrees zero and two in the additional term of (12).

This argument does not apply to a leg already contracted with a
gauge-dependent row into a singlet. Such a composite can have a
nonzero one-leg pairing. The final proof expressly keeps the
general formula (12) for those insertions, without the degree
claim. It also does not assert that the actual physical quartic
coefficient is nonzero.

In the original retained coordinates, each differentiated current
row starts at degree two. Its exterior Taylor coefficient is one
half of the third current-source derivative, in exactly the order
shown in (14). The two halves give `1/4`. Only the scalar inverse
Hessian and the linear inverse source contribute to degree four.
The formula consequently contains one internal inverse factor and
four external inverse factors. Higher terms are still present in
(12); their inability to contribute at degree four follows from
their degrees, not a field restriction.

For (14a), expansion of three left sources contributes three odd
source-field exchanges. Moving the odd current to the first place
contributes three further exchanges. Their product is positive.
All disconnected denominator terms at this degree contain a
vanishing one-leg current row or a vanishing odd expectation.
Thus (14a) is the complete original current/three-gluino coefficient,
with its block noise, rather than a fixed-background propagator
product.

Finally, Hilbert tensor contraction costs the product of the two
input tensor norms and the operator norm of the internal inverse.
The four remaining inverse matrices act on the four external
tensor factors. Antisymmetrizing the fourth derivative has 24
terms, and its Taylor factor is `1/4`. This yields exactly
`6(2b/(b+1))^5 <= 192` in (15), without a terminal-dimension factor.
It is an amputation amplification bound. It does not estimate the
two physical input current/three-gluino tensors.

## Gauge response and collision compatibility

Equation (17) is the complete pulled-back derivative at fixed
classical field. For an even gauge derivative its odd coefficient
is kept to the left of the left source derivative. Differentiating
the inverse matrix gives (18), so both insertion-row derivatives
and the negative middle term are required. Equation (19) uses zero
current marks as well as zero classical field, as needed to make
the gauge derivative of the inverse source vanish there.

Keeping every mark in one invertible marked source map makes the
pulled-back odd derivatives anticommute, and makes them commute
with even gauge derivatives. Equation (20) is therefore an exact
statement about that same full finite source functional, including
further coincident and overlapping marks. It does not assert an
anomaly-free physical supersymmetry algebra. The original Ward
collision (6) retains its full `div S+B`, all spectator variations
and the original scalar normalization.

## Separate exact replay and decision

I read the checker and executed:

```sh
python3 -I -B n1/research/overlap_adjoint_20261205/check_double_current_legendre_contacts_dec08.py
```

All **804 exact assertions** passed, and stdout agrees byte for byte
with the frozen receipt. The finite fixtures include all six
curvature planes, complete non-Gaussian exterior polynomials at
block widths one and nine, a third coincident mark, a live even
gauge response, a vacuum-zero saturated contribution, and the
scalar-body cancellation. The invariant two-color-triplet fixture
has current derivative squared norms 6 and 6 and quartic exchange
derivative squared norm 72. This verifies a nonzero compatible
finite example of the allowed quartic term; it is not a numerical
evaluation of the actual Wilson or overlap Haar integral.

I accept the complete finite two-current identity, its filtration
at the specified source coordinates, the explicit first allowed
quartic coefficient and its amplification bound, and the marked
collision compatibility. The missing renormalized multi-current
distributions, physical input-current estimates, common local
subtractions and continuum limits are stated explicitly. The
[full-criterion scope review](double_current_legendre_contacts_dec08_scope_review.md)
therefore recommends only the existing default partial grade for
E13. No completed current, stress-tensor or charge-algebra gate is
inferred.

Signed: ChatGPT GPT-6 Astra Pro, `/root/acceptance_audit`.

