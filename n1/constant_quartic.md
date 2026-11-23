# The quartic action on constant noncommuting links

Take the four-dimensional periodic lattice in units of its spacing. At every site take the same links $U_\mu=\exp(t a_\mu)$ and the same adjoint Majorana gluino $\chi$. Here $t$ extracts Taylor coefficients, $a_\mu\in\mathfrak{su}(2)$ is the link logarithm before multiplication by $t$, and $\mu=1,\ldots,4$ labels the orthonormal lattice axes. Actions below are per site. Inner products, the Euclidean Clifford matrices $\gamma^\mu$, and the charge conjugation matrix $C$ are those of the [cubic action](mixed_ward.md).

## 1. Craig's connection to second order

For vertices $i,j$ on the covering lattice write $i\cdot a=i^\mu a_\mu$. Craig averages the short transport over all coordinate orders. In the second Taylor coefficient, each ordered pair of different coordinate runs precedes the other in half of the permutations. The average agrees through degree two with $\exp(t(j-i)\cdot a)$. Its polar and determinant corrections have vanishing first and second coefficients because the latter exponential is special unitary. Apply the vertex transformation $g_i=\exp(t\,i\cdot a)$ on the cover. The normalized transporter $u_{ij}$ in these vertex frames has coefficients

$$
[t]\,g_i u_{ij}g_j^{-1}=0,\qquad
[t^2]\,g_i u_{ij}g_j^{-1}=\tfrac{1}{2}[i\cdot a,j\cdot a].
$$

