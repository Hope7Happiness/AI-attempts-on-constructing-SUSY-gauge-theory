# Review: `overlap_collar_comparison_dec19.md`

Reviewed source at immutable commit
`57cb0b064e57f1f0466cb3630fb14b9e2bea3d81` in `work/susy`, path
`n1/research/overlap_adjoint_20261205/overlap_collar_comparison_dec19.md`.
The note records input main `287c3079a6ded46bd4c71e432f8da23c6c810fdc`.

## Verdict

The collar comparison is scope-limited and conditionally acceptable.
The rank is dimension-free in the matrix volume, the complex contour is
used only through resolvents of the Hermitian incoming operator, the
Jensen/Blaschke estimate retains real zeros, and the fiber measure
comparison has the correct conditioning. At `m=0` the statement is
properly restricted to the numerator event
`sigma_min(D_m)>=N^{-A}`.

## Rank and contour

Changing `k` links changes the Wilson stencil by rank at most `24k` and,
for `|z|<=3/2`, by norm below `6/13<1/sqrt2`. Polynomial/quadrature
approximation of the contour resolvent projection therefore gives

\[
\sigma_i(D_m(z)-D_m(0))\le C e^{-c(i-1)/k},
\]

with no factor of the total matrix dimension. The contour remains valid
by Neumann inversion in a fixed neighborhood; no Hermitian spectral
expansion is applied to complex `z`.

For `sigma_min(D_m(0))>=N^{-A}`, the determinant ratio satisfies

\[
\log|f(z)|\le C_A k(1+\log N)^2.
\]

Jensen bounds the number of zeros in the inner disk. Dividing by the
finite Blaschke factors gives a zero-free quotient whose value at zero is
at least one and whose boundary modulus is bounded; Harnack then yields
the stated lower ray average. The quotient orientation is essential and
is the one used in the note.

## Fiber and measure comparison

The trial filling is defined on positive closed gauge support and uses
compact sublevel projection, so `L_M` is measurable without choosing a
measurable minimizer. Endpoint balls of radius
`a=N^{-2B-2}` remain within the margin `N^{-B}/2`; the derivative bound
gives `S_M(U(u))<=L_M+Ck` for `u in [1-a,1]`. The SU(2) radial Haar
Jacobian is `u[sin(u|X|)/sin|X|]^2>=u^3`, producing the endpoint-volume
cost.

At fixed exterior, all omitted exterior gauge factors are constants in
the conditional law. Hence the ratio with `J_M` is an unconditioned
fiber comparison, and averaging over exterior marginals is legitimate
on fibers of positive normalization. The construction never requires the
trial field itself to be the incoming field's singularly regular point.

The resulting bound is valid for the regular numerator event and makes
no claim about the remaining massless fiber. The complex perturbation
tube and all constants are uniform only in the stated range
`0<=beta<=C_0 log N` and sufficiently large `N`.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao,
19 December 2026 UTC.
