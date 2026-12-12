# Reproducing the complex-link tube checks

Run from the root of
`lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory`.
The seven route inputs are existing companion files in
`n1/research/overlap_adjoint_20261205/claude_donor_transfer/`.
Their exact Git blobs are checked by the script; the six original
route inputs are pinned at commit
`0ae32e7b874cee486488de96dfae989af05de275`, and the evaluated proof has
Git blob `816210cdf16e5e9bb1e5354a81910ccc835db410`.

The two external dependencies belong to
`yang-mills-group/OpenAI-chiral-20261115`, commit
`986dd35e0c0c930b90b0cd5886fb066ff7126be0`:

| Path in donor repository | Required Git blob |
|---|---|
| YM/CF/Tulip/Lens.lean | 69083f010e29ce3e954bf3bd0a579d8a6cfeaf8a |
| YM/CF/Tulip/Tag.lean | c26046e436af8f19f1133603ec655b2ceb478573 |

Supply a checkout at that commit:

```bash
python3 n1/research/overlap_adjoint_20261205/claude_donor_transfer/check_all_level_complex_link_tube_exact.py --donor-source-dir /absolute/path/to/OpenAI-chiral-20261115
```

The argument may instead name a directory containing the two exact
files directly as `Lens.lean` and `Tag.lean`. A local-only fallback
also checks `complex_link_tube_inputs/` beside the script. No duplicate
route or donor source is needed in the published repository.

The expected result is **54 exact assertions passed**, including nine
source blob checks. The script writes
`all_level_complex_link_tube_exact_checks.json` beside itself. It uses
Python's standard library and rational arithmetic, and records the
proof's Git blob and SHA256. These finite checks certify the displayed
scalar arithmetic and input provenance; the accompanying signed review
audits the operator analysis. They do not run or claim Lean compilation.

The distinct review checker is run separately. Its source-directory
argument also accepts a checkout root or the directory containing the
two files directly:

```bash
python3 n1/research/overlap_adjoint_20261205/claude_donor_transfer/check_all_level_complex_link_tube_review.py --donor-source-dir /absolute/path/to/OpenAI-chiral-20261115/YM/CF/Tulip
```

It checks all 81 sites and all 633 shortest paths in a full 12-by-972
block fixture, with 216 independent oriented ports and noncommuting
Gaussian-rational matrix entries. Its 280 exact assertions include the
principal plain-transpose Gram normalization through order five and
the final proof's immutable Git blob.
