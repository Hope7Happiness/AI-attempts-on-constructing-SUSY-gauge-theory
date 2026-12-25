# The local N=1 algebra on the multiplet of the supercurrent

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E12.2, E13.2, E14.2, E15.2 and D06.2.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 25 December 2026 UTC.
Input main **4a3d6cd3**. Use
[the action note](overlap_supercharge_action_dec25.md),
blob **407b0cef3ceed85256150d3a01715276e270ec4a**,
[the short-distance note](overlap_short_distance_dec25.md),
blob **d15ad761d9ce7ffdf0b246d21c0c47e56441c27b**,
[the step note](overlap_composite_step_dec25.md),
blob **00e1f47fca40616f1b903db9a731aa1e24dd7e00**,
[the products note](overlap_composite_products_dec25.md),
blob **cbd49ed9fdf7295ae6f73b539d1163f0c75be4c6**,
[the supercurrent note](overlap_supercurrent_separated_dec25.md),
blob **c7243f773b7215c5e43a3654569860108ad099b8**,
[the note on the charges](overlap_physical_charges_dec25.md),
blob **3748d6370edb846beba2f360eb611057151418b2**,
[the witness note](overlap_running_witness_dec25.md),
blob **fc25eb5e0e1942bc56f8295f3e91f6762e24fed1**,
[the note on translations](overlap_antiperiodic_states_dec25.md),
blob **29703740ecaae04097e2ee4d223ae7b8436f0ae7**, and
[the volume note](overlap_antiperiodic_volume_dec25.md),
blob **d0b834d5678f515f8feec873a7cf4d8c76e14f85**.

The action note shows that the flux of the conserved currents $J,\bar J$ around a local field is
again a local field, and that the two iterated fluxes add up to a number $a$ times the derivative
on **two** scalar bilinears. It leaves open what happens on the other fields, whether the tensor
of dimension four is symmetric, and rotations. This note answers these questions on the smallest
family that contains the currents. Let $\varphi,\bar\varphi$ be the two chiral bilinears,
$\Lambda,\bar\Lambda$ and $F,\bar F$ their fluxes, $R_\mu$ the neutral bilinears and
$\Theta_{\mu\nu}$ the tensor.

* The fields $\varphi,\Lambda,F,\bar\varphi,\bar\Lambda,\bar F,R,J,\bar J,\Theta$ with their
  derivatives are closed under the fluxes $\mathsf q_\alpha,\bar{\mathsf q}_{\dot\alpha}$ of the two
  currents. On all products of these fields at separated points
$$
   \{\mathsf q_\alpha,\mathsf q_\beta\}=0,\qquad\{\bar{\mathsf q}_{\dot\alpha},\bar{\mathsf q}_{\dot\beta}\}=0,\qquad
     \{\mathsf q_\alpha,\bar{\mathsf q}_{\dot\alpha}\}=a\,\sum_\nu t^\nu_{\alpha\dot\alpha}\,\partial_\nu ,
$$
  with any other fields at a distance (Theorems 1, 2 and 4). There is no remainder, and the
  vacuum numbers are included, if $R$ is taken with mean zero ((23b) and Corollary 1).
* $\Theta$ is symmetric and conserved, and generates translations **and rotations** of these
  fields (Theorem 5).
* The multiplet has the anomaly. The two scalars $\mathsf X,\bar{\mathsf X}$ in it, with
  $\Theta_{\mu\mu}=\frac12(\mathsf X+\bar{\mathsf X})$ and
  $\partial_\mu R_\mu=\frac13(\mathsf X-\bar{\mathsf X})$, are chiral and **not zero** (Theorem 3).
  Their two-point function at short distance is the canonical one times $(\log 1/r)^{-2}$, with a
  constant that the algebra expresses by $r,\bar r$ and the constant of the witness note
  (Corollary 2).
* At short distance the functional $\omega_\infty$ is invariant under all rotations and under both
  supersymmetries on products of these fields, up to a **power** $r^{14/5-\varepsilon}$ of the
  size (Theorem 6). Before only a rate slower than each power was known.

This is an algebra of local fluxes. The flux at infinity is not treated. So nothing is said on
whether supersymmetry is unbroken, and global rotation invariance is not proved. The result is
conditional on the packets cited and on their November inputs. Spin is antiperiodic on all four
axes. No grade is changed here.

## 1. Setting

**Fields.** Use §1 of the action note: the spaces $V_3$, $V_{7/2}$ and
$\mathcal V=V_3\oplus V_4\oplus(V_3\otimes\mathbb R^4)$, the fields $O(v;g)$, words, connected
values $\omega^{\rm c}$, and the space $\mathcal N$ of null fields. A *class* is an element of
$V_3/\mathcal N$, $V_{7/2}/\mathcal N$ or $\mathcal V/\mathcal N$. An equation between fields is an
equation of classes. So it holds in $\omega^{\rm c}(\,\cdot\,W)$ for all words $W$ separated from
the profile. Numbers are discussed at the end of §4. $\partial_\nu O$ is the field
$g\mapsto-O(\partial_\nu g)$. The letters $X$ have charge $+1$ on plus and $-1$ on minus
chirality. Charge is conserved modulo four.

**Inversion.** $\omega_\infty$ is invariant under $x\mapsto2z-x$, with $\gamma_5$ on spinors, for
each $z\in((\mathbb Z+\frac12)a_0)^4$. This is one of the proper signed permutations of Remark 3
after Theorem 1 of the action note. The fields $F\cdot F$, the $K_{\alpha\beta\mu}$ of charge zero
and the derivatives of the neutral bilinears are even. The $K_{\alpha\beta\mu}$ of charge two and
the derivatives of the charged bilinears are odd. Let $\mathcal V_0,\mathcal V_2$ be these two
parts of $V_4\oplus(V_3\otimes\mathbb R^4)$. They have dimension
$$
     \dim\mathcal V_0=21+32+16=69,\qquad\dim\mathcal V_2=32+8=40 .                          \tag{1}
$$

**Fluxes.** Let $E$ be a product of fields with disjoint supports in a set $K$. For a current $j$
that is conserved at separated points, put $\mathsf q_jE=j_\mu(\partial_\mu f)\,E$ with
$f\in C_c^\infty$ equal to one near $K$. In a word $EW$ the function $f$ is zero near $W$. By
conservation the value does not depend on $f$. If one takes several fluxes, the functions are
nested: the last flux has the largest $f$. So polynomials in fluxes act on all such $E$, also on
those that are not known to be local fields. As in Corollary 1 of the action note
$$
   \mathsf q_j(E_1E_2)=(\mathsf q_jE_1)E_2\pm E_1(\mathsf q_jE_2)                                    \tag{2}
$$
with minus if $j$ and $E_1$ are odd. Write $\mathsf q_\alpha,\bar{\mathsf q}_{\dot\alpha}$ for the
fluxes of $J_\alpha,\bar J_{\dot\alpha}$. Let
$\mathsf D_{\alpha\dot\alpha}=\{\mathsf q_\alpha,\bar{\mathsf q}_{\dot\alpha}\}$. By Theorem 1 of
the action note $\mathsf q$ and $\bar{\mathsf q}$ map classes in $V_3$ to classes in $V_{7/2}$, and
these to classes in $\mathcal V$. By charge and inversion the latter lie in $\mathcal V_0$ or
$\mathcal V_2$, so no bilinear without derivative occurs. If $j$ is an even current with a class
in $\mathcal V$, and $\mathsf q_\alpha j_\mu$ denotes the current of the fluxes around its
components, then the flux of $\mathsf q_\alpha j$ is $[\mathsf q_\alpha,\mathsf q_j]$. If $j$ is
odd it is $\{\mathsf q_\alpha,\mathsf q_j\}$. Both follow from the proof of Theorem 3 of the action
note: the surface of $J_\alpha$ around the surface of $j$ is the difference of two surfaces around
$E$.

**Spinors.** $\alpha,\beta,\gamma$ are plus indices and $\dot\alpha,\dot\beta,\dot\gamma$ minus
indices. $\epsilon_{\alpha\beta}$ and $\epsilon_{\dot\alpha\dot\beta}$ are the two blocks of
$C^{-1}$, both antisymmetric, and $t^\nu_{\alpha\dot\alpha}=(\gamma_\nu C^{-1})_{\alpha\dot\alpha}$.
For a vector $V_{\beta\dot\beta}=\sum_\mu t^\mu_{\beta\dot\beta}V_\mu$, and
$\partial_{\alpha\dot\alpha}=\sum_\nu t^\nu_{\alpha\dot\alpha}\partial_\nu$. Then
$$
   \sum_\mu t^\mu_{\alpha\dot\alpha}t^\mu_{\beta\dot\beta}=-2\,\epsilon_{\alpha\beta}\epsilon_{\dot\alpha\dot\beta},\qquad
   \epsilon_{\gamma\alpha}v_\beta-\epsilon_{\gamma\beta}v_\alpha=\epsilon_{\beta\alpha}v_\gamma .          \tag{3}
$$
For odd fields $\Lambda_\alpha,\bar\Lambda_{\dot\alpha}$ define $\slashed\partial\Lambda$ and
$\slashed\partial\bar\Lambda$ by
$$
   \partial_{\beta\dot\alpha}\Lambda_\alpha-\partial_{\alpha\dot\alpha}\Lambda_\beta=\epsilon_{\beta\alpha}(\slashed\partial\Lambda)_{\dot\alpha},\qquad
   \partial_{\alpha\dot\beta}\bar\Lambda_{\dot\alpha}-\partial_{\alpha\dot\alpha}\bar\Lambda_{\dot\beta}=\epsilon_{\dot\beta\dot\alpha}(\slashed\partial\bar\Lambda)_\alpha . \tag{4}
$$
For the neutral bilinears $R_\mu$ below let
$$
     \mathcal C^1_{\mu\nu}=\partial_\nu R_\mu-\delta_{\mu\nu}\,\partial\!\cdot\!R,\qquad
     \mathcal C^3_{\mu\nu}=\sum_{\rho\sigma}\epsilon_{\mu\nu\rho\sigma}\,\partial_\rho R_\sigma .           \tag{5}
$$
Both satisfy $\partial_\mu\mathcal C_{\mu\nu}=0$ identically, and have the form
$\partial_\rho\Sigma_{[\mu\rho]\nu}$. So their flux is zero around each $E$. We call such currents
*improvements*.

