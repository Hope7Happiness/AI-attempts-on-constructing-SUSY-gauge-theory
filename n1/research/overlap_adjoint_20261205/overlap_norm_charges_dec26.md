# Localized supercharges that converge in the norm

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap F01, F02, F03, F04, F05, F07, F08, F09 and F10.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 26 December 2026 UTC.
Input main **51206b38dee12f28d040808741a1001b8bfdb742**,
[the locality note](overlap_locality_dec26.md),
blob **82b280a78353f3609c0a2977cbd866b9208d911b**, and
[the note on the limit of the charges](overlap_charge_limits_dec26.md),
blob **1674ccac109997ba31e4f3eac881633488875086**. Use
[the cone note](overlap_forward_cone_dec26.md),
blob **d62c681a43badce702f3eccd0bf1cf00f0b3b70a**,
[the rotation note](overlap_rotations_dec26.md),
blob **85f13a2f3805d247d5966581607b14f31523f1a6**, and
[the energy note](overlap_energy_bounds_dec25.md),
blob **e5ce1550d18b6510a95680b5c2920a2690c8e831**. For $e=0$ see
[the vacuum energy note](overlap_vacuum_energy_zero_dec26.md),
blob **d87fb1310b7d3b671f2ba9de82f79f0a4be96c0a**.

The localized charge is $Q_\alpha(R,\eta)=\int\eta(t)\chi(\mathbf x/R)J_{4\alpha}(t,\mathbf x)\,dt\,d\mathbf x$ with $\int\eta=1$. By the two notes above it acts on local fields exactly as the global charge, and its matrix elements converge. With a profile $\eta$ that does not depend on $R$ it does not converge in the norm: $\|Q_\alpha(R,\eta)\Omega\|$ grows like $R^{1/2}$, except for a discrete set of widths. We show that it converges if $\eta$ may depend on $R$ and may be complex. Convergence in the norm means here strong convergence on vectors, not convergence of operators in the operator norm.

> **For each $p$ there are explicit smooth functions $\eta_R$ with support in a fixed interval $|t|\le\tau$ and $\int\eta_R=1$, such that for each local vector $A\Omega$ and all $k$**
> $$\big\|(1+H)^k\big(Q_\alpha(R,\eta_R)-Q_\alpha\big)A\,\Omega\big\|\le C\,R^{-p}.$$
> **In particular $Q_\alpha(R,\eta_R)\Omega\to0$. The same holds for $\bar J$ with the same $\eta_R$, and for products of charges and local fields, if the radii in a product are very different, with the smallest radius in place of $R$. No mass gap is assumed.**

The reason is simple. The commutator with a local field depends on $\eta$ only through $\int\eta$ and the support. The vector $Q_\alpha(R,\eta)\Omega$ depends only on $\widehat\eta(E)$ for energies $E>0$. A function with $\widehat\eta(0)=1$ and compact support can be as small as one likes on $E\ge E_0>0$, for each $E_0$, if it is allowed to be large at **negative** $E$. Such $\eta_R$ are not real, and they depend on $R$. So the localized charges here are not those with an auxiliary smearing in time that is fixed. They are fields of compact support that act on the local fields inside exactly as the global charge does. The adjoint of the global charge is approximated by the localized charge of $\bar J$, and not by the adjoint of the localized charge, which does not converge for these profiles. We show in §4 that this cannot be avoided if the current creates massless states from the vacuum: then no choice of $\eta$ is good for a charge and its adjoint together, and no real $\eta$ is good for the charge.

The result is conditional on the packets cited and on their November inputs. Spin is antiperiodic on all four axes. $e=0$ is a hypothesis of all statements. By Theorem 1 of the vacuum energy note it holds for almost every coupling in an interval, along a sequence of periods that depends on the coupling. No grade is changed here.

## 1. Setting

We use the notation of the locality note: $\mathcal D_\infty=\bigcap_kD(H^k)$ in
$\mathcal H_{\mathfrak M}$, the fields $O(h)$, $O\in\mathfrak M$, on it, the algebra
$\mathcal P(B)$ of the fields with test functions in $C_c^\infty(B)$, and
$\mathcal P_{\rm loc}=\bigcup_B\mathcal P(B)$ over bounded $B$. Put
$$
                       \mathcal D_{\rm loc}=\mathcal P_{\rm loc}\,\Omega .
