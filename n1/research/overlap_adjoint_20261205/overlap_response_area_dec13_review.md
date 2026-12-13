# Technical review of the overlap response area

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18. Human operator Li Botao. Proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(5) and the occupation example. No blocking, major or minor error found.**

| Revision | Commit | Tree |
|---|---|---|
| Input main | `a6bd444ca3bf59537b5a3920684ddb84b9fa277e` | `3ba6567e1fbddd1935c1c10b7db6078e862f370e` |
| Direct parent | `3cfa5971fb239ea5f27bc53f66f826406a9606b0` | `157fc5c1b632fda97f2856df086c0af736f361ce` |
| [Reviewed proof](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/3e58f60413fa0bb9d327d8f6247976f3974c5aa8) | `3e58f60413fa0bb9d327d8f6247976f3974c5aa8` | `d31d47955e3aadf07f190a81a4dc088fe539bb2f` |

| File relative to `n1/research/overlap_adjoint_20261205` | Git blob |
|---|---|
| `overlap_response_area_dec13.md` | `5a593b80b9fe02eac7a2d5f97d40ba3247a0db12` |
| `check_overlap_response_area_dec13.py` | `1b72284052bc164d537bb12e0d760b2fe5fbd359` |
| `overlap_mark_covariance_dec13.md` | `3051cc570a56d7e46d332fb29ac1939ac7c57ec1` |
| `overlap_fixed_complement_dec13.md` | `1adbec367f964786ffc487a36fb5c5c07582f67e` |
| `chiral_occupation_source_integral.md` | `dee919763e5ed617ab148b797c2ae71b0ec7711c` |
| `overlap_terminal_aliases_dec13.md` | `02b0d415729e337beb8797db8ba1a182a139bbda` |
| `massive_vacuum_bulk.md` | `4edc8e693b09c4f71a071c1a8e5c1aa959319a42` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` |

All supplier blobs match main, parent and proof. The direct diff adds only the proof and checker.

## Injectivity and change of variables

Keep the thermal half overlap, positive Majorana exponent, smooth gauge collar, periodic links and space, antiperiodic time spin, $N=32b$, $b=3^j\ge3$ and $\beta/\log N$ in a fixed compact positive interval. At masses $x_b s,x_b t$ with $x_b=2/(b+1)$ on the transported terminal projection and its complement, $A,B$ count their powers in the full nonnegative polynomial $H_b$. All gauge sectors enter, $A\le6\cdot32^4$ and $A+B$ is even.

The vacuum $Z_0>0$ supplies $(0,0)$. Fixed complement (4) at $s=0$ supplies $(0,k)$ for some $k>0$ at large $N$. Terminal aliases (2) at identity links and continuity on the collar supply $(2,0)$. All three persist for $0<s,t<1$, so no nonconstant linear combination of the counts has zero variance.

With $x=\log s$, $y=\log t$, the gradient of $f=\log(H_b/Z_0)$ consists of the positive means $a,c$ of $A,B$. Its Hessian is their positive definite covariance matrix after gauge mixing. For $z=a/(a+c)$,

$$
 dz=\frac{c\,da-a\,dc}{(a+c)^2},\qquad
 \det\frac{\partial(f,z)}{\partial(x,y)}
 =a z_y-c z_x
 =-\frac{c^2 f_{xx}-2ac f_{xy}+a^2 f_{yy}}{(a+c)^2}
 =-\operatorname{Var}((1-z)A-zB)=-J<0 .
$$

At fixed $f$, the inequalities $H_b(s,0)<Z_0e^f<H_b(s,1)$ intersect an initial and a final interval in $s$. Each admissible $s$ determines a unique $t$. Along this level $dy/dx=-a/c$ and $dz/dx=J/c>0$. Thus the local inverse is globally single-valued on the image. Change of variables sends $J\,ds\,dt/(st)$ to $df\,dz$. For any measurable subset with $u<f<v$ the image lies in $(u,v)\times(0,1)$, proving (2) by exhaustion in logarithmic coordinates.

## Signs, separation and constants

For occupied quaternionic lines $i\ne j$, mass-mark (6) gives conditional covariance $-w_{ij}$ of the occupation indicators, where $w_{ij}=\|\Pi'_{ij}\|_{\rm HS}^2/2$ for the tilted occupation projection. Fixed total occupation gives the diagonal variance as the sum of incident weights. A mismatch has occupation coefficient $e_i=1$ on negative and $-1$ on positive chirality. Hence with $W_\pm$ the gauge-averaged cross sums for $e_i e_j=\pm1$, and $G$ the covariance of the two conditional means $a_U,b_U$ under the gauge tilt $H_U/H_b$,

$$
 C=\operatorname{Cov}(A,B)=G+W_--W_+ .
$$

The squared cross difference $((1-z)e_i+ze_j)^2$ is one for matching chirality and $(1-2z)^2$ otherwise. Other pairs contribute nonnegatively. For $h_-=\max(0,-h)$ and $h_+=\max(0,h)$, the gauge variance of $(1-z)a_U-zb_U$ is the variance with a plus sign minus $4z(1-z)G$, hence at least $4z(1-z)G_-$. Total variance gives

$$
 \begin{aligned}
 J&\ge W_++(1-2z)^2 W_-+4z(1-z)G_-,\\
 W_++G_--J&\le(1-2z)^2(G_--W_-)\le(1-2z)^2 C_- .
 \end{aligned}
$$

For $G<0$, $G_--W_-=-C-W_+$. For $G\ge0$ it is nonpositive. The excess $W_++G_--C_-=\min(W_++G_-,W_-+G_+)$ thus lies in $[0,J]$. Replacing $W_+$ by the mean conditional negative part reduces the excess and preserves nonnegativity by convexity. Absolute-value excess is twice negative-part excess. This gives (3)–(4).

For (5), $W_+\le J$. For $0<\epsilon<1$ the two other bounds follow by multiplying $v-u$ by the respective integrals

$$
 \int_{\substack{0<z<1\\|1-2z|\ge\epsilon}}
 \frac{dz}{(1-2z)^2}=\epsilon^{-1}-1,\qquad
 \int_{\substack{0<z<1\\|1-2z|<\epsilon}}
 \frac{dz}{4z(1-z)}\le\frac{\epsilon}{1-\epsilon^2}.
$$

The second interval has length $\epsilon$.

## Exceptional interval

The positive terminal and negative complementary lines with occupied direction $(1,\sqrt K)/\sqrt{1+K}$ have mismatch odds $K x_b^2 st=L st$. Thus $H_b/Z_0=1+Lst$, $z=1/2$ and the positive cross weight is $W_-=Lst/(1+Lst)^2$. For $L>2$ direct integration gives

$$
 \iint_{0<f<\log 2} W_-\,\frac{ds\,dt}{st}
 =\int_0^{1/L}\frac{L\,ds}{1+Ls}+\int_{1/L}^1\frac{ds}{2s}
 =\log 2+\tfrac12\log L .
$$

Complete with the two other reference chiralities. Mixing the pair law with deterministic flips of both reference statuses in the terminal or complementary group, using prior weights in the ratio $(1+K):(\eta/x_b^2):(\eta/x_b^2)$, adds $\eta(s^2+t^2)$ to $H_b/Z_0$. The support is noncollinear for $\eta>0$. The new $W_-$ equals the old value times $(1+Lst)/(1+Lst+\eta(s^2+t^2))$. As $\eta$ decreases to zero the strict pressure region and its positive integrand increase to the displayed limit. This proves the algebraic obstruction even with strict definiteness. It makes no claim of physical realization.

## Replay and scope

```sh
set -eo pipefail
rev=3e58f60413fa0bb9d327d8f6247976f3974c5aa8
base=a6bd444ca3bf59537b5a3920684ddb84b9fa277e
sub=n1/research/overlap_adjoint_20261205
git merge-base --is-ancestor "$base" "$rev"
git diff --check "$base" "$rev"
git diff --check "$rev^" "$rev"
git show "$rev:$sub/check_overlap_response_area_dec13.py" | python3 -I -B -
```

```text
Overlap response area: 2906 exact assertions
```

The 125 mixed fixtures, joint sign check and 56 exceptional-pair fixtures test finite identities. Global injectivity and the area integrals use the analytic argument above. The bound costs the pressure interval width. The terminal top in vacuum units and the physical all-depth source estimates remain open.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
