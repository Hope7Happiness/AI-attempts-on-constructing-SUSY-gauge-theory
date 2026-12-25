# Energy bounds for the renormalized fields, and localized supercharges as operators

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap F01, D09, F04 and D08.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 25 December 2026 UTC.
Input main **7af0c25c**. Use
[the note on translations](overlap_antiperiodic_states_dec25.md),
blob **29703740ecaae04097e2ee4d223ae7b8436f0ae7**,
[the volume note](overlap_antiperiodic_volume_dec25.md),
blob **d0b834d5678f515f8feec873a7cf4d8c76e14f85**,
[the short-distance note](overlap_short_distance_dec25.md),
blob **d15ad761d9ce7ffdf0b246d21c0c47e56441c27b**,
[the products note](overlap_composite_products_dec25.md),
blob **cbd49ed9fdf7295ae6f73b539d1163f0c75be4c6**,
[target (2)–(4)](overlap_division_target_dec24.md),
blob **6936a3f4221a396b3ca9ba879d862c113940fb99**,
[density (1)](overlap_mixed_density_dec25.md),
blob **d9614d156fe8705e2ec60d5159c7d216ebeb1789**,
[the supercurrent note](overlap_supercurrent_separated_dec25.md),
blob **c7243f773b7215c5e43a3654569860108ad099b8**,
[the reflection of the current](overlap_gram_current_dec25.md),
blob **7ecbab3ee4ef257b869ea60f1e3562b8c0e60005**,
and, in §§6–7 only, [the sector note](overlap_clustered_sectors_dec25.md),
blob **ae5e9fe1fcda522f1bd1a6995dfafc151b35fb0b**.

The note on translations gives a Hilbert space with a Hamiltonian $H\ge0$ for the four-space
functional. The fields are not yet operators there. Here we show that the 24 currents and the six
bilinears, smeared in space at one time, are quadratic forms bounded by a power of $1+H$. Smeared
also in real time they are operators on the domain of all vectors that are smooth for $H$. The
domain is invariant, and the operators are closable. In particular the time-smeared spatial
integrals of the conserved supercurrent are operators on this domain, with all spinor components
and explicit energy bounds. The same holds in almost every sector of the sector note, and there
the algebra of these fields has a vacuum representation with positive energy and one invariant
vector.

The point is a bound for very small cells. The chessboard estimate needs the value of a torus that
is filled with one field in each cell of side $\ell$. If it is read at the level with spacing
about $\ell$, each cell costs a factor $e^{Cx}$ with the running inverse coupling $x$ at this
level. Because the theory is asymptotically free, $x$ grows only like $\log(1/\ell)$. So the cost
is a **power** of $1/\ell$, and this gives polynomial energy bounds. No Lorentz invariance and no
mass gap is used.

The result is conditional on the packets cited and on their November inputs. Spin is antiperiodic on
all four axes. No grade is changed here.

## 1. One field in every small cell

A *mark* is $\overline O_v(f)$ as in the note on translations, with $|v|\le1$ and $f\in C_c^5$,
for the 24 currents or for the six bilinears. For a length $\ell$ put
$$
        \|f\|_{(\ell)}=\max_{|\mathbf n|\le5}\ \ell^{|\mathbf n|}\sup|\partial^{\mathbf n}f| . \tag{1}
$$
We use the sides $\ell=3^k/2$ with integers $k\le0$, and grids of cells of side $\ell$ in any
position. A mark is *well placed* in a cell if the support of $f$ is in the cell and has distance
at least $\ell/8$ from its faces.

**Proposition 1.** *There are $C_0,N_0$ such that for each such $\ell$, each grid, finitely many
different cells $c$ and well placed marks $A_c$ with profiles $f_c$*
$$
 \boxed{\ \Big|\omega_\infty\Big(\prod_cA_c\Big)\Big|\le\prod_c\kappa_\ell\|f_c\|_{(\ell)},\qquad
            \kappa_\ell=C_0\,\ell^{-N_0}\ }                                         \tag{2}
$$
*The same holds for $\omega_d$ at all selected periods $d=3^i\ge1$, also if all cells of the torus
are filled.*

*Proof.* *Symmetries at a period.* By the proof of Theorem 1 of the note on translations the marks
$\overline O$, with the numbers of period $d$, have translation invariant values under $\omega_d$.
By the argument of its §3, at fixed $d$, the reflections map these marks to such marks. So the
positivity (1) of the volume note, proved there at planes of the grid of the hierarchy, holds at
each pair of opposite planes, for words at a positive distance from them. The number of cells on
an axis is $d/\ell=2\cdot3^{i-k}$, which is even. So the chessboard estimate (6) there holds for
these cells. The other conditions of its §1 on the faces and on a large $\ell$ are for the buffer
of the auxiliary slots. Here there are no such slots, $Y=1$, and the bound of a filled torus below
does not use the position of the faces. It remains to bound a filled torus, with one mark in every
cell and $\|f_c\|_{(\ell)}\le1$, by $\kappa_\ell$ for each cell.

*The level.* If $\ell\ge a_0$ put $q=0$. Otherwise let $q\ge1$ be the level with
$a_q\le\ell<La_q$. Then $a_q\le\ell\le Ca_q$ in both cases, and
$a_q^{|\mathbf n|}\sup|\partial^{\mathbf n}f_c|\le1$ for $|\mathbf n|\le5$. The supports have
diameter at most $Ca_q$ and mutual distance at least $a_q/4$. By (2) of the short-distance note
$O_v(f_c)$ is, up to a fixed factor, the field normalized at the level $q$ with the vector
$\mathcal L_{q,0}v$, and $|\mathcal L_{q,0}v|\le C$. Use the scale polynomials $p_q$ and the
notation of §2 there, with $\delta=1/20$. We observe the density **at the level $q$**, not below.

