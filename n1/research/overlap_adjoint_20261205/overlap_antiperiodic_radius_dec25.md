# All degrees at one physical radius, uniformly in the volume

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C14.2 and C18.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 25 December 2026 UTC.
Input main **9b72af1a1ed5d32b17979a72bc2e566fa7ef23d9** and commit **7dc983653a974bdb4e2f5b0045657d645eb26529**, since merged as
[pull request 841](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/841). Use
[the volume note](overlap_antiperiodic_volume_dec25.md),
blob **d0b834d5678f515f8feec873a7cf4d8c76e14f85**,
[the hierarchy note](overlap_antiperiodic_hierarchy_dec25.md),
blob **d952bce1348f10fc89a440d6ccea41c82a26e0b8**,
[the transfer note §4](overlap_antiperiodic_transfer_dec25.md),
blob **1a67011c9425be742cd5cff4acbcb73e3a67962d**,
[the joint list](overlap_antiperiodic_tags_dec25.md),
blob **fdafd97543cebdd16c0a437fedc72612c0d62d51**,
[connected (1)–(3)](overlap_division_connected_dec24.md),
blob **410a60374454c009fc491f795d845805283f7f17**,
[tests §§1–3](overlap_division_tests_dec24.md),
blob **91e6fc7d795a6984db065e1c4855a78dffcd575b**,
[linear (1)](overlap_division_linear_dec24.md),
blob **46cb5a1bb46922831f48fca12c52cc5c390f9c41**,
[insertions §2](overlap_division_insertions_dec24.md),
blob **580320f6fd4bbbce6466c0472710532b7ed59b82**,
[collision (1)–(11)](overlap_division_collision_dec24.md),
blob **ac6ed47efd644e24705294419e44df5f2dff848e**,
[scalar (1)–(5)](overlap_division_scalar_dec24.md),
blob **ada8435b94c8e452577f8dfbb943ba1707e3d01c**,
[birth (2)](overlap_division_birth_dec25.md),
blob **170603305e81144c98941902622042c53fb9ad61**,
[density (1)–(3)](overlap_mixed_density_dec25.md),
blob **d9614d156fe8705e2ec60d5159c7d216ebeb1789**,
[target (2),(4)](overlap_division_target_dec24.md),
blob **6936a3f4221a396b3ca9ba879d862c113940fb99**,
[witness §2](overlap_spectrum_witness_dec25.md),
blob **61ee13bc568520a84892bd829d403877153cc183**, and
[continuation (4)](overlap_division_continuation_dec25.md),
blob **bd2785fc5830c219a381d9bb9764159d89393331**.

The volume note bounds a product of $p$ currents and bilinears independently of
the period, for each fixed $p$. The norm of the ultraviolet induction adds the
absolute coefficients of **all** degrees at one fixed physical radius. The
[scope review](overlap_antiperiodic_scope_dec25.md),
blob **ebb0fea10dba4e89ffc277a959e308536900828f**, names this as the missing
estimate for C14.2 and C18. We prove it, for the limits and at finite cutoff.

Spin is antiperiodic on all four axes. The result is conditional on the packets
cited and on their November inputs. Two of these inputs carry the whole result and
are named in §7. No grade is changed here.

## 1. The norm and the statement

A **label** $j$ is one of the 24 currents or six bilinears, with a unit orientation
and a $C^4$ profile $f_j$. For a finite ordered list $\Lambda$ of labels let
$O_I$ be the ordered product of the labels in $I\subset\Lambda$ at the birth
$t=N$, with all prescriptions of birth §1 and density §1: the inverse matrices, the
degree-two initial terms of collision (6), the complete degree-one scalar and the
subtractions of scalar (3). Put
$$
 F_{d,N}=\sum_{I\subset\Lambda}\eta_I\,\omega_{d,N}(O_I),\qquad
 \|F_{d,N}\|_{\rho}=\sup\sum_{I\subset\Lambda}
          \Big(\prod_{j\in I}\rho q_j\Big)|\omega_{d,N}(O_I)| .        \tag{1}
