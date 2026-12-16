# Review of the positive-average charge criterion

Li Botao (李博滔), operator. OpenAI Codex GPT-6 /root.
16 December 2026. Internal review for
[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) and
[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Input [#597](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/597)
8f2aedb329ce6c829ef812f7db3e3de8fb8064ac and integration main
cb7d6c68d83ecc5e92b9ce64de56eda02922084f. F02 and F10.

I checked [the equivalence](gate.md) with the same weights for
every profile. Its necessity is stronger than exclusion of any
particular sequence of radii. The following steps are important.

* For the Wilson test the two half-time factors at the marks supply
  the missing unit in the exponent of the transfer multiplier.
  The spatial norm on the fundamental cube agrees at identified
  faces. Hence the Poisson multiplier there is periodic continuous
  even though its derivatives need not agree. Its uniform
  trigonometric approximation recovers the reading at positive time.
  The discarded Fourier aliases in a smeared **charge** have a
  different origin. For exponent $L+4$ their absolute sum costs at
  most $C b^{3-L-4}\sum_{\ell\ne0}|\ell|_\infty^{-L-4}$, sufficient
  for every stated rate. There is no uniformity assertion as the
  spacing tends to zero.
* For $i\le j$, multiplying the cross term bound by the two weights
  cancels $D_j$ exactly. Summing over lags gives
  $2\sum_{n\ge0}2^{-3n}=16/7$. Increasing the integer exponent
  in (1) preserves divergence since the denominator decreases.
  At frequencies $z>1$ the constant one in $D_j$ absorbs the tail.
  In the continuum the use of the temporal reading alone here
  depends on the forward cone.
* The Baire argument can use all shell tests because the admissible
  time tests span the supported space, and subtraction of two
  plateaus produces an arbitrary real spatial test on the shell.
  Four differences on the resulting open rectangle isolate the
  bilinear term. The resulting derivative loss is finite and
  independent of the sequence index. The Fourier weights cost
  $4l-2(2l+3)=-6$ in dimension four. Taking a **pointwise** dual
  norm via (5) before modulating the translated bump is what
  permits the frequency-dependent choice of center.
* A spatial point perpendicular to $p$ removes the phase at every
  real radius at once. For the high bins the loss in the heaviest
  interval is at most $1+2^j y/\delta$, and the derivative loss
  is at most $C(1+2^j y)^r$. After squaring and removing
  $(1+2^j y)^{2r+4}$ this leaves a summable dyadic tail. Low bins
  use a single bump and nonnegative weights. In particular an
  atom at $y=0$ cannot evade the bound by changing the selected
  radii. The final Cauchy inequality uses the whole escaping
  unit mass. This argument would fail with signed weights.
* In the curl example the trace of the positive energy projection
  is two. The time component of the curl squares to $|p|^2$ in
  the adjoint pairing. The changes $q=tp$, $v=tM$ therefore
  supply powers $-3,-1,-2$ from the two measures and the
  multiplier, respectively. This verifies the critical logarithm.
  It tests the vacuum statement only.

For the domain consequence the local word sees a constant spatial
profile on the entire time cone for **each** radius before averaging.
The weights sum to one. After telescoping products, the larger
intervals are replaced first, so only the previously smaller
supports contribute to the error product. A divergent positive
series permits the required intervals even when their lengths
grow very rapidly. The conclusion about products needs the
energy and contact hypotheses cited there. I find no defect in the
equivalence or the conditional use. The interacting infrared
series and local hypotheses remain unverified.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
