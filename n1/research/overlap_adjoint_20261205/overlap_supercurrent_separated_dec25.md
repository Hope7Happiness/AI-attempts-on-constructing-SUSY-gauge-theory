# A conserved supercurrent at separated points

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E11, E08.2 and E07.2.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 25 December 2026 UTC.
Input main **bb3044668f073ab7a7d6a5c0dda5e36255bf351a**. Use
[the step note](overlap_composite_step_dec25.md),
blob **bca7f6661525dcecbb6ec2e4a0574c10896fa3a1**,
[the products note](overlap_composite_products_dec25.md),
blob **47c1d184a5c7b66d951351f64591443df7210987**,
[linear (1)–(4)](overlap_division_linear_dec24.md),
blob **46cb5a1bb46922831f48fca12c52cc5c390f9c41**,
[insertions §2](overlap_division_insertions_dec24.md),
blob **580320f6fd4bbbce6466c0472710532b7ed59b82**,
[inverse (1)–(3)](overlap_division_inverse_dec24.md),
blob **f12ef0115a40495304f9fa842698258455c299b8**,
[inherited (1)–(3)](overlap_occupied_inherited_dec24.md),
blob **69098102f891afa35f8f070a4ebdbe44ab4218f6**,
[words (1)–(3)](overlap_occupied_words_dec24.md),
blob **72170af7001bbbb355ebe1409d7f09eb4df5b1f1**,
[mixed local §2](overlap_mixed_local_dec25.md),
blob **ee580bd14008d212d859b2cb245fc6e5402b19e1**,
[rotation §2](overlap_occupied_rotation_dec24.md),
blob **9b74dea22bc3b6cf0aa8807c834afbf127780494**,
[startup (1)–(2)](overlap_occupied_startup_dec24.md),
blob **71c4234fcddd2237c65bbe7ace0651e1700e4e4d**,
[the exact current identity (1)–(10)](ward20_current_and_defect.md),
blob **b329e53892664337843c780a5750c964309e57af**,
[the hierarchy note](overlap_antiperiodic_hierarchy_dec25.md),
blob **d952bce1348f10fc89a440d6ccea41c82a26e0b8**,
[the volume note](overlap_antiperiodic_volume_dec25.md),
blob **d0b834d5678f515f8feec873a7cf4d8c76e14f85**, and
[the joint list](overlap_antiperiodic_tags_dec25.md),
blob **fdafd97543cebdd16c0a437fedc72612c0d62d51**.

Spin is antiperiodic on all four axes and the bare mass is zero. We show that for each
chirality one nonzero combination of the renormalized currents has zero divergence against
the listed observables at a positive distance, in the four-space limit. The combination is
not computed. So "supercurrent" is a name for it, not yet an identification.

The proof does not compute mixing coefficients. At each cutoff the lattice has two exact
field equations with the quantum numbers of $\partial_\mu S_\mu$. The local fields of
dimension $9/2$ with these quantum numbers form a space of dimension three, and the total
derivatives in it have dimension two. So the span of the two equations meets the total
derivatives. Fields of dimension $7/2$, which could appear with a coefficient $1/a$,
are excluded by the exact chirality of the overlap operator.

The result is conditional on the packets cited and on their November inputs, among them
the covariance of the block maps under signed permutations. No grade is changed.

## 1. Fields of dimension 9/2

Use the notation of the step note. At a site $o$ of level $s$ take the gauge-invariant
stencils
$$
 (ht_s)^{-1}F_p\cdot\nabla_\mu X_\beta,\qquad
 (ht_s)^{-1}(\nabla_\mu F_p)\cdot X_\beta,\qquad
 h^{-3}\epsilon_{abc}X^a_\alpha X^b_\beta X^c_\gamma .                   \tag{1}
$$
They have $96$, $80$ and $20$ independent coordinates. In the second the four Bianchi
combinations are removed for each $\beta$, up to terms with one more curvature. The third
is symmetric in the spin indices. By the count of the step note they span, with the derivatives of
the currents among them, all gauge-invariant odd fields of dimension $9/2$. Let $V_{9/2}$
have these $196$ coordinates.

**Readings.** For an odd array $G$ at the root $o$ let $P_{9/2}G$ be the following.
Insert the zero-field band projection in each slot.

* The derivative of the one-slot coefficient at identity along the radial potential of a
  constant curvature, on a linear test of the slot.
* The same derivative along the radial potential of a curvature that is linear in
  $z-o$, on a constant test.
* The three-slot coefficient at identity on constant tests.

