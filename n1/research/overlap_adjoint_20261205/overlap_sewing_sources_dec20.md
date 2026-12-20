# The massless source determinant with its singular logarithms at every thermal cut

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **27eaaa111faf7d41896b3a1829f6a954f4b942ba**.

Use the thermal adjoint law of
[translated tests (1)–(6)](overlap_sewing_tests_dec20.md)
at **c07fc1efb4f212839eaa40ec03451a0f5a368076**
and [singular logarithms (1)–(5)](overlap_sewing_law_dec20.md)
at **e1dfbdb430d12c7c7cd0bc1f8f8f109fe038998d**.
Use the original smooth gauge measure $d\mu_\beta$,
one positive Majorana weight $p_m=|\det D_m|^{1/2}$,
$Z_m=\int p_m\,d\mu_\beta$, $D_m=m+(1-m)D$ for the
November half overlap $D$. Keep periodic gauge and spatial
spin, antiperiodic time and $N=32b$, $b=3^i\ge3$,
$V=N^4$, $A=N^3$, $\beta/\log N$ in a fixed compact
positive interval. For large $N$ put
$$
 \tau=(\log\beta/\beta)^{1/4},\qquad H=A\tau^3,\qquad
 T=1+\log(A/H),\qquad a=H T .
$$

## 1. The original denominator

For all $t\ge C_1 N(1+\log N)$ we have
$$
                  0\le\log(Z_{e^{-t}}/Z_0)\le C a .                 \tag{1}
$$
At $m=e^{-t}$ use the half variables $X,Y$ and shared
auxiliary variables $\xi$ of translated tests §3.
Restrict both halves by $L_X\le L$, $S_X\le C_0 N(1+\log N)$
with $L,C_0$ large fixed. The two tests have finite
expectations bounded in (4) and (2) there. By Markov
at least half the joined integral is retained.

At fixed $\xi$ let $\nu_\xi$ be the measure of singular
logarithms §2 at mass $m$ restricted to these halves.
Use [mixture (5)](overlap_frequency_mixture_dec20.md)
at **0d2c5b89adaf78a1555d00d82bd4487c86ea3dd4**. For
$C_1$ sufficiently large after $C_0$ the slice test gives
$$
 0\le\log(p_{XX,m}/p_{XX,0})\le1,\qquad
           \|\Lambda(W_{X,m}-W_{X,0})\|_1\le1                       \tag{2}
$$
with $\Lambda(v)=(1+|v|)^{1/8}$. In particular translated
tests (5) holds also at zero on these halves, with enlarged
absolute constants. The symbols are mass independent and
$H\ge1$. This implication uses only the slice test and
the bounds in (5) there, so it holds at **any** test
level $L\ge1$, with the same linear factor $L$.

For the common restricted measure apply singular logarithms
(2) at $m$ and at zero, using (2) above for the two self
weights. The first inequality there bounds $\log K_{XY}$
above by $C L H$ whenever $K_{XY}>0$. Thus at the fixed
$L$ just chosen,
$$
 \tfrac12 e^{-6\beta V}Z_m\le e^{C H}\int\nu_\xi(1)^2\,d\xi,\qquad
 e^{-6\beta V}Z_0\ge e^{-1-C a}\int\nu_\xi(1)^2\,d\xi .
$$
The common integral is positive and finite by these
inequalities. This proves the upper bound in (1).
The lower bound follows from the circle identity on each
singular slot. These comparisons use the same original
crossing product on both sides.

## 2. The actual massless update

For $0\le r\le12V$ take arbitrary complex column maps
$Y_1,Y_2$ from $r$ slots into the full fine space with
operator norms at most a fixed $B\ge1$. Use
$$
             D'=D+Y_1Y_2^\dagger,\qquad p'=|\det D'|^{1/2}.
