# Local verification · Issue 123

**Original October acceptance replay passed.** The unmodified `YM.RG.History` and `YM.Shoot.Criteria` at the issue pin compiled from source. In a fresh combined replay, Lean compiled all seven local modules with warnings as errors and verified 43 public proof reports. This includes both multilevel theorems and the actual October `Curve` path restriction. The two pinned November square proofs were rebuilt during this run; its only donor edit narrowed an aggregate import. The mathematical interfaces have no proof placeholders or project-specific axioms. The explicit physical hypotheses in their types still need proofs for the actual Wilson–Majorana law.

**Base and source identity.** Both `git rev-parse HEAD` in the provided checkout and `git ls-remote origin refs/heads/main refs/heads/work/123-november-physical-shooting-lean` returned `2bc49aaff6fcbe8e9540c05a3938772989327073`. Local branch `work`. Original issue owner, scope, source commits and the November handoff are recorded in [the proof note](README.md). Project git refs and the scientific ledger were not edited. There is no output commit.

**Compiler.** Official Linux x86_64 Lean `4.32.0`, build `8c9756b28d64dab099da31a4c09229a9e6a2ef35`, distribution SHA-256 `fca846f3588724a38ad19ee40292c67cb7438d7555903372e3308eef795ba516`. Original October and November QCD manifests pin Mathlib `81a5d257c8e410db227a6665ed08f64fea08e997` and agree on all nine dependency revisions. The official Mathlib binary cache returned HTTP 403 from the workspace network; the required imports were built from pinned source locally. The disposable compiler, sources and build products live under the ignored `.runtime/` in the authorized directory.

| Source or file | SHA-256 |
| --- | --- |
| October `lake-manifest.json` | `389c72d12e69c19b8a699df76405b2b1538f8f46ae77837fd2e972dda52724c3` |
| November QCD `proof/lake-manifest.json` | `63a3520ad1513a2244aee317b6982b27f8d8d099dc4d8c4feac6342f14da0826` |
| October `YM/Shoot/Criteria.lean` | `e44b412c7ae23a576ff70ca0962f3ab0c6c929c5358ba81a86a8552a4cba0c17` |
| October `YM/RG/History.lean` | `ab604669cec205cd92020d34e4e672417ab40a0f484621067803548ba7bf81f6` |
| October `YM/UVNext/COUPLING_RESET/Root.lean` | `53bd70a7217f1bc9cd62bcf037a481a58c2acbd15695f36a6cd09f44d914ff11` |
| November QCD `proof/YM/UVNext/COUPLING_RESET/Root.lean` | `d0f7851e66527c73180f67b3abae631c915845bb7b39cc2b3b0d6e2a9b60b3d4` |
| `Shooting.lean` | `1b01152ceeda5377cb42049d7f8dfcead9885b3aff45a5c1adbefff47a80a64c` |
| `Stability.lean` | `5cec231b0831b57365ab775485c85ad6841d08b30b1c64b0326b81743337c200` |
| `PhysicalWard.lean` | `8071fd3f020819b2e7dd86145237974b0b182da235fcc132e64bf1796c91de7c` |
| `OctoberInterface.lean` | `4d15ab30c494d41b2d895e99660be4408423ea3841b5e22c1239c7cae45124a0` |
| `check_exact.py` | `5382519cf3d44b811d926c4c096d99694fd9738d3411493ed4d70b3d8d0f152b` |

**Replays performed in this directory.** `(cd .runtime/october && sha256sum --quiet -c SOURCES.sha256)` verified all 9,507 records of the original package. The two upstream scalar `Root.lean` files differ only by two standalone November comments about stylistic lint.

```sh
bash verify.sh .runtime/mathlib focused
```

Exit 0. All four packet modules were compiled with `-DwarningAsError=true` into a fresh temporary directory. The final combined import reported 36 checked proof declarations. Their only transitive axioms were `propext`, `Classical.choice` and `Quot.sound`. This includes the graph-endpoint existence theorem, selector Lipschitz and Schur constants, both componentwise and spectral inverse inequalities, parameter-family continuity, the guarded physical root, the multilevel implication from the two topological suppliers, and S2 from S with all C1–C6.

```text
root=(33/140, -2/35); Delta=35/6; section Lip=1/4; reduced gain=35/12
289 rational trials; two inverse bounds attained by a positive perturbation
Sharp weighted posterior, regular negative delta, two saturated face budgets, equality-case and singular-chart controls passed.
```

**Review provenance.** OpenAI Codex `core` authored the scalar-IVT argument, `stability` the parameter and inverse estimates, and `october` the October multilevel interface. The coordinating Codex agent authored the physical adapter, exact controls, original library binding and proof note and reran the combined imports. `toolchain` prepared the pinned local build and upstream scalar replay. A separately assigned `sources` agent checked the source pins, W6/November distinctions, determinant signs, both inverse estimates, Wronskian-relative budgets and fixed-schedule limitation; it independently reran the rational checks. Its further witness \(F_1=x,F_2=y+3x\) on \([-1,1]^2\) has graph endpoint values \(\pm1\), while opposite off-graph corners break both full-face signs. A separate `donor` review checked the physical rows against original field conventions and the common parameter versus independent integrations. These are internal same-family AI reviews. The proposed independent cross-family or human acceptance review remains open.

