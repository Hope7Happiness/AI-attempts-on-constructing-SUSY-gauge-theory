# Local changes of the original gauge action in the Majorana integral

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **287c3079a6ded46bd4c71e432f8da23c6c810fdc**.

Use $N=32\cdot3^j$, $V=N^4$, periodic gauge links and spatial spin,
antiperiodic temporal spin, the [full Wilson gap](gauge_weight.md)
and the [half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
$D=(1+\mathrm{chir}\,\mathrm{sign}(H))/2$.
Let $D_m=m+(1-m)D$ for $0\le m\le1$, with
$p_m=|\det D_m|^{1/2}$ the original oriented Majorana weight.
Write $d\mu_\beta$ for product Haar times the full gauge product,
$Z_m=\int p_m\,d\mu_\beta$, $0\le\beta\le C_0\log N$.
All statements below concern sufficiently large $N$.

## 1. A local tail with frozen exterior

For a mask $M$ of $k\ge1$ distinct positive links let $S_M$ be the
negative log of just the incident gauge factors, with the fixed
maximum subtracted from the log of each factor before negation.
Thus, writing $\theta_f$ for the fundamental angular distance from
the identity of the plaquette $U_f$, and $w$ for the original bump
convolution,
$$
 S_M(U)=\sum_{\substack{f\cap M\ne\varnothing\\
                       \mathrm{incident\ faces}}}
    \left[\beta(1-\cos\theta_f)+\log\frac{w(1)}{w(U_f)}\right].
$$
A face touching several links of $M$ occurs once. Work on positive
gauge support. Put $\theta_*=2\arcsin(1/480)$ and
$s_f=\cos\theta_f-\cos(2\theta_*)$ as in
[the word metric (1)](overlap_collective_metric_dec19.md).
Fix $B>0$. A trial filling $Y$ agrees off $M$ with $U$, differs on
each link by fundamental angle at most $1/58$, and has
$s_f(Y)\ge N^{-B}$ on every incident face. Let $L_M(U)$ be the
minimum of $S_M(Y)$ over these trials, $+\infty$ if there are none.
It depends only on the incoming links on incident faces.
Compactness and the closed inequalities give measurability by
projection of compact sublevels.

Fix $A>0$. With $t\ge0$, on every exterior fiber of positive
normalization the following unconditioned-in-the-fiber ratio holds,
where $\mathbb P_m$ has density $p_m\,d\mu_\beta/Z_m$ and
$\sigma_{\min}$ denotes the least singular value:
$$
 \boxed{\displaystyle
  \mathbb P_m\!\left\{\sigma_{\min}(D_m)\ge N^{-A},\
     S_M-L_M> C_{A,B} k(1+\log N)^3+t
                 \ \middle|\ U_{M^c}\right\}\le e^{-t}.}             \tag{1}
$$
Here $C_{A,B}$ can also depend on $C_0$. There is no condition
on the singular values at the minimizing field. The only regularity
test in (1) is inside the numerator event. At $m\ge N^{-A}$
even that test is automatic by the circle identity. At $m=0$
the assertion alone gives no control over the remaining part of
the fiber.

## 2. The determinant on complex rays

Take any incoming field in the singular-value test and
$X_e$ in the fundamental Lie algebra, zero outside $M$,
with $\|X_e\|\le1/55$. Use $U_e(z)=\exp(zX_e)U_e$, with inverse
transport on the backward hop and the adjoint representation
continued complex linearly. For $|z|\le3/2$ the Wilson stencil gives
$$
 \|H(z)-H(0)\|\le8(e^{3/55}-1)
      \le 8(3/52)=6/13<1/\sqrt2,\qquad
 \operatorname{rank}(H(z)-H(0))\le24k .                              \tag{2}
$$
Indeed the adjoint generator has norm at most $2\|X_e\|$,
the eight projected shifts have coefficient norm one, and the
range lies at the two endpoints per changed link. The scalar
inequality uses $e^x\le(1-x)^{-1}$ for $0\le x<1$.

The spectrum of the incoming Hermitian $H(0)$ lies on the two
bands $1/\sqrt2\le|\lambda|\le13$. Use the positive rectangle
with real coordinates $0,14$ and imaginary coordinates $-1,1$.
On it the distance to both bands is at least $1/\sqrt2$.
The same strict resolvent margin above $6/13$ holds on a fixed
neighborhood of its edges. By Neumann inversion the contour
projection for $H(z)$ is holomorphic in an open neighborhood of
the closed $z$ disk. The positive projection minus half the
identity in the half-overlap formula continues $D_m$ there.
This construction does not require the real segment to remain
inside the gauge support.

In decreasing order of singular values one has
$$
              \sigma_i(D_m(z)-D_m(0))\le C e^{-c(i-1)/k}.             \tag{3}
$$
Indeed each integrand of the difference of the projections has
the resolvent identity with $H(z)-H(0)$ between the two
resolvents. It has rank at most $24k$ and bounded norm in
the indicated neighborhood. Subdivide the four edges into a
fixed number of intervals of half-length less than half the
available analytic radius. The Taylor polynomial about each
midpoint of degree $n-1$ has uniform error $C2^{-n}$ by Cauchy.
Use $n$-node Gauss integration on each interval, exact on this
polynomial, with positive weights summing to the interval length.
The quadrature of the actual integrand has rank at most $Ckn$
and error at most $C2^{-n}$ in norm. The singular-value
min–max bound proves (3), including the uniformly bounded
initial terms. No Hermitian spectral expansion for complex
$z$ has been used.

Set $f(z)=\det(D_m(0)^{-1}D_m(z))$. Then $f(0)=1$ and
$$
 \log|f(z)|\le
 \sum_{\substack{1\le i\le12V\\\mathrm{singular\ slots}}}
       \log(1+C N^A e^{-c(i-1)/k})
                  \le C_A k(1+\log N)^2 .                           \tag{4}
$$
The first inequality follows by the singular-value bound for a
determinant of identity plus a perturbation. Split the sum
after $\lceil C'_A k(1+\log N)\rceil$ terms and bound the remaining
geometric tail by $C k$. The dimension of the original matrix
does not multiply the right side.

## 3. Integration near a trial filling

Write $K=C_A k(1+\log N)^2$ for (4). For $0<a\le1/4$ the
argument of [the pressure ray estimate (3)](massless_relative_pressure.md)
gives
$$
       \frac1a\int_{1-a}^1 |f(u)|^{1/2}\,du
                        \ge e^{-C K(1+|\log a|)}.                   \tag{5}
$$
In detail Jensen at a zero-free circumference with radius between
$7/5$ and $3/2$ counts at most $K/\log(21/20)$ zeros in
$|z|\le4/3$. Remove all zeros inside a zero-free circumference of
radius $R\in(5/4,4/3)$ with factors $R(z-v)/(R^2-\bar v z)$
for each zero $v$ including multiplicities. The quotient has
modulus at least one at zero and at most $e^K$ on the circle.
Apply Harnack to $K$ minus its log modulus to get a lower bound
$-8K$ for the log modulus on $[0,1]$. Each factor there has
modulus at least $|u-\operatorname{Re}v|/3$. Its mean log on the
interval is at least $\log a-1-\log6$ by direct integration,
minimized for the real part at the midpoint. Jensen for the
exponential proves (5). This retains the square root and allows
real zeros.

For an incoming $U$ with a trial, take a minimizer $Y$ and
$a=N^{-2B-2}$. Allow endpoints $Y'$ on the product of the
angular balls of radius $a$ about $Y_e$ for $e\in M$.
Use $X_e=\log(Y'_e U_e^{-1})$ in the small angular chart.
For large $N$ these obey (2). At $1-a\le u\le1$ the motion is
within $2a$ per link of $Y$. All incident face margins stay
at least $N^{-B}/2$ along the short comparison from $Y$.
By [the derivative bound (1)](sewn_gauge_surface_probability.md)
and the simple zero of the cosine margin at $2\theta_*$,
$$
             S_M(U(u))\le L_M(U)+ C k a(\beta+N^{2B})
                           \le L_M(U)+C k .
$$
The exterior faces do not move. At fixed $u$ the map from $Y'$
to $U(u)$ is injective and its Haar Jacobian on each link is
$u[\sin(u|X_e|)/\sin|X_e|]^2\ge u^3$, with the continuous
value at zero. Each endpoint ball has Haar mass at least $c a^3$.

Let $J_M$ be the integral of $e^{-S_M}p_m$ in product probability
Haar on the $k$ links at the fixed exterior. For each $u$ restrict
that integral to the indicated images, then average over the
interval. The real determinant modulus to power one half on the
images is the original Pfaffian. By (5) and the endpoint volumes,
$$
           J_M\ge p_m(U)\,
              \exp[-L_M(U)-C_{A,B} k(1+\log N)^3].                  \tag{6}
$$
No measurable choice of minimizer enters the integral over inputs.
On the event of (1) we therefore have
$e^{-S_M(U)}p_m(U)\le e^{-t}J_M$ pointwise. Integration proves
(1), also after averaging the exterior under its true marginal.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
