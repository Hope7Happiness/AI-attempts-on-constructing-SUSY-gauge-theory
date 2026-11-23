# A three-gluino obstruction at nonzero lattice spacing

Consider four-dimensional pure $SU(2)$ gauge theory with link variables and one adjoint Majorana gluino $\chi$. Use the [free overlap matrix $D(k)$ and momentum conventions](ward_vertices.md). The following statement concerns the classical identity required by a supersymmetric BV quantum master action regular in $\hbar$.

**Proposition.** Suppose the action and symmetry have translation-invariant, exponentially local Taylor coefficients about the trivial vacuum on the infinite lattice. Suppose the quadratic gluino operator is Craig's free overlap operator with Wilson mass one. The one-link variation of the two-gluino operator is gauge covariant, obeys the linearized Ginsparg–Wilson identity, and respects reflection of axes 2 and 3 with the ordinary spin and link actions. Assume a vacuum-preserving, color-equivariant odd symmetry with the usual zero-momentum gauge-potential transformation for every constant supersymmetry parameter. Then its cubic Ward equation has no solution. The quadratic gauge action and the linear transformations at nonzero momentum may be chosen freely. The standard adjoint overlap interaction satisfies the hypotheses on the vertex.

## 1. Putting three gluinos on shell

Let $S_2,S_3$ be the homogeneous quadratic and cubic parts of the action. Let $\delta_0,\delta_1$ be the linear and quadratic parts of the symmetry variation with its constant odd parameter included. The term of degree three in classical invariance is

$$
\delta_0 S_3+\delta_1 S_2=0 .
$$

Set the link fluctuation to zero and put the three external gluinos on the free equations. Then $\delta_1 S_2$ vanishes. The only surviving variation is the replacement of the gauge leg in the one-gluon/two-gluino vertex by $\delta_0 A$. This is also the term of antifield number zero linear in the rigid supersymmetry ghost in the classical BV equation. Higher-antifield terms do not enter it.

Choose fermion momenta $p,-p,0$ with $p=(t,0,0,\mathrm i E)$, $\sinh E=\sin t$ and $t>0$ sufficiently small. Thus

$$
\sin p=\sin t\,(1,0,0,\mathrm i),\qquad
\omega(p)=-M(p)=\cos t+\cosh E-1,\qquad
D(p)=\frac{\mathrm i\sin t}{\omega(p)}(\gamma_1+\mathrm i\gamma_4).
$$

The $\omega$ branch is fixed by continuation from $k=0$. Exponential decay of the vertex kernels gives convergence after small imaginary momentum shifts. Momentum conservation leaves two independent complex momenta. The identity theorem extends a Ward identity on their real open set to this neighborhood.

For the spinor calculation use the ordinary Euclidean chiral basis. With $\sigma_j$ the Pauli matrices for $j=1,2,3$, take

$$
\gamma_j=\begin{pmatrix}0&-\mathrm i\sigma_j\\ \mathrm i\sigma_j&0\end{pmatrix},
\qquad
\gamma_4=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\qquad C=\gamma_2\gamma_4 .
$$

For $u=(1,-1,0,0)^T$ and $v=(0,0,1,1)^T$, direct multiplication gives

$$
(\gamma_1+\mathrm i\gamma_4)u=(\gamma_1+\mathrm i\gamma_4)v=0,\qquad
\gamma_5u=u,\quad\gamma_5v=-v,\qquad
(u^TC\gamma_\mu v)_{\mu=1}^4=(2\mathrm i,0,0,-2).
$$

Here $\gamma_5=\gamma_1\gamma_2\gamma_3\gamma_4$. Both spinors therefore solve the free equation at all three momenta. Their momenta label three different adjoint color directions $T_1,T_2,T_3$ with $(T_1,[T_2,T_3])\ne0$ in the adjoint invariant metric. Write their independent Grassmann amplitudes as $\theta_1,\theta_2,\theta_3$ and use the constant parameter $\xi=\eta v$ with an independent odd amplitude $\eta$.

