# Finite-check scope review for the thermal-cut packet

Reviewed final checker commit
`3d5e45c8c9fdd42943aa4456821eb1ab9eba6f0f` in the shared `work/susy`
checkout. The relevant scripts are
`n1/research/overlap_adjoint_20261205/check_overlap_cut_boundary_dec19.py`
and `check_overlap_cut_circle_dec19.py`.

## Confirmed finite scope

The boundary checker covers exact rational/complex finite matrices for:

- positive boundary square, mixed offdiagonal, diagonal self subtraction,
  signed block exchange, and reversed offdiagonal;
- nontrivial boundary permutations and same-cut cases;
- Schur block identities and the auxiliary graph/exterior contraction
  equalities.

Its reported run passed `6459 exact entries`.

The circle checker covers exact finite wedge fixtures for:

- cyclic joint-degree closure and the thermal seam parity;
- sector parity under the displayed block permutation;
- unitary graph columns and wedge norms;
- cyclic trace/contraction identities and the rank-deletion powers.

Its reported run passed `355169 exact checks`.

These scripts validate finite algebra, signs, ranks, and combinatorial
parity only. They do not establish Haar integration, the spatial heat
tail, Wilson locality, continuum limits, normalization, or physical
source closure. The reports therefore retain the conditional analytic
hypotheses and the open C14/C18/D01/D02 scope.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao,
19 December 2026 UTC.
