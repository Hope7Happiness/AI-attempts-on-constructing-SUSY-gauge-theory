# Technical review of parity and the positive overlap interval

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18. Human operator Li Botao. Proof and repository diagnostic by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(5), both calibrated choices, the closed real interval including zero and the full stated complex disk. No blocking, major or minor error found.** The rank loss in the lower bound and the dependence on the actual terminal calibration remain.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `9f54d94d48165dce1e401854e8ceed08beee650b` | `60c30c7f0dddc789e87081ede3ea2ce5d945e952` |
| Direct parent | `09efb4606cab7a28f3a515156fdd31ea9806aaa3` | `48227459f1463c1c6ec3b7ff1220cf04253d83d9` |
| [Reviewed revision](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/6b3aa264212f5a2131875eb85a876710edb2f711) | `6b3aa264212f5a2131875eb85a876710edb2f711` | `d722c41ddcd55e4c45762780c40fead79073ddc2` |

All five local proof pins and all 24 local Markdown pins in the five direct suppliers match the reviewed tree. I use the established untwisted index theorem and the full exterior-mark positivity theorem as physical inputs.

| File relative to `n1/research/overlap_adjoint_20261205` | Git blob |
|---|---|
| `overlap_positive_parity_dec13.md` | `f5797f932f97a270f5c3004fd7a3e1e85243bf88` |
| `check_overlap_positive_parity_dec13.py` | `36a1bfade3d545bb23242e068d8ced112f4f5d2d` |
| `overlap_all_width_pair_bounds_dec13.md` | `ed8b2fed9f908ecaa777d16fec991c3a02b2cdbd` |
| `check_overlap_all_width_pair_bounds_dec13.py` | `e058d5ba7a6859dc5ed5ff317a374e3e650bb69b` |
| `overlap_optimal_pair_cost_dec13.md` | `4a6d6eb7ee4bc7cf5b1702a0e86edee6ab995392` |
| `check_overlap_optimal_pair_cost_dec13.py` | `3286263b97f862d8093fcc504faa5c765448afb8` |
| `overlap_zero_centered_disk_dec13.md` | `b46233a76f1928e085a4d9e824a73237405caea2` |
| `check_overlap_zero_centered_disk_dec13.py` | `5cea7afab37f92bc9f7ec503fc2a90363af14961` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` |
| `check_overlap_exterior_marks_dec13.py` | `7000b6846a04db2d527423ce609b627562325d34` |
| `overlap_normalized_nodes_dec13.md` | `53c8a0de9897c0a3ce94cb7cc1e1df65f3c3a657` |
| `check_overlap_normalized_nodes_dec13.py` | `2e2437786816a8bcd63292083d4a6f51b5a6d16e` |
| `overlap_fixed_complement_dec13.md` | `1adbec367f964786ffc487a36fb5c5c07582f67e` |
| `check_overlap_fixed_complement_dec13.py` | `39ebdc9e3dba92f52f1595e0ab592aacd5347ffb` |
| `overlap_calibrated_sea_dec13.md` | `59bf085ff794429fb746a0aa82717348afa39556` |
| `check_overlap_calibrated_sea_dec13.py` | `f281ba3ac26f53a3416d8f29ad68d43cf175e1ee` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` |
| `overlap_mark_covariance_dec13.md` | `3051cc570a56d7e46d332fb29ac1939ac7c57ec1` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `../joint65_20261211/overlap_current_hierarchy_dec12_second.md` | `8cc959ebc71872fcc55fdd74da7bb434ae5a2b4a` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` |

## Physical law and choices in (1)

Keep the untwisted thermal adjoint half overlap $D$ at side $N=32b$, $b=3^j\ge3$, with periodic links and spatial spin, antiperiodic time spin and smooth gauge weight $d\mu_\beta$. With the original unitary skew charge $C$ and positive Majorana exponent, $D_z=D+z(1-D)$, $p_z=\operatorname{Pf}(CD_z)$ and $Z_z=\int p_z\,d\mu_\beta$. The quartet product gives $p_m>0$ at each field for $m>0$. Evenness uses the extra untwisted input. The index is divisible by four and the chiral nullities are even, hence $4\mid\dim\ker D$. The thermal vacuum has $Z_0>0$.

Let $d$ be the smallest observed ternary width, $Q_d$ its transported real coisometry, $P_d=Q_d^TQ_d$, $R=6(N/d)^4$ even, $x_d=2/(d+1)$ and $s_d=(1+d^{-1})/2$. The polynomial $H_{d,U}(s,t)$ at links $U$ uses masses $x_ds,x_dt$ on $P_d,1-P_d$. Write $H_d$ for its gauge integral. The exterior identity applies in the real site-color frame of $P_d$. Its coefficients are nonnegative. Since $H_{d,U}(y,y)=p_{x_d y}$ is even, each monomial has even total degree. The counts $A,B$ of $s,t$ thus satisfy $A\le R$, and odd $A$ forces $B>0$. Expectations include the gauge field with its polynomial tilt.

At the first pure mean one capped at one, $s=\sigma_0$, the mean of $A$ under $t=0$ is at most one, with equality for $s<1$. Indeed $d(\mathbb E_{s,0}A)/d\log s=\operatorname{Var}_{s,0} A$ and the mean starts at zero. Every positive pure degree is at least two, so $H_d(s,0)\le2Z_0$. Continuity gives a nonempty closed feasible set in $[0,s/2]$ containing a positive interval at zero for the constraint $(1-1/(4R))H_d(s,t)\le H_d(s,0)$. At its maximum,

$$
 H_d(s,t)\le\frac{2Z_0}{1-1/(4R)}\le\frac{16Z_0}7,\qquad
 s\,\partial_s H_d(s,0)=H_d(s,0)\ge\frac78H_d(s,t)\quad(s<1).
$$

This includes constant pure polynomials with $s=1$, and $d=1$ where $B=0$ identically and $t=s/2$.

At $d=b$ and $\beta/\log N$ in the fixed compact positive interval, optimal-pair (1)–(3) allow $s=\sigma$, $t=t_\lambda(\sigma)$ with $t/s\to0$ uniformly for $0<\lambda\le1/(4R)$. The total mean at most $1+\lambda$ gives $H_b(s,t)\le2Z_0/(1-\lambda)$. The complementary mean is $\lambda$, hence

$$
 1-\frac{H_b(s,0)}{H_b(s,t)}=\Pr(B>0)\le\lambda,\qquad
 \frac{s\,\partial_s H_b(s,0)}{H_b(s,t)}
 =\mathbb E(A\mathbf1_{B=0})\ge1-R\lambda\ge3/4\quad(s<1).
$$

The first inequality holds also at $s=1$. Both choices satisfy (1).

## Positive compression and multiplicities in (3)–(4)

For $0<m\le x_dt$ put $w=m/x_d\le t\le s/2$ and $B_m=Q_d(1-D)D_m^{-1}Q_d^T$. The overlap circle gives $D+D^\dagger=2D^\dagger D$. Expanding on both sides yields

$$
 D_m^\dagger(1-D)+(1-D)^\dagger D_m=2m(1-D)^\dagger(1-D),
$$

$$
 \operatorname{Re} B_m-mB_m^\dagger B_m
 =m Q_d[(1-D)D_m^{-1}]^\dagger(1-P_d)[(1-D)D_m^{-1}]Q_d^T\ge0 .
$$

On each right eigenvector, $\operatorname{Re}\xi\ge m|\xi|^2$ and $|1-m\xi|^2\le1-m^2|\xi|^2\le1$. For $J(y)=H_{d,U}(y,w)$ the two-mass determinant gives

$$
 \frac{J(y)^2}{p_m^2}=
 \frac{\det[D_m+(x_dy-m)(1-D)P_d]}{\det D_m}
 =\det[1+(x_dy-m)B_m].
$$

Distinct nonzero eigenvalues give distinct roots $w-1/(x_d\xi)$ with their algebraic multiplicities. The polynomial square forces each multiplicity even. The dimension $2R$ makes the remaining zero multiplicity even too. Reality gives conjugate multiplicities, preserved on halving. Taking one eigenvalue per pair and fixing the sign by $J(w)=p_m$ proves (4), including defective matrices. Since $s\ge w$ and all original coefficients are nonnegative, $J(s)\ge p_m>0$.

A real factor has $0\le m\xi\le1$. In a conjugate quadratic the linear term at $s$ satisfies

$$
 0\le2x_ds(\operatorname{Re}\xi-m|\xi|^2)
 \le2x_ds|\xi|\,|1-m\xi|
 \le |1-m\xi|^2+x_d^2s^2|\xi|^2 .
$$

Thus its probability is at most one half. Vanishing real constants are allowed.

## Parity selection and (5)

At fixed links the independent choices within the factors, weighted by their values at $s$, generate precisely the degree law of $J(s)$. This calculation does not alter the positive-mass gauge weight $p_m\,d\mu_\beta/Z_m$. Write $p_i$ for each factor's linear probability and $J_{\rm odd}(s)$ for the odd weight. Then

$$
 \frac{J(-s)}{J(s)}
 =\prod_{i\ {\rm factors}}(1-2p_i)
 =1-2\frac{J_{\rm odd}(s)}{J(s)} .
$$

A nonpositive product, including a tie, gives $J(s)-J_{\rm odd}(s)\le J_{\rm odd}(s)$, so all terms can be discarded. Otherwise precisely an even number $k$ of real factors have $p_i>1/2$. Prescribe those linear terms and forbid all other linear terms. The retained probability is $\prod_{i\ {\rm factors}}\max(p_i,1-p_i)\ge J(-s)/J(s)$ and every retained degree is even. The discarded even weight is bounded by $J(s)-J_{\rm odd}(s)-J(-s)=J_{\rm odd}(s)$. This holds also for $p_i=0,1$.

For even $h\ge k$ at most $(R-k)/2$ conjugate quadratics can supply $(h-k)/2$ quadratic terms. By adjoining the $k/2$ prescribed pairs, the number of choices is at most $\binom{R/2}{h/2}$. Each term uses exactly $h$ eigenvalues in the halved list. The unused constant factors have modulus at most one.

The charge transpose $D^TC=CD$ descends to $B_m^T C=CB_m$ on the width space. Thus $B_mC^{-1}$ is skew and $B_m$ has repeated singular values. Let $l_i$ list them in decreasing order once per pair, and order the halved eigenvalues $\xi_i$ by decreasing modulus. Triangularization and the singular value decomposition on the $2h$th exterior power give

$$
 \left(\prod_{i=1}^h|\xi_i|\right)^2
 \le\left\|\bigwedge^{2h} B_m\right\|
 =\left(\prod_{i=1}^h l_i\right)^2 .
$$

At width $d$ the ordered covariance including the noise is $-s_d[1+(1-m)x_d B_m]C^{-1}$. With $v=(1-m)x_d>0$,

$$
 (1+vB_m)^\dagger(1+vB_m)-v^2B_m^\dagger B_m
 =1+2v\operatorname{Re}B_m\ge1 .
$$

Min–max bounds each paired covariance amplitude below by $s_d v l_i$. Skew unitary congruence attains their leading product on $2h$ orthonormal complex rows. These rows belong to the full observed direct sum. The undivided word $F_m$ contains the factor $p_m$, so the retained weight of degree $h>0$ is at most

$$
 p_m\binom{R/2}{h/2}(x_ds)^h\prod_{i=1}^h l_i
 \le \binom{R/2}{h/2}
      \left(\frac{s}{s_d(1-m)}\right)^h\sup_{2h\ {\rm rows}}|F_m| .
$$

Neither step requires normality. The supremum is measurable by countable dense lists. The pointwise inequality after summing uses only the polynomial moments and row suprema.

## Integrated loss, singular limit and constants in (2)

For $s<1$ the even first moment of $J(s)$ includes all pure terminal terms. Its integral is at least $3H_d(s,t)/4$. Since $w\le t$ and odd $A$ implies $B>0$,

$$
 R\int J_{\rm odd}(s)\,d\mu_\beta
 \le R[H_d(s,t)-H_d(s,0)]\le H_d(s,t)/4 .
$$

This bounds the discarded even first moment since each degree is at most $R$. Let $M(z)\ge1$ be the least bound per pair on the integrated absolute row suprema divided by $|Z_z|$ over all nonempty even degrees. With $a=sM(m)/[s_d(1-m)]$ and $Z_m=H_d(w,w)\le H_d(s,t)$,

$$
 \frac{H_d(s,t)}2
 \le Z_m\sum_{\substack{2\le h\le R\\{\rm even\ counts}}}
              h\binom{R/2}{h/2}a^h
 = Z_m R a^2(1+a^2)^{R/2-1}.
$$

At zero take the limit first in the undivided pointwise moment inequality. Polynomial coefficients and suprema over the compact unit spheres are continuous. This includes fields with $p_0=0$ and nonzero saturated words. No limit of the eigenspaces or of the selection rule is required. Integration and $Z_0>0$ give the same inequality at zero.

If $\sqrt R\,a\le1/2$, the multiplier is at most $e^{1/8}/4\le1/[4(1-1/8)]=2/7<1/2$. Hence $M(m)>s_d(1-m)/(2\sqrt R\,s)$. At $s=1$ it follows from $M(m)\ge1$. Since $s_d\ge1/2$ and $m\le1/2$, the displayed lower estimate is at least $1/(8\sqrt R\,s)$.

For $|z|\le x_dt$ use evenness, the pure degree gap and $t/s\le1/2$ to obtain

$$
 |Z_z-Z_0|
 \le H_d(t,t)-Z_0
 \le (t/s)^2[H_d(s,0)-Z_0]+H_d(s,t)-H_d(s,0)
 \le\left(\frac9{28}+\frac27\right)Z_0 .
$$

Hence $|Z_z|\ge11Z_0/28$. The simultaneous-width estimate (3) includes every mixed contact. Its use of the nested coisometries bounds the squared norm of the stacked transport by $3/(2d)$ and the noise norm by $(2+\sqrt3)/2$. The signed shift has size $x_d(s-t)$, so $dx_d\ge1$ and $|1-z|\le3/2$ give the individual factor $\sqrt{16+81/(4s^2)}\le7/s$. Beyond the $R$ pairs the remaining contact factors are bounded by four. This estimate passes through singular masses by continuity. For each $h\ge1$ the normalized upper bound is therefore

$$
 \left(\frac7s\right)^h\frac{H_d(s,t)}{|Z_z|}
 \le
 \begin{cases}
 (16/s)^h,&z=m\in[0,x_dt],\\
 (448/(11s))^h\le(41/s)^h,& |z|\le x_dt .
 \end{cases}
$$

The real estimate uses $Z_m\ge Z_0$. The same nonvanishing denominator permits differentiation in the open disk.

## Exact checks

The target checker passed 53,978 rational assertions, comprising 31,015 factor-selection checks, 325 spectral checks and 22,638 budget checks. The selection grid exercises ties, negative parity, zero constants and prescribed linear terms. The triangular model tests nonnormal matrices, including repeated eigenvalues. The checker tests finite algebra and does not reconstruct the Wilson kernel or evaluate the gauge integral.

I independently used a two-site algebraic compression with charge doublets. Here $I_j$ is the $j$-dimensional identity. I used a real site matrix $L$, skew response $K$ and chirality $G$ before doubling,

$$
 L=\begin{pmatrix}\alpha&3\\1&0\end{pmatrix},\quad
 K=\begin{pmatrix}0&L\\-L^T&0\end{pmatrix},\quad
 G=\operatorname{diag}(1,1,-1,-1),\quad
 D=(1+K)^{-1}\otimes I_2,\quad
 C=G\otimes\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$

Compress to the first site of both chiralities, retaining each doublet. At physical masses $y,z$ the mass polynomial divided by its constant is

$$
 \det[1+K\operatorname{diag}(y,z,y,z)]
 =1+\alpha^2y^2+10yz+9y^2z^2 .
$$

I checked the circle, charge transpose, determinant square, compressed characteristic polynomial, (3), the covariance Pfaffian and singular-value comparison using exact rational and symbolic arithmetic. For $\alpha\in\{1/4,1/2,1,2,3,4,5,8\}$ and $m=2^{-j}$ with $j\in\{2,3,4,5,6,8,12\}$ all 56 compressions were nonnormal. The undoubled blocks had 50 conjugate pairs, three distinct real pairs and three defective repeated eigenvalues. At $\alpha=1$, $m=1/4$,

$$
 B_m=\frac1{441}\begin{pmatrix}676&256\\-256&164\end{pmatrix}\otimes I_2,
 \qquad (B_m-(20/21)I_4)^2=0,\qquad B_m\ne(20/21)I_4 .
$$

With $x_d=1/2$, $s_d=2/3$, $s=\min(1,2/\alpha)$ and $t=m/x_d$, 34 cases satisfied (1) at $R=2$ and $0<t\le s/2$, including 20 with $s<1$. All passed the real lower estimate by the saturated Pfaffian or the unit floor, the real upper estimate by the Frobenius norm and the vacuum budget. The example tests the finite algebra only.

Both `git diff --check` comparisons passed. Only the proof and checker were added relative to the direct parent. The seven supplier replays passed 20,342, 6,012, 22,867, 41,034, 16,531, 11,273 and 58,992 assertions in the order below.

```sh
set -eo pipefail
base=9f54d94d48165dce1e401854e8ceed08beee650b
rev=6b3aa264212f5a2131875eb85a876710edb2f711
sub=n1/research/overlap_adjoint_20261205
git merge-base --is-ancestor "$base" "$rev"
git diff --check "$base" "$rev"
git diff --check "$rev^" "$rev"
git diff --name-status "$rev^" "$rev"
for f in "$sub"/check_overlap_{positive_parity,all_width_pair_bounds,optimal_pair_cost,zero_centered_disk,exterior_marks,normalized_nodes,fixed_complement,calibrated_sea}_dec13.py; do
  git show "$rev:$f" | python3 -I -B - || exit 1
done
```

The comparison does not establish a cutoff-independent positive lower bound on the calibration, uniform absolute source control at arbitrary cutoffs or a continuum limit.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