**Scalar source replay.** The following two commands each exited 0, with all six upstream declarations depending only on the same three standard axioms. The narrowed import is transparent in the script and leaves every definition and proof body intact. This is a bounded replay of the scalar module in each pinned source.

```sh
python3 -I -B replay_october_root.py .runtime/october/YM/UVNext/COUPLING_RESET/Root.lean \
  --narrow-imports --lean .runtime/lean-packet
python3 -I -B replay_october_root.py .runtime/NovemberRoot.lean \
  --narrow-imports --lean .runtime/lean-packet
```

**General planar theorem using November QCD.**

```sh
bash verify.sh .runtime/mathlib topology .runtime/qcd-original
```

Exit 0. The script rebuilt the November square proofs in a fresh module directory, then all six packet modules in this mode. The combined import checked 42 transitive axiom reports, including `L1October.theoremS₂` and `L1October.corollaryS₂` with both topological suppliers discharged. Both the donor's `YM.QCD.Sq.rect` and `YM.QCD.Sq.beam` reported only the three standard axioms. In `Peg.lean` the focused adapter retains `Mathlib.Topology.TietzeExtension` and replaces the second umbrella import (`Mathlib.Tactic`) with the recorded imports. Its source SHA-256 is `953d3e764427c32d050f875c495d7d2ccd96e37c5b5ee06147a4ddcc0eaaa215` and its replay SHA-256 is `f0a3a5dff2591df1db1b2cd8748eea0f23537b7d23cf3e7def9a06c93a8fcade`. All donor definitions and proofs are unchanged. `Ode.lean` is byte-identical to the pinned source (`9afda5dd9e5a3d66f6615c32e29a2a67f68acd9c14aebe5932c5900d911766ea`). The add-on proofs are `Extensions.lean` at `3014bbcadfda8a78a173fbcf12c7a992a2c03fcb6b4054b731cb262deab2fe70` and `Miranda.lean` at `580616c4b7166ad582396766047e13b74fc108f91c39452da85e6742b2aa4982`.

The October agent supplied the strict side extension and S2 assembly. The donor agent supplied the November weak-face reduction and hash-checking replay. A second read-only review by `sources` checked the side intersections and pasting, the pointwise max normalization in the Miranda proof, and the same-point state extraction through C1–C6. The resulting theorem permits disconnected survivors, a degenerate bottom, and any finite positive depth. General dimension, weak gates at every multilevel transition, root uniqueness under gates alone, and the physical hypotheses are outside its statement.

**Original named imports and final combined replay.** The commands below ran from this packet in the prepared local environment.

```sh
source .runtime/env.sh
(cd .runtime/october && lake --no-cache build +YM.Shoot.Criteria +YM.RG.History)
bash verify.sh .runtime/october original .runtime/qcd-original
```

Both commands exited 0. Lake completed 2,932 build jobs in the original target graph, including all 43 original YM module dependencies and targets. The fresh replay compiled `Shooting`, `Stability`, `PhysicalWard`, `OctoberInterface`, `Extensions`, `Miranda` and `OctoberBindings`. The last module imports the original October `Criteria` and `History`, uses its concrete `Rep`, activity labels and `deviation`, and proves that every legal continuous scalar path in the planar surface gives its actual `Curve` and a continuous mass on the same path. `OctoberBindings.lean` has SHA-256 `0227e37605c861d62131f7ec0bea2f4a3805fcc6b74ac7007268490d11e27ed1`.

The original October library and the November winding package both use the Lean namespace root `YM`. A first direct invocation reported a missing `YM.Shoot.Criteria` because Lean found the donor directory first. The final script combines the disjoint compiled children of that root locally in its temporary directory. It keeps the hashes and declarations of both inputs intact. The last run printed `43 exported proof declarations passed the transitive axiom check.` and the same 289-trial output above. Raw logs from this environment are `.runtime/october-exact.log` and `.runtime/original-packet.log`. The ignored local compiler and build cache occupy about 7.8 GiB and can be reused for independent review.


## Dated acceptance handoff (2026-12-02)
The original author-run narrative above is historical. The immutable scientific head is now `0fa46f63364b291abf68f50a4f096535064f5f64`, and the eight exact source modules have since passed an independent pinned Lean 4.32.0 build and kernel replay. The cross-family [ACCEPT review](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/277#issuecomment-7327746296) is also complete. See [L1 acceptance handoff](L1_ACCEPTANCE_HANDOFF.md) for the original Issue #123 checklist, final evidence, and the actual physical obligations still open. These are conditional interfaces, not a C16 milestone closure or actual Ward root. The previous provisional status is superseded by this dated record.
