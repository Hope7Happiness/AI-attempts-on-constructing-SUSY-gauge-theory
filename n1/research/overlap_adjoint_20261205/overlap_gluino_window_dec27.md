# One physical spinor touching a measured gluino or a measured curvature

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **bb45dba25ee963ce8585894b0f8158d1141b2d3e**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7, pp. 954–955, for the
shared substitutions. Assume the estimates of §§7–16 and
118–120 used in the cited adjoint inputs. Use the selected
massless four-axis antiperiodic SU(2) adjoint Majorana
half-overlap, periodic fundamental links, angle zero,
trivial imposed center, original vacuum and all saturations.
Take the cutoff limit at fixed selected period first.

* [Short (1)–(29), Theorems 1–2](overlap_schedule_short_distance_dec26.md)
  **405ee400d23b32b4ea4bdf69bd671c8a1e94a5e2**.
* [Symmetry (6), Theorem 3 and Proposition 1](overlap_schedule_symmetry_dec26.md)
  **3d37f7dc1b91786a7556e9a66f32785911267f97**.
* [Projection (1)–(7)](overlap_curvature_projection_dec27.md)
  **dc0b08dd826d19f136e698d31c973742f24b7e44**.
* [Detector (2)](overlap_curvature_gauge_dec27.md)
  **69042975e1d9bbeacd82ed3324b76ff3aa3908df**.
* [Fields (1)–(5)](overlap_fields_all_dimensions_dec25.md)
  **62a24320746e84e9a011578754baed6f9886bbbd**.
* [Columns (1)–(10)](overlap_schedule_columns_dec26.md)
  **0af3494e8e99bbc22130965f8848da43fbe0af50**.
