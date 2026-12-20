# An unrestricted inverse margin tail and its coupling dependence

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14, C18 and E07.
Li Botao, operator. OpenAI Codex GPT-6 /root, 20 December 2026 UTC.
Input main **83483ea3ca07b499f83b1ec59b0d5e41b7857a74**.

Use [the sparse estimates (1) and (5)](overlap_unrestricted_masks_dec20.md)
at **5f42542c52c186ea5feb0143417b1f9e3174bb5b**. Keep their
$N=32\cdot3^i$, $V=N^4$, $0\le\beta\le N$, $0\le m\le1$,
thermal Majorana weight $p_m$ and normalization $Z_m$.
Write $\mathbb P_m,\mathbb E_m$ for probability and expectation
with $p_m\,d\mu_\beta/Z_m$. All events below are on the open
gauge support. Extend the integrands by zero off it.

## 1. Coupling and collar in the same event

Let $s_*=1-\cos(4\arcsin(1/480))$ be the identity margin.
The deficit $E_f=1-\operatorname{Tr}(U_f)/2$ and margin
$s_f=s_*-E_f$ refer to the original positive face $f$.
For $u\ge0$ and every orientation separately,
$$
 \boxed{\displaystyle
 \sup_f\mathbb P_m\{s_f<s_*/2,\ s_f^{-1}>u\}
   \le C\frac{[1+\log(2+\beta+u)]^{7/3}}
                  {(1+\beta+u)^{7/6}} .}                            \tag{1}
$$
Consequently, for $0<p<7/6$,
$$
 \boxed{\begin{aligned}
 \sup_f\mathbb E_m\big[\mathbf1_{\{s_f<s_*/2\}}s_f^{-p}\big]
    &\le C_p(1+\beta)^{p-7/6}[1+\log(2+\beta)]^{7/3},\\
                 \sup_f\mathbb E_m\,s_f^{-p}&\le C'_p .
 \end{aligned}}                                                     \tag{2}
$$
In particular $7/6>4/(6-\sqrt5)$ in
[the former moment bound](overlap_collar_moment_dec20.md),
since $18>7\sqrt5$. At the endpoint one has
$$
 \sup_f\mathbb E_m
     \frac{s_f^{-7/6}}{(1+\log^+ s_f^{-1})^k}\le C_k,
                              \qquad k>10/3 ,                       \tag{3}
$$
where $\log^+ x=\max(0,\log x)$.

## 2. Simultaneous counting, including vacuum zeros

Use $p_m^{[r]}$ from sparse estimates §5, removing any number
$0\le r\le12V$ of the least complex singular slots. With
$T_N=1+\log(2+\beta+N)$ put
$$
 R=\mathbf1_{\{r>0\}}\big(N^3 T_N^2+\sqrt{Vr}\,T_N^{3/2}\big).
$$
For each $z\ge0$, except on a set with
$\int p_m^{[r]}\,d\mu_\beta\le e^{-z}Z_m$, every nonempty
$M$-face set $F$ satisfies
$$
 S(F)=\sum_{\substack{f\in F\\\mathrm{faces}}}(\beta E_f+s_f^{-1})
   \le C\left[\frac{V}{D_*} T_{D_*}^2+z+R\right],
 \quad D_*=\max(1,(V/M)^{1/7}),\quad T_v=1+\log(2+\beta+v).       \tag{4}
$$
Indeed the fixed-mask exponential bound absorbs the additions
$z+\log(6V)+M\log(6eV/M)$ to its log threshold after paying
$z$ explicitly. For $M\le V$ use
$M=V D_*^{-7}$, $\log(6eV/M)=\log(6e)+7\log D_*$.
For $M>V$ use $D_*=1$ and $M\le6V$. In both cases
$\log(6V)\le C V^{6/7}\le C V/D_*$. Apply exponential Markov,
sum over at most $(6eV/M)^M$ choices and then $6V$ sizes.

Take $F$ to consist of all the faces of the event in (1).
Write $M(u)$ for its cardinality, $y=1+\beta+u$ and $Y=z+R$.
On this set each selected face contributes at least $c_0 y$,
since $E_f>s_*/2$ and $s_f^{-1}>2/s_*$. Thus (4) gives
simultaneously for all $u\ge0$
$$
 \boxed{\displaystyle
 M(u)\le C V y^{-7/6}(1+\log y)^{7/3}
        + C\frac{Y}{y}\mathbf1_{\{y\le C Y\}} .}                    \tag{5}
