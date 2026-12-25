# Local fields of dimension four: readings, one step and columns

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D03.2.2, D04.2 and D10.2.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 25 December 2026 UTC.
Input main **9b72af1a1ed5d32b17979a72bc2e566fa7ef23d9**. Use
[linear (1)–(4)](overlap_division_linear_dec24.md),
blob **46cb5a1bb46922831f48fca12c52cc5c390f9c41**,
[inverse (1)–(4)](overlap_division_inverse_dec24.md),
blob **f12ef0115a40495304f9fa842698258455c299b8**,
[tests (1)–(5)](overlap_division_tests_dec24.md),
blob **91e6fc7d795a6984db065e1c4855a78dffcd575b**,
[insertions §2](overlap_division_insertions_dec24.md),
blob **580320f6fd4bbbce6466c0472710532b7ed59b82**,
[ends (1)–(8)](overlap_occupied_ends_dec24.md),
blob **3c27ff60b3809220492baf75556549295d15ff1b**,
[bands (3)–(4)](overlap_occupied_bands_dec24.md),
blob **f7332454fb005e30cec2a97a8cb97eaced2631b5**,
[inherited §§1–4](overlap_occupied_inherited_dec24.md),
blob **69098102f891afa35f8f070a4ebdbe44ab4218f6**, and
[powers (1)–(3)](overlap_charged_powers_dec25.md),
blob **0becea78f48aaa7516c8513f9be4e1d338b00cfa**.

The renormalized local fields of the packets are the 24 currents $F\lambda$, of
dimension $7/2$, and the six bilinears $\lambda\lambda$, of dimension three. This
note prepares the fields of dimension four: products of two clovers, and bilinears
with one covariant derivative. It gives their local readings, one linear step, and
columns with bounds uniform in the depth. Products, limits and volume are in
[the products note](overlap_composite_products_dec25.md).

The new point is that dimension four is **marginal**. A field of dimension $7/2$ or
less, smeared with a fixed profile, gets smaller by a power of $L$ at each finer
level. One of dimension four does not. We show that its growth is below every power,
which is enough at each fixed degree.

The result is conditional on the packets cited and on their November inputs. It uses
one step at fixed unmarked parameters, so it holds for thermal spin and for spin
antiperiodic on all axes, as in
[the hierarchy note, item 3](overlap_antiperiodic_hierarchy_dec25.md). That item does not
list powers. Its §§1–2 use the flat lift and zero coarse momentum, and the character enters
only through signs on recorded paths, so they hold for both characters. No grade is changed
here.

## 1. The fields

At a site $o$ of level $s$ let $F_p(o)$ be the clover of the plane $p$ and $X_\alpha(o)$
the raw slot of insertions §2, with color contracted by a dot. Put
$$
 \nabla_\mu X_\beta(o)=\tfrac12\big(\operatorname{Ad}U_{o,o+\mu}X_\beta(o+\mu)
        -\operatorname{Ad}U_{o,o-\mu}X_\beta(o-\mu)\big).
$$
The new stencils are
$$
 G_{pq}(o)=t_s^{-2}F_p(o)\cdot F_q(o)\quad(p\le q),\qquad
 K_{\alpha\beta\mu}(o)=h^{-2}X_\alpha(o)\cdot\nabla_\mu X_\beta(o).       \tag{1}
$$
There are $21$ and $4\cdot4\cdot4=64$ of them. Let $V_4$ be the space of their $85$
coordinates. At levels below the bare one they carry the good indicator of their
paths, as in insertions §2. At the bare level they do not.

