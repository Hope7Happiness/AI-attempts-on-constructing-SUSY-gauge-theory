# Analytic review of the Wilson hopping contour at physical Ward time

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at the B08 interface. Human operator Li Botao. Derivation and submitted diagnostics by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 12 December 2026, Los Angeles.

**Accepted both claims in (1) for all four polynomials.** The zeros carry Jensen weights in the parameter disk. The witness lies in a complex mass disk and may depend on the polynomial.

## Immutable scope

| Revision | Commit | Tree |
|---|---|---|
| Input main and direct parent | `36ce74a7a737778b05084f694b233a6ea264ac56` | `04557a0d8271be56552d6894259b27e5ddb46609` |
| [Reviewed child](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/eb2eca08d77fabf9535edcddf6f995d310f5ecef) | `eb2eca08d77fabf9535edcddf6f995d310f5ecef` | `82b6da28ef6fb7f674686c9b67b860cc723dd14c` |

| File relative to `n1/research/november_majorana_transfer_20261201` | Git blob |
|---|---|
| `wilson_hopping_arc_dec13.md` | `d1dcefa1c7fd8e76c784ec2fb97879cf683d0250` |
| `check_wilson_hopping_arc_dec13.py` | `d9dd6e88302d29e31fa15fc036b6021d3a142b59` |
| `../joint65_20261211/wilson_ward_zero_count_dec12.md` | `989b89e4a3f325ea80894641fa856504b4780cf9` |
| `../joint65_20261211/wilson_leading_pressure_dec12.md` | `eb1b7d0b5a1bfb6837f438c7bf87ab340066fe82` |
| `../joint65_20261211/transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` |
| `../joint65_20261211/joint_two_sided_trace_dec12.md` | `be27dd1d34698ed9d6bf8ee6f4358e87922b3ace` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` |
| `../joint65_20261211/physical_1212/signed_radius.md` | `71057f789a1d39d6ef309601a30507b078cd8157` |
| `simultaneous_spatial_tilt.md` | `3bf5c2fbd484382f8429b21eb852b336803b5820` |
| `../cliff40_20261126/15/b08_actual_tuning_20261128/tuning/sources/full_ward_numerator_calibration.md` | `7045cdbdfecc4a2fb134032bbe202d44d89764ef` |
| `../cliff40_20261126/15/b08_physical_conditioning_20261128/inputs/absolute_original_determinant_anchor.md` | `78763b28c179c38dea01e473f99fcab8df8c4a31` |
| `../cliff40_20261126/15/b08_bv_current_defect_20261201/mass/complete_heavy_mass_polynomial_margin.md` | `0178745115361ae7ba320b086b4eeb1d8d71af35` |

## Complex hopping and thermal Fourier estimates

Use $3\mid N$, $V=N^4$, $t=N/3$, $\beta=4/g^2=4\log N$. Keep periodic gauge links and spatial spin, antiperiodic temporal spin and the full negative-exponent Majorana integral divided by $\operatorname{Pf}(C)$. For $D_W(m)=(4+m)1-H$ put $z=4/(4+m)$, $d_z=1-|z|$, $\phi=|\arg z|$. In one direction the unitary shift and its adjoint act on complementary spin projections. Thus $\|H/4\|\le1$ and $G=(1-zH/4)^{-1}$ has norm at most $1/d_z$, without normality of $H$.

For a free thermal wave $p$ and real hopping $|z|$, the squared singular value of the inverse denominator is

$$
 \left(d_z+\frac{|z|}{4}\sum_{\mu\ \mathrm{axes}}(1-\cos p_\mu)\right)^2
 +\frac{|z|^2}{16}\sum_{\mu\ \mathrm{axes}}\sin^2p_\mu
 \ge c(d_z+|p|)^2 .
$$

For $|z|\ge1/2$ use the sine term near zero and the cosine gap elsewhere in the principal cube. For $|z|<1/2$ use $d_z>1/2$. Rotation perturbs the denominator by at most $\phi$. Consequently the inverse $G_{\rm f}(p)$ costs $C/(d_z+|p|)$ when $|p|\ge C_0\phi$ and at most $1/d_z$ elsewhere.

For the axial momentum step $h=2\pi/N$ the inverse identity gives

$$
 N^2\|G_{\rm f}(p+h e_\mu)-G_{\rm f}(p)\|_{\rm HS}^2
 \le C\left(\|G_{\rm f}(p+h e_\mu)\|^4+\|G_{\rm f}(p)\|^4\right).
$$

The thermal grid is invariant under this step. In position space the multiplier has modulus $2|\sin(\pi a_\mu/N)|\ge4|a_\mu|/N$ at centered displacement $a$. The seam changes only a sign. Parseval bounds the weighted column square in (2) by $C+(C/V)\sum_{p\ \mathrm{thermal\ waves}}\|G_{\rm f}(p)\|^4$. A ball of radius $u$ contains at most $CVu^4$ waves since the minimum radius is $\pi/N$. The exceptional ball costs $C(\phi/d_z)^4$. Outside it the ball through $d_z$ costs a constant and each doubling through the cube costs another constant. This proves (2), also for the adjoint.

## Translated paths and the trace

For the ordered color path from $y$ to $y+a$, append a signed hop. When $|a|_1\le N/3$, its endpoint remains away from any centering ambiguity for sufficiently large $N$. Move the hop across the later coordinate runs and cancel any reverse pair. Each swap uses a translated face, also across a cut. The scalar seam has unit face product. For a fundamental face of half-trace $q_0$ the squared adjoint chord is $8(1-q_0^2)\le16(1-q_0)$. For $k$ swaps the framed adjoint difference $B_y$ therefore obeys

$$
 \sum_{y\ \mathrm{sites}}\|B_y\|_{\rm HS}^2\le16 k^2 E,
 \qquad k\le1+|a|_1 ,
$$

where $E$ sums the fundamental deficits. One factor $k$ comes from squaring and one from translating each face over all origins. Each fixed swap has a fixed orientation and offset.

With the paper's transported column $K$ and residual $L$, $K=G+GL$. The adjoint problem in the same column frames gives $\widetilde K^*=G+\widetilde L^*G$. Substitution proves (3). In $\operatorname{Tr}\widetilde K^*L$ the frames at the same output cancel, leaving $\operatorname{tr}B_y=-\|B_y\|_{\rm HS}^2/2$ by real orthogonality. The product of the two free spin kernels is bounded by half the sum of their squares, with weights comparable under one hop. The squared residuals use the eight-hop Cauchy inequality. For $|a|_1>N/3$ the neighboring distance is at least $N/3-1$, so the omitted Neumann powers vanish. After extracting the explicit hopping factors the far cost is at most

$$
 C V^2 d_z^{-2}\exp[-2d_z(N/3-1)]\le C
 \quad\text{for }d_z\ge c\beta^{-1/5}.
$$

The diagonal of $K$ is free. The remaining trace costs at most $\|\widetilde L\|_{\rm HS}\|L\|_{\rm HS}/d_z$. For the field Pfaffian $P_m$ and the free one $p_{\rm f}(m)$, the common leading factor $(4/z)^{6V}$ cancels. Both reversed factors are nonvanishing in the disk. Hence

$$
 \partial_z\log(P_m/p_{\rm f})=-\frac{\operatorname{Tr}(G-G_{\rm f})}{2z}.
$$

The ratio starts at one. Along the ray the absolute integral costs at most

$$
 C(1+E)\int_{d_z}^1
 \left(\frac{1+\log(1/u)}u+\frac{\phi^4}{u^5}\right)du
 \le C(1+E)\left[(1+\log(1/d_z))^2+(\phi/d_z)^4\right].
$$

This verifies (4), including the factor one half from the Pfaffian square.

## Contour and gauge average

For the specified branch of $\zeta$, the linear coefficient is $31/32$. The positive terms from degree two onward sum to $1/32$ by evaluation at one. Thus $15|w|/16\le|\zeta(w)|\le|w|$ and $|\zeta'|\le5/4+(9/32)2^{1/8}$. In particular the disk maps into itself. Directly,

$$
 \lim_{\theta\to0}\frac{1-|\zeta(e^{i\theta})|^2}{|\theta|^{9/8}}
 =-\tfrac12\cos(9\pi/16)>0 .
$$

The first two nonzero powers have distinct phases elsewhere on the circle. For $\rho=1-s/4$, changing radius costs at most $Cs$. Combining $d_z\ge c|\theta|^{9/8}-Cs$ with $d_z\ge s/4$ proves (5). The angular estimate follows by comparison to the positive real $\zeta(\rho)$ near zero and $\phi\le\pi$ elsewhere.

Write $B$ for the bracket in (4). Splitting at $|\theta|=s^{8/9}$ gives $(\phi/d_z)^4\le Cs^{-4/9}$ pointwise and $\le C|\theta|^{-1/2}$ away from zero. The squared log has integrable majorant $C(1+|\log|\theta||)^2$. Thus the angular mean of $B$ is bounded and $\sup B\le C(1+s^{-1/2})$. For $s\ge\beta^{-1/5}$ every required fixed $C_1$ has $2C_1 B/\beta\le1$ eventually. In the pure Wilson mean, halving each of the six orientations once costs $(2^{3V/2})^6$ by the one-orientation transfer comparison in §3 of `simultaneous_spatial_tilt.md`. Hölder therefore gives

$$
 \log\mathbb E_{\rm g} e^{C_1 B E}
 \le (2C_1 B/\beta)\log\mathbb E_{\rm g} e^{\beta E/2}
 \le 18 C_1(\log2)VB/\beta .
$$

## Four polynomials and Jensen's formula

Let $d$ be the additive mass degree and $b$ the number of vacuum factors. The leading terms use the cited magnetic and electric integrals $B(u),E(u)$ at separation $u$.

| Polynomial | $b$ | $6bV-d$ | Leading coefficient |
|---|---:|---:|---|
| $Z_N$ | 1 | $0$ | $Z_{\rm g}$ |
| $P$ | 2 | $2t$ | $-2B(t-1)E(t-1)$ |
| $\widehat\delta$ | 2 | $2t+1$ | $-4B(t)E(t-1)$ |
| $P'\widehat\delta-P\widehat\delta'$ | 4 | $4t+2$ | $8B(t-1)B(t)E(t-1)^2$ |

The last product carries multiplier $(12V-2t)-(12V-2t-1)=1$. Monicity of $p_{\rm f}$ makes the reversed $F_Q(0)$ equal to the displayed coefficient divided by $Z_{\rm g}^b$. Leading pressure (2) gives $\log|F_Q(0)|\ge-CN$ in every row.

At complex mass $D_W^{-1}=zG/4$. Deleting $k$ skew pairs costs at most $|P_m|(4d_z)^{-k}$ for $2k$ unit rows. Spatial averaging of the point probe is exact after integration by translation. Both profile factors $N^{-3/2}$ then give squared row bounds $96$ by the original clovers. The centered temporal difference has absolute weight one. The undivided rows are mass independent. An additive derivative inserts $-\lambda^T C\lambda/2$, one further pair with total absolute coefficient at most $CV$. Thus the first three rows cost respectively at most a constant times $1,d_z^{-2},d_z^{-2}$ besides the common Pfaffian and gauge bounds. The response costs at most $CVd_z^{-5}$ by the product rule over four independently integrated factors. No derivative of the normalizing free Pfaffian enters.

The reversal cost is at most $CN$ in log. The additional powers cost $C\log N$. Therefore $\log^+|F_Q(\zeta(\rho e^{i\theta}))|\le CN+CVB/\beta$. Jensen's formula for the composition gives exactly

$$
 \int_{-\pi}^{\pi}|\log|F_Q(\zeta(\rho e^{i\theta}))||\,\frac{d\theta}{2\pi}
 +\sum_{\substack{|w_j|<\rho\\\mathrm{zeros\ with\ multiplicity}}}\log\frac{\rho}{|w_j|}
 =2\int_{-\pi}^{\pi}\log^+|F_Q(\zeta(\rho e^{i\theta}))|\,\frac{d\theta}{2\pi}
 -\log|F_Q(0)|\le CV/\beta .
$$

Boundary zeros give integrable logarithms with zero Jensen weight by finite factorization near the closed disk. At the real radius,

$$
 \frac{4/\zeta(\rho)-4}{s}
 =\frac{5/4-(s/4)^{1/8}/4}{\zeta(\rho)}
 \longrightarrow 5/4 .
$$

The bounded angular derivative of $4/\zeta-4$ keeps $|m-s|\le s/2$ on $|\theta|\le c_0s$ for sufficiently small fixed $c_0,s_0$. The average negative log there costs at most $CV/(\beta s)$. Undoing the reversal costs $CN$ more, absorbed in that estimate. Finally $\beta s^5\ge1$ gives $V/(\beta s)\le Vs^4$.

## Executed checks and limits

```sh
base=36ce74a7a737778b05084f694b233a6ea264ac56
rev=eb2eca08d77fabf9535edcddf6f995d310f5ecef
sub=n1/research/november_majorana_transfer_20261201
jt=n1/research/joint65_20261211
git diff --check "$base" "$rev" || exit 1
for file in "$sub"/check_wilson_hopping_arc_dec13.py "$jt"/check_{wilson_ward_zero_count,wilson_leading_pressure,transported_resolvent,joint_two_sided_trace}_dec12.py
do
  git show "$rev:$file" | python3 -I -B - || exit 1
done
```

Whitespace passed. These immutable programs passed **42,688**, **11,824**, **43,397**, **124,318** and **6,282** checks respectively.

I independently reconstructed the full $972$-coordinate Wilson inverse on $3^4$ by a thermal Fourier inversion and a perturbation supported on 40 coordinates. Three noncommuting link assignments on one field gave nonzero linear and quadratic traces at three hopping samples. The matrix identity, color trace and determinant-ratio derivative passed **8,547** checks modulo $1009$. Fourier inversion and shifted Parseval on periods $3,4,6$ passed **187** checks. Synthetic polynomials in $4+m$ at the stated degrees passed **9,460** modular checks including 3,636 reversals. Modular samples used invertible denominators and test algebra alone.

Direct binary tetrahedral products gave **1,502** batched exact assertions on 6,769,656 translations at periods 9 and 12, including 615,816 negative seam factors. Rational complex points with $1-w$ an eighth power gave **5,000** contour checks. The small grids test identities. No interacting Ward integral was numerically evaluated.

The argument supplies no real endpoint sign, common-root exclusion, unweighted mass-disk count at the improved scale, or controlled physical residual. B08 and normalized C14/C18 control remain open.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 12 December 2026.
