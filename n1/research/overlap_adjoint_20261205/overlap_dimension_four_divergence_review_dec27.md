# Scientific review of current contacts with stress insertions

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/folded_review, a distinct
same-family internal AI reviewer. My prior reviews on this
branch include Stencils, Comparison, individual stress
terms, Volume, Calibration, Batches and Stability.

**ACCEPT [Divergence §§1–4, (1)–(7)](overlap_dimension_four_divergence_dec27.md)**
at **71d640ee932dc2de52bf463b869c987f9352bda4**.
I matched the twenty-eight inputs and six checks below
to **d01eb8ae7d582e17815209c4341df5e5f988ccfc**.

I checked the joint insertion and support input of the
[November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6, (118.17) and Lemma 118.7,
pp. 954–955. Assume the stated November and adjoint
estimates on the massless SU(2) adjoint Majorana
overlap with periodic fundamental links, antiperiodic
spin on all four axes, trivial imposed center,
zero angle, all saturated terms and one vacuum
denominator. Use the selection with $e=0$, cutoff
limit at fixed period followed by the selected
period limit at fixed physical scale.

## 1. Odd projection and tests

In the profile coordinates of Contacts, the odd space
of Older fields (1) has dimension $24+96+196=316$.
Lemma 1 gives null dimension 136 and zero intersection
with the 24 undifferentiated columns. The projection
of the null plane onto the remaining 292 coordinates
is therefore injective. A complement to that image
has dimension 156. Adjoining $V_{7/2}$ gives the
required dimension 180.

For the normal order zero field coefficient $v_A$
at top $9/2$, use the fixed projection $\pi$ onto the
null plane along this complement. At the mesh ratio
$M=a_0/a_q$, Higher (2) permits growth $M^{1+\epsilon}$
in the undifferentiated $V_{7/2}$ part. Projection
kills that entire part. Both the derivative cost
and the independent top cost use
$$
 \frac92-\frac72-1=\frac92-\frac92=0.
$$
Thus $|\pi v_A|\le C_\epsilon M^\epsilon$ including
the lower components of the projected vector.
There is no assumption that the projection kills
all first derivatives. First normal order leaves
only $V_{7/2}$ and odd parity forbids numbers.

With an empty spectator in Older fields Theorem 3,
the centered field on each positive-time profile
belongs to the closed span of separated words of
the 30 low fields and the identity. Vanishing of all
the reflected pairings puts it in the null space
by Lemma 1. This detects the chosen complement.
In each normal chart the divided monomial with a
cutoff constant near zero has derivative one only
at the selected multi-index, zero at all others
at the origin. Choose the chart support small
enough to keep the exterior gap. In even parity
the identity reading separates the remaining
number after the centered part has been read.
The ordinary uncentered matrix $P$ consequently
admits a fixed square invertible choice.

## 2. Projection before each calibration

For one $9/2$ input, $j$ additional odd low fields,
$b$ bilinears and any number of weight-four inputs,
the block top is $9/2-j/2-b$. Top $9/2$ requires
$j=b=0$. Top four in a block using that input
requires $j=1,b=0$, where Planes applies. A block
without this input has top at most four. In a
disjoint partition there is at most one output
of top $9/2$. Stencils (5) uses only addition of
the dimension deficits and derivative orders.
The same inequality applies to each further
contact. A null of odd top has already consumed
the higher position. For an even null, at most
one such position is left. Distinct square-zero
source variables enforce these restrictions
through every composition.

In Higher (7) an odd direction has an odd profile
$f_A$ with its original sources in order. The
resulting source derivative is even. With $X,b$
the conjugated field and number contacts,
$\xi$ the singleton direction and $\Sigma,s$
the precomposing maps, the contribution is
$$
 e^{-s}\frac{d}{dt}(e^s Z[\Sigma])
     =b Z[\Sigma]-\partial_\xi Z[\Sigma]
                 +\partial_{X[\Sigma]} Z[\Sigma]=0.
$$
At degree $l=|A|$ the vector change is $-\xi$.
The scalar change is the actual mean on $f_A$,
zero for odd parity. At total degree $k$ the
ordinary source argument on the right uses only
degrees through $k-l$. All losses on the
inner maps can therefore be divided over a finite
number of factors.

For example, after merging positions 1 and 2,
the normal derivative difference between the two
remaining positions lifts along one frame axis to
$$
 \partial_1+\partial_2-\partial_3
   =\frac13(\partial_1+\partial_2+\partial_3)
     +\frac23(\partial_1+\partial_2-2\partial_3).
$$
The first term differentiates the common profile
at the three-position barycenter. Its odd field
can have a null projection. This checks why
§2 projects immediately before the next degree
is read. The current projection and the adjustment
Higher (11) preserve all smaller degrees. Higher
(9) compares the tested whole difference after
the proper blocks agree. Higher (10) then bounds
the adjustment by $C_\epsilon M^{-1/8+\epsilon}$.
The power is preserved by acting on the previous
whole approximation on shorter lists. Blocks
without the higher input retain the earlier
matrices and averaged solutions. Projection
does not discard a differentiated term inside
the separated multiplier.

## 3. Contact extraction

The contracted label of Symmetry Lemma 1(a) uses
the positive derivative on the profile, before
all local restrictions and pair factors. Begin
with Null operators (5)–(6), (12). Splitting off
a null field in an incident output contributes
its mean at the same set. Every other term uses
at least one new position. At fixed root $x_0$
the new normal derivatives act on the new positions.
Thus old orders remain spent and the available top
changes by the new dimension deficits. This gives
a finite induction with (4). A derivative already
inside an output acts on the whole restricted
profile. A common derivative of an integrated
number vanishes by compact support. Centering
adds $+\nu(c_{A,\beta})$ to the number.

For disjoint incident subsets $A,B$ of the
spectator list $I$, use the odd shuffle sign
$\epsilon$ of Jets. The two ways of moving
the subsets first give
$$
 \begin{aligned}
 &\epsilon(A,I\setminus A)
   \epsilon(B,I\setminus(A\cup B))\\
 &\qquad=\epsilon(A\cup B,I\setminus(A\cup B))
                        \epsilon(A,B).
 \end{aligned}
$$
The last sign is internal to the enlarged
coefficient. The divergent current stays first.
For $m$ odd active variables and $n$ odd probes
the relative source conversion is
$$
 (-1)^{\binom{m+n}{2}+\binom{(m\bmod 2)+n}{2}}
                =(-1)^{\binom m2}.
$$
This agrees with Comparison and the current
exchange in Pair. On a flux test constant near
the spectator support the current derivative
has separated support. The normal derivative
of the spectator profile may survive. Thus
Symmetry determines the stated combination
of jets, with zero additional vacuum number
at $e=0$.

On a fixed incident set subtract its proper
terms first. The surviving coefficient is read
by $P$ with the fixed-root normal monomials.
For each proper term insert the product with
its approximate coefficient and exact shorter
product between the two evaluations. The first
difference uses the bounded approximate
coefficient and Higher (3) on the shorter list.
The second uses its inductive coefficient error
and the fixed exact product. The list meets
the one-higher-input restriction of §2.
The current derivative costs one fixed test
order. Multiplication by $P^{-1}$ proves (7)
with no growing bare coefficient multiplying
the error.

With $m$ incident stresses the number of odd
coordinates is $180+24\cdot4m$, giving 276 and
372 for one and two. Adding one incident current
leaves 75 order-zero even coordinates, $24(m+1)$
first normal coordinates and
$\binom{4(m+1)+4}{4}$ integrated coordinates.
These count allowed jets before symmetries.

Positive support gaps exclude cross-group
contacts. Reflected copies use conjugation and
the reversed word. Slab (2)–(3) transfer the
identity tested between dense separated words
to the bounded operators with both margins.
Sectors applies to the whole errors, and
Evaluation acts jointly on the measured
positions. The result concerns fixed finite
lists, the indicated selected functional and
a fixed admissible change with unchanged
singletons. It supplies neither a uniform
bound in multiplicity nor separate limits
for the microscopic variation terms.

## 4. Controls and proof inputs

All six checks passed.

* [Older fields](check_overlap_schedule_older_fields_dec26.py)
  **68f7226524d61a2c2e3ec2e79441e18e8c3f41a7**.
* [Null operators](check_overlap_schedule_null_operators_dec26.py)
  **50c2814e1ace45d3d71e2d704d7c68df0b4bce1b**.
* [Symmetry](check_overlap_schedule_symmetry_dec26.py)
  **2d2e46cacb66738f05bee529bd5ceaa7a40e8e2e**.
* [Pair](check_overlap_schedule_pair_contact_dec27.py)
  **f5ccbdae52fc604420fbae1e96a955798446419b**.
* [Full action](check_overlap_full_action_dec26.py)
  **f5cb0ce1b19e16584200b835afeeafb0175ecb51**.
* [Joint stress](check_overlap_joint_stress_dec27.py)
  **9dba10684db9691d54f246d9142298a90094bb25**.

Independent exact controls covered 3,279 block
tops, 19,235 weighted substitutions, 100 derivative
lifts, 292,488 nested shuffle signs, 676 exterior
conversions, 21,590 recursive incident recoveries
and 38,261 integrated jets. In a polynomial model
linear in an odd source, all 3,456 flow steps
preserved the full reading. Deleting only the
projected coordinate changed the next degree.
The finite models check the algebra. Probe
separation in the physical theory uses the
inputs above.

I used the following proof versions.

* [Stencils §§3–4, (5)](overlap_dimension_four_stencils_dec27.md)
  **8b1d81a1c0ab3a65a4de21e7a34e29d429e23149**.
* [Planes §§1–3, (1)–(4)](overlap_dimension_four_planes_dec27.md)
  **979fba2686e3c288d1874050027cc99cd451dcd0**.
* [Flow §1, (2)](overlap_dimension_four_flow_dec27.md)
  **1aced2b0d770cb076a955e07a2a9d94aa9c2a93e**.
* [Comparison §§1–3, (1)–(5)](overlap_dimension_four_comparison_dec27.md)
  **059e53b25251c0012c822f718b9d97aac76d3d14**.
* [Inverse §§2–3, (3)–(6)](overlap_dimension_four_inverse_dec27.md)
  **61e94acd67b5cf80edba0475679ed38182c2cc8e**.
* [Null operators (1)–(12), Theorem 1 and Proposition 1](overlap_schedule_null_operators_dec26.md)
  **bd745e458279910f444eaa5ad59139a968b680b9**.
* [Orders §§1–2, (1)–(4)](overlap_full_action_orders_dec26.md)
  **5abf7d1955d0baebcec3ca7903501f2fb9090f2a**.
* [Contacts §§1–4, (1)–(7)](overlap_full_action_contacts_dec26.md)
  **8bfeb1bac0f827d795692e19a75b7237e6197959**.
* [Reflection §5, (13)–(14)](overlap_schedule_reflection_dec26.md)
  **beb174559c379ad9e4ffc9b8e89671e49aeee1ba**.
* [Separation §1, (1)](overlap_dimension_four_separation_dec27.md)
  **cacbe29b11589ba46b46b6a466c998cac785a9ef**.
* [Tuning §§1–5, (1)–(9)](overlap_dimension_four_tuning_dec27.md)
  **1b545525fcc98ddd1f6e21da4fd9fce570d5c25b**.
* [Numbers (1)–(7)](overlap_dimension_four_numbers_dec27.md)
  **8e8a8195463204d1f36d2e93d6d8deba526de73f**.
* [Volume §§1–6, (1)–(9)](overlap_dimension_four_volume_dec27.md)
  **3c92ee439af322716b14d5bf81bbfe63c4451c87**.
* [Sectors §§1–4, (1)–(7)](overlap_dimension_four_sectors_dec27.md)
  **70ea52c6917bcfa1e91eb9951500127561852a50**.
* [Calibration §§1–5, (1)–(10)](overlap_dimension_four_calibration_dec27.md)
  **005e1429218d42647c56bf88729d238c50d185de**.
* [Slab §§1–3, (1)–(5)](overlap_diagonal_density_slab_dec26.md)
  **3baf44b89977cfbce4ebb808ea7e96fdb85e9341**.
* [Fibers §§1–3, (1)–(6)](overlap_diagonal_density_fibers_dec26.md)
  **8b774d4f37e5013115ad45d2af33023fc6f9d25b**.
* [Evaluation §§1–4, (1)–(4)](overlap_joint_covariance_evaluation_dec27.md)
  **b05723c06ecd352845b0eed53e1d945ec387f16e**.
* [Batches §5](overlap_dimension_four_batches_dec27.md)
  **ba74552ecbb592d43686ca57ebbec53f13af80ee**.
* [Higher §§1–5, (1)–(11)](overlap_dimension_four_higher_dec27.md)
  **b448f04f8c820d78d8810906af272f5c8cb17be9**.
* [Older fields §1, (1), Lemma 1 and Theorem 3](overlap_schedule_older_fields_dec26.md)
  **9619a59c52f07cfea9d24405b46bfa1a675e0575**.
* [Field equations §§3–4, (12)–(18a)](overlap_schedule_field_equations_dec26.md)
  **674823e519b703f01a1f50f78ac91f3258a65b38**.
* [Symmetry §§1–2, Lemma 1](overlap_schedule_symmetry_dec26.md)
  **3d37f7dc1b91786a7556e9a66f32785911267f97**.
* [Selection §§1–2](overlap_full_action_selection_dec26.md)
  **c47c278f5e4a4b6394f08b686e5bd419a4420732**.
* [Pair (1)–(5), Theorems 1–4](overlap_schedule_pair_contact_dec27.md)
  **4dbf7a9d6d18680eb6120b44600230a80212d871**.
* [Current contacts (1)–(3), (11)–(13) and §5](overlap_current_contacts_dec26.md)
  **45912f1080e1fef6680f00a638a5fa509117777d**.
* [Flux §1, (1)](overlap_full_action_flux_dec26.md)
  **9316e4b64ba9e0dbcae94c8efed73b8657c4bad3**.
* [Jets §2, (3)–(4)](overlap_joint_stress_jets_dec27.md)
  **9ed6805a35efc5960c8a3c0f82d055fb0dea1b38**.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
