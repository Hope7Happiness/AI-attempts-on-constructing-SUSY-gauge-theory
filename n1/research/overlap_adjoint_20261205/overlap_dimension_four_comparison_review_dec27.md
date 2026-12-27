# Scientific review of the comparison on all collisions through dimension four

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E12.2, E13.2, E15.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/folded_review, a distinct
same-family internal AI reviewer. I also reviewed Stencils
and the finite Ward identity in this comparison.

**ACCEPT [Comparison §§1–4, (1)–(5)](overlap_dimension_four_comparison_dec27.md)**
at **059e53b25251c0012c822f718b9d97aac76d3d14**.
The initial **c6da66571b0cc3752622ff9770b91b5aee3918ec**
needed a qualification on uniqueness. Composing with
fermion parity changes every odd singleton and preserves
the scalar functional. The revision
**5146e6a180cd399826a8279ffd128a62bd575df0**
fixed the low singleton data explicitly. I checked the
sign and quotient clarifications in
**82dee2556ba80a0c2c2baa5807c60c1dcdab5ba5**
and verified the final display correction.
All thirteen direct pins and four additional inputs
match **c5d65ecc63b5d24383236a2a23c51a74610eb774**.
The inputs predating this branch also match main
**fa2f890aa4a1a41f19e956bf73db4257e8688d4c**.

I checked the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6, (118.17) and Lemma 118.7 on
pp. 954–955 for transfer of the ordered insertion
and support. Assume the specified November and
adjoint results on the massless SU(2) adjoint
Majorana overlap, four antiperiodic spin axes,
periodic links, trivial imposed center, zero angle,
all saturated terms and one vacuum denominator.

## 1. Selection and arbitrary fixed degree

[Selection §2](overlap_full_action_selection_dec26.md)
**c47c278f5e4a4b6394f08b686e5bd419a4420732**
retains the older limits under the common depth
and period refinements. [Old products Theorems 2, 4](overlap_composite_products_dec25.md)
**cbd49ed9fdf7295ae6f73b539d1163f0c75be4c6**
give fixed-period bounds and convergence first,
then bounds on the cutoff limits and the selected
volume limit. [Minimal Lemma 1](overlap_coinciding_ward_dec25.md)
**f8ccf51ae90be2654efbbb4f0c8cd2cd20f25d74**
retains these statements with its (5), the bare
mesh scalar rule and singleton means. Its positive
loss can be chosen separately at every fixed degree.
The restriction to at most two weight-four labels
is in the subsequent cluster lemma, unused here.
The construction uses the same terms on a sublist.

On the common side [Limits §§1–4](overlap_schedule_limits_dec26.md)
**6cb1cb6755310124994ad9b99596bf95b2c66336**
and [Translations (5) and §3](overlap_schedule_translations_dec26.md)
**5f988c639db34254db83b538ce41e709b3d2a66e**
supply the corresponding bounds with the actual
scalar average. At every degree the logarithms
are finite sums of products on disjoint argument
sets. Smoothly localized Fourier series therefore
extend convergence to joint compact tests in both
steps. Normal and tangential derivatives require
only a fixed increase of test order. Support boxes
can be chosen with the given exterior margins.

## 2. Proper subsets and the sign of the flow

[Stencils (1)–(2)](overlap_dimension_four_stencils_dec27.md)
**8b1d81a1c0ab3a65a4de21e7a34e29d429e23149**
starts the comparison at one microscopic mesh.
In [Planes (2)–(4)](overlap_dimension_four_planes_dec27.md)
**979fba2686e3c288d1874050027cc99cd451dcd0**
the projection kills the entire bilinear space
including profile derivatives. Each removed
direction $n_B$ in [Flow (2)–(5)](overlap_dimension_four_flow_dec27.md)
**1aced2b0d770cb076a955e07a2a9d94aa9c2a93e**
thus costs only the top polynomial coordinate.
With $M=a_0/a_N$ in the second integration,
the bound $C_\epsilon M^\epsilon$ for every
$\epsilon>0$ propagates there since an output
of weight four requires ordinary arguments all
of weight four, without derivatives.

