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

## 5. Two finite sources at positive physical separation

Partition the periodic torus of side $\ell$ into the $81$ cubes of side $\ell/3$ used in the [boundary-phase argument](separated_spin_curvature.md#1-a-lower-bound-at-positive-physical-distance). Take the cube $C$ centered at the origin. Choose smooth real profiles $0\le f,h\le1$ invariant under permutations of the four axes. Take $f=1$ through distance $\ell/24$ from $C$ and $h=1$ at distances between $\ell/12$ and $\ell/4$ from $C$. Choose their supports at positive distance $d$ from one another. Smooth cutoffs with these plateaus exist because the closed sets have distance $\ell/24$.

For either squared kinetic operator $H=K_{1/2}$ or $K_0$, a source $sf$ adds the multiplication operator $sf$ to $H$, where $s>0$ has units of inverse length squared. Use $t>0$ for the strength on $h$. Each log determinant below uses the same local heat subtraction for its four source values. On the original massless gauge probability $\mu_N$, at $g^2=K/\log N$ with fixed $K>0$ and $3\mid N$,

$$
\begin{aligned}
\liminf_{N\to\infty}\mathbb E_{\mu_N}\bigg[
 &\frac14\log
 \frac{\det(K_{1/2}+sf)\det(K_{1/2}+th)}
      {\det K_{1/2}\,\det(K_{1/2}+sf+th)}
 -\log
 \frac{\det(K_0+sf)\det(K_0+th)}
      {\det K_0\,\det(K_0+sf+th)}
 \bigg]\\
 &\hspace{1em}\ge
 \frac{1}{1296\,[1+576/(s\ell^2)]\,[1+36/(t\ell^2)]}.
\end{aligned}
$$

At $s=576/\ell^2$ and $t=36/\ell^2$ the lower bound is $1/5184$. The expectation averages the logarithm at each original gauge field. The probes act on the squared operators. Any term obtained by integrating a local function of the source and its derivatives cancels between the four entries, even if its coefficients depend on the gauge field and on $N$.

**The separated determinant.** At an invertible field let $R=H^{-1}$ and set $X_0=\sqrt f R\sqrt f$, $X_t=\sqrt f(H+th)^{-1}\sqrt f$ on the same section space. Their positive difference is trace class by the resolvent identity, since $\sqrt f R\sqrt h$ has a square-integrable kernel on the separated supports. Normalize this last operator on both ends by putting

$$
 T=(1+sX_0)^{-1/2}\sqrt{st}\,\sqrt f R\sqrt h
                   (1+t\sqrt h R\sqrt h)^{-1/2}.
$$

With $\det_{\rm F}$ the Fredholm determinant of the identity plus a trace-class operator and $\|\cdot\|_{\rm HS}$ the Hilbert–Schmidt norm,

$$
 \|T\|_{\rm HS}^2\ \le \log\frac{\det(H+sf)\det(H+th)}{\det H\,\det(H+sf+th)}
 =-\log\det_{\rm F}(1-TT^\dagger)
 \ \le\ s\operatorname{Tr}(X_0-X_t).
$$

Indeed $1-TT^\dagger=(1+sX_0)^{-1/2}(1+sX_t)(1+sX_0)^{-1/2}\ge(1+s\|X_0\|)^{-1}$. The resolvent formula gives the derivative of the displayed log quotient in $s$ as the trace of $X_0(1+sX_0)^{-1}-X_t(1+sX_t)^{-1}$. Differentiating the heat determinants gives the same trace. All local terms in this difference cancel by separation. Equivalently the mixed variation at intermediate strengths is the squared Hilbert–Schmidt norm of $\sqrt f(H+sf+th)^{-1}\sqrt h$ with the sign of the quotient displayed above. At fixed field the small-time heat kernel between the supports has Gaussian decay, so the mixed variation is absolutely integrable in both heat times. The Fredholm log quotient has the same derivative and vanishes at $s=0$. Summing $-\log(1-x)\ge x$ over the eigenvalues of $TT^\dagger$ proves the lower estimate. Integrating the trace of $s(X_0-X_t)$ against $[1+s(X_t+v(X_0-X_t))]^{-1}$ for $0\le v\le1$ proves the upper estimate.

**Two derivatives of one twisted zero mode.** At every invertible periodic field the family coupled to flat boundary lines has degree-four Chern character of integral $3$. An everywhere invertible family has zero index class. At a phase with a kernel, the numerical index is zero, so there is a normalized twisted Dirac zero mode $\psi$ of each chosen chirality. Write $C_j$ for a translated cube, $j$ its position label, and $f_j,h_j$ for the correspondingly translated profiles. Let $\zeta_j$ decrease linearly from one on $C_j$ to zero at distance $\ell/24$. Let $\chi_j$ equal one through distance $\ell/12$, decrease linearly to zero at distance $\ell/4$, and vanish beyond. A single parallel frame for the flat auxiliary line covers both supports, since the outer coordinate half-width is $5\ell/12$. In this frame extend both cut-off spinors by zero. For the original periodic $D=\not D_{\rm phys}$ their derivatives are

$$
 D(\zeta_j\psi)=\gamma(\mathrm d\zeta_j)\psi,\qquad
 D(\chi_j\psi)=\gamma(\mathrm d\chi_j)\psi .
$$

The first is supported where $f_j=1$, the second where $h_j=1$. Normality and invertibility give $D^\dagger K_{1/2}^{-1}D=1$ on the first Sobolev space. Thus their pairing through the periodic inverse is exactly

$$
 \langle D(\zeta_j\psi),K_{1/2}^{-1}D(\chi_j\psi)\rangle
 =\int \zeta_j\chi_j|\psi|^2\,\mathrm d^4x
 \ \ge\int_{C_j}|\psi|^2\,\mathrm d^4x .
$$

Each derivative paired with itself through that inverse likewise gives the squared norm of its cut-off spinor. In the definition of $T$ take $f_j,h_j$ and restrict to chirality opposite to $\psi$. Apply its operator norm to the two derivative columns after multiplying them by $(1+s\sqrt{f_j} R\sqrt{f_j})^{1/2}/\sqrt s$ and $(1+t\sqrt{h_j} R\sqrt{h_j})^{1/2}/\sqrt t$, respectively. Their squared norms are bounded by

$$
 \left(1+\frac{576}{s\ell^2}\right)
       \int_{\operatorname{dist}(x,C_j)\le\ell/24}|\psi|^2\,\mathrm d^4x,
 \qquad 1+\frac{36}{t\ell^2},
$$

since the two slopes are $24/\ell$ and $6/\ell$. Denote the translated operator on this chirality by $T_j$. Each core mass is at most $\|T_j\|$ times the product of the two column norms. Sum this inequality and apply Cauchy–Schwarz in $j$. Enlarging each core by $\ell/24$ gives multiplicity at most $2^4=16$. Along each coordinate its containing interval has width $5\ell/12$ and the centers have spacing $\ell/3$. The core masses sum to one. Hence

$$
 \sum_{\substack{j\\81\ \mathrm{translated\ cubes}}}\|T_j\|^2
 \ \ge\frac{1}{16[1+576/(s\ell^2)][1+36/(t\ell^2)]}.
$$

The periodic operators and the real profiles intertwine the charge antiunitary of square $-1$. Every nonzero singular value on either chirality has even complex multiplicity. Apply the inequality for both chiralities, use $\|T_j\|_{\rm HS}^2\ge2\|T_j\|^2$ on each, and integrate the sum over fields. The factor four cancels the displayed Majorana factor $1/4$. Translation invariance for $3\mid N$ divides by $81$. This proves the lower bound for the spin term alone at every such cutoff and positive coupling. [Boundary-phase family index](physical_dirac_resolvent.md#4-the-chiral-site-bundle-over-the-four-boundary-phases) · [Craig, Appendix A](https://arxiv.org/html/2610.09093v1#A1) · [Witten, §§2.2–2.3](https://arxiv.org/html/2611.05051v1#S2.SS2)

**The scalar term after gauge integration.** Now use $R=K_0^{-1}$ and let $\lambda_0$ be its kinetic operator's lowest eigenvalue. Split $R=\int_0^\tau e^{-vK_0}\,\mathrm dv+R e^{-\tau K_0}$ at a positive physical heat time $\tau\le\ell^2$. In the second term use that $(1+WW^\dagger)^{-1/2}W$ is a contraction for $W=\sqrt{th}\,R^{1/2}$. The resolvent identity then gives

$$
 \sqrt{\operatorname{Tr}(X_0-X_t)}
 \ \le\sqrt t\int_0^\tau
       \|\sqrt h e^{-vK_0}\sqrt f\|_{\rm HS}\,\mathrm dv
       +\lambda_0^{-1/2}(\operatorname{Tr}e^{-2\tau K_0})^{1/2}.
$$

Unitary parallel transport bounds the covariant heat kernel by the free scalar heat kernel, with color rank three in the trace. The periodic Gaussian gives an upper bound $C_{d/\ell}\ell^2 e^{-d^2/(16\tau)}$ on the time integral and $C(1+\ell^4/\tau^2)$ on the heat trace. For the first bound integrate $C\ell^4 v^{-2}e^{-d^2/(8v)}$ at $0<v\le\tau$. The proven mean of $\lambda_0^{-1}$ is at most $C_K\ell^2/\sqrt{\log N}$. Taking $\tau=d^2/(16\log\log N)$ for sufficiently large $N$, the mean of the scalar log quotient is between zero and $C_{K,d/\ell,s\ell^2,t\ell^2}(1+(\log\log N)^2)/\sqrt{\log N}$. This proves the limit inferior. The same heat split gives a finite mean for the spin log quotient at each fixed gauge cutoff. There the bounded curvature potential in $K_{1/2}$ multiplies the free kernel bound by at most $e^{v\|E_{\rm spin}\|_\infty}$ and the massless quartet bounds $\mathbb E_{\mu_N}\|K_{1/2}^{-1}\|$. Only one power of this inverse enters. [Scalar inverse estimate](local_color_direction.md#5-the-massless-scalar-inverse-and-the-endpoint-of-the-spin-curvature-operator) · [Lowest-quartet weight](separated_gluino_spectrum.md#3-the-massless-probability-at-the-lower-end-of-the-window)

**Each chiral curvature map.** For a spatial potential $sf$, the squared real differential $L_\epsilon^\dagger L_\epsilon+sf$ of §1 complexifies to two copies of $K_{1/2}+sf$ on chirality $-\epsilon$. Its real Jacobian has determinant exponent $1/2$. Thus its log determinant combination for the two profiles equals the chiral combination on $-\epsilon$. The transposition of the first two axes preserves the prescribed profiles and the original massless law and exchanges the two chiralities. Their mean log quotients are therefore equal. After dividing the curvature Jacobian by the Majorana modulus and the scalar determinant, its mean log determinant combination is the expression in the theorem, for either chirality. The argument tests the reconstructed continuum curvature differential on the original ensemble. The Jacobian of a transformation of the compact link variables and the four supercurrent identities still require control. [Permutation action on the original measure](position_space_index.md#8-coordinate-permutations-and-the-ordered-two-point-function) · [Squared operators in Witten's prescription](https://arxiv.org/html/2611.05051v1#S4)

## 6. The massless Jacobian at the central flat orbit

Set both sources to zero. In the common cell heat prescription, the modulus of the curvature Jacobian divided by the Majorana modulus and scalar determinant on each invertible field is

$$
 \frac{(\det K_{1/2})^{1/4}}{\det K_0}.
$$

This follows from §1 for either chirality. At a fixed $N\in3\mathbb N$, take $g\downarrow0$ in the original gauge law. The quotient converges in distribution to

$$
 \frac{4\det Q}{\det[(\operatorname{tr}Q)\mathbf1_3-Q]},
 \qquad Q=X^T X ,
$$

where $X$ is the four-by-three matrix of rescaled constant link logarithms in the [weak-coupling gauge integral](weak_coupling_measure.md#1-the-measure-at-a-central-flat-orbit). Its rows are the orthonormal spacetime components, its columns the orthonormal Pauli components. The limiting law has support $[0,1/2]$. Its lower tail is exactly

$$
 \lim_{\delta\downarrow0}\frac1{\sqrt\delta}
 \lim_{g\downarrow0}\mu_N\!\left\{
          \frac{(\det K_{1/2})^{1/4}}{\det K_0}<\delta\right\}
 =\frac{35}{16}.
$$

**The scalar and spin eigenvalues.** Work in cell units in any of the sixteen central charts. The adjoint connection is the same at all sixteen after removing the center seams. Put $\tau=\sqrt g$ in the links $\exp(\tau X_\mu+\tau^2Y_\mu(i))$, where $i$ is a site and $Y$ is the transverse fluctuation. At first order in $\tau$ the reconstructed connection is closed. Indeed each single-direction constant link family is flat and the derivative is linear. Its periods are those of the constant one-form with components $X_\mu$, by the holonomies of those flat families. The difference is a periodic exact one-form and can be removed to first order by a smooth gauge transformation. In that frame the connection coefficients minus $\tau\operatorname{ad}X_\mu$ have $C^1$ norm at most $C_{N,B}\tau^2$ on every bounded parameter set $B$ for $(X,Y)$, by smooth cell reconstruction. [Constant-link holonomies](constant_quartic.md#2-the-non-abelian-gluino-kernel) · [Craig, Appendix A](https://arxiv.org/html/2610.09093v1#A1)

Compress $K_0$ to the three vacuum scalar constants in an orthonormal constant-section basis. The quadratic form is the inner product of their covariant derivatives. Dividing by $\tau^2$ gives the matrix below in the limit. For $T_i=-\mathrm i\sigma_i/2$, the Pauli color generators, the adjoint action is the ordinary cross product, so

$$
 -\sum_{\substack{\mu=1,\ldots,4\\\mathrm{orthonormal\ axes}}}
       (\operatorname{ad}X_\mu)^2=(\operatorname{tr}Q)\mathbf1_3-Q .
$$

The off-diagonal block from constants to their orthogonal complement has operator norm at most $C_{N,B}\tau^2$, since the divergence of the first-order constant connection vanishes. The complementary scalar block has a fixed positive gap for small $\tau$, by the vacuum Poincaré inequality and bounded perturbation of the covariant derivative. Its elimination at any spectral parameter below half this gap changes the constant block by at most $C'_{N,B}\tau^4$. The three small eigenvalues divided by $\tau^2$ therefore converge, with multiplicities, to the eigenvalues of the displayed matrix.

For the self-adjoint $\mathrm iD$ the twelve vacuum constant spinors have first-order block $\mathrm i\tau d(X)$, where $d(X)=\gamma^\mu\operatorname{ad}X_\mu$. Eliminating their gapped complement changes it by at most $C_{N,B}\tau^2$. For full-rank $X$, the product of the resulting twelve small eigenvalues of $K_{1/2}$ to the power $1/4$, divided by $\tau^6$, tends to $|\det d(X)|^{1/2}=4\det Q$. [Normalized Majorana Pfaffian and its direct calculation](zero_mode_quantum.md#1-the-pfaffian-and-the-partition-function)

Lift the three scalar and twelve spin eigenvalues in these isolated clusters to one when evaluating the complementary determinant quotient. The heat subtractions at time zero are unchanged by this finite-rank change. Replacing one positive eigenvalue by one extracts its exact determinant factor by integrating $(e^{-v}-e^{-v\lambda})/v$ for $v>0$, where $\lambda$ is that eigenvalue. The lifted quotient tends to one. At the vacuum the lifted spin operator is four identical copies of the lifted scalar operator. Around the vacuum the common spectral gap controls large times and the local short-time remainder is uniform at this fixed $N$. [Cell heat prescription](fermion_refinement.md#3-exact-factorization-with-the-coarse-gluino)

In particular, along constant-link paths with the three nonzero entries of $X$ equal to $(1,1,1)$ and $(1,1,2)$ on distinct spacetime and color axes, the source-free quotient tends to $1/2$ and $8/25$ respectively. These are two paths of actual admissible links tending to the same vacuum. A positive continuous multiplier at the vacuum has the same limit on both paths, so it cannot make this quotient constant in the punctured neighborhood.

**Gauge integration and the tail.** The fixed-$N$ weak-coupling theorem gives the limiting probability density of $X$ in Lebesgue measure,

$$
 \frac{4\det Q}{32\sqrt2\,\pi^{13/2}(N^4)^{-9/2}}\,
 \exp\!\left[-\frac{N^4}{4}
          \big((\operatorname{tr}Q)^2-\operatorname{tr}(Q^2)\big)\right].
$$

Every bounded continuous test of the determinant quotient can be passed to this limit. First restrict the rescaled $(X,Y)$ to a compact set on which $Q$ has smallest eigenvalue bounded away from zero. The determinant limit above is uniform there. The weak-coupling tightness estimate and absolute continuity of the limiting density allow these sets to exhaust the mass. This proves convergence in distribution including the transverse modes of the original integral. [Full gauge asymptotics](weak_coupling_measure.md#3-regular-flat-holonomies-and-the-partition-coefficient) · [Krauth, Nicolai and Staudacher](https://arxiv.org/abs/hep-th/9803117)

Write the ordered eigenvalues of $Q$ as $r,rx,rxy$ with $r>0$, $0<x,y<1$. The matrix Lebesgue measure induces constant density on positive symmetric $Q$ in its six independent entries. For example Gram–Schmidt on the three columns in four dimensions gives positive diagonal lengths in its upper triangular factor with powers $3,2,1$ in the radial measure. The change from that triangular factor to $Q$ has the same powers in its Jacobian. Orthogonal diagonalization then gives one factor of each positive eigenvalue difference from the three off-diagonal rotation directions. Its overall coefficient for ordered eigenvalues is $4\pi^6$. Indeed the integral of $e^{-\operatorname{tr}Q}$ in $X$ is $\pi^6$. In successive eigenvalue differences $u,v$ and smallest eigenvalue $w$, the corresponding eigenvalue integral is $\int_{(0,\infty)^3}uv(u+v)e^{-u-2v-3w}\,\mathrm du\,\mathrm dv\,\mathrm dw=1/4$.

The Jacobian to $(r,x,y)$ is $r^2x$. Multiplication by the three differences and by $\det Q$ gives $r^8 x^4 y(1-x)(1-xy)(1-y)$. The radial exponential is $\exp[-N^4r^2 x(1+y+xy)/2]$. Integrate in $r$ using $\Gamma(9/2)=105\sqrt\pi/16$ and divide by the matrix normalization in the preceding density. The quotient and its probability element are respectively

$$
 \frac{4xy}{(1+x)(1+xy)(1+y)},\qquad
 \frac{105}{4}\,
 \frac{(1-x)(1-xy)y(1-y)}
      {\sqrt x\,(1+y+xy)^{9/2}}\,\mathrm dx\,\mathrm dy .
$$

The quotient is positive, and its maximum on the closure is $1/2$ by multiplying the three arithmetic-geometric mean inequalities on the eigenvalue pairs. Values arbitrarily close to zero and to $1/2$ occur on sets of positive probability. The domain is connected. At fixed $y$ the quotient increases strictly in $x$ in the open square, so the law has no atoms.

For each fixed $y>0$ the upper $x$ endpoint where the quotient is below $\delta$, divided by $\delta$, tends to $(1+y)/(4y)$. The quotient is at least $xy/2$, so the integral in $x$ over this event divided by $\sqrt\delta$ is bounded by $C\sqrt y$. Dominated convergence gives the exact coefficient

$$
 \frac{105}{4}\int_0^1\frac{\sqrt y(1-y)}{(1+y)^4}\,\mathrm dy
 =\frac{105}{4}\left[\frac{2z^3}{3(1+z^2)^3}\right]_{z=0}^{z=1}
 =\frac{35}{16},\qquad y=z^2 .
$$

The limiting quotient has finite inverse moment of order $p\ge0$ exactly for $p<1/2$, by integration of this tail. For every $p\ge1/2$, truncating the inverse power at a finite height before applying weak convergence shows that its expectation in the original law tends to $+\infty$ as $g\downarrow0$ at fixed $N$. Here $N$ stays fixed throughout the limit in $g$. Section 5 takes $N$ to infinity at logarithmic coupling. [Exact Pauli and density coefficients](separated_spin_curvature.py)

## 7. The induced change of normalized gauge measure

Write $\mathcal W(D)=(\det K_{1/2})^{1/4}$ for the original massless Majorana modulus. At every gauge spacing and every invertible field, in the cell heat prescription,

$$
 0<\frac{\mathcal W(D)}{\det K_0}\le e^{C N^4} .
$$

Indeed let $v$ be a normalized scalar eigenvector of $K_0$ with eigenvalue $\lambda$ and take the four constant orthonormal spin polarizations. On their products with $v$, the four Rayleigh quotients of $K_{1/2}$ sum to $4\lambda$ because $E_{\rm spin}$ has zero partial spin trace. Apply Jensen's inequality to $e^{-t x}$ in the spectral measure of each product vector and then to the four real Rayleigh quotients. Sum over the scalar eigenbasis to obtain, at every $t>0$,

$$
 \operatorname{Tr}e^{-tK_{1/2}}\ge4\operatorname{Tr}e^{-tK_0}.
$$

Above cell heat time one this difference contributes nonpositively to the log quotient. Below time one the difference after the common heat prescription is bounded in absolute value by $C N^4 t$. This is the cell heat remainder for the two smooth Laplace-type operators with the project's uniform reconstruction bounds. Integration with $\mathrm dt/t$ proves the estimate. At a scalar kernel the parallel adjoint section gives a gluino kernel. The absolute comparison $\mathcal W(D)\le e^{C N^4}\det K_0$ extends there with both sides zero. [Heat remainder and subtraction point](fermion_refinement.md#2-an-extensive-short-time-bound)

Keep normalized fundamental link Haar measure, the original admissibility domain and the gauge exponential $e^{-S_g/g^2}$. With $N$ fixed, replacing the Majorana weight on its support by $|\det L_\epsilon|/\det K_0$ gives a normalized gauge law at a strictly positive limiting total variation distance from the original law. Here $|\det L_\epsilon|$ is the reconstructed curvature Jacobian of §1 on the invertible support. The replacement means multiplying the original density there by $\mathcal W(D)/\det K_0$, with density zero on the original zero-weight set. The upper bound just proved makes that density continuous at a gluino kernel. This operation tests the proposed determinant substitution at the same compact links.

In fact the limiting ratio of the two partition functions, replacement divided by original, is the mean of $4\det Q/\det[(\operatorname{tr}Q)\mathbf1_3-Q]$ in §6. The limiting total variation distance is one half of the mean absolute deviation of that variable divided by its mean. These follow by bounded convergence of the moments under weak convergence, since $e^{C N^4}$ is a fixed bound at fixed $N$. The limiting variable has positive density of probabilities on disjoint intervals and is strictly positive almost surely. These facts put the distance strictly between zero and one.

There is also an exact power for the partition $Z_N^{\rm sc}(g)$ obtained by using $\det K_0$ itself as the weight on the entire admissible domain, including all topological sectors. Write $Z_0(g)$ for the original massless partition and $d=9(N^4-1)$ for the transverse mean-zero dimension at a central flat orbit. Then

$$
 0<\lim_{g\downarrow0}g^{-d-8}Z_N^{\rm sc}(g)<\infty,\qquad
 0<\lim_{g\downarrow0}g\,\frac{Z_N^{\rm sc}(g)}{Z_0(g)}<\infty .
$$

**Contribution of regular flat holonomies.** In the rooted gauge quotient, away from the sixteen central points, the flat locus is a smooth six-dimensional manifold with $d+6$ normal directions. On a compact regular patch the unit-coupling gauge action has positive normal Hessian and a quadratic lower bound. The flat adjoint scalar has exactly one parallel color. Normalize its section $n$ in $L^2$. For a fixed normal vector $u$ at that field $A$, let $\dot A$ denote the derivative of the reconstructed connection in that link direction. In normal coordinates $g u$, its lowest scalar eigenvalue divided by $g^2$ tends to

$$
 \inf_{w\perp n}\|\mathrm d_A w+[\dot A,n]\|_2^2 .
$$

The infimum runs over first Sobolev adjoint scalar sections. To verify the formula, insert $n+g w$ in the covariant derivative form. The derivative term at order $g$ is $\mathrm d_A w+[\dot A,n]$. The scalar Laplacian restricted to $n^\perp$ has a bounded inverse there. Eliminating that block in the eigenvalue equation gives exactly the squared norm after orthogonal projection off the range of $\mathrm d_A$. In detail the subtracted quadratic form is $\langle\mathrm d_A^*[\dot A,n],(K_0|_{n^\perp})^{-1}\mathrm d_A^*[\dot A,n]\rangle$. A smooth gauge change adds a term in this same range. The remaining scalar determinant, with this one eigenvalue lifted to one, tends to its strictly positive flat value by the heat argument of §6. Thus the normal integral divided by $g^{d+8}$ tends to the integral of the displayed quadratic form times that determinant, the rooted Haar density on the patch, and the Gaussian of the normal gauge Hessian. For domination, the neutral trial is bounded by $C g^2|u|^2$ in the energy form, the lifted determinant stays bounded, and $e^{-S_g/g^2}\le e^{-c|u|^2}$ on the patch. [Normal Hessian on the regular flat locus](weak_coupling_measure.md#3-regular-flat-holonomies-and-the-partition-coefficient)

This coefficient is positive on an open set. Take first-direction links $\exp(rT_1)$ with $0<r<\pi/N$ sufficiently small and all other links one. Vary the second-direction links along $T_2$. The first variation of the reconstructed $12$ curvature differs from $r[T_1,T_2]$ by at most $C_N r^2$ in a near-vacuum frame, by polarization of the constant-link curvature coefficient. Its commutator with the parallel color is nonzero since that color tends, up to normalization, to $T_1$. If $[\dot A,n]$ were in the range of $\mathrm d_A$, its covariant exterior derivative would vanish by flatness. That derivative is $[\dot F,n]$. The range is closed by the complementary scalar gap. Tangent vectors to the flat locus give elements in the range by differentiating the parallel section, so the normal component of this variation gives a strictly positive infimum. [Constant-link curvature](constant_quartic.md#1-craigs-connection-to-second-order)

**Contribution near the central points.** Use the central coordinates of the [full gauge integral](weak_coupling_measure.md#2-integration-along-the-nearly-commuting-directions). Let $r$ be the longest of the four constant Pauli rows, measured by its length. In the remaining rows let $z$ collect their six real components perpendicular to that color line, let $Y$ be the transverse mean-zero array, and put $w=|z|+\|Y\|$. The commuting reference along the line has a parallel scalar. Using it as a trial gives the smallest scalar eigenvalue at most $C_N w^2$. Using the three vacuum scalars gives the third eigenvalue at most $C_N(r+w)^2$. The determinant with the low cluster lifted is bounded throughout this chart, hence $\det K_0\le C_N w^2(r+w)^4$.

In the region $r\le\sqrt g$, the constant array has volume at most $C_N g^6$, while $\|Y\|$ has Gaussian scale $g$ by the gauge lower bound. Here $|z|\le\sqrt3 r$. The integral of the scalar determinant with the gauge weight is at most $C_N g^{d+9}$. In $\sqrt g<r<\eta$ the coordinate volume is bounded by $C_N r^5\,\mathrm dr\,\mathrm d^6z\,\mathrm d^dY$ and $S_g\ge c_N(r^2|z|^2+\|Y\|^2)$. Substitute $z=g z'/r$, $Y=gY'$. In the rescaled Gaussian integral $w^2$ costs at most $C_N(g/r)^2$ times a quadratic polynomial in the norms, and $(r+w)^4$ costs at most $C_Nr^4$ times a quartic one. The contribution is at most

$$
 C_N g^{d+8}\int_{\sqrt g}^{\eta} r\,\mathrm dr
 \ \le\ C_N\eta^2g^{d+8}.
$$

Away from all flat neighborhoods the action has a strictly positive minimum on the admissible closure and the scalar heat determinant is bounded above at fixed $N$. Smoothly exhausting the regular flat locus now gives the finite positive first limit. The original partition has a finite positive limit after division by $g^{d+9}$, which proves the second. [Original partition coefficient](weak_coupling_measure.md#3-regular-flat-holonomies-and-the-partition-coefficient)

For the scalar-weighted probability the Laplace transform of $S_g/g^2$ at $u\ge0$ consequently tends to $(1+u)^{-(9N^4-1)/2}$, by replacing $g$ in its partition by $g/\sqrt{1+u}$. The original transform tends to $(1+u)^{-9N^4/2}$. The total variation distance of these two laws on the gauge configurations tends to one. Indeed the scalar-weighted probability of $\mathcal W(D)/\det K_0>\delta$ is at most $Z_0(g)/(\delta Z_N^{\rm sc}(g))$ for each $\delta>0$. Under the original law the limiting probability of this event tends to one as $\delta\downarrow0$ by §6. The measure comparisons in this section hold with $N$ fixed.

## 8. Source-free gluino modes on simultaneous physical refinement

Keep the physical period $\ell$ fixed, $a=\ell/N$, $3\mid N$ and $g^2=K/\log N$ with $K>0$. Fix $D_*>0$ and take $c_{K,D_*}>0$ from the bound $\ell^2\lambda_0\ge c_{K,D_*}\sqrt{\log N}$ outside probability $e^{-D_*N^4}$. At the physical heat time

$$
 \tau_N=\frac{L\ell^2}{\sqrt{\log N}},\qquad
 L=\frac{2[1+\log(384\cdot720^4)]}{c_{K,D_*}},
$$

the following holds on that same event for sufficiently large $N$. For every orthogonal projection $P$ on physical spinors of rank at most $\log N/(720^4L^2)$, including $P=0$,

$$
 \frac14\int_{\tau_N}^{\infty}
 \left(\operatorname{Tr}[(1-P)e^{-tK_{1/2}}]-4\operatorname{Tr}e^{-tK_0}\right)\frac{\mathrm dt}{t}
 \ \ge\ \frac{\log N}{8\cdot720^4 L^2}
                 \int_1^\infty e^{-v}\frac{\mathrm dv}{v}.
$$

For $P=0$ the negative exponential of this integral is precisely the long-time factor of the unsourced curvature-Jacobian quotient. Since $\tau_N/a^2=LN^2/\sqrt{\log N}$ tends to infinity, the original local short-time subtractions are outside this interval. Section 7 bounds the factor by one everywhere. Its mean on the original gauge probability is therefore at most $e^{-D_*N^4}$ plus $N$ to the negative power $[8\cdot720^4L^2]^{-1}\int_1^\infty e^{-v}\,\mathrm dv/v$. The remaining short-time factor is required for the full quotient on this refinement.

**Proof.** In each disjoint ball of radius $180\sqrt{\tau_N}$ the localized index construction gives a chiral orthonormal pair with $\|D u\|^2\le\|u\|^2/\tau_N$ on its span. The columns and their Dirac images are supported in their balls. For large $N$ the radius is less than $\ell/6$. A grid with $\lfloor\ell/(360\sqrt{\tau_N})\rfloor$ centers per coordinate contains at least $\ell^4/(720^4\tau_N^2)$ such balls. Min–max gives at least twice this many complex eigenvalues of $K_{1/2}$ through $1/\tau_N$. For $t\ge\tau_N$, subtracting $P$ leaves heat trace at least $[\ell^4/(720^4\tau_N^2)]e^{-t/\tau_N}$. This also holds for a projection mixing different energies, since its overlap trace with the low spectral projection is bounded by its rank. [Compact chiral pair](local_gluino_mass_response.md#1-a-compact-chiral-trial-spinor-for-every-physical-ball)

By scalar heat domination the four scalar heat traces at time $\tau_N/2$ are at most $12(1+\ell/\sqrt{2\pi\tau_N})^4\le192\ell^4/\tau_N^2$ for $\tau_N\le\ell^2$. The first inequality bounds each one-dimensional Gaussian momentum sum by one plus its full real-line integral. For $t\ge\tau_N$ multiply by $e^{-(t-\tau_N/2)\lambda_0}$. On the stated event $\tau_N\lambda_0\ge Lc_{K,D_*}>2$ and

$$
 192\,e^{t/\tau_N-(t-\tau_N/2)\lambda_0}
 \le192\,e^{1-Lc_{K,D_*}/2}=\frac{1}{2\cdot720^4}.
$$

Subtracting and integrating gives the result.

**The actual site mass insertion.** Let $M$ be the project bound for the gapped cell inverse. Use the original site Dirac matrix $D=2-4B(\not D_f+2B^\dagger B)^{-1}B^\dagger$ in this paragraph, where $\not D_f$ is the reconstructed Dirac operator in cell units and $B$ is the project's covariant site average with Craig's weights. In the same calculation choose disjoint balls of radius $1440M^2\sqrt{\tau_N}$. The sampled trial pairs span a space on which $\|D u\|\le a\|u\|/\sqrt{\tau_N}$, by the [site transfer estimate](local_gluino_mass_response.md#2-transfer-to-the-original-site-operator). On the invertible support, the singular values $s$ of the normal site matrix with $0<s<2$ occur with equal multiplicities in both chiralities. This follows from the skew chiral covariance $D^{-1}-1/2$, whose square in absolute value is $|D|^{-2}-1/4$. Each chirality thus has at least $\ell^4/[(5760M^2)^4\tau_N^2]$ states through $a/\sqrt{\tau_N}<2$. In the original opposite-chirality susceptibility the contribution of these states on one chirality satisfies

$$
 \frac{a^2}{2}
 \sum_{\substack{0<s\le a/\sqrt{\tau_N}\\
                   \mathrm{one\ site\ chirality,\ complex\ multiplicities}}}
       (s^{-2}-1/4)
 \ \ge\ \frac{\ell^4(\tau_N-a^2/4)}{2(5760M^2)^4\tau_N^2}.
$$

The factor $a^2/2$ and the subtraction $1/4$ come from the original Majorana half-trace with its site contact. Integration gives the same lower bound on this part of the massless susceptibility. Saturated kernels add a nonnegative term to the full expectation. On the preceding high-probability event every scalar eigenvalue exceeds $1/\tau_N$. This integrated site test includes coincident positions. [Physical mass coefficient](chiral_pair.md#7-two-original-site-masses-at-fixed-physical-separation)