**Free limits.** For a class $O$ of dimension $w$ let $\Phi_q(O)$ be the free field with
$$
   \Big|\,\omega_\infty\Big(\prod_iO_i(f_i^{(q)})\Big)\prod_ia_q^{w_i-4}-\Big\langle\prod_i\Phi_q(O_i)(f_i)\Big\rangle_0\Big|
        \le\epsilon_q\prod_i|\Phi_q(O_i)|\,\|f_i\|_{C^5},\qquad\epsilon_q\to0 .                      \tag{6}
$$
It is Theorem 1 of the short-distance note with (2) there. The coefficients of $\Phi_q(O)$ are
those of $O$ in the fields normalized at the level $q$, divided by
$\widehat S_q^{\,n_F}h^{n_\lambda}$ and by the power of $a_q$. $|\Phi|$ is a norm of the
coefficients. $\Phi_q$ is linear and commutes with $\partial_\nu$. The current $\bar J$ is the
reflection image of $J$, as in §2 of the note on the charges. By (9) there
$$
      \Phi_q(J)=e^{\mathrm i\vartheta_q}(S^1+o(1)),\quad\Phi_q(\bar J)=e^{-\mathrm i\vartheta_q}(\bar S^1+o(1)),\qquad
          S^1=(a/c_0)^{1/2}S,\ \ \bar S^1=(a/c_0)^{1/2}\bar S .                                    \tag{7}
$$
Let $\mathsf q^0,\bar{\mathsf q}^0$ be the free fluxes of $S^1,\bar S^1$. By Lemma 1 of that note
they are derivations with
$\{\mathsf q^0_\alpha,\bar{\mathsf q}^0_{\dot\alpha}\}=a\,\partial_{\alpha\dot\alpha}$ on products
of letters, $\mathsf q^0$ is zero on minus letters, and $\bar{\mathsf q}^0$ on plus letters. If
all profiles in a flux are scaled by $a_q$, then (6) gives for $O$ in $V_3$ or $V_{7/2}$
$$
   \Phi_q(\mathsf q_\alpha O)=e^{\mathrm i\vartheta_q}\,\mathsf q^0_\alpha\Phi_q(O)+o(1)\,|\Phi_q(O)|,\qquad
   \Phi_q(\mathsf D O)=a\,\partial\,\Phi_q(O)+o(1)\,|\Phi_q(O)| ,                                     \tag{8}
$$
modulo null fields, whose spaces converge by Lemma 1 below. In the second equation $O$ is in
$V_3$. For $O$ in $V_{7/2}$, where $\mathsf DO$ is not known to be a field, it is an equation for
the left side of (6) with one factor $\mathsf DO$.

## 2. Null fields

**Lemma 1.** *For $L$ large $\mathcal N\cap V_3=\mathcal N\cap V_{7/2}=0$,
$\dim\mathcal N\cap\mathcal V_0=24$ and $\dim\mathcal N\cap\mathcal V_2=16$. As representations of
the double cover of the proper signed permutations*
$$
 \begin{aligned}
  \mathcal V_0/\mathcal N&\cong2\,(0,0)\oplus(2,0)\oplus(0,2)\oplus3\,(1,1)\oplus(1,0)\oplus(0,1),\\
  \mathcal V_2/\mathcal N&\cong2\,(\tfrac12,\tfrac12)\oplus(\tfrac32,\tfrac12)\oplus(\tfrac12,\tfrac32) .
 \end{aligned}                                                                              \tag{9}
$$
*The spaces $\Phi_q(\mathcal N\cap\mathcal V_i)$ converge to the space $\mathcal N^0_i$ of the
polynomials in $\mathcal V_i$ that vanish in the free theory at separated points.*

*Proof.* *Upper bound.* The spaces $\Phi_q(\mathcal N\cap\mathcal V_i)$ have a limit point in the
Grassmannian. By (6) with $W$ scaled by $a_q$ it lies in $\mathcal N^0_i$. If $\Phi$ is a free field
in $\mathcal V_i$ whose two-particle amplitude is not zero, its product with its reflection has a
nonzero value by positivity, and the reflection is a field of the list. So $\mathcal N_i^0$ is the
set of polynomials with zero amplitude. The amplitudes of $F\cdot F$ have rank $21$, those of
$X\partial X$ and $\partial(XX)$ of charge zero rank $24$, and those of charge two rank
$12+12$. So $\dim\mathcal N_0^0=69-45=24$ and $\dim\mathcal N^0_2=40-24=16$. For $V_3$ and
$V_{7/2}$ no nonzero polynomial has zero amplitude.

*Lower bound.* In charge two the vector channel has four null copies by Lemma 3 of the action
note, so dimension $16$. In charge zero use the relations of §5 there. For $\alpha$ plus,
$\dot\beta$ minus and each $\mu$ the averaged arrays (21) there have sum zero. These are $16$. For
$\alpha,\beta$ plus take
$$
      Y^o(g)=h^{-2}g(a_No)\big[X_\alpha(o)\cdot(P_+DP_-X)_\beta(o)-\tau^{\alpha\beta}_o\big],         \tag{10}
$$
where $\tau_o$ is the color trace of the entry of $(D-1)C^{-1}$ at $(o,o)$, between equal
chiralities. It is the bracket of $X_\alpha(o)$ with the near $X^\dagger$ in the row, by (9b) of
the supercurrent note. So $\omega^{\rm c}_{d,N}(\sum_oY^o(g)W)$ is exponentially small, as for
(22) of the action note: for $W$ of charge zero the part $X_\alpha\cdot(P_+DP_+X)_\beta$ does not
contribute, and for other charges each term is zero. Here $\tau_o$ is a gauge-invariant function
of links near $o$. It is smooth on the support of the gauge weight. Its value at identity is a
number and drops out of $\omega^{\rm c}$. Its reading $P_{FF}$ is $O(h^{-2}t_N^2)$ and tends to
zero, and the part outside the good set is paid by the flag. With the other chirality there are
eight such arrays.

**One reading is missed by Lemma 2 of the action note.** The $24$ relations have rank $23$ in the
reading $P_4(1)$. The missing direction is the relation between $\partial_\mu(X_+\gamma_\mu X_-)$
and the equation of motion. It is visible in the reading $P_3Y(\ell_\mu)$ only. The norm of that
lemma has the scale $\rho_s=L^{-9s/10}$ and $\ell_\mu=(y-z)_\mu/\rho_s$. There the reading of a
relation at level $N$ is only $a_N/\rho_N=L^{-N/10}$ in this direction, and the lower bound with a
fixed $\kappa$ fails. We repair this as in §3 of the supercurrent note. In a one-label array the
profile is read within $Ca_s$ of the root. So use there (5),
$\|g\|_s=\max_{m\le3}a_s^m\sup|\partial^mg|$, the functions $\ell^a_\mu(y)=(y-z)_\mu/a_s$, and the
readings
$$
     \mathcal P^aY=\big(P_4Y(1),\,P_3Y(\ell_\mu^a)\big) .                                          \tag{11}
$$
On $\mathcal V_0$ one has $P_3Y(1)=0$ by inversion. If $\mathcal P^aY=0$, expand $g$ at the root
through first order. The three parts cost $L^{-5}$ by the second line of (3) of the step note,
$L^{-1}\cdot L^{-4}$ by the first line, and $L^{-2}\cdot L^{-3}$ by linear (1). So $T_s$ costs
$C/L$ after the sum over the $L^4$ children. The columns are the same as in the step note, because
the condition $P_3D^{(4)}(\ell_\mu)=0$ is homogeneous in $\ell_\mu$. They are bounded in the new
norm by the proof of Theorem 2 of the supercurrent note, with the lines of (3) of the step note in
place of those used there. The lift on the coordinates $(v,w)$ of (11), after the sum over
children, is
$$
      v\mapsto(H_4+O(L^{-1}))v,\qquad w\mapsto w+O(L^{-1})(|v|+|w|) .                              \tag{12}
$$
Indeed $a_{s+1}\partial_\mu g=L^{-1}a_s\partial_\mu g$ and $L^3M^{(3)}_s=1+O(1/L)$, and
$P_3B(\ell_\mu^a)$ gets $O(L^{-5})$ per child from $v$ by the third line of (3) there. So the
coordinate $w$ is neutral now, and products of $n$ lifts and of their inverses are at most $C2^n$.
Expand $Y$ from level $N$ as in the proof of Lemma 2 of the action note. If $|Y_N|\le K|Y|$ and
$|\mathcal P^aY_N|\ge\kappa|Y|$ with $K,\kappa$ independent of $L$ and $N$, then $L$ is chosen after
$K$ and $\kappa$, and $c_N$ dominates
$\sum_{s<N}\mathcal L_{N,s}z_s=O(\sum_n(2C/L)^n)K|Y|$ for $L$ large. The rest of that proof is
unchanged. The arrays of $Y$ and of its field differ at level $s$ by at most $C|Y|(C/L)^{N-s}$,
and $|Y|\le C2^N|v|$. With (13) of the products note this gives null fields in the limit.

*Rank.* The averaged arrays (21) of the action note have the reading
$K_{\alpha\dot\beta\mu}-K_{\dot\beta\alpha\mu}$ in $V_4$ and $X_\alpha\cdot X_{\dot\beta}$ in the
component $\mu$ of $P_3Y(\ell^a_\mu)$. The arrays (10) have the reading
$\frac{\mathrm i}2\sum_{\mu\dot\beta}(\gamma_\mu)_{\beta\dot\beta}K_{\alpha\dot\beta\mu}$ up to
$o(1)$ in $V_4$ and zero in $P_3Y(\ell_\mu^a)$. The $24$ vectors are independent. So
$\dim\mathcal N\cap\mathcal V_0\ge24$.

With the upper bound both dimensions are exact, and each limit point of
$\Phi_q(\mathcal N\cap\mathcal V_i)$ is all of $\mathcal N_i^0$. The characters of invariant
subspaces are continuous. So (9) can be read off from the free theory. $\square$