$$
At the time cut $y$ use the two half frames of
[boundary rows (3)](overlap_boundary_rows_dec20.md)
at **6ea9c328190b0553fc690b4dd1d2b559f4b0ecf6**.
In these frames the full Hermitian form of $D$ is
$M_{XY}=2\Gamma_{\rm full}D$, with
$\Gamma_{\rm full}=\mathrm{diag}(\Gamma,-\Gamma)$.
Write $\widetilde Y_1,\widetilde Y_2$ for the transformed
columns with $2\Gamma_{\rm full}$ applied on the left of
the first only. Thus the transformed correction is
$\widetilde Y_1\widetilde Y_2^\dagger$. Let
$\mathcal B=\mathrm{diag}(b_X,-b_Y)$, $\mathcal T$
the two massless rows in direct sum, and $L_1,L_2$
the factors in boundary rows §3. The exact augmented
operator is
$$
 \mathcal M_y=
 \begin{pmatrix}
  1+L_2\mathcal T^\dagger\mathcal B^{-1}\mathcal T L_1&
                  L_2\mathcal T^\dagger\mathcal B^{-1}\widetilde Y_1\\
  \widetilde Y_2^\dagger\mathcal B^{-1}\mathcal T L_1&
        1+\widetilde Y_2^\dagger\mathcal B^{-1}\widetilde Y_1
 \end{pmatrix}.
$$
Its determinant uses identity plus finite rank. By cycling
the two additions to $\mathcal B$ as in that proof,
$$
             p'=\sqrt{p_{XX,0}p_{YY,0}}\,|\det\mathcal M_y|^{1/2}.
                                                                    \tag{3}
$$
The identity holds for columns on **all** sites.
Only the sharper inverse bounds of boundary rows (4)
there use support on the four end slices.

For $p'>0$ define
$$
 B'_y=\sum_{j\ {\rm complex\ singular\ slots}}
                     |\log\sigma_j(\mathcal M_y)|,\qquad
 \overline B'=\frac1N\sum_{y\ {\rm time\ slices}} B'_y .
$$
For any fixed $0<\lambda<1/2$, uniformly for
$r N(1+\log N)\le a$, we prove
$$
 \boxed{\displaystyle
 \frac1{Z_0}\int \sup_{Y_1,Y_2}
                  [p'\exp(\lambda\overline B')]\,d\mu_\beta
                         \le\exp(C_{\lambda,B} a).}                \tag{4}
$$
Use value zero for the bracket at $p'=0$. This convention
does not discard a field with $p_0=0$ and $p'>0$.
The update is the same for all cuts after transporting
its two factors to the appropriate frames.

## 3. The positive singular logarithms

Set $s=C_0N(1+\log N)$ with $C_0$ large as in §1, increasing
it below if needed. Use the fixed comparison mass
$m=\exp[-C_1N(1+\log N)]$ with $C_1$ chosen after $C_0$.
Let $S$ be the sum of slice costs over the full torus.
At each cut $S=S_X+S_Y$. On $S\le s$,
$$
 \sum_{j\ {\rm complex\ singular\ slots}}\log^+\sigma_j(\mathcal M_y)
         \le C H(L_X+L_Y)+C_B r(N+S),                              \tag{5}
$$
where the tests are at mass $m$.

In fact the first diagonal block is unitarily equivalent
to $Z^{-1}R$ at zero mass by
[boundary sign (1)–(4)](overlap_boundary_sign_dec20.md)
at **c074590b967f538138163da9e285cc41ee204696**.
For this order use $R R^\dagger-Z Z^\dagger$ in the proof
of [trace cancellation §2](overlap_sewing_trace_dec20.md).
With $D_1=\widehat Z_X-\widehat Z_Y$,
$U=\Delta_X-\Delta_Y$ there, the difference equals
$$
                -\tfrac12(D_1 U^\dagger+U D_1^\dagger)-U U^\dagger .
$$
The low-frequency estimate on $D_1 P_{2J}$ and the
trace tail of $U^\dagger$ have the same bounds there
by (2) above and translated tests (5). Consequently
the trace norm after left and right multiplication by
$Z^{-1},(Z^{-1})^\dagger$ is at most $C H(L_X+L_Y)$.
This gives the first term of (5).

