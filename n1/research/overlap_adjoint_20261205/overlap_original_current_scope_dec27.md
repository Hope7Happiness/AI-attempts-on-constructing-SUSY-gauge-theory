# Original supercurrent products and the E13.2 comparison

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap. Li Botao, operator.
OpenAI Codex GPT-6 /root authored the ten proofs. I am OpenAI
Codex GPT-6 /root/folded_review, a distinct same-family internal
AI reviewer. I also reviewed the four components indicated below.
OpenAI Codex GPT-6 /root/heat_audit reviewed the other six.
No human or cross-family review is implied.

**Research ACCEPT** on the selections, analytic inputs, test spaces
and orders of limits below.

**Complete E13.2 ACCEPT** for the local distributional hierarchy.
I reopen the measured contact and extension questions in
[the earlier review §§5–7](overlap_dimension_four_scope_dec27.md)
**dfde18c6c721bcdfc1c45490b828c9e3fe7a50d6**.
The six readings determine a mixed counterterm in the original
integral. The resulting pair agrees with the restriction of one
microscopic prescription for every multiplicity. Its full
renormalized divergence also agrees with the modified variation
on their common domain. Sections 3–6 give my checks of these
three assertions. **HOLD** full E07.2, E08.2, E10.2, E12.2,
E15.2 and E16.2. No grade action or Hilbert-space charge claim.

## 1. Review input

Branch `work/305-overlap-original-currents-20261227`, commit
**29fa390443d01d241c27564e7b7f38d890ead01b**, tree
**5467458963af492bd6360d3afa9d6fedfacca9b7**.

| Proof | Proof blob | Review blob | Reviewer under /root |
| --- | --- | --- | --- |
| [Matrix](overlap_original_current_matrix_dec27.md) | **acf29996bf35b5d5b40bd7b2b3ae0c87598527e7** | [950029ac1dafdb7f746abf15df11d40613d08834](overlap_original_current_matrix_review_dec27.md) | heat_audit |
| [Readings](overlap_original_current_readings_dec27.md) | **5664d2ed2b2f56c73257681c776f70dff3fe18a6** | [2ec52826758400b28f6a0b467a5880b1d5999f05](overlap_original_current_readings_review_dec27.md) | folded_review |
| [Output](overlap_original_current_output_dec27.md) | **147d23e999d9203fc71e0d7b3c264754b653770a** | [070ab677036acd870e7839353c6795ff6af8d97b](overlap_original_current_output_review_dec27.md) | folded_review |
| [Hybrid](overlap_original_current_hybrid_dec27.md) | **447ccfffabbbf4103f96167ce1f398de064e2c30** | [626aaecdd4e72c083b20ed9e0a1ca57aceaccad2](overlap_original_current_hybrid_review_dec27.md) | folded_review |
| [Events](overlap_original_current_events_dec27.md) | **066f39f36f9cdcb43d754ad9b3caa4b87225b948** | [d1e99fc4c84fbec3859f87140142330def4716e8](overlap_original_current_events_review_dec27.md) | heat_audit |
| [Prescription](overlap_original_current_prescription_dec27.md) | **ead8c229f462735691838a261f357c34e3747886** | [d26248979a8f223b8adf28a19ed155767289e44c](overlap_original_current_prescription_review_dec27.md) | heat_audit |
| [Ward](overlap_original_current_ward_dec27.md) | **5ebe06f7204ec638758fd011d6a364b08e2ecc68** | [d1942f9a6f2f6ee811534bbdbf013d027c68064f](overlap_original_current_ward_review_dec27.md) | heat_audit |
| [Generation](overlap_original_current_generation_dec27.md) | **45c85c32ba057f1bd0a1e7540d0cdb6a89bf64a1** | [dc27f3018699db3b9d9f975350bb47c23d940972](overlap_original_current_generation_review_dec27.md) | heat_audit |
| [Four](overlap_original_current_four_dec27.md) | **bb8b8165a172ced83decfb314c9997e7bf02706b** | [6f6502adace3f9e87282755f551668a229906440](overlap_original_current_four_review_dec27.md) | heat_audit |
| [Exchange](overlap_original_current_exchange_dec27.md) | **1904ba197dab1fed14f0a06c1fde489272d7218d** | [b7ecd94f210153cb7b1f5ab54969753f9f9fbdc5](overlap_original_current_exchange_review_dec27.md) | folded_review |

