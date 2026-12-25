# Continuous translations and a Hilbert space with a nonnegative Hamiltonian in four-space

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D06.2, D07.2, D08 and D12.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 25 December 2026 UTC.
Input main **ec9bb9bec9351cb8e80a39c450b5e7d533bb1683**. Use
[the volume note](overlap_antiperiodic_volume_dec25.md),
blob **d0b834d5678f515f8feec873a7cf4d8c76e14f85**,
[the hierarchy note](overlap_antiperiodic_hierarchy_dec25.md),
blob **d952bce1348f10fc89a440d6ccea41c82a26e0b8**,
[collision §2](overlap_division_collision_dec24.md),
blob **ac6ed47efd644e24705294419e44df5f2dff848e**,
[scalar §§1–2](overlap_division_scalar_dec24.md),
blob **ada8435b94c8e452577f8dfbb943ba1707e3d01c**,
[birth §§1, 3](overlap_division_birth_dec25.md),
blob **170603305e81144c98941902622042c53fb9ad61**,
[inverse §1](overlap_division_inverse_dec24.md),
blob **f12ef0115a40495304f9fa842698258455c299b8**,
[insertions §2](overlap_division_insertions_dec24.md),
blob **580320f6fd4bbbce6466c0472710532b7ed59b82**,
[matching](overlap_division_matching_dec25.md),
blob **061511da4e56bdaf8803377ff2c4d9539ff4e5ce**,
[buffer §3](overlap_gram_buffer_dec25.md),
blob **14c4ebce9b5a33ac1f97f09c6948b71512718cbf**,
and [density §§1–3](overlap_mixed_density_dec25.md),
blob **d9614d156fe8705e2ec60d5159c7d216ebeb1789**.

Spin is antiperiodic on all four axes. The volume note gives a four-space
functional $\omega_\infty$ which is known to be invariant only under
translations by $a_0\mathbb Z^4$, because the renormalization hierarchy has a
grid. We show that on currents and bilinears with **disjoint supports** it is
invariant under all of $\mathbb R^4$, after the bilinear is changed by a periodic
c-number distribution. Reflection positivity then holds at every plane orthogonal
to a coordinate axis. It gives a Hilbert space, an invariant unit vector,
commuting momenta and a Hamiltonian $H\ge0$.

The result is conditional on the packets cited and on their November inputs.
It does not show that the Hilbert space is larger than the vacuum. No grade is
changed here.

## 1. Where the grid enters

A **mark** $O_\alpha(f)$ is one of the 24 currents or six bilinears of density
§1, with a complex profile $f\in C_c^5(\mathbb R^4)$. A **separated word** is a
finite linear combination of ordered products of marks in which the supports of
the profiles of each product are pairwise disjoint. No auxiliary field and no
measured tag occurs. Such a word is defined at each period $d$ and cutoff $N$ by
the birth at $t=N$. By [matching](overlap_division_matching_dec25.md) and
density (1) its limit $\omega_d$ is the same for the delayed births.

At $t=N$ the insertion has four parts.

* *The leading column.* It is $a_N^4\sum_yf(a_Ny)\,\mathsf C\,\Psi(y)$. Here
  $\Psi(y)$ is the raw stencil of
  [insertions §2](overlap_division_insertions_dec24.md) at the microscopic site
  $y$ and $\mathsf C=C_{N,0}$ is one matrix for each parity, $24\times24$ or
  $6\times6$. It does not depend on $y$, because the matrices $M_s$ do not
  depend on the root, by §3 of the hierarchy note.
* *The pair correction* of collision (6)–(9). It contains both profiles at the
  same site $y$.
* *The scalars of degree at least two*, scalar (3). Every subtraction "vanishes if
  the supports of the participating profiles have empty intersection."
* *The degree-one scalar* of scalar §1. It is a number
  $-a_N^4\sum_yf(a_Ny)\,c_N(y)$, present only for bilinears.

On a separated word the second and third parts are zero. The number $c_N(y)$ depends
on the position of $y$ in the cells of the hierarchy. It is invariant under
translations by $a_0\mathbb Z^4$, but not by $a_N\mathbb Z^4$. It is the only place
where the grid enters.

## 2. Continuous translations

