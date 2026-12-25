# The logarithm of the gluino mass operator, and an interaction witness in four-space

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D01.2, D05 and D11.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 25 December 2026 UTC.
Input main **3e2cadc6**. Use the window packets
[tree (1)–(3)](overlap_window_tree_dec25.md),
blob **002b3d6d8e26d18537b122bae1a9df1d572a4d68**,
[loop (1)–(4)](overlap_window_loop_dec25.md),
blob **adfd5193f2963937adb8c996f1ea587c3362ee59**,
[match (1)–(8)](overlap_window_match_dec25.md),
blob **e3d30da0d8f82675dcd1fe6be16ec830ece9209b**,
[pole (1)–(6)](overlap_window_pole_dec25.md),
blob **4aeccfbd196154aa6a6885ee2e334b5fca5e0674**,
[gauge (1)–(5)](overlap_window_gauge_dec25.md),
blob **25bba83cdbfe256887b59afe61ea52c6561beb53**,
[step (1)–(9)](overlap_window_step_dec25.md),
blob **9e55a3f76dc47e8cf526a6654bcbbbbf7bc9cd5c**, and
[log (1)–(5)](overlap_window_log_dec25.md),
blob **91fa49214216fbdc19f27a2f64f049a6bca1aa07**. Further
[charge (1)–(2)](overlap_charged_charge_dec25.md),
blob **113d6f840526e4684b891dbfd6d36ed68a916771**,
[transport (3)–(4)](overlap_charged_transport_dec25.md),
blob **78d58c4e625f6eebd70bb0d34e15bec3a3627bf3**,
[scalar (1)–(2)](overlap_charged_scalar_dec25.md),
blob **3c4ac85e8fb875b02a9c89d58229b48954abe62f**,
[powers §1](overlap_charged_powers_dec25.md),
blob **0becea78f48aaa7516c8513f9be4e1d338b00cfa**,
[local §2](overlap_division_local_dec24.md),
blob **4eaabd8fabdb19f3d377fe7701b94e11e091efe7**,
[linear (1) and §2](overlap_division_linear_dec24.md),
blob **46cb5a1bb46922831f48fca12c52cc5c390f9c41**,
[inverse (1)–(7)](overlap_division_inverse_dec24.md),
blob **f12ef0115a40495304f9fa842698258455c299b8**,
[insertions §2](overlap_division_insertions_dec24.md),
blob **580320f6fd4bbbce6466c0472710532b7ed59b82**,
[components §§1–5](overlap_occupied_components_dec24.md),
blob **78e89b5f5123d3c7a9104642d7f2c4751a5217e4**,
[running (3)](overlap_occupied_running_dec24.md),
blob **52565373e8e22a80c3396679b6485691534042a8**,
[trajectory (2)–(6)](overlap_occupied_trajectory_dec24.md),
blob **861e6c03a5bd8857304e336f339076d1115f7b58**,
[lifts (1)](overlap_occupied_lifts_dec24.md),
blob **fe1f110e8e3131c4253062172201c54d73afc2d4**,
[words (1)–(4)](overlap_occupied_words_dec24.md),
blob **72170af7001bbbb355ebe1409d7f09eb4df5b1f1**,
[the hierarchy note](overlap_antiperiodic_hierarchy_dec25.md),
blob **d952bce1348f10fc89a440d6ccea41c82a26e0b8**,
[the products note](overlap_composite_products_dec25.md),
blob **cbd49ed9fdf7295ae6f73b539d1163f0c75be4c6**,
[the states note §2](overlap_antiperiodic_states_dec25.md),
blob **29703740ecaae04097e2ee4d223ae7b8436f0ae7**,
[the sector note §§4–5](overlap_clustered_sectors_dec25.md),
blob **ae5e9fe1fcda522f1bd1a6995dfafc151b35fb0b**, and
[the short-distance note](overlap_short_distance_dec25.md),
blob **d15ad761d9ce7ffdf0b246d21c0c47e56441c27b**.

The short-distance note compares the four-space functional $\omega_\infty$ with free fields
at one small scale. The limit is free, so that comparison is not a sign of an interaction. An
interaction is visible when two different scales are compared, because the fields must then be
carried from one scale to the other. This note does this for the six gluino bilinears.

The packet *log* shows that the mass operator, carried from level $t$ to a coarser level $s$, gets
the factor $\beta_t/\beta_s$ up to a bounded constant. We show that the constant tends to one as
$s\to\infty$, and that the four axial bilinears get no logarithm at all. Two facts follow for
$\omega_\infty$. At short distance the two-point function of the renormalized mass operator is
$|x|^{-6}(\log1/|x|)^{-2}$ times a constant, and that of the axial bilinears is a constant times
the free one. And these functions are not those of Wick bilinears of one Gaussian adjoint Majorana
field with a translation invariant and color diagonal covariance, if this field has either the
chiral symmetry and the inversion of the functional, or Euclidean covariance. Otherwise its
covariance is arbitrary, and so are the constants in the composite fields. The two mass bilinears
are not jointly Gaussian themselves either. This is an interaction witness at separated points in
four-space, against these classes.

The result is conditional on the packets cited and on their November inputs. Spin is antiperiodic
on all four axes, and the limits are those of the subsequence of the short-distance note. No grade
is changed here.

## 1. The bilinears and the factors of one step

**The six fields.** Let $X$ be the letters of words (1), $\gamma_5=\Gamma$ their chirality,
$P_\pm=(1\pm\gamma_5)/2$ and $C$ the charge matrix there. It is antisymmetric and commutes with
$\gamma_5$, the matrices $C\gamma_\mu$ are symmetric, and $C\gamma_\mu\gamma_5$ are antisymmetric.
So a basis of the six color singlets $X_\alpha\cdot X_\beta$ is
$$
   \mathsf M_\pm=\tfrac12X^TCP_\pm X,\qquad
   \mathsf A_\mu=\tfrac12X^TC\gamma_\mu\gamma_5X\quad(\mu=0,1,2,3).                          \tag{1}
$$
The first two have charge $\pm2$ and the other four are neutral. $\mathsf M_++\mathsf M_-$ is the
mass operator of [scalar §1](overlap_charged_scalar_dec25.md) up to its sign, and $\mathsf A_\mu$
is the raw axial current. We do not claim that $\mathsf A_\mu$ is conserved.

**The factors.** Let $M_j$ be the $6\times6$ matrix of inverse (1) for $w=3$, on the fitted
antiperiodic trajectory, with the placements averaged as in §4 of the hierarchy note. As there,
this uses that the tree records of the November construction are closed under signed permutations.
The packets assert it, and we did not check it in the source.

**Lemma 1.** *$M_j$ preserves the two spaces in (1). On the span of $\mathsf A_\mu$ it is
$L^{-3}\lambda^{\rm a}_j$ times the identity, with a number
$\lambda^{\rm a}_j\in[\frac34,\frac54]$. On the span of $\mathsf M_\pm$ it is real, with equal
diagonal and equal off-diagonal entries in the signed basis. Let $L^{-3}\lambda_j$ be its
eigenvalue on $\mathsf M_++\mathsf M_-$. For $s\le t\le N$ and each $B>0$*
$$
   L^{3(t-s)}M_s\cdots M_{t-1}=\Big(\prod_{s\le j<t}\lambda_j\Big)\big(1+O(x_s^{-B})\big)
         \qquad\text{on the span of }\mathsf M_\pm .                                          \tag{2}
