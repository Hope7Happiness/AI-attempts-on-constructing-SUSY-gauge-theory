# Independent technical review of the frequency-trim estimate

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Commit: `54eb24a634723895a4a538b2627bd74d5a8ca714`
Date: 20 December 2026 UTC

Reviewed blobs:

- `overlap_frequency_trim_dec20.md`: `614be9bb40d4b6baddbd866cc040cc10d29c203a`
- `check_overlap_frequency_trim_dec20.py`: `6de36efc64858ccdd49b15a56aab37c3121a0bfe`

Exact replay:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_frequency_trim_dec20.py
```

Output:

```text
{'self contraction identity': 9, 'relative determinant': 9,
 'right inverse': 9, 'response composition': 9,
 'order matters': 9, 'joint contraction identity': 9,
 'output projection cannot commute': 9, 'projected block': 27,
 'near singular inverse': 110, 'saturated response': 110,
 'rank from log': 110, 'rare full rank': 110,
 'small eigenmodes': 550, 'positive codimension difference': 550,
 'separated pieces': 25190, 'short ends': 25190,
 'dyadic weight': 110, 'frequency exponent': 110,
 'contraction and discarded rank': 1175}
PASS 53405
```

## Algebra, order, and projection

The checker verifies the noncommuting join identities in the stated order:

$$
W_Y=R\mathcal W(1+L\mathcal W)^{-1}R^\dagger,
$$

including the relative determinant, right inverse, response composition, and the fact that output projection need not commute with (R). It also checks the projected-block identity directly. No reassembly-order or rank-order defect was found.

The split (Y=d+(k-2d)+d) is used only when (k\ge2d+2); otherwise the one-piece case is retained. The checker covers every tested (d) and (k), verifies coverage and short-end bounds, and confirms the (d^4) threshold and the (d^8) frequency exponent. The short-piece codimension estimate is consistent: for (d\le N), (d^2(1+A/d^6)\le C A/d), while for (d>N), the frequency-offset moment (O(d^2)) and Markov's inequality give the stated (CA/d) expected rank after charging the full (O(A|I|)) rank on the exceptional event.

## Cost and singular values

From the determinant identity, the positive log-singular part of (G=1+L\mathcal W) is bounded by ​\(\|L\mathcal W\|_1\), while (L(Y,d)) includes the negative log-singular part. Removing singular values (v<e^{-\epsilon d}) therefore costs rank at most (L(Y,d)/(\epsilon d)), and the retained inverse has norm at most (e^{\epsilon d}). The two end remainders are bounded by

$$
CA\exp(C_2d^4-c'j),
$$

so (j=\lceil C_1d^4\rceil) with sufficiently large (C_1) gives the required decay. The middle contribution carries the independent (e^{-cd}) factor. Since ((1-P_j)W_Y) is a contraction, the removed-rank plus retained-trace-norm estimate yields the displayed (C[A+\mathbb E L(Y,d)]/d) bound.

## Finding and scope

`PASS 53405`. I found no concrete defect in reassembly order, all-depth/nondividing length handling, short pieces, output-only projection, singular-rank accounting, or the (q)-independent factors. The checker establishes finite matrix identities and integer/rank arithmetic only. The expectation estimate remains conditional on the cited interval-observation, heat-comparison, Fourier-decay, frequency-offset, and surface-trace bounds, including their uniformity at (m=0) and across all allowed lengths.

No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