The remaining correction to that block plus identity
has rank at most $2r$ and norm at most
$C_B e^{C(N+S)}$ by [link (3)](overlap_cut_observation_dec19.md)
at **10cbb0a4d5c80efa2aa88251fac3fe802d8468e7** and
the bounded $L_1,L_2,\mathcal T$. Use singular interlacing
in decreasing order, bounding the first $2r$ slots by
the norm and all subsequent slots by those of the original
block plus identity $2r$ places earlier. This proves (5).
When $S>s$, replace the first term of (5) by $C V$ since
$\|Z^{-1}R\|\le1+\sqrt2$ and its difference from identity
has rank at most $12V$. All estimates may be made on finite
spaces containing the correction ranges and adjoint ranges.

On each positive update (3) gives the exact cancellation
$$
 p'e^{B'_y/2}=\sqrt{p_{XX,0}p_{YY,0}}\,
   \exp\left[\sum_{j\ {\rm complex\ singular\ slots}}
                              \log^+\sigma_j(\mathcal M_y)\right]. \tag{6}
$$
In particular at every fixed field of finite slice costs
the expressions in (4) are continuous through $p'=0$
with the stated value, by (6), the bound on the positive
part, and the remaining factor $(p')^{1-2\lambda}$.
Off zero they are continuous by finite-dimensional singular
calculus on the space containing the ranges for all choices
of columns at that field. The supremum on the compact column
balls is measurable by a countable dense set, with the
finite-rank expressions measurable as in boundary sign §3.

## 4. Paying for the half tests

Given the physical links, let $l_y$ be the conditional
mean of $L_X+L_Y$ over the auxiliary split at cut $y$.
Write $\overline l$ for its mean over the $N$ time cuts.
From singular logarithms (4), for every fixed $c>0$,
$$
                  \log\mathbb E_m e^{c a\overline l}\le C_c a .    \tag{7}
$$
Indeed tilt $\mathbb P_m$ by the exponential truncated
at $\overline l\le M$ in the sense of replacing
$\overline l$ by $\min(\overline l,M)$. For this tilted
law $\rho$ the log normalization is bounded by
$C c a+(C c a/A-1)D(\rho\mid\mathbb P_m)$ since the
conditional sampling given the links is unchanged.
Use $a/A\to0$ and monotone convergence.

Take $\alpha=C_2 a$ large enough in singular logarithms (3).
At a fixed cut its integrated version and conditional
Jensen give
$$
 \int \sqrt{p_{XX,m}p_{YY,m}}\,e^{-\alpha l_y}\,d\mu_\beta
                                                              \le Z_m .
                                                                    \tag{8}
$$
Indeed the two self weights depend only on the links.
The conditional mean of $e^{-\alpha(L_X+L_Y)}$ dominates
$e^{-\alpha l_y}$. In the integral of that conditional mean
against the gauge measure times the self weights the
same auxiliary split as in (3) there applies. Gauge fixing
only rotates the crossing frames. The shift cancels.
Write $G$ for the geometric mean over cuts of the
integrands in (8) before $d\mu_\beta$. Hölder gives
$\int G\,d\mu_\beta\le Z_m$.

Taking conditional expectations of the right side of
(5) before exponentiating is allowed since the singular
sum depends only on the physical links. On $S\le s$
use (6) at all cuts, $p_{XX,0}\le p_{XX,m}$ and the
same inequality on $Y$ to get
$$
        p'e^{\overline B'/2}
           \le G \exp[C_B r(N+s)+(\alpha+C H)\overline l] .
$$
Also
$$
       p'\le(1+B^2)^{r/2}p_0^{[r]}
           \le(1+B^2)^{r/2}m^{-r/2}p_m                             \tag{9}
$$
by interlacing a rank $r$ update of a contraction and
the overlap circle. Here $p_0^{[r]}$ deletes the smallest
$r$ complex singular slots before taking the square root.
Thus (9) costs at most $\exp(C_B a)$ in the range of (4).
Raise the last bound for $p'e^{\overline B'/2}$ to
$2\lambda$ and (9) to $1-2\lambda$. Their product is
independent of the choice of update on the right.
Hölder with these two weights bounds the integral over
$S\le s$ by
$$
 e^{C_B a} Z_m^{2\lambda}
 \left(\int p_m
  \exp\!\left[\frac{2\lambda(\alpha+C H)}{1-2\lambda}
                     \overline l\right]d\mu_\beta\right)^{1-2\lambda}
                       \le e^{C_{\lambda,B}a} Z_0
