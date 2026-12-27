# Independent review of the gauge projection in the current channel

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2, E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/heat_audit, a distinct same-family
internal AI reviewer.

**ACCEPT** [Projection (1)–(7)](overlap_curvature_projection_dec27.md)
**dc0b08dd826d19f136e698d31c973742f24b7e44** at
**7974bd0c109d479b5ad0b1eba168e17606d8ba84**,
tree **a6f97034408f6eab62fe90893d824772d4fb1dbe**,
parent **69322088d78bfd905472b0d6557afc1d95182987**.
I verified all 24 input blobs at both commits.
[Detector (1)](overlap_curvature_gauge_dec27.md)
**69042975e1d9bbeacd82ed3324b76ff3aa3908df** is an input with a
[separate review](overlap_curvature_gauge_review_dec27.md)
**c2c866ee7ceef64840491501d7d5e54a961c0602** by /root/folded_review.

I retain the massless adjoint Majorana half-overlap on periodic
fundamental $SU(2)$ links with four antiperiodic spin axes, zero
angle, trivial imposed center, original vacuum and all saturations.
Use the zero vacuum energy selection of
[Symmetry, Proposition 1](overlap_schedule_symmetry_dec26.md)
**3d37f7dc1b91786a7556e9a66f32785911267f97**.
The cutoff limit precedes the period limit on the selected sequences.
I assume the cited adjoint estimates and their §§7–16, 118–120
inputs from the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**.
Proposition 118.6 and Lemma 118.7, pp. 954–955, keep the ordered
insertion and shared draws. No separation of the measured word
from the variation is assumed in the general formula.

## 1. Counting and transporting the four rows

For plus output at charge $-1$ modulo four I checked
[Supercurrent, Lemma 2](overlap_supercurrent_separated_dec25.md)
**c7243f773b7215c5e43a3654569860108ad099b8**
by integer characters. The input times the dual output descends
to the 192 proper signed permutations. For each group element write
$v$ for the vector trace, $a,b$ for the traces on the two halves
of the two-forms in plus and minus order and $h=a+b$.
The products of the two Weyl characters give $v$ for unlike
chiralities and $1+a,1+b$ for like ones. The Hodge star on oriented
planes gives $a-b$ by taking its trace after the group element,
with the duality ordering matched to the Weyl spaces.

| Input | Character paired with plus output | Sum | Multiplicity |
|---|---|---:|---:|
| Undifferentiated current | $hv$ | 0 | 0 |
| Current with profile derivative | $hv^2$ | 384 | 2 |
| $F\nabla X$ | $hv^2$ | 384 | 2 |
| $(\nabla F)X$ with Bianchi | $(hv-v)v$ | 192 | 1 |
| Three gluinos | $(1+a)(a-1+b)$ | 0 | 0 |
| Dirac equation with one curvature | $(1+a)h$ | 192 | 1 |
| Gauge equation with one gluino | $v^2$ | 192 | 1 |

In the cubic row the color alternating tensor makes the spin
indices symmetric. The allowed parts are the symmetric cube of
plus and one plus times the symmetric square of minus.
Interchanging the two halves gives the reflected count.
The two spin components carry one common set of coefficients.

In [Equations (1), (5)](overlap_schedule_field_equations_dec26.md)
**674823e519b703f01a1f50f78ac91f3258a65b38** the lowest odd
weight is $7/2$. A color multiplier for the Dirac equation at
weight $5/2$ must be even and has at most weight two. For the
gauge equation at weight three it must be odd and has at most
weight $3/2$. This leaves exactly the last two rows in the table
and no profile derivatives of equations. The two summations by
parts have a plus sign between the two differences. The minors
of Projection (1) in lexicographic order of the four columns are
$0,1,0,-1,0$. Thus the null multiplicity is four in five.

[Stationary history §1](overlap_schedule_stationary_dec26.md)
**2aed01970a66f66d323d33ed362d1e66aabe5280** gives $J_0\ge6$.
Thus the $7/2$ and $9/2$ singleton reference levels of [Products (1)–(3)](overlap_schedule_products_dec26.md)
**6e9b4c707fe61b3e652d119cd70eb058fc749b41** are zero.
Use the affine profile in mesh units $a_s$. The centered
difference then reads one. The derivative on the actual profile
carries $a_s$. Changing to $b_s^2a_s$ divides that derivative
coordinate by $b_s^2$ for the same insertion. Only the fixed
reference conversion is needed. The parent profile on the child
has slope $1/L$ at step ratio $L$. Its offset is bounded, including
the shifted profile reads of Equations (5). Keep both rooted
terms until the final site sum. Agreement of the first jets by
the product rule suffices for the readings of a differentiated
whole current. Its remaining stencil enters Equations (8)–(11).