$$
The supremum is over all finite lists with profiles in a fixed closed cube $K$ and
$\|f_j\|_{C^4}\le1$, and over $q_j\ge0$ with $\sum_jq_j\le1$. Labels may repeat
and supports may overlap. This is the norm $\|F_N\|_{\rm phys}$ of continuation (4)
at total radius $\rho$. The periods $d$ are the selected ones, with their one
$w_0$, and $N$ runs in the cutoff sequence of target §2. Each later selection of
the packets, in density §3 and in continuation §4, is a subsequence of it. A
**limit** $\omega_d$ is one along any subsequence on which density §3 converges at
$d$. The constants below do not depend on this subsequence.

**Theorem 1.** For every closed cube $K$ there are $d_K$, $\rho_K>0$ and $C_K$, and
for every selected $d\ge d_K$ a number $N_K(d)$, such that
$$
 \boxed{\displaystyle
  \sup_{d\ge d_K}\ \sup_{N\ge N_K(d)}\|F_{d,N}\|_{\rho_K}\le C_K .}     \tag{2}
$$

From $d_K$ on, $K$ fits into one cell of §3. There are finitely many smaller selected
periods. At each of them the first line of density (1) bounds the norm at the larger
radius $r/8$, beyond the onset there. So (2) holds for all selected $d$, with a
larger $C_K$.

## 2. A bounded radius in every cell

Use the cells of volume §1, with a fixed side $\ell$ and margin $\delta$, and a
selected period $d=M\ell$ with $M$ even. The proof needs marks in all $M^4$ cells.
Let $\Lambda$ be a finite list in which each label $j$ belongs to a cell $c(j)$,
with $\|f_j\|_{C^4}\le1$ and support in that cell at distance at least $\delta$ from
its faces. Give it a radius $r_j\ge0$ such that
$$
              \sum_{j:\,c(j)=c}r_j\le r\qquad\text{for every cell }c .   \tag{3}
$$
Nothing is assumed on the number of labels, in a cell or in total. The volume
note uses the same radius for a fixed number $p$ of labels per cell and lets its
constants depend on $p$. We follow it with (3). In this section constants depend on
$\ell,\delta$ and the fixed data of the packets, never on the labels, $d$ or $N$.

[Budgets §§1–3](overlap_volume_budgets_dec25.md),
blob **fd84a94685459f8da0c429c35ae15c2420ed364c**, proves the bounds of Lemma 2 and the
scalar bound behind Lemma 3 for weights that sum to one in every tile, and says that
"any one character may be used" there. So this section has independent support in
the repository. We give the proof for the present norm and margins.

**Evaluated arrays.** An entry $i$ of a marked array with label set $I$ and
support $X_i$ is a multilinear function of the profiles in $I$ (tests §1). Its
**evaluated** entry is its value at the given $f_j$, $j\in I$. Let $c_i^{\rm ev}$ be
the cost of the evaluated entry in the slot weights, six derivatives and
exceptional values of connected (1). No supremum over profiles is taken. With
$r_{s,I}=\prod_{j\in I}r_jL^{2s/5}$ put
$$
 |G|^{\rm ev}_s=\sup_o\sum_{I\ne\varnothing}r_{s,I}
        \sum_{\substack{i\ \mathrm{at}\ o\\\mathrm{carrying}\ I}}
             e^{2n_{b_s}(X_i)}c_i^{\rm ev}.                            \tag{4}
$$

**Lemma 1.** *(a) Evaluation commutes with the maps $\mathcal T_s,\mathcal
U_s,\mathcal N_s,\mathcal V_s$. (b) Both lines of connected (2), and (3) there,
hold for the norm (4), with constants of the same kind. (c) An evaluated entry
vanishes unless the microscopic descendants of $X_i$ meet $\operatorname{supp}f_j$
for each $j\in I$. This passes to outputs and extracted scalars. If it does not
vanish, the distance from its root to each cell $c(j)$ is at most
$C(1+n_{b_s}(X_i))$.*