$$
**Lemma 1.** *$\mathcal D_{\rm loc}$ is dense, it is a core for each power of $H$ and for
$Q_\alpha$, $\overline Q_{\dot\alpha}$, and it is invariant under $\mathcal P_{\rm loc}$,
$Q_\alpha$, $\overline Q_{\dot\alpha}$, their adjoints, $H$, $\mathbf P$, and the representation
$U$ of the universal cover of the Poincaré group. $A\mapsto[Q_\alpha,A\}$ maps $\mathcal P(B)$ to
itself.*

*Proof.* The first statement is Lemma 1 of the locality note, with
$\|Q_\alpha\Psi\|\le(2a)^{1/2}\|H^{1/2}\Psi\|$. By (14) of the note on the limit of the charges
and the rule of Leibniz $[Q_\alpha,A\}$ and $[\overline Q_{\dot\alpha},A\}$ are in $\mathcal P(B)$
for $A\in\mathcal P(B)$, because the variation of a field of $\mathfrak M$ is a combination of
fields of $\mathfrak M$ and their derivatives, smeared with the same function. The same holds for
$[H,A]$ and $[P_k,A]$. All these operators vanish on $\Omega$. The adjoints $Q_\alpha^*$ are
combinations of the $\overline Q_{\dot\alpha}$. For $U$ use (2) of the locality note. $\square$

**Localized charges.** Let $\chi\in C_c^\infty(\mathbb R^3)$, $0\le\chi\le1$, $\chi=1$ for
$|\mathbf x|\le1$, $\chi=0$ for $|\mathbf x|\ge c_\chi$, and
$\chi_R(\mathbf x)=\chi(\mathbf x/R)$. For a complex $\eta\in C_c^\infty(\mathbb R)$ with
$\int\eta=1$ let
$$
    Q_\alpha(R,\eta)=J_{4\alpha}(\eta\otimes\chi_R),\qquad\overline Q_{\dot\alpha}(R,\eta)=\bar J_{4\dot\alpha}(\eta\otimes\chi_R)                                                           \tag{1}
$$
on $\mathcal D_\infty$. These are (2) of the note on the limit of the charges with
$\tau^{-1}h(t/\tau)$ replaced by $\eta$. They are elements of $\mathcal P_{\rm loc}$. In formulas
with the sign $(-1)^{|A|}$ the operators have a definite parity. A general $A$ is split into its
even and its odd part. The proof of Theorem 2 of the locality note uses of $\eta$ only its support
and $\int\eta=1$. So for $A\in\mathcal P(B)$ with $B\subset\{|t|+|\mathbf x|<\varrho\}$ and
$\operatorname{supp}\eta\subset[-\tau,\tau]$
$$
      Q_\alpha(R,\eta)A-(-1)^{|A|}A\,Q_\alpha(R,\eta)=[Q_\alpha,A\}\qquad(R>2\varrho+\tau),                                                                                 \tag{2}
$$
and on the vacuum, since $Q_\alpha\Omega=0$,
$$
       Q_\alpha(R,\eta)\,A\Omega=Q_\alpha\,A\Omega+(-1)^{|A|}A\;Q_\alpha(R,\eta)\Omega .                                                                                           \tag{3}
$$
The same holds for $\overline Q_{\dot\alpha}$. There is no error term. So everything depends on
the vector $Q_\alpha(R,\eta)\Omega$.

**The vacuum vector.** Let $\widehat\eta(E)=\int e^{\mathrm iEt}\eta(t)\,dt$. By (13) of the note
on the limit of the charges, with the weight $(1+H)^{2k}$,
$$
   \sum_\alpha\big\|(1+H)^kQ_\alpha(R,\eta)\Omega\big\|^2=R\int d\mathbf k\ \mathbf k^2|\widehat\chi(\mathbf k)|^2\int d\nu(m)\,(1+E)^{2k}\,|\widehat\eta(E)|^2,\qquad E=\Big(m^2+\frac{\mathbf k^2}{R^2}\Big)^{\frac12} .                        \tag{4}
