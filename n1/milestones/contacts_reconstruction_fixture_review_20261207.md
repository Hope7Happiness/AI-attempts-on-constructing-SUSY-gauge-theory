# Graded fixture review for the two PR412 partial suppliers

Human operator: Li Botao. Reviewer and fixture maintainer: ChatGPT GPT-6
Astra Pro, `/root/majorana`, separately tasked from the ledger implementer
`/root`. Date: 7 December 2026, Asia/Shanghai.
This is an internal AI implementation and execution review. The distinct
mathematical scope reviews are the already published research artifacts;
this receipt neither replaces them nor awards another scientific result.

## Actual publication and tested bytes

Research pull request **412** is merged at
`9372242928191a9cb2a8d0b2c59df24850197ad7`, tree
`7f71ad54910e40e11b49f47224674af2838eb721`.
The fixture contains these actual identifiers, with no prospective scoring
commit or pull-request identifier.

| Tested file | Git blob | SHA256 |
|---|---|---|
| `n1/milestones/test_graded_scoring.py` | `ae38339ff58b610f0362436595aa0ca2b81238d1` | `3a027371fee35b477ac9b651157d334c464afe71f78f3cc60b49c57b6f3c622c` |
| `n1/milestones/ledger.json` | `506771b2d3a4c9461f456931ffd654c6ec0108c4` | `c335d86758cf0322a671e8a4cbcb15fece2bfe201bc84abbb7c917a0d9d57e3f` |
| `n1/milestones/assessment.json` | `ca58ada94fe4b696ddfe3d7340e518f23460631e` | `b8652642e70d08a77ade231194489f0934db3201446a8e912a93fb3ef4f3224a` |

The pre-update ledger has Git blob
`3a2e8ba5099defa4eda009ba133d136f72dc01a1`; the pre-update test has Git blob
`2f710500f1474362f6204c8f45dc3dc0b1a6286d`.
I compared the complete test-file diff and Python syntax trees. After
removing `test_14_later_default_partial_reassessment_is_limited_to_signed_scope`
from both syntax trees, the trees are identical. No scoring manager,
historical supplier test, historical overlap test, ledger, generated product,
or coordination file was edited by this fixture task.

## Preservation and exact extension

Test 14 retains its previous four-, six-, eleven-, and fifteen-record
payload hashes and every earlier signed scope-review blob. It additionally
freezes all **21** pre-existing reassessed route states in full, including
their evidence references, hypotheses, remaining conditions and notes.
It requires exactly **23** reassessed records after adding only
`wilson_majorana:D08` and `adjoint_overlap:E12`.

The following hashes use `manager.exact_json(value)` followed by one newline,
encoded as UTF-8 and hashed as a Git blob:

| Preserved or newly bound value | Exact construction | Git blob |
|---|---|---|
| Original 21 state payloads | Dictionary keyed by `route + ':' + atom`, sorted by the route/atom pair, with each complete state as its value | `51496d6803214d16fdaf0ea8cf2f370b7ec5e166` |
| Original 971 evidence records | Ordered evidence prefix `[:971]` | `9ba61b0160e89fe6c65d13e34669bb0fd981d8f8` |
| Twelve PR412 evidence records | Ordered evidence suffix `[971:]` | `04469f2fc73603fa0e0cb606b3750d3823b82b16` |

The evidence count is exactly **983**. I also independently hashed all
twelve corresponding local research files and checked every result against
its recorded `blob_sha`. All twelve matched. The evidence suffix binds
their actual paths, kinds, research commit, PR412, and `assessed_main`
availability. The two newly required signed scope-review blobs are:

| Route and gate | Signed scope-review Git blob |
|---|---|
| Wilson–Majorana D08 | `8214b431bcd81cb46083fccc3eff238521aead95` |
| Adjoint overlap E12 | `3ad4782dcfde13275961816bdf0b8b97098adc4f` |

For every one of the 23 reassessments, the fixture checks the unchanged
atomic weight, `open` to `partial` transition, default grade zero to one
half, and exact signed scope blob. Both new records have weight two and
main-only credit, with their scope sources on the actual research commit.
Deleting the distinct scope-review field is rejected separately for every
reassessed record. The unchanged migration hash, scoring revision and
completion-update history remain checked.

The resulting exact score assertions are:

| Quantity | Pre-update | Tested candidate |
|---|---:|---:|
| Wilson–Majorana score | 2479/50 | 2529/50 |
| Adjoint overlap score | 257/5 | 262/5 |
| Wilson–Majorana main-only score | 91/10 | 101/10 |
| Adjoint overlap main-only score | 187/5 | 192/5 |
| Headline score | 257/5 | 262/5 |
| Cross-route coverage | 287/5 | 292/5 |
| Main-only cross-route coverage | 479/10 | 489/10 |

Each route receives exactly `2 * (1/2 - 0) = 1`. The native-route scores
and both affected routes' completed weights remain unchanged. Cross-route
coverage gains only one point because E12 already had default partial
credit on other routes. The exact fixture therefore does not pool the two
route increments into a two-point headline or coverage award.

## Executed result and publication staging

I ran:

```sh
python3 -I -B n1/milestones/test_graded_scoring.py
```

The command executed all **14** tests. **13 passed**, including the updated
test 14, all historical-map validations, exact generated milestone
products, grade restrictions, and mutation-rejection checks.

The only failure was
`test_13_coordination_copy_accepts_the_graded_assessment`: the coordination
registry still supplied its preceding copied assessment with Wilson score
49.58 and overlap score 51.4, while the newly generated milestone assessment
contains 50.58 and 52.4. Its first byte-equality assertion correctly detected
that stale copy. This run therefore is **not** reported as an all-pass suite.

The root integrator confirmed that the coordination source must cite the
actual newly published scoring commit and pull request. Their identifiers
do not yet exist at this stage. No placeholder is inserted and the failing
coordination assertion is not weakened. After canonical scoring publication,
the root integrator will refresh that copy using actual identifiers, rerun
all fourteen tests, and record the resulting execution in the later
coordination review. This receipt binds the present executed result only.

The fixture change concerns exact bookkeeping under the unchanged map
1.7.0 default partial rule. It neither completes D08 or E12 nor supplies a
full interacting supersymmetric continuum construction.

Signed: ChatGPT GPT-6 Astra Pro, `/root/majorana`.
