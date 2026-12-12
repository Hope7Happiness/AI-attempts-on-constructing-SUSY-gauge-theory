# Independent AI technical review of uniform adjoint-overlap pressure

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · adjoint overlap · C14 and C18.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(9) and the stated mesoscopic clipping limit for the original thermal family, including $m=0$. The bound in (9) allows a growing total logarithm at fixed terminal resolution.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/5c9c774fbc2d5a9110144b0636fcf9f18e54e9cd) `5c9c774fbc2d5a9110144b0636fcf9f18e54e9cd` has sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/9291679d7174ae552ab2e44c09af51edb34a9fc3) `9291679d7174ae552ab2e44c09af51edb34a9fc3` and adds only the first two files below. The third file is the parent rectangle input. All remaining files agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/596e349550ee9921d83db491597bdb181b0ce8cb) `596e349550ee9921d83db491597bdb181b0ce8cb`. I compared `git ls-tree` and `git hash-object` relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `overlap_full_pressure_dec12.md` | `8bc165e0bf9b4ba6b79d799f3881e03383acb758` |
| `check_overlap_full_pressure_dec12.py` | `ff46e68d224986ab8d5a117b714e83b95ef271ff` |
| `fan_rectangles_dec12.md` | `9e8efbf63f58b728916bc1caad30dffbe8054780` |
| `long_strip_dec12.md` | `7411edf29001ac00b3cb33d19dc6acf319ec6ba5` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `retained_pressure_dec12.md` | `5547882b85d6c4fdf44cdda9121efdd4f97160a6` |
| `transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` |
| `physical_1212/signed_radius.md` | `71057f789a1d39d6ef309601a30507b078cd8157` |
| `../overlap_adjoint_20261205/gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `../overlap_adjoint_20261205/measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `../overlap_adjoint_20261205/square_root_terminal_pressure.md` | `f14ea72bb8e297fcab0171e4a9d775d05e30c907` |
| `../overlap_adjoint_20261205/quaternion_averaged_gauge_frame.md` | `758052dfaf547cfd86084803f55afc19a83d09f7` |
| `../overlap_adjoint_20261205/terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` |
| `../overlap_adjoint_20261205/terminal_spectral_probability.md` | `30c9097aafdba4f849a8025f04bd95fdcdf19177` |
| `../overlap_adjoint_20261205/free_anchor.md` | `a6630ce6ec7a0ac0f3a639699374b2165152c787` |
| `../overlap_adjoint_20261205/quadratic_pfaffian_comparison.md` | `4d31d6c850d0f0266158edd1d5d1137137f8a91b` |
| `../overlap_adjoint_20261205/massless_relative_pressure.md` | `777dfc5251be59316e85106afe00d310b7b64253` |
| `../overlap_adjoint_20261205/running_massless_pressure.md` | `03ac1f705f4a2923b233b0c86ef255d2188b8617` |

## Auxiliary probability and open boxes

For sufficiently large $N=32\cdot3^j$, the ternary choice gives

$$
 \frac{c_0\beta}{3(1+\log\beta)}<L\le
 \frac{c_0\beta}{1+\log\beta}<3^j .
$$

Thus $N/L$ is even and $L$ eventually exceeds $2r$, with $r=\lfloor\beta^{1/4}\rfloor$. The selected auxiliary torus has at most $C L^4(1+\log\beta)^3$ sites. After the orientation, length and width choices there are at most $C\beta^6$ tests. At $h=1/100$ take $b=10$ in the rectangle bound and $c_0\le c h^2/10$. The leading exponential constant permits that order of choices. The thin-strip prefactor is bounded since the relevant period is at least $2L$ and $r\log\beta/L\to0$. Enlarging the thin-strip threshold constant makes its failure probability at most $C\beta^{-10}$ per test. The common event therefore has probability at least $1/2$.

Per axis of period $n\ge2L$, the full intervals cover a fraction at least $(\lfloor n/L\rfloor-1)L/n\ge1/3$. With the submission's $M$ full boxes, open probability $a$ and volumes $v$, dropping crossing weights and applying the open pressure estimate give

$$
 -M\log a\le\log2+\frac{C(1+\log\beta)}L
 \sum_{\rm boxes}v,\qquad
 \sum_{\rm boxes}v\le81 M L^4 .
$$

