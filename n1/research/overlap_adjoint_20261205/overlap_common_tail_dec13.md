# A common complementary disk and the absolute overlap response at its endpoint

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and finite diagnostics. 13 December 2026, Los Angeles.
Input main **a6bd444ca3bf59537b5a3920684ddb84b9fa277e**.

## 1. The original two mass counts

We verify the [calibrated-tail calculation by Li Botao
and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7672262325)
and strengthen its integral bound by counting crossings
of the mean instead of stationary points.

Keep the [joint mass law (1)–(4)](overlap_mark_covariance_dec13.md)
**3051cc570a56d7e46d332fb29ac1939ac7c57ec1**.
The regulator is the full thermal adjoint half overlap
$D$, positive Berezin exponent, original smooth gauge
collar $d\mu_\beta$, periodic links and spatial spin,
antiperiodic time spin. Use $N=32b$, $b=3^j\ge3$,
$\beta/\log N$ in a compact positive interval and
$r=12\cdot32^4$, $R=r/2$, $x_b=2/(b+1)$,
$s_b=(1+b^{-1})/2$. On the transported terminal
projection $Q_b^T Q_b$ and its complement use the
mass arguments $x_b s$ and $x_b t$. The resulting
undivided polynomial at fixed links is $H_U(s,t)$,
with gauge integral $H_b(s,t)$. Its nonnegative
monomials give the joint law on links and monomial
labels after division by $H_b(s,t)>0$ at real
$s,t\ge0$. Let $A,B$ be their respective exponents,
$0\le A\le R$, $B\ge0$, $A+B$ even. Use all terms
including those at vacuum-null fields. In particular

$$
           H_b(0,0)=Z_0,\qquad s_b^R H_b(1,0)
                           =\int T_b\,d\mu_\beta ,
$$

where $T_b$ is the [original terminal top word](terminal_normalization_equivalence.md)
**ef6705e3d242dbf45e254e813260a56b1f1575b1**.

Take $0<\lambda\le1/(4R)$, allowed to vary with $N$.
Use the [fixed complementary mean (1), (4)–(6)](overlap_fixed_complement_dec13.md)
**1adbec367f964786ffc487a36fb5c5c07582f67e**.
For sufficiently large $N$ there is a continuous
$t_\lambda(s)\in(0,1)$ solving
$\mathbb E_{s,t_\lambda(s)} B=\lambda$ for each
$0\le s\le1$. The derivative of the mean in $\log t$
is the variance. Put

$$
              t_*=\min_{0\le s\le1}t_\lambda(s)>0,\qquad
              \delta=\lambda/(1-\lambda).
$$

The positivity is at each cutoff. No uniform lower
bound on $t_*$ is assumed.

## 2. Absolute response on the full endpoint rectangle

For all $0\le s\le1$, $\mathbb E_{s,t_*}B\le\lambda$.
Hence $H_b(s,0)\ge(1-\lambda)H_b(s,t_*)$ by integrality.
In the undivided first moment every term has $B\ge1$.
Thus for $0\le t\le t_*$,

$$
       \mathbb E_{s,t}B\le
                 \delta\,t/t_* .                                    \tag{1}
$$

In fact at any $0\le T\le t_*$,

$$
 \boxed{\displaystyle
     \int_0^T\frac{dt}{t}\int_0^1
              |\operatorname{Cov}_{s,t}(A,B)|\,\frac{ds}{s}
              \le R\delta\, T/t_* .}                                 \tag{2}
$$

At fixed $t>0$ the function $f(s)=\mathbb E_{s,t} B$
is the ratio of $t\partial_t H_b(s,t)$ to $H_b(s,t)$.
Both are real polynomials in $s$ of degree at most $R$.
If constant its variation is zero. Otherwise its
derivative has a nonzero numerator of degree at most
$2R-2$, since the top derivative terms cancel. Splitting
at its roots gives the bound in the issue of at most
$2R$ times the oscillation. For the stronger estimate
integrate $|f'|$ on each monotone interval by substitution
$y=f(s)$ and add. Each level except for the finitely
many endpoint and critical values is counted at most
$R$ times. Indeed its preimages are roots of

$$
                 t\partial_t H_b(s,t)-y H_b(s,t)=0
$$

of degree at most $R$. The case of identical vanishing
would force constancy. By (1) the variation is therefore
at most $R\delta\,t/t_*$. Now $sf'(s)$ equals the full
covariance by logarithmic differentiation, including the
gauge contribution. Integrating proves (2). The same
argument applies at fixed $t$ outside this interval with
the actual oscillation in place of (1).

A boundary application costs only $\delta T/t_*$,
without the factor $R$,

$$
 \left|\log\frac{H_b(1,T)}{H_b(0,T)}
       -\log\frac{H_b(1,0)}{Z_0}\right|\le\delta\,T/t_* .             \tag{3}
$$

Indeed $0\le\log[H_b(s,T)/H_b(s,0)]\le\delta\,T/t_*$
by integrating (1) and the two errors have the same sign.

## 3. Complex complements and bounded spectators

Let $J(s,z)$ integrate the same monomials as $H_b(s,z)$
against any fixed complex joint reading of modulus at
most one, independent of $z$. For $|z|\le t_*$,
positivity gives

$$
 \max\{|H_b(s,z)-H_b(s,0)|,|J(s,z)-J(s,0)|\}
               \le\delta\, |z| H_b(s,0)/t_* .
$$

Use the terms with $B>0$ in $H_b(s,t_*)$.
In particular $|H_b(s,z)|\ge (1-\delta) H_b(s,0)>0$.
By subtraction and $|J(s,0)|\le H_b(s,0)$,

$$
 \begin{aligned}
 \left|\frac{J(s,z)}{H_b(s,z)}-\frac{J(s,0)}{H_b(s,0)}\right|
    &\le\frac{2\lambda}{1-2\lambda}\frac{|z|}{t_*},\\
 t_*^k\left|\left.\partial_z^k\frac{J(s,z)}{H_b(s,z)}
                       \right|_{z=0}\right|
    &\le k!\frac{2\lambda}{1-2\lambda}\qquad(k\ge1).
 \end{aligned}                                                       \tag{4}
$$

The last line follows by Cauchy on the boundary after
subtracting the constant term. This proves the stated
disk estimate of the issue. It applies to arbitrary
bounded joint spectators. It does not bound a divided
Grassmann coefficient at a vacuum-null field.

For the [absolute ratio region (5)–(6)](overlap_susceptibility_gain_dec13.md)
**593b04916c6f8c1c9209a09a82a5260fd583ff32**
intersected with $t\le T$, (2) applies directly.
On the rest of the region the two normalizations in
(3) can still differ by a large factor from one. The
critical top estimate is open.

[Exact checks](check_overlap_common_tail_dec13.py)
test the level count, positive coefficient estimates,
and complex disk. The [joint author diagnostic](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7672267075)
is separate and counted only once across the two routes.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