[Reflection §5](overlap_schedule_reflection_dec26.md)
**beb174559c379ad9e4ffc9b8e89671e49aeee1ba** and the charge
selection in Supercurrent §3 preserve the channel under readings,
lifts and inverses. For a separated spectator project its whole
ordered word to the opposite charge before applying the full
equation. Equations (6), (13)–(15) then put every iterated
limit point of the four transported rows in the physical kernel.
The inverse change of [Short (3)–(8)](overlap_schedule_short_distance_dec26.md)
**405ee400d23b32b4ea4bdf69bd671c8a1e94a5e2** preserves this same
channel. The short-distance inclusion therefore gives the upper
bound four there. In the five-dimensional space one nonzero
separated functional suffices to bound the kernel by four at all
large selected periods. All fixed-period limit points lie in it
and have dimension four. This proves uniqueness in both limits
and uniform transversality to a fixed complement.

## 2. Comparing with both whole equations

The minor and Equations (10) give a uniformly bounded inverse
on the four microscopic vectors. With spacing ratios
$M_{l,s}=a_l/a_s$, (7) and (13) there give the cost
$C_\eta M_{0,N}^{1/2+\eta}|V|$ for a null label $V$.
The row factor is $a_r^4$ at reference $r$. The two rooted
summations by parts have zero total insertion and zero operation.
For negative charge Equations (14) gives the required array
estimate. For positive charge,
[Breaking (16a)](overlap_schedule_breaking_dec26.md)
**0992360b2935d173f30409d694a615f25f76e188** applies individually
to both rows. Multiplying by the coefficient cost, the powers
on $M_{0,l}$ and $M_{l,N}$ are respectively
$$
 (1/2+\eta,-1+2\eta),\qquad
 (-3/2+2\epsilon_1+3\eta,-1+2\epsilon_1+4\eta).
$$
For $0<\epsilon_1\le1/100$ and arbitrarily small $0<\eta\le1/100$
both give Projection (3). This argument never divides a coefficient
by the normalization of the current. The collar term keeps
$2\kappa/\beta$ in the force and the failed-test gain
$e^{-cS_N^2}$ of Equations, Lemma 2(a).

The singleton scalar vanishes by oddness. In the product identity
retain all incident numerical terms, including the translations.
With the two whole equations, first split the derivative on the
even source exponential and on the output as in
[Incidence (1)–(2)](overlap_variation_incidence_dec27.md)
**02ede945f88b2757c5fedf9d1f0454448adda994**.
A double deletion leaves the cross derivative with coefficient
one and the output double deletion with coefficient one half.
The link derivative acts also on the conditional law.
In [Null (15)–(21)](overlap_schedule_null_operators_dec26.md)
**bd745e458279910f444eaa5ad59139a968b680b9** the separated
detectors determine the complementary field and then the scalar
on each sublist. Repeating the exact row identity avoids multiplying
a small error by a growing null coordinate.
[Output (3)–(4)](overlap_variation_output_dec27.md)
**797288575d8246151fb0da4e30a300594f51e840** gives a single factor
$M_{l,N}^{-1/20}$ in each forcing partition and a summable scalar
remainder. The first error at fixed observing level $s$ and
period $d$ is bounded by $C_{s,d}a_N^{1/20}$. The graph replacement
allows these polynomial row costs. This gives convergence in
variation of the completed sum and subsequently the local
operation in the same complement.

## 3. Detection and subtraction

Use the fixed gauge-only test and separated word of Detector (1).
All relative jets on nonempty incident sublists vanish.
[Gauge (1)–(3)](overlap_marginal_gauge_dec27.md)
**ec581b658b70975412b0f395bc928f2358c1d897** annihilates the gluino
operation on this measurement. The measured values of Projection
(2) and [Current (1)](overlap_marginal_current_dec27.md)
**ded8854379930864d38f6ac3f2b21acf75ce1a54** thus have the common
factor $\mathcal I_N(\mathcal E_2(f),W_N;Y)$ with coefficients
$a_r^4\alpha_2(V)$ and $Z_Nq_N$, respectively. The second measured
value is bounded away from zero beyond the successive thresholds.
The common factor cancels exactly. Taking both limits on a fixed
basis of the four-dimensional space proves norm convergence in
(4). The current label $V_J$ gives value one in the final limit.
Replacing $Z_Nq_N$ by $Z_N$ multiplies the ratio by $q_N\to1$.

