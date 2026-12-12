# Two transverse thermal quartets on the actual overlap lattice

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Li Botao, operator. OpenAI Codex, independent lattice transfer and probability calculation. Input main __69a039692849ee3c5f27804495945c37a4eae471__. The continuum input is the perturbed non-Abelian thermal connection of [the two-quartet construction](double_quartet_thermal_construction.md). Its exact hypotheses for this transfer are as follows. In one smooth global gauge the continuum Dirac operator on the unit thermal torus has a two-dimensional quaternionic kernel in each chirality, and positive ninth complex singular value $g$. There are sixteen fixed smooth real gauge variations whose negative-from-positive compression to the two kernel spaces is a real isomorphism onto the space of $2$-by-$2$ quaternionic matrices. The actual transported terminal rows evaluated on normalized samples of this eight-complex-dimensional kernel have a common strictly positive least singular value for all sufficiently fine lattices. The transverse perturbed connection is used as the base; the unperturbed constant coefficients alone need not furnish this isomorphism.

### A true eight-mode zero and sixteen real local coordinates

Let $D_N(t)$ be the original half overlap at true edge transports of the continuum connection displaced by the linear combination $t\in\mathbb R^{16}$ of the given smooth one-forms. On each sufficiently fine lattice there is one $t_N$ in a fixed small parameter ball for which
$$
 |t_N|\le C/N,\qquad \dim_{\mathbb C}\ker D_N(t_N)=8 .
$$
The zero is unique *within that sixteen-parameter ball*. The first excluded scaled singular value stays above $g/2$. The eight fine zero modes comprise two quaternionic lines of each chirality, with zero index. The original $r=12\cdot32^4$ terminal rows detect their entire kernel.

Here is the finite-dimensional transfer. Use $G_N(t)=2N\,\mathrm{chir}\,D_N(t)$, whose square is $4N^2D_N^\dagger D_N$. At $t=0$, the continuum kernel samples $J_Nf=N^{-2}f$ have residual norm at most $C/N$ under $G_N$ and Gram matrix within $C/N$ of identity. The [smooth spectral comparison](smooth_thermal_singular_values.md) gives convergence of the ninth singular value of $G_N(0)$ to $g$. As in [the resolvent transfer](smooth_transverse_quartet_transfer.md), each fixed first and second partial derivative of a link transport inserts respectively one or two ordered gauge variations along an edge of length $1/N$. Their bounds propagate to the overlap via its fixed gapped Wilson contour. In particular $\|\partial_i(2ND_N)\|\le C$ and $\|\partial_i\partial_j(2ND_N)\|\le C/N$. Taking a fixed small finite difference of the smooth consistency identity on a fixed section at $t=0$ and using the affine continuum operator gives derivative consistency with error $C_f/N$.

The low projection of $G_N$ inside $|\zeta|=g/2$ therefore has rank eight on a fixed parameter ball; shrink the ball to leave a common positive distance between the contour and either spectral cluster. This projection commutes with chirality and the antiunitary because it is a spectral projection of $D_N^\dagger D_N$. Project the sampled paired continuum kernel frames and polar-normalize their Gram matrix. Denote the resulting chiral isometry by $W_N(t)$. At zero it differs from the samples by $C/N$, by the residual and the gap. Both it and the restricted $W_N^\dagger(2ND_N)W_N$ have uniformly bounded first and second derivatives: the contour formulas for the low projection and for the low Hermitian operator use the same bounded resolvents, respectively with numerators $1,\zeta$.

On this low space take the scaled Cayley transform of $D_N$, namely $2ND_N(1-D_N)^{-1}$ restricted there. It is skew Hermitian by the overlap circle and is chiral odd by chirality Hermiticity. Its negative-from-positive block in these frames is a quaternionic $2$-by-$2$ matrix $Y_N(t)$, its opposite block minus the adjoint. In real matrix coordinates one obtains
$$
 \|Y_N(0)\|\le C/N,\qquad
 \|dY_N(0)-M\|\le C/N,\qquad \sup\|d^2Y_N\|\le C ,
