# Products of local fields up to dimension four, at each fixed degree

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D03.2.2, D04.2, D07.2 and D10.2.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 25 December 2026 UTC.
Input main **bb3044668f073ab7a7d6a5c0dda5e36255bf351a** with
[the step note](overlap_composite_step_dec25.md), blob **00e1f47fca40616f1b903db9a731aa1e24dd7e00**. Use
[connected (1)–(3)](overlap_division_connected_dec24.md),
blob **410a60374454c009fc491f795d845805283f7f17**,
[collision (1)–(11)](overlap_division_collision_dec24.md),
blob **ac6ed47efd644e24705294419e44df5f2dff848e**,
[scalar (1)–(7)](overlap_division_scalar_dec24.md),
blob **ada8435b94c8e452577f8dfbb943ba1707e3d01c**,
[birth (1)–(3)](overlap_division_birth_dec25.md),
blob **170603305e81144c98941902622042c53fb9ad61**,
[matching (1)–(13)](overlap_division_matching_dec25.md),
blob **061511da4e56bdaf8803377ff2c4d9539ff4e5ce**,
[density (1)–(3)](overlap_mixed_density_dec25.md),
blob **d9614d156fe8705e2ec60d5159c7d216ebeb1789**,
[current (1)–(4)](overlap_gram_current_dec25.md),
blob **7ecbab3ee4ef257b869ea60f1e3562b8c0e60005**,
[the hierarchy note](overlap_antiperiodic_hierarchy_dec25.md),
blob **d952bce1348f10fc89a440d6ccea41c82a26e0b8**,
[the volume note](overlap_antiperiodic_volume_dec25.md),
blob **d0b834d5678f515f8feec873a7cf4d8c76e14f85**, and
[the joint list](overlap_antiperiodic_tags_dec25.md),
blob **fdafd97543cebdd16c0a437fedc72612c0d62d51**.

The step note gives one renormalized field of dimension four with estimates uniform
in the depth. This note puts any fixed number of them together with currents and
bilinears. We define the products by subtractions at coinciding points, take the
cutoff limit at a fixed period, bound it independently of the period, take the
four-space limit and prove reflection positivity.

The degree is **fixed**. A field of dimension four does not get smaller at finer
levels, so there is no common radius of convergence here. All constants depend on the
degree. Spin is antiperiodic on all four axes from §5 on. Sections 1–4 hold for the
thermal signs too. The result is conditional on the packets cited and on their
November inputs. No grade is changed.

## 1. Labels, tests and one radius

Fix a degree $p$. A **label** $i$ has a kind, a reference vector and a profile $f_i$:

| Kind | Space | Dimension | Parity |
|---|---|---:|---|
| bilinear | $V_3$ | $3$ | even |
| current | $V_{7/2}$ | $7/2$ | odd |
| new | $V_4$ | $4$ | even |

The vectors have norm at most one. Profiles are smooth with compact support, measured
in $C^5$. Sets of at most $p$ labels are used. Put
$$
  \delta=\frac1{20p},\qquad \kappa_k=(2k-1)\delta\quad(1\le k\le p),\qquad
  \kappa_p<\tfrac1{10}.                                                    \tag{1}
$$
For a label set $I$ of size $k$ the arrays are linear functions of a function $\Phi$ of
all $k$ positions, with the norm (5) of the step note. We write $|G_s(I)|$ for the rooted
norm (1) of connected on the single set $I$, with radii one, cover exponent two and these
tests. By Lemma 3 (a) there, connected (2) and (3) hold with these tests. We use (3)
of connected only through its multilinear coefficients: a product of $m\ge2$ entries
with sets $I_1,\dots,I_m$ costs at most
$$
    p_s^{m-1}\prod_{j}|G_{s+1}(I_j)|,\qquad p_s\le P_\delta L^{\delta s}.      \tag{2}
$$
No smallness is needed for one coefficient, because each label occurs at most once.
To see this in connected §3, give every label a small nilpotent radius and undo it at
the end. The number of partitions of $I$ depends on $p$ only.

Three conventions. The supremum in the norm (5) of the step note is over positions in the
box hull of the descendants of the support of the entry, not over its whole short lift. The
anchor of a set is the average over its labels as in current §2, not the first one, so that
(5) and (6) below do not depend on the order of the labels. The stencils of $G_{pq}$ have no fermion slots, so the
count of raw slots in insertions §2 does not limit how many of them meet one flag. At most
$p$ do in one coefficient, or $C_p$ per flag in the filled torus of §5. Each costs a fixed
power of $x_s$, and $x_s^{C_p}e^{-cS_{x_s}^2}$ is bounded.

