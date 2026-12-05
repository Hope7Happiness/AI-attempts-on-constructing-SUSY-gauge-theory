# Resonant exterior comparison for growing connected masks

Issue #305, C14. Li Botao, operator. OpenAI Codex, derivation. Input main `b1a6e58163ebea670727b1fb64003fb3466da195`. Use the [extended neutral quartet hypotheses](charged_fillings_extended_neutral_quartet.md), including the cubic hard Green function, site bound $A/\sqrt V$, soft norm at most $c_0 h/(8V)$ and one raw link opening at least $c_0/V$, with $V=N^4$ and $h=\beta^{-1/2}$. Keep all constants uniform. Allow the size $M$ of the connected mask to run from one to $M_N=\lfloor\alpha\log N/\log\log N\rfloor$. The full physical charged contribution $\mathcal U_N$ over those exteriors satisfies
$$
 \limsup_{N\to\infty}\frac{\log[Z_0^{-1}\int_{\mathcal U_N}T_b\,d\mu_\beta]}
                            {\log N}
 \le 4-\frac{36\pi^2}{5K_0}+\frac{3\alpha}{2},
 \qquad \beta=\frac{4\log N}{K_0}.                                    \tag{1}
$$
At $\beta=3\log N/\pi^2$ the right side is strictly negative for every $\alpha<14/15$. The marked raw opening can be as small as $c_0N^{-4}$ here. The physical prefactor coming from the charged modes is needed to handle this decay.

### The mask dependence of the protected-mode determinant

Use the comparison-plane rotation $W$, the modified overlap $D^\sharp$ and the two-sided normalization $B=|D^\sharp(U_0)|^{-1/2}$ from [the fixed-mask theorem](charged_fillings_extended_neutral_quartet.md). Their bounds at the reference are independent of $M$, including the cubic Green bound. The changed stencil has at most $2M$ endpoint sites. Repeating the convolution estimate in (2) of that theorem for any unit modified charged null vector $v$ gives
$$
 |v(x)|\le C\sum_{\substack{z\in L\\\mathrm{mask\ endpoints}}}
                  (1+d(x,z))^{-3}+CM/V,\qquad
 \|Pv\|+\|Q_b(U)v\|\le CM/N .
$$
The constant multiplying each kernel is independent of the mask since the nearest-neighbor off-diagonal changes are uniformly bounded and both Wilson resolvents have a uniform exponential kernel. The squared tail outside the radius-$R$ neighborhoods is at most $C M^2[(1+R)^{-2}+V^{-1}]$, by the squared triangle inequality and the four-dimensional count of sites in spherical shells. Fix a large multiple of $1+M$ for $R$, so this tail is below $1/2$ for sufficiently large $N$ throughout the allowed range. The union of the cores then has at most $C(1+M)^5$ sites. The uniform site-row bound of $B$ implies
$$
 \|B^{-1}v\|\ge c(1+M)^{-5/2}
$$
on unit vectors of the modified kernel, by applying the core restriction to $B(B^{-1}v)$.

The proof for the two legs of the physical residual gives bounds $CM N^{-3/2}$ on each weighted off-diagonal column and $CM^2 N^{-3}$ on each compressed matrix element in the original unit null coordinates, including the terminal term. On an orthonormal frame for the transformed four-space $F$ these bounds become $C(1+M)^{7/2}N^{-3/2}$ and $C(1+M)^7 N^{-3}$. The full weighted outgoing matrix differs from the reference unitary by trace norm at most $C(1+M)$: each endpoint exponential kernel costs a fixed trace norm when multiplied by the two site-bounded legs of $B$. Enlarge the four coordinates of $F$ on both sides by $N^{3/2}(1+M)^{-7/2}$. All enlarged blocks meeting $F$ have bounded norm and fixed rank. The hard complementary block still differs from a contraction by trace norm at most $C(1+M)$. Undoing the determinant multipliers as in the fixed-mask proof therefore gives the undivided estimate at every charged filling,
$$
 T_b(U)\le e^{C(1+M)}(1+M)^{14}\,p_h N^{-8},                         \tag{2}
$$
where $p_h$ is the product of square roots of the hard singular values at the neutral reference. The protected sector is evaluated before comparison with the vacuum.

### A soft determinant of bounded polynomial cost on full-radius rays

