# Ward identities at coinciding points

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E12.2, E13.2, E14.2, E15.2 and E16.2.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 25 December 2026 UTC.
Input main **4a3d6cd395bb27684a56feeb37c8abc499bc4f05** and the branch of pull request 872 at
**3017ff9de7eba38de02b490c5aa0073019bd94fb**, which adds the algebra note. Use
[the algebra note](overlap_supercharge_algebra_dec25.md),
blob **5d6e73239bb2937d3225e85794f27910c7446791**,
[the action note](overlap_supercharge_action_dec25.md),
blob **407b0cef3ceed85256150d3a01715276e270ec4a**,
[the products note](overlap_composite_products_dec25.md),
blob **cbd49ed9fdf7295ae6f73b539d1163f0c75be4c6**,
[the step note](overlap_composite_step_dec25.md),
blob **00e1f47fca40616f1b903db9a731aa1e24dd7e00**,
[the short-distance note](overlap_short_distance_dec25.md),
blob **d15ad761d9ce7ffdf0b246d21c0c47e56441c27b**,
[charged powers (2)–(3)](overlap_charged_powers_dec25.md),
blob **0becea78f48aaa7516c8513f9be4e1d338b00cfa**,
[the note on translations](overlap_antiperiodic_states_dec25.md),
blob **29703740ecaae04097e2ee4d223ae7b8436f0ae7**,
[collision](overlap_division_collision_dec24.md),
blob **ac6ed47efd644e24705294419e44df5f2dff848e**, and
[connected](overlap_division_connected_dec24.md),
blob **410a60374454c009fc491f795d845805283f7f17**.

The algebra note describes the two supercurrents and the tensor $\Theta$ through their fluxes, so
only at separated points. The products note defines all products at coinciding points too, but
in a scheme that was chosen without regard to conservation. This note puts the two together. It
finds the form of the contact terms in the divergence of a current inside a renormalized product.
Where $J$ or $\bar J$ meets a bilinear or one of these two currents it also finds their values, up to
numbers and to the choice of the scheme.

* For $J$ and any number of currents and bilinears, and at most one of the fields
  $F,\bar F,\Theta$ of dimension four, the divergence is a finite sum of **local** terms: at each coincidence a
  renormalized field of the list with a coefficient that does not depend on the other labels
  (Theorem 1).
* On a bilinear there is no contact beyond the supersymmetry variation. On a current there is
  one more term, with a bilinear and one derivative. In the product of $\bar J$ and $J$ the two
  terms $c,c'$ from the two currents obey
$$
     c_{\mu\nu}+c'_{\mu\nu}=a\,\big(t^\mu R_\nu-t^\nu R_\mu\big)
$$
  in every scheme that respects the dimensions. So they cannot both be removed. The right side is fixed by the improvement
  term of the algebra (Theorem 2).
* The insertion of $\partial_\mu\Theta_{\mu\nu}$ is the translation and the rotation of each
  field, at coinciding points too. The contact terms of $J$ with $\Theta$ obey a second rule of
  this kind (Theorem 3).
* The algebra $\{\mathsf q,\mathsf q\}=0$, $\{\mathsf q,\bar{\mathsf q}\}=a\,\partial$ holds on
  **composite** products of currents and bilinears, with any coincidences in them (Theorem 4).
* Changes of the scheme by finite local terms are described. None of them changes the
  coefficient $a$ (Theorem 5).

The flux at infinity is not treated, so there is no statement on breaking and no charge operator.
Products with two or more fields of dimension four at one point with $J$, or with $\Theta$, one such
field and a further label at one point, are not covered.
The result is conditional on the packets cited and on their November inputs. Spin is antiperiodic
on all four axes. No grade is changed here.

## 1. Products and schemes

**Labels.** Use the notation of §1 of the algebra note. A label is a vector in $V_3$, $V_{7/2}$ or
$V_4$, or $\partial_\nu$ of a bilinear. For the fields $F,\bar F,\Theta_{\mu\nu}$ of the multiplet
$\mathfrak M$ we fix representatives in $\mathcal V$, with $\Theta_{\mu\nu}=\Theta_{\nu\mu}$ as
vectors. Let $w$ be the dimension, and
$$
   \sigma=4-w\in\{0,\tfrac12,1\},\qquad\sigma_I=\sum_{i\in I}\sigma_i .                                  \tag{1}
$$
Let $T(O_1\cdots O_m)(\Phi)$ be the renormalized product of the products note, for smooth $\Phi$
of all positions with compact support, with the mean subtracted from each label $O_i$ (Lemma 1
(c)). At a finite cutoff and period this is the mean in $\omega_{d,N}$, and its limit is
$\omega_\infty(O_i)$. A derivative of a bilinear in the slot $i$ is $-\partial_{i\nu}$ on $\Phi$.
As a factor of a word, $T(\cdot)(\Phi)$ is *separated* from $W$ if the supports are. $\Phi|_I$ is
the restriction to $y_i=y$ for all $i\in I$, a function of $y$ and of the other positions. We
write $\omega^{\rm c}(E;W)=\omega_\infty(EW)-\omega_\infty(E)\omega_\infty(W)$. We use two facts
from the products note: (16) there, with a Fourier series,
$$
      |\omega_\infty(T(O_1\cdots O_m)(\Phi)\,W)|\le C_{W}\,\|\Phi\|_{C^M},\qquad M=M(m,W),               \tag{2}
