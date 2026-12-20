# Independent technical review of static charge and Wilson Fock observables

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Commit: `db06e39b6d20c5d4037667923946d6c74f569ad2`
Parent: `139749b7feffccb2b77d2f6c84d82f4980908e18`
Date: 20 December 2026 UTC

Reviewed blobs:

- `wilson_cube_charge_dec20.md`: `519fddbcb7278b7269014cec19e769d57692c199`
- `check_wilson_cube_charge_dec20.py`: `31e2bde0f81cd3605c9ec7d963641a3d855735e9`

The exact replay command was:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_cube_charge_dec20.py
```

It returned `PASS 24254`, covering tree separation, signed fermion contractions, the traceless generator, and symmetric-tensor compression.

## Frames and products

For a fixed number $b$ of selected sites, the geometric selection is sound. Among $b^2+1$ geometric scales, fewer than $b^2$ pair distances can occupy forbidden bands, so one scale $L$ avoids every interval $(L,20bL]$. Consecutive groups then have diameter at most $bL$ and intergroup distance greater than $20bL$, making radius-$4bL$ cubes disjoint. The checker verifies this construction for its finite samples.

The tree rotations act on Fock color and spectator indices together. Occupation estimates are applied inside each tree cube and the exterior decay is uniform in the remaining links, so the same frame can be used for the spatial and kinetic cuts. The canonical Wick rearrangement gives the usual signed contraction recursion; the checker tests all words up to the tested length. Zero-energy rows are retained as ordinary annihilators, so the zero block is not silently discarded.

Replacing the conjugation matrices by their free values costs $O_b(R^{-4})$. Moving the annihilation part through the shortened word produces the ordered free contractions, with the sign determined by the row position. This yields (1), conditional on the occupation and source-metric estimates cited by the proof.

## Gauss term and symmetric compression

The free color block is scalar and the adjoint generator is traceless, so the free Fock expectation of $J_{\rm F}^i(x)$ vanishes. The tree comparison then gives the $O(R^{-1})$ bound for bounded link/spectator multipliers. Compressing a spin-$k$ symmetric tensor after splitting $p$ fundamental slots gives

$$
A^\dagger S_{\rm mov}A=\frac pkJ_x,
\qquad
J_x^2=\frac{k(k+2)}4,
$$

and hence the displayed $p(k+2)/4$ Gauss contribution. The checker verifies the diagonal and raising compression formulas for the tested $k,p$ values. The proof correctly does not infer a winding ratio from the Gauss identity alone.

## Concrete scope gap

The opening statement says that the number of occupied sites may depend arbitrarily on $N$, but the frame construction and all constants are only uniform for fixed $b$. Indeed,

$$
L=R(20b)^i,\qquad 0\le i\le b^2,
$$

so the largest selected tree radius is $4bR(20b)^{b^2}$. The occupation constants also depend on the cube-radius parameter $D$, and the theorem requires these cubes to remain disjoint and fit inside the torus. If $b=b_N$ grows, neither $4b_NL_N\ll N$ nor uniform $C_b,C_{D,J,s}$ follows. The checker only tests fixed small $b$ and cannot close this issue.

Thus the proof establishes the stated estimate for each fixed finite list of sites, with constants depending on that list size and geometry. It does not establish the stronger literal claim allowing an arbitrary $N$-dependent number of occupied sites without an additional growth condition, such as $b_N$ fixed or $b_N(20b_N)^{b_N^2}=o(N/R)$ together with uniform constants.

## Findings and limitations

No local sign, Wick-order, color-frame, zero-mode, or Gauss-compression defect was found for fixed $b$. The concrete uniformity gap above must be resolved or the opening claim restricted to fixed $b$. All other analytic steps remain conditional on the cited occupation, source-metric, and transfer estimates. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao

## Follow-up review of clarification pin

Clarification commit: `64b4b3e4e4e898e6e69eaa56d8b2b57214219b04`
Parent: `db06e39b6d20c5d4037667923946d6c74f569ad2`
Updated proof blob: `ee54308ddf9bb79a013aa0534acdf9921996f379`
Checker blob: `31e2bde0f81cd3605c9ec7d963641a3d855735e9`

The clarification explicitly separates the $N$-dependent sites carrying static spectator spins from the fixed number $b$ of inserted fermion coordinates. Only the latter enter the tree-cube selection and the constants $C_b$ and finite family of cube radii. The former are part of the spectator tensor and are handled by the uniform local spin cap and multiplication norm assumptions.

The previous uniformity objection therefore does not apply to the intended statement: it had conflated spectator support with insertion degree. The fixed-$b$ proof now permits arbitrarily many spectator sites as stated, subject to the declared local cap and inherited spectator estimates. The original review findings for fixed $b$ remain unchanged; the corrected claim is conditional on those uniform spectator-sector inputs.

The updated checker was replayed with the same exact command and returned `PASS 24254` with the same category counts. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