$$
where $M$ is the stipulated compressed continuum derivative. Indeed at zero either differentiated frame multiplies the low scaled operator of norm at most $C/N$; the middle derivative follows from the smooth-test derivative consistency and the frame approximation. The low Cayley denominator differs from identity by $O(1/N)$ with the same bound on its first derivative. These fixed-dimensional estimates hold in Frobenius norm. Shrink the ball until $\|1-M^{-1}dY_N(t)\|\le1/2$. Contraction of $t-M^{-1}Y_N(t)$ gives the stated root and the uniqueness; the same argument with $Y_N(t)-Y$ gives a uniformly invertible chart onto a common ball of output matrices. Detection follows by convergence of the eight columns and the Lipschitz dependence of the physical rows, since their tree paths have at most $4(b-1)$ links on $N=32b$.

Let $U^\circ$ denote these tuned links. For any sufficiently small fixed $\epsilon>0$ let $\mathcal T_\epsilon$ consist of all fields within maximum fundamental link chord $\epsilon/N$ of some site gauge transform of $U^\circ$. For any raw field $G$ within $\eta/N$ of $U^\circ$, write $G_e=\exp X_e\,U_e^\circ$ with $\max_e\|X_e\|\le C\eta/N$. Make the same smooth sixteen-parameter family of continuum perturbations about the tuned point, and denote its fine samples by $U(t)$ with $U(0)=U^\circ$. The fields $G(t)_e=\exp X_e\,U_e(t)$ are the right translates of the input links by $(U_e^\circ)^{-1}U_e(t)$. The change of the Wilson stencil from the smooth family, and of its parameter derivatives through order two, is at most $C\eta/N$. The Wilson contour and then the fixed scaled low contour give a change at most $C\eta$ through first order of the quaternionic matrix coordinate. The terminal paths give the same bound for the change of the row operator. Hence for $\eta$ and the parameter radius small enough, the eight-dimensional low space, its detection, the ninth gap and the real bi-Lipschitz chart persist for these arbitrary fine fields. All statements persist in site gauge transforms of the corresponding raw balls. At the tuned field the full fine link map has rank sixteen onto $Y$, so the simultaneous eight-mode zero set is locally a smooth codimension-sixteen manifold at fixed cutoff.

### The original weights on the two-singular-value window

For $i=1,2$, let $u_i$ be the ordered singular values over the quaternions of $Y$, and $z_i$ the corresponding ordered scaled overlap values, one per quartet. In ordinary complex counting $z_1=2N\sigma_1(D)$ and $z_2=2N\sigma_5(D)$. The two occurrences remain meaningful when equal values or zero occur. Undoing the low Cayley transform gives
$$
 z_i=u_i(1+u_i^2/(4N^2))^{-1/2}.
$$
Let $p_h$ be the product of square roots of all hard complex singular values. The exact massless vacuum density and the physical terminal top density $T_b$ on this entire orbit tube satisfy
$$
 p_0=p_h\,\frac{z_1^2z_2^2}{16N^4},\qquad
 c N^{-4}p_h\le T_b\le C N^{-4}p_h .                                 \tag{1}
$$
For the second estimate use the [physical Schur determinant](physical_quartet_shell_comparison.md). In its notation $M=1+t_b Q_h D_h^{-1}Q_h^\dagger$ acts on the $r$ terminal coordinates, $t_b=1/(bc_b)$ and $c_b=(1-b^{-1})/2$. The hard gap gives $\|M\|\le C$, while $\operatorname{Re}M\ge1$ by the circle, and hence $\operatorname{Re}M^{-1}\ge c$. The low determinant factor is that of $D_l+t_bQ_l^\dagger M^{-1}Q_l$. Its eight complex singular values are between $c/N$ and $C/N$ since the row map detects the entire low space and $\|D_l\|\le C/N$. Taking the square root of its determinant in modulus gives $N^{-4}$ with fixed two-sided constants. This includes vanishing $u_i$ and preserves the original top contact $c_b^{r/2}$. In particular every measurable subset of the tube where $s_i/2\le z_i\le s_i$ for both slots has top integral between positive constants times $(s_1s_2)^{-2}$ times its vacuum integral, also after dividing both integrals by the same unrestricted $Z_0$.