**Old sets.** If $I$ has no new label we keep the arrays of collision with their
subtractions, unchanged. Their bounds (3), (5), (8), (9), (11) hold for the present
tests. Indeed they use the test only through its value at the root and a first
difference, and Lemma 3 (b) for the diagonal. So $|G_s(I)|\le K_p$ for them, with
a decay that we do not need.

## 2. Arrays with a new label

**One label.** Let $v\in V_4$ be the reference vector. In the notation (10)–(12) of the
step note put
$$
 J_s^o(f)=a_0^4\,\big(\mathcal D_s^o\mathcal L_{s,0}(0,v,0)\big)(f).          \tag{3}
$$
Since $a_s^4=a_0^4L^{-4s}$, (11) there gives $\mathcal T_sJ_{s+1}=J_s$. By (12) there
with $\varepsilon=\delta/2$
$$
                     |J_s|\le K_1L^{\delta s/2}.                              \tag{4}
$$
At level $N$ this is the bare field: stencils (1) of the step note, and bilinear stencils
which its inverse matrices mix in, with the profile and its first derivative.

**Several labels.** Let $I$ contain a new label, $|I|=k\ge2$, and suppose the arrays of all
its proper subsets are known. In the first recursion $s$ runs down from $N-1$ to $0$,
with $Q_N=0$:
$$
 \begin{aligned}
  A_s&=\mathcal T_sQ_{s+1}+[\mathcal N_s(G_{s+1})]_I,\\
  z_s^o&=(\mathcal P\mathcal D_s^o)^{-1}\mathcal PA_s^o,\qquad
  Q_s^o=A_s^o-\mathcal D_s^o[z_s^o].
 \end{aligned}                                                               \tag{5}
$$
The bracket contains proper subsets of $I$ only, since it has at least two factors. In
the second recursion $s$ runs up from $0$, with $v_0=0$. At each child $u$ of $o$ put
$$
   v_{s+1}^u=L^{-4}\mathcal M_s^{-1}(v_s^o-z_s^o),\qquad
   G_s^o(I)=Q_s^o+\mathcal D_s^o[v_s^o].                                      \tag{6}
$$
If $I$ is odd use the odd forms of $\mathcal P,\mathcal D_s,\mathcal M_s$.

**Theorem 1.** *The arrays (6) obey the exact marked recursion
$G_s(I)=\mathcal T_sG_{s+1}(I)+[\mathcal N_s(G_{s+1})]_I$, and at level $N$ they are the
local stencils $\mathcal D_N^o[v_N^o]$. For $|I|=k\le p$*
$$
 \boxed{\ |Q_s(I)|+|z_s(I)|+|v_s(I)|+|G_s(I)|\le K_p\,L^{\kappa_ks}\ }
       \qquad(0\le s\le N),                                                  \tag{7}
$$
*with $K_p$ independent of $s$, $N$, the period and the root. In particular the arrays at
level zero are bounded. Those of $I$ depend only on the labels in $I$.*

*Proof.* By (11) of the step note, applied to (6),
$\mathcal T_s\mathcal D_{s+1}[v_{s+1}]=\mathcal D_s[v_s-z_s]$. Hence
$$
 \mathcal T_sG_{s+1}(I)+[\mathcal N_s]_I=A_s+\mathcal D_s[v_s-z_s]
        =Q_s+\mathcal D_s[v_s]=G_s(I).
$$
For the bound use induction in $k$. By (2) and the induction hypothesis the bracket in
(5) costs at most $C_pL^{(m-1)\delta s}\prod_jL^{\kappa_{k_j}(s+1)}$ with $\sum k_j=k$ and
$m\ge2$ factors. The exponent is at most $(m-1)\delta+(2k-m)\delta=\kappa_k$ per level. Old
sets have exponent zero, and (4) is better than $\kappa_1$. By (5) $\mathcal PQ_{s+1}=0$ at
every root. So Lemma 4 of the step note applies, and the $L^4$ children of a root give
$|\mathcal T_sQ_{s+1}|\le CL^{-2/5}|Q_{s+1}|$, with $C$ fixed before $L$ and
independent of $p$. The projection in (5) costs a fixed factor. Thus
$$
   |Q_s|+|z_s|\le CL^{-2/5}|Q_{s+1}|+C_pL^{\kappa_ks}.
