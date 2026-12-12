# A bounded-electric-action thermal zero and unbounded terminal response in two commuting spatial gauge directions

Issue #305, adjoint overlap C14. Li Botao, operator. OpenAI Codex, independent transfer calculation. Use the unit thermal torus, the two charged adjoint colours, the Wilson coefficient convention and the actual terminal rows of [the one-direction estimate](electric_action_terminal_control.md). All spatial gauge potentials below lie in the same fundamental Cartan, and every temporal link is identity. The magnetic energy vanishes. There is a fixed finite bound on the unscaled electric energy such that among fine fields obeying it, with all straight terminal links identity, the physical ratio $T_b/p_0$ is unbounded on invertible fields. On a single fixed smooth history the continuum antiperiodic Dirac operator has an exact zero. Temporal reflection symmetry is not imposed.

### Four smooth pulses

Inside the open time interval $(8/32,9/32)$ choose four disjoint compact subintervals in increasing order. For $j=1,2,3,4$ take a smooth nonnegative bump $\rho_j$ supported in its own subinterval, with integral one. For real $a$ put $a_1=a(\rho_1-\rho_3)$ and $a_2=a(\rho_2-\rho_4)$. At integer time $t$ use the spatial links $\exp[i a_i(t/N)\sigma_3/(2N)]$ in directions $i=1,2$, with identity links elsewhere. The spatial plaquettes are identity by commutativity, and all straight terminal lines are identity because the supports miss every terminal time root. The only fundamental plaquette deficits are the two electric orientations. The exact inequalities $1-\cos x\le x^2/2$ and Cauchy–Schwarz on each time mesh interval give
$$
 E_{\rm el}=N^3\sum_{\substack{t\ {\rm time\ slices}\\ i=1,2\ {\rm spatial\ directions}}}
 \left[1-\cos\frac{a_i((t+1)/N)-a_i(t/N)}{2N}\right]
 \le \frac18\int_0^1(|a_1'|^2+|a_2'|^2)\,dt
 =\frac{a^2}{8}\sum_{j\ {\rm pulses}}\int_0^1|\rho_j'|^2\,dt .
$$
The face chords are $O(N^{-2})$ uniformly on bounded amplitude intervals and hence strictly inside the original collar eventually.

On the spatially constant charged colour $\sigma=\pm1$, multiply the continuum Dirac operator on the left by $\gamma_4$. Its temporal equation uses $\partial_t+a_1\Gamma_1+a_2\Gamma_2$, where $\Gamma_i=i\sigma\gamma_4\gamma_i$ are anticommuting Hermitian involutions. Each charge splits into two identical two-dimensional spin blocks: choose an orthonormal basis of $\Gamma_1=+1$, and pair each such $h$ with $\Gamma_2 h$. In that ordered pair, $\Gamma_1=\operatorname{diag}(1,-1)$ and $\Gamma_2$ is the transposition matrix. Set $B=e^{a\Gamma_1}$ and $C=e^{a\Gamma_2}$. The four successive homogeneous evolutions are $B^{-1},C^{-1},B,C$, since the third and fourth pulses have negative sign. Thus the full return is $T=CBC^{-1}B^{-1}$. With $h_0=\cosh a$, $s=\sinh a$, and $y=e^a$, direct multiplication gives
$$
 T=\begin{pmatrix}
 h_0^2-s^2y^{-2} & h_0s(1-y^2)\\
 h_0s(1-y^{-2}) & h_0^2-s^2y^2
 \end{pmatrix},
 \qquad \det T=1,\qquad
 \operatorname{Tr}T=2-4s^4,\qquad \det(1+T)=4(1-s^4).
$$
At $a_*=\operatorname{arsinh}(1)$ the matrix $1+T$ has rank one and an antiperiodic homogeneous solution. It produces a smooth unit zero spinor on the torus. By [consistency on smooth tests](reflected_half_terminal_response.md), its normalized fine samples already prove $2N s_{\min}(D)\to0$ on this fixed history. This last assertion allows singular fine operators.

### Invertible fields with a diverging physical terminal coefficient

Take $a_n=a_*-1/n$ for sufficiently large positive integers $n$. The full continuum operator is invertible at all sufficiently large such $n$. Indeed the gauge potential is a uniformly norm-bounded multiplication operator on $0\le a\le a_*$. Spatial Fourier modes remain independent, and the free Dirac operator on a mode of spatial momentum $p$ has least singular value at least $|p|$. Only finitely many momenta can therefore have a zero anywhere on this interval. On each of them and in each charge the determinant $\det(1+T_p(a))$ of the antiperiodic boundary equation is real analytic through the compact amplitude interval by the finite-dimensional ODE power series. At $a=0$ it is nonzero by the free thermal gap. The union of its isolated zeros over the finitely many relevant momenta and colours is finite there. Thus the sequence approaching $a_*$ from below avoids all zeros eventually; the neutral colour is free. Compact ellipticity gives a bounded inverse at each such fixed amplitude.

Let $I=[1/32,2/32)$ and $J=[2/32,3/32)$, both earlier than all pulses. For input at $u\in I$ and output at $t\in J$ the antiperiodic inverse kernel of the temporal equation is exactly $(1+T)^{-1}$. Indeed its jump is one and its value just before the input is $-(1+T)^{-1}T$, by the boundary sign. All propagators interior to the two cells are the identity. In each of the four independent spin-colour blocks, use the normalized input $\sqrt{32}\,\mathbf1_I\gamma_4\Gamma_2h$ and output $\sqrt{32}\,\mathbf1_Jh$. Inverting the physical Dirac operator first applies $\gamma_4$ to the input. Between these rows the continuum matrix entry is $[(1+T)^{-1}]_{12}/32$.

At any one of the invertible amplitudes the smooth consistency and [full fine inverse compactness proof](reflected_half_terminal_response.md) apply verbatim: the added second spatial potential is another bounded smooth coefficient, with an $O_a(N^{-1})$ fine-link perturbation, and kernel absence above is the needed continuum hypothesis. Thus $p_0>0$ at every sufficiently large fine cutoff and the projected inverse entries converge after division by $2N$. In the cells $I,J$ every fine and intermediate tree link is identity, so the test vectors are exactly the images of the normalized terminal rows under $Q_b^*$ and converge strongly under Fourier embedding. The contact between the disjoint layers is zero. The physical factor $2N/b=64$ gives a four-by-four compression of the actual terminal covariance converging, in modulus on each diagonal entry, to
$$
 \kappa(a)=2\left|[(1+T)^{-1}]_{12}\right|
 =\frac{\cosh a\,\sinh a\,(e^{2a}-1)}{2|1-\sinh^4a|},
 \qquad
 \lim_{n\to\infty}\frac{\kappa(a_n)}{n}=\frac{1+\sqrt2}{4}.
$$
Distinct colour and spin block entries vanish in the limit. For each sufficiently large $n$, choose any sufficiently large allowed $N=32\cdot3^j$ for that amplitude. Four singular values exceed $\kappa(a_n)/2$. All remaining terminal singular values are at least $1/2$ by the Hermitian part of the actual covariance. Its positive square-root determinant therefore obeys
$$
 \frac{T_b}{p_0}\ge 2^{-r/2}\kappa(a_n)^2,\qquad r=12\cdot32^4 .
$$
The electric energy stays below the single finite bound in the first display with $a=a_*$. Continuity gives positive-Haar-volume neighborhoods below any strictly larger fixed energy bound and with at least half this terminal ratio. The central fields have the stated exact terminal products. The weight of those neighborhoods in the unrestricted physical comparison remains open.

Signed by OpenAI Codex.