In what follows $\delta_0 S_3[u,v,u]$ denotes the coefficient for these polarizations, listed in momentum order $p,-p,0$, after removing the common color factor $(T_1,[T_2,T_3])$, the ordered product $\theta_1\theta_2\theta_3\eta$, and the momentum-conservation factor. No choice of normalization for the color basis is required. Link variations are derivatives in $U=e^A$, so a link tangent acts by $\operatorname{ad}(A)$ on adjoint color. In $\chi^TC\,\delta D[A]\chi/2$ exchanging the two gluinos reverses the Grassmann and color signs together. The two orderings cancel the factor $1/2$. With the zero-momentum transformation $\delta_0 A_\mu=-\chi^TC\gamma_\mu\xi$ the stripped sign in the cyclic coefficient is positive.

## 2. The zero-momentum gauge leg

Write $\delta_\mu D(k+h,k)$ for the color-stripped one-gluon vertex with incoming fermion momentum $k$, outgoing momentum $k+h$, and gauge momentum $h$. The adjoint $SU(2)$ color factor is unique since its only invariant three-index tensor is the alternating tensor. Infinitesimal gauge covariance of the links implies

$$
\delta D[q(h)](k+h,k)=D(k+h)-D(k),
\qquad
\delta_\mu D(k,k)=\frac1{\mathrm i}\partial_{k_\mu}D(k).
$$

Here $\delta D[q(h)]$ is the directional derivative in the link vector $q(h)$. A site parameter of momentum $h$ changes the link tangent by $-q_\mu(h)$ times that parameter. The second equality follows by differentiation at $h=0$ using regularity of the vertex. At $k=-p$, the derivative of $M/\omega$ multiplies $u^TCv=0$. The derivative of $1/\omega$ in the vector term multiplies $(\gamma\cdot\sin p)v=0$. Hence

$$
u^TC\,\delta_\mu D(-p,-p)\,v
=\frac{\cos p_\mu}{\omega(p)}u^TC\gamma_\mu v .
$$

For the two terms with polarizations $(u,v,u)$ and $(v,u,u)$, the gauge leg at zero momentum contributes the same number,

$$
\sum_{\substack{\mu=1,\ldots,4\\\text{link directions}}}
\frac{\cos p_\mu}{\omega(p)}(u^TC\gamma_\mu v)^2
=\frac{4(\cosh E-\cos t)}{\cos t+\cosh E-1}.
$$