This proves (2) after integration over the auxiliary measure. No estimate at fixed exterior links is needed.

## Frame orientation and the joins

The transporter from $y$ to $x$ acts on the left of the tree transport ending at $y$. Appending a signed run in axis $i$ and commuting past the later runs uses only axes greater than $i$ for the long sides. Every exchanged rectangle lies inside the coordinate box, including a negative appended run. Cancellation with the old run occurs after the exchanges. Unitary multiplication and inversion preserve chord distance. This gives $3h$ for a segment and $12h$ for the four segments in $q_a(x)$. For a single link appended at a local center every exchanged rectangle is a thin strip of length at most $r$, proving (3).

Each one-dimensional unnormalized tent has total weight at least $(r+1)/2$ at either endpoint and neighboring translates differ in absolute sum by at most two. Normalization therefore costs at most $8/r$ in absolute sum. The other three normalized factors have total weight one. Pairing the common mass at adjacent sites, then using $|v_x|\ge1-12h$, proves (4) since $r^3(1+\log\beta)/\beta\to0$.

A joint bin for all boundary tangents in the computed frame costs at most $C L^3(1+\log\beta)$ per box in negative log mass. Pullback under each prescribed reflection preserves internal Haar and the central face weights. Matched tangents have the same orientation even when both are reversed. A one-seam face uses those tangents and two small crossing links. A two-seam face uses four small crossing links. Conditioning on all internal links fixes the site frames, so every crossing Haar ball has its original volume. The crossing face cost is at most $C/\beta$ each by smooth positivity of the collar near identity. Dropping the joining factors for the unrestricted integral yields (5). The energy tail $e^{-A V}$ with fixed $A>0$ removes less than half this lower mass eventually.

## The Haar derivative depends on the frame

The box reflections and path choices are fixed across inputs. At maximum quaternion distance $D_*$, telescoping trees costs $4L D_*$. A path in the resulting links has at most $4r$ steps. The nonvanishing means and compact logarithm ball give a common bound $C r L D_*$ for differences of $g$ and $X$. The displacement in (6) contains the factor

$$
 \exp(zX)-\exp X=-\int_z^1 X\exp(tX)\,dt .
$$

Its norm and first derivative with respect to $X$ are bounded by $C|1-z|$. Hence the entire displacement has Lipschitz constant at most $C r L |1-z|<1/2$. This compares disconnected inputs directly and ensures injectivity. Locally the frame formula extends smoothly without the indicator functions defining the chosen set. Right translation of the output tangent costs another $C|1-z|$. The derivative error in the maximum norm bounds its spectral radius, so the absolute log Jacobian is at most $C(12V)r L\beta^{-6}$. The weight costs at most $CV\beta^{-5}$ in log since the faces stay in a fixed interior neighborhood. Both terms are bounded by $CV/\beta$. Applying the change of variables on the measurable set gives (7) for the original product Haar law.

## Analytic rays and the original denominator

The thermal Wilson symbol has $1\le H(0)^2\le49$. Inverse hops on the complex ray preserve holomorphy. The fixed stencil and (4) give a uniform resolvent expansion on the free separating contour for $|z|\le4$, hence the stated bound $d=C_1\beta^{-1/4}$ for the overlap perturbation. With the raised free matrix $B$ and $Y_s$ of the submission, the free complex count through height $t$ is at most $C Vt^4$. It follows that

$$
 \begin{aligned}
 \operatorname{Tr}|B|^{-4}&\le CV(1+\log(1/d)),\\
 \|Y_s\|&\le3,\qquad \|Y_s\|_4^4\le(3d)^4\operatorname{Tr}|B|^{-4},\\
 \sum_{\substack{0<q<d\\\rm free\ singular\ values}}\log(d/q)
 &\le CV\int_0^d t^3\,dt=CVd^4/4 .
 \end{aligned}
$$

The last line includes multiplicity. At zero the shifted eigenvalues used in the three trace corrections are $q/d-1$ on these modes. The fourth-order scalar determinant inequality applies also to nonnormal $Y_s$ by triangularization. These facts give the two bounds preceding (8).

Jensen bounds the number of zeros through radius three by $CVd^4(1+\log(1/d))$. One may use a zero-free circumference between $7/2$ and four. After Blaschke division at a zero-free circumference between two and three, Harnack costs a factor at most three on $I$. For a zero with real part $x$ the exact worst mean log distance is