$$
Here $\nu\ne0$ is the positive measure $c_0\delta_0+\frac{4s+2s'}{3m^3}d\sigma(m^2)$ on
$[0,\infty)$. For $\bar J$ the formula is the same, with the same measure. For the two sums over
the spinor index of the two-point functions of $J_4$ and $\bar J_4$ are the same function, by the
end of the proof of Lemma 2 of the cone note. Only $E>0$ occurs. There is a $q$ with
$$
                             \nu([0,m])\le C\,(1+m)^q .                                                                                                      \tag{5}
$$
For this take (4) with $k=0$, $R=1$ and $\eta(t)=\ell\eta_1(\ell t)$, where
$|\widehat\eta_1|\ge\frac12$ on $[0,2]$. By the energy bounds the left side is at most the square
of a Schwartz norm of $\eta\otimes\chi$, so at most $C\ell^q$ for $\ell\ge1$. The right side is at
least $\frac14\nu([0,\ell])\int_{|\mathbf k|\le1}\mathbf k^2|\widehat\chi|^2d\mathbf k$.

## 2. The profile in time

Let $\tau>0$, $a=\tau/\zeta(\frac43)$ and $a_j=a\,j^{-4/3}$, so $\sum_{j\ge1}a_j=\tau$. For
$b\ge1$ and $0<E_0\le1$ let $M=b^2/E_0$ and
$$
    \boxed{\ \widehat\eta(z)=\widehat g(z)\,\frac{\cos\sqrt{Mz-b^2}}{\cosh b},\qquad\widehat g(z)=\prod_{j\ge1}\frac{\sin a_jz}{a_jz}\ } .                                                                  \tag{6}
$$
$\cos\sqrt w$ is an entire function of $w$.

**Lemma 2.** *(a) (6) is the transform of a function $\eta\in C_c^\infty(\mathbb R)$ with support
in $[-\tau,\tau]$ and $\int\eta=1$.*

*(b) $|\widehat\eta(E)|\le1$ for $0\le E\le E_0$, and
$|\widehat\eta(E)|\le2e^{-b}\,|\widehat g(E)|$ for $E\ge E_0$. $\widehat g$ is real,
$|\widehat g|\le1$, and it decreases faster than each power.*

*(c) $\sup|\partial^j\eta|\le C_j\exp(C M^{3/2})$, with constants that depend on $\tau$.*

*Proof.* For complex $w$ one has
$|\frac{\sin w}w|\le e^{|\operatorname{Im}w|}\min(1,\frac1{|w|})$. There are at least
$(\frac{a|z|}e)^{3/4}-1$ numbers $j$ with $a_j|z|\ge e$. So
$$
                 |\widehat g(z)|\le e^{\tau|\operatorname{Im}z|}\exp\Big(1-\big(\tfrac{a|z|}e\big)^{\frac34}\Big) .                                                                               \tag{7}
$$
With $|\cos\sqrt w|\le e^{|w|^{1/2}}$ the second factor of (6) is at most $2e^{(M|z|)^{1/2}}$ in
absolute value. The power $\frac12$ is less than $\frac34$. So
$|\widehat\eta(z)|\le C_L(1+|z|)^{-L}e^{\tau|\operatorname{Im}z|}$ for each $L$, and (a) is the
theorem of Paley, Wiener and Schwartz, with $\widehat\eta(0)=\cos(\mathrm ib)/\cosh b=1$. For
$0\le E\le E_0$ the second factor is $\cosh\sqrt{b^2-ME}/\cosh b\in(0,1]$, and for $E\ge E_0$ it
is at most $1/\cosh b$. (c) For real $E$ and $c=(a/e)^{3/4}$ the maximum of
$(M|E|)^{1/2}-\frac c2|E|^{3/4}$ is a multiple of $M^{3/2}$. $\square$

The second factor of (6) is the mechanism. It is the analogue of a polynomial of Chebyshev: one at
$E=0$, exponentially small on the half line $E\ge E_0$, and of the exponential type zero, so it
does not enlarge the support. The price is the growth $e^{(M|E|)^{1/2}}$ at negative $E$, which
$\widehat g$ pays.

**Proposition 1.** *Let $e=0$, $p\ge2$, and let $\eta_R$ be (6) with $b=p\log R$ and $E_0=R^{-p}$,
$R\ge3$. For each $k$*
$$
      \boxed{\ \big\|(1+H)^kQ_\alpha(R,\eta_R)\,\Omega\big\|+\big\|(1+H)^k\,\overline Q_{\dot\alpha}(R,\eta_R)\,\Omega\big\|\le C_k\,R^{\frac12-p}\ } .                                              \tag{8}
$$
*Proof.* In (4) the part $E\ge E_0$ is at most
$4e^{-2b}R\int d\mathbf k\,\mathbf k^2|\widehat\chi|^2\int d\nu(m)(1+E)^{2k}|\widehat g(E)|^2$.
Since $E\ge m$ and $\widehat g$ decreases faster than each power, the integral is bounded
uniformly in $R$ by (5). So this part is at most $CR^{1-2p}$. If $E\le E_0$, then $m\le E_0$ and
$|\mathbf k|\le E_0R$. This part is at most
$$
    4^kR\,\nu([0,1])\int_{|\mathbf k|\le E_0R}\mathbf k^2|\widehat\chi|^2\,d\mathbf k\le C\,R\,(E_0R)^5=C\,R^{6-5p}\le C\,R^{1-2p}.\qquad\square
$$
In the second part the phase space of momenta below $E_0$ is used, and nothing about the spectrum.
$\nu$ may have an atom at zero, or masses that accumulate there.

## 3. Convergence on local vectors

Fix $p\ge2$, $\tau>0$ and $\chi$, and write $Q_\alpha^R=Q_\alpha(R,\eta_R)$,
$\overline Q{}^R_{\dot\alpha}=\overline Q_{\dot\alpha}(R,\eta_R)$.

**Theorem 1.** *Let $e=0$. For $A\in\mathcal P_{\rm loc}$ and each $k$ there are $C,R_0$ such that
for $R\ge R_0$*
$$
   \boxed{\ \big\|(1+H)^k\big(Q_\alpha^R-Q_\alpha\big)A\Omega\big\|+\big\|(1+H)^k\big(\overline Q{}_{\dot\alpha}^R-\overline Q_{\dot\alpha}\big)A\Omega\big\|\le C\,R^{\frac12-p}\ } .                                    \tag{9}
$$
*Proof.* By (3) the difference is $\pm A\,Q^R_\alpha\Omega$. By the energy bounds
$\|(1+H)^kA\Psi\|\le C_A\|(1+H)^{k'}\Psi\|$. Use (8). $\square$

So on the dense domain $\mathcal D_{\rm loc}$ the localized charges converge strongly, with all
powers of $H$, and $\mathcal D_{\rm loc}$ is a core for the limit. The limit is the closed charge
of the cone note.

**Corollary 1.** *On $\mathcal D_{\rm loc}$, in the norms $\|(1+H)^k\cdot\|$:*

* *(a) for each fixed $s\in\mathbb R$ and $g$ in the universal cover of the Poincaré group
  $e^{\mathrm iHs}Q^R_\alpha e^{-\mathrm iHs}\to Q_\alpha$ and
  $U(g)Q_\alpha^RU(g)^{-1}\to U(g)Q_\alpha U(g)^{-1}$;*
* *(b) $[H,Q_\alpha^R]=-\sum_jJ_{j\alpha}(\eta_R\otimes\partial_j\chi_R)\to0$, the flux of the
  current through the shell, and
  $[P_j,Q_\alpha^R]=-\mathrm iJ_{4\alpha}(\eta_R\otimes\partial_j\chi_R)\to0$.*

*Proof.* $\mathcal D_{\rm loc}$ is invariant under $e^{\mathrm iHs}$, $U(g)$, $H$ and $P_j$, and
$\|(1+H)^kU(g)\Psi\|\le C_g\|(1+H)^k\Psi\|$ by the proof of Theorem 1 of the locality note. So (a)
and (b) follow from (9), since $Q_\alpha$ commutes with $H$ and $P_j$. The form of the commutators
is (19) of the energy note and $[P_j,O(h)]=-\mathrm iO(\partial_jh)$. $\square$

**Products.** Let $R_1\ge3$ and
$$
                 R_{n+1}\ge\exp\big(R_n^{2p}\big),                                                                                                                                             \tag{10}
$$
and write $Q_\alpha^{(n)}=Q_\alpha^{R_n}$,
$\overline Q{}^{(n)}_{\dot\alpha}=\overline Q{}^{R_n}_{\dot\alpha}$.

**Theorem 2.** *Let $e=0$. Let $w=A_0T_1A_1T_2\cdots T_rA_r$ with $A_j\in\mathcal P_{\rm loc}$ and
charges $T_j\in\{Q_\alpha,\overline Q_{\dot\alpha}\}$, and let $w_{n_1\dots n_r}$ be the same
product with $T_j^{(n_j)}$ in place of $T_j$. Then for each $k$ there are $C,N$ such that for
pairwise different $n_1,\dots,n_r\ge N$*
$$
       \boxed{\ \big\|(1+H)^k\,(w_{n_1\dots n_r}-w)\,\Omega\big\|\le C\,\big(\min_jR_{n_j}\big)^{\frac12-p}\ } .                                                              \tag{11}
$$
*Proof.* We use induction in $r$ and allow products in which also global charges occur between the
$T_j^{(n_j)}$. For $r=0$ there is nothing to show. The $A_j$ may be taken with a definite parity.
Let $n$ be the largest of the $n_j$, and $w_{n_1\dots n_r}=w'\,T^{(n)}w''$. All other localized
charges in $w',w''$ have radii at most $R_{n-1}$.

Move the global charges in $w''$ to the right up to $\Omega$. By Lemma 1 this gives
$w''\Omega=D\,\Omega$, where $D$ is a sum of products of the operators $A_j$, the $T_j^{(n_j)}$ in
$w''$, and their graded commutators with global charges. So $D\in\mathcal P(B)$, where $B$ has the
radius $C(1+R_{n-1})$, and for large $n$ (3) gives
$$
         w_{n_1\dots n_r}\,\Omega=w'\,T\,w''\,\Omega\ \pm\ w'D\;T^{(n)}\Omega .                                                                                                                     \tag{12}
$$
In the last term $T^{(n)}\Omega$ is small, and the other factors are operators with known bounds.
The operators $T_j^{(n_j)}$ and their graded commutators with global charges are fields of
$\mathfrak M$ with the test function $\eta_R\otimes\chi_R$, $R=R_{n_j}$, or its derivatives. By
Theorem 2 (a) of the note on the limit of the charges and Lemma 2 (c) they satisfy
$$
   \|(1+H)^lT_j^{(n_j)}\Psi\|\le C_lR^{C_l}\exp\big(CM^{\frac32}\big)\,\|(1+H)^{l'}\Psi\|,\qquad M^{\frac32}=(p\log R)^3R^{\frac32p} .
$$
For $R\le R_{n-1}$ all these factors are at most $\exp(C R_{n-1}^{3p/2}(\log R_{n-1})^3)$. The
number of factors is fixed. By (8) $\|(1+H)^{l}T^{(n)}\Omega\|\le C_lR_n^{1/2-p}$. If $T^{(n)}$ is
the only localized charge, $w'D$ does not depend on $n$, and the last term of (12) is at most
$CR_n^{1/2-p}$. Otherwise (10) gives $R_n^{1/2-p}\le\exp(-(p-\frac12)R_{n-1}^{2p})$. Since
$\frac{3p}2<2p$, the last term is then smaller than each power of $R_{n-1}^{-1}$, in each norm.
The first term has $r-1$ localized charges with pairwise different indices, and one more global
charge. $\square$

**Corollary 2.** *On $\mathcal D_{\rm loc}$, for $n\ne m$ and $n,m\to\infty$, in all norms
$\|(1+H)^k\cdot\|$*
$$
   \{Q_\alpha^{(n)},\overline Q{}_{\dot\alpha}^{(m)}\}\to\{Q_\alpha,\overline Q_{\dot\alpha}\},\qquad
   \{Q_\alpha^{(n)},Q_\beta^{(m)}\}\to0,\qquad\{\overline Q{}_{\dot\alpha}^{(n)},\overline Q{}_{\dot\beta}^{(m)}\}\to0 ,                                                                                                 \tag{13}
$$
*where the first limit is the combination of $H$ and $\mathbf P$ in the cone note,
$\{Q_\alpha,Q_\beta^*\}=a(H+\mathbf P\cdot\sigma)_{\alpha\beta}$ for the adjoints.*

This is Theorem 2 for $r=2$ and Theorem 3 of the cone note. In (11) and (13) the radii are assumed
to be very different, but the order is free: the larger one can belong to the first or to the
second charge. Equal radii are not treated. The bound for $Q_\alpha^{(n)}$ on the vector
$\overline Q{}^{(n)}_{\dot\alpha}\Omega$ is not good enough.

## 4. Which cutoffs are allowed, and the adjoint

**Theorem 3.** *Let $e=0$. For $n=1,2,\dots$ let $\chi_n\in C_c^\infty(\mathbb R^3)$ with
$\chi_n=1$ for $|\mathbf x|\le r_n$ and $\eta_n\in C_c^\infty(\mathbb R)$ with support in
$|t|\le\tau_n$ and $\int\eta_n=1$, such that $r_n-\tau_n\to\infty$. Let
$X_n=J_{4\alpha}(\eta_n\otimes\chi_n)$. The following are equivalent.*

* *(i) $\|(1+H)^k(X_n-Q_\alpha)A\Omega\|\to0$ for all $A\in\mathcal P_{\rm loc}$ and all $k$.*
* *(ii) $\|(1+H)^kX_n\Omega\|\to0$ for all $k$.*

*The condition holds for $\chi_n=\chi_{R_n}$, $R_n\to\infty$, for each $\chi$ as in (1), with
$\eta_n=\eta_{R_n}$ of Proposition 1. It also holds with $\eta_n=g*\eta_{R_n}$ for each
$g\in C_c^\infty(\mathbb R)$ with $\int g=1$.*

*Proof.* (i) for $A=1$ is (ii). If (ii) holds, use (3), which holds for $r_n-\tau_n>2\varrho$,
since the proof of Theorem 2 of the locality note needs only that $\chi_n=1$ on a ball. The first
case of the last statement is (8). In the second case the support is in a fixed interval, the
integral is one, and
$|\widehat{g*\eta}(E)|=|\widehat g(E)\,\widehat\eta(E)|\le\|g\|_1|\widehat\eta(E)|$ for real $E$.
So (4) gives (8) with the factor $\|g\|_1$. $\square$

So the limit does not depend on the cutoff $\chi$, on the width $\tau$, or on an additional
smearing $g$ in time. A profile $\eta$ alone that does not depend on $R$ is not in this class,
except for a discrete set of widths: by (4) $\|Q_\alpha(R,\eta)\Omega\|$ does not tend to zero
then for some $\alpha$, see Proposition 1 of the note on the limit of the charges.

**Proposition 2.** *(a) Let $R>0$, and let $\eta\in C_c^\infty(\mathbb R)$ be complex with
$\int\eta=1$ and support in $|t|\le\theta R$. Let $c_0=\nu(\{0\})$. Then with
$\kappa=\theta+c_\chi$*
$$
      \sum_\alpha\Big(\|Q_\alpha(R,\eta)\Omega\|^2+\|Q_\alpha(R,\eta)^*\Omega\|^2\Big)\ \ge\ 180\,\pi^2\,c_0\,\kappa^{-5}\Big(\int\chi\Big)^2R .                                                                       \tag{14}
$$
*For real $\eta$ the first sum alone is at least one half of the right side.*

*(b) For the profiles of Proposition 1 $\sum_\alpha\|(Q_\alpha^R)^*\Omega\|^2$ grows faster than
each power of $R$, for each measure $\nu$.*

*Proof.* On $\mathcal D_\infty$
$Q_\alpha(R,\eta)^*=-\sum_{\dot\beta}\mathsf S_{\alpha\dot\beta}\bar J_{4\dot\beta}(\bar\eta\otimes\chi_R)$
by (20) of the energy note. $\mathsf S$ is symmetric and $\mathsf S\overline{\mathsf S}=1$, so it
is unitary, and the sum over $\alpha$ is that of $\bar J$. The transform of $\bar\eta$ at $E$ is
the complex conjugate of $\widehat\eta(-E)$. So by (4) with $k=0$ the second sum is the first one
with $\widehat\eta(-E)$ in place of $\widehat\eta(E)$. For real $\eta$ they are equal.

(a) The atom at $m=0$ alone gives for the left side at least
$$
    c_0R\int d\mathbf k\,\mathbf k^2|\widehat\chi(\mathbf k)|^2\Big(\big|\widehat\eta\big(\tfrac{|\mathbf k|}R\big)\big|^2+\big|\widehat\eta\big(-\tfrac{|\mathbf k|}R\big)\big|^2\Big)
        =c_0R\int_{S^2}d\mathbf n\int_{-\infty}^\infty ds\,s^4\,|\widehat G_{\mathbf n}(s)|^2,\qquad \widehat G_{\mathbf n}(s)=\widehat\chi(s\mathbf n)\,\widehat\eta\big(\tfrac sR\big) .
$$
$G_{\mathbf n}\in C_c^\infty(\mathbb R)$ has its support in $[-\kappa,\kappa]$ and the integral
$\int\chi$. The integral over $s$ is $2\pi\int|G_{\mathbf n}''|^2dt$. Since $\int G''=0$,
$$
   \Big|\int G\Big|^2=\Big|\frac12\int_{-\kappa}^{\kappa}\Big(t^2-\frac{\kappa^2}3\Big)G''\,dt\Big|^2\le\frac14\cdot\frac{8\kappa^5}{45}\int|G''|^2dt .                                                     \tag{15}
$$
So the integral over $s$ is at least $45\pi\kappa^{-5}(\int\chi)^2$.

(b) For $E\ge0$ $\widehat\eta_R(-E)=\widehat g(E)\cosh\sqrt{b^2+ME}/\cosh b$, and this is at least
$\frac12|\widehat g(E)|\,e^{(b^2+ME)^{1/2}-b}$ in absolute value, with $M=(p\log R)^2R^p$. Let
$\mathbf k$ be in a small ball $K$, away from zero, where $|\widehat\chi|\ge c>0$. If $\nu$ is an
atom at zero, then $E=|\mathbf k|/R$ there, $\widehat g(E)\to1$, and the exponent is at least
$c'R^{(p-1)/2}\log R$. Otherwise let $m_0>0$ be in the support of $\nu$ and $n\ge0$ the order of
the zero of $\widehat g$ at $m_0$. For $m$ near $m_0$ and $\mathbf k\in K$ the exponent is at
least $c'R^{p/2}\log R$, and $|\widehat g(E)|\ge c|E^2-m_0^2|^n=c|m^2-m_0^2+\mathbf k^2R^{-2}|^n$.
The integral of the square over $K$ is at least $c''R^{-4n}$, uniformly in $m$. So the zeros of
$\widehat g$ cost a power of $R$ only. $\square$

(15) is an equality for $G=(\kappa^2-t^2)^2$, so the constant in (14) is the best one if $c_\chi$
is small against $\theta$.

If $c_0>0$, there is a massless state of helicity $\pm\frac12$ that the current creates from the
vacuum. Then $Q_\alpha(R,\eta)$ and its adjoint cannot both converge on $\mathcal D_{\rm loc}$,
for any profile with $|t|\le\theta R$, and a real $\eta$ is impossible for $J$ alone. This is the
fluctuation of the charge in the shell, and it is not a breaking of supersymmetry. Theorem 1 takes
the same $\eta_R$ for $J$ and for $\bar J$. So $\overline Q{}^R$ converges to the operators whose
combinations are the adjoints of the $Q_\alpha$. The adjoints of the $Q_\alpha^R$ do not converge
on $\mathcal D_{\rm loc}$, by (b), whatever the spectrum is, also with a gap. We do not know
whether $c_0>0$ holds. If $c_0=0$, we do not know whether there are profiles for which a charge
and its adjoint both converge.

## 5. The parts with one vacuum

**Theorem 4.** *Let $e=0$ and $\omega_\infty=\int\omega_\lambda\,d\mu(\lambda)$ the decomposition
of the sector note. For almost every $\lambda$ all statements above hold on
$\mathcal H_{\mathfrak M,\lambda}$, with the same functions $\eta_R$ and the same sequence $R_n$.*

*Proof.* The proofs use Theorems 1, 2 and Lemma 1 of the locality note, Theorem 2 and (13) of the
note on the limit of the charges, and the energy bounds. For almost every $\lambda$ these hold in
$\omega_\lambda$, by Theorem 4 of the locality note, Theorem 3 of the note on the limit of the
charges, and Theorem 5 of the energy note, with measures $\nu_\lambda$. The two measures for $J$
and $\bar J$ are equal, since $\omega_\lambda$ is invariant under the rotation $x\mapsto-x$. The
functions (6) and the condition (10) do not depend on the measure. $\square$

**Remark (all fields of dimension at most four).** The proofs in §§1–4 use of the fields $O(h)$ in
$\mathcal P_{\rm loc}$ only the energy bounds, covariance, that the commutators with the global
charges are again local operators with the same support, and Theorem 2 of the locality note. By
Theorems 3 and 4 of [the generation note](overlap_generation_dec26.md), blob
**665ec8161370442f24ec4a74efc49f2925192fb7**, this holds for the set $\mathfrak F$ of all
renormalized fields of dimension at most four, on the same Hilbert space. So all statements hold
with the larger algebra $\mathcal P_{\rm loc}$ generated by $\mathfrak F$, and with a larger
$\mathcal D_{\rm loc}$. The generation note is not yet reviewed by another model family, and
nothing else here depends on it.

## 6. What this gives and what it does not

The time profile in these statements is complex and depends on $R$.

* **F02.** The localized charges converge strongly on the dense domain $\mathcal D_{\rm loc}$,
  with all powers of $H$ and with a given power of $R$ as the rate. The limit is the closed global
  charge. It is the same for each cutoff $\chi$ that is one near zero, each width $\tau$, and each
  additional smearing in time. The low energies are controlled by phase space, without a gap.
* **F10, F03.** $Q_\alpha^R\Omega\to0$ and $\overline Q{}_{\dot\alpha}^R\Omega\to0$ in the norm.
  So for these profiles the vectors made from the vacuum by the two charges have no infrared
  divergence. The adjoints of the $Q_\alpha^R$ do not have this property. The flux through the
  shell tends to zero in the norm on $\mathcal D_{\rm loc}$.
* **F05.** $\mathcal D_{\rm loc}$ is dense and invariant under the charges, their adjoints, the
  generators of the translations, the representation $U$, the local fields, and the localized
  charges. The limits of any number of localized charges $Q^R_\alpha,\overline Q{}^R_{\dot\alpha}$
  are exchanged with all products, if the radii are different as in (10).
* **F08, F09.** The anticommutators of the global charges are strong limits of anticommutators of
  localized charges.
* **F01, F04, F07.** The explicit cutoffs are (6) and $\chi$. $\mathcal D_{\rm loc}$ is a core of
  the limits, and the limits transform as the charges do.

It does not give the following.

* **$e=0$** for every coupling.
* **The other fields.** All statements are on $\mathfrak M$ and $\mathcal H_{\mathfrak M}$. For
  all renormalized fields of dimension at most four see the remark in §5. Elementary fields and
  loops are not included.
* **A smearing in time that is fixed, and real profiles.** With them the vacuum vector grows like
  $R^{1/2}$ in general. The functions $\eta_R$ are complex and very large, of the order
  $\exp(CM^{3/2})$, so the energy bounds of the $Q^R_\alpha$ are not uniform in $R$. The adjoint
  of $Q_\alpha^R$ is not a combination of the $\overline Q{}_{\dot\alpha}^R$, and it does not
  converge.
* **Equal radii** in products, and convergence on all of $\mathcal D_\infty$.
* Bounded operators, or essential self-adjointness of the real charges.

For the gates see [F01](../../milestones/catalog.md#f01), [F02](../../milestones/catalog.md#f02),
[F03](../../milestones/catalog.md#f03), [F04](../../milestones/catalog.md#f04),
[F05](../../milestones/catalog.md#f05), [F07](../../milestones/catalog.md#f07),
[F08](../../milestones/catalog.md#f08), [F09](../../milestones/catalog.md#f09) and
[F10](../../milestones/catalog.md#f10). **No grade is proposed here.**

## 7. Finite check

    python3 -I -B -W error check_overlap_norm_charges_dec26.py

The [checker](check_overlap_norm_charges_dec26.py) tests the finite statements.

* The profile (6): the bound (7), the exponential type $\tau$ of $\widehat g$ with the next term
  of its growth, Lemma 2 (b), the value of the maximum in (c), and for one example the support,
  the integral and the transform of $\eta$ by numerical integration.
* (4) for an example of $\nu$ with an atom at zero and masses that accumulate at zero. The growth
  $R^{1/2}$ for a fixed profile, (8) for $p=2,3$ and $k=0,2$, and that the power of $R$ in (8) is
  reached. With $E_0=R^{-1}$ there is no decrease. For one mass at a zero of $\widehat g$ the norm
  decreases with the fixed profile, so the discrete set of widths is a real exception.
* The growth of the adjoint in Proposition 2 (b), for an atom, for a single mass, and for a mass
  at a zero of $\widehat g$.
* (15) with the case of equality, and (14) for random profiles and for (6). For $\theta=200$,
  $c_\chi=2$ and the best profile the two sides of (14) differ by less than ten percent.
* (2), (3) and (12) in a finite model with fermions, and the error of a word with two localized
  charges for different indices. With equal indices the error is larger than this bound.
* The comparison of exponents behind (10), and that a power of $R_n$ in (10) would not be enough
  for this proof.

It does not test the inputs from the other notes, Theorem 3 or Corollary 1, or a correlation
function of the interacting theory.

## 8. Review

One separate agent of the same model family (Claude) read an earlier version with the task to find
errors. This is an AI review inside one family. It is not independent and supports no grade. It
found no error that breaks a statement in §§1–5. It found three errors in the text and in the
checker:

* The first summary gave one family $\eta_R$ for all powers $p$. The proof gives one for each $p$.
* It was said that each fixed profile fails. There is the discrete set of exceptions.
* The test of Theorem 2 in the checker compared with the zero vector, and could not fail.

It also pointed out that the adjoints of the $Q_\alpha^R$ diverge for each spectrum, that the
measures of $J$ and $\bar J$ are equal, that an additional smearing in time is allowed, and that
Theorem 2 has a rate. These are now in the text. The constant in (14) was improved afterwards from
$80\pi^2$ to $180\pi^2$ by the author. The repairs were not read again.

A reading by another model family is needed, above all of Lemma 2, Proposition 1 and the proof of
Theorem 2.
