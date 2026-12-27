# Independent review of the separate gluino count

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/folded_review, a distinct same-family
internal AI reviewer. I also reviewed earlier inputs including
Transport, Weak graph, Incidence and Spin.

**ACCEPT** [Count (1)–(10)](overlap_variation_count_dec27.md)
**2e02a19713473f704c75dd4fd88e9b0fb9b8089c**
at **d3e6bd0eede4f6378c72c015672774fbaeac18cb**, tree
**cb82ec05098386ed55351f785a1eb9ea6d42142b**, input
**776c61b382e7eacb6d744af5aac18e7fc9bce087**.
I checked the 29 direct local inputs below at both commits and the
[November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
I assume the cited estimates including November §§7–16, 118–120.
Proposition 118.6 and Lemma 118.7 on pp. 954–955 require the
same substitutions at overlapping reads. No grade action.

Keep the selected massless four-axis antiperiodic adjoint Majorana
half-overlap, periodic fundamental $SU(2)$ links, zero angle, trivial
imposed center, the original vacuum and every saturation. First fix
the observing level $s$ and period $d$ and remove the cutoff $N$.
The subsequent period limit uses the selected local observations.

## 1. What the derivation counts

For the centered letter $\psi=\lambda+\chi$, the left derivatives
$\partial_a$ act on the combined algebra with sources in front.
Write $g$ for the scalar test and $P$ for $1,P_+,P_-$.
The spin contraction $K=gPC^{-1}$ of Euler is skew since
$P^TC=CP$ and $C^T=-C$ for the charge matrix $C$.
For the even physical exponent $S$ with all signed numbers,
$$
 \partial_b\partial_a e^S
 =\big(\partial_b\partial_a S-(\partial_a S)(\partial_b S)\big)e^S.
$$
Both orders of a skew pair occur. The single physical row has one
trace and acts by $\delta_{gP}-K^{ab}\partial_b\partial_a$.
The auxiliary row supplies the positive second derivative.

The singleton matrix $C^2$ of Matching carries reference vectors
to raw coefficients. Thus $C^2 n_N(P)=n(P)C^2$ cancels the
singleton in (2), including its exact scale factors. Each numerical
term is acted on at every position, with the derivatives taken
**after** multiplication of that test by $g$.

For $m$ odd labels and $b$ bilinears the top is $4-m/2-b$.
Only $(m,b)=(2,0)$ allows a nonsingleton field, of weight three
and with no test derivative. The map $H^2$ takes the two scheme
two inputs once, in field order with the raw pair units restored.
Its coefficient in the ordered sources has one extra minus sign.
For $P_+$ the two positive inputs give $2H^2-n(P_+)H^2$,
twice its negative pair component. Two negative inputs give
$-n(P_+)H^2$, minus twice its positive pair component. Opposite
charges give a mixed pair and zero difference. The total count
gives $2H^2-2H^2=0$, so $P_-$ reverses these discrepancies.
The two same-chirality bilinears have equal charge modulo four.
Discarding (3) for a repeated charge would require more.

## 2. Equalities at the microscopic site and reverse estimates

One deletion from each of two bilinears leaves the adjoint
metric on their surviving letters. For a clover and one letter,
deletion leaves the clover at the test site. The color identity
and site delta in $K$ therefore give exactly $X\cdot X$,
$F_p\cdot X$ or $F_p\cdot F_l$, where $X$ is the raw centered
letter and $p,l$ are clover planes. There is a single site sum.
Within one stencil the only double hit is numerical.

The 21 normalized clover products and 64 normalized bilinears
with one centered covariant difference give identity readings
at weight four. They span the bare stencil choices of Fields
(4) there, since moving the differentiated odd letter to the
second place uses antisymmetry. Thus the right inverse on
these stencils gives the actual two clovers, with no zero-reading
remainder. No mask occurs at $N$.

Let $M=a_0/a_N$ in the mesh spacings. Deleting two spinors
costs the two inverse spin weights, covered by Step (3)–(4).
For incoming weights $w,w'$ the surviving weight is
$w''=w+w'-3$. Products (6) with smaller preliminary losses
gives $C_\eta M^{w''-5+\eta}$ per site for arbitrarily small
$\eta>0$. Columns (7) reverses the ordered lift by the steps
$L^4\mathcal M_s$ with $L=a_s/a_{s+1}$. For a single test
use the proof in [Schedule field equations §3](overlap_schedule_field_equations_dec26.md)
**674823e519b703f01a1f50f78ac91f3258a65b38**
cited by Older fields. Its fine site is within $C a_s$ of
its ancestor. Expansion of a parent monomial at a child
therefore gives $L^{-1}$ for one derivative in units of
$a_s$. Merely changing units in a general multiple-test
bound could lose the factor $b_s^2$ from $\rho_s=b_s^2a_s$.

For weights three and $7/2$ the step costs at most the
pre-ratio constant times $L^{4-w''}$. On the constant jet
of $F_p\cdot F_l$, charge excludes both charged bilinears.
The remaining neutral axial vector is odd under the proper
inversion of all four axes, while the two clovers are even.
The signed average, the equivariant step and uniqueness of
Columns (4) preserve these restrictions at every level.
In Columns (6) a previously differentiated test keeps at
least that derivative. Thus only weight four and the 24
bilinear derivative slots are needed on this subspace. Their
powers are $L^4 L^{-4}=1$ and $L^4 L^{-3}L^{-1}=1$.
Breaking (1) absorbs the product of the pre-ratio constants.
The resulting physical vector is bounded by
$$
 C_\eta M^{w''-5+\eta} M^{4-w''+\eta}
 = C_\eta M^{-1+2\eta}.
$$

## 3. The scalar recursion

Products §1 includes full formal columns. [Derivatives §4](overlap_schedule_derivatives_dec26.md)
**fbdcb76d2c635202ced943ba9b9ca62f88abf29e**
retains them for internal inversion. Use the estimate of
Limits (1) by its proof from Products (6), scalar remainders
and the fixed lower levels, all valid on the full columns.
Only this bound is needed for the vanishing terms.
A profile derivative of a bilinear can be tested directly
on the differentiated profile. No separated-point quotient
is imposed at a collision.

For a new label $O$ and remaining list $A$, select its block
in the exponential. The singleton block gives exactly
$T_N(O)T_N(O_A)$, since $S_{\{O\}}$ already includes its
number. Moving every larger incident block to the other
side gives (8), once for each nonempty subset with the
corresponding source permutation. The original bare
singleton also requires subtracting its signed number.
A numerical incident block is kept against the complementary
product and never passed into a further estimate.
Translations (5)–(6) acts on the exponent by such numbers
with the same sublist rule. All consumed labels in one term
use one common position. This gives multiplication by the
signed numerical polynomial $\mathsf n_N^\chi$ independently
of the output.

For an incident block with $m$ more odd and $b$ more even
labels the possible nonscalar extensions are exactly
$$
 \begin{array}{c|c|c}
 w_O &(m,b)&w_O-m/2-b\\ \hline
 4&(1,0)&7/2\\
 4&(2,0),(0,1)&3\\
 7/2&(1,0)&3
 \end{array}
$$
Each saturates the minimum weight of its parity.
Consequently the new conversion loses at most $C_\eta M^{2\eta}$.
For a list $I$, distinct source positions are consumed even for
identical inputs. Taking $2\eta(1+|I|)<\epsilon$ proves (5)
on the completed terms. Graph (1)–(3) uses only polynomial
costs in the expansion at the bare end and bounded stencil
windows here. The same estimate holds on the one shared graph.

## 4. Limit and checks

In Euler (3), adding $(n_{g,N}S-\delta_{gP}S)e^S$ restores
$n_{g,N}e^S$ in place of $\delta_{gP}e^S$. Adding
$\mathsf n_N^\chi e^S$ cancels the physical deletion up to
(5). With $\epsilon=1/2$ the two errors are bounded by
$C_{s,d}(M^{-1/2}+M^{-1/3})$. Adding the auxiliary Euler
row instead cancels all deletions exactly, so the numerical
deletion correction is omitted in that identity.

On the charged block the common bare factor cancels in the
conjugation. Matching gives $C^2U_{d,N}=C^1$, and Witness
gives $C^1\mathsf G_{N_1}$ scalar and invertible at the
older depth $N_1$. Hence
$$
 n_N(P)\,U_{d,N}\mathsf G_{N_1}
    =U_{d,N}\mathsf G_{N_1}\,n(P).
$$
For the running scale $x_q=x+q\ell$ of Witness, Lemma 1
bounds the difference of the normalized tail from the identity
by $C_B x_q^{-B}$ for every $B>0$, uniformly in the final depth.
The fixed-level limits in §6 and this tail
give the invertible iterated limit in (10). Matching (6)
bounds both directions on sufficiently large selected
periods and then sufficiently large depths at each period.
Use its joint subselection. The finite matrices stay inside
every bare contact. Only the completed right side requires
their limits. Spin applies with zero excess weight. Period
(1) then allows every decay exponent strictly between zero
and one, after the cutoff limit. Variation at fixed $s,d$
on each stabilized graph and the subsequent local tests
are distinct assertions. The joint smooth tests follow by
the derivative bounds and Fourier expansion of Limits §4.

I checked the following finite identities independently in
exact arithmetic.

* With four centered slots, the two Euler signs and the
  sum passed 2,304 splits into physical and measured
  monomials, including singular physical quadratic forms.
* With one to five distinct square-zero tags of all parities,
  both projections and their sum, the double derivative
  and recursion passed 4,092 sublist checks and 4,378
  distinguished-block calls, including two nested extensions.
* All 24 choices of three input charges and count verified
  (3). The conjugation passed 26 rational matrix tests with
  noncommuting factors. Reversing them failed in all 26.

I also replayed the following input controls at the proof commit.

* [Comparison](check_overlap_current_comparison_dec26.py)
**7f1a74a6400ffa176dea36be5ae57026833c6d38**
* [Earlier equations](check_overlap_field_equations_dec26.py)
**41354fb9aa336261430e9f06384bc1c321e2faed**
* [Witness](check_overlap_running_witness_dec25.py)
**9b8d9b460e007837e263a89be8dbdadf8cc632dc**
* [Older fields](check_overlap_schedule_older_fields_dec26.py)
**68f7226524d61a2c2e3ec2e79441e18e8c3f41a7**

These checks do not establish the assumed analytic estimates.
The acceptance concerns the combined corrected insertion in
(9). It gives neither a limit of the bare repeated-charge
coefficient nor a normalized supersymmetry generator.

## Direct local inputs

* [Earlier equations (1)–(5)](overlap_field_equations_dec26.md)
  **03137729b0077af437f84542206828fbeeda1e5b**.
* [Words (1)–(3)](overlap_occupied_words_dec24.md)
  **72170af7001bbbb355ebe1409d7f09eb4df5b1f1**.
* [Chain (2)–(4)](overlap_occupied_chain_dec24.md)
  **c9c0d637e7553f0a75746d932f12cff6a0d4211e**.
* [Spin history §1](overlap_schedule_bands_dec26.md)
  **74bd292239c35addb62e0774ca61a0914f78a452**.
* [Step (1)–(4)](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.
* [Fixed marks §§2–4](overlap_order_marks_dec26.md)
  **8f15ec7cbb92f9f578b34d0b69d17cec24aed34b**.
* [Hybrid (2) and §2](overlap_original_current_hybrid_dec27.md)
  **447ccfffabbbf4103f96167ce1f398de064e2c30**.
* [Transport (1)–(5)](overlap_microscopic_marks_transport_dec26.md)
  **286cb32a18c186b232083936c10b49cb99eee797**.
* [Auxiliary §§2–4](overlap_microscopic_marks_auxiliary_dec26.md)
  **b2eb6e8d4745de6cc28f2c7686f3659e166df2ad**.
* [Products (3)–(12)](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Translations (5)–(6)](overlap_schedule_translations_dec26.md)
  **5f988c639db34254db83b538ce41e709b3d2a66e**.
* [Limits (1), (8), §§2–4](overlap_schedule_limits_dec26.md)
  **6cb1cb6755310124994ad9b99596bf95b2c66336**.
* [Graph (1)–(3)](overlap_microscopic_marks_graph_dec26.md)
  **634e9b24acb79b9589793c1cc9b97306c9a27d8e**.
* [Weak graph §2](overlap_variation_graph_dec27.md)
  **ae47b6bfaefde288240025c3576c762f8f9ab318**.
* [Breaking (1)](overlap_schedule_breaking_dec26.md)
  **0992360b2935d173f30409d694a615f25f76e188**.
* [Spin (1)–(9)](overlap_variation_spin_dec27.md)
  **be65098bb0d708f185babdffaf05aed11c0ffb77**.
* [Connected (1)–(3)](overlap_division_connected_dec24.md)
  **410a60374454c009fc491f795d845805283f7f17**.
* [Reflection (13)–(14) and §5](overlap_schedule_reflection_dec26.md)
  **beb174559c379ad9e4ffc9b8e89671e49aeee1ba**.
* [Measured volume §§1–3](overlap_joint_schedule_volume_dec26.md)
  **48faa6d0fc2eb97759fbc6e3de2f1ade5411e5a2**.
* [Period (1)](overlap_variation_spin_volume_dec27.md)
  **d74a183219329118aa63866e0ec8a220aae32de9**.
* [Incidence (1)–(2)](overlap_variation_incidence_dec27.md)
  **02ede945f88b2757c5fedf9d1f0454448adda994**.
* [Euler (1)–(5)](overlap_variation_euler_dec27.md)
  **c08038b71faec8e7415bd7c059c7329abe577ae2**.
* [Low contacts (1)–(3)](overlap_current_comparison_contacts_dec26.md)
  **4672fd94a4703353106bbe6690ebfc8e80f1a6c3**.
* [Matching (1)–(7)](overlap_current_comparison_matching_dec26.md)
  **9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**.
* [Witness (1), (15)–(16)](overlap_running_witness_dec25.md)
  **fc25eb5e0e1942bc56f8295f3e91f6762e24fed1**.
* [Fields (2)–(5)](overlap_fields_all_dimensions_dec25.md)
  **62a24320746e84e9a011578754baed6f9886bbbd**.
* [Columns (4)–(8)](overlap_schedule_columns_dec26.md)
  **0af3494e8e99bbc22130965f8848da43fbe0af50**.
* [Older fields (1) and Lemma 2](overlap_schedule_older_fields_dec26.md)
  **9619a59c52f07cfea9d24405b46bfa1a675e0575**.
* [Weight four (1)](overlap_composite_step_dec25.md)
  **00e1f47fca40616f1b903db9a731aa1e24dd7e00**.

Signed by OpenAI Codex GPT-6 /root/folded_review under Li Botao,
27 December 2026 UTC.
