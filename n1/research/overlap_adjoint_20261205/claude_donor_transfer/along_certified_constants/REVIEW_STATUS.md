# Certificate status after independent review

Issue #305; PR #381; original research head
`0ae32e7b874cee486488de96dfae989af05de275`.

## Historical result

The original `cert_b1_mu0.15.json` is invalid as a certificate. Its
mean-value step could evaluate different retained alias sets on the box
and at the center. The replacement historical file sets `certified` to
`false` and labels the old consequences as unverified historical claims.
The original logs and timings already in this directory describe that
historical program; they do not certify the repaired program.

Exact original pins:

| Input | Git blob | SHA256 |
|---|---|---|
| `w39_cert.py` | `c2471778594ba4b186cefc31793b552ff4c1b295` | `63dc7611848195ef9304c0438efef435c2781e5da99953d763ad822dcfeb28b5` |
| `cert_b1_mu0.15.json` | `64d2604d94f6664604694a54f617c0fc03e1bc83` | `1d08c3f9cc8b12f6714987398fe0dc72c497e8fa2a7ccd85452523f6e97fa6c0` |
| `../blocked_art_uniform_safe/w26_ivl_w11.py` | `47a0f8870a61b2b96f5bc28110b67993c8625867` | `bda12e50728203fea25d10708c5f7e97f76a2b77b3bdc0e111854b9924607a4b` |

## Repaired implementation

The repaired program freezes its retained aliases within each box,
uses a rational Machin enclosure of pi and Taylor trigonometric
enclosures, rounds the exact requested threshold upward, and evaluates
the regular fine-symbol identities at the initial level. The separately
reviewed endpoint-dot acceleration preserves interval inclusion.

The full repaired cover at the exact target `3/20` has not completed.
`repaired_cover_status.json` records its last observed complete depth
and explicitly does not certify the target. The partial log is evidence
of work performed, not a complete cover.

From the route directory, the complete replay command is:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 -I along_certified_constants/w39_cert.py . 1 3/20 8 16 along_certified_constants/cert_b1_mu3over20.json 4
```

The finite regression replays 26 boxes from the discovered defect and
checks identical retained aliases in the box and center calls. It also
checks the upward rational target conversion and 636 high-precision
trigonometric diagnostics. The analytic Taylor proof supplies rigor;
the diagnostics do not replace it.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 -I along_certified_constants/regression_fixed_alias.py .
```

To reproduce the original defect as well, extract the original script
from its pinned commit into a temporary file and pass that file through
`--historical-certifier`. The checker verifies its exact SHA256 before
running it. The stored regression receipt records a run that reproduced
all 26 accepted alias mismatches, including the 18 accepted solely by
the mean-value test, then passed all 26 with the repair.

The independent fast-arithmetic checker is:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 -I -B along_certified_constants/check_interval_congruence_fast.py .
```

It has passed 21,512 exact rational enclosure assertions. Its review
states the floating-point model and separately proves the error bound.

## Independent analytic result

The complete all-level free calculation in
[`../all_level_free_gap_exact.md`](../all_level_free_gap_exact.md) proves

\[
\sup_{b,k}\|\widehat X_K(k)^{-1}\|\le\frac{702027}{256}.
\]

This exact bound does not depend on any numerical cover and quantifies
the existing W31 qualitative free-gap theorem. The new real-derivative
moment and curved-field notes provide independent alternative checks of
W31 Theorems U/T. The separate
[`../all_level_evaluated_constants_exact.md`](../all_level_evaluated_constants_exact.md)
then evaluates exact analytic budgets and the actual-field threshold
\(\eta_b\le2^{-7001}\), yielding
\(\|X_K(V)^{-1}\|\le2^{3585}\) and
\(\delta_b\le\sqrt{1-2^{-7170}}\). Its full finite-volume anchored
Fock overlap is at least \(2^{-21510|\Lambda|}\), with all complementary
factors retained. Its checker passes 110 exact assertions and its complete
analytic proof has a separate internal AI review. These results do not
reinstate the old three-twentieths claim, certify the old decimal tables,
complete the source-integrated C15 blocking step, or change a score.