The pieces in (9) are not all irreducible or inequivalent for the finite group. We use the
following, by characters. The parts of $V_{7/2}$ of charge $-1$ are
$(1,\frac12),(0,\frac32),(0,\frac12)$, those of charge $+1$ are the mirror images, and in both
cases the three are irreducible and inequivalent. $(\frac32,\frac12)$ and $(\frac12,\frac32)$ are
irreducible and equivalent to each other. The two-forms $(1,0)\oplus(0,1)$ occur in
$\mathcal V_0/\mathcal N$ only as written.

**Compactness.** Let $O$ be a nonzero class in $\mathcal V_i$. Take for each $q$ a representative
such that $|\Phi_q(O)|$ is minimal. Then on a subsequence $\Phi_q(O)/|\Phi_q(O)|$ converges to a
free field $\Phi\notin\mathcal N_i^0$. If $O$ has components $O_\mu$ and is conserved, or
symmetric, or if its flux around a field $B$ is zero, then $\Phi$ has the same property, for the
flux around the limit of the normalized $\Phi_q(B)$. This follows from (6) with all profiles
scaled. Here $|\Phi_q(O)|$ is one number for
all components $O_\mu$ together, their maximum. We call $\Phi$ a *free limit* of $O$.

## 3. The chiral fields

**Lemma 2.** *The two-dimensional space of charged scalars in $V_3$ has a basis
$\varphi,\bar\varphi$ with*
$$
      \bar{\mathsf q}_{\dot\alpha}\varphi=0,\qquad\mathsf q_\alpha\bar\varphi=0 .                          \tag{13}
$$
*The free limits of $\varphi$ and $\bar\varphi$ are multiples of $B_1=X_1\cdot X_2$ and
$B_2=X_3\cdot X_4$. They are proportional to the fields $\mathsf M_+,\mathsf M_-$ of the witness
note.*

*Proof.* Let $U$ be the space. For $B\in U$ the vector $\bar{\mathsf q}_{\dot\alpha}B$ has charge
$-1$ modulo four and the spin of $\dot\alpha$. This representation occurs once in $V_{7/2}$ with
this charge. So $\bar{\mathsf q}_{\dot\alpha}B=\bar\ell(B)\Psi_{\dot\alpha}$ with a linear form
$\bar\ell$ on $U$. In the same way $\mathsf q_\alpha B=\ell(B)\Psi_\alpha$. By Theorem 4 of the
action note $\mathsf DB=a\,\partial B$, and by its Lemma 3 this is zero only for $B=0$. So the
kernels of $\ell$ and $\bar\ell$ have intersection zero. Hence each has dimension one, and $U$ is
their sum. The free limit of $\varphi$ is a combination of $B_1,B_2$ with $\bar{\mathsf q}^0=0$,
by (8). Since $\bar{\mathsf q}^0B_2\ne0$ it is a multiple of $B_1$. By (15), (16) of the witness
note the level-$q$ coordinates of $\mathsf M_\pm$ are $m_q(1+o(1))$ times those of $B_1$ and
$B_2$, with the same factor $m_q$. So $\varphi=c\,\mathsf M_++c'\mathsf M_-$ has this limit only
for $c'=0$. $\square$

We normalize $\varphi=\mathsf M_+$, $\bar\varphi=\mathsf M_-$. Put
$\Lambda_\alpha=\mathsf q_\alpha\varphi$ and
$\bar\Lambda_{\dot\alpha}=\bar{\mathsf q}_{\dot\alpha}\bar\varphi$. They are not zero, and by (13)
$$
   \bar{\mathsf q}_{\dot\alpha}\Lambda_\beta=a\,\partial_{\beta\dot\alpha}\varphi,\qquad
   \mathsf q_\alpha\bar\Lambda_{\dot\beta}=a\,\partial_{\alpha\dot\beta}\bar\varphi .                      \tag{14}
$$

**Theorem 1.** *Around each product $E$ of fields with disjoint supports, and with each separated
word $W$,*
$$
     \boxed{\ \{\mathsf q_\alpha,\mathsf q_\beta\}E=0,\qquad\{\bar{\mathsf q}_{\dot\alpha},\bar{\mathsf q}_{\dot\beta}\}E=0\ } .   \tag{15}
$$

*Proof.* Let $C_{\mu;\alpha\beta}=\mathsf q_\beta J_{\mu\alpha}$. It is a class in $\mathcal V_2$. As
in Theorem 2 of the action note it is conserved, and by §1 its flux is
$\{\mathsf q_\alpha,\mathsf q_\beta\}$.

*The antisymmetric part* in $\alpha,\beta$ is $\epsilon_{\alpha\beta}$ times a vector. By (9) and
Lemma 3 of the action note it is $\epsilon_{\alpha\beta}\,\partial_\mu B$ with $B\in U$. It is
conserved, since $C$ is conserved for each $\alpha,\beta$. If $B\neq0$ its free limit
$\partial_\mu(k\cdot B)$ would be conserved. But $\partial^2(X_\alpha\cdot X_\beta)$ has the
amplitude $(k+l)^2\,s(k)\wedge s(l)\ne0$. So this part is zero.

*The symmetric part* transforms like
$(\frac12,\frac12)\otimes(1,0)=(\frac32,\frac12)\oplus(\frac12,\frac12)$. In the vector part the
only coupling is $\sum_\nu([\gamma_\mu,\gamma_\nu]C^{-1})_{\alpha\beta}\,\partial_\nu B'$, with
$B'\in U$. This is an improvement. The rest $C'$ lies in the $16$ dimensions
$(\frac32,\frac12)\oplus(\frac12,\frac32)$ of (9). It is conserved, and its flux is
$\{\mathsf q_\alpha,\mathsf q_\beta\}$. By (13) this flux is zero on $\bar\varphi$. Suppose
$C'\ne0$. A free limit of $C'$ is $z_+\Phi^++z_-\Phi^-$ with $\Phi^\pm$ built from two letters of
chirality $\pm$ and one derivative. In the free theory the conserved fields among the four
symmetric couplings are the two improvements and $\Phi^+$. So $z_-=0$. But the flux of $\Phi^+$ on
minus letters is not zero, and the free limit of $\bar\varphi$ is $B_2$. So $z_+=0$, a
contradiction. Hence $C$ is an improvement, and its flux is zero. $\square$

*Consequence.* $\mathsf q_\alpha\Lambda_\beta=\mathsf q_\alpha\mathsf q_\beta\varphi$ is
antisymmetric. Define $F,\bar F\in\mathcal V_0/\mathcal N$ by
$$
   \mathsf q_\alpha\Lambda_\beta=\tfrac12\epsilon_{\alpha\beta}F,\qquad
   \bar{\mathsf q}_{\dot\alpha}\bar\Lambda_{\dot\beta}=\tfrac12\epsilon_{\dot\alpha\dot\beta}\bar F,\qquad
   \mathsf q_\alpha F=0,\qquad\bar{\mathsf q}_{\dot\alpha}\bar F=0 .                                          \tag{16}
$$
The last two hold because a product of three $\mathsf q$ with two values of the index is zero.

## 4. The multiplet of the current

**Theorem 2.** *There are a multiple $R_\mu$ of the neutral bilinears $X^TC\gamma_\mu\gamma_5X$, a
symmetric conserved class $\Theta_{\mu\nu}\in\mathcal V_0/\mathcal N$, and numbers $r,\bar r$,
such that*
$$
 \boxed{\begin{aligned}
  \mathsf q_\alpha R_{\beta\dot\beta}&=J_{\beta\dot\beta\alpha}-\tfrac{4r}3\,\epsilon_{\alpha\beta}\bar\Lambda_{\dot\beta},&
  \bar{\mathsf q}_{\dot\alpha}R_{\beta\dot\beta}&=-\bar J_{\beta\dot\beta\dot\alpha}+\tfrac{4\bar r}3\,\epsilon_{\dot\alpha\dot\beta}\Lambda_\beta,\\
  \bar{\mathsf q}_{\dot\alpha}J_{\mu\alpha}&=a\sum_\nu t^\nu_{\alpha\dot\alpha}\big(\Theta+\tfrac12\mathcal C^1+\tfrac{\varsigma}4\mathcal C^3\big)_{\mu\nu},&
  \mathsf q_\alpha\bar J_{\mu\dot\alpha}&=a\sum_\nu t^\nu_{\alpha\dot\alpha}\big(\Theta-\tfrac12\mathcal C^1+\tfrac{\varsigma}4\mathcal C^3\big)_{\mu\nu}.
 \end{aligned}}                                                                            \tag{17}
$$
*Here $\varsigma=\pm1$ depends on the orientation in $\gamma_5$ only. The parts of the currents
with the spin of one spinor are
$J_{[\beta|\dot\beta|\alpha]}=r\,\epsilon_{\alpha\beta}\bar\Lambda_{\dot\beta}$ and
$\bar J_{\beta[\dot\beta\dot\alpha]}=\bar r\,\epsilon_{\dot\alpha\dot\beta}\Lambda_\beta$. With*
$$
    \mathsf X=\Theta_{\mu\mu}+\tfrac32\,\partial\!\cdot\!R=-\frac{\bar r}a\,F,\qquad
    \bar{\mathsf X}=\Theta_{\mu\mu}-\tfrac32\,\partial\!\cdot\!R=-\frac ra\,\bar F                       \tag{18}
$$
*one has $\mathsf q_\alpha\mathsf X=0$, $\bar{\mathsf q}_{\dot\alpha}\bar{\mathsf X}=0$. Moreover
$\mathsf D_{\alpha\dot\alpha}=a\,\partial_{\alpha\dot\alpha}$ on all six bilinears. The free
limits of $R,\Theta$ exist without a factor: $\Phi_q(R)\to R^0$ and $\Phi_q(\Theta)\to\Theta^0$
modulo null fields, where $R^0$ is a fixed multiple of the bilinear and $\Theta^0$ is the
symmetric tensor of the free theory with the flux $\partial_\nu$ on each letter.*

Here $[\,\cdot\,]$ is the antisymmetric part with the factor $\frac12$.

