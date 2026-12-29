# Removing a physical contact before ordered point splitting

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

* [Double (1)–(2)](overlap_hybrid_bilinear_dec28.md)
  **9c2a18ae70b7cb9f6d476ba1745c86b9eda1cb95**.
* [Paths §§2–5](overlap_hybrid_paths_dec28.md)
  **f65cf7258c36c1ef206d1dbb78c54af98e179773**.
* [Response (1)–(2)](overlap_hybrid_response_dec28.md)
  **8b57df41d9ed14de031c64e4fe8f7bdcdfc5e62b**.
* [Even (1) and §§2–3](overlap_hybrid_even_dec28.md)
  **41c05932a0cf7503a6a5499716e6e90a68e082d1**.
* [Triples §§2–5](overlap_hybrid_triples_dec28.md)
  **3a3c9abc70c7fe396764cedc84e07621e01185c5**.
* [Limit (1)–(3)](overlap_hybrid_limit_dec28.md)
  **a4cebaacb6687b71e8fd285aad995f0b4b28ef44**.
* [Mass §§1–4](overlap_hybrid_mass_dec28.md)
  **ffedb402005dc50adcc84dae4e2651be13a4ecec**.
* [Insertions (1) and §3](overlap_hybrid_insertions_dec28.md)
  **974301ecf432123d82985cc23e99df681997397c**.
* [Averages (1)–(2)](overlap_breaking_multiple_averages_dec28.md)
  **36f952f57394c70196c4a27ee3ffef969b4c123a**.
* [Ordered (1)–(6)](overlap_breaking_multiple_limits_dec28.md)
  **e76167f22358c31f20e99b2385e8594835aa8db6**.
* [Products (1)–(6)](overlap_breaking_multiple_products_dec28.md)
  **e601c272cdd860351a63a6103559cb2939bde2b9**.
* [Expansion (1)–(5)](overlap_breaking_multiple_rows_dec28.md)
  **48920715959bb98c7ecb04967ebad418c799a75e**.
* [Pairs §5](overlap_local_pairs_dec28.md)
  **5ef2d39173643b9b93c1ed3a5336e2309d5cf2f3**.
* [Table §§1,4](overlap_joint_schedule_table_dec26.md)
  **e740066ac9bbe1c41b68ec70286c9397fefc5486**.
* [Bilinear (1)–(8)](overlap_bilinear_measured_contact_dec27.md)
  **de558f8f22bb2a9fc66af3b17f275a7d124ea5a7**.

## 1. The insertion before taking any limits

Take Double §1, the same period and fixed output,
and use the unmasked original shifts. In particular
keep the prescribed joint noises, including all
unshifted ordinary and equation contacts. Write
$R_i$ for an original odd row in Ordered (1)
or a clover current as in Limit. Here $\xi_j$
denote the elementary equation labels and the
other elementary variables still carry their
original order. We use the following operations
on **coefficient arrays**.

* Include the scalar pair removal of Limit on
  every odd-row list, calling the result $\widehat R$
  at the respective slots. Precisely, on the whole
  remaining list multiply by $e^{-P}$ in the
  disjoint-label algebra. Include no pair on
  an empty physical list. Use either the actual
  numbers or, on smooth profiles, the local
  choice of Pairs §5 on all lists. In the latter
  case take full joint-profile jets as in Limit
  §2. Both conventions are multilinear in each
  row, with its own differentiated profile if
  applicable.
* At $i$ define $D_i$ to consume one local
  equation $j$ and insert the **passive** mass
  of Limit (1) with the exact finite vector
  $v_{d,N}^{\rm m}(i,j)$, profile $f_i b_j$,
  and source sign in the original order. Sum
  over $j$. There is no scalar removal at this
  new position. A clover current has $D_i=0$.
  Put $\widetilde R_i=\widehat R_i-D_i$.