The potentials have degree one and two in $z-o$. For this note the norm of a one-label
array uses directions bounded by $t_s(1+d(o,e))^3$ and third moments of the slots, in
place of the exponent two. Call it the *cubic norm*. It dominates the old one. The
constants $C_A$ below are fixed before $L,h$. The gauge smoothing index $J\ge6$ of the packets
is the same at all levels and is chosen before $L$.

**Lemma 1.** *The readings are bounded in the cubic norm, independently of $L$, $h$, the
depth and the period. On the stencils (1), also raw at the bare level, $P_{7/2}$ is zero and
$P_{9/2}$ is the identity.*

*Proof.* As for Lemma 1 of the step note. A one-slot coefficient is zero at identity and
its first derivative is zero on lattice gradients. So only the radial part of a
potential of degree one or two is read. The linear part has a constant curl. The curls
of the quadratic part are linear and satisfy the Bianchi identity, which leaves
$4\cdot6-4=20$ of them. Three adjoint slots have one invariant, $\epsilon_{abc}$. $\square$

## 2. One step

**Theorem 1.** *For odd one-label arrays $G$ in the cubic norm, at each output exponent $A$,*
$$
 \boxed{\begin{aligned}
 \|T_sG\|_A&\le C_AL^{-9/2}\|G\| &&(P_{7/2}G=0),\\
 \|T_sG\|_A&\le C_AL^{-11/2}\|G\| &&(P_{7/2}G=0,\ P_{9/2}G=0),\\
 \|P_{7/2}T_sG-L^{-7/2}H_{7/2}P_{7/2}G\|&\le C_AL^{-11/2}\|G\|,\\
 \|P_{9/2}T_sG-L^{-9/2}H_{9/2}P_{9/2}G\|&\le C_AL^{-11/2}\|G\| &&(P_{7/2}G=0).
 \end{aligned}}                                                         \tag{2}
$$
*Here $H_{7/2}=t_s/t_{s+1}$, and $H_{9/2}$ is $t_s/t_{s+1}$ on the first two types in (1) and
one on the third. The constants are fixed before $L,h$.*

*Proof.* *The cubic norm.* The reduction in linear §2 isolates one regular principal
occurrence. All other terms carry a positive power of $t$ or a factor $e^{-cS^2}$, and
powers of $1+b$ are allowed in them. In these terms an unmarked factor meets a direction
of cubic growth. On its support this costs at most one more power of $(1+b)(1+n)$ for
each of the at most six derivatives, so they still cost less than $L^{-10}\|G\|$. For the
principal occurrence the weight enters through
$(1+d_{o'}(I'))^3\le C(1+d_o(I))^3\prod(1+l_i)^3$, as in inherited §2. The end kernels have
the rate $c_0L^{-3}$ in fine units there. A third moment costs $L^3$ more, so the error of
curved transfer is $CL^{-11}$ in place of $CL^{-14}$. So linear §2 holds in the cubic norm.

*Counting.* Five or more slots cost $C_AL^{-15/2}$, contracted pairs $C_AL^{-8}$ by the
choice of $h$, and long inputs $C_AL^{-6}$. There remain one and three slots on one ball.

*Three slots.* The value at identity on the common position gives $L^{-9/2}$ times the
constant reading. The first difference of one end kernel gives $C L^{-11/2}$, by the
telescoping of linear (3) with three ends. A link derivative costs $L^{-2}$, by the gradient
identity of linear §4.

*One slot.* The value at identity is zero. For the arguments of the link derivatives
extend linear (4) by one order:
$$
   \text{constant}+\text{linear}+\text{quadratic}+\text{remainder},\qquad
     C/L,\quad C/L^2,\quad C/L^3,\quad C/L^4 .                            \tag{3}
$$
The stationary extension of the coarse potential has fine differences of order $j\le3$
bounded by $CL^{-1-j}(1+|u-o|/L)^3$. Each difference costs $C(1+|l|)/L$ on the alias $l$, and the
smoothing index $J\ge6$ of the gauge rows makes the sum over aliases converge after three of
them, as linear §4 states for two. Taylor subtraction at $o$ gives (3) in the cubic
direction norm. By the gradient
identity a constant, a curl-free linear and a curl-free quadratic part give zero up to
$C_L(1+b)^Ct$. So the first derivative has these contributions.

