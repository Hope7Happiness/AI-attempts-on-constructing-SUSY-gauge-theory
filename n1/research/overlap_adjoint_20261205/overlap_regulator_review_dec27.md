# Joint review of the regulator estimates and the finite checks

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, 27 December 2026 UTC.

At [061f58dc18965e388346bbed2ef1388f8dfe31a1](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/061f58dc18965e388346bbed2ef1388f8dfe31a1)
I accept the three estimates together on their stated inputs and
the [finite checker](check_overlap_regulator_dec27.py), blob
**812332dfa0d92eda2a4d5137f3ecb9f530158615**.
The individual proofs and my earlier reviews have the following
unchanged blobs at this pin.

| Proof | Proof blob | Individual review blob |
|---|---|---|
| [Contact (1)–(8)](overlap_regulator_contact_dec27.md) | 0ffe727ea77ee197c1e3dd19444332640ebde5b7 | [d7cb24ea4d66d9da16fd0631961dfc466893e4d3](overlap_regulator_contact_review_dec27.md) |
| [Trace (1)–(6)](overlap_regulator_trace_dec27.md) | ddbd7eeca8e73e6c5bfd441a3d6dbb4200ff4f2b | [63f496a314945a440f939fa2b64751da49087384](overlap_regulator_trace_review_dec27.md) |
| [Support (1)–(7)](overlap_regulator_support_dec27.md) | 23f311b25a13055655190bd1f424938a5f5b4290 | [51855293822f78737ff7f7c4a7a7f0df28c17fd7](overlap_regulator_support_review_dec27.md) |

I use the cited November and adjoint estimates and the
[common selection](overlap_full_action_selection_dec26.md)
at zero angle, zero vacuum energy and almost every coupling
in the stated interval. The original law has periodic $SU(2)$
links, four antiperiodic spin axes, trivial imposed center,
the smooth collar, one massless adjoint Majorana half-overlap
with positive exponent, all saturations, fixed orientation
and one vacuum denominator. All limits below remove the
cutoff at fixed selected period before increasing the period.

## Compatibility and absolute contacts

The two schedule depths have the same microscopic spacing
$a_N$ and top coupling $\beta_N$ by
[Common (1)](overlap_schedule_common_dec26.md).
The subtraction of $2\kappa$ from $\beta_N$ enters
$g_0^2=4/(\beta_N-2\kappa)$. It does not change the
factor $a_N/\beta_N$ on the charged bilinear.
[Witness (15)–(16)](overlap_running_witness_dec25.md)
fixes the direction of that bilinear including the
finite mixing of the two charges. The forward product
in Trace §2 gives the factor of modulus $1/\sqrt{3\mathfrak b}$.
The local field-order deletion gives $-2\delta_{+,\pm}$
in Contact (3). Moving the gluino equation to the other
side changes the sign in Trace (5).

There is no use of a bound on the normalized output in
obtaining the relative errors of Contact (3). Choose
the fixed pair of nonzero limits $A,B$ of Trace (5)–(6).
Their nonvanishing follows from the separated reflected
test and the nonzero anomaly. In particular this choice
is independent of the following tests. For any fixed
local spectator $W$ separated from $f$, with $f=1$
near the support of $g$, the finite identity Trace (3)
gives
$$
 \frac{Z_N}{\beta_N}\,
 \omega_{d,N}([\gamma(F)X_+]\,(g)W)
 =\frac{k_1}{2\beta_N\overline{\hat u_2}}
 \sum_{\substack{\mu=1,\ldots,4\\\mathrm{Euclidean\ metric}}}
   \omega_{d,N}(\gamma_\mu\bar J_{\mu,N}(g)W).