* For an active on-site bilinear $A_i$ define
  $Q_i$ to be the literal two-equation term
  $e^Tw_i e/2$ of Bilinear (7) with **all**
  the actual equation directions in $e$,
  and its position label included. The $w_i$
  here is the full physical coefficient
  including $a f_i(ax)$, $a=a_N$. Use this
  as an even gauge multiplier in the original
  integral. Put $\widetilde A_i=A_i-Q_i$.
  A passive position needs no such change.
  This operation does not touch the single
  shifts, the shifts with ordinary sources
  or the ordinary half forms.

Multiple choices use ordinary products in the
original sign order, with only disjoint labels.
There is one microscopic expectation with all
the actual insertions present. For instance
a choice $D_i$ forbids every other use of $i$
or of the selected elementary label, including
in $P$. For a $Q_i$ neither equation label
can receive a second use on the remaining
list. Site or path coincidence is not a second
use of a **label**. Keep all choices on repeated
geometries.

Write $C_i$ for the entire right column of
Ordered (1) at finite $N$, including its
designated clover components, and $\partial_i^c$
for the positive central difference in the
physical argument. When applied to the resulting
test at a separated position the residual is
$$
         \mathcal E_i^{\rm res}
                    =\widetilde R_i-\widehat C_i\partial_i^c.      \tag{1}
$$
The notation for $\widehat C$ includes the
same pair prescription, with its test **after**
the difference. For an unaltered designated
clover current use identity in place of
$\partial_i^c$ and the identical right column,
so that its residual is zero. The zero column
of the gluino equation still allows the first
term of (1). All charge pieces use their
corresponding projections. In particular a
current replacement that vanishes on a given
projection acquires no new identity value.

## 2. A two-equation multiplier outside the physical list

An arbitrary fixed number of $Q_i$'s can
also occur separately, without **any** gap
from the physical rows or from one another.
Use smooth profiles with the usual lifts.
At this point all physical rows still carrying
letters have their required separations in
Double. For each such external $Q_i$ use
$U_i(H)$, the part of Double (1) at $i$,
on the comparison side. This is multiplication
in the common measured integral, with the
same label used once. We claim that (2) of
Double holds with these extra factors in
their respective integrals, with its stated
error. One cannot infer this by multiplying
the error there by a field on the fine links.

First use product profiles, and expand the
two slots in each $Q_i$ as follows.

1. With two local choices the coefficient
   is a fine $a^4$ average of a short
   singlet. The color contraction at that
   site is invariant with both stencils
   held, including their actual rank choices.
   The number of held links is bounded.
   Its value costs a fixed power of $1+y$,
   $y=x_N$, since each color is $O(\sqrt y)$.
   It is thus exactly one of the additional
   windows in Averages (2), allowed also
   in (1) there. In Paths §§2–5 these
   windows can be fixed as ordinary observed
   gauge stencils and then summed with their
   absolute envelopes. Every power error
   absorbs these polynomial costs. In
   particular for a restricted root set one
   fixes the windows **before** applying
   Paths §5. In Triples §§3–4 they remain
   among the smaller windows in the common
   projection. Even (1) applies to them with
   the surviving bilinears, by the verified
   average estimate in Even §3. Reduce to
   the individual means only after making
   these comparisons. The costs up to this
   step are absorbed by the stretched
   exponential, and the means are uniformly
   bounded by Table §4. They give the local
   part of $U_i$ with the same $y^{-1/60}$
   error as in Double §3.
2. With one local and one transported choice
   this is the last scalar case of Paths (2)
   with power four. The profile and spin
   contraction are bounded, the actual
   $a^4$ includes both half powers and
   the $a$ of the position. There is one
   terminal and one local color at its site.
   Apply the mixed terminal argument of
   Paths §§3–4, also in the presence of
   the other multipliers above and below.
   There is **no** physical support to charge
   for this multiplier. The bounded spin
   matrix may be expanded on coordinate
   entries before the terminal test. The
   term is discarded by (3) of Paths, which
   is consistent with its zero table entry.
3. The two transported choices use just
   the scalar projection in Double §§2–3.
   There was no margin between scalar sites
   in that proof. Keep the site variable,
   both paths, signed spin weights and
   original shared products. Its absolute
   cost for a conditional fraction $z$ of
   its sites is $C z$. This suffices for
   every exclusion in Triples §§3–4.
   The surviving entry is precisely the
   remaining part of $U_i(H)$, including
   when the two paths coincide.

