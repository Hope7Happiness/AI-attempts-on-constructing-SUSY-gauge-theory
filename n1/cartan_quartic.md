# Quartic Ward identity at arbitrary momenta in one Cartan direction

**Proposition.** In the matched four-dimensional $SU(2)$ regulator let all gauge and gluino fields take values in the same fixed Cartan subalgebra, a one-dimensional commuting color subspace. Their momenta, polarizations and Grassmann coefficients are unrestricted. There is an exponentially local cubic variation $\delta_2$ on this subspace such that

$$
\delta_0 S_4+\delta_1S_3+\delta_2S_2=0 .
$$

Here $\delta_0$ and $\delta_1$ are the project's global linear and quadratic variations. A constant color rotation takes any chosen Cartan direction to any other.

In Craig's real adjoint reconstruction every transport fixes the neutral color vector pointwise. In the copied fiber its frame is the block column of this vector times the real weights $\phi_i(y)$. Its connection is zero by weight normalization. Thus on neutral gluinos both the cell average and the Dirac operator are exactly free for arbitrary Cartan links near the identity. Moreover any $SU(2)$-equivariant bilinear map from two adjoint color vectors to an adjoint vector is a scalar multiple of the Lie bracket. Applied to Cartan inputs it vanishes. In particular the global $\delta_1$ restricts to zero, including the representative matched on constant fields. [Reconstruction](blocked_gluino.md) · [Global representative](quartic_compatibility.md)

Use the polar frame near the flat configuration. Global rotations fixing the Cartan direction require the spatial connection $\nabla^0$ to have a potential in that same direction. A Weyl rotation sending this direction to its negative makes the potential odd as a function of the Cartan links' logarithms. Write $a^0_3$ for the cubic coefficient of this unshifted potential. On Cartan forms curvature is the ordinary exterior derivative $\mathrm d$, the parallel transport in the convolution is the identity, and the shifted curvature is $w\,\mathrm d a^0$ in continuum momentum space. Indeed $\mathrm d\mathrm d^*\mathrm d$ multiplies $\mathrm d$ by the continuum momentum squared. On the lattice the oriented plaquette logarithm is the discrete curl $p=\mathrm d_{\rm lat}A$, where $A$ is the link logarithm. The plaquette variable has expansion $p+p^3/6$ through third order, using matrix multiplication separately on each plaquette. Thus the whole Cartan quartic is the sum of just two pairings. With $J$ the linear reconstruction into all continuum images,

$$
S_4=(w\,\mathrm d J A,\; w\,\mathrm d a^0_3)
       +(L_s\,\mathrm d_{\rm lat}A,\; L_s p^3/6).
$$

The first pairing integrates two-forms on the continuum torus, the second sums over plaquettes with the given adjoint and Euclidean metrics. [Gauge action and filter](gauge_block.md)

Each pairing factors analytically through the gauge equation on its **linear** leg. Write $k$ for that leg's momentum, $z=k\cdot k$, and $k_l=k+2\pi l$ for a continuum reciprocal image. After moving the derivatives to the linear leg its first coefficient is $w(k_l)^2T(k_l)J(k_l)$, where $T(k_l)=(k_l\cdot k_l)\mathbf1-k_lk_l^T$. At the physical image the Hessian factorization gives explicitly

$$
T(k)J(k)=(\mathbf1+zE(k))^{-1}J(-k)^{-T}H_g(k).
$$

Here $H_g$ is the gauge Hessian and $E$ is the holomorphic matrix of the gauge construction near zero. For $l\ne0$, $T(k_l)J(k_l)J(k)^{-1}$ annihilates $k$ by gauge covariance. Multiplying it on the right by $T(k)$ therefore multiplies it by $z$. The resulting division by $z$ is regular because $w(k_l)^2$ is divisible by $z^4$. The same argument for $L_s(k)^2(q(k)\wedge \cdot)J(k)^{-1}$ uses $q_\mu(k)=e^{\mathrm i k_\mu}-1$, the forward difference, and the divisibility of $L_s$ by $z$. Normal convergence of the reciprocal images follows from the smooth, finite-range reconstruction and its derivatives.

Near a nonzero real $k$, $H_g(k)$ has constant rank three and its kernel is the line spanned by $q(k)$. Both linear coefficients annihilate this line. An invertible three-by-three minor supplies a holomorphic factorization there. These arguments work for all values of the other three external momenta close to the real torus. The analytic coefficient of the cubic reconstruction is finite range in its inputs. Apply the same coherent-kernel lifting as for the mixed cubic equation, now on a product of twelve thin momentum annuli for three independent four-momenta. It gives an exponentially local cubic link function, written $f_3[A]$, such that

$$
S_4=(H_g A,f_3[A]).
$$

Consequently the Taylor coefficients through degree four equal those of the free quadratic action in the variables $A+f_3[A],\chi$. Pull back the free supersymmetry. If $R$ maps a link field to its linear gluino variation $R A\,\xi$, the terms of degree three are

$$
\delta_2 A=-\mathrm d f_3[A](\delta_0 A),\qquad
\delta_2\chi=R f_3[A]\,\xi .
$$

The chain rule proves the proposition for arbitrary off-shell momenta in this color subspace. [Cubic lifting theorem](mixed_ward.md)

For a nonzero-momentum coefficient choose a four-site cycle in direction one. Take a single link polarization $A_2(n)=t\cos(\pi n/2)T_3$ with $T_3=-\mathrm i\sigma_3/2$ in the fundamental representation and $n=0,1,2,3$. The plaquette logarithms in the $12$ plane in units of $tT_3$ are $(-1,-1,1,1)$. The scalar block has eigenvalue $L_s(\pi/2,0,0,0)=2$. The positive plaquette term per site, divided by $\|T_3\|^2$, is exactly

$$
8\sin^2(t/2),\qquad
[t^4]\,8\sin^2(t/2)=-\tfrac{1}{6} .
$$

This is an individual nonzero quartic contribution. Its value follows also by inserting $2\sin(t/2)$ into the quadratic expression $2t^2$. The full two-pairing argument includes the reconstructed-curvature contribution. [Exact calculation](quartic_ward.py)