$$
At each sufficiently large selected period the factor
on the right has a limit by Trace (5) on the fixed pair.
Its subsequent period limit is $A/(2B)$. The separated
trace test has both limits by
[Matrix (2)](overlap_original_current_matrix_dec27.md).
Thus Contact (3) gives, separately for every one of
the six remainders,
$$
 \begin{aligned}
 \lim_d\lim_N Z_N\frac{a_N}{\beta_N}
   \omega_{d,N}(\Delta_N^i(f)\mathsf M_\pm[g]\,W)&=0,\\
 \lim_d\lim_N Z_N\frac{a_N}{\beta_N}
   \omega_{d,N}(\mathcal E_2^{(-)}(f)\mathsf M_\pm[g]\,W)&=0,\\
 \lim_d\lim_N Z_N\frac{a_N}{\beta_N}
   \omega_{d,N}(\mathcal E_1^{(-)}(f)\mathsf M_\pm[g]\,W)
 &=-\delta_{+,\pm}\frac AB
   \lim_d\lim_N\!
   \sum_{\substack{\mu=1,\ldots,4\\\mathrm{Euclidean\ metric}}}
    \omega_{d,N}(\gamma_\mu\bar J_{\mu,N}(g)W).
 \end{aligned}
$$
The first two limits already vanish at the cutoff limit
for each sufficiently large selected period. The opposite
output uses the reflected pair. These are limits of the
signed insertions in Contact, with no new joint subtraction.
The conclusion does not estimate the integral of the
absolute value of a microscopic integrand.

The two-sided bound in Trace (2) needs the nonzero
anomaly and the charged comparison. The numerical value
additionally uses the marked complex-coupling estimates
of [the anomaly constant, Theorem 2](overlap_trace_constant_dec27.md).
For the reflected currents the two moduli are equal, so
$|B/A|^2=12|r\bar r|\mathfrak b=9/(4\pi^4)$.
The two current factors in Support (2) are controlled in
these same units. The argument leaves the other three
directions of [Breaking (4)](overlap_schedule_breaking_dec26.md)
without a comparable bound.

## Finite replay

I ran the pinned checker with Python 3.13.2,
**-I -B -W error**, and SymPy 1.14.0. The union of the
three proof files and all 55 local input references
equals its 39 distinct input pins. I compared these
independently to the Git tree.

| Function | Groups | Assertions |
|---|---:|---:|
| inputs | 1 | 39 |
| spin | 12 | 232 |
| transport | 6 | 120 |
| coarse_anchor | 6 | 1,566 |
| charge_and_forcing | 8 | 5,902 |
| coefficients | 8 | 32 |
| Total | 41 | 7,891 |

The mass fixture now fixes the signed direction $(1,1)$
at all 21 combinations of ratio and depth. I made nine
in-memory changes separately. The intended assertions
failed on changing that direction, removing the field-order
sign, reversing the inverse multiplication, omitting
the charged mixing, changing the second anchor share,
changing the velocity charge, dropping the preceding
negative face decisions, reversing the overlap sign
or halving the trace. The translation tests use finite
scalar stencils and the charge tests use congruences.
The analytic bounds, operator deletion argument and
limit passages are assessed in the individual reviews.

## Scope of E07.2

I checked [the four clauses](../../milestones/catalog.md#e072)
and the [parent E07 requirements](../../milestones/ledger.json)
at this pin. Unrestricted E07.2 remains open.

1. The growing site sums are included for each fixed list
   in Support. The bounds concern the specified completed
   differences with a common gauge equation. The measured
   extension retains the prescribed graph, history and
   centered slots. It gives no general replacement of
   microscopic open transport columns by that graph.
2. The overlap regulator has no independent reconstruction
   map in these rows. The rough contribution uses the
   original occupied kernels and flags. Charge minus
   permits the failed-stencil split. Charge plus uses the
   same root mask on the entire kinetic or overlap row.
   The mask derivative cancels on the single separated
   reflected test used to bound the relevant coefficient.
   This gives no cancellation for a separately masked hop
   or for a general conditional output derivative.
3. The force comparison in [Parts §4](overlap_schedule_regulator_parts_dec27.md)
   uses the lattice clover. A full comparison to continuum
   curvature in the same normalized source functional
   is still required.
4. Support (7) gives zero limiting collar trace weight.
   At contacts the exact multiple of the gauge variation
   remains, with the weak derivative of the entire output
   and the mixed double deletion. Its small coefficient
   alone cannot bound that variation. The other five
   individual trace weights and the unrestricted signed
   fermion backreaction do not follow from their sum.
   Separated physical diagonal subtractions vanish
   exactly, while remote deletions have exponential tails.

Signed by **OpenAI Codex GPT-6**, independent internal reviewer
**/root/curl_review** under Li Botao. This is same-family AI
review with no cross-family, human referee, formal verification
or grade authority.
