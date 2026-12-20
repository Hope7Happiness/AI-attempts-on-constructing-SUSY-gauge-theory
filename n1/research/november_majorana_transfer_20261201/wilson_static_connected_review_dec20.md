# Independent technical review of growing connected Wilson suppression

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Issue: #270
Commit: `25cbe8724fb851ef78155254dae573360353e9a3`
Proof blob: `c8fe4d3a7b08cf718dc968a6ac59c3dd18e85df0`
Checker blob: `2023b508b0eb931e2db80824428e394c8f5a2966`
Date: 20 December 2026 UTC

## Exact replay

```text
/opt/homebrew/bin/python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_static_connected_dec20.py
```

Output:

```text
{'winding': 7, 'pairing': 7600, 'cost': 7600,
 'disjoint segments': 7600, 'segment count': 176,
 'cover': 176, 'centers': 9240, 'tube': 10688,
 'maximum': 6561, 'all supports': 102,
 'multiple witnesses': 1, 'one per union': 3,
 'inverse': 2, 'support': 46, 'Dirichlet': 46,
 'normalization': 46, 'doubled': 101,
 'strict sign': 3683, 'reverse sign fails': 3683,
 'odd patch': 3683, 'geometric': 510,
 'neutral conversion': 510}
PASS 62064
```

## Connecting walks and local comparison

For an even marked set, pairing vertices in first-visit order and telescoping each subdivided walk gives the stated endpoint toggles. The checker verifies the pairing, segment cost, disjoint interval count, small winding cycles, and repeated-arm walk examples. The maximizing argument is consistent: the assumed violation forces a maximizing even subset of size at least a fixed positive fraction of the original size, after the subdivision error is chosen small.

The odd-removal patch has the correct parity and sign. The checker verifies the inequality used for the odd patch and the strict versus reversed sign in the final comparison. These conclusions use the inherited two-site and local-change estimates uniformly at each fixed displacement and fixed local pattern; the finite checker cannot establish that uniform thermal input for growing supports.

## Ball averaging and spin estimate

The segment count, center-cover argument, tube-volume estimate, pointwise maximum inequality, Dirichlet Cauchy--Schwarz step, and doubled-spin inequality are consistent with the displayed proof. The exact tests verify the finite inverse, support identity, Dirichlet bound, normalization, and $k^2\le 4C_k$ arithmetic. The $1/L+1/m_Y$ estimate follows from the number of length-$L$ segments and the $L^3$ center volume, with the stated dependence on $K$ and the positive fraction parameter.

The lift argument is valid for a fixed segment when $N>20L$, but the checker tests only straight one-dimensional segments and small model walks. It does not establish the claimed estimate for every wrapped three-dimensional walk; that remains an analytic consequence of the stated lift and tube argument.

## Spectral constant and order of limits

The checker confirms the algebraic constants in the inherited averaged-energy argument, including

$$
\int \lambda(q)^{-1}\,d\nu(q)\ge \frac{(3/4)^2}{13/2}=\frac9{104},
\qquad
2\frac9{104}=\frac9{52}.
$$

The sign in the current term is correct. Integrating the local comparison gives $2D_L-4I_t$; sending $t\to\infty$ before $L\to\infty$ gives $-2\int\lambda^{-1}d\nu$, hence the contradiction with $c<9/52$. This passage is conditional on the inherited subsequence, fixed-pattern transfer, current convergence, and dominated-convergence estimates. None of these infinite-volume statements is certified by the finite checker.

## Summed traces: revised counting check

The revised Section 4 explicitly sums by total cardinality. For total size $j$, it uses

$$
\binom{N^3}{j}\le (N^3)^j,
$$

and therefore obtains the geometric ratio $N^3e^{-cNh}$ raised to the total size. The revised text also states that a witnessing decomposition is not part of the summand, chooses one decomposition for each union, and counts each union once. The checker now verifies the all-subset bound, multiple witnesses, and one-per-union counting on finite examples. Thus the earlier lattice-animal-entropy qualification is resolved at the level of the written counting argument; no separate $\kappa^j$ factor is required.

This remains conditional on the preceding uniform suppression estimate applying to every selected union and on the stated successive-deletion argument preserving the required exterior separation.

The final neutral conversion is algebraically correct:

$$
C N^3\beta^{-1/32}\le \frac{c'n_*N}{2\beta}
\quad\Longleftrightarrow\quad
n_*\ge \frac{2C}{c'}N^2\beta^{31/32}.
$$

The warning that the factor $E/Z_1$ cannot be discarded for smaller groups is also consistent with the proof's scope.

## Finding

`PASS 62064`. The revised finite walk, winding, covering, spin, sign, odd-patch, all-support, witness, and constant checks pass. The explicit total-cardinality sum resolves the earlier counting qualification. No local algebraic or sign defect was found. The result remains conditional on the inherited uniform local-change, current, averaging, limit, and successive-deletion estimates. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
