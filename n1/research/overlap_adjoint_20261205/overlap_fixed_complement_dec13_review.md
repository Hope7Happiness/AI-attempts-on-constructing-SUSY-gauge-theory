# Technical review of the positive complementary mass criterion

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, C14 and C18. Human operator Li Botao. Proof and submitted diagnostics by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(6) and the separation of mass ratios.** At fixed resolution the criterion is equivalent to a uniform lower bound on the threshold. That lower bound remains open.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `2082233b05a2929de465b934b5455ffeccfe7989` | `016003abd122e1b2336b89ffd132aa17c27adba5` |
| Direct parent | `ad4b7007b53d8e0d8e1d9d841c979ed6dc24200c` | `e97151f3d4b882f4ac34d7f6d18f9e2b7054b985` |
| [Reviewed revision](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/ff3389f4d36da2b25c70f2e2769b2c53a4c66992) | `ff3389f4d36da2b25c70f2e2769b2c53a4c66992` | `4f35dbbf889f0b6746c5258ed77095e02286e809` |

| File relative to `n1/research/overlap_adjoint_20261205` | Git blob |
|---|---|
| `overlap_fixed_complement_dec13.md` | `1adbec367f964786ffc487a36fb5c5c07582f67e` |
| `check_overlap_fixed_complement_dec13.py` | `39ebdc9e3dba92f52f1595e0ab592aacd5347ffb` |
| `overlap_susceptibility_gain_dec13.md` | `593b04916c6f8c1c9209a09a82a5260fd583ff32` |
| `check_overlap_susceptibility_gain_dec13.py` | `d06bd77ed23abba03287b02f35f88612400bdc10` |
| `overlap_mark_covariance_dec13.md` | `3051cc570a56d7e46d332fb29ac1939ac7c57ec1` |
| `check_overlap_mark_covariance_dec13.py` | `90732ddbde57b0d44a96ad8a0296be4daf21dade` |
| `overlap_terminal_aliases_dec13.md` | `02b0d415729e337beb8797db8ba1a182a139bbda` |
| `check_overlap_terminal_aliases_dec13.py` | `63ff35b897fa934920602c7fa14f64d842e4d3bc` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` |
| `check_overlap_exterior_marks_dec13.py` | `7000b6846a04db2d527423ce609b627562325d34` |
| `massive_vacuum_bulk.md` | `4edc8e693b09c4f71a071c1a8e5c1aa959319a42` |
| `terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` |

## Complementary response

Retain the thermal half overlap $D$, the original gauge collar, $N=32b$, $b=3^j$, full complex dimension $n=12N^4$, transported terminal projection $P=Q_b^TQ_b$ of rank $r=12\cdot32^4$, and $x_b=2/(b+1)$. The terminal and complementary counts $A,B$ have nonnegative weights, $A\le R=r/2$ and even $A+B$. At fixed field $U$ the exterior formula gives the square of the undivided mass polynomial $H_U(s,t)$, for $W=x_b[sP+t(1-P)]$,

$$
 H_U(s,t)^2=\det Z,\qquad Z=D+(1-D)W.
$$

For $s,t>0$, coefficient positivity bounds $H_U$ below by the strictly positive homogeneous polynomial at $x_b\min(s,t)$. Write $K=Z^{-1}(1-D)$ and $L=W^{1/2}KW^{1/2}$. Since $D+D^\dagger=2DD^\dagger$,

$$
\begin{aligned}
 Z(K+K^\dagger)Z^\dagger
 &=D+D^\dagger-2DD^\dagger+2(1-D)W(1-D)^\dagger,\\
 \operatorname{Re}L&=LL^\dagger,\\
 2t\partial_t\log H_U
 &=m\operatorname{Tr}[(1-P)K]
 =\operatorname{Tr}[(1-P)\operatorname{Re}L],\qquad m=x_b t .
\end{aligned}
$$

The last trace uses cyclicity and reality of the log derivative. On $\ker P$ the Hermitian form equals that of $m\operatorname{Re}K$. The resolvent identity gives

$$
 K-[D+m(1-D)]^{-1}(1-D)
 =-x_b(s-t)K P[D+m(1-D)]^{-1}(1-D).
$$

The difference has rank at most $r$ and its Hermitian part rank at most $2r$. Intersecting the kernel of that part with $\ker P$ loses at most $3r$ dimensions. At homogeneous mass the Hermitian form on a squared singular value $0\le v\le1$ of $D$ is

$$
 \frac{m^2(1-v)}{v+m^2(1-v)}\ge m^2v(1-v),\qquad 0<m\le1.
$$

In the Wilson bulk proof the four directional traces contribute $4n/2$. The commutator bound $2\cdot12/60=2/5$, polar gap $1/\sqrt2$ and upper norm $7$ give

$$
 \frac1n\operatorname{Tr}D^\dagger D(1-D^\dagger D)
 \ge\frac1{16}\left(\frac{2\sqrt2-\sqrt2/5}{7}\right)^2
 =\frac{81}{9800}>\frac1{128}.
$$

Take the trace on the common subspace. Because $v(1-v)\le1/4$, its loss is at most $3r/4$ before multiplying by $m^2$. Positivity on the rest of $\ker P$ gives

$$
 t\partial_t H_U\ge\frac{m^2}2\left(\frac n{128}-\frac{3r}4\right)H_U
 \ge\frac{n x_b^2t^2}{512}H_U,\qquad n\ge192r .
$$

This undivided inequality extends to $s=0$. The gauge integral $H_b$ is at least the massless vacuum $Z_0>0$. Integrating its log derivative gives (4) and
$\log[H_b(s,t)/H_b(s,0)]\ge n x_b^2t^2/1024$. At $t=1$ the exponent is $48N^2 b^2/(b+1)^2$. No fixed-field vacuum division occurs.

## Calibration

The integrated law at $s=0$ has positive weights at $(A,B)=(0,0)$ and at $(0,k)$ for some $k>0$ by (4). Both persist for every $s\ge0$, $t>0$. The free thermal alias estimate at terminal degree two gives a strictly positive coefficient at identity links. Continuity and positive gauge weight in a neighborhood give $(2,0)$ positive integrated weight at $s>0$. Thus $\operatorname{Var}B>0$ for $s\ge0$, $t>0$, and at positive masses the covariance matrix is positive definite by noncollinearity.

The mean $\mathbb E_{s,t}B$ starts at zero and has log derivative $\operatorname{Var}B$ in $t$. Its value at $1/2$ is at least $nx_b^2/2048$, eventually greater than every allowed $0<\lambda\le1/(4R)$. This proves uniqueness in (1), continuity including $s=0$, and the upper bound in (5). For each integer $k\ge1$, $k t^{k-1}\le k/2^{k-1}\le1$ there. At $t=t_\lambda(s)$,

$$
 \lambda Z_0\le t\partial_t H_b(s,t)\le t H_b(1,1)=t Z_{x_b}.
$$

For $a(s)=\mathbb E_{s,t_\lambda(s)}A$, implicit differentiation gives

$$
 \frac{d\log t_\lambda}{d\log s}=-\frac{\operatorname{Cov}(A,B)}{\operatorname{Var}B},
 \qquad s a'(s)=\operatorname{Var}A-\frac{\operatorname{Cov}(A,B)^2}{\operatorname{Var}B}>0 .
$$

Both $\mathbb E AB$ and $\mathbb E A\,\mathbb E B$ lie in $[0,R\lambda]$. Since $B^2\ge B$, the absolute log slope is at most $R/(1-\lambda)$. The endpoint $a(0)=0$ follows from the terminal powers.

## Threshold and mass ratios

Take $\sigma=1$ when $a(1)\le1$ and otherwise solve $a(\sigma)=1$. At $s=\sigma$, $t=t_\lambda(\sigma)$, parity gives

$$
 2\left(1-\frac{Z_0}{H_b(\sigma,t)}\right)
 \le \mathbb E_{\sigma,t}(A+B)\le1+\lambda .
$$

Consequently $H_b(1,0)\le\sigma^{-R}H_b(\sigma,0)\le 2\sigma^{-R}Z_0/(1-\lambda)$. The conditional law given $B=0$ equals the full law at $(\sigma,0)$. The variation mass of the difference is $2\Pr(B>0)\le2\lambda$, including the gauge variable. For $\sigma<1$, splitting the expectation over these events gives

$$
 1\le\mathbb E_{\sigma,0}A+R\lambda,\qquad \mathbb E_{\sigma,0}A\ge3/4.
$$

If $\sigma^2<3/8$, the ratio of successive even powers weighted by their degrees is $(1+2/k)\sigma^2\le2\sigma^2<1$ for even $k\ge2$. Thus

$$
 \frac34 Z_0\le\frac34 H_b(\sigma,0)
 \le \sigma\partial_\sigma H_b(\sigma,0)
 \le2\sigma^2[H_b(1,0)-Z_0].
$$

If $\sigma^2\ge3/8$, $H_b(1,0)\ge Z_0$ suffices. The original top density $T_b$ obeys $\int T_b\,d\mu_\beta=s_b^R H_b(1,0)$ with $s_b=(1+b^{-1})/2$. Since $2^{-R}\le s_b^R\le1$ and $R$ is fixed, (2) and the terminal algebra criterion give exactly the claimed equivalence. Monotonicity identifies $a(s_*)\le1$ with $s_*\le\sigma$ on $0<s_*\le1$. This works for cutoff-dependent $\lambda$ throughout the stated range.

For $y=s/t$, every homogeneous weight acquires $y^A$. Normalizing after the gauge integral gives (3). At each fixed total count $A+B$, the conditional mean of $A$ has derivative equal to its conditional variance in $\log y$. For $y<1$ it can only decrease. For $y\ge1$ the new numerator is at most $y^R$ times the old mean and the normalizing expectation is at least one. Apply the homogeneous susceptibility bound with $\delta=32^4\beta^{-1/220}(\log\beta)^4$ and average under the tilted total counts. For $\sigma<1$,

$$
 1\le C\delta(1+\lambda)\max(1,y^R),\qquad y=\sigma/t_\lambda(\sigma).
$$

Since $\delta$ tends to zero, $y\ge[C\delta(1+\lambda)]^{-1/R}$ eventually. At $\sigma=1$, (5) gives $y\ge x_b\sqrt{n/(512\lambda)}$. Both cases force diverging ratios. Neither gives uniform sampling cost or a lower bound on $\sigma$ independent of $N$.

## Executed checks

```sh
set -eo pipefail
base=2082233b05a2929de465b934b5455ffeccfe7989
rev=ff3389f4d36da2b25c70f2e2769b2c53a4c66992
sub=n1/research/overlap_adjoint_20261205
git diff --check "$base" "$rev"
git diff --check "$rev^" "$rev"
git diff --name-status "$rev^" "$rev"
for f in "$sub"/check_overlap_{fixed_complement,susceptibility_gain,mark_covariance,terminal_aliases,exterior_marks}_dec13.py; do
 git show "$rev:$f" | python3 -I -B - || exit 1