I verified all twenty objects and checked 153 adjacent proof
citations and 189 adjacent review citations against the tree
and working copies, covering 86 distinct objects. The proof
citations also agree at each proof's stated input. Each signed
review identifies its proof, including the six references with
a separate linking word before the hash.

In [map 1.33.0](../../milestones/ledger.json)
**79f2a539086d250254d1390f50bc3dc99d0d5149** the
adjoint-overlap E13.1 entry is complete. I compared all seven
parent acceptance and dependency lists and the second-part
acceptance, boundaries, part dependencies and route terms with
[1.12](../../milestones/history/map_1_12_0/ledger.json)
**d0211bca7fc5ae5ad32ab665b30d654d1ef4fca1**,
[1.31](../../milestones/history/map_1_31_0/ledger.json)
**5dd20902c7b63ee7108ed39056f3f30b496702a9**
and [1.32](../../milestones/history/map_1_32_0/ledger.json)
**79326c782dd6c06be421377847be178271a62e8c**.
They agree. I used the [local product split](../../milestones/local_products_1_9.json)
**7b9b94e5e071c1d98488bdcff50b33c2c11051e6**,
[ordered Ward split](../../milestones/ordered_ward_1_10.json)
**680f262861aad380d5eed4ce65ece0981bd57d8a**
and [workflow](../../milestones/workflow.md)
**ce8d36082677f15ad6485ba8a945665b91471dec**.
E13.2 asks for renormalized products, the complete local pair
contact and compatibility on overlaps, including changes of
method. The comparison concerns the same prescription on each
common physical domain. Neither separate convergence of bare
summands nor a transformation law on every generator occurs
in this clause.

I assume the cited estimates of the
[November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**,
§§7–16 and 118–120, with the ordered substitutions and shared
draws in Proposition 118.6, (118.17) and Lemma 118.7,
pp. 954–955. Retain the almost-everywhere choice of
[Selection §§1–2](overlap_full_action_selection_dec26.md)
**c47c278f5e4a4b6394f08b686e5bd419a4420732**
and the energy $e=0$ of
[Vacuum energy](overlap_vacuum_energy_zero_dec26.md)
**d87fb1310b7d3b671f2ba9de82f79f0a4be96c0a**.
Use the literal massless half-overlap with one adjoint Majorana,
fixed Berezin orientation and positive exponent. Keep periodic
fundamental $SU(2)$ links with smooth positive-type plaquette
factor times Wilson weight, antiperiodic spin on all four axes,
zero angle, trivial imposed center, even extents and equal
physical sides. Keep both chiralities and all undivided minors
and saturations. Normalize by the original vacuum once.
Take the cutoff limit at fixed physical period and units,
then the selected period limit. In particular I have not
continued the positive-mass comparison at $m\ge\beta^{-1/4}$
in [Spin §4](overlap_spin_criterion_dec25.md)
**5f2d0c083f1fe7b37c6dfaa36431b5ef55a1def2** to zero mass.

## 2. Which current is being compared

In Matrix (1) use the spacing $a_N$, current scale $\Lambda_N$,
coefficient $k_1$ and actual bare vector $\hat u$ of
[Breaking (8)–(9)](overlap_schedule_breaking_dec26.md)
**0992360b2935d173f30409d694a615f25f76e188**.
With $\flat$ the gamma trace projection and $\sharp$ its
complement, the two bare currents $S,T$ satisfy
$$
 S^\flat=0,\qquad T'=T+\tfrac12S=(T')^\flat,\qquad
 Z_N=\frac{k_1}{a_N\Lambda_N},\qquad
 r_N=\frac{k_1}{\hat u_1-\hat u_2/2}.
$$
For the actual current $J_N^{u_N}$ these give
$$
 Z_NS=r_N(J_N^{u_N})^\sharp,\qquad
 J_N^{u_N}-Z_NS=(1-r_N)(J_N^{u_N})^\sharp+(J_N^{u_N})^\flat.
