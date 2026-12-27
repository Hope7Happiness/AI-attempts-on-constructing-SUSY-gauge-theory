# The separate gluino count at coincident physical and measured positions

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **776c61b382e7eacb6d744af5aac18e7fc9bce087**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7, pp. 954–955, for the
shared substitutions. Assume the estimates of §§7–16 and
118–120 used in the cited adjoint inputs. Use the selected
massless four-axis antiperiodic SU(2) adjoint Majorana
half-overlap, periodic fundamental links, angle zero,
trivial imposed center, original vacuum and all saturations.
Take the cutoff limit at fixed selected period first.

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

## 1. Contacts in the physical exponent

Use the thirty low fields on the common schedule of Products.
Keep the six bilinears of weight three and all twenty-four
curvature–gluino components of weight $7/2$, in the reference
coordinates of Matching. Use arbitrary finite lists including
repetitions, independent sources of square zero, and every
restricted sublist. Use compact smooth profiles, initially
one per position. Write $T=e^S$ for the original completed
physical insertion, with all numerical terms of Translations
in $S$ **with their signs**. Here $S$ is the even exponent,
unrelated to the one-step column of Spin. Use field order
for the letters and keep the sources in front. At the end
return the labels to their prescribed order as in Low
contacts. Let $u_Y$ read the full centered output of Euler,
including the common graph if present.

Take $g$ smooth scalar and $P=1,P_+,P_-$. Use $gP$ for
the spin matrix of Euler. On one unweighted raw stencil
of Matching (1), let $P$ act by replacing one letter by
its projection and adding over the letters. Denote this
induced map on stencil coefficients by $n(P)$. For the
identity its eigenvalues on the two weights are $2,1$.
For $P_\pm$ the count is $2$ on the corresponding same-chirality
pair, $0$ on the other pair, $1$ on the mixed pairs, and
$1$ or $0$ on a curvature–gluino according to the chirality
of its one letter. With the singleton matrix $C^2$ of
Matching (1), put
$$
                  n_N(P)=(C^2)^{-1} n(P) C^2 .                    \tag{1}
$$
In this formula $C^2$ means the second prescription, not a
square. On a physical coefficient apply $n_{g,N}$ by
summing the action on each input vector by (1) together
with multiplication of its profile by $g$. In particular
all profile derivatives of a numerical term act on the
changed profiles. Apply $n_{g,N}$ also on the positions
of the coefficient inside $S$. The difference
$$
                     n_{g,N}S-\delta_{gP} S                        \tag{2}
$$
is the sum of the following terms.

* On every block use $n_{g,N}$ on the entire numerical
  coefficient of the block, including any singleton.
  For the basic thirty fields the translation-averaged
  singletons vanish by Matching §1.
* On two odd positions with vectors $v_i,v_j$ and tests
  $f_i,f_j$, in that order, write $H^2$ for the field-order
  bilinear coefficient of Low contacts. Use the bare
  bilinear with density
$$
       H^2(n_N(P)v_i,v_j)+H^2(v_i,n_N(P)v_j)
                              -n(P)H^2(v_i,v_j)                    \tag{3}
$$
  on $g f_i f_j$. The field-order sign converts to the
  negative for the ordered pair of odd sources in $S$.
  Use the same conversion back for the full coefficient.

Indeed the bare singleton terms cancel by (1). Each letter
there is at the site of its test. By Low contacts (1) a
nonsingleton field is possible only for the displayed pair
and has no derivative. Applying the same counting rule
at its one site gives (3). No value of a bare scalar
has been bounded separately.

For $P=1$ the two terms with $H^2$ in (3) each give $H^2$
and the last gives $-2H^2$, so the **only** terms of (2)
are numbers. For $P_\pm$ decompose the odd inputs into
their two charges modulo four. They keep their chirality
by Matching §1. Opposite charges give a neutral bilinear
with one of each chirality, and (3) is zero. On two
positive charges and $P_+$, (3) is twice the negative
chirality pair component of $H^2$. On two negative charges
it is minus twice the positive chirality pair component.
The $P_-$ answers are their negatives. Neither charge
modulo four nor (1) sets these last coefficients to zero.

## 2. Removing the two physical deletions

