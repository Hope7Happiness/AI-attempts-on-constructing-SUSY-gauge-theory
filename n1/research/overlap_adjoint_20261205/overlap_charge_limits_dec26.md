# The localized supercharges converge, and their limits act on the fields by the table

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap F02, F03, F05, F06 and D09.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 26 December 2026 UTC.
Input main **7edca774ef3eb4ffbc728a265f9b4f246e02893e**,
[the cone note](overlap_forward_cone_dec26.md),
blob **d62c681a43badce702f3eccd0bf1cf00f0b3b70a**, and
[the rotation note](overlap_rotations_dec26.md),
blob **85f13a2f3805d247d5966581607b14f31523f1a6**. Use
[the energy note](overlap_energy_bounds_dec25.md),
blob **e5ce1550d18b6510a95680b5c2920a2690c8e831**,
[the algebra note](overlap_supercharge_algebra_dec25.md),
blob **5d6e73239bb2937d3225e85794f27910c7446791**, and in §5
[the sector note](overlap_clustered_sectors_dec25.md),
blob **ae5e9fe1fcda522f1bd1a6995dfafc151b35fb0b**. For $e=0$ see
[the vacuum energy note](overlap_vacuum_energy_zero_dec26.md),
blob **d87fb1310b7d3b671f2ba9de82f79f0a4be96c0a**.

The energy note defines the supercharge with a cutoff $\chi(\mathbf x/R)$ in space and a smearing in real time, $Q_\alpha(R,\tau)$, as an operator. The cone note constructs, for vacuum energy density $e=0$, a closed supercharge $Q_\alpha$ on the space $\mathcal H_{\mathfrak M}$ of the current multiplet, from fluxes in Euclidean space. The two were not compared. We prove here the following, for $e=0$.

> **1. $\langle\Psi',Q_\alpha(R,\tau)\Psi\rangle\to\langle\Psi',Q_\alpha\Psi\rangle$ as $R\to\infty$ for all $\Psi,\Psi'$ in a common core of the charges. The limit does not depend on the cutoff, on the smearing, or on time.**
>
> **2. The fields of $\mathfrak M$ at real time, also those of dimension four, are operators with energy bounds on one domain that is dense in $\mathcal H_{\mathfrak M}$. It is invariant under all fields, charges and translations. There $[Q_\alpha,O(h)\}=(\mathsf q_\alpha O)(h)$, with the variations of the algebra note.**

The first statement needs a bound for the current at large distance from the other fields. We show that the correlation of the current with any word is $O(|x|^{-4}\log^{1/2}|x|)$, where a flux through a large sphere needs $|x|^{-3}$. No mass gap is assumed. The convergence is that of matrix elements. We also compute the norm of $Q_\alpha(R,\tau)\Omega$. For fixed $\tau$ outside a discrete set it grows like $R^{1/2}$. So the vectors $Q_\alpha(R,\tau)\Psi$ do not converge in norm. Matrix elements converge on $\mathcal D_0$, but not on all smooth vectors.

The result is conditional on the packets cited and on their November inputs. $e=0$ is a hypothesis of all statements. Theorem 1 of the vacuum energy note gives it for almost every coupling in an interval, along periods that depend on the coupling. The rotation note is not yet reviewed by another model family. No grade is changed here.

## 1. Setting

We use the notation of the cone note and of §1 of the rotation note: $\omega=\omega_\infty$ with
$e=0$, words of fields of $\mathfrak M$, the spaces $\mathcal H^a$ for
$a\in\{\pm e_1,\dots,\pm e_4\}$ with the classes $[E]_a$ and $H_a\ge|\mathbf P_a|$, and
$\mathcal H_{\mathfrak M}=\mathcal H^{e_4}$. $\mathcal D_0$ is the span of the classes $[E]$ of
words in $x_4>0$, and $\mathcal D_\infty=\bigcap_kD(H^k)\cap\mathcal H_{\mathfrak M}$. By Theorem
3 of the cone note $\mathcal D_0$ is a core for $Q_\alpha$, for $Q_\alpha^*$ and for each power of
$H$ in $\mathcal H_{\mathfrak M}$.

**Marks.** The fields $\varphi,\bar\varphi,R_\mu,J_{\mu\alpha},\bar J_{\mu\dot\alpha}$ are marks
of the energy note. $\Lambda$ and $\bar\Lambda$ are components of $\bar J$ and $J$ by Theorem 2 of
the algebra note, since $r,\bar r\ne0$ by Theorem 3 there. We write $\mathfrak M_0$ for this set.
The other fields $F,\bar F,\Theta$ of $\mathfrak M$ have dimension four. For $O\in\mathfrak M_0$
let $O(0,g)$ be the form at time zero of Theorem 2 of the energy note,
$g\in C_c^\infty(\mathbb R^3)$. For words $E',E$ in $x_4>\kappa$ and complex $\sigma$ with
$|\operatorname{Re}\sigma|<\kappa$ put
$$
      \langle[E'],O(\sigma,g)[E]\rangle:=\big\langle e^{-\bar\sigma H}[E'],\,O(0,g)\,e^{\sigma H}[E]\big\rangle .                                           \tag{1}
