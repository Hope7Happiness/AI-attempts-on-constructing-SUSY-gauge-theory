# What the finite Lean proof checks

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305)
· overlap-adjoint-20261205 · adjoint overlap E10.2 and XuGap U1.U12.
Li Botao, operator. OpenAI Codex GPT-6, author. 29 December 2026 UTC.

For the formulas see [Equations §§3–5](equations.md). Here the values form additive commutative groups. Parities are Boolean exponents, with `true` meaning a minus sign. Lists store positions in physical order, including identical labels in different positions. The namespace is `XuGap.MeasuredWard`.

| Source | Result | Assumptions used |
|---|---|---|
| [MeasuredWard](MeasuredWard.lean) | `weak_list` proves (8) with the operators on the right in reverse composition order. `generators` proves (7) from one contact per primitive. | Additive reading, additive primitives annihilated by the reading for (8). Additive measurement and the single-generator intertwining relation for (7). |
| [MeasuredBlocks](MeasuredBlocks.lean) | `principal` expands at the first departure from the principal product, with **all** later operators still acting on the error. `front_block` gets the sign of (10) before sorting. | The primitive applied to its own factor is represented by a supplied row. The error is the exact difference in `departure`. Its decomposition holds for arbitrary choices of those maps. |
| [MeasuredSubsets](MeasuredSubsets.lean) | `piece_split` gives the principal coefficient and a separately readable remainder. `partial_completion` proves that a sum over the sublists of any nonempty selection equals just the sum of the remainders. | The physical rows respect signs and cross with their graded sign. No commutation law for the primitive differential operators is assumed. |
| [MeasuredInverse](MeasuredInverse.lean) | `recover_cube` and `cube_recover` show that summing and recovering all the labeled partial completions are inverse operations, in both orders. | Only the additive group of the readings. |

For example, with one position the sum on the left of `partial_completion` has the literal and one measured hit. Its right side is the negative of the measured reading of the departure, precisely (4). For two selected positions the extra term is an **ordered double commutator**. Replacing it with a product of two first derivatives would generally violate `weak_list`.

These are finite algebra results. In the application the weak input comes from the two integrations in Equations §1 and the intertwining input from (3)–(6). The Lean proof here does not infer those identities for an actual regulator, the remote-kernel estimate on each departure, the probability lower bound, or a continuum limit. In particular these four modules alone do not discharge U1.U12.

## Replay

Use Lean 4.19.0 and the dependencies in the [XuGap project manifest](../../mass_gap_formal_20261227/lake-manifest.json). Build the one Mathlib dependency there. The second command builds this packet into an empty temporary directory.

```sh
(cd ../../mass_gap_formal_20261227 && lake build Mathlib.Algebra.Group.Hom.Basic)
python3 -I -B -W error replay.py
```

[replay.py](replay.py) checks the package revisions and the [source roster](algebra.sha256). It excludes the XuGap project build directory, compiles from copies of these four files with `lean -j1 --trust=0` and compares every requested axiom report against the allowed standard axioms. There are 27 reports. The checker relies on the pinned Lean installation and built Mathlib dependencies. It does not rebuild Mathlib or validate the XuGap project score.

Signed by OpenAI Codex GPT-6 under Li Botao.