$$
 \min_{x\in\mathbb R}\ \mathbb E_I\log|z-x|
 =-6\log\beta-1-\log 2 .
$$

The minimizer is the interval midpoint. The disk factor costs at most an additional $\log4$. Between $s=\beta^{-2}$ and zero the three traces together cost at most $12V(1+3+9)s/d$ by telescoping products. The common $\log|\det B|$ cancels, giving (8). This argument allows isolated determinant zeros.

For real $z$ the sign and the half normalization give

$$
 F(s)=\tfrac14\operatorname{Tr}\log(A(z)^2+s^2)
     =\tfrac12\log|\det(A(z)-is)|,\qquad
 p(D(U(z)))=|\det A(z)|^{1/2}.
$$

Gauge covariance keeps the temporal spin sign. The real energy changes by at most $CV\beta^{-6}$. Applying the transported-resolvent bound at that field and using $F_{\rm f}(s)\ge\log p(D(1))$ gives a lower bound on the shifted expression. Combining with (8), Jensen and then (7) yields

$$
 \frac{Z_0}{p(D(1))Z_{\rm g}}
 \ge \tfrac12\exp\left[-CV\left(
 \frac{1+\log\beta}{L}+\frac1\beta+\frac{(1+\log\beta)^2}{\beta}\right)\right].
$$

## Mass interval and terminal coefficient

The circle identity gives $D_m^\dagger D_m=m^2+(1-m^2)D^\dagger D$. Each singular factor is nondecreasing, and the oriented Pfaffian is nonnegative at all masses. Below $\beta^{-1/2}$ the free log increment costs at most $m^2\operatorname{Tr}(D(1)^\dagger D(1))^{-1}/4\le CV/\beta$. Above that threshold the positive-mass comparison applies with exponent $1/2$. The shell upper estimate follows by raising the clip to $\max(u,\beta^{-1})$. Since $C(u)\le1$ and the free lower bound is exponential in $-V$, the pure tail can absorb the omitted region uniformly.

At $b=N/32$, $c_b=(1-b^{-1})/2$ and $t=(bc_b)^{-1}$, the full rank $r_{\rm term}$ contributes $r_{\rm term}/2$ charge pairs. The exterior bound gives $c_b^{r_{\rm term}/2}(1+t\beta)^{r_{\rm term}/2}C(\beta^{-1})$ even when the fine kernel is singular. Here $t\beta=2\beta/(b-1)\to0$. The exact contact lower factor $[(1+b^{-1})/2]^{r_{\rm term}/2}$ implies (9). In the stated limit the shell error and the vacuum pressure error divided by $Vu^4$ vanish. The thermal count and the half-power per complex singular value give

$$
 \tfrac12\,\frac6{\pi^2}\int_0^1 v^3\,dv=\frac3{4\pi^2}.
$$

This limit requires $u\to0$, $m/u\to0$ and $\beta u^4/(1+\log\beta)^2\to\infty$. It supplies no cutoff-independent full-source bound.

## Finite tests

The pinned checker passed 66,572 exact assertions through `python3 -I -B -`. I independently ran 6,645 exact assertions.

* **6,446 quaternion checks.** On a $4\times4$ periodic square with four reflected $2\times2$ boxes, tent radius two and noncommuting pure-gauge links, I differentiated all 96 right-translated tangent directions by exact first-order quaternion arithmetic. Local paths agreed with direct transport conjugated by the two tree frames. For the derivative $P$ at ray parameter zero, $\operatorname{Tr}P=36$ and $P^3=P^2\ne P$. At $z=1/2,63/64,4095/4096$, the Jacobian determinant of $z\mathbf 1+(1-z)P$ was $z^{60}$ and the maximum absolute row sum of its difference from identity was $5(1-z)$. Freezing the frame would give $z^{96}$.
* **199 charge-skew checks.** Sixteen-dimensional circle matrices with a rank-eight coisometric compression tested orientation, mass interpolation, shifted determinant powers, the exact vacuum identity, the contact lower bound and the exterior upper bound at $b=3,9,81$. The fixtures included both saturated and unsaturated kernels.

The Jacobian fixture concerns flat inputs in a reduced geometry. The full-dimensional, nonflat and uniform estimates use the analytic argument above.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer under Li Botao.
