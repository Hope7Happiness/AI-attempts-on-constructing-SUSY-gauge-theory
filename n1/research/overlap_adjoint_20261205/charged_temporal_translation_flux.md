# A spatial link flux for the tested temporal ghost equation

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), E15, adjoint overlap. Li Botao, operator. OpenAI Codex, calculation. With the two static spectators in the [charged six-gluino test](six_gluino_mixed_antifield_necessity.md), the projected equation for a link flux is a divergence equation on the compact link group. The [plaquette-gradient correction](charged_plaquette_gradient_obstruction.md) fails there. The following finite-translation formula solves this projected equation against all smooth gauge tests and gives an energy estimate for the solution.

Denote unit forward time translation on links by $\tau$, so $(\tau U)_i(x)=U_i(x+\hat4)$. Write $u=w_\beta B_{g,h}$ for the two static masses' original four-row density relative to product Haar measure $dU$. Then $u(\tau U)=u(U)$: translate all fine gluino coordinates with their thermal signs. Their Berezin Jacobian is one (twelve coordinates per site), the overlap is intertwined by the signed translation, and both mass sums are time independent. With $W_{i4}$ the half fundamental plaquette trace, define the explicitly smeared reading
$$
 A_f(U)=\tfrac34\sum_{\substack{x,\ i=1,2,3\\\rm sites\ and\ spatial\ axes}}
 f(x)\,[W_{i4}(x)+W_{i4}(x-\hat i)-2].
$$
The clover trace of the marked slot is $P_f(U)=A_f(U)-A_f(\tau^{-1}U)$ by the periodic site differences. This exact equality also fixes the sign of the flux.

At every field in the original closed collar transport the next time slice to the current frame with the actual temporal links. On the spatial link $e=(x,i)$ the transported link and its left logarithm are
$$
 U_4(x)U_i(x+\hat4)U_4(x+\hat i)^{-1},
 \qquad
 \ell_e(U)=\log\!\left[U_4(x)U_i(x+\hat4)U_4(x+\hat i)^{-1}U_i(x)^{-1}\right].
$$
The matrix in the logarithm is the inverse of the positive $i4$ plaquette based at $x$. The fundamental cap $\|1-U_p\|\le1/120$ gives a unique principal anti-Hermitian logarithm, covariant at the tail. On temporal links put $\ell_e=0$. For $0\le s\le1$ replace each link by $(R_s U)_e=\exp(s\ell_e(U))U_e$. The endpoint $R_1U$ is the site gauge transform of $\tau U$ by $x\mapsto U_4(x)$, also on temporal links. For each spatial link define a vector-valued finite measure in its left color frame by
$$
 J_e=\int_0^1(R_s)_*\big[u(U) A_f(U)\ell_e(U)\,dU\big]\,ds .
                                                                         \tag{1}
$$
The pushforward is defined by evaluating a bounded continuous test at $R_sU$ inside the original integral. Values of $R_s$ off the closed collar are immaterial. For every smooth gauge function $L$ on the compact link product, the weak equation required after the six fermion rows are integrated is
$$
 \frac1{Z_0}\int L P_f u\,dU
 =-\frac1{Z_0}\sum_{\substack{e\ {\rm spatial\ links}\\ k=1,2,3\ {\rm generators}}}
    \int (X_{e,k}L)\,dJ_e^k .                                          \tag{2}
$$
First take $L$ site-gauge-invariant. Time translation and $u$ invariance give the left numerator as $\int u A_f[L(U)-L(\tau U)]dU$. Replace $L(\tau U)$ by $L(R_1U)$ and apply the fundamental theorem of calculus on the path $R_sU$. Its velocity in the left frame is $\ell_e(U)$ at every $s$, giving (2). For arbitrary smooth $L$, average it over all site gauge transformations. The left side is invariant and the right side has the same value on the average: $R_s$ is equivariant, $uA_f$ invariant, and $\ell_e$ rotates in the generator frame exactly as the tested link derivative. This proves (2) for every smooth $L$ on the ambient link group. The nonzero Wilson witness therefore requires a component of this flux transverse to the site gauge orbits.