* The constant curl costs $C/L^2$. The slot kernel is expanded about $o$ through first
  order with the remainder of the step note, (4) there with $L^{-3/2}$ in place of
  $L^{-3}$. The three parts cost $L^{-3/2}$, $L^{-5/2}$ and $L^{-7/2}$. The first is paired
  with $P_{7/2}G$ and the second with the first type of $P_{9/2}G$. A linear term of the
  chirality that its band does not contain at zero momentum is the constant test
  $\Pi'_\mu\beta'$, and it is paired with $P_{7/2}G$.
* The linear curl costs $C/L^3$, with $L^{-3/2}$ on the constant slot and $L^{-5/2}$ on
  the rest. The former is paired with the second type of $P_{9/2}G$.
* The remainder costs $CL^{-4-3/2}$.

Two derivatives with a curl each cost $L^{-4-3/2}$. This proves the first two lines.

*The readings.* On constant coarse tests the fine tests are exactly constant for the slot,
and have exactly a constant curl, up to the errors of linear §4 that tend to zero with
$t$. There is no Taylor remainder. This gives the third line, where only the contracted
terms and the long inputs are left. For the fourth line subtract the stencils with the coordinates
$P_{9/2}G$ and use the second line on the rest. On the stencils a linear slot test goes to
$L^{-3/2-1}$ times the linear test, by Lemma 2 of the step note. A linear coarse curl goes
to $L^{-3}t_s/t_{s+1}$ times the linear curl. For this take two derivatives at zero
momentum. Only the principal alias contributes, with multiplier $L^{-1}$. Derivatives of
the multiplier give constant and linear potentials. These, and the shift from $o'$ to
$o$, are paired with $P_{7/2}G=0$. $\square$

For the first integration the raw stencils and the arrays of §4 are treated as in
insertions §2. Their part outside the good set costs $C/(ht_N)$ and is paid by the flag.

## 3. The spinor channel

**Charge.** Give the letter $X$ charge $+1$ on plus chirality and $-1$ on minus
chirality. These are a creation and a removal. The unmarked arrays conserve charge modulo
four, by startup (2) and regions §2, and so do $T_s$ and all readings. By startup (1) the bare
ket $\Psi$ has charge zero modulo four relative to $\Omega_+$ wherever the gauge product is not
zero. So the undivided integral of a word vanishes unless its charge is zero modulo four.
This is exact at each cutoff beyond the onset.

**Words.** Below $W$ is an ordered product of labels of the products note, that is
bilinears, currents and fields of dimension four with $C^5$ profiles, and of an auxiliary
word $Y$ of a fixed level as in volume §1. All supports, and all reads of $Y$ with their
buffer, have distance at least $\delta_0>0$ from $\operatorname{supp}f$.

**Definition.** Fix a chirality, say plus. A *channel array* is a pair $G_\alpha^o(f)$,
$\alpha=1,2$, linear in one profile $f$, of charge $-1$, equivariant under translations of
its lattice and under the double cover of the proper signed permutations, with $\alpha$ in
the spin representation of plus chirality. For this the placements are averaged over the
stabilizer of the root, as in [hierarchy §4](overlap_antiperiodic_hierarchy_dec25.md), and an
entry with several nearest candidates is shared equally among them.

**Lemma 2.** *In the plus channel*

| Fields | Multiplicity |
|---|---:|
| 24 currents of charge $-1$ | 0 |
| first derivatives of these currents | 2 |
| $F\nabla X$ | 2 |
| $(\nabla F)X$ | 1 |
| $\epsilon XXX$ | 0 |

*Proof.* This is a character sum over the $384$ elements, done in the checker. By hand: an
invariant tensor with at most four indices, one pair of them antisymmetric, is a
combination of $\delta\delta$ and $\epsilon$. For $F_{\rho\sigma}\nabla_\mu X$ and
one $\gamma_\nu$ this leaves two. The Bianchi identity leaves one for $\nabla F$. The spin
part of $\epsilon XXX$ has spins $(\frac32,0)$, $(1,\frac12)$, $(\frac12,1)$ and
$(0,\frac32)$. $\square$

The current $\gamma(F)X_+$ does transform like the plus spinor, but its charge is $+1$. Its
absence is where exact chirality is used.

So the readings of a channel array are $P_{7/2}G(1)=0$,
$$
 v=P_{7/2}G(\ell_\mu)\in\mathbb C^2,\qquad x=P_{9/2}G(1)\in\mathbb C^3,\qquad
          \ell_\mu(y)=(y-z)_\mu/a_s ,                                      \tag{4}
$$
with $z$ the site of the root. In a one-label array the profile is read at descendants of
the root only, since linear transport keeps the parent anchor. So $|\ell_\mu|\le C$, and we can use
$$
      \|f\|_s=\max_{m\le3}a_s^m\sup|\partial^mf|                             \tag{5}