Move only the opening link by the raw angle $h$ from $U_0$. At this anchor the same two-sided estimate as for a one-link mask gives least singular value at least $c h/V$ for the four-dimensional Schur matrix on the reference space $P$. The Taylor error costs $Ch^2/V$ and the initial low block norm is at most $c_0 h/(8V)$. For arbitrary anti-Hermitian $X_e$ of norm at most $h$ on every mask edge, multiply each anchor link on the right by $\exp(zX_e)$, $|z|\le4$. Use analytic inverse transport on reverse hops and the reference Wilson projection contour, exactly as in [the full-radius comparison](charged_fillings_soft_reference_rays.md). The stencil changes by $Ch$ in both Hilbert and maximum operator norms by bounded incidence. The Wilson resolvents at these complex configurations remain bounded in both norms. In maximum norm this follows by the uniform exponential bound for the real reference Wilson resolvent and Neumann inversion against the $Ch$ perturbation. The adjoint of the reference resolvent has the same maximum bound.

Put $E(z)=D(z)-D_0$, $Q=1-P$. The two finite-volume external legs that end on $P$ are bounded sitewise by $C/\sqrt V$ before any changed stencil. Inserting the mask projection and using the fixed Wilson contour therefore gives
$$
 \|PE(z)P\|\le C M h/V,\qquad
 \|PE(z)Q\|\le C\sqrt M\,h/\sqrt V,\qquad
 \|D_h^{-1}Q E(z)P\|\le C M h/\sqrt V .                              \tag{3}
$$
In the first inequality sum the at most $CM$ changed hopping entries between the two extended legs. In the second, use the site bound on the left reference leg and the bounded Hilbert norm of the right complex resolvent. In the third, each site column of $D_h^{-1}\Gamma R_0$ has bounded norm by the cubic hard Green function and Wilson exponential kernel; the union of these columns costs $C\sqrt M$. The restriction of $R(z)P$ to that union costs $C\sqrt{M/V}$. The same marked estimate without the right low projection gives hard-preconditioned norm at most $C\sqrt M h$ and trace norm at most $CMh$. Since $\sqrt{M_N}h\to0$, the fixed hard Schur block stays invertible throughout this complex disk.

Let $S(z)$ be the low Schur matrix. Its product through the hard inverse costs at most $C M^{3/2}h^2/V$ by (3) and hard Neumann inversion, hence
$$
 \sup_{|z|\le4}\|S(z)\|\le C(1+M)h/V,\qquad
 |\det S(0)|\ge (ch/V)^4 .
$$
Divide $\det S(z)$ by $[C(1+M)h/V]^4$. This is a bounded holomorphic function whose value at zero has modulus at least $c(1+M)^{-4}$. The [Cauchy interpolation inequality (4)](charged_fillings_soft_reference_rays.md) supplies
$$
 \int_{1/2}^1|\det S(t)|^{1/2}\,dt
    \ge c(h/V)^2(1+M)^{-C}.
$$
The bound is uniform in the selected $X_e$, including when some or all vanish. The original vacuum on each real ray is bounded below by $p_h e^{-CMh}|\det S(t)|^{1/2}$ by the fixed hard trace-log bound. The conditional Haar integral on the full radius-$h$ product of exponential balls about the anchor is consequently at least
$$
 (c h^3)^M p_h e^{-CMh}(h/V)^2(1+M)^{-C}.                            \tag{4}
$$
Indeed the real contraction of all coordinates by $1/2\le t\le1$ costs at most $2^{3M}$ in Euclidean Jacobian, and the product Haar coordinate density is bounded below by $c^M$. No complex gauge weight was used in this argument.

The factor $V^{-2}=N^{-8}$ in (4) cancels the factor $N^{-8}$ in (2) in the original ratio. On all the real balls the affected Wilson and collar estimates of the [conditional cell argument](local_index_change_probability.md) cost at most $C\sqrt{\beta M\eta}+CM$ relative to $U_0$. All admitted nonzero-index fillings of that exterior pay at least $\beta(9\pi^2/5-2\eta)$ in action. The remaining conditional costs in the logarithm are bounded by $(3/2)M\log\beta+C(M+\log\beta+\log(1+M))$. Positivity, integration over exteriors and the original $4N^4 C^{M_N}$ mask count now give (1). The open class realized by the [tuned neutral resonance and a microscopic charge](charged_fillings_extended_neutral_quartet.md) is included for large $N$. The estimator makes no assertion that every charged field has a qualifying exterior.

Signed by OpenAI Codex, coordinating investigator.
