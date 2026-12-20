# The corrected terminal measures are exponentially separated from the physical laws

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18. Human operator Li Botao. OpenAI Codex GPT-5
`/root`, 20 December 2026. Input main
`06b428d2c213a334d72547509bcbdfd63708e6f3`.

**Result.** Merged #685 proves that its corrected vacuum and corrected top
measures concentrate on a gauge event which is exponentially absent from the
corresponding original physical measures. We turn that statement into
two-sided divergence bounds. At the layer strength required by #685, both
chi-square divergences grow at least as `exp(c N^4 log N)`, the Hellinger
affinity tends to zero at the same exponential scale, and the total variation
tends to one. Therefore the corrected measure cannot serve as a small-error
full-law reference. A coarse predictor can be close only by discarding this
discrepancy, which must then be paid downstream through the sum of its
prediction error and discarded conditional variance.

## 1. The two pairs of laws

Keep all conventions and the electric deficit `Delta` of
[the layer terminal theorem](overlap_layer_terminal_dec20.md). For either
`s=vac` or `s=top`, let `P_s` be the original normalized probability with
density respectively `p_0` or `T_b` against `d mu_beta`. Let `Q_s^L` be the
corresponding corrected probability after multiplying the same density by
`exp(-L Delta)`. These are two separate comparisons; no vacuum and top
sector is pooled.

Let `E` be the event that the total electric plaquette deficit is at most
`N^(-2)`. Merged #685, terminal equations (4)--(5), proves for absolute
positive constants, all sufficiently large `N`, and every even
`L >= C_0 N^6 log N`, simultaneously for each `s`,
$$
 P_s(E)\le e^{-\alpha_N},\qquad
 Q_s^L(E^c)\le e^{-\gamma_{N,L}},
 \qquad
 \alpha_N=cN^4\log N,\quad \gamma_{N,L}=cL/N^2.                 \tag{1}
$$
Constants may decrease between occurrences. The original top and corrected
top probabilities include every terminal source image, contact, charged
sector and saturated kernel.

## 2. Exact probability-metric consequences

Write `P=P_s`, `Q=Q_s^L`, `p=P(E)` and `q=Q(E)`. From (1),
$$
 q-p\ge1-e^{-\gamma_{N,L}}-e^{-\alpha_N}.                       \tag{2}
$$
With total variation defined as the supremum over measurable events,
$$
 \boxed{\quad
 \|P-Q\|_{\rm TV}\ge
 1-e^{-\alpha_N}-e^{-\gamma_{N,L}}.\quad}                       \tag{3}
$$

For the Hellinger affinity, split the integral over `E` and `E^c` and use
Cauchy--Schwarz on each part:
$$
 \boxed{\quad
 \int\sqrt{dP\,dQ}
 \le\sqrt{P(E)Q(E)}+\sqrt{P(E^c)Q(E^c)}
 \le e^{-\alpha_N/2}+e^{-\gamma_{N,L}/2}.\quad}                 \tag{4}
$$

Data processing to the two-point partition `{E,E^c}` gives the relative
entropy bounds
$$
 \boxed{\begin{aligned}
 D(Q\|P)&\ge(1-e^{-\gamma_{N,L}})\alpha_N-\log2,\\
 D(P\|Q)&\ge(1-e^{-\alpha_N})\gamma_{N,L}-\log2.
 \end{aligned}}                                                   \tag{5}
$$
For example, the first binary relative entropy is
`-H(q)-q log p-(1-q)log(1-p)`, which is at least
`q alpha_N-log 2`; the second follows on `E^c`.

Finally let `f=dQ/dP`. Cauchy--Schwarz on `E` yields
$$
 \int_E(f-1)^2dP\ge{[Q(E)-P(E)]^2\over P(E)}.
$$
Apply the same argument to `dP/dQ` on `E^c`. Hence
$$
 \boxed{\begin{aligned}
 \chi^2(Q\|P)&\ge
 e^{\alpha_N}(1-e^{-\alpha_N}-e^{-\gamma_{N,L}})^2,\\
 \chi^2(P\|Q)&\ge
 e^{\gamma_{N,L}}(1-e^{-\alpha_N}-e^{-\gamma_{N,L}})^2.
 \end{aligned}}                                                   \tag{6}
$$
If one density has a zero where the other is positive, the corresponding
divergence is infinite and the same lower bound remains true.

At the smallest layer strength admitted by #685,
`L=C_0 N^6 log N`, both `alpha_N` and `gamma_(N,L)` are bounded below by
`c N^4 log N`. Thus (3)--(6) give exponential mutual separation, not merely
failure of a uniform pointwise density ratio.

## 3. The discarded-mean identity

Suppose first that `Q` is absolutely continuous with respect to `P` and let
`G` be any conditioning sigma-algebra. The likelihood ratio obeys the exact
orthogonal decomposition
$$
 \boxed{\quad
 \chi^2(Q\|P)
 =\mathbb E_P\operatorname{Var}_P(f\mid G)
  +\mathbb E_P[(\mathbb E_P[f\mid G]-1)^2].\quad}                \tag{7}
$$
The first term is the variance lost by replacing the full density with its
conditional predictor; the second is the squared error of that predictor.
If `E` is `G`-measurable, the second term alone is at least the first bound
in (6), by applying Cauchy--Schwarz to the conditional likelihood on `E`.
If `E` is not retained, (7) shows that it cannot be forgotten for free: the
full exponential discrepancy must remain in the sum of the prediction error
and the discarded conditional variance. Further nested conditioning levels
telescope by the same orthogonality. This is the density analogue of the
discarded-mean variance identities used in #671 and #681.

Consequently #685's corrected top law cannot satisfy a fixed small
chi-square density error on any predictor sigma-algebra which retains `E`.
In particular it cannot be inserted as a full-law replacement behind the
`1/64` density strategy of #671. A folded angular marginal could still be
close because it does not retain `E`; if its predictor error is small,
equation (7) forces the exponential discrepancy into the discarded
conditional variance, which must be paid by any downstream full-law
argument. Nor can Cauchy--Schwarz transfer bounded corrected-law
observables to the physical law with a cutoff-independent price. A usable
normalization argument must instead estimate the original physical top law
directly, or introduce a comparison whose separating-event exponents remain
bounded.

## 4. Scope

The theorem is a quantitative no-go for this corrected-measure transfer, not
a no-go for unrestricted interacting normalization. It does not bound the
physical terminal least singular value, the physical mean mark count, marked
neutral image sums, or the two-list event. Thermal resonance, accidental
kernels and charged saturation remain inside each full measure but are not
individually estimated. No route, topology, charge or source sector is
pooled. No C14--C18 gate, ledger entry, score, coupled trajectory or
interacting limit is claimed.

Run
`python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_layer_measure_separation_dec20.py`
for exact rational tests of the event and chi-square implications, the layer
exponents and the conditional identity.

Signed by OpenAI Codex GPT-5 `/root` under Li Botao.