$$
with the full scale $a_s$, not $L^{-9s/10}$. If $x$ and $v$ vanish then
$$
      \|T_sG\|_{A,s}\le C_AL^{-11/2}\|G\|_{s+1} .                         \tag{6}
$$
Indeed expand $f$ at $z$ through first order. The parts cost $L^{-11/2}$, $L^{-1-9/2}$ and
$L^{-2-7/2}$ by Theorem 1 and linear (1).

**Columns.** At the bare level use the basis of raw stencils
$$
 \begin{aligned}
 O_1&=(ht_N)^{-1}\tfrac12\sum_\mu\big(S_\mu(o+\mu)-S_\mu(o-\mu)\big),\qquad
 O_2=(ht_N)^{-1}\tfrac12\sum_\mu\big(T_\mu(o+\mu)-T_\mu(o-\mu)\big),\\
 O_3&=(ht_N)^{-1}\sum_{\mu\nu}(\nabla_\mu F_{\mu\nu})\cdot\gamma_\nu X,\qquad
 S_\mu=\gamma(F)\cdot\gamma_\mu X,\quad T_\mu=\sum_\nu F_{\mu\nu}\cdot\gamma_\nu X,
 \end{aligned}                                                          \tag{7}
$$
with $X$ of minus chirality. Their readings are a basis of the three-dimensional space.
Let $\mathcal D_N[v,x](f)$ be $f(a_No)\sum_jx_jO_j$ plus the current stencils of $S,T$ with the
profile $a_N\partial_\mu f$ and the coordinates $v$.

**Theorem 2.** *There are channel arrays $\mathcal D_s[v,x]$ for $s<N$ with readings (4)
equal to $(v,x)$ and matrices $\mathcal M_s$ with*
$$
 \sum_{u\ \mathrm{children\ of}\ o}T_s\mathcal D_{s+1}^u[c]=\mathcal D_s^o[\mathcal M_sc],
 \qquad\|\mathcal D_s\|_{A,s}\le K_A,\qquad
 \|L^{1/2}\mathcal M_s-H\|\le C_A/L ,                                     \tag{8}
$$
*$H=t_s/t_{s+1}$. In particular $\|\mathcal M_s^{-1}\|\le2L^{1/2}$.*

*Proof.* This is the proof of Theorem 2 of the step note with the readings (4). Let $B(f)$
be the left side of (8). Its readings are read off, and $\mathcal D_s$ is defined by
$\mathcal D_s=B\mathcal M_s^{-1}$, where $\mathcal M_sc$ is the reading of $B$. Here $P_{7/2}B(1)=0$ by
Lemma 2. A child at displacement $\delta$ has
$\ell^o_\mu=L^{-1}\ell^u_\mu+\delta_\mu/L$ and $|\delta|\le L$. By the third line of (2) the
constant part contributes $C L^{-11/2}K$ to $v$, and the linear part gives
$L^{-1-7/2}Hv$. The fourth line gives $x$. The sum over children gives the factor $L^4$. For
the bound on $B$ write $\mathcal D_{s+1}[c]$ on the constant and linear parts of $f$ as
stencils plus arrays without readings, and use (6). $\square$

Both $v$ and $x$ scale with $L^{-1/2}$. A derivative on the profile and a derivative in the
field have the same dimension.

## 4. The two field equations

Put $g^2=4/\beta$ and let $E_\nu$ be the gauge force (2) of the current identity, including the
collar. Define two rows of plus chirality and charge $-1$ at the site $o$ of the bare lattice:
$$
 \begin{aligned}
 \mathcal E_1(o)&=(ht_N)^{-1}\,2\gamma(F(o))\cdot(P_+DP_-X)(o),\\
 \mathcal E_2(o)&=(ht_N)^{-1}\Big[\sum_\nu\gamma_\nu
   \Big(E_\nu(o)\cdot X(o)+\tfrac{g^2}4\,X^a(o)\,X^TC(\mathcal X_\nu^aD)X\Big)+R(o)\Big]_{-1}.
 \end{aligned}                                                           \tag{9}
$$
Here $\mathcal X_\nu^a$ is the symmetrized link derivative in the force (2) there, and the
bracket keeps the terms of charge $-1$. The products are in field order. As operators on the
ket, with $X$ on the left, three letters have the opposite sign to one letter. The one-slot
row is
$$
 R(o)=\tfrac{g^2}2\sum_\nu\gamma_\nu\Big(\tfrac12\operatorname{Tr}(\mathcal X_\nu^aD)\,X^a(o)
        -\big((\mathcal X_\nu^aD)X\big)^a(o)\Big) .                        \tag{9a}
