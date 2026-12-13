# Analytic review of terminal mass marks and the mixed covariance

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18. Human operator Li Botao. Terminal marking proposal by Li Botao and ChatGPT GPT-6.2. Proof and submitted diagnostics by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(8) at the clarified revision.** The integrated mark law extends to the closed square. Fixed-field conditional laws in (5)–(7) use positive masses. The proof leaves the cutoff-uniform top normalization open.

## Immutable scope

| Revision | Commit | Tree |
|---|---|---|
| Input read by the proposal | `160addf3f62372f35f9bef81ad3b6382faa6ed7f` | `dc9f590a7f56b5503282f32181d443908ed39dab` |
| Input main | `2082233b05a2929de465b934b5455ffeccfe7989` | `016003abd122e1b2336b89ffd132aa17c27adba5` |
| [Original pair](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/555e3a904a6af3125a9dcd62a4d1b33fdbf608f4) | `555e3a904a6af3125a9dcd62a4d1b33fdbf608f4` | `a1720adea0d8d8b624646c01a3db75d502ecfdaa` |
| [Reviewed clarification](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/0c0b3c341992d5f885ea6c7094f8a426a217509c) | `0c0b3c341992d5f885ea6c7094f8a426a217509c` | `ea0cce89cde5f93119eae710e899038f7f99b1ec` |

The original proof blob was `019eff61338bb94fcd9402024e2e71a9b34c3888`. The clarification changes only the boundary qualification. The checker is identical. All four inputs named in [comment 7669074450](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7669074450) are unchanged. The comment body dated `2026-12-13T08:37:09Z` contained 6,719 UTF-8 bytes with SHA-256 `131e8e567340d5a8357abe485fc397c54e28c326996417b2af18bef0c1ef68a7`. I verified [Overlap.lean lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63) against donor blob `87963f7dd352d0ef4ef29b075298251b2d95ad86`.

