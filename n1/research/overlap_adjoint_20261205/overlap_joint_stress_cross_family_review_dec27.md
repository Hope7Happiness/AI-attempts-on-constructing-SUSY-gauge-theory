# Decision on E14.2 by a second model family: the normalized stress tensor and the translations

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Task overlap-adjoint-20261205. Adjoint overlap E14.2. Li Botao, operator. Claude Opus 5.6 (Anthropic), 27 December 2026 UTC. Input main **374accfa15cdbcd7e24c190d10a94b302ec89d05**.

This is an AI review. The authors of the thirteen proofs are OpenAI Codex agents (GPT family), the reviewer is Claude. Both work under the same operator. It is not a review by a person. The integrator asked for it in [PR 1022](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/1022), about the packet of [PR 1014](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/1014), head **8fdb7375d7aed6fbe3fbeacd5bd6b2e1e392685f**.

**Result.** I found no false statement in the thirteen proofs, and no gap in their own arguments. I accept them as
conditional statements.

| Question | Answer |
|---|---|
| Is the unchanged text of E14.2 met by the direct translation identity? | **Yes**, on the retained hierarchy of D10.2 |
| Does the text ask for a separate motion of single edges of a measured graph? | **No**, but the scope has to say that this is not shown, §3 |
| Does the text ask for the comparison with the displacement of E14.1? | **No** |

**Verdict: ACCEPT E14.2** for the adjoint overlap route, with the limits in §4. They should be copied into the record.
The verdict is for the family of [Selection](overlap_full_action_selection_dec26.md) (1)–(3): almost every reference
coupling, the selected periods and cutoffs, mass zero, trivial center background, spin antiperiodic on all four axes.
It is conditional on the packets cited and on their November inputs. No grade is changed here.

## 1. What was read

| Proof | Blob |
|---|---|
| [Freedom](overlap_joint_stress_freedom_dec27.md) | 556ddf606ea744dcd424d074ad8f2401c87b7893 |
| [Jets](overlap_joint_stress_jets_dec27.md) | 9ed6805a35efc5960c8a3c0f82d055fb0dea1b38 |
| [Transport](overlap_joint_stress_transport_dec27.md) | 6dd0765ca4a57fba179b3266357d5bb04c8edb5f |
| [Symmetric](overlap_joint_stress_symmetric_dec27.md) | 96c925efc533d89c3d398527d501033624f470b0 |
| [Measured](overlap_joint_stress_measured_dec27.md) | 4ce4f2a83f8b636b03723e37bc880a1b0f563936 |
| [Real](overlap_joint_stress_real_dec27.md) | 2963efb39779780601048ba6d19fcc145df15187 |
| [Polarization](overlap_joint_stress_polarization_dec27.md) | b06d62a15c79d3fa6c583de635cfc99502ed052b |
| [Strip](overlap_joint_stress_strip_dec27.md) | 40c69c612a2e1a577b0d0947da0c7f0fe7b9f679 |
| [Ends](overlap_joint_stress_ends_dec27.md) | 70b2c09524ae103d6f4f09968730a8ff6917d5c0 |
| [Surface](overlap_joint_stress_surface_dec27.md) | 017fbb06adc8c1a9036107fe507a005e3f1ee0c5 |
| [Prepared](overlap_joint_stress_prepared_dec27.md) | 9968e811981bda7224672023d0c50c130cc34489 |
| [Filter](overlap_joint_stress_filter_dec27.md) | aa3664da5e10754451ca3e77d5b57a7651e5b7f6 |
| [Uniform](overlap_joint_stress_uniform_dec27.md) | a75ececd62d3174de146215912c010306ad13002 |

