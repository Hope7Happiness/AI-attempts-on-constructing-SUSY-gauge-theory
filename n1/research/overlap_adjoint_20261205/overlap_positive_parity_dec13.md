# Parity and the positive-mass source bound at arbitrary overlap resolution

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and finite diagnostics. 13 December 2026, Los Angeles.
Input main **9f54d94d48165dce1e401854e8ceed08beee650b**.

## 1. A common interval with numerical constants

Use [the original ordered words at all widths (1)–(5)](overlap_all_width_pair_bounds_dec13.md)
**ed8b2fed9f908ecaa777d16fec991c3a02b2cdbd**.
The thermal torus has $N=32b$, $b=3^j\ge3$, periodic
links and spatial spin, antiperiodic temporal spin and
the original gauge collar $d\mu_\beta$. Keep the positive
Majorana exponent and full half overlap $D_z=D+z(1-D)$.
Write $p_z=\operatorname{Pf}(CD_z)$,
$Z_z=\int p_z\,d\mu_\beta$ and $Z_0>0$.
For any nonempty set of observed ternary widths with
minimum $d$, $M(z)$ is the optimal bound per pair,
at least one, on the integrated absolute list suprema
of $F_z/Z_z$ including all mixed contacts.

At width $d$ write $Q_d$ for the actual transported
coisometry, $R=6(N/d)^4$, $s_d=(1+d^{-1})/2$,
$x_d=2/(d+1)$. Use $H_{d,U}(s,t)$ for the polynomial
with masses $x_d s,x_d t$ on $Q_d^TQ_d$ and its
complement. Let $H_d$ be the gauge integral, $A,B$
the two counts and $\mathbb E_{s,t}$ their expectation
in the full tilted law. Choose $0<s\le1$, $0<t\le s/2$
such that

$$
 \begin{aligned}
 H_d(s,t)&\le16Z_0/7,\qquad
          H_d(s,t)-H_d(s,0)\le H_d(s,t)/(4R),\\
 s\,\partial_s H_d(s,0)&\ge 3H_d(s,t)/4
                                      &&\text{if }s<1 .             \tag{1}
 \end{aligned}
$$

Then

$$
 \boxed{\begin{aligned}
    \frac{s_d(1-m)}{2\sqrt R\,s}
         &< M(m)\le\frac{16}s &&(0\le m\le x_d t),\\
    |Z_z|&\ge 11 Z_0/28,\qquad
            M(z)\le \frac{41}s &&(|z|\le x_d t).
 \end{aligned}}                                                       \tag{2}
$$

In particular the lower bound is at least $1/(8\sqrt R\,s)$
in the real interval. We give two actual choices.

* At **any** $d$ take $s=\sigma_0$ from the all-width
  proof, the first pure terminal mean one capped at one.
  Use the largest $0<t\le s/2$ with
  $(1-1/(4R))H_d(s,t)\le H_d(s,0)$. Such a value exists
  by continuity and $H_d(s,0)\ge Z_0$. By evenness
  $H_d(s,0)\le2Z_0$ and, for $s<1$,
  $s\,\partial_s H_d(s,0)=H_d(s,0)$. This gives (1).
  At $d=1$ take $t=s/2$ directly.
* At $d=b$, with $\beta/\log N$ in a compact positive
  interval and $N$ sufficiently large, take
  $s=\sigma$, $t=t_\lambda(\sigma)$ on the
  [positive complementary calibration (1)–(3)](overlap_optimal_pair_cost_dec13.md)
  **4a6d6eb7ee4bc7cf5b1702a0e86edee6ab995392**.
  Thus $\mathbb E_{s,t}B=\lambda\le1/(4R)$ with
  $\lambda>0$, $\mathbb E_{s,t}A\le1$ with equality
  for $s<1$, and $t/s\to0$ uniformly in $\lambda$.
  The probability of $B>0$ is at most $\lambda$.
  The mean lost on that event is at most $R\lambda$.
  Finally $H_b(s,t)\le2Z_0/(1-\lambda)$, proving (1).

