# The Majorana weight and its gauge variation under physical sampling

Let $A_s=A+s v$ be a bounded smooth family on the periodic flat four-torus of side $\ell$. Assume that the full massless adjoint Dirac kernel has constant complex dimension $k$, that all its modes have the same chirality when $k>0$, and that the other singular values exceed a fixed positive number. This includes an invertible charge-zero family and the [charge-one backgrounds with four protected modes](charge_one_background.md). Let $A_{a,s}$ denote Craig's unshifted reconstructed connection from its sampled links at $a=\ell/N$, pulled back by the [sampling isometry](smooth_gauge_force.md).

Write $\mathcal W_T$ for the project's positive Majorana weight with its proper-time subtraction at physical time $T$. The local coefficients are those of [the heat prescription](fermion_refinement.md). Write $\mathcal W'_T(A_s)$ for $\lim_{m\downarrow0}m^{-k/2}\mathcal W_T(\not D_{A_s}+m)$ in physical mass units. When $k=0$ this is the ordinary weight. The same $k$ occurs for $A_{a,s}$ for all sufficiently fine spacings. At the fixed physical subtraction point,
$$
\left\|\log\frac{\mathcal W'_{\ell^2}(A_{a,s})}
                       {\mathcal W'_{\ell^2}(A_s)}\right\|_{C^1(s)}
\le C_{A,v,\ell}\,(a/\ell)^2[1+\log(\ell/a)] .
$$
The norm is the supremum of the absolute value plus the supremum of the first parameter derivative. The constant also depends on the spectral gap. Section 4 converts this estimate to the regulator's original subtraction and mass units.

## 1. The heat trace and its first variation at the smooth connection

The operator $\mathrm i\not D_{A_s}$ is self-adjoint. For a real parameter $p$, take the Dirac operator at $A_s+p(A_{a,s}-A_s)$ and write $H_p(t)$ for its squared-operator heat trace at physical time $t>0$. At fixed real $s$ all these operators vary by bounded Clifford multiplication. To evaluate an $s$ derivative in any estimate below, add to this connection the tangent
$$
q\,[v+p\,\partial_s(A_{a,s}-A_s)]
$$
and differentiate in $q$ at zero. This agrees with the original family to first order in $s$ at each $p$. Complex $p,q$ below continue the **square** of $\mathrm i\not D$ holomorphically from real parameters.

For an adjoint curvature matrix $\Omega_{\mu\nu}$ in the orthonormal torus frame, the heat coefficients at orders $t^{-2},t^{-1},1$ are
$$
a_0=\frac{12\ell^4}{(4\pi)^2},\qquad a_2=0,\qquad
a_4=-\frac{2}{3(4\pi)^2}\int
            \operatorname{tr}_{\rm ad}(\Omega_{\mu\nu}\Omega^{\mu\nu})\,\mathrm d^4x .
$$
The spin curvature square contributes $-1$ and the connection square contributes $4/12$ to the multiplier. The same polynomials apply on complex continuation. For $a_4(p)$ evaluated on the interpolating connection put $R_p(t)=H_p(t)-a_0t^{-2}-a_4(p)$. The family estimates give, in physical units,
$$
\|A_{a,s}-A_s\|_\infty\le Ca^2,\qquad
\|\nabla_{A_s}(A_{a,s}-A_s)\|_\infty\le Ca ,
$$
also after one parameter derivative. In units of a cell, the one-form difference and all its fixed finite orders of spatial derivatives have bounds $C_j a^3$ on every fixed-radius box, including that parameter derivative. [Affine connection calculation, §1](smooth_gauge_force.md) · [Heat coefficient](joint_one_loop.md)

For $0<t\le\ell^2$ we need the sharper *linear* estimate at $p=0$,
$$
|\partial_p R_0(t)|+|\partial_s\partial_p R_0(t)|\le C a^2 t .
$$
Here and below $\partial_p R_0$ means the derivative at zero. To see it, let $J=\mathrm i\not D_{A_s}$ and let $V$ be the multiplication operator $\mathrm i(\not D_{A_{a,s}}-\not D_{A_s})$. Differentiating the heat trace gives $-2t\,\operatorname{Tr}(VJ e^{-tJ^2})$. In a local radial frame the diagonal kernel of $J e^{-tJ^2}$ has the form $t^{-1}$ times a smooth coefficient plus a remainder bounded for $t\le\ell^2$. Indeed the derivative of the Gaussian is zero on the diagonal, and the covariant first derivative at the diagonal of the leading parallel transport coefficient is zero. The $t u_1$ coefficient in the Gaussian parametrix gives the $t^{-1}$ term in four dimensions. The $t^2u_2$ term is bounded. Keeping one further coefficient bounds the differentiated remainder: in the Volterra error formula one derivative on the first Gaussian costs at most $C(t-u)^{-1/2}$ after enlarging its time by a fixed factor, which is integrable in $0<u<t$. The fixed smooth family and its parameter derivatives have uniform coefficient bounds. The constant term in $-2t\,\operatorname{Tr}(VJ e^{-tJ^2})$ is $\partial_p a_4(0)$ by the differentiated heat expansion for each fixed smooth $V$. This identification needs no uniform derivative bound on $V$: its norm alone enters the diagonal remainder pairing. Apply the same argument with the smooth base $A_s+qv$ and the insertion $V+q\,\partial_s V$ to obtain the differentiated estimate. [Local heat parametrix, §2](fermion_refinement.md)

## 2. Heat times below one cell

Set $\tau=t/a^2$, so $0<\tau\le1$. Work on the torus of period $N$ in cell coordinates. For $|p|\le c/a^3$, $|q|\le c'$ the coefficients in the physical radial frames of the smooth base, now expressed in cell units, and each fixed finite set of their derivatives are bounded independently of $N,p,q,s$. This follows from §1, since the cell components of $v$ and their fixed-order derivatives are bounded by $C_j a$. The constants in the parameter disks may depend on $\ell$ and the family. Thus
$$
|R_p(t)|\le C N^4\tau
$$
throughout these complex disks, with the tangent in §1 included. For detail, use a Gaussian parametrix with cutoff inside a fixed-radius ball and terms $u_0+\tau u_1+\tau^2u_2$. The parallel transports, matrix products and derivatives in its radial coefficient recursion are uniformly bounded even for the complex connection on a bounded ball. The approximate kernel is bounded by $C$ times the scalar torus heat kernel at time $c_1\tau$ for a fixed $c_1>1$. Its residual is bounded by $C\tau^2$ times the same scalar kernel, absorbing cutoff derivatives on the annulus by Gaussian decay. Iterating time and space convolution of the residual against the approximate kernel gives an absolutely convergent Volterra series: the first correction costs $C\tau^3$ times the scalar kernel, and the higher terms are bounded by the exponential time-simplex series. On the diagonal the scalar kernel is bounded by $C\tau^{-2}$ for $N\ge3$. The trace integral costs $N^4$, which proves the bound after the integrated diagonal coefficients are subtracted. This construction is holomorphic in both parameters. The integrated coefficients coincide in physical and cell units after $t=a^2\tau$.

Cauchy's formula on the $p$ disk bounds the entire Taylor tail of degree at least two at $p=1$ by $C N^4 a^6 \tau$. The same estimate holds after one $q$ derivative on a smaller disk. In conjunction with §1,
$$
|R_1(t)-R_0(t)|+|\partial_s(R_1(t)-R_0(t))|
\le C\,[a^2t+a^2(t/a^2)],\qquad 0<t\le a^2 .
$$
Integration against $\mathrm dt/t$ on this interval costs at most $Ca^2$. Only fixed finite orders of spatial derivatives in **cell units** entered the quadratic remainder.

## 3. Intermediate and long physical heat times

For $a^2\le t\le\ell^2$ take $|p|\le c/(a^2\sqrt t)$ and $|q|\le c'$. The complex continuation of the self-adjoint base $J$ has the form $J+E$, where the bounded multiplication $E$ has norm at most $c_2/\sqrt t$. The heat trace is holomorphic on these disks and satisfies $|H_p(t)|\le C t^{-2}$. Here is a trace-class bound independent of the spatial derivatives of $E$. Put $R=r/\sqrt t$ with $r>2c_2$ fixed. The base singular-value count through $\lambda$ is at most $C(1+\lambda)^4$, by the smooth heat bound. Thus the sixth power of the Schatten-six norm of $(J-\mathrm i R)^{-1}$ is at most $C R^{-2}$; it is the sum of the sixth powers of its singular values. The resolvent identity gives the same bound up to a fixed factor for $(J+E-\mathrm iR)^{-1}$. For the bounded-perturbation group $\|\exp(\mathrm i u(J+E))\|\le\exp(|u|\|E\|)$ by its Duhamel series. Fourier inversion of $(z-\mathrm iR)^6e^{-tz^2}$ along this group has operator norm at most $C R^6$, by scaling the Gaussian Fourier transform. Multiplying by the sixth power of the resolvent gives a trace-class operator of norm at most $C R^4$. Integration by parts in the Fourier formula identifies it with $\exp[-t(J+E)^2]$. The resolvent and the group series also give holomorphy in trace norm.

Cauchy's formula now bounds the nonlinear Taylor tail $H_1-H_0-\partial_pH_0$ by $C a^4/t$, including one $q$ derivative. In the polynomial $a_4(p)$ its nonlinear Taylor tail is bounded by $C a^2$: the linearized curvature has norm at most $Ca$ and the quadratic curvature term at most $Ca^4$. The same bounds hold after one $s$ derivative. Section 1 therefore gives
$$
|R_1(t)-R_0(t)|+|\partial_s(R_1(t)-R_0(t))|
\le C(a^2t+a^4/t+a^2),\qquad a^2\le t\le\ell^2.
$$
Integrating against $\mathrm dt/t$ costs at most $C a^2[1+\log(\ell/a)]$.

For $t\ge\ell^2$, let $d>0$ be the uniform physical gap above the $k$ zero modes of the base. Use $|p|\le c/a^2$ and $|q|\le c'$ with $\|E\|$ sufficiently small relative to $d$. On the circle of radius $d/2$ about zero the resolvent identity shows that the cluster projector differs from the original zero-mode projector in norm by at most $C\|E\|/d$. Its rank is $k$. Both projectors commute with chirality since the massless Dirac operator reverses it and the circle encloses a symmetric disk. Each chiral rank is constant on the parameter disks. Hence the cluster remains in a single chirality, and $J+E$ restricted to it vanishes because it preserves the cluster and reverses chirality. This proves the claimed kernel stability, including for real sampled links.

For $u$ in the complementary spectral subspace the original zero-mode component has norm at most $C\|E\|\|u\|/d$. Consequently $\|Ju\|\ge d\|u\|/2$ there for a sufficiently small disk. Writing the real and imaginary parts of $E$ as self-adjoint operators, the form identity
$$
\operatorname{Re}\langle u,(J+E)^2u\rangle
=\|(J+\operatorname{Re}E)u\|^2-\|(\operatorname{Im}E)u\|^2
\ge c_d\|u\|^2
$$
holds on the complementary domain with $c_d>0$. Differentiating the squared norm along the heat semigroup in this invariant subspace gives exponential decay. The trace ideal bound at $\ell^2/2$ then implies $|H_p(t)-k|\le C e^{-c_dt}$ for $t\ge\ell^2$. Cauchy's formula on the $p,q$ disks bounds $H_1-H_0$ and its $s$ derivative there by $C a^2e^{-c_dt}$.

For the primed ratio, give both operators the same positive physical mass and let it decrease to zero. The $k$ long-time contributions and the mass powers cancel exactly. In the short-time difference the common mass-dependent coefficients cancel, and the heat difference is multiplied by $e^{-m^2t}$. At fixed $a$ dominated convergence in the subtracted difference, also for the first parameter derivative, follows from the bounds above and $|1-e^{-m^2t}|\le m^2 t$. The project factor $-1/4$ times the integrated heat difference proves the theorem.

## 4. The force in the original prescription

Let $\mathcal W'_{\mathrm{cell}}[U(A_s)]$ use the regulator's lattice mass and unit-cell subtraction. For two backgrounds, write $\Delta$ for the first value minus the second, with their respective kernel dimensions denoted by $k$. Changing variables from cell heat time to physical heat time, the lattice mass is $a$ times the physical mass. Moving the subtraction point from $\ell^2$ to $a^2$ integrates $a_0 t^{-2}+a_4$ against $\mathrm dt/(4t)$. The $a_0$ term is the same on both bundles. Taking the mass endpoints gives the exact relative identity
$$
\Delta\log\mathcal W'_{\mathrm{cell}}
=\Delta\log\mathcal W'_{\ell^2}(A_{a,s})
 +\tfrac14\Delta a_4(A_{a,s})\log(a^2/\ell^2)
 -\tfrac12\Delta k\log a .
$$
Here $a$ in the last term is expressed in the same physical length unit used for the mass endpoint. Equivalently the primed weight acquires the dimensionful factor $a^{-k/2}$. In the physical two-bilinear insertion the factor $a^2$ cancels this factor for $k=4$ against a $k=0$ denominator. The separate zero-mode Gram factors of the insertions are those of [the chiral pair](chiral_pair.md).

In the Pauli metric $\operatorname{tr}_{\rm ad}(\operatorname{ad}T_i\,\operatorname{ad}T_j)=-2\delta_{ij}$ for the three color basis elements $T_i$. It gives $a_4(A_s)=16 S_{\rm YM}(A_s)/[3(4\pi)^2]$ for $S_{\rm YM}(A_s)=\tfrac12\|F_{A_s}\|^2$. Moreover $a_4(A_{a,s})-a_4(A_s)$ and its derivative are bounded by $Ca^2$: integrate the curvature cross term by parts as in §3 of the smooth gauge-force proof with the unshifted connection. At $g^2=K/\log N$, $K>0$ fixed, the force on this family therefore satisfies
$$
\begin{aligned}
\bigg|\frac{\mathrm d}{\mathrm ds}
 \left(\frac{S_g[U(A_s)]}{g^2}-\log\mathcal W'_{\mathrm{cell}}[U(A_s)]\right)
&-\left(\frac1{g^2}+\frac{4\log(\ell^2/a^2)}{3(4\pi)^2}\right)
               \frac{\mathrm d S_{\rm YM}(A_s)}{\mathrm ds}
+\frac{\mathrm d}{\mathrm ds}\log\mathcal W'_{\ell^2}(A_s)\bigg|
 \le C_{A,v,\ell,K}(a/\ell)^2[1+\log(\ell/a)] .
\end{aligned}
$$
The logarithmic coefficient is the adjoint-gluino contribution in this background calculation. Gauge fluctuations enter the dynamical Ward identity through the original compact integral. [Witten, determinant and zero-mode amplitudes, §§2.2–2.3 and 4](https://arxiv.org/abs/2611.05051) · [Craig, interpolation and classical limit, Appendices A and F](https://arxiv.org/abs/2610.09093) · [Plaquettes under the quantum measure](plaquette_distribution.md)