The expression is positive and $\lim_{t\to0}t^{-2}\,4(\cosh E-\cos t)/(\cos t+\cosh E-1)=4$. The limit follows from $(\cosh E-\cos t)(\cosh E+\cos t)=2\sin^2 t$. Its power of momentum is compatible with perturbative restoration in the continuum limit. [Suzuki, Eqs. (4.22)–(4.23)](https://arxiv.org/abs/1202.2598)

## 3. Eliminating all nonzero-momentum transformations

For a vertex between external momenta $r,s$ with gauge momentum $-r-s$, the spin matrix is $C\,\delta_\mu D(-r,s)$. The Majorana transpose condition makes $w^TC D(-r)=0$ whenever $D(r)w=0$. Differentiating $\gamma_5D+D\gamma_5=D\gamma_5D$ gives

$$
\gamma_5\,\delta_\mu D+\delta_\mu D\,\gamma_5
=D(-r)\gamma_5\,\delta_\mu D+\delta_\mu D\,\gamma_5D(s).
$$

Between on-shell gluinos the right side vanishes. Since $\gamma_5^T C=C\gamma_5$, a matrix element with two $u$ spinors vanishes, as does one with two $v$ spinors.

For opposite chiralities only the odd Clifford part of $\delta_\mu D$ contributes. At $p,-p,0$, reflection of axis 2 or 3 fixes all momenta. Reversal of a link in its own direction contributes a minus sign and a shift phase equal to one in these transverse directions. Thus an allowed Clifford monomial contains $\gamma_2$ exactly when $\mu=2$, and $\gamma_3$ exactly when $\mu=3$, with Clifford powers already reduced. The possibilities are

| Gauge direction | Allowed odd matrices | Bilinear between $u$ and $v$ |
|---|---|---|
| $1$ or $4$ | $\gamma_1,\gamma_4$ | $C\gamma_1$ and $C\gamma_4$ are symmetric |
| $2$ | $\gamma_2,\gamma_1\gamma_2\gamma_4$ | both zero in either spinor order |
| $3$ | $\gamma_3,\gamma_1\gamma_3\gamma_4$ | both zero in either spinor order |

For instance $\gamma_1\gamma_2\gamma_4$ equals $\gamma_3\gamma_5$ up to sign, and $u^TC\gamma_3v=0$. This proves, **at fixed ordered momenta**, $u^TC\,\delta_\mu D\,v=v^TC\,\delta_\mu D\,u$ for each direction. The coefficient functions of the allowed matrices may be arbitrary.

Now take the first two Ward coefficients below with plus signs and the third with a minus sign. When the varied field carries $p$ and its spinor is $u$, its two appearances leave the unvaried spinors $u,v$ exchanged at fixed momenta. They cancel by the identity just proved. When the varied field at $p$ has spinor $v$, the unvaried pair is $u,u$ and gives zero. The same two cancellations hold at $-p$. At zero momentum the third coefficient has an unvaried $u,u$ pair. The first two coefficients each give the value from §2. Consequently

$$
\boxed{\displaystyle
\delta_0 S_3[u,v,u]+\delta_0 S_3[v,u,u]-\delta_0 S_3[u,u,v]
=\frac{8(\cosh E-\cos t)}{\cos t+\cosh E-1}>0 .}
$$

All three coefficients would have to vanish because $\delta_1S_2=0$ on these legs. This proves the proposition. Whenever a replacement fermion kernel has these same null spinors and reflection selection rules, its zero-momentum gauge vertex fixed by $\partial D/\partial k_\mu$ must make the contraction in §2 vanish. A continuum cell average realizes this condition. [Construction and locality proof](blocked_gluino.md)

## 4. Direct overlap calculation and the proposed free charge

For the standard overlap interaction the one-link vertex can be obtained without the reflection argument. Put $X=D_W-1$ in the overlap polar decomposition $D=1+X(X^\dagger X)^{-1/2}$. The free symbol of $X^\dagger$ is $X(-k)$ under analytic continuation. The variation in one link direction is

$$
\delta_\mu X(k',k)=
\frac{(\gamma_\mu-1)e^{\mathrm i k_\mu}
      +(\gamma_\mu+1)e^{-\mathrm i k'_\mu}}2,\qquad
\delta_\mu X^\dagger=\gamma_5(\delta_\mu X)\gamma_5 .
$$

The divided difference of $z^{-1/2}$ at $\omega(k')^2,\omega(k)^2$ is $-1/[\omega(k')\omega(k)(\omega(k')+\omega(k))]$, also at coincident arguments. Substitution into the derivative of the polar decomposition gives

$$
\delta_\mu D(k',k)=
\frac{\delta_\mu X(k',k)
-(D(k')-1)\,\delta_\mu X^\dagger(k',k)\,(D(k)-1)}
{\omega(k')+\omega(k)} .
$$

On shell $D(s)w_s=0$ and $w_r^TC D(-r)=0$ for the ordinary test spinors $w_s,w_r$. The matrix element reduces to

$$
w_r^TC\,\delta_\mu D(-r,s)\,w_s
=\frac{e^{\mathrm i r_\mu}+e^{\mathrm i s_\mu}}
{\omega(r)+\omega(s)}\,w_r^TC\gamma_\mu w_s .
$$

For the [specific free charge](ward_vertices.md), $\delta_0 A(-p;v,\xi)=0$. At $p$ the variation from $u,\xi$ is a pure gauge vector. Indeed the term with the spin identity vanishes by $u^TCv=0$ and

$$
\frac{1+e^{\mathrm i p_\mu}}{2\omega f_\mu}\sin p_\mu
=\frac{\omega+1}{2\mathrm i}\,q_\mu(p).
$$

The vector of spinor bilinears in §1 is a multiple of $\sin p$. Gauge covariance kills this longitudinal insertion between the other on-shell fermions. Thus for this charge the **single** coefficient $\delta_0 S_3[u,v,u]$ already equals the positive number in §2 for every analytic gauge-covariant vertex with the given free $D$, including vertices without the reflection or chiral hypotheses of the proposition.

At $\cos t=1/5$, $\cosh E=7/5$, $\omega=3/5$. The direct polar derivative gives contributions $(0,0,8)$ from the varied legs $p,-p,0$. The three-polarization combination gives $16$ even with sixteen independent symbols for the nonzero-momentum gauge-field variations. The sign contradiction in §3 uses the whole family $t\downarrow0$ and therefore works in arbitrarily narrow locality strips. [Exact vertex calculation](ward_vertices.py)
