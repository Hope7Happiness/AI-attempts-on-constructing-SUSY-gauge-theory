# A summed equation output with a full overlapping physical list

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E07.2, E08.2, E10.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 28 December 2026 UTC.
Input **e7db1f6d2b0de9b82d78787e7297ec7be25505a0**.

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

* [Registry §§1–2](overlap_collision_registry_dec28.md)
  **83d1e2117f7a077d4a060be1e04f6446dfe6a533**.
* [Components (1)–(3)](overlap_collision_components_dec28.md)
  **c697c894154226ce3ce0fb7cf79ad6b6e4ef0ced**.
* [Parity (1)–(4)](overlap_collision_parity_dec28.md)
  **be7104b94ba2f0e395163d7a4281e9b13b0cdd86**.
* [Numbers §2](overlap_collision_numbers_dec28.md)
  **14a67341612bd4fc85a2af28399f8f97ed5a08b6**.
* [Output §§1–5](overlap_local_output_dec28.md)
  **ea9c8694dc398bed5c51e71ee6aa00da617b714b**.
* [Graph §§3–6](overlap_local_pair_graph_dec28.md)
  **d4a822ddc90f02618319e2c82b346e1d887d2099**.
* [Odd §3](overlap_hybrid_parity_dec28.md)
  **fb9f36e87050ece33002ee288c0dabad15f5d51a**.
* [Count §1](overlap_cubic_count_dec28.md)
  **754ab821fb82ba63845a55dbcbf29566f809fd5d**.
* [Cuts (1)–(4)](overlap_breaking_multiple_cuts_dec28.md)
  **b2eac653458dbc85b3ea132cec2440ecf4d03118**.
* [Flags (2)–(6)](overlap_reconstruction_flags_dec27.md)
  **20425d033cd506c5ce9755a855d68beb6de9c5d3**.
