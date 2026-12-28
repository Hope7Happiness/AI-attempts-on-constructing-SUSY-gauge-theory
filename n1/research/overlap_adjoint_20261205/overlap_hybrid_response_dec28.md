# Local equation responses with the odd gains retained

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E07.2, E08.2, E10.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 28 December 2026 UTC.
Input **89b46fa02ab72db7e5e37073e7f3826b58d9d69f**.

Keep the fitted massless SU(2) adjoint Majorana half-overlap, four
antiperiodic spin axes, periodic gauge links, fixed smooth collar and
orientation, zero angle, trivial imposed center, positive exponent,
all saturations and one original signed vacuum division. Use the
almost-every-coupling and zero-energy selections of the increasing
schedule. Take the cutoff limit at fixed selected period before the
period limit. Assume the hypotheses of the cited adjoint results,
including [November](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
blob **693327be07b624cd7c98344da10f6c6bab533fbb**, §§7–16 and
118–120, in particular Proposition 118.6 and Lemma 118.7, pp. 954–955.

* [Odd (1)–(4)](overlap_hybrid_parity_dec28.md)
  **6303991bd90477a0f75853ff43a567fe24072d10**.
* [Equation (1)–(6)](overlap_local_equation_rows_dec28.md)
  **2ec96b8f9eaacf4e85450352b81b3383e5bb5265**.
* [Six (1)–(4)](overlap_local_equation_six_dec28.md)
  **6935fe8d0bd0b785795ed6de11901e2427cea8b2**.
* [Output (1)–(5) and §5](overlap_local_output_dec28.md)
  **ea9c8694dc398bed5c51e71ee6aa00da617b714b**.
* [Graph (1)–(5)](overlap_local_pair_graph_dec28.md)
  **d4a822ddc90f02618319e2c82b346e1d887d2099**.
* [Pairs §§1,4–5](overlap_local_pairs_dec28.md)
  **5ef2d39173643b9b93c1ed3a5336e2309d5cf2f3**.
* [Count §1](overlap_cubic_count_dec28.md)
  **754ab821fb82ba63845a55dbcbf29566f809fd5d**.
* [Cuts (1)–(4)](overlap_breaking_multiple_cuts_dec28.md)
  **b2eac653458dbc85b3ea132cec2440ecf4d03118**.
* [Rows §§1–4](overlap_breaking_multiple_release_dec28.md)
  **b6a87af824408c37ca3ca3f570dda2d7204a3a8f**.
* [Raw (1)–(2)](overlap_breaking_multiple_contacts_dec28.md)
  **0fc03bbe0142dbaa54a6c0993bfe3b3cc686099c**.

## 1. Uniform estimate with probes

Use the hypotheses of Odd §1 and $b=0$, so that **all**
the extra prescribed centered coordinates have a fixed
positive margin to the physical supports. Keep the same
$p$ selected groups, $J$ prescribed output multiplications
and full observations. Use the $M,m_s,y$ of Odd. In particular
the period and observation level are fixed. Take the numerical
polynomials $P,B$, the local single response $R$, its
six-coordinate replacement $a\mathcal D_N[\mathsf w]$, the
triple number $T$ and the assignments $\mathcal A,\mathcal A_3$
of Equation and Six. Every prescribed letter and column stays
in the complementary coefficient, with its original order.
Put
$$
                         K=M^{-5J/2-3p/2}.
$$
For bounded deterministic local profiles, on any fixed subset
$I$ of the labels and for every $\epsilon>0$,
$$
 \boxed{\begin{aligned}
  \big\|[e^{-P}Y-e^B\mathcal A]_I\big\|_{\rm TV}
                         &\le C_\epsilon K M^{-2/15+\epsilon},\\
  \big\|[\mathcal A]_I\big\|_{\rm TV}
                         &\le C_\epsilon K M^\epsilon .
 \end{aligned}}                                                    \tag{1}
$$
With smooth local equation profiles we also have
$$
 \boxed{\displaystyle
     \big\|[\mathcal A-\mathcal A_3]_I\big\|_{\rm TV}
                         \le C_\epsilon K M^{-1+\epsilon}.}         \tag{2}
$$
This estimate holds separately on each assignment. The six
coefficients per component are **unchanged**, including
permitted zero replacements for clover currents. There is no
new reading at the probe. The contact $T$ is still the actual
triple number. One cannot use subpower estimates to drop a
coefficient just because it tends to zero.

## 2. No extra local multiplication

In $e^{-P-B}Y$ the coefficients containing any ordinary
local label have bound $C_\epsilon K M^{-1+\epsilon}$ by
Odd (1). The coefficients of $e^B$ have polynomial bounds
in $1+y$ by Pairs, already by the one-site sum with the
two opposite half powers. Thus we can first take zero
ordinary local source. There is no equation self form.
Use Equation §2, including its signs and rootwise subtraction.
The terms are single hits minus their numbers, double hits,
triples with number subtracted or their numbers taken out,
untouched rows, and the remaining local output multiplications.

Without such multiplications let $D$ count double hits and
$Q$ count triples with number subtracted. The analogue of
Equation (4) is
$$
                 C_\epsilon K M^{-2D-3Q+\epsilon}.                 \tag{3}
$$
Indeed use there the same first eligible sites, failure
demands, successful actions and numerical terms. None of
the new sites carrying a hit is an independent summation
site apart from the physical root. A successful action
comes from the full descendant sum at that root, with all
its possible slot displacements. The terminal value bounds
use the truncations of Rows. Every action or remaining
letter lies within a vanishing physical distance of its
support on short displacements. At the cuts in Equation §4
we may therefore select all $p$ groups along with every
untouched physical singleton, since the assigned columns
depart on the left. Use Count §1 for the former and
Cuts (4) for the latter, simultaneously as in Output §2.
Each group contributes $M^{-3/2}$ up to a subpower. The
additional signs from ordering adjacent blocks or moving
a projected adjoint are exactly those of Equation §2.
Only after those operations is the absolute integral used.
The inspection sum pays the same descents. This proves (3).

For (2), telescope one replacement at a time in the
assignments with $D=Q=0$ and no summed local multiplication.
Use (3) with the corresponding successful, terminal and
numerical prices of Six §4. In particular the difference
uses its **own** remaining scalar after subtraction at the
same successful site. Its price is $M^{-1}$ in place of
$m_s^{-1}$ up to a subpower, with $s$ the level of this
site. All other new on-site factors pay $m_s^{-1}$ at
their respective sites. The $p$ groups retain the same
positive margins, so these powers multiply $K$ as before.
Discard the nonpositive powers of $m_s$. This proves (2)
and the second line of (1).

## 3. At least one summed multiplication

We need the extra $M^{-2/15}$ in this case only when
$D=0$. For $D>0$ expand every extra local multiplication.
Its site weight $C y^C M^{-3/2}$ and its assigned column
price $C_\epsilon M^{-5/2+\epsilon}$ pay the full volume.
Use (3) on the resulting terms. This argument also works
for $Q>0$. Now take $D=Q=0$ and expand all but one
of these multiplications in the same way. In the estimates
below include those fixed columns in $J$ until the end.

Partition the last summation site $v$ as in Output §2,
using neighborhoods of every selected group and every
support with an actual remaining row or single response.
A triple taken out as a number has no variables left.
Use the same graph reductions independent of $v$ and
the same two orders of summation as in Output. In
particular include the stencil at $v$ in eligibility.
For a near physical support write $u,r$ for the first
site and level, $s\ge r$ for the final level of that
row, and $E_u$ for the eligible class of $v$ at these
fixed first choices, including the terminal designations.
Only the first choices for this one row can depend on
$v$. Because of full descendant sums, the projected actions,
the reassembled graph, the inspection predicates and
the numerical terms at these fixed choices are independent
of $v$.

First consider the class near that support. Here every
selected group has a fixed physical gap to the entire
class. In the two estimates of Equation (5), after
taking out $K$, the common subpower loss and the
failure factors, the near row obeys
$$
\begin{array}{c|cc}
  &\text{sum at fixed sites}&\text{row restricted to }E_u\\ \hline
 \text{untouched} & M^{-4}|E_u|m_s^{-9/10}&M^{-4/5}m_s^{1/2}\\
 R                & M^{-4}|E_u|m_s^{-1}&M^{-4/5}m_s^{-1}.
\end{array}                                                        \tag{4}
$$
For the first column use (3) before discarding the powers
of $m_s$. For the second, apply Output §3 on the two
adjoint directions. The restricted weights preserve the
same hit estimate. A meeting involving the near row uses
the unselected estimate even if this row is a single hit.
There is no need for a hit of the numerical subtraction.
All physical monomials away from this class have the same
margins to the directions as before. Every charged deletion
for a prescribed group is valid down to the original
$r_0$. This gives (4) with the full $K$, since the
direction has no contraction at a successful level by
eligibility. The first-site count of Output (4) and the
$5/6,1/6$ powers there give $M^{-2/15}$ after summing $u$.
The scale powers left are $(m_r/m_s)^{2/3}$ on an untouched
row and $m_r^{2/3}m_s^{-1}$ on $R$. Both are bounded by one.
As in Output §4 the common descents are paid before applying
this estimate. In the complement class with no near support
or group use the restricted estimate alone.

Finally consider the class near a selected group. Here every
physical support is far, including the single hits. All
physical first choices are independent of $v$. The fixed-site
estimate on points at physical distance at most $M^{-1/20}$
from any letter of this group gains $M^{-1/5}$ by their
volume fraction. On the rest use the restricted adjoint
pair of Output §5. Stop this group's gain at the first
$l$ with $m_l\ge M^{1/10}$. The deletions above it have
margin at least $c M^{1/20}$ in level units. Equation §4
already separates every other physical support from these
sites, and the single hits need no charge estimate. Hence
the proof of Output §5, with (3) for the other prices,
retains $K$ except for the loss $m_l^{3/2}$. The remaining
factor is $M^{-4/5+3/20}$ up to a subpower. Thus all
classes give the required bound. Restoring the fixed
multiplications proves the first line of (1) at zero
ordinary source, and §2 restores the other coefficients.

The argument concerns signed sums with the observations of
Graph. It assumes neither a separate vacuum at each measurement
nor a distance restriction on the local labels. It leaves open
the limits of the numerical calibration data.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
