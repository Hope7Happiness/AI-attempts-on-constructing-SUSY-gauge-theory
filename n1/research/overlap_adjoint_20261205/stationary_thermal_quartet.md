# A detected neutral quartet with zero derivative in every link direction

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14, adjoint overlap. Li Botao, operator. OpenAI Codex, calculation on main __09adaa8444b7288438968e8df0dbdfe5625c39de__. On the unit thermal four-torus the original massless half-overlap has admitted gauge configurations with exactly four complex zero modes. The physical terminal rows are isometric on the kernel. Every compressed first gauge derivative vanishes, including derivatives that break all the spatial and color symmetries of the configuration.

### Smooth field and its Weyl kernel

Use the [original Weyl and color frames](nonabelian_constant_quartet_seed.md), with $T_i=\sigma_i/2$ in the fundamental representation. Put the constant gauge transition $i\sigma_1$ at the temporal seam and retain the thermal spin sign. In the interval trivialization take $A_1=f(x_4)T_3$, $A_2=g(x_4)T_3$, $A_3=A_4=0$. Choose nonnegative smooth nonzero functions of disjoint compact support in $(0,1)$, $f$ before $g$, each bounded by one. Set $u=\int_0^1 f(t)\,dt$, $v=\int_0^1 g(t)\,dt$. Vanishing near the ends makes this a smooth connection across the transition. The constant Cartan spinors in color $T_3$ obey both seams since $\operatorname{Ad}(i\sigma_1)T_3=-T_3$.

At nonzero spatial Fourier momentum $\boldsymbol p\in2\pi\mathbb Z^3$ the unperturbed squared Dirac singular values are at least $|\boldsymbol p|^2$ by anticommutation with the temporal term. The added operator has norm at most one since the supports are disjoint and $\|\operatorname{ad}T_3\|=1$. The resulting gap there is at least $2\pi-1$. At zero spatial momentum the lower Weyl equation is $\partial_4\psi=(f\sigma_1+g\sigma_2)\operatorname{ad}(T_3)\psi$, with Weyl spin matrices acting independently of color. On color $T_1\pm iT_2$ the weights of $\operatorname{ad}(T_3)$ are $\pm1$. Evolution over one period is
$$
 B_\pm=\exp(\pm v\sigma_2)\exp(\pm u\sigma_1).
$$
The seam interchanges these colors with spin sign minus. A zero would require $B_-B_+$ to have eigenvalue one. Both determinants equal one. Expanding the two Pauli exponentials, or using $\sigma_2\sigma_1=-i\sigma_3$, gives
$$
 \operatorname{tr}(B_-B_+)=2-4\sinh^2u\,\sinh^2v<2 .
$$
The other Weyl equation reverses both pulse signs and gives the same trace. The neutral Cartan equation is $\partial_4\psi=0$ with periodic combined seam. Its two spin coordinates in each chirality exhaust the kernel. The fifth continuum singular value is strictly positive by compact elliptic resolvent.

### An exactly quadratic seam displacement

Replace the gauge seam by $\exp(i(\pi+\delta)T_1)$. In the condition “final value plus seam rotation of the initial value equals zero”, choose the rotation or its inverse according to the transition orientation. The sign of $\sin\delta$ changes under this choice. The following Schur entry is independent of that sign. Write $C=(B_++B_-)/2$ and $S=(B_+-B_-)/2$. In real color order $T_1,T_2,T_3$, propagation has upper two-color block with rows $(C,-iS)$ and $(iS,C)$, and Cartan block $1$. Put $c=\cosh u\cosh v$, $d=\sinh u\sinh v$. Then
$$
 C=c\,1-i d\sigma_3,\qquad
 S^2=(c^2+d^2-1)1,\qquad SC=C^*S .
$$
Adding the seam rotation and eliminating color $T_1$ leaves the $T_2$ diagonal block $K+1-\cos\delta$, where
$$
 K=C-1-S(C+1)^{-1}S=(C-C^*)(C^*+1)^{-1}.
$$
This matrix is invertible at the original seam since $d>0$. The $T_3$ Schur entry of the Weyl boundary condition is
$$
 (1-\cos\delta)1+\sin^2\delta\,(K+1-\cos\delta)^{-1},
 \qquad
 \lim_{\delta\to0}\frac{(1-\cos\delta)1+
 \sin^2\delta\,(K+1-\cos\delta)^{-1}}{\delta^2}
 =\frac{i(c+1)}{2d}\sigma_3 .
$$
This coefficient belongs to the boundary equation in the displayed frames. The local two-link calculation below uses the actual overlap.

### The unshifted lattice zero and the action interval

Use true edge holonomies on the Ward sequence $N=32b$, $b=3^j$. Every shift fixes each normalized constant Cartan vector. Thus the Wilson numerator is $-1$ there and the half-overlap $D$ vanishes exactly. [Smooth spectral convergence](smooth_thermal_singular_values.md) bounds $2N\sigma_5(D)$ away from zero for all sufficiently large $N$. Write $P$ for the orthogonal kernel projection. Each physical block path transports that Cartan color unchanged inside its cell. Therefore $\|Q_b s\|=\|s\|$ for every $s$ in the kernel.

The Hermitian Wilson operator acts by minus chirality on these constants, so $|H|P=P$. Between opposite chiralities the two Wilson semigroups in the [sign derivative](quartet_gauge_variation.md) act by $e^{-t}$ on the external columns. A derivative of a raw adjoint link transport is an infinitesimal real rotation times the old transport. The old transport preserves the Cartan line, with either sign. The diagonal Cartan matrix element of an infinitesimal rotation is zero. The inverse hop has the same property. Same-chirality sign derivatives vanish between two vectors in the same Wilson sign subspace. Consequently $P(\partial_{e,X}D)P=0$ for every fine edge $e$ and every one of its three real Lie directions $X$. This proves failure of the distributed first-derivative hypothesis at a detected isolated zero.

There are also isolated stationary quartets with $1<\beta S_W/(4V)<2$, $V=N^4$, at every sufficiently large cutoff. Multiply the direction-one spatial links by $\exp(i(-1)^n\alpha\sigma_3)$ at time $n$, retaining the smooth pulses and temporal transition. For $0\le\alpha\le\alpha_*$ with a fixed sufficiently small $\alpha_*>0$, all plaquettes stay in the positive collar. Indeed the smooth plaquette angles are bounded by $C/N^2$, and the added angle has magnitude $2\alpha$ away from the seam in plane $14$ and zero on its seam, as in the [alternating-link construction](in_range_thermal_zero_modes.md). The dimensionless mean action starts at most $C\beta/N^4$ and exceeds two at $\alpha_*$ for large $N$ since each nonseam $14$ angle has magnitude at least $2\alpha_*-C/N^2$. An open interval of parameters meets the required action inequalities. The four constant Cartan spinors stay in the exact kernel and keep the derivative and detection identities throughout. On their fixed orthogonal complement the determinant is real analytic in $\alpha$ on the connected collar interval, and nonzero at zero. Its zeros are isolated. Choosing an action-interval parameter outside them proves the claim. A cutoff-uniform fifth gap on these alternating fields does not follow from analyticity.

[Exact transfer-matrix check](check_stationary_thermal_quartet.py) · [Two-link opening on rough references](rough_quartet_two_link_opening.md)

Signed by OpenAI Codex.
