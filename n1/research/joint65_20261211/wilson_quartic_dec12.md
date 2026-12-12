# A fourth-order comparison across the signed Wilson interval

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 and C18 at the B08 interface. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **9cc248044e78044d4f25d7c2b365d0b67b80a875**.
[Signed anchor](wilson_signed_comparison_dec12.md)
**cc081c029e029bc863b06ce40eb4480b15935abf**.
[Change of threshold in the strip estimate](joint_degree_law_dec12.md)
**c2b816fc45a5525e8c9d244eb85c8acbcc54eab2**.
[Real convex extrapolation](wilson_ward_response_dec12.md)
**6fd6e9e48c733565ba16530e9774ee13136c2b85**.

## 1. The original signed divisor

Take the [canonical thermal Wilson measure](wilson_signed_comparison_dec12.md)
at every integer side $N$, $V=N^4$, $\beta=4/g^2$
with $\beta/\log N$ in a fixed compact positive interval.
Retain the negative Majorana exponent and division by
$\operatorname{Pf}(C)$, periodic gauge and spatial variables
and the antiperiodic spin seam in time.
Use $P_z$, $Z_z=\int P_z\,d\mu_\beta$ and the clipped
product $C_z(a)$ at constant additive mass $z$, allowing
complex $z$. Thus $C_z(a)$ is the maximum of $a^k W_k$
over all degrees with $W_k$ the undivided maximum on
$2k$ unit rows. Write $f(m)=\log P_m(1)$ at real mass,
and let $f_a(z)$ denote its Taylor polynomial of degree
four about $a$. All derivatives in this polynomial
are additive mass derivatives.

Use positive $a=a_N\to0$ with $q=\beta^{-1/3}\le a$
and write $\ell=1+\log(1/a)$. The following estimates
hold with fixed constants for all sufficiently large $N$.
For every fixed $p\ge1$, in the positive probability
$d\mathbb P_a=P_a\,d\mu_\beta/Z_a$,

$$
 \boxed{
 \log\mathbb E_a\left[
  \left(\sup_{|z|\le32a}
     \frac{C_z(a)}{P_a}\exp[f(a)-\operatorname{Re} f_a(z)]
  \right)^p\right]\le C_p V a^4\ell .}                              \tag{1}
$$

For every real $|m|\le a$,

$$
 \boxed{\begin{aligned}
 \left|\log(Z_m/Z_a)-f(m)+f(a)\right|&\le C V a^4\ell^2,\\
 0\le\log\frac{\int C_m(a)\,d\mu_\beta}{Z_m}&\le C V a^4\ell^2,\\
 \left|\partial_m\log Z_m-f'(m)\right|&\le C V a^2\ell .
 \end{aligned}}                                                       \tag{2}
$$

In particular at $a=q$ these bounds hold through negative
mass $-\beta^{-1/3}$, without a divisibility restriction.
The [smaller-radius signed estimate](wilson_signed_comparison_dec12.md)
still gives a better price deep inside this interval.
Neither estimate makes the cost bounded as $N$ grows.

## 2. Real spectral estimates at two exceptional probabilities

Let $G=D_W(a)^{-1}$ and use $\|G\|\le1/a$ everywhere.
By [the all-field heat count and (6)](wilson_signed_comparison_dec12.md)
the full count $K_h$ of singular values of $D_W(a)$
at most $h$ is bounded by $C(1+Vh^2)$, with
$\|G\|_1\le C V$ and
$\|G\|_{\rm HS}^2\le C V\ell$. Here and below
$Va^4$ tends to infinity. For $v=a$ or $v=\sqrt a$
use the numerical parameter $\widehat\beta=v^{-3}\le\beta$
in the [strip event, §2](joint_degree_law_dec12.md).
That proof needs only the stated decrease of the scaled
strip variable, $\widehat\beta\to\infty$ and
$\widehat\beta\le C\log N$. Given any fixed $B>0$ there
is a set with complement of $\mathbb P_a$ probability
at most $e^{-B V v^2}$, on which

$$
 \begin{aligned}
 K_h &\le C_B V(h^4+v^4),\\
 \left|\frac12\operatorname{Tr}D_W(x)^{-1}-f'(x)\right|
 &\le C_B V(v^3\ell+v^4/a),\qquad a\le x\le2a .
 \end{aligned}                                                       \tag{3}
$$

Indeed use [the projected count (1)](joint_projected_residual_dec12.md)
and [the first trace estimate (1)](joint_two_sided_trace_dec12.md)
at shift zero, positive mass $x$ and spin multiplier
$\mathrm{chir}$. The strip event is common to all these
masses. For the probability change use $P_a=C_a(q^2)$
and (3) of the degree proof, increasing the pure
exception exponent first. Its log cost
$C V[(1+\log\beta)^2/\beta+q^8]$ is $o(Vv^2)$.

