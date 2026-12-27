# Translation contacts after the full change to rotation-covariant products

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E14.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input main **6de947949c5d315ea0881985a37ab59bda31f45f**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Assume the November estimates of §§7–16 and 118–120 used
in the common schedule, in particular Proposition 118.6
and Lemma 118.7 on pp. 954–955, and the cited adjoint
inputs. Use the massless SU(2) adjoint Majorana overlap,
periodic fundamental links, antiperiodic spin in all four
directions, zero angle with trivial imposed center, all
saturated terms and the original single vacuum denominator.
Take the cutoff limit at fixed period before the selected
period limit at the same physical scale.

* [Jets (1)–(5)](overlap_joint_stress_jets_dec27.md)
  **9ed6805a35efc5960c8a3c0f82d055fb0dea1b38**.
* [Selection (1)–(3)](overlap_full_action_selection_dec26.md)
  **c47c278f5e4a4b6394f08b686e5bd419a4420732**.
* [Contacts (1)–(4) and §4](overlap_full_action_contacts_dec26.md)
  **8bfeb1bac0f827d795692e19a75b7237e6197959**.
* [Orders (1)–(5)](overlap_full_action_orders_dec26.md)
  **5abf7d1955d0baebcec3ca7903501f2fb9090f2a**.
* [Outer §§3–4 and (4)](overlap_full_action_outer_dec26.md)
  **f6e016a76ac6be44a09e20404bb25294e8abe6dc**.
* [Ward §§1–4, (1)–(5)](overlap_full_action_ward_dec26.md)
  **607f2d52319db1f4cb2e03dc23d88e2f89852852**.
* [Angular §§1–2 and (1)](overlap_full_action_angular_dec26.md)
  **c8fba3ce8c9d555f1e94685377ab3d878ab79918**.
* [Covariance (1)–(5)](overlap_full_action_covariance_dec26.md)
  **1557853631869268666bd7bf68d3ff42cfce6106**.
* [Symmetry §§1–2 and (1)–(5)](overlap_schedule_symmetry_dec26.md)
  **3d37f7dc1b91786a7556e9a66f32785911267f97**.
* [Translations (1), (5) and §3](overlap_schedule_translations_dec26.md)
  **5f988c639db34254db83b538ce41e709b3d2a66e**.

## 1. One divergence in the covariant products

Use the hypotheses and notation of Jets §§1–3.
In this note take the input fields $F_i$ in the
representatives $U$ of Orders, with the same
profile tests, identity rules and exterior pairings.
Use the actual spin-covariant presentation
$T^\circ=T\widehat Z$ of Covariance, including
the change at the stress slot as well as all
other slots. Choose the representative in $U$
of the centered symmetric stress class $\Theta$.
It is literally symmetric, by linearity. It
transforms as the two-index stress by Symmetry
and the angular action on the original multiplet
transported in Angular §1. Use positive integer
multiplicities for all input positions including
$x_0$, initially one. For an output of a block
$A$ in $I$ use multiplicity $m_A$, counting
**only** these spectator positions, also when
the block has absorbed the divergence. This is
a convention for reexpressing the result in
$T^\circ$, with no change to its left side.

**Theorem.** Jets (1)–(2) hold with $T^\circ$
throughout, with block coefficients computed
by Jets (4) in this presentation. They obey
the same degree bounds. For $\rho\ne\sigma$,
with $e_\rho$ the unit derivative index,
the new coefficients satisfy
$$
 C^\circ_{\sigma,e_\rho}(F_A)-C^\circ_{\rho,e_\sigma}(F_A)
   =
 \begin{cases}
    \Sigma_{\rho\sigma}F_i & A=\{i\},\\
    0                       & |A|>1 .
 \end{cases}                                                       \tag{1}
$$
Here $\Sigma$ is the spin action of Angular
§1. No higher derivative is dropped in this
change. It is important that $\widehat Z$
can itself differentiate across incident
positions. Substituting representatives in
the original coefficients without changing
the products would not prove (1).

