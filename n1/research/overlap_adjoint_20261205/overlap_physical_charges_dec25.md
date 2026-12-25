# The normalized supercurrent, its localized charges, and one vacuum for them

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap F01, E09 and D12.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 25 December 2026 UTC.
Input main **3e2cadc6**. Use
[the energy note](overlap_energy_bounds_dec25.md),
blob **e5ce1550d18b6510a95680b5c2920a2690c8e831**,
[the action note](overlap_supercharge_action_dec25.md),
blob **407b0cef3ceed85256150d3a01715276e270ec4a**,
[the sector note](overlap_clustered_sectors_dec25.md),
blob **ae5e9fe1fcda522f1bd1a6995dfafc151b35fb0b**,
[the short-distance note](overlap_short_distance_dec25.md),
blob **d15ad761d9ce7ffdf0b246d21c0c47e56441c27b**,
[the supercurrent note](overlap_supercurrent_separated_dec25.md),
blob **c7243f773b7215c5e43a3654569860108ad099b8**,
[the note on the phase](overlap_current_phase_dec25.md),
blob **74ff4c73469dbef9ecc1b11e5e54a8da1c763000**,
[the products note](overlap_composite_products_dec25.md),
blob **cbd49ed9fdf7295ae6f73b539d1163f0c75be4c6**,
[the note on the current](overlap_gram_current_dec25.md),
blob **7ecbab3ee4ef257b869ea60f1e3562b8c0e60005**, and
[the note on translations](overlap_antiperiodic_states_dec25.md),
blob **29703740ecaae04097e2ee4d223ae7b8436f0ae7**.

The action note shows that the iterated flux of the conserved currents $J,\bar J$ acts on the two
scalar bilinears as a number $a$ times the derivative. The energy note makes the localized spatial
integrals of $J$ operators. The sector note splits the four-space functional into clustered parts.
This note joins the three.

* The number $a$ is positive. It is the same number for each of the 30 fields that is used as a
  probe at short distance, and in each part of the decomposition. If the current is normalized by
  $a=1$, its short-distance limit is the free supercurrent with a fixed coefficient. No constant
  and no logarithm is left (Theorems 1 and 2).
* The localized charges act on the smooth vectors of the space that the fields generate from the
  vacuum. This space is the same for real and for Euclidean time (Lemma 2). The charges do not
  annihilate the vacuum, for all radii and times outside a locally finite set (Theorem 3).
* One clustered part can be selected as a limit of the finite boxes, with even gauge-invariant
  insertions that are moved to infinity (Theorem 4). For it we state the conditions under which
  charges are to be defined (§6).

No new estimate of the packets is made. The result is conditional on the packets cited and on
their November inputs. Spin is antiperiodic on all four axes. No grade is changed here.

## 1. The free flux on one letter

Let $\langle\ \rangle_0$ be the free functional (4) of the short-distance note, with the letters
in field order as in §1 of the note on the phase. For each color
$$
   \langle X(x)X(0)^T\rangle_0=-\kappa\,\frac{\slashed x\,\mathsf C^{-1}}{|x|^4},\qquad
   \langle A_\mu(x)A_\nu(0)\rangle_0=\kappa'\,\frac{\delta_{\mu\nu}}{|x|^2},\qquad\kappa,\kappa'>0 .      \tag{1}
$$
Here $\mathsf C$ is the charge matrix, with $\gamma_\mu^T=-\mathsf C\gamma_\mu\mathsf C^{-1}$. The
matrices $\gamma_\mu\mathsf C^{-1}$ and $\gamma_\mu\gamma_\nu\mathsf C^{-1}$, $\mu\ne\nu$, are
symmetric. The kernels in (4) there give $\kappa'=1/\pi^2$, and $\kappa=1/\pi^2$ after the sign of
the odd pair in field order. Only $\kappa\kappa'>0$ is used, and it also follows from positivity.
The reflection acts on $X$ by $\mathsf S=\mathsf C\gamma_4$, by §5 of the energy note. For a
letter at the distance $t$ from the plane the reflected form is
$$
        \mathsf S\,\langle X(-te_4)X(te_4)^T\rangle_0
              =\kappa\,(2t)^{-3}\,\mathsf S\gamma_4\mathsf C^{-1}=\kappa\,(2t)^{-3} ,            \tag{2}
$$
and the reflected form of the six components of $F$ is $\kappa'(2t)^{-4}$ times a positive matrix.
The form of the products $F_{ab}X_\alpha$ is the tensor product of the two. By Theorem 1 of the
short-distance note it is a limit of positive forms of $\omega_\infty$ on currents. So
$\kappa\kappa'>0$.

Let $S_\mu=\gamma(F)\cdot\gamma_\mu X$ for plus output spin, so with $X$ of minus chirality, and
$\bar S_\mu$ the same expression for minus output spin. Here
$\gamma(F)=\frac12\sum F_{ab}\gamma_a\gamma_b$. As in the action note
$t^\nu_{\alpha\dot\alpha}=(\gamma_\nu\mathsf C^{-1})_{\alpha\dot\alpha}$. Let $f\in C_c^\infty$ be
one near a point and zero near all other supports. The *free flux* $\mathsf Q^0_\alpha$ on a
product of letters at this point is $S_{\mu\alpha}(\partial_\mu f)$ times the product, contracted
with it. Since $\partial_\mu S_\mu=0$ away from other fields, it does not depend on $f$.
$\overline{\mathsf Q}{}^0_{\dot\alpha}$ is the same for $\bar S$.

**Lemma 1.** *The free fluxes are odd derivations on products of letters. With $c_1=2\pi^2\kappa$
and $c_2=-4\pi^2\kappa'$*
$$
   \mathsf Q^0_\alpha X_\beta=c_1\,(\gamma(F)\mathsf C^{-1})_{\alpha\beta},\qquad
   \mathsf Q^0_\alpha X_{\dot\beta}=0,\qquad
   \mathsf Q^0_\alpha F_{\mu\nu}=c_2\big(\partial_\mu(\gamma_\nu X)_\alpha-\partial_\nu(\gamma_\mu X)_\alpha\big) ,   \tag{3}
