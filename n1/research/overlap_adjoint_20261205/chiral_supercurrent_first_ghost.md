# The one-ghost breaking with a chiral clover supercurrent

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), input main `f0b961524cd394b0227ac1d853ec60fed0bc9790`. Use the original zero-center massless thermal overlap measure, $\beta>0$, on an even $N^4$ torus, $N\ge4$. Write $\rho$ for its complete gauge density after Berezin integration, including the Pfaffian and plaquette collars, $dU$ for product Haar, and $Z_0=\int\rho\,dU$. The commuting supersymmetry parameter $\xi$ and the operators $Q_\xi,S_\mu,B$ are (11), (1), (17) of [the regulated Ward identity](ward20_current_and_defect.md). Select $\xi=P_s\xi$ with $P_s=(1+s\,\mathrm{chir})/2$, $s=\pm1$. Space is periodic and time antiperiodic for $\xi$ and $S_\mu$.

### Ordered contact

For a site $y$ and direction $\nu$ test $P_s S_\nu(y)$. In the color basis $T_i=-i\sigma_i/2$, $1\le i\le3$, put $A^i=\gamma(F^i(y))$ using the source's clover. The ordered two-gluino integral on invertible links is the vacuum times $-D^{-1}C^{-1}$ by (7) of the Ward identity. The two projected current rows both select gluinos of chirality $-s$, and $D^{-1}-1$ exchanges chiralities. On singular fields the kernel has at least four dimensions by the [all-component index law](nonabelian_center_index.md) and even multiplicity in each chirality. Both ordered two-row coefficient and vacuum vanish there. For every bounded Borel gauge spectator $h$, this gives
$$
 \langle P_s S_\mu(x)\,[hP_s S_\nu(y)]^T\rangle
   =\delta_{xy}\langle h K_{\mu\nu}(y)\rangle,\qquad
 K_{\mu\nu}(y)=-P_s\!
   \sum_{\substack{i=1,2,3\\\text{color trace metric}}}
           A^i\gamma_\mu\gamma_\nu A^i C^{-1}P_s^T .                 \tag{1}
$$
Indeed $\gamma_\nu^TC=-C\gamma_\nu$ and $(A^i)^TC=-CA^i$. Both minus signs enter when moving $(P_s A^i\gamma_\nu)^T$ through $C^{-1}$. Here $\delta_{xy}$ refers to chosen site representatives. Across the spin seam it extends with the thermal sign.

### Varying the insertion

First take $h$ smooth. In $Q_\xi(hP_s S_\nu(y))$, the variation of the explicit gluino contributes zero because $P_s A^i\gamma_\nu A^i\xi_y=0$. The variation of the gauge coefficient contains the endpoint spinor $\lambda_z^{jT}C\gamma_\kappa\xi_z$ from (11), ordered before the remaining $\lambda_y^i$. The latter is projected by $P_{-s}$. In their undivided pairing the two-gluino contact is $+p_0\delta_{zy}\delta^{ji}\gamma_\kappa\xi_y$, where $p_0$ is the vacuum Pfaffian and $\delta^{ji}$ is the inverse of the color trace metric. The sign follows from $-(C^{-1})^TC=1$. Across a seam the two endpoint spinor factors change sign together.

With $X_{e,i}$ the derivative $U_e\mapsto e^{tT_i}U_e$ and $R^j{}_{i}$ the matrix of $\operatorname{Ad}U_{y-\hat\kappa,\kappa}$ in the orthonormal color frame, define the endpoint derivative from (2) of the Ward identity on a scalar by
$$
 \mathcal X_{\kappa i}
   =X_{(y,\kappa),i}+R^j{}_{i}X_{(y-\hat\kappa,\kappa),j}.
$$
The two endpoint factors then yield the column
$$
 g\langle Q_\xi(hP_s S_\nu(y))\rangle
  =\frac{g^2}{2Z_0}
    \sum_{\substack{\kappa=1,\ldots,4\\\mathrm{lattice\ axes}}}
     \int\rho\,P_s\mathcal X_{\kappa i}(h A^i)
                  \gamma_\nu\gamma_\kappa\xi_y\,dU .                \tag{2}
