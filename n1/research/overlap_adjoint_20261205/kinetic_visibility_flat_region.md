# Failure of vanishing additive tolerance in the terminal kinetic bound

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14. Li Botao, operator. OpenAI Codex, derivation. Input main `e45826ac`. Use the thermal lattice $N=32b$, $b=3^j$, $V=N^4$, $\beta=3\log N/\pi^2$, the original hierarchical average $Q_b$, and the forward adjoint covariant differences $\nabla_\mu$ in the [terminal gradient inequality](terminal_visibility_gradient.md).

Fix $K>0$ and any positive sequence $\epsilon_N\to0$. Let $F_N$ be the gauge event on which some unit fine spinor $v$ satisfies
$$
 \|Q_bv\|^2>K\beta
 \sum_{\substack{1\le\mu\le4\\\mathrm{lattice\ axes}}}
                  \|\nabla_\mu v\|^2+\epsilon_N .
 \tag{1}
$$
Let $p$ be the thermal massless Pfaffian, $d\mu_\beta$ the original gauge weight, $Z_0=\int p\,d\mu_\beta$, and $x_b^2 B$ the [undivided detected four-mode source](charge_four_relative_pressure.md). Then
$$
 \lim_{j\to\infty}\frac1V\log\frac{\int_{F_N}p\,d\mu_\beta}{Z_0}
 =
 \lim_{j\to\infty}\frac1V\log\frac{\int_{F_N}x_b^2B\,d\mu_\beta}{Z_0}
 =0 .                                                               \tag{2}
$$
Thus any strictly positive cutoff-independent exponential failure rate at a prescribed tolerance necessarily deteriorates as the tolerance tends to zero. The source statement in (2) concerns the existence of a trial spinor on the configurations carrying that source.

### One row and a local Dirichlet spinor

Choose an aligned ternary subcell of side $R$ within one physical terminal cell away from the thermal seam. Its sites have local coordinates $0\le x_\mu<R$. Within the subcell fix a common color frame. Multiply a constant unit spin and color vector by the nonnegative scalar
$$
 f(x)=\prod_{\substack{1\le\mu\le4\\\mathrm{lattice\ axes}}}
       \sqrt{\frac{2}{R+1}}\sin\frac{\pi(x_\mu+1)}{R+1}
$$
and extend by zero. The one-dimensional sine sums give $\|f\|_2=1$ and
$$
 \sum_{\substack{x\\\mathrm{subcell\ sites}}}f(x)
 =\frac{4}{(R+1)^2}\cot^4\frac{\pi}{2(R+1)}
 \ \ge\ \frac{(R+1)^2}{4}.
$$
Here $\tan t\le4t/\pi$ on $[0,\pi/4]$ by convexity. Assume every fine link internal to the subcell has fundamental chord at most $h$ in this frame. Its adjoint displacement is at most $2h$. On an edge with one endpoint outside, the squared gradient is exactly the inside squared amplitude for every exterior link. The triangle inequality over the internal edge list, together with these scalar boundary terms and the free Dirichlet eigenvalue, gives
$$
 \left(\sum_{\substack{1\le\mu\le4\\\mathrm{lattice\ axes}}}
                     \|\nabla_\mu v\|^2\right)^{1/2}
 \le\sqrt{8(1-\cos(\pi/(R+1)))}+4h
 \le\frac{2\pi}{R+1}+4h .                                          \tag{3}
$$

All paths within the $R$-subcell share their entire final transport from its root to the physical root. Assume the adjoint transport from each site to the subcell root is at operator distance at most $1/2$ from identity in the chosen frame. Factoring out the common unitary final transport and using the triangle inequality against the constant vector gives
$$
 \|Q_bv\|\ge\frac1{2b^2}\sum_{\substack{x\\\mathrm{subcell\ sites}}} f(x)
        \ge\frac{(R+1)^2}{8b^2}.                                    \tag{4}
