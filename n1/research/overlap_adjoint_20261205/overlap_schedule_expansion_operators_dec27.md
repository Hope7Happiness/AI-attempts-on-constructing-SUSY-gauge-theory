# The short-distance expansions hold in energy norm

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Li Botao,
operator. Claude Opus 5.6 (Anthropic), 27 December 2026 UTC. Input main **330536d90240**. No mass gap is claimed. No
grade is changed here.

Pins, as blob hashes:

- Expansion `overlap_schedule_expansion_dec27.md`, in the same pull request, d30933e9051322c756825cefb24e514532ac7276
- Operators `overlap_schedule_operators_dec26.md` 5fdc4007b02847b5bae766d53876d553a19fee4e
- Generation `overlap_schedule_generation_dec26.md` 702d2bc52d65bc6a58f90f4540b00a5fa5a1c3b1
- Limits `overlap_schedule_limits_dec26.md` 6cb1cb6755310124994ad9b99596bf95b2c66336
- Columns `overlap_schedule_columns_dec26.md` 0af3494e8e99bbc22130965f8848da43fbe0af50
- Products `overlap_schedule_products_dec26.md` 6e9b4c707fe61b3e652d119cd70eb058fc749b41
- Fixed marks `overlap_order_marks_dec26.md` 8f15ec7cbb92f9f578b34d0b69d17cec24aed34b
- Symmetry `overlap_schedule_symmetry_dec26.md` 3d37f7dc1b91786a7556e9a66f32785911267f97

