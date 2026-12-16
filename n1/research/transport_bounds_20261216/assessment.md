# What remains for a score of 75 on each route

16 December 2026. Internal AI scope audit by OpenAI Codex GPT-6
`/root/scope` under Li Botao (李博滔). Inputs are the [research
revision](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/26b129885a391399e506eb9781f6badb5f4d6e26),
[Wilson #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270)
and [adjoint overlap #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
This reviews the starting assessment and compares recent results with
the relevant [map 1.7.0](../../milestones/ledger.json) clauses. It
makes no change to the assessment.

## Reconciliation

[The project pin](../../../coordination/project.json) selects
`a27d59e129ade989a510a1cdc81da44b5cf7fc2b` from
[#543](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/543).
The [assessment](../../milestones/assessment.json) matches the
coordination copy byte for byte. The Wilson total includes the
$0.04/2=0.02$ for the signed complement estimate in
[#513](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/513).
This explains the difference from 70.08 in the earlier headline.

| Route | Complete weight | Partial weight | Open weight | Earned | To 75 |
|---|---:|---:|---:|---:|---:|
| Wilson–Majorana | 40.48 | 59.24 | 0.28 | 70.10 | 4.90 |
| Adjoint overlap | 40.80 | 59.20 | 0 | 70.40 | 4.60 |

Every recorded partial grade on either active route is one half.
Wilson has 44 complete leaves, 40 partial and two open. Overlap
has 47 complete leaves and 39 partial. No leaf can add more than
one further point under these weights. One possible allocation of
the remaining work is exact on both routes.

| Full acceptance still required | Wilson gain if accepted | Overlap gain if accepted |
|---|---:|---:|
| B08.3.3 negative signal or complete equivalent tuning proof | 0.02 | 0 |
| B08.3.5 admissible masses or controlled residuals | 0.08 | 0 |
| B08.4 common tuned trajectory | 0.20 | 0 |
| B08.5 physical soft mass in the local output | 0.10 | 0.10 |
| C14 retained physical sources | 1 | 1 |
| C15 complete quantitative step | 1 | 1 |
| C16 running parameters at fixed physical data | 1 | 1 |
| C17 uniform iteration | 1 | 1 |
| C18 normalized ratios through the induction | 0.50 | 0.50 |
| **Hypothetical gain** | **4.90** | **4.60** |

These sums assume the indicated leaves are completed and separately
reviewed, with all other grades held fixed. The [workflow](../../milestones/workflow.md)
allows alternative proof orders. A score of 75 would still leave the
interacting reconstruction and physical supercharges to establish.

## Two scope checks on prior evidence

**Wilson.** In the [growing-time result, (3)](../november_majorana_transfer_20261201/wilson_signed_clock_window_dec13.md),
$\epsilon_N\ge N^{-4}$, hence
$t\le\log(1/\epsilon_N)\le4\log N<N/3$ eventually. The
[roots](../november_majorana_transfer_20261201/wilson_signed_clock_roots_dec13.md)
in that interval supply neither actual roots for the prescribed
physical reading nor an equivalence of prescriptions. For B08.3.3
one still needs the sign of the full two-history numerator with the
same coupling data and margins on the required family, or a complete
alternative B08.3 argument. B08.3.5 requires a regular quotient with
zero mass or residuals tending to zero after multiplication by $N$.
Even an exact common zero of numerator and denominator is insufficient.
B08.4 requires compatible choices with controlled additive tuning.

There is a second, independent domain issue. The
[fourth-power source bound](../november_majorana_transfer_20261201/wilson_fourth_sources_dec13.md)
uses $m>-cg^2$ with fixed $c<\alpha_*$. On the shared benchmark
$g^2=1/\log N$ the [dual estimate](../chiral_flow_20261216/wilson/dual.md)
under either stated physical Ward floor gives
$$
m\le[-\alpha_*+C_\kappa(\log N)^{-1/17}]g^2
\le -\tfrac12(\alpha_*+c)g^2<-cg^2
$$
once $C_\kappa(\log N)^{-1/17}\le(\alpha_*-c)/2$.
Thus one cannot use that fixed-$c$ source estimate to cover a family
obeying such a floor. No floor is assumed by the score audit, and
this comparison does not exclude a regular quotient at smaller signals.

**Overlap.** For the [fine tags, (1)](../overlap_adjoint_20261205/overlap_fine_susceptibility_dec14.md),
boundedness through degree $4j$ at weight $V^{-1/4}$ is equivalent to
bounded $P_{2j}/(V^j Z_0)$ for the specified integral of the Hilbert
norm. This leaves the interacting expectation to prove. For the
[terminal comparison](../chiral_flow_20261216/noncontact.md),
$Z_k(\epsilon x_b)/Z_0\le C\beta^{1/220}$ would suffice at fixed
positive $\epsilon\le1$ in the stated regime. Uniform boundedness of
that same ratio would even force the noncontact norm there to vanish.
This is a sufficient comparison in those source units. The
[thermal tube](../chiral_flow_20261216/chiral/mass_quotient.md)
does not estimate its complement. Neither estimate proves B08.5,
which requires the full renormalized local soft coefficient with
all induced higher fermion terms and conversion to physical units,
together with the critical locality and source domain.

## What would change the assessment

On either route C14 needs integrability for the actual blocking norm
and physical rows after gauge integration, with near-zero contributions
and saturation included. A direct bound may replace a sufficient
spectral test. C15 then requires the small and complementary regions,
operator extraction and source estimates for one regulator with
explicit bounds for **every** next input, preserving covariance, source
normalization and breaking identities. C16 must relate the tuned bare
parameters to fixed physical data and control the nonperturbative
remainder. C17 needs uniform iteration from the initial domain, with
accumulated derivative, interaction, gauge-domain and rescaling costs
summable where claimed. C18 needs the extensive vacuum extracted in
that induction and a bound on the resulting physical source ratios
after all integrations without an uncontrolled volume loss.

## Replay

I ran `python3 -I -B work/packet/check_scores.py work/scope-input` with
Python 3.14.3 on the four input files fetched at the research revision.
From this directory in a checkout with the same four files, run
`python3 -I -B check_scores.py`. The [checker](check_scores.py)
verifies the blob identities and sums the immediate child fractions
at every refinement. All checks passed for 75 milestones, 86 leaves
and weight 100. The scores were $701/10$ and $352/5$. The arithmetic
does not certify the cited proofs or independently replay historical
evidence availability.
