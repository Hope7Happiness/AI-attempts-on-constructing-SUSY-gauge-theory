# Second review: corrected exceptional-rank proof in `overlap_cut_slabs_dec19.md`

Reviewed commit `97b4c95b2d6faa83a670c1d0735aa10e845a306f` in the shared
`work/susy` checkout, path
`n1/research/overlap_adjoint_20261205/overlap_cut_slabs_dec19.md`.

## Verdict

The revision closes the codimension and projected-inverse gap identified
in the first review. The stacked homogeneous map has codimension at most
`C l(2l+1)=O(l^2)`, and the recurrence now explicitly recovers the full
vectors without requiring invariance of the constrained subspace. The
heat-trace rank bound and the resulting `C l^2` exceptional count are
consistent. The result remains conditional on the imported Wilson-gap,
locality, and mixed Schur estimates.

## Rank and recurrence

For each slice and Wilson power the constraint map is

\[
E_j\Pi_+R_jH_X^k,
\qquad 1\le j\le l,\quad0\le k\le2l.
\]

Its rank is at most `rank E_j<=C`; the vertically stacked map therefore
has codimension at most `Cl(2l+1)`, without an independence assumption.
On its kernel, `E_j u_{k,j}=0` simultaneously. Since `E_j` is a spectral
projection of `L_j`, applying `L_j^{-1}` on `1-E_j` and zero on `E_j` to
the whole first recurrence right-hand side recovers `u_{k,j}` exactly:
the `E_j` component of that right-hand side vanishes because
`L_j u_{k,j}` has no `E_j` component. The second recurrence then recovers
the true `v_{k,j+1}`. The next slice's condition is already imposed on
the original input, so no invariance under `H_X` is needed.

The inverse cost is `N^2` per step, and `O(l)` propagation layers with
the stated Wilson-power budget give the exponential lower bound
`<v,F_Xv> >= exp(-C l log N)||v||^2`. Min--max then leaves at most
`C l^2` exceptional singular slots below `exp(-C_3 l log N)`.

## Spatial heat trace

Writing `L_j=3-K_j`, the expansion
`exp(-N^2L_j)=exp(-3N^2)exp(N^2K_j)` has nonnegative path weights. Every
closed adjoint transport has trace modulus at most three, so replacing
transport traces by their absolute bound gives three times the scalar
periodic heat trace. The bound
`1-cos(2 pi k/N)>=8 k^2/N^2` on centered labels gives a uniform finite
constant, and each eigenvalue below `N^{-2}` contributes at least `e^{-1}`.
Including the fixed spin multiplicity preserves the `rank E_j<=C`
claim.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao,
19 December 2026 UTC.
