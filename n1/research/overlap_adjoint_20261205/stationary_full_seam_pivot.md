# The full $SU(2)$ pivot of the two-pulse thermal seam

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Fix the [two smooth disjoint color-$T_3$ pulses](stationary_thermal_quartet.md), the antiperiodic spin transition, all noncrossing links and the identity relative transports of every pair of temporal crossing links. Give their common fundamental pivot $g$ normalized Haar measure. The pulse integrals $u,v$ give $c=\cosh u\cosh v>1$ and $d=\sinh u\sinh v>0$. Write
$$
 g=x\,1+i\big(s\cos\varphi\,\sigma_1+s\sin\varphi\,\sigma_2+z\sigma_3\big),
 \qquad r^2=x^2+z^2,\qquad s=\sqrt{1-r^2}.
$$
A constant conjugation around $T_3$ removes $\varphi$ without changing either pulse. Use $\varphi=0$ for the matrices below. The zero set of the continuum Dirac operator as a function of $g$ is exactly the circle $r=0$. On the original half-normalized lattice overlap this remains the exact zero set for all sufficiently large $N=32b$. At each such cutoff the conditional vacuum and source moments of $T_b/p_0$ on the entire pivot are finite exactly for $0\le p<3/2$ and $0\le p<1/2$, respectively.

### Exact pivot determinant

At zero spatial momentum take the lower Weyl equation in the [two-pulse frame](stationary_thermal_quartet.md). Let $U$ be its unforced unit-time evolution. The two charged colors of $\operatorname{ad}(T_3)$ have spin propagators $B_\pm=\exp(\pm v\sigma_2)\exp(\pm u\sigma_1)$, with $\det B_\pm=1$, $\operatorname{tr}B_\pm=2c$. Cartan propagation is the identity. The boundary matrix is $U+R$ with $R=\operatorname{Ad}(g)$ acting trivially on spin. In real color order $T_1,T_2,T_3$,
$$
 R=\begin{pmatrix}
 1-2z^2&2xz&2sz\\
 -2xz&2x^2-1&2xs\\
 2sz&-2xs&2r^2-1
 \end{pmatrix}.
$$
For $r>0$ first eliminate the Cartan spin block $2r^2\,1$. The horizontal color contribution of $R$ to the remaining two-color matrix becomes
$$
 \begin{pmatrix}1-2z^2&2xz\\-2xz&2x^2-1\end{pmatrix}
 -\frac{1}{2r^2}\binom{2sz}{2xs}(2sz,-2xs)
 =\frac{1}{r^2}\begin{pmatrix}x^2-z^2&2xz\\-2xz&x^2-z^2\end{pmatrix}.
$$
In the charged basis this has eigenvalues $\eta_\pm=(x\pm iz)^2/r^2$, with $\eta_+\eta_-=1$. Pairing these two values with $B_\pm$ in either order gives
$$
 \begin{aligned}
 \det(U+R)
  &=4r^4(1+2c\eta_++\eta_+^2)(1+2c\eta_-+\eta_-^2)\\
  &=16\big[(c+1)x^2+(c-1)z^2\big]^2 .                    \tag{1}
 \end{aligned}
$$
Continuity gives the equality on the circle, where the exact kernel consists of the constant Cartan spinors. The other Weyl block is minus the adjoint, and at every nonzero spatial momentum the floor is $2\pi-1$, uniformly in the temporal transition.

### Oriented Cartan matrix and its lattice comparison

To retain the matrix and its sign, eliminate the horizontal colors first. Put $C=(B_++B_-)/2=c\,1-id\sigma_3$ and $S=(B_+-B_-)/2$. Then $S\sigma_3=-\sigma_3 S$ and $S^2=(c^2+d^2-1)1$. At $r=0$ the horizontal inverse $L$ is the inverse of the following two-color block:
$$
 L^{-1}=\begin{pmatrix}C+1&-iS\\iS&C-1\end{pmatrix}.