$$
It arises from the contacts of $X^\dagger$ inside the row.

**Lemma 3.** *For every such word*
$$
 \Big|\omega_{d,N}\Big(\sum_of(a_No)\,\mathcal E_i(o)\,W\Big)\Big|
        \le C_{W,d,f}\,e^{-c\delta_0/a_N}\qquad(i=1,2).                    \tag{10}
$$
*Moreover $f(a_No)\mathcal E_i(o)$ are channel arrays with norm at most $K_0$, and
their readings (4) are $v=0$ and*
$$
 x(\mathcal E_1)=(1,0,1)+o(1),\qquad x(\mathcal E_2)=(0,0,1)+o(1)\qquad(N\to\infty). \tag{11}
$$

*Proof.* *First equation.* Write $\lambda=X-C^{-1}X^\dagger$ in words (1). On the ket
$D\lambda\Psi=-C^{-1}X^\dagger\Psi$, because $(1-\Pi)a$ and $\Pi J_{\rm spin}a^\dagger$ kill the
filled range of $\Pi$. So
$$
                   DX\,\Psi=(D-1)C^{-1}X^\dagger\,\Psi .                          \tag{9b}
$$
Transfer the whole word $W$ to the finest links and letters, by buffer (1). Its stencils and
rows then read letters $X$ within a fixed physical reach, at distance at least $\delta_0$
from $\operatorname{supp}f$. Put (9b) next to the ket, and split the sites $y$ of
$X^\dagger(y)$ at the distance $\delta_0/(2a_N)$ from $o$.

* *Near sites.* Here $X^\dagger(y)$ anticommutes with every letter of $W$, since the only
  nonzero bracket is at one site. Move it to the left. It gives **exactly** zero, because
  $X\Omega_+=0$. No estimate is used.
* *Far sites.* This part of the row is one more label. It is a one-slot entry whose letter is
  a raw $X^\dagger$, with the kernel $D(o,y)$. The kernel decays exponentially on the support
  of the gauge weight, where $H^2\ge\frac12$. By the expansion of rotation §2 the entry has a
  bounded extension with all its paths recorded, and norm at most $Ke^{-c\delta_0/a_N}$.
  Mixed local §2 admits raw $X^\dagger$ on the leftmost list with the same bounds as raw $X$.
  If a far $y$ is also a site of a letter $X$ of the list, first move $X^\dagger$ past it. The
  bracket is a number at one site. It gives one more label entry, on the joined supports and
  with the same small kernel. The remaining letters have distinct coordinates and
  anticommute. So
  the first line of linear (1) and connected (2), (3) apply to it together with the labels of
  $W$. Over all $N$ steps they lose at most a power of $a_N^{-1}$. Here $Y$ stays at its own
  level. The transfer is exact on every bare word, also with this label. The density of the
  word at the level of $Y$ is then at most $C_{W,d}a_N^{-C}e^{-c\delta_0/a_N}$ times the vacuum.

A bound on the coefficient of a contact alone would not be enough, because the vacuum
amplitude is extensively small. The arrays compare with the vacuum on one history. This
gives (10) for the sum of both charges in $P_+DX$. The word $W$ is a sum of parts of fixed
charge modulo four. The two parts of $P_+DX$ have charges $+1$ and $-1$, so by the rule
above (10) holds for each of them.

*Second equation.* Haar measure is invariant. Apply the derivative $\mathcal X_\nu^a$ to
$X^a(o)$, the gauge weight and the ket, with the transferred $W$ on the other side. The
derivative of the adjoint matrix at the repeated index vanishes, by (13) of the current
identity. The weight gives $E_\nu$, by (4) there, also where the collar vanishes. The ket
gives $-\frac12\lambda^TC(\mathcal X D)\lambda\Psi$, which has the opposite sign to the field
order. Insert $\lambda=X-C^{-1}X^\dagger$ and move every near $X^\dagger$ to the left. The
brackets with $X^a(o)$ and within the bilinear give (9a), up to the far part of the trace,
which is again a label with a small kernel. What remains of the near letters is zero as
above. Terms with a far site are labels with one or two raw $X^\dagger$ and a small kernel, as
above. The stencils of $W$ do not read links near $o$. The conditional law of
the links and tags that $Y$ reads depends on bare links in the buffer only, and the rest of
the history integrates to one. The vector $\Omega_+$ is constant. The parts of
different charge separate as before.

