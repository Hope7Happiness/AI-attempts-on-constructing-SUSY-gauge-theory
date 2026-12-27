# Scientific review of overlapping limits of the supersymmetry Ward identities

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2, E15.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/heat_audit, a distinct same-family
internal AI reviewer. I also reviewed Sectors, Unequal and Higher.

**ACCEPT [Applications §§1–5, (1)–(7)](overlap_dimension_four_applications_dec27.md)**
at **b489b2071233e84bd24a85cc9af2ab35f85c9fd4**.
All 26 direct pins agree on disk and at
**515ab30e86c6f92116018af4861c89a4b7f58447**.
I checked the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02)
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Assume the cited adjoint estimates and November §§7–16 and
118–120, in particular Proposition 118.6 and Lemma 118.7
on pp. 954–955. Keep the massless $SU(2)$ adjoint Majorana
overlap, periodic fundamental links, antiperiodic spin in
all four directions, zero angle, trivial imposed center,
all saturations and the original single vacuum denominator.
Take the cutoff limit at fixed period before the selected
period limit at the same physical scale.

## 1. Physical contact and one stress

[Pair Theorems 1–3](overlap_schedule_pair_contact_dec27.md)
**4dbf7a9d6d18680eb6120b44600230a80212d871**
and [Ward numbers (5)](overlap_ward_numbers_dec26.md)
**104952de812bf6e26c15c6c6e9cc9f2222f0ff49**
give the fields and the vanishing numerical remainder
at the selected $e=0$. With $j$ incident currents and $b$
incident bilinears the top is $9/2-j/2-b$. The output
parity is $1+j$ modulo two. For $j+b\ge2$ the lower
thresholds $3$ even and $7/2$ odd leave precisely
$$
 (j,b,\text{top})=(2,0,7/2),\quad(1,1,3),\quad(3,0,3).
$$
This checks the possible field lists of
[Current contacts (3), (12), (13), Theorem 1(c)](overlap_current_contacts_dec26.md)
**45912f1080e1fef6680f00a638a5fa509117777d**.
The numerical cancellation requires the Ward prescription.

With the dotted field first in the ordered mixed pair,
the dotted divergence gives the positive stress coefficient
$a$ with $+\mathcal C^1/2+\varsigma\mathcal C^3/4$ and
the derivative contact $+c$. The undotted divergence
has the overall minus on the stress with
$-\mathcal C^1/2+\varsigma\mathcal C^3/4$ and gives $-c'$.
In the symmetric choice $c=c'=a c^\circ$. The opposite
changes in Pair (2) preserve the sum. The like-chirality
derivative terms vanish in this choice. Both improvements
have zero closed flux by antisymmetry of the two derivative
slots. Gauge invariance of the products leaves the link
variation in the microscopic computation intact.

In [Stress (1)–(4)](overlap_dimension_four_stress_dec27.md)
**394760428ddbeb1081768dadd0f44ae3843ed453**
the low vacuum logarithm $W_0$ is common. The linear stress
coefficient $W_1$ for $T^*$ changes to $W_1+u$. Subtracting
the two Ward equations cancels $S_\varepsilon W_0$ and gives
$$
 (W_1+u)[\theta_\varepsilon(j);j]-W_1[\theta_\varepsilon(j);j]
 =u[\theta_\varepsilon(j);j]=0 .
$$
Here $j$ denotes the low sources as in Stress.
Multiplication by the remaining functional preserves this
identity coefficientwise for either chirality. A local
block joining an exterior group to the active support
vanishes with every derivative across the gap.
The individual one-stress comparison holds on the
transported low domain for all chirality counts. At
three currents of each chirality the numerical order
is bounded by $4-6/2-b\le1$. Applications extends this
linear change by its exponential. Equality to the full
extension with several stresses in Stress §2 does not follow.

## 2. Events and repeated divergences

Apply the fixed substitution including the means to
each sublist first. Integrate numbers and retain the
unions of the labels of field outputs. For a restricted
event the map on relative coordinates repeats entries,
possibly with zeros. Its kernel is zero since every
surviving position occurs. Thus the restricted close
shape still has compact support. In [Batches §1](overlap_dimension_four_batches_dec27.md)
**ba74552ecbb592d43686ca57ebbec53f13af80ee**
each crossing pair keeps its multiplicity. The common
single-factor rule uses one factor per surviving pair.
An original pair joining two final positions crossed
every preceding partition. Keeping one representative
per merged block would lose the pair $(2,3)$ already
on the partition $\{1,2\},\{3\}$.

Use [Stability (10)](overlap_dimension_four_stability_dec27.md)
**53ca13eca07363abcf7cf8c168a544aa1d5a3b15**
with the common choices, original relative tie order
and coarser coefficients recomputed on the remaining
histories. Each fixed block operation costs finitely
many test derivatives. The triangle inequality gives
(4) and then (5) on the finite list of contact terms.
Deleting everything gives the completed identity.
With $q$ the least level and at most $m$ events,
the total weight is bounded by $mM_{0,q}^{-1/8}$.

The positive derivative acts on the initial test.
For distinct profile coordinates $x,y$ and multiplier
$P$, iteration of (6) gives
$$
 P\partial_x\partial_y\Phi
 =\partial_x\partial_y(P\Phi)
 -\partial_x((\partial_yP)\Phi)
 -\partial_y((\partial_xP)\Phi)
 +(\partial_x\partial_yP)\Phi .
