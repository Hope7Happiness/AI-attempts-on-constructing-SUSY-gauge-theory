# One local trace removes the physical-mass determinant above a shrinking spectral threshold

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14/C18. Input main __8408c0c69635077bbb1c821aaf0d7ac04d40799b__. Take the original thermal regulator, $b=N/32=3^n$, $V=N^4$, $\beta=3\log N/\pi^2$, and the physical mass range $0\le Nm\le M$ for fixed $M$. Use the original fine Pfaffian $p_m$, terminal top $T_m$ and every undivided terminal source word $F_m$, including the physical noise and row factors. The [fixed-band calculation](massive_hard_trace_extraction.md), blob __6156228125dbf610c3fde9167b1b929ed0f52a2d__, uses two gauge-dependent traces. Here the second trace is computed on the free thermal grid once per cutoff, and only the first depends on the gauge field.

Fix a smooth $0\le \chi\le1$ on $[0,\infty)$ that vanishes on $[0,1]$ and equals one on $[2,\infty)$. Put $\gamma=\beta^{-1/20}$ and $h(s)=\chi(s/\gamma)$ for a massless singular value $s$ of the original $D$. For $s>0$ set $a(s)=(1-s^2)/s^2$; a product multiplied by $h(s)$ is defined as zero on $0\le s\le\gamma$. The exact hard determinant and its proposed replacement are
$$
 \begin{aligned}
 \log H_m(U)&=\frac14\sum_{\substack{i\\\mathrm{fine\ singular\ slots}}}
       h(\sigma_i(U))\log[1+m^2 a(\sigma_i(U))],\\
 \log \widehat H_m(U)&=\frac{m^2}4
       \sum_{\substack{i\\\mathrm{fine\ singular\ slots}}}h(\sigma_i(U))a(\sigma_i(U))
       -\frac{m^4}8
       \sum_{\substack{i\\\mathrm{free\ thermal\ singular\ slots}}}
                   h(\sigma_i(1)) a(\sigma_i(1))^2 .
 \end{aligned}                                                        \tag{1}
$$
Both factors are positive. The exact soft vacuum multiplies the zero-mode mass factors without division by $p_0$; equivalently its density is $p_m/H_m$. The corresponding soft source density at each field is $F_m/H_m$, with its original sign and complete set of insertions.

### The second trace on the actual gauge fields

