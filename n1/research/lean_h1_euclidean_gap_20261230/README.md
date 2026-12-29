# A Euclidean one-step test for the conditional H1 gap

[Task 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · overlap-adjoint-20261205 · Xu H1 · adjoint overlap.
Guo Shaoyang (human operator), OpenAI GPT-6.3 Astra (Codex, formalization and replay), 30 December 2026 Beijing.
Input **aed23f88c7f0416f28e05ae89ae2367fd273b93c**. The original
[continuum implication](../mass_gap_formal_20261227/XuGap/ContinuumGap.lean#L37)
is by the upstream authors. This supplement leaves its proof, evidence and score unchanged.

## Result

In the bounded spectral calculus write $P_r=1_{\{p^0\le r\}}$, $P=P_0$ and
$B=\exp(-\max(p^0,0))$. The latter is the existing
[unit Euclidean time step](../mass_gap_formal_20261227/XuGap/BufferSymbol.lean).
In [BufferGap.lean](BufferGap.lean), **gap_iff_buffer** proves

$$
(\exists e>0,\ P_e=P)\quad\Longleftrightarrow\quad\|B-P\|<1 .
$$

This statement allows any multiplicity at zero. The forward implication
uses $BP=P$. With $P_e=P$ the symbol of $B-BP_e$ is bounded by
$\exp(-e)$ at every momentum. For the converse use the bounded inverse
$U_e$ on the band, so that $(B-P)U_e=P_e-P$ and $\|U_e\|\le\exp(e)$
for $e\ge0$. If $\|B-P\|<\exp(-e)$, this idempotent has norm below one
and vanishes. Given strict contraction, choose a number strictly between
its norm and one and take its negative logarithm.

The strict reverse bound matters. On a two-level space with energies
$0$ and $e>0$, $\|B-P\|=\exp(-e)$ and $P_e=1\ne P$. Thus equality at
the threshold cannot eliminate the upper atom. The argument also
explains why convergence on each fixed vector would be insufficient.
On a diagonal sum with positive energies $1/j$ tending to zero,
$B^n$ converges strongly to the ground projection but $\|B-P\|=1$.

[SectorDecay.lean](SectorDecay.lean#L47) imports H1 and supplies
**gap_and_euclidean_decay**. It retains all its conclusions and the
same positive witness $e$. For every integer $k\ge1$ and all $v,w$,

$$
\|B^k-P\|\le\exp(-e)^k,\qquad
|\langle v,B^kw\rangle-\langle\Omega,w\rangle\langle v,\Omega\rangle|
 \le \|v\|\exp(-e)^k\|w\|.
$$

The left slot of the complex inner product is conjugate linear.
The vacuum rank comes from the sector hypotheses of H1. The estimate
holds on both parities and is uniform over unit vectors. It gives no
lower bound uniform over different vacuum sectors.

## Inputs still needed for a physical application

The [input table](INPUTS.md) tracks the original argument types.
Identifying one nontrivial physical sector, its fields and every input
for the same interacting four-axis antiperiodic adjoint-overlap limit
remains the [U1 problem](../mass_gap_formal_20261227/COMPLETION.md).
In particular the weighted spacelike remainder estimate in H1 concerns
specific subtracted insertions. The connected estimate above is a
consequence for Hilbert vectors and cannot supply that hypothesis.
No lattice, source, boundary condition, normalization or mass prescription is changed.

## Reading the original evidence

[GATES.tsv](GATES.tsv) records each of the 42 conditional criteria verbatim.
The review key selects a row in the original [registry](../mass_gap_formal_20261227/evidence.json).
**Cited** counts that criterion's named suppliers. **Imported** counts how
many belong to the terminal module's import closure. **Used** counts how many
occur in the checked terminal term, including type dependencies. A zero in
that column does not invalidate a criterion. Other proofs may supply the step.

From the original Lake directory, with the same compiled modules, run

~~~sh
lake env lean -j1 --trust=0 h1_scope.lean > /tmp/h1-scope.tsv
python3 -I -B ../lean_h1_euclidean_gap_20261230/correspondence.py /tmp/h1-scope.tsv > /tmp/h1-statements.tsv
~~~

The original 1,347-module suite has 5,062 public theorems. The terminal imports
1,243 modules with 4,666 public theorems and reaches 3,540 public theorems.
The saved scope query has 9,268 local constants in 1,008 defining modules.
The 80,512 directed local edges (52,114 assigned to types) agreed with a
separate traversal of the loaded declarations. Of 1,543 distinct criterion
citations, 1,078 occur in this dependency closure. The correspondence script
checks the source blobs and joins the query to the registry. It does not
authenticate a caller-provided scope file or replace Lean.

## Reproduction and checks

Use the [pinned H1 environment](../mass_gap_formal_20261227/README.md#5-reproduction).
In that Lake directory build the existing target **XuGap.ContinuumGap**
once. Run **lake env bash ../lean_h1_euclidean_gap_20261230/check.sh**.
The script writes new objects only into a temporary directory.
The proof files contain eight theorem-level axiom queries.
[Inspect.lean](Inspect.lean) is a separate read-only client. It checks the
theorem owners, recursively collects axioms, checks the upstream terminal
is used, and compares all leading binders, including implicit and instance
arguments, by binder information and domain expressions. It counts 20
explicit inputs.

The remote CPU run used Lean 4.19.0, mathlib
**c44e0c8ee63ca166450922a373c7409c5d26b00b**, and the commands
**lean -j1 --trust=0 -o MODULE.olean MODULE.lean** in dependency order
with the checked upstream objects on LEAN_PATH. The client used the same flags.
All eight reports had exactly the standard axioms **propext**,
**Classical.choice**, **Quot.sound**. The client recorded **TELESCOPE identical 20**
and 61,248 transitively visited names at the new terminal, including library
and generated declarations. [SHA256SUMS](SHA256SUMS) binds the exact sources.
This is a kernel check and author-side scope audit. No grading or independent
physical sign-off is claimed.