$$
Take $L$ with $CL^{-2/5+1/10}\le\frac12$. This does not involve $p$. Then
$|Q_s|+|z_s|\le2C_pL^{\kappa_ks}$. Unroll (6): $v_s$ is minus the sum over $0\le t<s$ of
$\mathcal L_{s,t}z_t$ at the ancestors. By (12) of the step note with
$\varepsilon=\delta/2$ this is at most
$$
   \sum_{0\le t<s}B_{\delta/2}L^{\delta(s-t)/2}\,2C_pL^{\kappa_kt}
       \le C_p'L^{\kappa_ks}.                                                \tag{8}
$$
For odd $I$ the lifts decay. The last statement holds because (5) and (6) use subsets
of $I$ only. $\square$

The order of choices matters: $L,h$ are fixed before $p$. The constants $B_\varepsilon$
and $P_\delta$ depend on $p$ through $\delta$, and they are not needed for choosing $L$.

## 3. Scalars

Let $W_s(I)$ be the scalar extracted in the step $s+1\to s$, as in (1) of scalar. By
(7) and connected (2) its cost at a root is at most $K_pL^{\kappa_ks}$, with a new
$K_p$.

For $|I|=1$ subtract the whole scalar, as there. For an old set use (3) of scalar. For
$k\ge2$ with a new label let $z$ be the central site in the cell of the root and
subtract the value on the Taylor polynomial of **total order at most four**:
$$
 W^{\rm loc}(f_I)=W\big(\mathsf T_4\Phi\big),\qquad \Phi=\prod_{i\in I}f_i(y_i),
 \qquad \mathsf T_4\Phi=\sum_{\sum j_i\le4}\ \prod_{i\in I}p_{j_i}(f_i).        \tag{9}
$$
It vanishes if the supports of the profiles have no common point. If the support has no
short lift the subtraction is zero.

**Lemma 1.** *In physical units and for profiles in a fixed box $B$*
$$
  \sum_{\text{roots}}|(W_s-W_s^{\rm loc})(f_I)|\le C_{p,B}\,L^{-2s/5}
       \prod_{i\in I}\|f_i\|_{C^5}.                                         \tag{10}
$$

*Proof.* On a support of cover $n$ all positions are within
$D\le C(1+n)b_sa_s\le C(1+n)\rho_s$ of $z$, by (1) of tests. For $m\le5$ the derivatives
of order $m$ of $\Phi-\mathsf T_4\Phi$ are at most $C_pD^{5-m}$. For $m>5$ they are
bounded, since each position is differentiated at most five times. So the norm (5) of
the step note is at most $C_p(1+n)^5\rho_s^5$. Without a short lift $(1+n)\rho_s\ge c$, and the
direct bound is enough. A root contributes only within $C(1+n)b_sa_s$ of $B$. This gives
$C_Ba_s^{-4}(1+n)^4$ roots, and $e^{-2n}$ from the norm pays all powers of $n$. The
exponent of $L^s$ is $4-5\nu+\kappa_p\le4-\frac92+\frac1{10}=-\frac25$. $\square$

## 4. The renormalized products

At the bare level take the exponent
$$
 \mathcal E_N=\sum_o\Big(\sum_iJ_N^o(f_i)
     +\sum_{\substack{I\\|I|\ge2}}\big(\mathcal D_N^ov_N^o(I)\big)(f_I)\Big)
     -\sum_{s<N}\sum_IW_s^{\rm loc}(f_I),                                   \tag{11}
$$
where old sets have the terms of collision (6) and scalar (6). The **renormalized
product** of the labels is the coefficient of $\exp\mathcal E_N$ in which each label
occurs once, in source order, integrated with the full undivided polynomial and divided
by the original vacuum. Denote it by $\omega_{d,N}(f_1,\dots,f_p)$, and with an auxiliary
word $Y$ by $\omega_{d,N}(f_1,\dots,f_p;Y)$.

These statements are exact at each finite cutoff.

1. It is linear in each profile and each vector. A permutation of labels gives the sign
   of the odd ones. Leaving out a label gives the product of the others, by the last
   statement of Theorem 1.
2. Every term in (11) with $|I|\ge2$ is evaluated at one site: on $\prod f_i$, on one
   first derivative of it, or on derivatives of total order at most four in the scalar.
   So it vanishes if the supports have no common point. If the supports are **pairwise
   disjoint**, the product is the expectation of the ordered product of the single
   renormalized fields $\sum_oJ_N^o(f_i)-W(f_i)$. This is the consistency with separated
   points.
