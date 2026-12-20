# Independent technical review of the full-Haar frequency-gauge estimate

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Commit: `c437783314675b59badea3bce24e2f41d871c3fd`
Date: 20 December 2026 UTC

Reviewed blobs:

- `overlap_frequency_gauge_dec20.md`: `6adf108c042cc052a19ed553603b55a8ad7bddd9`
- `check_overlap_frequency_gauge_dec20.py`: `55876e2803c6e2502ef93bdda044447956d0c086`

Exact replay:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_frequency_gauge_dec20.py
```

Output:

```text
{'independent product': 1, 'conditional density': 1,
 'crossing identity': 4096, 'crossing conjugation': 4096,
 'independent endpoints': 4096, 'face chord': 4096,
 'line fixing': 2431, 'spatial propagation': 2431,
 'all spatial bonds': 11, 'crossing arrays': 33,
 'tree deficiency': 33, 'crossing Haar power': 132,
 'radial frequency zeta': 499}
PASS 21956
```

## Finite checks and Haar power

The quaternion tests verify the endpoint rotation convention, crossing-to-identity gauge action, conjugation order, independent endpoint rotations, and the face chord identity. The spatial counting check gives (3N^3) bonds, and the crossing-array/tree checks give (qN^3) crossing factors for (q=2,4,6). The Haar-power check is exactly

$$
\left((1+\beta)^{-3}\right)^{N^3q},
$$

matching (g^q) with (g=(1+\beta)^{-3N^3/2}) after the square-root factors. No finite sign, orientation, or exponent mismatch was found.

The construction includes the short slab (k=2): the doubled thermal period is at least four, the two end slices are distinct, and the proof's relative determinant argument is stated for every (k\ge2). The checker tests even periods starting at four and does not test the analytic slab determinant itself.

## Analytic audit

The cost chain is consistent under the written hypotheses. The tree deletion in the crossing integral supplies (A-1) Gaussian leaf factors; the missing factor is absorbed into (e^{CA}). End-gauge fixing leaves only seam links, while the transverse-link chord increments are controlled by the spatial face deficits. The ρ-net count and shell summation give (e^{C(A+R)}) cells on (a_X+h_{X,m}\le R). Independent rotations in a selected cell produce (qA) crossing links, each restricted to a chord ball of radius ρ, hence the stated (e^{-CqA}g^q) lower cost. These arguments remain valid at β=0 because ρ is then a fixed small radius and the shifted Haar density is bounded below near identity.

The frequency-minors input is applied with Λ multiplier ((1+|v|)^{1/8}). The required inverse moment is ​\(\operatorname{Tr}\Lambda^{-16}\le CA\), since the frequency series has exponent two. The proof also supplies the finite-rank/strong-limit route, the Λ-weighted trace-norm bound for Δ, the bounded holomorphic inverse on the polydiscs, and the diagonal determinant lower bound from the thermal-circle response. These are sufficient for an (e^{-C(A+R)}) relative-determinant cost, and the subsequent (e^{-\eta j}) summation is valid for η chosen above the cost constant.

The independent-rotation step uses pushforward of the original gauge measure rather than assigning Haar measure to fixed links; this is the correct measure distinction. Gauge invariance of (h_{X,m}) requires the boundary action to be unitary and frequency-independent, as explicitly assumed. Strict positivity of the local gauge weight near identity is also an essential hypothesis for the lower crossing-product bound.

## Domain and scope limits

The checker establishes quaternion identities, finite bond counts, and the radial zeta sum only. It does not prove the true SU(2) Haar Gaussian estimate, measurable end-gauge representatives, Fourier trace-class decay, uniform inverse bounds at (m=0), or strong convergence of the common projections. The theorem is therefore conditional on the cited overlap surface/thermal/crossing/minor estimates and on one common uniform Λ budget for all (N,β,k,m). No additional (k)-dependent loss is hidden in the written proof, but the uniformity in (k) is an analytic assumption supplied by the cited Wilson-gap and thermal-circle inputs, not by this checker.

## Finding

`PASS 21956`. I found no concrete defect in the short-slab treatment, Haar exponent, endpoint rotation order, spatial-cell count, lower determinant mechanism, or stated cost. The result remains an analytic theorem conditional on its explicit gauge-measure, Fourier-domain, inverse, and common-law hypotheses; the finite checker does not independently establish those limits.

No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
