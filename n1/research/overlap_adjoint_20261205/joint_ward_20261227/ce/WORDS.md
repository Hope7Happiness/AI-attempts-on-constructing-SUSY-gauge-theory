# Exact invariant supertranslation calculation on words

For the linear tensor module specified below the invariant Chevalley–Eilenberg middle terms are exact in degrees two and five at weights $-4,-2,0$. The relevant symmetry is $\operatorname{Spin}(4)$ together with charge zero modulo four. The calculation is over characteristic zero. It provides a primitive of every closed input.

This is a finite step in the joint Ward problem for [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). It imposes no interacting field equations on the jet algebra. The derivation of the physical law, descent to this linear complex, contraction of the other variables and recovery of a local counterterm are separate steps. In particular the weight $-4$ calculation alone gives no permission to change the vacuum normalization.

## 1. Input and finite bounds

Take the coefficients of `SOURCE` from [the Ward table](../../check_overlap_ward_numbers_dec26.py) at `0d9f05203b3f9541830535dd9acb488aef6368af`, Git blob `82ae13a7e521ce9ca34fec4b87de5ffbbdc65f8a`. [spin.py](spin.py) verifies the bytes, reads the literal assignments with the Python syntax tree and uses rational numbers. The table file is never executed. Work in the rescaled convention $a=1$ with both chiralities. The input tensors are the jets of the two scalars, vector, two vector-spinors and symmetric metric source, with the two spinor gradients and the symmetrized vector gradient divided out. Equivalently on coordinate functions impose annihilation of these three gauge images. The constant-parameter terms act by prolongation. Include the linearized spin connection in the two curl actions. `geometry_tests` checks mixed closure on the lowest jets and detects the curvature coefficients by the joint opposite-chirality action.

Here are the reconstruction steps. All weights in code are doubled. Sector labels record doubled weight, ghost degree, tensor count and signed integer charge, in that order.

* Form the simultaneous nullspace of the gauge substitution and both raising maps in each highest weight. Take the two lowering strings and verify the basis against the full gauge kernel. The six antisymmetric first jets in the metric gauge parameter at order zero belong to the kernel of symmetrization. Subtracting six there is essential.
* The letters $0,\ldots,3$ are commuting spinor ghosts of doubled weight $-1$. The next four are anticommuting translations of doubled weight $-2$. In components $t_{ij}=(-1)^{i+j}z^{3-2i-j}$, $D t_{ij}=\lambda_i\lambda_{2+j}$. The differential is odd. Replacing a letter at a given position costs the parity of the preceding word, followed by the Koszul sign of sorting. A repeated odd letter kills the term. [replay.py](replay.py) recomputes the images by in-place replacement.
* An input of ghost degree at most five contains at most four translation ghosts. Thus the total doubled tensor weight is at most nine. Each tensor has doubled weight at least two. One application of $D$ increases the weight of an affected tensor by at most two. For the second application one must retain tensors through thirteen. The raising tests use the full output, with no projection back to weight nine. The same argument bounds the enumeration of preceding cochains, of degrees one and four. [audit.py](audit.py) checks $D^2$ and both raising and lowering commutators on the required generators. The odd Leibniz rule makes $D^2$ an even derivation.
* Enumerate the sorted ghosts and tensor words at the required weights. Keep Cartan pair $(0,0)$ and each charge divisible by four, including negative charges. On a Cartan-zero vector, annihilation by both raises is equivalent to invariance by finite-dimensional $\mathfrak{sl}_2\oplus\mathfrak{sl}_2$ theory. [singlets.py](singlets.py) forms the two sets of equations on these words. The column proposals come from spinor pairings. The frame identities in the [certificate](README.md) check completeness without relying on the success of the pairing search.

## 2. Full equations

Call the preceding and middle raising kernels $U$ and $V$ in coordinates. [ambient.py](ambient.py) computes the two unrestricted word matrices $X,Y$ for $25200D$. For $X$ it verifies that the output words lie in the middle list. For $Y$ it takes the union of the supports of **all** middle columns before restriction to $V$. A word outside this union gives the zero equation. Every word in the union is used in $YV$, even if its row vanishes after the multiplication.

