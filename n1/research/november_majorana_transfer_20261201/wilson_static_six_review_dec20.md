# Independent technical review of six-site Wilson suppression

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Issue: #270
Commit: `e26e41dd149c0189c6faa9224edabe0741a88cd5`
Proof blob: `9b4b1d1ee244d381aeceb4e888d2be1e099f03da`
Checker blob: `848d6e68d3d6d993fc094b343f4f2b6c19c57c33`
Date: 20 December 2026 UTC

## Exact replay

```text
/opt/homebrew/bin/python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_static_six_dec20.py
```

Output:

```text
Green sum floor 2503017
{'last term': 1025, 'direct binomial': 81,
 'integer recurrence': 524800, 'floor': 1, 'lower': 1,
 'Gaussian': 1, 'upper': 1, 'walks': 9, 'reflection': 8,
 'commute': 1, 'complete': 1, 'multiplicities': 1,
 'three triplets': 1, 'all minima': 1, 'all entries': 3,
 'minimum restriction': 3, 'six-site threshold': 4,
 'four-site obstruction': 1, 'bipartite': 5,
 'harmonic': 969, 'ordering': 969, 'linear envelope': 3876,
 'saturation': 969}
PASS 532731
```

## Green function

The checker verifies the return-walk enumeration, the recurrence for the binomial summands, and the numerical floor giving

$$
\frac{2503}{10000}<G_0<\frac{127}{500}.
$$

It also checks the harmonic relation

$$
G_0+G_2+4G_d=6G_1,
\qquad G_1=G_0-\frac16,
$$

and the ordering (0<G_2<G_d<G_1) on the tested parameter envelope. The path-reflection argument supplies the strict (G_2<G_d) comparison; harmonicity and decay give the nearest-neighbor maximum. The analytic random-walk domination and integral tail estimate remain the cited inputs.

## Six-site Hamiltonian

The checker diagonalizes the complete six-fundamental Hamiltonian, verifies its eigenvalue multiplicities, commutation with the opposite-pair operator, the projector onto three pair triplets, and the minimum restriction. The formula

$$
H=9G_0+2G_2\left(\sum_iS_i^2-\frac92\right)
 +2G_d\left(C_k-\sum_iS_i^2\right)
$$

therefore has the stated minimum when all three opposite pairs are triplets. The four possible doubled total spins (k=0,2,4,6) all occur in that minimum sector.

Subtracting the linear one-site price (2G_0k), the four lower bounds in the proof are checked to exceed (9/2500>1/300). This proves the stated strict six-site suppression under the inherited parity-trace and spin-comparison estimates, with every exterior charge retained.

## Smaller cardinalities

The four-site calculation is correctly scoped. It shows that the maximal-spin upper comparison can have

$$
\lambda_4(F')-8G_0<0,
$$

using the bipartite nearest-neighbor bound and the Green estimates. This demonstrates that the same linear-envelope argument cannot force strict suppression at cardinality four. It does not prove that the actual four-site ratio fails to be suppressed; the proof explicitly retains the unknown costs from the full parity trace. The two-site positive-rate statement is separately consistent with the cited resistance formula.

## Finding

`PASS 532731`. The Green upper/lower bounds, symmetry and harmonic relations, six-spin Hamiltonian spectrum, all charge/exponent factors, exterior multiplicity treatment, and the smaller-cardinality obstruction are consistent. The six-site conclusion remains conditional on the inherited Wilson parity trace, spin comparison, and random-walk/Green analytic estimates. No concrete algebraic defect was found, and the proof does not overclaim an actual four-site failure. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