Also read were the [scope note](overlap_joint_stress_scope_dec27.md), blob **e67beda8122b59576688459f924ff831d2b2d5a5**, and at their source the statements that the proofs use: [Algebra](overlap_supercharge_algebra_dec25.md) **5d6e73239bb2937d3225e85794f27910c7446791**, [Older fields](overlap_schedule_older_fields_dec26.md) **9619a59c52f07cfea9d24405b46bfa1a675e0575**, [Symmetry](overlap_schedule_symmetry_dec26.md) **3d37f7dc1b91786a7556e9a66f32785911267f97**, [Ward](overlap_full_action_ward_dec26.md) **607f2d52319db1f4cb2e03dc23d88e2f89852852**, [Orders](overlap_full_action_orders_dec26.md) **5abf7d1955d0baebcec3ca7903501f2fb9090f2a**, [Volume](overlap_joint_schedule_volume_dec26.md) **48faa6d0fc2eb97759fbc6e3de2f1ade5411e5a2** and [Energy](overlap_vacuum_energy_zero_dec26.md) **d87fb1310b7d3b671f2ba9de82f79f0a4be96c0a**. The clause is E14.2 in [the split](../../milestones/ordered_ward_1_10.json), blob **680f262861aad380d5eed4ce65ece0981bd57d8a**.

**How.** Two further Claude agents tried to refute the packet, one on the local identities, one on the operator
limits. I checked their findings and wrote this decision.

