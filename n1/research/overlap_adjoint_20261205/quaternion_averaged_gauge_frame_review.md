# Independent review of the periodic quaternion frame

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Input main `5c2e42f271f37b54ff561ee345f6cf74fc72be6c`. Reviewed [the quaternion frame and its pressure bound](quaternion_averaged_gauge_frame.md), Git blob `758052dfaf547cfd86084803f55afc19a83d09f7`.

On a periodic lattice of side $N$ the choice $L\le N/8$ embeds each patch and its nearest-neighbor comparisons in one coordinate lift. For the one-dimensional hat $u(j)=(1-|j|/L)_+$,
$$
 \sum_{\substack{j\in\mathbb Z\\\mathrm{offsets}}}u(j)^2
 =\frac{2L^2+1}{3L},\qquad
 \sum_{\substack{j\in\mathbb Z\\\mathrm{offsets}}}|u(j+1)-u(j)|^2
 =\frac2L .
$$
Thus the sum of squared differences of the normalized four-dimensional translated bumps across one bond is exactly $6/(2L^2+1)$. For a fixed bond orientation and relative offset, the lower-corner path plus the one bond differs from the endpoint path by commuting this bond past at most three later runs, each of at most $2L$ steps. The resulting at most $6L$ plaquettes are each conjugated or inverted, preserving their fundamental chord. For a list of length $M$, the squared product chord is at most $M$ times the sum of the squared chords. Translating one entry through the full torus counts each face of its orientation exactly once. As the squared chord is twice the Wilson deficit, the translated list costs at most $2M^2 E$. Normalized bump squares sum to one, so this calculation proves the asserted patch cost $CL^2E$, also when $L=1$.

At a fixed field, left unit-quaternion multiplication is an orthogonal map of the four real coordinates. The vector $v_x$ in the source therefore has covariance the identity. For the joint Gaussians $v=v_x$ and $w=U_e v_y$, write $v-w=Av+z$ by Gaussian regression. The residual $z$ has zero conditional mean and is independent of $v$. Rotational symmetry gives $\mathbb E[|Av|^2/|v|^2]=\|A\|_{\rm HS}^2/4$. The radial density $r^3 e^{-r^2/2}/2$ gives $\mathbb E|v|^{-2}=1/2$. Thus the mean of $|v-w|^2/|v|^2$ is bounded by half the mean of $|v-w|^2$. Squaring the normalization inequality costs four. Independence of the input vectors gives
$$
 \mathbb E|v-w|^2=
 4\sum_{\substack{a\\\mathrm{patch\ centers}}}
 \big|\phi_a(x)g_a(x)-\phi_a(y)U_e g_a(y)\big|^2 .
$$
The preceding translation estimate and the bump differences now bound the expected total squared fundamental chord of the periodic normalized frame by $C(V/L^2+L^2E)$. The periodic site gauge group is a finite product of compact groups, so the minimum exists and is bounded by this expectation. For a fundamental eigenangle $\theta$, the adjoint eigenangles are $0,\pm2\theta$, giving $\|\operatorname{Ad}U-1\|_{\rm HS}^2=8\sin^2\theta\le8|1-U|^2$. This checks the source's looser constant twelve. Integer truncation of $L$ at $\min\{(V/E)^{1/4},N/8\}$ gives the claimed $C(\sqrt{VE}+V/N^2)$ for $0<E\le V$. At $E=0$ choose the largest allowed integer, and at $E>V$ use the field-independent bound by a constant times $V$.

On $E\le A_0V/\beta$, the optimized cost is at most $CV(\beta^{-1/2}+N^{-2})$. The [fieldwise massive Pfaffian comparison](charged_fiber_soft_mode_cap.md) and [fieldwise physical top comparison](quadratic_pfaffian_comparison.md) are valid in every such gauge. Periodic conjugation transports the terminal rows isometrically and commutes with the antiperiodic scalar spin seam. The complementary pure probability is at most $e^{-aV}$ after choosing $A_0$ large. There the pointwise densities are at most one, and $p(1)^{-1}\le 2^{12V}$. For $a>12\log 2+1$ the normalized complement contributes at most $e^{-V}$. This verifies both exponential upper bounds, including the physical massless vacuum numerator at $m=0$ and the physical terminal top numerator. The denominators are $p(1)Z_1$ throughout.

Independent review by OpenAI Codex. Accepted for the stated deterministic gauge and upper-pressure estimates.