$$

*Proof.* The charge is conserved modulo four, so the blocks do not mix. By §4 of the hierarchy
note the matrices commute with the action of the proper signed permutations and of the
reflections. On the neutral block the first act by the vector representation of the
hyperoctahedral rotation group, which is irreducible, also over the complex numbers. So the block
is a number. A reflection acts antilinearly and permutes the $\mathsf A_\mu$ up to real signs, so
the number is real. By inverse §1, $|L^3M_j-1|\le\frac14$, since $H_\tau=1$ for $w=3$. The charged
block is scalar §1. Its matrices $a_j+b_j\sigma_1$ commute. The ratio of the products of their two
eigenvalues is between $e^{\mp C_Bx_s^{-B}}$ by transport (4). $\square$

For $\mathsf M_++\mathsf M_-$ the number $\lambda_j$ is that of tree (1).

**Theorem 1.** *Let $x_j=x+j\ell$, $b_j=b(x_j)$ and $S_j=S_{x_j}=\exp((\log\log x_j)^2)$, and let
$n_s$ be the side of the torus at level $s$. There are constants $X,C$ that depend on $L,h$ only,
such that for $x\ge X$*
$$
 \boxed{\displaystyle
  \Big|\sum_{s\le j<t}\log\lambda_j-\log\frac{\beta_t}{\beta_s}\Big|
   +\Big|\sum_{s\le j<t}\log\lambda^{\rm a}_j\Big|\le\varepsilon_s,\qquad
   \varepsilon_s=C\Big(\frac1{n_s}+\frac{\log x_s}{S_s}\Big), }                                 \tag{3}
$$
*for all $0\le s\le t\le N$, uniformly in the depth $N$ and the selected periods.*

$S_s$ grows faster than each power of $\log x_s$, and $n_s\ge n_0L^s$. So $\varepsilon_s\to0$ as
$s\to\infty$. As in the packets we take $x$ above the threshold $X$. Then $\log x_s/S_s$ and
similar bounds below decrease in $s$.

The proof is in §§2–5. For the mass operator only the last step is new. For the axial bilinears
the window packets have to be gone through once more, with another insertion.

## 2. The window packets with the accepted spin

The window packets are written for one antiperiodic axis. We list the places where the spin signs
enter. The rules are those of §2 of the hierarchy note.

| Packet | Use of the signs | Change |
|---|---|---|
| tree | Kernels on the infinite cover. In §4 the comparison with a torus, with the signs on the paths | None |
| loop §§1–2 | Arrays on the cover | None |
| loop (3) | The finite wave test $W_{q_f}$ on $\pm q_fe_0$ | $W^\chi_{q_f}$ of (1) of the hierarchy note, on $\pm q_f(1,1,1,1)$. It reads the same coefficient $J$. So $\lvert J\rvert\le Cq_f\lVert W\rVert_c$ and the denominators above $\frac12$ are as before |
| pole, gauge, step | Auxiliary periodized cover kernels, with the auxiliary period to infinity before all other limits. The packet uses thermal meshes there | None. These meshes are a device and not the torus of the theory |
| match §§1–4 | The actual step, and the zero of the finite wave test | Items 1 and 3 of the claim in the hierarchy note, and $W^\chi_{q_f}$ |
| match §5 | Two thermal modes $\pm\pi e_0/n_0$ | Replaced by §5 below |
| running (3) | Screening (8) and trajectory (4) | §2 of the hierarchy note. The stationary increments are the same numbers |
| charge (1)–(2), transport §§1–3, powers §§1–2, scalar §§1–2 | The integer charge, a reflection of one axis, reality, signs on recorded paths | None. Charge §1 says that the signs do not change the integer on any support. All axes can be used. Scalar §3 is replaced by §5 below |

Section 5 of the hierarchy note does not transfer the results of the charged notes. The row on
them does this for the statements used here. Match and running assume trajectory (1)–(9). The
hierarchy note does not give the Ward reading (7) for the accepted spin, and it is not used in the
parts that we cite: the mass coordinate of the recursion is zero by charge.

So for the accepted spin we have, with the numbers $\alpha_j$ of loop (3) for this trajectory,
$$
 \begin{aligned}
  &\alpha_j=P^{\rm loc}_{j+1}-P^{\rm loc}_j+\frac{u_j}{\beta_{j+1}},\qquad
     u_j=\lim_{d\downarrow0}\{J_{j+1}(d)-J_j(Ld)\},\qquad |P^{\rm loc}_j|\le\frac C{x_j},\\
  &\Big|J_j(d)-\frac3{\pi^2}\log\frac1d\Big|\le C,\qquad
     |\log\widetilde\lambda_j-\alpha_j|\le Cx_{j+1}^{-5/4}.                                    \tag{4}
 \end{aligned}
$$
Here $\widetilde\lambda_j$ is the factor in the second representation of the same marked column,
in match §4. The first line is step (1) with pole (6), and the second is gauge (5) and match (8).

## 3. The mass operator

Put $b_0=3\log L/\pi^2$ and $e_j=\beta_{j+1}-\beta_j-b_0$. By log (3) the second line of (4) gives
$|\sum_{s\le j<t}(u_j-b_0)|\le2C$ on every interval, since the sum telescopes at a common cut. By
running (3) the partial sums of $e_j$ from $s$ to $l$ are at most $C+C\sum_{s\le j\le l}S_j^{-1}$.
Sum by parts with the weights $\beta_{j+1}^{-1}$, whose differences are at most $Cx_{j+1}^{-2}$.
As in log (4)–(5)
$$
 \Big|\sum_{s\le j<t}\alpha_j-\sum_{s\le j<t}\frac{b_0}{\beta_{j+1}}\Big|\le\frac C{x_s},\qquad
 \Big|\sum_{s\le j<t}\frac{e_j}{\beta_{j+1}}\Big|\le\frac C{x_s}+C\sum_{j\ge s}\frac1{x_jS_j}.   \tag{5}
$$
And $\log(\beta_{j+1}/\beta_j)=(\beta_{j+1}-\beta_j)/\beta_{j+1}+O(x_j^{-2})$. With $v=\log\log y$
and $v_s=\log\log x_s$
$$
   \sum_{j>s}\frac1{x_jS_j}\le\frac1\ell\int_{x_s}^\infty\frac{\mathrm dy}{y\,S_y}
      =\frac1\ell\int_{v_s}^\infty e^{-v^2+v}\,\mathrm dv\le\frac{\log x_s}{\ell\,S_s},             \tag{6}
$$
if $v_s\ge1$, because then $2v-1\ge1$ on the range. So
$$
     \Big|\sum_{s\le j<t}\log\widetilde\lambda_j-\log\frac{\beta_t}{\beta_s}\Big|
            \le C\frac{\log x_s}{S_s}.                                                         \tag{7}
$$
The packet *log* has the same terms. It keeps a bounded constant only because match §5 compares
the two factors $\lambda_j,\widetilde\lambda_j$ by a bounded constant.

## 4. The axial bilinears

Let $a$ be a variable of square zero. In the window packets replace the insertion $\mu F$ by $a$
times the corresponding insertion of the component $\mathsf A_0$. By Lemma 1 one component is
enough. All objects get the index a. We keep the slab $|k_3|>d$ of gauge §1. This cut does not
change under shifts of the momentum along the axis zero, which is why the component zero is
chosen.