$$
To see this, if $0<M(u)\le 2C Y/(c_0 y)$, integrality gives
the indicator. Otherwise $y\le C' D_*^6 T_{D_*}^2$ by
$V/(M(u)D_*)\le D_*^6$. For $D_*>y$ use
$M(u)=V D_*^{-7}\le V y^{-7}$. For $D_*\le y$ one has
$T_{D_*}\le C(1+\log y)$, giving
$D_*^{-7}\le C y^{-7/6}(1+\log y)^{7/3}$.
In either case $M(u)\le6V D_*^{-7}$. This proves (5).

For (1) take $r=0$. If the count exceeds its first term in
(5) by $v>0$, take $z=vy/(2C)$ in that estimate. The excess
therefore has positive-part expectation at most $2C/y$.
For $y\le V^6$ this is absorbed by the first term. For
$y>V^6$, by increasing an absolute constant, the first term
is less than $1/2$ for all sufficiently large $V$. Integrality
then bounds the expectation by
$$
 \sum_{\substack{j\ge1\\\mathrm{integer\ counts}}}
             \exp(-jy/(4C))\le C'e^{-y/(4C)} .
$$
Translation moves the thermal seam by a unitary site sign.
Every orientation contributes $V$ identical probabilities,
and each such sum is bounded by $\mathbb E_m M(u)$.
Division by $V$ proves (1).

To integrate (1), put $b=1+\beta$ and change variables $u=bv$
in the integral with measure $p u^{p-1}du$. Use
$1+\log(2+\beta+u)\le C(1+\log(1+b))(1+\log(1+v))$ and
$$
 \int_0^\infty v^{p-1}(1+v)^{-7/6}
                   (1+\log(1+v))^{7/3}\,dv<\infty
                        \qquad(0<p<7/6).
$$
The complement of the event $s_f<s_*/2$ costs at most
$(2/s_*)^p$. This proves (2). For (3), on
$2^j<s_f^{-1}\le2^{j+1}$, $j\ge0$, (1) bounds the collar
contribution by $C_k(1+j)^{7/3-k}$. Indeed writing
$1+\beta+2^j=2^j v$ gives $v\ge1$ and
$v^{-7/6}(1+\log v)^{7/3}\le C$. Sum the convergent series.

## 3. Deleted products in the unmodified normalization

For $1<p<7/6$, (5) gives on the same good set
$$
 \sum_{\substack{f:\ s_f<s_*/2\\\mathrm{faces}}}s_f^{-p}
 \le C_p\left[V b^{p-7/6}(1+\log(1+b))^{7/3}+Y^p\right].          \tag{6}
$$
Integrate the first term as above. The other integral is at
most $C p Y\int_0^{C Y} u^{p-2}\,du\le C_p Y^p$.
For $p=7/6$ the first term of (5) is less than $1/2$ for
$y>V^6$. There $M(u)\le2 C Y\mathbf1_{\{y\le C Y\}}/y$
by integrality. Truncating the first integral at $V^6$ gives
$$
 \sum_{\substack{f\\\mathrm{faces}}}s_f^{-7/6}
     \le C\left[V(1+\log V)^{10/3}+Y^{7/6}\right].                  \tag{7}
$$
Indeed the integral on $u\ge1$ is bounded by a constant times
$V\int_1^{V^6}(1+\log u)^{7/3}du/u$ by the preceding
$v$-estimate. On $u\le1$ use $M(u)\le6V$.

For fixed $r$ and $1<p\le7/6$,
$$
 R^p\le C_r N^{3p}(1+\log N)^{2p}\le C_{p,r} V b^{p-7/6}
$$
since $4+p-7/6-3p\ge1/2$ and $b\le1+N$.
In particular for $1<p<7/6$,
$$
 \boxed{\displaystyle
 \int_{\{\sum_{f\ {\rm faces}}s_f^{-p}>C_{p,r}(V+z^p)\}}
                  p_m^{[r]}\,d\mu_\beta\le e^{-z} Z_m .}             \tag{8}
$$
The same bounds apply to the absolute values of complementary
minors dominated by the indicated product, even on a saturated
kernel. They estimate tails, leaving the total integral of that
product in vacuum units open. The cubic inverse margin in
[the rotation cost](overlap_collar_rotations_dec20.md) still
requires stronger control or an estimate using its location.

[Finite checks](check_overlap_unrestricted_collar_dec20.py) address
selection, the integer cutoff, powers and the positive-part tail.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
