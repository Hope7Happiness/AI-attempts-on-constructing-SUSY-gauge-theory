# Relative restoration in the physical overlap integral at growing terminal rank

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **96d601d6f07390f0d1c848af32c4023ecf9e216e**.

## 1. A bound at the original low argument

Use [high row trace (1)–(2)](overlap_high_row_trace_dec13.md)
**f3908e5c8912b28f3e2cba70c52d6b438a9e5ba10**, the full thermal adjoint
half overlap $D$, periodic gauge and spatial spin,
antiperiodic time spin, original positive exponent,
unchanged doubled auxiliary division and smooth
gauge collar $d\mu_\beta$. Let $N=32\cdot3^i$,
$V=N^4$, $\beta/\log N$ in a fixed compact
positive interval, $s=\beta^{-221/220}$ and $N$
sufficiently large. Choose any ternary width

$$
       \beta^{221/440}\le b\le N/32,\qquad
       R=6(N/b)^4,\quad x_b=2/(b+1),\quad s_b=(1+b^{-1})/2 .
$$

Let $2R'$ be the coordinate count on any nonempty
tested subset of the grid, $Q$ its prescribed rows.
Keep the low threshold $0<h\le1$ and set

$$
       \rho=b^{-1}+\beta^{-441/1100},\qquad
       \theta=\min(1,R\rho/(R'h)),\qquad
       A=R'\theta\,x_b/h .
$$

Use the sources $F(W),F_h(W)$ of the
[all-weight supremum (1)–(4)](overlap_all_weight_supremum_dec13.md)
**d602d6f8eb6379a033603e6922dfbb6c0ac78212**. The low factor includes
the original high vacuum product. The diagonal
weights $W$ may be any finite nonnegative site
weights. Denote by $G(W)$ the full contact and by
$\|\cdot\|_1$ the Hilbert norm on all coefficients.
For the full and low mass insertions at $x_bQ^T Q$
put

$$
    T=\frac1{Z_0}\int p(x_b)\,d\mu_\beta,\qquad
    T_h=\frac1{Z_0}\int p_h(x_b)\,d\mu_\beta,
    \qquad Z_0=\int p_0\,d\mu_\beta .
$$

In these original massless units,

$$
 \boxed{\begin{aligned}
 |T-T_h|&\le \frac1{Z_0}\int\sup_W
           \frac{\|F(W)-F_h(W)\|_1}{\|G(W)\|_1}\,d\mu_\beta\\
        &\le (e^{C A}-1)\min(T,T_h)+e^{-Vs}.
 \end{aligned}}                                                       \tag{1}
$$

In particular if $A\to0$, the ratio $T/T_h$ tends
to one and the middle term divided by **either**
size tends to zero. This requires no bound on
either integral. If one of the sizes is bounded,
the middle term itself tends to zero.

## 2. Individual degrees

Take unit weights and for $0\le a\le R'$ write
$N_a$ for the Hilbert norm of degree $2a$ in
units $s_b^a\sqrt{\binom{R'}a}$. Write
$\mathcal N_a$ for its integral against
$d\mu_\beta/Z_0$. Define

$$
       A_a=\frac{x_b}h\min(a\sqrt\theta,\sqrt{aR'}\,\theta).
$$

Then

$$
 \boxed{\displaystyle
     \mathcal N_a(F-F_h)
       \le (e^{C A_a}-1)
               \min(\mathcal N_a(F),\mathcal N_a(F_h))+e^{-Vs}.}     \tag{2}
$$

This estimate applies even where the complete top
test (1) is large. The common coefficient divisor
cannot be discarded in an absolute estimate.

## 3. The exceptional integral without a rank prefactor

Take the event of high row trace (1)–(2) with
fixed $B$ sufficiently large. Use $K_{\rm hi}$
now on the tested rows only. Compression and
the all-field operator bound $1/h$ give on this
event, simultaneously,

$$
       \|K_{\rm hi}\|_{\rm tr}\le C R'\theta/h,\qquad
       \|K_{\rm hi}\|_{\rm HS}^2\le C R'\theta/h^2 .                  \tag{3}
$$

For the complement $\mathcal B$ use positivity of
the independent mass coefficients of
[exterior marks §§1–2](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905**
and their low version from
[massless visibility §2](overlap_massless_visibility_dec13.md)
**ca086e01f04d37a84e73e96fae2f9d41ccf9fd98**. In a real frame extending
the rows, raise all omitted block masses from zero
to $x_b$. For the low version then restore the
high homogeneous factors by increasing each
$v_i$ to $v_i+x_b^2(1-v_i)$ at squared singular
value $v_i$ above $h^2$. Thus at every field

$$
           p_0\le p(x_b),p_h(x_b)\le p(x_b\,1),
$$

where $1$ here acts on the **whole fine space**.
Use the physical homogeneous mass law at $x_b$
with integral $Z_{x_b}$. By
[coefficient laws (1)–(3)](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**,

$$
 \begin{aligned}
       \log(Z_{x_b}/Z_0)&\le C V(x_b^2+x_b/\beta+s)\le C'V s,\\
       \frac{2}{Z_0}\int_{\mathcal B} p(x_b\,1)\,d\mu_\beta
                     &\le 2e^{C'' V s}\mathbb P_{\rm g}(\mathcal B)^{1/2}
                       \le e^{-Vs}.
 \end{aligned}                                                       \tag{4}
$$

The free mass increment in the first line uses
$\log(1+y)\le y$ and the bounded free odds per volume.
The smooth pressure coefficient is Lipschitz.
For the second line use Cauchy–Schwarz with the
squared density bound there at the same mass.
The constants before choosing $B$ are independent
of it. By all-weight supremum (1) and
[ordinary degrees (1)](overlap_ordinary_degrees_dec13.md)
**267cf8fcbc8ae51faf3076381eb5244caede2cf7**,
(4) pays the whole exceptional contribution to
both estimates. It holds even with the choices of
subsets and weights made after observing the field.

## 4. Integrating the real high path

On the good event take $2r=\dim\ker D$ and
the compressed low and high matrices $L,E$
including $x_b$ from
[scalar difference §§1–2](overlap_scalar_difference_dec13.md)
**4a2d1efdc6bb0cde5e3aa816ab7e4533325f6a7d**. At deficient kernel image
the errors are zero. Otherwise the scalar
$P(t)$ in that proof is positive on $[0,1]$.
With $X=L+tE$,

$$
    |(\log P)'(t)|
       =\tfrac12|\operatorname{Tr}[(1+X^\dagger X)^{-1}X^\dagger E]|
       \le\tfrac14\|E\|_{\rm tr}\le C A.
$$

Use $y/(1+y^2)\le1/2$ on singular values and (3).
Thus $|P(1)-P(0)|\le(e^{C A}-1)\min(P(1),P(0))$.
By scalar difference (2) the speed after dividing
by $P(t)$ and the contact norm is bounded by
$\sqrt{e/2}\|E\|_{\rm HS}\le\sqrt{e/2}\|E\|_{\rm tr}$
with $e$ the natural exponential base.
Use the same endpoint subtraction as there and
increase $C$. Integrate and add (4) to get (1).

For (2) the degree at $a\le r$ is unchanged.
At $r<a\le R'$ put $n=R'-r$, $m=a-r$. Use
[degree phase §§1–3](overlap_degree_phase_dec13.md)
**e3cac9f9a499c07975781883066a28904b7003ec** for the physical polynomial
$F(t)$ along the same real high path. Keep its
positive pair sizes $d_i\ge1$ for $(1+X)C^{-1}$
with the compressed charge $C$, its probability
$p_i$ of including pair $i$ in the weighted
size-$m$ subset, and the transformed skew
derivative with entries $b_i$ on complete pairs.
At $m=n$ take all $p_i=1$. Then

$$
 \left|\frac{d}{dt}\log N_a(F(t))\right|
       \le\sum_{i\ {\rm pairs}}\frac{p_i}{d_i}|b_i|
       \le\min\left(\frac{m}{\sqrt{2n}}\|E\|_{\rm HS},
                     \frac12\sqrt{\frac mn}\|E\|_{\rm tr}\right).    \tag{5}
$$

Indeed the real part of the relative parallel
derivative is the log derivative of the length.
The complete-pair calculation there gives the
first sum as an upper bound. Use $p_i/d_i^2\le m/n$
and $\sum_{i\ {\rm pairs}}p_i=m$ for Cauchy–Schwarz,
with $2\sum_{i\ {\rm pairs}}|b_i|^2\le\|E\|_{\rm HS}^2$.
Also $p_i/d_i\le\sqrt{m/n}$. Testing the skew
derivative with unit skew blocks having the
phases of $b_i$ gives $2\sum_{i\ {\rm pairs}}|b_i|
\le\|E\|_{\rm tr}$ by trace duality.

Since $m/n\le a/R'$ and $m\le a$, (3) bounds (5)
by $C A_a$. The unit-vector speed is at most
$\sqrt{m/(2n)}\|E\|_{\rm HS}$ by degree phase (2)–(3)
and zero at the top. By (3) this costs at most
$C(x_b/h)\sqrt{a\theta}$, and using instead
$\|E\|_{\rm HS}\le\|E\|_{\rm tr}$ costs at most
$C(x_b/h)\sqrt{aR'}\,\theta$. Both together give
$C A_a$. The same subtraction and integration
prove (2). In particular the absolute value of the
length change is controlled before integration.

## 5. Endpoints for the full grid

For fixed $0<h<1$ and $R'=R$, $A$ is between
fixed positive multiples of $N^4\beta^{-441/1100}/b^5$.
At $b$ between fixed positive multiples of
$N^{4/5}\beta^{-\gamma}$, (1)–(2) give relative
convergence for every $\gamma<441/5500$.
At bounded $A$ they give bounded equivalence of
the two sizes. At $b=N/32$ and fixed $h$ the
relative error is at most $C_h\beta^{-441/1100}/N$.
No bound on the original low integral follows
from this relative error.

For unit vectors alone, the estimate from (3)
is $C(x_b/h)\sqrt{R\theta}$ for the full source
at any profile by [weighted phase (1)](overlap_weighted_phase_dec13.md)
**ffd95467b92ed25d5cc8d2b91951e63679ef0f14**. It holds for every degree
separately at unit weights by degree phase (1).
The same estimate holds for the source divided
by its own top scalar and contact norm by scalar
difference (2), taking zero at deficient rank.
Consequently these differences tend to zero
on the common good event for widths between
fixed positive multiples of $N^{2/3}\beta^{-\gamma}$
with $\gamma<441/6600$. In each endpoint top
probability the integrated contribution from the
complement is at most $2e^{-Vs}$ by (4), the
bounds by one on the vectors and $T,T_h\ge1$.
No identification with renormalized physical
weights or interacting continuum convergence
is made here.

[Exact checks](check_overlap_relative_high_restoration_dec13.py)
test the subset probabilities and both trace
budgets, the two pressure exponents, exceptional
scalar comparison and the width thresholds.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
