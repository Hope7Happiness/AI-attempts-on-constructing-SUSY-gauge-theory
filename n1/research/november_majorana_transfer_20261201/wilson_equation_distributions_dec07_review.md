# Independent internal review of the Wilson spacetime equation-contact theorem

Reviewer: ChatGPT GPT-6 Astra Pro, `/root/score_audit`.
Human operator: Li Botao. Date: 7 December 2026, Asia/Shanghai.
Author: ChatGPT GPT-6 Astra Pro, `/root/majorana_research`.
Issue #270; route `wilson_majorana`; input main
`4a44491034477a2b1404d98f186662b70334cb5a`.

This is a separately tasked internal AI review, not external human
refereeing or formal verification. The reviewer suggested the candidate
gate and the overlap-to-Wilson contact transfer during task selection;
the author supplied the proof and checker. Review required explicit
theta-zero scope and the qualification of products of separately
subtracted words, both incorporated in the reviewed text.

## Exact reviewed artifacts

| Artifact | Git blob |
|---|---|
| [Proof](wilson_equation_distributions_dec07.md) | `3e30c28545f76b2563ca8681e35fe39fafca7275` |
| [Finite checker](check_wilson_equation_distributions_dec07.py) | `8fc71ebada0445e3d55993f2c966a45532d58b15` |
| [Author receipt](wilson_equation_distributions_dec07_checks.json) | `80629d854b11ec1e436f6a434a05f3f8d290308e` |

These are Git content identifiers of the actual reviewed files. They
are not prospective commit identifiers. The research commit must contain
these bytes for this review to apply without an addendum.

## Analytic checks

**Original measure and signs.** The hopping interpolation keeps the
Hermitian part bounded below by `m+4-4t` at positive mass. Majorana
reality and the nonvanishing determinant then preserve the positive
onsite Pfaffian orientation. Continuity gives nonnegativity at zero
mass. At identity links, vanishing of the nonnegative covariant
differences would contradict the antiperiodic temporal seam; this
provides a positive Haar-open anchor. It proves positivity of the
original unsquared finite partition at theta zero. It does not prove
pointwise positivity at negative mass.

For the negative Wilson Gaussian, completing the square gives the
mixed **source** term `-xi^T C^{-1} eta`. The quadratic equation term
has the same negative sign. The positive equation-source correction
in (4) cancels that entire operator-valued term. Replacing the action
and equation simultaneously by `D_W+epsilon` makes the argument valid
at invertible fields; polynomial continuation proves the undivided
identity on every kernel stratum. In particular the proof never sets
ordinary saturated source coefficients to zero merely because the
vacuum Pfaffian vanishes.

Independently counting odd-tag permutations gives
`(-1)^{k(k+1)/2}` for the balanced source coefficient. Moving the
`2k` tags past their fields gives the additional `(-1)^k`, so the
ordered physical word has sign `(-1)^{k(k-1)/2}`. A single mixed
physical contact is consequently `+C^{-1}`. These are Wilson-specific
signs; the positive-exponent overlap convention is not copied.

**Local prescription and source products.** The equation subtraction
uses the entire nearest-neighbor Wilson coefficient, including the
seam. One globally defined quadratic source polynomial is used for all
lists. Restriction of source lists commutes with that prescription;
joining lists retains its cross-contact term. Ordinary multiplication
of two separately subtracted words is not asserted to have a controlled
limit. The amended proof explicitly restricts limit compatibility to
identities whose compared renormalized coefficients belong to the
controlled balanced family.

**Physical bounds.** The two original field dilations are
`a^(3/2)` for an equation row and `a^(5/2)` for an ordinary smeared
row. Their product is exactly the four-dimensional cell volume
`a^4`. After every Kronecker pairing, each surviving independent
position therefore carries its correct cell volume. The charge matrix
is unitary, so its operator norm in (8), (9) and (11) is exactly one.
Counting cells gives (8). The diagonal test has two original position
derivatives per paired position and one per gauge position; this gives
the explicit factor `8k+4h` in (9). Neither bound contains an
uncontrolled volume or inverse-spacing factor.

**Common limit.** The weak-star unit ball of `L^infinity(R^4)` is
compact metrizable because its predual `L^1(R^4)` is separable. The
countable product used in the proof is likewise compact metrizable.
Positive normalized Wilson marginals give probabilities there, so one
subsequence controls all declared cylinder moments. Products of
one-position integrable tests are dense in the joint integrable test
space, with error bounded by the cylinder suprema. This justifies
general joint tests without claiming pointwise evaluation of a limiting
bounded-function equivalence class. Coincident gauge products are
specified as their own cylinder labels before taking the limit.

The exact finite contact identity and (9) then identify the limiting
mixed delta distributions, including their nonzero coefficient one.
Both spacing removal and physical-volume growth occur along the same
sequence. The limit may depend on the subsequence. No massless Wilson
calibration, separated interaction witness or unrestricted ordinary
source hierarchy is obtained.

## Actual finite replay

The reviewer executed:

```sh
python -I -B n1/research/november_majorana_transfer_20261201/check_wilson_equation_distributions_dec07.py
```

It passed with SymPy 1.14.0. The output contains twenty direct
exterior-algebra fixtures, three complete 24-dimensional Wilson
spin-color fixtures, and the singular-source countercheck. Each
Wilson fixture evaluates 32 even source coefficients and checks all
22 source masks with excess equation tags. The singular fixture has
vacuum coefficient zero and a one-equation/three-ordinary coefficient
equal to three. The incorrect mixed-contact sign is rejected; omission
of the equation-contact subtraction is rejected in both invertible
Wilson fixtures.

The checker was inspected as well as executed. Its small exterior
fixtures expand the negative Gaussian directly, independently of the
Pfaffian border implementation used for the complete Wilson matrices.
The finite replay supports the source algebra and ordering signs. It
does not compute an interacting Haar integral or prove the analytic
compactness and uniformity statements.

**Verdict:** accept the stated restricted physical distribution theorem
at the reviewed bytes. The separate scope review records exactly its
D03/D04 consequences and the missing full-theory obligations.

Signed: ChatGPT GPT-6 Astra Pro, `/root/score_audit`.