## 2. Expansion before returning to the covariant products

Take the two lines of Jets (1) with $T^\circ$,
on a general smooth compact joint test of
$x_0,x_I$. Thus $\partial_{x_0^\mu}$ acts
on this test in the first line. In a term of
the second line take $x_0=x_i$ first and act
with $\partial_{x_i^\nu}$ on the result.
We first expand them with **original** $T$
at the outside. The result has one selected
nonempty block $A$ in $I$, giving a field in
$U$ or a number on the diagonal of $0,A$.
The complement is a full $\widehat Z$ expansion
on $I\setminus A$ with its original multiplicities.
The selected output uses only $\partial_{x_0}$
and $d^A$ on the test before restriction,
and output top plus their order is at most
$w_A+1$. We include order zero in
$\partial_{x_0}$ at this stage.

Here are the terms and the reduction to this form.

* If $0$ stands alone in the first line after
  $\widehat Z$, the other positions have an
  arbitrary $\widehat Z$ partition. In $T$
  the differentiated stress is a centered null
  of top five. Apply Contacts (1) with the
  normals of Ward §1 on the resulting positions.
  The contact chooses a nonempty collection of
  field blocks, leaving all other blocks untouched.
  A numerical block is already integrated. For
  the union $A$ of the chosen blocks the normal
  derivatives lift to $\partial_{x_0}$ and
  $d^A$ by Orders (2). If $l_B$ derivatives
  were spent in a chosen first block $B$, the
  available bound is
  $$
    5+\sum_{\substack{B\\\mathrm{chosen\ blocks}}}
               (w_B-l_B-4)
      = w_A+1-\sum_{\substack{B\\\mathrm{chosen\ blocks}}}l_B .
                                                                    \tag{2}
  $$
  The contraction in the first line has already
  been included in the five.
* If $0$ is in a nonsingleton block with a
  nonempty $B\subset I$, the top available for
  $\widehat Z$ on this block is $w_B$ since
  $\Theta$ has top four. The input derivative
  gives one extra test derivative. The other
  positions have their full $\widehat Z$ partition.
* On the second line select $B$ to be the
  $\widehat Z$ block containing $i$, including
  a possible singleton. The top available for
  that block is again $w_B$. The derivative
  at $i$ after restriction lifts to
  $\partial_{x_i^\nu}+\partial_{x_0^\nu}$.
  The same chain rule lifts every derivative
  of the block at $i$. Each is still of order
  one. This proves the $w_B+1$ bound here too.

In the last two cases use the following split in
each axis, suppressing just that axis label.
The common derivative on $0,B$ is
$\partial_{x_0}+D_B$ in the notation of Orders.
For each $i$ in $B$ use
$$
 \partial_{x_i}=d^B_i+\frac{m_i}{m_B}
           \big((\partial_{x_0}+D_B)-\partial_{x_0}\big).            \tag{3}
$$
Keep the root and spectator normal derivatives.
After restriction each power of the common
derivative is an ordinary profile derivative
of the output. On a scalar its integral is
zero at positive order. On a field move it
into the label using the convention of
Symmetry §1 for $e_\nu$, spending the same
order in top. Split the new centered label
into $U$ and the separated null space. A term
without a null label is ready. For a null
output, use Contacts in $T$ to absorb a
nonempty collection of additional field
blocks of the complement. In this step give
the selected output the multiplicity $m_B$.
This is permitted since $T$ itself is unchanged
by multiplicities. Formula (2) with the
available top of that output in place of five
gives the bound $w_A+1$ including the derivatives
already spent, by additivity of $w_A-4$.

For the union $A$ a normal derivative of the
collapsed position of $B$ lifts on the original
test to
$$
   \partial_{x_0}+D_B-\frac{m_B}{m_A}
                                  (\partial_{x_0}+D_A)
    = (1-m_B/m_A)\partial_{x_0}
        +\sum_{\substack{i\in B\\\mathrm{positions}}} d_i^A .       \tag{4}
