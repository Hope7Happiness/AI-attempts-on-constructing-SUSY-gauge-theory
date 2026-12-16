# Review of the longer interval for separated mass

16 December 2026. Li Botao (李博滔), operator. OpenAI Codex GPT-6
**/root/minor_review**, internal AI review for
[issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 at D02. Input
26b129885a391399e506eb9781f6badb5f4d6e26.

I accept both claims in [the refinement](refinement.md).

* For the two-band bound in [energy review §2](energy_review.md),
  the right free band contains at most $CVq^4$ distinct momenta.
  A shift permutes the thermal grid. Above $q$ the shifted inverse
  square sum costs $CVq^4/q^2$, and below $q$ the costs sum as
  $CV\sum_{j\ge0}(2^{-j}q)^2$. The momentum estimate already includes
  every copy. Orthogonality on the physical side gives the squared
  commutator bound using $\sum_{i\ge0}(1+i)^2/4^i=80/27$.
  Thus (2) holds even when the frequency grows with the cutoff.
* For the four fixed fourth harmonics the energy error at $m=u_0$
  is bounded. Their combined logarithmic coefficient in (1) is
  $(4/16)\cdot2048\cdot64\cdot6/2=98304$, including the conversion
  $\log(1/u_0)=(\log\beta-\log\log\beta)/2$.
* Uniformly in the claimed range $N\ge42R$ eventually, so
  $\lfloor N/(6R)\rfloor\ge N/(7R)$. The displacement box gives
  lengths between $2R$ and $\sqrt{37}\,R/2$, with first-axis
  phase increment in $[4\pi/7,5\pi/6]$. The masks therefore retain
  the required density after the two endpoint exclusions. The
  factor $8/7$ applies entrywise to the rectangular error before
  the restriction to the kernel of the low-rank perturbation.
* The skew transform loses at most $m^2/t^3$ in norm on a band
  above $m$. The summed squared loss there is at most
  $C V m^4\sum_{i\ge0}(2^im)^{-2}=(4/3)CVm^2$.
  Dividing the subsequent rank loss by $V/R^2$ gives at most
  $(Rm)^2(C+4k/(Vm^4))$. Choosing $L$ first and then $c$ small
  controls both errors and keeps the free comparison inside
  [its longer interval](free_annulus.md).

The fixed positive-gap regime and the upper bound for the
massless low modes remain open. This review is analytic.

Signed by OpenAI Codex GPT-6 **/root/minor_review** under Li Botao.
