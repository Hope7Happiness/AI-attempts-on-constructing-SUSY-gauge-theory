# Technical review of the common complementary disk and absolute endpoint response

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18. Human operator Li Botao. [Original calculation](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7672262325) by Li Botao and ChatGPT GPT-6.2. Strengthened proof and repository checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(4) and the original comment within their stated scope. No blocking, major or minor error found.** Counting level preimages gives the factor $R$ in (2). Counting monotone intervals alone gives at most $2R-1$ and implies the submitted $2R$ bound. The radius is strictly positive at each sufficiently large cutoff and may shrink with it.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Original comment input | `9f54d94d48165dce1e401854e8ceed08beee650b` | `60c30c7f0dddc789e87081ede3ea2ce5d945e952` |
| Input main and sole direct parent | `a6bd444ca3bf59537b5a3920684ddb84b9fa277e` | `3ba6567e1fbddd1935c1c10b7db6078e862f370e` |
| [Reviewed proof commit](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/3e2b8098b50c6170ff22acb8c5b6553bbb071e8c) | `3e2b8098b50c6170ff22acb8c5b6553bbb071e8c` | `f20c54ca6809b3e712438834eab4b4c566d0d7ff` |

The direct diff adds only the proof and checker. The four linked supplier blobs match the live calculation, its input tree, the proof parent and the reviewed revision.

| File relative to `n1/research/overlap_adjoint_20261205` | Git blob |
|---|---|
| `overlap_common_tail_dec13.md` | `18d50f00321de7be1eaa9802447a977cddd82b94` |
| `check_overlap_common_tail_dec13.py` | `4e258f1c497010294616eb0b871bde690ec9cae8` |
| `overlap_mark_covariance_dec13.md` | `3051cc570a56d7e46d332fb29ac1939ac7c57ec1` |
| `terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` |
| `overlap_fixed_complement_dec13.md` | `1adbec367f964786ffc487a36fb5c5c07582f67e` |
| `overlap_susceptibility_gain_dec13.md` | `593b04916c6f8c1c9209a09a82a5260fd583ff32` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` |
| `massive_vacuum_bulk.md` | `4edc8e693b09c4f71a071c1a8e5c1aa959319a42` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `../joint65_20261211/overlap_current_hierarchy_dec12_second.md` | `8cc959ebc71872fcc55fdd74da7bb434ae5a2b4a` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` |
| `terminal_quadratic_response.md` | `9fc9350c7efc6f221c0be465f6d83882d2768f81` |
| `fixed_resolution_saturation.md` | `cc8b2e0e26c2a30a0c4daee11a8abca7ce5aaf52` |
| `physical_source_pfaffian_bound.md` | `91ce58e5271a3e42ddd12c4bb90feb6fa5d71b10` |

## Original measure and common calibration

I checked [`Safe.polar_square`, `Safe.polar_star`, `WilsonFrame.overlap` and `gw`, lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63) at donor blob `87963f7dd352d0ef4ef29b075298251b2d95ad86`. On the smooth gauge collar the Hermitian Wilson kernel $H$ has $H^2\ge1/2$. Its polarity is a self-adjoint involution. Thus the complete thermal operator $D=(1+\mathrm{chir}\,\mathrm{polarity}(H))/2$ has $2D-1$ unitary and $D+D^\dagger=2D^\dagger D$. With charge matrix $C=-\mathrm{spinJ}\,\mathrm{chir}$ the exponent is $+\lambda^T C D\lambda/2$ in the original Majorana variable. The even time extent gives $\operatorname{Pf}(C)=1$. At identity links the antiperiodic time momenta have nonzero sine, hence the massless Pfaffian is positive on an open neighborhood. Pointwise nonnegativity elsewhere and the full positive gauge weight give $Z_0>0$.

Use $N=32b$, $b=3^j\ge3$, $V=N^4$, $\beta/\log N$ in a fixed compact positive interval, periodic gauge links and spatial spin, and the same antiperiodic time spin. The full transported rows $Q_b$ have rank $r=12\cdot32^4$. Let $P=Q_b^TQ_b$, $R=r/2=6{,}291{,}456$, $x_b=2/(b+1)$ and $s_b=(1+b^{-1})/2$. For terminal and complementary mass arguments $s,t$ the original undivided doubled-field insertion is $H_U(s,t)=p(x_b[sP+t(1-P)])$ at links $U$. Its integral with $d\mu_\beta$ is $H_b(s,t)$.

In the exterior mass formula the orthogonal rotation on site and color is repeated on all four spins, so the orientation is unchanged. Each four-spin block supplies at most two powers. Nonnegative coefficients follow by the reciprocal Pfaffian expansion at positive auxiliary mass, using accretivity on each remaining charge-pair compression and then taking that mass to zero coefficientwise. The untwisted index input and even chiral nullities imply $4\mid\dim\ker D$. Homogeneous mass parity therefore removes odd total degrees by nonnegativity. Thus for each monomial label $\alpha$ with coefficient $p_\alpha(U)$ and terminal and complementary powers $A,B$,

