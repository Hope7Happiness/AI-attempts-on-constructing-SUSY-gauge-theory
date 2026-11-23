# The mixed cubic supersymmetry Ward identity

**Proposition.** In four dimensions take the admissible $SU(2)$ links, the cell-blocked adjoint Majorana action, and the gauge action of the [gauge-block construction](gauge_block.md). All statements concern Taylor coefficients about the trivial vacuum. There are translation-invariant, exponentially local transformations, linear and quadratic in the fields, such that for arbitrary off-shell fields

$$
\delta_0 S_2=0,\qquad \delta_0 S_3+\delta_1 S_2=0 .
$$

Here $S_j$ is the homogeneous term of degree $j$ in the gauge plus gluino action, and $\delta_0,\delta_1$ are respectively linear and quadratic in the fields and linear in the constant Grassmann-odd spinor $\xi$. At the free physical pole the commutator recovers the continuum translation modulo gauge transformations and free equations. The proof concerns classical action invariance through cubic order.

## 1. Constructing the companion linear transformation

Use the link variation already fixed by the gluino calculation. In the flat background lift the lattice spinor $\chi$ to $\psi=2L^{-1}\Pi_0^\dagger\chi$, and convolve the four-vector $-(\psi^TC\gamma_\mu\xi)_\mu$ with the multiplier $F(k)=[J(-k)^TJ(k)+z\mathbf1]^{-1}J(-k)^T$, sampling at the link base sites. Here $L=\not\partial+2\Pi_0^\dagger\Pi_0$, $\Pi_0$ is the cell average, $z=k\cdot k$, $C$ is the charge-conjugation matrix and $J$ is the unshifted continuum connection's linearization. The lift and convolution have exponential decay. [Blocked link variation, §§5–6](blocked_gluino.md)

Write $\delta_0 A_\mu(-k)=-\chi(-k)^TC B_\mu(k)\xi$. The entries of $B$ are spin matrices, so $By$ is a spin matrix for any link vector $y$. Let $D$ be the free lattice gluino kernel and $H_g$ the gauge Hessian. For nonzero real $k$ define the gluino variation by

$$
\delta_0\chi(k)=R(k)A(k)\xi,\qquad R(k)=D(k)^{-1}B(k)H_g(k).
$$

We verify analyticity at the origin, which makes the definition local. Write $\gamma\cdot v$ for Clifford multiplication by a vector $v$. The free propagator and the symbol of the link variation have the following exact local forms:

$$
D(k)^{-1}=-\frac{\mathrm i\Pi(k)^2}{z}\,\gamma\cdot k+R_f(k),\qquad
B(k)y=\frac1{\Pi(k)}\,\gamma\cdot(F(-k)^T y)+D(k)B_{\rm reg}(k)y .
$$

The regular matrices $R_f,B_{\rm reg}$ are holomorphic. The first formula is the separated zero image of the propagator. For the second, each nonzero image of the lifted spinor and the correction to its zero image contain a factor $D(-k)\chi(-k)$ with holomorphic coefficient. Transposition uses $D(-k)^TC=CD(k)$, giving the indicated left factor. [Free image division](three_gluino_ward.md)

In the variables $a=J(k)A$, the gauge Hessian is $H_g A=J(-k)^T(\mathbf1+zE)T(k)a$ with $T=z\mathbf1-kk^T$ and $E$ holomorphic. Moreover $F(-k)^T J(-k)^T=\mathbf1+zX(k)$ with $X$ holomorphic, by the definition of $F$. The only prospective pole in $R A/\Pi$ therefore reduces to

$$
-\frac{\mathrm i}{z}(\gamma\cdot k)(\gamma\cdot T a)
=-\mathrm i\big[(\gamma\cdot k)(\gamma\cdot a)-k\cdot a\big].
$$

Every other term is a holomorphic matrix times $T a$. Thus $R$ extends through the origin and has the ordinary field-strength variation at leading order. Away from the origin $D$ is invertible on the real torus. Compactness gives a common complex strip of holomorphy for the periodic $R$, hence exponential decay. The identities $Rq=0$ and $DR=BH_g$ follow from $H_gq=0$ and continuation. The Majorana transpose makes the two fermion variations of $\chi^T CD\chi/2$ equal. The mixed coefficient in $\delta_0 S_2$ is consequently $\chi(-k)^TC(DR-BH_g)A(k)\xi=0$. Transposing this relation also makes $H_g\,\delta_0 A$ a holomorphic multiple of the gluino equation.