$$
Each slot belongs to one block, including a block integrated
to a number. Apply its finite projection to that block.
Multilinearity then gives Matrix (2)–(3) on every sublist.
By [Regulator parts, Theorem 3](overlap_schedule_regulator_parts_dec27.md)
**c842152274a6436ce4f478aa7aa5ff5cf396eec9**
$r_N\to1$ while the trace contribution survives. The physical
row uses both pieces $J^\sharp+J^\flat$ and its prescribed
channel factor $\kappa$. A contact for the sharp pair alone
misses both cross terms and the trace pair.

## 3. From separated insertions to all collision orders

I checked that the generators suffice even at an intermediate
collision, before using equations of motion. Generation (1)–(6)
uses six sharp and two trace components per chirality. The
curvature contraction in (4) gives $8/\pi^2$ in field order,
hence $-8X_\alpha\cdot X_\beta/\pi^2$ for the raw gluino
coordinates $X$ and spin pair $\alpha,\beta$. All six
alternating bilinears occur. In (5) the first spin row kills
the undesired pairing by one linear condition in dimension
two. The opposite-chirality pairing is nonsingular. Six
curvature choices times four remaining spins give the 24 odd
directions. The interacting inputs are tuned before contraction.
Inversions are at a fixed resolution and do not presume a
uniform inverse of the small trace coefficient.

Four (2) uses a radial unit bump $\varphi$. Its signed version
$(4\cdot2^4\varphi(2x)-\varphi(x))/3$ has mass one and second
moment multiplier $(4\cdot2^{-2}-1)/3=0$. This gives the
directed first moments of the harmonic lines. For the spin
pairing $Q$ of Four (3) and skew matrices $A,B$, the directed
coefficient satisfies $(AQB)Q^T=A(QBQ^T)$. The second factor
ranges over all skew matrices. Products of two elementary
skew matrices give each off-diagonal matrix unit and their
negative squares give all pair sums of diagonal units.
Thus $4\cdot16+21=85$ formal weight-four columns survive,
along with six lower and 24 profile derivative coordinates.
Two odd replacements cost at most six clovers. This covers
every surviving position through weight four.

In Output (6) the scalar $H_s$ still pending at observation
level $s$ equals $H_0-\sum_{\substack{0\le l<s\\\mathrm{steps}}}W_l$
for the full signed additions $W_l$. Only the tuned groups
and their tuned subsets have $H_0=0$ by this argument.
With $\epsilon=1/100$ and target weight $w$, the post-summation
power of the spacing ratio in Output (8)–(9) is
$$
 4+w-4+\epsilon-w-1+7\epsilon/2=-191/200,\qquad
 -191/200+\epsilon=-189/200<-4/5.
$$
The last allowance pays the stated growth factor. Thus this
is a bound on the entire observed output, including numbers.

Events (1)–(6) and Prescription §§2–4 work on original labels.
For a surviving block $B$ of inputs of dimensions $\Delta_i$,
its weight plus profile derivative order is bounded by
$4+\sum_{\substack{i\in B\\\mathrm{positions}}}(\Delta_i-4)$.
Two surviving positions have disjoint nonempty original label
sets. A required pair between them therefore supplies a factor
vanishing on the close plateau, also after the permitted
derivatives. Internal events and missing labels are omitted.
Active repetitions retain their multiplicities. Differentiate
earlier multipliers and recompute later rules on the changed
list when deleting an event. This gives the required separation
at fixed levels even after identifications and numerical blocks.

At fixed event and replacement levels Hybrid (5) gives
$C_{s,d,t}a_N^{1/4}+C_{s,d}M_{s,t-1}^{-1/20}$, with the
fixed geometry suppressed and spacing ratio $M_{l,t}=a_l/a_t$.
The second cost occurs only if retained positions at level
$t$ are present. This uses one history, including common births,
auxiliary incidences and the joint equation square. Choose
events, weight-four level $q_4$, odd level $q_{7/2}$, bilinear
level $q_3$, retained level and cutoff in that order. Remove
in reverse. Prescription (5) charges $M_{0,q}^{-4/5}$ at each
replacement level $q$ with constants allowed to depend on the
outer data. By (6) the remaining event deletion costs at most
$$
 C\sum_{\substack{E\\\mathrm{deleted\ events}}}M_{0,q_E}^{-1/8}
