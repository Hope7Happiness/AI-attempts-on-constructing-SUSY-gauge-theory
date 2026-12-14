# Uniform local and square-summed bounds for the two massless overlap currents

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and E07. Human operator Li Botao. OpenAI Codex GPT-6 /root,
proof and exact checks. 14 December 2026, Los Angeles.
Input main **1a0a748d3c970f62291a0e917bde8c9b18f16e15**.
The [rational probe and position average](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7698264315)
were proposed by Li Botao and ChatGPT GPT-6.2. We check
them in §5. A fourth moment for a single clover permits
a fixed endpoint throughout §§1–4.

## 1. Current estimates

Use [the full currents (1)–(5), (12)–(19)](../joint65_20261211/overlap_current_hierarchy_dec12_second.md)
**8cc959ebc71872fcc55fdd74da7bb434ae5a2b4a**
and [their site rows (11), (14)–(16)](../joint65_20261211/overlap_gauge_rows_dec12_followup.md)
**2277cc396713cb102fe5996a32d5200752d9bfaa**.
Keep the thermal adjoint half overlap $D$, positive Majorana
exponent, smooth collar, periodic gauge and spatial spin,
antiperiodic time spin, $N=32\cdot3^i$, $V=N^4$,
$\beta/\log N$ in a fixed compact positive interval and
$g^2\beta=4$. The sea is always massless. Write
$\mathbb E_0$ for its expectation. For unit or smaller
deterministic spinors at each fine site keep the random
rows $F_i(x),F_j(y)$ of the full currents divided by $g$,
all six planes and all four leaves.

With charge $C$, a field-dependent matrix $B$ on all
fine spin-color slots and site blocks $B(x,y)$, put

$$
 b_B(x,y)=\mathbb E_0
             |F_i(x)B(x,y) C^{-1} F_j(y)^T| .
$$

The same majorants hold for any additional gauge
spectator of modulus at most one. By currents §4
a singular field on the untwisted collar has at least
four kernel slots, so the undivided two-source
coefficient vanishes there. The complete normalized
pair is therefore bounded by $b_1(x,y)+b_A(x,y)$,
where $A=D^{-1}-1$ on the invertible locus. The
original contact obeys $b_1(x,y)\le C_1\mathbf1_{x=y}$.
Higher saturated coefficients are unaffected by this
two-source identity.

Write $D_m=D+m(1-D)$ and use
[the physical quartet law §1](overlap_threshold_erasure_dec13.md)
**8cbc9b166efa367fa3b6457ab8f4e26425ef2850**.
For $v_l$ the squared singular value of $D$ once per
quartet, $p_0,p_2$ the constant and quadratic mass
coefficients of $\operatorname{Pf}(CD_m)$, set
$P_k=\int p_k\,d\mu_\beta$ with the original gauge
weight. Thus $P_0=Z_0$. In the one-mark law $\pi_1$
the field and mark $l$ have joint density
$(1-v_l)\prod_{r\ne l}v_r/P_2$ against $d\mu_\beta$
and counting on quartets. Put

$$
 R_1=\frac{P_2}{VP_0},\qquad
 S_N=R_1\Pr_{\pi_1}(0<v_l\le 1/\beta),\qquad
 u_0=\sqrt{\log\beta/\beta},\qquad q=\frac{\log\beta}{\sqrt\beta}.
$$

The strict lower end in $S_N$ is essential. For the
massless free thermal $D_{\rm f}$ take the same
comparison as [massless exterior §1](overlap_massless_exterior_dec13.md)
**7ea31675f758fb8adeeb19253ff631513f9a35c9**,
after removing its identity contact,

$$
                 A'=F(D_{\rm f}^{-1}-1)F^\dagger .
$$

Here $F$ is the real site color map from copies of
the free space with $FF^\dagger=1$, distinct from the
current rows. With $d(x,y)$ the periodic graph distance,
we obtain

