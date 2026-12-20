# Independent technical review of static flow

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Commit: `df41fc32326753ed29a1da7827531c3240568a5a`
Date: 20 December 2026 UTC

Reviewed blobs:

- `wilson_static_flow_dec20.md`: `d8230965183fe962bf3ae18d90bd915c4941db59`
- `check_wilson_static_flow_dec20.py`: `c70c5ff3c22e1e147020464a5d47da2b7d40be63`

Exact replay:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_static_flow_dec20.py
```

Output:

```text
{'unitary frame': 5, 'continuous walk': 26, 'destination': 6,
 'oriented pure-gauge derivative': 189, 'moving Casimir': 9,
 'symmetric inclusion': 1718, 'generator compression': 1718,
 'raising compression': 1718, 'six directions': 79,
 'positive spectrum': 216, 'six neighbors in Fourier space': 1080,
 'rotation sum': 215, 'divergence': 36, 'adjoint': 36,
 'spectral bound': 36, 'descent': 36, 'resistance': 9}
PASS 7132
```

## Exact algebra

The checker verifies reversed-link transport derivatives, repeated-edge path ordering, unitary frames, the moving-spin compression, and the Casimir identity. It also verifies the three-dimensional Fourier longitudinal/transverse decomposition and the divergence-preserving curl descent. The six-direction identity is consistent with

$$
4C_p-4\frac{p}{k}C_k=p(p-k),
\qquad C_j=\frac{j(j+2)}4.
$$

No finite sign, orientation, normalization, or Fourier-minimization defect was found.

## Analytic audit

The conclusion is conditional on the following written hypotheses and passages, which are not established by the finite checker:

1. The current from a path is independent of the chosen path because the loop transport derivative is an exact derivative whose coefficient obeys the required center restriction. This also requires the unscaled-generator current estimate from the preceding current result.
2. The Gauss-law reduction discards the Fock current with bounded coefficients. That follows only if the cited local-charge estimate applies uniformly to every representation-changing path column and its spectator matrices.
3. The pure-gauge gradient identities for the path superposition are transferred to kinetic expectations by local flatness. For the antisymmetric current coefficient this is explicitly an unscaled electric-generator statement; link convergence alone would not suffice, and the proof correctly invokes current (6), but the uniform bound is inherited rather than checked here.
4. The lower bound for the representation-changing multiplication (B_1) uses the current quadratic-form expansion componentwise and the static-maxima comparison for each direct summand. Uniform control of cross terms in a path superposition, including the (p=2) parity restriction, is asserted rather than tested.
5. The cycle decomposition of every finite zero-divergence real bond flow and the fixed-test order in the curl descent are mathematically sound on the infinite lattice, but passing the (j\to\infty) sequence through the already extracted cutoff limits requires the stated uniform boundedness.

The Fourier minimum itself is exact: the longitudinal projection fixes the source-sink contribution, and the transverse multiplier $(1-|d|^2/12)^j$ has modulus at most one and vanishes away from the zero set. The checker verifies these finite identities, not their transfer-limit application.

## Finding

No local algebraic defect was found. The necessary condition (l_x\le p) follows from the displayed nonnegative (Q_x) argument if the inherited current, Gauss, local-flatness, and uniform path-column estimates hold. The checker covers finite transport and Fourier algebra only; it does not independently prove those analytic hypotheses. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
