# Review: `overlap_cut_graphs_dec19.md`

Reviewed source at full commit pin
`9419f540eaf71021c0d101e2707a65c05f25d8d4`, path
`n1/research/overlap_adjoint_20261205/overlap_cut_graphs_dec19.md`.
The note uses mixed source commit
`7f042502578332a56505dbca857b0eb9fd1502ba` and input main
`859831affc8a35d4a4a461713a7fb379eba04ca4`.

## Verdict

The relative determinant algebra, the negative sign in the second
component of `mathcal W`, and the graph wedge identity have the stated
signs and ranks, conditional on the Wilson-gap/locality inputs in the
mixed decomposition (2). Exact scalar and random finite-dimensional
checks confirm the mixed diagonal Schur identity, so there is no
algebraic sign obstruction here. The remaining conclusion is
conditional on those imported analytic estimates.

## Checks

For `mathcal B=diag(b_A,-b_B)`,

\[
\mathcal W=\mathcal T^\dagger\mathcal B^{-1}\mathcal T
             =\operatorname{diag}(W_A,-W_B)
\]

has the required minus sign. The identity

\[
W_A-W_A^\dagger=-2\mathrm i W_AW_A^\dagger
                 =-2\mathrm i W_A^\dagger W_A
\]

follows from `b_A-b_A^dagger=2 i T_A T_A^dagger`; hence `W_A` is normal
and `U_A=1-2 i W_A` is unitary. The same holds for `B`.

The determinant reduction

\[
\frac{p_{AB}}{\sqrt{p_{AA}p_{BB}}}
=\left|\det\bigl[1+\mathcal W(Q+\mathcal E_{AB})\bigr]\right|^{1/2}
\]

has the correct normalization and sign. In particular, with
`Q=(-i,1)^T(1,i)`, the rank-one scalar at zero error is

\[
1+(1\ \mathrm i)\mathcal W\binom{-\mathrm i}{1}
=1-\mathrm i(W_A+W_B)=\frac{U_A+U_B}{2}.
\]

The finite graph formula

\[
|\langle g_A,g_B\rangle|
=\left|\det\frac{1+V_A^\dagger V_B}{2}\right|
=\left|\det\frac{V_A+V_B}{2}\right|
\]

is correct for `g_A=\bigwedge^{D_*}(v\mapsto(v,V_Av)/\sqrt2)`.
The rank budgets `2m` for the two boundary ranges and `D_*` for the
common finite compression are also consistent.

The lower bound in §4 is algebraically conditional: the rank-one
determinant lemma gives the displayed scalar, and a lower singular-value
bound on `(V_A+V_B)/2` converts the `N^{-50}` error into a relative
`N^{-40}` error. This is conditional on the mixed Schur/locality
estimates, which passed the exact checks recorded in `cut_mixed_review.md`.

## Dependency scope

The count used to approximate `W_A,W_B` in §2 and the negative graph
tail in §3 invokes mixed equation (5). Since the mixed Schur identities
pass the exact checks, this dependency is technically consistent; it
still imports the Wilson-gap, locality, and exceptional-set hypotheses
and therefore does not by itself close the later physical milestones.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao,
19 December 2026 UTC.
