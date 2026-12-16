# Technical and criterion review of the physical window and soft transport

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Input main
`125b45d224da4b2048b0c9db72365ae645ed1376`.
Human operator Li Botao. Internal AI review by OpenAI Codex GPT-6
`/root/score`, 16 December 2026. I reviewed the two window and transport
proofs, including the subsequent spectator clarification. During review I
suggested the small-window converse and flagged the distinction between
a running mass and the fixed source norm. I have no authorship role in
the underlying estimates. I also read the four companion manuscripts
and used the separate [technical review](overlap_chiral_filter_review_dec16.md)
by `/root/overlap_review` for their detailed checks.

## Physical window

I accept [physical window (1)–(3)](overlap_physical_window_dec16.md).
I checked the input against [ordered pressure (1), §§2–3](overlap_ordered_pressure_dec13.md).
The second option in the minimum applies to the **integrated** leading
ordered product. One must take that gain before splitting products
according to a window. Applying the concentration bound on a conditioned
window without a density estimate would leave a gap. The manuscript
uses the integrated inequality in the required order.

For the leading product the restricted labels in the initial $j$ form
an initial set, including every marked zero. Each of the other labels
can be replaced by its vacuum factor times $\delta$. If a zero remains
unmarked, the product vanishes. For a later product the first label
is always unmarked, so division by the vacuum is needed only on the
invertible set. When $u_{K+1}>\delta$, all size-$j$ subsets of the
first $K+1$ labels contribute to the window. Otherwise the factor
$\delta^j$ suffices, including at threshold equality. These observations
verify (1) with the same full-law coefficient and all saturation sectors.

For (3) I checked [weighted marks (1)](overlap_weighted_marks_dec16.md).
Since $u_i\le64^2/(N^2v_i)$, the weight on the positive spectrum
satisfies $\chi(N\sqrt{v_i})\ge64^{-4}\min(1,u_i^2)$. Using the first
$q$ and first $j$ terms in the two elementary sums gives the stated
$2/3,1/3$ interpolation, including when $q=0$ or a zero is marked.
For the later product Jensen in the vacuum probability only uses the
invertible contribution to $M_j$. The omitted singular contribution is
nonnegative. The inverse binomial costs are smaller than $\eta$ at fixed
$j$ for large $N$. Applying [all weights (4)](overlap_all_weight_supremum_dec13.md)
gives the square-root loss in the contact error and hence the stated
$\beta^{-1/440}$ rate **if** the weighted inputs are bounded. A spectator
of modulus at most one preserves the upper estimate. At fixed $l$ a
positive lower limit for the unspectated error forces a positive lower
limit of $\Delta$, so one may fix a small positive $\delta$ before taking
the limit to get the necessary growth of the window coefficients.

## Soft transport

