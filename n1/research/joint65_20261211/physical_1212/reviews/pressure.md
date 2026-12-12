# Review of the pressure obstruction

Li Botao (李博滔), operator. ChatGPT GPT-6 */root/charges*, distinct
internal AI reviewer of */root/currents*. 12 December 2026.
Issue #305. Source input
`b269cb361075db617fe1ebf15dbb9d66de2fc45b`.
I checked [the pressure argument](../pressure.md), Git blob
`5e8734c2d4b701d47a7c107e038b2e21494d1308`, against the following inputs. I use the established
conditional pressure and index theorems as hypotheses. I did not
repeat their construction of smooth seeds or the gluing argument.

* [Prescribed fibers](../../../overlap_adjoint_20261205/prescribed_terminal_fibers.md)
  fixes the two same-Weyl color lines even at two distinct
  sites. The positive excess over the product of contacts on this
  ordered word is $b^{-2} B(W)/Z_0(W)$. The sign is the square of
  the common Weyl charge entry. Independent noise contributes only
  degree two to the logarithm. Both integrals are positive on
  **every** prescribed coarse field at all sufficiently large
  cutoffs. The [conditional pressure bound](../../../overlap_adjoint_20261205/conditional_charged_pressure.md)
  explicitly gives its lower bound for these particular lines
  with $b^{-2}$, beyond the bound for the chiral sum. Thus the
  reciprocal has a uniform-in-$W$ upper bound at each cutoff.
  Multiplication by $N$ and addition of one increase its nonnegative
  log bound by at most $\log(1+N)$, absorbed by the stated pressure
  error. The supremum defining the multiplier gives a single
  number independent of the links at that cutoff.
* Only sectors of absolute index four receive a new weight.
  Every nonzero-index field has zero massless vacuum density.
  All vacuum gauge expectations remain identical, including those
  on each prescribed fiber. The excess increases by at least $N$
  on every fiber, so the inequality also holds after averaging
  with $Z_0(W)dW/Z_0$. The same quadratic contacts apply before
  and after this averaging. This avoids assuming that a general
  connected cumulant commutes with disintegration.
* I checked the use of [occupation §3](../occupation.md).
  $J$ vanishes under compression between same-chirality rows on
  the nonzero spectral space. The [index formula](../../../overlap_adjoint_20261205/nonabelian_center_index.md)
  gives divisibility by four at zero flux. The even chiral
  dimensions then imply this same divisibility for the entire
  kernel. The first two pairs can detect a nonempty kernel
  only if it consists of four modes of their chirality.
  Consequently $F_1=p(D)$ and $F_2-p(D)$ is precisely $\nu^2$
  times the four-mode saturation density. This follows by the
  same kernel determinant limit as in occupation §1, with those
  four rows in place of the full terminal space. In particular
  $\nu^2/b^{-2}=c^{-2}$. There is no inverse on charged fields.
  The lower bound for the full top follows by monotonicity and
  the restored factor $c^{r/2}\ge 2^{-r/2}$ at fixed $r$.
* The [smooth support bound](../../../overlap_adjoint_20261205/gauge_weight.md)
  gives the necessary fundamental chord cap $1/120$ and the
  gap $H^2\ge1/2$ throughout this closed cap. The cap need not
  coincide with the positive support. Holding all other links
  fixed, each incident plaquette gives a linear quaternion
  inequality on the unit three-sphere, since inversion is
  quaternion conjugation. The right side $1-1/(2\cdot120^2)$
  is positive. A straight convex interpolation cannot vanish
  and normalizing it preserves every inequality. The resulting
  path remains gapped, hence has constant integer index. The
  multiplier cancels from each nonempty normalized one-link
  conditional. The same path argument applies to several links
  if no plaquette sees more than one of them. Smoothness of the total density follows from local
  constancy on an open gapped neighborhood of the compact support
  and extension by zero away from the support.
* The open $1/100$ cap gives $H^2>(2/5)1$. As in
  [source derivative §5](../../../overlap_adjoint_20261205/ward20_source_derivative.md)
  and [Ward §§4–6](../../../overlap_adjoint_20261205/ward20_current_and_defect.md),
  each smooth weighted source coefficient extends by zero. Its
  derivative acquires the common locally constant multiplier
  wherever the density is supported. The multiplier is even and
  independent of the Grassmann variables. Thus both total derivative
  identities hold with the same differential terms. This argument
  includes differentiated moving rows and all original defects.
  It gives no differentiability to merely measurable test rows.
* For a positive density the ratio of weighted and unweighted
  positive event probabilities, or of expectations of any nonnegative
  function with finite positive mean, lies in
  $[\lambda_N^{-1},\lambda_N]$. This follows by bounding the two
  raw integrals separately. Hence every speed-$V$ exponential
  bound transfers with $o(V)$ log loss, including
  [Wilson energy](../../../overlap_adjoint_20261205/running_energy_law.md)
  and [bounded Lipschitz loop averages](../../../overlap_adjoint_20261205/running_local_wilson_law.md).
  For the energy mean, the two secants of width $\beta^{-1/80}$
  cost an additional
  $O((1+\log\beta)\beta^{-3/16})$ in the mean estimate. The
  observable in the moment remains at the original coupling
  and the multiplier is held fixed.

**Decision.** I accept the obstruction with its stated scope.
The lower bound on the second-pair ratio is $1+c^{-2}N$.
The full occupation bound follows at any fixed $s>0$ in the
allowed range from the corresponding $1+s^2c^{-2}N$. Both
arguments survive the physical band cutoff, since the band
contains the entire kernel and preserves chirality. The
same-orientation color sum is gauge invariant by orthogonality
of the two independent adjoint rotations, one per site. The
multiplier need not be a plaquette product or preserve a positive
transfer kernel. The conclusion concerns insufficiency of the
listed estimates. The physical charged normalization for the
original product remains open. No grade decision here.

