# Analytic review of overlap pressure on prescribed terminal fibers

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18. Human operator Li Botao. Derivation and submitted diagnostics by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 12 December 2026, Los Angeles.

**Accepted (1) at the corrected revision**, with the thermal alias seed (1)–(2) under separate review and the cited pressure, transport and chiral detection estimates as inputs. The restriction to sufficiently large $N$ matters. At $b=1$ the prescribed products fix all fine links and a prescribed face can have zero collar weight. The correction below adds precisely this missing quantifier.

## Immutable scope

| Revision | Commit | Tree |
|---|---|---|
| [Input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/8df77dd2545b8dd2a37a0cc63685adc439a09f75) | `8df77dd2545b8dd2a37a0cc63685adc439a09f75` | `d17ebb8b1ee67f196be64c7defc8a65c53ab54e3` |
| Thermal alias seed | `b8eb8269b529f9445ee4e0bc3723876eb8249c1c` | `19e56478f54b746557c544d47faf6f035ea1e5a5` |
| First candidate | `4affbb760d8ea6aa170f3fa67c985a7febfce60c` | `03c9ec278ef7c44235e236ceb52a03f02775ca0b` |
| [Reviewed correction](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/ce1fc6223e7c006cee78a02c1a00d589ce9fa766) | `ce1fc6223e7c006cee78a02c1a00d589ce9fa766` | `433783e327ebb894fb9c76e11bc8ae8f8933ed6e` |

| File relative to `n1/research/overlap_adjoint_20261205` | Git blob |
|---|---|
| `overlap_prescribed_pressure_dec13.md` | `005ec3d17102bb872084e78e511a3a28a1c0748e` |
| `check_overlap_prescribed_pressure_dec13.py` | `a7f32b4725c5b5cbe02d026366a18c41c01e3eac` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `terminal_quadratic_response.md` | `9fc9350c7efc6f221c0be465f6d83882d2768f81` |
| `terminal_chiral_strength_and_index.md` | `fd1a1bf6106bc8a4d4a3db9e99b877132464ee90` |
| `overlap_terminal_aliases_dec13.md` | `43a56df71ff324e93c20dae78b5378c8e02d5621` |
| `prescribed_terminal_fibers.md` | `718d246e8b1b3efb296092be155404560c2f35f7` |
| `plaquette_low_mode_count.md` | `eabdc56e95619b72c8ac73711bea90fe9a2a365f` |
| `../joint65_20261211/overlap_saturation_dec12.md` | `18644d0a58b77a88735fb0717ff143724e6e7bf5` |
| `../joint65_20261211/overlap_physical_tails_dec12.md` | `92039632f5cde84b7544a7acff655c59e5091c05` |
| `../joint65_20261211/joint_pressure_integral_dec12.md` | `06912f0508a715ed4c2645317eab7a615b5f79be` |
| `../joint65_20261211/overlap_large_frames_dec12.md` | `2329ed4ed2b03197588092f2a03a57d37b38b7fb` |
| `../joint65_20261211/overlap_transverse_transport_dec12.md` | `c8fe8cd4573bc29961c4aade5e47efafc16ccd54` |
| `../joint65_20261211/long_strip_dec12.md` | `7411edf29001ac00b3cb33d19dc6acf319ec6ba5` |

## Domain and reference measure

Keep [`Safe.polar_square`, `Safe.polar_star`, `WilsonFrame.overlap` and `gw`](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63), blob `87963f7dd352d0ef4ef29b075298251b2d95ad86`. The adjoint face cap $1/60$ gives the kernel gap $H^2\ge1/2$. Use $D=(1+\mathrm{chir}\,\mathrm{polarity}(H))/2$, all $12V$ coordinates, the positive Berezin exponent, antiperiodic spin time and periodic gauge and spatial spin. Here $N=32b$, $b=3^i$, $V=N^4$, $\beta/\log N$ stays in the prescribed compact positive interval, $r=12\cdot32^4$ and $x_b=2/(b+1)$.

