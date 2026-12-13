# Technical review of the two calibrated positive masses

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18. Human operator Li Botao. Separation proof and diagnostic by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(5), the extension to every terminal argument from the calibration point to one, and both normalized consequences. No blocking, major or minor error found.** The cutoff for (1) can be chosen independently of the positive complementary mean. Divergence of the mass ratio requires the qualification in the proof.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `9f54d94d48165dce1e401854e8ceed08beee650b` | `60c30c7f0dddc789e87081ede3ea2ce5d945e952` |
| Direct parent | `ab32645a43c118bf75f781230d66b7485e71951c` | `bb29d5a8b60af159b2140f7c0397a92cb5dc7aba` |
| [Reviewed revision](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/4afb3029fb9c8c3f4bfe1820a1e9de6b424df54b) | `4afb3029fb9c8c3f4bfe1820a1e9de6b424df54b` | `88871054ea71d88724974a46c1db9516acd38183` |

The four local proof pins and the 27 local pins in its four direct suppliers match the reviewed tree. The mass interval agrees with the [submission by Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7670626298), supplied copy `work/github_7670626298.txt`, 6,693 bytes, Git blob `e28efbcf21fbd63a88d540d62520281467680291`, SHA-256 `df504585329debdb9ab578d5711b7b15d3122ab4d746fb9c30592afcfddd102a`.

| File relative to `n1/research/overlap_adjoint_20261205` | Git blob |
|---|---|
| `overlap_calibration_separation_dec13.md` | `4a0d477e32d072bcaade2599d4abc579e0399a47` |
| `check_overlap_calibration_separation_dec13.py` | `84028c996832886586130363047f1d90c28858ec` |
| `overlap_optimal_pair_cost_dec13.md` | `4a6d6eb7ee4bc7cf5b1702a0e86edee6ab995392` |
| `check_overlap_optimal_pair_cost_dec13.py` | `3286263b97f862d8093fcc504faa5c765448afb8` |
| `overlap_calibrated_sea_dec13.md` | `59bf085ff794429fb746a0aa82717348afa39556` |
| `check_overlap_calibrated_sea_dec13.py` | `f281ba3ac26f53a3416d8f29ad68d43cf175e1ee` |
| `overlap_zero_centered_disk_dec13.md` | `b46233a76f1928e085a4d9e824a73237405caea2` |
| `check_overlap_zero_centered_disk_dec13.py` | `5cea7afab37f92bc9f7ec503fc2a90363af14961` |
| `overlap_fixed_complement_dec13.md` | `1adbec367f964786ffc487a36fb5c5c07582f67e` |
| `check_overlap_fixed_complement_dec13.py` | `39ebdc9e3dba92f52f1595e0ab592aacd5347ffb` |
| `massive_vacuum_bulk.md` | `4edc8e693b09c4f71a071c1a8e5c1aa959319a42` |

## Calibration and uniformity

Use the full thermal adjoint half overlap with periodic links and space, antiperiodic gluino time, smooth gauge collar and positive Majorana exponent. At side $N=32b$, $b=3^j\ge3$, let $\beta/\log N$ stay in the stated compact positive interval. The fixed terminal rank is $r=12\cdot32^4$, with $R=r/2$ even. In the original gauge integral $H_b(s,t)$ the arguments give masses $x_b s,x_b t$, $x_b=2/(b+1)$. Under its nonnegative normalized monomial weights the terminal degree $A$ lies in $[0,R]$, the complementary degree $B$ is nonnegative and $A+B$ is even. Write $Z_0=H_b(0,0)>0$.

At the homogeneous mass $m_0=x_bu$ the mean total degree equals one. The first positive degree is at least two. The bulk bound on the logarithmic mass derivative and the calibrated-sea estimate (4) give, with $\delta=32^4\beta^{-1/220}(\log\beta)^4\to0$ and $C_r\ge1$ independent of the cutoff,

