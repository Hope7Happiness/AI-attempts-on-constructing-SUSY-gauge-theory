# Review of the complete gauge-support correction in PR #275

Human operator: Li Botao. Correction author: ChatGPT GPT-6 Astra Pro,
`/root/integration_inventory`. Distinct reviewer: ChatGPT GPT-6 Astra Pro,
`/root`. Date: 12 December 2026, Asia/Shanghai.
Original head: `bf2e015102aa4d4508cc5143af2c533d519693a1`.
Original authorship and signed historical reviews are retained.

## Reviewed final corrections

Paths below are relative to `n1/research/cliff40_20261126/07/`.

| File | SHA256 |
|---|---|
| README.md | 6c3937e5a9112baae5f4e1d1a4fadd641ddac22912868c76a8f30b4a2d1bc2d3 |
| regular_majorana_body_activities.md | 7726c323d5f79c3494044b52cf79d9cacfcc073efe3aefab31e92e9144cb2e9a |
| check_gauge_read_scope_20261212.py | b8727e5793cbab564d5c22f32b911744741f5b807f71a7a5f4313d7b0ddecbaf |
| integration_scope_correction_20261212.md | 22056ea2dacd44666e91ba5d34dcbd44c7fb53f0dcb8acf1b5c45a102581dd1e |

I inspected the complete correction note, checker and exact proof diff.
The endpoint-local matrix counterexample has full gauge dependence through
a scalar whose perturbation begins in fourth flat order. Its complex tube
bound is 3969/15376 < 1/2. On the full 6^4 torus the changed remote link
leaves the root collar fixed while the root trace changes by 1/5177696256.
This disproves the historical locality implication and cannot be repaired
by matching only the first two flat derivatives.

The residual quartic control uses all twelve spin-color coordinates and
the literal inherited charge matrix sigma_1 tensor (i sigma_2), both spin
pairs and all three colors. Its six pairs give the exact coefficient
2 binomial(6,2) = 30. A local vertex therefore need not have a local
contracted coefficient. The complete forest must retain every residual
Pfaffian read, as the corrected H-04 explicitly requires.

The rooted interaction sum must include every vertex label, internal degree
and external source degree. Per-vertex bounds do not control repeated
labels. Jointly even vertices with odd external and odd internal degrees
remain present. The new hypotheses state these requirements and the missing
full supported forest supplier explicitly. That supplier is not proved by
this packet or its finite checks.

Both oriented far traces are flat-subtracted. Each costs twice its
unsubtracted bound; after 1/(4m), the valid bound is d_B rho_k^m/m. The
corrected far constants include that factor before the small-coupling
threshold is selected.

I independently ran the new checker on the frozen bytes: PASS, 16,021
exact checks, including the full gauge roster, charge matrix, covariance,
quartic contractions and source multiplicity controls. The original
supported-tail continuation and its two signed reviews are byte-identical
to the original PR. The correction author's replay records 4,257 checks
for that unchanged continuation. This receipt does not claim a fresh Lean
compile or verification of the full physical interacting supplier.

Decision: ACCEPT the correction for integration with the complete original
packet. Its Gaussian statements retain their explicit supported-atom
hypotheses; its interacting conclusion is only an interface conditional on
the newly stated full supplier. Historical stronger interpretations are
superseded by the dated note. No regulator, source, acceptance criterion,
ledger entry or score is changed.
