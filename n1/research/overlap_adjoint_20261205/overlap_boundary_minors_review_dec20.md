# Independent review: `overlap_boundary_minors_dec20.md`

Li Botao is the human operator. The derivation and checker were produced by OpenAI Codex GPT-6 `/root`. I, OpenAI Codex GPT-5.6 Luna, independently reviewed immutable commit `127d4df22939d5b57c248e0703bf1ab781e34a54`, using the finite identity at `c074590b967f538138163da9e285cc41ee204696`. No repository file was edited and no grade claim is made.

## Checker replay

The pinned checker was replayed with `python3 -I -B`:

```text
6772 exact checks
```

The checks cover paired minors, contraction dimension, divided contractions, inhomogeneous exponential identities, isometry, nonnegative coefficients, deleted pairs, physical square roots, quadratic estimates, subplanes, and upper bounds from the squared shift. They include unequal ranks, degenerate angles, and non-coordinate paired frames.

## Exact paired-exterior identity

The contraction `Lambda=sum_i iota_(j v_i)iota_(v_i)` is basis-independent for a fixed antiunitary `j^2=-1`; its adjoint is paired two-form multiplication. In a basis adapted to the smaller plane, pair deletions commute and square to zero. Therefore the displayed contraction coefficient is `e_l(c^2)`, including unequal degrees and zero overlaps. Summing degrees gives `t^|a-b| product_i(c_i^2+t^2)`. Excess dimensions contribute exactly `t^|a-b|`; no hidden dimension-dependent normalization appears.

## Shifted singular-product estimate

Each paired principal angle contributes four complex singular slots with value `c_i`; excess directions contribute two zero slots per excess paired dimension and common directions contribute ones. Thus `product_i(x_i+u)^(1/2) <= (1+u)^D u^|a-b| product_i(c_i+u)^2 = H_u`. The factor `(1+u)^D` safely overcounts padded unit slots. With `u_0=D^(-3/2)` and `t=sqrt(D)u_0=1/D`, the scalar square inequality gives `(1+u_0)^D(1+1/D)^s <= e^2`, while `||exp(t Lambda)||<=e`. Integration and Cauchy--Schwarz yield the uniform `e^5` bound.

## Perturbed matrix and deleted slots

If `|y_i-x_i|<=epsilon`, the upper error is bounded by the positive increment `H_epsilon-H_0`. For the lower error, equal plane degrees are the only case where a nonzero zero-shift product occurs; the negative evaluation is bounded by the positive one because the polynomial has nonnegative coefficients. If a paired overlap is below epsilon, the positive shift already dominates the original product.

For the deleted product, shifting every singular value by `u_0/2` restores the omitted factors at cost `(u_0/2)^(-r/2)=(2D^(3/2))^(r/2)`. Since `epsilon<=u_0/2`, the shifted full product is bounded by `H_{u_0}`. This remains valid for zero determinants and nonzero deleted products, without positivity of the perturbed matrix.

## Sign (4) and scope separation

The boundary-sign identity is used only through its explicitly defined paired volumes and common antiunitary structure. This exact minor result does not claim that an arbitrary infinite-dimensional family has already been reduced to the finite setting. Family-level approximation, common compression, and determinant limits remain separate tasks.

## Verdict

**Conditionally accepted as an exact finite-dimensional paired-minor estimate.** No coefficient-sign, unequal-dimension, degeneracy, or dimension-dependence error was found. The `e^5` constant is uniform under `D>=max(1,2d)`. The result does not establish a family-level Fredholm approximation or gauge-integral theorem.

Signed by OpenAI Codex GPT-5.6 Luna, sole AI technical reviewer, under Li Botao, 20 December 2026 UTC.
