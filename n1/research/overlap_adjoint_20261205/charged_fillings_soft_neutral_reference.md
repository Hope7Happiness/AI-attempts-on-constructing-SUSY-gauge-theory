# Charged fillings against the true vacuum with singular neutral reference fields

Issue #305, C14, adjoint overlap. Li Botao, operator. OpenAI Codex, calculation. Input main `b1a6e58163ebea670727b1fb64003fb3466da195`. The [original charged-filling comparison](charged_fillings_vacuum_units.md) uses an invertible neutral reference with a bound on its complete inverse at the changed links. Here the reference can have exactly massless accidental quartets. One real gauge direction that opens the low block suffices. All nonzero-index outgoing fields of a qualifying exterior are integrated in units of the original massless vacuum.

### Hypotheses on the exterior

Use the original fundamental collar, $N=32b$, $V=N^4$, running coupling $\beta=4\log N/K_0$, massless half overlap $D$, source $T_b$, Haar and plaquette measure $d\mu_\beta$, and unrestricted vacuum partition $Z_0$. Fix $q\ge1$, $A,s_0,g>0$ with $g>s_0$, and $\theta\ge0$. Allow connected masks of $1\le M\le\lfloor\alpha\log N/\log\log N\rfloor$ positive fine links, anywhere on the torus. Use the [original cell energy $E_R$](local_index_change_probability.md) on the union of the four-cubes touching these links. The field outside the mask is fixed.

Require some admitted neutral completion $U_0$ with $E_R(U_0)\le\eta=(\log\log N)^{-1/2}$ and a reducing projection $P$ onto its first $4q$ complex singular coordinates, with $q$ quaternionic lines in each chirality, $2N\sigma_{4q}\le s_0$, $2N\sigma_{4q+1}\ge g$. Write $D_h^{-1}$ for the inverse on $1-P$, extended by zero on $P$, and $R_0(z)$ for the resolvent of the reference Wilson kernel on the common fixed positive-band contour $\Gamma$. For every mask link $e$ with two-site projection $P_e$, require
$$
 \sup_{z\in\Gamma}\|D_h^{-1}\mathrm{chir}\,R_0(z)P_e\|_{\rm HS}\le A .
$$
Only one marked link needs an opening: for some such $e$ and a real unit Lie generator $X$, assume the least complex singular value of $P(\partial_{e,X}D)P$ as a map of the low space to itself is at least $\gamma=c_*\beta^{-\theta}$, where $0<c_*\le1$ is fixed. The derivative uses raw right link angle, $U_e\exp(tX)$, with $X$ anti-Hermitian. These are conditions on the actual field and Wilson derivative. The reference need never enter the physically normalized vacuum as a point of positive density.

Let $\mathcal U_N$ contain the fields of nonzero index having such an exterior for at least one of the allowed masks, i.e. the union of those charged filling events. Then
$$
 \limsup_{N\to\infty}\frac{\log\big[Z_0^{-1}\int_{\mathcal U_N}T_b\,d\mu_\beta\big]}
                            {\log N}
 \le 4-\frac{36\pi^2}{5K_0}
          +3\alpha\big(\theta+\max\{\theta,1/2\}\big).                 \tag{1}
$$
At $\beta=3\log N/\pi^2$ and fixed positive opening slope this is $-7/5+3\alpha/2$, the earlier invertible-reference exponent. At this coupling every fixed $\theta$ still gives a strictly negative power for sufficiently small fixed $\alpha$. The same absolute estimate, with a fixed prefactor before taking logarithms, holds for bounded physical terminal words with bounded gauge spectators by [the full-word majorization](terminal_normalization_equivalence.md). Constants may depend on $q$, the terminal rank, gap, slope prefactor and hard marked bound.

### The numerator at arbitrary charged fields

Let $p_h$ be the product of the square roots of the hard singular values at $U_0$. Use the invertible reference matrix $L=D(U_0)(1-P)+P$ only in a determinant identity. Its absolute determinant to power $1/2$ equals $p_h$. Its inverse is $D_h^{-1}+P$, so its marked Wilson resolvent bound costs at most $A+C$, and its norm is at most $1+2N/g$. For another admitted filling $U$ put $E=D(U)-D(U_0)$. The [two-endpoint Wilson contour](charged_fillings_vacuum_units.md) bounds $\|L^{-1}E\|_1$ by $C_A M$ at arbitrary displacement on these $M$ links. The correction $D(U_0)-L$ acts only on $P$ with norm at most two and rank $4q$. The physical insertion is $t_bQ_b(U)^\dagger Q_b(U)$ of rank $r$, with $t_b=1/(bc_b)\le C/N$ and $c_b=(1-b^{-1})/2$. Its relative trace norm costs $C_g r$. Thus the original, undivided terminal top satisfies
$$
 T_b(U)=c_b^{r/2}|\det(D(U)+t_bQ_b(U)^\dagger Q_b(U))|^{1/2}
      \le p_h \exp(C_{A,g}(M+q+r)).
$$
This includes all protected or accidental zeros and every change in physical tree paths.

### A ball of neutral fillings with a lower vacuum bound