*Arrays.* Let $r=p_q^{-B}$ with a large $B$, and give each label the radius
$$
             r_s=r\,L^{-4\delta\max(s-q-K_0,0)}\qquad(s\ge q).
$$
Let $g_s$ be the supremum over roots of the sum of $r_s|A_s^o(I)|$ over the sets $I$ with one
label, and $h_s$ the same with $r_s^{|I|}|A_s^o(I)|$ for all sets with at least two labels. The
number of labels is not bounded. By Lemma 1 (a) of that note, and with one spare unit of the cover
exponent for the sum over the cells near a root,
$$
       g_s\le r\,p_q\,L^{-3\delta\max(s-q-K_0,0)} .
$$
A set with $n\ge2$ labels meets $n$ supports at mutual distance at least $a_q/4$. As in (13) of
the products note its cover is at least $c(n-1)a_q/(b_sa_s)\ge4(n-1)E_s$, with the $E_s$ of Lemma
1 of the short-distance note. No local subtraction occurs, since the supports are disjoint. So the
recursion (6) of the short-distance note gives
$$
 h_s\le\sup_{n\ge2}\big(L^{4\delta n}e^{-4(n-1)E_s}\big)\big(CL\,h_{s+1}+p_s(g_{s+1}+h_{s+1})^2\big)\quad(s\ge q+K_0),
      \tag{3}
$$
and for $q\le s<q+K_0$ the same without the supremum, because the radii are constant there.