$$
by (7) and (1).

On $S>s$ use (6) with the coarse bound of §3,
$p_{XX,0},p_{YY,0}\le1$ and $p'\le(1+B^2)^{r/2}$.
The supremum in (4) is at most
$\exp[C V+C_B r(N+S)]$ there. By link §4 and cancellation
of the common gauge shift,
$$
       Z_0^{-1}\int e^{c A S}\,d\mu_\beta
                                     \le e^{C V(1+\log N)}
$$
for fixed $c>0$. Since $r/A\to0$ uniformly in the indicated
range, the exceptional integral in vacuum units is at most
$\exp[C' V(1+\log N)-c A s/2]\le e^{-V}$ after increasing
$C_0$. This proves (4) without restricting the input law.

## 5. The physical terminal algebra

Now fix $r=12\cdot32^4$ and the actual real transported
coisometry $Q_b$. Set $c_b=(1-b^{-1})/2$ and take
$Y_1=Y_2=(bc_b)^{-1/2}Q_b^T$ in (4). These maps have
norm at most one. The terminal top in the original
orientation is
$$
 T_b=c_b^{r/2}\operatorname{Pf}(C[D+(bc_b)^{-1}Q_b^TQ_b])
                                        =c_b^{r/2}p' .
$$
Use this update in $\overline B'$. By
[terminal normalization](terminal_normalization_equivalence.md)
and [the physical spectral identity](terminal_spectral_probability.md)
at **243d3a559763571b671a4750a1c8588700babbc5**,
for every ordered terminal reading $I$ with up to $r$
unit rows including the empty reading, the means
$b^{-1/2}Q_b$, contact $-c_b C_{\rm terminal}^{-1}$
and gauge spectators of modulus at most one, we have
$$
         \sup |I|\le C_r T_b,\qquad
         \int T_b\,d\mu_\beta\ge 2^{-r/2} Z_0 .
$$
Every field where $T_b=0$ has zero weight for every
such reading. Consequently
$$
 \boxed{\begin{aligned}
 0\le\log\frac{\int \sup|I|\,e^{\lambda\overline B'}\,d\mu_\beta}
                         {Z_0}&\le C_{\lambda,r}a,\\
 -\tfrac r2\log2\le\log\frac{\int T_b\,d\mu_\beta}{Z_0}
                                              &\le C_r a,\\
 \mathbb P_{\rm top}\{\overline B'>v\}
                       &\le e^{C_{\lambda,r} a-\lambda v}
                                        &&(v\ge0).
 \end{aligned}}                                                       \tag{10}
$$
Here $\mathbb P_{\rm top}$ is normalized with $T_b$ itself.
Use any one fixed $\lambda$ in (4) for the second line.
No pole in the vacuum was divided out in the first or
third line. The logarithms tested in (10) are those of
the full **updated** cut matrices. The least singular value
of the physical terminal Schur operator $D_b$ is a different
quantity.

In comparison with [terminal vacuum (2)](overlap_terminal_vacuum_dec20.md)
at **348eb380416b5e5cfc88eaa69bb606190c6a1483**, the new log
cost divided by the earlier scale is
$$
 \frac{a}{A\beta^{-3/8}(1+\log\beta)}
  =\beta^{-3/8}(\log\beta)^{3/4}
      \frac{1+\tfrac34\log(\beta/\log\beta)}{1+\log\beta}
                                                  \longrightarrow0 .
$$
The new $a$ still diverges. The fixed positive event for
$D_b$ and the uniform upper bound in original vacuum units
remain open.

The [finite checks](check_overlap_sewing_sources_dec20.py)
test the two augmenting maps, a saturated zero, singular
interlacing, the half power and the common-measure comparison.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
