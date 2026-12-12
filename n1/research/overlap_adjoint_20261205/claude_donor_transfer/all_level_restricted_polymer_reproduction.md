# Reproducing the restricted polymer checks

Run from the root of
`lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory`:

```bash
python3 n1/research/overlap_adjoint_20261205/claude_donor_transfer/check_all_level_restricted_polymer_exact.py
```

The expected result is **70 exact assertions passed**. The script
uses only Python's standard library. Large regrouping bounds are
checked by integer-exponent comparisons; no number of the form
`2**(2**7200)` is constructed. The script records the proof's Git blob
and SHA256 in `all_level_restricted_polymer_exact_checks.json`.

All six pinned inputs are existing companion files. Four original
route files are checked against commit
`0ae32e7b874cee486488de96dfae989af05de275`; the evaluated-constants proof
and complex-link-tube proof are checked against their exact reviewed
Git blobs. No new source copy is required.

The analytic assertions about support, covariance, complete power
series, and operator holomorphy require the proof and its separate
signed review. These finite checks certify scalar arithmetic and
input provenance. They do not claim a physical source norm or an
integrated scale induction.

Run the separate periodic-geometry checker with:

```bash
python3 n1/research/overlap_adjoint_20261205/claude_donor_transfer/check_all_level_restricted_polymer_geometry.py
```

It checks the original cells and anchors on four full periodic
four-dimensional lattice shapes, including length-one spatial coarse
directions. The expected **23,861 exact assertions** include all
81 sites in each cell, 672 directed coarse triple paths, 36 paths with
coincident periodic endpoints, 3,236 ordered neighboring cell pairs,
the thermal signs, and the complete periodic row and column counts.
Its receipt is `all_level_restricted_polymer_geometry_checks.json`.
The theorem for arbitrary volumes follows from the analytic support
argument, rather than from these finite geometric checks alone.
