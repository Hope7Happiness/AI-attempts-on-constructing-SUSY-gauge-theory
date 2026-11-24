# A08: Haar differentiation before any Majorana normalization

## Common conventions

Use [the common Wilson prescription](scope_and_packets.md). Write
`D_W(m)` for the full Wilson matrix in the dimensionless mass convention,
and `lambda` for that Majorana variable. Its oriented measure is
`d_C lambda = d lambda/Pf(C)`, with the fixed zero-hopping orientation.
The exact relation to the earlier hopping convention is

\[
 D_\kappa=2\kappa D_W(m),\qquad
 \lambda=\sqrt{2\kappa}\,\chi_{\rm hopping},\qquad
 Z_{\rm hopping}=(2\kappa)^{6V}Z_{D_W}.
\]

Here `V` is the number of four-dimensional sites. Each hopping-source
field is `lambda/sqrt(2 kappa)`; this constant is never absorbed into an
unspecified source normalization. Both formulations use the same
physical trace and gauge integral.

Let `S_W` denote the complete Wilson gauge exponent, including `beta`.
For an oriented fundamental link `e` and an anti-Hermitian Pauli generator
`T=-i sigma_j/2`, let `X_e`
differentiate `U_e -> exp(t T) U_e` at `t=0`. A test `O(U,lambda)` may be
any finite Grassmann polynomial with bounded continuously differentiable
gauge coefficients. Derivatives include every gauge-dependent source row.

## Exact identity

Probability Haar measure on the compact group is invariant under this
left translation. There is no boundary or admissibility collar. Applying
this fact to each Grassmann coefficient gives

\[
 \int dH\,d_C\lambda\,
 X_e\!\left[O\,e^{-S_W-\lambda^T C D_W\lambda/2}\right]=0.
\]

Consequently

\[
 \boxed{
 \int dH\,d_C\lambda\,
 e^{-S_W-\lambda^T C D_W\lambda/2}\,X_eO
 =\int dH\,d_C\lambda\,
 e^{-S_W-\lambda^T C D_W\lambda/2}
 \left[(X_eS_W)O+\frac12\lambda^TC(X_eD_W)\lambda\,O\right].
 }
\]

The quadratic insertion is even, so moving it past `O` introduces no
parity-dependent guess. This formula is unnormalized. Division by the
strictly positive **full** physical partition function is done only
after the complete gauge and Berezin integrations. No background
Pfaffian appears in a denominator, and zeros of that Pfaffian are not
exceptions to the formula.

## Actual differentiated operators

Use covariant forward shifts with
`(T_mu lambda)(x)=Ad(U_(x,mu)) lambda(x+mu)`, including the temporal
spin-structure sign. The two spin factors in this paragraph are simply
`(1-gamma_mu)/2` and `(1+gamma_mu)/2`; they specify the existing Wilson
hopping matrix and do not restrict the physical field. At the varied
link, write `E_x` for multiplication by its initial-site indicator.
The exact derivatives are

\[
 X_eT_\mu=E_x\operatorname{ad}(T)T_\mu,
 \qquad
 X_eT_\mu^\dagger=-T_\mu^\dagger E_x\operatorname{ad}(T),
\]

and therefore

\[
 X_eD_W
 =-\frac{1-\gamma_\mu}{2}E_x\operatorname{ad}(T)T_\mu
 +\frac{1+\gamma_\mu}{2}T_\mu^\dagger E_x\operatorname{ad}(T).
\]

The mass term is independent of the links. For the gauge exponent,

\[
 X_eS_W=-\frac\beta2\sum_{p\ni e}
        \operatorname{Re}\operatorname{tr}_{\mathbf2}(X_eU_p).
\]

Differentiate each occurrence in the ordered plaquette product. A
positive occurrence contributes `T U_e`; an inverse occurrence
contributes `-U_e^{-1}T`. These rules include the exact staple force,
all orientations and periodic crossings. With an external center
background, insert its fixed sign multiplying each plaquette trace.

## Source and gauge consistency

The adjoint link shift and the site Majorana variables transform
covariantly under every site gauge transformation. Each adjoint rotation
has determinant one; the oriented Majorana measure has no gauge-chart
Jacobian. The identity is thus compatible with the gauge-invariant
physical source algebra from the existing transfer construction.

If the test itself contains a gauge-dependent odd coefficient, the
displayed identity is still a coefficientwise identity. This is the
input used for the full odd supersymmetry variation; the additional
derivative of that coefficient must then be retained. It is not
legitimate to infer the odd Ward formula by differentiating only the
gauge action.

**Scope:** this closes the stated finite-cutoff Haar identity. It does
not bound a continuum current defect or remove the Wilson axial
breaking term.
