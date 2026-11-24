# Wilson current, complete source variation, and actual one-loop coupling

This packet is part of the one coherent Wilson–Majorana continuation
in `../scope_and_packets.md`. Its base action, canonical/hopping field
conversion, normalized 3C block, thermal spin structure and real mass
interval are identical to the other Wilson packets. It imports no
native-action completion points.

| Fixed gate | Complete result in this packet | Main proof |
|---|---|---|
| C09 | Actual Wilson logarithmic gauge coefficient six; full finite Majorana factor; normalized compact-fiber Laplace bridge and finite first-step matching | [compact_one_loop.md](compact_one_loop.md) |
| E01 | Actual 96-element thermal-group classification: two relevant curvature–gluino channels, all twelve derivative channels, one independent cubic channel, and two mass descendants; separate identities and residual classes | [thermal_channels.md](thermal_channels.md) |
| E02 | Exact current divergence with force coefficient minus one, all finite Wilson defects, full two-source contacts and the bare-zero-mass minor endpoint | [current_and_ward.md](current_and_ward.md), Sections 1–4 |
| E04 | First original-link derivative with every zero-, two- and four-position Pfaffian minor, complete averaging/test derivatives, and full compact Haar integration by parts | [source_link_derivative.md](source_link_derivative.md) |
| E06 | Full four-component untwisted odd variation with the actual thermal parameter condition, exact action and measure variation, every source contact and one complete finite defect | [current_and_ward.md](current_and_ward.md), Sections 5–7 |

The finite exact replay is

```bash
python n1/research/stage30_20261124/wilson/ward/verify_wilson_ward.py
```

It writes [wilson_ward_certificate.json](wilson_ward_certificate.json).
The checks cover all 96 coordinate elements, all 80 entries of the
symmetric cubic-spinor tensor, the complete thirteen-column local
quotient, current Clifford and heat traces, antiperiodic summation
by parts, the normalized full 3C block with source and link
derivatives, and all sixteen ordered insertions of a finite odd
Ward integral. These finite computations check the identities they
execute; they do not replace the analytic arguments or independent
scope review.

No renormalized mass, renormalized supercurrent, restored
supersymmetry, uniform infinite-scale gauge integration or
supercharge algebra is claimed. The Wilson term, clover product
and Bianchi defects, point-split cubic term, physical kernel
strata, thermal seam and all induced source degrees remain.
The coefficient six is calculated on the massless perturbative
branch, not uniformly at fixed nonzero dimensionless bare mass.
The exact first-step matching retains its finite regulator
constants and is not identified with the logarithm alone.

Completion credit is assigned only by the parent ledger after the
independent reviews. This packet itself does not edit the score.
