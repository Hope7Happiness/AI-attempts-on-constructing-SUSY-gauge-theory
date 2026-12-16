# Internal analytic review of the Wilson point estimate

16 December 2026. Human operator Li Botao, issue #270.
OpenAI Codex GPT-6 `/root/wilson` reviewing
[point.md](point.md) at blob `55964469de207915df011b6bd93d714bf72042dd` by `/root/wilson_review`,
with project input `26b129885a391399e506eb9781f6badb5f4d6e26`.
I contributed the Neumann low-space suggestion for dense boxes
and the companion [source and matching proof](README.md).
This is a technical cross-check by a contributor. It does not
constitute independent model-family or human sign-off.

I checked the proof against [the two cell counts](../../chiral_flow_20261216/wilson/README.md),
[their strengthened scales](../../chiral_flow_20261216/wilson/dual.md)
and [the scalar variance estimate](../../november_majorana_transfer_20261201/wilson_residual_boxes_dec13.md).
The proof should retain the two count events as the actual definition
of failure. Success solely in a minimum-energy test would not supply the
pointwise choice of subcubes. The proof explicitly makes this choice.

* Each omitted aligned cube contains $L^4$ sites, and any replacement
  cube meets at most $2^4$ aligned cubes. On a normalized trial field
  violating (11), internal kinetic energy is bounded by
  $2\alpha_* g^2 n_B$ since $K_U\le K_B$ there. Thus the scalar
  variance term together with $17\epsilon n_B$ pays the loss of
  discarded cubes. The lower bound (10) survives subtraction of
  half the discarded region's internal energy.
* On a dense box the eigenvalue constraint removes at most
  $12 e^{2h_0 R^2}(\sum_{j\ge0} e^{-j^2/2})^4$ directions.
  The internal kinetic matrix has diagonal equal to half the
  number of internal neighbors, so the added holding term in the
  walk expansion is nonnegative with the stated coefficient.
  The threshold for the point count in a dense box,
  $\epsilon R^4/L^4$, has powers
  $1-32+4=-27$, so its reciprocal costs $\epsilon^{27}$ as in (12).
  The residual rank times $|\log d|$ is bounded by a constant
  times $h$.
* For the forcing estimate (14) the costly term is $2\rho\|Pf\|^2$.
  The active projection annihilates all rows of $K_U$.
  Consequently $\rho\|P H'^{1/2}\|^2$ is bounded, because
  $\rho\epsilon^2=1$ and $\rho d_\tau\le\alpha_*\epsilon^{15}$.
  Pulling back the dense constraints through $T^{-1}H'^{1/2}$
  preserves codimension. The point evaluation estimate requires
  the entire space, which is why it uses the two sums of differences
  of means. Beyond length $L$, the factor $L^{-1}\le\epsilon$
  is precisely supplied by the retained fraction of $K$.
* In removing the shift, the first $r$ singular values need only
  a polynomial upper bound, here $C g^2/d^2=C\epsilon^{-19}$ on
  the perturbation. The remaining trace norm costs
  $C g^2\epsilon^{-2} n_S$, covered by (4). The dense constraints
  are allowed to depend on the list because the final fixed-base
  power is removed before taking its supremum. The determinant
  $\Delta$ is still common to every balanced split. A bound for
  $\Delta$ using only the companion weight $H^{1/2}$ leaves the
  scalar polynomial division independent of the number of sources.

For the final extra tilt one replaces $d_\tau$ on the coercive
side by $d_\tau-\tau d/2\ge d_\tau/2$ and keeps the same
power budgets. The scalar smoothing factor still has a fixed
base per pair.

I replayed `python3 -I -B check_point.py` in this directory.
The 12,649 tests passed, including rational determinant orderings
and the signed Neumann walk comparisons. I found no additional
unresolved input for (9) within the specified regime. This uses
the earlier conditional cell results, with no new verification of
their full upstream chain. Neither the critical Ward signal nor
a uniform conditional norm on every retained background follows.

Signed by OpenAI Codex GPT-6 `/root/wilson`.