Write $Z_{\rm g}$ and $Z_0$ for the unrestricted gauge and physical massless integrals. For a listed density $B$ let $Z_B(W)$ denote its integral at the prescribed products $W$. For each of the $4\cdot32^4$ straight terminal edges, its last positive bond is the inverse of its ordered prefix times the prescribed fundamental link. The solved bonds are distinct and absent from all other prefixes. Haar invariance gives independent free coordinates at every $W$, even for central targets. The fiber integral includes the gauge weight without division by a fiber gauge partition. The common factor $e^\beta w(1)$ per face cancels from all ratios.

## Transfer to every prescribed fiber

In the common units the marked face weight is at most $w(U_f)/w(1)$ since $H_h$ uses only the terms $X_f=\beta(1-\operatorname{tr}_{\mathbf2}U_f/2)$ at or above threshold $h$ and has coefficient $1/16$. A single affected face with relative collar below $e^{-V^2}$ bounds the contribution to (2) for fixed $p\ge1$ by

$$
 \exp[-V^2+C_p V(1+\log\beta)]\le e^{-V^2/2}.
$$

Indeed the clipped product $C_0(u)$ at $u=\beta^{-1}$ is at most one, the free thermal count and joint pressure (1) give $Z_{\rm g}/Z_0\le e^{CV}$, and the per-link ball of radius $\beta^{-1}$ gives $Z_{\rm g}\ge e^{-CV(1+\log\beta)}$.

For the unnormalized collar, its bump $f=e^{-1/t}$ on $0<t\le1$ satisfies $|\partial f|\le C f|\log f|^2$ including the zero extension. The product $F=f(V')f(U^{-1}V')$ obeys the same inequality and $0\le F\le e^{-2}$. Since $(x\log^2x)''=2(1+\log x)/x$, Haar Jensen gives $|\partial w|\le Cw|\log w|^2$. Along a positive segment $1/|\log w|$ is therefore $C$-Lipschitz. Moving each solved bond within radius $\rho=N^{-20}$ moves a face by at most $4\rho$. For large $N$,

$$
 4C\rho(V^2+|\log w(1)|)<1/2.
$$

The reciprocal logarithm cannot reach zero on this segment. The log change per affected face is bounded by $C\rho V^4$. The gauge log cost is at most $C_r\rho(V^4+\beta)$ since the number of affected faces is bounded in $r$.

The gap and finite stencil give $\|\Delta D\|\le C\rho$ by the sign contour. The log of each clipped slot is $1/u$-Lipschitz, costing $CV\beta\rho$ in total. Also $H_h$ is bounded by the varied $H_{\max(0,h-1)}$ plus $C_r\beta\rho$. Each free coordinate tuple is retained in the ambient integration, so thickening introduces no multiplicity. Its conditional Haar volume is at least $(c\rho^3)^{4\cdot32^4}$. Cauchy–Schwarz now uses joint pressure (2) at $2p$ and rough faces (4) at the lowered threshold. With $s=\beta^{-221/220}$ the log cost is bounded by

$$
 C_{r,p}\big(1+\log N+Vs+V e^{-\max(0,h-1)/8}\big)
 \le C'_{r,p} V(s+e^{-h/8}).
$$

Joint pressure (7), (6), (1) give the ambient bound (3) since the shift $\beta^{-1/220}$ and the grid error $N^{-1/20}$ are multiplied by $V/\beta$. A violation with twice the constant on the fiber remains an ambient violation on the whole ball. Its fiber gauge mass is at most $Z_{\rm g}e^{-cV\beta^{-99/100}}$ after absorbing the ball cost. This step uses the two-sided ambient estimate, including its lower tail.

## Large boxes and the constrained ray

The centered seed is invertible, has index zero, and supplies a common lower bound $x_b^{2j}p_{2j}^{Q_b}/p_0\ge c_r$ for all $0\le j\le r/4$. Its only changes are on terminal lines. For $\nu=4k$, $0<|k|\le r/8$, use the prescribed smooth seed with $4|k|$ zero modes of the chosen chirality and the specified detection margin. Its plaquette bound and next gap $c_r/N$ turn the count $C_r(1+Vt^4)$ into $C'_r Vt^4$ for positive slots through $t$. The four-row case uses the prescribed two quaternionic lines. The lower event may depend on the sector and these rows.

