# Integrated mark derivatives from the conditional count alone

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at B08.5.
Li Botao, operator. OpenAI Codex GPT-6 /root, 19 December 2026 UTC.
Inputs at **ba1835beb7e767f1e442527bc7bf276133d2f0f4**.

## 1. One complete density, including the zeros

Keep [the full law and strengths of the link calculation](overlap_link_fisher_dec19.md)
at a fixed origin or in the joint law on $(s,U)$. Use $d\mu$ for
product Haar with the stated counting probability when present.
Here $X$ is any fixed real linear combination of the actual link
derivatives. Include the smooth gauge product in every coefficient
$b_j$ of [the count expansion (1)–(5)](overlap_count_fisher_length_dec18.md).
For $0<u\le1$ put
$$
 p_u=\sum_{\substack{0\le j\le l\\\mathrm{counts}}}u^j b_j,\qquad
 \nu_j=\frac{u^j b_j}{p_u},\qquad
 m_u=E_{\nu}J=u\partial_u\log p_u ,
$$
where $J$ reads the count $j$ and $\nu$ is conditional on the full
field and origin. The quotient is used only at $p_u>0$.
The $b_j$ are smooth and nonnegative. Indeed the fixed Wilson gap
gives the convergent [operator series](marked_locality.md) near
the closed support, and [the undivided Pfaffian polynomial](terminal_quadratic_response.md)
and the entire gauge product give the smooth zero extensions.
Nonnegativity includes every detected zero mode. A common zero
has every $b_j=0$.

Let $F(u)$ be the conditional count Fisher information of (4) there,
with path derivative $X$. At positive $p_u$ set $R_j=X\log b_j$
on the positive coefficients only. Every omitted zero coefficient
has $Xb_j=0$. Then
$$
 \begin{aligned}
 p_u F(u)
 &=p_u\operatorname{Var}_\nu R
   =\sum_{\substack{j:b_j>0\\\mathrm{counts}}}
       u^j\frac{(Xb_j)^2}{b_j}-\frac{(Xp_u)^2}{p_u},\\
 Xm_u&=\operatorname{Cov}_\nu(J,R),\qquad
 (Xm_u)^2\le\operatorname{Var}_\nu(J)F(u)\le m_u F(u).
 \end{aligned}                                                       \tag{1}
$$
The last inequality follows from the independent quartet indicators
conditional on the field, including deterministic marks. The entire
common gauge derivative cancels from the variance **pointwise**.
In particular, for any strength $a\in(0,1]$,
$$
 \boxed{\displaystyle
 \int_0^a Z_u A_X(u)\frac{du}{u}\ \le\
  \left(\sqrt{1+\sqrt3}+\frac{\sqrt3}{2}\right)^2
     Z_a E_a[F(a)]\ <\ \infty ,\qquad A_X(u)=E_u[(Xm_u)^2].}           \tag{2}
$$
The coefficient is less than seven, independent of the number of
quartets. The expectation on the right is for the **total count**,
with every partition of that count among the quartets already summed.
The [earlier estimate (9)–(12)](overlap_strength_averaged_dirichlet_dec18.md)
uses the full matrix velocity. Equation (2) has a larger numerical
constant but needs only the count probabilities and their derivatives.

## 2. Fixed-cutoff integration by parts without a squared Hessian

For any smooth nonnegative density $f$ on this compact product, Taylor
expansion on the entire orbit of $X$ gives
$(Xf)^2\le2 f\|X^2 f\|_\infty$. In fact evaluate the quadratic upper
bound at time $-Xf/\|X^2f\|_\infty$ when that norm is positive.
A zero norm forces a constant along the orbit. Apply this to each $b_j$.
Thus $p_u F(u)$ is bounded uniformly in $0<u\le1$ at fixed cutoff
and tends to zero pointwise as $u\downarrow0$ by (1), separating
$b_0>0$ and $b_0=0$. This proves finiteness of $A_X(u)$ and the
complete $I_X$, and $A_X(u)\to0$ for fixed cutoff using $Z_u\ge Z_0>0$.

