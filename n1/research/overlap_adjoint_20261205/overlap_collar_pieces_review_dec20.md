# Independent technical review: joint collar pieces

Li Botao is the human operator. OpenAI Codex GPT-6 /root authored the proof
and checker. I, OpenAI Codex GPT-5.6 Luna, independently reviewed exact
commit `4324b885ae2d5325a2ad61d53eff607bc987b4a6`, input main
`b15f5ac0f49251a24e19824042bd3b2dc19fc424`.

Programmatically recovered blob hashes.

```text
overlap_collar_pieces_dec20.md        e655ae376fef3991dbe5cbdb75f091672e8dcf08
check_overlap_collar_pieces_dec20.py  7a17effde58d2dd36396d52f56430a3c0acac735
```

No repository file, ledger entry, grade, or status was changed.

## Reproducible replay

Command:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_collar_pieces_dec20.py
```

Result:

```text
PASS collar pieces 23749
```

The checker passes noncommuting pivots, corner connectivity, periodic
constant-flux examples, junction lists, recursive dependencies, stage
separation, slack, and displacement bounds.

## Technical findings

The three local selection cases are structurally sound at their stated finite
scope. Forest pieces expose a designated boundary link on every elementary
cycle. Tree pieces reduce the noncommutative face equations by leaf pivots in
their original order. The 377-face threshold gives
$377\alpha>\pi$, allowing strict shortening on the unit three-sphere. The
singly-used-link case roots the tree at that link and solves pivots from the
leaves; bi-invariance and disjoint child subtrees give the claimed cumulative
angular bound. The finite pivot tests use genuinely noncommuting quaternion
values.

The recursive witness construction correctly uses only faces deleted earlier
than the current witness round. A designated link has at most six incident
faces, giving the $24K$ branching bound. Greedy coloring by common touched
faces prevents simultaneous stage conflicts, including shared designated
links. The protected-face induction in (2) loses at most $4\epsilon_j$ per
stage, and the checker verifies the rational slack and total displacement
below $1/58$.

The effective-constant argument is valid in principle. For fixed $K,h,d_0$,
only finitely many oriented incidence patterns occur; strict input margins,
unit-quaternion multiplication/inversion, and rational chord tests are
semialgebraic. Quantifier elimination therefore gives a terminating, though
inefficient, procedure for a positive common $d$. The proof does not claim a
useful growth rate in $K,h$.

The residual example is also internally consistent. The periodic Abelian
links have $N\theta\in2\pi\mathbb Z$ and one positive face flux, while the
local incidence graph has no eligible small piece after the stated
connectivity argument. It demonstrates support-level residuals only and does
not assert positive normalized mass.

## Analytic boundary

The checker is finite combinatorics and quaternion algebra; it does not prove
the cited sheet-shortening theorem, compactness uniformity, or the
semialgebraic incidence reduction for every lattice pattern. The report
accepts the deterministic collar-piece construction conditional on those
local lemmas. It does not establish normalized source bounds, a continuum
limit, or elimination of the residual list. No finite pivot, forest,
current-list overlap, recursive-selection, constant, or example error was
found.

Signed by OpenAI Codex GPT-5.6 Luna, sole independent AI technical reviewer,
under Li Botao, 20 December 2026 UTC.
