# A uniform physical gap on reflected time histories with arbitrary spatial links

Issue #305, adjoint overlap C14. Input main `87d5cca5fe6f0fd5118dbaffd97bed03236aa23b`. Li Botao, operator. OpenAI Codex, calculation. Use a periodic color frame in which the temporal links are identity and the spatial links satisfy $U_i(-t,x)=U_i(t,x)$. Here $t$ is integer time, $x$ a spatial site and $i$ a spatial direction. Suppose the field is admitted and, at fine side $N=32b$, satisfies
$$
 N\sum_{t\ {\rm time\ slices}}\max_{x,i}
      \|U_i(t+1,x)-U_i(t,x)\|\le K.                                     \tag{1}
$$
For each fixed $K<\infty$ and all sufficiently large $N$ depending only on $K$, the massless half overlap satisfies
$$
 N s_{\min}(D)\ge c e^{-C K} .                                           \tag{2}
$$
The spatial links may vary independently from site to site subject to the original collar; the bound uses no spatial regularity estimate. A physical link neighborhood of this class has cutoff-independent terminal-source normalization in the original vacuum units. The proof uses the [November Wilson sign and gap](gauge_weight.md), the [static thermal Fourier block](thermal_layer_source_control.md), and the [reflected temporal inequality](electric_action_terminal_control.md).

### Spatial Wilson data and temporal regularity

Freeze the spatial links at time zero on every slice, giving a static reference denoted by a star. For any single time $t$ the field frozen there also stays admitted since its mixed faces are identity. Let $D_t(p)$ denote its static overlap on the spatial Hilbert space at real temporal lattice momentum $p$. Put $E_t=\gamma_4 D_t(0)$, Hermitian by the static polar formula. Use $B=|\gamma_4 D_{W,*}(0)|^{-1}/2$ at the time-zero reference, where $D_{W,*}$ is the original negative-mass Wilson operator. The [static estimates](thermal_layer_source_control.md) give absolute constants such that $c1\le B\le C1$ and
$$
 \|\gamma_4D_*(p)-E_0-ipB\|\le C p^2,\qquad
 \|D_*(p)h\|\ge c |p|\,\|h\|\quad(-\pi\le p\le\pi).                 \tag{3}
$$
The last estimate follows from the imaginary part of the static polar factor up to $|p|=2\pi/3$, and its accretive Wilson estimate on the rest of the momentum interval. Both constants are independent of the spatial dimension and links.

Use normalized temporal square norm $N^{-1}\sum_{t\ {\rm time\ slices}}\|v_t\|^2$, with the spatial spin-color norm in each summand. The full Wilson operators differ by a perturbation diagonal in time with supremum norm at most $CK/N$ by (1). The fixed gapped sign contour gives $\|D-D_*\|\le CK/N$. It is enough to test unit vectors $v$ with $N\|Dv\|\le 1$; if none exist (2) follows by reducing $c$. Their time Fourier interpolants on the antiperiodic unit circle have first derivative norm at most $C_K$ by (3). Here frequencies are $2\pi(k+1/2)$ in a centered Nyquist interval with $N$ frequencies. Consequently $\sup_t\|v_t\|\le C_K$ and the sum of the norms of successive differences, including the signed seam, is at most $C_K$. These inequalities follow from the one-dimensional Sobolev inequality and Cauchy–Schwarz, with dimension-independent constants.

### Freezing the varying part at the observation time

Uniformly on these unit vectors, as $N\to\infty$ with $K$ fixed,
$$
 \left\|N\gamma_4(D-D_*)v-
       \big[N(E_t-E_0)v_t\big]_{t\ {\rm time\ slices}}\right\|_2=o_K(1).
                                                                            \tag{4}
$$
To verify (4), write $H_*$ for the static Hermitian Wilson kernel and $H-H_*$ for the time-diagonal perturbation with spatial blocks $A_t$. Its block supremum is $CK/N$ and the sum of its successive operator-norm differences around the time circle is at most $CK/N$ by the stencil. Taylor expansion of the sign contour to first order leaves operator-norm error $C_K/N^2$. On the infinite time line the static contour resolvent has convolution blocks $R_j$ with $\|R_j\|\le C e^{-c|j|}$, uniformly on the contour. For instance its static temporal Fourier symbol extends to a fixed complex strip, since multiplying the two temporal shifts by $e^{\pm\alpha}$ perturbs the gapped Wilson resolvent by $O(|\alpha|)$ in its inverse argument. Fourier sampling on the antiperiodic grid is exactly this convolution acting on the antiperiodic extension of $v$, with $A_t$ periodic.