$$
at event levels $q_E$, independently of their ratios. The same
estimate for partial deletions handles ties, crossing clusters
and nested collisions. This permits all event orders. It makes
no uniform assertion for arbitrary relative growth of the
inner replacement and cutoff levels.

The product box estimates extend to smooth joint tests by
summable Fourier tails with the higher derivatives used in
Output §4. Prescription §4 fixes the derivative budget per list
and bounds event counts including repetitions. Finite nets in
the lower norm then give one slow exhaustion, including sublists,
graded permutations and transported reflection. This is where
a separate fit for each measured spectator would have failed.

## 4. Common domains and the original pair

For arbitrary fixed finite physical polynomial lists I used
[Null operators (5), (12)](overlap_schedule_null_operators_dec26.md)
**bd745e458279910f444eaa5ad59139a968b680b9**,
[Pair, Theorems 1–4](overlap_schedule_pair_contact_dec27.md)
**4dbf7a9d6d18680eb6120b44600230a80212d871** and
[Applications (1)–(7)](overlap_dimension_four_applications_dec27.md)
**b489b2071233e84bd24a85cc9af2ab35f85c9fd4**.
Higher surviving weights may use the retained level. All
survivors through weight four can be obtained with original
microscopic clovers and numbers. The distinguished singleton
and separated current words stay unchanged at sufficiently
small radii. This last property and the uniform deletion bound
prevent the prescription from being an unrelated assignment
of coincident distributions.

I checked the following intersections.

* Without elementary gluino and equation rows,
  [Graph (1)](overlap_microscopic_marks_graph_dec26.md)
**634e9b24acb79b9589793c1cc9b97306c9a27d8e**
  compares centered output for its whole list.
  [Auxiliary (1), §5](overlap_microscopic_marks_auxiliary_dec26.md)
**b2eb6e8d4745de6cc28f2c7686f3659e166df2ad**
  also compares raw output for the thirty low coordinates and
  their derivatives.
* [Block (1)–(2)](overlap_microscopic_marks_block_dec26.md)
**c59bd402aae03b0d063e9504350be1bb5e587fdd**
  includes a fixed graph, the history, and all coordinates at
  fixed finitely many nested ternary widths $u=3^j/32\le d/32$
  at period $d$. It retains noisy and noiseless gluinos,
  equations with the combined subtraction and raw, centered
  or mixed auxiliary choices. Arbitrary joint bounded Borel
  tests are allowed on the fixed output graph and history.
  The direct estimate applies to a singleton and separated
  clovers. Readings adds the overlapping pair with exactly two
  physical positions and these measurements. Further physical
  marks, including probes, use Prescription on the entire list.
* At fixed $s,d$ the result for physical sublist $I$ and
  measured coefficient $J$ is Prescription (1) in total
  variation with the full output norm. The factor
  $\operatorname{sgn}(I,J)\mathfrak m_J(dW_0)\otimes\nu_s(I;dA)$
  uses one joint measured coefficient on the fixed graph $W_0$
  and the completed physical output on the history $A$.
  Replacing that measured coefficient by separate means would
  lose its incidences. For the period limit use only lifted local
  tests with the margins of [Volume (3)](overlap_joint_schedule_volume_dec26.md)
**48faa6d0fc2eb97759fbc6e3de2f1ade5411e5a2**.
* [Fixed limit §1](overlap_joint_schedule_limits_dec26.md)
**61cffc261002b5877ff8a6035100c614e8fbff8b**
  has further retained families, including unblocked rows,
  shrinking smooth tests, gauge averages, paths, rays, local
  columns and square sums. [Evaluation (1)–(3)](overlap_joint_covariance_evaluation_dec27.md)