This proves the claim, by fixing the finitely
many classifications before summation.
It also proves it when a subset of the $Q_i$
come from positions with a prescribed margin
to the other supports. The estimates on
the remaining rows are uniform over such
deletions. For compact joint profiles, keep
the free $Q_i$ arguments as independent
variables in the tensor expansion of Limit
§2, with no localization required between
them. The same bounds follow from finitely
many seminorms on the compact box. The
argument permits simultaneous choices of
the two subtraction rules in §1, by
expanding on sublists. The full complement
of every $Q_i$ must still be taken under
the original expectation.

## 3. Separated residuals

Take a list of $\widetilde R_i$,
$\widetilde A_i$, passive microscopic
bilinears, and any components of (1) and
of the associated subtracted currents.
Use independent test arguments, with the
physical separations for this list, all the
measurements of Double, and the free $Q_i$
multipliers of §2. With the original history
and graph, consider the following comparison.

* Use just the Table exponential with the
  gauge factors of Limit and the **free**
  $U_i(H)$ for the measured part. There are
  no other physical slots in this part.
* For the physical factor take the original
  unmeasured physical coefficient. Thus put
  $R_i$ in place of $\widetilde R_i$,
  $A_i$ unshifted in place of $\widetilde A_i$,
  and $R_i-C_i\partial_i^c$ in place of
  (1). Preserve the order and all actual
  derivatives. This product is in the same
  normalizations at the same $N$.

With the source permutation and disjoint
coefficient extraction of Double, the error
in full-output variation is bounded by
$$
                            C y^{-1/60}.                            \tag{2}
$$
In particular the complete coefficient with
at least one (1) costs
$$
       C_\epsilon\left(y^{-1/60}+y^{-1/6+\epsilon}
                                +M_{t,N}^{-1/20}\right),           \tag{3}
$$
for $0<\epsilon<1/6$ and $M_{t,N}=a_t/a_N$.

Indeed apply Double (2) and §2 here to
each disjoint choice of the finite expansion.
In the comparison, at a specified active
position the term using the two equations
from the exponential cancels the subtraction
$-Q_i$, since they have the identical
$U_i(H)$, **before** taking the common Haar
integral. The identical complement includes
every other $U$ factor and measurement.
At an odd slot $i$ the term using its $j$th
equation contact in Limit (1) cancels
$-D_i$ in the comparison. Both are the
same **physical** bilinear in the whole
remaining marginal. In particular it is
important here to use the exact mass part
and a passive representative. No new double
equation contact is assigned to that mass.
All these cancellations commute: for any
fixed nonempty disjoint set of used positions
the signs reduce to the subset sum
$\sum_{L\subseteq J}(-1)^{|L|}=0$. Indeed
the ordered variables on the two sides of
each replacement are the same, and the
inserted coefficient with all its sources
is even. The comparison on the empty set
is exactly the one in §3. Bounded vectors
in this argument follow from Mass (1).
There is no use of a rate of convergence
for those vectors or the axial field map.

For (3) the measured variation is bounded
uniformly by the actual site estimates and
Table. In the unmeasured product use the
identities of Ordered (2) and its residual
formulas for the parts, with Expansion (3).
By Products (6) and §5 each summand contains
a bracket of cost $C M_{t,N}^{-1/20}$ or
a gluino equation of cost
$C_\epsilon y^{-1/6+\epsilon}$. Further
residuals use the bounded outside coefficients
in Expansion §3. The unshifted bilinears are
ordinary physical fields in this use of
Products. This proves (3). In (2)–(3)
central differences on compact smooth tests
cost one extra test derivative and preserve
the fixed gaps from some $N$ on. No finite
difference was taken on a gauge factor.

These estimates are on the original marked
arrays in the stated shifted prescription.
They concern separated letters and unrestricted
sites of the elementary multipliers. They
do not estimate an inverse scalar restoration
on a continuum error. No change of grade.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