**Independence.** Algebra, Older fields, Symmetry, Operators and Energy are by the reviewer's family. For them this is
no second opinion. The OpenAI family reviewed them. For Energy this is [review
6512288511](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/882#pullrequestreview-6512288511),
which went through its Lemma 2. All thirteen proofs are by the OpenAI family, and this review judges those.

**Not checked.** The November manuscript and the older packets below the cited ones.

## 2. The clauses

| Clause | How it is met |
|---|---|
| "Construct the local renormalized stress tensor with a fixed normalization in the same continuum theory." | $\Theta=r\Theta^1$ is a field of the common functional. Its normalization is the unit translation flux. By Freedom (2) this fixes it up to two improvements, and up to nothing if it is symmetric. The number that can be added is fixed by the third clause. |
| "Prove its insertion translation Ward identities, including contacts and allowed improvement terms" | Jets (1)–(5) give the divergence beside any list of polynomial fields as a finite sum of contacts. The contacts are determined by the products. Transport and Symmetric write them with the frame rotations and a symmetric tensor. Measured adds the measured slots of D10.2. |
| "and identify its integrated action with the translation generators reconstructed in gate D" | Real, Surface and Prepared show that the averaged integrals of $\Theta$ converge to $H$ and $P$ of the reconstruction, strongly on a common core and in the strong resolvent sense. The normalization is fixed before the limit. |
| "Specify the physical vacuum-energy normalization needed by the supersymmetry algebra." | $m=-ae=0$ in the bracket of the charge and the current, by Energy (25). This is a property of the local current and not a shift of $H$. See remark 1 in §4. |
| "in the same continuum theory" | One functional, one choice of coupling and periods, for all of the above and for D08. |

**What was verified.** I list the points on which a mistake would have changed the verdict.

* **Freedom.** The number two of covariant maps from two-forms was computed again from the group with 192 elements.
  The two improvements are independent and conserved. The free stress is the only symmetric one with the given flux,
  and the comparison at short distance removes a multiple of it. The rank in Symmetry §8 is a lower bound from a
  prime. This is enough, since the null space is known from the other side.
* **Jets.** The substitution $\partial\to\partial+(\mathbf 1_{j=i}-m_j/m_A)p$ for the normal derivatives of
  $f(x_i)\Phi$ is right, with the binomial factors. At order zero the contacts cancel in each block by Ward (3). The
  probe monomials separate all other coefficients.
* **Transport and Symmetric.** The change of the positions has a triangular inverse on the full complement. The first
  antisymmetric contact is the spin generator with the right factor. I solved the linear equation for the symmetric
  tensor again, and found a solution of the stated degree.
* **Measured.** (3) follows from the absolute convergence in Evaluation (3) and from the rigid motion of the frame.
  The spins cancel in a contracted pair.
* **Real.** With the averaged profiles the term in $\Theta_{4j}$, the edge in time and the edge in space tend to zero
  on words that are bounded in energy. The rate is $N^{-1/2}$. The signs in $T^{00}=-\Theta_{44}$ and
  $T^{0j}=\mathrm i\Theta_{4j}$ agree with $H\ge0$.
* **Polarization, Strip, Ends, Surface.** The extension from the diagonal, the analytic strip, the moments at the end
  points and the count of the powers of $R$ are right.
* **Prepared, Filter, Uniform.** The resolvent limit uses a core that the exact translations preserve. It does not
  assume that the finite operators commute or have a common extension.

## 3. The two questions on scope

**Measured links.** Measured (1) covers the bounded functions of links and paths of the retained hierarchy, also where
their supports meet the stress. One should say what it contains. By Volume (3) the measure of the graph coefficient
stands outside the functional of the polynomial fields and does not depend on their positions. So the connected
function of $\Theta$ and of a measured holonomy is zero, and the identity for it is trivial. It moves the frame as a
whole. It is not a Ward identity for a path whose edges move separately, and not one for a renormalized loop.

Does E14.2 ask for this? I say no. The clause is on "insertion translation Ward identities" of the stress. A
translation moves an insertion as a whole. The independent motion of edges is a deformation of the observable, not a
translation. The hierarchy with measured graphs is the one that D06.2 and D08 were accepted for. E14.2 says "in the
same continuum theory" and does not enlarge it.

**The displacement of E14.1.** E14.1 is a statement at a mass $m\ge\beta^{-1/4}$ with its own coupling sequence, and
its record says that it "says nothing on E14.2". The text of E14 is an identity in the limit. It does not say that it
has to come from a displacement of the lattice variables. So the direct proof is allowed. It gives no identification
of the separate lattice pieces.

**Other readings.** If the integrator reads the clause such that measured edges have to move separately, or that the
lattice displacement has to converge to $\Theta$ with its contacts at mass zero, then E14.2 is on HOLD, and the
missing theorem is the one named.

## 4. Limits for the record, and remarks

Limits:

* Almost every reference coupling, and limits along the selected cutoffs and periods. No uniqueness of the limit, no
  vacuum sector and no gap.
* $e=0$ rests on Energy. There the packets are used with a color flux and periodic spin at a fixed period, by an
  argument on lifts. The other family accepted this argument in the review cited above. Nobody went through each
  packet again for this ensemble.
* No separate motion of the edges of a measured graph, and no renormalized loop.
* No comparison with the lattice displacement. No credit for E08, E10, E12, E13 or E16.
* The contacts exist, are local, have bounded degree and are determined by the products. No contact is computed.
* The classification of the freedom is for fields of dimension at most four.

Remarks on the text. None changes a statement.

1. Real §4, Prepared §2 and Freedom §4 say that a multiple of $\delta_{\mu\nu}$ is excluded by the divergence of its
   integral. This only ties the tensor of mean zero to $H\Omega=0$. It is not the third clause, since every theory has
   such a tensor. The third clause is $m=0$ in the bracket. The record should cite Algebra (23) and Energy (25) for
   it.
2. In Symmetric the tensor $\mathsf K$ is one covariant choice. It is unique for degree at most one only. For degrees
   two and three the homogeneous equation has 20 and 60 solutions.
3. Two choices are free and should be named together: the numbers $y_1,y_3$ of Freedom, and $\mathsf K$. In Freedom
   (2) the tensor is covariant under reflections for $y_1\in\mathrm i\mathbb R$ and $y_3\in\mathbb R$ only.
4. Rotation covariance in the simple form holds for the product $T^\circ$. For $T$ it holds after the change of
   variables of Transport.
5. Real §4 should cite Theorem 2 of Operators in place of (5), and Real §3 should take $t^\nu$ from §3 of Ward. In
   Real §1 a Euclidean word needs a time support below one quarter.
6. In Strip §2 the margin is $R/4-\rho_E$, so $R>8\rho_E$ is needed.

## 5. Finite check

    python3 -I -B -W error check_overlap_joint_stress_cross_family_review_dec27.py

[The program](check_overlap_joint_stress_cross_family_review_dec27.py) was written without the checker of the packet.
It makes 1329 exact comparisons with rational numbers: the character count in Freedom, the normal derivatives in Jets,
the change of variables in Transport, the equation in Symmetric with the numbers 20 and 60, the diagonal pairs in
Measured, the interpolation in Polarization and Ends, the averages in Real and the signs. It tests finite identities
and no estimate.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
