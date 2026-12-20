# Independent technical review of the absolute frequency-pressure bound

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Commit: `1fc35a33be5f7e5fa747255df7fae65f76a94219`
Date: 20 December 2026 UTC

Reviewed blobs:

- `overlap_frequency_pressure_dec20.md`: `ed6e7df5b850697aaecec80d16a67afe2ebe76d0`
- `check_overlap_frequency_pressure_dec20.py`: `0e390c0ad8f368003b438a28e2c2c65f5af24dd9`

Exact replay:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_frequency_pressure_dec20.py
```

Output:

```text
{'complement size': 14314, 'allowed pieces': 14314,
 'total degree': 14314, 'Majorana power': 14314,
 'determinant quotient': 514, 'subadditive remainder': 7743,
 'normalization division': 7743, 'exact cancellation': 5,
 'upper integral': 5, 'doubling series': 84,
 'growing part': 168, 'decreasing part': 168,
 'absolute bound': 34}
PASS 73720
```

## Supremum and Jensen audit

At (m>0), the initial supremum (H) is finite from ​\(\|b_{X,m}^{-1}\|\le(2m)^{-1}\) and the cited trim Fourier Hilbert--Schmidt bound. The crossing integration is performed at fixed internal data, so the original fermion factor cancels before Jensen; no product assumption on intervals under the physical law is used. The sign is consistent: the lower bound on (R) from surface trace and the upper exponential moment combine to give

$$
\mathbb E R\le CrA(1+H)+\sum_I j_{k_i}-z_n,
$$

while the lower bound gives (z_n\le\sum_Ij_{k_i}+CrA(1+H)). The checker verifies the determinant cancellation and complement partitions, but not the measure-theoretic integral.

The (q=2,4) frequency-gauge comparisons yield subadditivity after a fixed additive constant. The remainder lies in ([2,k+1]), so the division argument applies on the even periods. The doubling relation controls the pressure error for every allowed period, including the shortest period (n=4), with (k\ge2). No hidden exchange of the (n\to\infty) and (m\to0) limits is used in the positive-mass pressure proof.

## Bootstrap and constants

The trim estimate applied to the same physical law gives

$$
\frac1A\mathbb E\|(1-P_{C_1d^4})W_X\|_1
\le C\min\left\{1,\frac{1+H}{d}\right\}.
$$

On the dyadic shell between (d^4) and ((2d)^4), the multiplier Λ has size (Cd^{1/2}). Since (d) is dyadic, the sum below (1+H) is (O(\sqrt{1+H})), and the tail sum above it is also (O(\sqrt{1+H})). Thus (H\le C+C'\sqrt{1+H}) gives an absolute bound. The finite checker tests both dyadic series and the final quadratic domination; it does not establish the analytic shell decomposition.

## True law and massless limit

The estimates use the original normalized probability containing one Majorana factor (p_m) and the shifted gauge law. The (J)-integral includes its explicit (g) and damping. At (m=0), the proof first establishes mass-independent bounds for (m>0), then uses finite-period determinant continuity and dominated convergence for partition functions, full-measure invertibility/positivity, and Fatou for (p_m h_{X,m}). This is a valid order of limits under the cited finite-slice-cost hypotheses. It does not assert an undivided source coefficient at a zero of (p_0).

## Finding and dependency scope

`PASS 73720`. I found no concrete sign, Jensen, constant, short-period, or bootstrap defect. The result is conditional on the previously cited frequency-gauge, offset, trim, surface-trace, finite-slice inverse, and mass-continuity estimates. The checker establishes only finite partition/cancellation arithmetic and dyadic sums, not the true-law integrations, supremum finiteness, or massless limiting arguments. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