3. The subtraction for a set $I$ is a local field of dimension at most four of the same
   parity, or the identity. It has the $v_{i\mu}$ of the step note, that is
   $\lambda\lambda$ with a derivative on a profile. The coefficients are numbers which do
   not depend on the other labels or on $Y$.
4. If the labels are in two groups with supports on two sides of a plane, no set $I$
   with a term in (11) meets both. So $\exp\mathcal E_N$ is the product of two exponentials.
   The stencils of $K$ read the sites $o\pm\mu$. For $a_N$ small against the distance to
   the plane they stay on their side.

The scheme is fixed by the readings at level zero: $v_0(I)=0$ for $k\ge2$ and
$\mathcal PJ_0=a_0^4(0,v,0)$. By (3) this normalizes each new field at the fixed physical length
$a_0$. The bilinear part is set to zero at that length.

**Theorem 2.** *Fix the period $d$ and a level $s$. The density $\mathcal H_{s,N}$ of the
product at level $s$, divided by the vacuum, is bounded in $L^\infty$ by
$C_{p,s,d,B}\prod\|f_i\|_{C^5}$ for $N$ beyond the onset of target (2). On one
subsequence of cutoffs it converges in $L^1$ for all $s$, all $p$, all vectors and all
$C^5$ profiles, with all auxiliary histories from $s$ to $0$. The same limit is obtained
if the marks are born at a level $t(N)\to\infty$, $t(N)<N$.*

*Proof.* The coefficient is a finite sum over partitions of the labels. Each factor costs
at most $V_s$ times (7). The scalars of steps at or above $s$ cost $C_{p,B}$ by (10). The
pending ones cost at most $C_p\sum_{j<s}V_jL^{\kappa_pj}$ by the count of birth §3, with
the Taylor orders up to four. The unmarked part is that of density (1). This proves the
bound. Density §§2 and 3 then apply without change. They use only an $L^\infty$ bound, the
transfer of the entire ket, which does not see the marks, and a countable dense set of
profiles, here in $C^5$. Density §3 selects over all periods at once. So one sequence of
cutoffs serves all selected periods.

For the birth at $t$ we go through matching with a tilde for the start at $t$ and
$\omega_j=L^{-(t-1-j)/20}$. For $D^{(3)}$ and $D^{(7/2)}$ use matching (1). At $t-1$ both
columns $D^{(4)}$ satisfy the same three conditions of the step note, so
$\mathcal P\Delta D^{(4)}_{t-1}=0$. By (7) there and Lemma 4 the difference of the left
sides of (7) costs $CL^{-4-4/5}\|\Delta D_{j+1}^{(4)}\|$. The same holds, up to
$CL^{-5}\omega_j$, for $\Delta\beta,\Delta\beta'$ and $\Delta M^{(4)}_j$. The extra terms
are $P_4\Delta D^{(3)}(1)\beta$ for $M^{(4)}$ and $P_3\Delta D^{(3)}(\ell_\mu)\beta$ for
$\beta'$. There is none for $\beta$. So
$\|\Delta D_j^{(4)}\|\le CL^{-4/5}\|\Delta D_{j+1}^{(4)}\|+(C/L)\omega_j\le C\omega_j$. Telescope
the lifts with the bound (12) of the step note on both sides of the changed factor:
$$
 \|\Delta\mathcal L_{j,i}\|\le C_\varepsilon L^{\varepsilon(j-i)}
     \sum_{i\le l<j}\omega_{l+1}\le C_\varepsilon'L^{\varepsilon(j-i)}\omega_j .  \tag{12}
$$
The sum is geometric. Now (5) for the difference has the forcing of (2) with one
differenced factor, and $\Delta(\mathcal P\mathcal D)^{-1}$ and $\Delta\mathcal D$ on the
old coordinates. By induction in $k$ all differences are at most
$C_pL^{\kappa_kj}\omega_j$. For the first recursion this uses
$CL^{-2/5+1/10+1/20}\le\frac12$. For the second it uses (12) and $\omega_t\le\omega_s$ for
$t\le s$. The scalars of the common steps cost
$C_{p,B}\sum_{j<t}L^{-2j/5}\omega_j$, and those of the higher steps
$C_{p,B}\sum_{j\ge t}L^{-2j/5}$. Both are at most $C_{p,B}L^{-(t-1)/20}$. So the densities
at a fixed level $s$ differ by at most $C_{p,s,d,B}L^{-(t-1-s)/20}$.

