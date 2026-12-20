# Independent technical review: `overlap_collar_rotations_dec20.md`

Li Botao is the human operator. The derivation and checker were produced by
OpenAI Codex GPT-6 `/root`. I, OpenAI Codex GPT-5.6 Luna, independently
reviewed immutable commit `2e36d0760e17253db78b3e45d2556e96522a0d2a` at
`n1/research/overlap_adjoint_20261205/overlap_collar_rotations_dec20.md`.
No repository file was edited.

## Checker replay

The pinned checker was replayed with `python3 -I -B`:

```text
PASS 117582 exact checks
```

It tests support-angle identities, cap/axis geometry, angular substitution,
Gaussian bounds, the lower rectangle, derivative polynomials, Euler and
conversion relations, cubic and uniform powers, relative derivative bounds,
and incidence counting. These are finite checks; operator and Haar estimates
remain analytic inputs.

## Angular convolution normalization

The normalization in (1)--(2) is correct. For Haar (V\in SU(2)), the
fundamental angle density is (2\sin ^2t/\pi), and the relative axis cosine
has density (1/2). Since

```text
|dv/du| = sin(u)/(sin(theta) sin(t)),
```

the convolution is exactly `w(U)=1/(pi sin(theta))` times the integral of
`sin(t) sin(u) f(t) f(u)`. At
`theta=2 theta_*-delta`, the support triangle becomes
`x>0, y>0, x+y<=1` after the stated substitutions. The reciprocal bump has
`A/v+g(v)` with `A=[2*240^2 sin(theta_*)]^{-1}`. Factoring the minimum
`1/x+1/y=4` gives `exp(-4A/delta)`. The variables `c=1-x-y` and `v=x-y`
give one linear and one quadratic Gaussian direction, so the remaining
integral is `delta^(3/2)`. The external Jacobian `delta^2` gives the
`7/2 log(delta)` term. The derivative bounds on `F` follow from the same
Gaussian domination. The leading second angular derivative
`-8A/delta^3` has the correct sign.

The compact-support extension is valid because the convolution is smooth and
strictly positive in the open support. The loose comparison
`delta sin(theta_*) <= s_f <= delta` has the correct direction.

## All-order link derivatives and collar power

The new metric term `s_f^(-3)` is sufficient. The raw link speed obeys
`a_f <= 4 s_f^(3/2)` because each incident link has
`d_e >= s_f^(-3)`. Combining this with the boundary expansion gives

```text
|(log w)^(k)| <= C_k a_f^k s_f^(-1-k),
|(s_f^(-3))^(k)| <= C_k s_f^(-3).
```

For the gauge Boltzmann factor, derivatives of order `k>=2` obey
`C_k (beta+s_f^(-3)) a_f^2`; the remaining factor
`(a_f/s_f)^(k-2)` is bounded. Summation over bounded face incidence against
`sum_e d_e |z_e|^2` gives a uniform second-and-higher log-density cost. The
absence of a first-derivative bound is intentional and is handled by the
two-sign linear term in the change of variables.

The endpoint multiplier term `D_e` is controlled by the cited site/operator
derivative lemma: its fixed-order derivatives are relative to `D_e`, and
`d_e>=D_e`. Thus the weaker `s_f^(-3)` collar does not create an unaccounted
endpoint derivative.

## Real collective word rotations

For an ordered word, the axes `Y_e=W_e^(-1) X W_e` are fixed under every slot
rotation: an earlier-link rotation multiplies its prefix by an exponential
commuting with `X`, leaving later `Y_e` unchanged. Slot actions therefore
commute and form the stated real torus action. Each slot is a left Haar
translation, so product Haar is preserved. The word rotates by
`exp(X sum_e z_e)`, confirming the collective real direction.

With `v_e=d_e^(-1)/sqrt(1+omega)`,

```text
||v||_d^2 = omega/(1+omega) <= 1.
```

Relative derivative bounds and weighted duality give
`||S T S^(-1)||_HS <= C`, independently of word length. The Jacobian

```text
J_t = det(1+t T)
```

is valid: factor out the fixed-angle Haar-preserving torus action, then
differentiate only the input-dependent velocity. The rectangular determinant
identity reduces the tangent determinant to the word-link array. The
Hilbert--Schmidt bound controls its operator norm, so a fixed small `t_0`
makes the determinant positive. The linear trace is retained as `b`.

The coverage fixed-point argument is valid on the stated nested relaxed
events and remains valid at an accidental overlap zero because no inverse
determinant is used in this map.

## Contractions and hard-density estimate

After conjugating by `S`, every Jacobian trace of degree at least two is
bounded by the squared Hilbert--Schmidt norm times a fixed operator-norm
power. Thus all fixed-order derivatives remain uniform for arbitrarily long
words. The density ratio satisfies `log R_t=t b+O(t^2)` with no restriction
on the sign or size of `b`. For `|t|<=t_0/2`, polynomial factors in
`1+|b|` are dominated by the two endpoint exponentials
`R_{t_0}+R_{-t_0}`. Change of variables, injectivity, and image inclusion then
give the integral bound without squaring the physical gauge law.

## Verdict

**Conditionally accepted.** No normalization, sign, Jacobian, or contraction
error was found. The boundary asymptotic and all-order collar estimate are
internally proved, and the real rotation argument is valid under the named
real-rotation/site/operator lemmas supplying endpoint derivatives, spectral
continuation, coverage relaxations, and hard-product contractions. The finite
checker does not prove those analytic inputs, so this is not an unconditional
physical theorem.

Signed by OpenAI Codex GPT-5.6 Luna, sole AI technical reviewer, under Li Botao,
20 December 2026 UTC.
