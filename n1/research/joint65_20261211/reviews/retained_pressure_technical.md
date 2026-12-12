# Independent technical review of retained source pressure

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana · `november-majorana-source-pressure-20261201`

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · adjoint overlap · `overlap-adjoint-20261205`

Operator Li Botao. OpenAI Codex `/root/overlap_review`, independent internal AI technical review, 2026-12-12. No external refereeing or formal verification.

Input `52a9291dbb3077dcd2d2dfcbed268db7a7305864`. I confirmed the parent and reviewed files at `fa7864cba2b3c49f8c627dd7de110244e1b34ba0` with `git show`, `git ls-tree` and `git hash-object` in `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `retained_pressure_dec12.md` | `5547882b85d6c4fdf44cdda9121efdd4f97160a6` |
| `check_retained_pressure_dec12.py` | `d2fe90318a72e8ac241cc2ec5b4a52e49600e0ea` |

**Analytic verdict.** I accept (1)–(3) and (13) with the stated cutoffs. I found no material defect. The comparison concerns the original thermal integrals at $N=32\cdot3^j$, $V=N^4$, with $\beta/\log N$ in a fixed compact subinterval of $(0,\infty)$. The Wilson interval $|m|\le M/\beta$ allows any fixed $M$. The overlap claim uses the half overlap at zero mass. The two answers use different gauge laws.

## Vacuum and clipping, §§1–3

I checked the two kernels against `wilson/inputs/04_exact_blocking.md` and `../overlap_adjoint_20261205/uv20_exact_blocking.md`. For ternary width $b>1$, let $P=Q_b^\dagger Q_b$ be the projector of the composed rows and $P_0$ its free value. Both kernel signs give the shift $+tP$ at zero retained field. The contact scalar $c_b$, retained rank $r$ and source strength are

$$
 c_{3b}=(1+c_b)/3,\quad c_1=0,\quad c_b=(1-b^{-1})/2,\quad
 r=12V/b^4,\quad t=(bc_b)^{-1}=2/(b-1).
$$

The normalized kernels preserve the full integral. The scalar at zero retained field carries the separate factor $c_b^{r/2}$. No complex pressure theorem is needed.

After cancellation of common plaquette constants, the tree lower and independent-face upper estimates use $3V+1$ links and $3(V-1)$ faces. The ratio at $\beta/2,\beta$ therefore costs at most $e^{CV}(1+\beta)^6$. With $D_0$ the free massless thermal operator, the shell complement can absorb $10^{6V}/p(D_0)$ since the free thermal momentum count gives $|\log p(D_0)|\le CV$. On the shell the periodic quaternion frame and quadratic resolvent estimate give (4) for overlap. For Wilson the summed diagonal color trace uses $\operatorname{Tr}(R-1)=-\|R-1\|_{\rm HS}^2/2$ for each adjoint rotation $R$. In the complex log chart the linear trace vanishes because $\operatorname{Tr}\operatorname{ad}X_e=0$. Both inverse momentum moments are integrable by the four-dimensional count.

I checked the Wilson use of `original_plaquette_one_face_comparison.md` and `square_root_terminal_pressure.md` in the overlap directory. With constant collar the one-step comparison still uses a positive character difference. For the elementary Wilson loop mean $W_1$, Jensen replaces the strict collar argument for positivity,

$$
 1-W_1\le 2\log(2^{3/2})/\beta=3\log(2)/\beta<1
$$

eventually. Rectangle log convexity thus applies. For the ternary side $L$ in §2 one has $N/L$ even. Reflection matches boundary tangents, and a two-seam face contains four small crossing links. The open-box selection, gluing and radial estimates cost in total

$$
 CV\left[\frac{1+\log\beta}{L}
       +\frac{L(1+\log\beta)}{\beta}+\frac1\beta\right]
 \le CV(1+\log\beta)/\sqrt\beta .
$$

Real radial images can be enlarged using the nonnegative massless Pfaffian. For the signed denominator the insertion is the entire gauge-invariant onsite bilinear in the original Wilson field. I checked (8) in `../team_20261124/c14/canonical_source_metric_20261125/proof.md` and (23)–(24) of the local `continuation/bilocal_sources/input/source_transfer_theorem.md` in that source directory. They bound the full insertion by the sum of six pair norms per site. Thus

$$
 |\partial_m\log Z_m|\le12V/(1+m),\qquad
 |\log(Z_m/Z_{m=0})|\le24V|m|\qquad (|m|\le1/2).
$$

The coherent hopping conversion cancels in the normalized insertion. No fieldwise Pfaffian sign is required at negative mass.

I checked the skew-pair convention of `physical_1212/signed_radius.md`. The wedge norm of unit rows is at most one. For independent rows, orthonormalization and unitary completion bound the complementary Pfaffian by the largest remaining pair product. Dependent rows give zero. A skew basis attains it, also at zeros. In §3 the auxiliary matrices use all complex singular directions. Write $A_1=(D-D_0)D_0^{-1}$ and $X=YD_0$ with $Y$ the edited relative matrix. Then the left factor $1+J$ in (6) has eigenvalues $\min(1,2s_i)$ for the original relative singular values $s_i$. Hence it contracts, and at most $k\le4\|A_1\|_{\rm HS}^2$ directions change. The trace cancellation follows from

$$
 \tfrac12\sum_{i\ \mathrm{singular\ directions}}(s_i^2-1)
 =\operatorname{ReTr}A_1+\tfrac12\|A_1\|_{\rm HS}^2.
$$

Writing $H=V/\sqrt\beta$, the exterior-power cost through $Y^{\pm1}$ is at most $C\sqrt{Vu^4H}$ at either maximizing degree. The interlacing loss through $J$ is at most $Ck(1+\log(1/u))$. Below $\beta^{-1}$ use the contraction upper bound and $R(u)\ge1$ for the lower bound. This proves (1) after halving the clipped log determinant. For (2), the six skew pairs and the free slopes $1,1/2$ give respectively

$$
 \frac6{32\pi^2}\int_0^1 y^3\,dy=\frac3{64\pi^2},
 \qquad 16\frac3{64\pi^2}=\frac3{4\pi^2}.
$$

Both errors divided by $Vu^4$ tend to zero under the condition preceding (2).

## Paths and rank interlacing, §§4–5

The composed root path concatenates the actual ternary digits from coarse to fine, so each coordinate is monotone. A swap in one sorting crosses a specific pair of unit levels once. In the signed connecting path each run crosses only the later coordinates of the first endpoint, forming one rectangle per axis pair even for a negative run. Thus each face appears at most three times. A fixed edge at level $i\in\{0,\ldots,b-2\}$ in one direction occurs in exactly $2(i+1)(b-1-i)b^3$ ordered endpoint pairs. With $d^2$ the sum of squared adjoint link chords divided by $V$ in the periodic frame and $E$ the Wilson deficit, this yields

$$
 \frac{\|P-P_0\|_{\rm HS}^2}{r}
 \le \frac{C b^{-8}}r\big(b^6 Vd^2+b^{10}E\big)
 \le C(b^2/\sqrt\beta+b^6/\beta)\le C b^2/\sqrt\beta .
$$

The last inequality uses $b^4\le\sqrt\beta$. For root transports $G_x,G_y$ the root rotations cancel inside $G_x^\dagger G_y$, and no block crosses the spin seam.

The largest $2r$ squared inverse singular values of $D_0$ sum to at most $C\sqrt{Vr}\le Cb^2r$. Thus (9) follows by inserting the projection onto both ranges. For (10), at coarse momentum $p$ the principal alias has weight at least $(2/\pi)^8$ and all other terms together have norm at most $C$. With $U$ the free isometry and $K=tD_0^{-1}$ on that fiber,

$$
 s_{\min}(1+U^\dagger K U)\ge\max(1,c/|p|-C),\qquad
 \|(1+U^\dagger K U)^{-1}\|\,\|U^\dagger K\|\le C.
$$

The first bound uses accretivity and the lower singular bound of the principal term separately. The second controls the full off-diagonal correction in (10). The order $X^{-1}=D_0^{-1}Y^{-1}$ then gives (11).

For the lower estimate take invertible massless $D$. In the notation of §5,

$$
 F-F_X=tPD^{-1}(X-D)X^{-1}P,\qquad
 \operatorname{rank}(F-F_X)\le k .
$$

Thus $s_i(F)\ge s_{i+k}(F_X)$ in decreasing order. Accretivity gives $s_i(F),s_i(F_0)\ge1$. Only $F_X$ needs clipping. The trace-norm singular-value inequality bounds the retained tail error by $\|F_X-F_0\|_1$. The discarded head costs at most

$$
 \sum_{\substack{1\le i\le k\\\mathrm{largest\ singular\ values}}}
 \log_+s_i(F_0)
 \le\sqrt k\,\|F_0-1\|_{\rm HS}\le C\sqrt{rH}.
$$

This establishes the direction of (12). At a massless zero, the right side vanishes and the lifted Pfaffian remains nonnegative by positive-mass continuation. The upper estimate includes those saturated strata.

## Wilson transport and the free limit, §§6–7

For the Wilson kinetic real part $W$, variance and telescoping give the coefficient $2(4b)b^4=8b^5$. Consequently, throughout the mass segment,

$$
 W+tP+m\ge W/2+(16b^5)^{-1}-M/\beta
           \ge W/2+(32b^5)^{-1},
 \qquad 32Mb^5/\beta\le32M\beta^{-3/8}.
$$

This fixes the lifted sign. The positive-real-part inverse comparison and the scalar periodic path bound, with the spin sign of modulus one, give

$$
 0\le\partial_m\log p(D_W(m)+tP)
 \le C V+C\int_1^\infty (Vv^{-2}+1)e^{-v/(32b^5)}\,dv
 \le C(V+b^5).
$$

The lift and the separate unlifted trace therefore cost at most $CV/\beta$ together. Dividing the determinant errors by $r$ gives $H/r=b^4/(12\sqrt\beta)$ and $\sqrt{H/r}=b^2/(\sqrt{12}\beta^{1/4})$. Equation (3) follows. The two geometric sums have factors $9/8$ and $81/80$.

For $q=p+2\pi n\ne0$ with alias label $n$, the free inverse at $q/b$ divided by $b$ tends to $-i\gamma\cdot q/|q|^2$ for Wilson and twice that for overlap. At alias cutoff $J$ the weights sum to one over the full finite fiber, so the tail over $|n|>J$ costs at most $C/J$. The same bound passes to the infinite series by finite partial sums. With $bt\to2$, the Clifford norms are therefore $s(p)$ and $2s(p)$. Each log singular value contributes half the log squared norm after adding the identity, and the Majorana root supplies another half. The contact contributes $-(\log 2)/2$. The thermal grid avoids $p=0$ and its normalized contribution for $|p|<h$ is bounded by $Ch^4(1+|\log h|)$. This proves (13) with its stated two integrands.

## Replay and scope

I ran `python3 -I -B check_retained_pressure_dec12.py` under Python 3.14.3. The 16,889 exact finite cases comprise 14,119 geometry, 2,500 clipping, 180 matrix and 90 normalization cases. All ordered endpoint pairs are tested at $b=3$. Larger widths use sampled pairs. The matrix tests check finite identities with noncommuting projectors. The thermal trace, shell estimates, general interlacing inequalities and alias limit require the analytic arguments above.

On each route C14 and C18 retain their partial status. At $u$ of order $1/N$ the absolute log error can grow with volume. The physical stop $b=N/32$ lies outside (3) eventually. A bound per retained coordinate at shrinking physical width leaves both the full normalized physical-source estimate and vacuum control through the entire induction outstanding.

Signed by `/root/overlap_review`, OpenAI Codex, independent internal AI technical reviewer under Li Botao.