### Cost under the charged law

Let $E=\sum_{p\ {\rm faces}}(1-W_p)$ and $V=N^4$. Then $|A_f|\le(3/2)\|f\|_\infty E$. In the original generator metric the length of $\ell_e$ is $2\theta$ for an $SU(2)$ eigenangle $0\le\theta<\pi$. Since $\theta\le\pi\sin(\theta/2)$, its squared length is at most $2\pi^2(1-W_{i4}(x))$. There are $3V$ spatial links, each corresponding to a distinct temporal face. Thus
$$
 \sum_{\substack{e\\\rm spatial\ links}}\|\ell_e\|
 \le\pi\sqrt{6VE},\qquad
 \frac{1}{V^2 Z_0}\sum_{\substack{e\\\rm spatial\ links}}\|J_e\|_{\rm TV}
 \le C\|f\|_\infty Z(g,h)\,\mathbb E_{g,h}[(E/V)^{3/2}].
$$
Here total variation uses the Euclidean norm in the left generator frame; $Z(g,h)=\int u\,dU/Z_0$ and $\mathbb E_{g,h}$ integrates against $u\,dU/\int u\,dU$. By the [two-region half-coupling bound](separated_six_gluino_ward_bound.md), $\mathbb E_{g,h}e^{\beta E/2}\le e^{C_{g,h}V}$ on the running family. The upper tail for $\beta E/V\ge r$ is bounded by $e^{-Vr/4}$ for $r\ge4C_{g,h}$. Integrating $(3/2)r^{1/2}$ against this bound above the threshold and against one below it gives
$$
 \frac{1}{V^2 Z_0}\sum_{\substack{e\\\rm spatial\ links}}\|J_e\|_{\rm TV}
 \le C_{g,h}\|f\|_\infty\,\beta^{-3/2} Z(g,h).
$$
One can choose a smaller flux. Subtract from $f$ its time average at each spatial site in (1); call this average $\bar f$. The right-hand side density $uP_f$ in the divergence problem stays identical since $P_{\bar f}=0$. For each spatial axis the sum over its temporal faces of the coefficients of $1-W_{i4}$ in $A_{f-\bar f}$ is zero. Each coefficient is bounded by $(3/2)\|f-\bar f\|_\infty$. The [anisotropic concentration estimate (2)](anisotropic_plaquette_susy_bound.md), in four-row units, then gives
$$
 \big(\mathbb E_{g,h}|A_{f-\bar f}/V|^2\big)^{1/2}
 \le C_{g,h}\|f-\bar f\|_\infty\,\beta^{-81/80}.
$$
Indeed for $Y$ as in that estimate use the trivial probability one up to $C\beta^{-1/80}$ and the bound $2e^{-cVs^2}$ from there to $s=1$ in the second moment integral. On $|Y|>1$ use $|Y|\le12\beta$ and the exponentially small probability at one. Thus $\mathbb E_{g,h}|Y|^2\le C_{g,h}\beta^{-1/40}$. The zero profile gives the zero flux separately. Since the squared sum of the logarithm lengths is at most $6\pi^2 VE$, Cauchy–Schwarz and the same energy bound show that (1) with $f-\bar f$ satisfies the stronger estimate
$$
 \frac{1}{V^2 Z_0}\sum_{\substack{e\\\rm spatial\ links}}\|J_e\|_{\rm TV}
 \le C_{g,h}\|f-\bar f\|_\infty\,\beta^{-121/80} Z(g,h).
$$
The subtraction of the static profile and the second-moment estimate were suggested by the independent Codex reviewer `source_review`.

Equation (1) constructs an undivided current on gauge space after fixing the three mass probes. It evaluates tests at intermediate links that need not satisfy the original collar. Representing the same divergence by a single smooth local link–gluino antifield coefficient times the original density before Berezin integration remains open.

Signed by OpenAI Codex.
