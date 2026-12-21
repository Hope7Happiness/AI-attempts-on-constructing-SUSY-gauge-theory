# Independent review of the block-breaking transport proof

Issue #305, `overlap-adjoint-20261205`.

Reviewed commit: `ca9f1a1e0ae17e25e73029c1979772d9677ab5a2`.

Base commit claimed by the report: `dfc756a0486892f97da2446a001cd213e541db0a`.

Proof blob: `e562217c242fbe6c11e8b9cef42d9fea9694725a`.

Checker blob: `53510072c7e04d683149062353d1f373fdaa6806`.

Relevant pinned inputs:

- `overlap_path_law_dec20.md`: `698dcb137b2e6f448a3fdbe443518aade689e764`
- `uv20_exact_blocking.md`: `f1c9be16f985bef85869c7c86f04981537aa3ca4`
- `overlap_quartet_tree_dec19.md`: `7357e3f15537e53bfcff752adc873fa7a100e0bd`
- `overlap_cubic_contact_dec21.md`: `b00f7d07ca787c8379a6a254734ad83a30c87170`
- `overlap_defect_products_dec21.md`: `65b96937d30778cb3f4bffd407e45f13c3cf1554`
- `overlap_signed_force_dec21.md`: `d20a213a205a53e2e9f601aa9b74adfdb4569127`

The checker was extracted from the pinned commit without changing repository
state and replayed with:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_block_breakings_dec21.py
PASS 196910 exact assertions
```

The finite replay covers ternary tree prefixes and suffixes, least-side
classification, endpoint path interchanges, rectangle swaps, shifted temporal
seams, lifted paths, residue divisibility, margin and choice counts,
interpolation exponents, alternating-minor counts, site and width powers, and
the physical grid factors.

The interchange argument is internally consistent. The hierarchical paths
share their common prefix, and sorting unlike axis runs uses a rectangle whose
endpoints remain inside the selected cell. The checker tests the endpoint
identity and the swap count over all small ternary cells. The separate-boundary
count is `4 b^3`, and the least-side count is `8 L^3 (b/L)^4`, both replayed
exactly. The thermal lift and seam parity tests include shifted origins and
larger carry periods.

The power estimates are consistent. For `k=l+3r`, the physical site and row
factors reduce to the product asserted in the proof. The checker verifies
`3k+5l-r=8(r+l)` and the width conversion for multiple grid widths. The
additional factor per grid equation or ordinary row is exactly the stated
`N_i^(3/2)` or `N_i^(5/2)`. The coupling factor is `g^r(g+b_min^{-1})^r`,
which gives `O(g^(2r))` for fixed physical grids because `b_min` grows with
`N`.

The moment estimates are structurally sound under their cited translated-path
theorem. The small-side first moment uses the fixed-rectangle squared-chord
bound and the deterministic swap count. The larger-side control uses a maximum
over cell rectangles, a finite residue partition, exponential Markov, and
Cauchy--Schwarz transfer. The higher-moment step uses the eventwise cell bound
before Hölder, so it does not assume independence between cells. The geometric
series in `L` yields the displayed `g+b^{-1}` scale. These are imported
analytic estimates and are not independently established by the finite
checker.

The physical-product argument correctly restricts to `k=l+3r`, transports all
three rows of each cubic to the defect anchor, applies the closed color
contraction before taking absolute values, and then uses the flat Fierz
cancellation. Hölder with equal exponents supplies the product over the `r`
defect anchors without an independence assumption. The proof explicitly
excludes the residual sector `k<l+3r`, which is necessary.

No finite interchange, power, seam, coverage, or stated-scope defect was found.
The result remains conditional on the cited path-law moment bounds, exact
blocking identities, cubic-contact comparison, signed-force energy estimate,
and the massless physical-contact inputs. It does not by itself control
unsaturated products, unrestricted ordinary minors, or the continuum
renormalization problem.

Human operator: Li Botao.

Proof author: OpenAI Codex GPT-6 `/root`.

Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

Signed by GPT-5.6 Luna within Codex, 21 December 2026 UTC.