| Weight | Degree | Nonempty middle blocks | Preceding dimension | Middle dimension | In rank | Out rank | Hit by $Y$ | Nonzero in $YV$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $-4$ | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| $-4$ | 5 | 1 | 1 | 1 | 1 | 0 | 6 | 0 |
| $-2$ | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| $-2$ | 5 | 6 | 16 | 40 | 13 | 27 | 1,852 | 1,160 |
| $0$ | 2 | 1 | 1 | 7 | 1 | 6 | 264 | 152 |
| $0$ | 5 | 16 | 428 | 1,483 | 350 | 1,133 | 138,082 | 110,292 |

There are 37,398 Cartan-zero word coordinates in the preceding and middle lists and 56,832 raising equations. The 48 nonempty kernels in 24 pairs use 5,713 preceding and 31,630 middle coordinates. The other 55 coordinates lie in 13 blocks with zero joint kernel. These include the two Cartan-zero words of degree two at weight $-2$. That kernel is proved zero. At weight $-4$ and degree two the weight bound excludes even a candidate. The 24 outgoing matrices have 140,204 hit rows. After restriction 28,600 rows cancel and 111,604 remain. The full certificate checks all 140,204.

The rank columns have a second verification. Exact sparse elimination selects rows and columns. A modular replay cross-checks the chosen determinants, and rational elimination verifies them. [build_matrix.py](build_matrix.py) checks 47 nonempty minors over the rationals, with positive integer multiples of left inverses. The ranks so bounded below add to the middle dimension in each block. The upper bound follows from the consecutive-product identity. For direct exactness [homotopy.py](homotopy.py) uses a basis of incoming columns completed by coordinate vectors detected by the outgoing matrix. The projected inverse on the first summand supplies $H$. The inverse on the complementary test rows supplies $S$. Clearing denominators gives $AH+SG=dI$. The construction first uses 11,039 distinct row directions, then tests the identities with the full $G=YV$. The sparse products, support bounds, field change and original factor $25200$ are specified in [README.md](README.md).

## 3. Reproduction

Use a fresh output path outside this checkout. On Linux, with Python 3.10 or newer, the following builds all matrices and regenerates every certificate source, with SHA-256 checks on all four lists and all four module manifests. Run from the repository root.

```sh
ce="$PWD/n1/research/overlap_adjoint_20261205/joint_ward_20261227/ce"
out=$(mktemp -d)
python3 -I -B -W error "$ce/run.py" "$out/sources" --mode sources
```

For matrices only use `--mode matrices`. The default mode also checks the generated proofs. With GNU time, `timeout`, `nice` and `prlimit` installed and the [pinned Mathlib environment](README.md) prepared, run

```sh
(cd n1/research/mass_gap_formal_20261227 &&
 lake env python3 -I -B -W error "$ce/run.py" "$out/checked" --jobs 1)
```

The worker count is an upper bound. Each Lean subprocess uses a single thread. Use a CPU server with spare memory for a higher value. The driver limits each layer using available memory and cgroup v2 headroom. Use `--mode std` from the repository's `lean` directory to stop at the Std theorems over an arbitrary rational action. The final field version adds `ceWordExact`, `ceWordQ` and `ceWordC`. The generated sources, per-module diagnostics and hashes remain in the chosen scratch directory.

The locked hexadecimal digests in [run.py](run.py) check the finite data. Those in [verify_lean.py](verify_lean.py) check the generated source manifests. In particular the unrestricted matrix manifest has SHA-256 `a7cee4d2e82139753e748df408cd8d613dc698163196942018393741f3b19298`. Reconstructing the jet action, enumerating the words and identifying matrix entries with these words are external mathematical and exact Python checks. The kernel proves the assertions about the supplied arrays. Output of `--mode sources` alone records generation only.
