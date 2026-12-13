# Separating the two positive masses in the physical overlap comparison

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and finite diagnostics. 13 December 2026, Los Angeles.
Input main **9f54d94d48165dce1e401854e8ceed08beee650b**.

## 1. Endpoint scales

Keep the [two original calibrations (1)–(4)](overlap_optimal_pair_cost_dec13.md)
**4a6d6eb7ee4bc7cf5b1702a0e86edee6ab995392**
on the thermal adjoint half overlap, $N=32b$, $b=3^j$,
periodic links and spatial spin, antiperiodic time spin,
positive Majorana exponent and the smooth gauge collar.
Use $\beta/\log N$ in a compact positive interval,
$r=12\cdot32^4$, $R=r/2$, $x_b=2/(b+1)$,
$s_b=(1+b^{-1})/2$ and
$\delta=32^4\beta^{-1/220}(\log\beta)^4$.
The full terminal and complementary mass polynomial
$H_b(s,t)$ has gauge-integrated nonnegative coefficients
with counts $0\le A\le R$, $B\ge0$ and $A+B$ even.
The arguments correspond to masses $x_b s,x_b t$.
Write $Z_0=H_b(0,0)>0$.

The homogeneous calibration of mean total one has
$m_0=x_b u$. The [absolute approximation (2)](overlap_calibrated_sea_dec13.md)
**59bf085ff794429fb746a0aa82717348afa39556**
uses the positive mass $\rho x_b u^R$ for $0<\rho\le1$.
The [relative approximation proposed by Li Botao and
ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7670626298)
uses the interval $[0,M]$ with

$$
             M=\min\{m_0/2,x_b t_\lambda(1),x_b/R,1/4\}.
$$

Here $t_\lambda(s)$ fixes $\mathbb E_{s,t_\lambda(s)}B
=\lambda$ with $0<\lambda\le1/(4R)$. Along this curve
$\sigma$ is the first terminal argument with mean $A$
equal to one, or one if there is none on the unit interval.
Uniformly for all these choices of $\lambda$ and all
sufficiently large $N$,

$$
 \boxed{\displaystyle
       M\ge c_r\frac{\lambda}{\delta\,\sigma^2}\, x_b u^R.}          \tag{1}
$$

Thus the ratio $M/(x_b u^R)$ diverges at each fixed
$\lambda>0$. This concerns the mass for the linear
relative error in [the centered disk (5)–(6)](overlap_zero_centered_disk_dec13.md)
**b46233a76f1928e085a4d9e824a73237405caea2**.
The relative bound still contains the actual
top-to-vacuum ratio, which can depend on the cutoff.

## 2. Comparison along the entire fixed-mean curve

Take $0<s_1\le s_2\le1$, $t_i=t_\lambda(s_i)$,
$y=s_2/s_1$, $v=t_2/t_1$ and
$q=H_b(s_2,t_2)/H_b(s_1,t_1)$.
Then

$$
 \boxed{\displaystyle
   \min(q y^{1-R},\sqrt{q y^{-R}})\le v\le q,\qquad
                            q y^{-R}\le v .}                        \tag{2}
$$

To prove the two outer bounds $q y^{-R}\le v\le q$,
use [the calibration derivative (6)](overlap_fixed_complement_dec13.md)
**1adbec367f964786ffc487a36fb5c5c07582f67e**.
Write $a=\mathbb E A$ at the running point, and
$L=d\log t_\lambda/d\log s$. Then

$$
  L=\frac{\lambda a-\mathbb E(AB)}{\operatorname{Var}B},
  \qquad\frac{d\log H_b}{d\log s}=a+\lambda L .
$$

Since $0\le\mathbb E(AB)\le R\lambda$ and
$\operatorname{Var}B\ge\lambda(1-\lambda)$,
$-(R-a)\le(1-\lambda)L\le a$.
Thus $-R\le d\log(t_\lambda/H_b)/d\log s\le0$.
Integrating proves the two bounds.

For the improvement when $v\le1$, use the exact
change of measure in the **first moment**,

$$
        q=\frac1\lambda\mathbb E_{s_1,t_1}(B y^A v^B)
                    \le\max(y^{R-1}v,y^R v^2).
$$

At $B=1$ one has $A\le R-1$ by parity. At $B\ge2$ use
$A\le R$ and $v^B\le v^2$. This proves the minimum
in (2). For $v\ge1$ instead use
$\sqrt{q y^{-R}}\le\sqrt v\le v$ by the outer bound.

For $\sigma\le s\le1$ the point $s_1=\sigma$ gives

$$
   H_b(s,0)\ge\frac{3Z_0}{4R}(s/\sigma)^2,\qquad
      t_\lambda(s)\ge c_r\,t_\lambda(\sigma)
                       (\sigma/s)^{R-3}.                            \tag{3}