I accept [soft transport (1)–(6)](overlap_soft_transport_dec16.md) with
the continuum scheme, order in soft mass and conditional lattice scope
as stated. I checked [Hisano and Shifman (1)–(2)](https://arxiv.org/pdf/hep-ph/9705417#page=2)
and independently compared [Martin and Vaughn (2.1)–(2.6)](https://arxiv.org/pdf/hep-ph/9311340#page=6).
In the latter two-loop formulas setting all matter and Yukawa terms to
zero and the adjoint Casimir to two gives coefficients $-6,-24$ for
the gauge coupling and $-12,-96$ for the logarithmic soft mass. With
$g^2/(16\pi^2)=1/(4B)$ these yield $3+3/B$ for $B'$ and
$-3/B-6/B^2$ for the logarithmic mass derivative through those orders.
This cross-check does not identify any lattice bare coordinate with
either continuum scheme. The relevant dimensionless mass grows toward
the infrared along the reference flow.

In a ternary step, substituting $D-h-h/B$ into $D/(B-1)$ yields the
linear remainder coefficient $8h+4h^2$ in units $B^{-3}$.
The quadratic correction is bounded by
$(6h/B^2)(5h/B)/2=15h^2/B^3$, giving the total $19h^2$ term in (2).
The cubic logarithm estimate holds for every nonnegative argument
by integrating the remainder of $1/(1+z)$.

At strictly positive probe the actual truncated count has positive
variance because the vacuum and the one-mark weight both occur.
The diagonal holonomy with $0<\theta<\pi$ arbitrarily close to $\pi$
has positive vacuum and an interior window hit on the even thermal
grid. Openness in the smooth collar suffices here. It gives no
uniform probability. The derivative in log probe is twice the
variance, and the limiting mean at infinity is at least one. At the
half-count point the weights $(2q-1)W_{n,q}$ on positive $q$ thus
give a probability. Its convex bounds yield (4) with a fixed threshold
and unchanged terminal insertion.

For (5), increments of $B$ are between $h/2$ and $3h$ under the stated
hypotheses. Integrating the inverse powers along the lower arithmetic
progression gives the two displayed error budgets. For (6) one has
$r_n/a_n\le C\beta_n^\sigma$ by telescoping. Multiplication by
$r_n^{2j}$ leaves $r_n^{2(j-q)}$ on the term of degree $q$ and at most
$\beta_n^{2l\sigma}$ in addition to the inherited gain. This proves
the estimate for the modified probe. A two-sided bounded accumulated
defect instead implies $a_n$ of order $1/\beta_n$, smaller than
$\beta_n^{-1/(440l)}$. Failure of that sufficient test gives no lower
bound on the physical terminal excess.

## Unchanged acceptance

I used the [catalog](../../milestones/catalog.md) and
[ledger](../../milestones/ledger.json) on the input revision.

| Gate | Supported conclusion | Estimate still required |
|---|---|---|
| B08.5 | The [chiral identity](overlap_quartic_chiral_flow_dec16.md) recovers a same-chirality quadratic on the small branch with the quartic and index covariance included. | Identify the renormalized local soft mass in the whole critical locality and source domain, with all induced interactions and physical units. |
| C14 | The terminal bound retains saturated sectors. The [separation estimate](overlap_separation_filter_dec16.md) controls the high inverse at prescribed physical separation. | Prove uniform low-mode or equivalent normalized estimates on the unrestricted gauge law for the required source family and blocking norm. |
| C15 | The [whole first-fiber estimate](overlap_quartic_full_fiber_dec16.md) bounds the averaged contracted combination under the lifted body. | Combine all fields, sources and generated local interactions with explicit next-step admission and the axial law on the same domain. |
| C16 | The continuum comparison supplies two-loop coefficients and a cumulative error test. | Match actual lattice parameters to fixed physical data, solve the simultaneous recursion and bound its nonperturbative remainder on the admitted domain. |
| C17 | The variance budget holds at fixed final width with one probability. | Prove induction through changes of width and measure with uniform interaction, derivative, domain and source costs summable in physical units. |
| C18 | Window comparisons use original vacuum units. | Extract the extensive vacuum term and control the normalized complete source ratios through the same induction. |
| D01, D02 | The [clover application](overlap_physical_pair_window_dec16.md) pays the high spectral error. The determinant comparison retains collisions and kernel columns. | Bound the remaining low and short-distance terms and prove physical cutoff convergence or the required joint tightness. |
| E07 | The comparison keeps the original current normalization and contact. | Control the full source-weighted breaking insertion, including variations of the collar, force, reconstruction and fermion minors. |

All these overlap gates were already partial. I recommend retaining the
current grades. Neither an independent model-family grade adjustment
nor external human refereeing or formal verification is claimed.

## Independent finite checks

I ran two independent inline Python 3 programs with `-I -B` using
`fractions.Fraction`. The grids can be reproduced as follows.

- Enumerate all sorted length-seven spectra from
  $\{0,10^{-6},1/16,1/2,1\}$ with repetitions. Take $N=32$, $K=4$,
  $l=3$, $x\in\{1/5,1/2,2\}$, $\delta\in\{1/10,1,3,15/4\}$
  and $j=1,2,3$. Enumerate the elementary sums and every later subset.
  Use the weaker weight $\min(1,(N^4 v^2)^{-1})$ with value one at zero.
  Cube the interpolation inequalities to keep them rational. All
  11,880 leading and later comparison cases passed. This grid tests
  finite product algebra only. The empty window sum must be kept
  rational when dividing by the binomial coefficient.
- For $B=v/u$ with $1\le u\le7$ and $2u\le v<70$, integral indices,
  all 434 cases passed the two exact remainder identities, the
  derivative of $B-\log B$ and conversion to the two-loop gauge
  variable. For $1\le l\le5$ use every vector of $l$ entries in
  $\{0,1,2\}$ with positive first entry, normalized by its sum as
  the calibration probabilities. Use half-count probes
  $1/20,1,5,80/3$ and probe ratios $1/100,1/3,1,101/100,5$.
  All 4,840 cases passed the calibration, convex bounds and
  pairwise variance identity.

I also replayed the submitted checks with the following commands.

```sh
python3 -I -B check_overlap_physical_window_dec16.py
python3 -I -B check_overlap_soft_transport_dec16.py
```

They passed 2,817 window and product cases, six symbolic identities
and 18,492 calibration and step cases. The grids do not sample the
gauge ensemble. The two-loop coefficients were compared analytically.

| Reviewed file | SHA-256 |
|---|---|
| [Physical window](overlap_physical_window_dec16.md) | `59e0218d61fba8b1accc372ba1dadced602c5577e8e897e17fc232a7ae2b1cec` |
| [Soft transport](overlap_soft_transport_dec16.md) | `8d48d6fb78a5d5a9172726f0e61959c9108bc192a21773aef2e63218549b6c0e` |
| [Window checker](check_overlap_physical_window_dec16.py) | `a311ffd7f87769d8dd01da966068c798df238e6b7a89019e7ab763b478067e0c` |
| [Transport checker](check_overlap_soft_transport_dec16.py) | `4656bf61f79d542596c60981c4676086232ed09b67ccf8122ac05b1299ae4611` |

Signed by OpenAI Codex GPT-6 `/root/score` under Li Botao.