For $v=\sqrt a$, (3) gives the slope error $C_B V a$.
It also gives $\|G\|_{\rm HS}^2\le C_B V$ since
$\int_a^1 h^{-3}(h^4+a^2)\,dh$ is bounded.
For $v=a$, (3) gives a slope error $C_B V a^3\ell$ and

$$
             a^5\operatorname{Tr}|G|^5\le C_B V a^4 .               \tag{4}
$$

In fact the dyadic band $2^j a\le\sigma<2^{j+1}a$
costs at most $C_B V a^4\,2^{-j}$ for $j\ge0$.
At free links (4) follows from the [thermal count (2)](thermal_mass_response_dec12.md).

## 3. Every complex mass and every source degree

Write $\Delta=z-a$ for $|z|\le32a$. Fill the skew blocks
of $C D_W(z)$ below $a$ to height $a$ in a unitary
skew congruence, as in [the clipped proof §2](wilson_clipped_rows_dec12.md).
After removing charge this adds a matrix $E_z$ of norm
at most $a$. Its rank is bounded by $K_{34a}$ by
the singular-value perturbation bound. In particular
that rank is at most $C V a^2$ on all fields and
$C_B V a^4$ on the $v=a$ event. Put $Y=(\Delta+E_z)G$,
where $\Delta$ multiplies the identity. Then
$\|Y\|\le34$ and exactly

$$
          \log(C_z(a)/P_a)=\tfrac12\log|\det(1+Y)|.                  \tag{5}
$$

The all-field bound on (5) is $C V a$ from above by
$\log|1+w|\le |w|$ on each eigenvalue and
$\|Y\|_1\le34a\|G\|_1$. On the $v=\sqrt a$ event use
$\log|1+w|\le\operatorname{Re} w+|w|^2/2$ and the
Hilbert–Schmidt estimate of §2. The trace of $E_z G$
costs at most its rank since $\|E_z G\|\le1$. Thus

