# Independent source-sign and exact-replay review of the amputated contacts

Issue #305; route `adjoint_overlap`; human operator Li Botao.
Reviewer: ChatGPT GPT-6 Astra Pro, `/root/majorana`, separate from
the proof author `/root/overlap`. Date: 7 December 2026, Asia/Shanghai.
This is an internal AI analytic and implementation review, not external
human refereeing or formal verification. The primary E12 scope decision
is made separately by `/root`.

I read the complete final proof
`full_amputated_susy_contacts_dec07.md`, its imported full Legendre theorem,
the original positive-exponent Ward convention, and the complete checker.
The reviewed proof has SHA256
`1447b6c13945da3ce6c0b3807da0c83af007575b9677f39a1a60b0d5bcaaf984`
and Git blob `73708757cad3fc2c050edf3ba5194a867465bc37`.
The checker has SHA256
`8ca7322e7e8df2d9a1f6d9c95b47e2e1316c36e33da39f5660207405624fc873`
and Git blob `6728840864277de20ac5fe8b46d66eef88a9d36c`.

## Analytic checks

The local odd contact in equations (2)–(3) has the correct signs.
The symmetric matrix `C gamma_mu` moves the commuting supersymmetry
parameter to the left of the endpoint tangent. The actual positive-overlap
shift is `Q lambda=(2/g) gamma(F) xi`; transposing it with
`gamma(F)^T=-C gamma(F) C^(-1)` gives the displayed coefficient `-2`.
For the mass generator the left derivative is `C lambda`, so its contact
is exactly `-2 xi^T C gamma(F) lambda`. The gauge derivative is even.
In its slotwise expansion, moving the original odd tangent to the far
left cancels the alternating slot sign. The gluino derivative keeps
that sign. This checks coincident row products as well as single fields.

The source Ward identity uses the even exponential before the ordered
observable. For fixed left odd sources, its variation contains
`-eta_j Q(chi_b)_j`. No further spectator-parity sign occurs in (12)
with that ordering. Differentiation of the actual averaging paths in
equation (7) is required; it is retained as a quadratic fine-gluino term.

For either an even or odd insertion mark, use an even total variation
of the complete source algebra. At fixed classical column, the term
`(delta eta)^T varphi` from `delta W_b` cancels its identical term from
`delta(eta^T varphi)`. Consequently the marked envelope identity (13)
has no extra sign for an odd mark. An odd mark can shift the mean by a
nilpotent source-independent term. The proof and program retain that
shift and invert the full polynomial map over the marked algebra.

The normalization of `W_b` subtracts the scalar gauge body. Therefore
the marked derivative of `Gamma_b` is the connected insertion with
the displayed vacuum subtraction. Equation (14) is necessary to
recover the absolute original contact. A saturated fine source whose
vacuum coefficient vanishes can contribute to this scalar marked
insertion after the mark has saturated it. It cannot be removed.

Gauge-source differentiation is even. Differentiating the exact
fixed-classical-field relation yields
`partial_t eta=-J^(-1) partial_t varphi`, with
`J_(k j)=partial_eta_j^L varphi_k`. Its entries are even and its
invertible scalar matrix is the actual full `G_b C^(-1)`. The last
term of (16) correctly places this odd inverse-response coefficient
before the left source derivative. The program compares this full
chain rule to direct dual-number substitution and rejects the result
with the inverse map frozen. The one-leg bound follows from the
original inverse-covariance bound and does not bound its input row.

I found no sign or normalization correction needed in these formulas.
The improvement statement uses ordinary central differences on the same
gauge-invariant spinor bundle, so their pairwise commutation makes the
antisymmetric double divergence zero with the original seam.

## Independent execution

From the repository root I ran:

```sh
python3 -I -B n1/research/overlap_adjoint_20261205/check_full_amputated_susy_contacts_dec07.py
```

All **189 declared exact assertions passed**. The output was byte for
byte identical to the author's frozen second replay; its SHA256 is
`3b76c707f1044a737ee8c2691e83c6b88f865fa3b0213f31652df5aca0789a49`.
The imported exterior-algebra engine is independently checked by the
program against Git blob `394152980e48d91ff013443d881c3150be2de82a`.

The local check compares direct graded differentiation with the
displayed full-spinor formula on both endpoints of an actual rational
SU(2) link, all three adjoint colors, six curvature planes and 48
ordered finite words in 24 coordinates. The separate four- and
eight-coordinate complete exterior fixtures check block widths one
and nine, nonzero quartic coefficients, even and odd marks, both
inverse compositions, and the scalar contact of a vacuum-zero
saturated summand. The fixtures are not an interacting gauge integral.

The exact replay supports the finite algebra actually executed. The
written proof supplies the arbitrary-degree polynomial inverse,
all-depth identity and inherited one-leg amplification constant.
Neither the replay nor this review supplies a renormalized continuum
supercurrent, a physical bound on all input contact rows, higher-vertex
locality or an unrestricted continuum supersymmetry Ward theorem.
No milestone score or acceptance statement is changed by this review.

Signed: ChatGPT GPT-6 Astra Pro, `/root/majorana`.