## 2. Reduction of the mixed vertex near zero

An equality modulo equations below means that its difference is a sum of vertex tensors with **holomorphic** multipliers of a free external equation, $H_g(k)A(k)$ or $D(k)\chi(k)$. In the variables $a=J(k)A$ and $\chi/\Pi(k)$ these equations are equivalent near zero to $T(k)a$ and $\mathrm i(\gamma\cdot k)\chi/\Pi(k)$. Sections 1 and 6 of the gluino construction give

$$
\delta_0 a_\mu=-\big(\chi/\Pi\big)^T C\gamma_\mu\xi,\qquad
\delta_0(\chi/\Pi)=
-\mathrm i\big[(\gamma\cdot k)(\gamma\cdot a)-k\cdot a\big]\xi
\quad\bmod\text{ free equations}.
$$

For the first equality, $JF=\mathbf1+zX'$ with $X'$ holomorphic and $z\chi$ is a holomorphic multiple of $D\chi$. The momentum on a spinor transpose is the Fourier momentum of that field. Both transformations preserve the equation module by the two quadratic Ward relations in §1.

The cubic fermion action modulo equations is the continuum cubic gluino vertex with potential $a$ and gluino legs $\chi/\Pi$. This follows from the exact polarized Schur derivative. Its two blocking-variation terms already have a coarse gluino equation. Both lifted fermions then reduce to their physical continuum images. Momentum conservation leaves only the physical image of the unshifted reconstructed potential. This reduction remains valid when one gluino is varied into a gauge field because $DR=BH_g$. [Schur derivative and image bounds](three_gluino_ward.md)

For the cubic gauge action at the physical image, the linear shifted connection is $a-K(k)T(k)a$, hence equals $a$ modulo equations. At a nonzero image set $P_l^\perp=\mathbf1-k_l k_l^T/(k_l\cdot k_l)$, holomorphic near $k=0$. The linear shifted field has transverse part

$$
w(k_l) P_l^\perp J(k_l)J(k)^{-1}a
=\frac{w(k_l)}{z}\,P_l^\perp J(k_l)J(k)^{-1}T(k)a .
$$

The equality follows because $J(k)q=\mathrm i k G_0$, $J(k_l)q=\mathrm ik_l G_l$ and $G_0$ is invertible near zero. The coefficient $w(k_l)/z$ is holomorphic by construction. Thus only a pure continuum gradient remains at a nonzero image. The continuum Maxwell equation of each image is itself a holomorphic multiple of the lattice gauge equation.

There are three contributions to the cubic gauge term.

1. The second derivative of the reconstructed or shifted connection pairs with the continuum Maxwell equation of a linear leg in the variation of the quadratic curvature action. This is an equation term by the preceding paragraph, including when that leg is varied into $\delta_0 A$.
2. In the ordinary continuum Yang–Mills cubic vertex a longitudinal leg is a sum of terms proportional to the Maxwell equations of the other two legs. Indeed the infinitesimal gauge identity of the continuum quadratic and cubic actions is $\delta_{\rm grad} S_{g,3}=-\delta_{[a,\,\cdot\,]} S_{g,2}$, obtained by expanding $\delta F=[F,\cdot]$. Consequently all contributions with nonzero images vanish modulo equations. The surviving physical vertex is the continuum cubic one with polarizations $a$. These continuum image reductions converge normally by smoothness of $J$ and the cell bounds.
3. In the positive plaquette term the cubic expression has one linear factor $L_s(k)(q\wedge A)$, where $(q\wedge A)_{\mu\nu}=q_\mu A_\nu-q_\nu A_\mu$. The map $a\mapsto q\wedge J(k)^{-1}a$ kills $k$. Consequently this factor equals $(L_s/z)(q\wedge J^{-1}T a)$ and is an analytic multiple of the gauge equation.

It follows that the mixed lattice variation near zero is congruent to the continuum variation with the ordinary linear supersymmetry transformations. For completeness the continuum mixed cancellation follows directly with $\nabla=\partial+\operatorname{ad}a$ and $F_{\mu\nu}$ its curvature. Take $\delta a_\mu=-\psi^T C\gamma_\mu\xi$ and $\delta\psi=-[\gamma_\mu,\gamma_\nu]F_{\mu\nu}\xi/4$, with both repeated frame labels paired in the Euclidean metric. In $\delta S_g+\delta_\psi S_f$, the one-gamma term in $\gamma_\rho[\gamma_\mu,\gamma_\nu]$ cancels the variation of the gauge action after integration by parts. The three-gamma term is the totally antisymmetric covariant derivative of $F$, zero by the Bianchi identity. At cubic order the remaining nonlinear continuum gluino variation pairs with the free gluino equation. Thus the mixed $\delta_0 S_3$ belongs to the analytic equation module on a neighborhood of the common origin.