$$
 \boxed{\begin{aligned}
 b_{A'}(x,y)&\le C_1(1+d(x,y))^{-3},\\
 \sup_x\left(\sum_{y\ {\rm sites}} b_{A-A'}(x,y)^2\right)^{1/2}
               &\le C_1(q+\sqrt{S_N}),\\
 \sup_{x,y} b_{A-A'}(x,y)&\le C_1(q+\beta^{-1/440}\sqrt{S_N}).
 \end{aligned}}                                                       \tag{1}
$$

The square sum holds at either endpoint. In particular
bounded $S_N$ suffices for uniform decay of the full
pair whenever $d(x,y)\to\infty$ and for a uniform
square sum even including contacts. The last line only
requires $S_N=o(\beta^{1/220})$ for vanishing error.
These are lattice current estimates with the original
$1/g$ factors. The physical spacetime test still costs
$N^{-1/2}$ at every site of each summed current.

## 2. The clover fourth moment and an endpoint estimate

Let $X=\beta|1-U_f|^2$ in the fundamental quaternion
norm at a single plaquette $f$. For every such face,

$$
          \mathbb E_0[X\mathbf1_{X\ge t}]
            \le C_1[e^{-c t}+\beta^{-221/220}],\qquad t\ge0 .       \tag{2}
$$

Indeed the pure gauge log moment in
[rectangle moments §1](overlap_rectangle_moments_dec13.md)
**f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8**
for sides one gives
$\log\mathbb E_{\rm g}\exp(c_0\sum_x X_x\mathbf1_{X_x\ge t})
\le C_1 N^3(1+\log\beta)+C_1 V e^{-ct}$,
summing all translates of that face. In
[coefficient laws (3)](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**
the squared density of the vacuum relative to pure gauge
has integral at most $\exp(C_1 V\beta^{-221/220})$.
Use Cauchy–Schwarz with half the exponent, then Jensen
and translation invariance to obtain (2), since
$(1+\log\beta)/N\le\beta^{-221/220}$ eventually.
This use is in expectation at a single threshold.

As $X\le4\beta$, integration of (2) from $t$ to $4\beta$
and addition of $t$ times (2) give
$\mathbb E_0[X^2\mathbf1_{X\ge t}]
\le C_1(e^{-c' t}+\beta^{-1/220})$ for $0\le t\le4\beta$.
The same bound above $4\beta$ is automatic. By the
pointwise four-leaf quaternion inequality before site
rows (14), each squared row norm is at most a fixed
constant times the sum of the 24 such $X$ at that site.
Use their maximum and the finite union. For
$Y_i(x)=\|F_i(x)\|^2$ and likewise on the other row,

$$
             \mathbb E_0[Y_i(x)^2\mathbf1_{Y_i(x)\ge t}]
                        \le C_1(e^{-c' t}+\beta^{-1/220}) .         \tag{3}
$$

In particular all fourth moments are bounded, with
no independence requirement on the two endpoints.

Suppose the law of the block norms of $B$ is invariant
under simultaneous translation of the two coordinates.
The charge inverse is unitary. Cauchy–Schwarz applied
first to the two current norms together, using (3) at
zero and then summing the squares over the other end, gives

$$
 \boxed{\displaystyle
 \sup_x\sum_{y\ {\rm sites}} b_B(x,y)^2
                    \le \frac{C_1}V\mathbb E_0\|B\|_{\rm HS}^2 .}    \tag{4}
$$

Here the Hilbert–Schmidt norm is the square root of
the sum of squared moduli of all entries. Indeed each
squared left summand is bounded by
$\mathbb E_0[Y_i(x)Y_j(y)]\,\mathbb E_0\|B(x,y)\|_{\rm HS}^2$.
Only the second expectation is translated. This proves
the other orientation as well. The helicity and color
entries of the current are never averaged before the
product.

All comparisons below using $F$ have this covariance.
The [binary averages §1](overlap_binary_averages_dec13.md)
**2eb90057cda719ce3a56a4de5e4dcc1f8ca44e1f**
are built from translated paths. In
[color resolution §§2–3](overlap_color_resolution_dec13.md)
**9e1b00a10c0d3b3d6d1eb0931b0969a01174264d**
the row normalization commutes with translation,
the undetermined rows are multiplied by zero and
the starting rows are in copies labeled by sites.
Thus translations permute copies simultaneously
on both sides, which leaves the free operator on
copies unchanged. The signed spin translation is
the same for each copy and for the physical space.
All spectral functions of the physical matrix transform
by that signed translation as well.

## 3. The precise contribution of the smallest positive singular values

For spin chirality $\mathrm{chir}$ the November
[Wilson frame, lines 21–51](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L51)
**db71bd3e8cf38dc64154e75552717e434acbc64d**
uses the signed shifts $T_\mu$ and Clifford matrices $\gamma_\mu$ in

$$
 H_0=-1+\sum_{\substack{\mu=1,\ldots,4\\{\rm directions}}}
 \left[1-\frac{T_\mu+T_\mu^\dagger}2+
                 \gamma_\mu\frac{T_\mu-T_\mu^\dagger}2\right].
$$

By [polar square, adjoint and overlap, lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
**87963f7dd352d0ef4ef29b075298251b2d95ad86**
the sign of the Hermitian $\mathrm{chir}\,H_0$ is a
self-adjoint involution on the original collar. Thus
$2D-1=\mathrm{chir}\,\operatorname{sign}(\mathrm{chir}\,H_0)$ is unitary,

$$
 D+D^\dagger=2D^\dagger D=2DD^\dagger,\quad
 (\mathrm{chir}\,D)^2=D^\dagger D,\quad
 A^\dagger A=(D^\dagger D)^{-1}-1 .
$$

Write $\Pi_t$ for the projection onto $|D|=(D^\dagger D)^{1/2}\le t$,
$\tau=\beta^{-1/2}$ and $\Pi=\Pi_\tau$. We have

$$
 \begin{aligned}
 V^{-1}\mathbb E_0\|(1-\Pi)A-A'\|_{\rm HS}^2&\le C_1 q^2,\\
 V^{-1}\mathbb E_0\|\Pi A\|_{\rm HS}^2&=4 S_N .
 \end{aligned}                                                       \tag{5}
$$

Indeed [all ranks (1), (5) and §4](overlap_all_rank_inverse_dec13.md)
**225d9ac643890565229223ee7e157bb6db3b8901**
apply with the Hermitian operator $\mathrm{chir}\,D$.
Right multiply the two comparisons there by $F^\dagger\mathrm{chir}$,
a contraction. As $F$ commutes with chirality across
the two spaces, the sum of the two costs gives

$$
 V^{-1}\mathbb E_0
 \|(1-\Pi_{u_0})D^{-1}-F D_{\rm f}^{-1}F^\dagger\|_{\rm HS}^2
          \le C_1 u_0^2\log(2/u_0).
$$

The complementary event costs at most
$C_1(N^2+u_0^{-2})\exp(-V\beta^{-1-1/440})$ by the
thermal free gap and the restriction on the left inverse.
Likewise $\mathbb E_0\operatorname{Tr}\Pi_{u_0}\le C_1 V u_0^4$
by the count in the same proof. Restoring the two
subtracted identities changes the difference by
$\Pi_{u_0}$. Reinstating $\tau<|D|\le u_0$ next costs at most

$$
  \frac{\mathbb E_0\operatorname{Tr}\Pi_{u_0}}{V\tau^2}
                  \le C_1 u_0^4/\tau^2=C_1 q^2
$$

in normalized squared norm. This proves the first line.

On invertible fields the trace on the second line before
division and integration is

$$
                 4\sum_{\substack{l\ {\rm quartets}\\0<v_l\le1/\beta}}
                                   \frac{1-v_l}{v_l}.
$$

Multiplication by $p_0$ produces exactly the undivided
one-mark weight on every indicated quartet. At a singular
field each strictly positive mark still leaves a zero
factor in the product over the other quartets. The
second line follows, without any extension of the
inverse to singular fields. The reverse triangle
inequality in the joint square norm now gives

$$
 \boxed{\displaystyle
   \left|\left(\frac{\mathbb E_0\|A-A'\|_{\rm HS}^2}V\right)^{1/2}
                          -2\sqrt{S_N}\right|\le C_1 q.}             \tag{6}
$$

Consequently this normalized mean square tends to zero
if and only if $S_N\to0$. Equivalently, for the free odds
$\alpha_N=p_{2,{\rm f}}/(V p_{0,{\rm f}})$, threshold
erasure (1) at $j=0,k=1,h=\tau$ gives

$$
 \left|S_N-R_1[1-\Pr_{\pi_1}(v_l=0)]+\alpha_N\right|\le C_1 q^2.      \tag{7}
$$

Indeed $R_1\Pr_{\pi_1}(v_l>1/\beta)/\alpha_N$ lies between
$e^{-C_1 q^2}$ and $e^{C_1 q^2}$ and $\alpha_N$ is bounded.
The marked exact zero is distinct even when taking this limit.

## 4. The two fixed sites

By [the block proof §2](overlap_blocked_propagator_dec14.md)
**40d77329acb863991456d35dea7ec7704b1ca9d6**
the thermal free inverse has kernel norm at most
$C_1(1+d)^{-3}$. This holds on the direct sum of copies,
and each site compression has norm one. Removing the
identity preserves the bound with an enlarged constant.
Equation (3) bounds the expected product of the row norms.
This proves the first line of (1) and also the stated
contact bound. The squared decay is summable since the
number of sites at distance $r$ is bounded by $C_1(1+r)^3$.
Apply (4) to (6) for the second line of (1), or to the
first line of (5) for just the error above $\tau$.

It remains to estimate the matrix on the range of $\Pi$.
Since $\Pi A=\Pi(\Pi A)$, the Hilbert–Schmidt norm of
the block row of the left projection at $x$ is
$\sqrt{\operatorname{tr}\Pi(x,x)}$, with lowercase
trace over its twelve slots. Cauchy–Schwarz gives

$$
 \begin{aligned}
 b_{\Pi A}(x,y)^2
 &\le \mathbb E_0[Y_i(x)Y_j(y)\operatorname{tr}\Pi(x,x)]\,
           \mathbb E_0\|(\Pi A)(\cdot,y)\|_{\rm HS}^2,\\
 \mathbb E_0\|(\Pi A)(\cdot,y)\|_{\rm HS}^2&=4 S_N .
 \end{aligned}                                                       \tag{8}
$$

The second equality follows by translation and (5).
Use $2Y_iY_j\le Y_i^2+Y_j^2$. For either squared norm
$Y$ of a row, at either site, split at $T=K\log\beta$.
Since $0\le\operatorname{tr}\Pi(x,x)\le12$, (3) and
translation give

$$
 \begin{aligned}
 \mathbb E_0[Y^2\operatorname{tr}\Pi(x,x)]
 &\le T^2 V^{-1}\mathbb E_0\operatorname{Tr}\Pi
             +12\mathbb E_0[Y^2\mathbf1_{Y\ge T}]\\
 &\le C_1[(\log\beta)^2 u_0^4+\beta^{-1/220}]
 \le C_1'\beta^{-1/220}
 \end{aligned}
$$

for $K$ fixed sufficiently large. Taking the root in
(8) proves the last line of (1). The estimate does not
require a factorization of the clover and the low projector.

## 5. A rational probe in the massless law

Use $0<m\le1/2$ solely as a probe. With $B_m=D_m^\dagger D_m$
the circle identities give $B_m=D^\dagger D+m^2(1-D^\dagger D)$,
$D_m^{-1}=D_m^\dagger B_m^{-1}$ and
$(1-D)D^\dagger=(D^\dagger-D)/2$. Thus on the whole space

$$
 A_m=(1-D)D^\dagger B_m^{-1}
       =\frac{D_m^{-1}-(D_m^{-1})^\dagger}{2(1-m)} .
$$

On the invertible locus $A_m=A D^\dagger D B_m^{-1}$ and
$A-A_m=A m^2(1-D^\dagger D)B_m^{-1}$. Hence for
$d_l=v_l/[v_l+m^2(1-v_l)]$,

$$
 \begin{aligned}
 \|A_m\|_{\rm HS}^2
     &=4\sum_{l\ {\rm quartets}}\frac{1-v_l}{v_l}d_l^2
                                        \le\operatorname{Tr} B_m^{-1},\\
 \|A-A_m\|_{\rm HS}^2
     &=4\sum_{l\ {\rm quartets}}\frac{1-v_l}{v_l}(1-d_l)^2.
 \end{aligned}
$$

The inequality uses $v_l(1-v_l)\le v_l+m^2(1-v_l)$.
Repeating the undivided multiplication in §3 gives

$$
 \boxed{\begin{aligned}
 \frac{\mathbb E_0\|A_m\|_{\rm HS}^2}{4V}
       &= R_1\mathbb E_{\pi_1}d_l^2,\\
 \frac{\mathbb E_0\|A-A_m\|_{\rm HS}^2}{4V}
       &= R_1[\mathbb E_{\pi_1}(1-d_l)^2-\Pr_{\pi_1}(v_l=0)] .
 \end{aligned}}                                                       \tag{9}
$$

At one zero quartet only its mark can contribute,
$d_l=0$, with $(1-d_l)^2=1$. At two or more zeros every
one-mark weight vanishes. This proves the subtraction
in (9) with the same $P_0$ in both lines. The complete
current coefficient uses the original negative covariance
$-(1+A)C^{-1}$ for the positive exponent, retaining the
identity contact, $A_m$ and $A-A_m$ in that order.

### 5.1. Full position average

Let $E$ be the full plaquette deficit, $V_c=V/81$ and
$H=C+11000+6\log\beta/V_c$ with the pressure constant
$C$ of current hierarchy (1), enlarged there to cover
$\beta/2$. Take $\beta\ge2\cdot960^2$. For any matrix $B$
the block Cauchy–Schwarz inequality gives, on every field,

$$
 \begin{aligned}
 &\sum_{x,y\ {\rm sites}}|F_i(x) B(x,y) C^{-1} F_j(y)^T|\\
 &\quad\le\|B\|_{\rm HS}
     \left(\sum_{x\ {\rm sites}}\|F_i(x)\|^2
                 \sum_{y\ {\rm sites}}\|F_j(y)\|^2\right)^{1/2}
       \le(48 E/g^2)\|B\|_{\rm HS}.
 \end{aligned}
$$

Use hierarchy (5) for the two full lists, then (3)
there for $(\mathbb E_0 E^2)^{1/2}\le2(HV_c+2)/\beta$.
Since $g^2\beta=4$, we obtain exactly

$$
 \boxed{\displaystyle
 \frac1{V^2}\sum_{x,y\ {\rm sites}} b_B(x,y)
 \le\frac{24(H/81+2/V)}V(\mathbb E_0\|B\|_{\rm HS}^2)^{1/2}.}       \tag{10}
$$

For the contact alone, sum the diagonal products of
row norms and use the first moment $2HV_c/\beta$ as
an upper bound for $\mathbb E_0 E$. This gives at most
$24H/(81V)$ on the left.

For comparison with [two-sided counts (1), (3) and §3](overlap_two_sided_counts_dec13.md)
**0eeb6135d6be34c96628ee3cb760d2d26f2ae571**
let $K_m$ denote its free inverse of the Hermitian matrix
geometrically transported with the long cutoff. Write

$$
         \widetilde A_m=\frac{K_m\mathrm{chir}
                  -(K_m\mathrm{chir})^\dagger}{2(1-m)}.
$$

The free count through singular value $t$ is at most
$C_1 V t^4$ at zero and hence at positive mass.
Summing $C_1 t^2$ over dyadic bands up to one bounds
the free inverse-square trace per volume. Two-sided
counts (1) then gives

$$
 V^{-1}\mathbb E_0\|A_m\|_{\rm HS}^2
 \le C_1[1+(\log\beta)^3/\beta+q^4/m^2].
$$

Choose $m=q^{3/2}$ for large $N$. The squared error
per volume in (3) there is at most
$C_1[q+q^2(1+|\log q|)]$ on the good event. Right
multiplication by chirality and taking the anti-Hermitian
part do not increase this norm, and $1/(1-m)\le2$.
Off that event $\|D_m^{-1}\|\le 1/m$, and
$\|K_m\|_{\rm HS}^2\le C_1 V$ by the scalar cutoff and
[geometric transport §2](../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md)
**fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497**. Each path
transport is unitary, so their convex average has norm
at most one. Thus the exceptional cost is at most
$C_1(1+q^{-3})e^{-Vq^2/3}$. Consequently

$$
 \begin{aligned}
 V^{-1}\mathbb E_0\|A_m-\widetilde A_m\|_{\rm HS}^2
             &\le C_1 q,\\
 V^{-2}\sum_{x,y\ {\rm sites}} b_{A_m-\widetilde A_m}(x,y)
             &\le C_1\sqrt{q/V},\\
 V^{-2}\sum_{x,y\ {\rm sites}} b_{A-\widetilde A_m}(x,y)
 &\le\frac{C_1}{\sqrt V}
       \left[\sqrt q+\sqrt{R_1[\mathbb E_{\pi_1}(1-d_l)^2
                                      -\Pr_{\pi_1}(v_l=0)]}\right].
 \end{aligned}                                                       \tag{11}
$$

The last two lines use (9)–(10). The same average of
$b_{A_m}$ is at most $C_1/\sqrt V$. This proves the
proposed comparison.

### 5.2. Probe at the threshold

Using $A'$ instead permits the following bounds with
$m=\tau$. In (12) take any fixed integer $k\ge1$.

$$
 \boxed{\begin{aligned}
 V^{-1}\mathbb E_0\|A_m-A'\|_{\rm HS}^2&\le C_1 q^2,\\
 |R_1\mathbb E_{\pi_1}d_l^k-\alpha_N|
 +|R_1[\mathbb E_{\pi_1}(1-d_l)^k-\Pr_{\pi_1}(v_l=0)]-S_N|
                  &\le C_k q^2 .
 \end{aligned}}                                                      \tag{12}
$$

For the first estimate use the comparison in §3 at
$u_0$ before reinstating the intermediate band. On
$|D|\le u_0$ the probe costs at most $C_1/m$ in operator
norm, hence $C_1u_0^4/m^2=C_1 q^2$ after squaring and
taking normalized expectation. Above $u_0$ the scalar
difference is bounded by $m^2/|D|^3$. On the good
event a band $t<|D|\le2t$, $t=2^j u_0$ for integers
$j\ge0$ through one, therefore costs at most $C_1 m^4/t^2$
by the count. The sum is at most $C_1' m^4/u_0^2\le C_1' q^2$.
The same exponential failure as in §3 absorbs the
polynomial exceptional bound.

For the second estimate compare $d_l^k$ with
$\mathbf1_{v_l>m^2}$ and $(1-d_l)^k$ with
$\mathbf1_{v_l\le m^2}$. Both differences are exactly
zero on a forced zero mark. On $0<v_l\le u_0^2$, multiply
the absolute errors by $(1-v_l)/v_l$. Below or at $m^2$
they are bounded after multiplication by
$k(1-v_l)d_l/v_l\le k/m^2$. Above $m^2$ use $1/v_l\le1/m^2$.
The count again costs $C_k u_0^4/m^2$ per volume.
On $v_l>u_0^2$ the weighted errors are at most
$k m^2/v_l^2$, since $1-d_l^k\le k(1-d_l)$.
The same bands now cost at most $C_k m^2$ each,
summing to at most $C_k m^2\log(2/u_0)\le C_k' q^2$.
The exceptional field cost is again polynomial before
multiplication by its probability. Multiplication by
$p_0$ and (7) prove (12).

In particular (4), (10) and (12) yield

$$
 \sup_x\left(\sum_{y\ {\rm sites}} b_{A_m-A'}(x,y)^2\right)^{1/2}
 \le C_1 q,\qquad
 \frac1{V^2}\sum_{x,y\ {\rm sites}} b_{A_m-A'}(x,y)
                                      \le C_1 q/\sqrt V .            \tag{13}
$$

The first inequality also holds with $y$ fixed. These
unconditional estimates concern the rational part of
the *original* covariance. Neither the physical current
test at macroscopic separation nor an upper bound for
$S_N$ or higher saturated moments follows from them.

[Exact checks](check_overlap_local_current_dec14.py)
cover the circle and rational probe, forced-zero
subtraction, projection and endpoint inequalities,
the position constant, tails and the two spectral ranges.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