Brackets $[t^n]$ take the coefficient of $t^n$. The calculation is local in a finite collection of vertices. The order-two curvature transforms trivially between these frames and the periodic ones because the curvature at orders zero and one vanishes. [Craig, Appendix A, Eqs. (137)–(149), (157)–(159)](https://arxiv.org/html/2610.09093v1#A1)

Craig's one-dimensional weight is $\kappa=b*b*b*\beta$, where $b$ is the indicator of $[-1/2,1/2]$, $\beta$ is even of unit integral, and $*$ is convolution. The hat $b*b$ has only two nonzero translates in the interior of a unit interval. At $y=n+u$, $0\le u\le1$, their first moment is $n(1-u)+(n+1)u=y$. Convolving with the even probability density $b*\beta$ preserves the constant and linear moments. The resulting product weights $\rho_i(y)=\phi_i(y)^2$ therefore satisfy

$$
\sum_{\substack{i\in\mathbb Z^4\\\text{vertex weights}}}\rho_i(y)=1,\qquad
\sum_{\substack{i\in\mathbb Z^4\\\text{vertex weights}}}i^\mu\rho_i(y)=y^\mu .
$$

Use Craig's matrix $K_{ij}=\phi_i u_{ij}\phi_j$ in the transformed frames. Its value at $t=0$ is the projector $WW^\dagger$ with block column $W_i=\phi_i\mathbf1$. Set $B=[t^2]K$. Antisymmetry in $i,j$ gives $W^\dagger B W=0$. For Craig's spectral projector $\Pi$ onto the eigenvalues near one, the resolvent on the unit eigenspace is $(z-1)^{-1}$ and on its complement is $z^{-1}$. Taking the residue at $z=1$ gives

$$
([t^2]\Pi)W=(1-WW^\dagger)BW=BW,\qquad
(BW)_i=\tfrac{1}{2}\phi_i[i\cdot a,y\cdot a].
$$

Normalize $\Pi W$ by its positive Gram inverse square root to obtain an orthonormal frame $w$. The quadratic Gram correction vanishes. Thus $[t^2]w_i=\phi_i[i\cdot a,y\cdot a]/2$. Craig's trace subtraction vanishes in the real adjoint block. In $w^\dagger\mathrm dw$, differentiation of the factors $\phi_i$ gives zero by normalization and anti-Hermiticity. Differentiating the second entry of the bracket gives the spatial connection and curvature

$$
[t^2](w^\dagger\mathrm dw)=\tfrac{1}{2}[y\cdot a,a_\mu]\,\mathrm dy^\mu,\qquad
[t^2](F_{\nabla^0})_{\mu\nu}=[a_\mu,a_\nu].
$$

This computes the unshifted reconstructed curvature at every point. In the shifted connection $\nabla'=\nabla^0-K_{\nabla^0}\mathrm d_{\nabla^0}^*F_{\nabla^0}$ the displayed coefficient has zero codifferential. The plaquette variable $P_{\mu\nu}=(U_{\mu\nu}-U_{\mu\nu}^{-1})/2$ starts at degree two with the constant $[a_\mu,a_\nu]$. The scalar blocking Hessian $L_s$ annihilates constants, so $[t^2]L_{s,U}P=0$. The two terms of the gauge action now give

$$
[t^j]S_g=0\quad (0\le j<4),\qquad
[t^4]S_g=\tfrac{1}{2}
\sum_{\substack{1\le\mu<\nu\le4\\\text{orthonormal two-form components}}}
\|[a_\mu,a_\nu]\|^2 .
$$

The norm uses the invariant adjoint inner product already fixed by the kinetic term. [Gauge action](gauge_block.md)

## 2. The non-Abelian gluino kernel

Integer translation invariance makes the space of constant spinors invariant under the lattice Dirac operator. Write $D(t)$ for this restriction. At zero background the constant lift is the same constant continuum spinor. The stationary Schur derivative couples it to the mean linearized connection, which is $a_\mu$ by the flat holonomies in each one-direction family. With $\operatorname{ad}(a_\mu)v=[a_\mu,v]$ this gives

$$
D(0)=0,\qquad [t]D(t)=d(a)=\gamma^\mu\operatorname{ad}(a_\mu).
$$

Inversion about a site reverses every constant link. Craig's weights and short transports, the radial cell average and the site frames are equivariant under it. Its spin action is $\gamma_5=\gamma_1\gamma_2\gamma_3\gamma_4$. Hence $D(-t)=\gamma_5D(t)\gamma_5$ and $[t^2]D$ commutes with $\gamma_5$. The Ginsparg–Wilson identity $\{\gamma_5,D\}=D\gamma_5D$ on this invariant subspace yields

$$
2\gamma_5[t^2]D=d(a)\gamma_5d(a)=-\gamma_5d(a)^2,\qquad
\boxed{[t^2]D=-\tfrac{1}{2} d(a)^2.}
$$

The full transpose includes the adjoint color metric. The antisymmetry of $\operatorname{ad}(a_\mu)$ and $\gamma_\mu^TC=-C\gamma_\mu$ give $d(a)^TC=Cd(a)$. In particular the quadratic kernel coefficient contributes $-\chi^TCd(a)^2\chi/4$ to the action. [Blocked Dirac operator and Schur derivative](blocked_gluino.md) · [Craig, Eqs. (159), (174)](https://arxiv.org/html/2610.09093v1#A2.SS1)

For an independent check, take one constant Cartan link and a charged adjoint color polarization with link eigenvalue $e^{\mathrm it}$. The flat gauge transformation on the covering lattice changes a constant charged spinor into a plane wave of momentum $(t,0,0,0)$ with its induced boundary twist. Only one-dimensional reciprocal images remain in the free cell average. Differentiating the double-pole series gives

$$
\sum_{\substack{n\in\mathbb Z\\\text{one-axis reciprocal images}}}
(t+2\pi n)^{-3}
=-\tfrac{1}{2}\frac{\mathrm d}{\mathrm dt}\frac1{4\sin^2(t/2)}
=\frac{\cos(t/2)}{8\sin^3(t/2)} .
$$

The blocked propagator on this spin and color space is $(1-\mathrm i\gamma_1\cot(t/2))/2$. Its inverse, extended to $t=0$, is $1-\cos t+\mathrm i\gamma_1\sin t$. This recovers the massless nearest-neighbor result of Bietenholz and Wiese and gives $[t^2]D=\mathbf1/2$ on this charged state. [Bietenholz and Wiese, Eqs. (2.12)–(2.14)](https://arxiv.org/abs/hep-lat/9510026)

## 3. Ward identity and commutator

Near $t=0$ the positive-at-the-identity analytic branch of $(1-D/2)^{1/2}$ is defined by its power series. Put $\chi'=(1-D/2)^{1/2}\chi$. The Majorana transpose of $D$ gives the exact local identity

$$
\chi^TCD\chi=(\chi')^TC\,D(1-D/2)^{-1}\chi',\qquad
\{\gamma_5,D(1-D/2)^{-1}\}=0 .
$$

For the anticommutator, multiply it on both sides by $1-D/2$ and use the Ginsparg–Wilson relation. The expression in the middle is odd under $t\mapsto-t$. To the order needed, the change of variable is $\chi'=(1-t d(a)/4)\chi$ through first degree in $t$.

Count both $a$ and $\chi$ as fields of degree one, and set $t=1$ after taking Taylor coefficients. The degree-three and degree-four terms of the lattice action now agree with those of dimensionally reduced continuum Yang–Mills in the variables $(a,\chi')$,

$$
S_{\rm red}=\tfrac{1}{2}
\sum_{\substack{1\le\mu<\nu\le4\\\text{orthonormal two-form components}}}
\|[a_\mu,a_\nu]\|^2+\tfrac{1}{2}(\chi')^TCd(a)\chi'.
$$

The constant restriction has $S_2=0$. For the constant odd spinor parameter $\xi$ the reduced variations are

$$
\delta_\xi a_\mu=-(\chi')^TC\gamma_\mu\xi,\qquad
\delta_\xi\chi'=-\tfrac{1}{4}[\gamma^\mu,\gamma^\nu][a_\mu,a_\nu]\xi .
$$

Varying $a$ in the gluino term gives zero by the polarized four-dimensional Fierz identity. The gauge gradient in direction $\mu$ is $[a^\nu,[a_\mu,a_\nu]]$. Clifford multiplication of the gluino variation by $d(a)$ gives $\gamma^\mu[a^\nu,[a_\mu,a_\nu]]\xi$. Its three-gamma term is the cyclic Jacobi identity. The two variations cancel. Pulling the result back to $\chi$ gives $\delta_0S_3=0$ and $\delta_0 S_4+\delta_1 S_3=0$ on constant fields. The same cancellation holds after adding the equation-of-motion variation needed by the prescribed nonzero-momentum charge. [Compatibility with the global cubic variation](quartic_compatibility.md)

With a second odd parameter $\zeta$, the commutator of the two displayed reduced variations acts on the gauge field as

$$
[\delta_\xi,\delta_\zeta]a_\mu=2\zeta^TC\gamma^\rho\xi\,[a_\rho,a_\mu].
$$

Indeed $[[\gamma^\rho,\gamma^\sigma],\gamma_\mu]=4(\delta^\sigma{}_\mu\gamma^\rho-\delta^\rho{}_\mu\gamma^\sigma)$. On the gluino one gets the same adjoint gauge action modulo its equation $d(a)\chi'=0$. An explicit coefficient test strips the odd amplitudes from $\xi,\zeta$ to obtain ordinary spinors $u,v$. The coefficient multiplying the color field $[a_\rho,\chi']$ in excess of the gauge action is

$$
-\tfrac{1}{2}[\gamma^\rho,\gamma^\sigma](vu^T+uv^T)C\gamma_\sigma
-2(v^TC\gamma^\rho u)\mathbf1 .
$$

Right multiplication by $\gamma_\rho$ at a **fixed** $\rho$ gives the same spin matrix for each of the four choices. The replay proves this matrix equality by bilinearity on every pair of spin basis vectors. Thus the excess is a common matrix times $d(a)\chi'$. A change of field coordinates transports the identity. Adding variations proportional to the Euler derivatives preserves it modulo those derivatives since an action symmetry preserves their ideal. For the lattice this yields the degree-two interacting commutator on constant fields modulo the leading equations. [Exact Grassmann and Clifford calculation](quartic_ward.py)

## 4. Strictly positive finite-volume normalization

For every finite periodic volume the massless Majorana integral with the matched gauge action and the common Majorana measure phase has nonzero normalization. This uses the noncommuting constant backgrounds, on which a periodic zero mode at the vacuum can acquire an invertible kinetic matrix.

First, the Ginsparg–Wilson relation and $\gamma_5$-Hermiticity give $D+D^\dagger=D^\dagger D=DD^\dagger$. The finite matrix $D$ is normal, has norm at most two and has spectrum on $|1-z|=1$. For $0\le s<1$ consider the matrix $(1-s)\mathbf1+sD$. Each of its eigenvalues has positive real part. Its determinant is positive because $\gamma_5$-Hermiticity pairs nonreal eigenvalues by conjugation. Multiplying by $C$ gives an antisymmetric matrix by the Majorana transpose. Thus

$$
\left(\frac{\operatorname{Pf}\!\left(C((1-s)\mathbf1+sD)\right)}
                 {\operatorname{Pf}C}\right)^2
=\det((1-s)\mathbf1+sD)>0 .
$$

The ratio equals one at $s=0$, is continuous, and takes a nonnegative real value at $s=1$. Here $C$ includes the identity on color and sites. This gives Suzuki's fixed-phase result for this blocked operator on every admissible component. The interpolation is a finite-matrix calculation and changes no coupling in the action. [Suzuki, §5, Eq. (5.2)](https://arxiv.org/abs/hep-lat/0009036)

For strict positivity take $a_1=T_1,a_2=T_2,a_3=T_3,a_4=0$ with $T_j=-\mathrm i\sigma_j/2$, where $\sigma_j$ are the Pauli matrices. Then $[T_1,T_2]=T_3$ and its cyclic permutations hold. The Hermitian matrices $\mathrm i\operatorname{ad}(T_j)$ carry spin one. In the project's chiral Clifford basis the three spatial $\gamma_j$ are $\sigma_2\otimes\sigma_j$. Coupling the spin-one color matrices to spin $1/2$ gives the eigenvalues of their Pauli contraction as $j(j+1)-2-3/4$, namely $1$ with multiplicity four and $-2$ with multiplicity two. The remaining $\sigma_2$ has eigenvalues $+1,-1$. On the twelve constant color-spin components this gives

$$
\det(z\mathbf1-d(a))=(z^2+1)^4(z^2+4)^2,\qquad
[t^{12}]\det D(t)=\det d(a)=16 .
$$

Translation symmetry keeps this momentum block invariant for every $t$. The finitely many other lattice momenta have invertible $D[0](k)$ at the vacuum. Continuity retains all these inverses and the constant block is invertible for all sufficiently small nonzero real $t$. The links are admissible for such $t$. By continuity an open set of positive Haar measure around any one of them has nonzero Pfaffian.

The gauge action is real, finite there and nonnegative throughout its admissible domain. The boundedness of $D$ on the finite lattice supplies an integrable upper bound. Thus, writing $Z$ for the periodic link and Majorana integral with the same field-independent Berezin orientation and zero topological angle, one has

$$
0<Z/\operatorname{Pf}C<\infty .
$$

In particular division by $Z$ defines finite-volume expectations of bounded-coefficient polynomial insertions, including fermionic insertions via Pfaffian minors. Volume-uniform estimates for the continuum limit remain open. [Characteristic polynomial and Ward checks](quartic_ward.py)
