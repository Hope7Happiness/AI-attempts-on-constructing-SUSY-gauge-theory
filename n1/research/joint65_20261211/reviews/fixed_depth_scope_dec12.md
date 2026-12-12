# Independent scope and grade review

Reviewer: `/root/scope`, GPT-5.6 Luna. This is an independent internal AI
review from a model family different from the GPT-6 authors. Operator: Li
Botao.

Task routes: Wilson--Majorana, Issue #270, and adjoint overlap, Issue #305.
Primary gate: C15. Interfaces reviewed: C14 and C18, with consequences for
C16 and C17. The repository was not edited and no assessed grade was changed.

The live GitHub Issue API returned HTTP 404 for both issue URLs from this
environment. The local task specifications, AGENTS.md, COORDINATION.md,
AGENT_BRIEFING.md, and milestone catalog were therefore used for the declared
task and acceptance clauses.

## Input and exact evidence pins

Input main: `de23034a2fc588a3162b9f4f00da24f0eed106bc`.

The reviewed proof commit is `9e8bdb22ecde15541581c1f6aaa9d0ee84d4baef`,
whose ancestry contains the stated input. The four proof and checker blobs at
that commit are:

| File | Git blob |
|---|---|
| `n1/research/joint65_20261211/product_wick_dec12.md` | `abc52034aa9f1a8dc47c0311f71a4a1e8cd053d2` |
| `n1/research/joint65_20261211/check_product_wick_dec12.py` | `9ed1687f36c2e6af18ddc6b32c386bb97300aebf` |
| `n1/research/joint65_20261211/hard_fiber_dec12.md` | `03fc274f4e174b96c306698c15b31380e65e22d1` |
| `n1/research/joint65_20261211/check_hard_fiber_dec12.py` | `05f8eca17c977f4c03e235ce6030b85cc59f06ae` |
| `n1/research/joint65_20261211/gauge_first_dec12.md` | `bb2a55ee8bba819a51c84b72efc9c6e51e30897c` |
| `n1/research/joint65_20261211/check_gauge_first_dec12.py` | `523743a8f8cbfe7e60379da7fd44007fa76d9dc3` |
| `n1/research/joint65_20261211/fixed_output_dec12.md` | `d3a84202086de0aa77ba97ab5377aa9d8b6e750f` |
| `n1/research/joint65_20261211/check_fixed_output_dec12.py` | `7a13f620383888059f0fbe2a219ce4b35f9add38` |

The authors identify the derivation as OpenAI Codex GPT-6, `/root`; this
review is GPT-5.6 Luna and is therefore separately attributed.

## Commands actually run

From `/Users/libotao/.codex/worktrees/susy-both-100/susy`:

```text
python3 -I -B n1/research/joint65_20261211/check_product_wick_dec12.py
product Wick {'skew Wick': 1016, 'shifted Berezin': 2176,
'exterior dimension': 34, 'tree cancellation': 1442,
'connected log': 6, 'tree count': 6, 'noncommuting': 1,
'ordered tail': 17, 'grouped inverse': 17} total 4715

python3 -I -B n1/research/joint65_20261211/check_hard_fiber_dec12.py
hard fiber {'ordered boundary': 27592, 'swap count': 27592,
'prefix lengths': 27592, 'face multiplicities': 27592,
'ordered free product': 27592, 'elementary edge': 434940,
'forest and solves': 2, 'free links': 2, 'radial multiplicity': 401,
'radial bound': 1, 'clip': 1, 'coupled choices': 16,
'positive coefficients': 80, 'all cuts': 16, 'composed counts': 16,
'subset reserve': 9216} total 582651

python3 -I -B n1/research/joint65_20261211/check_gauge_first_dec12.py
compact gauge first 101 polymers 118 families {'unique expansion': 118,
'all disjoint families': 1, 'all coefficients': 1792, 'endpoint': 16,
'reflection': 48, 'whitener': 1620, 'sign chunk': 1, 'long tail': 23,
'tag incidence': 49, 'Taylor integral': 40} total 3708

python3 -I -B n1/research/joint65_20261211/check_fixed_output_dec12.py
fixed output {'coisometry': 4, 'kernel body': 4,
'terminal normalization': 4, 'singular lifted body': 4,
'saturated coefficient': 4, 'stationary contact': 1024,
'singular history': 1024, 'tagged mixture': 8, 'coefficient': 17,
'gap constant': 34, 'residual': 5831, 'event': 1296} total 9254
```

All four commands exited successfully. The finite programs test the declared
algebraic, path, exterior, matrix, precision, polymer, contact, singular-
history, recursive-energy, and finite-event identities. They do not simulate
the physical Haar integral, prove the analytic uniformity claimed in the
prose, or establish a volume/depth-uniform next-input theorem.

## What is proved at the stated scope

The product-Wick note gives an absolute rooted interaction norm for a shifted
finite-support exterior interaction, a finite connected-polymer logarithm, and
guarded compact extensions for inverse, logarithm, and inverse-square-root
arrays. Its own boundary states that the result is conditional on genuine
compact input estimates and does not normalize by the physical partition.

