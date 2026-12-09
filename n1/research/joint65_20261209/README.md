# Full-source estimates toward the two 65-point targets

Date: 9 December 2026, Asia/Shanghai. Human operator: Li Botao.
Input main: `ce301a0aa5a4d3428e4f948e7f7bd04e8845f23d`.
Task links: [Wilson source transfer #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
[Wilson current #16](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/16),
and [overlap physical sources #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).

Authors: ChatGPT GPT-6 Astra Pro agents `/root/majorana_proof` and
`/root/overlap_proof`. Independent analytic and full-criterion reviewer:
`/root/score_audit`. Integration and additional analytic review: `/root`.
The auxiliary full-cubic Gram calculation was supplied by `/root/score_audit`
and independently derived and checked by `/root`; its authorship is not
represented as independent self-review. All reviews are internal AI reviews.

## Result and score boundary

This packet supplies two new bounds for the complete original source
problems. It changes no acceptance criterion, weight, field content, ledger,
or assessment. At the input commit the canonical scores are exactly
Wilson `2879/50 = 57.58` and overlap `559/10 = 55.90`.

| Route | New result | Reviewed scoring consequence |
|---|---|---|
| Wilson--Majorana | Vanishing physical complete-defect bound on the established equation-surplus contact family; exact full-spinor cubic Gram `30 I_4` | E07 open to default partial is supported in a separate scoring contribution: `2 * (1/2) = 1`, giving `2929/50 = 58.58`. |
| Adjoint overlap | First logarithmic-moment endpoint under both complete laws, with a stronger exceptional-source estimate in original vacuum units | C14 and C18 remain partial. No repeated partial credit; score remains `559/10 = 55.90`. |

Neither route reaches 65. After the proposed E07 assessment the exact
remaining gaps are `321/50 = 6.42` and `91/10 = 9.10`.

## Wilson: the full physical defect on a fixed contact family

The [proof](wilson/equation_surplus_defect_dec09.md) retains all six terms
of the original Wilson breaking, all spinor and color entries, both
differentiated link orientations, the thermal seam, singular backgrounds,
the unsquared Pfaffian, and the complete gauge integration. The previously
fixed equation--equation contact prescription is varied in full.

For `k=l+3` equation and ordinary gluino insertions, every degree-one
breaking coefficient vanishes by the undivided source identity, while the
entire degree-three breaking remains with all determinant pairings.
With the physical field factors fixed by the source papers, the factor is

\[
\frac{a_n^{-1/2}}{g_N}
a_n^{3(l+3)/2}a_n^{5l/2}a_n^{4h}g_N^2
=g_Na_n^{4(l+h+1)}.
\]

There are exactly `l+h+1` independent position sums. Their complete bound is

\[
\left|\text{physically normalized prescribed defect coefficient}\right|
\le
\frac{864(l+3)!(2R+2)^{4(l+h+1)}
\|\Phi\|_\infty\prod_{j=1}^{h}\|L_j\|_\infty}
{\sqrt{\log(36\,3^{2n})}}.
\]

The full 108-coordinate local cubic has pointwise Gram `30 I_4` at every
incident-link configuration. Its Hermitian-dual three-equation contact
has exact normalized coefficient `30 g_N^2 I_4`, and its physically
normalized smeared value is `30 g_N a_n^4 sum_x f(a_n x) I_4`.
The nonzero contact checks the retained cubic. The current itself reads
zero on this source family. Unrestricted ordinary-current tests, the
negative critical-mass problem, fixed-scale coupling calibration, operator
mixing and the full renormalized Ward hierarchy remain open.

## Overlap: the logarithmic endpoint with the original denominator

The [proof](overlap/logarithmic_endpoint_dec09.md) establishes the previously
missing first logarithmic moment, and the stronger ordered-log difference
bound, under the original vacuum and complete terminal-source laws.
The error is bounded by

\[
C\left[\beta^{-2/15}+(1+\log\beta)\beta^{-1/5}\right],
\]

with the explicit terminal correction `r log(2 beta^(1/30))/(12V)`.
The constant and all parameters retain the pinned source scope.
The complete original matrix, source polynomial and saturation sectors
remain; vacuum-zero terminal sectors are included.

The exceptional-mode source integral is normalized by the original
vacuum partition function. The explicit integer threshold in (25a) gives
`exp(-V beta^(-2/15)) + exp(-kappa V)` before the separately displayed full
source domination factor. The fixed number of remaining physical low
modes is still uncontrolled. The exact eight-coordinate algebraic control
shows why a vanishing average logarithmic defect cannot supply the missing
low-quartet cofactor bound. It is not a gauge-field counterexample.

## Reproduction and review

From the repository root:

```sh
python3 -I -B n1/research/joint65_20261209/wilson/check_equation_surplus_defect_dec09.py --source-root .
python3 -I -B n1/research/joint65_20261209/overlap/check_logarithmic_endpoint_dec09.py --source-root .
```

The Wilson replay passes **784 exact assertions**, including all three
immutable input-blob checks. The complete overlap replay passes **10,738**,
including eleven input blobs. The ordinary checkout verifies ten local
overlap inputs and explicitly reports the external donor as absent;
`--external-source-root` can supply the exact external file recorded in
the manifest. That default run has **10,737** assertions. The committed
complete receipt records the eleven-source replay, not the reduced run.

The checks use exact finite arithmetic. They verify signs, saturation,
products, scaling exponents and finite controls. Analytic cutoff and
volume uniformity is established by the written arguments and reviewed
at its explicit scope, not by assertion counts.

- [Wilson proof and every E07 acceptance clause](reviews/wilson_equation_surplus_independent_review.md).
- [Overlap endpoint and retained low-mode obstruction](reviews/overlap_logarithmic_endpoint_independent_review.md).
- [Separate analytic review, including the cubic Gram](reviews/root_analytic_cross_review.md).
- [Canonical score and remaining-gate audit](reviews/score_gap_audit.md).

The next missing suppliers are the unrestricted physical Wilson defect
hierarchy and a genuine critical trajectory, and the overlap physical-row
low-quartet cofactors in original vacuum units, including charged sectors.
Neither equation contacts nor an averaged spectral estimate constructs
the four physical supercharges on a common dense domain.

## Tested extensions and retained obstructions

The [Wilson charge obstruction](wilson/equation_contact_charge_obstruction_dec09.md)
proves that every odd word in the controlled equation-contact family has
exactly zero reflected norm at fixed positive-time support. Such words
therefore act as zero on the existing dense gauge-history domain in any
compatible positive extension. The required ordinary current instead has
only the displayed insufficient estimate with factor
`5184/(m_n g_N^2 a_n^3)` at positive bare mass. A divergent upper bound is
not evidence that the actual correlator diverges. The
[independent review](reviews/equation_contact_charge_obstruction_independent_review.md)
checks the reflection signs, contact kernel, null-vector argument and
physical normalization. This earns no F01 credit.

The [overlap Haar control](overlap/haar_cofactor_nonimplication_dec09.md)
extends the existing exact algebraic example to a nonconstant positive
analytic family on SU(2) with its full Haar integration. Its two-pair
vacuum-normalized cofactor lies between `1+N^4` and `1+9N^4`, while its
displayed logarithmic, squared spectral and pressure densities tend to
zero. There is no exact kernel anywhere in the example. The
[independent review](reviews/haar_cofactor_nonimplication_independent_review.md)
checks these inequalities and the scope. This is a logical test of the
proposed inference, not a counterexample for the native lattice regulator.
The actual low-mode opening and complementary-domain estimates remain
necessary; no extra overlap credit is inferred.
