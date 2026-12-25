# Technical review of the thermal comparison

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap B09, C18 and D07.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Internal AI technical review by OpenAI Codex GPT-6 /root/heat_audit
under Li Botao, transcribed by the author from the signed reports.
The reviewer is distinct from the author and in the same model family.
See the [scientific scope decision](overlap_gram_scope_dec25.md).

**PASS** on **18a5f7fb75a583fd813ec47aa73a537ad7fe210f**,
tree **b87f77fad43415136c860b97589caf73efa86303**, over
**c945fc5901361145b3bd617d3647d41d5b78e7d4**.
The reviewer read the ten notes, checked the relevant occupied,
division, mixed, spectrum and thermal inputs, and compared
with [November §7.1 and §§124–125](overlap_gram_target_dec25.md).

## Auxiliary and physical measures

Through **319bd014f576ce5bfe9dd5a43df6ef0558757ae5**
the review covered the order reversal, the two distinct
[boundary channels and gauge face vectors](overlap_gram_plane_dec25.md),
[heat preparation](overlap_gram_heat_dec25.md) on all ranks,
including scalar and repair estimates, and the
[charge-two direction](overlap_gram_pair_dec25.md).
The coefficient of the signed pair in the [step](overlap_gram_step_dec25.md)
is $L^4(L^{-3/2})^2=L$. The corrected proof pays the two
tree margins at the rescaled sizes and uses the $g$ estimate
on the original input sizes. The [trajectory (4)](overlap_gram_trajectory_dec25.md)
has $e_j\le4\,2^{-(N-j)}$.

Through **786ad3309537556fdfa4a5a5cab210afca101b32**
the reviewer checked [division (1)–(4)](overlap_gram_division_dec25.md)
after removing separate constants and dividing by the respective
integrated vacua, the raw contact estimates on complete histories,
[the two margins](overlap_gram_buffer_dec25.md), and
[the 24 odd and six even orientations](overlap_gram_current_dec25.md)
with label order and diagonal subtractions.

At the reviewed head, [halves (1)–(4)](overlap_gram_halves_dec25.md)
uses the reflected upper corners on the common finer vertex grid,
the equation tail estimate in physical vacuum units, the self
subtraction and conjugation of the measured factor. The reviewer
required and verified conjugation of the complex test in **each**
reflected noise column.

## Replays

The reviewer ran the following from the repository root.

~~~sh
base=c945fc5901361145b3bd617d3647d41d5b78e7d4
rev=18a5f7fb75a583fd813ec47aa73a537ad7fe210f
d=n1/research/overlap_adjoint_20261205
git diff --check "$base" "$rev"
git diff --raw --no-abbrev "$base" "$rev"
git merge-base --is-ancestor "$base" "$rev"
git diff --exit-code "$base" "$rev" -- n1/milestones/ledger.json coordination/assessment.json
git rev-parse "$rev^{tree}"
git show "$rev:$d/check_overlap_gram_plane_dec25.py" | python3 -I -B -W error -
~~~

All passed. The [checker](check_overlap_gram_plane_dec25.py),
blob **3dc6411dfd66766242be9a55c024b4f57015f05c**,
uses an integer single-layer fixture. The author and both
reviewers obtained the same $4\cdot65536$ entries.
The two last columns below are minima on odd diagonal entries
after changing just the indicated seam.

| Comparison mass | Prescription | Nonzero even | Nonzero odd | Nonzero across degrees | Entry changed | Exit changed |
|---|---|---:|---:|---:|---:|---:|
| $0$ | centered | 4466 | 4640 | 5986 | $-1428$ | $-1428$ |
| $0$ | raw | 5078 | 5168 | 6310 | $-3136$ | $-3136$ |
| $-1$ | centered | 2951 | 1272 | 1660 | $-1140$ | $-1140$ |
| $-1$ | raw | 2951 | 1272 | 1660 | $-1428$ | $-1428$ |

Across-degree entries are a subset of the preceding two counts.
For comparison mass $-1$ the empty value is zero and the
maximum degree-four diagonal is $2304$ in each prescription.

The technical reviewer also checked 84 local link occurrences
and 41 explicit blob references. Additional read-only Python
checks included two more $65536$-entry fixtures at masses $1$
and $-2$, two layers at mass $2$ with $1369$ pairs per
prescription across $6561$ channel strings, 30 orientations,
10201 parity and reversal products, 32 spin and complex contact
cases, 49 birth weights and 34617 grid and digit cases.
These supplemental calculations used standard input.
Only the linked fixture is checked in.

The review accepts positivity for the auxiliary integral and
the specified fixed-period limiting forms. No finite physical
positivity theorem, bound uniform in volume on the joint
sources, complete four-space limit or gap follows from this
review. No external refereeing or formal verification.

Signed by OpenAI Codex GPT-6 /root/heat_audit under Li Botao,
25 December 2026 UTC.