*Proof.* *Step 1: the current.* $R$ is a vector of charge zero. So
$\mathsf q_\alpha R_{\beta\dot\beta}$ lies in the parts $(1,\frac12)$ and $(0,\frac12)$ of
$V_{7/2}$ of charge $-1$. Each occurs once. By (7) the free limit of $J$ is $S$. It has
$\gamma_\mu S_\mu=0$ and lies in $(1,\frac12)$. So the part $(1,\frac12)$ of $J$ is not zero. The
other part of $J$ is a multiple of $\bar\Lambda$, which spans $(0,\frac12)$. This defines $r$.
Hence $\mathsf q_\alpha R=cJ+\kappa_1\epsilon\bar\Lambda$ with numbers $c,\kappa_1$. By (8) the
free limit of $\mathsf q R$ is $\mathsf q^0(X_\beta\cdot X_{\dot\beta})\neq0$, a multiple of $S$.
So $c\ne0$, and we choose the factor in $R$ such that $c=1$. The mirrored equation is
$\bar{\mathsf q}_{\dot\alpha}R_{\beta\dot\beta}=c'\bar J_{\beta\dot\beta\dot\alpha}+\kappa_2\epsilon_{\dot\alpha\dot\beta}\Lambda_\beta$.
The matrices $M_s^{(3)}$ act on the neutral bilinears as numbers. So $\Phi_q(R)=\zeta_qR^0$ with a
number $\zeta_q$ and a fixed field $R^0$. By (7) and (8)
$\zeta_q\,\mathsf q^0R^0(1+o(1))=S^1+o(1)+e^{-\mathrm i\vartheta_q}\kappa_1\epsilon\,\Phi_q(\bar\Lambda)$.
The part $(1,\frac12)$ gives that $\zeta_q$ converges to a nonzero number, and we take it as one.

*Step 2: one tensor.* Let $T_{\mu;\alpha\dot\alpha}=\bar{\mathsf q}_{\dot\alpha}J_{\mu\alpha}$ and
$\widetilde T_{\mu;\alpha\dot\alpha}=\mathsf q_\alpha\bar J_{\mu\dot\alpha}$. Both are conserved
classes in $\mathcal V_0$, and both have the flux $\mathsf D$ around each $E$. Write
$T_{\mu;\alpha\dot\alpha}=\sum_\nu t^\nu_{\alpha\dot\alpha}T_{\mu\nu}$. By (9) the antisymmetric
part of $T_{\mu\nu}$ is a combination of the self-dual and the antiself-dual part of
$\mathcal F_{\mu\nu}=\partial_\mu R_\nu-\partial_\nu R_\mu$. The antisymmetric part of
$\mathcal C^1$ is $-\frac12\mathcal F$, and $\mathcal C^3$ is the dual of $\mathcal F$. So there
are unique numbers with
$$
    T=a\big(\Theta+y_1\mathcal C^1+y_3\mathcal C^3\big),\qquad\widetilde T=a\big(\widetilde\Theta+\tilde y_1\mathcal C^1+\tilde y_3\mathcal C^3\big),
     \qquad\Theta,\widetilde\Theta\ \text{symmetric}.                                             \tag{19}
$$
$\Theta-\widetilde\Theta$ is symmetric and conserved, and its flux is zero around each $E$. In the
free theory the symmetric conserved fields in $\mathcal V_0$ are the combinations
$x\Theta^F+y\Theta^X$ of the tensors of the two kinds of letters, modulo null fields. If
$\Theta\ne\widetilde\Theta$ a free limit of the difference is of this form. The flux on $\varphi$,
so on $B_1$, gives $y=0$. The flux on $\Lambda$ gives $x=0$, because the free limit of $\Lambda$
is a multiple of $\mathsf q^0B_1$ and contains a letter $F$. This is a contradiction. So
$\widetilde\Theta=\Theta$.

*Step 3: the limit of $\Theta$.* By (19) the flux of $\Theta_{\mu\nu}$ is $a^{-1}\mathsf D_\nu$.
By (8) it tends to $\partial_\nu$ on the limits of $\varphi$ and $\Lambda$. If $|\Phi_q(\Theta)|$
were unbounded, a free limit $x\Theta^F+y\Theta^X$ would have zero flux on $B_1$ and
$\mathsf q^0B_1$, which is impossible. So $\Phi_q(\Theta)$ is bounded, and each limit point has
$x=y=1$, if $\Theta^F,\Theta^X$ are normalized to the flux $\partial_\nu$ on their letters.

*Step 4: the constants.* From Step 1 and (16)
$$
   \mathsf D_{\alpha\dot\alpha}R_{\beta\dot\beta}=T_{\beta\dot\beta;\alpha\dot\alpha}+c'\,\widetilde T_{\beta\dot\beta;\alpha\dot\alpha}
        +\tfrac12\epsilon_{\alpha\beta}\epsilon_{\dot\alpha\dot\beta}(\kappa_2F+\kappa_1\bar F) .                          \tag{20}
