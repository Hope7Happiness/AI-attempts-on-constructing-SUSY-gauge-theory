# Microscopic bilinears among the odd rows and all local measurements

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
  **fb9f36e87050ece33002ee288c0dabad15f5d51a**.
* [Response (1)–(4)](overlap_hybrid_response_dec28.md)
  **8b57df41d9ed14de031c64e4fe8f7bdcdfc5e62b**.
* [Even §2](overlap_hybrid_even_dec28.md)
  **41c05932a0cf7503a6a5499716e6e90a68e082d1**.
* [Equation §§2–5](overlap_local_equation_rows_dec28.md)
  **2ec96b8f9eaacf4e85450352b81b3383e5bb5265**.
* [Six §§2–4](overlap_local_equation_six_dec28.md)
  **6935fe8d0bd0b785795ed6de11901e2427cea8b2**.
* [Pairs §§2–5](overlap_local_pairs_dec28.md)
  **5ef2d39173643b9b93c1ed3a5336e2309d5cf2f3**.
* [Graph (1)–(5) and §§2–6](overlap_local_pair_graph_dec28.md)
  **d4a822ddc90f02618319e2c82b346e1d887d2099**.
* [Bilinear (1)–(3), (6)–(10)](overlap_bilinear_measured_contact_dec27.md)
  **de558f8f22bb2a9fc66af3b17f275a7d124ea5a7**.
* [Raw (1)–(3)](overlap_breaking_multiple_contacts_dec28.md)
  **0fc03bbe0142dbaa54a6c0993bfe3b3cc686099c**.
* [Cuts §§1–4](overlap_breaking_multiple_cuts_dec28.md)
  **b2eac653458dbc85b3ea132cec2440ecf4d03118**.
* [Rows §§2–4](overlap_breaking_multiple_release_dec28.md)
  **b6a87af824408c37ca3ca3f570dda2d7204a3a8f**.
* [Table §§1,4](overlap_joint_schedule_table_dec26.md)
  **e740066ac9bbe1c41b68ec70286c9397fefc5486**.
* [Output §§2–5](overlap_local_output_dec28.md)
  **ea9c8694dc398bed5c51e71ee6aa00da617b714b**.

## 1. Additional microscopic even sources

In Odd and Response add any fixed number of
Bilinear (1) insertions with bounded physical
reference vectors and smooth profiles at the
original microscopic cutoff. Use the same
positive separations among **all** the physical
supports, including these additional ones.
In this note use local elementary directions
as in Odd. Each additional insertion may be

* active, using the direct shifts of Raw (2)
  and the same centered output as the other
  physical letters, or
* passive, using just the two ordered centered
  letters at that cutoff.

A passive copy is an insertion in the remaining
centered word after the direct shifts. For it
there is no direct kernel from an elementary
source, but every contraction in that word
is present. Use an **even**, commuting square-zero
label for each of the new positions. Source
orders on all other labels are unchanged.
Use $P,B$ unchanged, without including any new
pairs. Both a singleton and a pair of one new
position with one elementary label have zero
vacuum number, respectively by Bilinear §1
and odd parity.

Then Odd (1) still holds. Count $b$ there
using just the original odd physical rows
near prescribed centered letters, and require
the $p$ groups to have margins to every physical
support. In Response (1)–(2) use the margins
to all physical supports for all extra letters.
The new assignment rule on each additional
position is the following.

* Leave it unshifted, as the physical bilinear
  in the actual joint product.
* Only on an active occurrence, one may instead
  consume it with two distinct local equations.
  Use the vacuum number of the two direct shifts,
  with neither of these labels otherwise used.

There are no other new entries. In particular
the same $M^{-2/15+\epsilon}$ error in Response
(1) holds with its full probe factor, and the
replacement error in (2) there is unchanged.
The assertion about ordinary labels in Odd
uses the original ordinary half forms.
We keep the period $d$ and observing level $t$
fixed, $M=a_0/a$, $m_s=a_0/a_s$, $H_s=M/m_s$,
$y=x_N$. Constants below may include
$C_\epsilon M^\epsilon$ for each arbitrarily
small $\epsilon>0$.

For the number on an active occurrence let $w$
be the diagonal matrix with blocks
$a f(ax) B_N(v)$ of Bilinear (1), including
identity in color. Use the actual local equation
columns $F$ and $e=C^{-1}F^T\xi$. The number is
the indicated coefficient of
$$
                    {\bf E}_0\,\tfrac12 e^T w e ,                  \tag{1}
$$
in the source order of Raw. Indeed the two
left differentiations in Bilinear (7) give
this plus sign before the source shuffle.
For an ordinary direct shift one also has
$C^{-1}r$ from Raw (2), with an extra $a$
relative to an equation at the same site.
The shift computation uses no new form between
physical letters and auxiliary output. In (1)
the unscaled matrices $B_N(v)$ are bounded
by Bilinear (10), and are $O_d(y^{-1})$ on
the mass block. By the actual two-column vacuum
bound of Table §4, (1) is uniformly bounded,
and $O_d(y^{-1})$ on that block. We will keep
the number intact in the estimates of this note.

## 2. The parity estimate with even positions present

Use Pairs §2 at the microscopic end with the
even position in field convention. All signs
are those of the two left differentiations
before collecting sources. A remaining pair
has the usual operator minus, and reordering
an extracted even group uses exactly the odd
signs of its elementary labels and remaining
letters. The label recording the new occurrence
does not itself give such a sign.

Here is the new bound for Graph §2 on a restricted
component. Use the entire descendant sets at a
given cut $s$. As there, a component with a physical
position has only one such position. Let it be
one of the new ones. Write $n$ for its number
of elementary labels and $j$ for the ordinary
ones. In the sum over increment anchors, before
summing the possible sites of the component, use
$$
     M^{-1-3n/2-j} H_s^{1+n/2}
                          =M^{-n-j}m_s^{-1-n/2}.                  \tag{2}
