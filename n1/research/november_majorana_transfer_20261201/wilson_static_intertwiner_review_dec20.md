# Independent technical review of the Wilson static intertwiner

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Issue: #270
Commit: `203e70e6f8feab9a260949ca9041c503cd78657f`
Proof blob: `383a8ecfb3ef1bf9fddaa640654457c96635e4bd`
Checker blob: `1ed0b8261c68c0c77f6f2b3ff5606e0e1ed218be`
Date: 20 December 2026 UTC

## Exact replay

```text
/opt/homebrew/bin/python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_static_intertwiner_dec20.py
```

Output:

```text
{'intertwines': 6, 'ordered input': 6, 'current sum': 18,
 'gradient sum': 18, 'gradient norm': 225,
 'kinetic term': 6, 'root cancels': 6, 'thermal energy': 6,
 'wrong sign detected': 6, 'singlet': 105, 'triplet': 315,
 'gap': 105, 'full product': 32, 'multiplicity': 288,
 'parity': 288}
PASS 1430
```

## Audit

The finite tests use arbitrary noncommuting intertwiners (A) and positive symmetric coupling arrays. The ordered-input test is nonzero, so (A) is not silently commuted through (H). With

$$
M_x^i=LJ_x^i-(J'_x)^iL,
\qquad
O_x^i=\frac12\{L^\dagger L,J_x^i\}-L^\dagger(J'_x)^iL,
$$

the checker verifies the zero sums, gradient/current cancellation, full ordered kinetic identity, and failure of the reversed current sign.

The limiting density rho is positive, normalized, and simultaneous-(SU(2))-invariant after tree transport. The path-flow limit is

$$
\langle a_x,a_y\rangle
\longrightarrow G(x,y)-G(x,o)-G(o,y)+G(o,o).
$$

The current reduction keeps rho on the left even when (O_x) overlaps (J_y). This is algebraically checked; subsequential density, local flatness, and current limits remain inherited analytic inputs.

The variational inequality uses the finite-(N) Holder comparison before the logarithm. Since (Nh\to\infty), the (1/N) denominator correction is (o(h)). Passing to minimizing flows only after fixing the trial and tolerance gives the stated limit order.

The checker verifies singlet/triplet energies, the gap relation, and tensor-product multiplicities. An isometric intertwiner from a positive-weight higher-energy copy to a lower-energy copy contradicts the variational inequality when input and output lists coincide. Positivity therefore leaves only minimum-energy support within each total-spin multiplicity; relative probabilities between different total spins remain undetermined.

## Finding

`PASS 1430`. Fixed-spin changes, signs and noncommuting order in equations (3)--(5), limiting-density structure, current/gradient cancellation, and multiplicity-wise minimization are consistent. The result remains conditional on the inherited static-current, local-flatness, path-flow, subsequential-density, and thermal Holder inputs. No concrete algebraic or sign defect was found. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
