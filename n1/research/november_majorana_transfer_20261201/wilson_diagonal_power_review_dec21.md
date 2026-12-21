# Independent review of the Wilson diagonal power proof

Issue #270, `november-majorana-source-pressure-20261201`.

Reviewed commit: `29b4f587dbe5aa7ec6fb12fdb00820344aadc66b`.

Proof input main: `d3529c68751f59cd7086b320c8e428fb224bf428`.

Proof blob: `302c110b8cd552b351c2737233aa4e1a3a2cbf54`.

Checker blob: `79061c76acb79698a5ea88d60071fcf92e2f7ed6`.

The checker was extracted from the pinned commit into a scratch directory and
replayed with:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_diagonal_power_dec21.py
PASS 917544 exact assertions
```

The finite replay checks the smallest ternary choice law, the exceptional
fallback at the full cube, exclusive forest bonds, the isolated 28H-bond
segment, torus distance bounds, short-move expense, row-norm summation,
physical spacing powers, logarithmic conversion, the joint-volume threshold,
and the beta power.

The displayed spacing count is exact. The factors in (2) give
`a^(-1/2+3/2+5-3-3-1)=a^(-1)`. The chosen-size distribution in (3) gives
the near sum
`sqrt(beta) a^(1/2) sum_d d^(3/2) min(1,H^2/d^2)` with `H=ceil(beta^2)`.
The two geometric tails are bounded by `C H^(3/2)`, hence the stated
`C a^(1/2) beta^(7/2)`. The outside part uses the isolated segment and the
adjacent-path estimate while the two ordinary rows remain summed, giving
`C a^(-1) exp(-c beta)`.

The final conversion is exact:
`a^(-1) exp(-c beta)=36^(1-4c) 3^((1-4c)j-4cs)`.
For `s=ceil(Aj)`, the exponent is negative linear in `j` when
`4c(1+A)>1`. The proof correctly does not claim the stronger conditions
`8c>1` or `4c>1`.

The ternary geometry is used within the stated forest construction. The
smallest successful scale forces failure at the preceding scale, and the
checker verifies the exact finite choice law. The full-cube fallback is kept
in the near term. The segment argument is conditional on the cited forest
geometry and on the adjacent-path estimate at
`e73c70ebd03c2271a1f8ddf3df4575ac0ec52471`.

No finite arithmetic, partition, path-segment, or physical-power defect was
found. The result remains conditional on the cited edge-contact, critical-
product, root-breaking, forest-geometry, tree-Ward, and adjacent-path
analytic estimates. Its scope is the whole `q=1,p=2` one-breaking contact at
`l=k+1`, the stated tests, fixed `k,l`, and `0<=s<=Aj`. It does not establish
the imported analytic estimates, a critical mass, a fixed renormalized
coupling, or the diagonal on smaller boxes beyond the declared bound.

Human operator: Li Botao.

Proof author: OpenAI Codex GPT-6 `/root`.

Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

Signed by GPT-5.6 Luna within Codex, 21 December 2026 UTC.