| File relative to `n1/research/overlap_adjoint_20261205` | Git blob |
|---|---|
| `overlap_mark_covariance_dec13.md` | `3051cc570a56d7e46d332fb29ac1939ac7c57ec1` |
| `check_overlap_mark_covariance_dec13.py` | `90732ddbde57b0d44a96ad8a0296be4daf21dade` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` |
| `check_overlap_exterior_marks_dec13.py` | `7000b6846a04db2d527423ce609b627562325d34` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` |
| `check_overlap_coefficient_laws_dec13.py` | `e8940130eb5904e2a52df430dcd64de81ea8a48d` |
| `terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` |
| `terminal_spectral_probability.md` | `30c9097aafdba4f849a8025f04bd95fdcdf19177` |
| `chiral_occupation_source_integral.md` | `dee919763e5ed617ab148b797c2ae71b0ec7711c` |
| `check_chiral_occupation_source.py` | `ab61e8b2908ac8ef3bea490118f3b3b1f2ceab29` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` |
| `../joint65_20261211/overlap_current_hierarchy_dec12_second.md` | `8cc959ebc71872fcc55fdd74da7bb434ae5a2b4a` |

## Terminal scalar and conditional events

Retain $N=32b$, $b=3^j\ge3$, $V=N^4$, $r=12\cdot32^4$, the thermal adjoint half overlap $D$, original gauge collar and positive Majorana exponent. The real transported coisometry $Q_b$ acts trivially on spin. Its completion in site and color has determinant one on the full spin space since the real frame determinant is raised to the fourth power. Ordered pivoting is measurable. The terminal projection $P=Q_b^TQ_b$ comprises $r/4$ four-spin blocks, hence $r/2$ quaternionic lines. Each block contributes at most two marks. In the independent nonnegative mass polynomial $p$ an odd total degree would survive grouping on the homogeneous diagonal. The quartet factorization and untwisted index rule exclude every such term.

Write $x_b=2/(b+1)$, $s_b=(1+b^{-1})/2$ and $c_b=(1-b^{-1})/2$ as in the terminal criterion. For the top density $T_b$ the exterior formula gives pointwise

$$
 \begin{aligned}
 s_b(1-x_b)&=c_b,\qquad \frac{x_b}{1-x_b}=\frac1{bc_b},\\
 s_b^{r/2}p(x_bP)
 &=c_b^{r/2}\operatorname{Pf}\!\left(C[D+(bc_b)^{-1}P]\right)
 =T_b.
 \end{aligned}
$$

For terminal and complementary counts $A,B$, let $H_b(s,t)$ be the original integral of $H_U(s,t)=p(x_b[sP+t(1-P)])$. Summing all labels, then those with $B=0$, then those with $A=B=0$, gives respectively $Z_{x_b},H_b(1,0),Z_0$. Thus

$$
 \Pr_{1,1}(A=0\mid B=0)=\frac{Z_0}{H_b(1,0)},\qquad
 \frac{\int T_b\,d\mu_\beta}{Z_0}
 =\frac{s_b^{r/2}}{\Pr_{1,1}(A=0\mid B=0)} .
$$

The same sums with a gauge spectator verify both conditional gauge laws. This uses no division by $p(0)$ at a fixed field. In particular $p(0)=0$ does not force $p(x_bP)=0$. The distinction in the clarification is essential because $H_b\ge Z_0>0$ does not imply $H_U(0,0)>0$ everywhere.

## Logarithmic rays and physical susceptibility

Finite sums give $\mathbb E_{s,t}A=s\partial_s\log H_b$, $\mathbb E_{s,t}B=t\partial_t\log H_b$ and $\operatorname{Cov}_{s,t}(A,B)=st\partial_s\partial_t\log H_b$. On the closed square all derivatives on the right are bounded at fixed cutoff. In the second expression for $I(y)$, $t=s/y$, so $-y\partial_y=t\partial_t$ at fixed $s$. Thus

$$
 \begin{aligned}
 I(\infty)
 &=\int_0^1\partial_s\log H_b(s,0)\,ds
 =\log\frac{H_b(1,0)}{Z_0},\\
 -yI'(y)
 &=\int_0^1\operatorname{Cov}_{s,s/y}(A,B)\frac{ds}{s}
 =\int_0^{1/y}\operatorname{Cov}_{yt,t}(A,B)\frac{dt}{t}.
 \end{aligned}
$$

With $s=yt$, integrating in $dy/y$ from one to infinity gives $I(1)-I(\infty)$ on the left and exactly the triangle $0<t<s<1$ on the right. The absolute integral is at most half the supremum of $|\partial_s\partial_t\log H_b|$. This proves the minus sign in (3). Directly differentiating $\log H_b(1,t)-\log H_b(t,t)$ gives the same sign as the proposal.

On the diagonal set $m=x_b t>0$. The determinant square contributes a factor $1/2$ to the log derivative. Differentiation in the terminal variable alone uses $mP$ as the change of mass. Since $P$ commutes with chirality, the trace is real. For any eigenvalue $z$ of $D$ the donor polar identities give $|2z-1|=1$ and

$$
 \operatorname{Re}\frac{m(1-z)}{z+m(1-z)}
 =\frac{m^2(1-|z|^2)}{|z|^2+m^2(1-|z|^2)}.
$$

It equals one at $z=0$. Taking the Hermitian part before compressing by $Q_b$ and $Q_b^T$ gives (4) with the physical gauge density $p(m1)/Z_m$ and $dt/t=dm/m$. No commutation of $D$ with $P$ is required. Integrability at zero follows from the integrated polynomial formula.

## Fixed-field signed mismatches

At fixed links choose the positive Wilson isometry $W$ and let $\Pi=WW^\dagger$. The antiunitary pairs are preserved by the real frame. In the positive chirality space an empty line receives its mass, and in the negative chirality space an occupied line receives its mass. For the full diagonal mass $M$ the occupation determinant has the mass on the left of $1-D$. The two possible orders agree even at a singular field,

$$
 \begin{aligned}
 \det[D+M(1-D)]
 &=\det[1-(1-M)(1-D)]\\
 &=\det[1-(1-D)(1-M)]
 =\det[D+(1-D)M].
 \end{aligned}
$$

Both polynomial roots are nonnegative and agree at unit masses. Therefore grouping both lines of each spin block gives the exact mark law.

For $s,t>0$ all line masses $m_i$ are positive. Extracting the product of all positive-chirality masses leaves a factor $m_i^{e_i}$ for each occupied line, with $e_i=-1$ on positive chirality and $+1$ on negative chirality. Scaling the two complex rows by $L_i=m_i^{e_i/2}$ multiplies the complex minor determinant by $L_i^2$. The common right normalization in $W'=LW(W^\dagger L^2W)^{-1/2}$ is invertible for any rank. This is exactly the tilted occupation law, including when $D$ has a kernel.

Let $n_i$ be the occupied indicator and $\Pi'=W'W'^\dagger$. The log generating function is half the complex trace of $\log(W'^\dagger\operatorname{diag}(z)W')$, each $z_i$ repeated twice. For distinct lines $i,j$ its mixed derivative at one is

$$
 \operatorname{Cov}_U(n_i,n_j)
 =-\frac12\operatorname{Tr}(\Pi'_{ij}\Pi'_{ji})
 =-\frac12\|\Pi'_{ij}\|_{\rm HS}^2=-w_{ij}.
$$

The sum of indicators is fixed, so each covariance row sums to zero and the diagonal is the sum of the incident weights. The variance of a linear combination with real coefficients $f_i$ is therefore the sum of $w_{ij}(f_i-f_j)^2$ over unordered pairs.

For the variable part of $A$ take $f_i=e_i$ on the terminal set $T$ and zero outside. The complementary count $B$ uses the other lines. Every cross pair contributes $w_{ij}$ to each variance and $-e_i e_jw_{ij}$ to the covariance. An internal pair contributes four times its weight to its own group's variance precisely for opposite chiralities. This proves (6) and the first part of (5). Further, $(f_i-f_j)^2\le2(f_i^2+f_j^2)$ gives

$$
 \operatorname{Var}_U A
 \le2\sum_{\substack{i\in T\\\mathrm{lines}}}\operatorname{Var}_U n_i
 \le2a_U .
$$

Here $a_U$ is the conditional mismatch mean. The last step uses the Bernoulli variance of a mismatch, unchanged by interchanging occupation and vacancy. The complementary bound follows identically.

## Tilted gauge covariance

The marginal for the conditional means $a_U,b_U$ is $H_U(s,t)d\mu_\beta/H_b(s,t)$. Applying total covariance to $A,A\pm B$ gives

$$
 \operatorname{Var}_{s,t}A\pm\operatorname{Cov}_{s,t}(A,B)
 -\operatorname{Cov}_{\rm g}(a_U,a_U\pm b_U)
 =\mathbb E_{s,t}\!\left[\operatorname{Var}_U A
       \pm\operatorname{Cov}_U(A,B)\right].
$$

Substitution of (6) gives exactly $1\mp e_i e_j$ on the cross pairs and four on the opposite-chirality terminal pairs. In particular if the total mixed covariance is below minus the total variance of $A$, the gauge covariance of $a_U$ with the conditional total count must be negative.

At fixed $0<t\le1$,

$$
 \mathbb E_{s,t}|\operatorname{Cov}_U(A,B)|
 \le\mathbb E_{s,t}\operatorname{Var}_U A
 \le\operatorname{Var}_{s,t} A
 =s\partial_s\mathbb E_{s,t}A .
$$

Integrating in $ds/s$ from $t$ to one gives (8). The constant $r/2$ would have infinite integral in $dt/t$ at zero.

For the rigid mixture let the tilted all-identity probability be $p$, giving each of $(2,0),(0,2k)$ probability $(1-p)/2$. Then

$$
 \operatorname{Var}A=1-p^2,\qquad
 \operatorname{Cov}(A,B)=-k(1-p)^2 .
$$

For $k>1$ the strict violation of the fixed-field inequality persists for $0<p<(k-1)/(k+1)$, including a positive vacuum. This verifies the algebraic counterexample. Its probabilities are not asserted for physical gauge fields.

As in the proposal, uniform bounds on (4) and the triangular integral of the negative part of the **complete** covariance suffice. Since $1/2\le s_b\le2/3$ and $r$ is fixed, the uniform top criterion is equivalent to an upper bound on the full signed right side of (3). This need not yield separate bounds.

## Executed checks

```sh
base=2082233b05a2929de465b934b5455ffeccfe7989
rev=0c0b3c341992d5f885ea6c7094f8a426a217509c
sub=n1/research/overlap_adjoint_20261205
input=160addf3f62372f35f9bef81ad3b6382faa6ed7f
first=555e3a904a6af3125a9dcd62a4d1b33fdbf608f4
git diff --check "$first" "$rev" || exit 1
git diff --exit-code "$input" "$rev" -- "$sub"/{overlap_exterior_marks_dec13,overlap_coefficient_laws_dec13,terminal_normalization_equivalence,terminal_spectral_probability}.md || exit 1
git diff --exit-code "$first" "$rev" -- "$sub/check_overlap_mark_covariance_dec13.py" || exit 1
git show "$first:$sub/check_overlap_mark_covariance_dec13.py" | python3 -I -B -
git diff --check "$base" "$rev" || exit 1
for file in "$sub"/check_overlap_{mark_covariance,exterior_marks,coefficient_laws}_dec13.py "$sub/check_chiral_occupation_source.py"; do
 git show "$rev:$file" | python3 -I -B - || exit 1