For the active set $A$ suppose precisely the
finished coefficients on its nonempty proper
subsets are bounded. At a subset $I$ of size $m$
the step on $k$ positions uses ordinary inputs
on subsets of size at most $m-k$. The direct
translation at $k=m$ is already bounded by the
estimate on $n_I$. At $m=1$ there is only this
translation. At larger $m$ the induction bounds
all full and partial increments, distributing
the positive loss among their factors. Subtracting
the full increments from the bounded endpoint
and restoring the partial increments proves
Flow (3) without any bound on the endpoint at $A$.

With the direction held fixed as in
[Null operators (2)–(3)](overlap_schedule_null_operators_dec26.md)
**bd745e458279910f444eaa5ad59139a968b680b9**
each summand of the derivative of $D+K_N^2[\Psi]$
is $b-\partial_{\xi-X}K_N^2=-\mathcal E$ by
[Equations (1)–(4)](overlap_dimension_four_equations_dec27.md)
**e274999cd9f2af8bd57680f3514074f4d4e91ee5**.
Every nonzero distinguished set consumes at least
one active position. The remaining ordinary inputs
use only proper active subsets and bounded low
singletons at separated test positions. No numerical
exponent or unresolved vector multiplies the error.

## 3. Recovering the active coefficient

Choose fixed old test vectors using the inverse
of the limiting low map $U$. By [Matching (2), (6)](overlap_current_comparison_matching_dec26.md)
**9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**
their actual images under $U_{d,N}$ converge on
the chosen sequences with bounded coefficients.
The profiles and supports stay fixed. A local
block meeting a test and any other position
vanishes, including every derivative on that
diagonal. The exterior functional still contains
all correlations of the test fields.

In the difference of logarithms the full active
monomial squares to zero and kills every positive
active degree. Its coefficient thus uses exactly
one derivative at the exterior source. Multiplying
by $Z_N^2[\zeta']$ cancels that derivative's inverse
and restores ordinary expectations, with a bounded
cost on every exterior coefficient. Let $m,n$ count
the odd labels in the active and exterior lists,
respectively. Put $p=m\bmod2$. Then
$$
 \binom{m+n}{2}+\binom{p+n}{2}
 =\binom m2+2\binom n2+(m+p)n .
$$
This gives precisely the active conversion of
[Low contacts, Source order and §4](overlap_current_comparison_contacts_dec26.md)
**4672fd94a4703353106bbe6690ebfc8e80f1a6c3**
including the number when $p=0$. Moving an
active block across any exterior odd letter
also has the same parity before and after collapse.

By [Older fields Theorems 2–3](overlap_schedule_older_fields_dec26.md)
**9619a59c52f07cfea9d24405b46bfa1a675e0575**
the separated low words detect centered fields
in the complement. The identity detects the
remaining number. The divided normal monomials
in Planes isolate every allowed jet.
[Orders (1)–(2)](overlap_full_action_orders_dec26.md)
**5abf7d1955d0baebcec3ca7903501f2fb9090f2a**
preserves derivative count under the common
coordinate changes. Thus the square matrix has
a bounded inverse eventually in the stated order.
For $0<\epsilon<1/20$ the error in (5) vanishes
at fixed period. Taking the period limit afterwards
proves the induction. No rate for the testing column
is required.

With $U$, its zero numerical difference, the
complements and normal coordinates fixed, the
first differing block of two solutions is killed
by this invertible matrix. This proves uniqueness.
The centered even map has kernel dimension 40
on the 115 input coordinates. Its induced map
on the two 75-dimensional quotients is invertible.
The count at two weight-four positions is
$75+24+70=169$. No convergence of the original
bare substitution follows.

I reran [Old products checks](check_overlap_composite_products_dec25.py)
**102cb542c0f9fdb94f8743463c0c242be1b01e4f**,
[Low checks](check_overlap_current_comparison_dec26.py)
**7f1a74a6400ffa176dea36be5ae57026833c6d38**
and [Null operator checks](check_overlap_schedule_null_operators_dec26.py)
**50c2814e1ace45d3d71e2d704d7c68df0b4bce1b**.
All passed, including numerical controls, 13 tests
and 2,877 comparisons. Independent exact controls
covered 4,032 exterior coefficients and signs,
55 triangular flow steps with reverse reconstruction
and 24 normal jet counts.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
