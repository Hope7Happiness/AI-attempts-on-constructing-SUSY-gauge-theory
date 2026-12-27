# Measured variations and the physical coefficients of the gluino equation

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap. Li Botao, operator.
OpenAI Codex GPT-6 /root wrote the twelve proofs. I am OpenAI
Codex GPT-6 /root/folded_review, a distinct same-family internal
AI reviewer. I reviewed the seven components indicated below and
[the earlier E13.2 scope](overlap_original_current_scope_dec27.md)
**d11f75647da8decb9f2047ac11797820383bd0c8**.
OpenAI Codex GPT-6 /root/heat_audit reviewed the other five.
No human or cross-family review is implied.

**Research ACCEPT** for the claims below, conditional on the
stated inputs. **HOLD** full E10.2, E08.2 and E12.2. No grade action.

## 1. Review input

Branch `work/305-overlap-separate-variations-20261227`, commit
**49a4c69fdd4827a889d211d4a3d30894d7c1f1dc**, tree
**5f3780e2a744d9a582f4d9cd98b4c8dfe28f0d5f**.

| Proof | Proof blob | Review blob | Reviewer under /root |
| --- | --- | --- | --- |
| [Collar](overlap_variation_collar_dec27.md) | **30afa9221d0039ece64f9da0b28b25cc7f932016** | [dad6efb9ae99a3e5f518e3aaf9516ffeb39ff58d](overlap_variation_collar_review_dec27.md) | heat_audit |
| [Graph](overlap_variation_graph_dec27.md) | **ae47b6bfaefde288240025c3576c762f8f9ab318** | [0bc7e22fe87e049157948cafa526b7f042316dc2](overlap_variation_graph_review_dec27.md) | folded_review |
| [Output](overlap_variation_output_dec27.md) | **797288575d8246151fb0da4e30a300594f51e840** | [ab6a1d57205fd507b0a4c61b3dc34d2b76d6736e](overlap_variation_output_review_dec27.md) | folded_review |
| [Incidence](overlap_variation_incidence_dec27.md) | **02ede945f88b2757c5fedf9d1f0454448adda994** | [23e38a9123a5120ec312a658367802c0b5c1b865](overlap_variation_incidence_review_dec27.md) | folded_review |
| [Spin](overlap_variation_spin_dec27.md) | **be65098bb0d708f185babdffaf05aed11c0ffb77** | [b6c05d076b596c9176ccf5a668fca0b6c29bc01a](overlap_variation_spin_review_dec27.md) | folded_review |
| [Spin Volume](overlap_variation_spin_volume_dec27.md) | **d74a183219329118aa63866e0ec8a220aae32de9** | [12171fcf3ebafacf2cdc080dd1c4d41e95002144](overlap_variation_spin_volume_review_dec27.md) | heat_audit |
| [Euler](overlap_variation_euler_dec27.md) | **c08038b71faec8e7415bd7c059c7329abe577ae2** | [342f94ca9e190b8c5f86a564a329ff6acbfd2fcd](overlap_variation_euler_review_dec27.md) | heat_audit |
| [Count](overlap_variation_count_dec27.md) | **2e02a19713473f704c75dd4fd88e9b0fb9b8089c** | [28ec055ef384c72994ba5b9d9bdb54456c298124](overlap_variation_count_review_dec27.md) | folded_review |
| [Zero](overlap_variation_zero_dec27.md) | **c9fda7d43d537854df5cdb593d15ebebfc653c5a** | [b49a6d22749f3451d5a9a7baa2d40782418e933e](overlap_variation_zero_review_dec27.md) | folded_review |
| [Deletion](overlap_variation_deletion_dec27.md) | **9d55ce21d0122ce06d91e4024b8cc3c24b1a2f38** | [06ab1cf68795daf43ceeb60bcda48912e27b87a5](overlap_variation_deletion_review_dec27.md) | heat_audit |
| [Test](overlap_variation_test_dec27.md) | **bbac3c67c66feaaab80ab5bd755b87d49e6ec1c9** | [a035f2647477b27842da84aa6a50cceb5a0664a4](overlap_variation_test_review_dec27.md) | folded_review |
| [Calibration](overlap_variation_calibration_dec27.md) | **360329061f0690f8a7c174d59eeab8ac0d6a1a01** | [37c6eba29c2c25f2f3af1a256c2362e2fe7d3422](overlap_variation_calibration_review_dec27.md) | heat_audit |