*Proof.* (a) The step acts on slots, links, tests and supports. The profiles are
parameters, and the coefficient of a product is the product of the coefficients
on disjoint label sets.

(b) We go through connected §3. It uses the following about its inputs.
First, the bounds of a coefficient in the slots, links and moments. For an
evaluated entry these are $c_i^{\rm ev}$. The clause there on merged tests is
needed only to control a supremum over profiles, and there is none here. Second,
the sum over all entries that hit a given site. It is obtained from the rooted sum
(4), by counting at most $C(1+b)^4(1+n)^4$ roots. The sum over label sets is inside
the supremum over roots, in connected (1) as in (4). Third, products vanish on a
repeated label. The majorant drops this restriction and sums over **independent**
label choices at each vertex. For a product of $k$ entries the sum over the
union of label sets is then at most the product of the $k$ separate sums. Fourth,
the slots in one nonzero product are distinct. This concerns the slots and not
the labels. In a raw failure the bound of twelve raw slots per root in
insertions §2 limits the number of marked factors there, for any number of labels.
Thus the number of labels and the sum of all radii do not occur, and the
smallness condition $p_s|G|\le\frac12$ is a condition per root. The linear line
is the first line of linear (1) at one root with its label sets summed, times the
$L^4$ children. It uses no reading. (c) The first statement is tests §1. A
descendant of $X_i$ is within $C(1+n)b_sa_s\le C'(1+n)$ of the root. $\square$

**Lemma 2.** *There are $K_1$ and $r_1>0$ such that for all lists with (3) and
$r\le r_1$, and all $s$, with $\gamma=1/25$,*
$$
 |J_s|^{\rm ev}_s\le K_1r\,L^{-9s/100},\qquad
 |H_s|^{\rm ev}_s\le K_1r^2L^{-2\gamma s},\qquad
 |G_s|^{\rm ev}_s\le K_1r\,L^{-\gamma s}.                                  \tag{5}
$$

*Proof.* *Degree one.* The entry $J_s^o$ reads only the microscopic cell below $o$.
Its diameter is at most a fixed multiple of $a_s$, so it meets at most a fixed
number of cells $c$. By collision (3) for one label the cost of label $j$ is at
most $C_Jr_jL^{-9s/100}$. Sum over the labels of these cells and use (3).

*Degree two.* Apply collision (4)–(9) to the list of two labels $i,j$. The maps
are linear in each label. By connected (3) with one designated input for each,
the source term is at most $p_sC_J^2r_ir_jL^{-18s/100}$ up to a constant, and the
recursions (5) and (8) there are linear. So the pair costs at most
$Cr_ir_jL^{-2\gamma s}$, with no smallness condition, at any fixed larger cover
exponent. Use the exponent three. By (c) the factor $e^{-n}$ which this leaves is
at most $C\exp\{-c(R_i+R_j)\}$, where $R_i$ is the distance from the root to
$c(i)$. By (3)
$$
 \sum_{i,j}r_ir_j\,e^{-c(R_i+R_j)}
     \le\Big(r\sum_{c\ \mathrm{cells}}e^{-cR_c}\Big)^2\le C_\ell\,r^2 .     \tag{6}
$$
The coordinates $z_s,v_s$ of collision (4)–(8) are numbers which do not see the
profiles, so (c) does not apply to them. They enter only as $D_sz_s$ and $D_sv_s$,
which evaluate both profiles at one site. These vanish for labels in different
cells, and for one cell the sum over the pairs that are live below $o$ is at most
a constant times $r^2$.

*Higher degrees.* Collision (10)–(11) use only the two rough lines of connected
(2) and the two bounds just proved. The linear factor at degree at least three is
$CL^{1-6/5}$ by the change of the radii $r_jL^{2s/5}$. By Lemma 1 the induction
runs in the norm (4), for $r\le r_1$. $\square$