$$
 H_b(s,t)=\int\sum_{\alpha\ {\rm monomials}}
     p_\alpha(U)x_b^{A+B}s^A t^B\,d\mu_\beta,\qquad
 0\le A\le R,\quad B\ge0,\quad A+B\ {\rm even}.
$$

The tail proof only needs integrality, positivity and the degree bound on $A$. It uses every monomial, including terms at links with $p(0)=0$. No fixed-field division at zero mass is made. For the original contact $c_b=(1-b^{-1})/2$, $s_b(1-x_b)=c_b$ and $x_b/(1-x_b)=(bc_b)^{-1}$. Exterior formula (9) therefore gives the precise terminal top integrand

$$
 s_b^R H_U(1,0)
  =c_b^R\operatorname{Pf}\!\left(C[D+(bc_b)^{-1}P]\right)=T_b(U),
 \qquad H_b(0,0)=Z_0 .
$$

For $n=12V$ and complementary mass $m=x_b t$, fixed complement (4) uses a rank loss at most $3r$ in the common compression. The bulk trace lower bound is $n/128$ for $D^\dagger D(1-D^\dagger D)$, whose norm is at most $1/4$. Consequently for $n\ge192r$,

$$
 \mathbb E_{s,t}B\ge\frac{m^2}{2}\left(\frac n{128}-\frac{3r}{4}\right)
          \ge\frac{n x_b^2 t^2}{512}.
$$

This extends to $s=0$ after gauge integration by polynomial continuity. The integrated law has $B=0$ of positive probability and $B>0$ of positive probability at $t>0$. Hence $t\partial_t\mathbb E_{s,t}B=\operatorname{Var}_{s,t}B>0$. The mean starts at zero and at one exceeds one eventually, uniformly in $s$. Hereafter $\lambda$ denotes the calibration number $0<\lambda\le1/(4R)$, possibly cutoff-dependent. Strict monotonicity and continuity give a unique continuous $t_\lambda(s)\in(0,1)$ of mean $\lambda$. Compactness gives the positive minimum $t_*$. In fact

$$
 0<t_*\le\frac{\sqrt{512\lambda/n}}{x_b}
        =\frac{b+1}{2b^2}\sqrt{\frac{512\lambda}{r}} .
$$

This upper bound tends to zero even for fixed allowed $\lambda$.

## Moment and level count in (1)–(2)

Expectations use the full joint law of gauge fields and monomials. For $0\le s\le1$, monotonicity gives $\mathbb E_{s,t_*}B\le\lambda$. Since $B$ is nonnegative and integer,

$$
 \frac{H_b(s,0)}{H_b(s,t_*)}
    =\Pr_{s,t_*}(B=0)\ge1-\mathbb E_{s,t_*}B\ge1-\lambda .
$$

For $0\le t\le t_*$ each term in the first moment with $B>0$ has $t^B\le(t/t_*)t_*^B$. Put $\delta=\lambda/(1-\lambda)$ as in the reviewed proof. Then

$$
 0\le t\partial_t H_b(s,t)\le
 \frac{t}{t_*}H_b(s,t_*)\mathbb E_{s,t_*}B
 \le\delta\,\frac{t}{t_*}H_b(s,0).
$$

Divide by $H_b(s,t)\ge H_b(s,0)\ge Z_0$ to get (1).

At fixed $t>0$ the mean $f(s)=t\partial_t H_b(s,t)/H_b(s,t)$ has a positive denominator on the closed interval. The covariance identity after gauge integration is

$$
 s f'(s)=st\,\frac{H_b\,\partial_s\partial_t H_b
             -(\partial_s H_b)(\partial_t H_b)}{H_b^2}
   =\mathbb E_{s,t}(AB)-\mathbb E_{s,t}A\,\mathbb E_{s,t}B .
$$

Both polynomials in the quotient have degree at most $R$ in $s$. The degree $2R-1$ coefficient of the derivative numerator vanishes because differentiating either leading term gives the same factor $R$. Equal lower degrees cancel in the same way. If the derivative numerator is zero identically, $f$ is constant and (2) has zero inner integral at this $t$. Otherwise there are at most $2R-2$ distinct critical points. The issue calculation bounds the resulting variation by $(2R-1)(\max f-\min f)$, sufficient for its $2R$ bound.

For the sharper estimate, each open interval between consecutive critical points and endpoints maps monotonically onto its open image. Its integral of $|f'|$ equals that image length. Summing lengths counts every regular value once for each preimage except at finitely many boundary values. At each such regular level $y$ the polynomial

$$
 t\partial_t H_b(s,t)-y H_b(s,t)
$$

has degree at most $R$ and cannot vanish identically because $f$ is nonconstant. Repeated roots can only reduce the number of distinct preimages. Thus

$$
 \begin{aligned}
 \int_0^1|\operatorname{Cov}_{s,t}(A,B)|\,\frac{ds}{s}
 &=\int_0^1 |f'(s)|\,ds
 =\int_{\min f}^{\max f}\#\{s\in(0,1):f(s)=y\}\,dy\\
 &\le R(\max f-\min f)
 \le R\delta\,\frac{t}{t_*}\qquad (0<t\le t_*).
 \end{aligned}