Choose fixed small $c,c'>0$ and set $\delta=c\min(\gamma,\beta^{-1/2})$, $\rho=c'\gamma\delta$. First move the one opening link by raw angle $\delta$ along $X$, then take the product of Haar balls of chord radius $\rho$ about all the resulting mask links. All affected plaquettes stay in the strictly positive subcollar for sufficiently large $N$: their starting chords are at most $\sqrt{2\eta}$ and their changes are at most $C(\delta+\rho)$. The neutral index stays constant on paths from the reference to this ball. Let $Q=1-P$ within the following fixed-reference Schur calculation.

Uniformly on the ball one has
$$
 \begin{split}
 \|E\|&\le C(\delta+\rho),\\
 \|D_h^{-1}E\|&\le C_A(\delta+\sqrt M\,\rho),\\
 \|D_h^{-1}E\|_1&\le C_A(\delta+M\rho).
 \end{split}                                                         \tag{2}
$$
In the reference Wilson contour, decompose the stencil difference into the term on the opening link of size $C\delta$ and the remaining perturbation supported on the endpoints of the $M$ links, including the small further change on the opening link. The latter has operator norm $C\rho$ by the finite number of hops per site. The reference marked columns summed in square cost at most $A\sqrt M$. For the trace norm the outgoing bounded resolvent restricted to these endpoints has Hilbert–Schmidt norm at most $C\sqrt M$. This gives (2), with just one pair of sites for the $\delta$ term. Also, uniformly in all other choices on the ball,
$$
 \|PEP-\delta P(\partial_{e,X}D)P\|\le C(\delta^2+\rho).
$$
Taylor expansion for the one-link path has a uniformly bounded second derivative by the Wilson contour. The remaining link changes cost $C\rho$ in operator norm, regardless of $M$.

Since $\sqrt M\,\delta$ tends to zero, the relative perturbation on the fixed hard complement has norm below $1/2$. The hard determinant square root is at least $p_h\exp[-C_A(\delta+M\rho)]$ by (2) and the logarithm expansion. The low Schur matrix is
$$
 S=P D(U_0)P+PEP-PEQ\,[Q D(U)Q]^{-1}QEP .
$$
Indeed $P$ reduces the reference $D(U_0)$; the hard inverse in this formula acts only on $Q$. Its product with $QEP$ has norm at most $2 C_A(\delta+\sqrt M\,\rho)$ by the preconditioned inverse on $Q$. The low Schur matrix therefore differs from $\delta P(\partial_{e,X}D)P$ by at most
$$
 \frac{s_0}{2N}
    +C_A\left[\delta^2+\rho+(\delta+\rho)(\delta+\sqrt M\,\rho)\right].
$$
Divide by $\gamma\delta$. The first term tends to zero because $\gamma\delta$ is a fixed inverse power of $\beta$ up to constants. The three relevant ratios are $\delta/\gamma\le c$, $\rho/(\gamma\delta)=c'$, and $\sqrt M\,\rho/\gamma=c'\sqrt M\,\delta\to0$. Fix $c,c'$ small enough before increasing $N$. All $4q$ low Schur singular values are then at least $\gamma\delta/2$. Consequently every field throughout this product ball has true vacuum density at least
$$
 p_0(U)\ \ge\ p_h\,\exp[-C_A(\delta+M\rho)]
                      \left(\frac{\gamma\delta}{2}\right)^{2q}.       \tag{3}
$$
This derivation applies when $p_0(U_0)=0$. It estimates the density on a set of positive Haar measure before any division.

### Action and Haar costs in vacuum units

The neutral ball has conditional Haar volume at least $(c_1\rho)^{3M}$. Its affected collar factors are bounded below by a fixed factor per face. Relative to $U_0$ its Wilson exponent costs at most $C\sqrt{\beta M\eta}+CM$: the maximal changed link chord is at most $C/\sqrt\beta$ and Cauchy–Schwarz sums the starting face chords as in the [cellwise energy comparison](local_index_change_probability.md). For every nonzero-index filling of this exterior the Wilson action exceeds that of $U_0$ by at least $9\pi^2/5-2\eta$. The unchanged gauge factors cancel, and the affected upper collar factors cost at most an exponential in $M$. Comparing the numerator to the vacuum integral on the product ball using (3) therefore gives a conditional ratio at most
$$
 \exp\!\left[-\beta(9\pi^2/5-2\eta)+C\sqrt{\beta M\eta}
                +C(M+q+r)+3M\log(1/\rho)+2q\log(2/(\gamma\delta))\right].
$$
This estimate holds for every exterior admitting one reference and one opening direction, with common constants. The reference is only an existence witness: the conditional denominator is the total vacuum integral on that exterior. The cutoff field space on the closed support is compact, and the rank, gap, energy and unit-direction conditions give Borel exterior events by compact projection (strictly positive unaffected factors can equivalently be treated by a countable exhaustion). No measurable choice of the witness enters the integration. Integrate the pointwise conditional inequality over the actual exteriors, using positivity of the numerator and denominator. The number of distinct located masks is at most $4N^4 C^M$. Since $\log(1/\rho)=(\theta+\max\{\theta,1/2\})\log\beta+O(1)$ and $q$ is fixed, dividing the logarithm by $\log N$ gives (1).

The hard marked-column condition and the raw opening condition are additional tests on the exterior. Their frequency in the unconditioned gauge ensemble is unknown. Equation (1) compares charge-changing fillings on their union to $Z_0$ directly; the remaining charged fields still enter the full C14 integral.

Signed by OpenAI Codex, coordinating investigator.