**Lemma 3.** *For lists with (3) and $r\le r_2$ the scalars satisfy, at the physical
radii $r_j/8$,*
$$
 \sum_{0\le s<N}\|W_s-W_s^{\rm loc}\|_{\rm phys}\le C\,r^2\,d^4 ,\qquad
 \|W_s^{\rm loc}\|_{\rm phys}\le C(r+r^2)V_s .                          \tag{7}
$$
*Here $W_s^{\rm loc}$ includes the whole degree-one scalar.*

*Proof.* The degree-one scalars are subtracted completely. *Label sets in one
cell.* By the compatibility under restriction in collision §3 their coefficients
are those of the list of this cell alone. Its radii have sum at most $r$. So the
**unevaluated** estimates collision (11) and scalar (5) apply, with the cell as
box $B$. They are uniform in the number of labels and give $C_\ell r^2$ for each
of the $M^4=d^4/\ell^4$ cells. *Label sets that meet two cells.* Here
$W^{\rm loc}=0$, since scalar (3) uses the Taylor terms of all profiles at one
site. By (5) and the two lines of Lemma 1, as in scalar (2),
$|[W_s]_{\ge2}|^{\rm ev}_s\le Cr^2L^{-\gamma s}$. The descendants of the support
meet two sets at distance at least $2\delta$, so $1\le(C(1+n)\rho_s/\delta)^4$
with $\rho_s=L^{-9s/10}$. The change to the physical radii gains $L^{-4s/5}$ at
least. With $V_s=(n_0dL^s)^4$ roots
$$
 \|W_s\|_{\rm phys}\le C\,r^2\,d^4\,
     L^{(4-\frac{36}{10}-\frac45-\frac1{25})s}=C\,r^2d^4L^{-11s/25}.
$$
Sum over $s$. *The local terms.* The count of birth §3 is per root. It sums over
the labels that are live near the root, at total radius $Cr$. $\square$

**Proposition 4.** *Let $\mathcal H_{s,N}$ be the density of density §1 at level
$s$. For $r\le r_3$, all lists with (3), all selected $d\ge2\ell$ and all $N$
beyond the onset of target (2),*
$$
 \Big(\prod_{j\in\Lambda}\frac{r_j}8\Big)\,
   \big\|\mathcal H_{s,N}\big((f_j)_{j\in\Lambda}\big)\big\|_\infty
     \le\exp\{Cr^2d^4+k_sV_s\},\qquad k_s=C(1+x_s)+w_0L^{-4s}.          \tag{8}
$$

*Proof.* This is the first line of density (1) with (5) and (7) in place of
collision (11) and scalar (5). The marked increments cost $CrV_s$ in the logarithm
and in the packing, by the sum over roots of (5). The scalars cost (7), at
levels $j<s$ for the pending ones, where $\sum_{j<s}V_j\le V_s$. The unmarked
part and the vacuum are unchanged. $\square$

Equation (8) replaces volume (4). The constants there depend on $p$. Here all
dependence on the labels is in the product on the left.

## 3. Factorial growth of the limits

**Theorem 2.** *For every closed cube $K$ and level $s$ there are constants
$C,A$ such that for all selected $d\ge d_K$, all $p\ge0$, all labels $1,\dots,p$
with profiles supported in $K$, and every coefficient $Y$ of level-$s$ reads in
$K$ as in volume §1,*
$$
 \boxed{\displaystyle
 |\omega_d(O_1\cdots O_p\,Y)|\le C\,A^p\,p!\;\|Y\|_{L^1}
        \prod_{\nu=1}^p\|f_\nu\|_{C^4}.}                                \tag{9}
$$
*The same holds for $\omega_\infty$.*

