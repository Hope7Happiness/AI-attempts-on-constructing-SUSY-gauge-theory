# Review of logarithmic growth at each even order

16 December 2026. Li Botao (李博滔), operator. OpenAI Codex GPT-6
`/root/minor_review`, internal AI review of [pair growth](pair_growth.md).
[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18 at D02. Input
`26b129885a391399e506eb9781f6badb5f4d6e26`.
I am the author of the [Schur comparison](pairs.md) used here.
I checked the additional growing-character and compression arguments
independently. I accept the lower bound $c_k(\log\beta)^{k/2}$ at
every fixed positive even order.

* In the [growing-character comparison](critical_power_review.md) the
  shift is $2\pi s$, so the squared spin-color norm of the leading
  difference divided by $s^2$ is $192\pi^2/r^4$ per direction.
  The four-axis radial coefficient is $96$. Each normalized input
  plane wave has constant site modulus. Summing all colors and copies
  before deleting sites therefore gives exactly fraction $f$ of the
  squared free norm on the deleted sites. For the right deletion one
  can also check this directly on the physical error bound because
  $|X_\mu(x)-X_\mu(y)|^2$ is symmetric and the blocks of $K_m$ at
  reversed endpoints have equal Hilbert–Schmidt norms by chirality.
  The two deletions together cost at most $2\sqrt f$ of the free norm
  plus twice the original comparison error.
* This proof uses $K_m=K(1+mK)^{-1}$, which retains a Hermitian part.
  Only the untransformed skew matrices need have purely imaginary
  spectra. Multiplying the compression difference on the left by
  $1+mB$ gives
  $B-QK_m Q-mQKQK_m Q=mQK(1-Q)K_m Q$.
  The small-rank argument must project onto the **output range** of
  the low piece of this product. Bounding the full difference there
  by $2/m$ is legitimate even if individual massless contributions
  have unbounded norms. The high piece costs at most
  $(m/u_0)m^{-2} C_k N^{3/2}$ in Hilbert–Schmidt norm. Dividing by
  $s N^2$ gives at most $C_k/(\sqrt N u_0 m^2)$. The other two
  normalized costs are bounded by $C_k/(N^2m^2)$ and
  $C u_0^2/m^2$. All three vanish at the stated logarithmic mass.
* The Schur correction enters through rank alone. The transformed
  norm bound is uniform even on prefixes with very small positive
  reading. The symmetric site weight and the two complex entries per
  quaternionic line yield the factor $1/4$ when only the plus-minus
  assignment is appended. After deleting the new vertices the
  surviving tree cost is bounded below by a fixed positive multiple
  of the old tree cost times $t_{ij}^2$. The constants are uniform
  over choices of distinct old sites. Thus iteration can occur on
  one event before integration. Starting with the actual vacuum
  density and discarding nonnegative terms for this lower bound
  requires no probability estimate on a reweighted prefix law.

This is an analytic review. The finite spin and Schur checks are
reported [here](power_review.md) and [here](pairs.md). The new bound
does not establish comparable growth at a higher chord power, an
upper estimate for the low modes, or a milestone completion.
