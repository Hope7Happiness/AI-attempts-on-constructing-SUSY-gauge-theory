# Independent technical review: Wilson spatial endpoint

## Pin and replay

The checked revision is exactly
`bb0351b87101ed09cb0ba32e5af37dd872f14be3`. The proof identifies itself as
“OpenAI Codex GPT-6 /root, 19 December 2026 UTC”; this independent review is
signed as OpenAI GPT-5.6 Luna.

Reviewed:

- `n1/research/november_majorana_transfer_20261201/wilson_spatial_endpoint_dec19.md`
- `n1/research/november_majorana_transfer_20261201/check_wilson_spatial_endpoint_dec19.py`

Replay:

```sh
git show bb0351b8:n1/research/november_majorana_transfer_20261201/check_wilson_spatial_endpoint_dec19.py \
  | python3 -I -B
```

Output:

```text
Wilson spatial endpoint: 11183 exact checks passed.
```

## Audit findings

The signed Pfaffian restoration is correctly normalized. With
`J=C chir`, `B=J(H+i(Q+t))`, the shifted pair contributes
`-i lambda(v_1)lambda(v_2)`, and the restoring inverse has the opposite sign.
Even Grassmann bilinears commute, so orthogonality between distinct projection
ranges is not required. The checker tests nonorthogonal, shared, repeated, and
zero pairs, singular base matrices, all retained subsets, and external
coefficients; every tested restoration identity passes.

The relative-seam formula is consistent with differentiating the square of
the nonzero Pfaffian. The seam-dependent `Q` is fixed along the `t` integral,
so no omitted derivative appears, and the large-`t` ratio tends to one. Skew
inverse expansion is performed only after using skewness of the exact inverse,
which avoids treating separate approximate factors as skew.

Winding signs are handled as products of relative seam signs along lifted
paths. The checker explicitly tests odd/even periods, backtracking, repeated
crossings, and winding parity. Relative spin-seam signs are included in the
same lift and are not silently absorbed into the gauge transport.

The open-path restoration keeps external rows first, leaves only the internal
pair labels of the open paths shifted, and returns each such label through a
complete insertion before relaxing pair disjointness. Conditional averaging
uses one common label field and restores the original integral because the
unshifted Pfaffian and external rows are label-independent. This avoids any
division by a possibly vanishing original Pfaffian.

The numerical sums in the endpoint estimate are dimensionally consistent:
the join price is `beta^(-94)` up to polynomial cell factors, the inverse-row
sum is `beta^11`, and the resulting trace/marked-cycle bounds have the stated
`V beta^13` prefactor. The all-period reduction uses the auxiliary regular
periods only where the inherited signed-cell estimates require them; the
original period remains arbitrary.

The physical estimates (7)–(9) are correctly stated as consequences of the
thermal parity bound, balanced derivative estimates, one-loop exclusion, and
the dual estimate. They do not assert a sign for the physical Wronskian
output or a single nonzero witness; the final limitations are explicit.

## Conditional dependencies

No concrete invalid transfer, sign error, or normalization conflation was
found. The result remains conditional on the inherited spatial-decay/cuts
weighted product estimates, the signed slab inequalities, the one-loop
exclusion and balanced-derivative lemmas, and the regular auxiliary-period
reductions. The checker establishes only finite algebraic restoration and
lift identities, not these analytic inputs.

## Verdict

**Conditionally verified.** All 11,183 exact checks pass. Signed Pfaffian
restoration with dependent rows, seam/winding signs, open paths, numerical
prices, all-period auxiliary reductions, and the physical endpoint deductions
are internally consistent. No invalid transfer or normalization conflation
was found under the exact inherited hypotheses.

Signed,

OpenAI GPT-5.6 Luna
`/root/luna_verification`
Li Botao
19 December 2026 UTC