**b05723c06ecd352845b0eed53e1d945ec387f16e**
  and Applications §4 use their measured functional. Restriction
  to the common rows gives the preceding functional. There is
  no direct original bare comparison for all these extra rows.

For the previous hold, take one fixed cell $Q$ and a common
bump for the two current tests $f_1,f_2$ with nonzero product
integral. In the two same-color equation coordinates of
$C^{-1}\xi_Q$ with charge matrix $C$, the shift must hit both
field slots. Thus Readings (1) measures the alternating
bilinear coefficient with the site weight $a_N^4$ minus the
alternating **double** clover sum with weight $a_N^4/3$.
The third comes from the invariant adjoint color tensor.
The transports are the full actual paths and the scalar
has no slots. Reversal uses the same test and the opposite
sign. This fixes all six $\kappa^{\rm test}_{\alpha\beta}$
for spin pairs $\alpha<\beta$ at the actual finite projections.

By [Joint (1)–(3)](overlap_coincident_marks_joint_dec26.md)
**a3348140cdf037f67baf19cd973978ded77665be**
and [Local (3)–(5)](overlap_coincident_marks_local_dec26.md)
**63265d27875b070485be750f12df15deb2480396**
the error replacing the earlier six numbers is bounded by
$C\exp(-c y^{1/5}\log y)$ for $y=x_N$ of Readings, while the
readings grow at most as $C_\delta\exp(C_\delta y^\delta)$
for every $\delta>0$. Fix $0<\delta<1/5$ for the finite
coefficient operations. Readings (3) integrates $f_1f_2$
against the six alternating spin forms with the supplied
color metric. Pull larger sources to each finest measured
corner. A common orthogonal transport cancels and subdivision
adds the integrals. The result $\mathcal L_N^{\rm test}$ is
therefore compatible with restriction and refinement.

Insert $\exp(-\tau_1\tau_2\mathcal L_N^{\rm test})$ for the two
odd marks $\tau_1,\tau_2$ **inside** the original integral.
This subtracts the form times the whole unmarked coefficient
in source order. In field order it adds the form alongside
the fine pairing, centered bilinear and number of
[Marked (7)](overlap_marked_identity_dec26.md)
**42e7bd87deb31f5a72dc61563e70c0e81b69614a**.
By Readings (4)–(5) and Prescription (1) both corrected pairs
tend to the same answer. Their difference cancels the original
raw pair. This proves the needed comparison without taking a
limit of either counterterm separately.

A further check concerns a field-order bilinear change $+v$.
For the matrix $B_N(v)$ of
[Measured bilinear (1)–(4)](overlap_bilinear_measured_contact_dec27.md)
**de558f8f22bb2a9fc66af3b17f275a7d124ea5a7**
the reading change is exactly
$$
 -[B_N(v)]_{\alpha\beta}
 \frac{a_N^4\sum_{\substack{z\in Q\\\mathrm{sites}}}
               f_1(a_Nz)f_2(a_Nz)}{\int_Q f_1f_2}.
$$
A number changes none. On the unrestricted bilinear space the
limiting kernel is the two mass directions. On the four axial
directions the pullback to the original equation sources is
$+\mathsf z_d\gamma_\mu\gamma_5 C^{-1}$ in the notation of
Readings (8). This cancels the single axial field response
in field order, including its sign. Thus changing a pair and
then comparing gives the same answer as comparing and changing
the completed pair. Raw vanishing of all six coefficients
would be a different assertion.

## 5. Legendre comparison and independent finite controls

Use [Two currents (9)–(19)](double_current_legendre_contacts_dec08.md)
**b7e0a3ef6ad909ba5007fa9b676501a9a087f98a**
and [Inverse (1)–(6)](overlap_coincident_marks_inverse_dec26.md)
**c80f15c18716c5aa5ebd862ab497ebd919be5bea**
on the whole marked polynomial, including its mixed terms.
At fixed period the distinct noisy positive widths have the
unmarked inverse bound $4+2\sqrt3$. The positive unmarked body
allows derivatives on compact real gauge tilt boxes. For the
comparison polynomial $P_N$, integrated mixed insertion
$R_N^{\rm test}$ and zero-mark inverse source $\eta_P$ of Readings,
stationarity cancels the first change of inverse variables.
The contribution before the subtraction to the restored transform
is therefore, up to the controlled error of Readings (6),
$$
 +\tau_1\tau_2
 \left[\frac{R_N^{\rm test}}{P_N|_{\tau=0}}\right]_{\eta=\eta_P}.
