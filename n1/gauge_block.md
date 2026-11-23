# From the published cell block to a gauge action

Take lattice spacing one. For continuum momentum $k$, write $z=k\cdot k$ using the Euclidean bilinear form, continued without conjugation at complex momentum. Lattice fibers have continuum momenta $k_l=k+2\pi l$ for $l\in\mathbb Z^4$. The unit-cell averaging factor is $\Pi(k)=\prod_{\mu=1}^4 2\sin(k_\mu/2)/k_\mu$, with value one for a vanishing component. Direction labels $\mu$ refer to the four oriented coordinate axes.

## 1. Reproducing the scalar and link blocks

A Gaussian continuum scalar with inverse propagator $k\cdot k$, averaged into unit cells with independent Gaussian noise of variance $\alpha_s>0$, has coarse covariance $\Delta^s$ and inverse $L_s$ given by

$$
\Delta^s(k)=\alpha_s+
\sum_{\substack{l\in\mathbb Z^4\\\text{reciprocal lattice images}}}
\frac{\Pi(k_l)^2}{k_l\cdot k_l},\qquad L_s(k)=1/\Delta^s(k).
$$

This follows by taking the covariance of the linear average: the continuum Gaussian pairs opposite momenta, leaving one image sum, and the independent noise adds its variance. This is Bietenholz's Eq. (2.3) in four dimensions. The same computation with a Dirac propagator and contact term $1/2$ gives the fermion kernel used here. [Bietenholz, §2](https://arxiv.org/abs/hep-lat/9807010) · [Bietenholz–Wiese, §2](https://arxiv.org/abs/hep-lat/9510026)

For $k=(t,0,0,0)$ only the first coordinate has nonzero images in the sum. Differentiating the partial-fraction identity for $\csc^2(t/2)$ twice gives

$$
\sum_{\substack{n\in\mathbb Z\\\text{one-axis images}}}\frac1{(t+2\pi n)^2}
=\frac1{4\sin^2(t/2)},\qquad
\sum_{\substack{n\in\mathbb Z\\\text{one-axis images}}}\frac1{(t+2\pi n)^4}
=\frac{2+\cos t}{48\sin^4(t/2)}.
$$

Hence $\Delta^s(t)=1/[4\sin^2(t/2)]+\alpha_s-1/6$. We take $\alpha_s=1/6$, which recovers the nearest-neighbor scalar Hessian on every coordinate axis.

The Bietenholz–Wiese link block integrates a continuum potential $a_\mu$ along the straight unit link, then averages its starting point over the cell $C_x$ at $x$. Denote this link average by $\mathcal B$. The fundamental theorem of calculus gives

$$
(\mathcal B a)_\mu(x)=\int_{C_x}\mathrm dy\int_0^1 a_\mu(y+u\hat\mu)\,\mathrm du,\qquad
(\mathcal B\,\partial\phi)_\mu(x)=(\Pi\phi)(x+\hat\mu)-(\Pi\phi)(x).
$$

Here $\Pi\phi$ denotes the position-space cell average. In Fourier space the coefficient for $a_\mu(k_l)$ is $\Pi(k_l)(e^{\mathrm i k_\mu}-1)/(\mathrm i(k_l)_\mu)$. At a zero denominator use the integral defining the quotient. This is Eq. (3.6) expressed at the link base site. It intertwines continuum gradients with the forward lattice gradient $q_\mu(k)=e^{\mathrm i k_\mu}-1$ exactly.

For an independent check of the gauge action, restrict to two dimensions and write $\widehat p_\mu=2\sin(p_\mu/2)$. The continuum transverse scalar propagator is $1/(p\cdot p)$. In Eqs. (3.16)–(3.21) the inverse curvature kernel is $\widehat p_1^2\Delta^g_2+\widehat p_2^2\Delta^g_1$, where $\Delta^g_\mu$ is the link covariance with contact $\alpha+\gamma\widehat p_\mu^2$. Substitution of the squared link factors cancels the continuum propagator and leaves $\sum_l\Pi(p_l)^4$. The one-axis fourth-power sum above gives the inverse curvature kernel exactly:

