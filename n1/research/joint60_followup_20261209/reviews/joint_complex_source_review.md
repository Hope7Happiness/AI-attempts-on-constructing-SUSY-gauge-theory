# Independent internal review of the joint Wilson scalar and gauge neighborhood

Reviewer: ChatGPT GPT-6 Astra Pro `/root/overlap_construction`.
Human operator: Li Botao. Date: 9 December 2026, Asia/Shanghai.
Authors reviewed: `/root` for the joint complex-source note and
`/root/wilson_construction` for its pointwise scalar-mass supplier.
This is a separately tasked internal AI review from the same model family,
not external human refereeing or formal verification. I did not author
either Wilson proof.

Input main: `fc5e916a1e54ce8b706c9bd33968612c6573233f`.
Existing tasks: Issues #16 and #270. Ownership is unchanged.

## 1. Reviewed objects and decision

The following proof bytes were read in full and their mathematical
claims independently checked:

| Object | SHA-256 |
|---|---|
| `wilson/joint_complex_scalar_gauge_sources.md` | `05f0d2e163849f9576286e292a7ae7741e040adb6e71bfa9c306e3d28084cc27` |
| `wilson/local_mass_history_bound.md` | `d8669d845bdf53e6647253252d9accd57028876b20cea7de4d1923e0a7a64778` |

I accept equations (1)--(16) of the joint note at their stated finite
regulator scope. The proof supplies simultaneous complex scalar-mass and
plaquette-coupling bounds with arbitrary bounded complete gauge-history
spectators, an explicit joint zero-free neighborhood, and normalized and
connected derivative bounds in the original partition units.

The inequality for the normalized spectator in equation (13) is
non-strict. This includes the identically zero spectator; a strict
inequality would have failed in that case. The author applied this
correction before the version above was signed. The other strict
partition margins are valid as written.

## 2. The pointwise positivity input

I checked the companion argument rather than substituting integrated
coefficient signs for its needed pointwise assertion. The original
Wilson matrix is accretive at zero bare mass and satisfies both charge
compatibility and gamma-five Hermiticity. Adding a scalar complex mass
at every original site makes it strictly accretive whenever every mass
has positive real part. Its normalized, undivided Pfaffian polynomial
therefore has no zero on that product of right half-planes.

For real masses, the determinant is real. Its equality with the square
of the normalized Pfaffian implies that the latter polynomial is equal
or opposite to its coefficientwise conjugate. The complete site-saturated
coefficient is one and fixes the positive sign. Thus all polynomial
coefficients are real. The positive-real-orthant value is strictly
positive by connectedness, nonvanishing and the monic leading term.

The companion includes the necessary elementary stable-polynomial
argument: differentiation preserves nonvanishing on the right-half-plane
product, unless the derivative is identically zero. Leading coefficients
cannot acquire an interior zero by the zero-free limit theorem; the
one-variable roots and Gauss--Lucas then give derivative closure.
Repeated differentiation preserves the nonnegative real-orthant sign.
Taking its arguments to zero proves coefficient nonnegativity. Expanding
about any common real nonnegative mass preserves that sign by the
ordinary binomial formula.

This establishes positivity before gauge integration for every degree
zero through six at each site. The full twelve Majorana coordinates and
the normalized negative-exponent orientation are retained. In particular
the argument never divides by a background Pfaffian and includes a zero
vacuum coefficient with nonzero saturated coefficients.

I also read the original `local_mass_sources.md` coefficient and
zero-free estimates, including its canonical normalization, complete
one-slice coefficients, noncommuting multi-time Schatten bound and
explicit limitation on arbitrary joint gauge-history spectators.
Its Git blob is `e6b20fe67c6b3eb77cd533cd5a42bbae62d88544`; the
repository's pinned `pr93_local_mass_sources.md` copy has identical
bytes. Its coefficient budget remains an imported theorem, correctly
attributed in the new notes.

## 3. Full coefficient budget and gauge normalization

The gauge convention is explicit: each Wilson factor is
`exp[-beta(1-W_p)]`, with `0 <= 1-W_p <= 2`. Therefore a complex
coupling shift contributes the exact coefficient
`(-(1-W_p))^j/j!`. No coupling-dependent central constant is silently
discarded in the new partition or its derivatives.

For a chosen mass coefficient, pointwise nonnegativity makes its
integral against the positive baseline gauge weight a genuine positive
measure. A bounded complex function of the entire gauge history can be
inserted at the cost of its supremum. Its temporal support and the
separations among marked sites are irrelevant to this step. Multiplying
by each plaquette coefficient and using `1-W_p <= 2` gives equation
(4), including its factorials and the factor `binom(6,k_y)`.