**Summary.** Expansion proves that a product of separated local fields at distances of order $r$ is a local field up
to a small error, beside separated Euclidean words. Here the error is bounded as an operator between two heat factors
(Theorem 1), and between powers of the energy (Theorem 2):
$$
      \big\|(1+H)^{-l}\big(A_r-\omega(A_r)-\overline O(D_r;\delta_0)\big)(1+H)^{-l}\big\|\le C\,r^{\,\varpi+1-\bar\sigma-\varepsilon'}
$$
for the product $A_r$ of $k$ fields at the points $rc_i$ of the plane $x_4=0$, for every order $\varpi$, with
$l=l(\varpi)$. This is the hypothesis (B.5) of K. Xu, *The Chiral Ring and the Mass Gap in Four-Dimensional Super
Yang-Mills Theory*, [arXiv:2612.20720v2](https://arxiv.org/abs/2612.20720v2), for every finite list of products. Xu
derives (B.5) from the weaker condition (D.6) and from the affiliation of the fields to local von Neumann algebras.
The affiliation is not used here.

The proof is that of Proposition 2 of Operators: a power of the operator is a column of equal factors, and the
chessboard estimate reduces the column to a filled torus. There are two new points. The factors are now expansions at
short scales, of different depth. And the constants in the expansion depend on the position in the block lattice, so
equal factors at different places have different constants. Each factor is therefore expanded again at its own place,
and the uniqueness of the expansion bounds the difference.

The result is conditional on the packets cited and on their November inputs. Spin is antiperiodic on all four axes.
$m=0$. Theorems 1 and 2 assume nothing on the vacuum energy $e$ or on the uniqueness of the vacuum. Only the
comparison with Wightman functions in §6 uses $e=0$.

## 1. Statements

Use the notation of Expansion §1: $\omega$, $\mathcal V_{\bar w}$, centered fields $\overline O$, point masses, the
cluster $A_r(z)$ of $k$ fields with profiles $\varphi_i^{r,z}$, $\bar\sigma=\sum_i\bar w_i$, the order $\varpi$ and
the vector $D_r\in\mathcal V_\varpi$ of Theorem 1 there. Put
$$
       \mathcal R_r(z)=A_r(z)-\omega(A_r)-\overline O(D_r;\delta_z) .                                                       \tag{1}
$$
$\mathcal D$ is the set of the vectors $[F]$ for words $F$ of smooth fields with supports in $x_4>0$. $T_a$ is the
translation by $a$, and $[T_{te_4}F]=\mathrm e^{-tH}[F]$. If the supports of the profiles of $\mathcal R_r(0)$ are in
$|x_4|\le\frac t4$, let
$$
       \mathbf R_{r,t}[F]=\big[\mathcal R_r(te_4)\,T_{2te_4}F\big] ,\qquad
       \langle[G],\mathbf R_{r,t}[F]\rangle=\omega\big((\mathbf\Theta G)\,\mathcal R_r(te_4)\,T_{2te_4}F\big) .            \tag{2}
$$
For point masses these are limits by Expansion, Proposition 3 (c) and §7. As in Operators §3, $\mathbf R_{r,t}$ is
well defined. $r_0$ and $C$ depend on the same data as in Expansion, Theorem 1.

**Theorem 1.** *For each $\varpi$ and $k$ and all $\bar w_i\le\Delta$ there is a number $K$ such that for
$\varepsilon'>0$, $0<r\le r_0$ and $r^{1/6}\le t\le1$*
$$
     \boxed{\ \|\mathbf R_{r,t}\|\le C\,t^{-K}\,r^{\,\varpi+1-\bar\sigma-\varepsilon'}\ } .                                 \tag{3}
$$

**Theorem 2.** *Let $\varphi_i=\delta_{c_i}$ with different points $c_i$ of the plane $x_4=0$. For $0<r\le r_0$ there
is a sesquilinear form $\mathcal R_r$ on $\bigcup_{t>0}\mathrm e^{-tH}\mathcal H$ with*
$$
     \big\langle\mathrm e^{-tH}[G],\mathcal R_r\,\mathrm e^{-tH}[F]\big\rangle=\omega\big((\mathbf\Theta T_{te_4}G)\,\mathcal R_r(0)\,T_{te_4}F\big)\qquad([F],[G]\in\mathcal D,\ t>0) ,   \tag{4}
$$
*It is unique among the forms for which $\mathrm e^{-tH}\mathcal R_r\,\mathrm e^{-tH}$ is bounded for each $t>0$.
There is a number $l_1$, which depends on $\varpi$, $k$ and $\Delta$ only, with*
$$
     \boxed{\ \big\|(1+H)^{-l}\,\mathcal R_r\,(1+H)^{-l}\big\|\le C_l\,r^{\,\varpi+1-\bar\sigma-\varepsilon'}\qquad(l\ge l_1)\ } .        \tag{5}
$$
*Moreover the product itself and the point fields obey, for all $0<r\le r_0$ and $0<t\le1$,*
$$
     \big\|\mathrm e^{-tH}A_r\,\mathrm e^{-tH}\big\|\le C\,(rt)^{-K},\qquad
     \big\|\mathrm e^{-tH}\,\overline O(V;\delta_0)\,\mathrm e^{-tH}\big\|\le C\,t^{-K}|V| .                                \tag{6}
$$

## 2. Many short clusters

**Simple labels.** Fix $\varpi_1$, $k$ and $\Delta\ge\varpi_1$. Let $0<\varepsilon\le\varepsilon_0$. A *simple label*
$x$ is one of the following. Its *cost* $\kappa(x)$ depends on $\varepsilon$.

* *A smooth field* $O(v;f)$ of dimension at most $\Delta$, with the scalar subtraction of Products §4. Its cost is
  $C\varepsilon^{-K}|v|\,|f|_{j_1}$, with $j_1$ of Operators, Proposition 1.
* *A short cluster of the scale $q$.* This is the $X_o$ of Expansion §4 at a point $o\in\Lambda_q$: the product of at
  most $k$ admissible labels at $o$, minus $O(d,\psi)_o+N$, with the vector $d$ of Lemma 3 there for an order
  $\varpi_x\le\varpi_1$ in its parity, $\varpi_x\ge w_0-1$. $q$ is interior with
$$
          M_{0,q}\ge\varepsilon^{-4} .                                                                                      \tag{7}
$$
In this note each admissible label is in addition a finite sum of smooth fields with supports in a ball of radius
$Ca_q$ about $o$ and of a number. The thin labels and the $\mathsf Y_n$ of Expansion are of this kind. So a short
cluster is a finite sum of products of smooth fields. Null fields are zero beside it, and reflection positivity
applies to it. Its cost is $C\,\Xi_q^C\,\varepsilon^{-K}M_{0,q}^{-\theta_x+\epsilon/2}$ with
$\theta_x=\varpi_x+1-\epsilon$. Here $\epsilon=\frac1{100}$, and $\Xi_q$ is (5) of Expansion.
* *A number* $\nu$. Its cost is $|\nu|$. Numbers are pulled out of all words below.

The constants in the costs are those of Proposition 1. A cluster of the scale $q$ reads points in a ball of radius
$Ca_q\le C\varepsilon^4$ about $o$.

**Proposition 1.** *There are $\varepsilon_0,C,K$ such that for each $0<\varepsilon\le\varepsilon_0$, each period $d$
of the sequence, each $n$, and all simple labels $x_1,\dots,x_n$ whose supports have the distance $\varepsilon$ at
least from each other*
$$
        \Big|\omega_d\Big(\prod_{i\le n}x_i\Big)\Big|\le\mathrm e^{Cd^4}\prod_{i\le n}\kappa(x_i) .                           \tag{8}
$$
*The scales of the clusters may be different. $C$ and $K$ do not depend on $\varepsilon,d,n$ and the scales.*

*Proof.* For smooth fields alone this is Proposition 1 of Operators. For one cluster per cell of a fixed size and one
scale it is the estimate in Expansion §4. We combine the two proofs. A *group* is a cluster or a smooth field. For a
set $\mathbf I$ of labels let $m(\mathbf I)$ be the number of groups that it meets.

*Levels.* Let $l_0$ be the first level with $M_{0,l_0}\ge C_1\varepsilon^{-2}$. As in (12) of Operators
$$
          C_1\varepsilon^{-2}\le M_{0,l_0}\le C_2\varepsilon^{-3}\le\varepsilon^{-4},\qquad\text{so}\quad l_0<q_c\ \text{ for each cluster }c .                         \tag{9}
$$
Let $s\ge l_0$. By Operators §2 an entry at the level $s$ of a set that meets $m\ge2$ groups has a cover of at least
$2c_0(m-1)M_{0,s}^{9/20}$, and at most $C(1+n)^4$ groups are read within the cover $n$ of a root, because
$b_sa_s\le\varepsilon$. One spare unit of cover sums over them.

*Weights for $s\ge l_0$.* The weight of a set is the product of the weights of its variables. A smooth field has the
weight $r_s=r_*M_{0,s}^{-\kappa_*}$ of Operators §2. For a cluster $c$ of the scale $q_c$ let
$\rho_c=\Xi_{q_c}^{-C'}$. At $s\ge q_c$ each of its labels has the weight $\rho_cM_{q_c,s}^{-C_3}$, with $C_3$ larger
than the exponents in (8) and Lemma 1 of Expansion. At the level $q_c$ the variables of $c$ are changed by Lemma 2 of
Expansion, and for $s<q_c$ the new variables have the weights (19) there:
$$
  \Omega_s(\zeta_c)=\rho_c^{k}M_{s,q_c}^{\theta_c-\epsilon/2},\qquad \Omega_s(\sigma_{c,S})=\rho_c^{|S|},\qquad \Omega_s(\eta_{c,i})=\rho_cM_{0,q_c}^{\theta_c} .     \tag{10}
$$
Lemma 2 of Expansion is used at each level that is the scale of some cluster, for the clusters of this scale. The
labels of the clusters of other scales and the variables (10) of the clusters that are merged already count as other
labels. The lemma allows this, since it only uses that all variables are nilpotent and all terms even.

*One group.* For a cluster and $s\ge q_c$ the sum over its sets is at most $\rho_c\Xi_{q_c}^CM_{q_c,s}^{-1/2}$. For
$l_0\le s<q_c$ it is at most $\rho_c\Xi_{q_c}^C(M_{s,q_c}^{-\epsilon/2}+M_{s,q_c}^{-2})$ by (13), (14) of Expansion.
The scale polynomials obey $p_s\le P_{q_c}M_{q_c,s}^{1/4}$ for $s\ge q_c$ and $p_s\le P_{q_c}$ for $s<q_c$ (Generation
§6). So each cluster contributes at most $\Xi_{q_c}^{-1}$ to $p_s$ times the norm $g_s$ of the sets with one group, if
$C'$ is large. Smooth fields contribute $Cr_*$ by (13) of Operators. So $p_sg_s\le C(r_*+\sup_c\Xi_{q_c}^{-1})$. This
is as small as we like for small $r_*$ and $\varepsilon_0$, by (7).

*Several groups.* Let $h_s$ be the norm of the sets with $m\ge2$. We claim
$$
          h_s\le\exp\big(-\tfrac{c_0}2M_{0,s}^{9/20}\big)\qquad(s\ge l_0) .                                                  \tag{11}
$$
In a step without a change of variables (20) of Generation holds, with the exponent $\frac9{20}$. A weight changes in
a step by at most $L^{Cm}$, and $C$ does not depend on the scales. So $h_s$ is at most
$\sup_{m\ge2}L^{Cm}\mathrm e^{-2c_0(m-1)M_{0,s}^{9/20}}(C_jLh_{s+1}+p_s(g_{s+1}+h_{s+1})^2)$, and for large $C_1$ this
gives (11) with $c_0$ in the place of $\frac{c_0}2$, also with an additional factor
$\mathrm e^{\frac{c_0}2(m-1)M_{0,s}^{9/20}}$ inside the sum over the sets. At a level $s=q_c$ the change of variables
follows. A set that contains labels of clusters of this scale gets a new weight, which is at most $M_{0,s}^{Cm}$ times
the old one. The additional factor pays for this. The entries of $K'$ with variables of several groups are bounded by
the sum over trees as in Expansion §4, *Several groups at $q$*, where the cover is now at least
$2c_0(m-1)M_{0,s}^{9/20}$. This gives (11) at $s$. The induction starts at the cutoff, where $h=0$.

*Levels $s<l_0$.* Several groups may lie in one block. As in Operators §2, *Small resolution*, let
$\lambda=M_{0,l_0}^{-10}$. Give every variable its weight at $l_0$ times $\lambda$, and keep it for all $s<l_0$. The
norm $h'_s$ of all nonempty sets is at most $\lambda$ times a small number at $l_0$. (14) of Operators holds for it.
So (15) there gives $h'_s\le M_{s,l_0}^2\lambda\le M_{0,l_0}^{-8}$ and $p_sh'_{s+1}\le\frac14$.

*Scalars.* The scalars of $\zeta_c$ cancel with $N$, for all levels together. Those of a smooth field are subtracted.
Those of the $\sigma_{c,S}$ for one cluster sum to at most $\Xi_{q_c}^C$ by Lemma 1 and (13) of Expansion, so with
their weights to at most one. These are at most $n$ in total, and $\mathrm e^n$ is absorbed in the costs. The other
sets have at least two groups. The change of their weight from the level $s$ to its final value is at most
$M_{0,s}^{Cm}$ for $s\ge l_0$, which is paid by the cover. So their scalars are bounded as in (16) of Operators by
$Cd^4$.

*Value.* As in Operators the density at the level zero is bounded by $\mathrm e^{Cd^4}$ times the inverse of the
smallest final weight of a monomial that contains all labels. For a smooth field this is
$\lambda^{-1}r_{l_0}^{-1}\le C\varepsilon^{-K}$. For a cluster the monomial contains $\zeta_c$, or one $\sigma_{c,S}$
and the $\eta_{c,i}$ with $i\notin S$, or all $\eta_{c,i}$. In each case the weight is at least
$(\lambda\rho_c)^kM_{l_0,q_c}^{\theta_c-\epsilon/2}$. So the cluster costs at most
$$
        2^{k}(\lambda\rho_c)^{-k}M_{l_0,q_c}^{-\theta_c+\epsilon/2}\le C\,\Xi_{q_c}^{C}\,\varepsilon^{-30k-3(\varpi_1+1)}\,M_{0,q_c}^{-\theta_c+\epsilon/2},     \tag{12}
$$
by (9). The cutoff goes to its limit first, and the numbers $d,N$ converge on a subsequence, as in Expansion §3.
$\square$

**Lemma 1 (chessboard).** *Let $\varepsilon\le\varepsilon_0$, and divide $\mathbb R^4$ in cells of side $\frac12$ by
the planes $x_\mu\in\frac{a_0}2+\frac12\mathbb Z$. Let $W$ be a finite product of factors, each with its support in
the interior of one cell. Let $\mathcal C$ be a set of cells in which all factors are simple labels, with supports at
distances at least $\varepsilon$ from each other and at least $\frac\varepsilon2$ from the faces. In the other cells
let the factors be smooth centered fields. Then*
$$
       |\omega(W)|\le\prod_{c\in\mathcal C}\Big(C\prod_{x\in c}\kappa(x)\Big)\ \prod_{c\notin\mathcal C}\Gamma_c ,                         \tag{13}
$$
*where $\Gamma_c$ depends only on the factors in $c$ and is invariant under the translations by multiples of
$\frac12$.*

*Proof.* This is the proof of Lemma 1 of Operators. The planes are link planes common to all levels, since $1/a_0$ is
$32$ times a power of three. The reflections map $\Lambda_q$ to itself for each $q$, and the arrays are covariant
under them (Reflection §5, as used in Generation §6). So the image of a short cluster is a short cluster at the
reflected point with the reflected constants. The filled torus of a cell in $\mathcal C$ is bounded by (8), and that
of another cell by Proposition 1 of Operators, where the bound for a cell with given factors is the number $\Gamma_c$.
Take the root of order $M^4$. Then let $d\to\infty$ on a subsequence of the periods on which the vectors $d$ and the
numbers $N$ of the finitely many clusters converge. This gives (13). $\square$

## 3. Expansion at a given place

The vectors and numbers that belong to a short cluster depend on the position of $o$ in the lattices $\Lambda_s$,
$s<q$. The estimates do not. Since $\omega$ is invariant under all translations, we can expand a product at each place
$z$ separately.

*Convention.* An identity $Y=\sum_\alpha x_\alpha$ *at $z$* means that $\omega(YW)=\sum_\alpha\omega(x_\alpha W)$ for
all words $W$ of smooth fields and simple labels with supports at distances at least $\varepsilon$ from the supports
of $Y$ and of all $x_\alpha$. The $x_\alpha$ are products of simple labels with coefficients, and the cost of such a
term is the product of the absolute values and of the costs. *The cost of $Y$ at $z$* is the smallest sum of the
costs.

For the point $z$ and a level $n$ take $o_n\in\Lambda_n$ next to $z$. Profiles about $z$ at the scale $a_n$ are
profiles about $o_n$ with a shift by at most one unit. The classes of profiles are not changed by this.

**Lemma 2 (one point field).** *Let $V\in\mathcal V_\varpi$, and let $\psi^{m,z}$ be as in Expansion §5. For all $z$
and all large interior $m$ the cost of $\overline O(V;\psi^{m,z})$ at $z$ is at most $C\varepsilon^{-K}|V|$. $C$ and
$K$ do not depend on $m$, $z$ and $\varepsilon$.*

*Proof.* Null fields are zero in $\omega$, so let $V=V_u\in\mathcal V'$ with the notation of Expansion §6. Let $n_1$
be the first interior level with $M_{0,n_1}\ge\varepsilon^{-4}$. Neighboring interior levels have ratios of at most
$\Xi$, so $M_{0,n_1}\le\varepsilon^{-5}$. By (24) of Expansion, with $\varpi$ in the place of $\varpi_1$ and with the
maps $T_n$ at the place $z$,
$$
   \overline O(V;\psi^{m,z})=\overline O(V^{[n_1]};\psi^{n_1,z})+\sum_{n_1\le n<m}\mathsf Y_n ,\qquad |V^{[n]}|\le C|V| .       \tag{14}
$$
The first field is smooth, with $|\psi^{n_1,z}|_{j_1}\le Ca_{n_1}^{-4-j_1}\le C\varepsilon^{-K}$. Its vacuum value is
bounded in the same way, by (8) and (13) for one factor. $\mathsf Y_n$ is up to a number a sum of short clusters of
the scale $n$ with one label and the order $\varpi$. In thin units its coefficients are at most
$\sum_{u'}a_n^{-u'-\varepsilon'}|V^{[n^+]}_{u'}|$. By the bound
$|V^{[n]}_{u'}|\le C\min(1,a_n^{u'-u-\varepsilon'})|V|$ in Expansion §6 this is at most $Ca_n^{-u-2\varepsilon'}|V|$.
The cost is at most
$$
   C\varepsilon^{-K}|V|\sum_n\Xi_n^Ca_n^{-u-2\varepsilon'}a_n^{\varpi+1-\frac32\epsilon}\le C\varepsilon^{-K}|V|\sum_na_n^{1/2}\le C\varepsilon^{-K}|V| ,         \tag{15}
$$
since $u\le\varpi$. The numbers are vacuum values, with the same bounds. $\square$

**Lemma 3 (the remainder of a cluster).** *Let $M_{0,q}\ge\varepsilon^{-4}$ for $q=q(r)$. For large $m$ let
$\mathcal R_r^{(m)}(z)$ be (1) with all point masses $\delta_x$ replaced by $\psi^{m,x}$, and with the vacuum value of
the new product. For $\varepsilon'>0$, all $z$ and all $m\ge m_0(r)$ the cost of $\mathcal R^{(m)}_r(z)$ at $z$ is at
most $C\varepsilon^{-K}r^{\varpi+1-\bar\sigma-\varepsilon'}$. $C$ and $K$ do not depend on $m,z,r,\varepsilon$.*

*Proof.* Work with the order $\varpi+1$. By the proofs of Propositions 2 and 3 (c) of Expansion at the place $z$ the
product is
$$
      A_r^{(m)}(z)=\sum_jb_jX_j+\overline O(D^{z};\psi^{q,z})+\text{number},\qquad
      \sum_j|b_j|\le C\,\Xi_q^Ca_q^{-\bar\sigma-\varepsilon'},\qquad |D^z_u|\le Cr^{u-\bar\sigma-\varepsilon'} ,                               \tag{16}
$$
with short clusters $X_j$ of the scale $q$ and of the order $\varpi+1$, and $D^z\in\mathcal V_{\varpi+1}$. The sum
over $j$ contains the sums over the levels of the fine labels, which converge by (25) there. The cost of the first sum
is at most
$$
        C\varepsilon^{-K}\Xi_q^Ca_q^{-\bar\sigma-\varepsilon'}M_{0,q}^{-(\varpi+2)+\frac32\epsilon}\le C\varepsilon^{-K}r^{\varpi+\frac32-\bar\sigma-\varepsilon'} .
$$
As in the proof of Proposition 3 (b) of Expansion go from $q$ to $m$ with the inverse maps at the place $z$. So
$\overline O(D^z;\psi^{q,z})=\overline O(D^{(m)};\psi^{m,z})-\sum_{q\le n<m}\mathsf Y_n$ with
$|D^{(n)}_u|\le Cr^{u-\bar\sigma-2\varepsilon'}$. The cost of the $\mathsf Y_n$ is at most
$$
        C\varepsilon^{-K}\sum_{n\ge q}\sum_{u\le\varpi+1}r^{u-\bar\sigma-2\varepsilon'}\,\Xi_n^C\,a_n^{-u-\varepsilon'}a_n^{\varpi+2-\frac32\epsilon}
             \le C\varepsilon^{-K}r^{\varpi+\frac32-\bar\sigma-3\varepsilon'} .
$$
There remains $\overline O(D^{(m)}-D_r;\psi^{m,z})$ with $D_r\in\mathcal V_\varpi\subset\mathcal V_{\varpi+1}$. Let
$E=\Pi(D^{(m)}-D_r)$.

*Bound for $E$.* For fixed $m$ continue the chain that starts at $D^z$ to all $n\ge q$. By (22) of Expansion it
converges, and $|D^{(m)}-D'|\le C_ra_m^{1/2}$ for the limit $D'=D'_{m,z}$, with $C_r$ independent of $z$ and $m$. By
the proof of Theorem 1 of Expansion $D'$ satisfies the first estimate in (2) there for the product $A_r^{(m)}$, with
the vector in $\mathcal V_{\varpi+1}$ and a smaller error. The constants do not depend on $m$ and $z$ by Proposition 3
(c) there. The estimate holds for all words $W$ and all points: $\omega$ is invariant under translations, so an
expansion that holds at one place holds at each place with the same vector. $D_r$ satisfies (2) for the product $A_r$.
Take the pairs $(g_j,W_j)$ of Expansion §6 for $\mathcal V_{\varpi+1}$. Then
$$
   \omega\big(\overline O(D'-D_r;g_j)W_j\big)=\int g_j(y)\big[\operatorname{cov}(A_r^{(m)}(y),W_j)-\operatorname{cov}(A_r(y),W_j)\big]\mathrm dy+O(r^{\varpi+1-\bar\sigma-\varepsilon'}) .
$$
The integral does not contain the place $z$. For $m\to\infty$ and fixed $r$ it tends to zero, by Proposition 3 (c). So
there is $m_0(r)$ such that for $m\ge m_0(r)$ and all $z$ it is at most $r^{\varpi+1-\bar\sigma-\varepsilon'}$, and
$C_ra_m^{1/2}$ too. These pairs determine a vector modulo null fields. So
$|E|\le Cr^{\varpi+1-\bar\sigma-\varepsilon'}$. Now Lemma 2 for the order $\varpi+1$ gives the cost of the field of
$E$. The remaining number is minus the vacuum value of the other terms, because the vacuum value of
$\mathcal R_r^{(m)}$ is zero. By (13) with one factor it is at most the sum of their costs. $\square$

In Lemma 3 the vector $D_r$ is the same at all places. Only the internal vectors $D^z$, $D^{(n)}$ and the maps depend
on $z$. This is what the column of equal factors needs.

## 4. The column

**Proposition 2.** *Let $t=\frac1{4\mathsf m}$ with an integer $\mathsf m$, and
$\varepsilon=\frac t2\le\varepsilon_0$. For each $z\in\mathbb R^4$ let $\mathcal Y(z)=T_z\mathcal Y(0)$ be a finite
sum of products of smooth fields and numbers, with supports in $|x_4-z_4|\le\frac t4$,
$|\mathbf x-\mathbf z|\le\frac1{16}$. Suppose that $\mathcal Y(z)$ and its reflection
$(\theta\mathcal Y)(z)=T_z\mathbf\Theta\mathcal Y(0)$ have for all $z$ a cost of at most $\kappa$ at $z$, with labels
in the same region, at distances at least $\varepsilon$ from each other. Then the operator
$\mathbf Y[F]=[\mathcal Y(te_4)T_{2te_4}F]$ on $\mathcal D$ has a norm of at most $C\kappa$, where $C$ does not depend
on $t$ and $\mathcal Y$.*

*Proof.* The operator $[G]\mapsto[(\theta\mathcal Y)(te_4)T_{2te_4}G]$ is the adjoint of $\mathbf Y$ on $\mathcal D$,
as in Operators §3. Let $\psi=[F]$ and $n=2^i$. As in (19) of Operators
$$
       \|\mathbf Y\psi\|^2\le\|\psi\|^{2-2/n}\,\omega\big((\mathbf\Theta F)\,\mathcal Y_0\mathcal Y_1\cdots\mathcal Y_{2n-1}\,T_{4nte_4}F\big)^{1/n},                         \tag{17}
$$
where $\mathcal Y_j$ is $\mathcal Y$ or $\theta\mathcal Y$ at the point $(2j+1)te_4$. Cut the factors of $F$ into
small pieces and choose the shift $y$ of the planes as in Operators, Proposition 2, with $2t$ in the place of
$\varepsilon$ there. So all supports have positive distances from the planes $x_\mu\in y_\mu+\frac12\mathbb Z$, and
the supports of the $\mathcal Y_j$ and their labels have at least the distance $\frac t2$. The conditions on $y$
depend on $n$ only through $4nt$ modulo $\frac12$, which takes finitely many values. Let $y$ depend only on this value
and on the choice of the pieces. So the numbers of pieces and the distances are bounded for all $n$ together.
Translate the word such that these planes become those of Lemma 1. So $\mathcal Y_j$ is now at a point $z_j$ that can
be anywhere with respect to the lattices.

Let $\mathcal C$ be the set of the cells that contain only factors $\mathcal Y_j$. In these cells replace each
$\mathcal Y_j$ by its expansion at $z_j$. This is allowed one after the other, since all other factors are smooth
fields or simple labels at distances at least $\varepsilon$, or are in other cells. In the other cells, which contain
pieces of $F$, keep the $\mathcal Y_j$ as sums of products of smooth fields. There are at most $C_F$ such cells, and
each contains at most $\frac1{4t}+1$ factors $\mathcal Y_j$. Since $\frac12\in2t\mathbb Z$ and only finitely many $y$
are used, only finitely many different contents occur, up to translations by multiples of $\frac12$, for all $n$
together. So their numbers $\Gamma_c$ have a bound that does not depend on $n$. It may depend on $F$, $t$ and
$\mathcal Y$.

Now (13) and the sums over the expansions give for the value in (17) at most
$$
        C_{F,t,\mathcal Y}\;C^{\,8nt+2}\,\kappa^{\,2n-n'},\qquad 0\le n'\le C_{F,t},
$$
because the column meets at most $8nt+2$ cells and the terms of the expansions of different factors are independent.
For $n\to\infty$ (17) gives $\|\mathbf Y\psi\|\le C^{4t}\kappa\|\psi\|$. $\square$

The vector $\psi$ enters through the constant only. In the cells near $F$ no uniformity is needed, and there the short
scales $a_q$ are not compared with the distances of the pieces of $F$.

## 5. Proof of the theorems

**Proof of Theorem 1.** $\|\mathbf R_{r,t}\|$ does not increase in $t$: for $t'<t$ one has
$\mathbf R_{r,t}=\mathrm e^{-(t-t')H}\mathbf R_{r,t'}\mathrm e^{-(t-t')H}$ on $\mathcal D$. So it is enough to take
$t=\frac1{4\mathsf m}\le2\varepsilon_0$, at the cost of a constant. Let $\varepsilon=\frac t2$. By (7) of Expansion
$M_{0,q(r)}\ge cr^{-1+\varepsilon'}$, and this is at least $\varepsilon^{-4}$ for $t\ge r^{1/6}$ and small $r$. So
Lemma 3 holds. All labels there are in a ball of radius $C(r+\varepsilon^4)\le\frac t4$ about $z$. The reflection
$\mathbf\Theta\mathcal R_r$ is the object (1) for the fields $\theta V_i$, the reflected profiles and the vector
$\theta D_r$, which satisfies (2) of Expansion for them. So Lemma 3 also holds for the reflected factors. In the term
of $E$ the levels start at $n_1$, with $a_{n_1}\le C\varepsilon^4$. So by Proposition 2 the operators with
$\mathcal R^{(m)}_r$ have norms of at most $C\varepsilon^{-K}r^{\varpi+1-\bar\sigma-\varepsilon'}$, for all
$m\ge m_0(r)$. By Expansion, Proposition 3, their matrix elements between vectors of $\mathcal D$ converge to those of
$\mathbf R_{r,t}$. For smooth profiles only the field of $D_r$ is replaced. This is (3). $\square$

**Proof of (6).** Let $\tau=\min(r,t)$. The points $rc_i$ have distances at least $2c\tau$ from each other for some
$c\le\frac14$. Take $\varepsilon=c\tau$, which we may assume to be less than $\varepsilon_0$. The product of the
smooth fields $\overline O(V_i;\psi^{m,z+rc_i})$ has by Lemma 2, used for one factor after the other, the cost
$(C\varepsilon^{-K})^k\prod_i|V_i|$ at $z$. The supports are in $|x_4-z_4|\le C\varepsilon^4$ and in
$|\mathbf x-\mathbf z|\le Cr\le\frac1{16}$. The proof of Proposition 2 only needs $\varepsilon\le\frac t2$. It gives
the bound $C\tau^{-K}$ with a new $K$, and $\tau\ge rt$. For one field take $\tau=t$. The limit $m\to\infty$ is as
before. $\square$

**Proof of Theorem 2.** Let $t>0$. By translation invariance the right side of (4) is
$\langle[G],\mathbf R_{r,t}[F]\rangle$, and by (6), $|\omega(A_r)|\le Cr^{-K}$ and
$|D_r|\le Cr^{-\bar\sigma-\varepsilon'}$ it is bounded by
$$
        \beta(t)\,\|[G]\|\,\|[F]\|,\qquad \beta(t):=\|\mathbf R_{r,t}\|\le C(rt)^{-K_1}\quad(0<t\le1) .                                       \tag{18}
$$
So (4) defines a form on $\mathrm e^{-tH}\mathcal H$ for each $t$. The forms for different $t$ agree, since
$\mathrm e^{-sH}$ maps $\mathcal D$ to itself. $\mathcal D$ is dense, so a second form with (4) and with bounded
$\mathrm e^{-tH}\mathcal R\,\mathrm e^{-tH}$ is the same. For integers $l\ge1$
$$
    (1+H)^{-l}=\frac1{(l-1)!}\int_0^\infty s^{l-1}\mathrm e^{-s}\,\mathrm e^{-sH}\,\mathrm ds,\qquad
    \big\|(1+H)^{-l}\mathcal R_r(1+H)^{-l}\big\|\le C_l\int_0^1u^{l-1}\beta(u)\,\mathrm du+C_l\,\beta(1),                                  \tag{19}
$$
because $\|\mathrm e^{-sH}\mathcal R_r\mathrm e^{-s'H}\|\le\beta(\min(s,s',1))$ and the set $\min(s,s')\in\mathrm du$
has the weight at most $C_lu^{l-1}\mathrm e^{-u}\mathrm du$. For $u\ge r^{1/6}$ use (3), and for $u<r^{1/6}$ use (18).
If $l>K$ and $l>K_1$, the integral is at most
$$
      C\,r^{\varpi+1-\bar\sigma-\varepsilon'}+C\,r^{-K_1}\,r^{(l-K_1)/6} .
$$
The second term is smaller than the first for $l\ge7K_1+6(\varpi+1)$. This gives (5). $\square$

## 6. What this says for the argument of Xu

* **(B.5).** Xu asks for the finitely many products in the argument, at spacelike sites $rc_iw$ and with displacements
  of the sites of order $r$: an expansion in local fields with a remainder of the order $r^\delta$, $\delta>0$,
  between powers of $1+H$. This is (5) with $\varpi+1>\bar\sigma+\delta$. The constants are uniform in the directions
  and in bounded displacements, since they depend only on bounds for the $c_i$ and for their inverse distances. If
  $e=0$, the matrix elements in (4) are the values of the Wightman functions with these spacelike points, by Operators
  §§5 and 6.
* **The coefficients.** Xu wants locally integrable coefficients with an angular dependence given by finitely many
  spherical harmonics. The canonical choice (26) of Expansion is continuous in $r$ and in the $c_i$. For a
  configuration $c=(c_i)$ in $\mathbb R^4$ put
$$
     D_r^{\rm eq}(c;V_1,\dots,V_k)=\int_{\mathrm{Spin}(4)}D(u)^{-1}D_r\big(uc;D(u)V_1,\dots,D(u)V_k\big)\,\mathrm du .                      \tag{20}
$$
By the rotation covariance (4) of Symmetry each integrand is a vector for the configuration $c$ that satisfies (2) of
Expansion, with one constant. So $D^{\rm eq}_r$ does too, and it is covariant:
$D^{\rm eq}_r(uc;D(u)V)=D(u)D^{\rm eq}_r(c;V)$. By the uniqueness and (6), (5) holds for it.

* **The crude bound** in App. D.4 there, for the remainder between spectral projections $H\le K$, is (18) with
  $t=\frac1K$, for $K\ge1$.
* **What remains.** The other uses of the local von Neumann algebras in that paper are not touched, in particular the
  estimate for local projections and the uniform separation of the vacuum in App. D.2, D.3. So the affiliation of the
  fields is still needed for the theorem on the gap, but not for the expansions. Whether the condensate
  $\omega(\varphi\varphi)$ is nonzero is open.
* **Vacuum.** If the vacuum is not unique, (5) is a bound on the whole space $\mathcal H$. If one decomposes
  $\mathcal H$ and the fields in a direct integral, the norm is the essential supremum over the fibers. So the bound
  holds in almost all fibers for all $r$ of a countable dense set. It extends to all $r\le r_0$: the derivative of
  $A_r$ in $r$ is a finite sum of products of point fields $V_i$ and first derivatives of them, so by (6)
  $\mathrm e^{-tH}A_r\mathrm e^{-tH}$ is locally Lipschitz in $r$ in norm, and the canonical $D_r$ of Expansion is
  continuous. The modulus of continuity on compact sets of $r$ passes to almost all fibers. In a fiber $\omega(A_r)$
  and the subtractions in $\overline O$ are still those of $\omega$. This only changes the coefficient of the
  identity.

The numbers $K$ and $l_1$ grow with $\varpi$. We do not know whether this is necessary.

## 7. Finite check

    python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_schedule_expansion_operators_dec27.py

The program uses exact arithmetic and has 2210 exact comparisons:

* the change of variables of Lemma 2 of Expansion for two clusters one after the other, with a nonlinear step between
  them, in random models of nilpotent variables without exceptional entries, and in 25 random models with regular and
  exceptional entries on six sites, for all 64 sets of flags. As controls the result is wrong without $\tau^2=0$, and
  it is wrong if the entries that meet are not joined at the second change;
* the chains of Lemma 3 in a finite model: at three places with different maps and different first vectors the sum is
  exact, and the last vectors agree up to the remainders. As a control they do not agree if the remainders do not
  decay;
* the inequality (17) for random matrices, and the weight of the minimum in (19);
* the covariance of (20) for the group of the 24 rotations of the cube, with a control.

There are 6282 further comparisons of powers and positions: the final weights and (12), the exponents in (15), in
Lemma 3 and in the choice of $l$, and the positions of the factors in the cells, with planes that depend only on $4nt$
modulo $\frac12$. Most of them repeat a few linear identities. They are arithmetic, and they do not test an estimate.

The program does not test the bounds of the arrays, the chessboard estimate, or the inputs from other notes.

## 8. Review

A separate agent of the author's model family read this note against Expansion, Operators and the text of Xu, and
tried to refute Theorems 1 and 2. It found no error in them. It found that the first version gave a wrong reason at
two steps: the bound for $E$ in Lemma 3 did not separate the limit of the chain from the limit of the point masses,
and the shift of the planes in Proposition 2 was allowed to depend on $n$. It asked for the condition on admissible
labels in §2, for the exact form of the uniqueness in Theorem 2, for $e=0$ in §6, and for better controls in the
program. All of this is worked in. The agent tested the two changes of variables with exceptional entries with a
program of its own, in 383 random models. A shorter form of it is now part of the finite check. It did not check the
November inputs, or the proofs in the cited notes beyond the statements used.

This is an AI review by the same model family. A reader from another model family is needed. Good points to attack are
the induction (11) at a level where a change of variables follows a step, the cost (12), and Lemma 3.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