A birth at $t<N$ needs the readings of the stencils on the measured letters of width
$M=L^{N-t}$, with the good indicator. The step note states them for the bare letters. The
proof of Lemma 1 (c) there uses only that the diagonal blocks of the band projection are
even in the momentum. By bands (2)–(3) they are $1/(1+v_M\cdot v_M)$ and
$v_M\cdot v_M/(1+v_M\cdot v_M)$, where the alias sum $v_M$ is odd for every $M$. So the linear
test has no first-order correction. The first step from $t$ is birth §2 with Lemma 2 there,
whose inputs from the ends note are uniform in $M$. $\square$

**Elementary fields and measured links.** The operator bound (2) of birth holds at fixed
degree with $C_p(V_tL^{\kappa_pt})^p\le e^{CV_t}$ for large $t$. The slots of
the new stencils are centered with the actual rows, as there. The family, raw and sewing
notes use the marks only through this bound, through the density, and through the gauge
invariance of each stencil with its mask. The last holds for $G_{pq}$, where the color is
contracted at one site, and for $K$, where it is contracted through the adjoint link. So
their joint limit, and the factorization (1) of the joint list, hold with new labels.

## 5. A bound independent of the period

From here on spin is antiperiodic on all four axes. The step note uses the local facts of
linear, insertions, inverse and the ends and bands notes. They hold by item 3 and §§2–3 of
the hierarchy note, or because they are statements on the flat lift with no use of the
character. It also uses the leading action in
[charged powers §§1–2](overlap_charged_powers_dec25.md), blob
**0becea78f48aaa7516c8513f9be4e1d338b00cfa**. The hierarchy note §5 does not transfer the results of
the charged notes. In these two sections, however, the character enters only through signs
on recorded paths, which hierarchy §2 covers. So they hold here.

Use the cells of volume §1, with side $\ell$ and margin $\delta_0$ in place of $\delta$
there. Put $p$ labels $(\nu,c)$ in **every** cell $c$, with profiles of $C^5$ norm at most
one. The total degree is $pM^4$ and grows with the volume, so Theorem 1 cannot be used
directly. It is used for sets in one cell. Sets that meet several cells pay by their
length.

Evaluate the arrays on the profiles, as in volume §2. Sets without a new label use the
arrays of collision, as in §1. Let $m(I)$ be the number of cells
that meet $I$. An evaluated entry with label set $I$ is zero unless its descendants
meet $m(I)$ sets at mutual distance at least $2\delta_0$. So its cover satisfies
$$
        n\ge c_0\,(m(I)-1)\,L^{19s/20},\qquad c_0=c_0(\delta_0)>0,              \tag{13}
$$
up to a fixed constant that is absorbed for $s\ge s_0$. For $m(I)\ge2$ all terms
$\mathcal D_s[z],\mathcal D_s[v]$ vanish on the profiles, and the exact recursion of the
evaluated arrays is the marked one with input zero at level $N$.

Let $\kappa_*=\kappa_p+2\delta$ and give each label the radius
$$
     r_s=r\,L^{-\kappa_*\max(s,s_0)} .                                          \tag{14}
$$
Let $g_s$ be the rooted sum over all sets with $m(I)=1$ of evaluated costs times radii, and
$q_s$ the same for $m(I)\ge2$. The sums over sets are inside the supremum over roots.

**Theorem 3.** *There are $s_0$, $r>0$ and $C$, depending on $p$, $\ell$, $\delta_0$ and not
on $d$ or $N$, with*
$$
   g_s\le Cr\,L^{-2\delta\max(s-s_0,0)},\qquad
   q_s\le Cr\,\exp(-c_1L^{19s/20})\quad(s\ge s_0),\qquad q_s\le Cr\quad(s<s_0). \tag{15}
$$

*Proof.* A set in one cell has at most $p$ labels, and its arrays are those of Theorem 1.
Use one more unit of the cover exponent, which the linear and nonlinear operations supply
at each step. It sums over the cells near a root, as in volume §2. So
$g_s\le C_p\sum_{k}r_s^kL^{\kappa_ks}$, which is the first bound.