*Proof.* Choose the cell and the faces as in volume §4 so that $K$, with its
reads, lies in one cell at margin $\delta$ and $Ba_s$. Let $d_K$ be twice its
side $\ell$. Normalize the profiles. Split $Y$ into its two parities; for one of
them the word is zero. Let $A_0$ be the word and fill the torus with its
reflected images $A_0^{(c)}$. The images of the marks are labels of the same
kind, and the images of the profiles have the same $C^4$ norm. Give each of the
$pM^4$ labels the radius $r_j=r/p$ with $r=\min(r_1,r_2,r_3)$. Then (3) holds.
The joint list has the coefficient $\prod_cA_0^{(c)}$: the diagonal terms of
collision (6) and the subtractions of scalar (3) vanish for label sets that meet two
cells, so the prescriptions of the joint list are those of the separate cells.
Pair (8) with the factors $Y^{(c)}$ and integrate as in volume (5):
$$
 \Big|\omega_d\Big(\prod_cA_0^{(c)}\Big)\Big|\le
  \Big[\Big(\frac{8p}r\Big)^p e^{E}\,\|Y\|_{L^1}\Big]^{M^4},\qquad
   E=Cr^2\ell^4+k_s(n_0L^s\ell)^4 .                                     \tag{10}
$$
The number $E$ does not depend on $p$ or $d$. By the chessboard estimate (6) of the
volume note, with the identity in the other cells, $|\omega_d(A_0)|$ is at
most the bracket. Use $p^p\le e^pp!$. So (9) holds with $C=e^E$ and $A=8e/r$. The
bound passes to $\omega_\infty$ by volume §4. $\square$

The word with several marked cells is no more difficult. For words $A_c$ with $p_c$
marks at margin $\delta$ in distinct cells $c$ of one grid, (6) there gives
$\prod_cCA^{p_c}p_c!\,\|Y_c\|_{L^1}$. This does not depend on the distances
between the cells.

**Corollary.** For $\rho\le1/(2A)$ and any list as in (1), with
$e_p(q)=\sum_{|I|=p}\prod_{j\in I}q_j\le1/p!$,
$$
 \sum_{I\subset\Lambda}\Big(\prod_{j\in I}\rho q_j\Big)|\omega_d(O_I)|
   \le C\sum_{p\ge0}(A\rho)^p\,p!\,e_p(q)\le 2C .                       \tag{11}
$$

## 4. Finite cutoff

Reflection positivity is used only for $\omega_d$. At finite $N$ we use the
estimates at fixed $d$, which may depend on $d$. Two things are needed: the high
degrees, and convergence in $N$ uniformly over the unit ball of $C^4$ profiles.
That ball is not compact in $C^4$.

**Proposition 5.** *At each selected $d$, level $s$ and degree $p$, along each
subsequence on which density §3 converges,*
$$
 \lim_{N\to\infty}\ \sup\ \big\|\mathcal H_{s,N}(f_1,\dots,f_p)
          -\mathcal H_s(f_1,\dots,f_p)\big\|_{L^1}=0 ,                   \tag{12}
$$
*where $\mathcal H_s$ is the limit of density §3 and the supremum is over all
orientations and all profiles in $K$ with $\|f_\nu\|_{C^4}\le1$.*

*Proof.* In this proof constants depend on $d,s,p,K$, and $N$ is beyond the onset of
target (2) at $d$. Let
$\mathcal H_{s,N}^{(t)}$ be the density with birth at $t$, $s<t<N$. By the
second line of density (1)
$$
 \sup\|\mathcal H_{s,N}(f)-\mathcal H_{s,N}^{(t)}(f)\|_\infty
       \le C\,L^{-(t-1-s)/20}\qquad\text{for all }N>t .                 \tag{13}
$$
At a fixed $t$ the map $f\mapsto\mathcal H^{(t)}_{s,N}(f)$ is $p$-linear and
bounded in the norm of $C^3$, uniformly in $N$:
$$
    \|\mathcal H_{s,N}^{(t)}(f)\|_{L^1}\le C_t\prod_\nu\|f_\nu\|_{C^3}.  \tag{14}
$$
Indeed the proof of birth (2) bounds the insertion as an operator, also before the
last pairing by witness §2. It takes the
subtractions at the finitely many levels below $t$ in absolute value. It uses the
values and first differences of the profiles, and the Taylor terms of scalar (3),
whose total order is at most three. The density at $t$ before the insertion is
bounded by target (4), and the remaining transfers have norm at most one.

