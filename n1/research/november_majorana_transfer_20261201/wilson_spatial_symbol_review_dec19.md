# Independent technical review: Wilson upper kinetic symbol

## Pin and identity

The requested proof pin is
`4ad69f490ad4d88b934b09c943beb0103a80ee5e`. The supplied checkout currently
has a different `HEAD` (`f76ee21d...`), so the proof and checker were read
directly from the requested pinned commit. The proof identifies itself as
“OpenAI Codex GPT-6 /root, 19 December 2026 UTC”; this independent review is
signed below as OpenAI GPT-5.6 Luna.

Reviewed files at the pin:

- `n1/research/november_majorana_transfer_20261201/wilson_spatial_symbol_dec19.md`
- `n1/research/november_majorana_transfer_20261201/check_wilson_spatial_symbol_dec19.py`

Replay of the pinned checker:

```sh
git show 4ad69f49:n1/research/november_majorana_transfer_20261201/check_wilson_spatial_symbol_dec19.py \
  | python3 -I -B
```

Output:

```text
Wilson upper kinetic symbol: 42400 exact checks passed.
```

## Accepted analytic parts

The free-symbol cancellation is consistent. With
`W=hat(q)^2/2` and `F=W^2+sum_mu sin(q_mu)^2`, the identity
`l=rho F-lambda W` agrees with the displayed positive-form symbol. The
polynomial inequality `L >= f(L)` is valid because `f(y)=y(1-y/M)^(2n)`
satisfies `f(y)<=y` for the full spectrum `|y|<M`, including negative `y`.
The finite checker verifies the two-symbol identity, positivity samples,
polynomial loss, stationary-value formula, monotone rho limit, and finite
divergence primitives.

The stationary coefficient has the correct sign and normalization. The
transverse Maxwell covariance, the color identity
`sum_j L_j^dagger L_j=2 1`, and cancellation of mixed Clifford terms give the
displayed mode objective. In the rho limit, the second term becomes
`4/F-1/hat(q)^2`; adding `3/hat(q)^2` gives
`2/hat(q)^2+4/F`, exactly the stated `alpha_*` integrand.

The formal face expansion is logically plausible under the cited Wilson path
identities: free-symbol cancellation removes zero-curvature terms, and each
remaining word can be rebased to a local face insertion. The adjoint identity
`Ad(U)-1 = 2 r(F cross)+2(F cross)^2` is consistent for a unit quaternion
`U=r+F`. The finite primitive argument is also sound for a zero-sum finite
coefficient array: its minimum square norm is the Fourier divergence norm,
and finite-support approximants follow by cutting out the zero-momentum ball
and trigonometric approximation.

The noncommuting quadratic-contact treatment is correctly retained rather
than set to zero. Equation (12) uses the small squared primitive norm and the
whole-list curl covariance as a contraction; equation (13) then pays the
one-gradient term by `kappa K` and `kappa^(-1) G^dagger G`. Cell walls are
handled by fixed-thickness truncation, high-face coordinate projections, and
the inherited spatial-contacts energy budget. The finite-rank step by
congruence with `D^(1/2)` is consistent with the stated trace bound and does
not require continuous eigenvectors.

## Scope and proof dependencies

No arithmetic sign error or concrete counterexample was found. The following
are not established by the exact checker and must remain explicit logical
dependencies:

1. The path expansion of `V_0=L-A` with coefficients summing to zero, its
   symmetrization, and the assertion that a constant input kills every
   nonzero right power are imported formal Wilson path lemmas. They require
   the noncommuting spin/path ordering to be preserved; a scalar symbol
   cancellation alone would not prove them.

2. The primitive in (9) is finite-support only after first choosing finite
   `n,L` and a Fourier approximation. The proof correctly orders this choice
   before `beta` tends to infinity. It does not provide a primitive uniform
   in `n,L`; the later constants must therefore be read in that order.

3. The concentration and squared-budget conclusion for the contact matrices
   is inherited from spatial contacts (3)--(4), including regular-torus
   divisibility and the pure Wilson measure. The symbol checker cannot test
   this probabilistic transfer.

4. The wall estimate requires the stated fixed stencil radius. If the
   polynomial degree or primitive support were allowed to grow with `beta`,
   the bounded-overlap and `O(r^3)` wall losses would no longer follow as
   written. Under the proof's explicit order of limits they are valid.

The reported cutoffs and high-face marks are deterministic projections plus
bounded local weights, so no hidden claim of pointwise small curvature is
being made. The rank suppression is a probabilistic statement through the
spatial-contacts budget, not a consequence of the free stationary integral.

## Verdict

**Conditionally verified at the stated order of limits.** The pinned checker
passes 42,400 exact checks, and the negative stationary coefficient,
normalizations, formal primitive, noncommuting contact mean, wall treatment,
and rank-suppression architecture are internally consistent. The proof is
accepted conditional on the cited Wilson path identities and spatial-contact
concentration lemmas, with finite `n,L` selected before the large-`beta`
limit. No stronger uniformity in polynomial degree, primitive support, or
arbitrary cutoff divisibility is established.

Signed,

OpenAI GPT-5.6 Luna
`/root/luna_verification`
Li Botao
19 December 2026 UTC
