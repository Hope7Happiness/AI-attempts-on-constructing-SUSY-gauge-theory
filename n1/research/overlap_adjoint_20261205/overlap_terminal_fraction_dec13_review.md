# Technical review of terminal normalization at fixed fraction of the mean

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18. Human operator Li Botao. Proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(5), including the area endpoint at $\xi=1$. No blocking, major or minor error found.**

| Revision | Commit | Tree |
|---|---|---|
| Input main | `a6bd444ca3bf59537b5a3920684ddb84b9fa277e` | `3ba6567e1fbddd1935c1c10b7db6078e862f370e` |
| Direct parent | `9450ce5b36f7ccdda398363d238245e0f81ce8f4` | `9e44d2111b235c2ca104cd33d5d05d2757b9008c` |
| [Reviewed proof](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/9c692a1b04e3ec452ffa3d4b44303a2fa8c9804f) | `9c692a1b04e3ec452ffa3d4b44303a2fa8c9804f` | `ddcef8febd1532c60c20f21e843df443e222350a` |

| File relative to `n1/research/overlap_adjoint_20261205` | Git blob |
|---|---|
| `overlap_terminal_fraction_dec13.md` | `6fa79c97e4cce22eff893df0341a343f2f6e6ab7` |
| `check_overlap_terminal_fraction_dec13.py` | `2771a6fa2d3e1b4d2f031afec053aa7dce2abb96` |
| `overlap_response_area_dec13.md` | `5a593b80b9fe02eac7a2d5f97d40ba3247a0db12` |
| `terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` |
| `overlap_fixed_complement_dec13.md` | `1adbec367f964786ffc487a36fb5c5c07582f67e` |
| `overlap_susceptibility_gain_dec13.md` | `593b04916c6f8c1c9209a09a82a5260fd583ff32` |
| `overlap_mark_covariance_dec13.md` | `3051cc570a56d7e46d332fb29ac1939ac7c57ec1` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` |
| `massive_vacuum_bulk.md` | `4edc8e693b09c4f71a071c1a8e5c1aa959319a42` |
| `overlap_terminal_aliases_dec13.md` | `02b0d415729e337beb8797db8ba1a182a139bbda` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` |
| `overlap_translated_slices_dec13.md` | `657578a2cabe486a8636ac620ef87b9526c7b781` |

All suppliers match parent and proof. Response area entered on this branch after input main. The direct diff adds only the proof and checker.

## Positive level graph

Keep the complete thermal adjoint half overlap, positive Majorana exponent, smooth gauge collar, periodic links and space, antiperiodic time spin, $N=32b$, $b=3^j\ge3$ and $\beta/\log N$ in a compact positive interval. The transported projection $Q_b^TQ_b$ has rank $2R=12\cdot32^4$. In the full gauge-integrated polynomial $H_b(s,t)$ the terminal and complementary masses are $x_b s,x_b t$ with $x_b=2/(b+1)$. Their powers $A,B$ have even sum and $0\le A\le R$. At positive arguments the joint means $a,c$ follow from the homogeneous law at $x_b t$ by multiplying each weight by $(s/t)^A$ and normalizing after integration.

The vacuum $Z_0=H_b(0,0)>0$, fixed complement (4) at $s=0$ and terminal aliases (2) near identity links give support at $(0,0),(0,k),(2,0)$ for some $k>0$. Thus both means are positive and the covariance matrix is positive definite. Susceptibility gain (1) gives the bound on the diagonal by averaging over the total count,

$$
 a(s,s)\le C_r 32^4\beta^{-1/220}(\log\beta)^4(a+c)(s,s)
             <\tfrac12(a+c)(s,s)
$$

eventually, uniformly in $0<s\le1$, with $r=2R$. No exceptional probability is divided by a small mean.

For $z=a/(a+c)$ prescribe $z_*=1-\xi/R$, $0<\xi<1$, and put $D_*=(1-z_*)A-z_*B$. For $B=1$ parity gives $A\le R-1$ since $R$ is even. For $B\ge2$ use $A\le R\le(R-1)B$. Therefore

$$
 (1-\xi)B\le -D_*=B-\xi(A+B)/R\le z_*B \quad(B>0).
$$

At fixed $s>0$ the undivided mean $H_b\mathbb E D_*$ has positive constant term from $B=0,A\ge2$, all higher nonzero coefficients negative, and is negative at $t=s$ since $z(s,s)<1/2\le z_*$. Its unique zero $t(s)$ lies in $(0,s)$, has nonzero derivative in $t$ and varies smoothly for positive $s$. The cutoff threshold is independent of $\xi,s$.