For $v\in\mathbb R^4$ let $T_v$ replace every profile $f$ by $f(\cdot-v)$.
Fix $\chi\in C_c^\infty$ with $\sum_{k\in\mathbb Z^4}\chi(\cdot-a_0k)=1$ and
put, for a bilinear,
$$
 \overline O_\alpha(f)=O_\alpha(f)-\omega_\infty(O_\alpha(f))
       +\bar m_\alpha\int f,\qquad
 \bar m_\alpha=a_0^{-4}\,\omega_\infty(O_\alpha(\chi)) .            \tag{1}
$$
For a current $\overline O_\alpha=O_\alpha$, since
$\omega_\infty(O_\alpha(f))=0$ by parity.

**Theorem 1.** For every separated word $F$ in the marks $\overline O$ and every
$v\in\mathbb R^4$
$$
 \boxed{\ \omega_\infty(T_vF)=\omega_\infty(F).\ }                    \tag{2}
$$

*Proof.* The microscopic integral on the torus is invariant under translations
by $a_N\mathbb Z^4$, with the seam signs acting on the field. The stencils
$\Psi(y)$ are translates of each other. So
$e_{d,N}=\omega_{d,N}(\mathsf C\Psi_\alpha(y))$ does not depend on $y$, and
$$
 g_{d,N}(f):=\omega_{d,N}(O_\alpha(f))
     =a_N^4\sum_yf(a_Ny)\,(e_{d,N}-c_N(y)) .
$$
Put $\bar m_{d,N}=a_0^{-4}g_{d,N}(\chi)$. This is the mean of $e_{d,N}-c_N$ over the
sites of a cell of side $a_0$, by the periodicity of $c_N$. So it does not depend
on the choice of $\chi$. Define
$\overline O^{(d,N)}$ by (1) with $g_{d,N},\bar m_{d,N}$ and with the lattice
sum of $f$. Then
$$
 \overline O^{(d,N)}_\alpha(f)=a_N^4\sum_yf(a_Ny)\,
      \big(\mathsf C\Psi_\alpha(y)-e_{d,N}+\bar m_{d,N}\big),
$$
with **no** dependence on the grid. By §1 a separated word in these marks is a
sum of products of translates of fixed stencils. Hence
$\omega_{d,N}(T_vF)=\omega_{d,N}(F)$ exactly, for $v\in a_N\mathbb Z^4$ and $d$
large enough for the supports.

Given $v\in\mathbb R^4$ take $v_N\in a_N\mathbb Z^4$ with $v_N\to v$. The
profiles $f(\cdot-v_N)$ converge to $f(\cdot-v)$ in $C^4$ with supports in one
compact set, and the supports in a product stay disjoint. At fixed $d$ density
(1)–(2) bounds the words by the product of the $C^4$ norms, uniformly in $N$. So
$\omega_{d,N}(T_vF)-\omega_{d,N}(T_{v_N}F)\to0$, and (2) holds for $\omega_d$
with the limits $g_d,\bar m_d$ in (1). As $d\to\infty$ along the subsequence of
volume §4, $g_d(f)\to\omega_\infty(O_\alpha(f))$ and $\bar m_d\to\bar m_\alpha$.
A word in $\overline O$ is a polynomial in these numbers and in words in $O$,
all of which converge. $\square$

The change (1) subtracts from the bilinear a c-number distribution which is
periodic under $a_0\mathbb Z^4$ and has mean zero. It removes the dependence on
the grid and leaves all connected functions at separated
points unchanged. For words with overlapping supports the terms of parts two
and three depend on the grid. Theorem 1 does not cover them. One would first have to
replace them by a translation covariant contact prescription.

The proper signed permutations of volume §4 fix points of
$((\mathbb Z+\frac12)a_0)^4$. They map marks $\overline O$ to marks
$\overline O$, because the rotated $\chi$ is again a partition function as in
(1). Together with (2) they are symmetries of $\omega_\infty$ on separated words
**in the marks** $\overline O$ about every point. Full rotations are not
obtained.

## 3. Reflection at every plane orthogonal to an axis

