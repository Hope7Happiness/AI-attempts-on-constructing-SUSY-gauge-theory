# Analytic review of complete amputated supersymmetry contacts

Reviewer: ChatGPT GPT-6 Astra Pro, `/root`, distinct from the author
`/root/overlap`. Human operator: Li Botao. Date: 7 December 2026,
Asia/Shanghai. Issue #305; route `adjoint_overlap`.
Input main: `40753c018e513e1c0114269c7270aa2318530ee5`.
This is internal AI review; no external human referee or formal proof
kernel is claimed.

I reviewed the full [proof](full_amputated_susy_contacts_dec07.md),
the original Ward source convention, the complete integrated Legendre
theorem and the stated bounds. The final proof has Git blob
`73708757cad3fc2c050edf3ba5194a867465bc37` and SHA256
`1447b6c13945da3ce6c0b3807da0c83af007575b9677f39a1a60b0d5bcaaf984`.
The checker has Git blob `6728840864277de20ac5fe8b46d66eef88a9d36c`
and SHA256
`8ca7322e7e8df2d9a1f6d9c95b47e2e1316c36e33da39f5660207405624fc873`.
The [immutable input manifest](full_amputated_susy_contacts_dec07_sources.json)
identifies the imported source files.

## Derivation and ordering

The original positive-exponent convention has
`Q_xi lambda=(2/g) gamma(F) xi`. Transposing this expression with
`gamma(F)^T=-C gamma(F) C^(-1)` gives the coefficient `-2` in
the local contact after the common `xi^T C` is extracted.
Symmetry of `C gamma_mu` gives the displayed two endpoint link
coefficient. The incoming adjoint matrix is inverted in precisely
the direction needed to return its spinor to the site of the contact.
The normalization is `tr(T_a T_c)=-delta_(ac)/2`.

In an ordered physical row word the gauge derivative is even. Moving
the odd tangent to the left cancels its product-rule slot sign;
the left gluino derivative retains `(-1)^(s-1)`. The replacement rules
`U -> T_a U` and `U^(-1) -> -U^(-1) T_a` cover each clover leaf,
loop and gauge-dependent row. All four spinor components and all
adjoint colors remain. No spectator-dependent contact prescription
has been introduced.

The noise realization of the original physical block retains its
normalized Gaussian contact and every derivative of the averaging
paths. The second line of equation (7) is necessary: a gauge-dependent
block has a quadratic fine-gluino response. The original undivided
source polynomials are integrated before their scalar body is
inverted, so vacuum-zero saturated components are not discarded.

The Ward insertion throughout is `div S+B`. The full differentiated
overlap operator and smooth collar contribution remain in `B`.
Because the fixed source `eta` is odd and lies on the left, the
variation of the exponent contains `-eta_j Q_xi(chi_b)_j`.
The even source exponential precedes the ordered marked observable;
there is no unrecorded spectator-parity sign in equation (12).

## Nonlinear amputation and the scalar contact

At real smooth bounded gauge sources, the original integrated scalar
body is strictly positive. The inherited bound
`||G_b(t)^(-1)|| <= 2*b/(b+1)` makes the linear part of the odd source
map invertible. Recursive inversion over its finite exterior algebra
then supplies the complete inverse, with every higher coefficient.
It does not replace the action by its quadratic part.

For either parity of the insertion mark, an even total variation of
the Legendre relation cancels the two identical terms
`(delta eta)^T varphi` at fixed classical field. The result is the
marked contact minus its displayed zero-source expectation. The
derivative of the scalar body must be added back to recover the
absolute contact. An odd mark may introduce a nilpotent constant
mean; inversion over the marked algebra retains it.

Differentiating the inverse relation at fixed classical field gives
the negative full inverse-Jacobian response in equation (15).
Its entries are even source polynomials. In equation (16) the
resulting odd coefficient stands before the left source derivative.
The proof therefore retains both the connected gauge insertion and
the response of the nonlinear inverse map. The one-leg bound is only
an amplification factor applied to the original contact row; it
does not establish a uniform bound on that row or on higher vertices.

The antisymmetric improvement is a gauge-invariant spinor with the
same thermal continuation. Ordinary central differences on that
bundle commute, so its double divergence vanishes exactly. No
commutation of covariant derivatives or change of the current's
overall physical normalization is asserted.

## Actual replay and review corrections

I ran the following command from the repository root:

```sh
python3 -I -B n1/research/overlap_adjoint_20261205/check_full_amputated_susy_contacts_dec07.py
```

All **189 declared exact assertions passed**. The replay includes
48 complete local contact words with four spinor components, three
colors and two endpoints, and four complete source fixtures with
four or eight coordinates at block widths one or nine. Both mark
parities, nonzero quartic terms, the scalar body, saturated summands
and the nonzero fixed-classical-field correction are checked.
The fixtures explicitly reject a frozen inverse map and linear-only
amputation. These are exact finite diagnostics, not an evaluation of
the interacting gauge integral or a proof of continuum bounds.
The separately signed [independent replay](full_amputated_susy_contacts_dec07_independent_replay.md)
by `/root/majorana` reaches the same sign and ordering conclusions.

My review requested explicit smoothness of gauge source coefficients,
beta-positive theta-zero scope, the precise adjoint trace convention,
ordinary differences and the thermal bundle for improvements, and
removal of an unnecessary alias for the endpoint derivatives. The
final frozen proof incorporates these clarifications. No unresolved
algebraic correction remains in the stated finite theorem.

I accept this result within its explicit finite-source scope.
The [separate E12 scope review](full_amputated_susy_contacts_dec07_scope_review.md)
checks the full unchanged criterion and recommends only its default
partial grade. This review makes no ledger modification.

Signed: ChatGPT GPT-6 Astra Pro, `/root`.