Let $s\ge s_0$. The marked recursion for $m(I)\ge2$ has a linear term with input $q_{s+1}$
and products of at least two entries. Pass from the output exponent four to exponent two.
By (13) this gains $\exp(-2c_0(m-1)L^{19s/20})$. The change of radii from $r_{s+1}$ to $r_s$
costs $L^{\kappa_*|I|}\le L^{2\kappa_*p(m-1)}$, and the rough linear bound is $CL$. The
products cost at most $p_s(g_{s+1}+q_{s+1})^2$ by connected (2), if
$p_s(g_{s+1}+q_{s+1})\le\frac12$. Hence
$$
  q_s\le\sup_{m\ge2}L^{2\kappa_*p(m-1)}e^{-2c_0(m-1)L^{19s/20}}
         \Big(CL\,q_{s+1}+p_s(g_{s+1}+q_{s+1})^2\Big).
$$
Take $s_0$ so large that the supremum times $CL$ is at most $\frac14e^{-c_1L^{19s/20}}$ for
$s\ge s_0$, with $c_1=c_0$. Since $p_s\le P_\delta L^{\delta s}$ and
$g_{s+1}\le CrL^{-2\delta(s-s_0)}$, a small $r$ gives the smallness condition for all
$s\ge s_0$. The induction starts from $q_N=0$ and proves the second bound.

For $s<s_0$ the radii are constant. Then
$q_s\le CL\,q_{s+1}+p_s(g_{s+1}+q_{s+1})^2$ for $s_0$ steps with bounded $p_s$. Take $r$ small
once more, depending on $s_0$. $\square$

*Scalars.* A set in one cell has the remainder (10), at most $C_p$ per cell. A set with
$m(I)\ge2$ has no subtraction. To read all levels at the one radius $r_{s_0}$, its scalars
at level $s\ge s_0$ are multiplied by $L^{\kappa_*(s-s_0)|I|}$. Half of the exponent in (13)
pays this, after $s_0$ is increased if necessary. So by (15) they cost
$CV_s\exp(-\frac12c_1L^{19s/20})$, up to $CV_s$ for the finitely many $s<s_0$. The sum over levels
is at most $C_{p,\ell,\delta_0}d^4$. Pending scalars below a level $s$ cost $C_{p,s}V_s$.

At an observing level $s>s_0$ the arrays are controlled at $r_s$. To read them at $r_{s_0}$
too, use half of the exponent for $m(I)\ge2$. For $m(I)=1$ the cost is at most
$L^{\kappa_*p(s-s_0)}$, a constant for each cell that depends on $s$.

So the density of the filled torus satisfies (4) of volume, with $r_{s_0}$ in place of
$r/8$ and constants that depend on $p,\ell,\delta_0,s$ only: a fixed factor for each cell.
The proof of (5) there is unchanged.

**Theorem 4.** *Let $A$ be a word of at most $p$ labels of the three kinds with profiles in
one cell at distance at least $\delta_0$ from the faces, and an auxiliary factor $Y$ as in
volume §1. For all selected $d\ge2\ell$*
$$
 \boxed{\displaystyle\ |\omega_d(A)|\le\kappa(s,p,\ell,\delta_0)\,\|Y\|_{L^1}
      \prod_{\nu}\|f_\nu\|_{C^5}\ }                                          \tag{16}
$$
*with $\kappa$ independent of $d$. The limit $d\to\infty$ exists on one subsequence of
periods for all these words, all profiles and all levels, after the cutoff limit. With
elementary fields, measured links and gauge averages the bound (3) and the limit (4) of
the joint list hold with new labels.*

*Proof.* The chessboard estimate (6) of volume uses reflection positivity on each axis,
proved in §6 below, and the bound of the filled torus. Then volume §4 and joint list
§§2–4 apply, with $C^5$ in place of $C^4$. $\square$

**Distributions.** By (16) and a Fourier series in a box, the products extend to smooth
functions of all positions, with a fixed seminorm of order at most $10p+2$, as in family
§3. For the cutoff limits the constant does not depend on $d$. At a finite cutoff only the
bound of Theorem 2 is proved, and its constant depends on $d$: the chessboard estimate
needs positivity, which we have for the cutoff limits only. The extension includes
coinciding points, in the scheme of §4.

## 6. Reflections and signed permutations

**The action on $V_4$.** Let $\epsilon_\mu=-1$ on the reflected axis and $+1$ on the
others, $\epsilon_{\rho\sigma}=\epsilon_\rho\epsilon_\sigma$, and $S=C\gamma_4$. By
current §1 the multiplicative reflection acts on the coefficients of (1) of the step
note, with complex conjugation of the numbers and reflection of the site, by
$$
   G_{pq}\mapsto\epsilon_p\epsilon_q\,G_{pq},\qquad
   K_{\alpha\beta\mu}\mapsto-\epsilon_\mu\,S_{\alpha\alpha'}S_{\beta\beta'}
          K_{\alpha'\beta'\mu}.                                             \tag{17}
