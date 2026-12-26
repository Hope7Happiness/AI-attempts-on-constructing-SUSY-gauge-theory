# Locality on the current multiplet, and the charges on local vectors

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D08, D09, D12, F02, F03, F05, F06 and F08.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 26 December 2026 UTC.
Input main **fea3ceeec8f7bd19b716fe84532bd071fd17c9b7**,
[the cone note](overlap_forward_cone_dec26.md),
blob **d62c681a43badce702f3eccd0bf1cf00f0b3b70a**,
[the rotation note](overlap_rotations_dec26.md),
blob **85f13a2f3805d247d5966581607b14f31523f1a6**, and
[the note on the limit of the charges](overlap_charge_limits_dec26.md),
blob **1674ccac109997ba31e4f3eac881633488875086**. Use
[the energy note](overlap_energy_bounds_dec25.md),
blob **e5ce1550d18b6510a95680b5c2920a2690c8e831**,
[the algebra note](overlap_supercharge_algebra_dec25.md),
blob **5d6e73239bb2937d3225e85794f27910c7446791**, and
[the sector note](overlap_clustered_sectors_dec25.md),
blob **ae5e9fe1fcda522f1bd1a6995dfafc151b35fb0b**. For $e=0$ see
[the vacuum energy note](overlap_vacuum_energy_zero_dec26.md),
blob **d87fb1310b7d3b671f2ba9de82f79f0a4be96c0a**.

