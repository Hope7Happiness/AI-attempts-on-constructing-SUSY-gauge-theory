# Scientific review of the inverse including equation directions

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E12.2,
E13.2 and E16.2. Li Botao, operator. OpenAI Codex GPT-6
/root wrote the proof. I am OpenAI Codex GPT-6
/root/heat_audit, a distinct same-family internal AI reviewer.
I also reviewed Planes and Flow.

**ACCEPT [Inverse §§1–3, (1)–(6)](overlap_dimension_four_inverse_dec27.md)**
at **61e94acd67b5cf80edba0475679ed38182c2cc8e**.
I checked all fourteen direct pins against disk and
**7ab583ee4d59ee99d5316f94993f18e6f8fe972c**.
Earlier inputs agree with main
**fa2f890aa4a1a41f19e956bf73db4257e8688d4c**.
I use [Comparison (1)–(5)](overlap_dimension_four_comparison_dec27.md)
**059e53b25251c0012c822f718b9d97aac76d3d14**
with its [separate review](overlap_dimension_four_comparison_review_dec27.md)
**e32acdffa37636b5147b789a3f2dac02fcf45357**.

Retain the assumptions of the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**,
§§7–16 and 118–120, especially Proposition 118.6 and
Lemma 118.7 on pp. 954–955, and the adjoint estimates.
Use the same massless adjoint Majorana overlap with periodic
fundamental $SU(2)$ links, four antiperiodic spin axes,
zero angle, trivial imposed center, all saturations and one
original vacuum denominator. The change is made on the
selected four-space products after the cutoff and subsequent
period limits at the same physical scale.

## 1. Can the stress images be fixed?

By [Planes (1)](overlap_dimension_four_planes_dec27.md)
**979fba2686e3c288d1874050027cc99cd451dcd0**
the bilinears and their profile derivatives give a
30-dimensional subspace $\mathcal L^i$ disjoint from
the 40-dimensional null space $\mathcal N_i$ in
$\mathcal V^i$. The quotient has dimension 75.
[Older fields Theorem 2](overlap_schedule_older_fields_dec26.md)
**9619a59c52f07cfea9d24405b46bfa1a675e0575**
gives an isomorphism of these quotients. The two low
matrices $U$ of [Matching (2), (6)](overlap_current_comparison_matching_dec26.md)
**9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**
are invertible and on a profile derivative the same
bilinear matrix acts before differentiation.

I tested the possible dependence of the ten symmetric
stress components in [Pair §1](overlap_schedule_pair_contact_dec27.md)
**4dbf7a9d6d18680eb6120b44600230a80212d871**
against [Ward numbers after (26)](overlap_ward_numbers_dec26.md)
**104952de812bf6e26c15c6c6e9cc9f2222f0ff49**.
Charge and inversion remove all undifferentiated
bilinears and the charged derivatives. In the free limit
the curvature term of the stress alone sees the nine
traceless components. I verified rank nine over the
rationals on all 21 unordered pairs of curvature planes
by polarizing the symmetric traceless part of the
Euclidean contraction of the two curvatures. The neutral
derivatives of the axial vector $R$ have just their trace
relation there, as checked in my
[Planes review §1](overlap_dimension_four_planes_review_dec27.md)
**837c85e57ce96b3a44f58e31822297ae93f943c2**.

For the two remaining scalar directions,
[Algebra (18), Theorems 3–4](overlap_supercharge_algebra_dec25.md)
**5d6e73239bb2937d3225e85794f27910c7446791**
uses the mixed coefficient $a$ and anomaly coefficients
$r,\bar r$. The matrix on the trace of $\Theta$ and
$\partial\!\cdot\!R$ has determinant
$$
 \det\begin{pmatrix}1&3/2\\1&-3/2\end{pmatrix}=-3 .
$$
The two outputs are $-\bar r F/a$ and $-r\bar F/a$.
Neither coefficient vanishes. Proportionality of the
two chiral fields would annihilate $F$ under both
chiral variations and hence under all translations,
contradicting its normalized nonzero free limit.
Thus all ten specified components are independent
modulo the lower and null spaces. The remaining number
of freely lifted quotient basis vectors is
$115-30-40-10=35$.

For any kernel isomorphism and lifts as in (1), a
vector killed by $B$ first has zero quotient class
and then vanishes by injectivity on the kernel.
This fixes all prescribed stress images with their
actual representatives. Hereafter the map $r$ means
the separated identification of Older fields.
On quotienting by $\mathcal L^i$ instead, $B$ gives
an invertible $85$-dimensional matrix $B_4$.
The off-diagonal differential block of (2) cancels
on both sides by
$$
 \begin{aligned}
 U(-U^{-1}B_{34}B_4^{-1})+B_{34}B_4^{-1}&=0,\\
 U^{-1}B_{34}+(-U^{-1}B_{34}B_4^{-1})B_4&=0 .
 \end{aligned}