done
```

Both whitespace checks passed. The direct parent differs only by the two new files. In command order the programs passed **11,273**, **22,007**, **36,639**, **196,123** and **41,034** assertions.

Independent exact calculations used `python3 -I -B -`.

* **787 checks** used seed $3051217$ on eight quaternionic lines with noncommuting integer quaternion blocks, ranks $2,4,6$ and complex kernel dimensions $4,0,4$. Enumerated minors gave the mass polynomial and its complementary derivative. Terminal cuts of $2,4,6$ lines and mass pairs $(1/4,1/4),(1/9,4/9),(1/25,1/49)$ checked both determinant orders, the trace derivative, the circle, rank bounds and the uniform spectral formula.
* **648 checks** used direct sums of two-dimensional blocks $D=\left(\begin{smallmatrix}1&u\\-u&1\end{smallmatrix}\right)^{-1}$ with $u=1/4,1,4$. Each of $r$ pairs crossed the terminal cut. The remaining coordinates were complementary, with zero or four exact zero modes. For $r=4,12\cdot32^4$ and $n/r=192,193,9^4$, the bulk trace and positive lower bound in (4) held at terminal masses $0,1/20,1$ and complementary masses $10^{-9},1/2,1$.
* **5,490 checks** used the test polynomial $\alpha+\eta s^2+(\beta+\gamma s^2)t^2$ with scalar coefficients in this fixture only. The exact solution had $t^2=\lambda(\alpha+\eta s^2)/[(2-\lambda)(\beta+\gamma s^2)]$. For target squared crossing $x$, choosing $\eta=\alpha[\beta+(1-\lambda)\gamma x]/[x(\gamma x+(1-\lambda)\beta)]$ gave $a(\sqrt x)=1$ on the extended positive axis. I used $\alpha=2$, $\beta=10^9$, $\gamma/\beta=0,1/16,1,2,10^8$, $\lambda=1/8,1/11,10^{-10}$ and $x=10^{-6},1/25,3/8,4/5,1,3$. The $60,15,15$ crossings below, at and above one tested the cap, both signs and zero covariance, (2), (3), the slope and Schur complement in (6), and conditioning at $B=0$.

These checks concern finite matrix and polynomial identities. The physical large-cutoff assertion uses the analytic estimates above.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 13 December 2026.