*Arrays.* By rotation §2 $D$ and $\mathcal XD$ are sums over $n$ of local functions of links
within distance $Cn$, bounded by $Ce^{-cn}$ with their derivatives. This uses the operator
bound on the support of the weight. Give each its support. If all its plaquettes are good it
is a regular entry. If not, it goes to the nearest flag.
For $n\le b$ the factor $e^{-cS^2}$ pays the polynomial in $t_N^{-1}$, and for $n>b$ the
coefficient does. In a flagged plaquette the derivative of $W_\beta$ is at most
$C\beta e^{-\beta r^2/2}$ in units of $e^{\beta}w(1)$, so the prices of startup §2 hold.
Equivariance holds because $F$, $E_\nu$ and $D$ are covariant and all rows are centered.

*Readings.* At identity a row has the profile at its own site, so $v=0$. In
$\mathcal E_1$ the test reads $F$ on a curvature and $P_+DP_-$ at flat links. The overlap
symbol is $2D(p)=\mathrm i\gamma\cdot p+O(p^2)$, and its part between opposite chiralities is odd in $p$.
So the reading is that of $\gamma(F)\gamma_\mu\nabla_\mu X$. By the Clifford identity and the
Bianchi identity this is $O_1+O_3$, up to terms with one more factor $t$. The force $E_\nu$ is
$\sum_\mu\nabla_\mu F_{\mu\nu}$ to first order, the collar has zero second derivative at
identity, and the terms with $g^2$ in (9) and (9a) cost $C_hg^2/t_N\to0$. $\square$

Equation (11) is the only place where the classical action enters.

## 5. The conserved combination

**Theorem 3.** *For each period there are unit vectors $u\in\mathbb C^2$, depending on $N$
only, such that for all $f\in C_c^\infty$ and $W$*
$$
 \Big|\omega_{d,N}\big(J^{u}_\mu(\partial_\mu f)\,W\big)\Big|\le C_{W,d,f}\,(C/L)^{N},
                                                                      \tag{12}
$$
*where $J^u_\mu=u_1S_\mu+u_2T_\mu$ is the renormalized current of insertions and inverse (2)
with the reading $u$ at level zero.*

*Proof.* *Expansion of the equations.* Let $c_N=(0,x(\mathcal E))$ and
$Q_N=\mathcal E-\mathcal D_N[c_N]$ for $\mathcal E=\mathcal E_1$ or $\mathcal E_2$. For $s<N$ let $z_s$ be the
reading of $\sum_uT_sQ_{s+1}^u$ and
$$
 Q_s=\sum_uT_sQ^u_{s+1}-\mathcal D_s[z_s],\qquad c_s=\mathcal M_sc_{s+1}+z_s .   \tag{13}
$$
By (8) the array of $\mathcal E$ at level $s$ is $\mathcal D_s[c_s]+Q_s$. By (6), with $L^4$
children, $|Q_s|+|z_s|\le K(CL^{-3/2})^{N-s}$. Put
$$
 w=(\mathcal M_0\cdots\mathcal M_{N-1})^{-1}c_0
     =c_N+\sum_{s<N}(\mathcal M_s\cdots\mathcal M_{N-1})^{-1}z_s .
$$
By (8) the sum is at most $\sum_n(2L^{1/2})^nK(CL^{-3/2})^n\le C'/L$. So
$w(\mathcal E_i)=(0,x(\mathcal E_i))+O(1/L)$.

*The choice.* Take $k\in\mathbb C^2$ with $|k|=1$ such that the coordinate $x_3$ of
$w=k_1w(\mathcal E_1)+k_2w(\mathcal E_2)$ vanishes. By (11) $|k_1+k_2|\le C/L+o(1)$, so
$|k_1|\ge\frac12$, and $w=(v,x_1,x_2,0)$ with $|x_1-k_1|+|x_2|+|v|\le C/L+o(1)$.

*A total derivative.* With $x_3=0$ the bare field $\sum_o\mathcal D_N^o[w](f)$ contains
currents only. By (7) and summation by parts it equals
$$
 -\frac{a_N}{ht_N}\sum_o\sum_\mu\partial_\mu f(a_No)\,
       \big(\hat u_1S_\mu+\hat u_2T_\mu\big)(o)+O(a_N^3),\qquad
     \hat u=(x_1,x_2)-v ,                                                \tag{14}
$$
where $O(a_N^3)$ is a current with a profile of that size. We have $|\hat u|\ge\frac14$.