$$

The derivative is regular at $s=0$. The final estimate is integrable against $dt/t$ at zero. For $0\le T\le t_*$ the rectangle therefore costs at most $R\delta T/t_*$ as claimed. At the full common calibration $R\delta\le R/(4R-1)$. These bounds allow $\lambda$ to decrease with the cutoff. For $t>t_*$ the same counting step still applies with the actual oscillation. The linear estimate (1) has only been used on its stated interval.

## Boundary normalization and complex spectators in (3)–(4)

Integrating (1) gives

$$
 0\le \log\frac{H_b(s,T)}{H_b(s,0)}
   =\int_0^T\mathbb E_{s,t}B\,\frac{dt}{t}
   \le\delta\,\frac{T}{t_*}.
$$

The difference at $s=1$ and $s=0$ is the expression inside the absolute value in (3). Both errors lie in the same interval of length $\delta T/t_*$. This proves the stated constant without an extra factor two or $R$.

For complex $|z|\le t_*$ and any fixed measurable spectator of modulus at most one, let $J(s,z)$ be the same monomial integral with that spectator inserted. By the triangle inequality only powers $B>0$ contribute to either difference. Thus

$$
 \begin{aligned}
 \max\{|H_b(s,z)-H_b(s,0)|,|J(s,z)-J(s,0)|\}
 &\le\frac{|z|}{t_*}\big(H_b(s,t_*)-H_b(s,0)\big)\\
 &\le\delta\,\frac{|z|}{t_*} H_b(s,0),\\
 |H_b(s,z)|&\ge(1-\delta)H_b(s,0)>0 .
 \end{aligned}
$$

Since $|J(s,0)|\le H_b(s,0)$, subtracting the fractions gives

$$
 \left|\frac{J(s,z)}{H_b(s,z)}-\frac{J(s,0)}{H_b(s,0)}\right|
 \le\frac{2\delta}{1-\delta}\frac{|z|}{t_*}
 =\frac{2\lambda}{1-2\lambda}\frac{|z|}{t_*}.
$$

For fixed cutoff the quotient is holomorphic on a neighborhood of the closed disk. Cauchy's estimate on the circle for this difference gives (4) at every order $k\ge1$, including the $k!$ and $t_*^k$. The boundary laws at $s=0,1$ and $t=0$ have the physical vacuum and terminal-top gauge marginals, respectively. The estimate compares each normalized law to its own endpoint.

## Two distinct replays

For the proof checker I used the repository root and the exact submitted tree.

```sh
set -eo pipefail
rev=3e2b8098b50c6170ff22acb8c5b6553bbb071e8c
base=a6bd444ca3bf59537b5a3920684ddb84b9fa277e
sub=n1/research/overlap_adjoint_20261205
git merge-base --is-ancestor "$base" "$rev"
test "$(git rev-parse "$rev^")" = "$base"
git diff --check "$base" "$rev"
git show "$rev:$sub/check_overlap_common_tail_dec13.py" | python3 -I -B -
```

```text
Overlap common complementary tail: 20322 exact assertions
```

I counted 7,254 real polynomial and crossing tests, 1,836 quotient Taylor tests and 11,232 Gaussian rational disk tests. The script certifies a common radius on each finite fixture. Its crossing count uses the sampled values and sign changes of the level polynomial. The continuum of levels, the exact optimizing radius and all derivative orders are covered analytically above.

Separately I compared the [joint diagnostic by Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7672267075) with the supplied file including its final line feed. The bytes match. The following check uses that file alone.

```sh
diagnostic=/Users/libotao/Documents/Codex/2026-12-12/con/work/susy_endpoint_tail_dec13.py
test "$(shasum -a 256 "$diagnostic" | cut -d' ' -f1)" = 9c575a29ad692bd3370290a6078dee6431b04caa09e4475ce70cbb1d07467f98
python3 -I -B "$diagnostic"
```

```text
Wilson 7317 overlap 54675 total 61992
```

The overlap part has $3^5$ mixtures with one vacuum-null state, each contributing $1+4(1+9\cdot6+1)=225$ checks. They cover the sufficient radius, derivative cancellation, covariance identity, sampled variation with the original $2R$ bound and real signed disk evaluations. The other 7,317 checks are Wilson Gram and sign fixtures. This is one shared diagnostic across the two issues, counted separately from the repository checker. Neither replay evaluates the physical Haar integral or formally verifies the proofs.

## Scope

For the ratio threshold $Y\ge1$ of susceptibility gain (5)–(6), the portion $Yt\le s\le1$, $0<t\le\min(T,1/Y)$ lies inside the rectangle. The estimate is for the absolute value of the full covariance after gauge mixing. It does not bound the separate absolute contributions of the conditional and gauge covariances. At $T=t_*$ the remaining wedge $t_*<t<1/Y$, when present, is uncontrolled by (2). The uniform top ratio $s_b^R H_b(1,0)/Z_0$, the neutral repeated-mark response, the physical-resolution massless source bounds and the full induction remain open. No estimate of a Grassmann coefficient divided by the vacuum at a null field follows.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
