# Review: `overlap_cut_mixed_dec19.md`

Reviewed source: repository `work/overlap`, commit
`7f042502578332a56505dbca857b0eb9fd1502ba` (full commit pin), path
`n1/research/overlap_adjoint_20261205/overlap_cut_mixed_dec19.md`.
The note records input main `859831affc8a35d4a4a461713a7fb379eba04ca4`
and link-cut source `10cbb0a4d5c80efa2aa88251fac3fe802d8468e7`.

## Verdict

The Schur identities, including the reflected offdiagonal sign and the
second diagonal identity, pass exact finite-dimensional checks. The
Fourier compression and the small-count estimate are conditionally
acceptable under the Wilson-gap and locality hypotheses imported by the
note. The result remains conditional in the stated scope: it controls
the doubled fields and does not close the mixed massless gap or the later
C14/C18/D01/D02 milestones.

## Exact Schur check

For an exact distinct-half check, take

\[
 H_A=0,\qquad H_B=1,\qquad L=1,\qquad t=1.
\]

Then `H_AB=[[0,1],[1,-1]]`, `H_AA=[[0,1],[1,0]]`, and direct inversion gives

\[
 (R_{AB})_{11}=\frac15+\frac{3\mathrm i}{5},\qquad
 (R_{AA})_{11}=\frac{\mathrm i}{2},\qquad
 (R_{AB})_{11}-(R_{AA})_{11}=\frac15+\frac{\mathrm i}{10}.
\]

The definitions give

\[
 T_A(1)=\frac12(\mathrm i,1),\qquad
 T_A(-1)^\dagger=\frac12\binom{\mathrm i}{1},
\]

and direct multiplication yields

\[
 -T_A(1)O_{AB}(1)J T_A(-1)^\dagger
 =\frac15+\frac{\mathrm i}{10},
\]

exactly the full self-resolvent difference. The tempting test with
`H_A=H_B=0` is not a counterexample: then `R_AA=R_AB`, because the
self and mixed doubled matrices coincide.

The direct Schur formula is

\[
 (R_{AB})_{11}-R_A=-R_A L(1+YX)^{-1}Y L^\dagger R_A,
\]

with `X=L^\dagger R_A L` and `Y=L^\dagger R_B^\dagger L`; the reflected
orthogonal-complement insertion reproduces the displayed `T_A O J`
formula.

## Other requested checks

The Fourier change `t=tan(theta/2)` and the factor `sec(theta/2)` give
the stated kernel `(H_AA cos(theta/2)-i sin(theta/2))^{-1}`. The
antiperiodicity and a fixed complex strip follow conditionally from the
finite-dimensional Wilson gap and norm bound. The auxiliary Fourier
space is only an approximation device, so no physical source is added;
the explicit rank bound still depends on the imported analytic-strip
estimate.

The estimate `n_{b_A}(epsilon)+n_{b_B}(epsilon) <= n_{D_AB}(C sqrt(epsilon))`
is consistent with (2): on the small-singular right subspace,
`||T_A^dagger v||^2 <= epsilon ||v||^2` and
`||a_A v|| <= (epsilon+sqrt(epsilon))||v||`, with the same bounds for
`B`; the singular min--max principle then applies.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao,
19 December 2026 UTC.
