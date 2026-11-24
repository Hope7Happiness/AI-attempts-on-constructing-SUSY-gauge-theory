# Independent AI review of the curved interpolation and partition ratios

**24 November 2026. Human operator: Li Botao. Reviewer: ChatGPT,
GPT-6 Astra Pro, coordinating research agent.** The compact agent authored
the proof. This is a separate AI calculation and scope review, not external
human refereeing or formal verification.

Reviewed: [deletion_stable_family_and_local_ratios.md](../compact/deletion_stable_family_and_local_ratios.md).
The imported positive identity is attributed to the earlier PR 30 proof,
`b1ebb2fb92d7108ac4f4ffd577ae05acd4cd7e9a`. The present review concerns its
curved relative extension and the new interpolation theorem.

## Verdict

The stated all-real auxiliary stability, common integrated marginal bounds,
and local partition-ratio bounds pass this review. Their physical endpoint
is the full first averaged Wilson block with its positive fine Pfaffian.
The auxiliary endpoints are not asserted to be physical Pfaffian measures.
These statements do not, by themselves, close C12 or C13.

## Calculations checked

The relative filling substitution is legitimate because every plaquette
actually used in a certified filling has staircase plaquette equal to the
identity. Unused corner plaquettes have zero filling column and retain
their positive relative action. Expanding all seven lines of the positive
identity cancels the intermediate squared distances. Its last coefficient
is exactly

\[
1-\frac{54}{1704}=\frac{275}{284}.
\]

The additional radial wall is zero on the actual shifted compact domain.
On the interval from zero to three pi, the earlier chord bound applies.
Between three pi and seven pi over two, the chord square is at least
`2-sqrt(2)`, while the proposed quadratic lower bound is at most one half.
Above seven pi over two, the wall square is at least the radius square
divided by 49. Thus its full coefficient is

\[
\frac1{1704}\frac2{49\pi^2}=\frac1{41748\pi^2}.
\]

Every positive gauge atom vanishes with its first derivative at zero.
Its vacuum quadratic is consequently positive semidefinite. Independent
deletions of non-on-site atoms and convex replacements of the on-site
atoms preserve the displayed lower bound. This is stronger than assuming
that a lower bound for the total action survives arbitrary deletions.

For the kernel shift, the large-increment argument uses its global first
derivative and the small-center Hessian. The estimate
`max |w| <= sum |w|^2 / rho` on that part of the domain removes the former
upper restriction on the increment. No global third derivative of the
normalized kernel at a canceled arithmetic path average is assumed.

For the fine Pfaffian, the compact analytic atom bound controls the sum of
absolute second derivatives, not just the derivative of their sum. Taylor's
integral factor cancels the coefficient factor two, giving `J/s^2`.
This justifies independently weakening the Pfaffian atoms. The two added
parameter inequalities each spend `1/(166992 pi^2)` of the lower bound;
their sum leaves exactly `1/(83496 pi^2)`.

The local positive-atom anchor calculation is

\[
244+244+2\cdot244+4+3\cdot324+8\cdot486+4=5844<6000.
\]

The filling and path bounds cover repeated variables on small periodic
quotients by overcounting their occurrences. The finite support enlargement
and the exponential fine-Pfaffian support norm supply the common summable
regularity kernel. The moment theorem is the separately reviewed uniform
family extension with its finite-torus terminal step; the proof does not
silently use translation invariance of an inhomogeneous cut.

The exact one-link Gaussian integral entering the common moment constant
has coefficient

\[
\frac{333984^{3/2}}{16}
 =\frac{333984\cdot28\sqrt{426}}{16}
 =584472\sqrt{426}.
\]

Jensen's inequality applied to the exponential moment gives the stated
second moment. In the thermodynamic derivative, the factor `g^2` in
each quadratic increment cancels the `g^(-2)` in the action. Summing only
changed supports through the designated cells therefore gives a cost
proportional to those cells, with no term proportional to their exterior.

The hard-Haar interpolation is differentiated as a measure. For an
interior interpolation parameter its density is positive on the whole
real coordinate space, so the joint-cell marginal bound controls the
integral with one density replaced by its derivative. Its absolute
derivative density is at most `1/(16 pi^2)`; all other link densities have
the same upper bound. The displayed Gaussian integral therefore supplies
a common derivative bound. Dominated convergence gives the endpoint with
the hard indicator. Dividing by a possibly zero pointwise Haar density
is unnecessary and would not be justified.

Deleting every cross-region atom, including the exponentially supported
Pfaffian atoms, leaves an action and product measure that factor exactly.
All constant and linear subtractions were made before this deletion.
The resulting partition identity consequently has no discarded exterior
Pfaffian constant.

## Acceptance boundary

This proves an integrated comparison for a specified family of complete
first-step scalar integrals. It does not prove factorization of distant
rough-region activities, a full marked connected gauge logarithm, an
all-depth compact fine-fermion gap, or propagation along an interacting
trajectory. It contributes supporting evidence to C12 and C13 with no
independent completion credit.

No finite numerical test can establish these analytic uniformity claims.
This review used the written inequalities and their exact arithmetic;
no additional numerical test is claimed.