The hard-fiber note gives an exact Haar disintegration and ordered hard-product
geometry at fixed (b=3^j), with (j) fixed. It constructs a stationary
small-terminal-field reference, positive local decompositions, and a
simultaneous rough estimate on compact auxiliary tuples. The note explicitly
leaves the full fermion/source integral, terminal rough backgrounds, and scale
dependence to separate estimates.

The gauge-first note inserts all fine Berezin variables, frames, source rows,
and compact-fiber factors into a finite-support polymer construction. It gives
a conditional stationary output, source tags for intermediate and fine
plaquettes, and an extensive-free local rough-event estimate in the
conditional scalar. Its compact cap is a small terminal-plaquette domain; it
does not control rough terminal fields under the original physical vacuum.

The fixed-output note gives, at fixed (b), the full conditional output with
all exterior degrees and a (C g^2) remainder in a finite-link-support norm.
It also gives the exact stationary contact, singular-history continuation, and
the shifted next interaction at width (3b). The displayed domain restricts
Wilson to the stated fixed-(b) mass interval, overlap to (0\le m\le1),
requires a small terminal plaquette cap, and takes (g) sufficiently small at
fixed (b). The constants may depend on (b).

The strongest new statement is therefore a genuine fixed-depth conditional
supplier, not a complete physical blocking step. The note itself states that
one must still integrate the terminal density and retained coordinates, divide
by the original (Z_m), and pay every physical row factor. It also states that
the terminal rough part remains open, that constants are not uniform in (j),
and that no calibrated Wilson trajectory or C14--C18 closure follows.

## Independent gate comparison

### C15: complete physical step

The unchanged acceptance requires one theorem combining small-field integration,
the complement, massless source control, and operator extraction for the same
regulator; it must verify every output parameter, interaction, source weight,
and analytic radius against the next-step input hypotheses; and it must preserve
the declared source normalization, gauge covariance, and axial/breaking law.

The packet supplies the following partial components:

1. The compact gauge fiber and all fine Berezin variables are retained at the
   stated fixed depth.
2. The stationary contact, singular histories, all-degree finite-support
   remainder, and one shifted next interaction are written with explicit
   conditional bounds.
3. Exact composition transports the stated coefficientwise symmetries.

The missing conjunction is decisive. The proof is restricted to a small
terminal cap for the output estimate; its rough-event estimate is conditional
and does not become a full physical terminal integration. The source radii may
be reduced to meet the polymer budget, with an additional endpoint term, but
their membership in the declared next-input source domain is not proved. The
conditional scalar is not the physical partition. No depth-independent
constants or actual critical Wilson trajectory are established. Consequently
the packet cannot close C15 for either route.

Decision: Wilson--Majorana remains partial, grade `1/2`; adjoint overlap
remains partial, grade `1/2`. No fractional increment, nondefault grade, or
status increase is supported.

### C14: critical physical sources

The local event estimate is a useful supplier for finite sets of intermediate
and fine plaquettes in the conditional lifted scalar. It does not prove the
physical-resolution normalized source hierarchy, near-zero saturation ratio,
or the overlap chiral-pair denominator comparison. The Wilson mass interval
contains a fixed finite-(b) neighborhood but does not identify the interacting
critical mass trajectory. The overlap stationary positivity argument is not a
uniform statement for all rough overlap histories.

Decision: both routes remain partial, grade `1/2`; no change.

### C16: running parameters

The packet has no relevant/marginal recursion with fixed physical conditions.
The allowed mass intervals and the small-(g), fixed-(b) comparison are local
domains, not a proved physical renormalization trajectory. The Wilson critical
tuning is explicitly absent; the overlap output reentry and simultaneous
parameter matching are also absent.

Decision: both routes remain partial, grade `1/2`; no change.

### C17: arbitrary-depth induction

The fixed-depth shifted interaction is a one- or two-step conditional result.
Its constants may depend on (b); the proof does not provide cutoff- and
depth-independent accumulated interaction, source-radius, derivative-loss,
or gauge-domain bounds. It therefore cannot be iterated through arbitrarily
many scales.

Decision: both routes remain partial, grade `1/2`; no change.

### C18: normalization

The output keeps the conditional scalar and explicitly distinguishes it from
the physical (Z_m). There is no same-induction bound on the vacuum
contribution and normalized source ratios after terminal integration, and no
exclusion of an extensive numerator/denominator loss. The local event estimate
has no volume prefactor only in the stated conditional law; it is not a
physical normalized-history theorem.

Decision: both routes remain partial, grade `1/2`; no change.

## Final decision

| Gate | Wilson--Majorana | Adjoint overlap | Independent decision |
|---|---:|---:|---|
| C14, weight 2 | partial, `1/2` | partial, `1/2` | No change |
| C15, weight 2 | partial, `1/2` | partial, `1/2` | No change |
| C16, weight 2 | partial, `1/2` | partial, `1/2` | No change |
| C17, weight 2 | partial, `1/2` | partial, `1/2` | No change |
| C18, weight 1 | partial, `1/2` | partial, `1/2` | No change |

The four packets are mathematically useful fixed-depth suppliers and their
finite checks replay without contradiction. They do not satisfy the unchanged
C15 conjunction, and no neighboring gate can be upgraded from these results.

Signed: `/root/scope`, GPT-5.6 Luna, independent internal AI reviewer.
