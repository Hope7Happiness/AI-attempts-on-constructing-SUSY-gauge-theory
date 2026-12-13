# Technical review of the absolute overlap response on the full mass triangle

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18. Human operator Li Botao. Proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(5) and the simultaneous restriction. No blocking, major or minor error found.** The estimate is in physical mass pressure units.

| Revision | Commit | Tree |
|---|---|---|
| Input main | `a6bd444ca3bf59537b5a3920684ddb84b9fa277e` | `3ba6567e1fbddd1935c1c10b7db6078e862f370e` |
| Direct parent | `e36e6eeb243cf465b15ba72e7fa477e9c369a150` | `f8df05dcdabcd4f864d988f977ce17a4d808a23e` |
| [Reviewed proof](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/a4061cb311295fdb68380d68c00425e2ec8ebbda) | `a4061cb311295fdb68380d68c00425e2ec8ebbda` | `86dc85e3e60c0822b2592744149ce1c0bc4d161b` |

| File relative to `n1/research/overlap_adjoint_20261205` | Git blob |
|---|---|
| `overlap_full_triangle_dec13.md` | `375f272a7ec3f204a90e17d1b9d1e003fd9f6ebc` |
| `check_overlap_full_triangle_dec13.py` | `edf3377fe83df9bb1774d311a1da0a9b845a75d0` |
| `overlap_mark_covariance_dec13.md` | `3051cc570a56d7e46d332fb29ac1939ac7c57ec1` |
| `overlap_response_area_dec13.md` | `5a593b80b9fe02eac7a2d5f97d40ba3247a0db12` |
| `overlap_susceptibility_gain_dec13.md` | `593b04916c6f8c1c9209a09a82a5260fd583ff32` |
| `overlap_fixed_complement_dec13.md` | `1adbec367f964786ffc487a36fb5c5c07582f67e` |
| `overlap_separate_tail_dec13.md` | `64e00d9cb4c1fb57081b515068e503d7b33caff8` |
| `overlap_common_tail_dec13.md` | `18d50f00321de7be1eaa9802447a977cddd82b94` |
| `chiral_occupation_source_integral.md` | `dee919763e5ed617ab148b797c2ae71b0ec7711c` |
| `massive_vacuum_bulk.md` | `4edc8e693b09c4f71a071c1a8e5c1aa959319a42` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` |
| `terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` |

All supplier blobs match parent and proof. Common tail, separate tail and response area entered on this branch after input main. The direct diff adds only the proof and checker.

## Triangle boundaries

Retain the complete thermal adjoint half overlap, positive Majorana exponent, smooth collar, periodic links and space, antiperiodic time spin, $N=32b$, $b=3^j\ge3$, and $\beta/\log N$ in a compact positive interval. In the full mass polynomial $H_b(s,t)$ at terminal and complementary masses $x_b s,x_b t$, $x_b=2/(b+1)$, the powers $A,B$ have means $a,c$ and $A\le R=6\cdot32^4$. All charged and vacuum-null contributions remain. Since $H_b\ge Z_0=H_b(0,0)>0$, logarithmic derivatives in each argument extend with $c(s,0)=0$. Along the diagonal,

$$
 k(t)=a(t,t)+c(t,t)=t\frac d{dt}\log Z_{x_b t},\qquad
 \int_0^1 k(t)\frac{dt}{t}=\log(Z_{x_b}/Z_0)=L .
$$

On $\mathcal T=\{0<t\le s\le1\}$ use logarithmic measures on both axes. Integrate $t\partial_t c=\operatorname{Var}B$ at fixed $s$ and $s\partial_s a=\operatorname{Var}A$ at fixed $t$. For $0<T<1$,

$$
 \begin{aligned}
 \iint_{\mathcal T,\ t\ge T}\operatorname{Var}B
 &=\int_T^1[c(s,s)-c(s,T)]\,\frac{ds}{s}
 \le\log\frac{Z_{x_b}}{Z_{x_bT}},\\
 \iint_{\mathcal T,\ t\ge T}\operatorname{Var}A
 &=\int_T^1[a(1,t)-a(t,t)]\,\frac{dt}{t}
 \le R\log(1/T).
 \end{aligned}
$$

Nonnegative integration down to zero in the first line gives $\int_0^1c(s,s)\,ds/s=L-I(1)$, where $I(1)=\int_0^1a(s,s)\,ds/s$. The second line retains the cutoff because $a(1,0)$ can be positive.

## Variances and endpoint

At fixed links $U$ let $v$ sum all terminal–complementary line weights $\|\Pi'_{ij}\|_{\rm HS}^2/2$ of the tilted occupation projection. In mass-mark (6) each conditional variance equals $v$ plus four times a nonnegative internal sum. Thus $v^2\le\operatorname{Var}_U A\,\operatorname{Var}_U B$ before inserting chirality signs. Under the gauge tilt $H_U/H_b$, $W_++W_-=\mathbb E v$ and $G$ is the covariance of the conditional means $a_U,b_U$. The full covariance is $G+W_--W_+$. Cauchy–Schwarz on the gauge law and then on the two summands gives

$$
 \begin{aligned}
 |G|+W_++W_-
 &\le\sqrt{\operatorname{Var}_{\rm g}a_U\operatorname{Var}_{\rm g}b_U}
    +\sqrt{\mathbb E\operatorname{Var}_U A\,\mathbb E\operatorname{Var}_U B}\\
 &\le\sqrt{\operatorname{Var}A\,\operatorname{Var}B}.
 \end{aligned}
$$

Applying Cauchy–Schwarz on any measurable part with $t\ge T$ gives (4) with the smaller of the two complementary variance bounds.

Choose $\lambda=1/(4R)$ and $T=t_*=\min_s t_\lambda(s)$ at complementary mean $\lambda$. Fixed complement (5) gives $T\ge\lambda e^{-L}$, hence $\log(1/T)\le L+\log(4R)$. On $0<t\le T$, $0<s\le1$ the common-tail level count bounds the integrated absolute full covariance by $R\lambda/(1-\lambda)$. Separate tail (1)–(3) bounds $v$ by three times the conditional $B$ moment on odd $A$. Each of the $R/2$ odd powers costs at most $\pi\lambda/(1-\lambda)$ after integration. The triangle lies inside this rectangle for $t\le T$. Since $|G|\le|\operatorname{Cov}(A,B)|+\mathbb E v$, the endpoint costs at most

$$
 (1+3\pi)\frac{R\lambda}{1-\lambda}=\frac{(1+3\pi)R}{4R-1}.
$$

Adding the upper part gives (1) with no loss from the common edge of measure zero.

## Restrictions and scope

The selected logarithmic length for $k(t)\ge K>0$ is at most $L/K$. Each such $t$ costs at most $R$ in integrated terminal variance, proving (5) with $k$ at the smaller mass. Fixed complement (4) at $s=1$ and susceptibility gain (3) give eventually, with $r=2R$,

$$
 27N^2\le\frac{12N^4x_b^2}{1024}\le L\le C_r N^4\beta^{-221/220}.
$$

Thus $t\ge N^{-p}$ costs a fraction at most $\sqrt{Rp\log N/L}$ for fixed $p>0$. For $\alpha>0$ take $T=\exp[-\alpha^2 L/(16R)]$ and $K=16R/\alpha^2$. Both squared bounds are at most

$$
 R\log(1/T)L=(R/K)L^2=(\alpha L/4)^2.
$$

Removing both excluded regions from any subset of integral at least $\alpha L$ leaves at least $\alpha L/2$ on $t<T$ and $k(t)<K$. This does not control the signed terminal logarithm $I(1)-\iint_{\mathcal T}\operatorname{Cov}(A,B)$ by a cutoff-independent constant. The top ratio still includes $[(1+b^{-1})/2]^R$, and uniform physical source normalization remains open.

## Pinned replay

```sh
set -eo pipefail
rev=a4061cb311295fdb68380d68c00425e2ec8ebbda
base=a6bd444ca3bf59537b5a3920684ddb84b9fa277e
sub=n1/research/overlap_adjoint_20261205
git merge-base --is-ancestor "$base" "$rev"
git diff --check "$base" "$rev"
git diff --check "$rev^" "$rev"
git show "$rev:$sub/check_overlap_full_triangle_dec13.py" | python3 -I -B -
```

```text
Overlap full triangle: 1731 exact assertions
```

The replay covers 90 formal integration tests, 1,536 variance inequalities and 105 depth or threshold tests. Uniformity and the physical law enter the analytic argument.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