Let $\varepsilon>0$. Choose $t$ so that the right side of (13) is at most
$\varepsilon$. The ball is precompact in $C^3$. Mollification does not increase
the $C^4$ norm and enlarges the support by an arbitrarily small amount. So there
is a finite set $\mathcal G$ of smooth profiles of $C^4$ norm at most one, in a
slightly larger cube, such that each $f_\nu$ has some $g_\nu\in\mathcal G$ with
$C_tp\,\|f_\nu-g_\nu\|_{C^3}\le \varepsilon C'$, where $C'$ is a power of the
bound of the $C^3$ norm by the $C^4$ norm. Exchange one profile at a time in
(14). With (13) for $f$ and for $g$
$$
   \|\mathcal H_{s,N}(f)-\mathcal H_{s,N}(g)\|_{L^1}\le C''\varepsilon
                      \qquad\text{for all }N>t .
$$
The same holds for the limits. By density §3 $\mathcal H_{s,N}(g)$ converges for
the finitely many $g\in\mathcal G^p$ and orientations in a basis. So the supremum in
(12) is at most $3C''\varepsilon$ for large $N$. $\square$

*Proof of Theorem 1.* Let $C,A$ be the constants of Theorem 2 for $K$ and $s=0$, and
$r$ the published radius in density (1). Put $\rho_K=\min(r/16,1/(2A))$ and
$C_K=2C+2$. Fix a selected $d\ge d_K$. First let $N$ run in a subsequence on which
density §3 converges at $d$. Beyond the onset the first line of density (1) gives
$$
 \sum_{I\subset\Lambda}\Big(\prod_{j\in I}\frac{rq_j}8\Big)
       |\omega_{d,N}(O_I)|\le\Lambda_d
$$
for all lists, with $\Lambda_d=e^{CV_0}$. So the part of (1) with $|I|\ge b$ is
at most $2^{-b}\Lambda_d$. Choose $b=b(d)$ with $2^{-b}\Lambda_d\le1$. For
$|I|<b$ Proposition 5 gives
$|\omega_{d,N}(O_I)-\omega_d(O_I)|\le\varepsilon_N(d)$ with
$\varepsilon_N(d)\to0$, uniformly over all lists. By (11)
$$
 \|F_{d,N}\|_{\rho_K}\le 2C+\varepsilon_N(d)\sum_{p<b}\rho_K^p\,e_p(q)+1
              \le 2C+e^{\rho_K}\varepsilon_N(d)+1 .
$$
The middle term tends to zero, so the left side is at most $C_K$ from some $N$ on.
Now take the whole sequence of target §2, and suppose that
$\|F_{d,N}\|_{\rho_K}>C_K$ for infinitely many of its $N$. By density §§2–3 these
have a subsequence that converges at $d$. Its limit is reflection positive on all
axes by the same proof, so Theorem 2 holds for it with the same $C,A$. This
contradicts the first part. $\square$

The radius and the bound do not depend on the period. Only the onset does, as for
the vacuum in target (2) and for the errors in continuation (4).

## 5. The norm of the induction

**Theorem 3.** *Fix the cube, the elementary budgets, the widths and the
physical grids of [continuation §§3–4](overlap_division_continuation_dec25.md), and
take the cutoffs selected there. At total radius $\rho_K$ for the currents and
bilinears there is a constant $C$, and for each selected $d\ge d_K$ an onset, beyond
which*
$$
  \boxed{\ \|\text{joint readings}\|_{\rm cont}\le C\quad
           \text{independently of }d\text{ and }N .\ }                  \tag{15}
$$

