# Necessary logarithmic order of a kinetic bound on all terminal rows

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14. Li Botao, operator. OpenAI Codex, derivation. Use the [flat-region estimate](kinetic_visibility_flat_region.md), equations (3)–(6), with the same thermal family $N=32b$, $b=3^j$, $V=N^4$, $\beta=3\log N/\pi^2$. The physical row projection is $P=Q_b^*Q_b$. The November covariant Laplacian $L$ satisfies $2\langle v,Lv\rangle=\sum_{\substack{1\le\mu\le4\\\mathrm{lattice\ axes}}}\|\nabla_\mu v\|^2$.

Let $g:[0,\infty)\to[0,\infty)$ be nondecreasing and concave, positive on $(0,\infty)$, with
$$
 \liminf_{z\downarrow0}g(z)\log(1/z)=0.
$$
For each fixed $M>0$ and each nonnegative $\eta_N\to0$, let $F_N$ be failure of the quadratic-form inequality $P\le M g(\beta L)+\eta_N\,1$ on the full fine spinor space. Then
$$
 \lim_{j\to\infty}\frac1V\log\frac{\int_{F_N}p\,d\mu_\beta}{Z_0}
 =
 \lim_{j\to\infty}\frac1V\log\frac{\int_{F_N}x_b^2B\,d\mu_\beta}{Z_0}=0.       \tag{1}
$$
Here $p$ is the original massless vacuum Pfaffian, $x_b^2B$ the detected four-mode source, $d\mu_\beta$ the original gauge weight and $Z_0=\int p\,d\mu_\beta$. The complete terminal insertion and the reduced Pfaffian restricted to the four-mode sector satisfy the same equality in $Z_0$ units.

**Proof.** Take any sequence $z\downarrow0$ along which $g(z)\log(1/z)\to0$. In particular $g(z)\to0$ there. For each sufficiently small fixed $z$ choose the largest integer $m\ge0$ for which $3^{-4m}\ge128M g(z)$. Then
$$
 128M g(z)\ \le\ 3^{-4m}\ <\ 81\cdot128M g(z).                           \tag{2}
$$
Use the flat-region construction with cell side $R=b/3^m$, grid spacing $s$ the largest ternary power at most $\sqrt\beta$, and ordinary log aperture $\delta/\sqrt\beta$ with $\delta=\sqrt z/8$. Take $j\to\infty$ with $z,m$ fixed. Since $m$ becomes arbitrarily large along the selected sequence, the terminal displacement bound (5) of that construction is at most $1/2$ for sufficiently small fixed $z$ and then sufficiently large $j$: its limit superior is bounded by $8\delta+1/8+8C_0/(32\cdot3^m)$, where $C_0/N$ bounds the background link chord in the local frame. The normalized trial vector in its equations (3)–(4) therefore obeys, uniformly on the marked charts,
$$
 \langle v,Pv\rangle\ge 3^{-4m}/64,\qquad
 \limsup_{j\to\infty}\langle v,\beta L v\rangle
 \le 8\delta^2=z/8 .                                                      \tag{3}
$$
Indeed the second upper bound follows by multiplying the squared Dirichlet bound there by $\beta/2$, with $\sqrt\beta/R$ and $\sqrt\beta/N$ both tending to zero. Scalar Jensen applied to the spectral probability of $\beta L$ in the unit vector $v$ gives, for all sufficiently large $j$,
$$
 \langle v,g(\beta L)v\rangle\le g(\langle v,\beta L v\rangle)\le g(z).
$$
Equations (2)–(3) give $\langle v,Pv\rangle\ge2M g(z)$. For fixed $z$, $\eta_N<M g(z)$ eventually; thus the chart lies in $F_N$ after projection back to gauge fields.

Equation (6) of the flat-region estimate gives the following lower bound for the log rate of each event integral in (1), with $C$ independent of the chosen $z$ and $m$:
$$
 \liminf_{j\to\infty}\frac1V\log\frac{\int_{F_N}p\,d\mu_\beta}{Z_0}
 \ \ge\ -C\,32^{-4}3^{-4m}\bigl(1+\log8+\tfrac12\log(1/z)\bigr).
$$
The same expression bounds the detected source integral from below because its charged-seed chart has the same cost. By (2) the right side tends to zero along the chosen sequence. The vacuum normalization and [four-mode relative pressure](charge_four_relative_pressure.md) give the two upper rates. The complete terminal insertion dominates a positive, cutoff-independent multiple of $p$ and has the same [bulk pressure](massless_relative_pressure.md). The undetected reduced density dominates $x_b^2B$ at sufficiently large $N$ and obeys the same [upper pressure bound](terminal_transport_plaquette_covariance.md). This proves all assertions.

Hence a fixed positive exponential exceptional rate for such an all-spinor inequality requires $\liminf_{z\downarrow0}g(z)\log(1/z)>0$. A failure for the trial vector on a configuration in the charged sector does not determine the bound restricted to its exact Dirac kernel.

Signed by OpenAI Codex, phase_review.