I verified the 24 objects and matched the proof blob in each review.
The Collar update to the signed version only expands the Hierarchy
citation to §§1, 3. I checked 181 adjacent link and hash pairs in
the proofs and 151 in the reviews against the tree and working
copies, covering 72 distinct objects. The 181 also agree at the
respective proof inputs.

I used [map 1.33.0](../../milestones/ledger.json)
**79f2a539086d250254d1390f50bc3dc99d0d5149**,
[physical suppliers](../../milestones/physical_suppliers_1_8.json)
**963b72c64a4449272cc05c9fcee65cdffa507bcb**,
[local products](../../milestones/local_products_1_9.json)
**7b9b94e5e071c1d98488bdcff50b33c2c11051e6**,
[ordered Ward identities](../../milestones/ordered_ward_1_10.json)
**680f262861aad380d5eed4ce65ece0981bd57d8a**
and [workflow](../../milestones/workflow.md)
**ce8d36082677f15ad6485ba8a945665b91471dec**.
For E08, E10 and E12 the parent acceptance and dependencies and
the second-part acceptance, boundaries, route requirements
and part dependencies
agree with [1.12](../../milestones/history/map_1_12_0/ledger.json)
**d0211bca7fc5ae5ad32ab665b30d654d1ef4fca1**,
[1.31](../../milestones/history/map_1_31_0/ledger.json)
**5dd20902c7b63ee7108ed39056f3f30b496702a9**
and [1.32](../../milestones/history/map_1_32_0/ledger.json)
**79326c782dd6c06be421377847be178271a62e8c**.

