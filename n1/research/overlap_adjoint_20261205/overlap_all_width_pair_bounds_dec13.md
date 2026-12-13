# Simultaneous overlap sources at all widths and the square-root rank loss

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and finite diagnostics. 13 December 2026, Los Angeles.
Input main **9f54d94d48165dce1e401854e8ceed08beee650b**.

## 1. Choice of observed widths

Use [the thermal adjoint half overlap, §1](overlap_normalized_nodes_dec13.md)
**53c8a0de9897c0a3ce94cb7cc1e1df65f3c3a657**,
$N=32b$, $b=3^j\ge3$, periodic gauge links, spatially
periodic and temporally antiperiodic gluinos, original
smooth gauge collar $d\mu_\beta$, positive Majorana
exponent. At common mass $z$ use $D_z=D+z(1-D)$,
$p_z=\operatorname{Pf}(CD_z)$ and
$Z_z=\int p_z\,d\mu_\beta$, with $Z_0>0$.

Take **any nonempty subset** of $1,3,\ldots,3^j$ with
smallest width $d$. Let $F_z$ be the undivided word at
fixed links on $2h$ ordered complex unit rows in the
direct sum of the selected spaces. They can depend
measurably on the links. Use the [optimal pair cost (2)](overlap_optimal_pair_cost_dec13.md)
**4a6d6eb7ee4bc7cf5b1702a0e86edee6ab995392**
on this direct sum, i.e. $M(z)$ is the least number at
least one with

$$
       \int\sup_{\rm lists}|F_z|\,d\mu_\beta
               \le |Z_z| M(z)^h
$$

at every nonempty even degree when $Z_z\ne0$.
The empty word is $p_z$. Odd words vanish.

