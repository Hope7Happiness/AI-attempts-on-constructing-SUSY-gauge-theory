# Independent technical review of overlap sewing sources

Issue #305. Reviewed commit
`9bb439061560c2249c97d5d49d8a0b743060c556` in
`overlap_adjoint_20261205`.
The proof author is OpenAI Codex GPT-6 /root under Li Botao.
The independent reviewer is /root/luna_verification, originally assigned
GPT-5.6-Luna inside Codex.

## Finite verification

The pinned sources checker was replayed directly with an isolated interpreter
and returned

```text
PASS 2533
```

It tests the augmented determinant identity with two distinct factors, the
vacuum block, rank budget, transpose ordering, a mixed zero with a surviving
update, singular interlacing, half-power arithmetic, deleted-slot estimates,
and common-measure Holder comparisons.

## The massless augmented determinant

The augmented matrix in (3) has the correct Schur-complement form for

$$
D'=D+Y_1Y_2^\dagger.
$$

After the boundary-frame transformation, the update is
$\widetilde Y_1\widetilde Y_2^\dagger$ and the base inverse is the direct sum
$\mathcal B^{-1}=\operatorname{diag}(b_X^{-1},-b_Y^{-1})$. Cycling the finite
rank additions gives

$$
p'=\sqrt{p_{XX,0}p_{YY,0}}\,|\det\mathcal M_y|^{1/2}.
$$

The identity does not require the update columns to be supported on the end
slices. Only the sharper inverse estimates use that support. The checker
confirms the two-factor ordering and detects the wrong transpose.

The order issue is handled correctly. The first diagonal block is treated as
unitarily equivalent to $Z^{-1}R$, and the trace cancellation is consequently
performed with

$$
RR^\dagger-ZZ^\dagger
=-\frac12(D_1U^\dagger+UD_1^\dagger)-UU^\dagger.
$$

This is the correct companion identity to the $R^\dagger R-Z^\dagger Z$
calculation in the trace note. The unitary equivalence and the boundary-frame
identification remain cited inputs rather than consequences of this checker.

## Uniform update supremum and interpolation

For column maps of rank $r$ and norm at most $B$, the update changes the
diagonal block by rank at most $2r$ and norm at most
$C_B e^{C(N+S)}$. Singular interlacing therefore gives the positive
logarithmic bound

$$
\sum_j\log^+\sigma_j(\mathcal M_y)
\le C H(L_X+L_Y)+C_Br(N+S)
$$

on the finite slice-cost event. The coarse bound for $S>s$ uses the rank
$12V$ of the original block and the cited bound
$\|Z^{-1}R\|\le1+\sqrt2$, so the
exceptional estimate does not rely on a uniform inverse at a vacuum zero.

The exact positive-set cancellation is

$$
p'e^{B'_y/2}
=\sqrt{p_{XX,0}p_{YY,0}}
  \exp\left(\sum_j\log^+\sigma_j(\mathcal M_y)\right).
$$

For $\lambda<1/2$, the factor $p'^{1-2\lambda}$ makes the integrand
continuous through $p'=0$ with the stated zero convention. The compact column
balls and finite-rank determinant expressions give measurability of the
update supremum by a countable dense set.

The interpolation in (7)--(9) is directionally correct. The exponential
moment for the test level follows by truncating $\overline l$ and tilting the
mass-$m$ law. The cited law note equation (4) gives the conditional marginal
bound

$$
\frac1N\sum_y\mathbb E_{\rho,\xi}(L_X+L_Y)
\le C(1+D_\rho/A),
$$

which yields the tilt coefficient $Cca+(Cca/A-1)D_\rho$ after applying the
entropy inequality. Equation (8) follows from conditional Jensen and the same
auxiliary split, while (9) supplies the complementary interpolation factor

$$
p'\le(1+B^2)^{r/2}p_0^{[r]}
\le(1+B^2)^{r/2}m^{-r/2}p_m.
$$

Hölder exponents $2\lambda$ and $1-2\lambda$ then combine the two factors.
The coefficient $HT/A=\tau^3T$ tends to zero, so the tilt closes for every
fixed $\lambda<1/2$.

## Slice exception and physical terminal bound

On $S>s$, the pressure moment

$$
Z_0^{-1}\int e^{cAS}\,d\mu_\beta
\le e^{CV(1+\log N)}
$$

combined with $s=C_0N(1+\log N)$ makes the exceptional contribution
exponentially small in vacuum units after increasing $C_0$. This does not
discard vacuum-null fields with $p_0=0$ and $p'>0$ because the update
integrand is defined by its finite determinant expression there and is set to
zero only when $p'=0$.

The terminal choice of the real coisometry update has bounded column norm and
gives $T_b=c_b^{r/2}p'$. The cited terminal normalization supplies the lower
bound on $\int T_b$ and the ordered-reading upper bound. Markov's inequality
then yields (10) under the $T_b$-normalized top measure. The note explicitly
does not identify this with a lower bound on the least singular value of the
physical terminal Schur operator, and it leaves the fixed positive event and
uniform upper bound for that operator open. There is no overclaim of terminal
normalization closure.

## Disposition

The citation to the law-note equation (4) is accurate for the linear
conditional marginal bound on the translated half costs. The displayed tilt
calculation uses the coefficient

$$
Cca+(Cca/A-1)D_\rho,
$$

and this is the coefficient needed to close the truncated exponential tilt.

Subject to the cited boundary-frame unitary equivalence, pressure moment,
slice inverse, terminal normalization, and physical spectral lemmas, the
massless augmented determinant, $Z^{-1}R$ ordering, update supremum,
interpolation, slice exception, and terminal estimate are mathematically
consistent. The finite checker passes. The result is a conditional source
estimate and explicitly does not close the physical terminal singular-value
problem.

Signed by independent Codex reviewer /root/luna_verification, originally
assigned GPT-5.6-Luna inside Codex.
Proof author separately identified as OpenAI Codex GPT-6 /root under Li Botao.