Let $\mathbb P_*$ be the original gauge probability with its own unrestricted partition in each case. Set $(d_1,d_2)=(4,12)$ in the top ensemble and $(d_1,d_2)=(6,14)$ in the vacuum ensemble. For fixed $K_0>0$ take $\beta=4\log N/K_0$, $N=32b$, $b=3^j$, and $V=N^4$. Uniformly for all sufficiently large cutoffs and every $0<s_1\le s_2<s_0(\epsilon)$,
$$
 \left|\log\mathbb P_*(\mathcal T_\epsilon,\ z_1<s_1,\ z_2<s_2)
       +9V\log N-\tfrac92 V\log(1+\beta)
       -d_1\log s_1-d_2\log s_2\right|\le C_\epsilon V .              \tag{2}
$$
In particular at a common threshold the powers are sixteen and twenty respectively.

**Matrix volumes, including coincident thresholds.** Lebesgue measure on the sixteen real coordinates of the quaternionic $2$-by-$2$ matrix has ordered singular-value density proportional to
$$
 u_1^3 u_2^3(u_2^2-u_1^2)^4\,du_1\,du_2,\qquad 0<u_1<u_2 ,
$$
after integration over unitary angular coordinates. The [quaternionic Jacobian](ordered_quartet_gauge_moments.md) follows in this dimension by writing the tangent as $d\Sigma+A\Sigma-\Sigma C$. Each imaginary quaternion diagonal yields three factors of its singular value; the two off-diagonal quaternions yield the determinant $(u_2^2-u_1^2)^4$. Singular and repeated matrices have Lebesgue measure zero by the associated real polynomial determinant and discriminant. On the bounded low chart $u_i,z_i$ differ by multiplicative factors tending uniformly to one. For the upper estimate use $(u_2^2-u_1^2)^4\le u_2^8$ and $u_i\le 2s_i$ in the window. Strip off the factor $N^{-4}$ and the bounded hard factors of (1). The result is at most $C s_1^{d_1}s_2^{d_2}$. For a lower bound integrate over all angular coordinates and
$$
 s_1/8<u_1<s_1/4,\qquad s_2/2<u_2<3s_2/4 .
$$
These intervals ensure $z_i<s_i$, $z_i\ge c s_i$, and $(u_2^2-u_1^2)^4\ge(3/4)^4u_2^8$. The entire region lies in a common chart output ball on choosing $s_0$ small. This proves the lower power even when $s_1=s_2$ or the ratio $s_1/s_2$ tends to zero.

**Gauge and fermion units.** For clarity, the volume count in (2) uses four-dimensional physical links and sixteen smooth parameters simultaneously. Cover the independent site frames by at most $(C_\epsilon N)^{3V}$ product choices, each gauge transform enlarging the raw link balls by at most $2\epsilon/N$. At fixed $t$, the right translations $G\mapsto G(t)$ preserve product Haar measure. Pull the indicator of the raw ball back by these maps and integrate over a fixed sixteen-dimensional parameter ball of radius proportional to $\epsilon$. Its preimages lie in a slightly larger raw ball. At each base the map $t\mapsto Y_G(t)$ is uniformly bi-Lipschitz there by the preceding contour argument. Its inverse Jacobian is bounded. Apply the matrix-volume upper bound and use raw Haar volume at most $(C_\epsilon/N)^{12V}$, from the $4V$ three-dimensional link balls. The gauge factors after removal of the common Wilson exponential are at most one, and $p_h\le1$. This bounds the unnormalized event by $e^{C_\epsilon V}N^{-9V-4}s_1^{d_1}s_2^{d_2}$ for either weight.