**The normalization at flat links.** For an antisymmetric spin matrix $\mathsf b$ one has
$[X_i^\dagger,-\frac12X^T\mathsf bX]=-(\mathsf bX)_i$, as in pole §1. So a uniform pair changes
$X^\dagger$ into $X^\dagger+a\,\mathsf bX$ and leaves $X$ unchanged. In pole (1) it changes $M$
into $M+a\,NC^{-1}\mathsf b$. Choose $\mathsf b=\frac{\mathrm i}2C\gamma_0\gamma_5$ and put
$\mathsf g=\frac{\mathrm i}2\gamma_0\gamma_5$. Since $N_0=1$ at zero momentum, and since
$\slashed p\gamma_5=-\gamma_5\slashed p$, pole (3) is replaced by
$$
 \begin{aligned}
   \mathcal D(p,0)&=\tfrac{\mathrm i}2\slashed p+O(|p|^2),&
   \partial_a\mathcal D(p,0)&=\mathsf g+O(|p|)=(\partial_{p_0}\mathcal D)(p,0)\,\gamma_5+O(|p|),\\
   K_0(p,0)&=-2\mathrm i\slashed p/|p|^2+O(1),&
   \partial_aK_0(p,0)&=-(\partial_{p_0}K_0)(p,0)\,\gamma_5+O(|p|^{-1}).                         \tag{8}
 \end{aligned}
$$
The last formula is $-\mathcal D^{-1}(\partial_a\mathcal D)\mathcal D^{-1}$. In words: up to less
singular terms the insertion shifts the momentum by $\pm a$ on the two chiralities. This is why it
has no logarithm of its own.

**The scalar test.** For $R=-\mathcal D\,\delta K\,\mathcal D$ as in pole §2 put
$$
   \mathcal P^{\rm a}(\delta K)=\frac1{12}\operatorname{Tr}\Big(\mathsf g^{-1}\partial_aR(0,0)
          +2\mathrm i\gamma_0\,\partial_{p_0}R(0,0)\Big),\qquad
          \mathsf g^{-1}=-2\mathrm i\gamma_5\gamma_0 .                                           \tag{9}
$$
The second term is that of pole (4). It has the following values.

* On $\alpha a$ times the insertion itself: $\delta K=\alpha a\,\partial_aK_0$ gives
  $R=\alpha a\,\partial_a\mathcal D$ and the value $\alpha$.
* On a change of the wave: $\delta K=zK_0$ at all $a$ gives $R=-z\mathcal D$. The two terms are
  $-z$ and $+z$, and the value is zero.
* On $\delta K=UK_0+K_0V+B$ as in pole (5): $R=-\mathcal DU-V\mathcal D-\mathcal DB\mathcal D$,
  and $\mathcal D(0,0)=0$. The first term is $-\operatorname{Tr}(U+V)$ at zero, because
  $\operatorname{Tr}\mathsf g^{-1}V\mathsf g=\operatorname{Tr}V$. The second is
  $+\operatorname{Tr}(U+V)$ for the same reason. The value is zero. As in pole the coefficients
  have to be bounded and continuous at zero with their derivative in $a$, and the test is taken as
  the limit $p=te_0$, $t\downarrow0$.

*That $R(0,0)=0$ at $a=0$* is a statement on the unmarked change. So it holds as in pole §3 and
gauge §1.

**The gauge response.** Formula (2) of gauge §1 is the expansion of $MK=N$ to second order in the
gauge field. It holds with any parameter in $M$ and $N$, so also with $a$. The empty coefficient
has no term of first order in the gauge field, by color, also at first order in $a$. Let
$J^{\rm a}_j(d)$ be the real part of the test (9) of this response, contracted with the covariance
(1) of gauge.

**Lemma 2.** *$|J^{\rm a}_j(d)|\le C_L$ for $0<d\le1$, uniformly in $j$ and $N$.*

*Proof.* As in gauge §2 all terms are at most $C_Lr^{-3}$ near the pole, $r=|k|$, except those
where the derivative $\partial_a$ or $\partial_{p_0}$ falls on $M_0(q)^{-1}$ in the paired term.
By (3) of gauge the vertices are $\mathrm i\gamma_\nu T/2$ up to $O(r)$, and $\sum_lT_l^2=C_A$.
Since $M_0^{-1}=K_0N_0^{-1}$, (8) gives
$\partial_aM_0(k)^{-1}=-(\partial_{k_0}M_0(k)^{-1})\gamma_5+O(r^{-1})$. Put
$Y=\sum_\nu\gamma_\nu(\partial_{k_0}M_0(k)^{-1})\gamma_\nu$. Then up to $O(r^{-3})$
$$
   \partial_{p_0}R\ \widehat=\ \frac{C_A}{4r^2}\,Y,\qquad
   \partial_aR\ \widehat=\ -\frac{C_A}{4r^2}\sum_\nu\gamma_\nu(\partial_{k_0}M_0^{-1})\gamma_5\gamma_\nu
              =\frac{C_A}{4r^2}\,Y\gamma_5 ,                                                      \tag{10}
$$
and the integrand of the test is
$\frac{C_A}{4r^2}\cdot\frac1{12}\cdot3\operatorname{Tr}(-2\mathrm i\gamma_5\gamma_0Y\gamma_5+2\mathrm i\gamma_0Y)=0$
up to $O(r^{-3})$. This holds at each $k$, before an average over directions. The error is
integrable at zero, and off a small ball the integrand is bounded. $\square$

For the mass the corresponding numbers are $4-2+4\omega_0^2$ in gauge §3, and the average is
three. For the insertion $\mathsf A_0$ they are $(2-4\omega_0^2)-2+4\omega_0^2=0$.

**The other steps.** Here is what changes in the remaining packets.

* *Slots.* The mass pair has two slots of the same type. The axial pair has one plus creation and
  one minus removal. A color singlet pair of these types has $2\cdot2=4$ spin components, and
  these are the four neutral coordinates. So a projected tensor with zero reading has zero total
  flat coefficient, as in tree §2, and the factors $C/L$ in tree (2) and in loop §4 are unchanged.
  The count $L^{-1}L^4(L^{-3/2})^2=1$ is the same. So is the conversion $a\mapsto a/L$ on one
  step.
* *Wave.* In loop §3 the constant test of $D_j^o$ is $-1$ times the reading, since the plus
  creation and the minus removal each get the factor $e^{-z/2}$.
* *Fit.* In loop (3) the reading before the subtraction is a multiple of that of $F^{\rm a}_j(0)$
  with a real factor $\alpha^{\rm a}_j$. Indeed the signed permutations that fix the axis zero and
  the reflections act on the cover arrays, and the reading is invariant under them as in Lemma 1.
* *Local terms.* In pole §3 each surviving pairing joins the two external letters to different
  slots of the perturbation. This does not use the type of the slots. So $P^{\rm loc,a}_N=0$ and
  $|P^{\rm loc,a}_j|\le C/x_j$.
* *The two eliminations.* In step §§1–4 the parameter enters through $K(u,a/L)$, and the external
  columns do not contain it. The proof uses continuity at a positive cut, the bound $C|k|^{-2}$
  for the derivative of $M_0^{-1}$ in $a$, which holds as for the mass, and the test (9). So
