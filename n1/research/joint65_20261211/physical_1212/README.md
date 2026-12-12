# Physical sources, local products and the supercharge vacuum test

12 December 2026. Li Botao (李博滔), human operator. GPT-6 /root,
/root/charges and /root/currents, AI derivations and separate technical
reviews. GPT-5.6 Luna /root/independent, independent AI scope review.
The reviews identify their own authors and inputs. No human referee
or formal verification is claimed.

- [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) november-majorana-source-pressure-20261201
  and [#16](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/16) E07-wilson cover the Wilson–Majorana work.
- [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) overlap-adjoint-20261205 covers adjoint overlap.
- The proof input is [b269cb3](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/b269cb361075db617fe1ebf15dbb9d66de2fc45b).
  Integration includes [#448](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/448)
  at [90585da](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/90585da1b32bb7880faf5bd5d03f0cbdc0f5133a).
  The original thermal seam, spin signs and different Majorana exponents
  are preserved. The results below distinguish the interacting finite
  laws from the scaling windows that yield free limits.

## Interacting source integrals

Start with [the common criterion](signed_radius.md). For the strong
ordinary source norm allowing arbitrary measurable row directions, a
degree-independent exponential bound is equivalent to a probability
estimate under an explicit positive comparison. It clips each singular
value once per skew pair. A Wilson test must measure both the Pfaffian
sign and the least singular value. In the two signed bands the ratio
of this comparison integral to the original Wilson partition lies in
\[
 [1,\ 1+8e^{-\gamma\ell^4/4}].
\]
This holds even with all singular pairs clipped at the indicated
constant times $1/\beta$. The proof keeps the original signed
denominator. It gives simultaneous collapse of all nonempty ordinary
row norms when $a\beta\to0$ in these bands.

| Question | Proof and restriction |
|---|---|
| What distance does an odd Wilson insertion pay? | [Two groups](wilson_band.md) retain exponential decay without a separate bad-set term or a Wick factorial. [Many groups](odd_sets.md) pay the sum of their odd radii. [Optimal matching](matching.md) retains the minimum total pairing distance in the collapsed support metric, at a logarithmic cost per pair for $\log(2+k)=o(\beta)$. The spatial summation in the many-group corollary has an explicit combinatorial cost. |
| Where can a separated massless overlap signal come from? | [The band estimate](band.md) keeps the undivided residual minors, including every kernel. For two ordinary rows at a fixed gap, the smooth spectral tail decays exponentially in physical width, uniformly in spacing and volume. For the scaled supercurrent pair, a squared logarithm in that width beats every fixed power. |
| How much of the terminal operator must be controlled? | [The fine spectral comparison](terminal.md) uses the original $D$ on $\lvert D\rvert\le\Lambda/b$. [The occupation test](occupation.md) includes exact saturated volumes and reduces the integral to a bounded trace or successive two-row readings. At full bandwidth $c^r F(\nu)^2=c_b^r\det(D+(bc_b)^{-1}Q_b^*Q_b)$, including singular strata. |
| Can a very small mode have a small effect? | [The profile bounds](profile.md) keep both chiral projections of each nonzero quartet. Equation (6) controls the relative cost of omitting any collection with bounded cumulative projected size. All true zero modes retain their projected volume. |
| Can the estimate be stated independently of terminal rank? | [The smooth comparison](radius.md) changes only a fixed physical interval. The unrestricted all-degree bound is equivalent to a positive probability of no low quartet under that comparison, with possible adjustment of the fixed width. Its mass has spatial decay to every algebraic order on the corresponding physical length. |

The negative tiled Wilson extension requires $\sqrt\beta\le L\le2\sqrt\beta$,
$N/L$ even and a fixed $b<b_{\rm pole}$ in the mass condition
$m\ge-b/\beta$. The general period version uses the earlier small
constant. Neither reaches an identified interacting critical mass.
On overlap the strict uniform margin in the occupation test and the
good probability in the stronger all-degree test remain open.

### Why pressure and local identities alone cannot close the overlap estimate

[The sector comparison](pressure.md) preserves the complete massless
vacuum gauge measure, every normalized one-link conditional, the
specified bulk pressure bounds and the form of the differential
Ward equations. The connected reading of four gluinos at two fixed
distinct terminal sites increases by at least $N$, even at every
prescribed coarse field. The comparison reweights the two index
sectors of magnitude four. This establishes a limitation of those
inputs. The original product of plaquette weights was **not** modified
in any statement about the physical regulator. A proof must also
control relative sector weights or use stronger information.

## Coincident insertions and four real charges

[Products](products.md) construct local lattice counterterms for
jets and repeated vertices, with the same coefficients across boxes
and spectators. The [extension](currents/extension.md) fixes one
scheme across overlapping diagonals. The [marked breaking](currents/lattice.md)
controls individual constituents on the jointly selected fast weak
sequence, and §5 treats Wilson at its running ultraviolet observation
length. The [Ward calculation](currents/ward.md) includes equations
of motion and the [vacuum pair contact](currents/pair.md). The latter
is scheme dependent. The conserved Wilson pair of #448 is compatible
away from contact and is not substituted into this hierarchy.

The [running comparison](running.md) distinguishes unrestricted Wilson
slots in its ultraviolet window from the filtered overlap list. The
latter permits at most three unfiltered gluinos of a common Weyl
chirality and caps additional clovers beyond the first two in the
inner limit. [Reconstruction](reconstruction.md) includes internal
collisions on each side of the reflection plane.

Given the positivity, locality, spectrum and conserved current inputs
specified in [the charge proof](charges/README.md), the reflected
vacuum test $t^6 C_\xi(t)\to0$ controls strong charge convergence.
The local stress and translation contacts are additional hypotheses
for the algebra. In the joint free limits the two values of
$C_\xi(t)$ are $9\|\xi\|^2/(\pi^4 t^7)$ and
$18\|\xi\|^2/(\pi^4 t^7)$ in Wilson and overlap conventions.
The overlap unit-component mixed coefficient remains four.
Both original transformations fix the matched probe and give two
on it. This is a physical transformation comparison. It does not
identify the finite-spacing measures.

## Independent review and remaining acceptance

- Wilson [signed bands](reviews/wilson.md), [matching and radii](reviews/matching.md),
  [joint sign test](reviews/signed_radius.md).
- Overlap [band and terminal](reviews/band.md), [occupation](reviews/occupation.md),
  [profiles](reviews/profile.md), [smooth comparison](reviews/radius.md), [pressure obstruction](reviews/pressure.md).
- [Products and reconstruction](charges/review_products.md),
  [marked calculations](reviews/marked.md), [charge normalization](reviews/charge_review.md),
  [D and F scope](reviews/DF.md), [E scope](reviews/E.md).

See the [existing gate audit](../reviews/both75_remaining_gates_20261212.md).
The Wilson physical negative-side tuning and admissible mass selection
remain open. Both regulators need the local renormalized mass output,
physical source estimates, next-step admission and normalized
all-depth running on a common calibrated trajectory. No gate,
criterion or grade changes here.

## Finite verification

Run each command from this directory. The replay used Python 3.12.16
and SymPy 1.14.0. Counts exclude repeated reviews.

| Command | Passed |
|---|---:|
| `python3 -I -B check_wilson_band.py` | 2,816 |
| `python3 -I -B check_tree.py` | 28,381 |
| `python3 -I -B check_signed_radius.py` | 11,960 |
| `python3 -I -B check_band.py` | 4,909 |
| `python3 -I -B check_terminal.py` | 13,356 |
| `python3 -I -B check_occupation.py` | 9,765 |
| `python3 -I -B check_profile.py` | 1,182 |
| `python3 -I -B check_radius.py` | 30,156 |
| `python3 -I -B check_products.py` | 6,227 |
| `python3 -I -B currents/check_contacts.py` | 688 |
| `python3 -I -B charges/check.py` | 185 |
| **Total** | **109,625** |

The programs check finite identities and examples. The analytic bounds
and their limitations are stated in the linked proofs.