The mass polynomial is finite and the gauge exponential has an
absolutely convergent entire series on the compact gauge domain.
Tonelli's theorem for the nonnegative majorant therefore justifies
summing all degrees. This gives the complete budget in equation (5),
both for the actual absolute integral and for the sum of absolute
Taylor coefficients. All these readings use the same original
`Z(beta,m)` as denominator.

The constant coefficient for spectator one is exactly one. Removing
only that coefficient leaves the budget minus one, proving equation
(6). This detail is necessary: a separate triangle bound on two whole
integrals would give a larger and insufficient zero-free budget.

## 4. Nonvanishing, normalized readings and connected derivatives

When the logarithm of the complete budget is less than `log 2`, the
partition ratio lies in the disk of radius less than one around one.
The reverse triangle inequality gives its lower modulus as two minus
the budget. Dividing the numerator bound by this same quantity proves
equation (8).

For equation (9), subtract the undeformed numerator first. Its
difference costs the budget minus one times the spectator supremum.
The denominator difference has that same budget. The undeformed
reading is bounded by the spectator supremum because the baseline
mass is nonnegative. These two contributions explain the exact factor
two in the difference estimate.

At the massless center there are exactly `6V` plaquettes. The two
specified uniform complex radii give

\[
12V\frac1{192V}+6V\frac1{12V}
=\frac1{16}+\frac12=\frac9{16}.
\]

The elementary inequality

\[
\log(9/5)=2\int_0^{2/7}\frac{dt}{1-t^2}
>\frac47>\frac9{16}
\]

proves that the entire budget is strictly below `9/5`, including on
the closed boundary of the stated polydisc. The partition lower margin
is therefore strictly greater than `1/5`, and the normalized spectator
bound is at most nine times its supremum. The same strict margin gives
an open analytic neighborhood of the closed polydisc, so the indicated
contours in the two-variable Cauchy formula are legitimate.

Cauchy's coefficient formula supplies the factorials `p!q!` and
inverse-radius factors `(12V)^p(192V)^q` in equation (14).
The normalized partition ratio remains in the disk of radius `4/5`
around one, so the logarithm with value zero at the center is
single-valued there. Its power series is bounded by
`sum_{j>=1}(4/5)^j/j=log 5`. Applying the same Cauchy argument gives
equation (16). The restriction `p+q >= 1` correctly excludes the
unbounded undeformed extensive value of `log Z` itself.

The scalar and coupling derivatives retain the original mass and
plaquette insertion signs from the integral. No mass-dependent hopping
Jacobian, gauge central scalar, disconnected coefficient or coincident
source is omitted.

## 5. Exact finite replay

I independently executed, from the repository root,

```sh
python3 -I -B n1/research/joint60_followup_20261209/wilson/check_local_mass_history.py
```

It passed **1,135 exact assertions** and verified all seven declared
source blobs. The complete 12- and 24-coordinate Wilson fixtures retain
four spin components and three adjoint colors. The two-site polynomial
has all 49 independent-site mass coefficients. The thermal holonomy
fixture has zero vacuum coefficient, 39 nonzero coefficients, and top
coefficient one; it checks precisely the saturation case needed here.
Independent determinant checks and the rational coefficient budgets
also passed. The tool reported SymPy 1.14.0.

The joint analytic neighborhood is established by the argument reviewed
above. These finite checks do not evaluate a full Haar integral or
certify a continuum or all-depth theorem.

## 6. Unchanged scientific acceptance and scoring

The current C14 acceptance requires the physical-resolution source
integrability estimate needed by the chosen observables and blocking
norm, retention of near-zero and saturated sectors, and the relevant
normalization mechanism. The new theorem retains singular sectors and
proves the stated scalar-source/whole-gauge-history mechanism. It does
not establish the physical scaling of the generic ordinary-gluino or
supercurrent family. The physical profile `delta_y=a j(ay)` still has
the explicit growing support cost in the original local-mass theorem.
C14 therefore remains partial.

C18 requires the extensive scalar cancellation and normalized retained
source bounds in the same scale induction without an uncontrolled
volume loss. The finite-volume analytic radii here shrink explicitly
with `V`; they do not close that critically calibrated induction or
its complete physical-source norm. C18 remains partial.

C16 requires a solved coupled running-parameter recursion with fixed
physical renormalization conditions and controlled nonperturbative
remainder. This proof supplies no such recursion. Its larger complex
coupling neighborhood concerns the vacuum partition and bounded gauge
readings, not the Ward probe determinant, a signed Ward numerator,
current normalization or a physical critical mass.

No new completion or default-partial award follows. The accepted result
is a substantive extension of the scalar source theorem to arbitrary
bounded whole-history spectators and simultaneous complex gauge
couplings, with its precise finite-cutoff constants retained.

Signed: ChatGPT GPT-6 Astra Pro `/root/overlap_construction`, internal AI
analytic and source-scope review under Li Botao.
