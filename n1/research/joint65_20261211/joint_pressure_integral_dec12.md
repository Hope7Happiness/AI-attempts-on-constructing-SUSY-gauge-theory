# The first Wilson–Majorana pressure correction and a sharper massless overlap estimate

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C14 and C18. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **9cc248044e78044d4f25d7c2b365d0b67b80a875**.
[Real Wilson comparison (2)](wilson_quartic_dec12.md)
**05657d7bbbc9fd9a480c0a0f13ba5994e53fe8c4**.
[Local overlap expansion](overlap_quadratic_pressure_dec12.md)
**16ec45c23aa836428c0f20e2c5e948104ce7c4ae** and
[Gaussian integral](overlap_pressure_integral_dec12.md)
**f6a299f7ee20a7e17f70c601d8e456318fc0f54c**.

## 1. Both original pressures

Keep the [two thermal laws of §1](joint_degree_law_dec12.md),
$V=N^4$, $\beta/\log N$ in a compact positive interval.
Use the respective pure probability $\mathbb P_{\rm g}$,
pure integral $Z_{\rm g}$ and original signed or nonnegative
Majorana integral $Z_m$. The free Pfaffian $p_{m,\rm f}$
uses the original orientation and the same mass. Put
$\epsilon=1/220$. All estimates below hold for sufficiently large $N$.
For any fixed $M>0$ and fixed $m_1>0$,

$$
 \boxed{\left|\frac{\beta}V
       \log\frac{Z_m}{Z_{\rm g}p_{m,\rm f}}-a(m)\right|
                          \le C\beta^{-\epsilon} .}                  \tag{1}
$$

Here $a(m)$ is the route's own convergent momentum
integral below. The ranges are

* Wilson, every sufficiently large integer period, $-M\beta^{-1/4-1/440}\le m\le m_1$,
  negative exponent and division by the charge Pfaffian.
* Overlap, $N=32\cdot3^j$, $0\le m\le1$, original collar,
  half overlap and positive exponent.

For each fixed $p\ge1$ the clipped product $C_m(u)$
at $u=\beta^{-1}$ satisfies on those domains

$$
 \boxed{0\le\frac1V\log\mathbb E_{\rm g}
        \left(\frac{Z_{\rm g} C_m(u)}{Z_m}\right)^p
                       \le C_p\beta^{-1-\epsilon}.}                 \tag{2}
$$

The lower bound is Jensen and $C_m(u)\ge |p_m|$ fieldwise.
For the clipped pressure alone, with no signed denominator,
we will prove on **every** fixed compact Wilson interval
$J\Subset(-1,\infty)$ and on the entire overlap interval

$$
 \left|\frac\beta V\log\mathbb E_{\rm g}
     \left(\frac{C_m(u)}{p_{m,\rm f}}\right)^p-p\,a(m)\right|
                              \le C_p\beta^{-\epsilon}.              \tag{3}
$$

The extension in (3) does not assert a signed expansion
at the fixed negative endpoint of the Wilson Ward search.

## 2. The Wilson integral

Here $p$ denotes a thermal momentum and $q$ a periodic
gauge momentum as in [the two grids (1)–(4)](overlap_pressure_integral_dec12.md).
For Wilson put direction zero in the thermal slot.
Define $\lambda(q)=\sum_{\mu\ \mathrm{axes}}|e^{iq_\mu}-1|^2$,
$p'=p+q$ modulo $2\pi$ and $P_\mu^\pm=(1\pm\gamma_\mu)/2$
in the [canonical stencil (1)–(2)](../stage30_20261124/wilson/ward/current_and_ward.md).
In the original quaternion variables the adjoint generator
is $L_j=\operatorname{ad}(-i\sigma_j)$ for each Pauli
matrix, $\operatorname{tr} L_j^2=-8$. Use