*The difference.* Put $\Delta_N=k\cdot\mathcal E-\mathcal D_N[w]$. Its arrays are
$\Delta_s=Q_s+\mathcal D_s[c_s-\mathcal M_s\cdots\mathcal M_{N-1}w]$, and
$$
 c_s-\mathcal M_s\cdots\mathcal M_{N-1}w
     =-\sum_{t<s}(\mathcal M_t\cdots\mathcal M_{s-1})^{-1}z_t ,\qquad
 |\Delta_s|\le K'(CL^{-3/2})^{N-s}.                                     \tag{15}
$$

*Normalization.* On the two currents $S,T$ of this chirality the matrices $L^4M^{(7/2)}_s$
of inverse §1 act as $2\times2$ matrices, by covariance. By inverse (1)–(2) their
inverses have norm at most $2L^{-1/2}$. Thus the current in (14) has the reading
$a_N\Lambda_Nu$ at level zero with $|u|=1$ and
$$
        a_N\Lambda_N\ge c\,a_N\big(L^{1/2}/2\big)^N\ge c'(2L^{1/2})^{-N}.        \tag{16}
$$
Divide by $a_N\Lambda_N$. The left side of (14) becomes $-J^u_\mu(\partial_\mu f)$ up to a factor of
modulus one and $a_N^2$ times a bounded current. By (15) the difference becomes an array
of size at most
$$
      K''(2CL^{-1})^N\,L^{3s/2}\qquad\text{at level }s .                      \tag{17}
$$

*Words with $W$.* Let the labels of $W$ have the arrays of the products note, or of
collision, and expand to first order in the difference. A label set that contains the new
label and one of $W$ has two supports at distance at least $\delta_0$. Its entries at level $s$ have
cover $n\ge cL^{19s/20}$, by (13) of the products note. So the factor $L^{3s/2}$ in (17) and all
powers from the other labels are paid for $s\ge s_0$, and they are constants for $s<s_0$. The
exact recursion with input zero, as in Theorem 3 there, bounds all these arrays and
their scalars by $C_W(2CL^{-1})^N$. No subtraction occurs for separated supports. At a
fixed period the density of the product is then at most $C_{W,d}(2CL^{-1})^N$ times the
vacuum. Together with (10), divided by (16), this gives (12). $\square$

**Theorem 4.** *Along a further subsequence $u\to u_\infty$ with $|u_\infty|=1$, first in $N$ and
then in $d$, and*
$$
 \boxed{\ \omega_\infty\big(J^{u_\infty}_{\mu,\alpha}(\partial_\mu f)\,W\big)=0\ }      \tag{18}
$$
*for every $f\in C_c^\infty(\mathbb R^4)$ and every word $W$, also with the elementary fields,
measured links and gauge averages of the joint list, whose supports, and whose reads with
their buffer, have a positive distance from $\operatorname{supp}f$. The same holds for the
minus chirality with its own vector.*

*Proof.* The unit sphere is compact. At fixed $d$ let $N\to\infty$ in (12). The currents are
linear in $u$ and converge with $W$. Then let $d\to\infty$ with the bound that is uniform in
the period, (16) of the products note. Joint list (1) writes the elementary data as a
finite contact measure times the auxiliary functional of the marks and $Y$. The current is a
mark, so (18) for the latter gives it for all. For the minus chirality exchange the two
chiralities and charges. $\square$

The vector $u_\infty$ does not depend on $W$, on its degree, or on $f$. All gauge fields of the
ensemble with trivial center flux enter, with undivided coefficients. No topological sector
of that ensemble is left out.

## 6. What this gives and what it does not

* **E11.** Its first clause asks that the divergence of the renormalized current vanishes
  against every finite collection of physically separated gauge-invariant observables in
  the common continuum theory. Equation (18) says this for the observables of the joint list
  and the products note. These are the bilinears, the currents and the fields of dimension
  four, at every fixed degree and with coincidences inside $W$, buffered auxiliary words at
  a fixed level, elementary rows, measured links and gauge averages. Both chiralities are
  included, each with its own vector. The limits are taken in the order cutoff, then volume,
  and (18) is continuous in $C^4$ and $C^5$ norms.
* **E08.2 and E07.2.** By (15) and (18) of the current identity the lattice defect is, up to
  contacts with $W$, $B=ht_N(\mathcal E_1-\mathcal E_2)-\sum_\mu\partial_\mu S_\mu$, with both
  charges in $\mathcal E_i$. For plus output its part of charge $+1$ is exponentially small
  against $W$ by itself, by (10) and the charge rule. (13)–(15) expand the part of charge
  $-1$ into local fields with one choice of coefficients. There relevant fields are excluded
  by chirality, and the marginal ones and the equations are kept. This is at separated
  points only.