$$
Both vectors exist and are in the domain of the form, because $[E]=e^{-\kappa H}[E_1]$ with a word
$E_1$. The energy note has smeared words of marks. A field of dimension four is a flux of marks,
so a smeared word of $\mathfrak M$ is a sum of these. The points are reached by a limit, because
$[E_1]$ is continuous in the norm in the points and $e^{-\varepsilon H}O(0,g)e^{-\varepsilon H}$
is bounded. The function is analytic in $\sigma$. For real $\sigma$ it is
$\omega((\Theta E')O(\sigma,g)E)$, the field at the Euclidean time $\sigma$. For
$\sigma=-\mathrm it$ it is the matrix element of the field at the **real** time $t$,
$e^{\mathrm iHt}O(0,g)e^{-\mathrm iHt}$. So $\partial_4$ corresponds to $\mathrm i\partial_t$.

The localized charge (17) of the energy note is
$$
   Q_\alpha(R,\tau)=\int dt\,\tfrac1\tau h\big(\tfrac t\tau\big)\,J_{4\alpha}(-\mathrm it,\chi_R),\qquad\chi_R(\mathbf x)=\chi(\mathbf x/R),                            \tag{2}
$$
with $h\in C_c^\infty(\mathbb R)$, $\int h=1$, and $\chi\in C_c^\infty(\mathbb R^3)$, $\chi=1$ for
$|\mathbf x|\le1$.

## 2. The current at large distance

**Lemma 1.** *Let $e=0$ and let $W$ be an odd word. For each $a$ there is $C$ with*
$$
                      \big\|[T_{ra}W]_a\big\|\le C\,r^{-\frac32}(\log r)^{\frac12}\qquad(r\ge r_0) .                                                       \tag{3}
$$

*Proof.* By a proper signed permutation let $a=e_4$. Let the points of $W$ be in $|x|<c$, and
$G(x)=\omega((\Theta W)\,T_xW)$, which is smooth for $|x|>2c$. Then
$G(re_4)=\|[T_{r/2}W]\|^2\ge0$. In $G(-re_4)$ exchange the two odd factors:
$$
      G(-re_4)=-\,\omega\big((T_{-r}W)\,\Theta W\big)=-\big\|[T_{\frac r2}\Theta W]\big\|^2\le0 .                                                              \tag{4}
$$
As in the proof of Proposition 2 of the rotation note, $G$ is analytic and bounded on
$\delta_b(z)\ge2c+1$ for each $b\in\{\pm e_1,\dots,\pm e_4\}$. So on the circle of radius $r$
through $e_4$ and $e_\nu$ its Fourier coefficients satisfy $|g_n(r)|\le C(c'/r)^{|n|}$. Let
$m(r)=\frac12(G(re_4)-G(-re_4))\ge0$. In this difference the even $n$ cancel. So $m=O(r^{-1})$,
and half the difference of the second derivatives in the angle at $\pm e_4$ is $-m+O(r^{-3})$, for
each of the three circles. By the cone $\partial^2G\ge0$ at $re_4$, as in Case 2 there, and
$\partial^2G\le0$ at $-re_4$ by (4). In polar coordinates
$$
              Lm:=m''+\tfrac3rm'-\tfrac3{r^2}m\ \ge\ -C\,r^{-5} .                                                                                       \tag{5}
$$
We have $Lr^{-3}=0$ and $L(r^{-3}\log r)=-4r^{-5}$. Let $u=\frac C4r^{-3}\log r+Ar^{-3}$ with $A$
so large that $m\le u$ at $r=r_1$. Then $L(m-u)\ge0$ for $r>r_1$ and $m-u\to0$ at infinity. If
$m-u$ were positive somewhere, it would have a positive maximum, and there $L(m-u)<0$. So
$m\le u$, and $\|[T_{r/2}W]\|^2\le2m(r)$. $\square$

$r^{-3/2}$ is the rate of a free massless spinor field.

**Lemma 2.** *Let $e=0$. Then $\|[J_{\mu\alpha}(ta)]_a\|\le C\,t^{-5/2}$ for $t\ge1$, and the same
for $\bar J$.*

*Proof.* Let $a=e_4$. By Proposition 1 of the rotation note the two-point functions of
$\mathfrak M$ are covariant. So the spectral measure $\rho$ of the fields $J_{\mu\alpha}$ is
covariant under the real Lorentz group, as in the proof of Lemma 3 there. There is no part at zero
momentum: by (17) of the algebra note and the definition $\bar\Lambda=\bar{\mathsf q}\bar\varphi$
there $[J]$ is a combination of $Q[R]$ and $\overline Q[\bar\varphi]$, and all charges and their
adjoints vanish on invariant vectors by Theorem 3 (e) of the cone note.

*Positive mass.* Write $d\rho=d\sigma(m^2)\frac{d^3p}EM(p)$. In the rest frame conservation gives
$J_{4\alpha}=0$, and the $J_{k\alpha}$ carry the spins $1\otimes\frac12$. So
$M=s\,\mathsf P_{3/2}+s'\,\mathsf P_{1/2}$ with $s,s'\ge0$ and
$(\mathsf P_{1/2})_{jk}=\frac13\sigma_j\sigma_k$. At the momentum $\mathbf p$ a vector index $\mu$
is read in the rest frame by a vector $v^{(\mu)}\in\mathbb C^3$, and the sum over the spinor index
gives the matrix $(E\pm\mathbf p\cdot\sigma)/m$. For real $v$ one has
$\sum v_jv_k\sigma_j\sigma_k=v^2$. So
$$
     \sum_\alpha M_{\mu\alpha,\mu\alpha}(p)=\big(\tfrac43s+\tfrac23s'\big)\,\frac Em\,|v^{(\mu)}|^2,\qquad
        |v^{(3)}|^2=1+\big(\tfrac{E^2}{m^2}-1\big)\widehat{\mathbf p}_3^{\,2},\qquad|v^{(4)}|^2=\frac{\mathbf p^2}{m^2} .                                          \tag{6}
$$
The integral of $e^{-tE}$ with the component $\mu=3$ is finite for each $t>0$. So
$\int(s+s')m^{-3}e^{-tm}d\sigma<\infty$ for each $t>0$. All components are at most
$C(s+s')E^3m^{-3}$. This gives $\|\cdot\|^2\le C\int E^3e^{-2tE}\frac{d^3p}E\le Ct^{-5}$, with the
factor $e^{-tm}$ kept for the integral over $m$.

*Mass zero.* Let $E=|\mathbf p|>0$. As in Lemma 3 of the rotation note the values of the fields at
$p$, in the quotient by the null space, are invariant under the null rotations that fix $p$. The
index space of $J_{\mu\alpha}$ is $(1,\frac12)\oplus(0,\frac12)$, and each summand has one line of
invariant vectors. The second summand of $J$ is $r\,\epsilon\bar\Lambda$. We show that
$\bar\Lambda$ has no part with $m=0$. For $R_\mu$ the invariant line is $k_\mu$, so
$R_\mu(p)=k_\mu\pi(p)$. The part of the first equation in (17) of the algebra note that is
antisymmetric in $\alpha,\beta$ is
$$
     \mathsf q_{[\alpha}R_{\beta]\dot\beta}=\big(r-\tfrac{4r}3\big)\,\epsilon_{\alpha\beta}\bar\Lambda_{\dot\beta} ,\qquad\text{so}\qquad
        -\tfrac r3\,\epsilon_{\alpha\beta}\,\bar\Lambda_{\dot\beta}(p)=k_{[\beta|\dot\beta}\,Q_{|\alpha]}\,\pi(p) .                                                             \tag{7}
$$
By (30) of the cone note $\{Q_\alpha,Q_\beta^*\}=a(E+\mathbf p\cdot\sigma)_{\alpha\beta}$ at the
momentum $p$. This matrix has rank one and is a multiple of $s_\alpha\bar s_\beta$, where
$k_{\beta\dot\beta}$ is a multiple of $s_\beta\bar s_{\dot\beta}$. So
$Q_\alpha\pi(p)=s_\alpha\pi'(p)$, and the right side of (7) is zero. Since $r\ne0$,
$\bar\Lambda(p)=0$. Hence $J_{\mu\alpha}(p)=k_\mu s_\alpha\,\pi''(p)$ with $\|\pi''(p)\|$ constant
by covariance, and $\|\cdot\|^2\le C\int E^2\cdot E\,e^{-2tE}\frac{d^3p}E\le Ct^{-5}$. For
$\bar J$ exchange the chiralities. $\square$

**Lemma 3.** *Let $e=0$ and let $E_1E_2$ be an odd word with points in $|x|<c$. Put
$F_\mu(x)=\omega(E_1J_{\mu\alpha}(x)E_2)$. There are $C,c'$ such that for real $x$ with
$|x|\ge c'$*
$$
                     |F_\mu(x)|\le C\,|x|^{-4}(\log|x|)^{\frac12} .                                                                                                  \tag{8}
$$
*For $|\mathbf x|\ge c'$ and $|\operatorname{Re}x_4|\le c$ the function extends analytically in
$x_4$ to $|\operatorname{Im}x_4|\le\frac18|\mathbf x|$, and (8) holds there with $|\mathbf x|$ in
place of $|x|$.*

*Proof.* For real $x$ choose $a$ with $s=x\cdot a\ge\frac12|x|$ and reflect at
$x\cdot a=\frac s2$, as in §4 of the rotation note. Up to a sign
$F_\mu(x)=\langle[T_{\frac s2a}\Theta_a(E_1E_2)]_a,e^{-\mathrm ix_\perp\cdot\mathbf P_a}[J_{\mu\alpha}(\tfrac s2a)]_a\rangle$.
Use (3) and Lemma 2. For complex $x_4$ choose $a=\pm e_k$ with $s=x\cdot a\ge|\mathbf x|/\sqrt3$.
Now $x_4$ is one of the components of $x_\perp$. Write
$[J(\tfrac s2a)]_a=e^{-\frac s4H_a}[J(\tfrac s4a)]_a$. The operator
$e^{-\mathrm ix_\perp\cdot\mathbf P_a-\frac s4H_a}$ is analytic in $x_4$ and has norm at most one
for $|\operatorname{Im}x_4|\le\frac s4$, because $H_a\ge|\mathbf P_a|$. $\square$



## 3. The limit of the localized charges

**Theorem 1.** *Let $e=0$. For $\Psi,\Psi'\in\mathcal D_0$ there are $C,R_0$ such that for all
real $s$ and all $R\ge R_0(1+\tau+|s|)$*
$$
     \boxed{\ \big|\langle\Psi',\,e^{\mathrm iHs}Q_\alpha(R,\tau)e^{-\mathrm iHs}\,\Psi\rangle-\langle\Psi',Q_\alpha\Psi\rangle\big|\le C\,R^{-1}(\log R)^{\frac12}\ } .                                       \tag{9}
$$
*The constants $C,R_0$ depend on $\chi$, $h$ only through $\sup|\chi|$, $\sup|\nabla\chi|$,
$\int|h|$ and the supports. The same holds for the charges of $\bar J$ and for the adjoints. For
general $\chi\in C_c^\infty$ with $\chi(0)=1$ and fixed $\tau,s$ the limit is the same, with the
error $CR^{-1}(\log R)^{3/2}$, where $C$ depends on $\tau$, $s$ and on derivatives of $\chi$.*

*Proof.* Let $\Psi'=[E']$, $\Psi=[E]$ with points in $x_4>2\kappa$ and $|x|<c$. We may assume that
$(\Theta E')E$ is odd. Otherwise all terms are zero. For $|\operatorname{Re}\sigma|\le\kappa$ let
$$
        q_R(\sigma)=\langle\Psi',J_{4\alpha}(\sigma,\chi_R)\Psi\rangle .
$$
*Time dependence.* By conservation, (19) of the energy note,
$$
     \partial_\sigma q_R(\sigma)=\langle\Psi',\,\sum_kJ_{k\alpha}(\sigma,\partial_k\chi_R)\,\Psi\rangle .                                                                               \tag{10}
$$
Here $\partial_k\chi_R$ has its support in $R\le|\mathbf x|\le C_\chi R$. For
$|\operatorname{Im}\sigma|\le\frac18R$ and large $R$ the matrix element of
$J_{k\alpha}(\sigma,\mathbf x)$ is the function of Lemma 3, since both are analytic in $\sigma$
and agree for real $\sigma$. So the flux through the shell is
$$
      |\partial_\sigma q_R(\sigma)|\le C\cdot R^3\cdot R^{-1}\cdot R^{-4}(\log R)^{\frac12}=C\,R^{-2}(\log R)^{\frac12} .                                                                        \tag{11}
$$
Hence $|q_R(\sigma)-q_R(0)|\le C(1+|\sigma|)R^{-2}(\log R)^{1/2}$ for
$|\operatorname{Im}\sigma|\le\frac18R$.

*The value.* Let $f(x)=f_1(x_4)\chi_R(\mathbf x)$ with $f_1=0$ for $x_4\le-\kappa$, $f_1=1$ for
$\kappa\le x_4\le R$, $f_1=0$ for $x_4\ge2R$, and $|f_1'|\le C/R$ for $x_4\ge R$. Then $f=1$ near
the points of $E$ and $f=0$ near those of $\Theta E'$. By the definition of the flux
$$
          \omega\big((\Theta E')\,J_{\mu\alpha}(\partial_\mu f)\,E\big)=\omega\big((\Theta E')\,\mathsf q_\alpha E\big)=\langle\Psi',Q_\alpha\Psi\rangle .                                                       \tag{12}
$$
The part of $\partial_\mu f$ with $|x_4|<\kappa$ and $\mu=4$ gives $\int f_1'(x_4)q_R(x_4)dx_4$,
and $\int_{-\kappa}^\kappa f_1'=1$. The rest of $\partial_\mu f$ is $O(R^{-1})$ and has its
support in $R\le|x|\le C_\chi'R$. By (8) it gives at most
$CR^4\cdot R^{-1}\cdot R^{-4}(\log R)^{1/2}$. With (11)
$|q_R(0)-\langle\Psi',Q_\alpha\Psi\rangle|\le CR^{-1}(\log R)^{1/2}$.

Now (9) is the average of $q_R(-\mathrm i(t+s))$ with $\tau^{-1}h(t/\tau)$, where
$|t+s|\le C_h(\tau+|s|)\le\frac18R$. For general $\chi$ let $\chi'$ be as before. The difference
of the two charges is an integral of the function of Lemma 3 with
$\chi(\mathbf x/R)-\chi'(\mathbf x/R)$ over $|\mathbf x|\ge C(1+\tau+|s|)$, and a remaining part
near zero, separated by a smooth partition, where $|\chi-\chi'|\le C|\mathbf x|/R$. The first is
at most $CR^{-1}\int_{|\mathbf x|\le CR}|\mathbf x|^{-3}(\log|\mathbf x|)^{1/2}d\mathbf x$. In the
second $\chi-\chi'$ is $R^{-1}$ times a function that is bounded in the norm $|\cdot|_*$ of the
energy note, for fixed $\tau,s$. Since $\int h$ and the forms are fixed, this is $O(R^{-1})$ too,
with a constant that depends on $\tau$ and $s$. The case of the adjoints is (20) of the energy
note and (29) of the cone note. $\square$

**What this says.** The limit exists on $\mathcal D_0\times\mathcal D_0$, and it does not depend
on $\chi$, $h$, $\tau$ or the time $s$. If $\chi=1$ on $|\mathbf x|\le1$ one may also let $\tau$
and $|s|$ grow with $R$, as long as $\tau+|s|\le cR$, with $c$ depending on $h$ only. For other
cutoffs this is false. At the time $s=\lambda R$ the charge of a massless state sits at the
distance $\lambda R$, and it is read with the weight $\chi$ there. Products with global charges
are included, since $\mathcal D_0$ is invariant under them:
$\langle\Psi',Q_\alpha(R,\tau)Q_\beta^*\Psi\rangle\to\langle\Psi',Q_\alpha Q_\beta^*\Psi\rangle$,
and so on. $\mathcal D_0$ is dense and is a core for $Q_\alpha$ and $Q_\alpha^*$. So the limits
determine the closed operator $Q_\alpha$, and it is the operator of the cone note. The global
charge is conserved only after the flux through the shell $|\mathbf x|\sim R$ is estimated. This
is (11).

**Convergence in norm.** For $\mathbf k\in\mathbb R^3$ let
$\widehat\chi(\mathbf k)=\int e^{-\mathrm i\mathbf k\cdot\mathbf x}\chi\,d\mathbf x$ and
$\widehat h(E)=\int e^{\mathrm iEt}h(t)\,dt$. Let $\sigma,s,s'$ be as in (6), and let $c_0\ge0$ be
the constant of the part with $m=0$, so that
$\sum_\alpha\rho_{4\alpha,4\alpha}=c_0E^3\,\frac{d^3p}E$ there.

**Proposition 1.** *Let $e=0$. For all $R,\tau>0$*
$$
   \sum_\alpha\|Q_\alpha(R,\tau)\Omega\|^2=R\int d\mathbf k\ \mathbf k^2|\widehat\chi(\mathbf k)|^2\Big[c_0\,\big|\widehat h\big(\tfrac{\tau|\mathbf k|}R\big)\big|^2+\int d\sigma(m^2)\,\frac{4s+2s'}{3m^3}\,\Big|\widehat h\Big(\tau\sqrt{m^2+\tfrac{\mathbf k^2}{R^2}}\Big)\Big|^2\Big] .                            \tag{13}
$$
*So for fixed $\tau$ the norm grows like $R^{1/2}$, unless $c_0=0$ and $\widehat h(\tau m)=0$ for
$\sigma$-almost all masses $m$ of $J$. The exceptional $\tau>0$ form a discrete set. If $c_0=0$
and $\sigma$ has no mass in $m<m_0$ for some $m_0>0$, then it tends to zero faster than each power
of $R$, if $\tau=R^\delta$ with $0<\delta<1$.*

*Proof.* $Q_\alpha(R,\tau)\Omega$ is the integral of
$e^{\mathrm iEt-\mathrm i\mathbf p\cdot\mathbf x}J_{4\alpha}(p)$ with
$\tau^{-1}h(t/\tau)\chi_R(\mathbf x)$. The norm is given by
$|\widehat h(\tau E)|^2|R^3\widehat\chi(R\mathbf p)|^2$ and by the measure (6) for $\mu=4$, which
is $\frac{4s+2s'}{3}\frac{E\,\mathbf p^2}{m^3}\,d\sigma\frac{d^3p}E$. Substitute
$\mathbf p=\mathbf k/R$. For $R\to\infty$ the bracket tends to
$c_0+\int d\sigma\frac{4s+2s'}{3m^3}|\widehat h(\tau m)|^2$. Not both $c_0$ and the measure
vanish, because $J\ne0$. $\widehat h$ is entire and $\widehat h(0)=1$, so its zeros on $E>0$ form
a discrete set $Z$. If $\tau$ is exceptional, then $c_0=0$ and $\sigma$ is supported on the masses
in $\tau^{-1}Z$. Fix one such mass $m_1$ with positive weight. Then $\tau\in m_1^{-1}Z$ for each
exceptional $\tau$. In the last statement use $|\widehat h(\tau E)|\le C_N(\tau E)^{-N}$ for
$E\ge m_0$. $\square$

This growth has nothing to do with a breaking of supersymmetry. It is the fluctuation of the
charge in the shell, whose volume times the square of the gradient of the cutoff is of the order
$R$. By (9) with $\Psi=\Omega$ the vectors $Q_\alpha(R,\tau)\Omega$ still tend to zero in all
matrix elements with $\mathcal D_0$. So with fixed $\tau$ outside the discrete set a limit in norm
does not exist. With $\tau=R^\delta$ it needs a gap or more information on the low energies, which
we do not have.

**Corollary 1.** *Let $e=0$ and let $\tau$ be fixed and not exceptional. Then there are an index
$\alpha$ and a vector $\Psi'\in\mathcal D_\infty$ such that
$\langle\Psi',Q_\alpha(R,\tau)\Omega\rangle$ is unbounded for $R\to\infty$. Moreover
$\sum_\alpha\langle\Omega,Q_\alpha(R,\tau)^*Q_\alpha(R,\tau)\Omega\rangle$ grows like $R$, while
$Q_\alpha^*Q_\alpha\Omega=0$.*

*Proof.* The second statement is (13). If all $\langle\Psi',Q_\alpha(R,\tau)\Omega\rangle$ were
bounded for $R\ge1$, the theorem of Banach and Steinhaus in the Fréchet space $\mathcal D_\infty$
would give a $k$ with $\sup_R\|(1+H)^{-k}Q_\alpha(R,\tau)\Omega\|<\infty$. With this weight the
bracket in (13) has the additional factor $(1+\sqrt{m^2+\mathbf k^2/R^2})^{-2k}$, and its limit is
still positive. $\square$

So the domain of the convergence matters. $\mathcal D_0$ cannot be replaced by
$\mathcal D_\infty$, not even for weak limits. With equal radii the products of two localized
charges have no limit.

## 4. The fields as operators on one domain

**Theorem 2.** *Let $e=0$. For each field $O$ of $\mathfrak M$ and $h\in C_c^\infty(\mathbb R^4)$,
or $h\in\mathcal S(\mathbb R^4)$, there is an operator
$O(h):\mathcal D_\infty\to\mathcal D_\infty$, the field at real time, with these properties.*

* *(a) There is $m'$ with $\|(1+H)^kO(h)\Psi\|\le C_k\,|h|_{1,k+m'}\,\|(1+H)^{k+2m'}\Psi\|$ for
  all $k$. $O(h)$ is closable, and $O(h)^*\supset O^\dagger(\bar h)$, where $O^\dagger$ is the
  field $\Theta O$ at zero. For $O\in\mathfrak M_0$ it is the operator of the energy note.*
* *(b) On $\mathcal D_\infty$*
$$
 \boxed{\ Q_\alpha\,O(h)-(-1)^{|O|}O(h)\,Q_\alpha=(\mathsf q_\alpha O)(h),\qquad
          \overline Q_{\dot\alpha}\,O(h)-(-1)^{|O|}O(h)\,\overline Q_{\dot\alpha}=(\bar{\mathsf q}_{\dot\alpha}O)(h)\ }                                            \tag{14}
$$
*with the table (13), (14), (16), (17), (33) of the algebra note, where $\partial_4O$ is
$\mathrm i\partial_tO$, that is $(\partial_4O)(h)=-\mathrm iO(\partial_th)$. Here
$\overline Q_{\dot\alpha}$ is the operator of Proposition 1 of the cone note, a combination of the
$Q_\beta^*$. Moreover $[H,O(h)]=\mathrm iO(\partial_th)$ and
$[P_k,O(h)]=-\mathrm iO(\partial_kh)$.*
* *(c) Let $\mathcal P_{\mathfrak M}$ be the algebra generated on $\mathcal D_\infty$ by all
  $O(h)$. The domain $\mathcal D_\infty$ is dense in $\mathcal H_{\mathfrak M}$ and invariant
  under $\mathcal P_{\mathfrak M}$, $Q_\alpha$, $Q_\alpha^*$, $H$, $\mathbf P$, $e^{\mathrm iHt}$
  and $e^{-\mathrm i\mathbf x\cdot\mathbf P}$. The map $A\mapsto[Q_\alpha,A\}$ is an
  antiderivation of $\mathcal P_{\mathfrak M}$ into itself. It is given on products by (14) and
  the rule of Leibniz, and $\langle\Omega,[Q_\alpha,A\}\Omega\rangle=0$.*

*Proof.* *Invariance of $\mathcal H_{\mathfrak M}$.* Let $O\in\mathfrak M_0$, $\Psi=[E]$, and let
$\Psi'\in\mathcal H$ be orthogonal to $\mathcal H_{\mathfrak M}$. For $\varepsilon>0$ and small
real $\sigma$ the vector $e^{-(\varepsilon+\sigma)H}O(0,g)e^{\sigma H}[E]$ is the class of the
word $O(\varepsilon+\sigma,g)\,T_{\varepsilon e_4}E$, so it is in $\mathcal H_{\mathfrak M}$. It
is analytic in $\sigma$, so this holds for $\sigma=-\mathrm it$. Integrate with $h$ and let
$\varepsilon\to0$. So $\langle\Psi',O(h)\Psi\rangle=0$. With (16) of the energy note and since
$\mathcal D_0$ is a core for the powers of $H$, $O(h)$ maps $\mathcal D_\infty$ to itself.

*The commutator for $O\in\mathfrak M_0$.* Let $E',E$ be words in $x_4>\kappa$ and
$|\sigma|<\kappa$ real. By Theorem 2 of the cone note
$\omega(\mathsf q_\alpha((\Theta E')O(\sigma,g)E))=0$. By (2) and (6) of the cone note and (29)
there this is
$$
   -\langle Q_\alpha^*[E'],O(\sigma,g)[E]\rangle+\langle[E'],(\mathsf q_\alpha O)(\sigma,g)[E]\rangle+(-1)^{|O|}\langle[E'],O(\sigma,g)\,Q_\alpha[E]\rangle=0 ,                               \tag{15}
$$
where the middle term is $\omega((\Theta E')(\mathsf q_\alpha O)(\sigma,g)E)$. The first and the
third term are of the form (1), since $Q_\alpha[E]=[\mathsf q_\alpha E]$ and $Q_\alpha^*[E']$ are
classes of words in $x_4>\kappa$. So all terms are analytic in $\sigma$, and (15) holds for
$\sigma=-\mathrm it$. If $\mathsf q_\alpha O$ is in $\mathfrak M_0$ or a derivative of such a
field, the middle term is the matrix element of the field of the energy note at real time. Smear
with $h$. All operators are continuous on $\mathcal D_\infty$ with its norms $\|(1+H)^k\Psi\|$,
because $\|Q_\alpha\Psi\|\le(2a)^{1/2}\|H^{1/2}\Psi\|$ and $Q_\alpha$ commutes with $H$. This
gives (14) on $\mathcal D_\infty$.

*The fields of dimension four.* $F$ is a multiple of a flux $\mathsf q\Lambda$, $\bar F$ of
$\bar{\mathsf q}\bar\Lambda$, and $\Theta$ is a combination of the $\bar{\mathsf q}J$ and of
derivatives of $R$. For these **define** $O(h)$ by the left side of (14). The derivatives are
$R(\partial_kh)=\mathrm i[P_k,R(h)]$ and $R(\partial_th)=-\mathrm i[H,R(h)]$. By (a) for $J$ and
$R$, the bound of $Q_\alpha$ and $|P_k|\le H$ this is an operator on $\mathcal D_\infty$ with the
bound in (a), with $m'=m+1$. By (15) its matrix elements on $\mathcal D_0$ are the analytic
continuation of $\omega((\Theta E')O(\sigma,g)E)$. So it does not depend on the choice of the
combination, and the relations of the table between these fields hold for the operators. The
argument for (14) now applies to $F,\bar F,\Theta$ as well, with (33) of the algebra note and with
$\mathsf qF=0$. The adjoint in (a) follows from
$\langle[E'],O(\sigma,g)[E]\rangle=\overline{\langle[E],(\Theta O)(-\bar\sigma,\bar g)[E']\rangle}$,
as in the energy note.

(c) is clear from (a), (b) and Theorem 3 of the cone note. For the last statement use
$Q_\alpha\Omega=Q_\alpha^*\Omega=0$. $\square$

The variations in (14) are fluxes at a distance, and the table of the algebra note computes them
from insertions at separated points. So a contact term of the current at the point of $O$ is
contained in $\mathsf q_\alpha O$. It is not identified separately, and (14) uses no equation of
motion.

## 5. The parts with one vacuum

**Theorem 3.** *Let $e=0$ and let $\omega_\infty=\int\omega_\lambda\,d\mu(\lambda)$ be the
decomposition of the sector note. For almost every $\lambda$ Theorems 1 and 2, Lemmas 1–3 and
Proposition 1 hold for $\omega_\lambda$, with smeared words in place of words at points.*

*Proof.* By Theorem 4 of the cone note and Theorem 2 of the rotation note $\omega_\lambda$ has the
cone, the charges and rotation invariance on smeared words. By Theorem 5 of the energy note it has
the same energy bounds. By Theorem 4 of the sector note the current is not zero in
$\omega_\lambda$. The proofs above use only these, positivity on all axes, and conservation. A
sector need not be invariant under the lattice rotations alone, but by Theorem 2 of the rotation
note $\omega_\lambda$ is invariant under $\operatorname{Spin}(4)$, so $a=e_4$ is enough in Lemma
1. In Lemma 2 the measure $\rho$ is defined by the fields of $\omega_\lambda$ at time zero. The
energy bounds with Gaussian $g$ give $\int(s+s')m^{-3}e^{-tm}d\sigma<\infty$ for all $t>0$, and
with this the vectors $[J(ta)]_a$ at a point exist as limits. In (15) smear also in $\sigma$, and
then take the density in $\sigma$, which is analytic. $\square$

## 6. What this gives and what it does not

* **F02.** The localized charges of the energy note converge on the dense domain $\mathcal D_0$,
  as matrix elements, when the support tends to all of space. The limit does not depend on the
  cutoff in space and on the smearing in time. The limits are the closed operators of the cone
  note. For fixed $\tau$ outside a discrete set convergence in norm is false, by Proposition 1,
  and so is weak convergence on the larger domain $\mathcal D_\infty$, by Corollary 1.
* **F03.** The limit does not depend on the time $s$, and $Q_\alpha$ commutes with $H$ by Theorem
  3 of the cone note. The flux through the shell is estimated in (11), before the limit.
* **F05.** $\mathcal D_\infty$ is dense and invariant under the charges, their adjoints, the
  translations and all fields of $\mathfrak M$ at real time. So all products of the global charges
  and the fields are defined. The limit of one localized charge is exchanged with products of
  global charges on $\mathcal D_0$.
* **F06.** On $\mathcal D_\infty$ the graded commutators of the limiting charges with the fields
  of $\mathfrak M$ are their variations in the table, and this extends to the generated algebra.
* **D09.** All fields of $\mathfrak M$, with those of dimension four, are closable operator-valued
  distributions with energy bounds on one dense invariant domain.

It does not give the following.

* **$e=0$** for every coupling, and the review of the rotation note.
* **The other fields.** The statements hold for $\mathfrak M$ and on $\mathcal H_{\mathfrak M}$.
  $\mathfrak M$ does not generate all renormalized local fields. For example the second current of
  dimension $\frac72$ is missing.
* **Local vectors.** Theorem 1 is on $\mathcal D_0$. By Corollary 1 it is false for some vectors
  of $\mathcal D_\infty$. It is open here for the vectors $A\Omega$ with fields $A$ of compact
  support, and so the limit $R\to\infty$ is not exchanged with products of fields. For this graded
  locality is needed.
* **Graded locality** at spacelike distance.
* Convergence in norm for a scaling $\tau=R^\delta$, or a gap.

For the gates see [F02](../../milestones/catalog.md#f02), [F03](../../milestones/catalog.md#f03),
[F05](../../milestones/catalog.md#f05), [F06](../../milestones/catalog.md#f06) and
[D09](../../milestones/catalog.md#d09). **No grade is proposed here.**

## 7. Finite check

    python3 -I -B -W error check_overlap_charge_limits_dec26.py

The [checker](check_overlap_charge_limits_dec26.py) tests the finite statements.

* The comparison functions in the proof of Lemma 1, exactly. For the free massless spinor field
  and random sums of two points: the signs at $\pm e_4$ and the power of the remainder in (5).
* (6) from the matrices of the boost on vectors and spinors, for $\mu=3$ and $\mu=4$, and the
  bound of the other components.
* The two lines of invariant vectors under null rotations in the index space of $J$, and that the
  right side of (7) is zero for a null vector and not for another one.
* An explicit conserved field with two sources, of the order $|x|^{-4}$. The integral over a
  hyperplane between them is the full flux, at real and at complex $x_4$, with an error of the
  order $R^{-1}$. With one source only, of the order $|x|^{-3}$, it is one half of the flux.
* The free massless chiral multiplet with the current
  $\partial_\nu\bar\phi\,\gamma_\nu\gamma_\mu\psi$ and one word: (9) for a cutoff that is one near
  zero, at the times zero and $\frac R8$. For a cutoff that is not constant near zero the limit is
  right at fixed time, and at the time $\lambda R$ it is the flux times $\chi(\lambda)$.
* (13) by integration in the variables $\mathbf p$, its growth, its decrease with a gap and
  $\tau=R^\delta$, and the exceptional case of one mass with $\widehat h(\tau m)=0$.
* Corollary 1 for one mass: the pairing with a vector of $\mathcal D_\infty$ that is singular at
  zero momentum grows like $R^{\frac12-\delta}$.
* The signs in the step from the flux of a product to (15), in a finite matrix model with a graded
  vacuum.

It does not test a limit, an estimate of the packets, or an interacting correlation function.

## 8. Review

A separate agent of the same model family as the author read the note with the task of breaking it.
This is an AI review inside one model family. It is not independent and supports no grade.

It derived each step of §§2–4 again by hand. With its own code it checked (6) by the covariant
projector on spin $\frac32$, (13), and (9) for the free massless chiral multiplet. It found no
error that blocks a theorem. It found two sentences that were false as written, and both are
changed. The constant for general cutoffs depends on $\tau$ and $s$, and at times of the order $R$
the limit itself is different. The growth in norm has the exceptional $\tau$. It also showed that
the limit is false on $\mathcal D_\infty$ and for two charges with equal radii. This is now
Corollary 1.

Further repairs after its report: the bound for $\Theta$ in Theorem 2, the passage from smeared
words to points in §1, the hypotheses in Theorem 3, some citations, and the remark after Theorem
2. Tests in the checker that could not fail were removed, and tests for the new statements were
added. These repairs were not read again. It did not check the proofs of the notes cited, the
earlier packets, or any interacting correlation function.

A reading by another model family is needed. It should start with Lemma 1, the part with $m=0$ of
Lemma 2, and the proof of Theorem 1.