For the largest ternary $q\le\lfloor\beta^{103/100}\rfloor$, eventually $q\mid b$ and $N/q$ is even. At most $4\cdot32^4(b/q+1)q^4$ vertices belong to the reserved boxes. Each solved bond crosses boxes and every line vertex has frame one. In ordinary boxes the good reflected bin costs at most $Cq^3(1+\log\beta)$ in negative log per box. The $1/\beta$ crossing balls and $N^{-4}$ reserved balls give (5) by deleting crossing weights and bounding each replaced open integral by one.

On free bonds use the source map $g_x S_e\exp(zX_e)g_y^{-1}$. Solving again at every $z$ keeps $W$ exact. Products and inverses on a solved prefix change by at most $\exp(4bN^{-4})-1$ on $|z|\le4$. The other changes are bounded by $C\beta^{-27/100}$ in the $g$ frame. Real faces stay in the positive collar and the index is constant. No internal energy cutoff is required here because the denominator along each ray will be the clipped product on that very ray.

For fixed $z\in I=[1-\beta^{-6},1]$, no ordinary interior contains a wrap or a modified line. Subtracting the input there leaves the middle displacement

$$
 (S_e-1)e^{zX_e}+e^{zX_e}-e^{X_e}.
$$

The two-field frame estimate gives Lipschitz constant $C_r q\beta^{1/5}(N^{-1}+\beta^{-6})<1/2$ for the displacement, and the same bound for the differential error in translated tangent bases. This proves injectivity and gives the log Jacobian cost after multiplication by $C V$. On reserved interiors and then crossings the remaining diagonal blocks are translated log dilations. For link angle $\alpha$ their Haar determinant lies in

$$
 z^3\le z\left(\frac{\sin(z\alpha)}{\sin\alpha}\right)^2\le z
$$

by concavity and monotonicity at small angle. At zero the determinant is $z^3$. Triangularity accounts for the dependence on ordinary interiors. The solved bonds are absent from this determinant.

Two reflected tangents match within $C/\beta$ at a single ordinary crossing. At double crossings all four links are crossing links. Away from wraps and reserved boxes the transformed face chord stays below $C_r/\beta$, giving log cost $C_r/\beta$ per face by the even smooth collar and the Wilson factor. Wrap and reserved faces cost at most $C_r(1+\beta)(N^3+Nq^3)$ in total. Dividing the other costs in (5)–(6) by $V$ gives bounds by constants times

$$
 \frac{1+\log\beta}{q},\quad
 \frac{q^3(1+\log N)}{N^3},\quad
 (1+\beta)(N^{-1}+\beta^{-6}),\quad
 \frac1{q\beta},\quad
 q\beta^{1/5}(N^{-1}+\beta^{-6}).
$$

The pure powers of $\beta$ here decay with exponents $103/100,5,203/100,477/100$, all strictly above $51/50$. Factors containing inverse powers of $N$ absorb any fixed power of $\beta$. This proves the stated cost uniformly in $W$.

## Complementary minors and removal of the cutoff