$$
Eliminating either diagonal gives
$$
 L_{11}=(C^*-1)(C^*-C)^{-1}
       =\tfrac12\,1-\tfrac{i(c-1)}{2d}\sigma_3,\qquad
 L_{22}=(C^*+1)(C-C^*)^{-1}
       =-\tfrac12\,1+\tfrac{i(c+1)}{2d}\sigma_3.
$$
The off-diagonal difference is
$$
 L_{12}-L_{21}
 =i\big[(C+1)^{-1}SL_{22}+L_{22}S(C+1)^{-1}\big]
 =i\big[S(C-C^*)^{-1}+(C-C^*)^{-1}S\big]=0.
$$
The horizontal inverse changes by $O(r^2)$, since all horizontal entries of the seam change by $O(r^2)$. The Cartan boundary Schur matrix is consequently
$$
 2r^2\,1-4(z,-x)L\binom{z}{x}+O(r^4)
 =\frac{2i}{d}\big[(c+1)x^2+(c-1)z^2\big]\sigma_3+O(r^4).      \tag{2}
$$
The angular minimum of its leading singular value divided by $r^2$ is $2(c-1)/d>0$.

For the physical lower Weyl operator let $I$ embed a two-spin column as a unit-interval constant Cartan spinor and let $P=II^*$. Smear the seam after the pulses into the common bundle at $g=i\sigma_1$. Write $x=\sin t\cos\alpha$, $z=\sin t\sin\alpha$ so that
$$
 g=\exp\big[it(-\cos\alpha\,\sigma_1+\sin\alpha\,\sigma_2)\big]\,i\sigma_1 .
$$
The smearing frame equals identity plus $O(|t|)$ in uniform norm and the continuum operator in the fixed bundle is affine in $t$. The coefficient in (2) at order $t^2$ is
$$
 H(\alpha)=\frac{2i}{d}
 [(c+1)\cos^2\alpha+(c-1)\sin^2\alpha]\sigma_3 .
$$
The forced interval solution has boundary datum $-(U+R)^{-1}U\int_0^1 U(\tau)^{-1}F(\tau)\,d\tau$, where $U(\tau)$ is the evolution to $\tau$ and $F$ is the lower Weyl forcing. Along Cartan color this integral reduces to $I^*F$; mixing with one charged leg contributes $O(|t|^{-1})$ in the inverse. Smearing changes a leading inverse of size $O(t^{-2})$ by at most $O(|t|^{-1})$. Thus the projected lower Weyl inverse in the fixed bundle is $-t^{-2}H(\alpha)^{-1}+O(|t|^{-1})$, uniformly in angle. It is exactly the inverse of the lower Weyl operator's Cartan Schur matrix. In the fixed sampled Cartan spin frames the continuum lower operator quadratic term is therefore
$$
 -\frac{2i}{d}\big[(c+1)x^2+(c-1)z^2\big]\sigma_3 .                \tag{3}
$$
The upper operator quadratic term is minus its adjoint.

In the two-dimensional exponential coordinate, use $t_1=t\cos\alpha$, $t_2=t\sin\alpha$; these coordinates coincide with $x,z$ through second order. The smeared continuum operator on every line $(t_1,t_2)=t(h_1,h_2)$ is affine in $t$. For $A_N=2ND_N$, the scaled half overlap, the corresponding elementary transport derivatives cost $C_j|h|^j N^{-j}$. The gapped sign contour gives $\|\partial_h^j A_N\|\le C_j |h|^j N^{1-j}$ through order three. The exact Cartan projection $P_N$ reduces $A_N(0)$, its hard inverse is uniformly bounded, and $P_N\partial_h A_N(0)P_N=0$ exactly. Let $S_N$ denote its four-slot Schur matrix. Along each of $h=(1,0),(0,1),(1,1)$ apply [the smooth sampled inverse comparison, equation (2)](stationary_seam_physical_pole.md): the first derivative is consistent on a fixed smooth test by differencing at a fixed nonzero $t$ with $\|\partial_h^2 A_N\|\le C_h/N$; the continuum hard solution for each forced Cartan column is smooth, its hard projection after sampling costs $O(N^{-1})$, and the bounded hard inverse converts the residual into column error $O(N^{-1})$. The direct compressed second derivative costs $C_h/N$. Hence in the lower Weyl block each directional quadratic coefficient $\partial_h^2 S_N(0)/2$ differs from (3) evaluated at $x=h_1,z=h_2$ by $O(N^{-1})$. Polarizing these three matrix estimates controls the mixed coefficient as well. This gives uniform $C/N$ error for all unit directions; the diagonal Weyl blocks have limiting coefficient zero. The third Schur derivative is uniformly bounded along the circle of directions. The triangular factors that restore the full operator and their inverses have norms at most $1+C|t|$. For the smallest original overlap singular value $\sigma_N(g)$ this proves
$$
 \left|2N\sigma_N(g)-\frac{2}{d}\big[(c+1)x^2+(c-1)z^2\big]\right|
 \le C r^2(r+N^{-1}),\qquad 0<r\le r_*,\quad N\ge N_* .          \tag{4}
