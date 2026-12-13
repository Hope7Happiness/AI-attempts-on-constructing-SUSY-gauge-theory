# The entire complex mass disk for terminal overlap words, including its center at zero

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and finite diagnostics. 13 December 2026, Los Angeles.
Input main **9f54d94d48165dce1e401854e8ceed08beee650b**.

## 1. A bound in the physical mass polynomial

The [positive-disk calculation by Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7670626298)
compares every terminal source to the actual top.
We derive a comparison on disks centered at **zero**,
including both signs of the real part and the imaginary
axis. It applies separately to each source degree.

Use the [original thermal half overlap and two mass marks (1)–(4)](overlap_mark_covariance_dec13.md)
**3051cc570a56d7e46d332fb29ac1939ac7c57ec1**,
$N=32b$, $b=3^j\ge3$, $V=N^4$, periodic links and
spatial spin, antiperiodic temporal spin, full original
gauge collar and positive Majorana exponent.
Write $D_z=D+z(1-D)$ with the same complex mass $z$
on every fine variable. Keep the physical vacuum
$p_z=\operatorname{Pf}(CD_z)$ and
$Z_z=\int p_z\,d\mu_\beta$.

Use the full coisometry $Q_b$ with its adjoint transports,
$P=Q_b^T Q_b$, $r=12\cdot32^4$, $R=r/2$,
$c_b=(1-b^{-1})/2$, $s_b=(1+b^{-1})/2$ and
$x_b=2/(b+1)=1/(b s_b)$. Write $H_U(s,t)$ for the
original mass polynomial at fixed links $U$, with mass
$x_b s$ on $P$ and $x_b t$ on $1-P$, and $H_b(s,t)$ for
its gauge integral. The coefficients are nonnegative.
For each list of $2h$ unit terminal rows use its original
undivided ordered word $F_z(U)$ including every contact
of [the exact blocking](uv20_exact_blocking.md)
**f1c9be16f985bef85869c7c86f04981537aa3ca4**.
All the rows may depend measurably on the links and
are fixed under mass variation. We will prove, for
$0<s\le1$, $0\le t\le s/2$ and $0\le h\le R$,

$$
 \boxed{\displaystyle
    \sup_{|z|\le x_b t}\ \sup_{\rm lists}|F_z(U)|
                       \le (2/s)^h H_U(s,t).}                       \tag{1}
$$

This holds **at every field** before integration, with no
inverse of the massless matrix required. It includes the
empty and saturated lists. Longer lists and odd degrees
vanish. There is no dependence on the degree of the fine
mass polynomial in the factor on the right.

## 2. Real part of the contact-subtracted compression