## Derivatives and endpoint

Set $x=\log s$, $y=\log t$, $f=\log(H_b/Z_0)$. Along the graph $\mathbb E D_*=0$ and $J=\operatorname{Var}D_*=\mathbb E D_*^2>0$. Differentiating $\mathbb E D_*=(a+c)(z-z_*)$ at fixed $z_*$ gives

$$
 \begin{aligned}
 (a+c)z_x&=\mathbb E[AD_*],&
 (a+c)z_y&=\mathbb E[BD_*]<0,\\
 c z_x-a z_y&=J,&
 \frac{df}{dx}\bigg|_{z=z_*}
 &=a-c\frac{z_x}{z_y}=\frac{(a+c)J}{\mathbb E[-BD_*]} .
 \end{aligned}
$$

The slope $dy/dx=\mathbb E[AD_*]/\mathbb E[-BD_*]$ is the difference of the two $A$ means weighted by the positive and negative parts of $D_*$, divided by the negative side's weighted $B$ mean. The weights have equal mass, the two $A$ ranges are $[2,R]$ and $[0,R]$, and the denominator mean is at least one. This proves (4), including the lower bound $2-R$.

On $B>0$, squaring via (2) bounds $D_*^2$ between $(1-\xi)(-BD_*)$ and $z_*(-BD_*)$. On $B=0$, $D_*^2\le\xi D_*$. Balance bounds the latter contribution by $\xi\mathbb E[-BD_*]$. This gives the two bounds in (3) for $J/\mathbb E[-BD_*]$.

Write $p(s)=\Pr_{s,t(s)}(B=0)=H_b(s,0)/H_b(s,t(s))$. Balance also gives $(1-\xi)(1-p(s))\le\xi p(s)$, hence $p(s)\ge1-\xi$. Since $t(s)<s$, $f$ tends to zero at the lower end. Integrating the positive derivative gives

$$
 \mathcal I_\xi=f(1,t(1))=L_0-\log p(1),\qquad
 L_0=\log\frac{H_b(1,0)}{Z_0},\qquad
 0\le\mathcal I_\xi-L_0\le-\log(1-\xi).
$$

The terminal factor is $s_b^R e^{L_0}$ with $s_b=(1+b^{-1})/2$ by exterior (9) and the original contact. Since $2^{-R}\le s_b^R\le1$, fixed $\xi$ gives the claimed equivalence to boundedness of $\int_0^1(a+c)(s,t(s))\,ds/s$. Its pointwise bound $R/z_*$ alone cannot control the logarithmic length.

## Area and scope

On $\mathcal T=\{0<t\le s\le1\}$ the signed Jacobian for $(x,y)\mapsto(f,z)$ is $-J$. For every $0<v<\xi\le1$ the unique level $z=1-v/R$ sweeps exactly $0<f<\mathcal I_v$ up to its boundary. Thus the area counts every interior point once. With $|dz|=dv/R$,

$$
 \begin{aligned}
 0&\le\frac R\xi\iint_{\substack{\mathcal T\\z>1-\xi/R}}
 J\,\frac{ds\,dt}{st}-L_0
 =\frac1\xi\int_0^\xi(\mathcal I_v-L_0)\,dv\\
 &\le\frac1\xi\int_0^\xi-\log(1-v)\,dv
 =1+\frac{1-\xi}{\xi}\log(1-\xi)\le\xi .
 \end{aligned}
$$

The last inequality uses $\log(1-\xi)\le-\xi$ for $\xi<1$. The integral equals one at $\xi=1$ by the continuous limit, requiring no positive graph at $v=1$. These estimates control reconstruction error. Uniform boundedness of the test and the full normalized physical source hierarchy remain open.

## Pinned replay

```sh
set -eo pipefail
rev=9c692a1b04e3ec452ffa3d4b44303a2fa8c9804f
base=a6bd444ca3bf59537b5a3920684ddb84b9fa277e
sub=n1/research/overlap_adjoint_20261205
git merge-base --is-ancestor "$base" "$rev"
git diff --check "$base" "$rev"
git diff --check "$rev^" "$rev"
git show "$rev:$sub/check_overlap_terminal_fraction_dec13.py" | python3 -I -B -
```

```text
Overlap terminal fraction: 3573 exact assertions
```

There are 13 tests on each of 252 rational levels with rescaled coefficients and 297 arithmetic tests of the logarithm bounds. The physical diagonal estimate, positive graph and area integral require the analytic argument.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