Apart from fixed spin factors and the bounded contour integral, its first derivative on a slice is the absolutely summable series of terms $R_j A_{t-j} R_k v_{t-j-k}$. Replacing $v_{t-j-k}$ by $v_t$ costs $C_K(|j|+|k|)/N$ in the normalized shift-difference norm before multiplying by the $CK/N$ perturbation. Replacing $A_{t-j}$ by $A_t$ costs at most $(C K/N)\sqrt{|j|/N}$ in normalized block $L^2$: its supremum difference is at most $2CK/N$ and its unnormalized sum of differences is at most $|j|CK/N$. Use the preceding uniform supremum of $v$. The weighted sums over the two displacement labels are finite. Multiplication of the errors by $N$ still gives $o_K(1)$. The resulting two sums of resolvent blocks are their zero-momentum values. Thus the frozen derivative equals the first variation at $p=0$ for the static field with spatial perturbation $A_t$. The same uniform Taylor remainder there, followed by $\gamma_4$, proves (4). No positive physical mass is used.

### The comparison in continuous time with the spatial lattice retained

Let $P$ keep temporal modes of physical frequency at most $N^{1/3}$ and let $w$ be the Fourier interpolant of $Pv$. Its norm tends to one uniformly by the first derivative bound. Put $V_t=N(E_t-E_0)$, a Hermitian even sequence with supremum norm and total variation at most $C_K$ by the static contour and (1); the total variation is at most $CK$. The signed sequence $V_t v_t$ has total variation at most $C_K$. Discrete summation by parts bounds each of its normalized Fourier coefficients by $C_K/[N|1-e^{ip}|]$ at lattice momentum $p$. Hence the normalized $L^2$ norm discarded by $P$ tends to zero, by the square-summable tail of the reciprocal odd frequencies. Since $v-Pv\to0$ also, $P(Vv)-V(Pv)\to0$ in normalized grid norm.

Apply $P$ to (4), retain the residual $P(N\gamma_4 Dv)$, and expand the time-independent multiplier by (3). The grid $L^2$ error from $Np^2$ is bounded by $C_K N^{1/3}/N$, since $N\|p\widehat v\|_2\le C_K$. Extend $V_t$ by periodic piecewise linear interpolation, denoted by $V(\tau)$ for physical time $\tau$. These estimates imply
$$
 \left\| B\,w'+[NE_0+V(\tau)]w\right\|_{L^2(0,1)}
 \le N\|Dv\|+o_K(1).                                                     \tag{5}
$$
In detail, first lift the grid identity using $P(Vv)$ as the variable term. All the terms including the projected residual and the static error have frequencies in $P$, so this lift preserves their square norms. The interpolant of $P(Vv)$ has norm at most $C_K$ and derivative norm at most $C_KN^{1/3}$. Replacing it by its left grid samples on the time intervals costs at most $C_KN^{-2/3}$. Replacing $w$ by its left grid samples costs at most $C_K/N$. The $L^2$ change from $V(\tau)$ to its left grid samples is at most $C_K/\sqrt N$ by bounded total variation and supremum; use $\sup\|w\|\le C_K$. Together with the grid product estimate these bounds prove (5).

Set $z=B^{1/2}w$. Multiplying (5) by $B^{-1/2}$ on the left gives the residual of $\partial_\tau+B^{-1/2}(NE_0+V(\tau))B^{-1/2}$ acting on $z$. The coefficient is selfadjoint and even under temporal reflection. Its half-period integrated derivative norm is at most $CK$ independently of $N$; the possibly large static term has zero derivative. For every finite spatial Hilbert space the [reflected temporal singular estimate](electric_action_terminal_control.md) applies, including continuous piecewise linear coefficients by even smoothing and operator-norm convergence for each $N$. The proof of that estimate uses only selfadjointness, the temporal variation, and the antiperiodic seam. Therefore the transformed residual is at least $e^{-CK-1/32}\|z\|$. Since $B$ is bounded above and below by absolute constants and $\|w\|\to1$, (5) yields (2), with absolute $c,C$ after enlarging the onset at fixed $K$.

Finally the Wilson contour controls changes of $D$ by $C$ times the maximum fundamental link chord in suitable site frames. An original admitted field whose distance from this reflected class is below $c'e^{-CK}/N$ consequently has $s_{\min}(D)\ge c'e^{-CK}/N$ for a sufficiently small absolute $c'$. On the entire positive-volume neighborhood the complete physical [terminal determinant](thermal_flat_terminal_source.md) gives $T_b/p_0\le(1/2+C'e^{CK})^{r/2}$ with fixed $r=12\cdot32^4$. Its source integral divided by the unrestricted massless vacuum is bounded by the same constant. The original massless law allows electric histories outside this neighborhood.
