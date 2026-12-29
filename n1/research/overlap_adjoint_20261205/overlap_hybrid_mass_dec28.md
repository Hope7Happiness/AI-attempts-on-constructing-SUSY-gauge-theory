# Calibrating all sixteen equation responses using two microscopic mass tests

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E07.2, E08.2, E10.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 28 December 2026 UTC.
Input **89b46fa02ab72db7e5e37073e7f3826b58d9d69f**.

Keep the fitted massless SU(2) adjoint Majorana half-overlap, four
antiperiodic spin axes, periodic gauge links, fixed smooth collar and
orientation, zero angle, trivial imposed center, positive exponent,
all saturations and one original signed vacuum division. Use the
almost-every-coupling and zero-energy selections of the increasing
schedule. Take the cutoff limit at fixed selected period before the
period limit. Assume the hypotheses of the cited adjoint results,
including [November](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
blob **693327be07b624cd7c98344da10f6c6bab533fbb**, §§7–16 and
118–120, in particular Proposition 118.6 and Lemma 118.7, pp. 954–955.

* [Axial (1)](overlap_hybrid_axial_dec28.md)
  **ce73c945174547116eb1356aa1039c8b01e4567d**.
* [Amplitudes (1)–(5)](overlap_hybrid_amplitudes_dec28.md)
  **78e74ec49f99385db825301a6f38ec4541dc3b61**.
* [Even §2](overlap_hybrid_even_dec28.md)
  **41c05932a0cf7503a6a5499716e6e90a68e082d1**.
* [Six (1)–(4)](overlap_local_equation_six_dec28.md)
  **6935fe8d0bd0b785795ed6de11901e2427cea8b2**.
* [Incidence (6)–(7)](overlap_local_ward_incidence_dec28.md)
  **39dcf4cad175eddb0bda9a7dcb317680d38b5183**.
* [Rows (1)–(3a)](overlap_complete_breaking_dec26.md)
  **5a929d45142dc5b2042a37236fb186f63c0bc7cb**.
* [Super (9)–(9a)](overlap_supercurrent_separated_dec25.md)
  **c7243f773b7215c5e43a3654569860108ad099b8**.
* [Bilinear (1), (9)–(10)](overlap_bilinear_measured_contact_dec27.md)
  **de558f8f22bb2a9fc66af3b17f275a7d124ea5a7**.
* [Matching (1)–(2) and §3](overlap_current_comparison_matching_dec26.md)
  **9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**.
* [Modulus (1)–(3)](overlap_absolute_modulus_dec27.md)
  **64b90e0074fa9b9a9a95203aedb9696c237441f2**.
* [Common (1)](overlap_schedule_common_dec26.md)
  **c07cdcd69795530093b3566ba10ce8640ca61923**.
* [Transfer (1)–(11)](overlap_ward_mass_transfer_dec28.md)
  **a66c76080ce8b58b5a012e88bbb7b2cc50997ea6**.
* [Retained (3)–(5)](overlap_ward_mass_retained_dec28.md)
  **0f259f23f73aeeabee22681076625f26198c4c84**.
* [Response §1](overlap_ward_mass_response_dec28.md)
  **f35093409b513bee775cb40b777b473c3885dc02**.
* [Frozen scope and final receipt](../overlap_e10_local_fixed_ratio_held_source_20261228/E10-2-local-elementary-source-frozen-reviewed-extension-packet-dec28.md)
  **16b3f7be5ed08ddf2238a706efcd989a55f21196**.
* [Window §§1–6 and final cap](../overlap_e10_local_fixed_ratio_held_source_20261228/E10-2-fixed-ratio-window-single-held-mark-global-Cauchy-firstweak-dec28.md)
  **ea1bfac75ec99ea2bf9f6185aceae7a43e189ba9**.
* [Reduction §§1–2](../overlap_e10_local_fixed_ratio_held_source_20261228/E10-2-local-single-equation-hit-mass-channel-rectangular-weak-reduction-dec28.md)
  **5b5f2a535adb8cee6b2d6c02d2cf2bc6a15e2d05**.
* [Open §§1–3](../overlap_e10_local_fixed_ratio_held_source_20261228/E10-2-native-composed-open-end-firstweak-local-mass-ideal-and-mesoscopic-repair-dec28.md)
  **a15eff91f0c624384ae92badc745ab36733465f9**.
* [Schur §§1–3](../overlap_e10_local_fixed_ratio_held_source_20261228/E10-2-local-mass-final-flat-conditioned-Gaussian-primary-Schur-frame-repair-dec28.md)
  **df53362fe7279b52a66fa69cf61c07840be6d2b4**.
* [Held §§1–2](../overlap_e10_local_fixed_ratio_held_source_20261228/E10-2-one-held-local-Borel-two-spin-native-firstweak-marked-comparison-dec28.md)
  **4e7387b39ba26e601c48be60da01bae13fd6bc59**.
* [Ends (1)–(6)](overlap_occupied_ends_dec24.md)
  **3c27ff60b3809220492baf75556549295d15ff1b**.
* [Kernels §1](overlap_order_kernels_dec26.md)
  **2defd13a61842e148cf526e84dd05a93ce149c19**.
* [Fixed §1](overlap_order_limits_dec26.md)
  **3d5c89f9b1486d69f80da15a82b4fbf4979b3406**.

## 1. A calculation on one insertion

Take Axial §1. Write $g=g_0$ for the bare coupling,
$a=a_N$ for the microscopic spacing, and
$d_N=g\sqrt a\,Z_N/(h_Nt_N)$ as in Transfer §6.
Use one physical output, its spin component and charge
projection, and one of the sixteen local labels with a
fixed spin polarization. The physical test is $f$ and
the equation test is $b$, smooth on the indicated lifts.
Keep their source order as in Incidence (6).
Extend by linearity, including the shuffle into an
ambient coefficient **after** this calculation.

Let $v_{d,N}^{\rm m}$ be the mass block of Amplitudes
(5) on the **whole** resulting direct single hit, in
the physical basis of Bilinear (1). Write
$\mathsf Z_{d,N}^{\rm m}$ for the restriction of the
field coefficient map in that equation. There is a
finite signed column $I$ in the two *bare* mass
coordinates, specified in §2 below, such that at every
sufficiently large fixed selected $d$,
$$
  \boxed{\displaystyle
    v_{d,N}^{\rm m}
       =d_N g^2\,(\mathsf Z_{d,N}^{\rm m})^{-1} I
         +o_d(1)
       =4d_N\,\mathsf Y_d^{-1} I+o_d(1).}                          \tag{1}
$$
Both components are bounded at this period. With
$A>0$ denoting the translation coefficient called $a$
in Modulus, this gives
$$
  \lim_d\lim_N\frac{|\kappa|}{\sqrt A}\,v_{d,N}^{\rm m}
                            =2\mathsf Y^{-1} I .                   \tag{2}
$$
The limits are on the original selections. The factor
in (2) converts one occurrence of the current
normalization. No such conversion is made in (1).

For the gauge equation the coefficient $I$ uses the
$+\mathcal E_2$ sign in field order. For the overlap
part of the breaking, for the complete breaking and
for the difference $\mathcal E_1-\mathcal E_2$ use
its negative. For the kinetic equation, every other
individual part and the clover currents it is zero.
More generally take the indicated linear combinations.
These signs are prior to any raising, lowering or
contraction of the external spin indices.

## 2. Definition of the signed column

Resolve the direct hit by chirality of every letter.
Each gauge letter has charge zero. Of the remaining
centered pairs keep precisely the equal-chirality
pairs, of charge two modulo four. Indeed the linear
terms give a gauge function and the opposite pairs
are neutral. The unmarked integration and constant
projection intertwine the charge, including in Six,
so neither of these can contribute to a mass reading.
The charge-two mark has zero vacuum number by the
same rule. It comes exclusively from the cubic in
Super (9), with the indicated charge part of Rows.
This argument also includes three incoming slots
of the same chirality whenever that term occurs.
It does not impose conservation of integer charge
on the regulated expectation.

Factor the following expression out of the charge-two
mark in **field** order, defining $J_i$ at the physical
root $o$ by the equality
$$
      a\,\mathcal R^{[2]}(f,b)
            =a\,d_N g\sum_o f(ao) J_i(o;b).                        \tag{3}
$$
The index $i$ records the row, column and polarization.
In detail, remove $a^{3/2}$ from the incident equation
shift, retaining $C^{-1}$ and the actual gauge column
$h_{i,v}$ with $b(av)$ at the occupied slot $v$.
In the cubic $\sum_{\nu,k}\gamma_\nu X^k(o)
X^T C(\mathcal X_\nu^k(o)D)X$ insert this stripped
shift successively in the three slots with signs
$+,-,+$. Use both link placements of the stencil,
all original kernel ends, projections and lifts,
and multiply by $1/4$ on the gauge equation.
For instance, the term with the shift at the last
slot still sums the differentiated kernel against
the shifted column at its own coordinate.
The signs follow from Incidence (6). The relative
operator minus for the cubic cancels the one for
converting the remaining pair back to field order.
The size factor is checked by
$a^{3/2} Z_N g^2/(4h_Nt_N)=a d_N g/4$.
There is no division by a power of $g$ on a polar
or orthonormal frame. The curvature columns already
contain their prescribed inverse coupling.

To compute $I$, use the following bare response,
component by component, on constant profiles.

1. Use the full-child projection of Open on $J_i$,
   compared with the two literal on-site stencils
   $\mathsf M_\pm=\psi^T CP_\pm\psi/2$.
   Take as units the signed readings of these two
   stencils at the flat mass comparison, including
   the common weight $h^2$ of Transfer §2. Here $h$
   denotes the fixed-ratio slot unit. Equivalently
   assign coordinate $e_\pm$ to the respective
   comparator, in the same order as Bilinear (1).
2. For each shifted term polarize in its one held
   local column, leaving the smooth adjoint tensor
   $T_{i,v}$ of Reduction §2. Include the ordered
   coefficient of (3) in this tensor. Use both
   composed open rows, with their real endpoint
   frames, and the actual differentiated stencil.
   Use the physical weak parameter $g$. Take the
   first-order coefficient
   $$
       \sum_v {\bf E}^{G}
           \left[h_{i,v}^{(0)}\cdot\delta T_{i,v}\right]             \tag{4}
   $$
   in the preceding projection and then its limit
   as the composed ratio goes to infinity. The
   notation includes the prescribed normalized
   child sum and the three placements. Use Schur
   for the conditioning at final zero gauge field.
   Thus $\delta$ here differentiates the smooth
   stencil, both open responses and all associated
   transports. In particular it includes the
   derivative of the grouped link velocity.
3. Sum the two-coordinate contributions to give $I$.
   By Reduction §1 there is no internal contraction
   of the two active slots. The flat projected tensor
   with one adjoint index vanishes by color. This
   removes the flat scalar-density correction and
   any putative first variation of the held value
   alone. In (4) the single local Gaussian covariance
   of Reduction §2 suffices, using the actual range
   of the local face array. The coefficient exists
   by Open §3 and Schur §§1–3. In particular take
   the signed child sum **before** the absolute
   alias estimate. The Gaussian argument uses the
   actual clover, polar, spatial frame or scaled
   face law, with its rank convention. No estimate
   uniform over arbitrary changing Borel tests is
   being made here.

For the use of Open here specialize its ideal
calculation to the **original fixed-ratio**
integration of Common. In particular the smoothing
power on spin paths is four, whereas the variable
schedule example in Open §1 starts at five.
Here is the check of this specialization.

* Use the original fourth power of the centered
  probability box, with the actual coordinate-order
  average along the total displacement and the
  lifted spin transitions at each stage, as in
  Kernels §1 and Fixed §1 with $D=5,m=4$.
  For composed ratio $H=L^r$ the flat alias
  weight is $H^{-1/2}h_H(q_l)^4$, with $q_l=
  (p+2\pi l)/H$, by the product identity of
  Ends (1). There are no additional box factors.
  The principal lower bound is a fixed multiple
  of $H^{-1/2}$ and the absolute upper bound is
  $C H^{-1/2}\prod_\mu(1+|l_\mu|)^{-4}$. This
  is summable on the full four-dimensional
  alias set. Ends (2)–(6) apply directly, with
  the pure principal value at $p=0$.
* In the first variation of the composed spin
  map keep the transport of each stage. Its
  path length is at most $C\,4L$ in that
  stage's fine links. With $J$ fixed and the
  root restriction of Open §2 the response to
  a unit plane wave costs at most
  $C_J\sum_{k=1}^r 4 L^k\le C'_J H$ along
  the whole path. The positive averaging bound
  thus gives the same $O(\sqrt H)$ on the
  variation of the spin map and its adjoint
  used there. The full child identity and
  matching of aliases are unchanged. No
  projected nonprincipal sum is extended to a
  clipped physical support.
* The error on the matched alias in Open §3
  now uses $|k|^{-1}(1+H|k|)^{-4}$. With the
  other inverse power from the local curl
  covariance, its radial majorant integrates
  to at most
  $C\int_0^\infty u(1+Hu)^{-4}\,du=C/(6H^2)$.
  Schur uses the gauge smoothing index $J\ge6$,
  unchanged. Its geometric sums have fixed
  stage constants. Thus the limit in (4) uses
  the same bare response. The estimate on
  the actual marked product in §3 below uses
  Transfer (4) on intervals, without any
  increasing-ratio assumption here.

As a check, for the positive gamma-trace extraction
of Response §1, (3) contains half the $J_N$ of
that note. Consequently $I=I_{\rm mass}e_-/2$
in this convention, also by uniqueness from (1),
Transfer (10) and Matching §3. Formula (2) then
gives Retained (5). No assertion of nonvanishing
of all the other responses follows.

## 3. From the scalar weak reading to a mixed expectation

We use the one-mark result at the end of Window,
with its exact scope in Frozen. Here are details
of the passage to the detector estimate so that
the size of the error required of this input is
explicit.

Use Common (1), at the fixed ratio $L$, with
depth $n=N_1$, $x=x_n$ in this integration.
Write $s=n-r$ where $L^r\asymp x^\Delta$ for
a large fixed $\Delta$. Use engineering units
$a_j$ throughout Transfer (2). For an unweighted
coordinate column $u$ put $\mathsf M(u)=
\sum_\tau u_\tau\mathsf M_\tau$.
Let $F_j$ denote the exact one-mark increment
of $J_i$ alone and $C_j(u)$ that of $\mathsf M(u)$,
with both tests at one argument for the latter.
The profiles at this point are recorded in the real
array norm, not evaluated. In the notation of
Transfer §2 the conclusion on the recent interval
is
$$
      \|F_s-C_s(g I)\|_{2,s}=o(g).                                 \tag{5}
$$

For clarity, start with the scalar reading of Window.
On the regular array at $s$ it gives
$P_3^{\rm c} F_s=h^2(g I+o(g))$. The first push
uses the **original** held choices with one marked
lineage and two active slots. It costs $x^{o(1)}$,
with the failed branch charged separately.
Tests are removed only for this projection. The
common auxiliary disk through the $r$ steps gives
a remainder $g^2 x^{o(1)}$ by Window §§1–2.
The grade-zero and grade-one comparison on the
projection uses §§3–6 there, with the final flat
conditioning, native endpoint paths and constant
child sum of §2 here. The effective $g$ in the
recent comparison can use the bare value since
$\beta_j/\beta_n=1+O_L((1+r)/x)$ on this interval
and $\beta_n g^2\to4$. Use the finite-depth
$L^2$ convergence of the actual held value only
on the final contraction. This gives $o(g)$ without
a rate for a frame close to rank loss.

To see why a scalar projection suffices, decompose
the **actual** $F_j$ as $A_j P_3^{\rm c} F_j+Q_j$
in Transfer §2. By (4) there its norm from $n-1$
through $s$ costs $x^{o(1)}$ in total at each step.
For $\rho=C_A L^{-9/10}<1/2$ the inequality preceding
that (4) gives
$$
    \|Q_s\|\le \rho^{r-1}x^{o(1)}
                  +(1-\rho)^{-1}x^{-5/4+o(1)}=o(g)
$$
on taking $\Delta$ sufficiently large.
This retains the regeneration from the entire mass
component. For a unit comparator (3)–(4) of Transfer
give $C_s(u)=A_s h^2 u+O_{L,h}((1+r)/x)$ for
$|u|\le1$, since the comparison starts with the
literal pair, the scalar increments are $O_L(1/x)$
and each full comparison error is $O_{L,h}(x^{-5/4})$.
The bound includes the change to a single representative
of the two arguments. Together these statements prove
(5) in the actual norm with both test positions.
No derivative of a fully composed Borel function
has been assumed.

Fix one actual separated mass detector $W$ with
bounded physical reference vector, allowed to be
reflected. From (5),
$$
 \omega_{d,N}\left(
 \left[a\,d_N g\sum_o f(ao)\left(J_i(o;b)
               -g\,b(ao)\mathsf M(I)(o)\right)\right]W\right)
                                              =o_d(1).              \tag{6}
$$
Indeed $d_N$ is bounded by Modulus (3). After
restoring $d_N g$, the norm of the difference
at $s$ is $o(1/\beta_n)$ by (5).
At $j\le s$ the singleton bound is therefore
$o(1)/\beta_j$ by Transfer (4) with the same
small multiplier throughout. At $j>s$ a fixed
power of $1+x$ suffices for that singleton,
including the raw mark. The detector always
costs $C_{d,W}/\beta_j$.

For the mixed increment take two even square-zero
labels as in Transfer §5, with no bare mixed
exponent. Apply the very same connected estimate
at its first mixed step $j$, with these bounds at
$j+1$. For $j+1\le s$ the sum of (9) there, with
the first parenthesis replaced by $o(1)/\beta_{j+1}$,
is $o_d(1)$. This includes the ensuing $C_L^{j+1}$
propagation and $C_d L^{4j}$ possible roots. For
$j+1>s$ use the polynomial bound times the same
separation gain $\exp(-c L^{19j/20})$, which beats
all these factors since $s=n-O(\log x)$. Only
the two physical root profiles need separation.
The changed representative, both ends of a long
stencil and the shifted argument are included in
the covers as in Transfer §5. The actual first
held density can be used in this mixed bound:
$W$ is a smooth on-site pair, with no change to
any of its predicates in the fixed-ratio one-mark
weak expansion, which is used on the singleton
only. At a mixed birth keep the hard tests on the
union, as in Held §2, allowing the polynomial
price there. The two singleton product at zero
and the original single division now give (6)
by the last paragraph of Transfer §5.

## 4. Identifying the increasing-schedule vector

For the increasing schedule, on these **same**
microscopic arguments, one has
$$
 \left|\omega_{d,N}\left(
       [a\,\mathcal R^{[2]}(f,b)
         -\mathsf O_N(v_{d,N}^{\rm m};fb)]W\right)\right|
                             \le C_d M^{-1/2},\quad M=a_0/a .       \tag{7}
$$
Here and below embed the mass block with zero
axial entries. The detector $W$ is inserted
**passively**. No elementary shift acts on its
letters.

We spell out the use of Six, since the single
source in (3) need not have the full regularity
of the old clover mass calculation of Retained.
Take the charge-two projection before any cut.
By Six §4 the difference on a full descendant
set has total occupied increment plus remaining
scalar at most $C_\epsilon M^{-1+\epsilon}$.
The cut norm uses only the six gauge derivatives
of that comparison. The same bound holds for a
terminal site. In the difference use (5) of
Amplitudes for the **bare** identity of the second
term. Its vacuum subtraction vanishes.

Now use the two release sites of Even §2, with
empty observations, one for this difference and
one for $W$. The supports have fixed separation.
Use the unchanged common-site and signed comparison
on the difference of Six §4 up to a successful
release, keeping the arguments on the full descendant
set. For $W$ use the unshifted on-site row of Even.
Both blocks are even and unselected. At their
respective final levels $q,j$ the bound replacing
the two action factors of Even (4) is
$C_\epsilon M^{-1+\epsilon}m_j^{-1}$.
In particular we have used no inverse power of
$m_q$ as well as the gain on the difference. The
root counts and failure payments in that proof
are unchanged. For the $q$ counts one may check
this directly in Six §4 where the entire benefit
of the difference is $M^{-1}$, with arbitrary
loss, in place of the cost $M^\epsilon$ for a
summed single. Indeed the first eligible level
has $m_q^4=M^{o(1)}$, and each later first site
pays the preceding failure sum, also for termination.
The smaller on-site detector needs only a bounded
number of letters and uses no projection on the
other mark. This proves (7) on taking the losses
small, including the discarded large displacements
and the common signed restoration. This step uses
neither differentiability through an arbitrarily
high order nor a product estimate for separately
integrated marks.

Use the two reflected tests of Matching §3 at
microscopic birth. Choose $fb$ to be the test
on the positive side, by taking $b=1$ near
the support of $f$ in its local lift. All the
calibration vectors are independent of these
profiles by the constant reading. By Common (1)
subtract (6) from (7) for each test. Since the
two marks are even, either ordering with the
reflected detector gives the same result. By
Bilinear (1) this gives
$$
     \left|G^2_{d,N}\left(v_{d,N}^{\rm m}
        -d_N g^2(\mathsf Z_{d,N}^{\rm m})^{-1}I\right)\right|
                                                           =o_d(1).
$$
The Hermitian-part lower bound of Matching §3
on this block gives (1), using $\beta_Ng^2\to4$
and Bilinear (10). In particular we did not have
to multiply a small comparison error by a possibly
divergent vector. By Modulus (1)–(3) the selected
positive $d_N$ has iterated limit $\sqrt A/(2|\kappa|)$.
Taking the selected limits on the two-dimensional
mass map proves (2).

This identifies the diagonal coefficient in Six
even for later use beside many other insertions.
Only the isolated mark and one separated detector
were used for the fixed-ratio inference. In
particular this proof does not extend the weak
comparison to an arbitrary active history, supply
a scalar subtraction, or treat coincident physical
supports. No grading change.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