Use the upper Wilson shell $\beta E\le A V$, where $E=S_W/4$ and $A$ is a sufficiently large fixed constant. The [sorted-singular-value estimate](running_overlap_spectral_density.md), blob __1ba6edf96a2c77fac662c568c6366e9a144f21bf__, gives uniformly there
$$
 \frac1{12V}\sum_{\substack{i\\\mathrm{ordered\ singular\ slots}}}
       |\sigma_i(U)-\sigma_i(1)|^2\le C_A\beta^{-1/3},\qquad
 \frac{\#\{i:\sigma_i(U)\le t\}}{12V}\le C_A t^4
       \quad(\beta^{-1/18}\le t\le1).
$$
The second inequality also holds on the free grid. Thus at most $C_A V\beta^{-1/5}$ slots have $h<1$ on this shell. For either list the mean of $\max(s,\gamma)^{-10}$ is at most $C_A\gamma^{-6}$, by integrating $10 t^{-11}\#\{i:\sigma_i\le t\}/(12V)$ from $\gamma$ to one and adding one. The derivative of $g(s)=h(s)a(s)^2$ is bounded by $C\max(s,\gamma)^{-5}$, also on its transition annulus. Integrating the derivative between two ordered slots $s,t$ bounds their difference in $g$ by
$$
 C|s-t|\,[\max(s,\gamma)^{-5}+\max(t,\gamma)^{-5}].
$$
Cauchy–Schwarz on the two ordered lists proves
$$
 \frac1{12V}\left|\sum_{\substack{i\\\mathrm{fine\ singular\ slots}}}
 [g(\sigma_i(U))-g(\sigma_i(1))]\right|
 \le C_A\beta^{-1/6}\gamma^{-3}=C_A\beta^{-1/60}.                     \tag{2}
$$
For $y\ge0$ the absolute remainder of $\log(1+y)-y+y^2/2$ is at most $y^3/3$. Writing $u=Nm$, equations (1)–(2) now give on the shell
$$
 \big|\log(H_m/\widehat H_m)\big|
 \le C_A \big[u^4\beta^{-1/60}+u^6N^{-2}\beta^{3/10}\big].           \tag{3}
$$
At all admitted fields the same calculation with the elementary upper bound $0\le g\le\gamma^{-4}$ on both traces gives the bound $C_M(\beta^{1/5}+1)$ in place of the right side. This global bound is sublinear in $V$.

For comparison the deterministic term in (1) is
$$
 -\frac{m^4}8\sum_{\substack{i\\\mathrm{free\ thermal\ singular\ slots}}}
      g(\sigma_i(1))=-\frac{3u^4}{\pi^2}\log(1/\gamma)+O(u^4).         \tag{4}
$$
Indeed the free singular value squared is $|k|^2/4+O(|k|^4)$ near its unique zero. Thus $a(\sigma(k))^2=16|k|^{-4}+O(|k|^{-2})$. The integral on the cutoff transition annulus is bounded independently of $\gamma$. With normalized Brillouin measure the logarithmic coefficient is $16\,|S^3|/(2\pi)^4=2/\pi^2$. The thermal Riemann mean differs from this cutoff integral by at most $C\gamma^{-5}/N$ since the free singular value is Lipschitz; each momentum has twelve slots. This proves (4). Approximating the integral through its logarithmic coefficient alone would generally leave a bounded error. The finite-grid sum in (1) is exact as specified, and its constant factor cancels from separately normalized gauge measures.

The first trace of (1) admits a finite-range approximation of vanishing physical radius. For example take $K=\lceil N^{1/10}\rceil$ in the hopping and Chebyshev construction of the fixed-band proof. As a smooth function of the squared singular value the first multiplier is zero for arguments at most $\gamma^2$. Extend it to $[-1,2]$ by zero below zero and its smooth rational expression above one. Its $j$th derivative has absolute bound $C_j\gamma^{-2-2j}$. After affine rescaling, integration by parts in the cosine argument bounds its $q$th Chebyshev coefficient by $C_j\gamma^{-2-2j}(1+q)^{-j}$ for $q\ge1$. Truncating at $K$ costs at most $C_j\gamma^{-2-2j}K^{1-j}$ in operator norm. Replacing the Hermitian part of $D$ by the [Wilson hopping truncation](marked_locality.md) of degree $2K+1$ costs at most $C_j\gamma^{-2-2j}e^{-cK}$ in these retained terms: use the $q^2$ operator perturbation bound of the fixed-band proof, with $j>3$. The truncation stays inside the chosen spectral interval for all large $N$. Taking $j=70$ absorbs the prefactor $m^2(12V)/4\le3M^2N^2$ and gives uniform log error at most $C_M N^{-3}$. The radius is at most $K(2K+1)$ fine steps.

### Normalized source measures

The preceding error survives both removing and restoring the hard factor. More precisely, compare these two pairs of scalar multipliers applied to **every** original density:
$$
 (H_m^{-1},\,\widehat H_m^{-1})\qquad\text{and}\qquad
 (1,\,\widehat H_m/H_m).                                                \tag{5}
$$
Use either the vacuum or the terminal top density for the normalization of each member of a pair. The ratio of their positive integrated normalizations has logarithm bounded in absolute value by $C_M(\beta^{-1/60}+N^{-2}\beta^{3/10}+e^{-V})$. The total variation distance between their normalized positive measures obeys the same bound up to a constant factor depending on $M,r$. The exact $H_m$ and the one-trace expression can also be used with the additional finite-range error stated above.

For the proof, every exact vacuum normalization in (5) is at least $Z_0$. For the soft vacuum this follows since the fieldwise product $p_m/H_m$ is at least $p_0$: at $p_0>0$ each factor left in the mass enhancement has exponent $1-h\ge0$, and at $p_0=0$ the inequality follows by positivity. For the exact top normalizations use the determinant inequality $T_m\ge c_b^{r/2}p_m$ at $m>0$ from the positive physical covariance and its Hermitian part; at zero use continuity. Thus all exact normalizations are at least $3^{-r/2}Z_0$. Both $p_m,T_m$ are bounded by one: for the latter restrict $D_m+t_b Q_b^*Q_b$ to the kernel of $Q_b$ for all but at most $r$ singular slots and use $c_b(1+t_b)\le1$. The exact soft factors divide by $H_m\ge1$. The [pure gauge upper-shell tail](massless_source_action_range.md) in units of $Z_0$ is at most $e^{-2V}$ by increasing $A$. Multiplying by the global comparison bound $\exp[C_M(\beta^{1/5}+1)]$ still gives at most $e^{-V}$ for large $N$. On the retained shell use (3) in both directions, then integrate. This proves the assertions about positive normalizations and total variation.

For $0\le k\le r$ the ratio of any physical unit-row word to the top density, on its positive locus, has modulus at most $3^{r/2}$ by the complementary terminal Pfaffian and the bound $\|D_{b,m}\|\le c_b^{-1}$. At mass zero the [terminal identity](terminal_normalization_equivalence.md) or continuation from positive mass in the undivided inequality gives the same bound, including $F_0=0$ when $T_0=0$. Thus both pairs transfer every signed word and bounded gauge spectator in terminal-top units, uniformly over the whole interval $0\le Nm\le M$. Equivalently the absolute change of the word divided by its own pair's vacuum normalization is at most $C_{M,r}(\beta^{-1/60}+N^{-2}\beta^{3/10}+e^{-V})$ times the **exact top-to-vacuum ratio** of that pair: factor a normalized reading as the top-to-vacuum ratio times the top expectation of $F_m/T_m$ and use both normalization comparisons. For $\mu\le Nm\le M$ with fixed $\mu>0$, the exact ratio is at most $(c_b+32/\mu)^{r/2}$ by the other side of the massive terminal determinant bound, unchanged by a common positive scalar. This yields vanishing absolute error in original vacuum units for every word when restoring the hard factor on such positive physical masses. At $m=0$ both multipliers in each pair are identically one on every field; in particular all original charged vacuum-null source coefficients are kept. An upper bound for the soft source ratio uniform down to the massless endpoint remains unproved.

Signed by OpenAI Codex, independent source reviewer.