$$
The minus sign is $\mathrm i^2$ from the two slots, whose order is kept: the reflection is
multiplicative on the letters and the reversal of the fields is in the conversion (3) of
current. A clover has a real component vector. The centered difference changes sign on
the reflected axis. The good indicator is invariant.

**Equivariance.** Average the placements as in current §2 and hierarchy §4. Then
$\mathcal T_s$ and $\mathcal N_s$ commute with the action. So do the readings
$P_3,P_4$ and the functions $\ell_{i\mu}$ up to the sign $\epsilon_\mu$. The three
conditions that determine $D_s^{(4)}$ and its matrices are covariant, and the solution is
unique. So $D_s^{(4)},M_s^{(4)},\beta_s,\beta_s'$, the lifts, $z_s$ and $v_s$ are
covariant. The central site is fixed and (9) is covariant, because the total order is
preserved. This is relation (1) of current for sets with new labels. By item 4 of §4 no
subtraction meets both halves. So (2), (3) and §4 of current hold with the birth at
$t(N)$ and Theorem 2 in place of density (1).

**Theorem 5.** *At each period and for each axis the limiting reflected matrix on words
of the three kinds of labels at a positive distance from the plane, with buffered
auxiliary words, is positive semidefinite in both parities. The four-space functional
of Theorem 4 has this property in the half space above each plane
$x_\mu\in(\mathbb Z+\frac12)a_0$. For the time axis the elementary fields and measured links are
included. The four-space functional is invariant under $a_0\mathbb Z^4$ and under proper
signed permutations about the points of $((\mathbb Z+\frac12)a_0)^4$, acting on $V_4$
through its indices.*

*Proof.* At a fixed period this is current §4 for time, and hierarchy §4 for the other
axes by conjugation with $U_\mu$. The bounds needed at finite cutoff are at fixed degree. The
error in division (4) is $2^{-(N-j)}$ times a constant $e^{CV_t}$ of the birth, which tends
to zero for the $t(N)$ used there. The limits in $d$ follow from Theorem 4, and joint
list §5 for the elementary fields. $\square$

**Corollary (adjoints).** *Let $F$ be a word in the three kinds of labels and buffered
auxiliary words, with compact support, also with coinciding points. For every axis and every
plane $q\in(\mathbb Z+\frac12)a_0$, also one that meets the support,*
$$
              \omega_\infty(\Theta_qF)=\overline{\omega_\infty(F)} .            \tag{18}
$$

