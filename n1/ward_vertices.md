# The free Majorana Ward identity

Use Craig's spacing $a=1$ on the infinite hypercubic lattice, with link fluctuations based at the initial site. The Fourier momentum $k$ lies in the real Brillouin torus. Direction labels $\mu=1,2,3,4$ refer to the orthonormal lattice axes. The symbol $q_\mu(k)=e^{\mathrm i k_\mu}-1$ is the forward difference. In the formulas below $q(-k)^T$ is its row of backward-momentum entries. It equals $q(k)^\dagger$ for real $k$ and specifies the analytic continuation at complex $k$. With the Euclidean Clifford matrices $\gamma_\mu$ and the Euclidean dot product, Craig's free overlap operator is

$$
D(k)=1+\frac{M(k)+\mathrm i\gamma\cdot\sin k}{\omega(k)},\qquad
d_\mu=1-\cos k_\mu,\qquad M=\sum_{\substack{\mu=1,\ldots,4\\\text{lattice axes}}}d_\mu-1,\qquad
\omega^2=1+2\sum_{\substack{1\le\mu<\nu\le4\\\text{axis pairs}}}d_\mu d_\nu .
$$

Here $\omega$ is positive on real momenta. Set $K=2(1+M/\omega)$, so $D(k)D(-k)=K\mathbf1$. All Ward identities below concern translation-invariant, vacuum-preserving transformations with exponentially local Taylor kernels. Their momentum-space identities extend holomorphically to a neighborhood of real momenta. The conclusions apply to infinite-lattice kernels and their compatible periodizations. The complex plane waves test analytic vertex identities. On an isolated finite torus only the discrete momenta are directly available. [Craig, Eqs. (2)–(5), (176)–(177)](https://arxiv.org/html/2610.09093v1#A2.SS2)

## 1. Wilson plaquettes and the overlap gluino

The Wilson Hessian is $(q(-k)^Tq(k))\mathbf1-q(k)q(-k)^T$. Take the gauge polarization along axis 2 and momenta $k=(t,0,0,\pm\mathrm iE)$ with $\cosh E=2-\cos t$ and $t>0$. Write $d=1-\cos t$. The gauge Hessian kills this polarization on both sheets. In contrast, at $0<d<1/\sqrt2$ the spin determinant is

$$
M=-1,\qquad \omega^2=1-2d^2,\qquad
\det D(k)=4\left(1-\frac1{\sqrt{1-2d^2}}\right)^2>0 .
$$

Indeed the four-spin determinant is $K^2$, first by the Clifford identity at real momentum and then by continuation. In a linearized Ward identity the fermion kinetic matrix times the variation of the gluino equals a matrix times the gauge Hessian. This follows by collecting the mixed gauge–gluino term in the variation of the quadratic action. Invertibility forces the gluino variation of this polarization to vanish on both sheets.

For a constant supersymmetry spinor $\xi$, the continuum variation of a transverse potential has the Clifford factor $-\mathrm i[\gamma\cdot k,\gamma_2]\xi/2$. Taking the first derivative at $t=0$ on both curves would require

$$
(\gamma_1+\mathrm i\gamma_4)\gamma_2\xi=
(\gamma_1-\mathrm i\gamma_4)\gamma_2\xi=0
\quad\Longrightarrow\quad
2\gamma_1\gamma_2\xi=0
\quad\Longrightarrow\quad \xi=0 .
$$

Here $E=2\operatorname{arsinh}(\sin(t/2))$ has right derivative one. Thus the Wilson-plaquette/overlap pair excludes even a single nonzero parameter with the indicated continuum linearization and locality hypotheses.

## 2. A positive quadratic gauge action

Take the diagonal matrix $f$ with the entries proposed for this project,

$$
f_\mu=\frac{1+(M+1-d_\mu)/(\omega+1)}{\omega},\qquad
H_g=Kf-fq(k)q(-k)^T f .
$$

All entries are positive at real $k$ because $M+1-d_\mu$ is the sum of the shifts on the other axes. Using $q_\mu(-k)q_\mu(k)=2d_\mu$ gives

$$
q(-k)^Tfq(k)=\frac2\omega\left(M+1+\frac{\omega^2-1}{\omega+1}\right)=K,\qquad H_gq(k)=0 .
$$

For a real-momentum link polarization $A$, the associated Hermitian form is

$$
A^\dagger H_gA
=\sum_{\substack{1\le\mu<\nu\le4\\\text{coordinate plaquette planes}}}
f_\mu f_\nu\,|q_\mu A_\nu-q_\nu A_\mu|^2 .
$$

At $k\ne0$ its kernel is exactly the gauge line. Compactness of the real momentum torus, $\omega^2\ge1$, and $f_\mu>0$ give one nonzero complex strip on which the positive square-root branch, $1/\omega$, $1/(\omega+1)$ and $1/f_\mu$ are all holomorphic and bounded on each smaller strip. Contour shifts give exponential decay for their Fourier kernels.

Let $B$ and $R$ be the spinor block rows of the proposed transformation. For each axis their entries are

$$
B_\mu(k)=\tfrac12q_\mu(-k)\mathbf1+
\frac{1+e^{-\mathrm i k_\mu}}{2\omega f_\mu}\gamma_\mu,\qquad
R_\mu(k)=f_\mu[D(-k)B_\mu(k)-q_\mu(-k)\mathbf1].
$$

The scalar part of $Bfq$ is $K/2$. The Clifford part is $\mathrm i\gamma\cdot\sin k/\omega$ since $(1+e^{-\mathrm ik_\mu})q_\mu(k)=2\mathrm i\sin k_\mu$. Therefore

$$
Bfq=D(k),\qquad Rq=D(-k)D(k)-K\mathbf1=0,\qquad
D(k)R=KBf-D(k)q(-k)^Tf=BH_g .
$$

In Suzuki's Majorana formulation $\chi$ is a four-component Grassmann column and $C$ is the charge conjugation matrix. The free gluino action is $\chi^T CD\chi/2$ and the gauge action is $A^TH_gA/2$, with the position and adjoint color pairings implicit. In Fourier space the transpose pairs $k$ with $-k$. For a Grassmann-odd $\xi$ the variation is even and acts by

$$
\delta_\xi\chi(k)=R(k)A(k)\,\xi,\qquad
\delta_\xi A_\mu(-k)=-\chi(-k)^TCB_\mu(k)\xi .
$$

Here $RA$ means the sum of the four matrix entries of $R$ acting on the corresponding link amplitudes. The relations $C^T=-C$ and $\gamma_\mu^T=-C\gamma_\mu C^{-1}$ imply $(CD(k))^T=-CD(-k)$. Consequently both variations of the Majorana quadratic form give the same term and remove the factor $1/2$. The mixed contribution to $\delta_\xi S_2$ at each momentum is

$$
\chi(-k)^T C[\,D(k)R(k)-B(k)H_g(k)\,]A(k)\,\xi=0 .
$$

Gauge shifts of $A$ give zero gluino variation by $Rq=0$. At the origin $B_\mu(0)=\gamma_\mu$ and for every real direction $p$

$$
\left.\frac{\mathrm d}{\mathrm dt}R_\mu(tp)\right|_{t=0}
=-\tfrac{\mathrm i}{2}[\gamma\cdot p,\gamma_\mu].
$$

These are the free gauge-potential and field-strength variations in the continuum. [Suzuki, Eq. (5.1)](https://arxiv.org/abs/hep-lat/0009036)

## 3. Free on-shell commutator

On the physical complex sheet near the origin $\omega=-M$, $(\sin k)\cdot(\sin k)=0$. Express the link polarization as $A_\mu=(\omega+1)\varepsilon_\mu/(1+e^{-\mathrm i k_\mu})$. A gauge shift becomes a multiple of $\sin k$ in these components. Since $\omega f_\mu=(1+\cos k_\mu)/(\omega+1)$, the free field equations at a nonzero point of this sheet are

$$
(\sin k)\cdot\varepsilon=0,\qquad
(\gamma\cdot\sin k)\chi=0 .
$$

The two transformations reduce to

$$
\delta_\xi\varepsilon_\mu=\xi^TC\gamma_\mu\chi
\pmod{\mathbb C\,\sin k},\qquad
\delta_\xi\chi=-\frac{\mathrm i(\omega+1)}{2\omega^2}
(\gamma\cdot\sin k)(\gamma\cdot\varepsilon)\xi .
$$

For two odd parameters $\xi,\zeta$, taking the ordinary commutator of the even variations gives

$$
[\delta_\xi,\delta_\zeta]\binom{\varepsilon}{\chi}
=\frac{\mathrm i(\omega+1)}{\omega^2}
(\zeta^TC(\gamma\cdot\sin k)\xi)\binom{\varepsilon}{\chi}
\pmod{(\mathbb C\,\sin k,\,0)} .
$$

On the gauge field the Clifford anticommutator leaves the displayed term and the gauge term $-\mathrm i(\omega+1)(\sin k)_\mu\,\zeta^TC(\gamma\cdot\varepsilon)\xi/\omega^2$. On the gluino one uses the four-dimensional Fierz identity

$$
\sum_{\substack{\mu=1,\ldots,4\\\text{Euclidean Clifford metric}}}
(C\gamma_\mu)_{(\alpha\beta}(C\gamma_\mu)_{\rho)\sigma}=0
$$

and $(\gamma\cdot\sin k)\gamma_\mu\chi=2\sin k_\mu\,\chi$. Parentheses symmetrize the three indicated spinor component labels. The replay checks all $4^4$ component choices. The resulting translation symbol acts on free solutions and depends on momentum. Its interacting extension is tested by the [cubic Ward equation](cubic_obstruction.md). [Exact spinor and vertex calculation](ward_vertices.py)
