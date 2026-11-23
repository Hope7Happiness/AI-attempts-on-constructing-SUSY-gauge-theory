# The joint BV block at arbitrary flat holonomy

## 1. A zero mode missed by fixed weights

Use the torus, generators $T_i=-\mathrm i\sigma_i/2$ and Craig average $B$ of the [joint block](joint_bv.md). Coordinates $y^\mu$ have integer periods $L_\mu$ in lattice units. Put $k=4\pi$ and take the smooth periodic gauge transformation $g(y)=\exp(k y^1 T_3)$. It equals one at every lattice site. The adjoint section

$$
f(y)=g(y)T_1g(y)^{-1}
     =\cos(k y^1)T_1+\sin(k y^1)T_2
$$

has $Bf=0$ at every site. Indeed the Fourier transform of each one-dimensional Craig weight contains $(2\sin(p/2)/p)^3$.

Gauge-transform the constant connection with second component $hT_1$ and other components zero. Here $h$ is real and the convention is $A^g=gAg^{-1}-(\mathrm dg)g^{-1}$. The new connection has $A_1=-kT_3$, $A_2=h f$, $A_3=A_4=0$. It is flat and has $\partial^\mu A_\mu=0$. Its fixed-weight average is $(-kT_3,0,0,0)$ for every $h$. At this value of the coarse data all three bosonic contributions, Yang–Mills, Feynman gauge fixing and blocking, vanish. The fundamental holonomy trace around the second circle is $2\cos(h L_2/2)$. Thus gauge-inequivalent flat connections have the same coarse potential in this gauge chart.

