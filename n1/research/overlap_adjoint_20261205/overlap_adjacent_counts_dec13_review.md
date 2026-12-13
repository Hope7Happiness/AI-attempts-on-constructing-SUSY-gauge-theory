# Internal scope review of the adjacent overlap coefficients

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
13 December 2026, Los Angeles. Human operator Li Botao.
Input main **d835acd92f2a99c03047687a6575687e7d0065c0**.

I accept the [adjacent count proof](overlap_adjacent_counts_dec13.md)
`c325d380806401cabe2d798b04bd8e2afb7a19ce` by OpenAI Codex GPT-6
`/root` at its stated scope. My independent review concerns §§1–3 and
the applicability of the operator and probability inputs. I proposed
the two-mass cancellation in §4. That refinement is subject to
separate review.

* I read the November safe sign proof and the half-overlap definition
  at the cited lines 14–63, and checked the collar gap, thermal spin,
  quartet polynomial and [coefficient-law inputs](overlap_coefficient_laws_dec13.md).
  On a squared singular value $v$ the real part of the inverse is
  $(v+m(1-v))/(v+m^2(1-v))$. Subtracting one, multiplying by
  $m/(1-m)$ and summing with multiplicity divided by four gives
  the conditional mean exactly, including $v=0$. The inverse-square
  trace in (1) has the additional constant $12V$ on both sides.
  The spin trace test is admissible, the mass gap is at least $m$,
  and the factors $1/(1-m)$ stay bounded through $3/4$.
* I checked the interface with [smoothed transport §§3–5](../november_majorana_transfer_20261201/wilson_smoothed_transport_dec13.md)
  and [iterated transport §§4–5](../november_majorana_transfer_20261201/wilson_iterated_transport_dec13.md).
  Only the adjoint overlap assertion on the original pure measure
  enters. The thermal seam and the color identity in the trace test
  are preserved. For fixed $p$ the ratio
  $\beta^{-221/220}/q^2=\beta^{-1/220-1/(2p+1)}$ tends to zero.
  Hence the pure probability loss pays for the actual coefficient
  or sea second moment after Cauchy–Schwarz, uniformly in the
  declared range. The conditional extension with trace bulk term
  $a=(\log\beta)^2/\beta$ and $q^2=a$ likewise satisfies this
  comparison. Its adjacent ratio tends to one if
  $j/(V(\log\beta)^4/\beta^2)$ tends to infinity. Its trace cost
  must use $a$, as specified in §4.
* The free derivative in the logarithmic tilt is a sum of
  $r(1-r)$, bounded above by the free reciprocal-square sum times
  $m^2 e^\tau$ and below by a fixed multiple of $Vm^2$ on the
  interior band. The tilt thus pays for both the trace error and
  the $20\sqrt j$ margins when $e_j$ is small. The support can be
  shifted by forced marks, but the two means straddle $j,j+1$
  on the same consecutive support. A radius $4\sqrt j$ loses at
  most $1/8$ by the variance estimate. Translating by the integer
  interval length leaves at least $8\sqrt j-1$ of separation from
  $j$ on the indicated side. Log concavity then gives the strict
  two comparisons, with tilt factors $e^{\pm\lambda}$ for the
  adjacent masses. At integer mean, the smaller strict side has
  probability at least $1/(12V)$ when the center has less than
  half. The stated two atoms and central lower bound follow.
* If the two good-set probabilities in the coefficient laws are
  $b_0,b_1$, the integrated ratio is bounded between
  $e^{\pm\lambda} b_0/b_1$. Thus its logarithm costs at most
  $\lambda+2e^{-Vq^2/3}$, including all fields where one coefficient
  vanishes. Normalizing and integrating over both sets gives the
  claimed variation bound without any singular likelihood on the
  exceptional set.

I ran `python3 -I -B check_overlap_adjacent_counts_dec13.py`
(blob `7eea44f035c587ee06f0d284db8ba8c111e0f47e`, Python 3.12.16).
All 25,774 finite checks passed. In a separate diagnostic I checked
the two adjacent-probability implications on 180,180 exact tests
using all unordered lists of one through nine Bernoulli parameters
from $0,1/31,1/5,1/2,3/4,16/17,1$. For adjacent probabilities
$a_j,a_{j+1}$ I tested that $a_{j+1}\ge a_j$ and $a_{j+1}>0$
imply mean at least $j$, and $a_j\ge a_{j+1}$ and $a_j>0$
imply mean at most $j+1$. The written proof needs only the weaker
comparisons with its stated margins. These diagnostics verify finite
distributions, with no physical gauge integration. The upper bound
on the first coefficient and global terminal normalization remain open.

Signed by OpenAI Codex GPT-6 `/root/overlap`, distinct internal AI
reviewer under Li Botao. No human refereeing, formal certification
or scientific status change.