$$
  \alpha^{\rm a}_j=P^{\rm loc,a}_{j+1}-P^{\rm loc,a}_j+\frac{u^{\rm a}_j}{\beta_{j+1}},\qquad
      u_j^{\rm a}=\lim_{d\downarrow0}\{J^{\rm a}_{j+1}(d)-J^{\rm a}_j(Ld)\}.                          \tag{11}
$$

**The closed pair.** One thing is new. The two slots of the axial pair can be contracted with each
other. This gives a marked scalar, a function of the links only. The mass pair has no such term,
by charge. In tree and loop let $F^{\rm a}$ be the open product only. We follow the closed part
through the packets.

1. *Its flat value.* At flat links a closed label at one fixed displacement is a number $c$, and
it need not vanish. Only the sum over the labels at an output root, with all its children,
vanishes. This follows from the pair flips and the full signed average of the placements, and it
is not used below. So in the count of match §2, which takes absolute values, the closed label has
order zero. We subtract $c$ first. Long labels keep their masks and cost $p\,e^{-c_Lb}$. For a
short label $f$ with the good indicator $\chi$ write $\chi f=c+\chi(f-c)-(1-\chi)c$. The same
identity is used for scalars after the integration in local §2. Here it is applied under the
integral. The number $c$ is an additive insertion in the exponent that does not depend on the
integration variables. By match §2, "Order zero of a marked occurrence", such an insertion cancels
from every cumulant with another entry, with the remarks on masks and profiles made there. The
last term has a flag. Since $|c|$ is of order one, use for it the radius $g^4$ on the single mark
label, as in match §2, and the flag gain pays. In $f-c$ the first derivative at identity in a link
is a color vector, so it vanishes for each label. On the common good domain the logarithms and
their normalized derivatives cost $p\,t$, with $p\le C(1+b+S)^C$. So the part created in one step
has norm at most $p\,t^2\le p\,x_j^{-1}$ with six derivatives, and it has order two.

2. *In loop.* In (1) of loop the product $\mathcal T(WF)$ contains the closed contraction of $F$
times the image of $W$, which has slots. The same term is in $(\mathcal TW)(\mathcal TF)$, and it
cancels in the difference. This is the cancellation of the closed trace noted there. In loop §2
the exponent gets the additional term $f-c$. It has no slots and no part linear in the links. So
$W_1$ does not change, and $W_2$ changes in exterior degree zero only.

3. *In pole, gauge and step.* A factor without slots cancels in the quotient that defines $K$,
also at second order in the gauge field, and its variation of first order is zero.

4. *In match.* Write the normalized marked column (3) of match as
$\widetilde H_j=\widehat F_j+\widehat V_j+\Sigma_j+G_j$ with a marked scalar $\Sigma_j$ without
flat value, and $\Sigma_N=0$. It has no slots, so its reading is zero. By item 1, the second line
of linear (1), and the same color argument for the fully contracted products of the comparisons,
$\|\Sigma_j\|\le(C/L)\|\Sigma_{j+1}\|+p\,x_{j+1}^{-1}$, so $\|\Sigma_j\|\le p\,x_j^{-1}$. The
image of $\Sigma_{j+1}$, or of a new closed label $f-c$, has terms with slots only if it is
connected with another occurrence or an occupied vertex. There is no unmarked entry with slots of
order zero, because the flat occupied logarithm is extracted from the exponent. So the partner has
a hit at most $p\,x_{j+1}^{-1/2}$, and the contribution to the terms with slots is at most
$p\,x_{j+1}^{-3/2}$. This is the size $pg^3$ of the other errors in match (7).

**The second factor.** In match §§1–4 use for the axial mark the placements averaged over all
signed permutations, as in §4 of the hierarchy note. Then the reading in match (7) is invariant
under the permutations that fix the axis zero, and a reflection makes it real. So it is a real
multiple $\widetilde\lambda^{\rm a}_j$ of the reading of $\widehat F^{\rm a}_j$, without
components along the other $\mathsf A_\mu$. After division by it $G_j$ has zero reading, as match
(4) requires, and $\widetilde\lambda^{\rm a}_j\ge\frac12$ as there. The bounds in match (4) and
(8) follow: $|\log\widetilde\lambda^{\rm a}_j-\alpha^{\rm a}_j|\le Cx_{j+1}^{-5/4}$.

**The sum.** By Lemma 2 and the telescoping sum at a common cut,
$|\sum_{s\le j<t}u_j^{\rm a}|\le2C_L$ on every interval. Summation by parts as in §3, now without
a main term, gives $|\sum_{s\le j<t}\alpha_j^{\rm a}|\le C/x_s$. Hence
$$
        \Big|\sum_{s\le j<t}\log\widetilde\lambda^{\rm a}_j\Big|\le C\,x_s^{-1/4}.                    \tag{12}
$$

## 5. Two factors for one tangent

It remains to replace $\widetilde\lambda_j$ by $\lambda_j$. Both are factors of one marked column,
computed with different placements. By match §5 the two representations of the uniform tangent at
level $s$ are equal as functions near identity:
$$
   \prod_{j=s}^{N-1}\lambda_j\ \sum_oh^2U_s^ov\ =\ \prod_{j=s}^{N-1}\widetilde\lambda_j\ \sum_o\widetilde H_s^o , \tag{13}
$$
where $v$ is the insertion. For the axial insertion this holds for the terms with slots.

**Lemma 3.** *Put $p_s=(1+b_s+S_s)^C$. Then
$\prod_{j=s}^{N-1}\lambda_j\big/\prod_{j=s}^{N-1}\widetilde\lambda_j=1+O(n_s^{-1}+p_sx_s^{-1/2})$
for all $s$. The same holds for $\lambda^{\rm a}_j,\widetilde\lambda_j^{\rm a}$. The constants
depend on $L,h$ only, and $x\ge X$.*

*Proof.* Take the coefficient of two slots at flat links in (13), on plane waves with the spin
tests of the reading $P_3$, which contains the factor $h^2$, at the two momenta
$\pm\pi(1,1,1,1)/n_s$, averaged. These momenta are allowed by the antiperiodic mesh. There are no
flagged terms at these links.

*Short terms.* On the terms with cover less than $m_L$ use a lift. The value at momentum zero is
the reading, which is one for both columns, by inverse (2) and match (4). The phase and the change
of the projections cost at most $C/n_s$ times the first position moment, which is in the norm.

*Long terms, second column.* $\widehat F_s$ has short support, $\|\widehat V_s\|\le C/x_s$ and
$\|G_s\|\le x_s^{-5/4}$. So the terms of cover at least $m_L$ cost at most $C/x_s$.

*Long terms, first column.* Let $q_s$ be the norm of the part of $U_s^ov$ that is not short and
regular with at most two slots. By powers §1 $q_s\le\frac12q_{s+1}+\epsilon_s$ and $q_N=0$. Here
$\epsilon_s$ bounds the terms other than one principal occurrence, the tails, the changes of the
masks, the long attached terms and the wave. Powers §1 states only that it tends to zero. We need
a rate. By local §2 a term with an additional vertex costs at most $p_s(g_s+D)$ with
$g_s=x_s^{-1/2}$. With one label of square zero $D\le g_s$ by the choice of its radius. The change
of the wave costs $p_s|z|\le p_sg_s^2$. By linear §2 the changes of the masks and the lengths
above the cut cost $p_se^{-cb_s}$ or have the flag gain, and $b_s\ge(\log x_s)^2$. The flagged
bare stencil at level $N$ has the gain of insertions §2. So $\epsilon_s\le p_sx_s^{-1/2}$. The
gauge fluctuation does not enter, since the dependence on the links stays in the short part. The
numbers $p_sx_s^{-1/2}$ decrease in $s$. So $q_s\le Cp_sx_s^{-1/2}$.