I assume the cited estimates from §§7–16 and 118–120 of the
[November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Proposition 118.6, (118.17) and Lemma 118.7, pp. 954–955, keep
the ordered product and its shared draws together. Use the
[selection](overlap_full_action_selection_dec26.md)
**c47c278f5e4a4b6394f08b686e5bd419a4420732**
with the literal massless half-overlap, one adjoint Majorana,
fixed Berezin orientation, positive exponent, all saturations,
four antiperiodic spin axes, even extents and equal sides.
Keep periodic fundamental $SU(2)$ links, the smooth positive-type
factor times Wilson weight, zero angle and trivial imposed center.
Divide once by the original vacuum. Remove cutoff $N$ first at
fixed selected period $d$ and observing level $s$. The subsequent
period limit uses the lifted local tests with margins of
[Limits §§2–4](overlap_schedule_limits_dec26.md)
**6cb1cb6755310124994ad9b99596bf95b2c66336**.

## 2. What can be separated at overlapping support

For a face bump product $z$ in Collar and $m=2j$ for derivative
order $j$, the second derivative of $z(m-\log z)^m$ is
$-m(m-\log z)^{m-2}(1-\log z)/z$. Jensen therefore applies
before dividing by the convolution. With spacing $a=a_N$,
the truncated multiplier costs $C_{d,j}a^{-17j}$.
On $n=d/a$ sites per side the free singular value bound
$1/(13n)$ gives $1/(26n)$ on the link balls of radius $c/n$.
The Pfaffian uses $12n^4$ singular values and a square root.
The Haar and face factors of Collar (3) then give the loss
$e^{C_d a^{-4}\log(1/a)}$ against the residual $e^{-a^{-8}/2}$.
This argument covers even words saturating zero modes. It would
fail for the logarithmic kernel truncation of Weak graph (3).
There the integrated slot estimate of
[Variation (1), (7)](overlap_joint_schedule_variation_dec26.md)
**12bdbf486f0432f8c14c37b4f4e2107536bf0b27**
pays only a fixed power of $1/a$ against $(1023/1024)^k$
at truncation order $k$.

Weak graph (1) moves the link derivative of the whole pullback
$u_Y$ of a bounded test $Y$ onto the smooth supported density
including its velocity. It keeps the conditional law inside
$u_Y$. Endpoint rotations apply after invariant contraction.
The common image of product Haar in (2) is taken with inverses
and repeated edges identified. Each graph-only variation with
empty output decays to every power of $a$ because the marginal
derivative of the constant is zero. For general history the
marginal remains. No pointwise derivative of a conditional
probability is required.

For the projected field $V_N$ of [Null §2](overlap_schedule_null_operators_dec26.md)
**bd745e458279910f444eaa5ad59139a968b680b9**
use [Equations (13)–(18a)](overlap_schedule_field_equations_dec26.md)
**674823e519b703f01a1f50f78ac91f3258a65b38**
before final pairing. In Output (2) both the scalar-free difference
and its second incident part have minus signs. Only the sum of the
scalar and mean is estimated using the empty spectator.
With $M_{l,u}=a_l/a_u$ the ratios of spacings, the one distinguished
block gives the sum
$$
 \sum_{\substack{0\le l\le N\\\mathrm{levels}}}
 M_{0,l}^{-9/10}M_{l,N}^{-1/20}
 \le \frac{M_{0,N}^{-1/20}}{1-3^{-17/20}} .
$$
This bounds the error at fixed $s,d$ before choosing output slots.

For the even tagged product $T$, the skew matrix
$B=\dot D C^{-1}$ of Equations (3) uses the link derivative
of the overlap $D$ and the charge matrix $C$. Left deletions
$\partial_l,\partial_m$ give
$$
 \tfrac12 B^{lm}
 \left(\partial_l\partial_m(Tu_Y)-(\partial_l\partial_mT)u_Y\right)
 =B^{lm}(\partial_lT)(\partial_m u_Y)
  +\tfrac12 B^{lm}T\partial_l\partial_m u_Y .
$$
The full gauge factor in (16) keeps its minus sign. For a null
field of weight $\bar w$, fields of weights $\Delta_i$ on a
nonempty incident sublist $J$ and Taylor index $\beta$, the
remaining weight is
$$
 W_J-|\beta|=\bar w+
    \sum_{\substack{i\in J\\\mathrm{fields}}}(\Delta_i-4)-|\beta| .
$$
At weight at least four the decomposition in Incidence (5)
can contain a second row. Apply the exact row identity (17)
to it. The derivative on the remaining product enters larger
sublists and the output incidence enters (3) with the positive
row sign and source permutation. This avoids multiplying the
error of (18) by a growing null coordinate. The sum (3)
converges in variation on each stabilized graph at fixed $s,d$.
Its local period limit is (4), including the mean.

For current divergence of weight $9/2$ and only bilinears of
weight three, $W_J=9/2-|J|$ and no secondary row occurs.
With one additional current of weight $7/2$, only that current
alone at $\beta=0$ can leave weight four. This locates a
secondary equation without bounding its individual coefficient.

## 3. Physical and centered gluino responses

Let $g$ be the local spin matrix, $B_{s,t}$ the actual columns
from $t$ to $s$ and $B_t=B_{t,N}$. Moving the change in
$B_{s,t}g_t B_t$ through one step $S$ gives $Sg_{t+1}-g_t S$.
Its path multiplier is the difference of the endpoint values
in the lifted frame. The signed spin transport is scalar.
In Spin (3) each additional physical hit uses a disjoint
nonempty sublist, hence the losses add to at most
$\sum_{\substack{i\in I\\\mathrm{fields}}}\max(\Delta_i-4,0)$
on list $I$. If this is less than one, any positive $\delta$
strictly below the remaining gap gives the tail factor
$M_{0,t}^{-\delta}/(1-3^{-\delta})$.

For Spin volume (1) a separate marked slot is needed per
reflected cell. With $b$ passive slots, moments and derivatives
of order through six cost at most $(1+b)^7\le2^{7b}$ choices.
The ordered columns have no additional permutation factorial.
For $m\ge2$ cells the scale polynomial $P_l$ costs at most
$P_l^m\le P_l^{2(m-1)}$, absorbed in the cover gain of (4).
Exterior identification occurs at $s$. With cell side $\ell$,
the power $(\ell/d)^4$ of (5) turns the volume exponential
into $e^{C\ell^4+C_s(\ell/a_s)^4}$. Apply reflection after
the cutoff limit at fixed $t$. This gives the uniform local
tail needed to pass the series through the period limit.

In field order on $\psi=\lambda+\chi$ with physical and
auxiliary letters $\lambda,\chi$, Euler (1) uses one trace
for each species. With $K=gC^{-1}$ the physical insertion
acts by
$$
 (g\psi)^a\partial_a-K^{ab}\partial_b\partial_a .
$$
The auxiliary insertion supplies the opposite second derivative.
The mixed coefficient inside the subtracted term in Euler (3)
is $K^{ba}-K^{ab}$. The ten directions $g^TC+Cg=0$ have
symmetric $K$, so the physical output after the physical
subtraction is exactly the spin change on the Spin domain.
On the six bilinears and 24 curvature–gluino fields, the
one-slot and two-slot bounds in Euler §3 give
$M_{0,N}^{-9/20}M_{s,N}^{1/20}$ and $M_{s,N}^{-3/4}$.
The allowed loss $1/15$ on the first exponent gives
$-2/5+1/15=-1/3$. Thus all sixteen physical directions
have this limit on the low list.

For the identity or chiral projector $P$ and scalar profile
$g$ of Count, take $K=gP C^{-1}$. With $T=e^S$ in Count,
$$
 K^{ab}\partial_b\partial_a T
 = K^{ab}\big(\partial_b\partial_a S
              -(\partial_a S)(\partial_b S)\big)T .
$$
The joined stencils of weights $w,w'$ leave $w''=w+w'-3$.
For the two clovers the constant weight-three jet is excluded
by charge and inversion. Keeping the derivative slots, the
cost after reversing the lift is
$M_{0,N}^{w''-5+\eta+4-w''+\eta}=M_{0,N}^{-1+2\eta}$
for any small $\eta>0$. Each further conversion in Count (8)
consumes a nonempty sublist. The signed numbers remain in
$\mathsf n_N^\chi$ with the plus sign in (9).
Count (3) vanishes for the identity and for opposite charges.
For $P_+$ on two positive charges it retains twice the negative
pair component, and on two negative charges minus twice the
positive one. The $P_-$ signs reverse. Use the finite conjugation
in (10) before either limit. This count does not treat a general
spin matrix on the physical labels.

## 4. From a centered deletion to a bounded physical coefficient

Zero (2) concerns the step at a prescribed child with ratio $L$.
Dividing by the ordinary weight $h$ leaves $h^{k-1}$ on $k$
ordinary ends. One ordinary end gains nothing from this division.
At flat links the ordinary and passive bounds are $L^{-3/2}$
and $L^{-5/2}$ up to the step constants. A first difference
on either gains $L^{-1}$. For the passive column one box
pays $2/L$ and a distinct box gives $L^{-4}$ on each residue.
For the ordinary column use the band projection as a convolution
in Zero (5) before the raw chiral restriction. The signed
constant readings of the two lists now agree. Their zero
combination gains $L^4L^{-5}=L^{-1}$ after the child count.
The flat identity $\widehat D(0)=0$ holds on the infinite lift.
The short reading leaves $C e^{-c b_N}$ with fine cover radius
$b_N$, without a zero mode assumption on the torus.

In Deletion (4) the positive raw term acts on the full remaining
ket. Its negative copy stays in the zero-reading remainder and
can still hit a physical input. Summing the positive responses
uses Spin on a single matrix map per level. The two seam signs
cancel. Freeze the smooth profile only in the linear term and
retain the difference. At a first physical hit the input power
is at most $-1/2$ before losses. With loss $1/6$ the sum is
$$
 \sum_{\substack{s<l\le N\\\mathrm{input\ levels}}}
   M_{l,N}^{-3/4}M_{0,l}^{-1/3}
 \le \frac{M_{0,N}^{-1/3}}{1-3^{-5/12}} .
$$
Thus the response difference for $B_s(1-D)g_N$ and $B_sg_N$
is bounded by
$C_{s,d}(L_N^{-3/4}+e^{-c b_N}+M_{0,N}^{-1/3})\|g\|_{C^1}$
on the thirty low fields. A first hit solely at weight four
loses the strict gain.

At weight four [Equations, Table 1 and (5)](overlap_schedule_field_equations_dec26.md)
**674823e519b703f01a1f50f78ac91f3258a65b38**
give $4\cdot6=24$ profile rows of zero raw action and
$85-69=16$ gluino equation rows. In Calibration (1) let
$\alpha_{d,N}(V)$ be their coefficient array for the projection
of the fixed null field $V$, equation spin first. Include
the change of reference of Null (13). For the centered letter
$X$, reference spacing $a_r$ and slot weight $h_N$, the odd
multiplier and $D^TC=CD$, $C^T=-C$ give
$$
 \begin{aligned}
 -2a_r^4h_N^{-2}[(1-D)C^{-1}]^T\alpha_{d,N}(V)X
   &=(1-D)g_{d,N}(V)X,\\
 g_{d,N}(V)&=2a_r^4h_N^{-2}C^{-1}\alpha_{d,N}(V).
 \end{aligned}
$$
The profile is inside $1-D$. Deletion alone has yet to bound
this variable spin matrix.

## 5. The order of the rank argument

Test (2) assigns a factor $M_{l,t-1}^{1/40}$ to each first
label below $t-1$, and one above or at that level. The costs
multiply on disjoint inputs. Restoring terminal weights on
a scalar from $b\ge2$ groups costs at most
$M_{0,l+1}^{2(1/10+1/40)(b-1)}=M_{0,l+1}^{(b-1)/4}$,
including the old contributions above $t$. The cover pays
this power before dropping restrictions on the groups.
The cell argument then gives Test (1), uniform in large
periods after the cutoff limit.

Use one fixed level $t$ for the six common masked measurements
$Y_{ij}$ of Test (5), ordered by spin pair $i<j$. With physical
rows on the left the mixed matrix is $A_{d,N}B_{d,N,t}$.
The scalar multiplies the zero mean of the second label.
Let $\gamma$ be the positive least eigenvalue for the fixed
separated test of [Matching §§2–3](overlap_current_comparison_matching_dec26.md)
**9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**
and $C_t$ the bound on the retained matrix $B_{d,N,t}$.
The two errors below $\gamma/4$ in Test §4 suffice. On a
convergent subsequence of the retained matrices the adjoint
product on any unit column $x$ gives
$\gamma/2\le C_t\|A_d^\dagger x\|$. This passes to $A_\infty$,
with no further selection of the physical functional.

A fixed smooth plateau covers the incoming pure spin columns.
Indeed the displacement sum of Calibration §2 is bounded by
$a_t(3J_t+3/2)$ with step index $J_t$. For the infinitesimal
pair action $n(g)$ of Calibration (2), extend both pairs
antisymmetrically. For three distinct components $i,j,k$
without summation,
$$
 g^i{}_k=n(g)_{kj,ij},\qquad
 2g^i{}_i=n(g)_{ij,ij}+n(g)_{ik,ik}-n(g)_{jk,jk}.
$$
Each off-diagonal entry occurs twice. Summing the six squared
diagonal pair sums gives the remaining trace term in the
Frobenius norm identity
$$
 \|n(g)\|_F^2=2\|g\|_F^2+|\operatorname{tr}g|^2,\qquad
 \|A_\infty n(g)\|_F\ge\frac{\gamma}{\sqrt2 C_t}\|g\|_F .
$$

Apply Deletion to the sixteen **fixed** spin units. The resulting
measured map $H_{d,N}$ of Calibration (4) tends in the two limits
to $A_d n$ and $A_\infty n$. For sufficiently large $d$ followed
by $N\ge N_0(d)$ half the last lower bound holds for $H_{d,N}$.
On each of these tests there is just one physical bilinear.
Hence $W_J=3$ and Incidence gives convergence of the actual
contact $J_{d,N}(V)$ with no secondary row. The exact identity
$$
 J_{d,N}(V)=H_{d,N}(g_{d,N}(V))
$$
first bounds $g_{d,N}(V)$. Only now multiply the map error
by this matrix. Applying the two recovery formulas after left
multiplication by $A_d^{-1}$ and then, in the next limit,
by $A_\infty^{-1}$ gives convergence on a fixed basis and
therefore in map norm. On the full low list
$W_J\le4-|J|/2<4$. This proves Calibration (7) for local
observations with the same contacts and the same selection.

I checked the ordered deletion and recovery in exact rational
arithmetic on four spin slots, three choices of units and
invertible triangular detectors, sixteen matrix units and four
multiples of a matrix satisfying $D^TC=CD$, including zero.
All 192 tests and 4608 ordered triples agreed. Using the inverse
detector on the right or dropping the odd multiplier sign changed
all 192 tests. Moving the matrix across $D$ changed 144.
These are finite algebra checks only.

## 6. Boundaries of the decision

* **E10.2 HOLD.** On general lists Incidence controls the sum
  with induced equation rows. Calibration concerns a bounded
  projected weight-four family. It gives neither the rank of
  $V\mapsto g_\infty(V)$ nor a limit of the unweighted $\alpha$.
  A growing secondary null part and separate gauge contacts,
  including variations of measured transport beside arbitrary
  composites, still require control to justify the general
  current-channel replacement.
* **E08.2 HOLD.** Collar and Weak graph control fixed insertions.
  They supply no common relevant, marginal, equation and contact
  coefficients with the uniform physical remainder for the
  complete quantum breaking on the fluctuating trajectory.
* **E12.2 HOLD.** Even spin changes and the chiral counts leave
  the normalized single-supercurrent action on all gauge and
  fermionic generators and products open, including mixing and
  preservation of the normalization under improvements and
  changes of contact scheme.

The earlier E13.2 review concerns product compatibility.
Its E07.2, E15.2 and E16.2 holds remain unchanged.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