Conversely fix a spanning tree to its tuned links. Gauge-invariant Haar integration then leaves $3V+1$ independent links. In balls of chord $\eta/N$ about their central values their product volume is at least $(c_\eta/N)^{9V+3}$. First take the parameter radius small compared to $\epsilon$ so every translated raw field remains in the orbit tube; next take $\eta$ small compared to that radius. For each base the matrix chart then contains one common ball about zero: apply the contraction argument with forcing $Y$, using $Y_G(0)=O(\eta)$. For every fixed $t$, the newly prescribed tree links are those of $U(t)$ independently of the base. Restoring the original tree uses deterministic site frames, and each remaining link undergoes a fixed left and right Haar translation. Thus positivity allows averaging these restricted event integrals over $t$ to obtain a lower bound on the unrestricted event. The forward Jacobian is uniformly bounded on the parameter ball.

All links on these translated raw fields are within $C/N$ of identity in the smooth global gauge. The Wilson contour gives $\|D-D(1)\|\le C/N$ relative to the free thermal field. Only a fixed number of the [ordered free singular values](quadratic_pfaffian_comparison.md) lie below $2C/N$, and above that threshold the corresponding interacting ones are at least half the free values. For the remaining hard slots use the uniform ninth gap. The positive free product is at least $2^{-12V}$ by [the thermal anchor](free_anchor.md). Consequently $p_h\ge e^{-CV}$ throughout these raw domains. The original collar has a uniform positive lower bound per plaquette there, and the shifted Wilson exponent costs at most $C\beta V/N^2$. Combining with (1), the matrix-volume lower bound and the tree volume gives a lower estimate $e^{-C_\epsilon V}N^{-9V-7}s_1^{d_1}s_2^{d_2}$. The spare finite powers of $N$ absorb into $e^{C_\epsilon V}$. Finally the [running pressure, equation (1)](running_massless_pressure.md) gives $\log\widehat Z_*=-(9/2)V\log(1+\beta)+O(V)$ for each original shifted partition. This proves (2) and retains all gauge components in each denominator.

### Sharp mixed inverse moments

For given $p_1,p_2\ge0$ put the nonnegative integrand $z_1^{-p_1}z_2^{-p_2}$ on the tube; the singular sets have zero Haar measure there by the coordinate bounds. At every sufficiently large fixed cutoff this integrand has a finite integral under the corresponding original normalized law if and only if
$$
 p_1<d_1,\qquad p_1+p_2<d_1+d_2 .                                    \tag{3}
$$
In the finite range its tube integral has logarithm $-9V\log N+(9/2)V\log(1+\beta)+O_{\epsilon,p_1,p_2}(V)$. Indeed the upper proof applies on the entire tube using the bounded output $0<u_2<C_\epsilon$, with no small-window restriction, and includes the two inverse powers. Set $u_1=v u_2$. After dropping fixed bounded factors, the exact radial integrand in $v,u_2$ is
$$
 v^{d_1-1-p_1}(1-v^2)^4\,dv\;
 u_2^{d_1+d_2-1-p_1-p_2}\,du_2,\qquad 0<v<1 .
$$
This is integrable exactly under (3); the equal-singular-value endpoint $v=1$ is harmless. For necessity the tree-restricted lower proof contains the full matrix ball near zero with positive density factors, and so includes all $0<v<1$ at sufficiently small fixed $u_2$. A failed first inequality diverges already with $u_2$ in a small interval away from zero. A failed second inequality diverges with $v$ in $[1/4,1/2]$. Each equality gives logarithmic divergence in its own variable. A fixed interior shell in this same chart supplies the lower rate when (3) holds. The necessity gives divergence for the full original ensemble outside (3); finiteness in (3) has been established here for the indicated tube. The gauge complement and the unrestricted upper bound on $Z_T/Z_0$ remain open.

Signed by OpenAI Codex, investigator __phase_review__.