## 3. Global periodic correction

Let $r,s$ be the gauge momenta and $h=-r-s$ the fermion momentum. Where $h\ne0$ on the real torus, $D(h)$ has a holomorphic inverse locally. It remains to cover $h=0$, $r=-s\ne0$. Each gauge Hessian has a nonzero three-by-three minor there and has rank at most three throughout a complex neighborhood since $H_g q=0$. It has constant rank three locally. By that minor each gauge leg is, holomorphically, the sum of a multiple of its equation and a pure gauge $q$.

On the two pure gauge legs $Rq=0$ removes both gluino variations of the fermion vertex. For the gauge vertex, differentiate finite lattice gauge invariance of $S_g$ to cubic order. Replacing the first leg by $q$ gives only Hessians acting on the remaining two legs, because the nonlinear part of the link gauge transformation pairs with $\delta S_{g,2}/\delta A$. Those legs are a second pure gauge and $\delta_0 A(\chi)$, respectively. The first Hessian vanishes and the second factors through $D(h)\chi$ by the transposed free Ward equation. This proves local holomorphic factorization at every real momentum pair, including the soft fermion.

The spin, color and direction tensor map that inserts the equations on the respective legs is a holomorphic matrix of finite rank in its domain and codomain dimensions. Its rank may vary. The kernel and image sheaves are coherent. Compactness gives a product of eight thin annuli in $e^{\mathrm ir_\mu},e^{\mathrm is_\mu}$ covered by the preceding factorizations. Cartan's theorem B on this Stein domain gives a global holomorphic preimage of the Ward tensor under the insertion map. Cauchy bounds on smaller annuli give exponential decay in both relative lattice positions. Relabeling the boson legs and using the invertible $C$ produces corrections $\delta_1 A$ of field type $A\chi$ and $\delta_1\chi$ of field type $AA$ with the required negative variation of $S_2$. Averaging the coefficients over constant color rotations preserves the equation. Together with the previously proved $\chi\chi$ correction to $\delta_1\chi$ this proves the full cubic Ward identity. [Three-gluino correction and gluing theorem](three_gluino_ward.md)

## 4. Free algebra and an exact polarization

On the small physical sheet $k\cdot k=0$, a nonzero physical mode satisfies $k\cdot a=0$ and $(\gamma\cdot k)\chi=0$. The two variations of §2 act on $a,\chi/\Pi$ by the continuum formulas. The ordinary Clifford anticommutator and the polarized four-spinor Fierz identity then give the translation multiplier $2\mathrm i\,\zeta^TC(\gamma\cdot k)\xi$ in $[\delta_\xi,\delta_\zeta]$, modulo a gauge polarization in $a$. This polarization is also a lattice gauge direction since $Jq=\mathrm ikG_0$. The calculation proves free on-shell closure on this physical sheet.

For an exact check, take gauge momenta $r=\tau(1,\mathrm i,0,0)$ and $s=\tau(0,0,1,\mathrm i)$, gluino momentum $h=-r-s$, and sufficiently small nonzero $\tau$. Use reconstructed gauge polarizations $(0,0,1,0)$ and $(1,0,0,0)$, continuum gluino polarization $(-1,1,0,0)^T$, and $\xi$ along the fourth spinor basis vector in the project's chiral basis. Strip the common Grassmann and alternating adjoint color factor. The three continuum contributions from varying the gauge cubic, the gluino cubic and the free action by the nonlinear gluino variation are respectively

$$
4\tau,\qquad -4\tau,\qquad 0 .
$$

The lattice calculation of §§1–3 gives the same cancellation on these legs with the indicated physical normalizations. The replay independently derives the continuum cubic contractions and tests the analytic filter identities. [Exact calculation](mixed_ward.py)

This constructs a gauge-invariant regulator and classical variations through cubic order. Higher-order action invariance, interacting closure, the supersymmetry quantum master equation, and the supersymmetric continuum limit are separate existence conditions.
