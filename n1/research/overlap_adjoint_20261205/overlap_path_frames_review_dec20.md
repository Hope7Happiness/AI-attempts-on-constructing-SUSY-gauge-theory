# Independent technical review: overlap path frames

Issue #305, `overlap_adjoint_20261205`, adjoint-overlap C14 and C18 at B08.5,
D01 and D02.

Date: 20 December 2026 UTC. Operator and proof author: Li Botao, OpenAI
Codex GPT-6 `/root`. Independent reviewer: GPT-5.6 Luna within Codex,
`/root/luna_verification`.

## Pins and replay

Input main: `3b406b13ce754b73f3da17b249a471f61a8f1258`.

Technical commit: `1fd1a9bc8d348282715b0fa977f5d6e4cfb12765`.

Proof blob: `fce3c4490e43dc681093f84d88351bfb097676f1`.
Checker blob: `669e4a2731e4093f95f35b789ca7e04420a59244`.

Repository-relative replay:

```text
python3 n1/research/overlap_adjoint_20261205/check_overlap_path_frames_dec20.py
```

Result:

```text
{'clamped': 67623, 'coarse': 80049, 'descending': 67623,
 'haar': 63, 'length': 44, 'lift': 48, 'miss': 2022,
 'ordered': 44, 'product': 946, 'series': 63, 'slabs': 315,
 'split': 10078, 'tail': 56090}
total 285008
```

## Technical audit

The event estimate uses the original pure probability and the same pure
construction for Wilson. The selected power-of-three `r` gives
`r ell/beta >= delta/(3 ell)`, so the cube Haar-ball cost and the closed-cube
slab inequality produce the stated event probability. The rectangle failure
union is over the declared internal rectangles, and the 32 coarse-edge
conditions are obtained from the corner rotations and independent Haar balls.
The checker covers the Haar powers, cube lifts, lengths, and slab factors.

The periodic offset average is genuinely periodic because translations
permute the offsets. At each dyadic scale the path has at most eight runs
before sorting; all joins preserve the ordered product. The 28-swap bound and
the geometric sum over scales give the `sqrt(s ell/beta)` path comparison.
For two endpoints, the meeting probability `min(1,2h/s)` yields the same
bound after splitting scales at `h`; the final corner connection is controlled
by the coarse-edge condition. The checker independently tests meetings,
ordered products, lifts, and all path lengths.

The clamped-cube argument uses meetings of the unclamped paths, so an early
clamped meeting followed by a later separation is not counted as a false
unclamped meeting. Coordinatewise descent keeps all sorted runs inside the
closed cube. Radial projection is legitimate because the averaged product
has norm at least `3/4`, and the stated Lipschitz bound follows from the path
length and the open norm margin.

For the logarithmic estimate, the binary split keeps the noncommuting order:
`PQ-1=(P-1)+(Q-1)+(P-1)(Q-1)`. At each depth the total segment length is
bounded by the parent length, while the number of depths is logarithmic. The
principal logarithm is available on the declared short-segment range, and the
log-series remainder contributes the displayed `ell^2/beta` term. The same
argument applies to every internal segment of the local frame.

## Verdict

No defect was found in the event probability, clamping logic, joins, growth in
`r`, path ordering, meeting estimate, coarse-edge connection, or logarithmic
remainder. The checker replay validates all listed finite combinatorial and
majorant tests. The result is a scoped frame construction under its pure-law,
grid, rectangle, and slab hypotheses; it is not by itself a complete
continuum source or critical-trajectory theorem.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