$$
*and the same for $\overline{\mathsf Q}{}^0$ with the chiralities exchanged. On all letters
$X_\beta,X_{\dot\beta},F_{\mu\nu}$, and so on all their products,*
$$
 \boxed{\ \{\mathsf Q^0_\alpha,\overline{\mathsf Q}{}^0_{\dot\alpha}\}
             =c_0\sum_\nu t^\nu_{\alpha\dot\alpha}\,\partial_\nu,\qquad
                      c_0=-2c_1c_2=16\pi^4\kappa\kappa'>0\ } .                                    \tag{4}
$$

*Proof.* If both letters of $S$ contract with letters of the product, the integral over a sphere
of radius $r$ is homogeneous in $r$ of a degree at most $-4$. It does not depend on $r$, so it is
zero. What is left is the sum over the contractions with one letter, with the sign of the order.
So the flux is a derivation. For one letter integrate over a small sphere around it. The function
$f$ decreases outwards, so the flux is $-\oint n_\mu S_\mu$. For $X_\beta$ this is
$\kappa\,\gamma(F)\oint\slashed n\slashed n\,\mathsf C^{-1}=2\pi^2\kappa\,\gamma(F)\mathsf C^{-1}$,
and terms with derivatives of $F$ vanish with the radius. For $F_{\mu\nu}$ the contraction of the
two curvatures is
$$
   \langle\gamma(F(x))F_{\mu\nu}(0)\rangle_0=\kappa'\Big(\frac{2[\gamma_\mu,\gamma_\nu]}{|x|^4}
        -\frac{4\big(x_\mu[\slashed x,\gamma_\nu]-x_\nu[\slashed x,\gamma_\mu]\big)}{|x|^6}\Big) .
$$
The part with $X$ at the point itself is proportional to the inverse radius, so it is zero. In the
part linear in $\partial X$ the first term gives $\slashed\partial X=0$. In the second
$[\slashed n,\gamma_\nu]\slashed n=2n_\nu\slashed n-2\gamma_\nu$, and $n_\mu n_\nu$ cancels in the
antisymmetric part. With $\oint n_\mu n_\rho=\frac{\pi^2}2\delta_{\mu\rho}$ the rest is
$-4\pi^2\kappa'(\partial_\mu\gamma_\nu X-\partial_\nu\gamma_\mu X)$.

*(4) on $F$.* By (3), by the symmetry of $\gamma(F)\mathsf C^{-1}$ and by
$\mathsf C^{-1}\gamma_\nu^T=-\gamma_\nu\mathsf C^{-1}$
$$
   \{\mathsf Q^0_\alpha,\overline{\mathsf Q}{}^0_{\dot\alpha}\}F_{\mu\nu}
     =c_1c_2\,\partial_\mu\big([\gamma_\nu,\gamma(F)]\mathsf C^{-1}\big)_{\alpha\dot\alpha}-(\mu\leftrightarrow\nu)
     =2c_1c_2\sum_\lambda t^\lambda_{\alpha\dot\alpha}(\partial_\mu F_{\nu\lambda}-\partial_\nu F_{\mu\lambda}) .
$$
By the Bianchi identity the bracket is $-\partial_\lambda F_{\mu\nu}$.

*(4) on $X_\beta$.* Only $\overline{\mathsf Q}{}^0\mathsf Q^0$ contributes. By
$\slashed\partial X=0$ the terms with equal indices can be added, and
$$
   \overline{\mathsf Q}{}^0_{\dot\alpha}\mathsf Q^0_\alpha X_\beta
       =c_1c_2\sum_{a,b}(\gamma_a\gamma_b\mathsf C^{-1})_{\alpha\beta}\,(\gamma_b\partial_aX)_{\dot\alpha},\qquad
   \sum_b(\gamma_b\mathsf C^{-1})_{\dot\gamma\beta}(\gamma_bX)_{\dot\alpha}=-2(\mathsf C^{-1})_{\dot\gamma\dot\alpha}X_\beta .
$$
The second equation is the Fierz identity for $2\times2$ matrices. It gives (4). For
$X_{\dot\beta}$ exchange the chiralities, and use that $t^\nu$ is symmetric. $\square$

