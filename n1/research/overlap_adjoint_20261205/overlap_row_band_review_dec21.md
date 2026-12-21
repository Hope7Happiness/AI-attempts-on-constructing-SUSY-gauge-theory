# Independent critical review: physical terminal overlap band

Issue #305, `overlap-adjoint-20261205`.

Input base: `cafb63c257cbaeed40dd4ef8a0c57cba8c44b615`.
Technical commit: `b8cb3eb3a9a032cd05e248738817c896aa63b215`.
Proof blob: `5e292c47efbb1b5d8c28de222c9392a5fcd364ec`.
Checker blob: `af92ea211b0e5006825ce365c456e4f5573ee93e`.

Operator and proof author: Li Botao, OpenAI Codex GPT-6 `/root`.
Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

## Exact replay

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_row_band_dec21.py
```

Receipt: `PASS 73642 exact assertions`.

## Technical audit

For both (P=\Pi) and (P=1-\Pi), the free Fourier derivative is obtained
from a real and imaginary site-rotation wave, not from an eigenbasis
derivative. The forward-link denominator has the correct sign and reversing a
link changes only the coordinate sign. At opposite frequencies the two free
projections sum to (1\mp\Gamma\cos p), whose least eigenvalue is
(1-|\cos p|>0). Together with the three adjoint color generators this gives
a uniform nonzero derivative for every spin-color vector.

The locality argument uses fixed Wilson contours, exponential conjugation,
the derivative Duhamel integral, and Fourier inversion of the compactly
supported smooth test. The resulting derivative blocks have summable
polynomial decay uniformly in volume. The finite comparison is made in a
fixed lifted box with no local spin seam; output and input truncations are
controlled before the real-chart choice. This is the correct order for
choosing one scalar real test for each vector and sign.

The ternary construction selects first-direction bonds unused by every
transport path. Removing the path transport and seam signs leaves a constant
cell input and loops inside a subcell. Coordinate sorting, reversal
cancellation, and common upper transport preserve the endpoints and only
introduce bounded fundamental-face chords. The checker tests negative runs,
shared frames, seam signs, and unused fourth offsets.

The good-subcell argument is conditional on the Wilson perimeter estimate.
Bad faces are grouped by finite grid residues and offsets, and the
exponential Markov budget absorbs the finite subset, orientation, and grid
union. For a fixed good subset, selected bonds have disjoint staples, so the
conditional Haar densities factor. The quaternionic chart has three real
coordinates, and the local Wilson exponent gives the stated
(C\beta^{3/2}e^{-c\beta|q-q_*|^2}) upper density. The diameter argument uses
one derivative with a fixed sign and bounds all cross-link derivatives by the
chosen separation; it therefore gives the product probability
((C h\sqrt\beta)^{M_0}). The small-test subset sum and the finite complex
unit-sphere net are ordered after this fixed-subset estimate.

Summing the disjoint central halves gives a block-diagonal lower bound. The
omitted long-distance operator is controlled by both row and column sums of
the locality estimate; (a^4\ge Vs) makes it smaller than the target
\(\beta^{-1/2}\) scale. The final union over widths, origins, signs, cells,
and nets is polynomial or (e^{O(a^4)}), and the pure estimate is transferred
to the stated laws only through the cited Cauchy--Schwarz/Wilson-collar
comparison.

The checker validates both signs, derivative identities, strict spectral
lower bounds, color-generator strength, path independence, seam lifting,
subcell placement, Haar chart exponent, diameter estimates, and grid
divisibility. It does not independently establish the Wilson-collar
probability, perimeter large-deviation estimate, conditional staple-density
factorization in the full gauge law, locality contours, or transfer to the
sea/coefficient/terminal-top laws.

## Verdict

No finite sign, Fourier, path, chart, derivative, width, simultaneous-lower-
bound, or net-count defect was found. The terminal-band theorem is technically
consistent at its stated scope but remains conditional on the cited locality,
perimeter, Wilson-collar, and probability-transfer hypotheses.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
