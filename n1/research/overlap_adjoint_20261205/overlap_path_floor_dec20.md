# Removing a singular floor at inverse box length

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**3b406b13ce754b73f3da17b249a471f61a8f1258**.

Keep $N=32\cdot3^i$, $V=N^4$, $\ell=1+\log\beta$, the original
gauge measure $d\mu_\beta$ with smooth collar and its probability
$\mathbb P_{\rm g}$, periodic links and spatial spin, antiperiodic
time, $\beta/\log N$ in a fixed compact positive interval. For
the half overlap $D$, $D_m=m+(1-m)D$ at $0\le m\le1$ keep
the original positive exponent, charge $C$ and
$p_m=\operatorname{Pf}(CD_m)=|\det D_m|^{1/2}$.
Let $C_m(u)$ replace singular values below $u$ by $u$ before
taking the half product, $Z_m=\int p_m\,d\mu_\beta$.

Use the event $\mathcal G$ and length $r$ of
[segment averages (1)–(3)](overlap_path_frames_dec20.md) with
the fixed small $\delta$ of [the form bound (3)](overlap_path_form_dec20.md)
at **35c83f9c7807d7d5b55741dfa2251f92cb0e851b**. Put $u=1/(8r)$.
We prove
$$
 \boxed{\begin{aligned}
 \int_{\mathcal G} C_m(u)\,d\mu_\beta
                       &\le e^{CV\ell/r^4} Z_m,\\
 \mathbb P_{\rm g}\left\{0\le\log(C_m(u)/p_m)\le CV\ell/r^4
                        \text{ for all }0\le m\le1\right\}
                       &\ge e^{-C(V/r^4)(1+\log\ell)} .
 \end{aligned}}                                                      \tag{1}
$$
At zeros interpret the log ratio as infinite. The divisor is
unrestricted. The first integral is restricted only on the left.
In particular $\ell/r^4\le C\ell^9/\beta^4$ and
$u\ge\beta^{-1}$ eventually. Compare the cost $\ell^{17}/\beta^2$
at the smaller floor in [corner frames (1)](overlap_corner_frames_dec19.md).

## 1. The normalized low block

Fix $U\in\mathcal G$ and take $R=r$ in (3) of the form bound.
Use its $B(z)$ and the splitting $P,1-P$ there, with
$n=\operatorname{rank}P$. Define
$$
 S(z)=B_{11}-B_{12}B_{22}^{-1}B_{21},\qquad f(z)=\det S(z).
$$
For zero rank take $f=1$. For $|z|\le4$ the estimates are
$$
 \|B_{11}\|\le17/32,\quad
 \|B_{12}\|,\|B_{21}\|\le1/32,\quad
 \|B_{22}^{-1}\|\le32/15,\quad
                       \|S\|\le17/32+1/480<1 .
$$
Indeed $|D_{\rm f}|/(|D_{\rm f}|+1/r)$ is at most $1/2$
in the low block. The two triangular factors in
$$
 B=\begin{pmatrix}1&B_{12}B_{22}^{-1}\\0&1\end{pmatrix}
     \begin{pmatrix}S&0\\0&B_{22}\end{pmatrix}
     \begin{pmatrix}1&0\\B_{22}^{-1}B_{21}&1\end{pmatrix}
$$
have inverse norms at most $16/15$. Since $\Lambda\ge1/r$,
$\sigma_j(A(z))$ is bounded below by
$r^{-1}(15/16)^2\sigma_j(S\oplus B_{22})$ in increasing order,
by min–max. In particular $r u(16/15)^2<15/32$.

Put $U_e(z)=g_x\exp(zX_e)g_y^{-1}$ on each bond $e=(x,y)$
of the segment frame. For real $z$ in $I=[1-\beta^{-6},1]$ these
are admitted, since every framed link has chord to one bounded
by $C\sqrt{\ell/\beta}$. Covariance gives the singular values
of $D(U(z))$ from $A(z)$. The overlap circle implies
$D_m^*D_m=m^2+(1-m^2)D^*D$, including the kernel sectors. Thus
$$
 \begin{aligned}
 0\le\log\frac{C_m(u;U(z))}{p_m(U(z))}
 &\le\log\frac{C_0(u;U(z))}{p_0(U(z))}\\
 &\le\frac12\sum_{\substack{j\le n\\\rm low\ singular\ slots}}
      \log^+\frac{(16/15)^2 r u}{\sigma_j(S(z))}
 \le -\tfrac12\log|f(z)| .
 \end{aligned}                                                       \tag{2}
$$
Here $\log^+x=\max(0,\log x)$. This uses a comparison of the
sorted singular lists without any choice of interacting eigenvectors.