$$
for $\Phi$ with support in a fixed compact set, and the factorization: if $\Phi$ has its support
where the positions in $I$ have a positive distance from those in $I'$, then $T(O_IO_{I'})$ is the
product of the words $T(O_I)$ and $T(O_{I'})$, because no subtraction contains labels of both.

**Finite renormalizations.** For each set $B$ of at least two labels let $u_B$ be multilinear in
the labels with
$$
   u_B(O_B)(\Phi)=\sum_kO(c_k;(\partial^k\Phi)|_B)+\sum_kn_k\int(\partial^k\Phi)|_B ,                     \tag{3}
$$
a finite sum over multi-indices $k$ of derivatives in the positions of $B$. $c_k$ is a vector in
$V_3,V_{7/2}$ or $V_4$, $n_k$ is a number, the parity is that of $B$, and $u_B$ has the sign of a
permutation of odd labels. Let $u_{\{i\}}$ be the identity, and
$$
       T^u(O_1\cdots O_m)=\sum_\pi\epsilon_\pi\,T\Big(\prod_{B\in\pi}u_B(O_B)\Big) .                     \tag{4}
$$
The sum is over partitions. All $T^u$ agree at separated points, have the right signs under
permutations, and factorize as above. Two steps (4) give a third one. A *scheme* is any product
$T^u$, where $T$ is that of Lemma 1.

**Lemma 1 (the minimal scheme).** *Fix a degree $p$ and $\kappa>0$. The following changes in the
products note give a product $T$ for which the arrays of a set $I$ of at most $p$ labels and its
scalars at a root satisfy*
$$
              |G_s(I)|+|W_s(I)|\le K\,L^{-(\sigma_I-\kappa)s}\qquad(0\le s\le N).                        \tag{5}
$$
*It is equivariant under signed permutations and reflections, and invariant under **all**
translations of $\mathbb R^4$ that act on $\Phi$ and on a word $W$ of such products.*

* *(a) A component of dimension $w'$ in the reading of $I$ is subtracted only if
  $w'\le4-\sigma_I$. For it one keeps $v_0=0$. For the other components one puts $v_N=0$.*
* *(b) From a scalar with $|I|\ge2$ one subtracts its Taylor polynomial of total order at most
  $4-\sigma_I$ only. In the subtraction the sum over the central sites of the cells is replaced by
  $L^{-4(N-s)}$ times the sum over all sites of the bare lattice.*
* *(c) From a single label one subtracts its mean value in $\omega_{d,N}$.*

*Proof.* The constants $\delta$ and $\kappa_k$ of the products note are not part of the
construction, and can be taken as small as we want. The labels $V_4,V_{7/2},V_3$ alone have arrays
of size $L^{\varepsilon s}$, $L^{-(\frac12-\varepsilon)s}$, $L^{-(1-\varepsilon)s}$ for each
$\varepsilon>0$, by (12) of the step note and by (3) of charged powers. The latter holds for the
present spin by §5 of the products note. So (5) holds for one label. For $|I|\ge2$ use induction.
The bracket in (5) of the products note costs $C_pL^{-(\sigma_I-\kappa')s}$ with some
$\kappa'<\kappa$. The first recursion there runs to smaller $s$. For a set with a label in $V_4$
it has the factor $CL^{-2/5}$ per step, so $|Q_s|+|z_s|\le C_pL^{-(\sigma_I-\kappa')s}$. By (7) of
the step note the coordinates of dimension four are not changed by those of dimension three. So
one can solve (6) of the products note first for the coordinates of dimension four and then for
those of dimension three. In a component that is not subtracted
$$
      v_s=\sum_{s\le t<N}\mathcal L_{t,s}^{-1}z_t,\qquad
      |\mathcal L^{-1}_{t,s}z_t|\le C_pL^{(4-w'+\varepsilon)(t-s)-(\sigma_I-\kappa')t} .
$$
For the coordinates $w$ of the step note, a bilinear with $\rho_s$ times one derivative, one has
$w'=4$, and $4-w'$ is replaced by $\frac1{10}$. Here $4-w'<\sigma_I$, both numbers are multiples
of $\frac12$, and $\sigma_I\ge\frac12$ for $w'=4$. So the sum is at most
$C_pL^{-(\sigma_I-\kappa)s}$. In a subtracted component $v_s=-\sum_{t<s}\mathcal L_{s,t}z_t$, with
$|\mathcal L_{s,t}|\le CL^{-(4-w'-\varepsilon)(s-t)}$ and $4-w'\ge\sigma_I$. This gives the same
bound. The mixing of dimension four into dimension three has the factor $L^{-5}$, by (8) there,
and is a forcing of the same size.

Sets without a label in $V_4$ have readings in $V_3$ for pairs of equal parity and none otherwise,
by collision (4) and (10). Their first recursion has the factor $CL^{1/10}$ for a pair of equal
parity, $CL^{1/2}$ for a bilinear with a current, and $CL$ for more labels. In these cases $\sigma_I$
is at least $1$, $\frac32$ and $\frac32$. So the forcing decays faster than this factor grows, and
$|Q_s|+|z_s|\le C_pL^{-(\sigma_I-\kappa')s}$ holds again. So (a) gives (5) for the arrays, and
connected (2) gives it for the scalars.

For (b), the remainder of the Taylor polynomial has at least the order $4-\sigma_I+\frac12$. With
$\rho_s$ per derivative and $a_s^{-4}$ roots it costs at most
$L^{(4-\frac9{10}(\frac92-\sigma_I)-\sigma_I+\kappa)s}\le L^{-s/25}$, as in Lemma 1 of the
products note. For smooth $h$ with compact support
$a_s^4\sum_{x\in a_s\mathbb Z^4}h(x)-a_N^4\sum_{x\in a_N\mathbb Z^4}h(x)=O(a_s^j)$ for each $j$,
by Poisson summation. A term with $k\le4$ derivatives has a coefficient at most
$L^{\kappa s}\rho_s^k$ for each root. So the replacement changes the total scalar by an absolutely
convergent series.

*Translations.* The arrays at the level $s$ are covariant under $a_s\mathbb Z^4$, and the matrices
do not depend on the root. So $z_s^o$ does not depend on $o$ in (5) of the products note, and then
$v_s^o$ does not depend on $o$ in (6). In particular $v_N$ is the same at all sites. By (b) and
(c) the numbers in the bare exponent are the same at all sites as well. So the bare exponent is a
sum of translates of one stencil, and $\omega_{d,N}$ is invariant under $a_N\mathbb Z^4$ exactly.
The limit is that in the proof of Theorem 1 of the note on translations. That proof has this
invariance for currents and bilinears at separated points, and here it holds for all labels and
all $\Phi$.

*The change of scheme.* In (a) it is $v_0=\sum_t\mathcal L_{t,0}^{-1}z_t$ in some components. By
the homogeneous form of (6) of the products note this is one field at all levels. It acts on
$\Phi$ through $\Phi|_B$ and $(\partial_i\Phi)|_B$. These vectors and the numbers in (b) have
limits on a further subsequence of cutoffs and periods. In the products note the sum in (b) is
over central sites. So the change is of the form (4), but with $a_0\mathbb Z^4$-periodic measures
in the place of $n_k\,\mathrm dy$ in (3). This form is not used later. In (c) the change
multiplies the product of the other labels by a number that is a bounded distribution in the
position of one label. This label is a neutral bilinear or has dimension four. The other labels
have mean zero by charge or parity. All other statements of the products note are unchanged, with
(5) in place of (7) there. $\square$

From now on $T$ is this scheme. The subtracted fields have coefficients that are non-negative powers
of an inverse length. No positive power of a length occurs.

## 2. Clusters with coincidences

**Lemma 2.** *Take $m$ labels, at most two of them of dimension four,
$\psi\in C_c^\infty((\mathbb R^4)^m)$ and $g\in C_c^\infty(\mathbb R^4)$. Put
$\sigma=\sum_i\sigma_i$ and*
$$
     \Phi_q(y_1,\dots,y_m)=\sum_{x\in a_q\mathbb Z^4}\psi\big(\tfrac{y_1-x}{a_q},\dots,\tfrac{y_m-x}{a_q}\big)\,g(y_1) .   \tag{6}
$$
*There are vectors $v_q$ in $\mathcal V$ or $V_{7/2}$ that do not depend on $g$ and $W$, such that
for all $W$ separated from $\operatorname{supp}g$ and $q\ge q_0(g,W)$*
$$
  \Big|\omega^{\rm c}\big(T(O_1\cdots O_m)(\Phi_q);W\big)-\omega^{\rm c}\big(O(v_q;g);W\big)\Big|
         \le C_{g,W,\psi}\,a_q^{\sigma}\,L^{-q/20},\qquad
     |\mathcal L_{q,0}v_q|\le p_q\,L^{q/8}\,a_q^{\sigma} .                                              \tag{7}
$$

*Proof.* It is that of §2 of the action note. We list what changes.

*The scale $q$.* Let $T^{[q]}$ be the scheme of Lemma 1 with $v_q=0$ in place of $v_0=0$ in the
subtracted components, and without a subtraction of scalars at levels below $q$. Its arrays above
$q$ are those of the products note for a theory that starts at the level $q$. As in Lemma 1 it is
invariant under $a_N\mathbb Z^4$ exactly, because no scalar below $q$ is subtracted and the means are
numbers. With the norm of
Lemma 1 (a) of the short-distance note, that is $\rho'_s=b_qa_qL^{-\nu(s-q)}$, and labels
normalized at $q$, the proof of (5) gives
$$
        |G^{[q]}_s(I)|\le p_q\,L^{-(\sigma_I-\kappa)(s-q)}\quad(s\ge q),\qquad
        |G^{[q]}_s(I)|_1+|W^{[q]}_s(I)|_1\le p_q\,L^{-\frac{29}{10}(q-s)}\quad(s<q)                       \tag{8}
$$
on profiles at one point $x$. The second bound is Lemma 1 (c) there. It uses only that all sums
over roots are at most $p_q$ at $s=q$ and that there is no subtraction below $q$. By the
homogeneous form of (6) of the products note $T$ is obtained from $T^{[q]}$ by (4). For a pair
$u_B$ has the subtracted components of $v_q(B)$. The other components of $v_q(B)$ are the same in
$T$ and $T^{[q]}$. For more labels one also subtracts from $v_q(B)$ the coordinates at $q$ of the
products $T^{[q]}$ of the $u_{B'}$ of smaller blocks. A field of dimension $w'$ in $u_{B'}$ has
$4-w'\ge\sigma_{B'}$. So these products have at least the $\sigma$ of $B$, and by induction and
(5) all vectors in $u_B$ have dimension at most $4-\sigma_B$ and the size
$p_qL^{-(\sigma_B-\kappa)q}$, relative to labels normalized at level zero, on the profiles
$\Phi|_B$ and $\rho_q(\partial_i\Phi)|_B$. The second kind comes from $w'=4$ in a block with
$\sigma=0$. So it occurs only if $B$ contains both labels of dimension four, and only one $B$ in a
partition can have this. On (6) it costs $\rho_q/a_q=L^{q/10}$.

*Numbers in (4).* $T^{[q]}$ has no subtraction of scalars below $q$. So $u_B$ contains the Taylor
coefficients of Lemma 1 (b) at the levels $s<q$. With the norm at the level $q$ they would cost
too much. But a coefficient of order $k$ at the level $s$ is a scalar on a monomial of degree $k$
around the root, which is read within $Cb_sa_s$ of the root up to a power of the cover. So use the
first part of (8) with $s$ in place of $q$, and (4) between $T^{[s]}$ and $T$, on this monomial.
For each root the coefficient is at most $p_sL^{s/9}a_s^{\sigma_B+k}$. For one $x$ in (6) the sum
over roots and levels is at most
$$
   \sum_{s<q}p_s\,L^{s/9}\,a_s^{\sigma_B+k-4}\,a_q^{4-k}\le p_q\,L^{q/9}\,a_q^{\sigma_B},\qquad\text{since }k\le4-\sigma_B .
$$
Again the factor $L^{s/9}$ contains one derivative of a bilinear, so it is needed only if $B$
contains both labels of dimension four, and otherwise it is $L^{\kappa s}$. If the smaller blocks
have a total $\sigma'>\sigma_B$, then $T^{[q]}$ subtracts at $s\ge q$ only the orders up to
$4-\sigma'$, and $u_B$ contains the orders $4-\sigma'<k\le4-\sigma_B$ of these levels too. As
above, on a monomial of degree $k$ their sum converges like
$\sum_{s\ge q}p_sL^{(4-k-\sigma'+\kappa)(s-q)}$. With the size of the smaller blocks it is at most
$p_qL^{q/9}a_q^{\sigma_B}$, and again $L^{q/9}$ is needed only if $B$ contains both labels of
dimension four. So after division by $a_q^\sigma$ the sum (4) is a sum of products $T^{[q]}$ of
labels normalized at $q$, with coefficients at most $p_qL^{q/9}$ for small $\kappa$.

*The scalars.* Let $w_x(J)$ be the total scalar of a set $J$ of labels at $x$ in $T^{[q]}$. For
$|J|=1$ it is the total scalar minus the mean. It is a linear functional of $g$ if $1\in J$. It is
at most $p_q$, by (8) for the levels below $q$ and by the Taylor remainder of Lemma 1 (b), started
at $q$, for the others. The scalars of a level $s<q$ are covariant under $a_s\mathbb Z^4$ only. So
$w_x(J)$ depends on the position of $x$ in the cells of these levels, and it is not covariant
under $a_q\mathbb Z^4$. But all arrays are covariant under $a_0\mathbb Z^4$. For $|J|\ge2$ let
$\bar w_x(J)$ be the average of $w_{x+e}(J)$, with $g$ moved along, over the $L^{4q}$ classes $e$
of $a_q\mathbb Z^4$ modulo $a_0\mathbb Z^4$, and let $\bar w_x(J)=0$ for $|J|=1$. Then $\bar w$ is
covariant under $a_q\mathbb Z^4$ and obeys the same bound at each finite cutoff. In the cutoff
limit
$$
     |w_x(J)-\bar w_x(J)|\le p_q\,a_q^{14/5}\qquad\text{for fixed }g,\text{ uniformly in }x\text{ and }d .            \tag{8a}
$$
Indeed by Theorem 2 of the short-distance note
$$
   \omega_d\big(T^{[q]}(O_J)_x\big)=\sum_\pi\epsilon_\pi\prod_{J'\in\pi}w_x(J')+O\big(p_qa_q^{14/5}\big),
$$
now with one-element sets in the partitions $\pi$ of $J$. The proof there uses the arrays only
through (8), so it holds on overlapping profiles. The left side is covariant under
$a_q\mathbb Z^4$, by the exact invariance of $T^{[q]}$, and it is zero for $|J|=1$. By induction
in $|J|$ the products for the other partitions are the same at $x$ and $x+e$ up to
$p_qa_q^{14/5}$. So this holds for $w_x(J)$ as well.

*The array.* $T^{[q]}$ at one $x$ is a sum over the subsets $A$ of labels and the partitions $\pi$
of the complement of $A$ of $\prod_{J\in\pi}w_x(J)$ times the word $\mathcal W_x(A)$ with all
scalars subtracted, as in the proof of Theorem 2 of the short-distance note. Replace each $w_x$ by
$\bar w_x$. We return to the error at the end. Expand $\psi$ in a Fourier series, so that profiles
are products. Consider the array of $A$ with its coefficient, summed over $x$, as a functional
$K_s$ of the one profile $g$. It is covariant under $a_s\mathbb Z^4$ for $s\le q$. Then
$K_s=\mathcal T_sK_{s+1}+B_s$ for $s<q$. Here $B_s$ is a sum over $x$ of products of the arrays of
at least two disjoint subsets. Each has the factor $L^{-29(q-s)/10}$ by (8), and at most
$CL^{4(q-s)}p_q(1+n)^4$ points $x$ occur. So $|B_s|\le p_qL^{-\frac95(q-s)}$, as in (8) of the
action note. This also holds for a single label, with $B_s=0$. The coefficient depends on $g$ if
$1\notin A$. Then $g$ is evaluated within $Ca_q$ of the arguments of $A$, and the four facts on
the norm in §2 of the action note hold. From here on that section applies, with the coefficient
$L^{q/9}$ taken out. It gives (12) there with $p_q$ in place of $p_qP_q$. The weights (14) there
are now $\Lambda_s=L^{\frac14(q-\max(s,s_0))}$ with a factor $r^{|A|+1}$ for the full set $A$, and
$\Lambda'_s=(\Lambda_sL^{4(q-\max(s,s_0))})^{1/2}\ge1$ with $r^{|I|}$ for each proper subset $I$.
The weighted arrays decay, because $\frac14<\frac13$ and $\frac12(\frac14+4)<\frac{29}{10}$. The
weight of a union of at least two subsets, after the sum over $x$, is at most the product of their
weights if $r_0$ in $r=r_0/p_q$ is small. The filled torus gives the factor $p_qL^{-q/4}$ for each
cell. With $L^{q/9}$ this is less than $L^{-q/20}$ for large $q$.

*The error of the scalars.* The terms that were left out have at least one factor
$w_x(J)-\bar w_x(J)$, which is at most $p_qa_q^{14/5}$ by (8a). The other coefficients are at most
$p_qL^{q/9}a_q^\sigma$. The terms with $A=\varnothing$ are numbers and drop out of
$\omega^{\rm c}$. For $A\ne\varnothing$ the word $\mathcal W_x(A)$ has
$|\omega^{\rm c}(\mathcal W_x(A);W)|\le C_Wp_qa_q^{14/5}$, by (8) of the short-distance note and
(28) of the algebra note. Their proofs use the arrays only through (8), so they hold on
overlapping profiles. There are $Ca_q^{-4}$ points $x$. The sum is at most
$C_Wp_qL^{q/9}a_q^{\sigma+\frac{28}5-4}\le a_q^{\sigma+1}$ for large $q$. $\square$

## 3. All contacts

**Theorem 1.** *Let $j$ be one of the currents $J_\alpha,\bar J_{\dot\alpha}$ with
$\sigma_j=\frac12$, or $\Theta_\nu=(\Theta_{\mu\nu})_\mu$ with $\sigma_j=0$. Let $O_1,\dots,O_n$
be bilinears and currents $J,\bar J$, and at most one of them a component of $F$, $\bar F$ or
$\Theta$. If $j=\Theta_\nu$ and $n\ge2$ let none of them have dimension four. If $j$ is $J$ or
$\bar J$, the currents among the $O_i$ may be any elements of $V_{7/2}$. Then for all $\Phi$ and all
$W$ separated from its support*
$$
 \boxed{\ \omega_\infty\big(T(j_\mu O_1\cdots O_n)(\partial_\mu^x\Phi)\,W\big)
     =\sum_{\varnothing\ne I\subset\{1..n\}}\pm\,\omega_\infty\big(T(C_I\,O_{I^c})(\Phi)\,W\big)\ } .        \tag{9}
$$
*Here $x$ is the position of $j$. Each $C_I=C_I(O_I)$ is of the form (3) on the set of $x$ and $I$,
independent of $W$ and of the labels outside $I$. A term with a field of dimension $w'$, or with a
number and $w'=0$, and with $k$ derivatives has*
$$
                 w'+k\le5-\sigma_j-\sigma_I .                                                            \tag{10}
$$
*Write the derivatives in $C_{\{i\}}$ as $\partial^x$ and the total derivative
$\partial^x+\partial^{y_i}$, and move the latter to the field. Then the term without $\partial^x$
is the flux $\mathsf q_jO_i$. The $C_I$ are unique if representatives are fixed for smaller sets.*

*Proof.* Use induction in $n$. For $n=0$ (9) is the conservation of $j$. Let $D(\Phi;W)$ be the
left side of (9) minus the terms on the right with $I\ne\{1..n\}$.

*Support.* Let $\Phi$ vanish near the points where all positions are equal. By a partition of
unity we may assume that the positions fall into two sets at positive distance. Let $x$ be in the
first one, together with $O_I$, and let $I'\neq\varnothing$ be the rest. Both sides of (9)
factorize. By induction (9) holds for $j$ and $O_I$ with the word $T(O_{I'})W$, and there is no
term that joins the two sets. So $D=0$. If $I=\varnothing$ this is conservation.

*Localization.* Let $\psi$ be such that $\sum_{x\in\mathbb Z^4}\psi(y_0-x,\dots,y_n-x)=1$ near the
total diagonal, and $\psi_q=\sum_x\psi((y-x)/a_q)$. Then $D(\Phi)=D(\psi_q\Phi)$. Expand $\Phi$ at
$y_i=y_1$ to a large order $K$. The remainder $R$ has $\|\psi_qR\|_{C^M}\le Ca_q^{K-M}$, and by
(2) its contribution tends to zero. A Taylor term of order $k$ is
$a_q^k\,\psi^{(k)}_q(y)\,g_k(y_1)$ with $\psi^{(k)}(y)=\psi(y)\,(y-y_1)^k/k!$ and
$g_k=(\partial^k\Phi)|$. In the first term of $D$ the derivative acts on $\psi^{(k)}_q$ and costs
$a_q^{-1}$. By Lemma 2 this term is a field $O(v;g_k)$ up to $Ca_q^{e_k}L^{-q/20}$ with
$$
                    e_k=\sigma_j+\sigma_{\{1..n\}}+k-1 .                                                \tag{11}
$$
In a term with $C_I$ a field of dimension $w'$ with $k'$ derivatives occurs. By (10) for $I$ its
size is $a_q^{(4-w')-k'+\sigma_{I^c}+k}\le a_q^{e_k}$. It has at most two labels of dimension
four. A number in $C_I$ is treated in the same way with $4-w'$ replaced by $4$. So the same bound
holds. By the assumptions $e_k\ge0$ for all $k$, except for $n=1$ with $k=0$ and $O_1$ of
dimension four, or $k=0$, $j=\Theta_\nu$ and $O_1$ of dimension $\frac72$ or four.

*The exceptions.* For $n=1$ and $k=0$ the Taylor term is a function of $y_1$ only. For the
function $\Phi=f(x)g(y_1)$ with $f=1$ near $\operatorname{supp}g$ the left side of (9) is the
flux. By Theorems 2, 4 and 5 of the algebra note it is the field $\mathsf q_jO_1(g)$ for the
labels $O_1$ of these cases, with $\mathsf q_{\Theta_\nu}=\partial_\nu$. For an element of
$V_{7/2}$ and $j=J,\bar J$ it is a field by Theorem 1 of the action note, although no exception
occurs. So split $\Phi=\Phi(y,y)f+(\Phi-\Phi(y,y)f)$. The second function vanishes on the
diagonal, and its expansion starts with $k=1$.

*One vector.* By the second part of (7) the component of $v_{q,k}$ of dimension $w'$ is at most
$p_qL^{(\frac18+\frac1{10}+\varepsilon)q}a_q^{e_k-(4-w')}$. The number $\frac1{10}$ is needed only
for a derivative of a bilinear, where $w'=4$. The exponents are multiples of $\frac12$, and
$\frac18+\frac1{10}<\frac12$. So the component tends to zero if $e_k>4-w'$, in particular for all
$k\ge3$. The order $K$ depends on $W$ through (2), but the terms that remain do not. For all
$\Phi$ and $W$
$$
     D^{\rm c}(\Phi;W)=\lim_{q\to\infty}\sum_{k\le2}\omega^{\rm c}\big(O(v_{q,k};g_k);W\big) .
$$
Here $D^{\rm c}$ has $\omega^{\rm c}$ in place of $\omega_\infty$. The systems $(v_k)_{k\le2}$ are
a finite-dimensional space. Divide by those for which the sum is zero for all $\Phi,W$. On the
quotient finitely many pairs $(\Phi,W)$ separate points. As in Theorem 1 of the action note
$(v_{q,k})_k$ converges in it, and the limit gives (9) for $D^{\rm c}$, with components that obey
(10) only.

*Numbers.* $\Phi\mapsto D(\Phi;1)$ is a distribution with support on the total diagonal, and by
Lemma 1 it is invariant under translations. So it is
$\sum_kn_k\int(\partial^k\Phi)|$. For $\Phi=\psi((y-x)/a_q)$ its size is at most
$p_qL^{q/8}a_q^{e_0}$ by (8). This is $a_q^{4-k}$ for a term with $k$ derivatives. So
$k\le5-\sigma_j-\sigma_I$. $\square$

The bound (10) leaves few terms. Parity, charge and inversion remove more of them. Table 1 lists the
terms beyond the flux $\mathsf q_jO$, or beyond the sum of the single fluxes for $n\ge2$. The last
column excludes numbers.

| Current | Labels at the point | $5-\sigma_j-\sigma_I$ | New local terms |
|---|---|---:|---|
| $J$ | one bilinear | $7/2$ | none |
| $J$ | one current | $4$ | bilinear with $\partial^x$ |
| $J$ | $F$, $\bar F$ or $\Theta$ | $9/2$ | field of $V_{7/2}$ with $\partial^x$ |
| $J$ | two currents | $7/2$ | field of $V_{7/2}$ |
| $J$ | bilinear and current | $3$ | bilinear |
| $J$ | three currents | $3$ | bilinear |
| $J$ | a bilinear with two or more currents, two or more bilinears, or four and more currents | $\le\frac52$ | none |
| $\Theta$ | one bilinear | $4$ | bilinear with $\partial^x$ |
| $\Theta$ | one current | $9/2$ | field of $V_{7/2}$ with $\partial^x$ |
| $\Theta$ | $F$, $\bar F$ or $\Theta$ | $5$ | field of $V_4$ with $\partial^x$, bilinear with $\partial^x\partial$ |

For one label at the point each new term has a derivative on $x$, since the term without it is the
flux. In the last row the second derivative is one on $x$ or a total one. Two cases of Theorem 1
are not in the table: $J$ with a field of dimension four and at least one more label, and $\Theta$
with two or more bilinears or currents. There (10) restricts the terms, and we do not list them.

## 4. Two currents

**Theorem 2.** *(a) For $B=\varphi,\bar\varphi,R_\lambda$ there is no term beyond the flux:*
$$
    T(J_{\mu\alpha}B)(\partial_\mu^x\Phi)=(\mathsf q_\alpha B)(\Phi|),\qquad
    T(\bar J_{\mu\dot\alpha}B)(\partial_\mu^x\Phi)=(\bar{\mathsf q}_{\dot\alpha}B)(\Phi|).                     \tag{12}
$$
*(b) There are combinations $c_{\mu\nu},c'_{\mu\nu}$ of the $R_\lambda$, with indices
$\alpha\dot\alpha$ that we omit, and integrals $n(\Phi),n'(\Phi)$ of two or four derivatives of
$\Phi$ over the diagonal, such that*
$$
 \begin{aligned}
   T(\bar J_{\mu\dot\alpha}J_{\nu\alpha})(\partial_\mu^x\Phi)&=(\bar{\mathsf q}_{\dot\alpha}J_{\nu\alpha})(\Phi|)
             +\sum_\mu c_{\mu\nu}\big((\partial_\mu^x\Phi)|\big)+n(\Phi),\\
   T(\bar J_{\mu\dot\alpha}J_{\nu\alpha})(\partial_\nu^y\Phi)&=-(\mathsf q_\alpha\bar J_{\mu\dot\alpha})(\Phi|)
             -\sum_\nu c'_{\mu\nu}\big((\partial_\nu^y\Phi)|\big)-n'(\Phi),
 \end{aligned}                                                                                             \tag{13}
$$
$$
      \boxed{\ c_{\mu\nu}+c'_{\mu\nu}=a\,\big(t^\mu_{\alpha\dot\alpha}R_\nu-t^\nu_{\alpha\dot\alpha}R_\mu\big)\ } .                  \tag{14}
$$
*(14) holds in each scheme that respects (10). By a finite renormalization one can reach $c=c'$,
or $c=0$, or $c'=0$. One cannot reach $c=c'=0$. (c) For $T(J_{\mu\alpha}J_{\nu\beta})$ and
$T(\bar J_{\mu\dot\alpha}\bar J_{\nu\dot\beta})$ the terms of this kind are combinations of
$\bar\varphi$ and of $\varphi$ with $c+c'=0$. There is a scheme in which they are zero.*

*The equations hold in $\omega_\infty$ with each $W$ separated from the support of $\Phi$.*

*Proof.* (a) and the form of (13) are Theorem 1 with Table 1. In (13) a number has no term with
one or three derivatives by inversion, and the term without a derivative is the number $m$ of (23)
in the algebra note. It belongs to the flux. For the second line of (13) exchange the two odd
currents. In (c) there is no number by charge.

*The rule.* Let $\Psi\in C_c^\infty(\mathbb R^8)$. Put $\Phi=\partial^y_\nu\Psi$ in the first line
and $\Phi=\partial^x_\mu\Psi$ in the second line and sum over $\nu$, or over $\mu$. The left sides
are equal. Write $T_\nu=\bar{\mathsf q}_{\dot\alpha}J_{\nu\alpha}$,
$\widetilde T_\mu=\mathsf q_\alpha\bar J_{\mu\dot\alpha}$ and $\Psi_{x_\mu}=\partial^x_\mu\Psi$.
Since $T$ is conserved and $\partial_\nu(\Psi|)=\Psi_{x_\nu}|+\Psi_{y_\nu}|$, one has
$T_\nu(\Psi_{y_\nu}|)=-T_\nu(\Psi_{x_\nu}|)$. So
$$
        \sum_{\mu\nu}(c+c')_{\mu\nu}(\Psi_{x_\mu y_\nu}|)=\sum_\mu(T-\widetilde T)_\mu(\Psi_{x_\mu}|) .                  \tag{15}
$$
The numbers cancel separately. Indeed $n,n'$ have at least three derivatives of $\Psi$ here, and the
numbers in the two fluxes are equal by (23b) of the algebra note, so together they give
$m\,t^\nu\int\partial_\nu(\Psi|)=0$. By (17) of the algebra note
$T-\widetilde T=a\sum_\rho t^\rho\,\mathcal C^1_{\mu\rho}$. For functions $b_\mu$
$$
  \sum_\mu\mathcal C^1_{\mu\rho}(b_\mu)=-\sum_\mu R_\mu(\partial_\rho b_\mu-\partial_\mu b_\rho) .
$$
With $b_\mu=\Psi_{x_\mu}|$ the bracket is $\Psi_{x_\mu y_\rho}|-\Psi_{x_\rho y_\mu}|$. The terms
$\Psi_{xx}$ cancel. Let $e_{\mu\nu}$ be the difference of the two sides of (14). Then
$$
                         \sum_{\mu\nu}e_{\mu\nu}(\Psi_{x_\mu y_\nu}|)=0\qquad\text{for all }\Psi .                                 \tag{15a}
$$

*(15a) gives $e=0$.* The functions $\Psi_{x_\mu y_\nu}|$ are not arbitrary. With
$B_\mu=\Psi_{x_\mu}|$ and $S_{\mu\nu}=\Psi_{x_\mu x_\nu}|$ they are
$\partial_\nu B_\mu-S_{\mu\nu}$, where $B$ and the symmetric $S$ are arbitrary. So the symmetric
part of $e$ is zero, and $\sum_\nu\partial_\nu e_{\mu\nu}=0$. By covariance the antisymmetric
$e_{\mu\nu}$ is
$x(t^\mu R_\nu-t^\nu R_\mu)+y\sum_{\rho\sigma}\epsilon_{\mu\nu\rho\sigma}t^\rho R_\sigma$ with
numbers $x,y$. So $x\,\mathcal C^1_{\mu\rho}+y\,\mathcal C^3_{\mu\rho}=0$ as fields, up to the
sign of $y$. The antisymmetric parts of $\mathcal C^1$ and $\mathcal C^3$ are the curl of $R$ and
its dual. They are independent, by (9) and (19) of the algebra note. So $x=y=0$.

In (c) the right side of (15) is zero, because $\mathsf q_\alpha J_{\mu\beta}$ is symmetric in
$\alpha,\beta$ by (33) there. So $e=c+c'$ is antisymmetric in $\mu\nu$, and by covariance it is
$(\mathsf S_{\mu\nu})_{\alpha\beta}\,B$ up to $\epsilon$, with one charged scalar $B$. The
condition $\sum_\nu\mathsf S_{\mu\nu}\partial_\nu B=0$ for all $\mu$ gives $\partial B=0$. By its
free limit the derivative of a bilinear $B\ne0$ is not zero. So $B=0$.

*Schemes.* Let $u(\bar J_\mu,J_\nu)(\Phi)=e_{\mu\nu}(\Phi|)$ with combinations $e_{\mu\nu}$ of the
$R_\lambda$. By (13) it changes $c$ into $c+e$ and $c'$ into $c'-e$. So $c+c'$ does not change,
and $e=\frac12(c'-c)$, $-c$ or $c'$ gives the three cases. The right side of (14) is not zero,
since $\mathcal N\cap V_3=0$. In (c) $c'_{\mu\nu;\alpha\beta}=c_{\nu\mu;\beta\alpha}$ by the
exchange of the currents. So $c+c'=0$ means that $-c$ has the symmetry of $T(JJ)$, and $e=-c$ is
allowed. $\square$

So the contact of the two currents is known up to the numbers $n,n'$. With $\mathcal C^1$ written on
$\Phi|$ one gets in the scheme with $c=c'$
$$
 \begin{aligned}
  T(\bar J_{\mu\dot\alpha}J_{\nu\alpha})(\partial^x_\mu\Phi)&=a\sum_\rho t^\rho_{\alpha\dot\alpha}
     \Big[\big(\Theta+\tfrac\varsigma4\mathcal C^3\big)_{\nu\rho}(\Phi|)
        -\tfrac12\big(R_\nu(\Phi_{y_\rho}|)-\delta_{\nu\rho}\sum_\lambda R_\lambda(\Phi_{y_\lambda}|)\big)\Big]+\text{numbers},\\
  T(\bar J_{\mu\dot\alpha}J_{\nu\alpha})(\partial^y_\nu\Phi)&=-a\sum_\rho t^\rho_{\alpha\dot\alpha}
     \Big[\big(\Theta+\tfrac\varsigma4\mathcal C^3\big)_{\mu\rho}(\Phi|)
        +\tfrac12\big(R_\mu(\Phi_{x_\rho}|)-\delta_{\mu\rho}\sum_\lambda R_\lambda(\Phi_{x_\lambda}|)\big)\Big]+\text{numbers}.
 \end{aligned}                                                                                                       \tag{16}
$$
It consists of the stress tensor, an improvement, and a term with a derivative on the position of
the other current. In this scheme the improvement $\pm\frac12\mathcal C^1$ of the separated flux
is no longer visible, since it is absorbed in that derivative.

## 5. The tensor

**Theorem 3.** *(a) Let $O$ be a bilinear, $J$, $\bar J$, $F$, $\bar F$ or $\Theta$. There are
fields $s_{\mu\nu}(O)$ of the dimension of $O$ with*
$$
     T(\Theta_{\mu\nu}O)(\partial_\mu^x\Phi)=(\partial_\nu O)(\Phi|)+\sum_\mu s_{\mu\nu}(O)\big((\partial_\mu^x\Phi)|\big)+\dots,\qquad
        \boxed{\ s_{\mu\nu}(O)-s_{\nu\mu}(O)=\Sigma_{\mu\nu}O\ } .                                                \tag{17}
$$
*$\Sigma_{\mu\nu}$ is the generator of rotations on the indices of $O$, as in (38) of the algebra
note. The dots are numbers and, if $O$ has dimension four, bilinears with two derivatives of
$\Phi$ on $x$. For $O\ne\Theta$ there is a scheme with $s_{\mu\nu}(O)=\frac12\Sigma_{\mu\nu}O$.*

*(b) In $T(J_{\mu\alpha}\Theta_{\rho\sigma})$ let $c_{\mu;\rho\sigma}$ be the terms with
$(\partial_\mu^x\Phi)|$ in the divergence of $J$, and let $s_{\rho\sigma}(J_\mu)$ be as in (a). In
each scheme with (10)*
$$
   c_{\mu;\rho\sigma}-s_{\rho\sigma}(J_\mu)=\delta_{\mu\sigma}J_\rho-\delta_{\rho\sigma}J_\mu
        +\tfrac12\mathsf S_{\mu\rho}J_\sigma+\tfrac12\mathsf S_{\sigma\rho}J_\mu-\tfrac12\mathsf S_{\sigma\mu}J_\rho .             \tag{18}
$$

*Proof.* (a) The form is Theorem 1. For $O$ of dimension four there are also bilinears with
$\partial^x\partial^y$. Write $\partial^y=(\partial^x+\partial^y)-\partial^x$ there. The first
part gives a derivative of a bilinear with one $\partial^x$ on $\Phi$, and we include it in
$s_{\mu\nu}(O)$. For the antisymmetric part take $\Phi=x_\rho f(x)g(y)$ with $f=1$ near
$\operatorname{supp}g$. Then
$$
  T(\Theta_{\mu\sigma}O)(\partial^x_\mu\Phi)=T(\Theta_{\mu\sigma}O)(x_\rho\,\partial_\mu f\,g)+T(\Theta_{\rho\sigma}O)(f\,g).
$$
Subtract the same with $\rho,\sigma$ exchanged. The last terms cancel, because
$\Theta_{\rho\sigma}=\Theta_{\sigma\rho}$ as vectors. The first ones give the flux
$\mathsf M_{\rho\sigma}O(g)$ at separated points. By (17) the left side is
$(\partial_\sigma O)(x_\rho g)+s_{\rho\sigma}(O)(g)$ minus the same with $\rho,\sigma$ exchanged,
since two derivatives on $x$ give zero on $\operatorname{supp}g$. Compare with (38) of the algebra
note. This is (17). The numbers agree separately. A change of scheme by
$u(\Theta_{\mu\nu},O)(\Phi)=e_{\mu\nu}(\Phi|)$ with $e$ symmetric is allowed for $O\neq\Theta$. It
adds $e$ to $s$, and removes the symmetric part.

(b) Put $\Phi=\partial_\rho^y\Psi$ in the divergence of $J$, and
$\Phi=\partial_\mu^x\Psi$ in that of $\Theta$. With $m_{\mu\rho}=\Psi_{x_\mu y_\rho}|$ this gives
$$
   \sum(c_{\mu;\rho\sigma}-s_{\rho\sigma}(J_\mu))(m_{\mu\rho})=(\partial_\sigma J_\mu)(\Psi_{x_\mu}|)+(\mathsf q\Theta_{\rho\sigma})(\Psi_{x_\rho}|) .
$$
Insert (33) of the algebra note, and move the derivatives to $\Psi$. The terms
$J_\mu(\Psi_{x_\sigma x_\mu}|)$ are $-J_\mu(m_{\sigma\mu})$, by the conservation of $J$ on the
function $\Psi_{x_\sigma}|$. The other terms with $\Psi_{xx}$ cancel, since
$\mathsf S_{\rho\lambda}$ is antisymmetric. So the difference $e_{\mu\rho\sigma}$ of the two sides
of (18) satisfies $\sum_{\mu\rho}e_{\mu\rho\sigma}(m_{\mu\rho})=0$. As after (15a) it follows that
$e_{\mu\rho\sigma}$ is antisymmetric in $\mu,\rho$. It is also symmetric in $\rho,\sigma$. Indeed
$c_{\mu;\rho\sigma}$ is symmetric, because $\Theta$ is. The antisymmetric part of $s$ is known
from (17),
$$
   s_{\rho\sigma}(J_\mu)-s_{\sigma\rho}(J_\mu)=\mathsf S_{\rho\sigma}J_\mu+\delta_{\rho\mu}J_\sigma-\delta_{\sigma\mu}J_\rho ,
$$
and the antisymmetric part of the right side of (18) is minus this. A tensor that is antisymmetric
in the first two and symmetric in the last two indices is zero:
$e_{\mu\rho\sigma}=-e_{\rho\mu\sigma}=-e_{\rho\sigma\mu}=e_{\sigma\rho\mu}=e_{\sigma\mu\rho}=-e_{\mu\sigma\rho}=-e_{\mu\rho\sigma}$.
$\square$

So in the scheme with $s_{\rho\sigma}(J_\mu)=\frac12\Sigma_{\rho\sigma}J_\mu$ the contact of $J$
with $\Theta$ is known as well. The same holds for $\bar J$. For two tensors the exchange of the
divergences gives one more rule of this kind, which we do not write.

## 6. Composite fields

A *composite* is $E=T(O_1\cdots O_n)(\Phi)$ with bilinears and currents $J,\bar J$ in
$\mathfrak M$. $\Phi$ is any smooth function with compact support, so all coincidences are
allowed. Fluxes around $E$ are defined as in §1 of the algebra note, with $f=1$ near
$\operatorname{supp}\Phi$. Let
$\partial_\nu E=-T(O_1\cdots O_n)\big(\sum_i\partial_{i\nu}\Phi\big)$.

**Theorem 4.** *(a) On all composites*
$$
 \boxed{\ \{\mathsf q_\alpha,\mathsf q_\beta\}E=0,\quad\{\bar{\mathsf q}_{\dot\alpha},\bar{\mathsf q}_{\dot\beta}\}E=0,\quad
   \{\mathsf q_\alpha,\bar{\mathsf q}_{\dot\alpha}\}E=a\,\partial_{\alpha\dot\alpha}E,\quad
   [\mathsf M_{\rho\sigma},\mathsf q_\gamma]E=(\mathsf S_{\rho\sigma}\mathsf q)_\gamma E\ } .                          \tag{19}
$$
*(b) The flux acts by*
$$
   \mathsf q_\alpha E=\sum_i\pm T(O_1\cdots(\mathsf q_\alpha O_i)\cdots O_n)(\Phi)
        +\sum_{|I|\ge2}\pm T(C^0_{I}\,O_{I^c})(\Phi) .                                                       \tag{20}
$$
*$C^0_I$ is not zero only if $I$ consists of two currents, of three currents, or of a bilinear and
a current, apart from numbers. Then it is a combination of $V_{7/2}$, of $V_3$ and of $V_3$, at
the common point and without a derivative of $\Phi$.*

*Proof.* (b) is (9) for $\Phi'(x,y)=f(x)\Phi(y)$ with $f=1$ near the support, and Table 1.

(a) *Claim.* For finitely many words $W$, separated from $\operatorname{supp}\Phi$, and
$\varepsilon>0$ there is a combination $E'$ of numbers, bilinears and separated products of fields
in $\mathfrak M$, near $\operatorname{supp}\Phi$, with $|\omega_\infty((E-E')W)|<\varepsilon$ and
$|\omega_\infty((\partial_\nu E-\partial_\nu E')W)|<\varepsilon$.

For $n=1$ there is nothing to prove. Let $\eta_q$ be a smooth function of the differences
$(y_i-y_j)/a_q$ that is one near zero and has compact support. $\eta_q$ is invariant under common
translations, so $\partial_\nu$ acts on the two parts of $\Phi=(1-\eta_q)\Phi+\eta_q\Phi$
separately, through $\Phi$. For $\eta_q\Phi$ use the localization in the proof of Theorem 1, with
$\psi_q=1$ on $\operatorname{supp}\eta_q$. By Lemma 2 this part is
$\sum_kO(v_{q,k};(\partial^k\Phi)|)$ plus numbers, up to $Ca_q^{\sigma+k}L^{-q/20}$. The component
of dimension $w'$ is at most $a_q^{\sigma+k-(4-w')}L^{q/4}$. For $n\ge2$ one has $\sigma\ge1$. So
the components of dimension $\frac72$ and four tend to zero, and bilinears and numbers remain. All
bilinears are in $\mathfrak M$. The vectors $v_{q,k}$ do not depend on $\Phi$, so the same holds
for $\partial_\nu$. Now fix $q$. The first part has its support away from the total diagonal. By a
partition of unity in the differences, by (2) and by factorization it is a limit of sums of
products $T(O_I)(\Phi_1)\,T(O_{I'})(\Phi_2)$ with separated supports. The numbers in
$\partial_\nu E'$ vanish, by the invariance under translations in Lemma 1. Apply the claim to the
first factor, with $T(O_{I'})(\Phi_2)W$ in place of $W$, and then to the second one. This proves
the claim by induction.

For the first three relations in (19) take $W$ together with the currents in the iterated fluxes.
These are separated from $\operatorname{supp}\Phi$. On $E'$ the relations hold by Theorems 1, 4, 5
and Corollary 1 of the algebra note, with the numbers included. So they hold for $E$ up to
$C\varepsilon$ for each $\varepsilon$. The last relation is the same. $\square$

(20) and (19) together are the consistency conditions on the local terms. For example the terms
$C^0_I$ in $\mathsf q_\alpha\mathsf q_\beta E+\mathsf q_\beta\mathsf q_\alpha E$ add up to zero.
This holds, because all terms are derived from one functional.

## 7. Schemes

**Theorem 5.** *Let $T^u$ be a scheme (4). For $n\ge2$ let the values of $u$ on sets without $j$ be
elements of $V_3,V_{7/2}$ or numbers if $j$ is $J$ or $\bar J$, and combinations of bilinears, $J$,
$\bar J$ and numbers if $j=\Theta_\nu$. Then the identity (9) holds for $T^u$ with other local terms
$C^u_I$. Its flux term is the same:*
$$
          C^u_{\{i\}}(O_i)-C_{\{i\}}(O_i)=u_{\{j,i\}}(\partial^x_\mu\,\cdot\,),                                       \tag{21}
$$
*where each term has a derivative on $x$. In particular $\mathsf q_\alpha O$,
$\bar{\mathsf q}_{\dot\alpha}O$ and the coefficient $a$ do not depend on the scheme. (19) holds for
composites of $T^u$ if the values of $u$ are bilinears, $J$, $\bar J$ and numbers.*

*Proof.* In (4) for the labels $j,O_1,\dots,O_n$ the blocks that do not contain $j$ are local
composites of the labels in them. By the assumption their values are labels that Theorem 1 admits
next to $j$. Apply (9) to the product of $j$ with them. A block with $j$ gives $u_B$ on
$\partial_\mu^x\Phi$, which is local. On the right side of (9) the products $T$ of the $C_I$ with
the other blocks are rewritten as products $T^u$ by induction in the number of labels. The new
terms $u(C_I,O_B)$ are local and belong to $C^u_{I\cup B}$. This is (9) for $T^u$. For $n=1$ there
are only the blocks in (21), and no condition on $u$ is needed. The last statement holds since a
composite of $T^u$ is then a sum of composites of $T$ as in Theorem 4. $\square$

*Improvements.* The normalization of the currents is that of the algebra note: $J$ is fixed by the
transformation of the scalars. An improvement of $J$ would be a derivative of a field of dimension
$\frac52$, and one of $\Theta$ two derivatives of a field of dimension two. The list has no such
field. The improvements $\mathcal C^1,\mathcal C^3$ in $\bar{\mathsf q}J$ are fixed by the
symmetry of $\Theta$ and by (17) there.

## 8. What this gives and what it does not

* **E12.2.** The contact distribution of each supercurrent with each field of $\mathfrak M$, and
  with all composites of bilinears and currents. On generators it is the exact table of the
  algebra note. The local terms beyond it are listed, and the freedom of schemes is described. It
  does not change $a$.
* **E13.2.** One Ward identity for products of any number of supercurrents, on all nested
  diagonals, in one scheme. The contact of $\bar J$ with $J$ is (16). The rule (14) relates the
  two orders of the divergences.
* **E14.2.** The insertion of $\Theta$ gives translations and rotations with contacts at
  coinciding points, on each field of $\mathfrak M$. The vacuum energy $m$ is one number and is
  not computed.
* **E15.2.** The variations satisfy the algebra (19) on composites. The local terms are consistent
  because they come from one functional.
* **E16.2.** All four supersymmetries act in the same functional and in the same scheme, with the
  numbers included. The products have the signs of permutations of odd labels, and a product of
  fewer labels is the restriction. The scheme is equivariant under reflections, so (18) of the
  products note holds for conjugation.

It does not give the following.

* The flux at infinity, and so no charge operator, no statement on breaking, and no spectrum
  condition.
* Products in which $J$ meets two or more fields of dimension four at one point, or $\Theta$ meets
  one such field and a further label. There a field of dimension $\frac92$ or more can appear, and
  the list has none.
* Labels outside the multiplet: the other fields of dimension four, and the other elements of
  $V_{7/2}$ next to $\Theta$ and in Theorem 4.
* The values of the local terms for $|I|\ge2$, or a proof that a scheme exists in which they vanish.
* The numbers $n(\Phi),n'(\Phi)$, the value of $m$, and uniqueness of the limit.
* Elementary fields, as labels or in $W$.

## 9. Finite check

    python3 -I -B -W error check_overlap_coinciding_ward_dec25.py

The [checker](check_overlap_coinciding_ward_dec25.py) tests the finite statements.

* Table 1, by (10), charge modulo four and inversion, for each choice of labels, and the numbers in
  (13). The exponents in Lemmas 1 and 2 and in the proof of Theorem 1.
* For one Gaussian field on a ring with exact block averages, that the scalar of a pair above the
  blocks of side $B$ depends on its position in the block, and that the deviation from the mean over
  the positions falls like the covariance that is left at the scale $B$. This shows on a small model
  why (8a) is needed. It is not a test of (8a).
* The two tensors in the proof of (15a) and the one in part (c), by characters of the double cover.
  An antisymmetric $e$ with (15a) is zero even without covariance, if the only relation between the
  $\partial_\nu R_\lambda$ is $\partial\!\cdot\!R=0$, as in the free theory.
* (14) from (15), (16) from (13), (18) from (33) of the algebra note, and the end of the proof of
  (18), at random complex momenta.
* **Two tests that do not use the proofs.** In the free theory the products $T(\bar JJ)$ and
  $T(J\Theta)$ between two on-shell letters are tree diagrams. The divergences are affine in the
  momentum of the current. For $T(\bar JJ)$, with one line of the field strength, the slopes
  satisfy (14), and the values at zero are the fluxes (17) of the algebra note, with a symmetric,
  conserved and traceless $\Theta$. For $T(J\Theta)$ there are two diagrams, with a gluino line
  and with a line of the field strength. Their two weights are fixed by $\partial_\sigma J_\mu$.
  Then (33) of the algebra note, (17) and (18) hold to rounding errors.

It does not test an estimate of the packets, a limit, or an interacting integral.

## 10. Review

A separate agent of the same model family as the author read this note against its sources, with
the task of finding errors. It is an AI review and it shares blind spots with the author.

* *First reading.* No theorem was refuted. One step in the proof of Lemma 2 was false: the scalars
  below the scale $q$ were called covariant under $a_q\mathbb Z^4$. This matters for three and more
  labels at one point, so for Theorem 1 with $n\ge2$ and for Theorem 4. The proof now uses the mean
  (8a) over the positions. The statement of Theorem 5 was too broad and is restricted. The reader
  also found that the finite-dimensional space in "One vector" depended on $W$, three wrong exponents
  without effect on the results, and two missing cases in Table 1. All of this is repaired.
* *Second reading*, of the changed parts. All were accepted. Four misstated sentences and three
  missing clauses were named, and they are corrected here. The corrections after this reading were
  not read again.
* The reader derived (13)–(18) again by hand and tested (14), (16) and (18) with its own program and
  its own $\gamma$-matrices. It enumerated the terms of Table 1 with its own program.
* *Not reviewed.* The November inputs, the estimates inside the packets, the chessboard estimate, the
  free tree diagrams of the checker by an independent computation, and any interacting limit.

39 of 39 deliberate changes of the checker are detected. A reading by another model family is asked
for Lemma 1, Lemma 2 and Theorem 1.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