With $A(z)=\mathrm{chir}\,D(U'(z))$, inverse hops and ordinary transport transposes give the holomorphic continuation. The index indicator is used only on the real segment. Raise the moduli of $A(0)$ below $D_0=C_*\beta^{-27/100}$ as specified to form $B_*$. The gap and contour give $\|A(z)-A(0)\|\le D_0$ on the disk. Thus $Y_t=(A(z)-it-B_*)B_*^{-1}$ for $0\le t\le D_0$ satisfies

$$
 \|Y_t\|\le3,\qquad
 \|Y_t\|_4^4\le(3D_0)^4\operatorname{Tr}|B_*|^{-4}
 \le C_r\big(1+V D_0^4(1+\log\beta)\big).
$$

Each positive dyadic shell contributes at most $C_r V D_0^4$ and the kernel costs at most $C_r$.

For a centered coefficient of order $2j$, choosing $a$ source pairs leaves $x^a(1-x)^{r/2-a}$, so $a\le2j$. The complementary Pfaffian deletes $2a$ coordinates. Its squared modulus is at most

$$
 \|\wedge^{12V-2a}(1+Y_0)\|\,|\det B_*|\,D_0^{-2a}.
$$

The same deletion argument uses the selected chiral rows. In sector estimate (3), replacing the smallest $2a$ singular values of $1+Y_0$ by one changes the matrix by rank at most $2a$ and norm at most three. This changes the trace of $\mathcal T(Y)=-Y+Y^2/2-Y^3/3$ by at most $C a$ by telescoping, and costs at most $C(\|Y_0\|_4^4+a)$ in fourth power. The scalar fourth-order log bound applied after Schur triangularization therefore controls the exterior norm with this same trace subtraction, also for nonnormal $Y_0$.

The squared term count, transport growth on paths of at most $4b$ steps and lost clipped slots cost at most $C_r(1+\log V+bD_0+\log(1/D_0))$ in log. For $H=C_r V D_0^4(1+\log\beta)$ this gives

$$
 f(z)=\frac{B(z)^2}{|\det B_*|}\exp\operatorname{Tr}\mathcal T(Y_0),
 \qquad \log|f(z)|\le H,\qquad\log|f(0)|\ge-H .
$$

For the lower bound the positive seed slots cost at most $\int_0^{D_0}C_r V t^4\,dt/t$. Zero slots in the denominator help. Detection and the physical source power cost at most $C_r(1+\log N)$ and the seed trace costs at most $C_r(1+VD_0^4)$.

Jensen on radius four bounds the number of zeros through radius three by $2H/\log(4/3)$. Remove the zeros by Blaschke factors on a circle of radius between two and three avoiding boundary zeros. The remaining log is harmonic, at most $H$ and at least $-H$ at the center. Harnack bounds it below by $-5H$ on $I$. Each zero costs at most $C+6\log\beta$ in negative mean log, since the interval mean of $\log|z-z_0|$ is at least $\log(|I|/2)-1$. This gives $\mathbb E_I\log|f|\ge-C H(1+\log\beta)$.

At $t=\beta^{-2}$ the no-deletion determinant estimate uses $\mathcal T(Y_t)$. Returning to $\mathcal T(Y_0)$ costs at most $CVt/D_0$. For real $z$, each complex slot below $u$ costs at most $\log(u/t)$ in passing from $\sqrt{\sigma^2+t^2}$ to $\max(\sigma,u)$, and at most $C_r(1+V(u+D_0)^4)$ slots qualify. The product over all complex slots is $C_0(u)^2$. Consequently

$$
 2\log^+\frac{C_0(u)}{B(z)}
 \le H-\log|f(z)|+CVt/D_0+C_r(1+VD_0^4)\log\beta .
$$

The right side is nonnegative. The interval mean costs at most $C_r V\beta^{-27/25}(1+\log\beta)^2$ since $t/D_0=C_*^{-1}\beta^{-173/100}$. Summing the finite list of centered losses before Markov gives a common good half of the interval for each reference input. Integrate in both variables, applying injectivity at each fixed $z$. This gives (4) with gauge mass at least $Z_{\rm g}e^{-C_r V\beta^{-51/50}}$. For a complete sector top use the nonnegative two-chirality formula (2) and its factor $[(1+b^{-1})/2]^{r/2}\ge2^{-r/2}$.

## Vacuum units and remaining criteria

The exceptional mass in (3) is at most $Z_{\rm g}e^{-cV\beta^{-99/100}}$. Since $51/50>221/220>99/100$, intersection retains at least half the mass from (4), and $Z_B(W)\ge Z_0 e^{-C_r Vs}$.

For the upper bound count $\sigma_i$ once per skew pair, in increasing order. The real orthonormal output charge-pair expansion has at most $\binom{r/2}a\binom{r/2-a}{2j-a}$ contributions at order $a$ for the centered coefficient. Its unit-row maximal minor is bounded by $\prod_{i>a\ \mathrm{pairs}}\sigma_i$. For $d=2j$ the loss is $L_d=\sum_{\substack{i>d\\\mathrm{pairs}}}\log^+(u/\sigma_i)$. For any finite truncation $M$,

$$
 x_b^{2j} e^{\min(L_d,M)}\prod_{i>a\ \mathrm{pairs}}\sigma_i
 \le u^a\prod_{i>a\ \mathrm{pairs}}\max(u,\sigma_i)\le C_0(u).
$$

Here $x_b\le u$ eventually. This remains valid at every exact kernel. Use $d=2|k|$ for purely chiral terms, $b^{-2}\le x_b^2$ on the specified two lines at $|k|=1$, and $d=r/2$ for the complete top. The index indicators only decrease the upper bound. Apply (2) at $p=1$, then monotone convergence. Taking $h>2\beta$ removes the mark. For general $h$ division by the lower estimate gives

$$
 \left|\log\frac{Z_B(W)}{Z_0}\right|\le C_r Vs,\qquad
 \log\mathbb E_{B,W}\exp(H_h/16+L_d)\le C_r V(s+e^{-h/8}).
$$

The same rates hold under common probability averaging over $W$. Multiplying the first bound by $\beta/V$ adds at most $C_r\beta^{-1/220}$ to the joint pressure error at $a(0)$. The unrestricted centered densities and their index-zero restrictions are covered. For nonzero prescribed index the claims concern the specified chiral terms and the complete sector top.

Under `n1/milestones/ledger.json`, blob `f0cdf8ab520c34c9612c20eecc07db6262ac2d47`, C14 still requires physical-resolution source integrability and C18 requires common normalization through the scale induction. Since $Vs\to\infty$, the next missing estimate is a cutoff-uniform bound on the physical source ratios after vacuum extraction. No criterion or score changes here.

## Executed checks

```sh
base=8df77dd2545b8dd2a37a0cc63685adc439a09f75
rev=ce1fc6223e7c006cee78a02c1a00d589ce9fa766
sub=n1/research/overlap_adjoint_20261205
jt=n1/research/joint65_20261211
git diff --check "$base" "$rev" || exit 1
for f in "$sub"/check_overlap_{prescribed_pressure,terminal_aliases}_dec13.py "$jt"/check_{overlap_saturation,overlap_physical_tails,joint_pressure_integral,overlap_large_frames,overlap_transverse_transport,long_strip}_dec12.py
do
  git show "$rev:$f" | python3 -I -B - || exit 1
done
```

The whitespace check passed. In order the eight immutable programs passed **49,312**, **196,123**, **68,605**, **162,744**, **25,925**, **14,992**, **17,354** and **6,626** checks.

I also ran **2,293,847** independent exact checks via `python3 -I -B -`.

| Calculation | Checks |
|---|---:|
| Eight-dimensional Gaussian-integer skew pencils, signed clipping, cubic trace, imaginary shift, inertia and complementary Pfaffians | 42,330 |
| Four-dimensional periodic grid at reduced period $N=18$, $b=9$, $q=3$, including all 629,856 faces | 672,551 |
| Dyadic Jensen tests, reciprocal collar margins and rational Taylor enclosures for the Haar ball and log dilation | 1,494 |
| Two length-three words over the quaternion group of order eight with independent central displacements of the solved bonds | 1,577,472 |

The matrix fixtures included 120 nonnormal relative perturbations and 2,410 singular complementary minors. An initial binomial lower bound for the compensating exponential was too coarse. The positive degree-19 Taylor lower bound at one sixteenth of the argument, raised to power sixteen, certified all fixtures. The grid included 96 faces touching two solved bonds, 193,536 single crossings with matched tangents and 36,288 ordinary double crossings. These reduced models test algebra and geometry. I performed no interacting gauge simulation or Lean build.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 12 December 2026.