Moreover $\nabla_A f=0$ and $P f=B^\dagger Bf=0$. Tensoring $f$ with any constant spinor gives an exact kernel vector of $\not D_A+2P$. The gauge-fixed Faddeev–Popov operator with the same scalar block also kills $f$, and $f\,\mathrm dy^2$ differentiates the full line of bosonic stationary solutions. This failure already occurs at zero curvature. [Craig, Eqs. (137)–(140)](https://arxiv.org/html/2610.09093v1#A1.SS1)

## 2. A covariant background family

Fix a smooth reference potential $\bar A$ on the trivial bundle. Average a fluctuation $u$ in the adjoint bundle after parallel transport along the straight radial segment from $y$ to site $i$ in the covering cube $Q_i$. The block is

$$
(B_{\bar A}u)_i=\int_{Q_i}\rho_i(y)\,\mathcal P^{\bar A}_{i\leftarrow y}u(y)\,\mathrm d^4y .
$$

Here $\mathcal P$ is parallel transport in the adjoint representation. Periodize using the covering segments, also when the cube crosses a torus seam. Under every smooth periodic continuum gauge transformation $g$, the transports intertwine $g(y)$ and $g(i)$. In particular $B_{\bar A^g}(\operatorname{Ad}_g u)_i=\operatorname{Ad}_{g(i)}(B_{\bar A}u)_i$. In the example of §1 the parallel color section now gives $(B_{\bar A}f)_i=T_1$ when $\bar A=A$. This corrects the explicit missed zero mode.

Use $A-\bar A$ as the fine gauge fluctuation, with background Feynman gauge $\nabla_{\bar A}^\mu(A-\bar A)_\mu$. For the supersymmetry and translation extension, the continuum gauge ghost $c$ transforms affinely between gauge frames. From $sA_\mu=D_\mu c+\text{gluino terms}-\mathrm i\xi^\rho\partial_\rho A_\mu$ one gets

$$
c^g=g c g^{-1}-\mathrm i\xi^\rho(\partial_\rho g)g^{-1},\qquad
c^g-\mathrm i\xi^\rho\bar A^g_\rho
  =g(c-\mathrm i\xi^\rho\bar A_\rho)g^{-1}.
$$

Indeed $\partial_\rho A^g_\mu=g(\partial_\rho A_\mu)g^{-1}-D^g_\mu[(\partial_\rho g)g^{-1}]$. The spinor transformation gives the same shift through its covariant color action. The gauge-ghost transformation follows on substitution in its bracket, using the right Maurer–Cartan identity and $s\xi^\rho=-2\epsilon\sigma^\rho\bar\epsilon$. Take the cotangent lift of the affine change, including the dual of the translation ghost, so it preserves the extended antibracket. Use the homogeneous ghost $c-\mathrm i\xi^\rho\bar A_\rho$ in the average. The nonminimal independent doublet and the spinors transform homogeneously. Holding the background fixed gives exactly the stationary master-bracket calculation of the joint block, with $B_{\bar A}$ field-independent in the varied fluctuations. Simultaneous changes of reference and dynamical gauge frame act by the adjoint fibers at lattice sites. [Continuum ghost and translation transformations, §2](https://arxiv.org/abs/hep-th/9507045)

For flat $\bar A$ each covering cube admits a parallel frame. The weighted-mean inequality in that frame gives

$$
\|u\|^2-\|B_{\bar A}u\|^2\le(52/\pi)^2\|\nabla_{\bar A}u\|^2,\qquad
\|\not D_{\bar A}u\|=\|\nabla_{\bar A}u\|.
$$

With $P_{\bar A}=B_{\bar A}^\dagger B_{\bar A}$, the scalar, gauge and Dirac gaps of the vacuum proof hold with exactly its constants. They are independent of the flat holonomies. The connection with zero fluctuation is stationary. Parallel frames on the cover differ by constant unitary holonomies, so the local Sobolev and weight-conjugation estimates use the same bounds. Equivalently, the flat covariant Fourier modes have ordinary momenta shifted by the commuting holonomy phases. The implicit-function and locality proofs therefore give an analytic untwisted classical master action near **every flat reference**, including its full periodic gauge orbit. Changes of reference on common regular charts have the classical canonical transport of §4.

## 3. A gap for weak curvature

Let $F_0$ be the largest supremum norm of the six adjoint curvature matrices in the orthonormal frame. For $F_0\le10^{-6}$ in unit cells the fine quadratic blocks remain invertible about the reference, with a uniform $L^2$ gap. Work in radial gauge on $Q_i$, writing $r=y-i$. The radial formula

$$
\bar A_\mu(r)=\int_0^1 t r^\nu F_{\nu\mu}(tr)\,\mathrm dt,\qquad
\sup_{Q_i}\|\bar A_\mu\|\le 39F_0/16
$$

uses $|r^\nu|\le13/8$. In the norm over all four one-form components the bound for multiplication is $39F_0/8$. Apply the cube mean estimate in these radial frames and the triangle inequality in the direct sum of cube gradient spaces. With $C=52/\pi$ this gives

$$
(1-39 C F_0/8)\|u\|\le \|B_{\bar A}u\|+C\|\nabla_{\bar A}u\|.
$$

The scalar Hessian is $-\nabla_{\bar A}^2+6P_{\bar A}$. The gauge Hessian has the additional curvature matrix $-2\Omega_\mu{}^\nu$, of one-form operator norm at most $6F_0$ by its row and column sums. Cauchy–Schwarz therefore gives the lower bound for both quadratic forms

$$
\left[\frac{(1-39 C F_0/8)^2}{C^2+1/6}-6F_0\right]\|u\|^2
>\frac1{500}\|u\|^2 \qquad(u\ne0).
$$

For the gluino, squaring the Dirac operator bounds $\|\nabla_{\bar A}u\|\le\|\not D_{\bar A}u\|+\sqrt{6F_0}\|u\|$. For a unit spinor let $r=\|(\not D_{\bar A}+2P_{\bar A})u\|$. Accretivity gives $\|B_{\bar A}u\|\le\sqrt{r/2}$. If $r\le1$, then

$$
\tfrac9{10}<1-C(39F_0/8+\sqrt{6F_0})
\le [1/\sqrt2+C(1+\sqrt2)]\sqrt r .
$$

The adjoint obeys the same bound, proving surjectivity. These estimates apply to every smooth reference satisfying the curvature bound. When it is also a Yang–Mills solution, $\nabla_{\bar A}^\mu F_{\mu\nu}=0$, it is stationary at zero coarse fluctuation and zero sources. Elliptic regularity at that fixed smooth reference gives the same local existence argument for the classical master action. Period-uniform higher-derivative locality was established above for the flat family. [Gauge fluctuation operator](joint_one_loop.md) · [Radial inverse estimate for the compact gluino](blocked_gluino.md) · [Exact Fourier and rational-bound check](background_gap.py)

## 4. Classical canonical transport of the reference

Let $\bar A$ and the gauge fermion vary smoothly with a real parameter $t$ on a common chart where the fine stationary solution is regular. Work with the translation ghost and its dual included in the bracket. Before stationarizing, adjoin an independent physical and ghost copy $w$ with Gaussian action $G(w)$. Write the total action in coordinates $v=w+B_t\phi$, keeping the fine coordinates $\phi$, by the cotangent lift. The old fine antifield is $\phi^*_{\rm new}+B_t^Tv^*$. For the block alone, differentiation of the resulting action at fixed new coordinates is its bracket with the odd generator $-\langle v^*,\dot B_t\phi\rangle$. Indeed its Hamiltonian vector field differentiates $v$ by $-\dot B_t\phi$ and the new fine antifield by $\dot B_t^Tv^*$. Reference splitting and change of gauge fermion are also time-dependent canonical changes prior to stationary elimination. The algebraic multiplier $b$ can be kept in the fine stationary variables during this argument, with $b^*=0$. Its $-g^2$ Hessian gives the reduction in the vacuum proof. Consequently the uneliminated action $S_t^{\rm ext}$ obeys $\partial_t S_t^{\rm ext}=(S_t^{\rm ext},K_t)$ for the sum of the transported canonical generators $K_t$.

Let $\mathcal C_t$ be the graph $\phi^*_{\rm new}=0$, $\partial_\phi S_t^{\rm ext}=0$. The Hamiltonian differential $Q_t=(S_t^{\rm ext},\,\cdot\,)$ is tangent to this graph. In fact $Q_t\phi^*_{\rm new}$ is the fine Euler derivative up to its BV sign, and $Q_t^2\phi^*_{\rm new}=0$ by the full master equation. The stationary Hessian is invertible, so these constraints define the graph in the ordinary implicit-function coordinates. On functions of the coarse variables alone the restricted $Q_t$ equals $(S_{{\rm lat},t},\,\cdot\,)$ by stationary differentiation. Tangency gives the same equality for pullbacks of arbitrary functions to $\mathcal C_t$. The variation of the graph itself contributes zero to the stationary value. Thus

$$
\partial_t S_{{\rm lat},t}
   =(S_{{\rm lat},t},\,K_t|_{\mathcal C_t}).
$$

This gives a classical BV canonical equivalence on sufficiently short regular paths of reference data. For several parameters adjoin their odd differentials and duals before making the cotangent change. The initial action includes the Hamiltonian for the exterior derivative on the parameter space. Stationary elimination applies over its exterior algebra by §3 of the vacuum proof. Removing that Hamiltonian leaves the parameter-dependent master equation with the exterior derivative added to the BV bracket equation, including its two-form consistency condition. This transport uses local regular lifts. A global quantum integration measure across the singular stationary sets of the fixed block is a separate requirement. [Stationary bracket and singular response](joint_bv.md) · [Finite-dimensional quantum pushforward](zero_mode_quantum.md)
