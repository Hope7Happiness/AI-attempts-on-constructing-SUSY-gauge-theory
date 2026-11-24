# The supercurrent as a variation of chiral curvature

Fix a smooth invertible periodic background $A=\nabla^0$ of the physical adjoint gluino on the flat four-torus. Write $F$ for its real Pauli-valued curvature and $\mathrm d_A^*$ for the adjoint of its exterior covariant derivative in the Euclidean and Pauli metrics. For chirality $\epsilon=\pm1$, $P_\epsilon=(1+\epsilon\gamma_5)/2$, where $\gamma_5$ is the product of the four oriented Hermitian Clifford matrices. For a real two-form $\omega$ put $\omega^{-\epsilon}=(\omega-\epsilon *\omega)/2$, using the oriented Euclidean Hodge star. The identity $\gamma^{12}\gamma_5=-\gamma^{34}$ fixes the sign of this projection. [Spin-curvature convention](self_dual_spectrum.md) · [Physical current and ordered spectator](supercurrent_channels.md#8-the-contact-term-of-the-same-current-at-zero-total-momentum)

## 1. The two real elliptic equations

For every smooth real profile $h$ and each $\epsilon$ there is a unique smooth real adjoint one-form $v_\epsilon$ satisfying

$$
 \mathrm d_A^* v_\epsilon=0,\qquad
 (\mathrm d_Av_\epsilon)^{-\epsilon}=hF^{-\epsilon}.
$$

On the original spinor space this one-form is exactly the insertion

$$
 D^{-1}\big[h\gamma(F)\big]P_\epsilon=\gamma(v_\epsilon)P_\epsilon ,
 \qquad D=\not D_{\rm phys}.
$$

Both sides are maps from constant spinors of chirality $\epsilon$ to adjoint spinor fields of chirality $-\epsilon$. On one-forms $\gamma(v)=\gamma^a v_a$, where $a$ is an abstract cotangent slot, and on two-forms $\gamma(F)=[\gamma^a,\gamma^b]F_{ab}/4$. Tensor indices are raised with the flat metric.

**Proof.** In the parallel spin frame the four complexified one-form components give all two-by-two complex matrices from chirality $\epsilon$ to $-\epsilon$. Their four Clifford matrices are orthonormal for half the trace of the adjoint product on the input chirality. On the target, scalars and two-forms of duality $-\epsilon$ give all endomorphisms of chirality $\epsilon$. For a real scalar $s$ and such a real two-form $\omega$, the same spin trace gives

$$
 \tfrac12\operatorname{tr}_{S_\epsilon}
 [(s+\gamma(\omega))^\dagger(s+\gamma(\omega))]
 =s^2+2|\omega|^2 .
$$

Indeed a unit duality eigenform such as $(\mathrm dx^1\wedge\mathrm dx^2-\epsilon\,\mathrm dx^3\wedge\mathrm dx^4)/\sqrt2$ acts by $\sqrt2\gamma^1\gamma^2$ on this chirality. The scalar and three independent two-form matrices are orthogonal for the real trace pairing; the two-form matrices have zero trace. The real Pauli metric contracts the color factors. The Clifford product rule gives

$$
 D[\gamma(v)P_\epsilon]
 =[-\mathrm d_A^*v+\gamma((\mathrm d_Av)^{-\epsilon})]P_\epsilon .
$$

The complexified map acts on two columns by $D$ from chirality $-\epsilon$ to $\epsilon$. It is an elliptic isomorphism from the first Sobolev space to $L^2$ on this background. In real one-form and two-form coordinates all coefficients are real, so a real right side gives a real solution by uniqueness. Elliptic regularity gives its smoothness.

This identification also reproduces the *gauge weight*. Let $L_\epsilon v=(-\mathrm d_A^*v,(\mathrm d_Av)^{-\epsilon})$ on real one-forms, with the target metric $s^2+2|\omega|^2$ just computed. Its complexification is unitarily equivalent to two copies of $D_{-\epsilon}$. For each $t>0$,

$$
 \operatorname{Tr}_{\mathbb R}e^{-tL_\epsilon^\dagger L_\epsilon}
 =2\operatorname{Tr}_{S_{-\epsilon}} e^{-tD^\dagger D}
 =\operatorname{Tr}_{S_+\oplus S_-} e^{-tD^\dagger D}.
$$

The last equality uses the identical positive singular spectra of the two chiral maps and invertibility. A real heat trace equals the complex trace of its complexification. In gauge-cell units this identifies the entire integrand, including the short-time subtractions, of the original subtracted Majorana logarithm. Its determinant exponent on $L_\epsilon^\dagger L_\epsilon$ is $1/4$. With kernels present, the first equality still holds, and the difference between the first and last traces equals $\dim_{\mathbb C}\ker D_{-\epsilon}-\dim_{\mathbb C}\ker D_\epsilon$. The source-free weight is supported on the invertible set; zero-mode-saturated insertions use the original kernel prescription. [Witten, §2.3](https://arxiv.org/html/2611.05051v1#S2.SS3) · [Subtracted weight and coefficients](fermion_refinement.md#2-an-extensive-short-time-bound)

## 2. The signed physical insertion

Take the ordered Clifford-contracted spectator of the current identity and denote the conditional force matrix by $\mathcal I(f,h)$ for real smooth scalar profiles $f,h$. The two Pauli traces give $2(-1/2)^2=1/2$, and the ordered contraction of the spectator gives $2\gamma(F)$. For the integrated inner product on real adjoint forms write $(\ ,\ )$. In the spin trace $\tfrac12\operatorname{tr}_{S_\epsilon}\gamma(w)^\dagger\gamma(v)=(w,v)$ pointwise for real one-forms with color contracted (using the pointwise inner product here). Hence

$$
\begin{aligned}
 \tfrac14\operatorname{tr}_{S}\mathcal I(f,h)
 &=-\tfrac12\sum_{\substack{\epsilon=\pm1\\\mathrm{chiralities}}}
             ( f\,\mathrm d_A^*F,v_\epsilon)\\
 &=-\int f h |F|^2\,\mathrm d^4x
   -\sum_{\substack{\epsilon=\pm1\\\mathrm{chiralities}}}
            (F^{-\epsilon},\mathrm df\wedge v_\epsilon).
\end{aligned}
$$

Indeed $\mathrm d_A^*F=2\mathrm d_A^*F^{-\epsilon}$ by Bianchi. Integrating this derivative against $fv_\epsilon$ gives the two terms displayed, including their signs. At disjoint supports only the last pairing remains. The untraced force is recovered before the spin trace by multiplying the adjoint of $-f\gamma(\mathrm d_A^*F)$ into $\gamma(v_\epsilon)P_\epsilon$ and adding both input chiralities. All these equalities hold inside the original source-free gauge expectation, at the same cutoff, by the finite two-source formula. [Haar derivative of the same source](supercurrent_link_variation.md#2-the-curvature-force-in-the-same-expectation)

For a normalization test take $A_j=\tau T_j$ in the first three frame directions, $A_4=0$, $T_j=-\mathrm i\sigma_j/2$ in the Pauli basis, and $0<|\tau|<\pi/\ell$. For temporal $h$, set $(v_\epsilon)_j=u_\epsilon T_j$, $(v_\epsilon)_4=0$. The covariant divergence vanishes and the projected two-form equation reduces to

$$
 (2\tau+\epsilon\partial_4)u_\epsilon=\tau^2 h .
$$

At temporal frequency $p=2\pi n/\ell$, $n$ an integer Fourier label, each of the three spatial components of the divergence of $F$ is $-2\tau^3T_j$ in the force convention $\nabla^aF_{ab}$. Thus the normalized trace multiplier per spatial volume is

$$
 -3\tau^5\left(\frac1{2\tau+\mathrm ip}+\frac1{2\tau-\mathrm ip}\right)
 =-\frac{12\tau^6}{p^2+4\tau^2}.
$$

This recovers the independent direct inversion of the full spin-color Dirac symbol, including the zero-frequency value $-3\tau^4$. [Direct temporal calculation](temporal_supercurrent.md#1-the-spin-and-color-contraction) · [Clifford and real-form replay](separated_spin_curvature.py)

## 3. Curvature coordinates and the compact-link integral

On each invertible field this response integrates to an actual local deformation of connections. Fix $p>4$ as a Sobolev exponent, and hold the Coulomb condition at the initial connection $A$. On real $W^{1,p}$ adjoint one-forms $w$ use the map

$$
 w\longmapsto\big(-\mathrm d_A^*w,\ F_{A+w}^{-\epsilon}-F_A^{-\epsilon}\big)
 = L_\epsilon w+\big(0,(w\wedge w)^{-\epsilon}\big).
$$

Here $(w\wedge w)_{ab}=[w_a,w_b]$ with the project's curvature convention. Multiplication into $L^p$ is continuous by the Sobolev embedding. The derivative at zero is an isomorphism $W^{1,p}\to L^p$: the smooth elliptic inverse of §1 has this mapping property by the first-order elliptic estimate and regularity on the compact torus. The inverse function theorem gives a unique sufficiently small $w(t)$ with Coulomb component zero and

$$
 F_{A+w(t)}^{-\epsilon}=e^{t h}F_A^{-\epsilon},\qquad
 w(0)=0,\qquad w'(0)=v_\epsilon .
$$

Smoothness in space follows by elliptic bootstrapping. On the charge-zero bundle the equality of the integrated squared norms of the self-dual and anti-self-dual curvatures follows from Chern–Weil. Consequently for all sufficiently small real $t$ on this branch,

$$
 \tfrac12\|F_{A+w(t)}\|_2^2
      =\int e^{2th}|F_A^{-\epsilon}|^2\,\mathrm d^4x .
$$

The map here acts on the space of continuum connections at fixed cutoff background. A Haar change of variables must act on the finitely many link variables $U$. Its variation of the physical connection is $\mathrm d\nabla^0[\dot U]$ and its action derivative involves the actual $S_g(U)$. Passing this local curvature identity through that change of variables requires estimating the discrepancy in this tangent variation and the derivative of $S_g-\|F\|_2^2/2$ in the signed source integral. [Exact terms in the Haar identity](supercurrent_link_variation.md#2-the-curvature-force-in-the-same-expectation) · [Craig's reconstruction](https://arxiv.org/html/2610.09093v1#A1)

## 4. A local resolvent difference at physical energies

Use the [background kinetic operators](joint_one_loop.md#2-the-logarithmic-coefficient-on-a-curved-background) in physical units. The scalar covariant Laplacian is $K_0=(\nabla^0)^\dagger\nabla^0$ on complex adjoint sections and $K_{1/2}=\not D_{\rm phys}^\dagger\not D_{\rm phys}$ acts on four-component adjoint spinors. In the periodic parallel spin frame $K_{1/2}=K_0+E_{\rm spin}$, with $K_0$ acting identically in each spin component and $E_{\rm spin}$ Clifford multiplication by curvature. Use $\operatorname{tr}_S$ for the partial trace over these four spin components. At any smooth background and any positive physical measurement mass $m$ the following is a positive trace-class operator on adjoint sections:

$$
\begin{aligned}
&\operatorname{tr}_S(K_{1/2}+m^2)^{-1}-4(K_0+m^2)^{-1}\\
&=\operatorname{tr}_S\left[(K_0+m^2)^{-1}E_{\rm spin}
(K_{1/2}+m^2)^{-1}E_{\rm spin}(K_0+m^2)^{-1}\right]\ \ge0 .
\end{aligned}
$$

Indeed two resolvent identities leave a term linear in $E_{\rm spin}$, whose partial trace is exactly zero because each Clifford two-form has zero spin trace. The remaining operator inside the trace is a positive square. Each of its three resolvents has summable cubes of singular values on a smooth compact four-torus, by the second-order elliptic heat bound $Ct^{-2}$ at small positive $t$. Hölder for trace ideals gives the claim. At invertible gluino backgrounds this also holds at $m=0$. A parallel adjoint scalar would produce a zero gluino by multiplication by a constant periodic spinor, so $K_0$ is then invertible. In particular the difference can be measured without an additional short-time cutoff.

Fix a nonnegative physical profile $f\le1$ equal to one on a ball of radius $0<R<\ell/6$. Write $\lambda_0$ for the lowest physical eigenvalue of $K_0$. For any invertible background with $\lambda_0>\max(16m^2,(2880/R)^2)$,

$$
\operatorname{Tr}\!\left[
\sqrt f\,\big\{\operatorname{tr}_S(K_{1/2}+m^2)^{-1}
                 -4(K_0+m^2)^{-1}\big\}\sqrt f\right]
\ \ge\ \frac{4R^4\lambda_0}{2880^4}.
$$

**Proof.** The positive-square identity also holds on each of the two chiralities with scalar factor two. An inscribed cube of side $R$ contains $\lfloor R/(2r)\rfloor^4$ disjoint open balls of radius $r$ when $r\le R/4$. Each carries a definite-chirality unit spinor $\psi$ supported inside it with $\|\not D_{\rm phys}\psi\|\le180/r$, by the [localized relative-index construction](local_gluino_mass_response.md#1-a-compact-chiral-trial-spinor-for-every-physical-ball). For that chirality take the scalar-space orthogonal projection onto the span of the two spin components of $\psi$. Its rank is at most two, and its lift to the two spin components contains $\psi$. The trace of the gluino resolvent on that lift is at least its expectation on $\psi$, hence at least $(m^2+(180/r)^2)^{-1}$ by spectral Cauchy–Schwarz. The scalar trace on the projection, with its spin factor two, is at most $4/(m^2+\lambda_0)$. For each chirality the projections from different balls are orthogonal and their sum is at most the position multiplier $f$. Applying positivity of the chiral difference before taking traces therefore bounds the local response below by the number of balls times

$$
\left[\frac1{m^2+(180/r)^2}-\frac4{m^2+\lambda_0}\right]_+ .
$$

Here the bracket denotes the positive part. Take $r=720/\sqrt{\lambda_0}$. The first denominator is at most $\lambda_0/8$, the second at least $\lambda_0$, and the count is at least $(R/(4r))^4$. This gives the displayed bound.

**The original gauge probability.** Let $3\mid N$, $g^2=K/\log N$ with $K>0$, and fix $m_*>0$. For any $D_*>0$, with probability at least $1-e^{-D_*N^4}$ one has $\ell^2\lambda_0\ge c_{K,D_*}\sqrt{\log N}$ under the compact massless gluino law for all sufficiently large $N$. Applying the fieldwise bound on that event, simultaneously for $0\le m\le m_*$, gives

$$
\mathbb E_{g,0}\operatorname{Tr}\!\left[
\sqrt f\,\big\{\operatorname{tr}_S(K_{1/2}+m^2)^{-1}
                 -4(K_0+m^2)^{-1}\big\}\sqrt f\right]
\ \ge\
\frac{4c_{K,D_*}R^4}{2880^4\ell^2}
(1-e^{-D_*N^4})\sqrt{\log N}.
$$

At $m=0$ the expectation is over the invertible support of the source-free law. It is finite at each fixed gauge cutoff. To see this, bound the positive local trace by its full trace with $f=1$. In the twice-iterated heat Duhamel formula the linear term vanishes under the partial spin trace. At time $0<t\le1$ the second-order simplex has area $t^2/2$. In each product of three heat factors, one time is at least $t/3$, giving trace norm at most $C_Nt^{-2}$, and the other factors are bounded. The curvature is bounded at this fixed cutoff. Thus the heat-trace difference is absolutely integrable down to zero. Above time one its integral is bounded above by $\operatorname{Tr}e^{-K_{1/2}}$ divided by the least gluino eigenvalue squared. That inverse square is integrable under the massless weight by the lowest quartet, with a cutoff-dependent bound. For each invertible field integration gives the full resolvent trace by the same Duhamel estimate and the positive spectral gaps. [Scalar gap in the massless gauge integral](local_color_direction.md#4-the-scalar-laplacian-of-the-physical-gluino-connection) · [Lowest-quartet weight](separated_gluino_spectrum.md#3-the-massless-probability-at-the-lower-end-of-the-window)

**Jacobian of the curvature coordinates.** On the invertible support, the real squared differential $L_\epsilon^\dagger L_\epsilon$ of §1 and $K_{1/2}$ have identical full heat traces. Give both squared operators and the scalar determinant the same positive squared measurement mass $u$. The change from $u_1$ to $u_2>u_1$ in the log of the regularized modulus of the curvature Jacobian, divided by the Majorana modulus and the scalar determinant, is

$$
\begin{aligned}
&\frac14\int_0^\infty
  (e^{-u_1t}-e^{-u_2t})
  [\operatorname{Tr}e^{-tK_{1/2}}-4\operatorname{Tr}e^{-tK_0}]
                  \frac{\mathrm dt}{t}\\
&=\frac14\int_{u_1}^{u_2}
 \operatorname{Tr}\big[\operatorname{tr}_S(K_{1/2}+u)^{-1}
                         -4(K_0+u)^{-1}\big]\,\mathrm du .
\end{aligned}
$$

Here the Jacobian of a real linear change uses determinant exponent $1/2$ on its square. The Majorana factor uses $1/4$ and the scalar determinant uses exponent one. The displayed mass difference fixes the additive constant and cancels the remaining mass-independent short-time term. The heat estimate just proved justifies the integration, also for $u_1=0$ on an invertible field. Its mean on the original massless gauge law is bounded below by the preceding local bound times $(u_2-u_1)/4$ for $u_2\le m_*^2$, since the global positive trace dominates the local one. The comparison concerns the reconstructed elliptic operators with a measurement mass. The physical change of compact link variables and its Haar Jacobian still enter the Ward equation in §3.