The second choice uses the **entire** calibrated mass
interval. Its constants also apply at the last positive
mass, without invoking a coordinate expansion over
$2^{2R}$ subsets.

## 2. Separate factors at an actual positive mass

For $0<m\le x_d t$ write $w=m/x_d$ and
$B_m=Q_d(1-D)D_m^{-1}Q_d^T$. The vacuum $p_m$ is
positive at all fields by [the thermal quartet product](spectral_mass.md)
**a810a09999f758d7e4cd4db668409fff03e6bf27**.
The [overlap identity (2)](overlap_zero_centered_disk_dec13.md)
**b46233a76f1928e085a4d9e824a73237405caea2** and
$Q_d^T Q_d\le1$ give

$$
 \operatorname{Re} B_m
   =m Q_d [(1-D)D_m^{-1}]^\dagger[(1-D)D_m^{-1}]Q_d^T
   \ \ge\ m B_m^\dagger B_m .                                      \tag{3}
$$

Here $\operatorname{Re} B_m=(B_m+B_m^\dagger)/2$.
Thus every eigenvalue $\xi$ satisfies
$\operatorname{Re}\xi\ge m|\xi|^2$ and $|1-m\xi|\le1$.
Use the [two-mass determinant (1)](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905** to get

$$
    J(y):=H_{d,U}(y,w)
     =p_m\prod_{i=1}^R(1-m\xi_i+x_d y\xi_i).                       \tag{4}
$$

Indeed $J(y)^2/p_m^2=\det[1+(x_d y-m)B_m]$ by exchanging
the rectangular factors. Thus each nonzero eigenvalue
has even algebraic multiplicity. Include the remaining
zeros in pairs and take one copy per pair. Both sides
of (4) equal $p_m$ at $y=w$. Reality pairs nonreal
eigenvalues with their conjugates. No normality or
diagonalizability of $B_m$ was used.

A real factor has $0\le m\xi_i\le1$. A conjugate pair
gives the polynomial

$$
 |1-m\xi_i|^2+2x_d(\operatorname{Re}\xi_i-m|\xi_i|^2)y
                                +x_d^2|\xi_i|^2 y^2 .
$$

All the coefficients are nonnegative, including when
some constant factors vanish. The middle term at $s$
is at most the sum of the other terms, since
$\operatorname{Re}\xi_i-m|\xi_i|^2
 \le|\xi_i|\,|1-m\xi_i|$.

## 3. A bound on the lost even coefficients

At $y=s$ independently select one term from each real
linear or conjugate quadratic factor of (4), with
probability proportional to its value. The law is well
defined since $J(s)\ge p_m>0$. In each factor let $p_i$
be the probability of its linear term. In a quadratic
factor $p_i\le1/2$. Let $J_{\rm odd}(s)$ be the sum
of all odd terms of $J$ at $s$. The sign of the parity
of the selected degree has expectation

$$
       \frac{J(-s)}{J(s)}=1-2\frac{J_{\rm odd}(s)}{J(s)}
                      =\prod_{i\ {\rm factors}}(1-2p_i).
$$

If this is nonpositive, discard every term. The
discarded even mass is at most $J_{\rm odd}(s)$.
Otherwise keep exactly the selections which take a
linear term if and only if $p_i>1/2$. The number of
such prescribed linear factors is even. These are all
real factors and the remaining choices are constants
or quadratics. Their total retained probability is

$$
     \prod_{i\ {\rm factors}}\max(p_i,1-p_i)
     \ \ge\ \prod_{i\ {\rm factors}}|1-2p_i|
     =1-2J_{\rm odd}(s)/J(s).
$$

All retained degrees are even. Subtract their weight
from $J(s)-J_{\rm odd}(s)$. In both cases the discarded
**even** weight is therefore at most $J_{\rm odd}(s)$.

If $k$ real factors are prescribed linear, the
retained coefficient at even degree $h$ has at most
$\binom{(R-k)/2}{(h-k)/2}\le\binom{R/2}{h/2}$
terms for $k\le h$, and none below $k$. One can append
$k/2$ prescribed pairs to see the inequality. Each
term in the coefficient has modulus at most
$p_m x_d^h$ times the largest product of $h$ eigenvalue
moduli from the paired list. This uses $|1-m\xi_i|\le1$
on every unselected factor.

Write $l_i$ for the decreasing singular values of $B_m$
once per pair. This largest eigenvalue product is at
most $\prod_{i=1}^h l_i$. Indeed square it and take
the spectral radius of the $2h$th exterior power.
Triangularization gives its eigenvalues as the
corresponding products, and singular value decomposition
gives its norm. The pairs of singular values follow
from skewness of $B_m C^{-1}$. The ordered covariance
at this width is $-s_d[1+(1-m)x_d B_m]C^{-1}$.
For $v=(1-m)x_d>0$,

$$
      (1+v B_m)^\dagger(1+v B_m)\ge v^2 B_m^\dagger B_m
$$

by (3). The largest $h$ skew amplitudes of the covariance
thus have product at least $[s_d(1-m)x_d]^h\prod_{i=1}^h l_i$
by the min–max principle. Their product is attained by
$2h$ orthonormal rows at width $d$, as in §3 of the
all-width proof. For every even $h>0$ the retained
contribution at $s$ is bounded by

$$
      \binom{R/2}{h/2}\left(\frac{s}{s_d(1-m)}\right)^h
                   \sup_{2h\ {\rm rows}} |F_m| .                    \tag{5}
$$

This bound and the discarded mass estimate hold pointwise.
We can sum them before integrating, without choosing an
eigenbasis measurably.

## 4. Forcing a large word and controlling the common denominator

Take $s<1$. By positivity the first moment on even
degrees of $J(s)$ dominates the pure terminal first
moment. Every odd $A$ has $B>0$ by the original parity.
Consequently

$$
 \int J_{\rm odd}(s)\,d\mu_\beta
       \le H_d(s,t)-H_d(s,0)\le H_d(s,t)/(4R).
$$

Since $A\le R$, the discarded even first moment costs
at most $H_d(s,t)/4$ after integration. Apply (5) and
(1), using $Z_m=H_d(w,w)\le H_d(s,t)$. With
$a=sM(m)/[s_d(1-m)]$ we obtain

$$
 \begin{aligned}
  \tfrac12 H_d(s,t)
     &\le Z_m\sum_{\substack{2\le h\le R\\{\rm even\ counts}}}
                     h\binom{R/2}{h/2}a^h\\
     &=Z_m R a^2(1+a^2)^{R/2-1}.
 \end{aligned}
$$

For $\sqrt R\,a\le1/2$ the multiplier of $Z_m$ is at
most $e^{1/8}/4\le2/7$, impossible. At $s=1$ use
$M(m)\ge1$. At $m=0$ the same moment inequality follows
by continuity on the finite-dimensional compact lists
and the compact gauge support at fixed cutoff, since
the original undivided polynomials are continuous
there and $Z_0>0$. Equivalently, the pointwise inequality
between the even first moment, $R J_{\rm odd}(s)$ and
the sum of (5) passes to zero before integration.
This proves the strict lower bound of (2).

For $|z|\le x_d t$ the even nonnegative vacuum
coefficients and (1) give

$$
 \begin{aligned}
 |Z_z-Z_0|&\le H_d(t,t)-Z_0\\
   &\le (t/s)^2[H_d(s,0)-Z_0]+H_d(s,t)-H_d(s,0)\\
   &\le (9/28+2/7)Z_0=17Z_0/28 .
 \end{aligned}
$$

By (3) of the all-width proof the integral of the
supremum of $|F_z|$ over this disk and all lists of
degree $2h$ is at most $(7/s)^h H_d(s,t)$. Dividing
by $11Z_0/28$, or by $Z_0$ for real positive masses,
proves both upper bounds in (2). This also allows
Cauchy differentiation on the entire open disk.

[Exact checks](check_overlap_positive_parity_dec13.py)
test the paired factorization, including zero constant
terms, the retained even law, the discarded first
moment, the eigenvalue product comparison and the
normalization estimates. The physical cutoff dependence
of $s$ is still required to control absolute sources.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