The holomorphic function $f$ obeys $|f|\le1$ on the disk.
Writing $q_j$ for the singular values of the thermal free
massless half overlap, one has
$$
 -\log|f(0)|
 =\sum_{\substack{q_j\le1/r\\\rm free\ singular\ slots}}
                 \log(1+1/(r q_j))
 \le n\log 2+\int_0^{1/r}CV t^4\,\frac{dt}{t}
 \le CV/r^4 .                                                       \tag{3}
$$
There is no free zero. By Jensen's disk formula at radius
$7/2$ (or its radial limit), at most $CV/r^4$ zeros lie through
radius three. On a circle of radius $s\in(2,3)$ missing the zeros,
divide out each interior zero $\zeta$ with its multiplicity by
the factor $s(z-\zeta)/(s^2-\bar\zeta z)$. Each factor has boundary
modulus one. The negative log modulus of the quotient is nonnegative
harmonic and at zero is bounded by (3). Harnack costs at most
$(s+1)/(s-1)\le3$ on $I$. Each factor contributes at most
$C+6\log\beta$ to the mean negative log, by comparison to the
integral of $-\log|z-\operatorname{Re}\zeta|$ over an interval
centered on its singularity. Thus on at least half of $I$ the
right side of (2) is at most $CV\ell/r^4$ simultaneously at
all masses.

## 2. Comparison of the original integrals

Use the full-coordinate change of variables in corner frames §3.
For clarity the maximum chord Lipschitz constant of $g$ on
$\mathcal G$ is at most $Cr$, also for its derivative near the
event. Both the value and the derivative in $X$ of
$\exp(zX)-\exp X$ are bounded by $C\beta^{-6}$ for $z\in I$
and small $X$. Thus $U\mapsto U(z)-U$ has Lipschitz constant
at most $Cr\beta^{-6}<1/2$ on $\mathcal G$, giving injectivity.
Its differential has the same bound in the ambient coordinates
on the open neighborhood with frame norm bounded below and
small framed links. Right translation changes the differential
comparison by at most $C\beta^{-6}$. The trace series in real
dimension $12V$ bounds the absolute log Jacobian by $CVr\beta^{-6}$.
Every face stays in a fixed neighborhood with smooth positive
collar. The log change of the gauge density is at most
$CV\beta^{-5}$. Consequently for nonnegative measurable $h$,
$$
       \int_{\mathcal G}\mathbb E_I h(U(z))\,d\mu_\beta(U)
               \le e^{CV\beta^{-5}}\int h\,d\mu_\beta .             \tag{4}
$$
This is the injective area formula, with $\mathbb E_I$ uniform
interval average. Taking the simultaneous indicator from (1)
now gives its probability by (2)–(4) and segment averages (1).

On the whole interval the change of $D_m$ from $U$ to $U(z)$
has norm at most $C\beta^{-6}$ by the fixed contour in the same
frame. Each singular value varies by at most this norm. Since
$\log\max(u,t)$ is $1/u$-Lipschitz on $t\ge0$,
$$
 |\log C_m(u;U(z))-\log C_m(u;U)|\le CVr\beta^{-6}.
$$
Apply the lower estimate for $p_m(U(z))$ on the good half of
the interval and then (4) with $h=p_m$. This gives
$$
 \tfrac12 e^{-C V(\ell/r^4+r\beta^{-6})}
           \int_{\mathcal G}C_m(u)\,d\mu_\beta
       \le\int_{\mathcal G}\mathbb E_I p_m(U(z))\,d\mu_\beta(U)
       \le e^{CV\beta^{-5}}Z_m ,
$$
proving the first line of (1). The bad half of the interval
was discarded only from a positive lower bound.

In particular, for any $k$-column maps $Y_1,Y_2$ of norm at
most $B_0$, possibly field dependent, with
$B_0^2\le C_0/N$, the same event satisfies
$$
 \frac1{Z_m}\int_{\mathcal G}
       |\det(D_m+Y_1Y_2^*)|^{1/2}\,d\mu_\beta
         \le\exp\left(CV\ell/r^4+4C_0 k r/N\right).                \tag{5}
$$
Replace each singular value in a factorization of $D_m$ by its
maximum with $u$ in the left unitary times diagonal factor.
After its removal the remainder is a contraction plus a rank
at most $k$ matrix of norm at most $B_0^2/u$. All but at most
$k$ singular values are at most one. This proves (5) by
$\log(1+x)\le x$. The bound includes the [terminal update](terminal_normalization_equivalence.md)
at $m=0$ with the prescribed contact scalar kept separately.
The extensive first term still diverges and (5) makes no estimate
on the complement of $\mathcal G$.

[Exact checks](check_overlap_path_floor_dec20.py) cover block
elimination, scaling, singular floors at zero, the free count
integration and finite-rank factors.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