Hence both columns in (13) have the value $1+O(n_s^{-1}+p_sx_s^{-1/2})$ on the test. This error is
less than $\frac14$, since $n_0$ and $x$ are large. The products are inversely proportional to
these values. $\square$

*End of the proof of Theorem 1.* Divide Lemma 3 at $s$ by the same at $t$. The errors decrease. So
$|\sum_{s\le j<t}(\log\lambda_j-\log\widetilde\lambda_j)|\le C(n_s^{-1}+p_sx_s^{-1/2})$. The same
is true with the index a. Add (7) and (12). The numbers $p_sx_s^{-1/2},x_s^{-1/4}$ are at most
$C\log x_s/S_s$. $\square$

The proof uses the levels from $s$ to $N$ only, and the actual coupling at these levels. So
Theorem 1 holds also for an integration that ends at the level $s$, on a torus with any side $n_s$
allowed by the packets.

Two things change against match §5. There the two modes have the momentum $\pi/n_0$ at every
level, and the long terms are bounded by a constant $Ce^{-m_L}$. This gives the constants
$\frac34$ and $\frac54$. Here the momentum is the smallest one of the mesh at level $s$, and the
long terms are shown to tend to zero.

## 6. Short distance in four-space

Let $\mathsf O(v;f)$ be the renormalized bilinear of the products note, normalized at the spacing
$a_0$, in the functional $\omega_\infty$. By inverse §3, or (11)–(12) of the step note, its array
at level $q$ is $a_0^4L^{-4q}M_{q-1}^{-1}\cdots M_0^{-1}v$ on the normalized columns. So with the
fields $O^{[q]}$ normalized at level $q$, as in (2) of the short-distance note,
$$
     \mathsf O(v;f)=a_0^4L^{-4q}\,O^{[q]}\big(M_{q-1}^{-1}\cdots M_0^{-1}v;f\big).                            \tag{14}
$$

**The two charged fields.** On the charged block the matrices $a_j+b_j\sigma_1$ of Lemma 1 can mix
the two charges at the first levels by a small amount, since charge is conserved modulo four only.
By transport (3) $|b_j|\le C_Bx_j^{-B-1}$. So
$$
    \mathsf G_q=\Big(\prod_{j<q}\lambda_j\Big)^{-1}L^{3q}M_0\cdots M_{q-1}\to\mathsf G_\infty,\qquad
         \|\mathsf G_q-\mathsf G_\infty\|\le C_Bx_q^{-B},\qquad \|\mathsf G_\infty-1\|\le C_Bx^{-B},             \tag{15}
$$
and $\mathsf G_\infty$ fixes the vector of $\mathsf M_++\mathsf M_-$. Let $v_\pm,v_\mu$ be the
coordinates of the fields (1), and put
$$
   \mathsf M_\pm(f)=\mathsf O(\mathsf G_\infty v_\pm;f),\qquad
   \mathsf A_\mu(f)=\mathsf O(v_\mu;f)-\omega_\infty(\mathsf O(v_\mu;f)).                                         \tag{16}
$$
These are six linearly independent fields. The first two are the combinations that have pure
chirality at short distance, and their sum is $\mathsf O(v_++v_-;f)$. Their means are zero by
charge. The mean subtracted in the second formula is a function with the period $a_0$ and with
average zero, by (1) of the states note and the signed permutations. It comes from the grid of the
hierarchy. It is small: by (7) of the short-distance note with one label the mean of
$O^{[q]}(v;f^{(q)})$ is at most $p_qa_q^{14/5}$. By Theorem 1 of the states note the fields (16)
are covariant under **all** translations, and under the proper signed permutations about each
point, on separated supports.

**Limits of the factors.** Along the subsequence of $\omega_\infty$ the matrices $M_j$ and the
couplings $\beta_j$ converge for each fixed $j$, by §1 of the short-distance note. By Theorem 1
with $s=q$ the logarithms of $K_q=\frac{\beta_0}{\beta_q}\prod_{j<q}\lambda_j$ and
$K_q^{\rm a}=\prod_{j<q}\lambda_j^{\rm a}$ are Cauchy sequences, uniformly in $N$ and the period.
So in $\omega_\infty$ they have limits $K_\infty,K_\infty^{\rm a}\in(0,\infty)$, and
$|\log(K_q/K_\infty)|\le\varepsilon_q$. By running (3) and the bound for the sum of $S_j^{-1}$
after it
$$
     \Big|\frac{\beta_q}{q\log L}-\frac3{\pi^2}\Big|\le C\Big(\frac1q+\frac1{S_q}\Big)\qquad(q\ge1).                \tag{17}
$$

