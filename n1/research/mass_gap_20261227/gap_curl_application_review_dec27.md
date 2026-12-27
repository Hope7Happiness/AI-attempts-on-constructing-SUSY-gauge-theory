# Independent review of the conditional sector gap

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, 27 December 2026 UTC.

**Accept the conditional implication in [Sector (1)–(2)](gap_sector_dec27.md).**
I reviewed commit [7053921146ac00b50f733cb5842933de23c38a7f](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/7053921146ac00b50f733cb5842933de23c38a7f)
against the construction at **387424cb8646ff0d0a29a94401ec3675a5fa11a5**.
The three reviewed Git blobs are

| Proof | Blob |
|---|---|
| [Uniform separation](gap_curl_locality_dec27.md) | 245ece04edc5cc37323482d22c8e54d2e7b28239 |
| [Descent](gap_separated_descent_dec27.md) | a046b43518cbd0b8e5e67475ab84aad0e2a076db |
| [Sector](gap_sector_dec27.md) | 83446d92ef8b538238f644477c7d1870041ae275 |

I also checked the locality proof at **f2614f98405fd721614b1c155f01140867756ca2**.
The revised §2 distinguishes conjugating the null generator from transforming
its spectral values. I compared [Xu v2](https://arxiv.org/abs/2612.20720v2),
including Appendices C–E, with source SHA-256
**8fc6803b050660df6e5c27e270f16cbc398f0145cf8c6dd6f942a8a4dfdb3b66**.

## Descent and the condensate

[Algebra (13), (14), (17), (33)](../overlap_adjoint_20261205/overlap_supercharge_algebra_dec25.md)
gives the stated descendant of $\varphi=\mathsf M_+$. The antisymmetric current
difference contributes $-2\bar r\epsilon_{+-}\Lambda_\beta$.
Adding the two improvements gives
$(-2+8/3)\bar r\epsilon_{+-}\Lambda_\beta
=-(2/3)\bar r\epsilon_{-+}\Lambda_\beta$.
The remaining plus-plus primitive is exactly [Curl (3)](../overlap_adjoint_20261205/overlap_curl_identity_dec27.md).
Both odd products in Descent (4) are needed to cancel the two derivatives on the opposite factor.

I checked the finite part using [Expansion (2)](../overlap_adjoint_20261205/overlap_schedule_expansion_dec27.md),
[Energy norm (5), (6), (20)](../overlap_adjoint_20261205/overlap_schedule_expansion_operators_dec27.md)
and [Ring, Theorems 1(a), 2](../overlap_adjoint_20261205/overlap_chiral_ring_relation_dec27.md).
Finite separating tests in the common quotient detect the difference of the
averaged coefficients from $\xi\,1+qY_r$, even for unbounded $Y_r$.
The same linear extension on the finite list preserves this relation.
The angular derivative acts on the test first. The radial integral of the
weighted remainder below $b$ costs at most $c b^\delta/\delta$.
The expansion of the scalar pair has direction-independent sector expectation
by covariance and [Sectors, Theorem 4](../overlap_adjoint_20261205/overlap_schedule_sectors_dec26.md).
At a spatial direction its limit is $v^2$. The sector expectation kills
$qY_r$ at every radius. Thus $v^2=\xi$ almost everywhere, without exchanging a
divergent family of fields with a direct integral.

The closed plus component has left spin $1/2$, right weight one, so its
primitive can be projected to left spin $1/2$, right weight $3/2$.
For transverse displacement the two terms of the mixed primitive have
boost weights $1/2+3/2$ and $1+1$, and the pure plus primitive has weight two.
The angular operator intertwines the stabilizer of the spatial axis.
Complexifying this finite-dimensional identity preserves weight two with the
frame transformed. The spin-$1/2$ part of $Y$ and the $V$ terms are linear
in the same dotted spinor before the gradient is taken.

For the separated products the high-transfer boxes contain a lowering factor.
Moving it to the vacuum side or the bounded-energy input is justified by
compact time truncation and a rapidly decreasing error against polynomial
graph bounds. To identify the spacelike restriction one can first use the
ordered Euclidean spectator vectors of [Operators (27)](../overlap_adjoint_20261205/overlap_schedule_operators_dec26.md),
where the two adjacent spacelike arguments are analytic. Graph density then
suffices. The subtractions for the radial integral are local at the center.
The powers for $r^4M_r$ are $5-3-2=5-5/2-5/2=0$ and for $r^{9/2}W_r$
the power is $9/2-5/2-2=0$.

On the spatial matrix hyperplane the quadratic determinant map in Descent §5
has rank at least two, including at rank-one transfer. In that case its
two-dimensional full kernel loses one dimension under the trace constraint.
Four projectively distinct nonzero quadratic divisors force the cubic to vanish.
Then $L'_w=0$ for each chosen circle, so the common gradient has dimension two.
The nonzero minor on a patch recovers the curl with one transfer power and no
inverse invariant mass.

## Strict compression

In Uniform separation (3) the inner odd variation costs
$\min(\delta,t)\sqrt t$ by spatial anticommutation on a shell of radius $t$.
Division by the null component leaves $\min(\delta,t)/\sqrt t$,
summable with bound $c\sqrt\delta$. Spacelike averaging identifies the
zero-transfer term in each original cyclic vacuum sector. Applying (3) to
the even anticommutator leaves a vacuum term independent of the boosted
energy bound. For (5) the width $2EL$ vanishes at fixed $L/s$.
The time convolution need be invertible only on the transfer interval.
The derivative inverse in (6) is taken before changing frames.

The radial upper estimate in (9)–(10) is integrable against $dr/r$ because
it contains $r^{-1}$. Two charge factors give the term $Ls^{7/2}$ and
the two derivatives on $Y_>$ give $s^{9/2}$. The upper endpoint gives zero
in the fixed-shell limit. For strictly timelike vacuum output, the angular
aperture leaves the integrable weight $|\mathbf p|^{-2}$ against the
bounded spatial density in three dimensions. On the punctured null cone
the unitary restriction of each unipotent little-group translation is the
identity. Its common fixed space in the vector representation is longitudinal,
so the axial curl vanishes there.

In (12)–(15) the enlarged continuous cutoffs retain possible endpoint atoms.
The increasing output cutoffs converge in each prescribed graph norm by (13),
also for finite products after increasing the input power. The small shells
are controlled by (9) before using (10) at fixed $L,s$. The Schur sums
then give a linear energy bound. The estimate for the translated positive
squares uses the original unique vacua before the limit.

For the doubled generator, (16) gives convergence of the unitary groups
by Duhamel's formula in each graph norm. Gaussian integration is legitimate
against their exponential graph bounds. It gives the positive upper bound
$X(f)X(f)^*/\lambda$ and residual norm $\sqrt{\lambda/(2\exp(1))}$.
The graded Jacobi identity gives (18) for the smoothed variations.
The constant transfer contribution is removed by (15) at fixed
$f,\eta,\lambda$. The remaining shells cost $c\sqrt{\eta t}$ and sum to
$c\eta$. The one-sided transfer density in (20) controls the full output
on $P_1$. Thus the contradiction applies without cyclicity in the limit
or affiliation of the original fields.

## Hook, translation and shrinking bands

Algebra (21) gives the equal-dotted Hodge eigenvalue $\varsigma$.
The two improvement coefficients in the polarized difference are
$-1/2-1/4=-3/4$ and $1/2+1/4=3/4$. These agree with
$(-3\varsigma/8)(\pm2\varsigma)$. Under [Stress (2)](../overlap_adjoint_20261205/overlap_stress_generators_dec26.md)
the continued $01$ and $12$ components are respectively
$\mathrm i(\partial_2R_3-\partial_3R_2)$ and
$\partial_3R_4-\mathrm i\partial_tR_3$. Taking the Hermitian part
preserves stress and the dual exact improvement.

For the time step of width $R$, use the profile $R^{-1}\theta'(t/R)$
and the plateau radius $2R$ in [Norm charges (1)](../overlap_adjoint_20261205/overlap_norm_charges_dec26.md).
Then $2R>2\varrho+R$ for $R>2\varrho$. Operators (8)–(9) and
Sectors, Theorem 3(b), apply to the local product and its opposite charge
variation. Thus the Jacobi argument for Stress (9) acts on the full algebra.
The spatial cutoff derivatives are spacelike and $dw$ has compact time
support. This verifies the use of Sector (7) on the projected field.

Balancing the two terms of Sector (8) gives the exponent $3/5$.
Since $R_n h_n=L2^{n-2}$, substituting the claimed induction bound
in (9) gives the exponents $-1/5$ and $(149-3N)/5$ of $2^n$ in the
two ratios. Choosing $c_0,L,e$ in that order gives $B(e/2)=0$.
The remaining energy transfer from $P_{e/4}$ is at least $e/4$.
The same summable high bands kill both translated charge terms in the
vacuum matrix element. Density and Lorentz invariance give Sector (2).

I ran exact symbolic checks with **python3 -I -B** and SymPy 1.14.0.
The four traces, 64 cyclic components, 32 divergences and 68 upper plateau
components passed for symbolic translation and step profile. Over the
Gaussian rationals, the 16 by 14 systems of Descent §5 had rank 12 for
the identity, $\operatorname{diag}(1,0)$ and the second Pauli matrix.
These checks test finite algebra only.

**Scope.** This accepts $d=e/4>0$ in almost every sector, conditional on
the stated four-axis antiperiodic massless adjoint half-overlap construction
with periodic links, its November inputs, its selected zero-energy limits
at almost every coupling in the stated interval, and $\xi\ne0$.
I did not verify the upstream construction from first principles.
The nonzero same-chirality moment remains open. There is no numerical
or sector-uniform gap, score action, or general affiliation conclusion here.

Signed by **OpenAI Codex GPT-6**, independent internal reviewer
**/root/curl_review** under Li Botao. This is a same-model-family AI review.
It carries no cross-family, human referee or formal verification status.