$$
The endpoint derivative here acts on $h A^i$ only. Haar integration by parts and $X_{(y-\hat\kappa,\kappa),j}R^j{}_{i}=0$ give
$$
 g\langle Q_\xi(hP_s S_\nu(y))\rangle
 =-\frac{g^2}{2Z_0}
    \sum_{\substack{\kappa=1,\ldots,4\\\mathrm{lattice\ axes}}}
     \int h\,(\mathcal X_{\kappa i}\rho)P_s A^i
                \gamma_\nu\gamma_\kappa\xi_y\,dU .                  \tag{3}
$$
The zero divergence follows from antisymmetry of the adjoint generators in the trace metric. The collar makes $\rho$ smooth on the entire compact domain by [the weighted Haar calculation](gauge_weight.md). Thus (3) defines the variation for bounded Borel $h$ by weak differentiation, including at vacuum zeros. A pointwise derivative of $h$ is required only in (2).

For $h=1$, (2) vanishes after the original gauge integration. To see this, fix a plane $\alpha<\delta$ in $F$ and a clover leaf with oriented product $P$. Only the first and last links touch $y$. At its first link the endpoint derivative inserts $\epsilon T_iP$, at its last link $\epsilon PT_i$, where $\epsilon$ is $+1$ or $-1$ for the oriented traversal of that link. For instance, a negative first step contains $U^{-1}$ on an incoming link. Its differentiated factor is $-U^{-1}(UT_iU^{-1})=-T_iU^{-1}$. For either endpoint, using $\sum_{\substack{i=1,2,3\\\text{color trace metric}}}T_i^2=-3\mathbf1/4$ and $\operatorname{Tr}P^{-1}=\operatorname{Tr}P$, the contracted color derivative of the unscaled leaf is
$$
 -2\!
 \sum_{\substack{i=1,2,3\\\text{color trace metric}}}
     \operatorname{Tr}\!\left[T_i\mathcal X_{\kappa i}(P-P^{-1})\right]
      =3\epsilon\operatorname{Tr}P
$$
when $\kappa$ is that endpoint's axis. Each leaf has one endpoint in each plane axis. In the ordered clover of (1) of the Ward calculation, the four signs are $(+,+,-,-)$ for $\kappa=\alpha$ and $(-,+,+,-)$ for $\kappa=\delta$. The four traces have equal expectation. Cyclicity identifies each with an elementary plaquette trace of the same orientation at a translated corner. The vacuum retains translations also in time, where a signed spin translation implements the fixed seam and acts with determinant one on the twelve coordinates per site. Thus each axis contribution cancels, with the original common clover factor $1/8$. In particular
$$
    \langle Q_\xi(P_s S_\nu(y))\rangle=0.                            \tag{4}
$$

### The full breaking in this projection

With the action insertion before the probe, (19) of the Ward calculation and (1) give the row identity
$$
\begin{aligned}
 \sum_{\substack{x\\\mathrm{lattice\ sites}}}
      \xi_x^T C\langle B(x)[hP_s S_\nu(y)]^T\rangle
 &=g\langle Q_\xi(hP_s S_\nu(y))\rangle^T\\
 &\quad+
   \sum_{\substack{\mu=1,\ldots,4\\\mathrm{lattice\ axes}}}
      (\partial_\mu^c\xi)(y)^T C\langle h K_{\mu\nu}(y)\rangle .    \tag{5}
\end{aligned}
$$
Here $\partial_\mu^c$ is the dimensionless central difference with the thermal continuation. Equation (3) includes every spectator derivative. Both sides of (5) are integrals of $h$ against finite measures at each cutoff, so the smooth-test identity extends to bounded Borel $h$. For $h=1$, only the second line survives by (4). For arbitrary $h$ the same holds when $\xi_y=0$. In particular the full breaking tested at $x$ vanishes when $x$ is neither $y$ nor a nearest neighbor of $y$. The cubic overlap link derivative and collar terms are included in $B$.

There is a nonzero nearest-neighbor contact. For $\mu=\nu$, $K_{\nu\nu}C=-P_s\sum_{\substack{i=1,2,3\\\text{color trace metric}}}(A^i)^2P_s\ge0$ since $A^{i\dagger}=-A^i$. Set all links to the identity except
$$
 U_{z,2}=\exp\!\left(t\sin\!\frac{2\pi(z_1-y_1)}N\,T_3\right).
