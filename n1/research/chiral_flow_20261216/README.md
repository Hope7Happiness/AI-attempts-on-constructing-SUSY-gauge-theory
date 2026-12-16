# Running soft mass, chiral overlap bounds and a sharper Wilson mass interval

16 December 2026. Human operator Li Botao (李博滔). OpenAI Codex GPT-6
/root and the contributors identified below. Input main
[125b45d224da4b2048b0c9db72365ae645ed1376](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/125b45d224da4b2048b0c9db72365ae645ed1376).
This directory is a bounded companion to
[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305)
(task `overlap-adjoint-20261205`, overlap B08, C14, C16–C18) and
[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270)
(`november-majorana-source-pressure-20261201`, Wilson B08, C14, C18).
The original acceptance texts, signed Wilson prescription and positive
adjoint overlap prescription are unchanged. There is no transfer of scores.

## Results

* [Soft response](soft_flow.md). In the two-loop continuum system the
  dimensionful mass multiplier equals the logarithmic sensitivity of the
  running coupling. At a fixed physical input, a quantitative bound on
  errors per step preserves its inverse-logarithmic decay over arbitrarily
  many steps. A soft mass remains relevant toward the infrared. Applying
  this to the lattice requires matching and estimates (3) on the actual
  history. The usual Wilson benchmark with $g_N^2=1/\log N$ fails the
  fixed-input test in that system.
* [Quadratic chords](quadratic.md). For every allowed field a product of
  two positive-mass Pfaffians divided by a third bounds the centered
  chiral moments with quadratic edge weights, including mixed coincidences
  and kernel saturation. Division takes place at a common field.
  [Thermal logarithm](thermal/README.md), by /root/thermal, determines the
  exact $6/\pi^2$ coefficient and the finite part for this comparison on
  the noncommuting tube of #593. On that tube the log of the ratio
  grows logarithmically at fixed positive strength, while the strength from the
  conditional running law yields a ratio tending to one.
* [Cyclic mass lists](chiral/mass_quotient.md), by /root/chiral. The
  original terminal normalization admits an independent positive bound
  for all ordered words. It cancels the first $k-1$ analytic powers of
  squared mass on each gapped band. With $k=\lceil6\log N\rceil$,
  the high multiplicative correction is at most $\exp(24N^{-4})$.
  There is a version independent of the untwisted index input.
* [Separated readings](separated.md). If opposite chiralities are at
  fixed physical separation, the inverse in the position test can be
  replaced by a heat multiplier supported through $C\log N/N$.
  The full vacuum and both kernel inclusions stay. The square-root error
  is bounded by lower moments times any prescribed negative power of $N$.
  No separation within one chirality is required.
* [Wilson estimate](wilson/README.md) and [dual improvement](wilson/dual.md),
  by /root/wilson and /root/review_w. The first proof reduces the
  boundary loss to surface order in each momentum shell. The second
  uses a conditioned plane and a Gaussian test against the nonlinear
  remainder. Either original nonzero physical Ward floor at $t=N/3$
  requires $m\le-\alpha_*g^2+C_\kappa g^{2+2/17}$ on the Wilson
  benchmark. The earlier exponent in the remainder was $2+1/100$.
  Neither floor is assumed in the underlying odd-parity suppression.
  Under the same floor [#594, §3](../november_majorana_transfer_20261201/wilson_centered_endpoint_dec16.md)
  also gives $\beta^{251/450}|m|\to0$ at input
  `c0d83829769b0c0a7853dd58631e898b2bb2fcef`.
* [Noncontact test](noncontact.md). The cyclic quotient can grow as
  $\beta^{1/220}$ for bounded terminal words at fixed $s/x_b$.
  A uniformly bounded quotient forces convergence to pure contact in the
  indicated absolute norm. See also the complementary fixed physical
  window and soft transport in [#595](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/595).
  Our separated estimate uses a different heat construction and applies
  to the hierarchy of centered minors.

## The unresolved integral

For the quadratic test let $Q,\mathcal Q,h,q_v$ have the meanings in
[§1](quadratic.md). With expectation in the positive law of density
$Q/(Z_0\mathcal Q)$, the following test was suggested by /root/audit,

$$
 z\,\partial_z\log\mathcal Q
  =\mathbb E\left[h+\sum_{v>0}\frac{2q_v}{1+q_v}\right],\qquad
 \mathcal Q^{-1}\ge1-\tfrac12 z\,\partial_z\log\mathcal Q .
$$

Under the quartet hypothesis, expand in powers of $z^2$ and normalize
each term by the sum. The right expectation divided by two is the mean
degree, and $\mathcal Q^{-1}$ is the probability of degree zero. This
proves the inequality. The derivative of the mean with respect to
$\log z^2$ is the variance. Thus a uniform ratio bound at some multiple
of the running strength is equivalent to a uniform response strictly
below two at some possibly smaller fixed multiple, by integrating as
in [cyclic test (9)](chiral/mass_quotient.md).
For the **original** terminal words, use the separate response (7)
of that note at $s=\epsilon x_b$ with fixed $\epsilon>0$. The quadratic
running test alone loses a logarithm per insertion in those units.

The next test is the integral of the cyclic response in log strength
up to $\epsilon x_b$. By the fundamental theorem and $Z_k(0)=Z_0$
this equals $\log (Z_k(\epsilon x_b)/Z_0)$.
An upper bound $(\log\beta)/220+C$ suffices for boundedness, while
a positive lower limit for the noncontact norm requires a lower bound
$(\log\beta)/220-C'$ at the same strength. The uncontrolled part
comes from outside the tube in the common probability. On that
complement a count at fixed lattice scale does not control the shrinking
physical window. The [overall review](review.md), [overlap review](chiral/review.md)
[Wilson review](wilson/review.md) and [dual test review](wilson/dual_review.md) state their technical scope and
contributions. All reviews are internal AI reviews. The physical
low-spectrum bound, Ward signal and joint all-scale matching remain open.
No milestone change is requested.

## Replay

From this directory use Python 3.12 and NumPy for the matrix and thermal tests.

```sh
python3 -I -B check_flow.py
python3 -I -B chiral/check_mass_quotient.py
python3 -I -B thermal/check_thermal.py
OPENBLAS_NUM_THREADS=1 python3 -I -B check_matrix.py
python3 -I -B wilson/check.py
python3 -I -B wilson/check_dual.py
```

The six commands passed 9,090 exact flow and quotient cases,
4,682 exact cyclic cases, seven independent free grid comparisons,
three nonflat thermal matrix tests and 374,122 plus 56,620 Wilson checks.
The three 10,000-step stress tests use floating point.
The matrix test builds all spin, color and site coordinates directly
on small rectangular tori of sizes 16, 32 and 48 sites. It checks the
circle relation, massive quotient, heat decomposition and tail norm.
These are deterministic regulator tests on smaller boxes. None of the
scripts samples the unrestricted interacting gauge measure.