* [Step (3)–(4)](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.

## 1. The last multiplication

Consider the physical roster of Registry, with the
graph, prescribed output multiplications and bounded
number of additional prescribed fine centered
coordinates of Components. Include **only one**
further local equation output multiplication in this
lemma. Write $J$ for the number of prescribed output
columns, $p$ for the number of additional centered
coordinates and $u=0,1$ for the presence of $U$.
No elementary shift is made. The coefficient is
multiplied by $e^{-C_B}$ before restoring the
original physical scalar convention. Its site
summands use
$$
              F C^{-1}B_t^T,\qquad F_v=a^{3/2}h_v^T
$$
with the actual deterministic profile included in
the prescribed local column $h_v$ as in Output §1.
All other fixed data are independent of $v$.
With $M=a_0/a$ the bounds in total variation are
$$
   \boxed{\displaystyle
     C_\epsilon M^{-5J/2+\epsilon}
       \begin{cases}
         M^{-1/10},&p=0,\ u=0,1,\\
         M^{-3/2-1/10},&p\text{ odd},\ u=0 .
       \end{cases}}                                                 \tag{1}
$$
No support gap from the bilinears, the other
physical position or the prescribed coordinates
is required. It is the entire signed sum over
$v$ to which (1) applies.

Use the window reductions of Components before
making the choices below, as in Output §2. To
charge errors expand even this row, exclude its
fixed stencil on the working bonds and use
arbitrary powers. In the main term the local
adjoint with its column is invariant under the
pertinent rotations and remains a separate row.
In particular its index is not an extra observed
variable. One can decide the main geometry of
all other windows independently of $v$.
The history indicators must still use its window.

## 2. Above a common level

Choose $l$ first reaching $m_l\ge M^{1/10}$,
so $m_l\le C y^C M^{1/10}$. Make the search of
Components with the following harmless thickening
of the window for $v$. At levels $r\le l$ use
the ancestor of its level-$l$ cell as center,
with a fixed additional margin for the stencil.
At $r>l$ use the actual ancestor with that same
margin. This preserves the requirements on
diameter, separation and persistence, since
the change in position is bounded in the
given units. More generally choose this window
by its center and the uniform bound on size
without changing it for different rank choices.

At fixed $v$ the assigned column price times
its site weight is $C_\epsilon M^{-4+\epsilon}$.
It pays the site count. Reserve the factor for
$J$ throughout. Use (4) of Parity when $p=0$.
For odd $p$ with $u=0$, its (2) applies to
all intervals from $N$, supplying $M^{-3/2}$
before losses. All physical bilinears retain
$m_{s_i}^{-1}$. Both estimates have the
record count and failure allowances of
Components and the arbitrary small losses
in the powers of $M$.

The records having a **physical label**
stopping above $l$ can now be summed at
fixed $v$. If any bilinear stops there,
its factor gives the additional $M^{-1/10}$
in both cases. The only other possibility
is $U$ there with every bilinear stopping
at $l$ or below. In this case the exponent
$9/10$ in Parity (4) by itself would only
give $9/100$ in place of $1/10$. Use
Parity (2) here. Its power $3/2$ less
the price $1/2$ gives one, and the
$m_{r_0}$ cost fits the loss as in the
other cases. A stopping label used only
in a number still has its own factor.
This proves (1) on these records.

## 3. At or below that level

For odd $p$ remove from this part the indices
within physical distance $M^{-1/20}$ of any
prescribed fine coordinate. They have fraction
$O(M^{-1/5})$ and the fixed-site estimate still
gives the entire prescribed odd gain. This pays
for them with room. There is no such removal
when $p=0$.

Partition the rest into level-$l$ cells. There
are at most $C_d m_l^4$ cells. On records where
all labels have stopped at or before $l$ in
the search, every deterministic site decision
and every inspected set, including in the
intermediate bump grouping, is independent
of $v$ in a cell. No subsequent decision
on an empty set is required. Thus all test
operators of the physical list, the numerical
terms, projected actions and true flag functions
are identical within this class. Sum the
multiplication over the remaining part of
the cell before estimating its monomials.
This is an exact restricted row on a
deterministic set of sites. Its stencil
values and composed columns still depend
on the actual links and draws.

Use Output §3 with **all** physical action
blocks unselected. Here are the details
relevant to changing the list.

1. The two restricted adjoints appear in just
   one complementary reading. At every
   intermediate cut the window for all these
   sites is separated from the successful
   positions by eligibility. The short
   reordering has no contraction with the
   multiplication. Longer displacements
   have the error in Cuts §3, where one
   can again expand the row.
2. Give each of the two restricted rows
   radius $a^{-4/5}$ in that reading.
   The local hit bounds of Output §3,
   including the $a^{1/11}$ bound on the
   scaled additions, hold on this restriction.
   The single odd direction and the
   charge-two pair have no pure number.
   At a mixed term root at an original
   entry or inspection and charge the
   restricted inputs by their hit bounds.
   Multiple physical actions and their
   intersections at one cut are covered
   by the ordered block proof of Cuts (2)
   and Graph §6. They do not use a charge
   gain of their own. The same failure
   inflation works since the hit bound
   absorbs its polynomial and
   $\exp(4 S_r^{3/2})$ losses on the
   inspected range. The inverse radii give
   $M^{-4/5}$ after the square root.
3. If $p$ is odd, impose the exclusion in
   Output §5 of a connected meeting of
   a prescribed pair with the restricted
   row, only on the interval from $N$
   to arrival at $l$. At every such
   level the distance in level units is
   at least $c M^{1/20}$ after ancestor
   errors. The spare cover and the
   difference bound of Cuts and Flags
   pay the omitted gains with inspection
   weights. There are no physical actions
   or inspections at levels finer than
   $l$ on these records. Up to arrival at
   $l$ the full prescribed group therefore
   gains $(m_l/M)^{3/2}$ with the losses of
   Count §1. Keep its parity weight at
   arrival as in Odd §3, allowing all later
   meetings. No separation from later
   bilinear positions is needed.

After the count (3) of Components the physical
prices left here are at most $m_l^{u/2}$ up to
arbitrary losses. Thus the two bounds after
summing the cells, apart from the $J$ price and
$C_\epsilon M^\epsilon$, are
$$
 \begin{aligned}
       M^{-4/5} m_l^{4+u/2} &\le C y^C M^{-7/20},\\
       M^{-3/2} M^{-4/5} m_l^{4+3/2}
                     &\le C y^C M^{-3/2-1/4}.
 \end{aligned}
$$
Both suffice for (1). The vacuum factors in
this proof refer only to the physical list.
Restoring $e^{C_B-d_B}$ on the original
smooth tests preserves (1) by Numbers §2
on every restriction. With the additional
odd group one uses its same prescribed
coordinates throughout that expansion.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