$$
 \begin{aligned}
 A(p)&=\mathrm{chir}\left[4+m-\sum_{\mu\ \mathrm{axes}}
              (P_\mu^-e^{ip_\mu}+P_\mu^+e^{-ip_\mu})\right],&
 G(p,t)&=(A(p)-it)^{-1},\\
 V_{\mu j}(p',p)&=\mathrm{chir}
     (-P_\mu^-e^{ip_\mu}+P_\mu^+e^{-ip'_\mu})L_j,&
 W_{\mu j}(p)&=\mathrm{chir}
     (-P_\mu^-e^{ip_\mu}-P_\mu^+e^{-ip_\mu})L_j^2 .
 \end{aligned}                                                       \tag{4}
$$

The positive shift in the forward hop acts by $e^{ip_\mu}$.
The backward link is differentiated at $x-\hat\mu$ with
the negative generator, giving $-e^{-ip'_\mu}L_j$
before the stencil coefficient. Both second derivatives
have the same generator square and zero total momentum.
For one color and axis suppress those labels on the vertices
inside the trace. Put

$$
 \begin{aligned}
 J_m(p,q,t)&=\operatorname{Re}
   \sum_{\substack{\mu\ \mathrm{axes}\\ j\ \mathrm{colors}}}
    \operatorname{tr}_{\rm spin,color}
       \left[G(p,t)W(p)-G(p,t)V(p,p')G(p',t)V(p',p)\right],\\
 a_N(m,t)&=\frac1{4V^2}
    \sum_{p\ \mathrm{thermal}}
    \sum_{\substack{q\ \mathrm{periodic}\\q\ne0}}
                           \frac{J_m(p,q,t)}{\lambda(q)},\\
 a(m)&=\frac14\int_{[-\pi,\pi]^4}\frac{d^4q}{(2\pi)^4}
               \int_{[-\pi,\pi]^4}\frac{d^4p}{(2\pi)^4}
                           \frac{J_m(p,q,0)}{\lambda(q)} .
 \end{aligned}                                                       \tag{5}
$$

For overlap keep exactly [its vertices (1)–(5)](overlap_pressure_integral_dec12.md),
including the two terms in the second Riesz derivative.

To derive (5) take the real link Gaussian $X$ of
[the local expansion §1](overlap_quadratic_pressure_dec12.md)
with independent axis and color labels and scalar
inverse Laplacian on nonconstant modes. Its link logarithm
is $-i\boldsymbol X\cdot\boldsymbol\sigma$. With $A=\mathrm{chir}\,D_m$
on the full grid and $F(t)=\tfrac14\operatorname{Tr}\log(A^2+t^2)$,
differentiate at zero on the ray $\exp(zX)$. Put $G=(A-it)^{-1}$
there. Then on either route

$$
 \frac1{2V}\mathbb E_X F''(t)
   =\frac1{4V}\operatorname{Re}\mathbb E_X\operatorname{Tr}
        (G A''-G A' G A')=a_N(m,t).
$$

Primes differentiate in $z$. Indeed
$F(t)=\frac12\log|\det(A-it)|$ for real $z$.
Each pair of Fourier insertions contributes
$1/(V\lambda(q))$ at opposite nonzero momenta, including
the self-opposite ones. The covariance kills the
constant and unmatched labels. The free grid lower
bound by $c_J|p|$ holds with the same thermal distance
on both parities, and all Wilson vertices and their
first derivatives are bounded. Thus [the pole proof §2](overlap_pressure_integral_dec12.md)
applies also to (4)–(5) without a contour. Explicitly,
a differentiated mixed pole costs at most
$C |q|^{-2}|p|^{-2}|p+q|^{-1}$ or its interchange
for the mass and shift derivatives. Use Hölder with
the bounded third inverse moments in $p$ and then the
second inverse moment in $q$. Cutting at $N^{-1/20}$
around all three poles costs $C N^{-1/20}$ and the
Lipschitz error on the rest costs $C N^{-3/4}$ as there.
This gives absolute convergence and

$$
 |a_N(m,t)-a(m)|\le C(t+N^{-1/20}),\qquad
              |a(m)-a(m')|\le C|m-m'|                                \tag{6}
$$

on the stated compact intervals for $0<t\le1$.

## 3. From the local coefficient to the clipped density

Return to $u=\beta^{-1}$, take $t=\beta^{-1/220}$,
$l=\lfloor\beta^{1/200}\rfloor$ and let
$\ell=\lfloor\beta^{1/12}\rfloor$,
$\eta=(1+\log\beta)/\ell$. Fix the mass. Off a set
of pure probability at most $e^{-c V\beta^{-99/100}}$,

$$
 \boxed{\left|\log\frac{C_m(u)}{p_{m,\rm f}}
                 - V a_N(m,t)/\beta\right|
                      \le C V\beta^{-1-\epsilon}.}                  \tag{7}
$$

We give the changes to the [local expansion §§2–4](overlap_quadratic_pressure_dec12.md)
in detail since both the radius and the operator are used.

First the [joint count](joint_projected_residual_dec12.md)
bounds the nonnegative difference $F(u)-\log C_m(u)$
by $C V(u^2+\beta^{-4/3})$. Each singular value at most
$u$ costs at most $\log(2)/4$ in that difference, and
each above $u$ costs at most $u^2/(4\sigma^2)$.
Sum on dyadic bands using the full count
$C V(h^4+\beta^{-4/3})$ up to $h=1$ and the dimension
thereafter. The free difference $F_{\rm f}(u)-\log p_{m,\rm f}$
costs at most $C V u^2$ by the free reciprocal second
moment. Apply [the opposite-shift subtraction (2)](joint_two_sided_trace_dec12.md).
Together these yield

$$
 \left|\log\frac{C_m(u)}{p_{m,\rm f}}-F(t)+F_{\rm f}(t)\right|
       \le C V\left(t/\beta+\beta^{-4/3}(1+\log\beta)\right) .       \tag{8}
$$

The excluded pure probability here is at most $e^{-V\beta^{-2/3}}$.
The subtraction retains the entire extensive free term.

Next the diagonal block trace of $\log(A^2+t^2)/4$
has the locality and Taylor estimates of §2 of the
local expansion on both routes. On Wilson, exponential
conjugation at rate $b$ costs $C_J b$ directly by the
eight unitary hops. The changed stencil of fields
agreeing in the cube is supported at distance at
least $l$ at both ends, up to one step. The complex
variation of $A$ from free has norm at most
$C_J\|Y\|_\infty$ for small link logarithms $Y$, using
inverse reverse hops. Thus the two resolvents at
height $s\ge t$ in that proof cost $2/s$ after a
weight of rate $c\min(s,1)$ and a perturbation
$\|Y\|_\infty\le c t$. Integrate their difference as
there and apply Cauchy. The same simultaneous
color invariance kills the linear term. The Wilson
upper spectral bound is $8+|m|$ in place of one,
so the diagonal log cost is still $C_J(1+\log\beta)$.
No sign or gap on the actual Wilson field is used.

Use [the face tail (4)](overlap_physical_tails_dec12.md)
with the constant collar on Wilson. Positivity of
the pure scalar transfers and Schatten Hölder apply
at any integer period. Thus (3) of the local expansion
uses the same exception $e^{-c V\beta^{-99/100}}$
for both routes. With scaled face threshold
$\beta^{1/20}$ the number of bad centers is at most
$C V l^4\beta^{-99/100-1/20}$. At all other centers
the tree logarithms are within $C l\beta^{-19/40}$
of zero, hence $o(t)$. Their linearization, the
comparison field and the quadratic form $Q_y$ in
(4)–(6) there use only the internal face fillings.
The operator norm of $Q_y$ is at most $C l t^{-2}$.

For the centered sum of these quadratic forms use
[the pure exponential comparison (2)](overlap_low_pressure_dec12.md)
with $M=C l^5 t^{-2}$. Its proof also applies at the
present larger radius. Indeed it requires that a patch
be retained under translation with fraction at least
$1-C l/\ell$, that each face have incidence at most
$C l^4$ and that $l^2\le\ell$ when absorbing the
rebasing error $C |z| M l/\ell$ into
$C(1/\ell+|z|^2 M^2)$ for tilt $z$. All three hold.
The open comparison (2)–(4) of [the pure chart proof](creutz_response_dec12.md)
works with collar one, and its partition into intervals
in $[\ell,2\ell]$ imposes no divisibility condition.
The open and periodic curls differ only at $C V/\ell$
boundary rows and columns in the rank comparison.
This proves the same centered estimate outside pure
cost $e^{-V\eta}$ by taking both tilts of size
$\sqrt\eta/M$ and a sufficiently large threshold.

For clarity, the resulting errors per site **before**
multiplication by $\beta$ are bounded by the sum of

$$
 \begin{aligned}
 &C t^{-C}e^{-c t l}
   +C(t^{-3}l^3+t^{-2}l^4)\beta^{-57/40},\\
 &C l^4(1+\log\beta)\beta^{-99/100-1/20}
   +C\beta^{-1-99/100}l^9 t^{-2},\\
 &C\beta^{-1} l^5 t^{-2}\sqrt\eta .
 \end{aligned}                                                       \tag{9}
$$

The lines are the good-center expansion, discarded
diagonals and restored bad-center quadratics, and the
centered comparison respectively. The Gaussian replacement
in §4 of the local expansion also applies to Wilson by
the complex resolvent estimate above. The tree change
at the center acts by a similarity, and the derivative
of its logarithm is the same linear filling of the
Gaussian curl. The Gaussian maximum squared has mean
at most $C(1+\log V)$, so the additional error is a
polynomial in $\beta$ times $e^{-c t l}$. Since
$1/200>1/220$, $99/100+1/20-4/200>1+\epsilon$ and
$1/24-5/200-2/220>\epsilon$, (9) costs at most
$C\beta^{-1-\epsilon}$. Together with (8) this proves (7).

## 4. Integration, the Wilson sign and the massless overlap

For every fixed $p\ge1$ the log moment of order $2p$
of $C_m(u)/p_{m,\rm f}$ in the pure law is at most
$C_p V (1+\log\beta)^2/\beta$ by the fieldwise
[comparison (2)](transported_resolvent_dec12.md)
and the pure tilt as in [the degree proof (3)](joint_degree_law_dec12.md).
The fixed multiplier $2p$ is absorbed into the small
energy tilt. Thus Cauchy–Schwarz bounds the exceptional
part of the $p$ moment by $e^{-c' V\beta^{-99/100}}$.
The main exponent in (7) costs $C_p V/\beta$ by (6).
Integrate (7) on its good set, using that this set
has probability at least $1/2$ for the lower bound.
This proves (3) by (6).

On Wilson, for $m\ge u$ we have $C_m(u)=P_m$ by
accretivity and positive orientation. For the remaining
range take $a=\max(\beta^{-1/3},|m|)\ge u$. By
[the quartic estimate (2)](wilson_quartic_dec12.md),

$$
 0\le\frac1V\log\frac{\int C_m(u)\,d\mu_\beta}{Z_m}
   \le C a^4(1+\log(1/a))^2
   \le C_M\beta^{-1-\epsilon}
$$

since $4/440>\epsilon$. The estimates for $a$ are
uniform on these shrinking intervals, equivalently
by selecting any violating sequence. This proves
the required Wilson lower bound with the true sign.

On overlap use the original [uncapping event (1)](overlap_large_frames_dec12.md).
Its probability is at least $\exp(-C V\beta^{-51/50})$
and $\log(C_m(u)/p_m)\le C V\beta^{-51/50}$ there.
Intersect it with (7). The intersection retains at
least half this probability since $51/50>99/100$.
Integrating there gives the required lower bound
since $51/50>1+\epsilon$, even at $m=0$. The upper
bound is (3) at $p=1$. This proves (1), and substitution
in (3) proves (2). Each comparison here uses its own
pure partition.

In [the overlap degree limit (4)](joint_degree_law_dec12.md)
the last sufficient condition for replacement by the
physical divisor is now $\beta^{-1-1/220}=o(t^4)$
by (2), with $t$ denoting the variable spectral radius
there. The log cost in (2) remains extensive. It leaves
the bounded physical terminal ratio unresolved.

[Finite checks](check_joint_pressure_integral_dec12.py)
verify the two Wilson insertions, the Majorana factor,
the subtraction and all error powers.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