At width $d$ use the transported coisometry $Q_d$ and
the fine projection $P_d=Q_d^TQ_d$. Write $r=12(N/d)^4$,
$R=r/2$, $s_d=(1+d^{-1})/2$ and $x_d=2/(d+1)$.
Apply [the independent marks, §1](overlap_mark_covariance_dec13.md)
**3051cc570a56d7e46d332fb29ac1939ac7c57ec1**
at $Q_d$, with $H_{d,U}(s,t)$ the mass polynomial
at masses $x_d s,x_d t$ on $P_d,1-P_d$ and $H_d$
its integral. Indeed [the determinant and positivity (1)–(3)](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905**
apply in every real site-color frame acting trivially
on spin. Thus the counts $A,B$ of $s,t$ obey
$0\le A\le R$, $A+B$ even, with nonnegative coefficients.
At $d=1$ the complementary count is zero.

Let $\sigma_0$ be the first $s\in(0,1]$ with
$\mathbb E_{s,0} A=1$, or one if absent. The expectation
uses the full tilted polynomial after gauge integration.
Its derivative in $\log s$ is the variance, positive if
there is any nonconstant term since $H_d(0,0)=Z_0>0$.
By evenness the next count after zero is at least two.
Consequently $H_d(\sigma_0,0)\le2Z_0$. We prove

$$
 \boxed{\displaystyle
     \frac{1}{6\sqrt R\,\sigma_0}<M(0)\le\frac{14}{\sigma_0}.}       \tag{1}
$$

The constants are independent of the number of observed
widths, the resolution, the cutoff and the gauge law.
At fixed terminal resolution $d=b$ and
$\beta/\log N$ in a compact positive interval, for large
$N$ we also have for the [positive complementary calibration (1)](overlap_fixed_complement_dec13.md)
**1adbec367f964786ffc487a36fb5c5c07582f67e**,
$0<\lambda\le1/(4R)$,

$$
 \boxed{\displaystyle
       \frac1{6\sqrt R\,\sigma}<M(0)\le\frac{16}{\sigma}.}           \tag{2}
$$

Here $\sigma$ is the first terminal argument at which the
mean $A$ is one along $\mathbb E B=\lambda$, capped at one.
The lower bound replaces the exponential dependence on
$r$ in the elementary coordinate expansion at zero mass.

## 2. Upper bound with all contacts

Let $P$ denote the vertical stack of $e^{-1/2}Q_e$ over
observed widths $e$. This rectangular matrix is distinct
from $P_d$. By [the actual nested paths, §§2–3](uv20_exact_blocking.md)
**f1c9be16f985bef85869c7c86f04981537aa3ca4**,
$Q_e=Q_e Q_d^T Q_d$ since every later average is a
composition through $d$. Thus $P=WQ_d$ for $W=P Q_d^T$
and $\|W\|^2\le3/(2d)$ by the geometric series.
Use the full matrix $K$ of mixed noise contacts in §1
of normalized interpolation. It has
$\|K\|\le(2+\sqrt3)/2$. At invertible $D_z$ put
$B_z=Q_d(1-D)D_z^{-1}Q_d^T$. The ordered covariance is

$$
 -(K+PD_z^{-1}P^T)C^{-1}
       =-[K+PP^T+(1-z)WB_zW^T]C^{-1}.
$$

Thus $\|K+PP^T\|<4$. Let $l_1\ge\cdots\ge l_R\ge0$ be
the singular values of $B_z$ once per repeated skew
pair, extended by zeros. The singular values of the
covariance at positions $2i-1,2i$ are each at most
$4+3|1-z|l_i/(2d)$ by the composition and perturbation
bounds. The row Gram determinant costs at most one.
Squaring a compressed Pfaffian and applying the
determinant bound on orthonormal rows gives

$$
     |F_z|\le |p_z|\prod_{i=1}^h
                      \left(4+\frac{3|1-z|}{2d}l_i\right).
$$

For $0<s\le1$, $0<t\le s/2$ and $|z|\le x_d t$,
use [the signed shift (2)–(3)](overlap_zero_centered_disk_dec13.md)
**b46233a76f1928e085a4d9e824a73237405caea2** with
$y=x_d(s-t)$ on $P_d$. Its proof needs only the charge
transpose, overlap circle, determinant and positivity
already stated. It gives

$$
    |p_z|\prod_{i=1}^R\sqrt{1+y^2 l_i^2}\le H_{d,U}(s,t).
$$

Here $d x_d\ge1$ and $|1-z|\le3/2$. Cauchy–Schwarz
bounds the ratio for each selected pair by
$\sqrt{16+81/(4s^2)}\le 7/s$. Extra denominator factors
are at least one. At each field the finitely many roots
of $\det D_z$ are reached by polynomial continuity of
the undivided word. Then let $t$ decrease to zero for
the degenerate disk. This proves

$$
 \boxed{\displaystyle
  \sup_{|z|\le x_d t}\sup_{\rm lists}|F_z|
              \le (7/s)^h H_{d,U}(s,t),\qquad 0\le t\le s/2 .}      \tag{3}
$$

Taking $s=\sigma_0$, $t=0$ proves the upper bound of (1).
At $d=b$, $H_b(\sigma,0)\le2Z_0/(1-\lambda)$ by (3)
of the optimal pair proof. Since $R\ge2$ and
$\lambda\le1/(4R)$, this gives the upper bound of (2).

## 3. Recovering each pure coefficient without expanding the contact

Take $z=i\epsilon$ with $\epsilon$ real avoiding the
finitely many singular masses at the chosen field.
Now $B_z^\dagger=-B_z$ by (2) of the signed shift.
For real $y$ there is **equality** in the determinant
comparison,

$$
 \left|H_{d,U}(z/x_d+y,z/x_d)\right|^2
      =|p_z|^2\prod_{i=1}^R(1+x_d^2 y^2 l_i^2).                    \tag{4}
$$

Restrict the ordered list to the observed width $d$.
Its covariance is $-s_d[1+(1-z)x_d B_z]C^{-1}$.
On an eigenvalue $i\eta$ of $B_z$, $\eta$ real,

$$
       |1+(1-i\epsilon)x_d i\eta|^2
              =(1+\epsilon x_d\eta)^2+x_d^2\eta^2
              \ge x_d^2\eta^2 .
$$

Normality before the unitary charge factor and sorting
therefore bound each singular value below by the
corresponding one of $s_d x_d B_z$. By the skew
unitary congruence in §2 of the exterior identity,
the product of the largest $h$ pair amplitudes is
attained by $2h$ orthonormal rows. Thus

$$
   |p_z|x_d^h\prod_{i=1}^h l_i
          \le s_d^{-h}\sup_{2h\ {\rm rows}}|F_z| .
$$

Extract $[y^{2h}]$ in (4). Its right side contains
$\binom Rh$ products, each at most the square of the
last bound. As $\epsilon\to0$, the left coefficient
tends to $[y^{2h}]H_{d,U}(y,0)^2$, which by positivity
dominates $([y^h]H_{d,U}(y,0))^2$. The supremum of
the undivided word converges by joint continuity on
the compact product of unit spheres at this field.
In particular no invertibility at zero or lower bound
on $|p_z|$ is needed. Taking square roots before
integration proves, including at $p_0=0$,

$$
 \boxed{\begin{aligned}
 [y^h]H_{d,U}(y,0)&\le
      \sqrt{\binom Rh}\,s_d^{-h}\sup_{2h\ {\rm rows}} |F_0|,\\
 \frac{[y^h]H_d(y,0)}{Z_0}&\le
      \sqrt{\binom Rh}\,(M(0)/s_d)^h .
 \end{aligned}}                                                       \tag{5}
$$

All suprema are measurable by taking countable dense
sets of rows. The proof uses only the original source
degree on the right, even in the presence of contacts.

For $s=\sigma_0<1$ the unnormalized first moment
$s\,\partial_s H_d(s,0)$ is at least $Z_0$. For
$s=\sigma<1$ at $d=b$ it is at least $3Z_0/4$,
since $A\le R$, $\Pr(B>0)\le\lambda$ and
$\mathbb E A=1$ at the calibrated pair. Hence, with
$q=2\sqrt R\,s M(0)$, (5) and $s_d\ge1/2$ imply
that $q\le1/3$ would give

$$
   \frac34\le\frac{s\,\partial_s H_d(s,0)}{Z_0}
          \le \sum_{\substack{h\ge2\\{\rm even\ counts}}}
                    h q^h
          =\frac{2q^2}{(1-q^2)^2}\le\frac9{32}.
$$

This proves the lower bounds. At $s=1$ they already
follow from $M(0)\ge1$.

## 4. Rank dependence of the finite algebra

Take only one width and the direct sum of $R/2$ identical
quartets with response eigenvalues $\pm iL/x_d$, each
twice, $L\ge1$. This is a test of the circle and charge
algebra. In each quartet one may take $C$ the direct
sum of two identical real skew unit pairs, chirality
exchanging the pairs and $D=(1+B_0)^{-1}$ with $B_0$
the stated diagonal response. For example take $d=1$
and this direct sum on the whole fine space. Then
$D+D^\dagger=2D^\dagger D$, $D^TC=CD$ and chirality
conjugates $D$ to its adjoint. With the single-field
law,

$$
  \frac{H_d(s,0)}{Z_0}=(1+L^2s^2)^{R/2},\qquad
  \sigma_0=\frac1{L\sqrt{R-1}},\qquad
  M(0)=\max(1,s_d\sqrt{1+L^2}) .
$$

Indeed the mean is $R L^2s^2/(1+L^2s^2)$ and every
covariance pair has the same amplitude. At fixed $L$
the loss $\sqrt R$ in (1) cannot be replaced by a
smaller power of $R$ from these identities alone.
This example imposes no physical Wilson kernel or
gauge measure. The actual $N$-dependence of $\sigma_0$
and a uniform positive lower bound on $\sigma$ at the
physical resolution remain open.

[Exact checks](check_overlap_all_width_pair_bounds_dec13.py)
test nested contacts, the imaginary identity, singular
limits, degree recovery, the moment and the rank example.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