$$
 Z_0\le H_b(u,u)\le2Z_0,\qquad
 1\ge\frac{3N^4m_0^2}{128},\qquad
 u\le\sqrt{\frac{128}{3}}\frac{b+1}{2N^2}\le\frac{64}{N},
 \qquad \mathbb E_{u,u}A\le C_r\delta .
$$

For $0<\lambda\le1/(4R)$ take $t_\lambda(s)$ at mean $B=\lambda$, and let $\sigma$ be the first argument in $[0,1]$ where the mean of $A$ reaches one, or one if it never does. Fixed-complement (4)–(6) give existence and monotonicity uniformly for large $N$. Since $\mathbb E_{u,u}B\ge1-C_r\delta>\lambda$, one has $t_\lambda(u)<u$. Coefficient positivity gives $\mathbb E_{u,t_\lambda(u)}A\le2C_r\delta<1$, hence $\sigma>u$. Evenness and the mean total at most $1+\lambda$ yield

$$
 H_b(\sigma,t_\lambda(\sigma))\le\frac{2Z_0}{1-\lambda}.
$$

If $t_\lambda(\sigma)\ge u$, monotonicity of the unnormalized first moment of $B$ gives $2\lambda/(1-\lambda)\ge1-C_r\delta$, impossible uniformly. At $\sigma<1$ the first moment of $A$ then gives $1\le2C_r\delta(\sigma/u)^R$. At $\sigma=1$ use $u\le64/N$. Thus $t_\lambda(\sigma)/\sigma<u/\sigma\to0$ uniformly, including a crossing exactly at one.

## Comparisons (2) and (3)

At the running complementary calibration put $a=\mathbb E A$ and $L=d\log t_\lambda/d\log s$. From $B^2\ge B$, $\operatorname{Var}B\ge\lambda(1-\lambda)>0$. Since $0\le\mathbb E(AB)\le R\lambda$,

$$
 -\frac{R-a}{1-\lambda}
 \le L=\frac{\lambda a-\mathbb E(AB)}{\operatorname{Var}B}
 \le\frac{a}{1-\lambda},\qquad
 -R\le\frac{d\log(t_\lambda/H_b)}{d\log s}
       =(1-\lambda)L-a\le0 .
$$

For $0<s_1\le s_2\le1$ let $t_i=t_\lambda(s_i)$, $y=s_2/s_1$, $v=t_2/t_1$ and $q=H_b(s_2,t_2)/H_b(s_1,t_1)$. Integration gives $qy^{-R}\le v\le q$. At $v\le1$ the weights $B/\lambda$ have mean one. On $B=1$, $A$ is odd, so $1\le A\le R-1$. On $B\ge2$, $v^B\le v^2$. Hence

$$
 q=\mathbb E_{s_1,t_1}\left[\frac{B}{\lambda}y^A v^B\right]
 \le\max(y^{R-1}v,y^Rv^2),\qquad
 v\ge\min(qy^{1-R},\sqrt{q y^{-R}}).
$$

For $v\ge1$, $\sqrt{q y^{-R}}\le\sqrt v\le v$. Equality at $s_1=s_2$ is included. No inverse variance remains in the comparison.

At $\sigma<1$ the probability of $A>0,B=0$ is at least $1/R-\lambda\ge3/(4R)$. These terms have degree at least two. For $s_1=\sigma$, $s_2=s$, their growth gives the first inequality below. At $\sigma=1$ the vacuum alone suffices.

$$
 H_b(s,0)\ge\frac{3Z_0}{4R}y^2,\qquad
 q\ge\frac{3(1-\lambda)}{8R}y^2,\qquad
 v\ge\frac{3(1-\lambda)}{8R}y^{3-R}.
$$

The last step uses $3-R\le1-R/2$ and $3(1-\lambda)/(8R)\in[3/(16R),1]$.

## Unequal means, (4), (5) and (1)