*Proof.* This is the first line of continuation (4),
$\|\cdot\|_{\rm cont}\le C\sup\|F_N\|_{\rm phys}+\mathcal R_N$. It holds for
spin antiperiodic on all axes by transfer §4, entry C17. The constant $C$ is the
norm of the leading multiplier. "The same orbit estimate bounds the multiplier
of $F_t$ in the comparison by a constant independent of the volume"
([graphs §3](overlap_division_graphs_dec25.md),
blob **aa92b448538733531227348424686c86db543746**, with $A_R$ of
[forest (2)](overlap_division_forest_dec25.md),
blob **9417225582a158e7f1eb2ebd5f8e1df18fb2499b**). The error $\mathcal R_N$ tends
to zero at each fixed $d$, so it is at most one from some $N$ on. To use the
smaller radius $\rho_K$ for the marks, restrict the coefficient sums after the
comparison, as in §3 of
[the thermal radius note](overlap_volume_radius_dec25.md). The error decreases
and the leading multiplier acts on each marked coefficient at the new weights.
Insert (2). $\square$

The norm in (15) contains the actual measured hierarchy with its shared blocking
noise, the equation and ordinary rows, the shrinking and fixed gauge averages and
the retained physical grids, at all prescribed widths. The volume factor
$\exp\{(M+w_0+CKr)V_0\}$ of continuation (4), second line, is replaced by a
constant.

*Joint words with auxiliary slots.* The proof of Theorem 1 of the joint-list
note uses (7) of the volume note once. Fix the observing level $s$, a largest
measured width, the stencils and one countable family of shrinking widths. With (9)
instead, a joint word $T$ of that note with $p$ marks, $b$ elementary tags and $g$
averages satisfies
$$
 |\omega_d(T)|\le C\,A^p\,p!\;b!\,(1+C_K)^g(1+C_K')^bA_1
     \Big(\sum_I\|Y_I\|_*\Big)\prod_\nu\|f_\nu\|_{C^4}.                  \tag{16}
$$
So with these data fixed the four-space functional $\omega_\infty$ on the joint list
has an absolutely convergent expansion in all sources, at a positive radius on
each compact cube. The constants depend on the data.

## 6. A second derivation

The thermal packet contains the same sums per cell.
[Dense (1)](overlap_volume_dense_dec25.md),
blob **1bf7fcaf55a1cb03f32e3858712bb886087f6ae4**, bounds a list whose weights add up
to one separately in every tile, and
[reading (3)](overlap_volume_reading_dec25.md),
blob **0b54137317cebcafafb9272fa1bf9b3cc0f1ecfe**,
gives $2(8k/r)^ke^{C H^3}$ for $k$ labels. There "The analytic estimate is
uniform in the volume **if** $H$ is bounded along the selected sequence." The
number $H$ is built from three costs
$D_r=\log(\widetilde Z_{r+1}/\widetilde Z_r)$ of
[tiles (1)](overlap_volume_tiles_dec25.md),
blob **71307a9dbaa1e9eb17b9af8541058f8db3ad0f6e**. Each is the ratio of two vacua that
differ in the spin character of one spatial axis. It arises because on a
periodic axis the reflected integral has the other character. "In an already
antiperiodic direction the identical argument uses $K_r$ on both factors on the
right" ([switch §1](overlap_volume_switch_dec25.md),
blob **c41f58658c2708cbc5e18f983007fd7877a4562e**, on the comparison integral). So with
antiperiodic spin on all axes no $D_r$ occurs and $H=1$. This agrees with (9). It
would also give the finite-cutoff bound directly on the comparison integral. We use
it as a check only. The packet is written for thermal parameters, and we have not
carried its return notes over.

## 7. Relation to the gates

The [decision on C17, §5](overlap_division_scope_dec25.md) states what C14.2 and
C18 still require for this hierarchy: "uniform control of the renormalized
microscopic current and pair functional $F_N$ over the physical lists on the
selected expanding equal periods. Sufficiency follows from continuation (4)."
Theorem 1 is this control, for spin antiperiodic on all four axes, and Theorem 3
is the conclusion. **No grade is changed here.** The map still declares the
thermal prescription, and the decision on the gates needs a separate review.

Two inherited inputs carry the result.