**Completeness.** Give the curvature dimension two, the gluino $3/2$, a covariant
derivative one. The gauge-invariant local polynomials of dimension at most four are
spanned by the identity, the six bilinears, the 24 currents, and $V_4$. Indeed a
single adjoint field has no invariant, which excludes $F$, $DF$ and $DDF$. Two have
one, the contraction $\delta_{ab}$. The words with two fields and dimension at most
four are $\lambda\lambda$, $F\lambda$, $FF$ and $\lambda D\lambda$. Three fields have
dimension at least $9/2$. The $24$ combinations
$K_{\alpha\beta\mu}-K_{\beta\alpha\mu}$ are half the backward lattice difference of the link
bilinear
$h^{-2}\big(X_\alpha(o)\cdot\operatorname{Ad}U\,X_\beta(o+\mu)-(\alpha\leftrightarrow\beta)\big)$,
because the slots anticommute. So they stand for $\partial_\mu(\lambda_\alpha\lambda_\beta)$. Their
renormalization uses $M^{(4)}$ and that of the bilinears uses $M^{(3)}$. We do **not** show
that the renormalized fields on these vectors are the derivatives of the renormalized
bilinears. The other $40$ are not derivatives. Derivatives of all fields are also
obtained by moving them to the profile. The list contains every component of the
supercurrent, of the symmetric tensors $FF$ and $\lambda\gamma D\lambda$ from which a
stress tensor is built, of $F\cdot F$ and $F\cdot\widetilde F$, and of the gluino
equation contracted with $\lambda$.

In physical units a field in $V_4$ with profile $f$ is $a_s^4\sum_of(a_so)$ times
$a_s^{-4}$ times a stencil. So no power of the spacing remains.

## 2. Readings

On the short regular entries of an even array $G$ at the root $o$ let $P_3$ be the
reading of insertions §2. The value of the scalar at identity is extracted as there.
Define two more.

* $P_{FF}G$. Let $A_B$ be the radial potential $(z-o)^\rho B_{\rho\mu}/2$ of a
  constant curvature $B$ of one color. The scalar coefficient of $G$ at
  $\exp(\epsilon t_sA_B)$ is $\epsilon^2\sum_{p\le q}v_{pq}B_pB_q+O(\epsilon^3)$. The
  reading is $(v_{pq})$.
* $P_\partial G$. Take the two-slot coefficient at identity, transported to $o$.
  Insert the zero-field band projection in each slot. Test one slot with a constant
  $\alpha$, the other with the linear function $(z-o)_\mu$ times a constant $\beta$.
  Include $h^2$. The reading is the array of these $64$ numbers.

Put $P_4=(P_{FF},P_\partial)$. A *linear test* below is always the band projection of
a linear function: $\Pi(z_\mu\beta)=z_\mu\Pi_0\beta+\Pi'_\mu\beta$, with $\Pi_0$ the
projection at zero momentum and $\Pi'_\mu$ its first moment, by (4) of bands.

**Lemma 1.** *(a) The scalar has zero gradient at identity, and its Hessian there
vanishes if one argument is a lattice gradient. So $P_{FF}$ exhausts it on potentials
that are constant or linear. (b) These readings are bounded, independently of $L$, $h$,
the depth and the period. (c) On the stencils, $P_3$ and $P_4$ of (1) are zero and the
identity, also for the raw stencils at the bare level.*

*Proof.* (a) The gradient is an invariant linear function of adjoint vectors, so it is
zero. Differentiate gauge invariance once more. The linear term of the gauge vector
multiplies the zero gradient, and its constant term is the lattice gradient. This is
the argument before (13.13) quoted in [local §2](overlap_division_local_dec24.md). A
linear potential is the sum of a gradient and the radial potential of its curl. The
color form is $\delta_{ab}$. (b) The anchored direction norm grows quadratically in
the distance and the slot norm contains the second moment of the farthest slot. The
band projection has bounded absolute second moments. (c) $F_p$ has zero value and
derivative $t_sB_p$ along $t_sA_B$, by insertions §1. In $K$ the constant test on the
second slot gives $\frac12(1-1)=0$ and the linear one $\frac12(1+1)=1$. If the linear
test is on the first slot it is evaluated at $o$ and gives zero. A raw slot $X$ is a
creation on plus spin and a removal on minus spin. The projected test in the
corresponding band has this chiral component $z_\mu\beta$ with no correction at first
order, since the diagonal blocks of $\Pi$ are even in the momentum. $\square$

## 3. The flat ends on linear tests

