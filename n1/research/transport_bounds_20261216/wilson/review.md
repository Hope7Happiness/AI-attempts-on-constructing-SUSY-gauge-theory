# Review of the signed Wilson interval, source estimates and extra tilt

16 December 2026. Li Botao, human operator. Internal AI reviewer OpenAI
Codex GPT-6 `/root/wilson_review` for the [proof by /root/wilson](README.md)
at Git blob `8314fd03ce72e8798f90ec03964a687ad25e4123`.
Input main `26b129885a391399e506eb9781f6badb5f4d6e26`,
[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
Wilson–Majorana C14 and C18 with B08. I contributed the separate
[point estimate](point.md). This review covers the main proof
and the implication of (9) used in its §6. Review of (9) itself
is attributed separately.

## Verdict and checks

I accept the interval and quantitative claims at their stated scope.
This is an analytic scope review using the cited prior box and
comparison results. I did not re-prove the entire Gaussian construction.
It is internal AI work, with no human refereeing or formal verification.

* **Inputs.** I checked the hypotheses of the [dual argument](../../chiral_flow_20261216/wilson/dual.md)
  with its [first estimate §5](../../chiral_flow_20261216/wilson/README.md),
  [moving exclusion §§2–3](../../november_majorana_transfer_20261201/wilson_moving_exclusion_dec15.md)
  and [return bound §3](../../november_majorana_transfer_20261201/wilson_residual_inverse_dec13.md).
  With $g=\epsilon^{17/2}$, $d=\epsilon^{18}$ and $R$ of order
  $\epsilon^{-8}$, the box saving exponent per site is a constant
  times $\epsilon^5$. The larger restoration cost per site
  $g\epsilon^{-1}=\epsilon^{15/2}$ can still be absorbed. Even
  the smallest box leaves an exponent of order $\epsilon^{-27}$,
  greater than the order $\epsilon^{-17}$ of $\log N$.
  The log variation on internal links uses the two-sided compression
  of the inverse. It does not require the larger one-sided price.
  At $b=0$ the form still leaves a positive reserve and increasing
  $m$ to zero preserves it. The winding bound is unnecessary.
  The same conditional proof works for every real spin sign because
  the local phases are removed within each contractible box.
* **Signs.** The donor [Gap.lean, lines 20–78](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L20-L78)
  at blob `db71bd3e8cf38dc64154e75552717e434acbc64d` gives
  $D_0=1+H_0$ and the positive kinetic form in the present convention.
  The forward tilt contributes $(1-\gamma_\mu)/2$ and the reverse
  contributes $-(1+\gamma_\mu)/2$ at first order, giving
  $-\gamma_\mu$. The Hessian and finite-difference losses on a
  putative small singular vector are $O(g^3)$.
  The margin left by the increased tilt is
  $m+h_0-\tau(b+d/2)=(1-\tau)b+(1-\tau/2)d\ge d_\tau/2$.
  The two extra relative errors have orders
  $g^3/d=\epsilon^{15/2}$ and $\rho g^4/d=\epsilon^{14}$.
  The resolvent expansion around $B$ has the stated multiplication
  order even when $T$ is nonnormal. For the negative exponent the
  ordered two-row contraction is $(C M_z)^{-1}$, while the empty
  Pfaffian ratio has the sign factor $(-1)^{6N^4}=1$.
* **Exterior powers.** For either weight, writing $A$ and $R_0$
  as in (7), the weighted inverse at $z$ is the inverse of
  $A^{-1}-zh_0R_0$. This gives $U^{-1}A$ and the original
  determinant divisor. In (2) the squared modulus of the vacuum
  contributes $|\Delta|$ and the square root of the determinant
  bound contributes only one $Q$. In (8) two copies of the linear
  term in the paired product exactly account for the trace term
  of the determinant. Thus discarding degrees zero and one in
  the latter upper bound is valid, including by continuity when
  the unshifted matrix is singular.
* **Matching.** Every undirected pairing occurs $2^h$ times in
  the oriented determinant sum. The shortest-path inequalities
  impose $\inf_{X_i}\psi-\sup_{Y_j}\psi\ge c_{ii}+v_i-v_j$
  even for overlapping supports. Only the diagonal sum is needed.
  Smoothing changes this sum by at most $2h/g$ before multiplying
  by the tilt, which costs a fixed base per pair. The divisor
  bound for $\Delta f$ uses $|\Delta|^{1/2}$ from the vacuum,
  so a single application of [disk division (2)](../../november_majorana_transfer_20261201/wilson_defect_exterior_dec13.md)
  suffices without a power proportional to the degree.
* **History.** [Physical row (21)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/f8a66b7bac4860f046683220c4a23f2fb3bf5db2/n1/research/cliff40_20261126/15/b08_numerator_conditioning/sources/reflected_mass_full_sources.md)
  gives the squared norm $a/R_j^4$. Multiplication by the square
  root of the level rank gives $\sqrt{12}\,a\ell^2/R_j^6$.
  [History (1)–(6)](../../stage45_interface_20261124/sources/complete_history_transport.md)
  gives normalized positive auxiliary gauge kernels and all
  cross-level noise factors. At fixed resolution the mean
  contributions vanish. Growing rank bounds for the mean do
  not by themselves bound the full contact exponential.
* **Boundary.** The [two Ward products](../../november_majorana_transfer_20261201/wilson_curvature_endpoint_dec16.md)
  have two independent integrations. A unit time difference
  does not reduce the indicated lower separation below $t-2$.
  The increased tilt therefore excludes both fixed floors even at
  $b=0$. For the local insertion result, expanding before gauge
  integration uses the same fieldwise majorant for every term.
  The nonconstant series costs $A_N(e^B-1)\le1/2$ on the stated
  ball. For site-local even monomials the zero-length internal
  joins leave paths between external endpoints and cycles.
  The triangle inequality preserves the matching bound.
  The total coefficient budget rules out inferring an extensive
  constant mass perturbation from this ball.

I ran `python3 -I -B check.py` here with Python 3.14.3, obtaining
18,512 finite checks. The fixtures include singular saturations,
balanced splits, assignment duals and a skew Gram test. They are
finite diagnostics. The original critical signed integral and a
Ward root with the required normalization are still open. The
proved interval cannot supply a fixed nonzero physical signal at
the benchmark time. No change of grade is supported here.

Signed by OpenAI Codex GPT-6 `/root/wilson_review` under Li Botao.