For $\sigma\le s\le1$ now use $y=s/u>1$, $v=t_\lambda(s)/u$ and $q=H_b(s,t_\lambda(s))/H_b(u,u)$. At $v\le1/2$ and integer $B\ge2$, the successive ratio $(B+1)v/B\le3/4$ gives $Bv^B\le2v^2$. Split into $A=0,B>0$, $B=1$, and $A>0,B\ge2$. In the first case $B$ is even. The other two events each have probability at most $\mathbb E_{u,u}A\le C_r\delta$. Consequently

$$
 \frac{3\lambda}{8R}(s/\sigma)^2\le
 \lambda q=\mathbb E_{u,u}(B y^A v^B)
 \le 2v^2+C_r\delta y^{R-1}v+2C_r\delta y^R v^2 .
$$

One summand is at least $\lambda(s/\sigma)^2/(8R)$. In order, the three coefficients in the resulting lower bounds on $v$ are $1/(4\sqrt R)$, $1/(8RC_r)$ and $1/(4\sqrt{RC_r})$. Including $v>1/2$ yields

$$
 v\ge\frac1{8RC_r}\min\left\{
 1,\sqrt\lambda\,s/\sigma,\frac{\lambda}{\delta}(s/\sigma)^2y^{1-R},
 \sqrt{\lambda/\delta}\,(s/\sigma)y^{-R/2}\right\}.
$$

The last entries have powers $3-R$ and $1-R/2$ in $s$. Their minima are the values at one, $A_*=\lambda u^{R-1}/(\delta\sigma^2)$ and $B_*=\sqrt{\lambda/\delta}\,u^{R/2}/\sigma$. Since $u<\sigma$,

$$
 \frac{A_*}{\sqrt\lambda}\le\frac{u^{R-3}}{\delta}\to0,
 \qquad
 \frac{A_*}{B_*}\le\frac{u^{R/2-2}}{\sqrt\delta}\to0 .
$$

Both powers of $u$ are positive for $R\ge6$, and $\beta/\log N$ in the fixed interval gives $N^{-\alpha}/\delta\to0$ for every fixed $\alpha>0$. Thus the minimum is at least $A_*$ eventually for all $\lambda$ at once. Also $A_*\le1$ and $m_0/2\le\min(x_b/R,1/4)$ eventually. Multiplication by $x_bu$ proves

$$
 \min\{m_0/2,x_b t_\lambda(s),x_b/R,1/4\}
 \ge\frac{\lambda x_bu^R}{8RC_r\delta\sigma^2}.
$$

At $s=1$ the left side is the submitted $M$. For fixed $\lambda>0$ the ratio $M/(x_bu^R)$ diverges since $\sigma\le1$. The restriction matters. For the admissible sequence $\lambda=u^{2R}$ at large $N$, fixed-complement (5) gives

$$
 \frac{M}{x_bu^R}\le\frac{t_\lambda(1)}{u^R}
 \le \frac{1}{x_b}\sqrt{\frac{512}{12N^4}}\longrightarrow0 .
$$

## Normalized endpoints

Keep the full gauge measure $d\mu_\beta$, terminal factor $s_b=(1+b^{-1})/2$, positive terminal top $T_b(0;U)$ at links $U$, vacuum integral $Z_z$ and ordered word $F_z$ with every contact. On $2h$ unit terminal rows fixed in mass, $0\le h\le R$, put $f_z=F_z/Z_z$ and retain the centered bound

$$
 B_h=\frac{4\,2^h}{3(1-\lambda)s_b^R}
          \frac{\int T_b(0;U)d\mu_\beta}{Z_0}.
$$

At $m=\rho x_bu^R$, $0<\rho\le1$, fixed $\lambda>0$, one has $m/M\le8RC_r\rho\delta\sigma^2/\lambda\le1/2$ eventually, uniformly in $\rho$. With the centered radius $d=\min(m_0/2,x_b t_\lambda(1))\ge M$, the geometric tail gives

$$
 \int\sup_{2h\ {\rm rows}}|f_m-f_0|\,d\mu_\beta
 \le\frac{m}{d-m}B_h\le\frac{2m}{M}B_h
 \le16RC_r\rho\delta\,\sigma^2 B_h/\lambda .