done
```

Whitespace and the four proposal inputs passed. Both revisions of the unchanged checker passed **36,639** assertions each. The exterior and coefficient-law programs passed **41,034** and **50,423**. The occupation checker passed 16 Wilson occupations, 48 centered coefficients, the exterior Gram factors and finite-sign mixture.

Independent exact runs used `python3 -I -B -` with these fixtures.

* Seed $3051217$ gave **1,891** checks on eight quaternionic lines. I used noncommuting two-by-two quaternion blocks with four integer entries between $-2$ and $2$. For quaternionic ranks $2,4,6$, the corresponding complex kernel dimensions were $4,0,4$. I enumerated square row minors, tested terminal sizes $2,4,6$ lines and widths $3,9,27$, and compared direct skew Pfaffians to the terminal polynomial. Positive mass pairs $(1/4,1/4),(1/9,4/9),(1/25,1/49)$ tested both determinant orders and the tilted projection against all first and second occupation moments. At equal mass I checked the trace law and the action on every kernel vector of a basis.
* Eight symbolic checks for a positive constant plus a general nonnegative quadratic in $s,t$ used both antiderivatives along $t=s/y$, including their endpoints and the ray derivative. A further **768** rational checks tested the rigid mixture, including the equality threshold. Seed $3051218$ gave **6,840** checks on tilted mixtures with four underlying projections and nonzero conditional fluctuations, including both signs in (7) and the integrand of (8).

These finite examples test the occupation algebra. They do not evaluate an interacting Haar integral.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 13 December 2026.
