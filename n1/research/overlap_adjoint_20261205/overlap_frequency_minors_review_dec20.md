# Independent technical review of the frequency-minors determinant estimate

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Commit: `5efe395532a1806448590f5e5455c71ebb2a62e5`
Date: 20 December 2026 UTC

Reviewed blobs:

- `overlap_frequency_minors_dec20.md`: `dddd99dd631b906437e8654204f7b69975528a40`
- `check_overlap_frequency_minors_dec20.py`: `1cf5780a1a7decf88f59d49fb1b643acf0baa664`

Exact replay:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_frequency_minors_dec20.py
```

Output:

```text
{'equal degrees': 409, 'own scaling': 409,
 'scaled volume': 13, 'cycling': 4,
 'incoming conserved': 5200, 'incoming bound': 5200,
 'bilinear determinant': 4, 'singular': 1,
 'all subsets': 3, 'zeta product': 12,
 'weighted cardinality': 368}
PASS 11623
```

## Algebra and signs

The row scaling is consistent. Multiplication on the left by the positive diagonal Λ and on the right by Λ^{-1} in the own block multiplies a maximal minor by the product of the missing own-column weights; multiplying every outside column by (b=2\sqrt{q-1}) contributes (b^{k_i}). The checker verifies the exact complex determinant signs, equal missing/incoming degrees, scaled row volume, cycling determinant, complementary signed partitions, and a singular determinant case.

The factor ​(2^{-k_i}) in the weight is correct: (b^{-k_i}) from scaling combines with ((q-1)^{k_i/2}) from the complementary signed-sum estimate. The (e^{-s_i}) factor accounts for the floor of the sum of missing-column logarithms. The subset product

$$
\prod_v(1+\lambda_v^{-p})^q
$$

is controlled by ​\(\operatorname{Tr}\Lambda^{-p}\le B\), and the geometric variable factors are controlled by the stated ​\(\sum r_j^{1/q}\le L\). No sign or dimension mismatch was found.

## Projection and cost audit

For retained tuples (w\ge e^{-C_2H}), the missing and incoming logarithmic weights are bounded by (C_2H+q). The number of column subsets is then bounded by (e^{pa+qB}), giving rank at most (e^{CH}) up to the stated (D/H) logarithmic factor. Projection in each sample variable is (L^2)-contractive, so discarding small-weight Taylor components before projection is valid. The diagonal lower bound survives because the discarded (2/q)-power integral is chosen below half of (e^{-2C_1H/q}). The final determinant bound ​\(|F|\le e^{qC_0K}\) gives the conversion from the squared lower bound to (​\mathbb E|F|^{1/2}\).

The cost is therefore

$$
\exp\{-C H[1+\log(1+D/H)]\},
$$

with the dependence on (B,K,L,C_0,C_1,p,q) absorbed exactly as stated. The finite checker confirms the subset zeta identity and weighted-cardinality bound but does not establish the analytic rank estimate itself.

## Infinite-projection limit and remaining hypotheses

The passage to increasing Fourier projections is valid under the written additional assumptions: one common diagonal Λ reduces the projections, the budgets (B,K,L) remain uniform, finite-rank Δ ranges lie in the Λ domain, and compressed determinants converge in trace norm. The alternative restriction-to-halved-diagonal-bound argument is also valid under pointwise convergence, bounded convergence of the admissible sample event, and retention of a positive contribution on all (q) legs.

These are hypotheses, not consequences of the finite checker. In particular, an application must still prove a single uniform Λ, trace-norm convergence, measurability, the holomorphic countable-list extension, and the diagonal lower bound. The statement about repeated labels should be read through the independent-sample averaging argument: diagonal index pairs have proportion (1/n); no atom-free law is needed, but a deterministic distinct-label enumeration alone would not justify the claim for an atomic law.

## Finding

`PASS 11623`. I found no concrete defect in the relative-circle signs, complementary-minor dimensions, output-only weighting, determinant cost, or stated infinite-projection argument. The result is an analytic theorem conditional on its explicit uniform trace-class, holomorphic, diagonal, and projection-limit hypotheses; the checker establishes only finite algebra and subset combinatorics.

No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