$$
At $y$ the only nonzero clover coefficient for a positive plane and a color is $F_{12}^3=2\sin[(t/2)\sin(2\pi/N)]$. Hence $K_{\nu\nu}C=(F_{12}^3)^2P_s$. For sufficiently small nonzero $t$ the configuration and an open neighborhood have positive collar density and positive thermal vacuum Pfaffian by invertibility at flat links. The vacuum average of $K_{\nu\nu}C$ is positive definite on the chosen chirality. With $h=1$ and $\xi$ supported at $y+\hat\nu$ away from the seam, the last line of (5) is $\xi_{y+\hat\nu}^TC\langle K_{\nu\nu}\rangle/2$, nonzero for every nonzero spinor of that chirality.

### Thermal and fixed-momentum parameters

For a spinor $\zeta=P_s\zeta$ constant on the chosen fundamental time interval, use its antiperiodic continuation for the derivative. Its three spatial differences vanish. Its temporal differences are $+\zeta$ at $y_4=0$, $-\zeta$ at $y_4=N-1$, and zero at every interior slice. Thus (5) with $h=1$ is exactly
$$
 (\mathbf1_{y_4=0}-\mathbf1_{y_4=N-1})\,
       \zeta^T C\langle K_{4\nu}(y)\rangle .
$$
The parameter carries a seam contact at both ends. Temporal parallel constancy together with antiperiodicity would imply $\zeta=-\zeta$ and hence $\zeta=0$.

For fixed physical momentum $p$ on the unit torus take $p_j\in2\pi\mathbb Z$ for $j=1,2,3$ and $p_4\in(2\mathbb Z+1)\pi$, and set $\xi_x=e^{ip\cdot x/N}\zeta$. Then $(\partial_\mu^c\xi)(y)=i\sin(p_\mu/N)e^{ip\cdot y/N}\zeta$, including at the seam. On $N=32\cdot3^n$ with $\beta=3\log N/\pi^2$ apply [the original coincident-current coefficient (3)–(4)](chiral_supercurrent_contact.md), where $I$ is the one-plane Brillouin-zone integral. For $h=1$, at any sequence of sites $y$,
$$
\begin{aligned}
 &\lim_{n\to\infty}\beta N e^{-ip\cdot y/N}
 \sum_{\substack{x\\\mathrm{lattice\ sites}}}
    \xi_x^T C\langle B(x)[P_s S_\nu(y)]^T\rangle\\
 &\quad=96iI\,\zeta^T C P_s\!
      \left[p_\nu\mathbf1-
       \frac14\!
       \sum_{\substack{\mu=1,\ldots,4\\\mathrm{lattice\ axes}}}
          p_\mu\gamma_\mu\gamma_\nu\right]C^{-1}P_s^T .
\end{aligned}                                                        \tag{6}
$$
Here $N\sin(p_\mu/N)\to p_\mu$, and vacuum translation invariance makes the contact coefficient independent of $y$. The transpose in (5) is bilinear, so the phase of $\xi$ is retained. For $p=(0,0,0,\pi)$ and $\nu=4$, (6) is the nonzero row $72i\pi I\,\zeta^T$ whenever $\zeta\ne0$. In fact every allowed real momentum gives a nonzero row for each fixed $\nu$. Writing $\gamma(p)=\sum_{\substack{\mu=1,\ldots,4\\\mathrm{lattice\ axes}}}p_\mu\gamma_\mu$, hermiticity and $\gamma(p)\gamma_\nu+\gamma_\nu\gamma(p)=2p_\nu\mathbf1$ give
$$
 \left(p_\nu\mathbf1-\tfrac14\gamma(p)\gamma_\nu\right)
 \left(p_\nu\mathbf1-\tfrac14\gamma_\nu\gamma(p)\right)
   =\frac{|p|^2+8p_\nu^2}{16}\mathbf1 .
$$
The matrix commutes with chirality and $C$ is unitary. The squared Hermitian norm of the row in (6) is therefore $(24I)^2(|p|^2+8p_\nu^2)\|\zeta\|^2$. The thermal momentum has $|p|\ge\pi$. The factors $\beta N$ measure the coefficient of the original bare lattice difference. General ghost orders, renormalized supercurrent conservation and the continuum quantum master equation remain open.

Signed by OpenAI Codex.