**Lemma 2.** *Let $K$ be the kernel of either flat open end of the fourth-power column.
On the cover the constant coarse test gives $L^{-3/2}$ times the constant fine test,
and the linear coarse test about $o'$ gives*
$$
   L^{-3/2}\cdot L^{-1}\,\Pi\big((u-Lo')_\mu\beta\big).                   \tag{2}
$$
*The second fine differences of $K$ satisfy linear (2) with $j=2$.*

*Proof.* The first statement is in linear §3. For the second differentiate the column
at coarse momentum $p$ at zero. By (2) of ends $t_l=O(|p|^4)$ for $l\ne0$, and
$X_l$ is bounded there. So only $l=0$ contributes. Take a hole end, $z=(z_+,z_-)$ in
the coarse band. By (5) of ends the principal entry is $t_0(z_+,X_0z_+)$, and
$z_+=X'^{-1}z_-$. By (1) of ends
$$
 t_0X_0X'^{-1}z_-=\overline{t_0}^{\,-1}
      \Big(1+\sum_{l\ne0}\frac{|t_l|^2}{|t_0|^2}X_lX_0^{-1}\Big)^{-1}z_-
      =\overline{t_0}^{\,-1}(1+O(|p|^{8}))z_- .
$$
In centered cells $\overline{t_0}^{\,-1}=\sqrt L\,(1+O(|p|^2))$. So the minus component
has no first-order term. The vector lies in the fine band at momentum $p/L$, which
determines the plus component. This is $\sqrt L$ times the band projection at $p/L$
of the constant $z_-$, to first order. The cell transform gives $L^{-2}$. The
derivative in $p$ of a plane wave at $p/L$ is $L^{-1}$ times the linear function. The
particle end is the same on the complementary graph. The second differences follow
from (7) of ends: a second difference costs $C(1+|l|)^2/L^2$ on the alias $l$, and the
sum with four powers of the box converges. It is noted after (8) there. $\square$

## 4. One step on dimension four

Let $T_s$, $u_s$ and the norm at one prescribed mark be as in linear §1. Write
$o'$ for the output root, $\delta=o-Lo'$ for the displacement of the input root from
the center of the block, and $t=t_{s+1}$, $t'=t_s$. For $v\in V_3$ let $\delta\wedge v$ be the array in
$V_4$ whose $\partial$-coordinate at $(\alpha\beta\mu)$ is $\delta_\mu v_{\alpha\beta}$.

**Theorem 1.** *For even $G$ and each fixed output exponent $A$,*
$$
 \boxed{\begin{aligned}
 \|T_sG\|_A+|u_s(G)|&\le C_AL^{-4}\|G\| &&(P_3G=0),\\
 \|T_sG\|_A+|u_s(G)|&\le C_AL^{-5}\|G\| &&(P_3G=0,\ P_4G=0),\\
 \|P_3T_sG-L^{-3}P_3G\|&\le C_AL^{-5}\|G\|,\\
 \|P_4T_sG-L^{-4}(H_4P_4G+\delta\wedge P_3G)\|&\le C_AL^{-5}\|G\|,
 \end{aligned}}                                                        \tag{3}
$$
*with $H_4=(t'/t)^2$ on $V_{FF}$ and $1$ on $V_\partial$. The constant is fixed before
$L,h$. The first, third and fourth lines hold also for the raw stencils (1) at the first
step, with their coordinates as reading and zero as $P_3$.*

*Proof.* The first line is linear (1). The reduction in linear §2 is unchanged. All terms
other than one regular principal occurrence cost at most $L^{-10}\|G\|$. In the
principal one, four or more slots cost $C_AL^{-6}$, a contracted pair $C_AL^{-8}$, and
a long input $C_AL^{-6}$. It remains to go through the short terms with zero or two
slots, after the alignment on one ball of linear §§2–3. Linear §4 splits each
argument of the coefficient into a constant, a linear and a remaining part, of sizes
$C/L$, $C/L^2$, $C/L^3$. At identity a constant or curl-free linear argument gives zero
up to $C_L(1+b)^Ct$.

*Scalars.* The value and the gradient vanish. In the Hessian at identity each argument
is a linear part with curl, or a remainder. Two linear parts give the form of $P_{FF}$,
applied to the curls $L^{-2}(t'/t)B$. One remainder gives at most
$CL^{-5}$. Three arguments at identity give at most $CL^{-6}$. If no derivative at
identity is left, six arguments cost $CL^{-6}$. So the scalar costs $C_AL^{-5}$
when $P_{FF}G=0$. In general its reading is $L^{-4}(t'/t)^2P_{FF}G$ up to this error.

*Two slots.* The terms with a link derivative cost $L^{-3}\cdot CL^{-2}$. The value at
flat links is a numerical tensor. Expand the product of the two end kernels at the
fine positions about $o$ to first order. With $D$ the largest displacement from $o$,
the remainder in the outgoing weighted sum is at most
$$
                 C\,L^{-3-2}(1+D)^2 .                                   \tag{4}
$$
For $D\le L$ use linear (2) with $j=1$ on both rows or $j=2$ on one. For $D>L$ use the
separate bounds, at cost $CL^{-3}(1+D/L)^2$. The second moment is in the norm. The
constant term is paired with $P_3G$ and the two linear terms with $P_\partial G$. A linear
term may have the chirality that its band does not contain at zero momentum. Then
$\Pi(z_\mu\beta')=\Pi'_\mu\beta'$ is a constant test, and it is paired with $P_3G$. All of
them vanish if these readings do. This is the argument by which inherited §§3–4 gains one
power beyond the count of children for the unmarked interaction. There the
value and first derivatives of the short two-slot sum vanish. This proves the
second line of (3).

*The readings.* Subtract from $G$ the compact stencils with the coordinates $P_3G$ and
$P_4G$. By the second line the rest costs $C_AL^{-5}\|G\|$. On the stencils use
Lemma 2. A constant output test reads constants, with $L^{-3}$. A linear output test
about $o'$ is, up to the factor $L^{-3-1}$, the linear test about $o$ plus $\delta_\mu$
times the constant one. The curl was treated above. The raw stencils at the first
step are treated as in insertions §2 and linear §1. The part of $G_{pq}$ outside the
good set is now bounded by $C/t_N^2$, and the gain $e^{-cS_{x_N}^2}$ of its flag
pays this. The regular part of a raw stencil has $P_3=0$, so its image costs $C_AL^{-4}$ by
the argument for the first line. $\square$

Lines three and four show the exact leading action. In particular $\lambda\lambda$ is
not produced from dimension four with a coefficient of order $L^{-4}$. A term of order
$L^{-5}$ in the reading $P_3$ is allowed. It would grow at the following steps, and
§6 removes it.

## 5. Tests in several positions

A product of $k$ fields is read on a function $\Phi(y_1,\dots,y_k)$ of all positions. We
use $\nu=9/10$, $\rho_s=L^{-\nu s}$ of tests §1 and the norm
$$
 \|\Phi\|_s=\max_{m}\ \sup\ \rho_s^m\sum_{(i_1\mu_1),\dots,(i_m\mu_m)}
   \big|\partial_{i_1\mu_1}\cdots\partial_{i_m\mu_m}\Phi\big| ,             \tag{5}
$$
where each position $i$ occurs at most five times. The supremum is over positions in the
box hull of the descendants of the support of the entry, on its short lift with the given
spin signs. It is over all positions if there is no short lift. So it does not decrease when
a support is enlarged. An entry with label set $I$, $|I|=k$, is a linear
function of $\Phi$ and its first derivatives at the microscopic descendants of its
support. Its cost is the supremum over $\|\Phi\|_s\le1$.

**Lemma 3.** *(a) The product of two entries with disjoint label sets costs at most the
product of their costs. (b) The restriction $\Phi^\Delta(y)=\Phi(y,\dots,y)$ does not
increase the norm, and neither does
$\sum_{i\mu}\sigma_{i\mu}\rho_s(\partial_{i\mu}\Phi)^\Delta$ with $|\sigma_{i\mu}|\le1$,
where at most four derivatives of the latter are taken.
(c) If $\|f_i\|_{C^5}\le1$ in physical units, $\|\prod f_i\|_s\le C_k$ for all $s\ge0$.*

*Proof.* (a) Let $\phi(y_2)$ be the first entry applied to $\Phi(\cdot,y_2)$. For signs
$\sigma$ of the derivatives in $y_2$,
$\sum\sigma_J\rho_s^{|J|}\partial_J\phi$ is the first entry applied to
$\sum\sigma_J\rho_s^{|J|}\partial_J\Phi(\cdot,y_2)$. The norm of this function is at most
$\|\Phi\|_s$, since (5) sums over all sequences. (b) The derivative of $\Phi^\Delta$ is
$\sum_i\partial_{i\mu}\Phi$. (c) There are at most $(4k)^m$ sequences. $\square$

There is no factor of $k$ in (a) and (b). This matters since $L$ is fixed before $k$.

For a root at $z$ let $\ell_{i\mu}(y)=(y_i-z)_\mu/\rho_s$. On a support of cover $n$ its
norm is at most $C(1+n)$, by tests (1). Let
$$
  \mathcal P G=\big(P_3G(1),\ P_4G(1),\ P_3G(\ell_{i\mu})_{i\in I,\mu}\big)
$$
for even $G$, and $\mathcal PG=P_{7/2}G(1)$ for odd $G$.

**Lemma 4.** *If $\mathcal PG=0$ at one input root, then*
$$
 \|T_sG\|_{A,s}+|u_s(G)|_s\le C_A\|G\|_{2,s+1}\cdot
    \begin{cases}L^{-3-2\nu}=L^{-24/5},&G\text{ even},\\
                 L^{-7/2-\nu}=L^{-22/5},&G\text{ odd},\end{cases}          \tag{6}
$$
*with $C_A$ independent of $k$.*

*Proof.* Let $\|\Phi\|_s\le1$. Expand at the input root,
$\Phi=\Phi(z)+\sum_{i\mu}d_{i\mu}\ell_{i\mu}+\Phi_2$, with $\ell$ at level $s+1$ and
$d_{i\mu}=\rho_{s+1}\partial_{i\mu}\Phi(z)$. By (5) $\sum|d_{i\mu}|\le L^{-\nu}$. By tests (1)
$\|\Phi_2\|_{s+1}\le C(1+n)^2L^{-2\nu}$ on a support of cover $n$. For derivatives of order
$m\ge2$ this uses $\rho_{s+1}^m\le L^{-2\nu}\rho_s^m$. The spare input exponent pays
$(1+n)^2$. For even $G$ the three parts cost $L^{-5}$ by the second line of (3),
$L^{-\nu}L^{-4}$ by the first, and $L^{-2\nu}L^{-3}$ by linear (1). For odd $G$ they cost
$L^{-9/2}$, $L^{-\nu-7/2}$ and less.

The norm has the supremum over $\Phi$ inside the sum over output entries. In tests §2 there
is one numerical array, and this makes no difference. Here the linear part has $4k$ of
them, so we estimate entry by entry. Let $R_{e,x}$ be the outgoing row of linear §3 from the
fine positions $x$ to the output entry $e$, and $R_{e,o}$ its value with all positions at
$o$. The reading of $\sum d_{i\mu}\ell_{i\mu}$ is zero by linearity. So the part with two
open slots is at most
$$
 \sum_e\sum_x|R_{e,x}-R_{e,o}|\ \sup_\Phi\Big|G_x\Big(\sum_{i\mu}d_{i\mu}\ell_{i\mu}\Big)\Big|
     \le C_AL^{-4-\nu}\|G\| .
$$
The first factor does not depend on $(i,\mu)$, and there is no factor $k$. The scalars need
no cancellation between entries in this part. Long and exceptional inputs are not expanded.
Long ones cost $C_AL^{-6}$ and exceptional ones $L^{-10}$ by linear §2, with
$\|\Phi\|_{s+1}\le\|\Phi\|_s$. $\square$

## 6. Columns

Let $D^{(3)}_s$ and $D^{(7/2)}_s$ be the lifts (4) of tests, for a single profile, with
their matrices $M^{(3)}_s$, $M^{(7/2)}_s$ of inverse (1). They are bounded on Lipschitz
profiles, so on (5). Put $D_N^{(4),o}(f)=U_N^of(a_No)$ with the raw stencils (1).

**Theorem 2.** *There are unique arrays and matrices for $s<N$ with*
$$
 \boxed{\displaystyle
  L^{-4}\sum_{u\ \mathrm{children\ of}\ o}T_sD^{(4),u}_{s+1}(f)
    =D_s^{(4),o}(f)M_s^{(4)}+D_s^{(3),o}(f)\beta_s
         +\sum_\mu D_s^{(3),o}(\rho_s\partial_\mu f)\beta'_{s,\mu}}        \tag{7}
$$
*and $P_3D_s^{(4)}(1)=0$, $P_4D_s^{(4)}(1)=1$, $P_3D_s^{(4)}(\ell_\mu)=0$. They satisfy,
uniformly in $s$, $N$ and the period,*
$$
 \|D_s^{(4)}\|_{A,s}\le K_A,\qquad
 \|L^4M_s^{(4)}-H_4\|\le C_A/L,\qquad
 \|\beta_s\|+\|\beta'_s\|\le C_AL^{-5}.                                  \tag{8}
$$
*Moreover $L^4M_s^{(4)}\to1$ as $s\to\infty$, uniformly in $N$ and the period. So for each
$\varepsilon>0$ there is $A_\varepsilon$ with*
$$
 \big\|(M^{(4)}_{t-1})^{-1}\cdots(M^{(4)}_s)^{-1}\big\|
      \le A_\varepsilon L^{(4+\varepsilon)(t-s)},\qquad s\le t\le N.       \tag{9}
$$

*Proof.* Let $B(f)$ be the left side of (7). The three conditions read
$$
 \beta=P_3B(1),\qquad M=P_4B(1)-P_4D^{(3)}_s(1)\beta,\qquad
 \beta'_\mu=P_3B(\ell_\mu)-P_3D_s^{(3)}(\ell_\mu)\beta ,
$$
since $P_3D^{(3)}_s(1)=1$ and $\rho_s\partial_\nu\ell_\mu=\delta_{\nu\mu}$. So (7)
determines $D_s^{(4)}$ if $M$ is invertible. At level $N$ the three conditions hold by
Lemma 1. As in inverse §1 all matrices are common to all roots.

Let $K$ bound $D_{s+1}^{(4)}$. At a child $u$ the function $\ell_\mu$ of level $s$ is
$L^{-\nu}\ell_\mu$ of level $s+1$ plus a bounded constant. So
$P_3D_{s+1}^{(4),u}(1)=P_3D^{(4),u}_{s+1}(\ell_\mu)=0$ for the functions of level $s$ too. By
the third line of (3) $\|\beta\|+\|\beta'\|\le CL^{-5}K$, and by the fourth
$\|L^4M-H_4\|\le CK/L$. No displacement $\delta$ enters, because $P_3$ vanishes. For
the norm of $B$ expand $f$ at $u$ as in Lemma 4. For the constant write
$D_{s+1}^{(4),u}(1)$ as the stencil plus an array with zero readings. This
gives $C_AL^{-4}(1+K/L)$. The linear part costs $C_AL^{-4-\nu}K$ and the rest
$C_AL^{-3-2\nu}K$. Hence $\|B\|\le C_AL^{-4}(1+3KL^{-4/5})$. With
$\|(L^4M)^{-1}\|\le2$ equation (7) gives $\|D_s^{(4)}\|\le4C_A$ for large $L$, if $K$
was fixed before as the larger of $4C_A$ and the raw cost. This closes the induction.

*The limit.* We follow powers §§1–2 with a smaller leading part. For a short regular entry
with two slots let $T(U)$ be its tensor and $T^\flat(U)$ the canonical transport of $T(1)$,
with the good indicator of the support and of the canonical path. This enlarges a cover by
a fixed factor, which is paid by a larger output exponent in (3). Below $C_A$ includes this
and the constant of (8). The *leading part* of an array consists of its short
regular scalars and of the $T^\flat$ of its short regular two-slot entries. The rest has zero
readings $P_3$ and $P_4$, since $T-T^\flat$ vanishes at identity and has two slots. Let
$q_s$ be the norm of the rest of $D_s^{(4)}(1)$ and $q_s^{(3)}$ that of $D_s^{(3)}(1)$, over
all roots.

The image of a leading scalar is a leading scalar, up to errors $\epsilon(x_s)$ that tend
to zero with $1/x_s$ at fixed $L,h$. These are the gauge fluctuation, the tails and the
changes of masks. The image of $T^\flat$ has scalars, which are leading, and two-slot terms.
The latter depend on the coarse links only through transports and end kernels. By linear
§§3–4 their normalized derivatives cost $C_{L,h}(1+b)^Ct$, so they are leading up to
$\epsilon(x_s)$. With the second line of (3) for the rest and (7), (8)
$$
 q_s\le\frac{4C_A}L\,\big(q_{s+1}+q_s^{(3)}\big)+\epsilon(x_s),\qquad
 q_s^{(3)}\le\frac{2C_A}L\,q_{s+1}^{(3)}+\epsilon(x_s).
$$
The second follows as in powers §1, with the present leading part and linear (1) for
$P_3=0$. Both start from zero at level $N$. So $q_s\to0$ as $s\to\infty$,
uniformly in $N$ and the period.

On the leading part the last two lines of (3) hold with an error $\epsilon(x_s)\|G\|$ in
place of $C_AL^{-5}\|G\|$. For $P_3$ and $P_\partial$ this is Lemma 2, applied at each fine
position. For $P_{FF}$ and a scalar input the response to a coarse potential of constant
curl is exactly linear with curl $L^{-2}(t'/t)B$, up to a gradient and $\epsilon(x_s)$. For
$P_{FF}$ there is one more term, which powers did not need: the two slots of $T^\flat$ may be
contracted. The contraction depends on the links through transports and the covariance on
one good ball only. Its two normalized derivatives cost $C_{L,h}(1+b)^Ct$, so its reading is
at most $\epsilon(x_s)$. This would be false for an entry such as
$h^{-2}t^{-2}(X_\alpha\cdot\nabla_\mu X_\beta)(F_p\cdot F_p)$. Its contraction has a reading
$P_{FF}$ of order $h^{-2}L^{-4}$, for which linear §2 gives only a bound $C_AL^{-8}$. Such
entries are in the rest.

So $L^4\|\beta_s\|$ and $\|L^4M_s-H_4\|$ are at most $Cq_{s+1}+\epsilon(x_s)$, and
$H_4\to1$. For (9) take a level $s_\varepsilon$ beyond which $\|(L^4M_s)^{-1}\|\le
L^\varepsilon$, and bound the finitely many earlier factors by two. $\square$

**Corollary.** For a label set $I$ let
$\mathcal V_I=V_3\oplus V_4\oplus\bigoplus_{i\in I,\mu}V_3$ and
$$
 (\mathcal D_sv)(\Phi)=D_s^{(3)}(\Phi^\Delta)v_3+D_s^{(4)}(\Phi^\Delta)v_4
      +\sum_{i\mu}D_s^{(3)}\big(\rho_s(\partial_{i\mu}\Phi)^\Delta\big)v_{i\mu}.  \tag{10}
$$
With $|v|=\max(|v_3|,|v_4|,\max|v_{i\mu}|)$ one has $\|\mathcal D_s[v]\|\le K'|v|$. The
matrix $\mathcal P\mathcal D_s$ is $1$ plus a bounded nilpotent part. And
$$
 L^{-4}\sum_uT_s\mathcal D^u_{s+1}[v]=\mathcal D_s[\mathcal M_sv],\qquad
 \mathcal M_sv=\big(M^{(3)}v_3+\beta v_4,\ M^{(4)}v_4,\
     L^{-\nu}M^{(3)}v_{i\mu}+\beta'_\mu v_4\big).                       \tag{11}
$$
The lifts $\mathcal L_{t,s}=L^{-4(t-s)}\mathcal M_{t-1}^{-1}\cdots\mathcal M_s^{-1}$ satisfy
$$
 \boxed{\ \|\mathcal L_{t,s}\|\le B_\varepsilon L^{\varepsilon(t-s)}\ }
       \qquad\text{for every }\varepsilon>0,                                \tag{12}
$$
independently of $|I|$. We write $\mathcal D_s[v]$ for $\mathcal D_sv$. On odd arrays
$(\mathcal D_sv)(\Phi)=D_s^{(7/2)}(\Phi^\Delta)v$ and the lifts are bounded by
$L^{-49(t-s)/100}$.

*Proof.* The bound uses Lemma 3 (b). On the constant function $\mathcal P\mathcal
D_s[v]$ has the components $v_3$ and $v_4+P_4D^{(3)}(1)v_3$. On $\ell_{i\mu}$ its $P_3$ is
$v_{i\mu}+P_3D^{(3)}(\ell_\mu)v_3$. For (11) insert (7), tests (4) and
$\rho_{s+1}=L^{-\nu}\rho_s$, and use
$\partial_\mu\Phi^\Delta=\sum_i(\partial_{i\mu}\Phi)^\Delta$. For (12) let $x_j$ be the
image at level $j$. The component in $V_4$ is bounded by (9). The others obey
$$
 x_{j+1}^{(3)}=L^{-4}(M^{(3)})^{-1}x_j^{(3)}-(M^{(3)})^{-1}\beta\,x_{j+1}^{(4)},\qquad
 x_{j+1}^{(i\mu)}=L^{\nu-4}(M^{(3)})^{-1}x_j^{(i\mu)}
        -L^\nu(M^{(3)})^{-1}\beta'_\mu x_{j+1}^{(4)}.
$$
By inverse (2) $\|(M^{(3)})^{-1}\|\le L^{3+1/100}$. So the multipliers of $x_j$ are at most
$L^{-99/100}$ and $L^{-9/100}$, and those of $x^{(4)}_{j+1}$ are at most one. $\square$

The components $v_{i\mu}$ belong to the field $\lambda\lambda$ with a derivative on one
profile. They have the same dimension as $V_4$, and a product of two fields can
need them as counterterms.

## 7. Finite check

    python3 -I -B -W error check_overlap_composite_step_dec25.py

The [checker](check_overlap_composite_step_dec25.py) tests the finite statements.

* The number of independent local fields, with the $24$ derivatives in $V_\partial$.
* The readings of $G_{pq}$ with SU(2) matrices, and the zero of its Hessian on a lattice
  gradient.
* The readings of $K_{\alpha\beta\mu}$ at flat links on band-projected constant and linear
  tests, as a matrix of size $64$, and the zeros of Lemma 1.
* Lemma 2 for the free overlap bands, $M=1$ and $L=3,5$, on all axes for hole
  and particle ends, with a displaced cell. The slope is that of the **projected**
  linear function. It fails if $\Pi'_\mu$ is left out.
* The exponents in (6) and (12), and the two recursions in the proof of (12). There the
  factors $L^4M_j$ tend to one at an assumed rate. The constant in (12) then does not grow
  with the depth. It does grow if the factors stay at a fixed distance from one.

It does not test Theorem 1, Theorem 2 or any uniform estimate.

## 8. Review

A separate agent of the same model family as the author read this note with the task of
finding errors. It is an AI review and it shares blind spots with the author. It
recomputed Lemma 1 (a) and (c) and Lemma 2, for $M=1,3,9$, with the full $64\times64$ reading
for $M=1,3$. It recomputed the gains in (3) and (4) on flat two-slot transfers for $M=1$ and
$L\le9$, the readings $P_3$ and $P_\partial$ in the last two lines of (3) at flat links for
$L\le5$, and the algebra (7)–(12). It only read Lemma 1 (b), and it did not recompute the
affine response behind $P_{FF}$.

It found one error. The first version proved the limit in Theorem 2 with all two-slot
entries in the leading part, and omitted the contracted pair. The entry quoted in the proof
is its counterexample. The proof above follows its suggestion. It also asked for the
estimate entry by entry in Lemma 4, the domain in (5), the case of raw stencils in the first
line of (3) and the term of the other chirality, and it corrected two descriptions of the
checker. It checked neither the November sources nor the proofs inside the cited packets.
It then re-read the changed parts. The last sentences that it asked to change were changed
after that.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