The limiting functional therefore has rank one. At the cutoff,
subtracting $V_J$ times the ratio of the functional at $V$ to
its value at $V_J$ projects onto its three-dimensional kernel.
This projection converges in the same two limits. Under the cutoff
isomorphism its image imposes precisely $\alpha_2=0$. This controls
the joint span of both summations by parts and the gluino row.
It gives no convergence of any particular constituent line.

For arbitrary exterior measurements, retain all the terms in
$\mathcal I_N$. In the ordered basis of full equation operations
the difference of primary coefficients is
$$
 a_r^4(\alpha_1,\alpha_2)
 -\frac{a_r^4\alpha_2}{Z_Nq_N}(-Z_N,Z_Nq_N)
 =a_r^4(\alpha_1+\alpha_2/q_N,0).
$$
Thus all mixed hits of the second equation cancel before either
limit. The first still uses $2\gamma(F)\cdot P_+DX/(h_Nt_N)$
with both input chiralities and the entire $(1-D)C^{-1}$ of
[Deletions (1)](overlap_composite_contacts_dec25.md)
**02e29204efe6f5ff3735143eb36d3046fb870056**. Removing two
letters introduces the relative field-order factor $\mathrm i^2=-1$.
The same finite scalar multiplies every secondary term of Current.
Convergence of the two completed expressions and the scalar gives
(7) without taking limits of individual secondary terms.

For an incident sublist $J$ the residual weight of a relative
Taylor coefficient $\beta$ is
$$
 W_J-|\beta|=\tfrac92-|\beta|+
 \sum_{\substack{i\in J\\\mathrm{physical\ fields}}}(\Delta_i-4).
$$
Below four there is no secondary row. If every jet at weight
at least four vanishes, the primary alone therefore converges.
For a nonempty sublist of dimension-three bilinears this weight
is at most $9/2-|J|\le7/2$. A separated additional position
kills the corresponding incident jets. By contrast a single
dimension-$7/2$ field at $\beta=0$ reaches four, where a gluino
row can act on a fermionic measurement. The gauge-only test
cannot exclude such a term.

## 4. Checks and remaining scope

I ran the following with Python 3.13.2 and `-I -B -W error`.

| Checker | Git blob | Passed |
|---|---|---:|
| [Supercurrent](check_overlap_supercurrent_separated_dec25.py) | 49b5dd85ddab5db96bb39e9ac26893273e5dd09f | spin, ket, force, recursion |
| [Breaking](check_overlap_schedule_breaking_dec26.py) | d123031627cc6994050cd91dca9c8aba58a9a757 | 1977 comparisons |
| [Equations](check_overlap_schedule_field_equations_dec26.py) | 181a9a0ac0cf4287cc869d7ac43f43e6f510dd14 | 2670 comparisons |
| [Null](check_overlap_schedule_null_operators_dec26.py) | 50c2814e1ace45d3d71e2d704d7c68df0b4bce1b | 2877 comparisons |
| [Variation](check_overlap_variation_dec27.py) | 4c1ab28043e740598918acf693aff7736696f5c2 | 15 tests |
| [Marginal](check_overlap_marginal_dec27.py) | c8484e9d45349ad69883b960e3e812a106ff97cf | 6 tests |
| [Deletions](check_overlap_composite_contacts_dec25.py) | faed267c79c0d7064ed63fed40cd68116b342d70 | 32940 slot-word choices |

In independent rational controls with seed 3052704, all 200
antiperiodic summations by parts gave zero. All 300 kernel
projections were idempotent of trace three. I checked 1500
gauge ratios and corresponding primary subtractions on 16
coordinates. Reversing the sign of $\alpha_2/q_N$ changed
1499 results. Replacing $q_N$ by one in that term changed 1399.
These checks cover finite identities only.

Under [map 1.34.0](../../milestones/ledger.json)
**8fbec700aa52d0577beda717670de3bf9ebd3e2b** the separate
normalization of the pure gluino row, its nonvanishing, arbitrary
individual equation contacts, the full uniform breaking estimate
and the complete physically normalized transformation with mixing
remain open. This review makes no grade decision.

Signed by OpenAI Codex GPT-6 /root/heat_audit,
internal AI reviewer under Li Botao, 27 December 2026, 16:29:04 UTC.
