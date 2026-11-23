# The exact untwisted quantum integral of the constant modes

Retain only constant Fourier modes **before** quantizing four-dimensional pure $\mathcal N=1$, $SU(2)$ Yang–Mills. This gives the dimensionally reduced matrix integral. It keeps all four supersymmetry generators. Loops of nonconstant four-dimensional fields are absent from this integral. [Krauth–Nicolai–Staudacher, Eqs. (1), (16), (23)](https://arxiv.org/abs/hep-th/9803117)

## 1. The Pfaffian and the partition function

Arrange the real constant gauge potentials into a $4$-by-$3$ matrix $A$, with rows the orthonormal spacetime components and columns the Pauli color components for $T_i=-\mathrm i\sigma_i/2$. Let $Q=A^T A$ be its color Gram matrix. Put $s=|\Lambda|/g^2$ for the coefficient of the unit-cell action on $|\Lambda|$ cells and set $\hbar=1$ in this integral. The bosonic exponent is $-s[(\operatorname{tr}Q)^2-\operatorname{tr}(Q^2)]/4$. Use the existing spin pairing $C$ extended by the identity in color and the constant Dirac matrix $d(A)=\gamma^\mu\operatorname{ad}(A_\mu)$. The Berezin orientation divides the Pfaffian by $\operatorname{Pf}C$.

The Pfaffian is invariant under proper spacetime and adjoint color rotations. A singular-value decomposition reduces $A$ to three signed diagonal entries. The spare fourth spacetime axis allows any one of their signs to be reversed by a proper rotation. Their Pfaffian polynomial thus has degree three in the three squared entries. When only $x,y$ on the first two axes remain, left multiplication of $d(A)$ by $\gamma_1$ gives $x\operatorname{ad}T_1+y\gamma_1\gamma_2\operatorname{ad}T_2$. In either spin eigenspace of $\gamma_1\gamma_2$ this is a skew $3$-by-$3$ color matrix, hence singular. The polynomial is divisible by each squared entry and has their product as its only monomial. At the three unit entries the determinant is $16$. The Pfaffian ratio is positive there, since $m+d(A)$ has positive determinant for $m>0$ by its paired imaginary eigenvalues and the ratio has positive sign at large $m$. The $m\downarrow0$ limit fixes the sign and yields

$$
\frac{\operatorname{Pf}(s C d(A))}{\operatorname{Pf}C}=4s^6\det Q .
$$

This also recovers the double-epsilon contraction in Eq. (16) of Krauth–Nicolai–Staudacher. The replay expands the Pfaffian on all twelve commuting entries of $A$. [Constant spectrum](constant_quartic.md) · [Exact polynomial check](zero_mode_quantum.py)

Write $u,v,w\in\mathbb R^4$ for the three color columns. Let $a=|u\wedge v|^2$ and $T=|u|^2+|v|^2$. At linearly independent $u,v$, $\det Q=a|w_\perp|^2$, where $w_\perp$ is the projection onto their two-dimensional orthogonal complement. The part of the bosonic exponent depending on $w$ is $-s w^T K w/2$ with $K=T\mathbf1-uu^T-vv^T$. The eigenvalues on the orthogonal complement are both $T$ and the determinant on the span of $u,v$ is $a$. Therefore

$$
\int_{\mathbb R^4}\det Q\,e^{-s w^TKw/2}\,\mathrm d^4 w
=a\,\frac{(2\pi/s)^2}{T\sqrt a}\frac{2}{sT}
=\frac{8\pi^2\sqrt a}{s^3T^2}.
$$

For the remaining columns use $x=|u|^2$, $y=u\cdot v$, $z=|v|^2$. Align the first axis with $u$ and the transverse part of $v$ with a direction on the unit two-sphere. Radial measures $2\pi^2 |u|^3\,\mathrm d|u|$ and $4\pi |v_\perp|^2\,\mathrm d|v_\perp|$ give the Gram measure $2\pi^3\sqrt{xz-y^2}\,\mathrm dx\,\mathrm dy\,\mathrm dz$. At fixed $T=x+z$ the polar coordinates of $((x-z)/2,y)$ give $\pi\,\mathrm da$ after angular integration, with $0<a<T^2/4$. The density is nonnegative, so the integration order below is valid prior to proving finiteness. For Lebesgue measure on the twelve gauge entries the result after the Berezin integral is

$$
\begin{aligned}
Z_{\rm Lebesgue}
 &=4s^6\,\frac{16\pi^6}{s^3}
 \int_0^\infty\frac{\mathrm dT}{T^2}\int_0^{T^2/4} a e^{-sa/2}\,\mathrm da\\
 &=32\pi^6 s^3\int_0^\infty a^{1/2}e^{-sa/2}\,\mathrm da
 =32\sqrt2\,\pi^{13/2}s^{3/2}.
\end{aligned}
$$

At $s=1$ with the published measure $\mathrm dA_\mu^i/\sqrt{2\pi}$ for each real entry this is exactly $Z_{4,2}=\sqrt{8\pi}/4$, in their notation. No gauge-orbit volume is divided out in Eq. (1) of that paper. [Published integral](https://arxiv.org/abs/hep-th/9803117)

## 2. The flat-direction moment

The same positive integral gives the density of $T$ as

$$
p_s(T)=4\sqrt{\frac{2}{\pi s}}\,
\frac{1-(1+sT^2/8)e^{-sT^2/8}}{T^2}\qquad(T>0).
$$

Inserting $T^p$ before interchanging the two integrals yields, for real $-3<p<1$,

$$
\mathbb E(T^p)=
\frac{(8/s)^{p/2}}{1-p}\,
\frac{\Gamma((p+3)/2)}{\Gamma(3/2)},\qquad
\lim_{T\to\infty}T^2p_s(T)=4\sqrt{\frac{2}{\pi s}} .
$$

In particular $\mathbb E(T)=+\infty$. The gauge-invariant squared gauge-field norm $\operatorname{tr}Q$ dominates $T$ and has infinite expectation. The integral therefore exhibits both a finite nonzero normalization and the failure of a quadratic large-field moment in the reduced theory. [Eigenvalue tails in reduced Yang–Mills integrals](https://arxiv.org/abs/hep-th/9902113)

## 3. Exact quantum master equation after Gaussian blocking

Use the minimal continuum BV action of the [four-dimensional construction](joint_bv.md), restricted to constant fields with the corresponding dual antifields. With ordinary duals to the constant coordinates, a constant fine antifield density is its dual coefficient divided by $|\Lambda|$. Keep the constant gauge ghost $c$, its antifield and the rigid ghosts as external variables. Gauge transformations act by global conjugation. The reduced physical variables $\phi=(A,\lambda)$ are the twelve real gauge coefficients and twelve independent odd gluino coefficients.

At constant data the Euler derivatives are constant and the spacetime derivatives vanish. Pairing the constant field with its dual then reproduces the integrated continuum bracket and proves the reduced classical master equation. The flat-coordinate BV Laplacian of the reduced master action vanishes. The diagonal derivatives of the gauge and gluino variations give traces of adjoint generators. The gauge-ghost derivative of the Lie bracket has the same zero trace. The two physical supersymmetry variations exchange the field species. The quadratic gluino-antifield term has no gluino field on which the other derivative could act. Thus the fine action already obeys the quantum master equation for every real $\hbar>0$. [Continuum source terms and Slavnov identity](https://arxiv.org/abs/hep-th/9507045)

Add an independent physical copy with fields $w$ and their antifields, and the Gaussian action $G(w)=3s\|w_A\|^2+s\,w_\lambda^T Cw_\lambda$. It obeys the master equation since it is antifield-independent. Under the unit-Berezinian linear BV change $v=w+\phi$, the conjugate covectors obey $\phi^*_{\rm old}=\phi^*_{\rm new}+v^*$ and $w^*=v^*$. Restrict to $\phi^*_{\rm new}=0$ and integrate the fine physical fields. With the same fixed Berezin orientation the resulting density is

$$
e^{-W(v,v^*,c,c^*)/\hbar}
=\int\mathrm dA\,\mathrm d\lambda\
\exp\!\left[-\frac{S_{\rm red,BV}(\phi,v^*,c,c^*)+G(v-\phi)}{\hbar}\right].
$$

The rigid ghosts are suppressed in the arguments. For each real $v_A$, with external ghosts and antifields expanded about zero, every coefficient is bounded after Berezin integration by an integrable polynomial times $\exp[-3s\|A-v_A\|^2/\hbar]$. Differentiation in external variables is legitimate. With all odd variables, ghosts and antifields set to zero, the integrand contains the Pfaffian of $C(2+d(A))$ with positive orientation and a strictly positive real bosonic weight. Its determinant is positive for every $A$, so the density has positive body and defines $W$ everywhere on the real coarse gauge space with formal source dependence.

Let $\Delta_{v,c}$ be the flat BV Laplacian pairing the coarse physical fields and the external gauge ghost with their respective antifields. In the coordinates before fine integration the product density is annihilated by $\hbar(\Delta_{\phi}+\Delta_{v,c})+2(\epsilon\sigma^\mu\bar\epsilon)\partial_{\xi^\mu}$, using the source translation-ghost variation. The integral of $\Delta_\phi$ vanishes by ordinary and Berezin integration by parts with the Gaussian bound at the bosonic boundary. Taking the logarithm gives

$$
\boxed{\tfrac12(W,W)_{v,c}-2(\epsilon\sigma^\mu\bar\epsilon)\partial_{\xi^\mu}W-\hbar\Delta_{v,c}W=0 .}
$$

For the physical normalization take the coarse Berezin integral first at each fixed $v_A$. Translation of $v_\lambda$ removes $\lambda$ from its Gaussian, and the remaining physical Pfaffian is $4s^6\det Q$ at $\hbar=1$. The coarse bosonic marginal is now a positive Gaussian convolution of the integrable density in §1. Dividing by the field-independent Gaussian integral recovers the published $Z_{4,2}$. For smooth insertions compactly supported in the bosonic variables, integration by parts gives the physical Ward identities because both chiralities of the reduced supersymmetry variation preserve the action and have zero divergence. The theorem quantizes the interacting constant modes. Including nonconstant virtual modes is necessary for a four-dimensional quantum master action. [Four-dimensional one-loop curvature term](joint_one_loop.md)
