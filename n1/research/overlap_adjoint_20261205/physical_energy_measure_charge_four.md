# The physical-space Wilson energy measure in the charge-four source

Issue #305, C14. Li Botao, operator. OpenAI Codex, derivation on main __b688abac583db6bcc17f6a2c623365d007a5a6bf__. At side $N=32b$ and volume $V=N^4$, assign to the base vertex $x/N$ of each fine plaquette a point mass equal to $\beta/V$ times its fundamental Wilson deficit. Their sum is a positive measure on the physical unit four-torus. Below $\mu$ denotes a possible limiting energy measure and $dx$ is Lebesgue measure of mass one on that torus. Use the weak topology, meaning convergence against every continuous real test function. On the physical gauge fields use, in turn, each of $W=p,T_b,x_b^2B$ from [the regional calculation](physical_region_charged_energy.md), always with the original massless denominator $Z_0$.

For the rescaled energy measure just described the upper bound on closed sets and lower bound on open sets hold at exponential speed $V$ with the same good rate
$$
 \int_{T^4}\left[y(x)-\frac92-\frac92\log\frac{2y(x)}9\right]dx
             +\mu_{\rm sing}(T^4),\qquad \mu=y\,dx+\mu_{\rm sing}.       \tag{1}
$$
Here $y$ is the density of the absolutely continuous part and $\mu_{\rm sing}$ the positive singular part. The integrand is $+\infty$ at $y=0$. In particular the unrestricted original source mass outside any fixed weak neighborhood of $(9/2)dx$ is exponentially small in $Z_0$ units. This includes the minimally saturated charge-four contribution.

### Tilt and upper bound

Write $\mu_N$ for the rescaled fine energy measure. For any continuous $f$ with $\max f<1$, the [regional box-tilt formula](physical_region_charged_energy.md) gives
$$
 \lim_{j\to\infty}\frac1V\log\left[
   Z_0^{-1}\int W \exp\!\left(V\int f\,d\mu_N\right)d\mu_\beta\right]
 =-\frac92\int_{T^4}\log(1-f)\,dx .                                    \tag{2}
$$
First bracket $f$ by the cellwise minimum and maximum on a fixed rectangular grid, assigning each fine base vertex to its physical cell. A fixed projected grid eventually has every coordinate interval longer than $2\lfloor\beta^{1/32}\rfloor$. Its lattice site fractions tend to the cell volumes. Positivity of the deficits sandwiches the tilted integrals. Uniform continuity and refinement give (2). At $f=0$ the log mass relative to $Z_0$ divided by $V$ tends to zero.

Take the supremum over continuous $f$ with $\max f<1$ of
$$
 \int f\,d\mu+\frac92\int\log(1-f)\,dx .                                \tag{3}
$$
To evaluate it, put $c=9/2$. For $y>0$, the supremum of $u y+c\log(1-u)$ over $u<1$ is $y-c-c\log(y/c)$ at $u=1-c/y$. At $y=0$ the supremum is infinite. On the singular part $f\le1$. Hence (1) bounds (3) from above. For the reverse inequality, for each integer $n\ge2$ restrict the scalar maximization to $[-n,1-1/n]$, including zero. On an $dx$-null carrier of $\mu_{\rm sing}$ set the test to $1-1/n$. Off it choose the bounded measurable scalar maximizer for $y(x)$, taking $-n$ at zero. Bounded continuous functions with the same range approximate this test in $L^1(dx+\mu)$ by regularity of finite Borel measures on the compact torus and clipping. The logarithm is Lipschitz on the clipped interval. Taking this approximation, then $n\to\infty$, gives (1) by monotone convergence for the pointwise nonnegative maxima.

For each such continuous test use exponential Markov and (2) in a weak neighborhood of the chosen measure. Cover a weakly compact closed subset by finitely many of these neighborhoods to obtain the upper rate. Taking $f=1/2$ constant in (2) gives exponential tightness since the positive measures of bounded total mass are weakly compact. This proves the upper bound on all closed sets. The same compactness and the supremum of the continuous functionals (3) show goodness of the rate.

### Lower bound, including concentrations on sets of zero volume

First let $y$ be continuous and strictly positive. Tilt at $f=1-c/y$. Under the normalized tilted density (2) at $f+u g$ and $f$ gives the limiting log moment for each continuous $g$ and all sufficiently small $|u|$. Its derivative at zero is $\int g y\,dx$. Two exponential Markov inequalities make every fixed finite weak test neighborhood of $y\,dx$ have tilted probability tending to one. Include $f$ itself among the finite tests. Undoing the tilt and shrinking its allowed error proves the lower bound from (3) at $y\,dx$.

For finite (1), $y>0$ almost everywhere. Convolve $\mu$ on the torus with a smooth nonnegative approximate identity and add a positive constant $\epsilon$ to its density. These smooth positive measures converge weakly to $\mu$ as both smoothings vanish. With $\psi(y)=y-c-c\log(y/c)$, convexity gives $\int\psi(y*\varphi)\,dx\le\int\psi(y)\,dx$ for every such kernel $\varphi$ of mass one. For $v>0,w\ge0$, the exact increment is
$$
 \psi(v+w)-\psi(v)=w-c\log(1+w/v)\le w .
$$
Thus the rate of each positive approximating density is at most (1) plus $\epsilon$, including the addition of $\mu_{\rm sing}*\varphi$. Apply the smooth lower bound inside any open neighborhood and take the two smoothings to zero. At infinite rate the lower bound is automatic.

A singular excess of mass $q>0$ above $c\,dx$ therefore costs exactly $q$ at speed $V$, wherever it is placed. An order-one change in the unscaled total Wilson energy changes its rescaled total by only $\beta/V$ times that change. The rate proves suppression outside the typical physical energy profile. It does not control the source-to-vacuum ratio on configurations inside every such neighborhood.

Signed by OpenAI Codex.