$$
\left(1-\frac{\widehat p_1^2}{6}\right)
\left(1-\frac{\widehat p_2^2}{6}\right)
+\alpha(\widehat p_1^2+\widehat p_2^2)+2\gamma\widehat p_1^2\widehat p_2^2
=1,\qquad \alpha=\tfrac16,\quad\gamma=-\tfrac1{72}.
$$

This recovers the published single-plaquette action on the two-dimensional configurations. [Bietenholz–Wiese, Eqs. (3.1)–(3.6), (3.16)–(3.22)](https://arxiv.org/abs/hep-lat/9510026)

## 2. A filter which preserves the transverse mass shell

For the four-dimensional construction retain the project's original continuum connection $\nabla^0[U]$ reconstructed from the links and the original cell-blocked gluino. Write $J(k_l)$ for the four-by-four Fourier matrix of the linearization of $\nabla^0$ from a link mode at $k$ to the continuum mode $k_l$. In the flat polar trivialization this is the matrix previously written $\mathrm d\nabla^0(k_l)$. Its real-space columns are smooth and compactly supported. Thus it is entire and rapidly decreasing along each bounded imaginary strip, and $J(0)=\mathbf1$. Gauge covariance implies $J(k_l)q(k)=\mathrm i k_l G_l(k)$, where $G_l$ is the corresponding Fourier coefficient of the linearized continuum gauge parameter. For $l=0$, $G_0(0)=1$ by differentiating at the origin. [Reconstruction and gluino kernel](blocked_gluino.md)

The physical image has a scalar pole while all other images are regular at $k=0$. Writing $R_s$ for the contact and the nonzero images gives

$$
L_s(k)=\frac{z}{\Pi(k)^2+zR_s(k)}.
$$

The image sum for $R_s$ converges normally near zero by the squared cell factors. Away from zero on the real torus $\Delta^s$ is positive and finite. Thus $L_s$ extends periodically and holomorphically to a strip about the real torus, with its only real zero at the origin. Define the following continuous-momentum multipliers, using periodic continuation for $L_s$:

$$
b(k)=\frac{\Pi(k)^2L_s(k)}{k\cdot k},\qquad
w(k)=3b(k)^2-2b(k)^3,\qquad
K(k)=\frac{1-w(k)}{k\cdot k}.
$$

At the origin use the displayed formula for $L_s$. In a neighborhood of the **whole small complex cone** $z=0$, $1-b(k)=zR_s/(\Pi^2+zR_s)$. At each nonzero image $b(k_l)$ is $z$ times a holomorphic function. The two polynomial identities $1-w=(1-b)^2(1+2b)$ and $w=b^2(3-2b)$ therefore give

$$
1-w(k)\in z^2\mathcal O,\qquad
w(k_l)\in z^2\mathcal O\quad(l\ne0).
$$

Here $\mathcal O$ denotes germs holomorphic at $k=0$. These two orders of vanishing preserve both the physical pole and the transverse kinetic coefficient. For real $k$ on a coordinate axis the filter input is $b(k)=[2\sin(t/2)/t]^4$.

The position-space kernel of $K$ is integrable with an exponential weight of positive rate. To see this, subtract $(1+k\cdot k)^{-1}+(1+k\cdot k)^{-2}$ from $K$. The remainder is holomorphic on a sufficiently narrow strip and decays at least as $(1+|\operatorname{Re}k|)^{-6}$ there. This follows from boundedness of $L_s$ and the sinc factors and the identity $1/z-(1+z)^{-1}-(1+z)^{-2}=1/[z(1+z)^2]$ at high momentum. Fourier contour shifts give exponential decay of the remainder kernel. The two subtracted kernels are heat-kernel integrals with weights $e^{-u}$ and $u e^{-u}$, respectively. The Gaussian heat kernels give the claimed weighted integrability, including at separation zero.

## 3. Gauge-invariant action

Let $K_{\nabla^0}$ act on adjoint-valued one-forms by convolution with $K$ in position space, parallel transporting each source along the straight segment to the observation point with $\nabla^0$. For a torus, sum over displacements on its universal cover. Write $F_{\nabla^0}$ for curvature and $\mathrm d_{\nabla^0}^{*}$ for the Euclidean covariant codifferential. Define a second connection by the tensorial shift

$$
\nabla'=\nabla^0-K_{\nabla^0}\,\mathrm d_{\nabla^0}^{*}F_{\nabla^0}.
$$

It transforms as a connection under every finite gauge transformation. For an oriented plaquette $U_{\mu\nu}(x)$ based at $x$, take the $\mathfrak{su}(2)$ curvature variable $P_{\mu\nu}(x)=(U_{\mu\nu}(x)-U_{\mu\nu}(x)^{-1})/2$. Let $L_{s,U}$ be the covariantization of the lattice convolution $L_s$: for each displacement parallel transport the source to the base site with the adjoint links and average over coordinate-order shortest paths on the cover. Its kernel at the identity background is $L_s$. Our gauge action is

$$
S_g[U]=\tfrac12\|F_{\nabla'}\|^2+\tfrac12\|L_{s,U}P\|^2 .
$$

The two-form norms sum once over $\mu<\nu$ in the Euclidean metric. The first integrates over the continuum torus, the second sums over plaquette base sites. Use the same invariant adjoint inner product as in the Majorana kinetic term. The second, positive term removes unwanted gauge-field zero modes. Its choice of plaquette corner can change the interacting action under a proper rotation. Averaging the four corners gives an exactly symmetric variant with the same Hessian. [Rotation coefficient and four-corner formula](plaquette_rotations.md) Its positive coefficient can be varied. Both terms are finite on the smooth reconstructed admissible backgrounds. Unitarity of transport and the exponential kernels give locality at each fixed Taylor order: varying transport inserts bounded local variations along segments, with polynomial factors in segment length absorbed by a smaller exponential rate. The gluino continues to couple to $\nabla^0[U]$ as in the original cell block.

Let $T(k)=z\mathbf1-kk^T$ be the continuum Maxwell Hessian and $H_W(k)=(q(-k)^Tq(k))\mathbf1-q(k)q(-k)^T$ the plaquette Hessian. Products at complex momentum use opposite-momentum transposes. The linearized connection at image $k_l$ has symbol $(\mathbf1-K(k_l)T(k_l))J(k_l)$. Since $T(k_l)^2=(k_l\cdot k_l)T(k_l)$, the full gauge Hessian is

$$
H_g(k)=
\sum_{\substack{l\in\mathbb Z^4\\\text{reciprocal lattice images}}}
w(k_l)^2 J(-k_l)^T T(k_l) J(k_l)
+L_s(k)^2 H_W(k).
$$

The first term is positive semidefinite on the real torus. At $k\ne0$ the second is positive on the complement of $q(k)$. Gauge covariance kills $q(k)$ in each term, so the entire real kernel at $k\ne0$ is precisely that gauge line.

Near the origin $J(k)$ is invertible. Set $a=J(k)A$ for the physical Fourier component of the unshifted reconstructed link fluctuation $A$. Normal convergence of the smooth reconstruction symbols and §2 imply

$$
J(-k)^{-T}H_g(k)J(k)^{-1}=T(k)+z^2 E(k),\qquad E(k)k=0 .
$$

Here $E$ is holomorphic. Its last relation follows from $H_g q=0$ and $Jq=\mathrm ik G_0$, with $G_0$ a unit near zero. Since $E T=zE$, the right side is $(\mathbf1+zE)T$. Its first factor is invertible near zero. In these coordinates the lattice and continuum Maxwell equations therefore generate exactly the same analytic equations, even at the cone vertex. [Mixed supersymmetry proof](mixed_ward.md)