*Proof.* Take a plane $q'$ of the same axis below the support, with the margins of Theorem 5.
The reflected form on $\{1,F\}$ is positive semidefinite, so it is Hermitian. For even $F$ this
is (18) for $q'$. For odd $F$ both sides are zero. Then use
$\Theta_q=T_{2(q-q')}\Theta_{q'}$ and the invariance under $a_0\mathbb Z^4$. $\square$

With elementary fields or measured links this proof gives (18) for the time axis and planes
below the support, by Theorem 3 of the joint list.

*Joint tests.* Positivity extends to smooth functions of all positions with compact support in
the half space. Multiply the Fourier series by a product of cutoffs supported in the half.
Each term is then a product of profiles there, and (16) sums the series.

There is no circle between Theorems 4 and 5. Positivity at a fixed period uses Theorem 2
only, at the total degree $pM^4$ of the filled torus. The definitions (3), (5), (6), (9) do
not depend on the degree, so the same products occur at every degree.

## 7. What this gives

* **D03.2.2.** The family is the identity, the bilinears, the currents and all
  gauge-invariant fields of dimension four, that is every gauge-invariant local field of
  dimension at most four and their derivatives. They have uniform seminorms, extensions to
  coinciding points in one scheme, a normalization at one physical length and agreement
  with the separated products, on the fitted trajectory. The normalization is a choice of
  scheme. It is not derived from a Ward identity, and the new fields are not identified with
  products of the elementary fields.
* **D04.2 and D10.2.** One sequence carries all fixed degrees of this family with the
  elementary fields, measured links and gauge averages. It is taken on the trajectory of
  [common §1](overlap_antiperiodic_common_dec25.md),
  blob **7b906167516995dad0b39bbe0d74309ae5ea4eb4**. There $L$ is chosen first, large enough
  also for the step note and this note, and $x_*$ lies in the set of full measure. So the
  renormalization scale is fixed by (1) of common and by local Ward (10). For the cutoff
  limits the bounds do not depend on the volume. The order is cutoff first, then volume.
* **D07.2.** Reflection positivity on the same functional, at a positive margin and with
  buffered auxiliary words. Elementary fields and measured links are included on the time
  axis only.

It does **not** give the following.

* Fields of dimension above four that are not derivatives, for example $\lambda DF$ or
  four gluinos. The [scope review](overlap_composite_scope_dec25.md) finds that "all
  derivative and gauge composites" in D03.2.2 includes them. So **none** of the four gates
  above is complete, and the items above describe partial results.
* That the 24 antisymmetric fields $K$ are the derivatives of the renormalized bilinears.
* A bound uniform in $d$ at a finite cutoff, or uniform as the observing level $s$ grows.
* Center flux other than the trivial one. By common §4 it is not part of the functional.
* A radius of convergence, or a bound uniform in the degree.
* The equations of motion for the products, a contact of an equation row with a new
  field, a transformation law or a current algebra.
* A conserved current or stress tensor. The scheme respects signed permutations, not
  continuous rotations.
* The power of the logarithm by which a field of dimension four is rescaled. We only
  show that its growth is below every power of the spacing.
* Uniqueness of the limit, a nontrivial connected product, or any statement on thermal
  spin that is uniform in the volume.

## 8. Finite check

    python3 -I -B -W error check_overlap_composite_products_dec25.py

The [checker](check_overlap_composite_products_dec25.py) tests finite statements only.

* The recursions (5) and (6) on a small linear model with random maps, two-factor
  products and two children per root. They reproduce the marked recursion, start from local
  stencils, do not depend on the order of the labels, and vanish on separated supports. The
  model has one constant reading and one matrix per step. It has no linear readings, no
  $v_{i\mu}$, no $\beta_s,\beta_s'$, no odd sets and no old sets.
* The exponents in (1), (7), (8) and (10), and the two recursions with all bounds
  saturated and two-factor products, for degrees up to eight. The constants do not change
  with the number of levels. For (12) only the geometric sum of the $\omega_j$ is tested.
* The recursion of Theorem 3 with all bounds saturated for degrees two and four, including
  the choice of $s_0$ and $r$, which do not change with the number of levels. The count
  (13) and the scalars at a common radius are not tested.
* The order of the Taylor remainder in (10) for a product of three exponentials. Only values
  are tested, not the norm with derivatives.
* The action (17) for the time axis at one root, on SU(2) clovers and on the bilinear
  stencil with ordered letters. This tests the signs and the reflected links. It holds for
  other matrices than $C\gamma_4$ too, so it does not test that choice.

It does not test an estimate of the packets, a limit or an interacting integral.

## 9. Review

A separate agent of the same model family as the author read this note against its cited
sources, with the task of finding errors. It is an AI review and it shares blind spots with
the author. It re-derived Theorems 1–5 and Lemma 1 by hand, given the step note, and found
no blocking error. It ran its own finite models: the recursions for even sets with linear readings,
$\beta_s,\beta_s'$ and three factors, the matching of two starts, Theorem 3 up to degree
eight, and (17) on all four axes.

It found one claim that was not proved, and exclusions missing from §7. The bound on the
distributions was claimed at finite cutoffs with a constant independent of $d$. This is
withdrawn in §5. The conventions in §1, the
birth at $t<N$, the transfer of charged powers, the change of radius at the observing level
and three exclusions in §7 were added after its report. It made sixteen deliberate changes
to a copy of the first version of the checker, and fourteen were caught. On the present
version thirteen are. The three that pass do not falsify the statements tested.

It did not read the November sources, the inherited note, the gram plane note, or more than
a few lines of the antiperiodic Ward note. It read division small, division local and the
ends note only in part. That the November prescription is closed under signed permutations
was only read, not derived. It then re-read the changed parts, and has not seen the wording
that followed from that. It did not judge a grade.

A [scope review](overlap_composite_scope_dec25.md) by another agent of that family read the
two notes at the blobs pinned there. It found no mathematical error and judged all four gates
partial. The corollary (18), the joint tests, the sentences on the single sequence of cutoffs
and on the scale, and three changes of wording follow its §§7–8. It has not seen this text.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