*The sign.* In a product of words the factor at the smaller time stands on the left. So the flux
of $J_\mu(\partial_\mu f)$ is formally the graded commutator with
$Q_\alpha=\int d^3x\,J_{4\alpha}$, and $\partial_4B=-[H,B]$, $\partial_kB=-\mathrm i[P_k,B]$.
Hence (4) with $a$ in place of $c_0$ reads
$\{Q_\alpha,\overline Q_{\dot\alpha}\}=-a\,(t^4H+\mathrm i\sum_kt^kP_k)_{\alpha\dot\alpha}$. By
(20) of the energy note $Q_{\alpha'}^*$ is
$-\sum\mathsf S_{\alpha'\dot\alpha}\overline Q_{\dot\alpha}$, and $\mathsf St^4=1$. So formally
$$
   Q_\alpha Q_{\alpha'}^*+Q_{\alpha'}^*Q_\alpha=a\,\Big(H+\sum_kP_k\sigma_k\Big)_{\alpha\alpha'},\qquad
               \sigma_k=\mathrm i\,t^k\mathsf S^T .                                                    \tag{5}
$$
On plus spinors the $\sigma_k$ are three Hermitian matrices with
$\sigma_j\sigma_k+\sigma_k\sigma_j=2\delta_{jk}$. So (5) agrees with $H\ge0$ only for $a>0$. We do
**not** claim (5) as an identity between operators. If it held it would also give
$H\ge|\mathbf P|$, which is not known here. That $a>0$ is proved next.

## 2. The normalization

Let $J=J^{u_\infty}$ be the conserved current with plus output spin, $|u_\infty|=1$, and
$\bar J=\bar J^{\,\overline{u_\infty}}$ its reflection image, as in Theorem 4 (c) of the energy
note. Let $B_1,B_2$ be the scalar bilinears of the action note. Take $g$, and cutoff functions in
$C_c^\infty$ with $f_2=1$ near $\operatorname{supp}g$, $f=1$ near $\operatorname{supp}f_2$ and
$f_1=1$ near $\operatorname{supp}f$. Let $W$ be separated from $\operatorname{supp}f_1$. By (18)
and (24) of the action note, and the proof of its Theorem 3,
$$
 \omega_\infty\Big(\big[\bar J_{\nu\dot\alpha}(\partial_\nu f_1)-\bar J_{\nu\dot\alpha}(\partial_\nu f_2)\big]\,
           J_{\mu\alpha}(\partial_\mu f)\,B(g)\,W\Big)
     =a\sum_\nu t^\nu_{\alpha\dot\alpha}\,\omega_\infty\big((\partial_\nu B)(g)\,W\big),\qquad B=B_1,B_2 .           \tag{6}
$$
The supports of the factors in each term are disjoint. For a field $O$ in place of $B$ let
$\mathcal L_{\alpha\dot\alpha}(O,g;W)$ be the left side of (6). In the next theorem all cutoff
functions and profiles are scaled by $a_q$, as in $f^{(q)}$ of the short-distance note.

**Theorem 1.** *(a) $a>0$.*

*(b) Let $O^{[q]}$ be any one of the 24 currents or six bilinears normalized at the level $q$,
with a fixed vector $v\ne0$, and $\Phi_O$ its free field. Let $W^{(q)}$ be a finite sum of
products of such fields with disjoint supports, also disjoint from that of $f_1$. All products in
the sum contain the same number of currents and the same number of bilinears. Let
$z=\sum_\nu t^\nu_{\alpha\dot\alpha}\langle(\partial_\nu\Phi_O)(g)W\rangle_0$ be not zero. Then*
$$
   \boxed{\ \lim_{q\to\infty}\ \frac{\mathcal L_{\alpha\dot\alpha}(O^{[q]},g^{(q)};W^{(q)})}
          {\sum_\nu t^\nu_{\alpha\dot\alpha}\,\omega_\infty\big((\partial_\nu O^{[q]})(g^{(q)})\,W^{(q)}\big)}=a\ } .        \tag{7}
$$
*For each $v\neq0$ there are $\alpha,\dot\alpha,g,W$ with $z\ne0$.*

*(c) Put $J^{\rm ph}=a^{-1/2}J$ and $\bar J^{\rm ph}=a^{-1/2}\bar J$. For $r>0$ let
$f_r(x)=f((x-z_r)/r)$ with any points $z_r$. For $n\ge1$ and profiles with disjoint supports*
$$
 \boxed{\ r^{-n}\,\omega_\infty\Big(\prod_{i=1}^nJ^{\rm ph}_{\mu_i\alpha_i}(f_{i,r})\prod_{i=1}^n\bar J^{\rm ph}_{\nu_i\dot\alpha_i}(f'_{i,r})\Big)
      \ \longrightarrow\ c_0^{-n}\,\Big\langle\prod_{i=1}^nS_{\mu_i\alpha_i}(f_i)\prod_{i=1}^n\bar S_{\nu_i\dot\alpha_i}(f'_i)\Big\rangle_0\ }
        \qquad(r\to0).                                                                           \tag{8}
$$
*The right side does not depend on $\kappa,\kappa'$. For each $\mathsf u<1$ and all large $q$ the
errors in (7), and in (8) for $a_q\le r<a_{q-1}$, are at most
$C_{\mathsf u}e^{-(\log x_q)^{\mathsf u}}$, with a constant that depends on the profiles and the
words.*

*Proof.* (a) Write $J=O^{[q]}(w_1S+w_2T)$ at the level $q$, with $w=\Lambda_q(\sigma_q,\tau_q)$ as
in (21) of the short-distance note. The reflection maps $J^u_\mu(f)$ to
$\epsilon_\mu\mathsf S\bar J^{\,\bar u}_\mu$ of the reflected profile, by (21) of the energy note,
and it maps fields normalized at the level $q$ in the same way, by §2 of the note on the current
and §6 of the products note. So $\bar J=\bar O^{[q]}(\overline{w_1}\bar S+\overline{w_2}\bar T)$.
By Theorem 4 of the short-distance note $|\sigma_q|\to1$ and $\tau_q\to0$. So in Step 1 of the
proof of Theorem 4 of the action note the number $s_q$, with the phases included, is
$$
           s_q=|\Lambda_q\sigma_q|^2\,a_q^{-1}\,\widehat S_q^{\,-2}h^{-2}>0,\qquad  a/s_q\to c_0 ,   \tag{9}
$$
by (27) there with $c=a$. The constant $c_0$ of (26) there is that of (4). Since $c_0>0$, also
$a>0$. The errors in (25)–(27) there come from (5) of the short-distance note, so $a/s_q-c_0$ has
the bound stated above.

(b) In each term of $\mathcal L$ the factors have disjoint supports. Theorem 1 of the
short-distance note applies to it, with $\partial_\mu(f^{(q)})=a_q^{-1}(\partial_\mu f)^{(q)}$.
Let $\mathsf n$ be the factor $\widehat S_q^{\,n_F}h^{n_\lambda}$ for $O$ and $W$, where $n_F$ and
$n_\lambda$ count the letters $F$ and $\lambda$. It is common to all products in $W^{(q)}$. In a
sum of products with different numbers the terms have different powers of the running coupling,
and (7) would need the leading part to be nonzero. Then
$$
   \mathsf n\,a_q\,\mathcal L(O^{[q]},g^{(q)};W^{(q)})
      =s_q\big(\langle[\bar S(\partial f_1)-\bar S(\partial f_2)]\,S(\partial f)\,\Phi_O(g)\,W\rangle_0+o(1)\big)
      =s_q(c_0z+o(1)) .
$$
The last step is (4): as in the proof of Theorem 3 of the action note the left side is the sum of
the two iterated free fluxes on $\Phi_O(g)$. The denominator of (7) times $\mathsf n\,a_q$ tends
to $z$. By (9) the quotient tends to $a$.

For the last statement take for $W$ the reflection of
$\sum_\nu t^\nu_{\alpha\dot\alpha}(\partial_\nu\Phi_O)(g)$. Then $z$ is, up to the sign of the
order, the squared norm of a two-particle vector. Its amplitude is $v\cdot(k\wedge e)\otimes s(l)$
or $v\cdot s(k)\wedge s(l)$ times $\sum_\nu t^\nu_{\alpha\dot\alpha}(k+l)_\nu$ and times the
transform of $g$. The tensors $k\wedge e$ for null $k$ and transverse $e$ span all two-forms, and
the spinors $s(l)$ of the two chiralities span $\mathbb C^4$. So the first factor is not zero for
generic momenta if $v\ne0$. The second is not zero for some $\alpha,\dot\alpha$, since the $t^\nu$
are linearly independent.

(c) By (9) $|\Lambda_q\sigma_q|^2=(a/c_0)\,a_q\,\widehat S_q^{\,2}h^2(1+o(1))$. The word on the
left of (8) has $n$ factors $w_1$, $n$ factors $\overline{w_1}$, $n_F=n_\lambda=2n$, and errors
from $w_2$ that tend to zero relative to this. For $r=a_q$ Theorem 1 of the short-distance note
gives
$$
  \omega_\infty\Big(\prod J\prod\bar J\Big)=|\Lambda_q\sigma_q|^{2n}\,\widehat S_q^{\,-2n}h^{-2n}
        \Big(\Big\langle\prod S\prod\bar S\Big\rangle_0+o(1)\Big)
     =\Big(\frac{a\,a_q}{c_0}\Big)^n\Big(\Big\langle\prod S\prod\bar S\Big\rangle_0+o(1)\Big) .
$$
For $r=\rho a_q$ with $1\le\rho<L$ use the profiles $f_i(\cdot/\rho)$. They are bounded in $C^5$,
with supports in a fixed ball and at a distance bounded below. The estimate there is uniform on
such sets, and the radius of the ball only changes the constants, by §5 of the sector note. The
free value has degree $n$ in $\rho$, because $S$ has dimension $\frac72$. The free value contains
$n$ contractions of each kind, so it is proportional to $(\kappa\kappa')^n$, as is $c_0^n$.
$\square$

So the current with the transformation law $a=1$ has no anomalous power and no multiplicative
logarithm at short distance. Its limit is $c_0^{-1/2}S$, which satisfies the same law in the free
theory. The bound obtained for the error is weaker than each power of the coupling, so logarithms
in the corrections are not excluded. With unequal numbers of $J$ and $\bar J$, and no other field,
the free value is zero, since equal chiralities do not contract. So the limit is zero too. In
words that also contain normalized bilinears the numbers can differ. Then the limit exists with a
fixed phase, by §5 of the note on the phase.

**Theorem 2.** *(a) Let $\omega$ be in the set $\mathcal K$ of the sector note, for example one of
the parts $\omega_\lambda$. Then (6) holds for $\omega$ with the **same** current and the **same**
$a$. So $J^{\rm ph}$ and $\bar J^{\rm ph}$ satisfy (6) with $a=1$ in every $\omega_\lambda$.*

*(b) For $\mu$-almost every $\lambda$ the functional $\omega_\lambda$ alone determines the
current: $\mathbb Cu_\infty$ is the set of all $u\in\mathbb C^2$ for which $J^u$ is conserved in
$\omega_\lambda$, and there are $B,g,W,\alpha,\dot\alpha$ for which the right side of (6) in
$\omega_\lambda$ is not zero.*

*Proof.* (a) Let $X$ be the difference of the two sides of (6) without $W$, that is
$$
  X=\big[\bar J_{\nu\dot\alpha}(\partial_\nu f_1)-\bar J_{\nu\dot\alpha}(\partial_\nu f_2)\big]\,J_{\mu\alpha}(\partial_\mu f)\,B(g)
       +a\sum_\nu t^\nu_{\alpha\dot\alpha}\,B(\partial_\nu g) .
$$
It is a separated word in the marks of the sector note. Indeed the currents are odd and $B$ has
charge two modulo four. So their one-point functions in $\omega_\infty$ vanish, and the fields
equal the marks $\overline O$. The open set $U=\mathbb R^4\setminus\operatorname{supp}f_1$ is
disjoint from the support of $X$ and has a compact complement. By (6) $\omega_\infty(XW)=0$ for
all words with supports in $U$, also for profiles in $C^5$ by continuity. This is the assumption
in (e) of the sector note, and (e) gives $\omega(XW)=0$.

(b) $J^{u_\infty}$ is conserved in $\omega_\lambda$ by (e). Take the test $(f,W)$ of (22) of the
short-distance note, with $\langle T_\mu(\partial_\mu f)W\rangle_0\ne0$, and include the words of
$S_\mu(\partial_\mu f)W$ and $T_\mu(\partial_\mu f)W$ in the countable family of Theorem 4 of the
sector note. By (11) there, for almost every $\lambda$ and one large $q_j$ the functional
$u\mapsto\omega_\lambda(J^u_\mu(\partial_\mu f^{(q_j)})W^{(q_j)})$ is not zero, since the
transport from level zero to the level $q_j$ is invertible. So its kernel has dimension one. For
the second statement include the words $(\partial_\nu B)(g)W$ of (b) of Theorem 1. $\square$

**The prescription in one place.**

1. *Order of choices.* The constants of the packets, the trajectory of the coupling and the
subsequences of cutoffs $N$ and periods $d$ are chosen first, without reference to the current.
They define $\omega_\infty$. The current is then read from $\omega_\infty$.

2. *Mixing.* Of the two currents $S,T$ of dimension $\frac72$ one combination is conserved at
separated points. Its line $\mathbb Cu_\infty$ is the kernel of one linear functional on
$\mathbb C^2$, given by one test. Each test for which this functional is not zero gives the same
line. For one such test the functional of $\omega_d$ converges to that of $\omega_\infty$ for
$d\to\infty$, so for $d\ge d_0$ it is not zero either. Hence for $d\ge d_0$ there is one line
$\mathbb Cu_d$ that is conserved in $\omega_d$, and $\mathbb Cu_d\to\mathbb Cu_\infty$. The lines
$\mathbb Cu_{d,N}$ of the supercurrent note at a cutoff have only conserved limits. So they
converge to $\mathbb Cu_d$ along the subsequence of cutoffs of $\omega_d$, and no further
subsequence is needed.

3. *Normalization.* $\bar J$ is the reflection of $J$, and $a=1$ in (6). The number can be read
from one test $(B,g,f_i,W)$ with a nonzero right side. By (6) each test with one of the two
scalars gives the same number, and each of the 30 fields gives it in the limit (7). This is a
transformation law and not a subtraction of a vacuum energy. The phase of $u_\infty$ is a
convention. By the note on the phase it can be chosen real, and then a sign is left.

4. *Improvement.* A term $\partial_\nu\Sigma_{[\mu\nu]}$ would need a gauge-invariant polynomial
field of dimension $\frac52$, and there is none. Such a term would not change (6), because
$\sum\partial_\mu\partial_\nu f\,\Sigma_{[\mu\nu]}=0$.

5. *Observables.* The declared algebra is generated by the gauge-invariant fields of the products
note and the joint list: bilinears, currents, fields of dimension four, buffered auxiliary words
at a fixed level, elementary rows, measured links and gauge averages. Let $J_{d,N}$ be the current
for $u_{d,N}$, with its phase chosen so that $u_{d,N}\to u_d\to u_\infty$, and $a_{d,N}$ the
number from one test at the cutoff. It can be complex, but for large $d$, and then large $N$, it
is near $a>0$. Take the root near $\sqrt a$. Then $a_{d,N}^{-1/2}J_{d,N}$ converges to
$J^{\rm ph}$ in all correlations with these words, along the subsequence of $\omega_\infty$, first
in $N$ and then in $d$. The profiles are smooth. For coinciding points this is meant in the scheme
of the products note.

This algebra does not contain fields of dimension above four. Whether it is the algebra that E09
asks for is a question of scope.

## 3. The space on which the charges act

Let $\omega$ be $\omega_\infty$, or one of the $\omega_\lambda$ of Theorem 5 of the energy note.
Leave out the index. $\mathcal H,H,\Omega,\mathcal D=\bigcap_kD(H^k)$ and the $*$-algebra
$\mathcal P$ of the polynomials in the fields $\varphi(h)$, smeared in real time, are as in that
note. $\mathcal H^0$ is the closure of $\mathcal P\Omega$. It reduces $H$ and $\mathbf P$. Put
$$
        \mathcal D^0=\mathcal D\cap\mathcal H^0=\bigcap_kD\big((H|_{\mathcal H^0})^k\big) .
$$
Let $\mathcal E$ be the span of the classes of the Euclidean words above the plane $x_4=0$ whose
marks have supports in **disjoint slabs** of $x_4$, with the class $\Omega$ of the empty word.

**Lemma 2.** *(a) $\mathcal H^0$ is the closure of $\mathcal E$.*

*(b) $\mathcal D^0$ is mapped to itself by all $A\in\mathcal P$. The spaces $\mathcal E$ and
$\mathcal P\Omega$ are contained in $\mathcal D^0$. For each $\psi\in\mathcal D^0$ there are
sequences $\psi_n$ in $\mathcal E$ and in $\mathcal P\Omega$ with $\psi_n\to\psi$,
$H^k\psi_n\to H^k\psi$ for all $k$, and $A\psi_n\to A\psi$ for all $A\in\mathcal P$.*

*Proof.* (a) $\mathcal E\subset\mathcal H^0$ is Corollary 2 of the energy note. Conversely let
$\psi$ be orthogonal to $\mathcal E$. The function
$\langle\psi,e^{\mathrm iz_1H}\varphi_1(g_1)e^{\mathrm iz_2H}\varphi_2(g_2)\cdots\Omega\rangle$ in
the proof of that corollary is holomorphic for $\operatorname{Im}z_i>0$. Its integrals over
imaginary $z_i$ with products of test functions in disjoint ordered intervals are values of $\psi$
on $\mathcal E$. So it vanishes at all imaginary points, and it is zero. Hence its boundary values
are zero, and $\psi$ is orthogonal to $\varphi_1(h_1)\cdots\varphi_n(h_n)\Omega$ for
$h_i=\chi_i\otimes g_i$. By (16) there these vectors are continuous in the $h_i$, so $\psi$ is
orthogonal to $\mathcal P\Omega$.

(b) $\mathcal P\Omega\subset\mathcal D$ is dense in $\mathcal H^0$ and invariant under
$e^{\mathrm iHt}$. $\mathcal E\subset\mathcal D$ is dense in $\mathcal H^0$ and invariant under
$e^{-tH}$. A dense set of this kind is a core for each power of $H|_{\mathcal H^0}$. So for each
$n$ there is $\psi_n$ in it with $\|(1+H)^n(\psi_n-\psi)\|\le1/n$. By (16) of the energy note
$\|A(\psi_n-\psi)\|\le C_A\|(1+H)^{k_A}(\psi_n-\psi)\|\to0$. For $\psi_n\in\mathcal P\Omega$ the
vectors $A\psi_n$ are in $\mathcal H^0$, so $A\psi$ is too, and it is in $\mathcal D$ by that
note. $\square$

For $\chi\in C_c^\infty(\mathbb R^3)$ with $\chi=1$ for $|\mathbf x|\le1$, and
$h\in C_c^\infty(\mathbb R)$ with $\int h=1$, let
$$
 \boxed{\ Q^{\rm ph}_\alpha(R,\tau)=\int dt\,\frac1\tau h\Big(\frac t\tau\Big)\int d^3x\ \chi\Big(\frac{\mathbf x}R\Big)\,
        J^{\rm ph}_{4\alpha}(t,\mathbf x),\qquad R\ge1,\ \tau>0\ }                                   \tag{10}
$$
and $\overline Q{}^{\rm ph}_{\dot\alpha}(R,\tau)$ the same with $\bar J^{\rm ph}$, for both values
of $\alpha$ and of $\dot\alpha$. These are $a^{-1/2}$ times the operators (17) of the energy note.
So they map $\mathcal D^0$ to itself, they are closable there, they have the bound (18) of that
note, and the relations (19) and (20) hold on $\mathcal D^0$ with $J^{\rm ph}$ in place of $J$. By
Lemma 2 they are determined on $\mathcal D^0$ by their values on $\mathcal P\Omega$, and also by
those on the classes $\mathcal E$ of Euclidean words.

## 4. The charges do not annihilate the vacuum

**Theorem 3.** *For $\omega_\infty$, and for $\mu$-almost every $\omega_\lambda$, the following
holds. Let $\int\chi\ne0$. There is a set $E\subset(0,\infty)$ that has finitely many points in
each interval $(0,R_0]$, and for each $R\notin E$ a set $E_R$ of this kind, such that for each of
the four operators*
$$
          \boxed{\ Q^{\rm ph}_\alpha(R,\tau)\,\Omega\ne0,\qquad \overline Q{}^{\rm ph}_{\dot\alpha}(R,\tau)\,\Omega\neq0
                   \qquad(R\notin E,\ \tau\notin E_R)\ } .                                        \tag{11}
$$

*Proof.* *The current at one time.* Let $f$ be a profile with support above the plane. In the free
theory the vector $S_{4\alpha}(f)\Omega$ is not zero for suitable $f$. Its amplitude is the
component $\alpha$ of $\gamma(k\wedge e)\gamma_4s(l)$, times the transform of $f$. If it were zero
for all momenta and polarizations, the row $\alpha$ of all $\gamma_a\gamma_b\gamma_4$, $a\ne b$,
would vanish on the minus spinors. But these matrices are invertible from minus to plus spinors.
Put the four words $(\Theta A)B$ with $A,B\in\{S_{4\alpha}(f),T_{4\alpha}(f)\}$, and those for
$\bar S,\bar T$, in the countable family of Theorem 4 of the sector note. As in its proof,
$J_{4\alpha}=\Lambda_q\overline O{}^{[q]}(\sigma_qS+\tau_qT)_{4\alpha}$ and (11) there show that
the class of $J_{4\alpha}(f^{(q_j)})$ in $\mathcal H_\lambda$ is not zero for large $j$. For
$\omega_\infty$ use Theorem 1 of the short-distance note.

This class is an integral over $t>0$ of the vectors $e^{-tH}J_{4\alpha}(g)\Omega$, by Theorem 2 of
the energy note. So $V_\varepsilon(g)=e^{-\varepsilon H}J_{4\alpha}(g)\Omega$ is not zero for some
$\varepsilon>0$ and $g\in C_c^\infty(\mathbb R^3)$. Since
$V_{\varepsilon+\sigma}=e^{-\sigma H}V_\varepsilon$ and $e^{-\sigma H}$ is injective, this holds
for all $\varepsilon>0$ with the same $g$.

*The radius.* In this proof (10) is used for all $R>0$. The form
$\langle V_\varepsilon(g),V_\varepsilon(g')\rangle$ is continuous on $\mathcal S(\mathbb R^3)$,
positive, and invariant under translations, because $\mathbf P$ commutes with $H$. By the theorem
of Bochner and Schwartz there is a positive measure $\nu_\varepsilon\ne0$ of polynomial growth
with $\|V_\varepsilon(g)\|^2=\int|\hat g(\mathbf p)|^2d\nu_\varepsilon(\mathbf p)$. For
$g=\chi(\cdot/R)$
$$
           \|V_\varepsilon(\chi(\cdot/R))\|^2=R^6\int|\hat\chi(R\mathbf p)|^2\,d\nu_\varepsilon(\mathbf p) .   \tag{12}
$$
Let $E$ be the set of all $R$ for which this vanishes. It does not depend on $\varepsilon$.
Suppose that different points $R_j\in E$ converge to a finite limit, which may be zero. For
$\nu_\varepsilon$-almost every $\mathbf p$ one has $\hat\chi(R_j\mathbf p)=0$ for all $j$. The
function $z\mapsto\hat\chi(z\mathbf p)$ is entire, since $\chi$ has compact support. So it is
zero. But its value at $z=0$ is $\int\chi\ne0$. This is a contradiction.

*The time.* Let $R\notin E$ and $\psi=V_\varepsilon(\chi(\cdot/R))\ne0$. Since $H\Omega=0$, (10)
gives
$$
      e^{-\varepsilon H}Q_\alpha(R,\tau)\Omega=\check h(\tau H)\,\psi,\qquad
                 \check h(s)=\int h(t)\,e^{\mathrm ist}dt .
$$
The function $\check h$ is entire and $\check h(0)=1$. With the spectral measure of $H$ in $\psi$
the same argument applies to $\tau$. Take the union of the sets for the four operators. $\square$

The exceptional sets are not shown to be empty. For large $R$ the zeros of $\hat\chi$ can meet the
support of $\nu_\varepsilon$, about which nothing is known here. The theorem does not say how
$\|Q^{\rm ph}_\alpha(R,\tau)\Omega\|$ behaves for $R\to\infty$, and so nothing on whether
supersymmetry is broken.

## 5. A vacuum selected by remote insertions

Let $\mu$ be the measure of Theorem 2 of the sector note on the extreme points of $\mathcal K$. We
fix one such measure. Its support $\operatorname{supp}\mu$ is the smallest closed subset of
$\mathcal K$ of full measure. A point $\lambda$ is the functional $\omega_\lambda$ itself. Let
$\Lambda_0$ be the set of all $\lambda\in\operatorname{supp}\mu$ that are extreme points and for
which Theorem 5 of the energy note, Theorem 4 of the sector note and Theorems 2 and 3 above hold.
It has full measure.

**Theorem 4.** *Let $\lambda_0\in\Lambda_0$. There are finite sums
$Y_{n,R}=\sum_kc_{n,k}\prod_i(A_{n,k,i})_{Q_{n,i}(R)}$, $n=1,2,\dots$, of products of averages of
even words over boxes, with these properties. The boxes have sides at least $R$ and tend to
infinity in the positive direction of $x_4$. For all separated words $F$ and with the reflection
$\Theta$ at $x_4=0$*
$$
 \boxed{\ \omega_{\lambda_0}(F)=\lim_{n\to\infty}\lim_{R\to\infty}
      \frac{\omega_\infty\big(F\,(\Theta Y_{n,R})\,Y_{n,R}\big)}{\omega_\infty\big((\Theta Y_{n,R})\,Y_{n,R}\big)}\ } ,       \tag{13}
$$
*and the denominators are positive for $R\ge R(n)$. The boxes are chosen without reference to $F$.
For $R\ge R(F)$ they lie above the supports of $F$ and $\Theta F$. Here
$\omega_\infty=\lim_d\lim_N\omega_{d,N}$ on the subsequence, so (13) is an iterated limit of
finite boxes.*

*Proof.* *Moving to infinity.* Let $A_1,\dots,A_m$ be even words, not necessarily different, and
$c_k$ numbers, and $P(\lambda)=\sum_kc_k\prod_{i\in I_k}\omega_\lambda(A_i)$. Take boxes
$Q_1,\dots,Q_m$ with sides at least $R$ that lie above the support of $F$ and of its reflection,
one above the other in $x_4$, with distance at least one between the supports of all translates
that occur. Let $Y_R=\sum_kc_k\prod_{i\in I_k}(A_i)_{Q_i}$. In $F(\Theta Y_R)Y_R$ each average is
separated from all other factors with a larger or smaller $x_4$ by a plane $x_4=$ const. Start
from the outside. By (3) and (2) of the sector note, applied to $\omega_\lambda$, and by (8)
there, each average $(A_i)_{Q_i}$ can be replaced by the number $\omega_\lambda(A_i)$ with an
error that tends to zero. The averages of $\Theta A_i$ give
$\omega_\lambda(\Theta A_i)=\overline{\omega_\lambda(A_i)}$, by Lemma 3 there. So for every
extreme $\omega_\lambda$
$$
   \omega_\lambda\big(F\,(\Theta Y_R)\,Y_R\big)\ \longrightarrow\ |P(\lambda)|^2\,\omega_\lambda(F)\qquad(R\to\infty).
$$
The averages are integrals of words over compact sets of shifts, so they pass to limits by the
uniform bounds. The left side is bounded uniformly in $\lambda$ and $R$ by (2) there, because the
constants in (1) are the same for all elements of $\mathcal K$. By dominated convergence and (9)
there
$$
   \omega_\infty\big(F\,(\Theta Y_R)\,Y_R\big)\ \longrightarrow\ \int|P(\lambda)|^2\,\omega_\lambda(F)\,d\mu(\lambda) .       \tag{14}
$$

*Choice of $P$.* $\mathcal K$ is compact and metrizable. The functions
$\lambda\mapsto\omega_\lambda(A)$ for even $A$ are continuous and separate its points, the
conjugate of such a function is another one, and $A=1$ gives the constant. So the polynomials $P$
are dense in $C(\mathcal K)$. Let $\phi_n\ge0$ be continuous, with support in the ball of radius
$1/n$ around $\lambda_0$, and $\int\phi_n^2d\mu=1$. This is possible because
$\lambda_0\in\operatorname{supp}\mu$. Choose $P_n$ with $|P_n-\phi_n|\le1/(2n)$ on $\mathcal K$.
Then $\int|P_n|^2d\mu\ge\frac14$ and $\int\big||P_n|^2-\phi_n^2\big|d\mu\le\frac1n(1+\frac1{4n})$.
For each $F$ the function $\lambda\mapsto\omega_\lambda(F)$ is continuous and bounded. So
$\int|P_n|^2\omega_\lambda(F)d\mu\,/\int|P_n|^2d\mu\to\omega_{\lambda_0}(F)$. With (14) for $F$
and for $F=1$ this is (13). $\square$

So the state $\omega_{\lambda_0}$ is reached from the same boxes, with the same antiperiodic spin
and trivial center flux. Only even gauge-invariant fields are inserted, far away in both
directions of time, symmetric under reflection. For the state in a fixed region they replace a
boundary condition or a source. The words $A_{n,k,i}$ and the coefficients depend on $\lambda_0$.
No $\lambda_0$ is preferred, and different choices may give inequivalent vacua, as
$\omega_\lambda$ and $\omega_\lambda\circ\gamma$ if $b_\lambda\ne0$.

**We fix one $\lambda_0\in\Lambda_0$ from here on.**

## 6. The sector for the charges

**One algebra for all vacua.** Let $\mathfrak P$ be the free $*$-algebra generated by the symbols
$\varphi(h)$, linear in $h\in C_c^\infty(\mathbb R^4)$, for the 30 fields, with $\varphi(h)^*$
given by item 3 of Theorem 3 of the energy note, and with the shifts as automorphisms. Each
$\lambda$ gives a state on this one algebra,
$$
     w_\lambda\big(\varphi_1(h_1)\cdots\varphi_n(h_n)\big)
        =\langle\Omega_\lambda,\varphi_1(h_1)\cdots\varphi_n(h_n)\Omega_\lambda\rangle ,
$$
and $(\mathcal H^0_\lambda,\mathcal P_\lambda,\Omega_\lambda)$ is its cyclic representation. The
proof of Theorem 6 (c) of the energy note uses only $\omega_1(A^\dagger A)\le c^{-1}\|A\Omega\|^2$
for the parts of a convex combination. So $w_\lambda$ is an extreme point of the shift invariant
states of $\mathfrak P$. By the proof of Lemma 2 $w_\lambda$ and the values of $\omega_\lambda$ on
words with marks in disjoint slabs determine each other. Different $\lambda$ may give the same
$w_\lambda$. This is not decided here. For the charges we do not distinguish such $\lambda$. **Two
vacua are different** below if $w_\lambda\ne w_{\lambda'}$.

**The conditions.** The charges for E12–E14 and F are to be defined as follows.

* *Vacuum.* The representation of $\mathfrak P$ on $\mathcal H^0_{\lambda_0}$, with $H\ge0$, the
  invariant vector $\Omega$, unique up to a factor, clustering (22) of the energy note and
  extremality. By (13) it comes from boxes with spin antiperiodic on all axes and trivial center
  flux, with the cutoff removed first, then the volume.
* *States.* Vectors in $\mathcal D^0$, and density matrices $\rho$ on $\mathcal H^0_{\lambda_0}$
  with $\operatorname{tr}\rho H<\infty$. We call these the finite-energy states of the vacuum
  $\lambda_0$. By Lemma 2 the classes of Euclidean words with time-ordered supports and the
  vectors $\mathcal P\Omega$ are equally good as test vectors. The conditions of §6 of the sector
  note are stated for all classes of Euclidean words, which are dense in $\mathcal H_{\lambda_0}$.
  Here they are restricted to $\mathcal E$. Then they and the real-time operators (10) refer to
  the same space $\mathcal H^0_{\lambda_0}$. It is open whether this is all of
  $\mathcal H_{\lambda_0}$.
* *Cutoffs.* A charge is to be a limit of (10) as $R\to\infty$, with $\tau$ fixed or growing with
  $R$, on $\mathcal P\Omega$ or on $\mathcal E$. In time it changes only through the current in
  the shell $|\mathbf x|\ge R$, by Theorem 4 (b) of the energy note. For finite $R,\tau$ the
  operators do not leave $\mathcal D^0$. So no other sector enters.
* *Boundary condition at infinity.* No wall, and no field at infinity except that of the vacuum.
  In detail: let $A$ be a word and $\mathsf m_A$ the limit of the averages of $T_vA$ over boxes
  that tend to infinity in one direction, as a form between classes of words. By Theorem 5 of the
  sector note and (8) there
$$
          \mathsf m_A=\omega_{\lambda_0}(A)\cdot1\quad\text{in all directions, and zero for the current.}      \tag{15}
$$

**Walls.** (15) is a limit of forms between classes of words. For a finite sum $\psi$ of such
classes with $\|\psi\|=1$ it says that the averages of $A$ in the state of $\psi$ tend to
$\omega_{\lambda_0}(A)$ in all directions. The averages before the limit are not known to be
bounded forms. So for a general density matrix $\rho$ on $\mathcal H_{\lambda_0}$ we **define**
its averages at infinity as $\operatorname{tr}\rho\,\mathsf m_A$, with the bounded extension of
the limit, as the sector note does. They are $\omega_{\lambda_0}(A)$ too. A *domain wall* between
two vacua is a functional for which the averages of some $A$ tend to different numbers in two
opposite directions. With this definition a wall state is not given by a density matrix on
$\mathcal H_{\lambda_0}$, with finite or with infinite energy. For vectors that are finite sums of
classes this is a theorem, and for general $\rho$ it depends on the definition. The same holds for
a different vacuum $\lambda$: by definition there is a word $A$ with marks in disjoint slabs and
$\omega_\lambda(A)\ne\omega_{\lambda_0}(A)$.

**Strings.** An infinite string has codimension two, and averages over boxes do not see it. So
here we give a definition and not a theorem. A state of $\mathfrak P$ belongs to the *vacuum
sector* if it is given by a density matrix on $\mathcal H^0_{\lambda_0}$. All other states are
outside of it by definition, also if their averages agree with (15). We do not show that a state
with an infinite string is outside. The charges above are defined on $\mathcal H^0_{\lambda_0}$
only. No string state is constructed, and it is not shown that $\mathfrak P$ has one.

A mass gap, confinement, the uniqueness of the vacuum or a value of $b_\lambda$ is not assumed.

## 7. What this gives and what it does not

* **F01.** The clauses ask for time-smeared spatial integrals of the renormalized physical
  supercurrent with explicit cutoffs and all spinor components, and for their action on a dense
  physical domain with quantitative estimates and without a truncation. This is (10) on
  $\mathcal D^0$, which is dense in $\mathcal H^0$, in the vacuum $\lambda_0$, with (18) of the
  energy note. The normalization is that of the transformation law. By Theorem 3 the operators do
  not annihilate the vacuum for $R\notin E$, $\tau\notin E_R$. The gates D09, D12 and E09 on which
  F01 depends are partial.
* **E09.** Theorem 1 (b) shows that in the limit of short distance the normalization does not
  depend on the probe, and Theorem 2 that it does not depend on the vacuum. §2 lists the
  prescription and the algebra. The algebra stops at dimension four. The current at coinciding
  points is defined in the scheme of the products note, and no relation between that scheme and
  the flux is shown.
* **D12.** By Theorem 4 each $\lambda_0\in\Lambda_0$ is reached with insertions that depend on
  $\lambda_0$. One of them is fixed. §6 joins the conditions of the sector note to the operators
  of the energy note. The local algebra is the one of the 30 fields. The energy is positive as
  $H\ge0$ only. For strings there is a definition only.

It does not give the following.

* A limit $R\to\infty$ of (10), a bound of the shell term uniform in $R$, or (5).
* Whether $Q^{\rm ph}_\alpha(R,\tau)\Omega\to0$ in any sense.
* Graded commutativity at spacelike distance, a forward cone, rotations, or operators for the
  fields of dimension four.
* A rate in (13), a bound in (7) and (8) that is a power of the coupling, or a value of $a$ in the
  normalization at level zero.
* The law (6) at finite distance for a probe other than the two scalars. For the four bilinears of
  charge zero other fields of dimension four may occur, and for the currents fields of dimension
  $\frac92$ are needed. (7) says that they are of lower order at short distance.
* Uniqueness of the measure $\mu$, or a preferred $\lambda_0$.
* That $\Omega$ is cyclic in all of $\mathcal H_{\lambda_0}$.

*Two remarks on the energy note.* The review of its pull request by OpenAI Dot found that the
first term in its (4) must be the price $r^{-1}=p_q^B$ of an array, not $p_q$. The number $p_q$
stands for a power that may be increased finitely often, so $\kappa_\ell$ stays a polynomial in
$1/\ell$, and nothing else changes. Its §8 says that the current is normalized at level zero and
that $Q_\alpha(R,\tau)\ne0$ is not shown. The normalization by the transformation law is supplied
by Theorem 1, up to the value of $a$ at level zero, and $Q_\alpha(R,\tau)\Omega\ne0$ by Theorem 3
for $\int\chi\ne0$, $R\notin E$ and $\tau\notin E_R$.

## 8. Finite check

    python3 -I -B -W error check_overlap_physical_charges_dec25.py

The [checker](check_overlap_physical_charges_dec25.py) tests finite statements used above.

* The signs of the two functions (1), by the positivity (2) and by that of the six curvature
  components. The contraction of two curvatures in the proof of (3). The flux (3) on one letter,
  by integrals over spheres of two radii around it with plane waves for the other letter, for both
  chiralities.
* The algebra (4) on the three kinds of letters, and the Fierz identity. The matrices in (5), and
  that they give a nonnegative matrix for the momentum of one massless particle.
* (6) and (7) in the free theory with a **current** as the probe and another one as $W$. The two
  fluxes are integrated numerically over spheres of different radii, and all nine Wick
  contractions with their colors are summed. The result agrees with $c_0$ to better than two
  percent, which is the error of the quadrature.
* The norm (12) with the time factor of the proof of Theorem 3, in a model in **one** space
  dimension with seven energies and momenta. So the power there is $R^2$ and not $R^6$. For one
  momentum the exceptional radii are isolated, and none is near zero.
* (13) and (14) for a mixture of three correlated Gaussian processes, where the averages have
  errors that decrease with $R$. The polynomial $P$ vanishes at the two other parts.

It does not test the packets, a limit of the functional, (8), Theorem 2, Lemma 2 or (15). It does
not see the sign of the momentum in (5), the sign of the time in (12), where only the norm is
compared, or the exact position of $\Theta Y$.

## 9. Review

An agent of the author's model family read the note and the first version of the checker, with the
statements of the cited notes that are used. This is an AI review by the same family. It
recomputed $c_1$ and $c_2$ with its own matrices on the faces of cubes, derived (4) by hand on $F$
and $X$, and found no error that blocks a theorem, given the cited theorems. It asked for changes
of the text, and all of them were made:

* a false statement, that the Euclidean conditions of the sector note and the operators (10) refer
  to one space, now restricted to $\mathcal E$;
* the statement on walls, which was given as a theorem for all density matrices and depends on a
  definition of the averages for them;
* the limit at unequal numbers of $J$ and $\bar J$, which is zero without other fields;
* the uniqueness of the conserved line at finite period, which needs $d\ge d_0$;
* the choice of $P_1$ in Theorem 4, which could be zero, so that the denominator was not positive;
* two statements on the rate of (8) that contradicted each other;
* the notion of different vacua, and a sentence that placed string states outside the sector;
* the words with $T$ in the proof of Theorem 3, the term of the flux with two contractions, the
  integral for $c_2$, the sign of $\kappa$, and the places where (7) had been quoted as exact.

Of its 13 changes to the first checker 8 were caught, and one of the five others was equivalent.

It did not check the packets, the November inputs, or the proofs of the cited theorems beyond the
statements used. It did not judge a grade.

The agent then read the changed passages and the changed checker. It recomputed the displayed
contraction and the integral for $c_2$, checked the first remark on the energy note against (3)
and (4) there, and accepts the repairs. It asked for corrections of wording in Theorem 1, Theorem
4, the second remark, §8 and this section, which were made.

The present checker was changed in 39 places, and 35 changes were caught, with a passing control.
Of the four that passed, one is equivalent, one changes the color factor of terms that vanish, one
replaces the cutoff by another valid one, and one puts both averages in the same box, which makes
no difference in the limit.

A review on [pull request
860](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/860) of
25 December 2026, 18:13 UTC, is labelled as an audit by another model family. It does not name the
model. It accepts the proofs, conditional on the packets, except for one point. In the first
version of Theorem 1 (b) the word $W^{(q)}$ could be a sum of products with different numbers of
letters, and then the common factor $\mathsf n$ does not exist. The present statement has the
restriction that was asked for. The words on logarithms after the proof of Theorem 1, and the
range of $R$ in the proof of Theorem 3, were made precise after its remarks. The audit keeps D12
partial and gives no grade for F01.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