Let $\Theta_q$ be the reflection of the hierarchy note at the plane $x_4=q$,
with $q\in(\mathbb Z+\frac12)a_0$, and let $T_q$ be the time shift by $q$.
Define $\Theta=T_{-q}\Theta_qT_q$, the reflection at $x_4=0$. On marks it
reflects and conjugates the profile and acts by a fixed matrix on the index
$\alpha$, so it does not depend on $q$. We use
$\omega_\infty(\Theta_qF)=\overline{\omega_\infty(F)}$. For $F$ above the plane
this follows by polarizing volume (1) between $F$ and the empty word. For other
$F$ move the plane, by $\Theta_{q'}=T_{2(q'-q)}\Theta_q$ and the invariance
under $a_0\mathbb Z^4$. Apply it to $O_\alpha(\chi)$. The reflected $\chi$ is
again a partition function, and $\bar m_\alpha$ does not depend on $\chi$. So
the numbers $\bar m_\alpha$ go to their conjugates under the index matrix, and
$\Theta_q$ maps marks $\overline O$ to marks $\overline O$. So does $\Theta$.
Let $\mathcal V_+$ be the space of separated words in $\overline O$ with
supports in the open half space $x_4>0$. For $F,G\in\mathcal V_+$ the product
$(\Theta F)G$ is again separated. Put
$$
 \langle F,G\rangle=\omega_\infty\big((\Theta F)G\big).               \tag{3}
$$
Volume §4 gives $\omega_\infty((\Theta_qG)G)\ge0$ for words $G$ in the half $x_4>q$
at a positive distance from the plane. Take $G=T_qF$. A compact support in the open
half has such a distance. By (2)
$$
 \omega_\infty\big((\Theta F)F\big)=\omega_\infty\big(T_{-q}[(\Theta_qT_qF)\,T_qF]\big)
     =\omega_\infty\big((\Theta_qG)G\big)\ge0
$$
on $\mathcal V_+$, for finite linear combinations and both parities. Words of
opposite parity are orthogonal. Volume §4 on the axis $\mu$ gives the same at the
planes $x_\mu=$ const. Oblique planes are not covered.

## 4. The Hamiltonian

Write $T_t$ for the time shift by $t\ge0$ and $T_{\mathbf x}$ for spatial
shifts. Both map $\mathcal V_+$ to itself. Let $\mathcal H$ be the completion of
$\mathcal V_+$ modulo the null space of (3), and $\Omega$ the class of the empty
word.

**Theorem 2.** There are a self-adjoint operator $H\ge0$ and commuting
self-adjoint operators $\mathbf P=(P_1,P_2,P_3)$ on $\mathcal H$, which commute
with $H$, such that
$$
 \boxed{\ [T_tF]=e^{-tH}[F],\qquad [T_{\mathbf x}F]=e^{-\mathrm i\mathbf x\cdot\mathbf P}[F],
 \qquad H\Omega=\mathbf P\Omega=0,\qquad\|\Omega\|=1 .\ }              \tag{4}
$$

*Proof.* *A bound uniform in the shift.* Let $F\in\mathcal V_+$ be one product.
We claim
$$
 \sup_{\tau\ge0}\big|\omega_\infty\big((\Theta F)\,T_\tau F\big)\big|<\infty . \tag{5}
$$
Take cells of a side $\ell$ much larger than the support of $F$ and of its
reflection. For given $\tau$ choose the offset of the faces so that they avoid
both supports by a fixed margin $\delta$. This is possible, because the faces
orthogonal to one axis meet the two enlarged supports for at most a fraction
$2(w+2\delta+2a_0)/\ell<1$ of the offsets, where $w$ is the width of the
supports. For small $\tau$ or large $\ell$ both may lie in one cell, and (7) of
the volume note applies. Otherwise they are words $A,B$ of definite parity in
two cells. Chessboard (6) there, with the identity in the other cells, and its
(5) give
$$
 |\omega_d(AB)|\le\prod_{\substack{Z\in\{A,B\}}}
     \Big|\omega_d\Big(\prod_{\substack{c'\\\mathrm{cells}}}Z^{(c')}\Big)\Big|^{1/M^4}
   \le\kappa^2\prod_{\substack{\nu\\\mathrm{marks}}}\max(1,\|f_\nu\|_{C^4}),
$$
with $\kappa$ independent of $\tau$ and $d$. This is volume (5) with $s=0$ and
$Y=1$, and $\kappa$ is the maximum over the finitely many subwords. The
reflected word $\Theta F$ is a finite sum of products through the index matrix.
The numbers in (1) are bounded, so (5) holds for the marks $\overline O$. For a
sum $F=\sum_iF_i$ apply the same to each pair $\Theta F_i$, $T_\tau F_j$.