$$

Indeed at $\sigma<1$ the nonconstant pure terminal
terms at $\sigma$ already total at least $3Z_0/(4R)$
by §3 of the optimal source proof. Their degrees are
at least two. At $\sigma=1$ use the vacuum term.
The denominator at $s_1$ is at most $2Z_0/(1-\lambda)$.
Thus $q\ge c_r y^2$, and (2) gives powers $3-R$ and
$1-R/2$. The smaller is $3-R$ since $R\ge4$.

## 3. Recovering the small homogeneous terminal fraction

The estimate in (1) in fact holds with **any**
$t_\lambda(s)$ for $\sigma\le s\le1$ in place of
$t_\lambda(1)$. For this comparison let $y=s/u>1$,
$v=t_\lambda(s)/u$ and
$q=H_b(s,t_\lambda(s))/H_b(u,u)$. We no longer have
the same complementary mean at both ends. By (3)
and $H_b(u,u)\le2 Z_0$, $q\ge c_r(s/\sigma)^2$.
The homogeneous estimate is
$\Pr_{u,u}(A>0)\le\mathbb E_{u,u}A\le C_r\delta$.

If $v\le1/2$, the exact first moment now gives

$$
 \begin{aligned}
  c_r\lambda(s/\sigma)^2
   &\le \lambda q=\mathbb E_{u,u}(B y^A v^B)\\
   &\le 2v^2+C_r\delta(y^{R-1} v+2y^R v^2).
 \end{aligned}                                                       \tag{4}
$$

For $A=0,B>0$ one must have $B\ge2$. For all $B\ge2$
one has $B v^B\le2v^2$ by the ratio of successive
terms. For $B=1$ one has $A>0$ and $A\le R-1$.
Thus the last two costs both carry the small probability,
including the case of a single complementary mark.

At least one of the three costs pays one third of the
lower bound. Also including $v>1/2$ we obtain

$$
  v\ge c_r\min\left\{
    1,\ \sqrt\lambda\,s/\sigma,\
    \frac{\lambda}{\delta}(s/\sigma)^2 y^{1-R},\
    \sqrt{\lambda/\delta}\,(s/\sigma)y^{-R/2}\right\}.               \tag{5}
$$

The last two entries are decreasing in $s$. At $s=1$
they are respectively

$$
        A_*=\frac{\lambda u^{R-1}}{\delta\sigma^2},
             \qquad
        B_*=\frac{\sqrt{\lambda/\delta}\,u^{R/2}}{\sigma}.
$$

Here $\sigma>u$, $u\le64/N$ and $R\ge6$ give
$A_*/\sqrt\lambda\le u^{R-3}/\delta\to0$ and
$A_*/B_*\le u^{R/2-2}/\sqrt\delta\to0$, uniformly
in $\lambda$. Every entry of (5) therefore dominates
$A_*$ eventually. Multiply by $x_bu$ and note
$m_0/2\le\min(x_b/R,1/4)$ eventually. This proves
(1) including its asserted extension.

## 4. Normalized endpoint consequences

Let $B_h$ denote the complete bound (5) of the
centered disk, with the original positive terminal
top $T_b(0;U)$,

$$
 B_h=\frac{4\,2^h}{3(1-\lambda)s_b^R}
               \frac{\int T_b(0;U)d\mu_\beta}{Z_0}.
$$

At fixed $\lambda>0$ and $m=\rho x_b u^R$,
$0<\rho\le1$, (1) gives $m/M\le C_r\rho\delta\sigma^2/\lambda$,
which is below $1/2$ eventually. For every ordered
terminal word $F_m$ of $2h$ unit rows including all
contacts, put $f_m=F_m/Z_m$. By the centered disk
bound and the absolute approximation, with the
supremum taken inside the gauge integral,

$$
 \int \sup_{2h\ {\rm rows}} |f_m-f_0|\,d\mu_\beta
       \le C_r\rho\delta\min(1,\sigma^2 B_h/\lambda).
$$

There is a distinct interpretation using (1) at
$s=\sigma$. For any $0<\lambda\le1/(4R)$ there is a
common complex disk of radius
$c_r\lambda x_bu^R/(\delta\sigma^2)$ about zero on which
$Z_z\ne0$ and the absolute source costs at each nonempty
degree are at most $(C_r/\sigma)^h$. Indeed choose $c_r$
so the disk fits inside half of $x_b t_\lambda(\sigma)$
and apply (2) of the optimal source proof.
The estimate preserves the dependence on $\sigma$.

[Exact checks](check_overlap_calibration_separation_dec13.py)
test the differential inequalities, the two first-moment
changes of measure, parity, scale comparison and endpoint
budgets. The comparison does not provide a uniform bound
on the positive top, a lower bound on $\sigma$ independent
of $N$ or a nonvanishing physical mass.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
