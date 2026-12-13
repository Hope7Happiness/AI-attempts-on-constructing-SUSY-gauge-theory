# Sharper mass response on the original overlap probabilities

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **4bad2d64ec7c281518b6a2f71ac36542a392dacb**.

## 1. Positive probes and the absolute trace

Use [smooth comparison (1)–(4)](overlap_smooth_comparison_dec13.md)
**9b8bbe1a05da673b9970fdedb3d1eff6c04439f8** with its common event, $N=32\cdot3^i$,
$V=N^4$, $\beta/\log N$ in a fixed compact positive
interval and $u_0=\sqrt{\log\beta/\beta}$.
Use $B=D^\dagger D$ for the full adjoint half overlap
with the original smooth gauge collar and positive
Majorana exponent. Links and spatial spin are periodic,
time spin antiperiodic. All estimates in §§1–2 hold on
the event and in mean absolute error in any sea law at
mass in $[0,1]$, any coefficient law through $j_{\rm f}(1/2)$
and the original massless terminal top in its own units.
Take the test mass $0<m\le1$ independently.

For the kernels and normalized trace
$\mathcal R_r(m),G_{r,m}(z),R_r(m^2)$ of
[repeated grid §§1,4](overlap_repeated_grid_dec13.md)
**72420379ee90bc858577f7dc324f4e67d392bc9e**, namely the matrix, the scalar free
Fourier coefficient and the trace divided by $4V$
of the $r$th power of $(1-B)[B+m^2(1-B)]^{-1}$,
put $\lambda=m/\sqrt r$. For all integers $r\ge2$,

$$
 \boxed{\begin{aligned}
 &r^2m^{2r-4}\sup_z\frac1V\sum_{x\ {\rm sites}}
     \|\mathcal R_r(m)(x+z,x)-\eta(x,z)P(x+z,x)G_{r,m}(z)\|_1\\
 &\hspace{25mm}\le C\left[u_0/\lambda+(u_0/\lambda)^4\right],\\
 &r^2m^{2r-4}|R_r(m^2)-R_{r,\rm f}(m^2)|
              \le C\left[(u_0/\lambda)^2+(u_0/\lambda)^4\right].
 \end{aligned}}                                                       \tag{1}
$$

Here subscript $\mathrm f$ means the full free thermal grid,
$\eta$ the seam sign, $P$ the ordered adjoint transport
times spin identity, with all centered displacements
and block trace norms. The constants are independent
of the order.

At the first power and for the inverse of
$B_m=B+m^2(1-B)$, put

$$
             e(m)=u_0^2\log\frac{2}{\max(m,u_0)}+\frac{u_0^4}{m^2}.
$$

Then

$$
 \boxed{\begin{aligned}
 |R_1(m^2)-R_{1,\rm f}(m^2)|
        +V^{-1}|\operatorname{Tr}(B_m^{-1}-B_{m,\rm f}^{-1})|
                &\le C e(m),\\
 \sup_z\frac1V\sum_{x\ {\rm sites}}
     \|\mathcal R_1(m)(x+z,x)-\eta(x,z)P(x+z,x)G_{1,m}(z)\|_1
                &\le C(u_0+u_0^4/m^2).
 \end{aligned}}                                                       \tag{2}
$$

The kernel bound also holds for $B_m^{-1}$ and its own
free kernel. The previous [two-sided comparison (1)](overlap_two_sided_counts_dec13.md)
**0eeb6135d6be34c96628ee3cb760d2d26f2ae571** has
$(\log\beta)^3/\beta+(\log\beta)^4/(\beta^2 m^2)$.
In (2) the two terms are bounded by
$C[(\log\beta)^2/\beta+(\log\beta)^2/(\beta^2m^2)]$.
At the physical probe $m=1/N$ the second term still grows.

## 2. Scalar derivative bounds and the low interval

For $r\ge2$ write $d=v+m^2(1-v)$, $p=m^2(1-v)/d$,
$g(v)=\lambda^{-4}p^r$, $0\le v\le1$.
We claim for $k=0,1,2$,

$$
                 |g^{(k)}(v)|\le C(\lambda^2+v)^{-2-k}.              \tag{3}
$$

Indeed $p'=-m^2/d^2$, $p''=2m^2(1-m^2)/d^3$,
and $p d=m^2(1-v)\le m^2$. Differentiating gives

$$
 |g^{(k)}(v)|\le
 C\lambda^{-4-2k}(m^2/d)^{2k}p^{r-k}
 \le C'\lambda^{-4-2k}(1+v/m^2)^{-r-k}.
$$

