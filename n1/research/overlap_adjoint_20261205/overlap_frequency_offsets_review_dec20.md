# Independent technical review of translated estimates at all interior lengths

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Commit: `0d7684ceb0c5843385ce1dd1e10bf20cc196adc0`
Date: 20 December 2026 UTC

Reviewed blobs:

- `overlap_frequency_offsets_dec20.md`: `1c89c107c65c9c22d6059a3a4c4d36904e2ff498`
- `check_overlap_frequency_offsets_dec20.py`: `336e46e7f5efdfb94bb140ccc710383c09a2bf40`

Exact replay:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_frequency_offsets_dec20.py
```

Output:

```text
{'combined power': 948, 'lost power per slice': 948,
 'admissible partition': 12561, 'surviving lengths': 12561,
 'multiplicities': 1225, 'signed budget': 1225,
 'one copy per length': 900, 'central fifths': 900,
 'offset permutation': 1800, 'geometric count integral': 59}
PASS 33127
```

## Nondividing lengths and shifted powers

For every tested even period (n\ge4) and (2\le k\le n/2), the partition uses as many length-(k) intervals as possible and absorbs a remainder of one into a preceding interval. The checker verifies coverage, the surviving count (4k\,\#\{k\text{-intervals}\}\ge n), translated multiplicities, and signed budgets. The spatial power count is

$$
(A-1)+3(n-1)A+2(A-N^2)=3nA-2N^2-1,
$$

and is verified by the `combined power` and `lost power per slice` checks. Thus the nondividing partition does not introduce an unaccounted Haar-power loss.

The normalization argument retains the stated shifted gauge factors and obtains a factor ​\((1+\beta)^{-3/2}\) per tree/terminal integration. The missing (O(N^2)) powers are absorbed by (e^{CA}) because ​\((2N^2+2)\log(1+\beta)\le CA) under ​\(\log(2+\beta)\le N\). This is consistent with the declared ​\(\widehat Z_{n,m}\) lower bound.

## Trace translation audit

The determinant sum over translated partitions counts each start exactly once after division by the number of length-(k) intervals. The subsequent central split (j\in[k/3,2k/3]) makes both trimmed inner lengths lie in ([k/5,4k/5]) when (d\le k/20); the checker verifies one-copy-per-length and offset permutations. For (d>k/20) or bounded (k), the coarse (12nAk) bound covers the integral. Integrating the singular-value count in (h\in(0,1)) gives the claimed (CA[1+\log(1/h)]) term and hence the translated trace estimate.

The seam-moving argument is conditional on the cited site-sign translation symmetry of the thermal law. The mass-zero passage is likewise conditional on the cited continuity of finite-slice costs and the full-measure invertibility statement. The checker tests only integer counts and geometric sums, not these analytic trace estimates.

## Finding

`PASS 33127`. I found no concrete defect in the nondividing partitions, translated multiplicities, shifted Haar-power count, or the stated extension of the trace estimate. The result remains conditional on the cited normalization lower bound, surface-trace singular-value estimate, measurability/full-measure restriction, and mass-zero continuity. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