Let $K$ be the matrix in Euler (2) for $gP$. Define the
coefficient acting on the physical insertions alone by
$$
  K^{ab}\partial_b\partial_a T
      = K^{ab}\big(\partial_b\partial_a S
                     -(\partial_a S)(\partial_b S)\big)T .         \tag{4}
$$
The sign is from the odd first derivative of the even
exponent. The pairing identifies the sites. The right
side of (4) has a numerical source polynomial times $T$,
plus an insertion whose **integrated output measure**
at fixed $s,d$ has variation at most
$$
                       C_{\epsilon,s,d} M^{-1+\epsilon},
       \qquad M=M_{0,N},\quad 0<\epsilon<1 .                       \tag{5}
$$
The following recursion specifies exactly which numbers
to take. It uses only the given stencils and starting
exponent, and does not test the output.

The two deletions on one stencil in (4) give a number from
the bilinear of a singleton or of a pair of odd labels.
Keep it in the numerical polynomial. For the terms on two
blocks write $w,w'$ for their weights, three or $7/2$.
A bilinear on a pair has weight three also in Products (2).
With the sign of (4), join the two stencils. The remaining
letters give, in order of increasing weight,
$$
 \begin{array}{c|c|c}
   (w,w') & \text{nonzero type after deletion} & w''=w+w'-3\\ \hline
   (3,3)& X\cdot X &3\\
   (3,7/2),\, (7/2,3)& F_p\cdot X&7/2\\
   (7/2,7/2)& F_p\cdot F_l&4 .
 \end{array}                                                      \tag{6}
$$
Here $X$ is the centered raw letter in the stencil and
$p,l$ are clover planes. The dot is the adjoint metric.
The two deleted ends have no transport to another site.
In particular the last term uses the product of two actual
clovers. By Fields (4)–(5) and Weight four (1) these are
members of the bare stencil space. At weight four its
$21+64$ coordinates have the identity readings on those
normalized stencils. Thus no comparison error from
different clover shapes is needed.

By Products (6) the coefficient per site in (6), in
normalized stencil units, is bounded by
$$
        C_\eta M^{w+w'-8+\eta}
                       =C_\eta M^{w''-5+\eta}\qquad(\eta>0).       \tag{7}
$$
The spin pairing is bounded, the removal of the two
letters gives the two inverse spin weights, and any
fixed conversion between the raw units costs at most
a scale polynomial of Step (4). Use smaller losses
before taking the product. There is just **one** site
sum left, also for the two-clover term.

Return a stencil of weight $w''$ to its physical
coordinates by the inverse of the lift in Products (3).
At $3,7/2$ this costs at most
$C_\eta M^{4-w''+\eta}$ by Columns (4)–(7) and Breaking
(1). At weight four keep also the $24$ derivative
coordinates on the bilinears, with profile units $a_s$
as in Older fields §1. The cost on this total weight
is at most $C_\eta M^\eta$ by the last paragraph of
Older fields Lemma 2. In detail the reverse step is
$L^4\mathcal M_s$. On weight four and the weight-three
columns on one profile derivative it is bounded by the
pre-ratio constant, since for the latter $L^4 L^{-3}L^{-1}=1$.
The component of weight three **without** a derivative
is absent. The two clovers have charge zero modulo four
and are even under inversion of all four axes. The
charged bilinears are excluded by charge and the neutral
axial vector by this proper inversion. The column maps
respect both symmetries by Reflection §5 and the
symmetric choice of Fields. This applies to the map
on constant test jets, before applying it to any
profile. On the other jets a derivative is retained.
No null or total derivative column has been dropped.

Thus the joined term is a sum of bare singletons with
physical vectors bounded by $C_\eta M^{-1+2\eta}$.
Use the full singleton version of the products, including
the formal derivative columns when needed. Restore each
as a completed singleton minus its scalar. Record the
latter with its sign. To multiply such a completed
singleton $O$ by a complementary product, use
$$
 T_N(O) T_N(O_A)=T_N(O\,O_A)-
     \sum_{\substack{\varnothing\ne J\subseteq A\\
                        \mathrm{incident\ sublists}}}
          \pm S_{\{O\}\cup J}\,T_N(O_{A\setminus J}) .              \tag{8}
$$
Here $S_{\{O\}\cup J}$ is the coefficient of the starting
exponent on that block, including its number, with the
source permutation of the left hand side. This is the
partition according to the block of the new position.
Keep its numerical part times the complementary product
in the numerical calculation. Repeat on its nonscalar
part.

Every new nonscalar on the right of (8) has top
$w_O+\sum_{i\in J,\ \mathrm{labels}}(\Delta_i-4)\le 7/2$.
By parity and the minimum weights it is exactly at
$3$ or $7/2$, without a new test derivative, or absent.
A previously differentiated bilinear uses its own
differentiated test. Products (6) and the reverse cost
above therefore give at most $C_\eta M^{2\eta}$ per
additional conversion. Each call consumes a nonempty
set of original labels. Choose $2\eta(1+|I|)<\epsilon$
for the original list $I$. All terms still containing
the new label after completion obey (5) by the full
density bound of Limits (1) on a fixed level. The
recorded numbers act only on the consumed sets, with
one common position in each summand by Translations.
Their complementary sum is precisely multiplication
by $T$. Denote this signed numerical polynomial by
$\mathsf n_N^\chi$. Its coefficients need not be small.
This proves (5) before contraction with $Y$. Graph
(1)–(3) applies also here, with polynomial coefficient
costs and bounded microscopic stencils, giving the
same estimate on the shared graph.

## 3. The continuum identity

Write $\nu_{s,N}$ for the centered output including the
physical product as in Spin. In (9) the notation
$n_{g,N}\nu_{s,N}$ acts only on the physical inputs,
and $\nu^{(N)}_{s,N}$ is Spin (1) with $gP$ on the
**measurement**. With the norm on coefficient measures,
Euler (3)–(5), (2) and (4) give
$$
 \begin{aligned}
 \bigg\|&
   \omega_{d,N}\!\left(\left[
       -\lambda^T CgP D\lambda+\operatorname{tr}(gP)
       +(n_{g,N}S-\delta_{gP}S)+\mathsf n_N^\chi
                          \right] T u_{(\cdot)}\right)\\
     &\qquad - n_{g,N}\nu_{s,N}-\nu^{(N)}_{s,N}
       \bigg\|_{\rm TV}\le C_{s,d}M^{-1/3}.                        \tag{9}
 \end{aligned}
$$
Indeed $n_{g,N}T=(n_{g,N}S)T$ by the sum over positions.
Use (5) with $\epsilon=1/2$. For the sum of both lines
of Euler (1) omit $\mathsf n_N^\chi$ and the error is
zero. This is an equality of integrated coefficients
with the original vacuum in every case.

For $P=1$, the physical term on the right counts two
letters at every bilinear and one at every odd input,
with factor $g$ at that position. For $P_\pm$ pass to
the limit of (1) as follows. On the charged subspace
in the first prescription $C^1$ is a common scalar
times $\mathsf G_{N_1}^{-1}$ in Witness (15), in its
fixed raw basis. The two charges have the same bare
units. Here $N_1$ is the corresponding older depth.
Consequently (1) on that subspace is exactly
$$
      U_{d,N}\mathsf G_{N_1}\,n(P)\,
                 \mathsf G_{N_1}^{-1}U_{d,N}^{-1},                 \tag{10}
$$
with $U_{d,N}$ of Matching (2). Use the actual finite
products of matrices of the given period. The uniform
tail of Witness (15) and the fixed-level limits there
give the iterated limit $\mathsf G_\infty$, invertible
by its bound near the identity. Matching (6)–(7) gives
the limits of $U_{d,N}$ and its inverse on the same
selection. Thus on $U\mathsf G_\infty v_\pm$ the
limiting counts are the corresponding $2,0$ or $0,2$.
The neutral and odd counts already hold at finite
cutoff by the charge decomposition. In particular no
small error on a mixing matrix was multiplied by a
potentially divergent number.

The right side of (9) without the norm has the two
limits by the physical products on the centered output
and by Spin and Period. At fixed $d,s$ use variation
on each stabilized graph, then the local tests of
Period in the period limit. Joint smooth tests use
the same Fourier expansion with additional derivatives
as in Limits §4. This extends the physical count of
Earlier equations (5) to overlapping observations.
For the total count and for opposite-charge pairs the
corrections in (9) are numerical only. For a repeated
charge the displayed field (3) is retained when making
a chiral count. No separate limit of that bare coefficient
or identification with a normalized supersymmetry charge
has been inferred.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