It does **not** give the following.

* Local fields of dimension $9/2$ or more in $W$, except derivatives. Loops outside the joint
  list, or words that are not confined to finitely many levels.
* A remainder that is uniform in the period at a finite cutoff. The constant in (12) depends
  on $d$. Only the limit has bounds uniform in $d$.
* For E07.2: the comparison on rough boxes, the comparison with a continuum curvature in the
  same functional, and the values of the mixing coefficients.
* A formula for $u_\infty$, or that it is unique. If two independent vectors occurred, both
  $S$ and $T$ would be conserved. The matrices $M_s$ rotate the bare vector, so $u_\infty$ is
  not shown to be near the classical supercurrent $S$.
* That $J^{u_\infty}$ is not zero as a field, or that its charge acts in a nontrivial way.
* Contacts with $W$, the transformation law, the normalization of the charge (E09, E12.2),
  or a current algebra.
* Sectors with nontrivial center flux.
* Any use of continuous rotations. $S_\mu$ and $T_\mu$ are found with the signed
  permutations only.
* Thermal spin. The exchange of time with a space axis is used in Lemma 2. Without it the
  channel has more fields, and the count of §5 fails.

## 7. Finite check

    python3 -I -B -W error check_overlap_supercurrent_separated_dec25.py

The [checker](check_overlap_supercurrent_separated_dec25.py) tests finite statements.

* The multiplicities of Lemma 2, by characters of the $384$ elements of the double cover.
* The identities on the ket in the proof of Lemma 3: $D\lambda\Psi=-C^{-1}X^\dagger\Psi$,
  the vanishing on $\Omega_+$, the derivative of $\Psi$ as a bilinear with $\mathcal XD$, and
  the row (9a) with its trace.
  They are tested on an exterior algebra with eight generators and random quaternionic
  projections. The row (9a) is tested at index zero with a letter of charge $-1$ at $o$.
* The readings (11): the slope and the chirality of the free overlap symbol, the force
  against $\sum_\mu\nabla_\mu F_{\mu\nu}$ on potentials of degree two with SU(2) matrices,
  the rank three of $O_1,O_2,O_3$ and the relation $\mathcal E_1=O_1+O_3$ modulo Bianchi.
* The vector $\hat u=(x_1,x_2)-v$ in (14), by summing a stencil with a slowly varying profile.
* The expansion (13)–(17) in a linear model with random maps that obey the stated bounds.
  The vector $k$ exists and the error decays with the rate (12). If a field of dimension
  $7/2$ is allowed in the channel, the error grows.

It does not test Theorem 1, Theorem 2 with its children and displacements, the bound (10), the
factor $g^2/4$ relative to the force, the sign of the $F\nabla X$ part of $O_2$, an estimate
of the packets, a limit, or an interacting integral. The force is tested to first order
only, so an error in a transport there would not be seen. Of 34 deliberate changes to the
checker 31 make it fail. The other three do not change a tested statement.

## 8. Review

A separate agent of the same model family as the author read this note against its cited
sources, with the task of finding errors. It is an AI review and it shares blind spots with
the author. With its own programs it recomputed the multiplicities, the relation
$\mathcal E_1=O_1+O_3$, the identities on the ket with the ordered second equation, the
alias sums behind (3) in a Gaussian model, and the recursion (13)–(17) in a linear model.
The algebra of (6), (8) and (14)–(17) and the sign of the force were checked by hand.

It found no blocking error, two gaps and several smaller points. The first version bounded
only the coefficient of the contacts in (10), which does not suffice. The proof above
follows its suggestion. The first version also claimed (12) for thermal spin, where the
count of fields fails. This is withdrawn. The buffer in Theorem 4, the trace in (9a), the
sign convention of (9), the placements, the statement on the defect and most exclusions in
§6 were added after its report. A second reading of the repaired parts found both gaps closed and required the
present wording of the far sites, of the charge $+1$ part of the defect and of this section.
It also found that the test of (9a) ran at a nonzero index, where one error was not seen.
The test was moved to index zero. The agent did not read the November sources. It read the
proofs in the linear, inherited, insertions, inverse, words and startup notes, and parts of
the regions, connected, birth, rotation, buffer and mixed notes, but did not re-derive them.
It did not judge a grade.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