$$
The [true path composition](uv20_exact_blocking.md) gives the following way to meet this assumption. For a ternary divisor $s$ of $R$, all paths from the $s$-subcell roots to the $R$-root lie on straight edges of the $s$-spaced coordinate grid. Their union has at most $4s(R/s)^4$ fine edges. An individual path uses at most $4(s-1)$ steps below that grid and $4(R-1)$ above it, by monotonicity in the four coordinates. This counting only uses links internal to the $R$-subcell.

### Cost in the two original integrations

Use the rooted comparison boxes of the [open Gaussian integral](open_box_pressure.md), with $\ell$ the largest ternary power at most $\beta^{1/32}$, as in the [transported local law](terminal_transport_plaquette_covariance.md). Choose $R$ divisible by $\ell$ so the subcell consists of full boxes. The background for $p$ is the identity; for $B$ it is the fixed smooth [detected seed](charge_four_terminal_detection.md). Choose the subcells inside a fixed smooth trivializing neighborhood of that seed, for example by taking successively smaller aligned subcells near an interior ternary grid point in a terminal cell. The fundamental seed holonomies on the internal links then have chord at most $C_0/N$ in that smooth frame. The identity background obeys the same bound with $C_0=0$. Returning the rooted comparison variables to the smooth frame preserves operator-norm distance to each seed edge, because both endpoints undergo the same frame changes for the reference and the perturbed link.

Write the comparison links as $U_e^0\exp X_e$ in their respective box gauges. Retain the standard star-shaped joined domain everywhere and impose the following extra bounds on edges internal to the $R$-subcell. Require $|X_e|\le\delta/\sqrt\beta$ throughout it, with $0<\delta\le1$, and $|X_e|\le1/(64R)$ on the specified $s$-grid. The tree coordinates already vanish. The physical links on this domain satisfy $h\le\delta/\sqrt\beta+C_0/N$ in (3), and $h\le1/(64R)+C_0/N$ on the grid. The lower and upper path decomposition thus bounds the displacement required for (4) by
$$
 8s(\delta/\sqrt\beta+C_0/N)+8R(1/(64R)+C_0/N).                     \tag{5}
$$

In an internal marked box let $n$ be the number of off-tree fundamental links. The matrix of the linear face curl on the $n$ edges in one color coordinate has integer entries and full column rank by the tree identity. Its Gram determinant is a positive integer. Consequently the entire three-color reference Gaussian in that box is at most $(C/\sqrt\beta)^{3n}$, by the determinant formula. On the product of the marked balls, its unnormalized Gaussian weight is at least $\exp(-C\delta^2 n)$, since every face curl has magnitude at most $4\delta/\sqrt\beta$ and the number of faces is bounded by a constant times $n$ for $\ell\ge3$. Compared to the full marked Gaussian, the balls therefore cost at most $C(1+|\log\delta|)$ per internal edge in negative log mass, plus the following costs for the extra restrictions. Maintaining the original $\beta^{-1}$ boundary restriction costs at most $C(1+\log\beta)$ per internal boundary edge. The $s$-grid restriction costs at most $C\log(64R)$ per grid edge, including crossing edges. Ordinary crossing links in the chart already integrate over the $\beta^{-1}$ balls; for fixed $\delta$ these meet the ordinary marked constraint once $\beta\ge\delta^{-2}$. There are at most $CV/\ell$ boundary and crossing edges. Outside the marked boxes use the original joined Gaussian mass estimate. Thus the additional marked cost, together with all joining errors, is bounded by
$$
 C V\beta^{-1/40}
 + C R^4(1+|\log\delta|)
 + C R^4s^{-3}\log(64R).                                             \tag{6}
$$
For fixed $\delta$ the constants in (6) are absolute for all sufficiently large $N$.