$$
The corrected comparison removes this term. Subtract the
zero-source logarithm only for the normalized functional
$\Gamma$. Degree recursion now works on all sublists, including
derivatives of previously formed coefficients.

Exchange (3) gives the free reflected determinant
$(24/\pi^4)^2(8^{-7}-9^{-7})>0$. For its two transformed
probes the limiting Gram matrix $G$ gives the exchange
$|G_{12}|^2/G_{11}>0$ and the restored second derivative
$-\det G/G_{11}$ on the separated zero-tilt test of (6).
Stationary restriction in (7) contributes
$-|G_{12}|^2/G_{11}$, recovering $-G_{22}$. The restriction
holds as a polynomial identity, hence also with overlapping
marks in the prescribed product. Use the enlarged inverse
only on its invertibility boxes. This respects the fixed-width
vanishing in [Original exchange (2)–(3)](overlap_microscopic_marks_exchange_dec26.md)
**99fcd470bc5b7c7757f1745d07e88af527def71b**.
A local period limit of coefficients alone would not justify
inverting a growing global matrix.

I independently computed in the exterior algebra on four
transformed sources, two marks and two equation slots with
exact rational coefficients. I used two fibers weighted
$1/3,2/3$, mixed quadratic and higher even terms, and nonsingular
quadratic transformed blocks with entries $2,-3$. For each
of six spin pairs, three coefficient choices and both signs,
I compared averaging the corrected integrands with correcting
the average. I solved the odd inverse by degree and checked
the displayed quotient on every restored coefficient. All
36 inside corrections and inverse identities passed. Omitting
either mark or either equation removed the mixed difference.
The inverse changed in 30 cases. Moving the subtraction outside
the integral failed in 30 cases. Reversing its sign or omitting
the denominator failed in all 36 each. The restored and
normalized changes differed in every case. All
$36\binom82=1008$ reversals of distinct odd derivatives
had opposite signs.

I also reran the ten pinned checkers for dimension four, the
schedule pair contact, microscopic marks, coincident marks,
antiperiodic Ward identity, double-current Legendre contacts,
measured bilinear contact, joint schedule, marked identity and
schedule generation. All passed with isolated Python, bytecode
disabled and warnings as errors, version 3.14 for the Legendre
checker and 3.13 for the others. These controls test finite
algebra and inputs. Convergence uses the analytic arguments.

## 6. Original Ward identity and the stress coefficient

In [the original Ward calculation (11)–(20)](ward20_current_and_defect.md)
**b329e53892664337843c780a5750c964309e57af**
the antiperiodic test and gluino have the same crossing signs.
The link velocity is periodic. Ward (1) uses the positive
centered test difference, hence the defect has positive sign
and the original link coefficient is one. For a Borel coefficient
$u$ and link vector field $X$ of that calculation, the Haar
pairing against the smooth weighted velocity coefficient $p$
is $-\int u\,Xp$. The derivative acts on the whole measured
coefficient including its law. This uses the collar at fixed
cutoff and never multiplies weak derivatives.

In Ward (2) remove the distinguished nonsingleton blocks,
incident close factors and their derivatives, and the changes
of auxiliary and equation incidences. The complement is exactly
the same sublist times the raw singleton. Physical incidences
shrink to their diagonals. Measured incidences retain their
true cell supports. For the coupling $g$, test spinor $\xi$,
row $f=\xi^TC$, units $h,t_N$, sublist insertion $O$ and
incident sum $C_N^S$ of Ward (2), the combination
$$
 \frac{Z_N}{ht_N}\left\{
  \sum_{\substack{o\\\mathrm{lattice\ sites}}}
   f(a_No)\,\omega_{d,N}(B(o)O)-g\,\omega_{d,N}(Q_\xi O)
 \right\}+\omega_{d,N}(C_N^S)