$$
The same estimate per anchor applies to a newly
extracted number, when permitted by parity.

In fact the new bare input has price $M^{-1}$
by Bilinear (1), including the two slot costs
up to the stated losses. Every direct shift
has the original price, and all its positions
are forced to this site. The union of held
arguments, ordered adjoints and terminal
stencils are handled by Pairs §3. In particular
one may use the norm with six derivatives,
and all first-step ratios can be paid once.
Give the even label one unit of growth exponent
and every elementary label half a unit. On each
edge a nonempty elementary set has at least the
needed exponent for its parity as in Pairs.
A set containing the new label has exponent
at least one, including when it has no other
label. At a join these exponents add, including
when some labels enter as a direct group.
The real child and transport estimates of Pairs
(2) thus give (2) here with exactly the same
losses, also on a restricted list by the anchor
argument of Graph §2. The on-site singleton
can equivalently use Even §2. This proof does
not assign the odd singleton estimate to it.

For $n=0$ the accumulated number at $s$ is
the negative of the continuation of the pure
increment to the integrated vacuum. Indeed
the vacuum number on **each** original site
is zero. Thus the accumulated number costs
$m_s^{-1}$ by Graph §2, including at $s=N$.
For $n>0$ numerical terms require even $n$.
Summing (2) with the original anchor count
through the cut therefore costs at most
$$
     M^{-n-j}\max(1,M^{3-n/2})\le M^{-j},\qquad n\ge2,             \tag{3}
$$
where the level sum is absorbed by the
arbitrary losses. This includes the borderline
$n=2$. Thus no new large numerical term
occurs even for an unrestricted position of
the new label inside the component.

Now apply Graph §§3–6. No new crossing numbers
are subtracted. The component search, the
signed changes at successful cuts and the
errors there are valid without altering the
given definitions. In detail, add each
bilinear with its actual root to the search,
whether or not shifted. Its raw two slots
are on that root and every direct shift
is on that site too. Thus a shift within
one raw occurrence cannot send one of its
positions into a different component. Its
initial cost, with the same joint protectors,
fits the temporary small radii as in (2).
For the success comparison keep even the
numerical term with its root until the common
inspections are over. A meeting with a
different physical support costs the same
cover distance as before, and meets the
same arbitrary-power error estimate even
with every original coefficient expanded.
The terminal bound uses (2) at $s=N$.
In the last monomial estimates (2)–(3)
pay all the new components, leaving the
same ordinary pair exception as in Graph.
There is no need to select the new singleton
for a parity gain. It can always be left
unselected by Cuts (4). It cannot block a
selected odd singleton at a different support.
By the margins in §1 the early stopping
argument for the $p$ groups in Odd §§2–4
still sees only purely local blocks near
them. The proof of Odd (1), including its
$\lceil j/2\rceil$ gain, now goes through.

## 3. Direct local equations

By §2 one can first pass to zero ordinary local
source as in Response §2. On an active bilinear
split off the number (1) on every double hit.
Use the centered difference on that same root
as the other summand, distributing the subtraction
root by root. A single hit is odd. Thus every
increment taken at a success has the original
residual price at its own cut. Explicitly, with
the same arbitrary losses, the costs for each
new position are
$$
\begin{array}{c|c|c}
 \text{choice}&\text{one bare root}
      &\text{all descendants including remaining number}\\ \hline
  \text{untouched}&M^{-1}&m_s^{-1}\\
  \text{single}&M^{-5/2}&M^{-2}m_s^{-1/2}\\
  \text{centered double}&M^{-4}&M^{-3}m_s^{-1}.
\end{array}                                                        \tag{4}
$$
Here a centered double means two direct equations
with (1) subtracted. The second and third lines
are the odd and even estimates respectively of
Equation (3). For clarity the prices use
$M^{-1}$ for the bare row and $M^{-3/2}$ per
shift. The first push holds all the actual
incident stencils. Subsequently each marked
input has a single lineage. Sum $H_s^4$ roots
with the even $H_s^{-3}$ or odd $H_s^{-7/2}$
gain before arbitrary losses. For the last
line the centered number uses the same vacuum
continuation as in §2 on each descendant set.
This proves (4) also with the remaining numbers.
The two terminal prices agree with the columns
at $s=N$.

In (3) of Response include each new single in
$D$ and each new centered double in $Q$.
Indeed the blocks on which the estimate is
used in Equation §4 and Response §2 have
the identical costs and parities, and the
new untouched row uses the $R$ price in
Equation (3). Every new short group is a
singlet including all its held choices.
All separations needed by the selected
groups are unchanged. Keep the same
$K=M^{-5J/2-3p/2}$ for the prescribed
multiplications and groups, including on
an error of Six §4. In particular the
terms with $D+Q>0$ are negligible. With
extra summed output multiplications one
can pay each by the fixed-column cost and
the full site count if $D+Q>0$. Otherwise
the last summed one near a new untouched
support uses **both** estimates in the
$R$ line of Response (4). Indeed the
monomial action cost is $m_s^{-1}$ and
the entire inspection, projected action
and remaining numerical term at the cut
are independent of that multiplication's
site on the fixed eligible class. Thus
Output §3 applies on that class as before.
All remaining cases of Response §3 are
unchanged, including the stop at a
prescribed group. This proves §1.

These bounds permit new measurements beside
a finite-coefficient physical bilinear. They
do not yet sum its transported incidences
or treat collision of physical supports.
There is no change to the original double
shift in Bilinear (7) or to any grade.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
