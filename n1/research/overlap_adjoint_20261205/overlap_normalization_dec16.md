# What the unrestricted overlap estimates now control

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, C14, C17 and C18. Human operator Li Botao.
OpenAI Codex GPT-6 /root, integration and separate checks of
reviewer contributions, 16 December 2026. Technical input main
**26b129885a391399e506eb9781f6badb5f4d6e26**. Integration includes
[#597](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/597)
at **3d23a366f34eac3184cc85e265d646f73ff45ebd**.

## The remaining estimate

Keep the full thermal adjoint half overlap with the positive Majorana
exponent and original smooth gauge collar, periodic links and spatial
spin, antiperiodic time, $N=32c$, $c=3^i\ge3$, $V=N^4$ and
$\beta/\log N$ in a compact positive interval. The
[November half normalization](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
gives a unitary $2D-1$ as a product of two involutions.
The index, orientation and auxiliary division come from the
adjoint construction. No Weyl determinant or alternate vacuum is used.

At terminal width $c$ let $Z_c$ denote the integral of the physical
top coefficient divided by its contact coefficient as in
[terminal prediction §1](overlap_terminal_prediction_dec16.md).
Let $Z_0$ be the original massless vacuum integral. The goal at
fixed physical resolution is $\sup_N Z_c/Z_0<\infty$.
The following table separates information on this exact integral
from estimates on positive upper bounds.

| Quantity | Result | What still needs a proof |
|---|---|---|
| [Actual response](overlap_terminal_prediction_dec16.md#4-an-unconditional-quadratic-test-at-one-reduced-strength) | A fixed reduced strength with mean mark count uniformly below one is equivalent to the goal. Formula (7) gives the optimal endpoint cost for a nonnegative polynomial of the specified degree. | A strict margin for the mean under the corresponding interacting law |
| [Variance across widths](overlap_variance_layers_dec16.md) | A single power of the density ratio suffices on common conditioning data. A uniform strict margin for the explicit coefficient in §3 is equivalent to the goal at fixed resolution. | The strict margin, and for iteration the fluctuations of newly conditioned means |
| [Clipped pressure](overlap_reflected_pressure_dec16.md) and [transfer](overlap_reflected_transfer_dec16.md) | All real masses simultaneously cost at most $C_p V\beta^{-53/50}$ in log moment. The translated trace gain is $\beta^{-3/50}$. | The log allowance is extensive. A cyclic mass ratio of order at most $\beta^{3/50}$ at fixed relative strength would suffice. |
| [Two ordered lists](overlap_ordered_vacancy_dec16.md) | One positive event at fixed strength controls the full ordered bound, including the joint fine sources at positive calibration. The large-rank error in (7) is in original vacuum units. | The first few factors and the probability of more than $\lfloor N^3/4\rfloor$ hits of the physical window |
| [Charged sectors](overlap_neutral_patches_dec16.md) | At $\beta=3\log N/\pi^2$ a strictly positive power is gained per unit charge against a sum of neutral marked determinants. | Neutral determinants with their image multiplicities, including the charge-zero term |

The [concurrent response calculation](../transport_bounds_20261216/terminal.md)
uses $L_r=4d(r)$ in the notation of terminal prediction (6).
The two threshold statements agree. Taking $l$ quartets, the earlier
polynomial rescaling would give $d r^{-2l}/(1-d)$ for the excess.
The endpoint estimate replaces this by
$d\max\{r^{-2}/(1-d),r^{-2l}/(l-d)\}$, no larger for $0<r\le1$.
The strength used to *measure* the mean is allowed to differ from one.
A sequence of strengths tending to zero alone gives no such inference.

A bounded cyclic ratio at fixed relative strength forces contact
error at most $C_l\beta^{-3/100}$ in the specified all-weight norm.
A proof that relies on this stronger condition would have to account
separately for any desired noncontact signal. Neither conclusion
establishes the running trajectory or the physical supercurrent.

## Independent checks of the additional arguments

The [pressure review](overlap_reflected_review_dec16.md),
[quadratic review](overlap_vacancy_review_dec16.md) and
[scope review](overlap_normalization_scope_dec16.md) are distinct
internal AI reviews. I checked the following additions separately.

* For the two refinements by /root/pressure_review, monotonicity of
  the clipped product and a unit step in $\log Z_m$ cost $e^p$ per
  interval, then a single $O(\log V)$ in the logarithm for the sum.
  For the rescaled resolvent, multiplication of the proposed
  $A_a^2+z^2$ by $(2-m^2)/2$ gives coefficient $1-m^2$ of
  $D^*D$ and constant $m^2+t^2$. In the
  [two-sided estimate (1), second line](../joint65_20261211/joint_two_sided_trace_dec12.md)
  the factor $1/(2z)$ for the difference of resolvents is compensated
  by $m/z\le\sqrt2$. The remaining error $\beta^{-4/3}/t$ is
  $\beta^{-61/48}\le\beta^{-1}$. I replayed all 3,630 rational cases.
* In the mean-square extension by /root/norm_review, the product
  of the squared quartet budgets is bounded by the $l$th power of
  their mean. Hölder at $l+1,(l+1)/l$ after taking the root uses
  exactly the first moment of this mean. On $[0,1]$ replacing
  exponent $2/(l+1)$ by one gives a lower bound. The remaining
  decreasing convex function of $\sqrt h$ is convex in $h$.
  Also $B_b^*B_b=R_b^+M_b M_b^*R_b^+\le R_b^+$, so the estimate
  on the retained trace has the stated orientation.
* For §6 of neutral patches by /root/sector_review, expanding
  $(H^2+t^2)^{-1}$ about $49+t^2$ gives geometric ratio at most
  $97/98$. The middle resolvent factor has norm at most
  $14+14^2\sqrt2$ and support on the changed sites at both ends.
  The left test vector uses the opposite sign and $\gamma v$.
  The two squared norm bounds integrate against
  $(49+t^2)^{-1}$ with integral $\pi/14$ on the positive axis.
  Each level has four terms of rank at most $12|S|$. Summing the
  geometric norm tail after rank $48|S|(j+1)$ gives exponential
  singular-value decay for fixed charge and the claimed square
  logarithm. For the diagnostic in the scope review a single
  $N^{-4}$ squared value costs at most $4\log N$ in the logarithm
  yet contributes $\eta x_b^2(N^4-1)$ to the ordered bound.
* For §3 of variance layers by /root/toplaw, write $v$ for the
  smallest squared singular value before the scalar step.
  The outgoing minimum is $v/[t^2+(1-t^2)v]$, by the circle
  relation. Subtracting $1-t^2$ times this expression from one gives
  $t^2/[t^2+(1-t^2)v]$ even at zero. The product of the outgoing
  squared values once per quartet is bounded above by their minimum
  and below by its $l$th power. Jensen therefore has the direction
  in (5). The assertion concerns the coefficient averaged in the
  output law, without factoring a correlated conditional variance.

## Replay and handoff

I ran these commands together in a staging directory using Python
3.12.16 with the original depth fixture compared byte for byte
against the integration base.

```sh
python3 -I -B check_overlap_chiral_depth_dec16.py
python3 -I -B check_overlap_reflected_pressure_dec16.py
python3 -I -B check_overlap_ordered_vacancy_dec16.py
python3 -I -B check_overlap_terminal_prediction_dec16.py
python3 -I -B check_overlap_variance_layers_dec16.py
python3 -I -B check_overlap_neutral_patches_dec16.py
python3 -I -B check_overlap_vacancy_review_dec16.py
```

All passed, including 2,248 folded faces, 19,200 event and cost
tests, 225 transports, 975 pairs plus 75 unequal-index pairs,
eight margin checks, 198 Gram bounds and 2,555 unequal budgets.
The checks are finite. No full interacting gauge quadrature,
independent human refereeing or formal verification was performed.

The first target for the next step is a uniform positive probability
that the least singular value of the actual terminal quadratic
exceeds one fixed positive threshold in its **own** law. Indeed
the squared value lies in $[0,1]$, so a lower bound $\epsilon$
on its mean gives probability at least $\epsilon/(2-\epsilon)$
above or at $\epsilon/2$, and the converse follows by integration.
The pressure and rank comparison alone does not provide this.
No score change is requested.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