*The delay.* Let $K_0$ be the least number such that $e^{-E_s}\le p_q^{-C'}L^{-C'(s-q)}$ for all
$s\ge q+K_0$. Since $E_s=c_1L^{19(s-q)/20}/b_q$, one has $L^{K_0}\le(C'b_q\log p_q/c_1)^2$, and so
$(CL)^{K_0}\le(C')^{c}p_q$ with a fixed $c$. Take $C'=2B$. Then $p_q^{B/8}$ is larger than this
number if $B$ is large. The induction from $h_N=0$ gives $h_s\le r\,e^{-E_s}$ for $s\ge q+K_0$.
The other $K_0$ steps have no gain, and by the choice of $r$ they give $h_s\le r\,p_q^{-B/2}$ for
$q\le s\le q+K_0$. In all steps $p_s(g_{s+1}+h_{s+1})\le\frac12$.

*Scalars.* Those of one label at the levels $s\ge q$ are subtracted in the field. The subtractions
of the levels below $q$ are pending. For each label they are one number, at most $p_q$ by Lemma 1
(c) of the short-distance note. The scalars of sets with at least two labels are counted with the
constant radius $r$. For $n$ labels this changes the norm at the level $s\ge q+K_0$ by
$L^{4\delta n(s-q-K_0)}$, and the number of labels is not bounded. But $2(n-1)\ge n$. So in (3)
half of the exponent, $2(n-1)E_s$, pays this factor for each $n$, before the supremum is taken,
and the other half gives the same bounds as above. So these scalars cost at most
$$
    \sum_{s\ge q+K_0}CV_s\,p_s\,e^{-E_s/2}+\sum_{q\le s<q+K_0}CV_s\,p_q^{-B/2}\le V_q ,
$$
since $V_s=L^{4(s-q)}V_q$.

*The density.* By target (4) and the proof of density (1) the density at the level $q$ of the
unmarked theory, divided by its vacuum, is at most $\exp\{[C(1+x_q)+w_0L^{-4q}]V_q\}$ in the
supremum norm. The sum over marked sets costs $e^{CV_q}$. Each label occurs once. It is in an
array, which costs $r^{-1}$, or it gives its pending number. The marks $\overline O$ differ from
$O$ by numbers, which are at most $C\|f_c\|_{C^4}\le C\ell^{-4}$ by (7) of the volume note. There
are $M^4$ cells and $V_q/M^4=(\ell/a_q)^4\le C$. Integrate over the probability law of the links
and tags at the level $q$. So the filled value is at most
$$
           \Big(\big(p_q+C\ell^{-4}\big)\,e^{C_L(1+x_q)}\Big)^{M^4} .                             \tag{4}
$$
Here $x_q=x+q\,\ell_\beta$ with the fixed step $\ell_\beta$ of the trajectory, and
$L^q=a_0/a_q\le La_0/\ell$. So $e^{C_L(1+x_q)}$ is at most a power of $1/\ell$, and
$p_q\le C\ell^{-1}$. This proves (2) at each period, and the limit $d\to\infty$ gives it for
$\omega_\infty$. $\square$

The choice of the level matters. The arrays are small only from the level $q+K_0$ on, with $K_0$
of order $\log\log x_q$. If one observed there, a cell would contain $L^{4K_0}$ blocks and the
cost would be $e^{C(1+x_q)L^{4K_0}}$, which is larger than every power of $1/\ell$.

## 2. A field between two shifts

Take the time axis and the plane $p=\{x_4=0\}$. Let $\mathcal V_+$ be the space of separated words
above $p$, $\mathcal H$ its Hilbert space, and $[T_tF]=e^{-tH}[F]$, as in the note on
translations. In a product of words the factor at the smaller time stands on the left. For a mark
$a$ with support in $0<x_4<\ell$ put
$$
                     \hat a\,[G]=[a\,T_{\ell e_4}G],\qquad G\in\mathcal V_+ .                     \tag{5}
$$

**Theorem 1.** *If $a$ is well placed in a cell $c$ of side $\ell$ with $c\subset\{0<x_4<\ell\}$,
then (5) defines a bounded operator on $\mathcal H$ and*
$$
                         \boxed{\ \|\hat a\|\le\kappa_\ell\,\|f\|_{(\ell)}\ } .                    \tag{6}
$$

*Proof.* Let $a'$ be the image of $a$ under the reflection at the plane $x_4=\ell/2$. It is well
placed in the same cell and has the same norm. By (3) of the note on translations and translation
invariance
$$
          \langle G',\hat a\,G\rangle=\langle\hat a'\,G',G\rangle\qquad(G,G'\in\mathcal V_+). \tag{7}
$$
So $\hat a$ maps null vectors to null vectors. Let $\psi=[G]$ and $b=\hat a'\hat a$, a symmetric
operator on the classes of words with $\langle\psi,b\,\psi\rangle=\|\hat a\psi\|^2$. The numbers
$c_n=\langle\psi,b^n\psi\rangle\ge0$ satisfy $c_n^2\le c_{n-1}c_{n+1}$. So
$$
                         c_1\le c_0^{1-1/n}\,c_n^{1/n}\qquad(n\ge1). \tag{8}
$$
By (5) $c_n=\omega_\infty\big((\Theta_pG)\,Z\,T_{2n\ell e_4}G\big)$, where $Z$ is a product of
$2n$ marks $a',a$ in consecutive slabs of thickness $\ell$. The word $G$ is a finite sum
$\sum_\iota G_\iota$ of products of marks. We bound the term with $\Theta_pG_\iota$ and
$G_{\iota'}$, with the same $Z$. Let $j=3^i$ be so large that the support of $G$ is in
$0<x_4<j\ell$, and take $n$ divisible by $j$. At a period $d$ cut time into slabs of thickness
$\ell'=j\ell$. Their number $M'=d/\ell'$ is even. Then $\Theta_pG_\iota$ and
$T_{2n\ell e_4}G_{\iota'}$ are in one slab each and $Z$ is a product of $2n/j$ words $z$ in one
slab each. The chessboard estimate (6) of the volume note for the time axis alone gives
$$
   |\omega_d((\Theta_pG_\iota)\,Z\,T_{2n\ell e_4}G_{\iota'})|
        \le\Phi_d(G_\iota)^{1/M'}\,\Phi_d(G_{\iota'})^{1/M'}\prod_z\Phi_d(z)^{1/M'} .
$$
Here $\Phi_d$ is the absolute value of the torus with the word and its reflections in all slabs.
For $z$ this torus has one mark, $a$ or $a'$, in one cell of each of its $d/\ell$ slabs. By
Proposition 1 $\Phi_d(z)\le(\kappa_\ell\|f\|_{(\ell)})^{d/\ell}$, and
$\Phi_d(z)^{1/M'}\le(\kappa_\ell\|f\|_{(\ell)})^j$. For $G_\iota$ take $j$ also so large that its
support lies in one cube of side $\ell'$, at a positive distance from the faces. The torus of
$\Phi_d(G_\iota)$ has $G_\iota$ or its image in one cube of each slab. By (6) of the volume note
on all four axes, and by its (5), $\Phi_d(G_\iota)^{1/M'}\le C_{G_\iota}$ for all large $d$. So
$$
             c_n\le\Big(\sum_\iota C_{G_\iota}\Big)^2\big(\kappa_\ell\|f\|_{(\ell)}\big)^{2n} ,
$$
and (8) with $n\to\infty$ gives $c_1\le c_0\,(\kappa_\ell\|f\|_{(\ell)})^2$. $\square$

For a profile with a wide support in space use a partition of unity on the scale $\ell$ in the
three space directions. A shift in space is unitary and commutes with $T_{\ell e_4}$. For
$g\in C^5(\mathbb R^3)$ let
$$
     |g|_*=\sum_{k\in\mathbb Z^3}\ \max_{|\mathbf n|\le5}\ \sup_{k+[0,1]^3}|\partial^{\mathbf n}g| .        \tag{9}
$$
If $\chi$ is supported in $[\ell/8,7\ell/8]$ and $|g|_*<\infty$, the operator $u_\ell(\chi)$ of
(5) for the profile $\chi(x_4)g(\mathbf x)$ satisfies
$$
                 \|u_\ell(\chi)\|\le C\ell^{-3}\kappa_\ell\,\|\chi\|_{(\ell)}\,|g|_* .                        \tag{10}
$$

## 3. The field at one time

**Theorem 2.** *Let $\varphi$ be one of the 30 marks and $|g|_*<\infty$. For $\varepsilon>0$ there
is a bounded operator $\Phi_\varepsilon(g)$, linear in $g$, with
$e^{-\sigma H}\Phi_\varepsilon(g)e^{-\sigma H}=\Phi_{\varepsilon+\sigma}(g)$ and*
$$
 \boxed{\ \|\Phi_\varepsilon(g)\|\le C_1\,\varepsilon^{-N_1}\,|g|_*\quad(0<\varepsilon\le1)\ },\qquad
   \Big\langle[F],\ \int\!\chi(t)\,e^{-tH}\,\varphi(g)\,e^{tH}dt\,[G]\Big\rangle
           =\omega_\infty\big((\Theta_pF)\,\overline O(\chi\otimes g)\,G\big)                                  \tag{11}
$$
*for words $F,G$ above the plane $x_4=\varepsilon$ and
$\operatorname{supp}\chi\subset(-\varepsilon,\varepsilon)$. Here $\varphi(g)$ is the sesquilinear
form on $\bigcup_\varepsilon e^{-\varepsilon H}\mathcal H$ with
$\varphi(g)(e^{-\varepsilon H}\psi',e^{-\varepsilon H}\psi)=\langle\psi',\Phi_\varepsilon(g)\psi\rangle$.*

*Proof.* Let $v(\chi)=e^{-\ell H}u_\ell(\chi)e^{-\ell H}$. For small $\sigma$ the shift
$\chi_\sigma=\chi(\cdot-\sigma)$ gives
$$
      v(\chi_\sigma)=e^{-(\ell+\sigma)H}\,u_\ell(\chi)\,e^{-(\ell-\sigma)H},\qquad\text{so}\qquad
      v(\chi')=H\,v(\chi)-v(\chi)\,H .                                                             \tag{12}
$$
Here $He^{-\ell H}$ is bounded by $1/\ell$. By iteration
$v(\chi^{(n)})=\sum_i\binom ni(-1)^{n-i}H^i\,v(\chi)\,H^{n-i}$ has norm at most
$C_n\ell^{-n}\|u_\ell(\chi)\|$. Now let $t_0=\ell/2$ and let $\eta\in C_c^\infty$ be one near
$t_0$ with support in $[\ell/8,7\ell/8]$. Then
$$
     \delta_{t_0}=\chi_1^{(7)}+\chi_0,\qquad \chi_1=\eta\,\tfrac1{6!}(t-t_0)_+^6\in C_c^5,\qquad
     \chi_0=-\sum_{i\ge1}\tbinom7i\eta^{(i)}\,\partial^{7-i}\tfrac1{6!}(t-t_0)_+^6\in C_c^\infty .    \tag{13}
$$
So define $\Phi_{3\ell/2}(g)=\sum_i\binom7i(-1)^{7-i}H^iv(\chi_1)H^{7-i}+v(\chi_0)$. By (10) its
norm is at most $C\ell^{-1}\ell^{-3}\kappa_\ell|g|_*$. The operators $v(\chi)$ are given by a
function $v(t)$ of $t$ that is smooth in norm, by the same argument for all derivatives, and
$\Phi_{3\ell/2}(g)$ is its value at $t_0$. For words $F,G$ the function
$\langle[F],v(t)[G]\rangle$ is the density in $t$ of the values in (11) with shifted words. Hence
the values of $\Phi$ for different $\ell$ fit together as stated, and $\Phi_\varepsilon$ is
defined for all $\varepsilon$ by shifts. This gives (11) with $N_1=N_0+4$. $\square$

So a field has a value at a sharp time as a form between vectors with exponentially decreasing
energy.

**Corollary 1 (energy bounds).** *Let $m>N_1$ be an integer. The form $\varphi(g)$ extends to
$D(H^m)$ and*
$$
         \boxed{\ |\varphi(g)(\psi',\psi)|\le C_m\,|g|_*\ \|(1+H)^m\psi'\|\ \|(1+H)^m\psi\|\ } .            \tag{14}
$$

*Proof.* Let $\nu=\min(a,b,1)$. By Theorem 2 $\|e^{-aH}\varphi(g)e^{-bH}\|\le C_1\nu^{-N_1}|g|_*$.
Since $(1+H)^{-m}=\Gamma(m)^{-1}\int_0^\infty a^{m-1}e^{-a}e^{-aH}da$, the form of
$(1+H)^{-m}\varphi(g)(1+H)^{-m}$ is at most
$\Gamma(m)^{-2}\iint(ab)^{m-1}e^{-a-b}\,C_1\nu^{-N_1}|g|_*\,da\,db$. This is finite for $m>N_1$,
because $\nu^{-N_1}\le\max(1,a^{-N_1})\max(1,b^{-N_1})$. $\square$

## 4. Operators

Let $\mathcal D=\bigcap_kD(H^k)$. It is dense in $\mathcal H$. For $h\in C_c^\infty(\mathbb R^4)$,
or $h\in\mathcal S(\mathbb R^4)$, write $h_t(\mathbf x)=h(t,\mathbf x)$. The first argument is now
**real** time. Put
$$
        \varphi(h)=\int dt\ e^{\mathrm iHt}\,\varphi(h_t)\,e^{-\mathrm iHt},\qquad
        |h|_{1,j}=\sum_{i\le j}\int|\partial_t^ih_t|_*\,dt .                                     \tag{15}
$$
The classes of words are a core for each power $H^k$. Indeed they are dense, they lie in
$\mathcal D$, because a word can be shifted back a little, and $e^{-tH}$ maps them to themselves.

**Theorem 3.** *Let $m$ be as in Corollary 1.*

1. *$\varphi(h)$ is an operator from $\mathcal D$ to $\mathcal D$, and for all $k\ge0$*
$$
 \boxed{\ \|(1+H)^k\varphi(h)\psi\|\le C_k\,|h|_{1,k+m}\,\|(1+H)^{k+2m}\psi\|\ } .                     \tag{16}
$$

2. *$[H,\varphi(h)]=\mathrm i\varphi(\partial_th)$ on $\mathcal D$, and
$U\varphi(h)U^{-1}=\varphi(h(\cdot-s,\cdot-\mathbf y))$ for
$U=e^{\mathrm iHs-\mathrm i\mathbf y\cdot\mathbf P}$.*

3. *$\langle\psi',\varphi(h)\psi\rangle=\langle\varphi^\dagger(\bar h)\psi',\psi\rangle$ on
$\mathcal D$. Here $\varphi^\dagger$ is the field with the index of the reflection at $x_4=0$
applied to that of $\varphi$. So $\varphi(h)$ is closable.*

*Proof.* By (14) the integral in (15) converges as a form on $D(H^m)$. On $\mathcal D$ an
integration by parts gives $H\varphi(h)-\varphi(h)H=\mathrm i\varphi(\partial_th)$ in the sense of
forms. So
$$
  (1+H)^{k+m}\varphi(h)=\sum_i\tbinom{k+m}i\,\mathrm i^i\,\varphi(\partial_t^ih)\,(1+H)^{k+m-i} .
$$
Let $\psi',\psi\in\mathcal D$. Write $(1+H)^k\psi'=(1+H)^{k+m}(1+H)^{-m}\psi'$. Then (14) gives
$$
 |\varphi(h)((1+H)^k\psi',\psi)|\le\sum_iC\,|h|_{1,k+m}\ \|\psi'\|\ \|(1+H)^{k+2m-i}\psi\| .
$$
So for $k=0$ the form defines a vector $\varphi(h)\psi$, and this vector is in $D(H^k)$ for each
$k$ with (16). The commutator is the one above. The covariance follows from (15) and from the
unitary shifts in space. For item 3 let $F,G$ be words. By (7), or directly by (11) and
$\Theta_p^2=1$, $\varphi(g)([F],[G])$ is the complex conjugate of
$\varphi^\dagger(\bar g)([G],[F])$, where
$\Theta_p\overline O_\varphi(\chi\otimes g)=\overline O_{\varphi^\dagger}(\bar\chi(-\cdot)\otimes\bar g)$.
This extends to all vectors in $D(H^m)$ by (14), since the classes of words are a core for $H^m$.
And $H$ is self-adjoint. An operator whose adjoint is densely defined is closable. $\square$

So all products $\varphi_1(h_1)\cdots\varphi_n(h_n)$ are defined on $\mathcal D$ and map it to
itself. In particular $\mathcal D$ contains $\Omega$ and all vectors
$\varphi_1(h_1)\cdots\varphi_n(h_n)\Omega$.

**Corollary 2.** *The closed span of the vectors $\varphi_1(h_1)\cdots\varphi_n(h_n)\Omega$
contains the classes of all words whose marks have supports in disjoint slabs of Euclidean time.*

*Proof.* Such a class is an integral over $0<t_1<\dots<t_n$ of
$e^{-t_1H}\varphi_1(g_1)e^{-(t_2-t_1)H}\varphi_2(g_2)\cdots\Omega$, for profiles
$\chi_i\otimes g_i$, by Theorem 2. Let $\psi$ be orthogonal to all
$\varphi_1(h_1)\cdots\varphi_n(h_n)\Omega$. The function
$\langle\psi,e^{\mathrm iz_1H}\varphi_1(g_1)e^{\mathrm iz_2H}\varphi_2(g_2)\cdots\Omega\rangle$ is
holomorphic for $\operatorname{Im}z_i>0$. Split each $e^{\mathrm iz_jH}$ in two halves. Then (11)
bounds the function by a power of $1/\operatorname{Im}z_j$ near the real points. By (16) its
integral with test functions $h_j$ converges to
$\langle\psi,\varphi_1(h_1)\cdots\varphi_n(h_n)\Omega\rangle=0$, with suitable $h_i$. So its
boundary value is zero as a distribution, and the function is zero, also at $z_1=\mathrm it_1$,
$z_2=\mathrm i(t_2-t_1)$ and so on. $\square$

We do not show that the classes of words with overlapping times are in this span, so we do not
claim that $\Omega$ is cyclic in $\mathcal H$.

## 5. Localized supercharges

Let $J_{\mu\alpha}=J^{u_\infty}_{\mu\alpha}$ be the conserved current of Theorem 4 of the
supercurrent note for the two plus components $\alpha$, and $\bar J_{\mu\dot\alpha}$ the one for
the two minus components. Their marks have coefficients of absolute value at most $C$. Write
$J_{\mu\alpha}(g)$ for the form at time zero of Theorem 2 and
$$
      j^0_\alpha=J_{4\alpha},\qquad j^k_\alpha=-\mathrm i\,J_{k\alpha}\quad(k=1,2,3)
$$
for the current in real time. Take $\chi\in C_c^\infty(\mathbb R^3)$ with $\chi=1$ for
$|\mathbf x|\le1$, and $h\in C_c^\infty(\mathbb R)$ with $\int h=1$. For $R\ge1$, $\tau>0$ let
$$
 \boxed{\ Q_\alpha(R,\tau)=\int dt\,\frac1\tau h\Big(\frac t\tau\Big)\int d^3x\ \chi\Big(\frac{\mathbf x}R\Big)\,j^0_\alpha(t,\mathbf x)\ },
    \tag{17}
$$
that is $\varphi(h')$ of (15) for the field $j_\alpha^0$ and
$h'(t,\mathbf x)=\tau^{-1}h(t/\tau)\chi(\mathbf x/R)$, and the same with $\bar J$ for
$\overline Q_{\dot\alpha}(R,\tau)$.

**Theorem 4.** *(a) All four operators map $\mathcal D$ to itself, they are closable, and for all
$k$*
$$
   \|(1+H)^kQ_\alpha(R,\tau)\psi\|\le C_k\,R^3\,(1+\tau^{-1})^{k+m}\,\|(1+H)^{k+2m}\psi\| .                     \tag{18}
$$
*(b) As forms on $D(H^{m+1})$, and as operators after smearing in real time,*
$$
      \mathrm i[H,j^0_\alpha(g)]=\sum_kj^k_\alpha(\partial_kg) .                                                  \tag{19}
$$
*So $e^{\mathrm iHs}Q_\alpha(R,\tau)e^{-\mathrm iHs}$ has the derivative*
$\int dt\,\tau^{-1}h(\frac{t-s}\tau)\,\frac1R\sum_kj^k_\alpha(t,(\partial_k\chi)(\cdot/R))$ *on
$\mathcal D$, which contains the current in the shell $|\mathbf x|\ge R$ only.*

*(c) One can take the vector of $\bar J$ to be $\overline{u_\infty}$. Let $\mathsf C$ be the
charge matrix of the packets, with $\gamma_\mu^T=-\mathsf C\gamma_\mu\mathsf C^{-1}$, and
$\mathsf S=\mathsf C\gamma_4$, which exchanges the chiralities and satisfies
$\mathsf S\overline{\mathsf S}=1$. Let $\overline Q$ be formed with $\bar\chi,\bar h$. Then*
$$
     Q_\alpha(R,\tau)^*\ \supset\ -\sum_{\dot\beta}\mathsf S_{\alpha\dot\beta}\,\overline Q_{\dot\beta}(R,\tau) .            \tag{20}
$$
*This is an inclusion. The closures of the two sides are not shown to be equal.*

*Proof.* (a) is Theorem 3 with $|\chi(\cdot/R)|_*\le CR^3$ and
$\int|\partial_t^i(\tau^{-1}h(t/\tau))|dt\le C_i\tau^{-i}$. (b) Let $F,G$ be words above
$x_4=\varepsilon$ and $f=\chi_0\otimes g$ with
$\operatorname{supp}\chi_0\subset(-\varepsilon,\varepsilon)$. Conservation gives
$\omega_\infty((\Theta_pF)\,J_{\mu\alpha}(\partial_\mu f)\,G)=0$. By (11) this is
$$
     \int\Big(\chi_0'(t)\,J_{4\alpha}(t,g)+\chi_0(t)\sum_kJ_{k\alpha}(t,\partial_kg)\Big)dt=0,\qquad
         J_{\mu\alpha}(t,g)=e^{-tH}J_{\mu\alpha}(g)e^{tH} .
$$
So $\partial_tJ_{4\alpha}(t,g)=\sum_kJ_{k\alpha}(t,\partial_kg)$, and at $t=0$ one has
$-[H,J_{4\alpha}(g)]=\sum_kJ_{k\alpha}(\partial_kg)$. Multiply by $-\mathrm i$. By (14) both sides
are continuous forms on $D(H^{m+1})$, and the classes of words are a core for $H^{m+1}$.

(c) By §1 of the reflection of the current, $\Theta_p$ acts on $X$ by $\mathsf S$, on
$F_{\rho\sigma}$ by $\epsilon_\rho\epsilon_\sigma$ with $\epsilon_4=-1$ and $\epsilon_k=1$, and by
conjugation on coefficients. This is the action in field order, where (3) there absorbs the factor
$\mathrm i$ of an odd letter. The matrices $\gamma_\mu$ are Hermitian, so
$\bar\gamma_\mu=\gamma_\mu^T=-\mathsf C\gamma_\mu\mathsf C^{-1}$ and
$\bar\gamma_\mu\mathsf S=\epsilon_\mu\mathsf S\gamma_\mu$. Hence both columns
$S_\mu=\gamma(F)\gamma_\mu X$ and $T_\mu=\sum_\nu F_{\mu\nu}\gamma_\nu X$, with three and one
matrices, are multiplied by the same factor $\epsilon_\mu\mathsf S$. The renormalization commutes
with this action by §2 there. So for a profile $f$ with image $\bar f\circ\theta$
$$
        \Theta_p\,J^u_{\mu\alpha}(f)=\epsilon_\mu\sum_{\dot\beta}\mathsf S_{\alpha\dot\beta}\,
                   \bar J^{\,\bar u}_{\mu\dot\beta}(\bar f\circ\theta) .                          \tag{21}
$$
The derivative $\partial_4$ changes its sign under $\theta$, and so $\epsilon_\mu$ cancels in the
divergence. Thus the reflection maps (18) of the supercurrent note for $u_\infty$ to the same
equation for $\bar J^{\,\overline{u_\infty}}$. The conserved line is unique, by §4 of [the note on
the phase](overlap_current_phase_dec25.md), blob **74ff4c73469dbef9ecc1b11e5e54a8da1c763000**. Now
(20) is item 3 of Theorem 3 for $\mu=4$. $\square$

There is no truncation. $\mathcal H$ is the full space of the functional, and $\mathcal D$ is
defined by $H$ alone. The exponents $m$ and $N_1$ are not optimal, and the power $R^3$ comes from
the triangle inequality.

## 6. In almost every sector

The sector note writes $\omega_\infty=\int\omega_\lambda\,d\mu(\lambda)$ with functionals
$\omega_\lambda$ that cluster in the mean.

**Theorem 5.** *For $\mu$-almost every $\lambda$ the bound (6) holds in the Hilbert space
$\mathcal H_\lambda$ of $\omega_\lambda$ with the same $\kappa_\ell$, for all $\ell$ and all well
placed marks. So all statements of §§2–5 hold for $\omega_\lambda$, with the same constants.*

*Proof.* Let $a$ and $\ell$ be as in Theorem 1, $\kappa=\kappa_\ell\|f\|_{(\ell)}$, and
$G\in\mathcal V_+$. Put
$$
          Y=\kappa^2(\Theta_pG)\,G-\big(\Theta_p(a\,T_{\ell e_4}G)\big)\,a\,T_{\ell e_4}G\ \in\mathcal W .
$$
We claim $\omega_\lambda(Y)\ge0$ for almost all $\lambda$. For an even word $A$ let $D_A$ be the
bounded operator with $\langle G',D_AG\rangle=L((\Theta_pG')G,A)$, which exists by (6) of the
sector note. It commutes with $\hat a$, by (7) and since $L(T_vW,A)=L(W,A)$ by (5) there. By Lemma
3 (3) there $D_A^*=D_{\Theta_pA}$. Moreover
$$
    \langle G',D_{A_1}\cdots D_{A_n}G\rangle=\int\omega_\lambda((\Theta_pG')G)\,\omega_\lambda(A_1)\cdots\omega_\lambda(A_n)\,d\mu(\lambda).
$$
For $n=0$ this is the decomposition of $\omega_\infty$. For the step to $n$ let the boxes $Q$
above all supports tend to infinity. By (2) there the vectors $[G\,(A_n)_Q]$ are bounded, and they
converge weakly to $D_{A_n}[G]$. Insert $G\,(A_n)_Q$ for $G$ in the formula for $n-1$ factors. The
right side converges by (8) there and dominated convergence. In particular the $D_A$ commute. Let
$P(\lambda)$ be a polynomial in the numbers $\omega_\lambda(A)$ and $D_P$ the operator with the
$D_A$ in their place. Then
$$
   \int|P(\lambda)|^2\,\omega_\lambda(Y)\,d\mu=\kappa^2\|D_P[G]\|^2-\|\hat a\,D_P[G]\|^2\ge0
$$
by (6). The functions $\lambda\mapsto\omega_\lambda(A)$ on the compact set $\mathcal K$ are
continuous and separate its points, and the conjugate of $\omega_\lambda(A)$ is
$\omega_\lambda(\Theta_pA)$. So the polynomials $P$ are dense in the continuous functions, and
$\omega_\lambda(Y)\ge0$ almost everywhere. Take countable dense sets of profiles and words. Both
sides are continuous in the profiles.

In §§3 and 4 only (6), translation invariance and positivity are used. In §5 the conservation of
the current holds for $\omega_\lambda$ by (e) of the sector note. $\square$

By Theorem 4 of the sector note the current is not zero in almost every $\mathcal H_\lambda$.

## 7. The vacuum representation of the field algebra

Let $\omega$ be one of the functionals $\omega_\lambda$ of Theorem 5 that is an extreme point, and
leave out the index $\lambda$. For an open set $O\subset\mathbb R^4$ of real space-time let
$\mathcal P(O)$ be the algebra of operators on $\mathcal D$ generated by $1$ and by $\varphi(h)$,
$h\in C_c^\infty(O)$, for the 30 marks. Put $\mathcal P=\mathcal P(\mathbb R^4)$. By Theorem 3 it
is a $*$-algebra with $A^\dagger=A^*|_{\mathcal D}$, the shifts
$U(t,\mathbf y)=e^{\mathrm iHt-\mathrm i\mathbf y\cdot\mathbf P}$ map $\mathcal P(O)$ onto the
algebra of the shifted set, and they leave $\Omega$ invariant. Let $\mathcal H^0$ be the closure
of $\mathcal P\Omega$.

**Theorem 6.** *(a) The shifts and all $A\in\mathcal P$ map $\mathcal P\Omega$ to itself. On
$\mathcal H^0$ one has $H\ge0$, $\Omega$ is cyclic for $\mathcal P$, and it is the only vector
invariant under all $U(t,\mathbf y)$, up to a factor.*

*(b) For $A,B\in\mathcal P$ and boxes $Q\subset\mathbb R^4$ whose sides tend to infinity*
$$
   \frac1{|Q|}\int_Q\langle\Omega,\,A\,U(t,\mathbf y)\,B\,\Omega\rangle\,dt\,d\mathbf y\ \longrightarrow\
           \langle\Omega,A\,\Omega\rangle\,\langle\Omega,B\,\Omega\rangle ,                              \tag{22}
$$
*uniformly in the position of $Q$.*

*(c) The state $\langle\Omega,\cdot\,\Omega\rangle$ on $\mathcal P$ is an extreme point of the set
of states of $\mathcal P$ that are invariant under all shifts.*

*Proof.* (a) $U\mathcal PU^{-1}=\mathcal P$ and $U\Omega=\Omega$. So $\mathcal H^0$ is invariant
under the group and reduces $H$ and $\mathbf P$. A vector invariant under $U$ has
$H\psi=\mathbf P\psi=0$, so it is invariant under all shifts of the note on translations. By
Theorem 1 of the sector note it is a multiple of $\Omega$.

(b) By the mean ergodic theorem the averages of $U(t,\mathbf y)$ over boxes converge strongly to
the projection to the invariant vectors. Moving $Q$ multiplies the average by a unitary operator
that is one on the range of this projection, so the convergence is uniform in the position. Take
the inner product of $A^\dagger\Omega$ with the average applied to $B\Omega$.

(c) Let $\langle\Omega,\cdot\,\Omega\rangle=c\,\omega_1+(1-c)\,\omega_2$ with $0<c<1$ and two such
states. Then $|\omega_1(A^\dagger B)|^2\le c^{-2}\|A\Omega\|^2\|B\Omega\|^2$. So there is a
bounded operator $T$ on $\mathcal H^0$ with
$\omega_1(A^\dagger B)=\langle A\Omega,TB\Omega\rangle$. Since $\omega_1$ is invariant, $T$
commutes with $U$. So $T\Omega$ is invariant, and $T\Omega=z\Omega$. For $B=1$ this gives
$\omega_1(A^\dagger)=z\langle A\Omega,\Omega\rangle=z\langle\Omega,A^\dagger\Omega\rangle$, and
$A=1$ gives $z=1$. $\square$

The space $\mathcal H^0$ is larger than $\mathbb C\Omega$. By Corollary 2 with one mark it
contains the classes $[J(f)]$ of the conserved current. They are odd, so they are orthogonal to
$\Omega$, and by Theorem 4 of the sector note not all of them vanish, for almost every $\lambda$.

So for almost every $\lambda$ the algebra of these fields has a vacuum representation with
$H\ge0$, with the extremality axiom (c) and the cluster property (22). Different $\lambda$ may
give inequivalent representations. The energy is positive in the sense $H\ge0$ only, and a forward
cone is not shown. The algebras $\mathcal P(O)$ are local in the sense of the supports. That
operators with spacelike supports commute up to a sign is not shown.

## 8. What this gives and what it does not

* **F01.** Its first clause asks for time-smeared spatial integrals of the renormalized
  supercurrent, with explicit smooth cutoffs and all spinor components. This is (17). The second
  asks that they act on a specified dense physical domain with quantitative energy and domain
  estimates, and without a truncated space. This is Theorem 4 (a) on $\mathcal D=\bigcap_kD(H^k)$.
  Not covered are the following. "The renormalized physical supercurrent supplied by E" rests on
  E09, which is partial: the current is the one of the supercurrent note, normalized by a reading
  at level zero. The functional is a limit along a subsequence. That spin is antiperiodic on all
  axes is a scope decision. It is not shown that $Q_\alpha(R,\tau)\ne0$; only the current is known
  to be nonzero. Whether the clauses are met is for a separate scope review.
* **D09.** The 24 currents and the six bilinears are closable operator-valued distributions on one
  dense invariant domain, with energy bounds. Fields of dimension four and higher are not treated:
  their values with separated supports have not been shown to be invariant under small
  translations. Graded locality at spacelike distance is **not** shown, and electric observables
  are not treated.
* **F04.** For the localized operators there is the inclusion (20) between the two chiralities.
  The closures are not shown to be adjoint to each other, and their domains are not determined.
  This is what the second clause asks for.
* **D08.** The fields act on the space of the note on translations. For almost every sector
  Theorem 6 gives a cyclic representation of their algebra with $H\ge0$ and one invariant vector,
  on the closed subspace $\mathcal H^0$ of $\mathcal H_\lambda$, which may be smaller than
  $\mathcal H_\lambda$. Lorentz transformations and the forward cone are missing.

* **D12.** Its first clause asks for a vacuum representation with positive energy and the chosen
  cluster or extremality axiom for its local algebra. Theorem 6 (b) and (c) are such statements
  for the 30 fields. No rule selects one $\lambda$. The infrared conditions of the second clause
  are proposed in the sector note. Whether this is enough is for a separate scope review.

It does not give the following.

* A limit $R\to\infty$ of the localized charges, or a bound of the shell term in (b) that is
  uniform in $R$. This needs information on large distances.
* Spacelike commutativity, a forward cone for $(H,\mathbf P)$, or a continuous rotation.
* The action of the charges on the fields as an identity between operators. [The note on the
  action of the supercurrent](overlap_supercharge_action_dec25.md), blob
  **407b0cef3ceed85256150d3a01715276e270ec4a**, has it for Euclidean words.
* Cyclicity of $\Omega$ in all of $\mathcal H$ or $\mathcal H_\lambda$, essential
  self-adjointness, or an algebra of bounded operators.
* A sharp power in (14). The exponent $N_0$ is not computed.
* Gauge or elementary fields as operators. All fields here are gauge-invariant.

## 9. Finite check

    python3 -I -B -W error check_overlap_energy_bounds_dec25.py

The [checker](check_overlap_energy_bounds_dec25.py) tests finite statements used above.

* The recursion (3) with sample functions for $p_s,b_s,E_s$, for $q$ up to $10^9$. It closes at
  the level $q$, and $\log(r^{-1}e^{(1+x_q)-x_0})/\log(1/a_q)$ stays bounded. If one observes at
  the level $q+K_0$, each cell has $L^{4K_0}$ blocks, and
  $\log(r^{-1}e^{(1+x_{q+K_0})L^{4K_0}})/\log(1/a_q)$ grows with $K_0$. The sample functions are
  not those of the packets, and the margins are large, so only gross failures are seen. Also the
  payment of the constant radius for up to $10^8$ labels.
* (7), the convexity of $c_n$ and (8) for slab operators of a finite model with one Hamiltonian,
  with a complex profile that is not symmetric.
* (13) on exponentials, and the value of the field at one time from profiles that are piecewise
  polynomials, entry by entry.
* The commutator with $H$, the covariance under real time shifts, the identity for
  $(1+H)^n\varphi(h)$ that gives (16), and the adjoint for complex $h$, in the same model with a
  field that grows with the energy. The bounds (14) and (16) are also evaluated. In a finite
  matrix every bound of this kind holds with some constant, so this does not test the domains or
  the condition $m>N_1$.
* The signs in (19), for one pair of states. The rules
  $\gamma_\mu^T=-\mathsf C\gamma_\mu\mathsf C^{-1}$ and $\mathsf S\overline{\mathsf S}=1$, and the
  reflection (21) of the two columns $S_\mu,T_\mu$, with the sign $+$ for all directions. The
  overall phase of $\mathsf S$ is an input: these rules do not change if $\mathsf S$ is multiplied
  by a phase.

It does not test Proposition 1 for the packets, any limit, §§6–7, or an interacting integral.

## 10. Review

This is an AI review inside one model family, and not external refereeing. A separate agent of the
author's family read the note against the cited packets and tried to break Proposition 1. It wrote
its own programs, with the functions $b_s,S_s$ of the packets in the recursion (3), and made 71
deliberate changes of two versions of the checker. It found no error that blocks a theorem. It
found the following.

* The payment of the constant radius was made after the supremum over the number of labels. This
  is false, since that number is not bounded. Now it is made for each number before the supremum.
* The order of the constants in the delay $K_0$, the reason why the chessboard estimate holds for
  cells smaller than $a_0$, the case of finite sums in Theorem 1, the core in §4 and the induction
  in §6 were not written out.
* A profile in the proof of Theorem 3 was not conjugated.
* The sign in (20) was left open, and (20) was described as an adjoint relation and not as an
  inclusion.
* The checker used symmetric profiles, which do not see the reflection. It was changed.

The agent then read the changed passages and the new §7. It accepts them. It corrected one
reference in §1 and asked for the present form of the items D08 and D12 in §8. These last changes
were made by the author. The agent did not check the estimates inside the packets, their November
inputs, or the proofs of the short-distance and sector notes beyond the statements used. The
author's own run of 35 deliberate changes of the final checker leaves three that are not caught.
Two of them are weaker bounds or radii with large margins, and one is the phase of $\mathsf S$.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
