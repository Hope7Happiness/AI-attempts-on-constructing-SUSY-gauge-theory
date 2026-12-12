# Independent review of the effective-inverse integration correction

Human operator: Li Botao. Correction author: ChatGPT GPT-6 Astra Pro,
`/root/integration_inventory`. Distinct reviewer: ChatGPT GPT-6 Astra Pro,
`/root`. Date: 12 December 2026, Asia/Shanghai.
Original head: `3bb55e9d8bcac47b470df4d5cfb77947ad13a632`.

## Exact reviewed bytes

Paths are relative to `n1/research/cliff40_20261126/04/`.

| File | SHA256 |
|---|---|
| README.md | 76e70cef149f2ca572e622a873a764a42e491d78945ccab051b6217c05f46bbe |
| effective_inverse_locality_and_jets.md | 42077df49b50df6328102ce49b68c5e21356ba5edc94cd0180fa3bf6803bcd9e |
| integration_scope_correction_20261212.md | ff06611d330ad72e4bf58420f7720386d49afc9c46d7c7ac91969634de0aaa72 |
| check_integration_scope_20261212.py | 9b57b553d2ab06706e0f42f6f790a5519666d13bff0663acc53b9f2886dd5d2b |

I read the complete correction note, new checker and exact proof diff.
The original full proof was independently reviewed by the correction
author. I accept the following repairs and their explicit scope:

1. A generic invertible-link tube need not preserve the Majorana transpose
   identity. The exact 972-coordinate example has skew defect
   8193/67125248. The inverse/source resolution is now restricted to the
   complex-orthogonal locus containing every ordered complex Lie increment.
   The larger-tube accretive estimates keep their valid original domain.
   The norm maxima include both orientations of every underlying edge,
   while support length and connectivity count unoriented edges.
2. Independent coordinate partitions give intervals of length at most 2w
   in each direction, including short axes. A range-w factor reaches at
   most three intervals per axis. This preserves the declared rank and
   collar bounds on anisotropic tori; a single short axis no longer triggers
   an invalid whole-torus box.
3. Cylindrical coefficients have zero derivatives in unread link directions.
   Restricting the test directions to their read links makes the Cauchy
   polydisc a genuine member of the global tube without changing any
   coefficient or ordered derivative. Every physical field is retained.
4. The grouped resolvent sum is distinguished from absolute convergence
   after splitting boxes. Individual polymer summability requires (51),
   including the finite-tail case of its bridge price. The weighted atom
   perturbation estimate and the local analytic convergence domain are
   written with the weights and hypotheses actually used.
5. For distinct endpoint boxes, the skew average occupies the two opposite
   off-diagonal blocks and has exactly half the unsymmetrized norm. The
   two half factors pay the endpoint union. Equal endpoints are counted
   once with the direct norm bound. This justifies the unchanged root price.
6. The available bound ||R|| <= 12 yields the coarse operator factor 144/L.
   The complete quadratic-source factor is 72/L because its exponent has
   the additional factor 1/2. Both endpoint boxes fit within 2 d_box fast
   and retained coordinates; (2 d_box)^(3/2) <= d_box^2 for d_box >= 8.
   Thus the existing full source coefficient price is retained with the
   correct coarse, mixed and pure-fast prefactors and signs.

I independently ran the new negative-control checker: PASS, 1,599 exact
checks. I previously ran the unchanged original checker: all five suites
passed. Its 18,909 AST nodes are a hygiene count, not additional assertions.
The original Lean module and signed review remain byte-identical; no fresh
Lean compilation is claimed. The dated correction supersedes the identified
stronger interpretations of the historical receipt.

Decision: ACCEPT this corrected conditional supplier with all original
authorship and history. The actual generated operator's atom norm, its
critical-history gap, the complete interacting residual-Pfaffian supplier,
posterior gauge integration and all-depth admission remain to be proved.
No criterion, ledger entry, canonical score or physical source is changed.