$$
The two partials commute in the completed product.
Use one graded permutation and preserve the orders
inside the incident list and its complement.
[Null operators (5), (12), Corollary 1(c)](overlap_schedule_null_operators_dec26.md)
**bd745e458279910f444eaa5ad59139a968b680b9**
gives the contacts hitting previous outputs and
the numerical terms. Every further collision reduces
the position count. Different reductions thus agree
at the target and their finite errors add.
[Divergence (6)–(7)](overlap_dimension_four_divergence_dec27.md)
**71d640ee932dc2de52bf463b869c987f9352bda4**
permits one output of top $9/2$ with other columns
through four. A second action on that output can
require $9/2+9/2-4=5$. The general event estimate
still applies. The calibrated $-1/8+\epsilon$ power
for $0<\epsilon<1/8$ requires the indicated input range
and the target readings of that same prescription.

## 3. Slabs and measurements

With both heat margins, Slab (2) bounds each term.
Both exterior sets of word vectors are dense. Vanishing
on every such pairing gives the zero operator. Pass the
whole finite combination to the simultaneous sectors
by Fibers (2)–(3). For the errors use
[Sectors (1), (4), (6)–(7)](overlap_dimension_four_sectors_dec27.md)
**70ea52c6917bcfa1e91eb9951500127561852a50**
termwise. The retained evaluation of
[Measured §1](overlap_joint_stress_measured_dec27.md)
**4ce4f2a83f8b636b03723e37bc880a1b0f563936**
uses one full coefficient measure for the overlapping
graph and the same $t(N)$ for every sublist. Moving
a measured component past a local output gives the
sign of moving it past all the inputs of that block.
Odd measured total vanishes. The polynomial profile
operations therefore act on $\mathcal M F$ with
the original collection sign.

## 4. Modified row

In Pair Theorem 4 use the charge $+1$ projection of
the whole word, including the exterior in the variation.
The raw identity $A_N=R_N-G'_N$ is exact. In the
expectation of $G'_N$ the signed contact sum enters
with a minus before the fixed-period error of order
$a_N^{1/20}$. Therefore the completed coefficients are
$$
 C_N^*=C_N^A+c_N(G'_N)
      =C_N^A-\kappa k_1 c_N(G^{(-)}).
$$
Keep the translation scalar and the actual difference
profiles. At $f(x)=x^3$ the centered profile derivative
is $3x^2+a_N^2$. The extra order $a_N^2$ can be
discarded in the completed limit. In (7) only the
limiting profile derivative costs one extra test order.
For a fixed change, apply Pair (5) to surviving
singletons of the current. A collapsed field or number
containing it already has its own completed term.

The coefficient $+4$ belongs to the bosonic variation
of $S$ before row normalization. [Regulator parts (7)–(8)](overlap_schedule_regulator_parts_dec27.md)
**c842152274a6436ce4f478aa7aa5ff5cf396eec9**
gives $J^\sharp$ from the normalized $S$ away from
insertions and $J^\sharp+J^\flat$ for the conserved
current. The bound (7) compares the prescribed events
to the iterated limit of the whole modified expression.
It supplies no uniform microscopic cutoff rate or
separate limits of the gauge and fermion terms.

## 5. Controls

I multiplied Euclidean Clifford basis monomials by
counting exchanges of distinct generators and cancelling
equal adjacent pairs. For all $3^6$ two-forms with
independent components in $\{-1,0,1\}$ and all four
directions, all 2,916 Clifford products
$2\gamma(F)\gamma_\nu\gamma(F)$ agreed with Pair §5. All 729 traces vanished.
Reversing the sign failed 2,704 times. I checked 588
centered monomial profiles through degree eleven and
3,125 rational instances of the row sign with a
nonzero remainder. Reversing the counter sign failed
in all 3,125.

For $P$ and $\Phi$ monomials of degrees zero through
five in each of two variables I tested all eight
nonzero derivative multi-indices through two in each
variable. All 10,368 coefficient identities passed.
Omitting the correction terms failed 8,791 times.
I checked 11,782 incident shuffles on up to seven
spectators, both crossing parities, and 43,809
crossing incidences in 14,395 histories of three
successive partitions with possible block deletions
on two through five positions.

[Pair checks](check_overlap_schedule_pair_contact_dec27.py)
**f5ccbdae52fc604420fbae1e96a955798446419b**,
[Regulator parts checks](check_overlap_schedule_regulator_parts_dec27.py)
**aa84d5df16dee250be71c655c6fa58f3d35c08f7**,
[Null operator checks](check_overlap_schedule_null_operators_dec26.py)
**50c2814e1ace45d3d71e2d704d7c68df0b4bce1b**
and [Joint stress checks](check_overlap_joint_stress_dec27.py)
**9dba10684db9691d54f246d9142298a90094bb25**
passed with 1,080, 2,927, 2,877 and 18 checks respectively.

Acceptance is conditional on the stated inputs and
fixed finite lists. The finite controls test algebra
and bookkeeping. This review excludes microscopic
measured starts, positive-degree Legendre responses,
grading and formal verification.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026 UTC.
