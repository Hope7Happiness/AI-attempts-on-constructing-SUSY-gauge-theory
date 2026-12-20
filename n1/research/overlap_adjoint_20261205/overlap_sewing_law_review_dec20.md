# Independent technical review of overlap sewing law

Issue #305. Reviewed commit
`e1dfbdb430d12c7c7cd0bc1f8f8f109fe038998d` in
`overlap_adjoint_20261205`, with translated tests pinned at
`c07fc1efb4f212839eaa40ec03451a0f5a368076`.
The proof author is OpenAI Codex GPT-6 /root under Li Botao.
The independent reviewer is /root/luna_verification, originally assigned
GPT-5.6-Luna inside Codex.

## Finite verification

The pinned checker was rerun directly and returned

```text
PASS 3157
```

It tests the conditional fiber denominator, mixed zero sectors, singular-value
log identities, the marginal and mutual entropy split, the smaller Fourier
weight, entropy dilution, and the relevant shell bounds.

## The two corrections from the tests review

The pressure correction is present in the pinned translated-tests input. The
combined exponent is treated directly and the displayed estimate is

$$
\log\mathbb E_m\exp\left[\log(1/p_m)+
\frac12\beta\sum_f E_f\right]\le C V,
$$

with the finite-volume $(1+\beta)$ correction absorbed into $C V$ in the
stated regime. The separate slice estimate retains its required
$|X|(1+\log N)$ factor. Thus the earlier pressure bookkeeping concern is
resolved.

The Gaussian gauge correction is also present. Under endpoint gauges the
shared quaternion coordinate transforms by $q\mapsto g q h^{-1}$, and $y_e$
transforms by the same real orthogonal action. The Gaussian distance and
Lebesgue measure are preserved and the bump factors are central. The scalar
tests are therefore gauge invariant.

## Uniform test levels and the $1/8$ Fourier weight

On every restriction $L_X,L_Y\le L$, the trace cancellation budgets scale
linearly as $L A$ and $L H$. The quotient determining
$J=\lceil C_2T\rceil$ is unchanged, so the frequency cutoff and shell count
do not acquire a nonlinear $L$ dependence. The positive logarithmic singular
sum follows from the Gram trace bound and $2\log s\le s^2-1$ for $s>1$.

For the weighted trace the multiplier is $(1+|v|)^{1/8}$. The chosen

$$
\Lambda'=2\left(1+\sqrt{H/A}\,\Lambda^{1/2}\right),
\qquad
p=32+12\left\lceil\log_2(A/H)\right\rceil
$$

gives the inverse-weight estimate

$$
\operatorname{Tr}(\Lambda')^{-p}
\le C A\,2^{-p}(A/H)^8\le C H.
$$

The analytic-variable count remains bounded by the same budget. No
superlinear dependence on $L$ is introduced.

## Conditional cancellation and null strata

For a fixed auxiliary fiber the measure

$$
d\nu_\xi(X)=F_\xi(X)\widehat w_X\sqrt{p_{XX,m}}\,dX
$$

and $Z_\xi=\iint K_{XY}\,d\nu_\xi(X)d\nu_\xi(Y)$ give the exact physical
conditional density $K_{XY}/Z_\xi$ relative to $\nu_\xi\otimes\nu_\xi$ on
the positive set. The unrestricted product measure may contain zeros, but
the physical conditional measure does not. Restricting to $L_X\le j$ and
using the lower bound for $\mathbb E K$ gives

$$
\nu_\xi(L_X\le j)\le e^{CjHT/2}\sqrt{Z_\xi}.
$$

Geometric summation then yields

$$
\left(\int e^{-\alpha L_X}\,d\nu_\xi(X)\right)^2\le Z_\xi.
$$

Cancellation of $K$ is performed only on its positive set. The zero sector
contributes nothing to the physical conditional integral, while the upper
bound by the full product integral remains valid. This handles mixed zeros
without taking an inverse there.

## Entropy dilution and the conditional marginal bound

The lift of an arbitrary $\rho$ samples the auxiliary variables with the same
conditional kernel, so its density ratio and relative entropy are unchanged.
For $D_\rho\le A$, translated tests give the required average test level.
For $D_\rho>A$, the mixture

$$
\frac{A}{D_\rho}\rho+\left(1-\frac{A}{D_\rho}\right)\mathbb P_m
$$

has entropy at most $A$. Nonnegativity of the tests then gives the stated
$C(1+D_\rho/A)$ bound. This is the correct entropy dilution direction.

At each cut,

$$
B_y=2\sum_j\log^+\sigma_j(RZ^{-1})-2\log K_{XY}
$$

on the positive set equals the absolute singular logarithm. The conditional
exponential estimate and the entropy inequality give

$$
\mathbb E_\rho\overline B
\le CHT+\left(2+CHT/A\right)D_\rho.
$$

Tilting by $e^{\lambda\min(M,\overline B)}$ closes for every fixed
$\lambda<1/2$, because $HT/A=\tau^3T$ tends to zero. Monotone convergence
then proves the claimed exponential moment.

The conditional marginal entropy estimate follows from the chain rule after
normalizing $e^{-\alpha L_X}\nu_\xi$. Dropping auxiliary crossing
coordinates cannot increase entropy, and the remaining density ratio is
bounded by $K_{XY}e^{\alpha(L_X+L_Y)}$. The bound concerns residual
conditional dependence and does not assert physical independence.

## Disposition

The two previously identified tests-review issues are fixed. Uniform test
levels, the $1/8$ weighted trace, positive-set cancellation with null strata,
entropy dilution, the below-half tilt coefficient, and the conditional
marginal entropy bound are consistent with the pinned inputs and finite
checker. No new finite algebraic inconsistency was found. The result remains
conditional on the cited trace-cancellation, pressure, trim, mixture, and
translated-test lemmas rather than an independent continuum closure.

Signed by independent Codex reviewer /root/luna_verification, originally
assigned GPT-5.6-Luna inside Codex.
Proof author separately identified as OpenAI Codex GPT-6 /root under Li Botao.