$$
    \log(C_z(a)/P_a)
       \le \operatorname{Re}(\Delta f'(a))+C_B V a^2 .               \tag{6}
$$

For $v=a$ use the polynomial
$T(w)=w-w^2/2+w^3/3-w^4/4$. For $|w|\le34$,

$$
            \log|1+w|\le\operatorname{Re}T(w)+C|w|^5 .
$$

Use the absolutely convergent series at $|w|\le1/2$
and a fixed upper bound elsewhere. The sum of fifth
powers of eigenvalue moduli is bounded by the fifth
Schatten power, by diagonal projection in a unitary
Schur triangularization. Diagonal projection is an
average of diagonal sign conjugations. Hence (4) pays
the remainder at cost $C_B V a^4$. Each difference of
powers $Y^j-(\Delta G)^j$, $1\le j\le4$, is a sum of
$j$ terms with a factor $E_z G$ and uniformly bounded
other factors. Their traces cost at most $C_B V a^4$
by rank. We have proved

$$
 \log(C_z(a)/P_a)
       \le \tfrac12\operatorname{ReTr}T(\Delta G)+C_B V a^4.         \tag{7}
$$

On the same event we next match the four coefficients
**together**. For a real $0\le h\le a/2$, the convergent
log series and positivity give

$$
 \log(P_{a+h}/P_a)
      =\tfrac12\operatorname{Tr}T(hG)+O_B(Va^4).
$$

Use (4) again. The polynomial has real coefficients
because $D_W(a)^*=\mathrm{chir}\,D_W(a)\mathrm{chir}$.
At the free field it equals $f_a(a+h)-f(a)$.
Integrating (3) from $a$ to $a+h$ gives

$$
 \left|\tfrac12\operatorname{Tr}T(hG)-f_a(a+h)+f(a)\right|
                    \le C_B V a^4\ell .
$$

Take $h/a=0,1/8,2/8,3/8,4/8$. Lagrange interpolation
of the polynomial of degree at most four in $h/a$
bounds its modulus on $|h/a|\le33$ by a fixed multiple
of the maximum at those five nodes. Apply the result
with $h=\Delta$ in (7). This gives the bound in (1)
on the $v=a$ event before taking the expectation.

For the other events,
$|f_a(z)-f(a)-\Delta f'(a)|\le C V a^2$ throughout
the disk. Indeed the free reciprocal second and third
moments are $O(V)$ and the fourth is $O(V\ell)$ by
the grid count and the gap $a$. Also $|f'(a)|\le C V$.
Thus after centering the all-field upper bound is
$C V a$ and (6) costs $C_B V a^2$. Choose first
$B_1>p C+1$ at $v=\sqrt a$. Then choose
$B_2>p C_{B_1}+1$ at $v=a$, using the centered
constant from (6). The first failure contributes at
most $e^{-Va}$, and failure of the second while the
first holds contributes at most $e^{-Va^2}$. The
supremum is measurable since the clipped product is
continuous on the closed disk. This proves (1).

## 4. Passing through negative real masses

Uniformly for real $|m|\le 4a$,

$$
                        |f(m)-f_a(m)|\le C V a^4 .                   \tag{8}
$$

Split the free thermal waves at $|p|=K a$ for a
large fixed $K$. On the upper band
$|(m-a)|\|G_{\rm f}(p)\|\le1/2$ by the free grid
bound and (4) pays the remainder. There are at most
$C_K Va^4$ waves in the lower band. The Taylor
increment on each costs at most a constant by
$\|G_{\rm f}\|\le1/a$. The actual difference of logs
costs at most $C_K[1+|\log(|p|/a)|]$ since the
singular values at $m$ lie between $c|p|$ and
$C_K a$ and those at $a$ between $a$ and $C_K a$.
Sum on the dyadic shells below $K a$ using the same
count. This proves (8).

Consider the entire function
$F(z)=(Z_z/Z_a)\exp(f(a)-f_a(z))$. It equals one
at $a$, and (1) implies $\log|F|\le M=C V a^4\ell$
on $|z|\le32a$, since $|P_z|\le C_z(a)$.
Consequently at most $C M$ zeros lie in $|z-a|\le12a$,
counting multiplicities. For $0<h<1/8$ and $|z|\le4a$,

$$
 \log |F(z)|\ge-C M(1+\log(1/h))
        \quad\text{outside disks of total radius at most }ha .      \tag{9}
$$

Indeed apply Jensen on radius $24a$. Divide by the
Blaschke factors on a radius in $(10a,12a)$ avoiding
all zeros on that boundary. The zero-free quotient has
log modulus at most $M$ and nonnegative at the center.
Harnack applied to the difference from $M$ gives lower
bound $-C M$ on $|z-a|\le5a$. Each removed factor has
modulus at least $|z-z_j|/(32a)$ there. Use [the ordered
distance covering §1](wilson_ward_relative_dec12.md)
on these zeros, which gives product at least
$(h/(96e))^n$ off those disks when there are $n$ zeros.
The argument uses just the disk upper bound and the
positive anchor at $a$. No Ward-polynomial witness
is needed for this partition estimate.

Set $\tau=\log(1+m)$ and denote the log partition
and free log as functions of $\tau$ by $p(\tau)$
and $f(e^\tau-1)$ respectively. The [positive transfer
coefficients](../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md)
give $p''\ge0$ and the free curvature in this variable
is bounded in magnitude by $C V$ by the thermal estimates.
For $|m|\le2a$, take $d=a^2$ and $h=a/128$. The
excluded logarithmic length on $|m|\le4a$ is at most
$4ha$. Thus there exists $y\in[\tau-d,\tau-d/2]$
where (9) holds. With $u=\tau-2d$ all points stay
inside that larger interval for sufficiently small $a$.
Convexity gives

$$
        p(\tau)\ge p(y)+\frac{\tau-y}{y-u}\,[p(y)-p(u)] .
$$

The ratio is in $[0,1]$. Use (9) at $y$, the disk upper
bound at $u$ and (8) at all three points. The free
interpolation error is bounded by $C V d^2$.
This gives the lower bound with error $C V a^4\ell^2$
even at the possible excluded real centers. The upper
bound is direct. The same upper bound holds for the
integrated clipping by (1), proving the second line
of (2). Take two secants of logarithmic length $a^2\ell$
inside the doubled interval and apply convexity and
the free curvature estimate again. Dividing by $1+m$
now proves the last line of (2).

By [the centered disk proof, §§1–3](wilson_sheet_mass_disk_dec12.md)
the zero-free partition disk and all its sheet estimates
therefore hold at every $|m|\le a$ with outer radius
$c/(V a^2\ell)$ in logarithmic mass. Apply the derivative
bound on the doubled interval using the result at $2a$.
The centered exponent on that radius is bounded by
$C c+C V(c/(V a^2\ell))^2\le1/2$ for small $c$ and
large $N$. As there, divide the outer radius by four
for complex masses. No lower bound for the current
mixing determinant follows.

[Finite checks](check_wilson_quartic_dec12.py)
test nonnormal complex perturbations, skew clipping,
interpolation and the two changes of exceptional cost.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