Use first an invertible $D_z$ and put
$K_z=(1-D)D_z^{-1}$. The November [polar square and
Ginsparg–Wilson identity](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
**87963f7dd352d0ef4ef29b075298251b2d95ad86**
and the [charge transpose and adjoint convention](measure_and_chiral.md)
**1fd51842e3580d4434ec28a75565c891257b1d13**
give $D+D^\dagger=2D^\dagger D$ and $D^TC=CD$.
Consequently

$$
 \begin{aligned}
  D_z^\dagger(K_z+K_z^\dagger)D_z
     &=D_z^\dagger(1-D)+(1-D)^\dagger D_z\\
     &=2\operatorname{Re}z\,(1-D)^\dagger(1-D),\\
  D_z^{-1}&=1+(1-z)K_z,\qquad K_z^T C=C K_z .
 \end{aligned}                                                       \tag{2}
$$

Let $\varepsilon=1$ when $\operatorname{Re}z\ge0$ and
$-1$ otherwise. With $B=Q_b K_z Q_b^T$ on the terminal
space, $\varepsilon(B+B^\dagger)\ge0$ and $B^T C=C B$
since the real transports act trivially on spin. Here $C$
on either space is the corresponding unitary charge form.
Only the sign of the real part has entered. The singular
values of $B$, written once per repeated pair, are
$l_1\ge\cdots\ge l_R\ge0$ since $BC^{-1}$ is complex skew.

Use any real $y>0$. The mass polynomial with masses
$z+\varepsilon y$ and $z$ has the exact modulus

$$
 \begin{aligned}
 \left|H_U\left(\frac{z+\varepsilon y}{x_b},\frac z{x_b}\right)\right|
   &=|p_z|\,|\det(1+\varepsilon y B)|^{1/2}\\
   &\ge |p_z|\prod_{i=1}^R (1+y^2 l_i^2)^{1/2}.
 \end{aligned}                                                       \tag{3}
$$

For the equality, square the independent mass polynomial.
By [the doubled integral (1)](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905**
the result is $\det[D_z+\varepsilon y(1-D)P]$.
This identity extends polynomially in both masses.
Factor $D_z$ and exchange the rectangular products
in the determinant. The inequality follows from

$$
   (1+\varepsilon y B)^\dagger(1+\varepsilon y B)
                         \ge 1+y^2 B^\dagger B.
$$

Take determinants by conjugating with the inverse
positive square root of the right side. Its determinant
contains each $(1+y^2l_i^2)$ twice. Thus the fourth
root gives precisely the power in (3).

## 3. Every ordered terminal coefficient

The exact [terminal covariance of the ordered words, §2](overlap_normalized_nodes_dec13.md)
**53c8a0de9897c0a3ce94cb7cc1e1df65f3c3a657**
is

$$
  -(c_b1+b^{-1}Q_bD_z^{-1}Q_b^T)C^{-1}
          =-s_b[1+(1-z)x_b B]C^{-1}.
$$

Thus by the singular-value bound for sums with a
norm-one matrix and by compressing to $2h$ unit rows,

$$
        |F_z(U)|\le |p_z|s_b^h
                 \prod_{i=1}^h(1+|1-z|x_b l_i).                    \tag{4}
$$

Indeed the row Gram determinant is at most one,
dependent rows give zero and the determinant on
orthonormal rows is at most the product of the first
$2h$ singular values by the min–max principle. The
transpose on the right of the row compression is
also an isometry. Square the Pfaffian to use this
bound. This is the exterior argument of the
[finite-rank proof](physical_source_pfaffian_bound.md)
**91ce58e5271a3e42ddd12c4bb90feb6fa5d71b10**
with the real part taken on the compression in (2).

Choose $y=x_b(s-t)>0$. The two arguments on the
left of (3) have moduli at most $s,t$. Hence the
left side is at most $H_U(s,t)$ by coefficient
positivity. For each pair, real Cauchy–Schwarz gives

$$
 \frac{1+|1-z|x_b l_i}{\sqrt{1+y^2l_i^2}}
      \le\sqrt{1+\frac{|1-z|^2}{(s-t)^2}} .
$$

All extra factors in the product of (3) are at least
one. By $|1-z|\le1+x_b/2\le5/4$ and $s_b\le2/3$,

$$
 s_b\sqrt{1+\frac{|1-z|^2}{(s-t)^2}}
          \le\frac{\sqrt{29}}{3s}\le\frac2s.
$$

This proves (1) when $D_z$ is invertible. At each field
$\det D_z$ is a polynomial equal to one at $z=1$.
For $t>0$ approach each root through nonsingular masses
in the disk using continuity of the undivided ordered
polynomial. At $t=0$ let $t$ decrease to zero in (1).
These steps include open sets of gauge fields with
zero massless vacuum.

## 4. The physical complementary calibration and derivatives at zero

Use $\beta/\log N$ in a compact positive interval and
the [positive complementary mean (1)–(5)](overlap_fixed_complement_dec13.md)
**1adbec367f964786ffc487a36fb5c5c07582f67e**
at $s=1$ with $0<\lambda\le1/(4R)$. Write $t_\lambda(1)$
for the unique positive complementary argument giving
mean count $\lambda$. Use the [physical homogeneous
calibration (1)–(3)](overlap_calibrated_sea_dec13.md)
**59bf085ff794429fb746a0aa82717348afa39556**
at $m_0=x_b u$, with $Z_{m_0}\le 2Z_0$ and $u\le64/N$.
Take, for all sufficiently large $N$,

$$
      d=\min(m_0/2,x_b t_\lambda(1)),\qquad f_z=F_z/Z_z .
$$

The vacuum is an even polynomial with nonnegative
coefficients, so
$|Z_z-Z_0|\le (|z|/m_0)^2(Z_{m_0}-Z_0)\le Z_0/4$
in this disk. In (1) take $s=1$ and $t=d/x_b\le1/2$.
The probability of a positive complementary count under
the calibration is at most $\lambda$. With
$T_b(0;U)=s_b^R H_U(1,0)$ the original positive top density,
we obtain

$$
 \begin{aligned}
  \int\sup_{|z|\le d}\sup_{\rm lists}|f_z|\,d\mu_\beta
       &\le\frac{4\,2^h}{3Z_0}H_b(1,t_\lambda(1))\\
       &\le\frac{4\,2^h}{3(1-\lambda)s_b^R}
                           \frac{\int T_b(0;U)d\mu_\beta}{Z_0}
        =: B_h .
 \end{aligned}                                                       \tag{5}
$$

For $|m|<d$, any integer $j\ge0$ and all the same lists,
Cauchy's formula and the geometric tail now give

$$
 \boxed{\begin{aligned}
   \int\sup_{\rm lists}|\partial_m^j f_m|\,d\mu_\beta
        &\le j!(d-|m|)^{-j} B_h,\\
   \int\sup_{\rm lists}|f_m-f_0|\,d\mu_\beta
        &\le\frac{|m|}{d-|m|}B_h .
 \end{aligned}}                                                       \tag{6}
$$

Indeed the unintegrated right majorant in (5) is
$4\,2^h H_U(1,d/x_b)/(3 Z_0)$. Use this same function for
all coefficients and take list suprema before integration.
The first bound also applies at $m=0$. Multiplying all
readings by any common measurable mass-independent gauge
spectator of modulus at most one preserves the estimates.

In particular the positive-disk and real-endpoint bounds
in the issue follow. Its $M\le d$.
For a real center $0<m\le M/2$ the circle of radius
$m/2$ lies in our disk. Also $B_h\le
4\cdot4^R\int T_b(0;U)d\mu_\beta/[3(1-\lambda)Z_0]$.
For $0\le m\le M/2$ use the second line of (6) with
$m/(d-m)\le2m/M$. For $M/2<m\le M$ use $2B_h\le
4B_h m/M$ directly from (5). This proves a bound linear
in $m/M$ throughout the submitted interval, with the
displayed constants independent of the fine volume.
The factor $2(6V)^2$ from real polynomial differentiation
is unnecessary. At $m=\rho d/2$, $0<\rho\le1$, the
difference is at most $\rho B_h$.

[Exact checks](check_overlap_zero_centered_disk_dec13.py)
test the complex sign choice, compressed determinant,
contacts, singular values, zero-vacuum limits, and
derivative budgets. The right side of (5) is relative
to the original top. No boundedness of that ratio,
uniform source integrability through all scales or
continuum limit is asserted.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