* [Step (1)–(5)](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.
* [Products (3)–(12)](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Limits (1)–(8)](overlap_schedule_limits_dec26.md)
  **6cb1cb6755310124994ad9b99596bf95b2c66336**.
* [Reflection (12)–(14), §5](overlap_schedule_reflection_dec26.md)
  **beb174559c379ad9e4ffc9b8e89671e49aeee1ba**.
* [Birth §§1–2](overlap_division_birth_dec25.md)
  **170603305e81144c98941902622042c53fb9ad61**.
* [Hybrid (2)](overlap_original_current_hybrid_dec27.md)
  **447ccfffabbbf4103f96167ce1f398de064e2c30**.
* [Fixed marks §§2–4](overlap_order_marks_dec26.md)
  **8f15ec7cbb92f9f578b34d0b69d17cec24aed34b**.
* [Phase (1)–(3)](overlap_current_phase_dec25.md)
  **74ff4c73469dbef9ecc1b11e5e54a8da1c763000**.
* [Rectangular (6)–(7)](overlap_occupied_determinant_dec24.md)
  **99ccc444c8cc938df7160bc6f07061d8c77ef898**.
* [Spin history §§2–3](overlap_schedule_bands_dec26.md)
  **74bd292239c35addb62e0774ca61a0914f78a452**.
* [Output (1)–(5)](overlap_variation_output_dec27.md)
  **797288575d8246151fb0da4e30a300594f51e840**.

Use the zero vacuum energy selection of Symmetry,
Proposition 1. The following estimate concerns the
five-dimensional multiplicity space in Projection (1).
There is one physical position. It may meet either
measurement. The first possible joint step is then
known exactly.

## 1. Two observation scales

Take $q$ interior in Short §1, of index $j$. Write
$u=1+\log\log x_q$, so that $P_q=\exp(u^3)$,
$\varepsilon_q=\exp(-u^4)$ and $K=\lceil u^5\rceil$.
With $L=L(j)$ and $M_{i,l}=a_i/a_l$ in the given mesh,
use
$$
  t=q+2K,\qquad s=q+\lceil u^{7/2}\rceil,\qquad
  M=M_{q,s}=L^{s-q}.
                                                               \tag{1}
$$
Here $t$ is the start of a comparison column.
The actual retained observations are at $s$. For every
fixed $C,\delta>0$, since $\log 2\le\log L\le C' u^{1/10}$,
$$
 \begin{aligned}
 P_q^C M^{-\delta}&\longrightarrow0,\\
 P_q^C M^C\big(\varepsilon_q+L^{-K/20}
                         +M_{0,q}^{-14/5}\big)&\longrightarrow0 .
 \end{aligned}                                                   \tag{2}
$$
For the last term use $x_q=x_0+(11/(3\pi^2))\log M_{0,q}$.
All levels between $q-K$ and $t$ have the same ratio
and spin weight. No step of the schedule is altered.

Use smooth compact profiles $g,h$ in the units of $a_q$,
at positive distance from each other, and the scaling
$g^{(q)}(x)=g((x-z_q)/a_q)$ of Short. Use the same
scaling for $h$ and for a spin test $f$. The latter may
overlap either support. Take the center inside one of the
fixed reflection cells of Short §3 at a fixed positive
distance from its faces. Work in its spin chart, extending
the tests with the given transitions. The enlarged reads
are in the same cell for large $q$ by Reflection §5 and (2).

In the orientation of Detector §2 write $F_+$ for the
components of the duality in the plus block of $\gamma(F)$
and $F_-$ for the other ones. Use exactly the plane
combinations $F_{ij}\pm F_{kl}$ of that section, with
the signs assigned accordingly. The subscripts $1,2$
on these components mean the first two plane partitions
of Detector (2). At each site here use the actual clover
times $\sqrt{\beta_q}$, the raw centered letter $X_+$
of one fixed plus spin component, and the adjoint metric
in the dot. The following expressions include the Birth
indicators on the factors, with a common proper-invariant
neighborhood for the difference of squares. Put
$$
 \begin{aligned}
 A&= M^{-1/2}
     \sum_{\substack{o\\s\text{-lattice sites}}}
       g^{(q)}(a_s o)\,(F_{+,1}\cdot X_+)(o),\\
 B&=\sum_{\substack{o\\s\text{-lattice sites}}}
       h^{(q)}(a_s o)\,
       (F_{-,1}\cdot F_{-,1}-F_{-,2}\cdot F_{-,2})(o).
 \end{aligned}                                                   \tag{3}
$$
These are Fields (4) in the units of Short (6)–(7).
Each clover divided by the derivative unit $t_s$ receives
$t_s\sqrt{\beta_q}$, and each letter divided by the spin
weight $h_s$ receives $h_s$. In particular $h$ in (3) is
a profile. After fixing $q$, both lists of coefficients
are bounded independently of the remaining cutoffs and
have their successive limits. Equivalently apply the
estimates below to the finite basis of unscaled stencils
and take the limiting coefficients. The same gauge draw
is used for both measurements and for all spin rows.

For a vector $V$ in the five coordinates let the
physical field be $O(I_qV;f^{(q)})$, with
$I_q=a_r^{-4}\mathcal L_{q,r}^{-1}E_q$ of Symmetry,
Theorem 3, at the reference $r$. Fix one output spin
component. In field order write
$$
  \begin{aligned}
   H_q(V;f)={}&\omega_\infty(O(I_qV;f^{(q)})\,A B)\\
     &-\omega_\infty(O(I_qV;f^{(q)})\,A)\,\omega_\infty(B).
  \end{aligned}                                                   \tag{4}
$$
We center only the even observation by its actual
value. This is a single allowed measurement
$Y=A(B-\omega_\infty(B))$ at fixed $q$. The other
partitions in the third cumulant vanish by parity.
Existence at fixed $q$ follows from Limits §§1–5,
Short §1 and Output, using the full ket at $s$.
In particular there is no prescription for a pair
of coincident physical positions in (4).

## 2. Scalar estimate

For a coordinate of $V$ of field weight $w$ take
Short (7) at $t$ with the required profile, differentiated
in the $a_q$ units for $w=7/2$. Use regular letters there.
On the cover apply the open linear parts of Short (18)
down to $s$. Denote the resulting quadratic polynomial
by $F'_s(V;f)$ as in Short (24). All five coordinates
have one curvature and one letter. The two slots cannot
contract with each other. In (3) linearize the clovers
to curls of $y=\sqrt{\beta_q}\log U$ with the clover
average, omit the indicators, and keep the raw letter.
Denote these polynomials by $A^{\rm lin}, B^{\rm lin}$.
Use Short (5) for curls and the mixed spin pair of §4
below. The superscript $\mathrm c$ denotes the connected
expectation. We prove
$$
 \begin{aligned}
 |H_q(V;f)|&\le P_q^CM^C |V|,\\
 \left|H_q(V;f)-
    \left\langle F'_s(V;f)\,A^{\rm lin} B^{\rm lin}
                            \right\rangle_s^{\rm c}\right|
   &\le P_q^CM^C |V|\big(M_{0,q}^{-14/5}
                     +L^{-K/20}+\varepsilon_q^2\big).
 \end{aligned}                                                    \tag{5}
$$
The comparison on the second line is understood before
taking the two limits in its flat term, with a successive
upper limit of the absolute difference if needed.
The estimates below are uniform in the two finer
histories. The constants depend on fixed profile norms
and supports. We use $|V|\le1$ in proving them.

Integrate the physical singleton from $N$ down to $s$.
Here and below finite representatives use the actual
matrices at those cutoffs. At $s$ put both new raw
stencils to the left of the incoming ket. There has
been no interaction with them at a finer level. Now
use Hybrid §2, including the old packing and the
new raw list. Any mixed occurrence first appears in the
step $s\to s-1$ and has the bound of Hybrid (2).
This bound uses disjoint **source labels**. The proof
of (2), through the two end sums and the restoration
of masks on their assigned domains, allows all relative
sites. We do not use Hybrid (1) with a shrinking gap.

Use the total norm, summed over roots, of Short §3.
At $s$ each of the three inputs costs at most $P_q^CM^C$.
For the physical one this is Short, Lemmas 1(a) and 4.
For (3) there are at most $C M^4$ sites, and the
individual costs follow from Fixed marks §2 with
$t_s\sqrt{\beta_q},h_s\le P_q^C$. For the connected
arrays $A_l(I)$ and extracted scalars $W_l(I)$ on a
nonempty set $I$ of these labels this gives
$$
  |A_l(I)|_1+|W_l(I)|_1
        \le P_q^C M^C M_{l,s}^{-29/10},\qquad l<s .
                                                               \tag{6}
$$
Indeed a single occurrence, including a raw start,
costs $C_{J_{l+1}}L_{l+1}^{-3}$ by Columns (2). No
child count remains in the total norm. A join of
$m\ge2$ inputs costs $p_l^{m-1}$ times the product
of their total norms by Products (7). Upon multiplying
by $M_{l,s}^{29/10}$ the linear factor is at most
$L_{l+1}^{-1/20}$ beyond a fixed level. A join costs
in addition at most
$$
   p_l^{m-1} L_{l+1}^{29/10}
                   M_{l+1,s}^{-(m-1)29/10}\le P_q^C
$$
by Short (1)–(2) and (1) here. Induct first on $|I|$
and sum the geometric series, retaining the finitely
many earlier steps with their fixed constants.
This works also for the scalars, which stop at
extraction. Only two joins are possible on the three
distinct labels. The same proof works for any
difference multilinear in one distinguished input,
retaining its extra small factor. In particular the
sum of the extracted numbers on every subset is
bounded by $P_q^CM^C$. Include the one-label scalar
of $B$ wherever it occurs.

## 3. From scalars to the measured value

For a set of labels in one cell subtract in the source
exponent **all** its extracted connected scalars, including
that of $B$. Use their reflected values in the other cells.
At levels above $s$ the only label of a given cell
already present is the physical one. On the filled torus
there may be earlier joins between distinct cells.
Use Short (12), $k=3$, $\bar w=9/2$, with its radius
replaced by $r'=P_q^{-C_1}M^{-C_1}$. We detail the
two estimates that depend on the new starts.

* At $l\ge s$ use Short, Lemma 1(a) on the single
  old label in a cell. At $l=s$ add the two new
  inputs with the bounds used in (6). For $q\le l<s$
  use (6). In the bound for the one-cell sum $g_l$
  we can pay $M_{q,l}^{1/2}$ out of $M^{1/2}$ on
  this last interval. For $l<q$ use (6) with
  $M_{l,s}=M_{l,q}M$. Thus Short (13) holds with
  $r'P_q^CM^C$ in place of $rP_q^C$. The sum over
  cells at a root uses the same spare cover unit.
* The change in weight at the step from $s$ costs
  no extra power per occupied cell. The new inputs
  enter with their actual weight at $s$. A set
  meeting $m\ge2$ cells still has at most $3m$
  labels and needs cover at least
  $c_0(m-1)M_{0,l}^{19/20}$ above the fixed lower
  level $l_0$ of Short (14). Every newly connected
  such set uses the product bound of §2. In the
  sum over an arbitrary number of inputs the
  fixed-list proof of Hybrid (2) uses the
  absolute occurrence estimates of Fixed marks §3
  with the same three lists. Color by source
  sets as there, sum the radii before the rooted
  bound, and discard forbidden repetitions in
  the absolute majorant. The label count enters
  through the weight change of Short (14) alone.
  The ratio $p_l(g_{l+1}+h'_{l+1})$ there is at
  most $1/2$ for sufficiently large $C_1$.
  In particular the quadratic term divided by
  $r'$ still has the small factor
  $r' P_q^{2C} M^{2C}$. The same induction gives
  $h'_l\le r'\exp(-c_0M_{0,l}^{19/20})$ for
  $l\ge l_0$.

Each reflected product is the actual product of the
old singleton and the retained measurements including
their raw masks. The spin factors of Reflection (13)–(14)
and the ordered lists of Birth give exactly the reflected
word. One-cell scalars cancel and the other scalars obey
the estimate after Short (14). Below $l_0$ the weights
are constant. The filled bound and chessboard step
of Short (15) now cost at most
$C(r')^{-3}M_{l_0,q}^{-14/5}$. The same estimate
holds on all nonempty sublists after enlarging $C_1$.
Multiplying back the scalar exponential on a single
cell involves finitely many factors bounded by (6).
Taking the connected value subtracts the partition
$\{O,A\},\{B\}$ exactly, up to errors of the same
order with larger powers. Thus (4) differs from the
total three-label scalar by at most
$P_q^CM^C M_{0,q}^{-14/5}$ in the successive limits.
This proves the first bound in (5). Reflection
positivity is used here before any flat replacement.

## 4. The mixed flat contraction

The incoming spin end at $s$ is regular. The new end in
$A$ is raw. Write $P$ for the occupied projection at
this level and $G$ for the block graph of Phase (1).
For a creation argument $x$ on the new left list and
a removal argument $y$ on the old list the normalized
flat pair is
$$
   y^\dagger P G x=y^\dagger Gx .
$$
For a removal on the new left list the pair in that
operator order is
$$
    y^\dagger(1-G)(1-P)x=y^\dagger(1-G)x .
$$
These follow from $PG=G$ and $GP=P$.
The rectangular contraction matrix in Phase (2)
has the same two identities at zero displacement.
Thus the first step uses that matrix without subtracting
$P$, or its reversed-order complement. The open
terms in Phase (2) have unchanged ends. At subsequent
steps all pairs are regular and have the subtraction
in that equation. These are identities on the flat
cover away from zero momentum, with the integrable
extension there. All interacting steps still use
the undivided ket.

Keep the plus rotation and $C^{-1}$ converting
the graph to two spin indices. Move the two odd
source variables past their slots with the sign
$(-1)^{2(2-1)/2}$ of Phase §1, using the same
ordering permutation at the retained insertion as
in Hybrid §2. In particular the field pair in (4)
has the opposite sign to the bare source pair
$(D^{-1}-1)C^{-1}$ of Phase. The even clovers
give no permutation sign. The analytic difference
between the mixed graph and the regular contraction
does not change the spin pole.

## 5. Flat replacement of the scalar

Make the first replacement at the level $s$ **before**
propagating any joined array. By Short (26)–(27) the
physical one-label array and the regular one started
at $t$ differ in total norm by at most
$$
      P_q^C M^{4+c_w} M_{s,t}^{-1/20}
            \le P_q^CM^{4+c_w}L^{-K/20},\qquad
             c_w=\max(9/2-4,0)+1/2 .
$$
The root sum uses one spare cover unit as in Short,
Lemma 1(a). For a lower field take its own
profile $\partial f$ in the scaled coordinates.
By the differenced version of (6) the change of
the total scalar is at most $P_q^CM^C L^{-K/20}$.
This step needs no bounds on *separated* joined
arrays above $s$.

For the regular comparison array alone use Short
(16)–(22) from $t$ down to $s$. At $s$ introduce
the two polynomials from (3). Their total costs
in (16) are at most $P_q^CM^C$. On good inputs
their covariantizations give (3) with error
$P_q^CM^Ct_q$ in the array norm by Short (17)
and the clover expansion there. The new letter
still uses its raw end on this step. For clarity,
the proof of Short (22) changes as follows.

* Terms with an array error use Hybrid (2) on the
  first step. Attachments to a mask change, to the
  background or to an old packing use the same
  enlarged send bound and assigned domains of
  Birth §2. The unmarked gain and the Gaussian
  and gauge replacements in Short §4 are unchanged.
  The unprojected new end has both absolute bounds
  of Birth. At its meeting with an old end keep
  the mixed matrix of §4 above. Its curvature
  error is bounded by the same window estimate
  before the argument projection. The other
  new label has no spin.
* In the remaining principal connected coefficient
  only this one mixed pair can occur. The full
  kernels on the cover have the same exponential
  line bounds of Short (19)–(21), including the
  analytic projection term. The subtraction of
  disconnected terms gives the mixed version of
  (18), since the raw insertion and the old
  exponent are in that order before taking the
  scalar coefficient. The independent flat curl
  law and the cancellations of tree choices use
  exactly the same curvature slots.

This proves (21)–(22) with these starts. Continue
to $q-K$. The accumulated errors are bounded by
$P_q^{CK}L^{CK}t_q\le\varepsilon_q^3$, since the
logarithm of the former is at most
$C u^9-\tfrac12\log x_q$. This crude bound is used
only on terms with the small factor $t_q$.
The part below $q-K$ is bounded by
$P_q^C M^C L^{-29K/10}$ by (6). For the remaining
flat cumulants at $q-K$ use Short (17) on the
covariantizations, bounded by the interacting
arrays of (6) plus the last errors. The argument
after Short (28) gives
$P_q^C M^C(L^{-29K/10}+\varepsilon_q^3)$.
At the upper endpoint the regular polynomial
has only open slots by the field types. Phase (2)
with §4 and Short (23) therefore identify the
result with precisely the connected flat value
at $s$ in (5). This proves (5).

The limiting contact still requires evaluation of a
singular contraction in that flat value. No limit
in which the first joint step moves with $N$ has
been used.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