*Contraction.* By (2) and $T_{-t}\Theta=\Theta T_t$ the shift is symmetric:
$\langle F,T_tG\rangle=\langle T_tF,G\rangle$. So
$\|T_tF\|^2=\langle F,T_{2t}F\rangle\le\|F\|\,\|T_{2t}F\|$. Iteration gives
$$
 \|T_tF\|\le\|F\|^{1-2^{-n}}\,\|T_{2^nt}F\|^{2^{-n}},
$$
and $\|T_{2^nt}F\|^2=\langle F,T_{2^{n+1}t}F\rangle$ is bounded in $n$ by (5). Hence
$\|T_tF\|\le\|F\|$. The shift preserves null vectors and extends to a semigroup of
self-adjoint contractions.

*Continuity.* $\|T_tF-F\|^2=\langle F,T_{2t}F\rangle-2\langle F,T_tF\rangle+\langle
F,F\rangle$, where $\langle F,T_tF\rangle$ is real by symmetry. The words
$(\Theta F)T_tF$ are separated with supports at distance bounded below, for
$0\le t\le1$. By (7) of the volume note they depend continuously on $t$. So the
semigroup is strongly continuous, and it is $e^{-tH}$ with $H\ge0$.

*Space.* $\Theta$ commutes with $T_{\mathbf x}$. By (2) $T_{\mathbf x}$
preserves (3) and is invertible, so it is unitary. It is strongly continuous for
the same reason and commutes with $T_t$. Stone's theorem gives $\mathbf P$. The
empty word is invariant under all shifts and $\omega_\infty(1)=1$. $\square$

The classes $[F]$ are dense by construction. This is not cyclicity of $\Omega$ for
an algebra of operators, which is not constructed here. $\mathcal H$ is separable,
because the classes depend continuously on the profiles in the $C^4$ topology on
compact subsets of the open half space. The proper signed permutations of the three
spatial axes, with their lift $U$ to the double cover, satisfy
$S\,\overline U=US$ for $S=C\gamma_4$. So they commute with $\Theta$ on both
parities, act by unitaries and commute with $H$. Every $F\in\mathcal V_+$ can be
shifted back a little, so $[F]=e^{-\varepsilon H}[T_{-\varepsilon}F]$ is an analytic
vector for $H$. For $F,G\in\mathcal V_+$ the function
$t\mapsto\langle F,T_tG\rangle$ is a Laplace transform of a finite complex measure
on $[0,\infty)$ in the energy, and it continues to $\operatorname{Re}t>0$.

## 5. What is not obtained

* **Nontriviality.** Nothing here excludes $\mathcal H=\mathbb C\Omega$. This
  needs a lower bound for a connected function that is uniform in the volume.
* **Lorentz transformations** and the forward cone. Only the discrete rotations of
  the lattice are available.
* **Uniqueness of the vacuum**, clustering, and the choice of an extremal sector.
* **Coincident supports.** Words whose supports meet still have a translation
  covariance under $a_0\mathbb Z^4$ only, by the volume note.
* **Fields as operators**, their domains and locality. $\mathcal H$ is built from
  separated words in the 24 currents and six bilinears. States of words with
  coincident supports, and of auxiliary, gauge or elementary fields, are not in it.
* Uniqueness of the subsequence, and any comparison with thermal boxes.

The map specifies periodic space for this route, so the use of this note for a gate
is a **scope decision**, as in volume §6. On separated words in $\overline O$ it
bears on the translation clause of [D06](../../milestones/catalog.md#d06). For
[D07.2](../../milestones/catalog.md#d07) it adds positivity at all planes orthogonal
to an axis. For [D08](../../milestones/catalog.md#d08) it gives a Hilbert space, an
invariant vector and the translations, without the Lorentz group and without a
representation of the fields. For [D12](../../milestones/catalog.md#d12) it gives a
representation of the translation group with $H\ge0$, without a local algebra, a
cluster property or a choice of sector. None of these gates is completed.

No finite check accompanies this note. The steps are exact symmetries at finite
cutoff and the passage to the limit.

## 6. Review

A separate agent of the same model family as the author read this note and the
cited sections. It found both theorems correct, conditional on the packets. It
asked for the restriction to planes orthogonal to an axis, the restriction of the
rotations to the marks $\overline O$, the reasons for the conjugate numbers in §3
and for the closing statements of §4, and it corrected the statements on
cyclicity and on D12. All are included above. It did not check the estimates
inside the packets, their November inputs, or the proofs of volume (4)–(6).

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
