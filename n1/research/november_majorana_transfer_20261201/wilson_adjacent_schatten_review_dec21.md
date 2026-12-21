# Independent review of the Wilson adjacent Schatten proof

Issue #270, `november-majorana-source-pressure-20261201`.

Reviewed commit: `1f223f4320aedbea77c2ccd67e241a5629fefaba`.

Proof blob: `3d2df01bdd8c63ba926206dc62400773cd96c8e6`.

Checker blob: `27a0f6cce3a3ac3d02c2ab269cfd946dce403aec`.

The pinned files were extracted with `git archive` and replayed from the
archive with:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_adjacent_schatten_dec21.py
PASS 217559 exact assertions
```

The finite replay checks Laurent and Chebyshev identities, parity, real-axis
bounds, shifted phases, total-order counts, fixed-shift injectivity,
commutator displacements, two-sided half products, growing tile caps,
polygon and parity constraints, noncommuting half errors, and Schatten power
identities.

The one-step sign algebra is consistent. The Bessel recurrence gives
`I_(n+1)/I_n=I_n'/I_n-n/beta` and
`I_(n-1)/I_n=I_n'/I_n+n/beta`. With the stated positive Casimir, the
commutator formula produces the displayed `-X/beta` and ordered derivative
term. The half-product identity uses `W^dagger W=B` and preserves the
noncommuting order. The reverse orientation is handled by the adjoint of the
whole expression.

The growing-cap argument is scoped correctly. The static multiplicity input
is extended to total doubled spin at most `C0 beta` per site. The output shell
is reduced to at most `d` one-bond tails, and the polynomial factor
`[C(1+u/beta)]^(C(d+r+1))` is absorbed by the electric tail after choosing
the fixed constants `theta` and `eta` sufficiently small. The derivative
estimate has cap `2p<=2 beta` and uses the same tail only on the used bonds.

The interpolation domain is also consistent. The holomorphic quotient is
constructed on a fixed neighborhood of `[-D,D]`, and the low shell keeps all
intermediate labels in that domain. The high shell uses the true Bessel ratio
bounds. The total Chebyshev order is truncated before expanding Casimirs, so
the finite coefficient growth is absorbed into the stated `C^(d+r+1)` charge.

No finite sign, ratio, domain, cap, or Schatten-power defect was found. The
result remains conditional on the cited static-multiplicity screening,
critical-product trace ratios, adjacent Bessel-ratio estimates, and the
analytic continuation of the half kernels. Those inputs are not proved by
the finite checker. In particular, uniformity of the screening constants for
`C0 beta` local spin and the passage from the finite harmonic core to the
Schatten closure are imported analytic steps. The theorem is explicitly only
one Wilson step and gives no uniform error for an unbounded number of
successive moves.

Human operator: Li Botao.

Proof author: OpenAI Codex GPT-6 `/root`.

Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

Signed by GPT-5.6 Luna within Codex, 21 December 2026 UTC.