For vacuum energy density $e=0$ the first three notes give, on the space $\mathcal H_{\mathfrak M}$ of the current multiplet, a unitary representation of the universal cover of the Poincaré group with the spectrum in the forward cone, supercharges, and the fields at real time as operators with energy bounds. Graded locality was open. We derive it from the rotation invariance of the Euclidean functional, as Osterwalder and Schrader do (*Axioms for Euclidean Green's functions*, 1973 and 1975), and use it for the localized charges.

> **If $e=0$, the fields of $\mathfrak M$ satisfy the axioms of Wightman on $\mathcal H_{\mathfrak M}$, with graded locality, except for the uniqueness of the vacuum. In almost every part of the decomposition into sectors the vacuum is unique. If $R$ is large, $[Q_\alpha(R,\tau),O(h)\}=(\mathsf q_\alpha O)(h)$ exactly. Between vectors $A\Omega$ with local $A$ the matrix elements of the localized charge, also in products with local fields, converge to those of $Q_\alpha$. For products of two localized charges this holds if one radius grows faster than the cube of the other, and it is false for equal radii.**

The convergence needs that local vectors have little momentum near zero. We show for each odd local operator $C$ that the weight of $C\Omega$ in $|\mathbf p|<\delta$ is $O(\delta^2)$. The proof uses only the forward cone, locality, and positivity. No gap is assumed.

The result is conditional on the packets cited and on their November inputs. $e=0$ is a hypothesis of all statements. Theorem 1 of the vacuum energy note gives it for almost every coupling in an interval, along periods that depend on the coupling. The rotation note was accepted by another model family in [pull request 887](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/887), conditional on $e=0$ and the packets. The note on the limit of the charges is not yet reviewed by another model family. No grade is changed here.

## 1. Setting

We use the notation of the note on the limit of the charges. The profile in time of the localized
charges, $h$ in (2) there, is called $\eta$ here. $\mathcal D_0$ is the span of the classes of
words in $x_4>0$. The operators $O(h)$, $O\in\mathfrak M$, act on
$\mathcal D_\infty=\bigcap_kD(H^k)\cap\mathcal H_{\mathfrak M}$ and satisfy energy bounds.
$U(t,\mathbf x)=e^{\mathrm iHt-\mathrm i\mathbf x\cdot\mathbf P}$, and a point of real space-time
is $\xi=(t,\mathbf x)$. The Euclidean time is $x_4=-\mathrm it$. For open $B\subset\mathbb R^4$
let $\mathcal P(B)$ be the algebra generated on $\mathcal D_\infty$ by $1$ and the $O(h)$ with
$O\in\mathfrak M$ and $h\in C_c^\infty(B)$. An operator is *local* if it is in $\mathcal P(B)$ for
a bounded $B$, and $\mathcal P_{\rm loc}$ is the algebra of these. It has a parity, and
$A^\dagger=A^*|_{\mathcal D_\infty}$.

**Lemma 1.** *Let $e=0$. $\mathcal P_{\rm loc}\Omega$ is dense in $\mathcal H_{\mathfrak M}$, and
it is a core for each power of $H$ there. The same holds for the classes of words whose points
have different times.*

*Proof.* Let $\mathcal D_1\subset\mathcal D_0$ be the span of the classes of the words
$O_1(x_1)\cdots O_n(x_n)$ with $0<x_{1,4}<\dots<x_{n,4}$. The classes $[E]$ of words at points are
continuous in the norm in the positions of the points, by (5) of the cone note and the smoothness
of the scalar products. A word with points at different places is a limit in the norm of words
with different times. So $\mathcal D_1$ is dense in $\mathcal H_{\mathfrak M}$.

By Theorem 2 of the energy note a word of this kind, smeared in space, has the class
$$
        e^{-x_{1,4}H}O_1(0,g_1)\,e^{-(x_{2,4}-x_{1,4})H}O_2(0,g_2)\cdots\Omega .                                                                    \tag{1}
$$
If $O$ has dimension four, the form $O(0,g)$ is the graded commutator of $Q_\alpha$ or
$\overline Q_{\dot\alpha}$ with the form of a field of $\mathfrak M_0$, plus derivatives, as in
the proof of Theorem 2 of the note on the limit of the charges. The charges commute with $H$, and
$\|Q_\alpha\Psi\|\le(2a)^{1/2}\|H^{1/2}\Psi\|$. So this form is bounded between two factors
$e^{-\varepsilon H}$ too, and (1) holds by (15) there. By the proof of Corollary 2 of the energy
note (1) is in the closed span of the vectors $O_1(h_1)\cdots O_n(h_n)\Omega$. So
$\mathcal P_{\rm loc}\Omega$ is dense.

$\mathcal D_1$ is invariant under $e^{-tH}$, and $\mathcal P_{\rm loc}\Omega$ is invariant under
$e^{\mathrm iHt}$. Both are in $\bigcap_kD(H^k)$. If $\chi$ is orthogonal to $(H^k+1)$ times such
a space, then $\int(E^k+1)e^{-tE}d\nu(E)=0$ for all $t>0$, or the same with $e^{\mathrm itE}$, for
the spectral measures $\nu$ of $H$ between $\chi$ and the vectors of the space. So $\nu=0$ and
$\chi=0$. Hence both are cores for each $H^k$. $\square$

## 2. The axioms

**Theorem 1.** *Let $e=0$. For fields $O_i$ of $\mathfrak M$ let
$\mathcal W_n(h_1,\dots,h_n)=\langle\Omega,O_1(h_1)\cdots O_n(h_n)\Omega\rangle$.*

* *(a) $\mathcal W_n$ is a tempered distribution, invariant under translations, and satisfies the
  spectral condition and positivity.*
* *(b) With the representation $U$ of the rotation note and the representation $D$ of
  $SL(2,\mathbb C)$ on the components of $\mathfrak M$*
$$
      U(g)\,O(h)\,U(g)^{-1}=(D(g)^{-1}O)(h\circ g^{-1})\quad\text{on }\mathcal D_\infty ,                                                                       \tag{2}
$$
*with the transformation of the components in the usual sense, and
$U(g)\mathcal D_\infty=\mathcal D_\infty$.*
* *(c) Graded locality: if the supports of $h_1$ and $h_2$ are spacelike to each other, then on
  $\mathcal D_\infty$*
$$
           \boxed{\ O_1(h_1)\,O_2(h_2)-(-1)^{|O_1||O_2|}\,O_2(h_2)\,O_1(h_1)=0\ } .                                                                      \tag{3}
$$
* *(d) $\Omega$ is cyclic for $\mathcal P_{\rm loc}$ in $\mathcal H_{\mathfrak M}$.*

*Proof.* (d) is Lemma 1. (a) By the energy bounds and $H\Omega=0$ the form $\mathcal W_n$ is
continuous in each $h_i$ in a Schwartz norm. So it is a tempered distribution on $\mathbb R^{4n}$,
by the nuclear theorem. The spectral condition is $H\ge|\mathbf P|$. Positivity is that of the
scalar product.

*The analytic function.* Because of the spectral condition $\mathcal W_n$ is the boundary value of
a function $\mathcal W_n(z)$ that is analytic in the tube
$\mathfrak T_n=\{z:\operatorname{Im}(z_{j+1}-z_j)\in V_+\}$. By (1) its values at the points
$z_j=(\mathrm ix_{j,4},\mathbf x_j)$ with $x_{1,4}<\dots<x_{n,4}$ are the Euclidean correlations
$$
                        \mathcal W_n(z)=\omega\big(O_1(x_1)\cdots O_n(x_n)\big) .                                                                                              \tag{4}
$$
(b) By Theorem 1 of the rotation note the right side of (4) is annihilated by the sum of the
generators $\mathsf M_{\rho\sigma}$. These are differential operators with linear coefficients. So
the analytic function in $\mathfrak T_n$ is annihilated too. The Lorentz group preserves
$\mathfrak T_n$ and is connected. So $\mathcal W_n(z)$ is covariant under $SL(2,\mathbb C)$, and
so is the boundary value. For real $g$ the matrices $D(g)$ commute with
$O\mapsto O^\dagger=\Theta O$, by the proof of Lemma 2 of the rotation note. So the scalar
products of the vectors $O_1(h_1)\cdots O_n(h_n)\Omega$ are invariant, and (2) with
$U(g)\Omega=\Omega$ defines a unitary representation on their closed span.

It is the representation of Theorem 3 of the rotation note. For this let
$\Phi(z)=O_1(z_1)\cdots O_n(z_n)\Omega$. It is analytic for $\operatorname{Im}z_1\in V_+$ and
$\operatorname{Im}(z_{j+1}-z_j)\in V_+$, with values in $\mathcal H_{\mathfrak M}$. Real boosts
$\Lambda_\beta$ preserve this set. So for a Euclidean point $z$ in it the function
$\beta\mapsto\Phi(\Lambda_\beta z)$ is analytic in a whole strip
$|\operatorname{Im}\beta|<\theta_E$. For real $\beta$ it is $U(\Lambda_\beta)\Phi(z)$, up to the
matrices $D$. So the generators of the boosts satisfy (26) of the rotation note, and by (26) they
are unique.

$U(g)^{-1}HU(g)=\cosh\beta\,H+\sinh\beta\,\mathbf n\cdot\mathbf P$ commutes with $H$ and is at
most $e^{|\beta|}H$. So $\|H^kU(g)\Psi\|\le e^{k|\beta|}\|H^k\Psi\|$, $\mathcal D_\infty$ is
invariant, and (2) extends to it by the energy bounds and Lemma 1.

(c) It is enough to exchange two neighbours. By the theorem of Bargmann, Hall and Wightman
$\mathcal W_n(z)$ extends to a single-valued covariant function in the extended tube
$\mathfrak T_n'=\bigcup_{\Lambda\in L_+(\mathbb C)}\Lambda\mathfrak T_n$. The odd fields of
$\mathfrak M$ are the spinors. So $\mathcal W_n=0$ if their number is odd, and otherwise the
rotation by $2\pi$ acts as one. Let $\mathcal W_n^\pi(z)$ be the function in which $O_j(z_j)$ and
$O_{j+1}(z_{j+1})$ are exchanged, times $(-1)^{|O_j||O_{j+1}|}$. It is analytic in
$\pi\mathfrak T_n'$, where $\pi$ exchanges $z_j$ and $z_{j+1}$. Let $\zeta_k=z_{k+1}-z_k$, and
$$
    \mathcal A=\{z:\ \operatorname{Im}\zeta_k\in V_+\ (k\ne j),\quad\zeta_j\text{ real and spacelike}\} .                                                                       \tag{4a}
$$
This set is connected.

*Both functions are analytic near $\mathcal A$.* Choose the frame so that $\zeta_j=(0,\mathbf s)$.
The boost with the imaginary parameter $\mathrm i\varepsilon$ in the plane of the time and
$\mathbf s$ maps $\zeta_j$ to $(\mathrm i|\mathbf s|\sin\varepsilon,\mathbf s\cos\varepsilon)$.
For small $\varepsilon$ it leaves $\operatorname{Im}\zeta_k$ and
$\operatorname{Im}(\zeta_{j\pm1}+\zeta_j)$ in $V_+$. So for $\varepsilon>0$ the image of $z$ is in
$\mathfrak T_n$. For $\varepsilon<0$ it is in $\pi\mathfrak T_n$, where the differences are
$-\zeta_j$, $\zeta_{j\pm1}+\zeta_j$ and the other $\zeta_k$.

*They agree near one point of $\mathcal A$.* Take Euclidean points
$z_k=(\mathrm ix_{k,4},\mathbf x_k)$ with $x_{j,4}=x_{j+1,4}$ and with the other times different
and in the order of $k$. This is a point of $\mathcal A$. Euclidean points near it are brought
into the order $1,\dots,n$ by a small rotation in the plane of $e_4$ and $x_{j+1}-x_j$, and into
the order $\pi$ by another one. By (4), the covariance of $\mathcal W_n$, the rotation invariance
of $\omega$, and since a word depends on the order of its factors by a sign only, both functions
are $\omega(O_1(x_1)\cdots O_n(x_n))$ there. The Euclidean points are a real form of
$\mathbb C^{4n}$. So the two functions agree near this point, and so near all of $\mathcal A$,
because $\mathcal A$ is connected.

*Matrix elements.* Let $z_j=\xi_1$ and $z_{j+1}=\xi_2$ be real, and let the other $z_k$ be
Euclidean with ordered times, negative for $k<j$ and positive for $k>j+1$. If $\xi_1-\xi_2$ is
spacelike, this is a point of $\mathcal A$. As distributions in $\xi_1,\xi_2$ the two functions
are $\langle\Psi',O_j(\xi_1)O_{j+1}(\xi_2)\Psi\rangle$ and
$(-1)^{|O_j||O_{j+1}|}\langle\Psi',O_{j+1}(\xi_2)O_j(\xi_1)\Psi\rangle$, with classes $\Psi',\Psi$
of words with different times. So (3) holds between such vectors. By Lemma 1 they are a core for
the powers of $H$, and by the energy bounds (3) holds on $\mathcal D_\infty$. $\square$

In the theorem of Osterwalder and Schrader the temperedness of the boundary values needs a
condition on the growth of the Euclidean correlations. Here it is the energy bound.
$\varphi,\bar\varphi,R,F,\bar F,\Theta$ have integer spin and commute at spacelike distance, and
the spinors $\Lambda,\bar\Lambda,J,\bar J$ anticommute.

## 3. The commutator with a localized charge

**Theorem 2.** *Let $e=0$, $O\in\mathfrak M$ and $h\in C_c^\infty(\mathbb R^4)$. There is $R_0$,
which depends on the supports of $h$ and $\eta$, such that for $R\ge R_0(1+\tau)$ on
$\mathcal D_\infty$*
$$
 \boxed{\begin{aligned}
          Q_\alpha(R,\tau)\,O(h)-(-1)^{|O|}\,O(h)\,Q_\alpha(R,\tau)&=(\mathsf q_\alpha O)(h) ,\\
          \overline Q_{\dot\alpha}(R,\tau)\,O(h)-(-1)^{|O|}\,O(h)\,\overline Q_{\dot\alpha}(R,\tau)&=(\bar{\mathsf q}_{\dot\alpha}O)(h) .
 \end{aligned}}                                                                         \tag{5}
$$
*$\overline Q_{\dot\alpha}(R,\tau)$ is the localized charge of $\bar J$. The $Q_\alpha(R,\tau)^*$
are combinations of these on $\mathcal D_\infty$, by (20) of the energy note.*

*Proof.* Let $\Psi'=[E']$, $\Psi=[E]$ with words in $x_4>2\kappa$. Let
$g\in C_c^\infty(\mathbb R^3)$ have its support in $|\mathbf x|<\varrho$, and $d=R-\varrho>0$. For
$|\operatorname{Re}\sigma_i|<\kappa$ let
$$
     F_<(\sigma_1,\sigma_2)=\langle\Psi',J_{4\alpha}(\sigma_1,\chi_R)\,O(\sigma_2,g)\Psi\rangle\quad(\operatorname{Re}\sigma_1<\operatorname{Re}\sigma_2),\qquad
     F_>(\sigma_1,\sigma_2)=(-1)^{|O|}\langle\Psi',O(\sigma_2,g)\,J_{4\alpha}(\sigma_1,\chi_R)\Psi\rangle\quad(\operatorname{Re}\sigma_1>\operatorname{Re}\sigma_2).
