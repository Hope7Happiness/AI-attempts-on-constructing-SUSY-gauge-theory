# The stress tensor and the generators of the Poincaré group

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E14.2, F01, F02, F07, F08, F09 and F10.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 26 December 2026 UTC.
Input main **2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250** and
[the note on charges that converge in the norm](overlap_norm_charges_dec26.md),
blob **1e98715c10fbfb5ad50f63ccba0405e9e37b9994**. Use
[the algebra note](overlap_supercharge_algebra_dec25.md),
blob **5d6e73239bb2937d3225e85794f27910c7446791**,
[the cone note](overlap_forward_cone_dec26.md),
blob **d62c681a43badce702f3eccd0bf1cf00f0b3b70a**,
[the rotation note](overlap_rotations_dec26.md),
blob **85f13a2f3805d247d5966581607b14f31523f1a6**,
[the note on the limit of the charges](overlap_charge_limits_dec26.md),
blob **1674ccac109997ba31e4f3eac881633488875086**,
[the locality note](overlap_locality_dec26.md),
blob **82b280a78353f3609c0a2977cbd866b9208d911b**, and
[the products note](overlap_composite_products_dec25.md),
blob **cbd49ed9fdf7295ae6f73b539d1163f0c75be4c6**. For $e=0$ see
[the vacuum energy note](overlap_vacuum_energy_zero_dec26.md),
blob **d87fb1310b7d3b671f2ba9de82f79f0a4be96c0a**.

The algebra note constructs a symmetric conserved field $\Theta_{\mu\nu}$ of dimension four as the local contact of the supercharge with the supercurrent, normalized by its flux. [The note on coinciding points](overlap_coinciding_ward_dec25.md), blob **f8ccf51ae90be2654efbbb4f0c8cd2cd20f25d74**, has its Ward identities with the contact terms, for the collisions treated there. The operators $H,\mathbf P$ and the generators of the Lorentz group were obtained in another way, from the translations and rotations of the functional. We show that they are the integrals of $\Theta$, as operators on one dense domain.

> **Let $e=0$, that is, let the tensor in $\{\bar Q,J\}$ have the vacuum expectation value zero. Let $T^{\mu\nu}$ be $\Theta$ at real time, and $\eta\in C_c^\infty(\mathbb R)$ a fixed real function with $\int\eta=1$. There are explicit real cutoffs $\chi^{(N)}\in C_c^\infty(\mathbb R^3)$, equal to one for $|\mathbf x|\le2^{N+1}$ and zero for $|\mathbf x|\ge c_\chi4^N$, such that the symmetric local operators $H_N=\int\eta(t)\chi^{(N)}(\mathbf x)\,T^{00}(t,\mathbf x)\,dt\,d\mathbf x$ satisfy**
> $$\big\|(1+H)^k\,(H_N-H)\,A\Omega\big\|\le C\,N^{-1/2}\qquad(N\ge N_0)$$
> **for each local vector $A\Omega$ and each $k$, with $C,N_0$ that depend on $A$ and $k$. A combination of the components $T^{00},T^{0k},T^{kk}$ with real test functions converges to $P_k$ in the same way. With profiles in time that are complex and depend on the radius, the integrals of the densities converge to all ten generators of the Poincaré group. The tensor in $\{\bar Q,J\}$ is this same tensor up to an improvement that does not contribute. So the energy that is fixed by supersymmetry, the integral of the stress tensor, and the generator of the translations agree, without a constant that is chosen.**

The rate is that of the inverse square root of the logarithm of the radius.

For the supercharges a function of time that does not depend on the cutoff is not enough, except for a discrete set of widths: the vacuum fluctuation of the charge grows like $R^{1/2}$, by the note on the limit of the charges. The energy is better. The fluctuation of $\int\chi(\mathbf x/R)T^{00}$ stays bounded, and it is of the order $R^{-1/2}$ if there are no light states. In the worst case, a massless scalar state that couples to $T$, it is the same at each scale $R$, and the fluctuations at different scales are almost orthogonal. So a mean over scales removes it.

The result is conditional on the packets cited and on their November inputs. Spin is antiperiodic on all four axes. $e=0$ is a hypothesis of all statements on operators. By Theorem 1 of the vacuum energy note it holds for almost every coupling in an interval, along a sequence of periods that depends on the coupling. The rotation, locality and charge limit notes and the note on charges that converge in the norm were accepted by another model family, with supplements. No grade is changed here.

## 1. The tensor

**The class.** We use the notation of the algebra note.
$\Theta_{\mu\nu}\in\mathcal V_0/\mathcal N$ has mean zero, and $\mathcal C^1,\mathcal C^3$ are the
improvements (5) there, made of derivatives of $R_\mu$. The normalization is that of the flux: if
$f\in C_c^\infty$ is one near the points of a word $E$ of $\mathfrak M$, then
$\omega_\infty(\Theta_{\mu\nu}(\partial_\mu f)EW)=\omega_\infty((\partial_\nu E)W)$ for $W$ at a
distance.

**Lemma 1.** *(a) Let $S_{\mu\nu}\in\mathcal V_0/\mathcal N$ be conserved,
$\partial_\mu S_{\mu\nu}=0$, with the flux $\partial_\nu$ on $\varphi$ and $\Lambda$, and let it
transform as a tensor under the proper signed permutations of the axes. Then there are numbers
$y_1,y_3$ with*
$$
             S=\Theta+y_1\,\mathcal C^1+y_3\,\mathcal C^3 .                                                                          \tag{1}
$$
*If $S$ is symmetric, then $S=\Theta$.*

*(b) The reflection $\Theta_4$ at $x_4=0$ maps $\Theta_{\mu\nu}$ to
$\epsilon_\mu\epsilon_\nu\Theta_{\mu\nu}$ at the reflected point, with $\epsilon_4=-1$ and
$\epsilon_k=1$.*