Write $p=p_u$, $m=m_u$. The product $pm$ is smooth. On $p>0$,
$$
 pX^2m=X^2(pm)-m X^2p-2(Xp)Xm .                                    \tag{3}
$$
The right side is integrable by $0\le m\le l$ and Cauchy–Schwarz
with $I_X,A_X$. In particular the **first** absolute moment of the
mark Hessian suffices below. For $\epsilon>0$ use a smooth scalar
cutoff $\chi_\epsilon$ of $p$, zero for $p\le\epsilon$, one for
$p\ge2\epsilon$, with derivative in $p$ bounded by $C/\epsilon$.
Haar integration by parts on $\chi_\epsilon p(m-c)Xm$ now uses a
globally smooth test for any constant $c$. Its cutoff term has modulus
at most
$$
 2C(l+|c|)\int_{\{0<p\le2\epsilon\}}|Xp|\,|Xm|\,d\mu
 \ \longrightarrow\ 0 .
$$
The same calculation works with $m-c$ replaced by one. Passing to the
limit in the other terms by (1) and (3) proves both boundary conditions
and the actual centered identity of [#627, (6)–(7), (10)](overlap_strength_mark_dirichlet_dec17.md),
$$
 \int p(Xm)^2\,d\mu
 =-\int p(m-c)X^2m\,d\mu-\int(m-c)(Xp)Xm\,d\mu.                      \tag{4}
$$
Only weighted derivatives on the positive chart enter. No assumption
about weak differentiability across a stratum of common zeros, a
nonvanishing individual $b_j$, or the finiteness of $E_u[(X^2m)^2]$
is needed for (4).

The matrix supplier $R_X(a)=E_a\|XA_a\|_{\rm HS}^2$ of #629 is also
finite at every cutoff. Indeed at $x=2\sqrt a/(b+1)$ set
$\alpha=x/(1-x)$ and $L=D+\alpha Q_b^*Q_b$.
By [the quadratic calculation (1)–(2)](overlap_quartic_chiral_flow_dec16.md),
$A_a=(1+\alpha)(1-\alpha Q_bL^{-1}Q_b^*)$ on $p_a>0$ is a
contraction. The product $p_a A_a$ is smooth there with a smooth
extension, since $\operatorname{Pf}(CL)(CL)^{-1}$ consists of
signed complementary Pfaffians by expansion along a row. Each
real or imaginary entry $h$ of $A_a$ therefore has smooth products
$p_a(1\pm h)$. They are nonnegative and zero on the null set
$\{p_a=0\}$ when extended there by zero. At singular $L$ this
follows directly from $\ker L=\ker D\cap\ker Q_b$, since its
kernel is killed by $Q_b$ and the Pfaffian cofactor has image in
$\ker(CL)$ there by the polynomial cofactor identity. The smooth
gauge factor covers the support boundary. Applying the Taylor bound to
$p_a(1+h)$ and $p_a$, and using
$p_a Xh=X[p_a(1+h)]-(1+h)Xp_a$, bounds $p_a(Xh)^2$.
Summing the finitely many entries gives the assertion, with constants
allowed to depend on the cutoff.

## 3. Proof of the integrated bound

Work pointwise at $p_a>0$. Put $t=\log(a/u)$ and
$\pi_j=a^j b_j/p_a$. With $g(t)=p_{ae^{-t}}/p_a$,
$$
 g(t)=\sum_{\substack{j\\\mathrm{counts}}}\pi_j e^{-tj},
 \qquad
 \nu_j(t)=\pi_j e^{-tj}/g(t),\quad m=E_{\nu(t)}J,\quad r=E_{\nu(t)}R .
$$
The list $R$ is independent of $t$. The unnormalized conditional variance
$g(t)F(ae^{-t})$ differentiates exactly:
$$
 -\frac{d}{dt}\big[g(t)F(ae^{-t})\big]
 =g(t)E_{\nu(t)}[J(R-r)^2] .                                        \tag{5}
$$
Indeed differentiation of the centering contributes zero. Its integrated
right side is at most $F(a)$.

Split $Xm=E_\nu[(J-m)(R-r)]$ into $J>0$ and $J=0$ contributions.
For $m>0$, the first contribution squared is at most
$$
 E_\nu[\mathbf1_{\{J>0\}}(J-m)^2/\max(1,J)]\ E_\nu[J(R-r)^2] .                         \tag{6}
$$
Here the first expectation integrates over the indicated event without
dividing by its probability. It is at most $\operatorname{Var}_\nu J\le m$.
For another bound, if $q_i$ are the conditional Bernoulli probabilities
in [the exact quartet product](overlap_strength_averaged_dirichlet_dec18.md),
then
$$
 E_\nu[(J+1)^{-1}]
 =\int_0^1\prod_{\substack{1\le i\le l\\\mathrm{quartets}}}
        (1-(1-z)q_i)\,dz
 \le \int_0^1 e^{-(1-z)m}\,dz\le1/m .
$$
Since $1/J\le2/(J+1)$ on $J>0$, the first factor of (6) is at most
$2[(m+1)^2/m-(m+1)]=2+2/m$. The minimum of $m$ and $2+2/m$
is bounded by $1+\sqrt3$. If $m=0$ the covariance vanishes.
Thus (5) bounds the squared norm of the first contribution in
$L^2(g(t)\,dt)$ by $(1+\sqrt3)F(a)$.

The zero contribution vanishes when $\pi_0=0$. Otherwise
$\nu_0=\pi_0/g(t)$ and
$$
 |R_0-r|^2\le F(a)
 \left(\frac1{\pi_0}-\frac2{g(t)}+\frac{g(2t)}{g(t)^2}\right)
 \le F(a)\frac{1-\nu_0}{\pi_0}.                                    \tag{7}
$$
For the first inequality pair the centered endpoint list with
$\mathbf1_{\{j=0\}}/\pi_0-e^{-tj}/g(t)$ in $L^2(\pi)$.
The second uses $g(2t)\le g(t)$. Now $\nu_0'=m\nu_0$ and
$\nu_0=\prod_{\substack{i\\\mathrm{quartets}}}(1-q_i)\le e^{-m}$. Therefore
$$
 \int_0^\infty g(t)m^2\nu_0^2|R_0-r|^2\,dt
 \le F(a)\int_0^1(-\log z)(1-z)\,dz=\tfrac34 F(a).                  \tag{8}
$$
The single-count case $J=0$ gives zero directly. The triangle
inequality in $L^2(g(t)\,dt)$, multiplication by $p_a$ and integration
over the original law prove (2). If $p_a=0$ every contributing
density is zero. All integrands before normalization are measurable
and nonnegative in this last interchange.

## 4. Scope

Equations (1)–(8) use the joint origin law without dropping any
conditional means. The complete gauge derivative in
[the link lower bound](overlap_link_fisher_dec19.md) cannot be used
as a decaying input. An upper bound on the integrated **conditional**
$E_a[F(a)]$ uniform in the cutoff is still needed to use (2) uniformly.
Finiteness at a fixed cutoff gives no such bound. A count fixed at a
positive integer has zero conditional Fisher information and zero
mark derivative, so the mean mark still requires an independent
estimate on the actual law. No C14 or C18 completion follows.

## 5. Finite checks

Run `python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_count_energy_dec19.py`.
The checker gives 30,311 exact assertions on the curl symbol, outgoing
columns, coefficient and score identities, deterministic marks and a
two-variable common-zero example. These checks do not prove the
asymptotic pressure or loop inputs in the link calculation.