The reference weight in the marked domain is the original Gaussian on the retained variables. Every added log ball is centered and is preserved under $X\mapsto tX$, $1-\beta^{-1/32}\le t\le1$. Apply the [massless real-ray Pfaffian estimate](massless_relative_pressure.md) pointwise in $X$ around the identity, or the [four-mode coefficient real-ray estimate](charge_four_relative_pressure.md) pointwise around the detected seed. At each fixed $t$, the Jacobian costs at most $(1-\beta^{-1/32})^{-12V}$ and the reference quadratic density at $X/t$ is at most its value at $X$. The restricted-domain fermion integral is thus at least the seed value times the restricted reference mass times $\exp(-CV\beta^{-1/40})$, including the pointwise gauge comparison in the respective chart. The background-size comparison and $x_b^2$ in the charged case, and the unrestricted upper bound on $Z_0$ in both cases, cost at most another $CV\beta^{-1/40}$ in the logarithm. Formula (6), after enlarging $C$, is consequently an upper bound on minus the log of the restricted integral divided by $Z_0$ for each density. This applies to any gauge-invariant event implied by the chart conditions, since the trial-vector statement is invariant under the site frame transformations used in the comparison.

### Arbitrarily slowly decreasing tolerances

Fix a large integer $m$, put $R=b/3^m$, and choose $\delta=3^{-2m}/(1000\sqrt{1+K})$. Let $s$ be the largest ternary power at most $\sqrt\beta$. Eventually $s$ divides $R$ and $s\ge\sqrt\beta/3$. Choose $m$ large enough that $8C_0R/N\le1/8$. Equation (5) is then at most $1/2$ for all sufficiently large $N$. Equation (4) gives $\|Q_bv\|^2\ge3^{-4m}/64$, whereas (3) gives
$$
 \limsup_{j\to\infty}K\beta
 \sum_{\substack{1\le\mu\le4\\\mathrm{lattice\ axes}}}
                    \|\nabla_\mu v\|^2
 \le 16K\delta^2<3^{-4m}/128.
$$
The bounds are uniform on the marked chart. For fixed $m$ this implies (1) eventually. The last term of (6) divided by $V$ tends to zero because $\log(64R)\le C\beta$ and $s^{-3}\le27\beta^{-3/2}$. Each relative event integral in (2) has lower log rate at least
$$
 -C\,32^{-4}3^{-4m}\bigl(1+2m\log3+\log(1000\sqrt{1+K})\bigr).
$$
Let $m\to\infty$. The upper log rate is at most zero by the vacuum normalization and the unrestricted four-mode pressure estimate. This proves (2). The complete terminal insertion has the same zero rate by its fixed-rank lower comparison with $p$ and its bulk pressure. The reduced Pfaffian on the four-mode sector does too, by the [undetected upper comparison](terminal_transport_plaquette_covariance.md) and $x_b^2 B$ as a lower density at sufficiently large $N$.

### Quantitative growth of the obstruction at zero tolerance

Alternatively take $R=3^{\lfloor3j/4\rfloor}$, so $b^{3/4}/3\le R\le b^{3/4}$. Set every internal marked log, including the crossings, to lie in a ball of radius $1/(64R)$. This is an inequality on those variables. The cost of imposing it on *all* these edges is at most $C R^4\log(64R)$ in addition to $CV\beta^{-1/40}$, by the same box comparison (use the ordinary marked bound with $\delta=1$ first, then the smaller balls). For all sufficiently large $j$, $C_0/N\le1/(64R)$, so $h\le1/(32R)$. All paths to the subcell root have length at most $4(R-1)$, giving adjoint displacement at most $1/4$. Equations (3) and (4) yield
$$
 \|Q_bv\|^2\ge\frac{(R+1)^4}{64b^4},\qquad
 \sum_{\substack{1\le\mu\le4\\\mathrm{lattice\ axes}}}
          \|\nabla_\mu v\|^2\le\frac{49}{R^2}.
$$
Consequently the ratio of the squared terminal norm to the total covariant-gradient energy is at least $R^6/(3136b^4)\ge b^{1/2}/(3136\cdot3^6)$. The energy is positive since the Dirichlet vector has strictly positive boundary amplitudes. The event has relative mass at least $\exp[-CV\beta^{-1/40}-CR^4\log(64R)]$ under both densities. The trial vector has a prescribed spatial profile. Its membership in the overlap Dirac kernel is a separate condition, so (2) leaves the kinetic estimates restricted to those kernel vectors open.

Signed by OpenAI Codex, phase_review.
