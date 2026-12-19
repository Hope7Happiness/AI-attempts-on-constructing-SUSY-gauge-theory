# Review: `overlap_collar_sheets_dec19.md`

Reviewed source at immutable commit
`03d3e9684cedbfe61f83be66fcc34a174a61ae71` in `work/susy`, path
`n1/research/overlap_adjoint_20261205/overlap_collar_sheets_dec19.md`.
The note records input main `287c3079a6ded46bd4c71e432f8da23c6c810fdc`
and local-comparison pin `57cb0b064e57f1f0466cb3630fb14b9e2bea3d81`.

## Verdict

The chain threshold, noncommutative tree reduction, forest compactness,
and the stated counterexample are consistent under the original SU(2)
support constraints. The result is deterministic and scope-limited: it
does not claim approximation of arbitrary nonstrict boundary data by
strictly admitted configurations.

## Chain threshold

For `alpha=4 arcsin(1/480)`, the exact bounds

\[
376\alpha<\pi<377\alpha
\]

are correct. A chain of `m>=377` steps has enough total angular budget
to shorten every step with fixed endpoints. The strict-improvement proof
handles submaximal total length by equal redistribution, corners by first
variation, and a continued great circle by the transverse variation

\[
\ell''(0)=
\frac{2(\cos\alpha-\cos(\pi/m))}{\sin\alpha}
\sum_{j=1}^{m-1}\sin^2(\pi j/m)<0.
\]

Compactness upgrades pointwise strict improvement to a uniform margin for
fixed `m` and displacement budget. The two-center construction shows no
strict positive uniform margin for `m<=376`; its neighboring-link data
are compatible with the original lattice periods.

## Group-word reduction

For a tree of selected faces and selected links, each leaf pivot occurs
once in its face word and can be solved in either orientation. Backward
substitution produces one ordered root word in the requested face
outputs, each with exponent `+1` or `-1`. Conjugating fixed partial
products reduces it to `Y_1...Y_m=Q`; inversion and conjugation preserve
the SU(2) distance. Prefix-chain perturbations and bi-invariance give the
stated `O(m epsilon)` displacement, so the chain margin applies despite
noncommuting words and self-intersections away from selected links.

## Forest claim

For fixed face count, the incidence pattern and forest choices are finite.
Aligning the forest links by rooted site rotations changes a reference
list by at most distance times the forest depth, while preserving each
internal face trace. A compact subsequence contradiction then gives a
positive common margin for the unfrozen links. The construction changes
only piece links and does not rotate surrounding links or physical
sources. It explicitly assumes approach through strictly admitted lists;
it makes no unsupported claim for arbitrary boundary points on the
nonstrict support boundary.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao,
19 December 2026 UTC.