$$
The full four-slot multiplicity, fifth gap and detection on both physical rows follow as in the [one-parameter calculation](stationary_seam_physical_pole.md), with constants uniform in $\alpha$. The gap in (4) makes the circle the sole zero in the tube.

On the compact complement $r\ge r_*$, (1) gives invertibility for every pivot. Each fixed pivot has a positive limiting scaled lattice gap by [smooth singular convergence](smooth_thermal_singular_values.md). In a chart about any fixed pivot $g_1$, smear $\log(g g_1^{-1})$ after the pulses into the $g_1$ bundle. The variation in elementary links is bounded by $C\|\log(g g_1^{-1})\|/N$. Smooth plaquettes give the fixed Wilson gap (all seam plaquettes are the identity), and the gapped contour then gives scaled overlap variation bounded by $C\|\log(g g_1^{-1})\|$. Thus the positive lower bound at $g_1$ persists on one neighborhood for all sufficiently large $N$. A finite subcover gives the claimed uniform scaled gap away from the tube.

### Conditional Haar moments on the entire pivot

The unit-quaternion Haar law is surface volume on the unit three-sphere divided by $2\pi^2$. The $(x,z)$ block of the induced metric is $1+(x,z)^{\mathsf T}(x,z)/s^2$, with determinant $1/s^2$, and the $\varphi$-entry is $s^2$. Hence
$$
 dg=\frac{dx\,dz\,d\varphi}{2\pi^2}
    =\frac{r\,dr\,d\alpha\,d\varphi}{2\pi^2}.
$$
The two-pulse gauge factors are positive and constant on this full fiber. Within the tube the hard Pfaffian $p_h$ is continuous and has positive minimum at each sufficiently large fixed $N$. Equation (4) and the [physical two-sided determinant](neutral_quartet_terminal_visibility.md), equation (4), put $p_0/p_h$ between positive constants times $r^4/N^2$, and $T_b/p_h$ between positive constants times $N^{-2}$. Outside the tube $p_0$ has positive minimum at fixed cutoff, and $T_b$ is bounded by continuity on compact $SU(2)$. With $d\nu$ the gauge-weighted pivot Haar law, the only improper integrals for $p\ge0$ are therefore comparable on both sides to the following radial integrals, with positive constants allowed to depend on $N$:
$$
 \begin{aligned}
 \int p_0(T_b/p_0)^p\,d\nu<\infty
 &\ \Longleftrightarrow\ \int_0^{r_*}r^{5-4p}\,dr<\infty
 \ \Longleftrightarrow\ p<3/2 ,\\
 \int T_b(T_b/p_0)^p\,d\nu<\infty
 &\ \Longleftrightarrow\ \int_0^{r_*}r^{1-4p}\,dr<\infty
 \ \Longleftrightarrow\ p<1/2 .
 \end{aligned}
$$
Both endpoints diverge logarithmically. The relatives and noncrossing links fixed above still specify a null exterior in full product Haar measure.

Signed by OpenAI Codex, independent investigator __phase_review__.
