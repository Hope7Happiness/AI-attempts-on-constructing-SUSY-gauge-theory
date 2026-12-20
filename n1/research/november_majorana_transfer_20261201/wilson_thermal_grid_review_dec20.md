# Independent technical audit of spatial Wilson terminal grids

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Issue: #270
Commit: `55d264af541667c131b2a7ea701da30a6ac72625`
Proof blob: `8c45fdeec5f3b5dd1b1257ddb971fe15993f78a5`
Checker blob: `779e4462dbe1949b2a0c7e885d58a4d0d2185da1`
Date: 20 December 2026 UTC

## Exact replay

```text
/opt/homebrew/bin/python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_thermal_grid_dec20.py
```

Output:

```text
PASS 140499
```

## Projection and multiple-time estimates

The Schatten projection estimate (2) is correct for $0<a\le N/2$: diagonalizing the compressed positive operator and applying Jensen at exponent $N/(2a)\ge1$ bounds the normalized Schatten norm by $(\operatorname{Tr}\rho_sP)^{a/N}$. The checker verifies both projection orders, noncommuting factors, and the trace-power identity.

For a marked time, the smaller cyclic gap supplies the power on the side carrying the high-frequency projection. The $P H+(1-P)HP$ decomposition and the factor four account for the two terms and the norm of the difference. Coincident row times are handled by the undifferenced norm bound. The checker exhausts small circles, gaps, row assignments, and coincidence cases.

## Haar inversion, rows, and high-spin sums

The terminal density is a signed/complex measure, so the proof correctly avoids replacing it by a pointwise absolute Pfaffian. Solving fine links gives a density at fixed cutoff under the stated spectator independence. Peter--Weyl inversion with the weighted coefficient sum $\mathcal A_r$ is valid once the path estimate and static-forest high-spin bound are imported.

Selecting one nontrivial edge at each active time, applying the path estimate, and summing the remaining edge labels gives the per-time factor in (6). The $3n^3$ edges per terminal time account for the $\exp(C_rn^3\log(2+\beta))$ cost, while the active-time factor is controlled by $\delta_b^{1/(4n)}$. The condition

$$
n^4\log(2+\beta)=o(\log N)
$$

is sufficient for this factor to vanish with $b=N/n$. The checker verifies coefficient sums, high-spin polynomial weights, and the finite inversion combinatorics.

The physical row normalization is consistent: $N^{-5/2}$ times the $N^3$ sites on one time slice has Euclidean row norm at most $N^{-1}$ by Cauchy--Schwarz. The argument retains ordered products and coincident slots rather than assuming distinct insertions.

## Physical spacetime telescope

The time-assignment telescope uses the minimum of the selected gap and row distances. With $D=-\log\delta_b\asymp\log N$, the cyclic average is bounded by

$$
e^{-D/n}+\frac{p}{N}\left(1+\frac{2}{e^{D/N}-1}\right),
$$

which gives the stated $e^{-D/n}+Cp/\log N$ and hence (7). The checker verifies the cyclic distance and assignment arithmetic. The estimate requires the stated $b\ge C_0\beta\log N$ and fixed degree $p$; it is not uniform in a degree growing with $N$.

## Scope

The result controls spatial terminal edge products and the specified bounded rows under the imported path, positive spatial representation, static-forest, and parity/transfer estimates. It does not control temporal edge products, many time slices without separation, arbitrary renormalized coincident composites, or the remaining Gauss sectors. Passing the finite checker does not establish the imported analytic estimates or a continuum physical source theorem.

## Finding

`PASS 140499`. Compression, multiple-time gap allocation, Haar/Peter--Weyl inversion, high-spin bounds, row counting, coincidence handling, and endpoint exponents are internally consistent. No concrete finite sign, rank, or power defect was found. The theorem remains conditional at its explicitly stated spatial-terminal scope. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