*Proof.* (a) is Step 2 of the proof of Theorem 2 of the algebra note. The antisymmetric part of a
conserved covariant tensor in $\mathcal V_0/\mathcal N$ is that of a unique combination
$y_1\mathcal C^1+y_3\mathcal C^3$, by (9) there. The rest $S'$ is symmetric, conserved and
covariant, and $\mathcal C^1,\mathcal C^3$ have the flux zero. So $S'-\Theta$ is symmetric,
conserved and covariant, with flux zero on $\varphi$ and $\Lambda$. If it were not zero, a free
limit would be $x\Theta^F+y\Theta^X\ne0$ with flux zero on the free limits of $\varphi$ and
$\Lambda$, and this gives $y=0$ and $x=0$. If $S$ is symmetric, then
$y_1\mathcal C^1+y_3\mathcal C^3$ is symmetric. Its antisymmetric part determines $y_1,y_3$, so
they are zero.

(b) The reflection maps $\mathcal V$ to itself by Theorem 5 of the products note. It is antilinear
and reverses the order of the factors, and $\omega_\infty(\Theta_4W)=\overline{\omega_\infty(W)}$
by (18) there. That is for the planes of the grid, and the invariance under translations gives it
for $x_4=0$. Define $S_{\mu\nu}$ by
$\Theta_4(\Theta_{\mu\nu}(x))=\epsilon_\mu\epsilon_\nu S_{\mu\nu}(\theta x)$. Then $S$ is
symmetric and conserved. It is covariant, because $\theta g\theta$ is a proper signed permutation
if $g$ is one. Apply the reflection to the definition of the flux, with $f'=f\circ\theta$ and
$(\partial_\mu f)\circ\theta=\epsilon_\mu\partial_\mu f'$. This gives
$\epsilon_\nu S_{\mu\nu}(\partial_\mu f')$ around $\Theta_4E$ on one side, and
$\Theta_4(\partial_\nu E)=\epsilon_\nu\partial_\nu(\Theta_4E)$ on the other. So the flux of $S$ is
$\partial_\nu$ on all words, and (a) applies. $\square$

So a covariant conserved tensor of dimension four that generates the translations is unique up to
the improvements, and the symmetric one is unique. **Covariance is needed for (1).** For example
$\Theta_{\mu\nu}+\delta_{\nu1}(\delta_{\mu1}\partial_2-\delta_{\mu2}\partial_1)R_3$ is conserved
and has the same flux, and it is not of the form (1). In the free theory there are symmetric
conserved tensors that are not covariant,
$A_{\mu\rho}\partial_\rho R_\nu+A_{\nu\rho}\partial_\rho R_\mu$ with a constant antisymmetric $A$.
The proof in the algebra note does not mention this hypothesis. The tensors there satisfy it, so
its result is not affected.

A term $(\partial_\mu\partial_\nu-\delta_{\mu\nu}\partial^2)O$ would need a gauge invariant scalar
$O$ of dimension two, and there is none.

**Real time.** Let $e=0$. By Theorem 2 of the note on the limit of the charges the fields of
$\mathfrak M$ at real time are operators on $\mathcal D_\infty\subset\mathcal H_{\mathfrak M}$
with energy bounds, and $x_4=-\mathrm it$, $\partial_4=\mathrm i\partial_t$. Put
$$
      T^{00}=-\Theta_{44},\qquad T^{0k}=T^{k0}=\mathrm i\,\Theta_{4k},\qquad T^{jk}=\Theta_{jk} .                                                       \tag{2}
$$
Then $\partial_tT^{0\nu}+\partial_jT^{j\nu}=0$. By Lemma 1 (b) and Theorem 2 (a) of the note on
the limit of the charges $T^{\mu\nu}(h)^*\supset T^{\mu\nu}(\bar h)$. So $T^{\mu\nu}(h)$ is
symmetric for real $h$, and $\langle\Omega,T^{\mu\nu}(h)\Omega\rangle=0$.

**The generators.** For $\xi$ in the ten-dimensional space of Killing fields of $\mathbb R^4$ let
$$
                 M^\xi_\mu=\sum_\nu\xi_\nu\,\Theta_{\mu\nu} .                                                                                                 \tag{3}
$$
For $\xi=e_\nu$ this is $\Theta_{\mu\nu}$. For the rotation in the plane $(\rho\sigma)$, with
$\xi_\sigma=x_\rho$ and $\xi_\rho=-x_\sigma$, it is $M_{\mu;\rho\sigma}$ of Theorem 5 of the
algebra note. By this theorem and by Corollary 1 there the flux of $M^\xi$ on a word is the
derivation $\mathsf L_\xi$ with
$$
                \mathsf L_{e_\nu}O=\partial_\nu O,\qquad\mathsf L_{\rho\sigma}O=(x_\rho\partial_\sigma-x_\sigma\partial_\rho)O+\Sigma_{\rho\sigma}O .                                                \tag{4}
$$
On vectors these derivations are given by the operators $G^\xi$,
$$
       [\mathsf L_\xi E]=G^\xi[E]:\qquad G^{e_4}=-H,\quad G^{e_k}=-\mathrm iP_k,\quad G^{(4k)}=-K_k,\quad G^{(jk)}=-\mathrm iJ_{jk}.                                                            \tag{5}
$$
The first two are (5) of the cone note. $K_k$ is the self-adjoint generator of the boosts in (26)
of the rotation note, and $J_{jk}$ is the generator of the rotations of space,
$e^{-\mathrm i\phi J_{jk}}[E]=[R_\phi^{(jk)}E]$. In real time $M^\xi_4$ is
$$
       -T^{00},\qquad-\mathrm iT^{0k},\qquad x_kT^{00}-tT^{0k}\ \ (\text{for }(4k)),\qquad-\mathrm i\,(x_jT^{0k}-x_kT^{0j})\ \ (\text{for }(jk)) .                                                                    \tag{6}
$$
So one expects $H=\int T^{00}$, $P_k=\int T^{0k}$, $J_{jk}=\int(x_jT^{0k}-x_kT^{0j})$ and
$K_k=-\int(x_kT^{00}-tT^{0k})$.

## 2. The action on local fields

$\mathcal P(B)$, $\mathcal P_{\rm loc}$ and $\mathcal D_{\rm loc}=\mathcal P_{\rm loc}\Omega$ are
as in the locality note and in §1 of the note on charges that converge in the norm. (4) defines a
derivation $\delta_\xi$ of $\mathcal P_{\rm loc}$ into itself by
$\delta_\xi(O(h))=(\mathsf L_\xi O)(h)$, with $x_4=-\mathrm it$ and
$\partial_4=\mathrm i\partial_t$. It is well defined on the operators. By (7) for $AB$ and the
rule of Leibniz, $\delta_\xi(A)B\Omega=[G^\xi,A]B\Omega$, and the right side depends only on the
operator $A$. It does not enlarge supports.

**Lemma 2.** *Let $e=0$. $\mathcal D_{\rm loc}$ is contained in the domain of each $G^\xi$, it is
invariant under $G^\xi$ and under the representation $U$ of the Poincaré group, and it is a core
for $H$, $P_k$, $J_{jk}$, $K_k$. For $A\in\mathcal P_{\rm loc}$*
$$
                                        G^\xi A\,\Omega=\delta_\xi(A)\,\Omega .                                                                                      \tag{7}
$$
*Proof.* By (2) of the locality note $U(g)O_1(h_1)\cdots O_n(h_n)\Omega$ is the vector with
$(D(g)^{-1}O_i)(h_i\circ g^{-1})$ in place of $O_i(h_i)$. The functions $h_i\circ g^{-1}$ depend
smoothly on $g$ in $C_c^\infty$, so by the energy bounds the vector depends smoothly on $g$ in the
norm. So $\mathcal D_{\rm loc}$ is invariant under $U$ and is contained in the domain of the
generators of all one-parameter groups. A dense invariant domain of this kind is a core. The
derivative is a derivation of first order with coefficients that are linear in $x$. It is (4): for
the vectors $O_1(z_1)\cdots O_n(z_n)\Omega$ at Euclidean points this is (5), both sides are
analytic in $z$, and the vectors in $\mathcal D_{\rm loc}$ are integrals over their boundary
values, as in the proof of Theorem 1 of the locality note. $\square$

**Theorem 1.** *Let $e=0$, $\eta\in C_c^\infty(\mathbb R)$ with $\int\eta=1$ and support in
$[-\tau,\tau]$, and $\chi\in C_c^\infty(\mathbb R^3)$ with $\chi=1$ for $|\mathbf x|\le r$. If
$A\in\mathcal P(B)$ with $B\subset\{|t|+|\mathbf x|<\varrho\}$ and $r>2\varrho+\tau$, then on
$\mathcal D_\infty$ for each Killing field*
$$
                \boxed{\ \big[M^\xi_4(\eta\otimes\chi),\,A\big]=\delta_\xi(A)\ } .                                                                                             \tag{8}
$$
*In particular $[T^{00}(\eta\otimes\chi),A]=[H,A]$ and $[T^{0k}(\eta\otimes\chi),A]=[P_k,A]$. The
fields $\mathcal C^1_{4\nu}(\eta\otimes\chi)$ and $\mathcal C^3_{4\nu}(\eta\otimes\chi)$ commute
with $A$.*

*Proof.* For $A=O(h)$ this is the proof of Theorem 2 of the locality note with $M^\xi$ in place of
the current $J$. That proof uses four things. (i) Conservation at separated points, here
$\partial_\mu M^\xi_\mu=0$ by the symmetry of $\Theta$, so that
$\partial_{\sigma}M^\xi_4(\sigma,\chi)=\sum_kM^\xi_k(\sigma,\partial_k\chi)$. The coefficients
$\xi_\nu$ are polynomials, also at complex $\sigma$. (ii) That $\partial_k\chi$ has its support in
$|\mathbf x|\ge r$, and locality (3) there. (iii) Energy bounds. (iv) That the flux of $M^\xi$
around $O$ is $\mathsf L_\xi O$, in the functional $\omega_\infty$. This is (4). No number is left
out, since $\Theta$ has mean zero and by the remark after Theorem 5 of the algebra note. The rule
of Leibniz gives (8) for products. By (5) $\mathcal C^1_{44}=-\sum_k\partial_kR_k$,
$\mathcal C^1_{4k}=\partial_kR_4$, and $\mathcal C^3_{4\nu}$ contains derivatives in space only.
So these fields, smeared with $\eta\otimes\chi$, are fields $R_\mu$ smeared with
$\eta\otimes\partial_k\chi$, and they commute with $A$ by locality. $\square$

There is a second proof for the translations that shows where the tensor comes from. By (14) of
the note on the limit of the charges and (17) of the algebra note, on $\mathcal D_\infty$
$$
   \{\overline Q_{\dot\alpha},J_{\mu\alpha}(h)\}=a\sum_\nu t^\nu_{\alpha\dot\alpha}\,\big(\Theta+\tfrac12\mathcal C^1+\tfrac\varsigma4\mathcal C^3\big)_{\mu\nu}(h) .                                                              \tag{9}
$$
Let $X=J_{4\alpha}(\eta\otimes\chi)$. By Theorem 2 of the locality note $X$ acts on $A$ and on
$[\overline Q_{\dot\alpha},A\}\in\mathcal P(B)$ by the graded commutator as $Q_\alpha$ does. So by
the graded identity of Jacobi $\{\overline Q_{\dot\alpha},X\}$ acts on $A$ as
$\{\overline Q_{\dot\alpha},Q_\alpha\}$, and this is
$a\sum_\nu t^\nu_{\alpha\dot\alpha}\delta_{e_\nu}$.

As for the supercharges, (8) and $G^\xi\Omega=0$ give for $A\in\mathcal P(B)$
$$
     M^\xi_4(\eta\otimes\chi)\,A\Omega=G^\xi A\Omega+A\;M_4^\xi(\eta\otimes\chi)\,\Omega .                                                                                    \tag{10}
$$
Everything depends on the last vector.

## 3. The vacuum vector

For $h\in\mathcal S(\mathbb R^4)$ let
$\widehat h(E,\mathbf p)=\int h(t,\mathbf x)e^{\mathrm iEt-\mathrm i\mathbf p\cdot\mathbf x}dt\,d\mathbf x$.

**Lemma 3.** *Let $e=0$. There is a positive measure $\nu\neq0$ on $[0,\infty)$ with
$\nu([0,m])\le C(1+m)^q$ such that with $E=(m^2+\mathbf p^2)^{1/2}$*
$$
  \boxed{\ \big\|(1+H)^kT^{00}(h)\Omega\big\|^2=\int d\nu(m)\int\frac{d\mathbf p}E\ \mathbf p^4\,(1+E)^{2k}\,|\widehat h(E,\mathbf p)|^2\ } ,                                                          \tag{11}
$$
*and for all components*
$$
   \big\|(1+H)^kT^{\mu\nu}(h)\Omega\big\|^2\le C\int d\nu(m)\int\frac{d\mathbf p}E\ E^4\,(1+E)^{2k}\,|\widehat h(E,\mathbf p)|^2 .                                                                         \tag{12}
$$
*For $\mathcal C^1_{4\nu}$ and $\mathcal C^3_{4\nu}$ (12) holds with another measure of this kind.*

*Proof.* This is a consequence of the proof of Lemma 3 of the rotation note. The measure of the
two-point function of $\Theta$ has no part at zero momentum. For $m>0$ it is
$d\sigma(m^2)\frac{d\mathbf p}EM(p)$, where $M(p)$ is $\sigma_2\mathsf P_2+\sigma_0\mathsf P_0$ in
the rest frame, on the traceless part and on the trace of the spatial tensors. The components with
an index four vanish at rest by conservation. The index four at the momentum $\mathbf p$ is read
in the rest frame by a vector of length $|\mathbf p|/m$, and an index $k$ by a vector of length at
most $E/m$. So
$$
    M_{44,44}(p)=\big(\tfrac23\sigma_2+\tfrac13\sigma_0\big)\,\frac{\mathbf p^4}{m^4},\qquad M_{\mu\nu,\mu\nu}(p)\le(\sigma_2+\sigma_0)\,\frac{E^4}{m^4} .                                                          \tag{13}
$$
For $m=0$ the tensor is $k_\mu k_\nu\pi(p)$ with $\|\pi(p)\|^2$ constant. Let $c_0$ be this
constant, and
$$
                 \nu=c_0\,\delta_0+\frac{2\sigma_2+\sigma_0}{3m^4}\,d\sigma(m^2) .                                                                                          \tag{14}
$$
It is finite near zero by (15) there. This gives (11) and (12), and the bound on $\nu([0,m])$
follows from the energy bounds for $T^{00}$ as (5) of the note on charges that converge in the
norm. The trace $\Theta_{\mu\mu}$ is not zero, by the end of §8 of the algebra note, and
$k_\mu k_\mu=0$. A local field that annihilates $\Omega$ is zero, by locality and the theorem of
Reeh and Schlieder. So $\sigma_0\neq0$ on a set of positive measure, and $\nu\ne0$. For the vector
field $R$ at rest the parts are one vector and one scalar without a mixed term. At the momentum
$\mathbf p$ all components are at most $CE^2m^{-2}$ times their weights, and the sum of the
weights times $m^{-2}$ is finite near zero, as in (15) of the rotation note. For $m=0$ $R_\mu$ is
a multiple of $k_\mu$. The derivatives in space in $\mathcal C_{4\nu}$ give another factor
$|\mathbf p|^2\le E^2$ and remove a part at zero momentum. $\square$

The factor $\mathbf p^4$ in (11) is the point. The energy density of the vacuum fluctuates less at
long wavelength than the charge density of the supercurrent, where the factor is $\mathbf p^2$.

## 4. The Hamiltonian with a fixed real smearing in time

Let $\chi\in C_c^\infty(\mathbb R^3)$ be real with $0\le\chi\le1$, $\chi=1$ for $|\mathbf x|\le1$
and $\chi=0$ for $|\mathbf x|\ge c_\chi$. Put $\chi_R(\mathbf x)=\chi(\mathbf x/R)$ and
$$
             \chi^{(N)}=\frac1N\sum_{j=N+1}^{2N}\chi_{2^j} .                                                                                                                                   \tag{15}
$$
This is one for $|\mathbf x|\le2^{N+1}$ and zero for $|\mathbf x|\ge c_\chi4^N$, and in between it
decreases like a logarithm.

**Theorem 2.** *Let $e=0$ and let $\eta\in C_c^\infty(\mathbb R)$ be fixed and real with
$\int\eta=1$.*

* *(a) $H_N=T^{00}(\eta\otimes\chi^{(N)})$ is symmetric on $\mathcal D_{\rm loc}$. For
  $A\in\mathcal P_{\rm loc}$ and each $k$ there are $C,N_0$ such that for $N\ge N_0$*
$$
                  \boxed{\ \big\|(1+H)^k\,(H_N-H)\,A\Omega\big\|\le C\,N^{-\frac12}\ } .                                                                                                                  \tag{16}
$$
* *(b) For one scale*
$$
     \lim_{R\to\infty}\big\|T^{00}(\eta\otimes\chi_R)\Omega\big\|^2=c_0\int|\mathbf k|^3\,|\widehat\chi(\mathbf k)|^2\,d\mathbf k .                                                                                      \tag{17}
$$
*The norms with the weight $(1+H)^k$ are bounded for $R\ge1$. So
$T^{00}(\eta\otimes\chi_R)\Psi\to H\Psi$ weakly for each $\Psi\in\mathcal D_{\rm loc}$, and in the
norm if and only if $c_0=0$. If $\nu$ has no mass in $[0,m_0)$ for some $m_0>0$, the error in the
norm is $O(R^{-1/2})$.*

* *(c) If $\eta$ and $\chi$ are also even, $H_N$ has self-adjoint extensions. For each choice
  $\widehat H_N$ of them*
$$
              e^{\mathrm is\widehat H_N}\to e^{\mathrm isH}\quad\text{strongly, for each }s\in\mathbb R .                                                                                        \tag{18}
$$

*Proof.* (a) By (10) and the energy bounds it is enough to bound $(1+H)^{k}H_N\Omega$ for each
$k$. In (11) $\widehat h=\widehat\eta(E)\,\widehat{\chi^{(N)}}(\mathbf p)$ and $E\ge|\mathbf p|$,
$E\ge m$. So
$$
   \big\|(1+H)^kH_N\Omega\big\|^2\le\Big(\int d\nu(m)\,\sup_{E\ge m}(1+E)^{2k}|\widehat\eta(E)|^2\Big)\int|\mathbf p|^3\,\big|\widehat{\chi^{(N)}}(\mathbf p)\big|^2d\mathbf p .                                                                \tag{19}
$$
The first factor is finite, since $\widehat\eta$ decreases rapidly and $\nu$ grows like a power.
In the second factor consider two scales $R=2^j\le R'=2^l$ and substitute
$\mathbf p=\mathbf k/R'$:
$$
   \int|\mathbf p|^3\,\widehat{\chi_R}\,\overline{\widehat{\chi_{R'}}}\,d\mathbf p=\Big(\frac R{R'}\Big)^3\int|\mathbf k|^3\,\widehat\chi\big(\tfrac R{R'}\mathbf k\big)\,\overline{\widehat\chi(\mathbf k)}\,d\mathbf k ,\qquad
         |\,\cdot\,|\le C_\chi\,8^{-|j-l|} .                                                                                                                       \tag{20}
$$
So the second factor in (19) is at most
$\frac{C_\chi}{N^2}\sum_{j,l}8^{-|j-l|}\le\frac{9C_\chi}{7N}$.

(b) With $\mathbf p=\mathbf k/R$ in (11)
$$
   \big\|T^{00}(\eta\otimes\chi_R)\Omega\big\|^2=\int d\mathbf k\ \mathbf k^4|\widehat\chi(\mathbf k)|^2\int d\nu(m)\,\frac{|\widehat\eta(E)|^2}{RE},\qquad RE=(R^2m^2+\mathbf k^2)^{\frac12} .                                                                                    \tag{21}
$$
For $m>0$ the integrand tends to zero, and it is dominated by
$|\mathbf k|^{-1}\sup_{E\ge m}|\widehat\eta(E)|^2$. The atom at $m=0$ gives (17). If $m\ge m_0$,
then $(RE)^{-1}\le(Rm_0)^{-1}$. With a weight $(1+E)^{2k}$ the same holds. The integral in (17) is
positive. For the weak limit let $\Phi\in\mathcal H_{\mathfrak M}$ and
$\Phi_R=(1+H)^kT^{00}(\eta\otimes\chi_R)\Omega$. The spectral measure of $\mathbf P$ in $\Phi_R$
is absolutely continuous, and its part in $|\mathbf p|\ge\delta$ tends to zero for each
$\delta>0$. So $\limsup|\langle\Phi,\Phi_R\rangle|\le C\,\|\mathbf 1(0<|\mathbf P|<\delta)\Phi\|$,
and this tends to zero with $\delta$. In (10) $A$ has a closable adjoint. So
$\langle\Phi,A\Phi_R\rangle\to0$ first for $\Phi\in\mathcal D_\infty$, and then for all $\Phi$,
since the $A\Phi_R$ are bounded.

(c) The fields of $\mathfrak M$ satisfy the axioms by Theorem 1 of the locality note. So the
theorem of Jost on the symmetry CPT applies. (Streater and Wightman, *PCT, Spin and Statistics,
and All That*, §4-3. The uniqueness of the vacuum is not used for it.) There is an antiunitary
operator $\mathsf J$ with $\mathsf J\Omega=\Omega$,
$\mathsf J\mathcal D_{\rm loc}=\mathcal D_{\rm loc}$ and, for the tensor of rank two,
$\mathsf J\,T^{\mu\nu}(h)\,\mathsf J^{-1}=T^{\mu\nu}(\bar h(-\,\cdot\,))$. So for real even $h$
$T^{00}(h)$ commutes with $\mathsf J$ on $\mathcal D_{\rm loc}$. $\mathsf J^2$ is $-1$ on the odd
vectors, so $\mathsf J$ is not a conjugation. But it is antiunitary and maps the kernel of
$H_N^*-\mathrm i$ onto that of $H_N^*+\mathrm i$. So the deficiency indices are equal, and there
are self-adjoint extensions. For $\Psi\in\mathcal D_{\rm loc}$ and $z\notin\mathbb R$
$$
     \big((\widehat H_N-z)^{-1}-(H-z)^{-1}\big)(H-z)\Psi=(\widehat H_N-z)^{-1}(H-H_N)\Psi\to0 .
$$
By Lemma 2 the vectors $(H-z)\Psi$ are dense. So the resolvents converge strongly, and this gives
(18). $\square$

So, for even $\eta$ and $\chi$, the time evolution is a strong limit of unitary groups whose
generators are self-adjoint extensions of local fields, with a real cutoff in space, a fixed real
smearing in time, and no assumption on the spectrum.

**Theorem 3.** *Let $e=0$. For $\beta\neq0$ let $g_k$ be the boost with
$U(g_k)^{-1}HU(g_k)=\cosh\beta\,H+\sinh\beta\,P_k$. Then*
$$
      P_{k,N}=\frac1{2\sinh\beta}\Big(U(g_k)^{-1}H_NU(g_k)-U(g_k)\,H_N\,U(g_k)^{-1}\Big)                                                                                                       \tag{22}
$$
*is a symmetric operator $\sum T^{\mu\nu}(h_{\mu\nu,N})$ with real test functions of compact
support, and (16) holds for $P_{k,N}-P_k$. If $\eta$ and $\chi$ are even, (18) holds for $P_k$
too.*

*Proof.* $\mathcal D_{\rm loc}$ is invariant under $U$, and
$\|(1+H)^kU(g)\Psi\|\le C_g\|(1+H)^k\Psi\|$ by the proof of Theorem 1 of the locality note. So
(16) gives $U(g)H_NU(g)^{-1}A\Omega\to U(g)HU(g)^{-1}A\Omega$ in these norms with the same rate.
$T^{\mu\nu}$ transforms as a tensor under $U$ by (2) of the locality note. $\mathsf J$ commutes
with the Lorentz group, and the new test functions are even if $\eta\otimes\chi^{(N)}$ is even.
$\square$

The density $T^{0k}$ in the original frame does not have this property. In the rest frame form of
(13)
$$
     \sum_kM_{4k,4k}(p)=\frac{\mathbf p^2}{m^2}\Big(\sigma_2+\frac{2\sigma_2+\sigma_0}3\,\frac{E^2}{m^2}\Big)\ \ge\ \frac{5\sigma_2+\sigma_0}3\,\frac{\mathbf p^2}{m^2} .                                                    \tag{23}
$$
So for one scale $\sum_k\|T^{0k}(\eta\otimes\chi_R)\Omega\|^2$ is $R$ times a number that tends to
$\int\mathbf k^2|\widehat\chi|^2d\mathbf k\int d\sigma\frac{5\sigma_2+\sigma_0}{3m^3}|\widehat\eta(m)|^2$.
Since $\sigma_0\ne0$, this is positive for each fixed $\eta$ except for a discrete set of widths,
as for the supercharges. The mean over scales does not help:
$\int\mathbf p^2|\widehat\chi|^2d\mathbf p=(2\pi)^3\int|\nabla\chi|^2$, and this is at least
$(2\pi)^34\pi r$ for each $\chi$ that is one for $|\mathbf x|\le r$, by the capacity of the ball.
For $\chi^{(N)}$ the part of this integral in $|\mathbf p|\ge\delta$ tends to zero for each
$\delta>0$, so (23) at small momentum decides, with the same exception for the widths of $\eta$.

## 5. All generators

For the momentum in one frame, for the rotations and for the boosts we use the complex profiles of
the note on charges that converge in the norm. Let $\eta_R$ be (6) there with $b=2p\log R$ and
$E_0=R^{-p}$. Its support is in $[-\tau,\tau]$, and $\int\eta_R=1$.

**Theorem 4.** *Let $e=0$ and $p\ge3$. For each Killing field $\xi$, $A\in\mathcal P_{\rm loc}$
and each $k$ there are $C,R_0$ such that for $R\ge R_0$*
$$
        \boxed{\ \big\|(1+H)^k\big(M^\xi_4(\eta_R\otimes\chi_R)-G^\xi\big)A\Omega\big\|\le C\,R^{2-p}\ } .                                                                                                         \tag{24}
$$
*The same holds for $J_{4\alpha}(\eta_R\otimes\chi_R)-Q_\alpha$ and
$\bar J_{4\dot\alpha}(\eta_R\otimes\chi_R)-\overline Q_{\dot\alpha}$, and
$\mathcal C^{1}_{4\nu}(\eta_R\otimes\chi_R)A\Omega$ and
$\mathcal C^3_{4\nu}(\eta_R\otimes\chi_R)A\Omega$ tend to zero in this way.*

*Proof.* By (10) and the energy bounds we need
$\|(1+H)^kM^\xi_4(\eta_R\otimes\chi_R)\Omega\|\le CR^{2-p}$. By (6) this is a sum of terms
$T^{0\nu}(h)\Omega$ with $h=(t^i\eta_R)\otimes(x_j^{i'}\chi_R)$, $i,i'\in\{0,1\}$, $i+i'\le1$.
Here
$$
        |\widehat h(E,\mathbf p)|=|\widehat\eta_R^{(i)}(E)|\ R^{3+i'}\,|\widehat{\chi'}(R\mathbf p)|,\qquad\chi'(\mathbf y)=y_j^{i'}\chi(\mathbf y) .                                                                                                 \tag{25}
$$
*The profile.* $\widehat\eta_R=\widehat g\,f$ with $f(E)=\cos\sqrt{ME-b^2}/\cosh b$, $M=b^2R^p$.
For $E\le E_0$ put $s=\sqrt{b^2-ME}\in[0,b]$. Then $|f|\le1$ and
$|f'|=\frac M2\,\frac{\sinh s}{s\cosh b}\le\frac M2$. For $E\ge E_0$ $|f|\le2e^{-b}$, and
$|f'|=\frac M2\,\big|\frac{\sin w}{w}\big|\frac1{\cosh b}\le Me^{-b}$ with $w=\sqrt{ME-b^2}$.
$\widehat g$ and $\widehat g'$ decrease faster than each power. So with $M\ge1$
$$
     |\widehat\eta_R^{(i)}(E)|\le C\,M^i\quad(E\le E_0),\qquad|\widehat\eta_R^{(i)}(E)|\le C_L\,M^ie^{-b}(1+E)^{-L}\quad(E\ge E_0) .                                                                                                          \tag{26}
$$
*The integral (12).* The part $E\ge E_0$ is at most
$CR^{6+2i'}M^{2i}e^{-2b}\int|\widehat{\chi'}(R\mathbf p)|^2d\mathbf p=CR^{3+2i'}M^{2i}R^{-4p}$. In
the part $E\le E_0$ one has $m\le E_0$ and $|\mathbf p|\le E_0$, so it is at most
$CR^{6+2i'}M^{2i}E_0^3\cdot E_0^3=CR^{6+2i'-6p}M^{2i}$. With $M^2=(2p\log R)^4R^{2p}$ the largest
of these four bounds for $p\ge3$ is $CR^{3-2p}(\log R)^4$, and this is at most $CR^{4-2p}$.

The improvements commute with $A$ by Theorem 1, and by the last statement of Lemma 3 their vacuum
vectors have the bound for $i=i'=0$. For the supercharges use the proof of Proposition 1 of the
note on charges that converge in the norm with this $b$. $\square$

## 6. Supersymmetry and the vacuum energy

**Theorem 5.** *Let $e=0$.*

* *(a) (9) holds on $\mathcal D_\infty$ without a multiple of the identity. Let
  $\eta,\eta'\in C_c^\infty(\mathbb R)$ with integral one,
  $Q_\alpha(R,\eta)=J_{4\alpha}(\eta\otimes\chi_R)$ and
  $\overline Q_{\dot\alpha}(R',\eta')=\bar J_{4\dot\alpha}(\eta'\otimes\chi_{R'})$. If $R'$ is
  large enough, depending on $R$ and the supports of $\eta,\eta'$, then on $\mathcal D_\infty$*
$$
 \boxed{\ \big\{\overline Q_{\dot\alpha}(R',\eta'),\,Q_\alpha(R,\eta)\big\}=a\sum_\nu t^\nu_{\alpha\dot\alpha}\,\big(\Theta+\tfrac12\mathcal C^1+\tfrac\varsigma4\mathcal C^3\big)_{4\nu}(\eta\otimes\chi_R)\ } .                                                                                    \tag{27}
$$
* *(b) Let $\Theta^c_{\mu\nu}=\Theta_{\mu\nu}+c\,\delta_{\mu\nu}$ with $c\in\mathbb C$. The
  following are equivalent: $c=0$; (9) holds with $\Theta^c$;
  $\langle\Omega,\Theta^c_{\mu\nu}(h)\Omega\rangle=0$ for all $h$;
  $-\Theta^c_{44}(\eta\otimes\chi^{(N)})\Omega$ converges for $N\to\infty$;
  $-\Theta_{44}^c(\eta\otimes\chi^{(N)})\Psi\to H\Psi$ for all $\Psi\in\mathcal D_{\rm loc}$.*
* *(c) With $\eta=\eta_R$ of §5 the right side of (27) converges on $\mathcal D_{\rm loc}$, in the
  sense of (24), to*
$$
                    \{\overline Q_{\dot\alpha},Q_\alpha\}=-a\,\Big(t^4_{\alpha\dot\alpha}\,H+\mathrm i\sum_kt^k_{\alpha\dot\alpha}\,P_k\Big),                                                                                                            \tag{28}
$$
*with $H=\lim T^{00}(\eta_R\otimes\chi_R)$ and $P_k=\lim T^{0k}(\eta_R\otimes\chi_R)$. For
$S_\alpha=(2/a)^{1/2}Q_\alpha$ this is, on $\mathcal D_{\rm loc}$ and with (30) of the cone note,*
$$
              \{S_\alpha,S_\beta^*\}=2\,\Big(H+\sum_kP_k\sigma_k\Big)_{\alpha\beta},\qquad\{S_\alpha,S_\beta\}=0,\qquad H=\frac1{2a}\sum_\alpha\{Q_\alpha,Q_\alpha^*\} .                                                                                                     \tag{29}
$$
*Proof.* (a) For (9) see (14) of the note on the limit of the charges. There the table is that of
the cone note. The hypothesis $e=0$ is
$\omega_\infty(\bar{\mathsf q}_{\dot\alpha}J_{\mu\alpha}(h))=0$, by (25) of the vacuum energy
note, and then no variation has a mean value. $Q_\alpha(R,\eta)$ is in $\mathcal P(B)$ for a
bounded $B$. So for large $R'$ (7) of the locality note for $\overline Q_{\dot\alpha}$ allows to
replace $\overline Q_{\dot\alpha}(R',\eta')$ by $\overline Q_{\dot\alpha}$, and (9) with $\mu=4$
gives (27).

(b) $\Theta$ has mean zero and satisfies (9) and (16). The difference of the two sides for
$\Theta^c$ is a multiple of $c\int h$. In the last two statements it is
$c\int\chi^{(N)}d\mathbf x$, which is unbounded for $c\ne0$.

(c) is Theorem 4 for $\xi=e_\nu$ and for the improvements. (28) is (4) of the cone note with (5).
$\square$

**What is fixed and what is not.** The generator $H$ of the translations always satisfies
$H\Omega=0$, for each value of $e$. This is only the invariance of the functional and says nothing
on the energy density. The tensor in (9) is fixed by the current. For $e\neq0$ the algebra note
gives there the additional number $m\,t^\mu_{\alpha\dot\alpha}\int h$ with $m=-ae$. Then the
energy density of supersymmetry has the vacuum value $e$, and its integral over space is infinite,
while $H\Omega=0$. For $e=0$ the two normalizations agree. No energy was shifted for this, and by
(b) no other additive constant is possible.

**The algebra on one domain.** By Lemma 1 of the note on charges that converge in the norm and by
Lemma 2, $\mathcal D_{\rm loc}$ is invariant under the fourteen operators
$H,P_k,J_{jk},K_k,Q_\alpha,Q_\alpha^*$, under $U$ and under the local fields, and it is a core for
each of the fourteen operators. The relations among them hold on $\mathcal D_{\rm loc}$: those of
the Poincaré group are those of the vector fields (4) with the reversed order, since
$\mathsf L_\xi\mathsf L_\eta$ differentiates the coefficients of $\xi$; (29) is the
anticommutator, $Q_\alpha$ and $Q_\alpha^*$ commute with $H$ and $\mathbf P$, and by (39) of the
algebra note
$$
            [G^{(\rho\sigma)},Q_\gamma]=\sum_\beta(\mathsf S_{\rho\sigma})_{\gamma\beta}\,Q_\beta .                                                                                                                                     \tag{30}
$$
All fourteen are strong limits on $\mathcal D_{\rm loc}$ of fields of $\mathfrak M$ with test
functions of compact support, by (24).

## 7. The parts with one vacuum, and other fields

**Theorem 6.** *Let $e=0$ and $\omega_\infty=\int\omega_\lambda\,d\mu(\lambda)$ the decomposition
of the sector note. For almost every $\lambda$ Theorems 1–5 hold on
$\mathcal H_{\mathfrak M,\lambda}$, where $\Omega_\lambda$ is the only invariant vector up to a
factor. In particular $\langle\Omega_\lambda,T^{\mu\nu}(h)\Omega_\lambda\rangle=0$.*

*Proof.* The proofs use the locality note, the note on the limit of the charges, the rotation note
and the energy bounds, and these hold for almost every $\omega_\lambda$ by the last theorems of
these notes. For the note on charges that converge in the norm this is Theorem 4 there. The flux
(4) of $M^\xi$ holds in $\omega_\lambda$ by the proof of Theorem 2 of the rotation note, where a
second word at a large distance is inserted. $\Theta$ is a combination of $\bar{\mathsf q}J$ and
derivatives of $R$, and the charges vanish on $\Omega_\lambda$. So its mean value in
$\omega_\lambda$ is zero. $\square$

**Remark.** Let $\mathfrak F$ be the family of all renormalized fields of dimension at most four
of [the generation note](overlap_generation_dec26.md), blob
**665ec8161370442f24ec4a74efc49f2925192fb7**, and $A$ a polynomial in these fields. By Theorem 3
there the fields of $\mathfrak F$ are local and covariant, and by Theorem 4 there the statement on
the localized charges holds for them. $[\overline Q_{\dot\alpha},A\}$ need not be a polynomial in
fields of $\mathfrak F$ with the same supports. But it is equal to
$[\overline Q_{\dot\alpha}(R_1,\eta_1),A\}$ for some $R_1$, so it is a polynomial in $\mathfrak F$
with larger bounded supports. The argument with the identity of Jacobi in §2 then gives (8) for
$\xi=e_\nu$ and $r>2\varrho_1+\tau$ with a larger $\varrho_1=\varrho_1(A)$. So Theorems 2 and 3
and the statements on $H$ and $\mathbf P$ in Theorem 4 hold for these $A$. We do not claim this
for the rotations and boosts.

## 8. What this gives and what it does not

* **E14.2.** $\Theta$ is the renormalized symmetric stress tensor in the same functional, with the
  normalization of the translations, and it is unique (Lemma 1). The Ward identities with contacts
  are in the note on coinciding points, for the collisions covered there. A collision of $\Theta$
  with another field of dimension four and a third field at one point is not covered. The
  integrated action is identified with the reconstructed generators as operators, on one dense
  domain and with a rate (Theorems 1–4). The covariant improvements of this dimension are (1), and
  they do not change the generators of the translations. The normalization of the vacuum energy is
  that of supersymmetry, and it agrees with that of the translations (Theorem 5).
* **F08, F09.** The right side of the anticommutator is the integral of the contact of
  $\overline Q$ with $J$, with the coefficient fixed by the flux and without a scalar constant.
  For the charges $S_\alpha$ the coefficient is two. $H$ and $\mathbf P$ are the generators of the
  reconstructed translations.
* **E13.2.** The contact of two localized charges is the localized tensor with its improvement.
  This is exact at a finite radius $R$ of the one charge, if the radius of the other is large
  compared with $R$ (27). Equal radii are not covered.
* **F07.** The generators of the Lorentz group are integrals of the same tensor, and the charges
  are a spinor under them on a common invariant domain.
* **F10.** The same normalization is used for $H$, for the tensor and for $Q_\alpha\Omega=0$.
* **F01, F02.** For $H$ the approximants $H_N$ are symmetric, the cutoff in space is explicit and
  real, and the smearing in time is fixed. For $P_k$ the test functions of (22) are real, but they
  are not products of a function of time and a function of space.

It does not give the following.

* **$e=0$** for every coupling.
* **The identification with a tensor on the lattice.** $\Theta$ is constructed from the current in
  the limit. Its trace is identified in [the trace note](overlap_trace_action_dec26.md), blob
  **284a9a4bed0cebab61dec2d7a4937ac08386d964**.
* **Real fixed profiles** for the boosts, for the rotations, or for the supercharges. There the
  profiles are complex and depend on $R$.
* **Essential self-adjointness** of the $H_N$. In (18) any extension can be taken.
* The other fields, elementary fields and loops, except for the remark in §7.
* A statement on massless states. We do not know whether $c_0>0$.

For the gates see [E13](../../milestones/catalog.md#e13), [E14](../../milestones/catalog.md#e14),
[F01](../../milestones/catalog.md#f01), [F02](../../milestones/catalog.md#f02),
[F07](../../milestones/catalog.md#f07), [F08](../../milestones/catalog.md#f08),
[F09](../../milestones/catalog.md#f09) and [F10](../../milestones/catalog.md#f10). **No grade is
proposed here.**

The parallel draft [PR
906](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/906) of
the other model family proves the limits of Theorem 4 for $H$ and $\mathbf P$ on
$\mathcal D_{\rm loc}$ from the mixed bracket, with a direct bound for the improvement in the
spectral measure of $R$. The two arguments are independent. Theorems 1–3, the rotations and
boosts, and Lemma 1 are not in that draft.

## 9. Finite check

    python3 -I -B -W error check_overlap_stress_generators_dec26.py

The [checker](check_overlap_stress_generators_dec26.py) tests the finite statements.

* (13) and (23) for random tensors at rest and random boosts, the invariant tensors at mass zero,
  and (11) for the two-particle states of a free massless field.
* The free conserved fields made of two spinor letters: 28 conserved currents, and seven symmetric
  tensors, of which only $\Theta^X$ is covariant. The example after Lemma 1.
* (17) for $\chi_R$ with an atom at zero, a single mass, and masses that accumulate at zero. The
  decrease in (20) and the rate in (16) for the mean over scales, for the atom.
* The growth for $T^{0k}$ with its coefficient for $\chi_R$. For the mean over scales only the
  lower bound of $\int\mathbf p^2|\widehat\chi|^2$ is tested, and that this integral comes from
  small $\mathbf p$.
* (24) and (26) for $p=3,4$ and several masses, with the measured powers of $R$ for masses near
  $1/2$.
* The signs in (5) and (6): $T^{0k}$ is defined by the conservation law, and the action (8) of all
  four kinds of integrals is computed for solutions of the free wave equation in two space
  dimensions at $t\ne0$ and compared with (4). There the cutoff is one everywhere, so this tests
  the signs and the dependence on time, not the localization. The relations of the Poincaré
  algebra, and (22).
* The improvements: conservation, and that the components with $\mu=4$ contain only derivatives in
  space.
* The argument with the identity of Jacobi, in a finite model where $J_4(\eta\otimes\chi)$ differs
  from the charge outside a region. The matrices $\sigma_k$ and the spectrum of (29).
* (18) for the unitary groups of a finite model.

It does not test the inputs from the other notes, Lemma 1 (b), the Hermitian components (2), the
statement on CPT, Theorem 5, (30), or a correlation function of the interacting theory.

## 10. Review

A separate agent of the same model family (Claude) read a first version and computed the signs and
exponents again. It found no error that breaks Theorems 1–6. It found a counterexample to the
first form of Lemma 1 (a), which did not have the hypothesis on covariance. Repaired after this
reading: this hypothesis, the equality of the deficiency indices (the operator of CPT is not a
conjugation on odd vectors), the argument for $\nu\ne0$, the remark in §7, the statement on
$T^{0k}$ for the mean over scales, and several sentences of the summary that claimed too much. Six
tests of the checker could not fail or did not test the statement, and they were replaced. The
final checker catches 74 of 74 deliberate changes.

The same agent then read the repaired passages and the new checker. It found no new error in the
mathematics. It asked for the part at small momentum in the statement on the mean over scales, a
more exact citation of the generation note, and a more exact description of the checker, and it
found that the test of (24) did not see the powers of $R$. These points are repaired and were not
read again.

A reading by another model family is asked for, above all of Lemma 1 (b), of Theorem 1 for the
boosts and rotations, and of Theorem 2.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
