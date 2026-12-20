# Independent technical review of the static current

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Commit: `2882bcdc9d0aed4f002d7fda1f50978c22df8f9c`
Date: 20 December 2026 UTC

Reviewed blobs:

- `wilson_static_current_dec20.md`: `b26d12a706f732c373a440e3653e0a2b623787ed`
- `check_wilson_static_current_dec20.py`: `e56c1170b7e0899b6ee9d472a8874ebbbb80eb9a`

Exact replay:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_static_current_dec20.py
```

Output:

```text
{'matrix current order': 11, 'imaginary sign': 11,
 'nonzero current': 1, 'adjoint metric': 3,
 'one-form reconstruction': 1029, 'longitudinal': 64,
 'transverse': 64, 'geometric polynomial': 576,
 'positive iteration': 576}
PASS 2335
```

## Exact algebra

The checker verifies the order of matrix derivatives in the kinetic commutator expansion, the sign of the imaginary current, and that the current is nonzero in a finite noncommuting test. It verifies the adjoint-coordinate metric and reconstruction, the longitudinal zero mode, the transverse eigenvalue, and the polynomial iteration

$$
1-tP_n(t)=(1-t/12)^n.
$$

No finite sign, factor, or order defect was found. The factor $1/8$ in the Wilson quadratic deficit and the resulting $H=\operatorname{curl}^*\operatorname{curl}$ are consistent with the checked Fourier identities.

## Analytic audit

The claimed current reduction is conditional on several inherited estimates which the checker does not prove:

1. The expansion of $W-V$, after division by $h$, is uniform for all fixed derivative words and for the inserted spectator matrix $C$. The discarded second-order products must remain $o(1)$ after this division.
2. The $r>1$ contribution is negligible at the stated scale. This requires the local-maxima tail together with $t_N=1+o(h)$, and the required polynomial derivative bounds on the high-ratio region.
3. The statement that kinetic expectations of fixed-link continuous functions have upper limit bounded by their pure-gauge supremum uses the inherited local-flatness estimate plus tree rotation. This is plausible for bounded finite-support functions, but is not independently checked for every matrix-valued coefficient used later.
4. The transverse density argument is valid only after establishing that $\nabla g$ has no longitudinal component and that the finite-range $P_n(H)$ coefficients preserve all center/parity restrictions. The proof states both facts; the checker tests the Fourier polynomial but not the full Gauss-projected lattice construction.
5. The extension from scalar real $f,g$ to arbitrary Hermitian link-dependent coefficient lists uses the adjoint-coordinate decomposition. Its passage through the positive/negative matrix decomposition and the current bounds is analytic and not a consequence of the finite test.

The use of a constant positive spectator matrix $C$ is consistent under the stated restriction that $C$ commutes with the unrestricted transfer factors before Gauss projection and acts on fixed spectator slots. Without that restriction, the positivity and current-order reductions in (2)--(3) do not follow.

## Finding

No concrete local defect was found in the signs, matrix order, positivity factor, transverse Fourier construction, or adjoint one-form reconstruction. The result is supported conditionally on the uniform tail, derivative-word, tree-flatness, and Gauss-compatible density estimates listed above. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