$$
At another collapsed block $L$ it lifts to
$D_L-(m_L/m_A)(\partial_{x_0}+D_A)$,
again normal. Earlier spectator directions
lift by Orders (2). Thus no common derivative
is left outside a field. This accounts also
for profiles originally differentiated at a
slot in a nonsingleton counterterm of $Z$.

For a fixed union $A$ the choices described
inside $A$ are independent of the partition
of its complement. The latter therefore sums
to $\widehat Z$ there, including the numerical
blocks. Moving the selected block to the front
costs the original shuffle of $A$, followed
by the signs of the two internal permutations:
a field output has the total parity of its
block and a number is even. The stress and
the operation in Jets (1) are even. This
proves the assertion at the start of §2.

## 3. One incident output, with no extra disjoint change

On the resulting representative list use
$T=T^\circ\widehat Z^{-1}$ by Covariance (5).
For a selected field output, the block of
$\widehat Z^{-1}$ containing it can add any
collection of the untouched $\widehat Z$
field blocks. Formula (4) and Orders (2)
still apply, with the selected multiplicity given
by the multiplicities of its spectators.
The extra available degree is the sum of
$w_L-4$ for blocks being added, less any
orders already used there. Thus the bound
at the enlarged union is again $w_A+1$
including the spent orders. A selected number
is integrated and cannot absorb anything.
On all positions outside the final selected
union we obtain the full composite
$\widehat Z^{-1}\widehat Z=1$. Indeed fix
the two partitions inside the union first.
On every other block the internal partitions
are unrestricted, with the same signs and
possible integrals as in Angular §3. The
inverse identity there cancels every
nonsingleton outside the union. This proves
the claimed form with one selected output
and all other original positions left
unchanged in $T^\circ$.

To determine the part with no $\partial_{x_0}$,
test on a plateau $f$ around the active list.
The stress shell is unchanged: no correction
of $\widehat Z$ involving the stress position
can cross the support gap of its derivative.
Ward (2) applied to the spectator expansion
is minus the common test derivative.
Translation commutes with $\widehat Z$
by constant coefficients, the chain rule
on the diagonal and integration on scalar
slots. So the two lines of Jets (1) sum to
zero on this test. As in Ward §1 a rule with
one selected output vanishing for all lists
has zero coefficients. Use induction on the
size of the list, with separated exterior
probes. On the total diagonal only one field
or a number survives and $T^\circ=T$ there
on the one remaining position. This proves
that the extra derivative order is at least
one. The divided tests and matrix of Jets (4)
give the coefficients including the numbers.
When using original cutoff products for this
evaluation keep the finite $Z$ maps of the
chosen continuum prescription on their tests.

Finally take the two angular tests of Jets §3.
The angular stress shell acts by the ordinary
spin and orbital action by Covariance (1).
The orbital test derivative cancels in Jets
(1). The same detection proves (1) here
for all multiplicities. For an empty spectator
list the insertion is zero by conservation
beside the exterior.

## 4. Returning to the original data

The coefficient rule respects restrictions
to sublists and graded permutations by the
construction and detection. The normal
coordinates, derivative order and degree
bounds are preserved by rotations.
Covariance (1) on the whole product, with
separated probes transformed too, gives
the tensor transformation of the coefficients
by uniqueness. The same argument applies to
the original reflection and internal symmetry
using the corresponding laws of $T^\circ$.

To recover the first line of Jets (1) in
the original products, apply Covariance (5)
to the entire list **including** the initial
stress, on the differentiated test. Terms
leaving that slot alone use the present
divergence rule with the transformed
spectator list. Terms merging it into a
larger block require the actual local
coefficients of $\widehat Z^{-1}\widehat U$
there, including the derivatives on the
original test. Apply (5) there separately
to the second line of Jets (1), after its
prescribed test operation. The equality
with Jets (2) follows from the two exact
product identities, and (4) of Jets detects
the unique resulting coefficients after
reduction in the original coordinates.
All these operations are finite at fixed
list and tops. The unchanged products in
each presentation still allow any number
of simultaneous stress divergences.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