For the term with $p''$, use $r\le r^2$ and $pd\le m^2$.
At the endpoint with exponent zero use $p^0=1$.
The second inequality uses $p\le(1+v/m^2)^{-1}$
and $d\ge(v+m^2)/2$. In $(1+y/r)^{r+k}$ the
coefficient of $y^{k+2}$ is at least $1/[2(k+2)!]$:
the factors in the numerator range from $r-1$ to
$r+k$. Together with the constant term and
$y=v/\lambda^2$ this proves (3).

For $\lambda\ge u_0$ apply smooth comparison with
$h=\lambda$, $D_t=Ct^{-4}$ by (3). The two scale
sums cost $C/\lambda$ and $C/\lambda^2$ respectively.
For $\lambda<u_0$ repeated grid (1) suffices even
after tracing, since $(u_0/\lambda)^{1/3}\le(u_0/\lambda)^4$.
This proves (1), including zero quartets with eigenvalue
$m^{-2r}$ before rescaling.

For $r=1$ use $g(v)=(1-v)/d$ or $1/d$. The first
two derivatives of these functions and the functions
themselves satisfy $|g^{(k)}(v)|\le C(m^2+v)^{-1-k}$
by the same bound on $d$. For $m\ge u_0$ take $h=m$
and $D_t=Ct^{-2}$. The kernel sum costs a constant
and the trace sum costs $C\log(2/m)$. For $m<u_0$
compare to the value at $u_0$. The scalar change is
nonnegative, bounded by $1/m^2$ everywhere and by
$u_0^2/v^2$ for $v>0$. The full count in
[all ranks §4](overlap_all_rank_inverse_dec13.md)
**225d9ac643890565229223ee7e157bb6db3b8901** gives cost $C u_0^4/m^2$ per site
through $\sqrt v=u_0$ and $C u_0^2$ on each dyadic
band above it, by taking the trace of the positive
change. The same holds on the free grid. These trace
norms also control the translated blocks in (2) by
smooth comparison §4. Finally
$u_0^2\log(2/u_0)\le C u_0$. This proves (2) in all
the stated laws with the exceptional probability
already included in the input estimates.

For example at $q=(\log\beta)/\sqrt\beta$ the
absolute error in [the finite lattice subtraction (2)–(3)](overlap_logarithmic_finite_part_dec13.md)
**4ad3e86fccb716f56769eb9e0758be0626cf0be3** at fixed $z$ is now at most
$C_z/\sqrt{\log\beta}$, and after taking the normalized
trace at zero at most $C/\log\beta$. The free errors
$q^2\log(2/q)+(Nq)^{-1}$ are absorbed. The latter
comparison retains the constant
$3B(0)-3\gamma/\pi^2$ in the notation of that note.

## 3. Integrated pressure between two positive masses

Use [coefficient laws §1](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**. Write
$Z_m$ for the original partition and $p_{m,\rm f}$ for
the free Pfaffian. On this finite lattice the field
polynomial is the product of $v_i+m^2(1-v_i)$ over all
$3V$ quartets. At squared mass $x>0$ its logarithmic
derivative is exactly $V R_1(x)$, including $1/x$
per zero quartet. Hence

$$
 \frac1V\frac{d}{dx}\log\frac{Z_{\sqrt x}}{p_{\sqrt x,\rm f}}
            =\mathbb E_{\sqrt x} R_1(x)-R_{1,\rm f}(x).
$$

Apply (2) under the matching sea law at each $x$.
For $0<a\le b\le1$ in mass units,

$$
 \boxed{\displaystyle
 \frac1V\left|\log\frac{Z_b\,p_{a,\rm f}}{Z_a\,p_{b,\rm f}}\right|
 \le C\left[
 u_0^2(b^2-a^2)\log\frac{2}{\max(b,u_0)}
                          +u_0^4\log(b/a)\right].}                 \tag{4}
$$

Indeed with $x=b^2 y$ the excess of the logarithm over
its value at $b$ is at most $\tfrac12\log(1/y)$.
The mean of $\log(1/y)$ on any interval $[c,1]$
with $0\le c<1$ is at most its mean one on $[0,1]$.
The pole integrates to $2\log(b/a)$. For masses
in $[N^{-d},u_0]$ with fixed $d>0$ the pole term in
(4) is bounded by $C_d u_0^4\log N$. This still gives
an extensive loss before division by volume. Equation
(4) does not take $a$ to zero or upper bound the
susceptibility in vacuum units.

[Exact checks](check_overlap_sharp_response_dec13.py)
test the uniform derivatives, full repeated endpoints,
gauge mixtures, pressure differentiation and scale sums.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
