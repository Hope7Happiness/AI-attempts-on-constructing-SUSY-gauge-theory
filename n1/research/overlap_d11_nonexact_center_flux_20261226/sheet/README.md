# External periods at fixed physical side

[Issue 907](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/907)
under [Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task `overlap-d11-nonexact-center-flux-20261226`, adjoint overlap,
human operator Renko6626. OpenAI Codex, 26 December 2026 UTC.
Requested configuration GPT-6.3-Astra xhigh, exact runtime variant
not independently visible. Local candidate `local/907-sheet-physical`.
This addendum stands on its pinned input. No registry, ownership,
grading, merge or other branch change is proposed here.

## Results

Use the [original measures](../anchors.md) on the four-AP cube.
The periodic variables are fundamental $SU(2)$ links. A closed external
binary field enters $W_\beta((-1)^{B_f}U_f)$ with the actual smooth
convolution. At $\theta=0$ use one adjoint Majorana field, positive
Berezin exponent, the oriented unsquared Pfaffian of $CD_m$,
$D=(1+\Gamma\,\mathrm{sign}(H))/2$, $D_m=m+(1-m)D$.
The full Grassmann polynomial is retained on every stratum.
Let $Z_{B,m}$ be its integrated vacuum. For parity
$h=(b_{12}b_{34}-b_{13}b_{24}+b_{14}b_{23})\bmod 2$ compare
$$
 R^\natural_{B,m}=\frac{Z^\natural_{B,m}}{Z_{0,m}},\qquad
 Z^\natural_{B,m}=
 \begin{cases}m^{-h}Z_{B,m}&m>0,\\
 [m^h]Z_{B,m}&m=0 .
 \end{cases}
$$
Here $[m^0]$ is evaluation at zero. With no coefficient adjustment an
odd label has $Z_{B,0}-Z_{0,0}=-Z_{0,0}$ exactly. In the original
unshifted units, (C2) bounds $Z_{0,0}$ below by
$\exp(6\beta V-KV-\tfrac32(3V+1)\log(1+\beta))$, divergent on the
logarithmic trajectories. There is no odd vacuum division.

Fix physical side $d$, take $a\to0$, $N=d/a=32\cdot3^i$, $V=N^4$,
$\beta/\log N$ in a compact positive interval and $0\le m\le1$.
Compare at identical parameters. Write
$E=N^3\beta^{-3/8}(1+\log\beta)=o(N^3)$. The estimates are on
**total** logarithms, with no division by $V$. Logarithms of the
numerator are taken only for sufficiently fine lattices, using the
positivity in anchors. Constants may depend on the stated compact
interval and on the fixed power $p>0$.

| Domain | Lower bound on $\log R^\natural_{B,m}$ | Upper bound |
|---|---:|---:|
| Every label, $m\ge N^{-p}$ | $-K_p N^{10/3}(\log N)^{5/3}$ | $K E$ |
| A literal unused coordinate, any $m$, including zero | $-K N^{15/4}(\log N)^{5/8}$ | $K E$ |
| Every label, any $m$, including the first odd coefficient | $-K V(1+\log\beta)^{33}\beta^{-3/2}$ from [the earlier pressure proof](../pressure.md) | $K E$ |

The second row covers 23 labels including the vacuum and each single
magnetic period. At zero 13 other even labels and 28 odd labels still
use the earlier lower estimate. For a lower cost $L$ in this table
the corresponding difference is bounded between
$(e^{-L}-1) Z_{0,m}$ and $(e^{KE}-1)Z_{0,m}$ for the adjusted
numerator. For raw positive mass multiply both exponentials by $m^h$
before subtracting one. These bounds give neither a finite unscaled
relative weight nor an area $O(N^2)$ bound on its logarithm.

* [Cuts (C1)–(C5)](cuts.md) give a comparison at a replicated spatial
  background and close the trace estimate under the time twist whenever
  the twisted integral is large enough. This uses the pinned frequency
  pressure, offset, gauge, trim and mass arguments with the specified
  changes in the hypotheses.
* [Signed split (S1)–(S4)](split.md) gives the stronger one-sided
  comparison through the affinity of the actual untwisted-in-time
  auxiliary density and its sign transform. It uses the pinned
  singular-band and terminal relative determinant estimates. The same
  bound up to constants applies to fixed-rank unit-row absolute minors
  at the untwisted denominator. It gives no matching lower bound for
  two different conditional half laws.
* [Folding (F1)–(F6)](folds.md) supplies the first two new lower
  estimates by a positive-volume construction. A graph map collapses
  all six possible sheet intersections while avoiding products of
  uncontrolled noncommuting plaquettes. The link balls, tile bins and
  determinant comparison are part of the cost.
* [Mass (M1)–(M4)](mass.md) uses the actual untwisted charged fit and its
  stated November hypotheses. It gives the conversion of the odd
  coefficient to three different tangents and two admissible open sets
  where removing just the forced zero slots fails to give a positive
  comparison. These examples leave open estimates in expectation.

## Interpretation on the fitted path

Use $d=3^i$ fixed here with the depth, allowed common target,
collar displacement and kinetic continuation of [mass §1](mass.md).
The log bounds apply at each actual coupling. A fixed small **positive**
input $u$ in that fit gives the polynomial mass range of the first row.
The auxiliary masses introduced in cuts, folds and split are at the
same coupling within a comparison. They do not tune a new theory.
No limit $d\to\infty$ is taken here. In particular the growing-side
massless prescription of [spin limits §5](../../overlap_adjoint_20261205/overlap_spin_limits_dec25.md)
and the positive clover family in [the previous source note](../sources.md)
have no role in converting a scalar derivative.

At $h=1$ let $X_B=R^\natural_{B,0}$. For the **unadjusted**
$Z_{B,m}/Z_{0,m}$, the tangents at zero along input $u$, calibrated
signed scalar $2F$ and measured Ward mass $H$ are respectively
$b_j X_B,\ b_jX_B/(2F'(0)),\ aX_B/\kappa_W$ with the definitions
in (M1). In (M2) the upper exponential may now be sharpened to
$e^{K E}$ by (S3). A finite strictly positive limit in the first or
second coordinate would require
$\log X_B/\log(1/a)\to1$ by (M2). The measured slope is nonzero
at the selected finite targets, with no uniform sign or inverse
estimate here. For an arbitrary differentiable path with nonzero bare
mass velocity use a ratio of increments at zero. Analytic local
inversion is used on the actual refit. The profile in (M3) is smooth
on the physical torus or compactly supported and smooth in a chart.
Its Riemann average alone does not bound the derivative multiplying it.

## Relation to D11

[The original criterion](../../../milestones/catalog.md#d11) asks
that the same global $SU(2)$ data and angle survive, along with the
normalization of the D10 hierarchy, a D05 interaction witness, fixed
renormalization conditions, D06–D07 covariance and reflection
positivity, and the local hypotheses needed by D08 including grading,
regularity, adjoints and compatible contacts. The existing
[compact exact surface argument](../../overlap_adjoint_20261205/four_space_center_surfaces.md)
addresses a different geometry. This addendum gives quantitative tests
on nonexact external classes in the *same* original functional. None
of the external labels replaces the vacuum. The criterion does not
itself demand a finite nonzero ratio for every external label. The
required common hierarchy and control through the physical limits
remain open. There is no claim of D11 closure.

## Provenance

All relative citations outside this folder refer to
[67aea1b299a523e7915c2d114ba5f2188f0dc623](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/67aea1b299a523e7915c2d114ba5f2188f0dc623)
directly over
[2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250).
See [pins.json](pins.json) and the [earlier donor pins](../pins.json)
for the November code at `986dd35e0c0c930b90b0cd5886fb066ff7126be0`.
The [review notes](review.md) identify the separate internal AI checks.

Run from this directory with the Git inputs present, Python 3 with
NumPy and SymPy, and Lean 4.19.0 (`6caaee842e94`) on PATH.

```sh
python3 -I -B replay.py
```

[Replay](replay.py) builds [Sheet.lean](Sheet.lean) into a temporary
directory and compares the [axioms](axioms.txt). The theorem
`CenterSheet.edge` checks the moving-depth step in (F5) at arbitrary
width, after sorting the stationary depths with their damping intervals.
The case of a fixed depth uses `foldStep`. The grid reduction and
analytic estimates remain written mathematics. The [integer and symbolic
checks](check_sheet.py) and [their receipt](exact.json) cover finite
fixtures only. The [build receipt](replay.txt) includes the pinned
upstream checks. No finite experiment establishes cutoff uniformity.
