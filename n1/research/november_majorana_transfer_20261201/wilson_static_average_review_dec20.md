# Independent technical review of Wilson static averaging

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Issue: #270
Commit: `3229819fb1ffc232550f03e0fa4a1e41535109d7`
Proof blob: `feff3ea0a1a62b388c67d74602ddf40e6d9c3339`
Checker blob: `fba10a8f81fc1e1dc45345a29356d766517393d0`
Date: 20 December 2026 UTC

## Exact replay

```text
/opt/homebrew/bin/python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_static_average_dec20.py
```

Output:

```text
{'star eigenvalue': 28, 'star bound': 28, 'constant': 1,
 'mass': 10, 'multiplier': 270, 'walk': 270, 'zero': 10,
 'potential': 260, 'source sign': 780, 'unit shift': 100,
 'atom ratio': 49, 'lower': 4096, 'defect': 4096,
 'continuous overlap': 4224, 'range': 4224,
 'radial bound': 4096}
PASS 22542
```

## Finite-to-infinite spin correlations

The checker verifies the local star eigenvalues and the bound (a(0)=3/4), the lazy-walk Fourier multiplier, source sign, potential sign, and the spectral lower bound

$$
\int\lambda^{-1}\,d\nu\ge\frac{(3/4)^2}{13/2}=\frac9{104}.
$$

The proof constructs the positive-definite limiting correlation (a(u)) from translated finite spin products and obtains its torus measure by weak compactness. The passage to a common frame and subsequential limits is conditional on the cited local-flatness and diagonal-transfer estimates; the checker verifies only the finite walk and spin algebra.

The random endpoint current has the correct sign:

$$
\frac1{m_Y}\sum_x\sum_u p_t(u)V_{x,N}(x+u)
\longrightarrow
-\int\frac{1-r(q)^t}{\lambda(q)}\,d\nu(q).
$$

The no-atom and integrability conclusions follow from the uniform bounded-current estimate and monotone convergence, conditional on the current limit at each fixed offset.

## Constant and radial averaging

The checker verifies the continuous intersection-volume formula for two balls and the radial kernel bound. The proof's averaging identity is consistent: each pair of marked sites is weighted by the intersection volume of the two radius-(L) balls, so the inner limit is the convolution of (\lambda^{-1}) with the normalized ball kernel. The kernel is nonnegative, has unit mass, and concentrates away from the zero momentum singularity.

The stated bound by (C/\lambda(q)) supplies dominated convergence against the limiting measure because (\int\lambda^{-1}d\nu<\infty). This remains an analytic Fourier/tightness step; it is not established for arbitrary singular measures by finite arithmetic alone, but the proof explicitly treats such measures through the integrable majorant rather than assuming a density.

## Finding

`PASS 22542`. The exact checker passes. The finite-to-infinite correlation construction, random endpoint current sign, constant and radial ball averaging, singular-measure treatment, and spectral lower bound are consistent. The analytic conclusion remains conditional on the inherited local-flatness, current-limit, subsequence, and dominated-convergence estimates. No concrete algebraic or sign defect was found. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