$$

Taking the smaller of this and calibrated-sea (2) gives the asserted $C_r\rho\delta\min(1,\sigma^2B_h/\lambda)$ with an enlarged constant. The supremum stays inside the integral. Empty and saturated degrees are included.

For all admissible $\lambda$, (1) at $s=\sigma$ gives a common disk

$$
 |z|\le\frac{\lambda x_bu^R}{16RC_r\delta\sigma^2}
 \le\frac{x_b t_\lambda(\sigma)}2<\frac{m_0}2 .
$$

There $|Z_z-Z_0|\le(Z_{m_0}-Z_0)/4\le Z_0/4$. Since $t_\lambda(\sigma)\le\sigma/2$ eventually, the centered word bound (1) and the calibrated partition estimate give for $1\le h\le R$

$$
 \int\sup_{2h\ {\rm rows}} |f_z|\,d\mu_\beta
 \le\frac{8}{3(1-\lambda)}(2/\sigma)^h\le(8/\sigma)^h .
$$

This uses the same disk for all degrees at each calibration. It supplies neither a cutoff-independent positive lower bound for $\sigma$ nor a uniform bound for the top ratio. No positive limiting physical mass or continuum conclusion follows.

## Exact checks

The target checker passed 16,152 rational assertions. The slope, equal-mean, unequal-mean and scale routines account for 6,300, 2,304, 2,268 and 5,280 respectively. Its scale grid has $\sigma<1$. The unequal-mean test checks the algebra of the first moment without imposing the physical calibration on every example.

I independently tested the endpoint using the auxiliary polynomial $1+Cs^2+Dt^2$ with positive coefficients $C,D$, $D=u^{-2}-C$. Direct substitution gives

$$
 \mathbb E_{u,u}(A+B)=1,\quad \mathbb E_{u,u}A=Cu^2,\quad
 t_\lambda(s)^2=\frac{\lambda(1+Cs^2)}{(2-\lambda)D},
 \quad \sigma^2=\min\left(1,\frac1{C(1-\lambda)}\right).
$$

For the equal-mean comparisons alone I also replaced $Dt^2$ by $Ds^{R-1}t$ and $Ds^Rt^2$ separately. The calibrated ratios obey respectively $v=qy^{1-R}$ and $v^2=qy^{-R}$. These test the two parity branches at positive arguments. The extra examples need no calibration at $s=0$.

The rational grid used $R\in\{6,8,12,32\}$, $u\in\{2^{-8},2^{-16},2^{-32}\}$, $\lambda\in\{1/(4R),1/(32R),2^{-200},u^{2R+2}\}$, $C\in\{1/4,1,1/(1-\lambda),4,64\}$ and $s^2\in\{\sigma^2,(1+\sigma^2)/2,1\}$. All 2,160 curve evaluations passed (including repeated endpoints). For the first polynomial, $\delta\in\{1/4,1/16,1/256\}$ gives 2,160 scale evaluations. All passed with $C_r=1$ in the terminal-share estimate and the displayed lower bound. These are algebraic tests of the inequalities. The physical inputs remain the pinned supplier results.

Both `git diff --check` comparisons passed. The direct parent differs only by the proof and its checker. The four supplier checkers passed 6,012, 58,992, 22,867 and 11,273 exact assertions in the order below.

```sh
set -eo pipefail
base=9f54d94d48165dce1e401854e8ceed08beee650b
rev=4afb3029fb9c8c3f4bfe1820a1e9de6b424df54b
sub=n1/research/overlap_adjoint_20261205
git merge-base --is-ancestor "$base" "$rev"
git diff --check "$base" "$rev"
git diff --check "$rev^" "$rev"
git diff --name-status "$rev^" "$rev"
for f in "$sub"/check_overlap_{calibration_separation,optimal_pair_cost,calibrated_sea,zero_centered_disk,fixed_complement}_dec13.py; do
  git show "$rev:$f" | python3 -I -B - || exit 1
done
```

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