**The theorem.** Let $F(x,y)$ be a smooth function with support in $K\times K'$, where $K,K'$ are
disjoint compact subsets of $|x|<1$. For a point $z$ and $0<r\le1$ put
$F_r(x,y)=F((x-z)/r,(y-z)/r)$. For two fields write $\omega_\infty(\mathsf B\,\mathsf B';F)$ for
the linear extension of $f\otimes g\mapsto\omega_\infty(\mathsf B(f)\mathsf B'(g))$. Put $u=x-y$
and
$$
   I(F)=\int\!\!\int\frac{F(x,y)}{|u|^6}\,\mathrm dx\,\mathrm dy,\qquad
   I_{\mu\nu}(F)=\int\!\!\int F(x,y)\,\frac{2u_\mu u_\nu-\delta_{\mu\nu}|u|^2}{|u|^8}\,\mathrm dx\,\mathrm dy .            \tag{18}
$$

**Theorem 2.** *There are numbers $\mathfrak b,\mathfrak a>0$ such that, as $r\to0$,*
$$
 \boxed{\begin{aligned}
   r^{-2}\big(\log\tfrac1r\big)^2\,\omega_\infty(\mathsf M_+\mathsf M_-;F_r)&\to\mathfrak b\,I(F),\\
   r^{-2}\,\omega_\infty(\mathsf A_\mu\mathsf A_\nu;F_r)&\to\mathfrak a\,I_{\mu\nu}(F),\\
   r^{-2}\big(\log\tfrac1r\big)^2\,\omega_\infty(\mathsf M_\pm\mathsf M_\pm;F_r)&\to0,
 \end{aligned}}                                                                                  \tag{19}
$$
*uniformly in $z$, and uniformly for $F$ in bounded sets of smooth functions with support in
$K\times K'$.*

*Proof.* First let $F=f\otimes g$ with $f,g\in C_c^5$. Let $a_{q+1}<r\le a_q$, $r=\rho a_q$. Then
$f_r=(f_\rho)^{(q)}$ with $f_\rho=f(\cdot/\rho)$, in the notation of the short-distance note.
These profiles stay in a bounded set of $C^5$, and their supports have a fixed distance. By
(14)–(16) and Lemma 1, up to the mean in (16),
$$
  \mathsf M_\pm(f_r)=a_0^4L^{-q}\frac{\beta_0}{K_q\beta_q}\,O^{[q]}\big((1+O(x_q^{-B}))v_\pm;f_\rho^{(q)}\big),\qquad
  \mathsf A_\mu(f_r)=\frac{a_0^4L^{-q}}{K_q^{\rm a}}\,O^{[q]}\big(v_\mu;f_\rho^{(q)}\big).                         \tag{20}
$$
By Theorem 1 of the short-distance note
$h^4\omega_\infty(O^{[q]}(v;f^{(q)}_\rho)O^{[q]}(v';g_\rho^{(q)}))$ is the free value up to
$o(1)$. In the free theory $\langle X^aX^{a'}\rangle_0=\delta_{aa'}\slashed xC^{-1}/(\pi^2|x|^4)$,
by (4) there and the graph $-2\mathrm i\slashed p/p^2$. With three colors
$$
  \langle\mathsf M_+(x)\mathsf M_-(0)\rangle_0=\frac3{\pi^4|x|^6},\qquad
  \langle\mathsf A_\mu(x)\mathsf A_\nu(0)\rangle_0=\frac{6(2x_\mu x_\nu-\delta_{\mu\nu}|x|^2)}{\pi^4|x|^8},\qquad
  \langle\mathsf M_\pm(x)\mathsf M_\pm(0)\rangle_0=0 .                                                              \tag{21}
$$
The smeared values for $f_\rho,g_\rho$ are $\rho^2$ times those for $f,g$, and
$L^{-2q}\rho^2=r^2/a_0^2$. By (17) $\beta_q/\log\frac1r\to3/\pi^2$. The product of two means is
$O(L^{-2q}p_q^2a_q^{28/5})$. This gives (19) with
$$
      \mathfrak b=\frac{a_0^6\beta_0^2}{3h^4K_\infty^2},\qquad
      \mathfrak a=\frac{6a_0^6}{\pi^4h^4(K_\infty^{\rm a})^2} .                                              \tag{22}
$$
A smooth $F$ is a Fourier series $\sum_nc_n\,e_nf\otimes e_n'g$, where $f,g$ are fixed cutoffs
equal to one near $K,K'$ with disjoint supports in $|x|<1$, and $e_n,e_n'$ are characters. The
$c_n$ decay faster than each power of $|n|$, and the $C^5$ norms grow like $|n|^5$. So (19)
extends to $F$. $\square$

**A coupling without auxiliary levels.** For $F\ge0$, not zero, put
$W_{+-}(r)=\omega_\infty(\mathsf M_+\mathsf M_-;F_r)$ and
$W_{\rm a}(r)=\sum_\mu\omega_\infty(\mathsf A_\mu\mathsf A_\mu;F_r)$. Since
$\sum_\mu I_{\mu\mu}=-2I$, (19) gives
$$
   \mathsf g(r)=\Big(\frac{-4W_{+-}(r)}{W_{\rm a}(r)}\Big)^{1/2},\qquad
      \mathsf g(r)\,\log\frac1r\ \to\ \Big(\frac{2\mathfrak b}{\mathfrak a}\Big)^{1/2}>0 .                               \tag{23}
$$
In the free theory the ratio is one at all scales, with (21). In $\omega_\infty$ it is a ratio of
two two-point functions, and it tends to zero like the running coupling $4/\beta_q$. The constant
depends on the normalization of the fields at $a_0$. The rate does not.

**Raw fields.** The bilinears that are normalized at the lattice scale, at level $N$, have in
place of the coefficients (20) the factors $L^{N-q}\prod_{q\le j<N}\lambda_j$ and
$L^{N-q}\prod_{q\le j<N}\lambda_j^{\rm a}$. Fix $q$, and take their two-point functions at the
scale $a_q$, divided by the free ones, for $N\to\infty$ on the subsequence and in the four-space
limit. By Theorem 1 the quotient of the charged and the axial one, times $(\beta_q/\beta_N)^2$,
has limit points as $N\to\infty$, and they tend to one as $q\to\infty$. The order of the limits
matters. At a finite cutoff we have no bound of the expectations that is uniform in the volume.

## 7. The witness

**Gaussian fields.** Let $\mathsf F$ be a quasi-free functional on anticommuting letters
$X^a_\alpha(x)$, $a=1,2,3$, with
$$
        \langle X_\alpha^a(x)X_\beta^b(y)\rangle_{\mathsf F}=\delta_{ab}\,S_{\alpha\beta}(x-y),\qquad S(-u)^T=-S(u),            \tag{24}
$$
and $S$ continuous for $u\ne0$. Nothing is assumed on its size, its singularity or its decay. We
consider two classes.

* **Class I.** $\mathsf F$ is invariant under $X\mapsto e^{\mathrm i\pi\gamma_5/2}X$ and under
  $X(x)\mapsto\gamma_5X(-x)$. The first is the chiral symmetry that remains for the gauge group
  SU(2), and the second is the rotation $-1$. In $\omega_\infty$ the bilinears have both
  symmetries and the translations, by §6.
* **Class II.** $\mathsf F$ is Euclidean covariant, without a chiral symmetry:
  $S(u)=\big(\slashed u\,s(|u|)+m_+(|u|)P_++m_-(|u|)P_-\big)C^{-1}$ with any complex functions
  $s,m_\pm$. The free field with any Majorana mass and any phase is here. For $\omega_\infty$ full
  covariance is not known.

**Composite fields.** Let $K_{\sigma\tau},K_{\mu\nu}$, with $\sigma,\tau=\pm$, be the two-point
functions of the Wick ordered monomials (1) in $\mathsf F$, as functions of $u=x-y\ne0$. We allow
in both classes the composite fields
$$
   \mathsf M^{\mathsf F}_\sigma=\sum_{\tau=\pm}Z_{\sigma\tau}{:}\mathsf M_\tau{:}+c_\sigma^{\mathsf F},\qquad
   \mathsf A^{\mathsf F}_\mu=\sum_\nu Z'_{\mu\nu}{:}\mathsf A_\nu{:}                                                              \tag{25}
$$
with arbitrary complex matrices $Z,Z'$ and numbers $c^{\mathsf F}_\sigma$. This is the general
local prescription by bilinears without derivatives that keeps the two charged fields apart from
the neutral ones, since (1) is the full list. We also allow averages over a probability measure on
**one** of the two classes, with common $Z,Z'$. Then we assume that the $c^{\mathsf F}_\sigma$ are
bounded, and that on each compact subset of $u\ne0$ the functions $K$ are bounded by an integrable
function of $\mathsf F$. This is the form of a theory with several vacua, which have different
condensates, see (10) of the sector note.

**Theorem 3.** *(a) For $u\ne0$*
$$
 \boxed{\begin{aligned}
   &\text{class I:}&\textstyle\sum_\mu K_{\mu\mu}&=-4\,K_{+-},\qquad K_{\pm\pm}=0;\\
   &\text{class II:}&K_{\mu\nu}&=\frac{4\,u_\mu u_\nu}{|u|^2}\,K_{+-}\qquad(\mu\ne\nu).
 \end{aligned}}                                                                                  \tag{26}
$$
*(b) No functional in class I or II, and no average as above, has the two-point functions of
$\mathsf M_\pm,\mathsf A_\mu$ in $\omega_\infty$ on separated supports, for any matrices and
constants in (25).*

*Proof.* (a) By Wick's rule, for antisymmetric spin matrices $\mathsf b,\mathsf b'$
$$
   \big\langle{:}\tfrac12X^T\mathsf bX(x){:}\ {:}\tfrac12X^T\mathsf b'X(y){:}\big\rangle_{\mathsf F}
        =-\tfrac32\sum\mathsf b_{\alpha\gamma}\mathsf b'_{\rho\sigma}S_{\alpha\rho}(u)S_{\gamma\sigma}(u).                              \tag{27}
$$
*Class I.* The first symmetry gives $S_{\alpha\beta}=0$ for equal chiralities. The second gives
$S(u)=\gamma_5S(-u)\gamma_5^T$, so $S_{+-}(-u)=-S_{+-}(u)$ for the block with first index plus and
second index minus. With the antisymmetry in (24), $S_{-+}(u)=S_{+-}(u)^T$. So both sides of the
identity are quadratic forms of one $2\times2$ matrix $\mathsf q=S_{+-}(u)$. The function $K_{+-}$
uses two entries of $\mathsf q$ with antisymmetric first and antisymmetric second indices, so it
is a multiple of $\det\mathsf q$. In the sum over $\mu$ the Fierz identity gives the same
antisymmetric pairs. The factor $-4$ follows from (21).

*Class II.* Insert $S$ in (27). The products of $\slashed u$ and $m_\pm$ have trace zero, and
$$
 K_{+-}=3|u|^2s^2,\qquad K_{\pm\pm}=-3m_\pm^2,\qquad
 K_{\mu\nu}=6s^2\big(2u_\mu u_\nu-\delta_{\mu\nu}|u|^2\big)+6\,\delta_{\mu\nu}\,m_+m_- .                                           \tag{28}
$$

(b) Suppose that the functions agree. Let a bar denote the average. It is a locally bounded
function of $u\ne0$, and it can be exchanged with the smearing. Write
$\mathsf W_{\sigma\tau},\mathsf W_{\mu\nu}$ for the functions of $\omega_\infty$. Then
$$
      \mathsf W_{\sigma\tau}=\big(Z\overline KZ^T\big)_{\sigma\tau}+\text{const},\qquad
      \mathsf W_{\mu\nu}=\big(Z'\overline KZ'^T\big)_{\mu\nu} .
$$
*The matrices are invertible.* If $\zeta^TZ'=0$, then
$\sum\zeta_\mu\zeta_\nu\mathsf W_{\mu\nu}=0$. By (19) $2(\zeta\cdot u)^2=(\zeta\cdot\zeta)|u|^2$
for all $u$. The two sides have rank at most one and rank four or zero, so $\zeta=0$. If $Z$ has
rank at most one, then $\mathsf M^{\mathsf F}_\pm=p_\pm\mathsf B+c_\pm$ with one field
$\mathsf B$. For $p_+\ne0$ the function $\mathsf W_{+-}$ is a multiple of $\mathsf W_{++}$ plus a
constant, and for $p_+=0$ it is constant. Both contradict the first and third line of (19).

*The function $\overline{K_{+-}}$ is small.* It is a linear combination of the four
$\mathsf W_{\sigma\tau}$ and a constant. Let $k(u)$ be smooth for $u\ne0$ and homogeneous of
degree zero. Then $F_r(x,y)\,k(x-y)=(Fk)_r(x,y)$. By (19) for $Fk$, and since a constant
contributes $O(r^8)$,
$$
       r^{-2}\int\!\!\int F_r\,k\,\overline{K_{+-}}\ \to0 .                                                                         \tag{29}
$$
*Class I.* By (26) $r^{-2}\int\!\!\int F_r\sum_\mu\overline{K_{\mu\mu}}\to0$ for all $F$. With
$\mathsf N=(Z'^{-1})^TZ'^{-1}$ and the second line of (19) this says
$2\,u^T\mathsf Nu=|u|^2\operatorname{tr}\mathsf N$ for all $u$. So $\mathsf N$ is
$\frac12\operatorname{tr}\mathsf N$ times the identity. Its trace gives
$\operatorname{tr}\mathsf N=2\operatorname{tr}\mathsf N$. Hence $\mathsf N=0$, but $\mathsf N$ is
invertible.

*Class II.* By (26), with $k=u_\mu u_\nu/|u|^2$, $r^{-2}\int\!\!\int F_r\overline{K_{\mu\nu}}\to0$
for $\mu\ne\nu$. With $\mathsf w=Z'^{-1}u$ this says
$2\,\mathsf w_\mu\mathsf w_\nu=|u|^2(Z'^{-1}Z'^{-T})_{\mu\nu}$ for all $u$. The left side is a
quadratic form of rank two in $u$, since $Z'$ is invertible, and the right side has rank four or
zero. This is a contradiction. $\square$

**Fixed tests.** Let $Z$ be diagonal, $Z'$ a multiple of the identity and $c=0$. For class I put
$\mathsf w(r,r')=\dfrac{W_{+-}(r)\,W_{\rm a}(r')}{W_{\rm a}(r)\,W_{+-}(r')}$ with $F\ge0$. For
class II define $\mathsf w$ in the same way from $\omega(\mathsf M_+\mathsf M_-;(Fk)_r)$ and
$\omega(\mathsf A_\mu\mathsf A_\nu;F_r)$, with $k=u_\mu u_\nu/|u|^2>0$ on the support of $F\ge0$.
By (26) $\mathsf w=1$ in the class whenever it is defined. In $\omega_\infty$ both satisfy
$$
 \boxed{\displaystyle
      \mathsf w(r,r')=\Big(\frac{\log(1/r')}{\log(1/r)}\Big)^2\big(1+o(1)\big)\qquad(r\le r'\to0). }                      \tag{30}
$$
So for fixed small $r\le r'^2$ they are less than $\frac12$. This uses four two-point functions at
fixed separated supports, and neither the constants $Z,Z'$ nor a coupling. For general matrices
use all functions as in the proof of (b).

**The bilinears are not Gaussian fields.** Theorem 3 does not exclude that the six fields are
themselves Gaussian, with their own two-point functions. This is excluded by a four-point
function.

**Theorem 4.** *Let $F_4$ be smooth with support in a product of four disjoint compact subsets of
$|x|<1$. The connected four-point function satisfies*
$$
   r^{-4}\big(\log\tfrac1r\big)^4\,
        \omega^{\rm c}_\infty(\mathsf M_+\mathsf M_-\mathsf M_+\mathsf M_-;F_{4,r})\ \to\
        \Big(\frac{\pi^4\,\mathfrak b}3\Big)^2\int F_4\,\mathsf C_4 ,                                                            \tag{31}
$$
*where $\mathsf C_4$ is the connected function of the free Wick monomials. It is real analytic at
separated points and not zero.*

*Proof.* For products of profiles use (20) and Theorem 1 of the short-distance note with four
labels and with two. The normalization of each field is $(\pi^4\mathfrak b/3)^{1/2}$ times
$r/\log\frac1r$ and a free field, by (21) and (19). General $F_4$ are Fourier series as in the
proof of Theorem 2. The function $\mathsf C_4$ is a sum over three cyclic orders of a trace of
four propagators. By chirality only the alternating order contributes. At the points $0$,
$\epsilon e_1$, $\epsilon e_2$, $\epsilon(e_3+e_0)$ it has the value
$-\frac1{12}\pi^{-8}\epsilon^{-12}$. $\square$

So the six fields are neither jointly Gaussian nor the composites (25) of a Gaussian field of one
of the two classes. Each of the two statements alone would leave a Gaussian explanation.

**Remarks.** *Finite periods.* The estimates hold for $\omega_d$ at each selected period $d\ge3$,
with the same constants. For Theorem 1 this is part of the statement. The proof of (5) of the
short-distance note uses its (7), its Lemmas 1–4 and the bounds of the products note, which are
all uniform in $d\ge3$, so (5) holds for $\omega_d$. The matrix $\mathsf G_\infty$ and the mean in
(16) are those of the period. So there is $r_*>0$ with $|\mathsf w_d(r,r')|\le\frac12$ for all
these $d$, all $r'\le r_*$ and $r\le r'^2$. In this sense the witness is preserved when
$d\to\infty$.

*Dilations.* By the first line of (19) the field $\mathsf M_+$ has no scaling dimension. So
$\omega_\infty$ is not invariant under dilations, with any choice of dimensions of the six fields.

## 8. What this gives and what it does not

* **D05.** D05 already has a witness for the accepted spin. It is the matched Wick comparison at
  chiral surplus eight, transferred in [the spin limits note §3](overlap_spin_limits_dec25.md),
  blob **c6e4c1918bb588a343d9d1e9d32e0a35983d266a**, on the fitted family of mass zero at
  period one. Theorems 3 and 4 give another witness, at separated points in the four-space
  functional. It excludes the two classes of Gaussian fields with every prescription of the form
  (25), and it excludes that the fields $\mathsf M_\pm$ are jointly Gaussian. These classes are
  restricted, and the comparison is not the matched one of D05. It earns nothing more for D05.
* **D11.** The margin of the witness at period one is not shown to be uniform in the volume, there
  or here. So its preservation in the volume limit, which D11 asks for, remains open. The new
  witness has estimates uniform in the period, but it is a different one. The other
  requirements of D11, on the full hierarchy of D10, remain open too.
* **D01.2.** The two-point functions of the bilinears have a known leading behaviour at short
  distance. The power of the logarithm is known. The factor $\mathfrak b$ is not, since it
  contains $K_\infty$. The gate stays partial.

It does not give the following.

* That $\mathsf A_\mu$ is conserved up to an anomaly, or its normalization by a Ward identity.
  Theorem 1 says only that its factor between two scales tends to one.
* The values of $K_\infty,K_\infty^{\rm a}$. The errors in (19) are of the size of
  $\varepsilon_q$, of the error in (17) and of that in (5) of the short-distance note. The first
  is larger than each power of the coupling.
* The next order of the logarithm, a $\log\log$ term, or an expansion in the coupling.
* The logarithms of the currents $F\lambda$ and of the fields of dimension four.
* An exclusion of all Gaussian models. The following are not excluded: a sum over several
  independent species with separate constants; composites with derivatives, with more letters or
  with further Gaussian fields, and composites that are not local; a covariance (24) with neither
  the two symmetries of class I nor Euclidean covariance; averages over functionals of both
  classes, or with matrices $Z,Z'$ that depend on $\mathsf F$; and averages over several Gaussian
  functionals for the bilinears themselves.
* Independence of the subsequence, a mass gap, or uniqueness of the vacuum.

## 9. Finite check

    python3 -I -B -W error check_overlap_running_witness_dec25.py

The [checker](check_overlap_running_witness_dec25.py) tests finite statements only.

* The six matrices in (1), their symmetry and independence. Equation (8) for the leading terms,
  and the three values of the test (9), by differences.
* On four modes of one color: the commutator with a pair, $MK=N$, and the derivative of $K$ in the
  parameter of the axial and of the mass pair, from exterior words between the plus bra and a
  filled plane.
* The logarithm itself, for a free overlap operator with its exact vertex, which satisfies the
  Ward identity. The paired term of gauge (2) is integrated over shells $d<|k|<2d$ with 2400
  directions. For the mass the shells tend to $\frac3{\pi^2}\log2$. For the axial insertion they
  decrease by a factor of about four when $d$ is halved. Without the wave term neither statement
  holds.
* The rule (27) against the Pfaffian with three colors and a general covariance. The values (21)
  and (28), and the identities (26) for random blocks and random complex functions. The first
  identity fails if $S_{-+}(u)=S_{+-}(u)^T$ is dropped, and it fails with a mass. The recovery of
  $K_{+-}$ from $ZKZ^T$, and the algebra for a general matrix $Z'$ in the proof of Theorem 3. The
  value $-\frac1{12}$ in Theorem 4, without the factors $\pi$ and $\epsilon$, from the Pfaffian
  with eight letters and from the three traces.
* The commutant of the vector representation of the 192 proper signed permutations, and the
  vectors fixed by the pair flips and by the stabilizer of an axis.
* The summation by parts in §3 for sample histories of 40000 steps with errors of the size of
  running (3), the tail (6), and the failure with another coefficient.
* Equation (13) in a linear model with two different readings, and (15), (20) for two charges with
  small mixing.

It does not test an estimate of the packets, the order count for the closed pair, or a limit of
the interacting integral. The shells use the paired term only, for one operator. They test the
coefficient and not Lemma 2.

## 10. Review

Two agents of the author's model family read the note and the checker, one §§1–4 and later §5, the
other §§5–9. This is an AI review by the same family. Each read the first version and the repaired
one. They worked with the cited statements and did not check the packets behind them or the
November inputs.

In the first version they found no false theorem, and the following defects.

* The packet *log* was cited under the name and hash of another packet.
* The closed pair: its flat value has order zero for a single label and was not subtracted. Item 1
  was rewritten and items 2 and 4 were changed.
* The second factor of the axial fields was not defined, since a reading with fewer placements can
  have other components.
* The table of §2 did not list the charged packets, whose results the hierarchy note does not
  transfer.
* The rate in Lemma 3 was asserted with a source that gives no rate, and a factor $h^2$ was
  missing in (13).
* The mean of $\mathsf A_\mu$ was said to be zero. It is a small periodic function, and it is now
  subtracted in (16).
* A statement on raw fields at a finite cutoff was claimed uniformly in the depth. It is now an
  iterated limit.
* The Gaussian model in which the bilinears themselves are Gaussian was not mentioned. Theorem 4
  was added.
* Class II had only masses of constant phase. The second identity in (26), which one of the agents
  suggested, removes this restriction and allows averages.

In the second reading they accept the repairs and found no false theorem. They asked for a bound
of the covariances in the averages, for the general matrix $Z'$, for the source of the rate in
Lemma 3 and the argument at small levels, and for changes of wording. These were made after their
reports, and the agents have not read them again. The threshold $X$ in Theorem 1 replaces the
argument at small levels.

The checker was changed in 49 places, one at a time, and 46 changes were caught. Of the three
others two remove a term that only changes the regular part of the loop, and one removes traces
that vanish by chirality.

OpenAI Dot, an AI reviewer of another model family, read the scope on pull request 862. The first
version of §8 said that the witness of D05 was not transferred to the accepted spin. That was
wrong, and §8 is corrected. Dot also confirmed the hashes then cited and ran the checker. The
mathematical review by that family is not finished.

It should start with "The closed pair" in §4, Lemma 3 and the proof of Theorem 3.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
