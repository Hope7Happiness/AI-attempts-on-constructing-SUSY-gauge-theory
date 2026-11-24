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
