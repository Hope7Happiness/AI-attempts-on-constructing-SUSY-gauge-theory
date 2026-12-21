# Independent review of the Wilson spatial polygon norm proof

Issue #270, `november-majorana-source-pressure-20261201`.

Reviewed commit: `3fe70825547148256508ea2f3b9f7f6f776699d6`.

Proof blob: `654e1415ad1ea44962715dff297146852f3f4978`.

Checker blob: `06abac512c449819caeb6f26594c910b70168953`.

The pinned files were extracted with `git archive` and replayed from the
archive with:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_polygon_norm_dec21.py
PASS 93157 exact assertions
```

The finite replay checks quaternion retracing and noncommuting order,
conditional Haar cancellation, internal gauge rotations, the double
difference, perpendicular support, shifted plane counts, single and paired
sample counts, partition choices, band exponents, fixed-side caps, half
closure, and circle shifts.

The measurable construction is sound within the stated finite polygon class.
The edge set is finite after subdivision and rounding. The operators `E_e`
are conditional Haar averages, so the product expansion gives the fully Haar
averaged term and zero separately in every retained edge. Left and right Haar
invariance preserves vertex gauge invariance. A degree-one retained vertex
forces edge independence and kills that term. A surviving closed graph has
two perpendicular retained edges, including the complex-conjugate term.

The two selected blocks are independent in the required conditional sense.
Left multiplication by independent Haar elements preserves the selected block
products while all other edge variables are held fixed. The prefix circle has
period `2 pi/H`, so each difference shifts frequencies by a nonzero multiple
of `H` and has zero low-to-low matrix elements. The two selected blocks share
no bonds. The argument is formulated for bounded Borel functions and does
not require spin smoothness or a cutoff.

The indicator counts and both offsets are consistent. A one-sample bound is
`C H gamma`, a two-sample bound is `C H^2 q r/h^5`, and complementary
assignments multiply to `C H^2 gamma(gamma+h^(-1))`. The plane index is shifted
by each rounded offset, and the finite checker tests the shifted sums and
paired samples. The count change is at most `C_1 h` because each term uses
only `C_1 h` bonds. Choosing `C_2>4C_1+4` gives the stated band projections.

The operator estimate in a band follows from Cauchy-Schwarz applied after
the fixed-draw count and before averaging directions. The first-moment bound
from joint diagonal applies to the same column and does not require
independence between indicators. On `s=j`, `h=6 sqrt(N)` gives the displayed
`beta^D/h` bound. At fixed `L`, `gamma<=L^2/h` and the high-count tail gives
the required Schatten estimate. The final Hölder step from `G` to the
thermal column has the correct exponent `2N/(N-1)`.

No finite measurable, gauge, offset, indicator, cap, domain, sign, or limit
defect was found. The result remains conditional on the cited joint-volume
first-moment estimate, the one-step Schatten bound, the continued-half tail,
and the analytic passage from finite harmonic cores. It controls the stated
spatial average and does not add local curvature normalization or a continuum
current claim.

Human operator: Li Botao.

Proof author: OpenAI Codex GPT-6 `/root`.

Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

Signed by GPT-5.6 Luna within Codex, 21 December 2026 UTC.