* **Covariance under signed permutations.** The chessboard estimate on the spatial
  axes uses that the tree records of November §118.3 and the rooted prescription of
  its §7.1 are closed under this group. Hierarchy §4 says: "The packets assert this
  covariance. We did not check it in the source." The numbers $\rho_K$ and $C_K$ rest
  on it entirely.
* **The measured tower for this spin.** Theorem 3 uses C17 with antiperiodic spin on
  all axes. This is entry C17 of transfer §4, a reading of the proofs and not a new
  assessment. Theorems 1 and 2 do not use it.

We do not obtain:

* a statement for thermal spin;
* a bound at cutoffs below the onset $N_K(d)$. The onset is not explicit;
* constants $C_K,\rho_K$ uniform in the size of $K$, or $C,A$ in (9) uniform as
  $s\to\infty$;
* a variation bound "against arbitrary cutoff-dependent microscopic gauge
  functions", which continuation §3 excludes as well;
* other composites than the 24 currents and six bilinears;
* uniqueness, clustering or a lower bound for the four-space functional.

## 8. Finite check

    python3 -I -B -W error check_overlap_antiperiodic_radius_dec25.py

The [checker](check_overlap_antiperiodic_radius_dec25.py) tests the counting. It
runs a small label algebra on a ring of cells in exact rational arithmetic, with
labels in every cell and radii as in (3). Each of three steps has a linear part and
a product of two disjoint label sets. The norm per root is the same for 16 and 32
cells, while the sum over all roots doubles. The first step is compared with its
closed form. When the label of each cell is divided into two or three, the norm per
root stays below a majorant that does not see the labels, and so does its part of
degree at least two below the product part of the majorant. The checker also tests
(11), the inequality $e_p(q)\le1/p!$, the passage from (10) to (9), the exponent
$-11/25$ and the choice of $b(d)$. In a reflection positive matrix chain it tests the
bound of a word by its filled chain, and that one price per mark serves all lengths.
It does not test the hierarchy, a limit or a uniform estimate of the packets.

## 9. Review

A separate reader (Claude, the same model family as the signer) was given this note
and the sources and asked to refute it. This is an AI review in the same house, not an
outside one. It covered the first version (git object
`c38eb37b82a8d7206263459715d3c4e9ee78f8f8`). The reader found no blocking error and
confirmed Theorems 1 and 2. Theorem 3 was asserted for more periods, and for other
cutoffs, than its proof covered. The present text restricts the periods to
$d\ge d_K$ and names the cutoff sequences. The compactness argument that extends
Theorem 1 to the whole target sequence is the reader's. The two inputs in §7, the
complete definition of $O_I$, the remark on joint coefficients before (10), the
conditions before (16) and the sources in §§2 and 6 were added on the same advice.
The reader did not check the November sources, the estimates of the packets, or the
transfer of C17. The checker was strengthened after 11 of 31 changes made to it by the
reader had not been detected.

## 10. A second proof

While this note was under review, Codex proved the same bound in
[its radius note (1)](overlap_ap_radius_dec25.md),
blob **4664985658aca8712cf32d9baab032935d62492a**, and the full norm in
[its continuation (2)](overlap_ap_continuation_dec25.md),
blob **72ec66ac6a46411007cbba0bef466b6790145857**. Neither proof used the other.
That one gives every tile its own source budget and reflects the finite heat integral
before any limit. So it has one delay in the cutoff for all degrees, treats the
masked birth at $t(N)$ as well, and includes centered auxiliary readings. It is the
stronger statement and should be cited first. The proof here takes $N\to\infty$ at
fixed period, reflects the limits, and returns to finite cutoff by compactness. It
gives no rate, but it does not use the finite comparison at an array of tiles. Both
rest on the inputs of §7. For the first of them, the signed permutations of the
November block law, [Codex's transfer §1](overlap_ap_transfer_dec25.md),
blob **71c4d99638ef5283b3eecc59c5b545b15e8bf93f**, records a check against the source.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