$$
By (8) the free limit of the left side is $a\,\partial R^0$. The free limit of the right side is
$a(1+c')\Theta^0$ plus derivatives of $R^0$ and scalars. $\Theta^0$ is independent of these modulo
$\mathcal N^0$. So $c'=-1$. The coefficients of $\mathcal C^1,\mathcal C^3$ do not depend on $q$.
So the antisymmetric part of the limit gives $y_1-\tilde y_1=1$ and $y_3=\tilde y_3$.

By Theorem 1 the parts of $T$ and $\widetilde T$ in the spinor channels are scalars:
$$
   T_{[\beta|\dot\beta;|\alpha]\dot\alpha}=r\epsilon_{\alpha\beta}\bar{\mathsf q}_{\dot\alpha}\bar\Lambda_{\dot\beta}=\tfrac r2\epsilon_{\alpha\beta}\epsilon_{\dot\alpha\dot\beta}\bar F,\qquad
   \widetilde T_{\beta[\dot\beta;|\alpha|\dot\alpha]}=\tfrac{\bar r}2\epsilon_{\alpha\beta}\epsilon_{\dot\alpha\dot\beta}F .                                     \tag{21}
$$
A two-form that is antisymmetric in $\alpha,\beta$ and symmetric in $\dot\alpha,\dot\beta$ is one of
the two dual parts, and the mirrored one is the other. So one dual part is absent in
$T$, and the other in $\widetilde T$: $-\frac12y_1+\varsigma y_3=0$ and
$-\frac12\tilde y_1-\varsigma\tilde y_3=0$ with a sign $\varsigma$. Hence
$y_1=-\tilde y_1=\frac12$ and $y_3=\tilde y_3=\varsigma/4$.

By (3) the scalar part of $\sum t^\mu_{\beta\dot\beta}t^\nu_{\alpha\dot\alpha}T_{\mu\nu}$ is
$-\frac12T_{\mu\mu}\,\epsilon_{\alpha\beta}\epsilon_{\dot\alpha\dot\beta}$. So (21) gives
$T_{\mu\mu}=-r\bar F$ and $\widetilde T_{\mu\mu}=-\bar rF$. With
$\mathcal C^1_{\mu\mu}=-3\,\partial\!\cdot\!R$ this is (18), and the chirality follows from (16).

For $\kappa_1$ apply $\mathsf q_\gamma$ to the first equation of Step 1. By (15) the part
symmetric in $\alpha,\gamma$ vanishes, and $\mathsf q_\gamma J_\alpha$ is symmetric by the proof of
Theorem 1. So with (14)
$$
     \mathsf q_\gamma J_{\beta\dot\beta\alpha}=-\tfrac12\kappa_1a\,\big(\epsilon_{\alpha\beta}\partial_{\gamma\dot\beta}
                 +\epsilon_{\gamma\beta}\partial_{\alpha\dot\beta}\big)\bar\varphi .                             \tag{22}
$$
The part antisymmetric in $\alpha,\beta$ of the right side is
$-\frac34\kappa_1a\,\epsilon_{\alpha\beta}\partial_{\gamma\dot\beta}\bar\varphi$ by (3). That of
the left side is
$r\epsilon_{\alpha\beta}\mathsf q_\gamma\bar\Lambda_{\dot\beta}=ra\,\epsilon_{\alpha\beta}\partial_{\gamma\dot\beta}\bar\varphi$.
Since $\partial\bar\varphi\ne0$, $\kappa_1=-\frac43r$. In the same way
$\bar{\mathsf q}_{\dot\gamma}\bar J_{\beta\dot\beta\dot\alpha}=\frac12\kappa_2a(\epsilon_{\dot\alpha\dot\beta}\partial_{\beta\dot\gamma}+\epsilon_{\dot\gamma\dot\beta}\partial_{\beta\dot\alpha})\varphi$
and $\kappa_2=\frac43\bar r$.

*Step 5: derivatives of $R$.* Insert all this in (20). With (3) the scalar term is
$-\frac14(\kappa_2F+\kappa_1\bar F)\delta_{\mu\nu}=-\frac13(\bar rF-r\bar F)\delta_{\mu\nu}=a\,\partial\!\cdot\!R\,\delta_{\mu\nu}$,
by (18). So
$\mathsf D_\nu R_\mu=a\,\mathcal C^1_{\mu\nu}+a\,\delta_{\mu\nu}\,\partial\!\cdot\!R=a\,\partial_\nu R_\mu$.
On $\varphi,\bar\varphi$ this is Theorem 4 of the action note. $\square$

So the axial bilinears have no logarithm at short distance as a consequence of the algebra and of
the exact conservation. The witness note obtains the same from its window packets.

**Numbers.** The classes do not see the numbers $\omega_\infty(\mathsf q_\alpha O)$. By charge,
inversion and Remark 2 after Theorem 1 of the action note, they are zero for
$\varphi,\bar\varphi,R$. We take $R,\Theta,F,\bar F$ with mean zero. A flux does not see this. For the
charged and the odd fields the mean is zero. Then there are two numbers
$m,\tilde m$ with
$$
   \omega_\infty(\bar{\mathsf q}_{\dot\alpha}J_{\mu\alpha}(g))=m\,t^\mu_{\alpha\dot\alpha}\!\int\!g,\qquad
   \omega_\infty(\mathsf q_\alpha\bar J_{\mu\dot\alpha}(g))=\tilde m\,t^\mu_{\alpha\dot\alpha}\!\int\!g .                     \tag{23}
$$
They add $\frac ma\delta_{\mu\nu}$ to $\Theta_{\mu\nu}$ in the equation for
$\bar{\mathsf q}_{\dot\alpha}J_{\mu\alpha}$ in (17), so $m$ is a vacuum energy. By (21) the
numbers in $\bar{\mathsf q}_{\dot\alpha}\bar\Lambda_{\dot\beta}$ and
$\mathsf q_\alpha\Lambda_\beta$ are fixed by $rN=-4m$ and $\bar r\widetilde N=-4\tilde m$, if
$N,\widetilde N$ are added to $\bar F$ and $F$. The derivation rule (2) holds with these numbers
included. They have dimension four. A flux of a number is zero.

*The two numbers are equal.* For disjoint supports
$\omega_\infty(\bar J_{\mu\dot\alpha}(f)J_{\nu\alpha}(g))$ is invariant under all translations, by
Theorem 1 of the note on translations. By (16) and Theorem 5 of the products note and the paragraph
on distributions after (16), it extends to a distribution on $\mathbb R^4\times\mathbb R^4$ of finite
order, invariant under $a_0\mathbb Z^4$. Its average over the
translations in a cell is an extension that is invariant under $\mathbb R^4$. So it is given by a
distribution $G_{\mu\nu}$ in $z=x-y$ of finite order. Away from $z=0$ it is conserved in both indices. So
$\partial_\mu G_{\mu\nu}$ and $\partial_\nu G_{\mu\nu}$ are finite sums of derivatives of $\delta(z)$. The
terms without a derivative are the fluxes (23), because one can test with a function that is one near
$z=0$. So for each $h\in C_c^\infty(\mathbb R^4)$, with sums over repeated indices,
$$
   G_{\mu\nu}(\partial_\mu h)=m\,t^\nu_{\alpha\dot\alpha}h(0)+\dots,\qquad
   G_{\mu\nu}(\partial_\nu h)=\tilde m\,t^\mu_{\alpha\dot\alpha}h(0)+\dots .                                   \tag{23a}
$$
The dots contain derivatives of $h$ at zero. In the second equation the sign from the order of the two
currents cancels the sign from $\partial^yh(x-y)=-(\partial h)(x-y)$. Put $h=\partial_\nu k$ in the first and
$h=\partial_\mu k$ in the second equation, and sum. The left sides are the same. The terms with one
derivative of $k$ give $m\,t^\nu\partial_\nu k(0)=\tilde m\,t^\mu\partial_\mu k(0)$ for all $k$. Hence
$$
                                    \tilde m=m .                                                   \tag{23b}
$$

We do not show that $m$ vanishes. This is equivalent to a statement on the flux of
$\bar J_{\dot\alpha}$ at infinity around one $J_\alpha$, and it is not a local question.

## 5. Weighted fluxes and small clusters

**Lemma 3.** *Let $\xi(x)=Ax+b$, with $A$ antisymmetric, or $A=1$ if $\Theta_{\mu\mu}=0$. Then
$\Xi_\mu=\sum_\nu\xi_\nu\Theta_{\mu\nu}$ is conserved at separated points. Let $\Theta$ have mean
zero. There is a linear map $A^{\rm c}$ of $V_3$ such that for all bilinears $O$, all $g$, all $f$
equal to one near $\operatorname{supp}g$ and all $W$ separated from $\operatorname{supp}f$*
$$
   \omega^{\rm c}\big([\Xi_\mu(\partial_\mu f)\,O(g)]\,W\big)
       =\omega^{\rm c}\big((\xi_\nu\partial_\nu O+A^{\rm c}O)(g)\,W\big) .                                      \tag{24}
$$
*It commutes with the signed permutations that also act on $A$, and
$\Phi_q(A^{\rm c}O)=A^0\Phi_q(O)+o(1)|\Phi_q(O)|$, where $A^0$ is the flux of
$\sum_\nu(Ax)_\nu\Theta^0_{\mu\nu}$ on the free field at the center.*

*Proof.* The first statement is
$\partial_\mu(\xi_\nu\Theta_{\mu\nu})=\sum A_{\nu\mu}\Theta_{\mu\nu}$. Let $\eta$ be the
convolution of $\max(0,1-|t|)$ with an even smooth probability density with support in
$|t|<\frac12$, and $\chi(y)=\prod_\mu\eta(y_\mu)$. Then
$$
     \sum_{k\in\mathbb Z^4}\chi(y-k)=1,\qquad\sum_{k\in\mathbb Z^4}k\,\chi(y-k)=y .                       \tag{25}
$$
Let $\phi$ be one near $\operatorname{supp}\chi$ and invariant under signed permutations. With
$f_x,\chi_x$ as in (5) of the action note and $\xi(y)=\xi(x)+A(y-x)$ the left side of (24) is the
sum over $x\in a_q\mathbb Z^4$ of two parts. The first has
$\xi_\nu(x)\Theta_{\mu\nu}(\partial_\mu f_x)$. By Theorem 2 it is
$\sum_x\xi_\nu(x)\,\partial_\nu O(\chi_xg)=-O\big(\sum_x\xi_\nu(x)\partial_\nu(\chi_xg)\big)=-O(\partial_\nu(\xi_\nu g))$,
by (25). This is the first term on the right of (24). The second part is
$$
      \sum_x\omega^{\rm c}\big(\big[\Theta_{\mu\nu}\big((A(\cdot-x))_\nu\,\partial_\mu f_x\big)\,O(\chi_xg)\big]W\big) .                \tag{26}
$$
Apply §2 of the action note to this pair. The profile $(A(\cdot-x))_\nu\partial_\mu f_x$ has norm
$Cb_q^5$ without the factor $a_q^{-1}$. By inverse (2) and (10)–(12) of the step note the vectors
of $\Theta$ and $O$ at the levels $s\ge q$ have size at most $CL^{\varepsilon q}$ and
$CL^{-(1-\varepsilon)q}$ at $q$. So the pair has the size $P_q=L^{-(1-2\varepsilon)q}$ in place of
(6) there. The label $\Theta$ is even, so the pair is even, and the readings are those of the case
$w=\frac72$. All other estimates in §2 there are statements on two labels of any of the three
kinds. So (13) there holds, with a vector $v_q\in\mathcal V$ that is independent of $g,W$. There
the label $\Theta$ is the field of a fixed vector with its own mean subtracted. This mean changes
(26) by
$$
      \sum_xe_q(x)\,\omega^{\rm c}\big(O(\chi_xg)\,W\big),\qquad |e_q(x)|\le p_q\,a_q^{14/5-\varepsilon}.      \tag{26a}
$$
The bound on the numbers $e_q(x)$ is (7) of the short-distance note for one label. The field
$O(\chi_xg)$ is $a_q^{1-\varepsilon}$ times a field normalized at the level $q$. By Proposition 1
below with $k=1$, whose proof does not use this lemma, its value is at most
$C_{g,W}a_q^{1-\varepsilon+14/5-\varepsilon}$, uniformly in $x$. There are $Ca_q^{-4}$ points $x$.
So (26a) is at most $C_{g,W}a_q^{13/5-4\varepsilon}$ and tends to zero. The sum (26) does not
depend on $q$, since the left side of (24) and the first part do not. So the classes of $v_q$
converge, as in Theorem 1 there. The limit $A^{\rm c}O$ commutes with the signed permutations,
since $\chi,\phi$ do. By inversion it is in $V_3$, and $\mathcal N\cap V_3=0$. The last statement
is (6) with all profiles scaled, because $(A(x-z_q))_\nu\partial_\mu(f^{(q)})$ has no factor
$a_q$. $\square$

*Free values.* On a letter $X$ the flux of $\sum_\nu(Ax)_\nu\Theta^0_{\mu\nu}$ at the center is
$\frac12\sum_{\rho\sigma}A_{\sigma\rho}\mathsf S_{\rho\sigma}X$ for antisymmetric $A$, with
$\mathsf S_{\rho\sigma}=\frac14[\gamma_\rho,\gamma_\sigma]$, and $\frac32X$ for $A=1$.

**Proposition 1 (small clusters).** *Let $W$ be a word of labels of the three kinds with smooth
profiles, and let $z$ be in a fixed compact set, at a distance at least $\delta_0>0$ from $W$. Let
$F_q=\prod_{i=1}^kO_i^{[q]}(f_i^{(q)})$ with $z_q=z$ and profiles as in Theorem 2 of the
short-distance note. Then for all $q$*
$$
   \boxed{\ |\omega_\infty^{\rm c}(F_q\,;W)|=|\omega_\infty(F_qW)-\omega_\infty(F_q)\,\omega_\infty(W)|\le C_W\,p_q\,a_q^{14/5}\ } .      \tag{27}
$$

*Proof.* We may take $q\ge s_0$ and $L^{-q}$ small, by (16) of the products note. By the proof of
Theorem 2 of the short-distance note $F_q$ is a sum of numbers, at most $p_q$, times the words
$\mathcal W(A)$, where $A$ runs over the subsets of the labels. For $A=\varnothing$ the word is
one, and it drops out of (27). By (8) there $|\omega(\mathcal W(A))|\le p_qa_q^{14/5}$ for
$A\ne\varnothing$. It remains to show
$$
                |\omega_d(\mathcal W(A)\,W)|\le C_W\,p_q\,a_q^{14/5}\qquad(A\neq\varnothing) .                       \tag{28}
$$
Take $A$ to be all $k$ labels. Use cells of a fixed side, so large that $z$ and
$\operatorname{supp}W$ lie in one cell at a distance at least $\delta_0$ from the faces, and put
the reflected images of $\mathcal W(A)W$ in every cell. For a set $I$ of labels let $I_1$ be its
labels from the clusters and $I_2$ those from the words $W$. Let $m_1,m_2$ be the numbers of cells
that occur in $I_1$ and $I_2$, and $m=m_1+m_2$. If $m\ge2$ the set contains labels at a distance
at least $\delta_0$, up to a constant, and its cover is at least $c_0(m-1)L^{19s/20}$ for
$s\ge s_0$, by (13) of the products note. Give $I$ the weight
$$
     \Omega_s(I)=\Omega_s^{\rm cl}(I_1)\cdot r_s^{|I_2|},                                                \tag{29}
$$
where $\Omega^{\rm cl}_s$ is (9) of the short-distance note with $m_1$ in place of $m$, and $r_s$
is (14) of the products note for the labels of $W$. The weight of a union is at most the product
of the weights. Sets with $m=1$ are of one kind. For them (10) of the short-distance note and (15)
of the products note hold. The change of the weight in one step is at most $L^{Cm}$ with $C$
independent of $q$. For $m\ge2$ half of the exponent of the cover pays this and the linear factor
$CL$. So the recursion (11) of the short-distance note closes, with $g_s$ the sum of the two parts
for $m=1$, if the constant in $r_s$ is small and the $r$ of the clusters is an inverse power of
$p_q$. This is for $s\ge s_0$. Below $s_0$ all weights are constant.

*Scalars.* Those of sets $I_1$ in one cell cancel exactly, by the definition of $\mathcal W(A)$.
Those of sets $I_2$ in one cell cost a constant $C_W$ for each cell. Those with $m\ge2$ cost
$Cd^4$ in total. *The density at level zero.* Each term is a product over sets that partition all
labels. Each cell contains all $k$ labels of its cluster. So the product of the weights is at
least $\big(r^k\Lambda_{s_0}\,r_{s_0}^{|W|}\big)^{\#\text{cells}}$. Hence the filled value is at
most $(C_Wr^{-k}\Lambda_{s_0}^{-1})^{\#\text{cells}}$, which is
$(C_Wp_qa_q^{14/5})^{\#\text{cells}}$. The chessboard estimate gives (28), uniformly in $d$ and
$N$. $\square$

By a Fourier series as in §6 of the witness note, (27) extends to smooth functions of all
positions in place of the product of the $f_i$.

## 6. The anomaly is not zero

**Theorem 3.** *$r$, $\bar r$, $F$, $\bar F$, $\mathsf X$ and $\bar{\mathsf X}$ are not zero.*

*Proof.* The reflection of one axis is antilinear, preserves $\mathcal N$ and exchanges $J$ and
$\bar J$ up to a matrix on the spinor index, by Step 2 of the proof of Theorem 4 of the action
note. So it maps the scalar part of $T$ to a nonzero multiple of that of $\widetilde T$, that is
$\bar{\mathsf X}$ to a multiple of $\mathsf X$. Suppose that one of them is zero. Then both are,
and by (18) $\partial\!\cdot\!R=0$ and $\Theta_{\mu\mu}=0$. Take $A=1$ and $b=0$ in Lemma 3. By
charge $\Delta=A^{\rm c}$ maps $U$ to $U$. In the basis of the fields normalized at the level $q$
its matrix tends to three times the identity, since each of the two letters contributes $\frac32$.
The eigenvalues do not depend on $q$. So $\Delta=3+n$ with $n^2=0$.

Let $F(x,y)\ge0$ be smooth, not zero, with support in $K\times K'$ as in Theorem 2 of the witness
note, $F_r(x,y)=F(x/r,y/r)$, and let $G(r)\in U^*\otimes U^*$ be
$G(r)(B\otimes B')=\omega_\infty(BB';F_r)$. Let $f$ be a fixed function in $C_c^\infty$ that is
one near zero. For small $r$ apply (2) and (24) to the two bilinears:
$$
   \omega_\infty\Big(\Theta_{\mu\nu}(x_\nu\partial_\mu f)\,BB';F_r\Big)
      =\omega_\infty\big((x\!\cdot\!\partial B+\Delta B)B';F_r\big)+\omega_\infty\big(B(y\!\cdot\!\partial B'+\Delta B');F_r\big) .        \tag{30}
$$
Here $\omega^{\rm c}=\omega_\infty$ in (24), since $B$ and $B'$ are charged. An integration by
parts gives $-8G-\omega_\infty(BB';(x\!\cdot\!\partial_x+y\!\cdot\!\partial_y)F_r)$ for the terms
with derivatives, and the last expression is $+r\partial_rG$. So the right side is
$r\partial_rG-2G+(n\otimes1+1\otimes n)^TG$. On the left $\Theta$ has mean zero. So this is
$\omega^{\rm c}$ of a cluster of two bilinears with a fixed word, and by (27) it is at most
$C_\varepsilon r^{2+14/5-\varepsilon}$. Indeed, with $a_{q+1}<r\le a_q$, $B$ is $a_q$ times fields
$O^{[q]}$ with coefficients at most $p_q$ on profiles $f^{(q)}$. Put $\widehat G=r^{-2}G$ and
$t=\log\frac1r$. Then
$$
     \partial_t\widehat G=N\widehat G+O(e^{-27t/10}),\qquad N=(n\otimes1+1\otimes n)^T,\quad N^3=0 .              \tag{31}
$$
So $\widehat G=e^{tN}\widehat G_\infty+O(e^{-13t/5})$ with a constant vector $\widehat G_\infty$.
The first term is a polynomial in $t$. By (19) of the witness note $\widehat G\to0$. So
$\widehat G_\infty=0$ and $\widehat G=O(e^{-13t/5})$. But by the same theorem
$t^2\,\widehat G(\mathsf M_+\otimes\mathsf M_-)\to\mathfrak b\,I(F)>0$. This is a contradiction.
$\square$

The proof uses only that the running of the coupling is seen in the charged bilinears. It does not
compute $r$.

## 7. The algebra on the whole multiplet

Let $\mathfrak M$ be the family
$\varphi,\Lambda,F,\bar\varphi,\bar\Lambda,\bar F,R,J,\bar J,\Theta$ and their derivatives.

**Theorem 4.** *$\mathfrak M$ is closed under $\mathsf q_\alpha$ and
$\bar{\mathsf q}_{\dot\alpha}$, and*
$$
      \boxed{\ \{\mathsf q_\alpha,\bar{\mathsf q}_{\dot\alpha}\}=a\,\partial_{\alpha\dot\alpha}\quad\text{on }\mathfrak M\ } .                  \tag{32}
$$
*The fluxes are (13), (14), (16), (17),*
$$
 \begin{aligned}
   \bar{\mathsf q}_{\dot\alpha}F&=2a\,(\slashed\partial\Lambda)_{\dot\alpha},&
   \mathsf q_\gamma J_{\beta\dot\beta\alpha}&=\tfrac{2ra}3\big(\epsilon_{\alpha\beta}\partial_{\gamma\dot\beta}+\epsilon_{\gamma\beta}\partial_{\alpha\dot\beta}\big)\bar\varphi,\\
   \mathsf q_\alpha\bar F&=2a\,(\slashed\partial\bar\Lambda)_\alpha,&
   \bar{\mathsf q}_{\dot\gamma}\bar J_{\beta\dot\beta\dot\alpha}&=\tfrac{2\bar ra}3\big(\epsilon_{\dot\alpha\dot\beta}\partial_{\beta\dot\gamma}+\epsilon_{\dot\gamma\dot\beta}\partial_{\beta\dot\alpha}\big)\varphi,\\
   \mathsf q_\gamma\Theta_{\mu\nu}&=-\tfrac12\sum_\lambda(\mathsf S_{\mu\lambda}\partial_\lambda J_\nu+\mathsf S_{\nu\lambda}\partial_\lambda J_\mu)_\gamma,&
   \bar{\mathsf q}_{\dot\gamma}\Theta_{\mu\nu}&=-\tfrac12\sum_\lambda(\mathsf S_{\mu\lambda}\partial_\lambda\bar J_\nu+\mathsf S_{\nu\lambda}\partial_\lambda\bar J_\mu)_{\dot\gamma}.
 \end{aligned}                                                                                                              \tag{33}
$$

*Proof.* *Step 1: a commutator.* By (15) and the Jacobi identity
$[\mathsf D_{\alpha\dot\alpha},\mathsf q_\beta]=-[\mathsf D_{\beta\dot\alpha},\mathsf q_\alpha]$.
So there are odd operators $\mathsf Z_{\dot\alpha}$ and $\bar{\mathsf Z}_\alpha$ on the products
$E$ with
$$
    [\mathsf D_{\alpha\dot\alpha},\mathsf q_\beta]=\tfrac12\epsilon_{\alpha\beta}\mathsf Z_{\dot\alpha},\qquad
    [\mathsf D_{\alpha\dot\alpha},\bar{\mathsf q}_{\dot\beta}]=\tfrac12\epsilon_{\dot\alpha\dot\beta}\bar{\mathsf Z}_\alpha .              \tag{34}
$$
Put $\mathsf D'=\mathsf D-a\,\partial$. By Theorem 2 it is zero on the six bilinears. Derivatives
commute with all fluxes.

*Step 2: $\Lambda$ and $F$.* By (18) and (16)
$\bar{\mathsf q}\mathsf X=3\,\partial\!\cdot\!(\bar{\mathsf q}R)$. In (17) $\bar J$ is conserved.
The vector $V_{\beta\dot\beta}=\epsilon_{\dot\alpha\dot\beta}\Lambda_\beta$ has
$\partial\!\cdot\!V=-\frac12(\slashed\partial\Lambda)_{\dot\alpha}$, by (3) and (4). So
$\bar{\mathsf q}_{\dot\alpha}\mathsf X=-2\bar r(\slashed\partial\Lambda)_{\dot\alpha}$. Since
$\bar r\ne0$, (18) gives $\bar{\mathsf q}_{\dot\alpha}F=2a(\slashed\partial\Lambda)_{\dot\alpha}$.
Then by (14), (16) and (4)
$$
  \mathsf D_{\alpha\dot\alpha}\Lambda_\beta=a\,\partial_{\beta\dot\alpha}\Lambda_\alpha+a\,\epsilon_{\alpha\beta}(\slashed\partial\Lambda)_{\dot\alpha}
        =a\,\partial_{\alpha\dot\alpha}\Lambda_\beta .
$$
Apply $\mathsf q_\gamma$ to (4). By (16) and (3)
$\mathsf q_\gamma(\slashed\partial\Lambda)_{\dot\alpha}=\frac12\partial_{\gamma\dot\alpha}F$. So
$\mathsf D_{\gamma\dot\alpha}F=\mathsf q_\gamma\bar{\mathsf q}_{\dot\alpha}F=a\,\partial_{\gamma\dot\alpha}F$.
The mirrored equations use $r\ne0$.

*Step 3: the currents.* Apply (34) to $R$. By (17) and Step 2
$$
    \mathsf D'_{\alpha\dot\alpha}J_{\gamma\dot\gamma\beta}=\tfrac12\epsilon_{\alpha\beta}\,\mathsf Z_{\dot\alpha}R_{\gamma\dot\gamma} .               \tag{35}
$$
The part of $J_{\gamma\dot\gamma\beta}$ antisymmetric in $\beta,\gamma$ is a multiple of
$\bar\Lambda$, and there $\mathsf D'=0$. So the contraction of the right side with
$\epsilon^{\beta\gamma}$ is zero. This is a nonzero multiple of
$\mathsf Z_{\dot\alpha}R_{\alpha\dot\gamma}$. So $\mathsf ZR=0$ and $\mathsf D'J=0$. In the same
way $\bar{\mathsf Z}R=0$ and $\mathsf D'\bar J=0$.

*Step 4: the tensor.* $\mathsf D'$ is zero on $\mathcal C^1,\mathcal C^3$. So (34) on $J$ and on
$\bar J$ and (17) give
$$
   a\,\mathsf D'_{\alpha\dot\alpha}\Theta_{\gamma\dot\gamma;\beta\dot\beta}=\tfrac12\epsilon_{\dot\alpha\dot\beta}\,\bar{\mathsf Z}_\alpha J_{\gamma\dot\gamma\beta}
        =\tfrac12\epsilon_{\alpha\beta}\,\mathsf Z_{\dot\alpha}\bar J_{\gamma\dot\gamma\dot\beta} .                                              \tag{36}
$$
So this is $\epsilon_{\alpha\beta}\epsilon_{\dot\alpha\dot\beta}E'_{\gamma\dot\gamma}$ with some
$E'$. $\Theta$ is symmetric under $(\beta\dot\beta)\leftrightarrow(\gamma\dot\gamma)$, and
$\epsilon_{\alpha\beta}\epsilon_{\dot\alpha\dot\beta}E'_{\gamma\dot\gamma}$ has this symmetry only
for $E'=0$. So $\mathsf D'\Theta=0$.

*Step 5: the last line of (33).* By (17), (32) on $J$ and (22)
$\mathsf q_\gamma\bar{\mathsf q}_{\dot\alpha}J_{\mu\alpha}=a\,\partial_{\gamma\dot\alpha}J_{\mu\alpha}-\bar{\mathsf q}_{\dot\alpha}\mathsf q_\gamma J_{\mu\alpha}$,
and the last term is a combination of $\partial\bar\Lambda$. So $\mathsf q_\gamma\Theta$ is a
combination of $\partial J$, with coefficients that do not depend on $r,a$ if $\bar\Lambda$ is
expressed by $J$. It is an identity of first order in the derivatives, modulo
$\partial_\mu J_\mu=0$, and covariant under the complexified rotations. So one generic complex
momentum decides. The checker finds the stated form. $\square$

At a generic momentum $\mathfrak M$ has $12$ even and $12$ odd components: $\varphi,\bar\varphi$,
four of $R$, six of $\Theta$, and six each of $J,\bar J$. The others are combinations. This is the
old multiplet of the supercurrent of Ferrara and Zumino with one chiral anomaly superfield, whose
lowest component is $\varphi$. Here it is found in the four-space functional from the finite
lattice integrals, and not assumed.

**Corollary 1.** *Let $E=\prod_iO_i(g_i)$ with $O_i\in\mathfrak M$ and disjoint supports, $f=1$
near all of them, $f_1=1$ near $\operatorname{supp}f$, $f_2=1$ near
$\bigcup\operatorname{supp}g_i$ with $f=1$ near $\operatorname{supp}f_2$, and $W$ any word
separated from $\operatorname{supp}f_1$. Then*
$$
   \omega_\infty\Big(\big[\bar J_{\nu\dot\alpha}(\partial_\nu f_1)-\bar J_{\nu\dot\alpha}(\partial_\nu f_2)\big]J_{\mu\alpha}(\partial_\mu f)\,E\,W\Big)
       =a\,\omega_\infty\big((\partial_{\alpha\dot\alpha}E)\,W\big) .                                    \tag{37}
$$
*This is an equation of numbers. It holds in $\omega_\infty$, not only in $\omega^{\rm c}$.*

*Proof.* This is (32) with (2), if $\mathsf D_{\alpha\dot\alpha}O(g)$ contains no number. Such a
number is invariant under signed permutations. By inversion and charge it can occur for $R$ only.
Insert the numbers in (20). $T$ and $-\widetilde T$ give
$(m-\tilde m)\sum_\mu t^\mu_{\beta\dot\beta}t^\mu_{\alpha\dot\alpha}$. By $rN=-4m$ and
$\bar r\widetilde N=-4\tilde m$ the last term gives
$\frac83(m-\tilde m)\epsilon_{\alpha\beta}\epsilon_{\dot\alpha\dot\beta}$, which is $-\frac43$ times
the first, by (3). So
$$
   \mathsf D_{\alpha\dot\alpha}R_\lambda(g)=a\,(\partial_{\alpha\dot\alpha}R_\lambda)(g)
          -\tfrac13(m-\tilde m)\,t^\lambda_{\alpha\dot\alpha}\!\int\!g ,                                      \tag{37a}
$$
and the last term is zero by (23b). $\square$

## 8. Rotations

**Theorem 5.** *Let $\mathsf M_{\rho\sigma}$ be the flux of
$M_{\mu;\rho\sigma}=x_\rho\Theta_{\mu\sigma}-x_\sigma\Theta_{\mu\rho}$. It acts on $\mathfrak M$ by*
$$
  \mathsf M_{\rho\sigma}O=(x_\rho\partial_\sigma-x_\sigma\partial_\rho)O+\Sigma_{\rho\sigma}O .                                             \tag{38}
$$
*Here $\Sigma_{\rho\sigma}$ is the generator of the rotations of the $(\rho\sigma)$ plane on the
indices of $O$: zero on $\varphi,\bar\varphi,F,\bar F$, the matrix $\mathsf S_{\rho\sigma}$ on
each spinor index, and $V_\lambda\mapsto\delta_{\rho\lambda}V_\sigma-\delta_{\sigma\lambda}V_\rho$
on each vector index. On all products*
$$
    \boxed{\ [\mathsf M_{\rho\sigma},\mathsf q_\gamma]=(\mathsf S_{\rho\sigma}\mathsf q)_\gamma,\qquad
             [\mathsf M_{\rho\sigma},\bar{\mathsf q}_{\dot\gamma}]=(\mathsf S_{\rho\sigma}\bar{\mathsf q})_{\dot\gamma}\ } .           \tag{39}
$$

*Proof.* *Bilinears.* Lemma 3 with an antisymmetric $A$ gives (38) with a map $A^{\rm c}$ that is
linear in $A$. On $U$ it is a covariant map from two-forms to scalars, so zero. On $R$ it is a
covariant map from two-forms and vectors to vectors. There are two of them, the stated one and the
one with the dual two-form. The coefficients do not depend on the normalization of $R$, so not on
$q$. By Lemma 3 they are the free values, one and zero, because $R^0$ is a bilinear in the
letters.

*The commutator.* By §1 the flux of
$\mathsf q_\gamma M_{\mu;\rho\sigma}=x_\rho\mathsf q_\gamma\Theta_{\mu\sigma}-x_\sigma\mathsf q_\gamma\Theta_{\mu\rho}$
is $[\mathsf q_\gamma,\mathsf M_{\rho\sigma}]$. Insert (33) and move $\partial_\lambda$ to the
profile $x_\rho\partial_\mu f$. In the first term of (33)
$\mathsf S_{\mu\lambda}\partial_\lambda\partial_\mu f=0$. In the second use
$J_\mu(\partial_\mu h)=0$ for $h=x_\rho\partial_\lambda f$, whose support is away from $E$ and
$W$. This gives
$$
  \tfrac12\mathsf S_{\mu\rho}J_\sigma(\partial_\mu f)-\tfrac12\mathsf S_{\sigma\lambda}J_\rho(\partial_\lambda f)
      +\tfrac12\mathsf S_{\sigma\rho}J_\mu(\partial_\mu f)\ -\ (\rho\leftrightarrow\sigma)
      =-\mathsf S_{\rho\sigma}J_\mu(\partial_\mu f) .                                                 \tag{39a}
$$
So $[\mathsf q_\gamma,\mathsf M_{\rho\sigma}]=-(\mathsf S_{\rho\sigma}\mathsf q)_\gamma$, which is
(39).

*The other fields* are obtained from the bilinears by $\mathsf q,\bar{\mathsf q}$. The action of
$\mathsf q$ in Theorems 2 and 4 is covariant under rotations. So (39) carries (38) from
$\varphi,\bar\varphi,R$ to all of $\mathfrak M$. $\square$

So $\mathsf q,\bar{\mathsf q},\partial,\mathsf M$ generate the $N=1$ super-Poincaré algebra on
$\mathfrak M$, with the exact coefficient $a$. On each word it is a finite set of identities
between products at separated points, with all fields renormalized. No number is left out. For
$\mathsf q,\bar{\mathsf q}$ and $\mathsf D$ this is §4 and Corollary 1. The number
$\omega_\infty(\mathsf M_{\rho\sigma}O(g))$ is invariant under translations, because $\mathsf D$ gives none.
So it is a constant tensor times $\int g$, antisymmetric in $\rho\sigma$ and invariant under proper
signed permutations. For $R$ it vanishes by inversion. For $F,\bar F$ and the symmetric $\Theta$ there
is no such tensor. For the other fields it vanishes by charge or parity. Neither the improvement in (17) nor the anomaly changes the algebra. The anomaly breaks dilatations:
$\partial_\mu(x_\nu\Theta_{\mu\nu})=\Theta_{\mu\mu}=\frac12(\mathsf X+\bar{\mathsf X})\ne0$. The
sum is not zero. Otherwise $\bar{\mathsf X}=-\mathsf X$, and by the first two limits in Corollary 2
$r_J\bar r_J\,\mathfrak b=0$. This contradicts Theorem 3 and $\mathfrak b>0$.

## 9. Short distances

**Theorem 6.** *Let $E=\prod_{i=1}^kO_i(g_i)$ with $O_i\in\mathfrak M$ of dimension $w_i$, and
$g_i(x)=f_i((x-z)/r)$, where the $f_i$ have supports in $|x|<1$ with distance at least
$2\delta_1$. Let $w=\sum_i(4-w_i)$. For each $\varepsilon>0$ and $0<r\le1$*
$$
 \begin{aligned}
   &\Big|\sum_i\omega_\infty\big(O_1\cdots(\mathsf M_{\rho\sigma}O_i)\cdots O_k\big)\Big|\le C\,r^{w+14/5-\varepsilon},\qquad
   \Big|\sum_i\pm\omega_\infty\big(O_1\cdots(\mathsf q_\alpha O_i)\cdots O_k\big)\Big|\le C\,r^{w-\frac12+14/5-\varepsilon},\\
   &\Big|\omega_\infty\Big(\prod_i(uO_i)(g_i)\Big)-\omega_\infty\Big(\prod_iO_i(g_i)\Big)\Big|\le C\,r^{w+14/5-\varepsilon}
            \qquad\text{for all }u\in\operatorname{Spin}(4).
 \end{aligned}                                                                                                          \tag{40}
$$
*The same holds for $\bar{\mathsf q}$. The rotation $\mathsf M$ and $u$ are taken about $z$.
Translations are exact: $\omega_\infty(T_vE)=\omega_\infty(E)$ for $v\in\mathbb R^4$.*

*Proof.* Products of currents and bilinears with disjoint supports are invariant under
translations by Theorem 1 of the note on translations, for the fields with their means subtracted.
The other fields of $\mathfrak M$ are fluxes of these by (14)–(17). So the last statement holds.
Let $z=0$ and let $f\in C_c^\infty$ be one near zero. For small $r$ the first sum is
$\omega_\infty(M_{\mu;\rho\sigma}(\partial_\mu f)E)$. The mean of $\Theta$ is zero, so this is
$\omega^{\rm c}$ with a fixed word. By (8) and Theorems 1 and 2 $|\Phi_q(O)|\le p_q$ for all
fields of $\mathfrak M$, with suitable representatives. So $O_i(g_i)$ is $a_q^{4-w_i}$ times a
field $O^{[q]}$ with coefficients at most $p_q$. Now use (27). The second sum is
$\omega_\infty(J_{\mu\alpha}(\partial_\mu f)E)$ with the same estimate, relative to $a_q^{4-w_i}$
for the fields in $E$. This is better than stated by a factor $r^{1/2}$. The numbers (23) have the
relative size $r^4$. For the third line write $u$ as a product of rotations in planes with bounded
angles. Along each of them the derivative of the value is the first sum for the rotated fields and
profiles, whose supports have the same distances. $\square$

**Corollary 2.** *Let $F(x,y)$ and $F_r$ be as in Theorem 2 of the witness note, with $u=x-y$. As
$r\to0$*
$$
 \boxed{\ \begin{aligned}
    \big(\log\tfrac1r\big)^2\,\omega_\infty(\mathsf X\,\bar{\mathsf X};F_r)&\to96\,r_J\bar r_J\,\mathfrak b\int\!\!\int\frac{F(x,y)}{|u|^8}\,\mathrm dx\,\mathrm dy,\\
    \big(\log\tfrac1r\big)^2\,\omega_\infty(\mathsf X\,\mathsf X;F_r)&\to0,\qquad\big(\log\tfrac1r\big)^2\,\omega_\infty(\bar{\mathsf X}\,\bar{\mathsf X};F_r)\to0 .
 \end{aligned}}                                                                                                         \tag{41}
$$
*Here $r_J,\bar r_J$ are the numbers $r,\bar r$ of Theorem 2, and $\mathfrak b$ is that of (19) of
the witness note.*

*Proof.* By (18) it is enough to treat $F,\bar F$ and to multiply by $r_J\bar r_J/a^2$. By (16)
$F$ is a combination of the $\mathsf q_\alpha\Lambda_\beta$. Use the second estimate in (40)
twice, to move the two fluxes from the first field to the second. By (16) $\mathsf q$ is zero on
$F$, and on $\bar F$ it gives (33). With (14) and (4) the result is
$\omega_\infty(F\bar F;F_r)=4a^2\,\omega_\infty(\varphi\bar\varphi;\partial_x^2F_r)+O(r^{14/5-\varepsilon})$.
The checker finds this as the only invariant pairing. Now
$\partial_x^2F_r=r^{-2}(\partial_x^2F)_r$, and (19) of the witness note applies with
$\partial^2|u|^{-6}=24|u|^{-8}$. For $\mathsf X\mathsf X$ write the first $F$ as a flux
$\mathsf q\Lambda$. Since $\mathsf qF=0$, the value is $O(r^{14/5-\varepsilon})$. $\square$

The canonical two-point function of $\Theta$, integrated with $F_r$, tends to a constant. So the
anomaly field has the relative size $(\log1/r)^{-1}$, that of the square of the running coupling.
This agrees with the perturbative form of the anomaly. No perturbation theory is used here.

## 10. What this gives and what it does not

* **E12.2.** The local contact of the supercurrent with each field of $\mathfrak M$ is a
  renormalized field, given by an explicit table with the normalization (17) and with the two
  numbers $r,\bar r$ of the anomaly. The algebra closes on it. For fields outside $\mathfrak M$ we
  only have (15) and the statements of the action note.
* **E13.2.** The contact of $\bar J$ with $J$ is $a$ times the symmetric tensor $\Theta$ plus the
  improvement $\frac12\mathcal C^1+\frac\varsigma4\mathcal C^3$ of the current $R$, plus the
  number (23). Products of several currents at separated points follow from (2).
* **E14.2.** $\Theta$ is a symmetric conserved renormalized field. Its normalization is fixed by
  the translations, and the Ward identities for translations and rotations hold on $\mathfrak M$
  at separated points. The vacuum energy enters as one number $m$, the same in
  $\omega_\infty(\bar{\mathsf q}J)$ and $\omega_\infty(\mathsf q\bar J)$. It is not computed, and it is
  not shown to be zero.
* **E15.2.** The variations under $\mathsf q,\bar{\mathsf q},\partial,\mathsf M$ satisfy the
  consistency identities on $\mathfrak M$. The trace and the divergence of $R$ are one chiral
  multiplet with one complex number for each chirality. We do not identify $r$ with the one-loop
  coefficient.
* **D06.2.** Rotations are an exact local identity on $\mathfrak M$, and products in a small ball
  are rotation invariant up to a power of the size. All anisotropic terms at these distances are
  bounded by this power, for the fields of $\mathfrak M$.

It does not give the following.

* The flux at infinity. $\omega_\infty(\mathsf qE)$ and $\omega_\infty(\mathsf M_{\rho\sigma}E)$
  are not shown to be zero at fixed distances. So we have no operator of the supercharge on a
  Hilbert space, no statement on breaking, no spectrum condition $H\ge|\mathbf P|$, and no global
  rotation invariance.
* Coinciding points. The contacts are defined by fluxes at a distance. The difference to the
  contact in the scheme of the products note is not computed.
* The other currents and the fields of dimension four outside $\mathfrak M$. On them (32) is not
  claimed. For example we do not treat the second current $T_\mu$ of the supercurrent note.
* Gauge variation or elementary fields. All fields are gauge invariant.
* The value of $r$ or of $m$, or uniqueness of the four-space limit.
* Thermal spin. The cluster estimate uses reflections on all axes.

## 11. Finite check

    python3 -I -B -W error check_overlap_supercharge_algebra_dec25.py

The [checker](check_overlap_supercharge_algebra_dec25.py) tests the finite statements.

* The multiplicities in §§2–5 and 8, by characters of the $384$ elements of the double cover.
* The rank $24$ of the readings (11) in charge zero, and $23$ without the reading at $\ell^a_\mu$.
  The rank $16$ in charge two. The symbol of the overlap operator is used.
* The rank of the two-particle amplitudes in Lemma 1. The free conserved tensors: ten couplings of
  two indices, four conserved, two of them symmetric, both traceless and with independent fluxes.
  The six couplings in Theorem 1: four symmetric with three conserved, two antisymmetric with
  none. The flux of $\Phi^+$.
* The free values of the two iterated fluxes, with the coefficients $\frac12$ and $\frac14$.
* The flux, the rotation and the dilatation of one free letter, by integrals over spheres.
* **The closure of the table.** At a random complex momentum and for random $a,r,\bar r$ the
  matrices of $\mathsf q,\bar{\mathsf q}$ on the $24$ coordinates satisfy the algebra to
  $10^{-11}$, including the dependent fields. With a changed coefficient of $\mathcal C^3$, of
  (33) or of $\frac43$ they do not.
* The pairing in Corollary 2, from all bilinear forms that the four charges leave invariant.
* The $40$ relations of Lemma 1 vanish on the two-particle amplitudes of the free theory.
* (39) by partial integration, as an identity that also keeps the term with the divergence of the
  current. The spinor steps in Theorem 4.
* The number $-\frac13$ in (37a). Equation (23b) on all kernels of degree $-3$ that are covariant
  under rotations and conserved in both indices. The identities (25), the exponents in Lemma 3 and in (27),
  and the argument on logarithms after (31).

It does not test an estimate of the packets, a limit, or an interacting integral.

## 12. Review

This is an AI review inside one model family. It is not an independent review and supports no
grade. A second Claude Opus 5.6 agent refereed the draft. It read the note against the pinned
sources, derived the constants in (17)–(22) by hand, and wrote its own programs for the double
cover, the free amplitudes, the fluxes of one letter and the closure of the table.

It found no error that blocks a theorem. It found one gap and one false statement, both repaired.

* In the proof of Lemma 3 the mean of $\Theta$ was discarded with a bound that the sources do not
  give. The argument is now (26a), with Proposition 1.
* The introduction said that the algebra has no remainder, while Corollary 1 of the draft allowed a
  multiple of $m-\tilde m$ for a factor $R$. The referee computed the multiple, $-\frac13$. The proof
  of $\tilde m=m$ in §4 was added after this. The referee checked it, also on kernels that are not
  covariant. They noted that $R$ must have mean zero and that the numbers in the rotations need an
  argument. Both are added. So the statement is now true as it stands.

Seven places were made more precise. The referee took the November inputs and the proofs in the
cited packets as given. It did not test an interacting integral, a limit or a uniform estimate
numerically.

The checker was run on 39 deliberate changes of itself. In the first run two of 30 passed. One
of them showed that the test of (39) compared zero with zero. That test was replaced, and a test
of the relations of Lemma 1 was added. All changes are detected now.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
