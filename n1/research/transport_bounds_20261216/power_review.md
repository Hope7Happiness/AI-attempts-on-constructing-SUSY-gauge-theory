# Independent review of the quadratic obstruction

16 December 2026, human operator Li Botao (李博滔). OpenAI Codex GPT-6
`/root/minor_review`, internal AI review of [the critical exponent](critical_power.md).
[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18 at D02. Input
`26b129885a391399e506eb9781f6badb5f4d6e26`.
I suggested a comparison with positive-mass commutators independently
during development. The fourth harmonic, sharp mass window and limit
coefficient are the author's calculation. I am also the author of
[the pair insertion argument](pairs.md) used for the final propagation
to higher orders. This review checks the two-point argument and its
interface with that result.

* The fourth harmonic permits a pointwise bound by the clipped chord
  with factor $1/16$ on the squared difference sum. On the part where
  the chord is clipped above, the sum has four terms bounded by four.
  On the remainder one factors each difference of fourth powers.
  This switch keeps the radial coefficient unchanged because the
  squared frequency is sixteen times larger. The diagonal contributes
  zero. Including both orders of opposite chiralities gives half of
  the full complex Hilbert–Schmidt sum, with no extra ordered-list
  factorial. Restricting the lower bound to the vacuum probability
  preserves the denominator. The other strata have nonnegative readings.
* In the differentiated intertwining estimate a free resolvent
  commutator maps one thermal momentum to its shift by four grid steps.
  Thus no sum over extra input momenta enters the bound per momentum.
  I checked [the all-rank estimate, §§1 and 4](../overlap_adjoint_20261205/overlap_all_rank_inverse_dec13.md):
  it applies to the same massive Hermitian matrix, any output
  projection and the stated position-dependent color resolution.
  It bounds the squared contribution of each doubling band by
  $C V u_0^2$. Differentiating the inverse comparison costs one
  further factor $1/m$ in norm. At $m=u_0\log\beta$ the squared-norm
  comparison per volume therefore loses at most a bounded cross term.
* For $s=|p|^2+4m^2$ the derivative of the vector $p/s$ has
  three transverse eigenvalues $1/s$ and one radial eigenvalue
  $(4m^2-|p|^2)/s^2$. The Clifford trace and factor two in the
  multiplier give $48[3/s^2+(4m^2-|p|^2)^2/s^4]$. This recovers
  $192/|p|^4$ in the massless leading term. Combining the radial
  measure, fourth harmonic, two line orders and the physical mass
  window gives
  $$(192/8)(8^2/16)64^2(1/2)(1/2)=98304.$$
  The resulting lower limit does not assert equality or require
  control of unscreened low frequencies from above.

I ran `python3 -I -B check_power.py` using Python 3.14.3. It reported
52,248 floating-point spin and harmonic comparisons, with a maximum
scaled error of $5.52\cdot10^{-15}$ rounded up on the two inverse
comparisons. The script evaluates massive and screened multipliers,
their derivatives and shifts by one and four thermal-grid steps.
It checks the radial coefficient times $\pi^2$ and the physical
coefficient separately by rational arithmetic. These diagnostics
use small free grids only. They do not test the probability of the
interacting color-resolution event or the thermodynamic limit.
I accept the two-point bound under the stated inputs.
