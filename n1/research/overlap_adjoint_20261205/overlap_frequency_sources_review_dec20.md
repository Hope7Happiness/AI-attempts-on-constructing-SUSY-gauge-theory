# Independent technical review of deletion ranks and terminal-source tails

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Commit: `27f9e88f2236f5fc7bf08937c7319d79e1fe7f54`
Date: 20 December 2026 UTC

Reviewed blobs:

- `overlap_frequency_sources_dec20.md`: `43a99246a0988bb531be50de848e9075ce837745`
- `check_overlap_frequency_sources_dec20.py`: `a3d0a5bc6c0b750861297a6638c084c0d80b2c49`

Exact replay:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_frequency_sources_dec20.py
```

Output:

```text
{'ordered lifting': 4032, 'zero deletion': 525,
 'shift': 21, 'zeroth coefficient': 21, 'endpoint': 21,
 'rank floor': 21, 'complete noise subsets': 252,
 'small mass term': 126, 'deletion term': 126,
 'layer formula': 89, 'clipped tail': 356,
 'geometric integral': 89}
PASS 5679
```

## Rank and zero-sector quantifiers

The ordered singular-value lifting satisfies

$$
0\le\log\frac{\int p_m^{[r]}d\mu_\beta}{Z_m},
\qquad
p_m^{[r]}\le e^{rt/2}p_{\max(m,e^{-t})},
$$

including exact zero slots. Choosing (t=\max(1,\sqrt{Vh/r})) with (h=1+\log(2+V/r)) gives the displayed ​\(\sqrt{Vrh}\) cost after applying the prior frequency-mass estimate. The checker verifies ordered lifting and zero-deletion cases. The terminal rank floor (r=12\cdot32^4) is below (12V) on the prescribed ternary sequence.

The complete skew-minor expansion retains saturated kernels before division. Its (2^r) noise subsets and (p_0^{[2k]}\le p_0^{[r]}) comparison are consistent with the stated (C_rA) terminal bound. The finite checker verifies the shift, zeroth coefficient, subset count, and endpoint scaling; it does not prove the terminal spectral-probability lower bound.

## Pressure and endpoint (4/3) estimate

The finite-volume pressure comparison uses the mass estimate at (v\le e^{-t}), the positive-mass surface-pressure limit at fixed β, and the order (N\to\infty) before the zero-mass infimum. With (t=\sqrt{N(1+\log N)}), both the massive and small-mass errors have order ​\(\sqrt{(1+\log N)/N}\). This is logically distinct from the endpoint source estimate and does not replace it.

For a fixed-rank addition (D'=D_m+E), the dyadic logarithm tail gives

$$
\#\{j:x_j>v\}
\le C_{r,B}\left[\frac{A+z}{v}+\frac{V(1+\log v)}{v^2}\right].
$$

Integrating ​\((4/3)v^{1/3}\) gives (C[(A+z)^{4/3}+V]), and division by (V=A^{4/3}) yields the stated (4/3) moment. The dyadic-test union cost is absorbed into the (CA) threshold, as required for total exceptional mass (e^{-z}Z_m). The checker tests the layer identity, clipped-tail inequality, and geometric summation only.

## Finding and scope

`PASS 5679`. I found no concrete defect in the rank quantifiers, zero-sector handling, pressure ordering, endpoint constants, or (4/3) tail integration. The proof explicitly retains the unresolved requirement of a uniform upper bound for the unscaled terminal ratio and does not claim a lower bound on the least terminal Schur value. All conclusions remain conditional on the cited frequency-mass, thermal-descent, terminal-probability, and surface-pressure inputs. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
