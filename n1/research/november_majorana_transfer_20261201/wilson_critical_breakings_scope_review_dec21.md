# Independent scope review: Wilson critical-breaking package

Human operator: Li Botao.  Proof author: OpenAI Codex GPT-6, `/root`.
Independent reviewer: GPT-5.6 Luna within Codex, `/root/row_scope`.
Reviewed Wilson input commits:

`e1dc7adcd7354f623292858a175ddbafae19699e`,
`64917a51f5b26d19bb1e499e35c89e2d8212cbaf`,
`f3dcb1a3fd6c13e8cd2a1cff0c0583275dbb2a17`,
`36242b78c3725d2ec12b3c8c3c99ff5b175afa76`.

## Independent replay

I extracted each pinned checker and its required local dependencies from the
corresponding commits into scratch directories.  No repository checkout,
branch, or reference changed.  The four independent replays returned:

```text
python3 -I -B check_wilson_critical_products_dec21.py
PASS 86254 exact assertions

python3 -I -B check_wilson_root_breaking_dec21.py
PASS 122919 exact assertions

python3 -I -B check_wilson_tree_ward_dec21.py
PASS 1016637 exact assertions

python3 -I -B check_wilson_edge_contact_dec21.py
PASS 335514 exact assertions
```

The pinned checker blobs are `6b3488fb33b3020c1a284f99a36777fb5c2e3718`
for tree-Ward at `f3dcb1a3` and `e24d6e2060a8589a39780e4393d93e991b73eb41`
for edge-contact at `36242b78`.  The tree-Ward output separately contains
the `common prefix: 776466` assertion family.

No finite sign, parity, contact, root-count, transport, seam, power-counting,
or stated range defect was found.  These certificates validate finite
identities only.  They do not prove the imported transfer, compression,
thermal-kernel, or local-sheets estimates.

## Actual cumulative results

The critical-products proof gives exact ordered Berezin contacts on the full
signed Wilson measure, including singular fields and collisions.  For
$k=l+3r$ it gives the saturated breaking estimate.  For the general sector
$k\le l+3r$ it gives the explicit Taylor contact expansion and remainder

$$
\left|\mathcal B(\Phi)-\mathcal B_0(\Phi)-\mathcal C(\Phi)\right|
\le C a\beta^{D+r/2}\|\Phi\|_{C^{s_0+1}}.
$$

The strict scope matters.  For one breaking with $k=l+1$, the first contact
has order $P+3$, and the undifferentiated diagonal coefficient is not
determined by this theorem.

The root-breaking proof extends the spatially transported row bounds to
arbitrary fixed numbers of ordinary and equation rows.  It gives decay for
bare rows and controlled bounds when root preimages are not macroscopic.  It
explicitly leaves a macroscopic-root loss for general $k\le l$.  The tree-Ward
proof gives $o(1)$ for the stated $\mathcal B_0$ spatial-transport sector,
including the entire original $k=0$ breaking and fixed-order unpaired ordinary
rows.  It does not cover an equation assigned to a breaking slot, a transport
changing time, or a further physical current source.  The edge-contact proof reduces the full breaking to
one undifferentiated diagonal contact when $l=k+1$, and proves that all other
displayed terms are negligible.  It explicitly leaves the value of that
undifferentiated contact unresolved.

These are substantive partial results on the original Wilson--Majorana law.
They retain the negative exponent, oriented charge divisor, thermal seam,
physical source powers, equation subtraction, collisions, and unsaturated
rows in their stated domains.  They do not construct a critical mass or an
interacting critical trajectory.

## Map 1.7.0 acceptance

No status or grade increase is justified by this package alone.  The existing
partial grades remain supported by real new suppliers.

- `B08.5`: remain partial, grade $1/2$, weight $0.2$, earned $0.1$.  The
  contact and tree estimates do not identify the complete renormalized local
  soft-mass coefficient or establish locality on an actual critical
  trajectory.
- `C14`: remain partial, grade $1/2$, weight 2, earned 1.  The proofs retain
  unsaturated rows and singular contacts, but do not supply the full
  massless physical source integrability and near-zero normalization ratio.
- `C18`: remain partial, grade $1/2$, weight 1, earned 0.5.  Ordered contact
  cancellation does not provide induction-wide vacuum normalization or a
  volume-uniform source-to-partition ratio.
- `D02`: remain partial, grade $1/2$, weight 2, earned 1.  The fixed-order
  full-minor identity and the $k=l+3r$ and $k\le l+3r$ bounds are genuine
  progress.  General residual sectors, all coefficient dependence, physical
  normalization, and cutoff tightness remain open.
- `D03`: remain partial, grade $1/2$, weight 2, earned 1.  The explicit
  Taylor seminorm and collision contact are useful, but no dense full local
  observable family and one common compatible coincident renormalization
  scheme are established.
- `E07`: remain partial, grade $1/2$, weight 2, earned 1.  The tree and edge
  estimates control substantial pieces of the source-weighted Wilson defect.
  For Wilson, the admissibility-collar term in clause 1 is not present under
  this regulator; the alternative-regulator exception instead requires the
  actual Wilson defects to be enumerated and controlled, not silently declared
  absent.  The remaining open E07 clauses are the low-energy-weighted
  reconstruction variation, extra gauge-action derivative control, and
  differentiated fermion-minor backreaction on the unrestricted physical
  source class.  The package does not establish the complete physically
  normalized defect on one critical trajectory.
- `E08`: remain partial, grade $1/2$, weight 2, earned 1.  The package gives
  exact finite contact elimination and restricted remainder bounds, not a
  local insertion expansion with a uniformly controlled quantum remainder on
  the full fluctuating measure.
- `E10`: remain partial, grade $1/2$, weight 1, earned 0.5.  Equation
  contacts are explicitly reduced, but the unresolved $l=k+1$ diagonal
  coefficient prevents the Schwinger-Dyson contact theorem for arbitrary
  renormalized composites.
- `E11`: remain partial, grade $1/2$, weight 1, earned 0.5.  Separated
  sectors and selected ordinary insertions are controlled, but every finite
  collection, both chiralities, all saturated sectors, and the required limit
  exchanges are not supplied.
- `E12`: remain partial, grade $1/2$, weight 2, earned 1.  These are equation
  and one-breaking contacts, not the complete single-supercurrent
  transformation operation with mixing and scheme control.

The decisive remaining conditions are the unresolved $l=k+1$ diagonal
contact, arbitrary macroscopic root sectors, complete low-energy source
control, the normalized critical trajectory, and the full renormalized
contact and current hierarchy.  The package supports retaining partial
credit.  It does not justify a higher grade, completion status, or score
increase in Map 1.7.0.

This is an independent AI review, not human refereeing and not formal
verification.  Signed: GPT-5.6 Luna within Codex, `/root/row_scope`,
21 December 2026 UTC.