$$
They are analytic, and for real $\sigma_i$ both are
$\omega((\Theta E')J_{4\alpha}(\sigma_1,\chi_R)O(\sigma_2,g)E)$. Let $S_<,S_>$ be the same
functions with $\sum_kJ_{k\alpha}(\sigma_1,\partial_k\chi_R)$ in place of
$J_{4\alpha}(\sigma_1,\chi_R)$. By conservation $\partial_{\sigma_1}F_\lessgtr=S_\lessgtr$. The
supports of $\partial_k\chi_R$ and $g$ have the distance $d$ at least. Let $w=\sigma_1-\sigma_2$,
and keep $\sigma_2$ as a parameter in which all functions are analytic. By the energy bounds $S_<$
and $S_>$ have boundary values on $\operatorname{Re}w=0$ that are distributions of finite order in
$\operatorname{Im}w$. By (3) these agree for $|\operatorname{Im}w|<d$. By the theorem on the edge
of the wedge in the one variable $w$ they are parts of one function $S$ that is analytic also
there. Hence $F_<$ and $F_>$ both extend analytically to the set $|\operatorname{Im}w|<d$, by
integration of $S$ in $\sigma_1$.

Now take real $\sigma_1<\sigma_2<\sigma_1'$ and the function $f$ that is $\chi_R(\mathbf x)$ for
$\sigma_1<x_4<\sigma_1'$ and zero otherwise, as a limit of smooth functions. It is one near the
support of $O(\sigma_2,g)$ and zero near the other points. The flux of $J$ around $O$ is
$\mathsf q_\alpha O$. So
$$
   F_<(\sigma_1,\sigma_2)-F_>(\sigma_1',\sigma_2)+\int_{\sigma_1}^{\sigma_1'}S(s,\sigma_2)\,ds=\langle\Psi',(\mathsf q_\alpha O)(\sigma_2,g)\Psi\rangle ,\qquad\text{that is}\qquad
     F_<-F_>=\langle\Psi',(\mathsf q_\alpha O)(\sigma_2,g)\Psi\rangle                                                                                   \tag{6}
$$
for the extended functions. This holds on the whole connected set
$|\operatorname{Im}(\sigma_1-\sigma_2)|<d$, $|\operatorname{Re}\sigma_i|<\kappa$. At
$\sigma_1=-\mathrm it_1$, $\sigma_2=-\mathrm it_2$ the left side is the graded commutator at the
times $t_1,t_2$, as a distribution. Smear with $\tau^{-1}\eta(t_1/\tau)$ and in $t_2,\mathbf x$.
For $R\ge R_0(1+\tau)$ only $|t_1-t_2|<d$ occurs. This is the first line of (5) between vectors of
$\mathcal D_0$, and by the energy bounds on $\mathcal D_\infty$. The proof of the second line is
the same. $\square$

There is no limit in (5). The localized charge acts on a local field exactly as the global one, as
soon as its support is large enough. This is the usual content of a local symmetry with a
conserved current. The right side is the flux in the Euclidean functional, so it is the table of
the algebra note.

By the rule of Leibniz (5) holds for all $A\in\mathcal P_{\rm loc}$ in place of $O(h)$, with $R_0$
depending on $A$, and in the same way for $\overline Q_{\dot\alpha}$ and the adjoints:
$$
                      [Q_\alpha(R,\tau),A\}=[Q_\alpha,A\}\qquad(R\ge R_0(A)(1+\tau)) .                                                                                           \tag{7}
$$

## 4. Local vectors have little momentum near zero

**Lemma 2.** *Let $e=0$. There is a number $C_0$ with the following property. Let
$C\in\mathcal P_{\rm loc}$ be odd, with support in a double cone of radius $\frac\varrho2$, and
let $M=\max(\|C\Omega\|^2,\|C^\dagger\Omega\|^2)$. Then*
$$
     \langle C\Omega,e^{-rH}C\Omega\rangle\le C_0M\big(\tfrac\varrho r\big)^3\log\tfrac r\varrho\quad(r\ge2\varrho),\qquad
      \boxed{\ \big\|\mathbf 1(|\mathbf P|<\delta)\,C\Omega\big\|\le C_0M^{\frac12}\,\varrho\,\delta\quad(\delta>0)\ } .                                                                                 \tag{8}
$$

*Proof.* The statement does not change under a scaling of all lengths, so let $\varrho=1$ where
convenient, and let the double cone have its centre at zero. Then $C$ and its translate by
$(t,\mathbf y)$ are spacelike if $|\mathbf y|>|t|+\varrho$. Let
$$
  G(y_4,\mathbf y)=\begin{cases}\ \ \langle C\Omega,\,e^{-y_4H-\mathrm i\mathbf y\cdot\mathbf P}\,C\Omega\rangle&\operatorname{Re}y_4>|\operatorname{Im}\mathbf y|,\\[2pt]
      -\langle C^\dagger\Omega,\,e^{y_4H+\mathrm i\mathbf y\cdot\mathbf P}\,C^\dagger\Omega\rangle&\operatorname{Re}y_4<-|\operatorname{Im}\mathbf y| .\end{cases}                            \tag{9}
$$
By the cone both functions are analytic, continuous up to the boundary of their sets, and bounded
by $M$. The common boundary points are $y_4=-\mathrm it$ with real $t,\mathbf y$. There the first
has the value $\langle\Omega,C^\dagger\,C(t,\mathbf y)\Omega\rangle$ and the second
$-\langle\Omega,C(t,\mathbf y)\,C^\dagger\Omega\rangle$, with $C(\xi)=U(\xi)CU(\xi)^{-1}$. By (3)
the two values agree for $|\mathbf y|>|t|+\varrho$, and only at these real points we use $G$.

*Circles.* Let $a\in\mathbb R^3$ be a unit vector and $y(\theta)=r(\cos\theta,a\sin\theta)$ with
$\theta=\alpha+\mathrm i\beta$, $r>\varrho$. Then
$$
     |\operatorname{Re}y_4|-|\operatorname{Im}\mathbf y|=r\,|\cos\alpha|\,e^{-|\beta|} .                                                                                                  \tag{10}
$$
For $\cos\alpha\ne0$ this is positive. For $\cos\alpha=0$ the point is real with
$|t|=r|\sinh\beta|$ and $|\mathbf y|=r\cosh\beta$, so $|\mathbf y|-|t|=re^{-|\beta|}$. For
$|\beta|<\log(r/\varrho)$ the two functions agree there. A function that is continuous in the
strip and analytic off these lines is analytic. So $\theta\mapsto G(y(\theta))$ is analytic with
period $2\pi$ and bounded by $M$ for $|\beta|<\log(r/\varrho)$, and its Fourier coefficients
satisfy
$$
                                           |g_n(r)|\le M\,(\varrho/r)^{|n|},                                                                                                              \tag{11}
$$
uniformly in $a$.

*The time axis.* $G(re_4)\ge0\ge G(-re_4)$. Let $m=\frac12(G(re_4)-G(-re_4))$. The proof of Lemma
1 of the note on the limit of the charges uses only these signs, (11) for three orthogonal vectors
$a$, and $H\ge|\mathbf P|$. Locality takes the place of positivity on the other axes, which gave
the analyticity on circles there. All constants in it are multiples of $M$, by numbers, if
$\varrho=1$. So $m\le C_0Mr^{-3}\log r$. This is the first statement.

*Spatial directions.* In $G(re_4)+G(-re_4)$ and in $G(ra)+G(-ra)$ the odd $n$ cancel. So both are
$2g_0+O(Mr^{-2})$. The first is at most $2m$ in absolute value. So for $\varrho=1$
$$
        \big|\langle C\Omega,\,\cos(\mathbf y\cdot\mathbf P)\,C\Omega\rangle\big|\le C'M\,(1+|\mathbf y|)^{-2} .                                                                          \tag{12}
$$
The spectral measure of $\mathbf P$ in $C\Omega$, integrated with $e^{-\mathbf p^2/\delta^2}$, is
$\pi^{-3/2}(\frac\delta2)^3\int e^{-\delta^2\mathbf y^2/4}\langle C\Omega,e^{-\mathrm i\mathbf y\cdot\mathbf P}C\Omega\rangle d\mathbf y$.
Only the even part (12) contributes. For $\delta\le1$ this is at most
$CM\delta^3\cdot\delta^{-1}$. For $\delta>1$ the second statement is trivial. $\square$

For a free massless spinor field the weight in $|\mathbf p|<\delta$ is of the order $\delta^3$.
The power two is enough here.

## 5. The charges on local vectors

**Theorem 3.** *Let $e=0$. For $A,B\in\mathcal P_{\rm loc}$ and $\tau_0>0$ there are $C,R_0$ such
that for $\tau\ge\tau_0$ and $R\ge R_0(1+\tau)$*
$$
    \boxed{\ \big|\langle B\Omega,\,Q_\alpha(R,\tau)\,A\Omega\rangle-\langle B\Omega,\,Q_\alpha\,A\Omega\rangle\big|\le C\,R^{-\frac12}\ } .                                                              \tag{13}
$$
*The same holds for the adjoints and for $\bar J$. In particular for
$A_1,A_2\in\mathcal P_{\rm loc}$ the forms of $A_1Q_\alpha(R,\tau)A_2$ on
$\mathcal P_{\rm loc}\Omega$ converge to the form of $A_1Q_\alpha A_2$.*

*Proof.* We may assume that $B^\dagger A$ is odd. By (7) and $Q_\alpha\Omega=0$, for
$R\ge R_0(1+\tau)$
$$
     Q_\alpha(R,\tau)A\Omega=[Q_\alpha,A\}\Omega+(-1)^{|A|}A\,Q_\alpha(R,\tau)\Omega=Q_\alpha A\Omega+(-1)^{|A|}A\,Q_\alpha(R,\tau)\Omega .                                                              \tag{15}
$$
So the difference in (13) is $\pm\langle C\Omega,Q_\alpha(R,\tau)\Omega\rangle$ with
$C=A^\dagger B$, which is local and odd. Split the momenta into $|\mathbf p|\le\frac1R$ and the
shells $\frac{2^{j-1}}R<|\mathbf p|\le\frac{2^j}R$, $j\ge1$. On the shell $j$ the vector $C\Omega$
has norm at most $M_C2^jR^{-1}$ by (8), with $M_C=C_0M^{1/2}\varrho$. By (13) of the note on the
limit of the charges the vector $Q_\alpha(R,\tau)\Omega$ has there the norm
$$
      \Big(R\int_{2^{j-1}<|\mathbf k|\le2^j}\mathbf k^2|\widehat\chi(\mathbf k)|^2\,[\,\cdots]\,d\mathbf k\Big)^{\frac12}\le C_N\,2^{-jN}R^{\frac12} ,
$$
where the bracket is bounded uniformly in $R$ and $\tau\ge\tau_0$: the measure
$(s+s')m^{-3}d\sigma$ is finite near $m=0$ and grows at most like a power of $m$ by the energy
bounds, and $\widehat\eta$ and $\widehat\chi$ decrease rapidly. In the ball
$|\mathbf p|\le\frac1R$ the two norms are at most $M_CR^{-1}$ and $CR^{1/2}$. The sum over $j$ is
at most $CR^{-1}\cdot R^{1/2}$.

The form of $A_1Q_\alpha(R,\tau)A_2$ is (13) with $A_1^\dagger B$ and $A_2A$. $\square$

**Corollary 1.** *Let $e=0$, $A,B\in\mathcal P_{\rm loc}$ and let $\tau,\tau'>0$ be fixed. For
$R,R'\ge R_0$ let $R_<$ and $R_>$ be the smaller and the larger one. Then*
$$
   \boxed{\ \Big|\big\langle B\Omega,\{Q_\alpha(R,\tau),Q_\beta(R',\tau')^*\}A\Omega\big\rangle-a\,\big\langle B\Omega,(H+\mathbf P\cdot\sigma)_{\alpha\beta}A\Omega\big\rangle\Big|
          \le C\big(R_<^{-\frac12}+R_<^{\frac32}R_>^{-\frac12}\big)\ } .                                        \tag{14}
$$
*So the anticommutator of the localized charges converges if one radius grows faster than the cube
of the other, and in both iterated limits. For $R=R'$ and $\tau=\tau'$ outside the discrete set of
Proposition 1 of the note on the limit of the charges this is false: for $A=B=1$ and some
$\alpha=\beta$ the left side is unbounded.*

*Proof.* Let $R\le R'$. The other case is the same. We may assume that $B^\dagger A$ is even. The
first product is $\langle Q_\alpha(R,\tau)^*B\Omega,\,Q_\beta(R',\tau')^*A\Omega\rangle$. By (15)
for the adjoint
$$
      Q_\beta(R',\tau')^*A\Omega=Q_\beta^*A\Omega+(-1)^{|A|}A\,Q_\beta(R',\tau')^*\Omega .
$$
By Theorem 2 of the note on the limit of the charges $Q_\beta^*A\Omega=[Q_\beta^*,A\}\Omega$ is in
$\mathcal P_{\rm loc}\Omega$. So its product with $Q_\alpha(R,\tau)^*B\Omega$ is
$\langle Q_\alpha^*B\Omega,Q_\beta^*A\Omega\rangle+O(R^{-1/2})$, by (13). What remains is
$\pm\langle C\Omega,Q_\beta(R',\tau')^*\Omega\rangle$ with $C=A^\dagger Q_\alpha(R,\tau)^*B$. This
$C$ is odd and local, in a double cone of radius at most $C_1R$. By (15) and the energy bounds
$\|C\Omega\|$ and $\|C^\dagger\Omega\|$ are at most
$C_1(1+\sup\|(1+H)^kQ_\alpha(R,\tau)^{(*)}\Omega\|)\le C_2R^{1/2}$, by (13) of that note with the
weight $(1+E)^{2k}$, which $\widehat\eta$ pays for fixed $\tau$. So $M_C\le CR^{3/2}$, and the sum
over the shells of radius $1/R'$ gives $CR^{3/2}R'^{-1/2}$. The second product is
$\langle Q_\beta(R',\tau')B\Omega,Q_\alpha(R,\tau)A\Omega\rangle$, and the argument is the same.
The sum of the limits is $\langle B\Omega,\{Q_\alpha,Q_\beta^*\}A\Omega\rangle$, and (30) of the
cone note gives (14).

For $R=R'$, $\tau=\tau'$, $\alpha=\beta$ and $A=B=1$ the left matrix element is
$\|Q_\alpha(R,\tau)\Omega\|^2+\|Q_\alpha(R,\tau)^*\Omega\|^2$. Its sum over $\alpha$ grows like
$R$ by Proposition 1 there, while the limit in (14) is zero. $\square$

By (15) the only obstruction to a limit in norm is the vector $Q_\alpha(R,\tau)\Omega$. For fixed
$\tau$ outside the discrete set its norm grows like $R^{1/2}$. If the odd states of
$\mathcal H_{\mathfrak M}$ have a gap, then with $\tau=R^\delta$, $0<\delta<1$, it tends to zero,
also with powers of $H$, and $Q_\alpha(R,\tau)A\Omega\to Q_\alpha A\Omega$ in norm. We do not know
a gap.

## 6. The parts with one vacuum

**Theorem 4.** *Let $e=0$ and let $\omega_\infty=\int\omega_\lambda\,d\mu(\lambda)$ be the
decomposition of the sector note. For almost every $\lambda$ Theorems 1–3 hold on
$\mathcal H_{\mathfrak M,\lambda}$, and there the vacuum $\Omega_\lambda$ is unique. So*

* *(a) all axioms of Wightman hold for the fields of $\mathfrak M$ in $\omega_\lambda$;*
* *(b) for each $\xi\ne0$ in $\mathbb R^4$ the operators $U(s\xi)$ tend weakly to the projection
  on $\Omega_\lambda$ as $s\to\infty$, so
  $\langle\Omega_\lambda,A\,U(s\xi)\,B\,\Omega_\lambda\rangle\to\langle\Omega_\lambda,A\Omega_\lambda\rangle\langle\Omega_\lambda,B\Omega_\lambda\rangle$
  for $A,B\in\mathcal P_{\rm loc}$;*
* *(c) a bounded operator $T$ with
  $\langle A^\dagger\Psi',T\Psi\rangle=\langle\Psi',TA\Psi\rangle$ for all
  $A\in\mathcal P_{\rm loc}$, $\Psi,\Psi'\in\mathcal P_{\rm loc}\Omega_\lambda$ is a multiple of
  one.*

*Proof.* Theorems 2, 4 of the cone note, Theorems 2, 3 of the rotation note, Theorem 5 of the
energy note and Theorem 3 of the note on the limit of the charges give the hypotheses of the
proofs above for $\omega_\lambda$, with smeared words. In Lemma 1 use smeared words whose factors
have disjoint supports in time. Sums of these are dense: cut the profiles of a smeared word $W$ by
a smooth partition of unity into pieces of size $\varepsilon$ and leave out the products in which
two pieces overlap in time. Let $W_\varepsilon$ be the sum of what is left out. The correlations
of $\omega_\infty$ are bounded on the supports of $(\Theta W)W$. So
$\int\|[W_\varepsilon]\|_\lambda^2\,d\mu(\lambda)=\omega_\infty((\Theta W_\varepsilon)W_\varepsilon)\to0$,
and for a sequence of $\varepsilon$ and almost every $\lambda$ the norms tend to zero. A countable
set of words $W$ is enough. The functions at points in the proof of Theorem 1 are the densities of
$\omega_\lambda$ on smeared words. They are the analytic functions (4) where the times are
different, and by the invariance under $\operatorname{Spin}(4)$ they are smooth at all
configurations of different points, since these have different times in some direction. The vacuum
is unique by Theorem 4 of the cone note.

(b) We do not know a gap, so we give the proof. Let $\mathsf E$ be the spectral measure of
$(H,\mathbf P)$ on the complement of $\Omega_\lambda$. It has no atom at zero, since
$\Omega_\lambda$ is the only invariant vector. For $f\in C_c^\infty(SL(2,\mathbb C))$ and
$\Psi\perp\Omega_\lambda$ let $\Psi_f=\int f(\Lambda)U(\Lambda)\Psi\,d\Lambda$. These vectors are
dense in the complement. Let $N\subset\mathbb R$ have measure zero and $S=\{p:p\cdot\xi\in N\}$.
Since $U(\Lambda)^{-1}\mathsf E(S)U(\Lambda)=\mathsf E(\Lambda^{-1}S)$,
$$
   \|\mathsf E(S)\Psi_f\|^2\le C_f\int_{\operatorname{supp}f}\|\mathsf E(\Lambda^{-1}S)\Psi\|^2\,d\Lambda
        =C_f\int d\|\mathsf E(p)\Psi\|^2\ \big|\{\Lambda\in\operatorname{supp}f:\ (\Lambda p)\cdot\xi\in N\}\big| .                                   \tag{16}
$$
For $p\ne0$ the orbit of $p$ does not lie in a hyperplane, because the differences of its points
span an invariant subspace of $\mathbb R^4$, and this is not zero. So
$\Lambda\mapsto(\Lambda p)\cdot\xi$ is real analytic and not constant, and the set in (16) has
measure zero. Hence for each $\Phi$ the measure $\langle\Phi,\mathsf E(\cdot)\Psi_f\rangle$ has an
absolutely continuous image under $p\mapsto p\cdot\xi$, and $\langle\Phi,U(s\xi)\Psi_f\rangle\to0$
by the lemma of Riemann and Lebesgue.

(c) For $A\in\mathcal P_{\rm loc}$ also $A(\xi)=U(\xi)AU(\xi)^{-1}$ is in $\mathcal P_{\rm loc}$. So
$$
        \langle U(\xi)A^\dagger\Omega_\lambda,\,T\Omega_\lambda\rangle=\langle T^*\Omega_\lambda,\,U(\xi)A\,\Omega_\lambda\rangle .                                                                                   \tag{17}
$$
In $\xi$ the right side has its Fourier transform in the forward cone and the left side in the
backward cone. Both are bounded. So the function is constant, and by (b) it is
$\langle T^*\Omega_\lambda,\Omega_\lambda\rangle\langle\Omega_\lambda,A\Omega_\lambda\rangle$. The
left side for $\xi=0$ gives $T\Omega_\lambda=c\,\Omega_\lambda$ with
$c=\langle\Omega_\lambda,T\Omega_\lambda\rangle$, since the $A^\dagger\Omega_\lambda$ are dense.
Then
$\langle\Psi',TA\Omega_\lambda\rangle=\langle A^\dagger\Psi',T\Omega_\lambda\rangle=c\,\langle\Psi',A\Omega_\lambda\rangle$.
$\square$

## 7. What this gives and what it does not

* **D08.** $\mathcal H_{\mathfrak M}$ has a cyclic invariant vector for the local fields of
  $\mathfrak M$, and a unitary representation of the universal cover of the Poincaré group with
  the spectrum in the forward cone. The fields are covariant.
* **D09.** The fields of $\mathfrak M$, also $F,\bar F,\Theta$, are closable operator-valued
  distributions with energy bounds on one dense invariant domain, and they commute or anticommute
  at spacelike distance.
* **D12.** For almost every $\lambda$ the algebra of the local fields of $\mathfrak M$ has an
  irreducible vacuum representation with positive energy, a unique vacuum and the cluster property
  in every direction of space-time.
* **F02, F03.** The localized charges converge as matrix elements on
  $\mathcal D_0\times\mathcal D_0$, by the note on their limit, and here on
  $\mathcal P_{\rm loc}\Omega\times\mathcal P_{\rm loc}\Omega$, for each $\tau$ and uniformly for
  $\tau_0\le\tau\le cR$, where $c$ depends on the two vectors. Pairs with one vector in each space
  are not treated.
* **F05.** In matrix elements between local vectors the limit of one localized charge is exchanged
  with products of local fields on both sides. For two localized charges this holds if one radius
  grows faster than the cube of the other, by (14). It is false for equal radii.
* **F06.** The graded commutator (5) of a localized charge with a local field is the variation in
  the table, exactly at finite $R$.
* **F08.** The anticommutator of the global charges is the limit (14) of localized ones, with the
  same restriction on the radii.

It does not give the following.

* **$e=0$** for every coupling, and the review of the note on the limit of the charges.
* **The other fields.** All statements are on $\mathfrak M$ and on $\mathcal H_{\mathfrak M}$.
  $\mathfrak M$ is not the algebra of all renormalized local fields. The second current of
  dimension $\frac72$ and the fields of dimension four outside $\mathfrak M$ are not treated,
  because rotation invariance is not known for them.
* **Convergence in norm** of the localized charges. For fixed $\tau$ it fails outside a discrete
  set. Convergence on all of $\mathcal D_\infty$ fails too, by Corollary 1 of the note on the
  limit of the charges.
* Essential self-adjointness, or a net of bounded operators.
* A mass gap, the number of vacua, or a rule that selects one $\lambda$.

For the gates see [D08](../../milestones/catalog.md#d08), [D09](../../milestones/catalog.md#d09),
[D12](../../milestones/catalog.md#d12), [F02](../../milestones/catalog.md#f02),
[F03](../../milestones/catalog.md#f03), [F05](../../milestones/catalog.md#f05),
[F06](../../milestones/catalog.md#f06) and [F08](../../milestones/catalog.md#f08). **No grade is
proposed here.**

## 8. Finite check

    python3 -I -B -W error check_overlap_locality_dec26.py

The [checker](check_overlap_locality_dec26.py) tests the finite statements.

* For the free spinor field, with mass zero and with a mass, smeared with a complex function of
  compact support, so that $C$ and $C^\dagger$ differ: the two functions in (9) agree at real
  points with $|\mathbf y|>|t|+\varrho$ and differ at timelike points. (10), the bound (11) for
  the Fourier coefficients on circles, the signs on the time axis, and the sums over odd and even
  $n$ in the proof of Lemma 2. At mass zero the coefficient $n$ decreases like $r^{-|n|-2}$, the
  correlation on the time axis like $r^{-3}$, and the even part in space like $r^{-4}$. These are
  better than the bounds.
* The step in the proof of locality: for random points of the set (4a) the boosts with the
  parameter $\pm\mathrm i\varepsilon$ lead into the two tubes.
* Theorem 2 for the charge of a free massless scalar field, by the formula of Kirchhoff. The
  commutator of the localized charge at the time $t$ with the field at $\mathbf y$ is the field,
  exactly for $|t|<R-|\mathbf y|$, and not for larger $|t|$.
* The Euclidean rotations as elements of the complex Lorentz group, and that a rotation brings a
  configuration in the order given by $u\cdot x_j$ into the tube.
* The part $m=0$ of $Q_\alpha(R,\tau)\Omega$ by integration over momenta, for four radii between
  $10$ and $10^4$: the bound (8) with the radius of the charge itself, the sum over the shells,
  the power $R^{-1/2}$ for a vector with the largest weight that (8) allows, the growth of the
  norm, and the last term of (14) for two radii, which is reached for equal ones.
* The rule of Leibniz, (7), (15) and the two products in (14) in a finite model with fermions.
  There the localized charge has a part far away, which commutes or anticommutes with the local
  operators and does not annihilate the vacuum. In (14) it drops out if the two parts are
  different, and not if they are the same.
* That the orbit of a momentum under boosts spans $\mathbb R^4$, and the decrease of one matrix
  element along directions in time, space and light.

It does not test a limit, an estimate of the packets, or an interacting correlation function.

## 9. Review

A separate agent of the same model family as the author read the note with the task of breaking
it. This is an AI review inside one model family. It is not independent and supports no grade.

It derived the steps of §§1–6 again by hand, and it followed the citations of the four notes used.
With its own code it computed the commutator of Theorem 2 for a massive free field, the weights in
Lemma 2 for free and generalized free spinors with masses that accumulate at zero, and the matrix
elements in (14) for one mass. It found no error that blocks a theorem. It found two proofs that
relied on a theorem of the literature where the hypotheses were not checked, and one missing
restriction.

* The proof of locality used the theorem of Jost on the union of the permuted tubes. It is
  replaced by the argument with (4a).
* The cluster property was cited from the literature, where the usual proof needs a gap. It is
  replaced by the argument with (16).
* The limit in (14) is false for equal radii. This is now stated, and Corollary 1 gives a rate for
  different radii.

Further repairs after its report: the unitarity and the domain in Theorem 1 (b), the second line
of (5), fields of dimension four in (1), the constant in Lemma 2, the proof of (17), points and
smeared words in Theorem 4, and the restriction to $\tau$ outside a discrete set. Tests in the
checker that could not fail were replaced. These repairs were not read again. In particular
Corollary 1, (4a) and (16) are new. It did not check the proofs of the notes cited, the packets,
or the original texts of the theorems cited.

A reading by another model family is needed. It should start with the proof of Theorem 1 (c), with
(9)–(12), and with Corollary 1.