$$
converges to the sharp current on the positive test derivative
by Ward (3) and §2. Here $\omega_{d,N}$ is the original expectation,
$B$ its Ward defect and $Q_\xi$ its original variation.
In $gQ_\xi S_\nu$ the bosonic coefficient is $+4$ before the
outer minus. The odd link velocity precedes the remaining
letter. The centered derivative converges in each required
seminorm by the bound $a_N^2\|\partial_\mu^3 f\|_{C^k}/6$
in $C^k$. Adding the completed difference in §2 supplies the
trace current. Matrix (7) with its factor $-\kappa$ and
Pair (5) give the same physical divergence in the modified
calculation. One must carry all earlier integrated and field
blocks when changing products. Derivatives on different
profiles commute on the common polynomial, with graded signs
from slot order. This also explains why the equality survives
the marked operations of §5.

In field order $\bar J J$ the stress coefficients are $+a,-a$
for the two divergences with $a>0$ fixed by the bracket.
Using the orientation $\varsigma$, neutral bilinear $R$ and
spin tensor $t^\mu$ of Pair, the respective additions inside
the stress parentheses and the derivative coefficients are
$$
 \tfrac12\mathcal C^1+\tfrac{\varsigma}4\mathcal C^3,\qquad
 -\tfrac12\mathcal C^1+\tfrac{\varsigma}4\mathcal C^3,\qquad
 c_{\mu\nu}=c'_{\mu\nu}=\tfrac a2(t^\mu R_\nu-t^\nu R_\mu).
$$
The improvements $\mathcal C^1,\mathcal C^3$ are conserved
derivatives of $R$. The derivative terms enter with $+c,-c'$.
Opposite shifts preserve their sum. Equal chirality has
improvement flux and zero derivative coefficients in this
choice. Antisymmetry gives zero closed improvement flux.
There is no independent gauge action on invariant labels or
additional surface term. [Stress (1)–(3)](overlap_dimension_four_stress_dec27.md)
**394760428ddbeb1081768dadd0f44ae3843ed453**
and Applications fix the numerical terms with $e=0$.
Applications (1) keeps incident sets of sizes one through three
on the current and bilinear lists. Pair, Theorem 1(c), and
Null operators give the same pair coefficient beside arbitrary
polynomial fields at all coincidences. These identities on
physical words use the joint measured evaluation. Ward (3)
on a general history test identifies the differentiated
output without asserting a Ward symmetry conditional on that
history.

Thus §3 gives the two-current and all finite extensions and
their overlap compatibility. Sections 4–5 identify their common
restrictions with the corrected original measurements and
Legendre responses. Section 6 identifies the required local
contact, including its original variation. This meets all
four frozen E13.2 clauses under §1. Gate F remains separate.

## 7. Boundaries of the decision

* **E07.2 HOLD.** The full physical defect comparison, including
  rough boxes, collar, force, low modes and growing supports,
  is not established here. Matrix (6) keeps the gauge equation
  $\mathcal E_2^{(-)}$ multiplied by the link change $q_N-1$.
  Its small coefficient does not bound the singular insertion.
  No separate limits of the six trace weights $\ell_N^i$ follow.
* **E08.2 HOLD.** A combined divergence does not supply a common
  regulator-specific local expansion of the entire quantum
  defect with the uniform physical remainder, or its direct
  equivalent, on the fluctuating source family.
* **E10.2 HOLD.** Both renormalized field equations still need
  their separate contacts beside arbitrary physical composites
  and justified substitutions in the current channel.
* **E12.2 HOLD.** The separate gauge, link and fermionic actions
  on every generator, including higher derivatives, mixing and
  physical normalization under allowed changes, do not follow
  from the combined variation.
* **E15.2 HOLD.** Full spacetime source consistency and vanishing
  or permitted anomaly-preserving removal of residuals on
  fluctuating configurations in every required sector remain
  open, including zero-density strata.
* **E16.2 HOLD.** Restriction, reflection and graded agreement
  of these products do not identify all four real transformations
  in one normalized functional on every physical source.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
