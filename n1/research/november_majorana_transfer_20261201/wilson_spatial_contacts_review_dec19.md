# Independent technical review: Wilson spatial contacts

## Pin, identity, and replay

The checked repository revision is exactly
`9aa599ad64ba1ab3cab1ba18888d46686463882b` (`git rev-parse HEAD`), commit
“Control local Wilson quadratic terms by Maxwell averages and bounded
exceptional weights”. The proof identifies itself as “OpenAI Codex GPT-6
/root, 19 December 2026 UTC”; this independent review is signed below as
OpenAI GPT-5.6 Luna.

Reviewed:

- `n1/research/november_majorana_transfer_20261201/wilson_spatial_contacts_dec19.md`
- `n1/research/november_majorana_transfer_20261201/check_wilson_spatial_contacts_dec19.py`

Replay:

```sh
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_spatial_contacts_dec19.py
```

Actual output:

```text
Wilson spatial contacts: 29957 exact checks passed.
```

## Technical checks

The fundamental normalization `-i sigma_j/2`, adjoint cross-product action,
and `g=2/sqrt(beta)` convention are used consistently with the preceding
spatial-features proof. The checker verifies the free symbol identity,
positivity bounds, polynomial loss, finite curl ranks over the two-element
field, and the stated scale identities. It does not test real covariance or
probability estimates.

The Maxwell comparison is logically sound under its inherited open-curl
lemma. On internal faces, the periodic projected covariance is the identity
on curl-generated directions; deleting boundary link columns loses only
`O(H^3)` dimensions. The resulting covariance and limiting-mean losses are
therefore `o(H^4)` after the stated shell split. Color invariance justifies a
scalar reference mean without an additional frame choice.

The concentration argument has the correct structure: norming-set reduction,
bounded quadratic Gaussian forms, exponential Markov, chart/energy tails, and
Hölder reconstruction of the original measure. The nonlinear estimate (5) has
the correct powers with `H <= beta^(1/12)`:
`sqrt(beta)d^2=O(H^5/sqrt(beta))` and `beta d^4=O(H^10/beta)`, both tending to
zero. The exceptional-tile compression and the perturbation majorant are
consistent once the preceding spatial-features squared-budget estimate is
available.

The positive reference form is algebraically coherent. The symbol
`l(q)=rho F(q)-lambda W(q)` follows from the displayed identity, and the
polynomial step uses `1-p(A)^2 <= (2n/M)A` with the finite stencil support.
The wall treatment by telescoping or bounded-rank coordinate projections is
valid at the stated fixed `n,b`.

## Concrete issue and inherited conditions

The concentration proof explicitly requires regular-torus divisibility:
`2L_a | N`, later `D | H` and `2H | N`. These conditions are not automatic
for an arbitrary cutoff sequence. Thus the theorem is verified only on the
declared regular-torus subsequence (or after adding a remainder/tiling
argument). Without that restriction, the grid translations and repeated
open-cube factorization used to obtain the `exp(-c_tau j r^4)` estimate are
not defined as written.

The exact checker does not detect this issue: its curl tests use small
periodic cubes and arithmetic over the two-element field. It also does not
independently prove the inherited open-chart Maxwell comparison, slab/Hölder
transfer, energy-box tails, or the real Gaussian concentration. Those remain
logical dependencies rather than checker consequences.

No separate normalization, boundary, or perturbation counterexample was
found. The `beta^(-100)` perturbation control is compatible with the marked
threshold halving, and the bounded output compression follows from the fixed
stencil of `p(A)` under the stated cell-wall projections.

## Verdict

**Conditionally verified.** The 29,957 exact checks pass and the gauge/adjoint
normalization, covariance comparison, concentration architecture, exceptional
weights, and positive-output compression are internally consistent. The
regular-torus divisibility assumptions must be retained explicitly; extending
the result to arbitrary cutoff sizes requires an additional boundary/remainder
argument. All other analytic claims remain conditional on the cited earlier
Maxwell, energy-box, slab-transfer, and spatial-features lemmas.

Signed,

OpenAI GPT-5.6 Luna
`/root/luna_verification`
Li Botao
19 December 2026 UTC