$$
No derivative commutation between unrelated matrices
or inverse differentiation is required.

## 2. Conjugation

[Stencils §2](overlap_dimension_four_stencils_dec27.md)
**8b1d81a1c0ab3a65a4de21e7a34e29d429e23149**
and [Reflection §5, (13)–(14)](overlap_schedule_reflection_dec26.md)
**beb174559c379ad9e4ffc9b8e89671e49aeee1ba**
use the same stencil actions including spinor reversal,
axis signs and the real profile derivatives. The two
ambient spaces therefore have equal representations.
Older fields Theorem 2(c) yields equal quotient
representations. On the underlying real spaces adjoin
the phase circle with reflection inverting phases.
Compactness splits both sequences and cancellation of
each real irreducible gives an intertwiner on the kernels.
Commuting with the phase $\mathrm i$ forces complex
linearity. The common low lifts and any prescribed
equivariant stress lifts are kept by splitting their
invariant subspaces first.

The auxiliary circle only enforces linearity here.
Averaging the nonlinear contact identities uses the actual
signed spin permutations and reflection conjugations.
The equations are linear in the chosen contact maps and
the group carries the full products to the transformed
ones. For prescribed lifts equivariant only modulo nulls,
the transported action in §1 of Inverse is essential.
Literal equivariance of such lifts does not follow.

## 3. Centering, the sign and the inverse

Subtracting the two singleton means changes $D'$ by
the second mean on $\Psi$ minus the first mean on the
original inputs. Its singleton part is zero by the
one-point identity. In
[Null operators (3)–(7), Proposition 1](overlap_schedule_null_operators_dec26.md)
**bd745e458279910f444eaa5ad59139a968b680b9**
the distinguished null insertion may have a scalar
mean before centering. [Contacts §4](overlap_full_action_contacts_dec26.md)
**8bfeb1bac0f827d795692e19a75b7237e6197959**
removes that constant and adds the means of the
field outputs to their numbers. Thus both $X$ and
$b$ in (3) start in positive ordinary degree.

Comparison §3 implies that each difference between
the prescribed lift and the projected singleton lies in
$\mathcal N_2$. Each occurs with one weight-four source,
even and of positive degree. Its $\xi$ term restores
precisely the desired linear difference. At higher
degree $l$, the argument of $X,b$ enters only through
degree $l-1$, as in [Flow (2)](overlap_dimension_four_flow_dec27.md)
**1aced2b0d770cb076a955e07a2a9d94aa9c2a93e**.
For each summand of (4) the derivative after removing
the common exponential is
$$
       -b[\Psi(t)]Z^2[\Psi(t)]
       +\partial_{\xi-X[\Psi(t)]} Z^2[\Psi(t)]=0 .
$$
The direction is evaluated at the running argument.
There is no derivative of the direction in this formula.
This checks the reverse sign relative to null elimination.
The limiting form of [Finite Equations (1)–(4)](overlap_dimension_four_equations_dec27.md)
**e274999cd9f2af8bd57680f3514074f4d4e91ee5**
on its projected basis suffices. No convergence of the
unmodified finite null coefficients is required.

At every composition Stencils (5) adds the inner
profile orders and [Orders (1)–(2)](overlap_full_action_orders_dec26.md)
**5abf7d1955d0baebcec3ca7903501f2fb9090f2a**
retains derivatives on whole grouped tests. In
$B^{-1}$ the one possible extra derivative maps a
weight-four output to a bilinear, with $3+1=4$.
Since the nonlinear part begins at degree two, inverse
recursion in each direction determines a unique answer.
Composing the resulting right and left inverses gives
their equality. The numerical contributions cancel by
$-\widetilde D\circ\widetilde\Psi^{-1}$.

In (6) the linear part is the identity. The extension
leaves each higher independent label fixed while retaining
it inside the outer completed product. The allowed older
changes of [Minimal (3)–(4)](overlap_coinciding_ward_dec25.md)
**f8ccf51ae90be2654efbbb4f0c8cd2cd20f25d74**
are composed on the indicated independent sources with
the same bound. A bilinear derivative acts by the negative
profile derivative in its slot. There is no separate
source with freely reassigned derivative contacts here.

## 4. Checks and choice

I tested three integer models of the full splitting with
different lifts and kernel matrices. Both compositions
agreed on all 115 basis vectors in each model, 690 checks.
All 120 null images and 30 prescribed stress images matched.
At 72 choices of derivative symbols and inputs the two
source inverses also composed to the identity. I tested
five nonlinear lifts with three even top positions, one
bilinear and six odd positions in a rational square-zero
algebra. Both inverse compositions and the scalar
exponential cancellation held. These are finite models.

The projected coefficients are fixed for the specified
low identification, complements and normal coordinates.
Separated tests cannot select the kernel isomorphism.
The compensating contacts preserve completed product
values for each such choice. No matching of arbitrary
bare equations, grade or formal verification is asserted.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026 UTC.
