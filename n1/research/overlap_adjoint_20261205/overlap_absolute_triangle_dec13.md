# Absolute mixed response over all mass ratios and its separation by count

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and finite diagnostics. 13 December 2026, Los Angeles.
Input main **2082233b05a2929de465b934b5455ffeccfe7989**.

## 1. The unrestricted triangle

Keep $N=32b$, $b=3^j$, $V=N^4$, $\beta/\log N$ in a compact
positive interval and the thermal half overlap with the
original smooth gauge collar. Use the terminal projection
of rank $r=12\cdot32^4$, $R=r/2$, $x_b=2/(b+1)$ and the
[positive mark law (1)–(8)](overlap_mark_covariance_dec13.md)
**3051cc570a56d7e46d332fb29ac1939ac7c57ec1**.
Its polynomial $H_b(s,t)$ uses masses $x_b s,x_b t$ on
the terminal rows and their complement. The two exponents
$A,B$ obey $0\le A\le R$, $B\ge0$, $A+B$ even. Use the
integrated law, including contributions on vacuum-null
fields. At $s=e^{-x},t=e^{-y}$ put

$$
 F(x,y)=\log\frac{H_b(e^{-x},e^{-y})}{Z_0},\qquad
 L=F(0,0)=\log\frac{Z_{x_b}}{Z_0},\qquad
 I(1)=\int_0^\infty\mathbb E_{e^{-x},e^{-x}} A\,dx .
$$

In this note subscripts on $F$ indicate ordinary derivatives.
The Hessian is the covariance matrix of $A,B$. On the
triangle $0\le x\le y<\infty$ denote integration against
$dx\,dy$ by $\int_\triangle$. Then

$$
 \boxed{\displaystyle
 \int_\triangle F_{yy}
 =\int_0^\infty\mathbb E_{e^{-x},e^{-x}} B\,dx=L-I(1).}              \tag{1}
$$

Indeed at fixed $x$ the mean of $B$ decreases to zero
as $y$ increases to infinity, since the constant term
is positive. On the diagonal integrate
$-(d/dx)F(x,x)=\mathbb E(A+B)$.

At each point of the triangle take an independent copy
$(A',B')$ from the same law, including fresh links.
Use the absolute product

$$
 D=\tfrac12\mathbb E\big[|A-A'|\,|B-B'|\big].
$$

It dominates $|F_{xy}|$ by the two-copy covariance
formula. Integer differences give a global bound,

$$
 \boxed{\displaystyle
 \int_\triangle |F_{xy}|\le\int_\triangle D
                \le (R-1)(L-I(1)).}                                  \tag{2}
$$

If $|B-B'|=1$ the terminal difference is odd, hence
at most $R-1$ in modulus since $R$ is even. For
$|B-B'|\ge2$ use $R\le(R-1)|B-B'|$. Multiply by the
complementary difference in modulus and use (1).
More generally the part of $D$ with $|B-B'|>K$ for
integer $K\ge0$ integrates to at most
$R(L-I(1))/(K+1)$ by the same square estimate.

Let $a_U,b_U$ be the means at fixed field and take
gauge covariance in the tilted marginal. Then also

$$
 \boxed{\displaystyle
 \int_\triangle\big(
    |\operatorname{Cov}_{\rm g}(a_U,b_U)|
        +\mathbb E|\operatorname{Cov}_U(A,B)|\big)
       \le (R+1)(L-I(1)).}                                          \tag{3}
$$

The conditional term is at most $F_{yy}$ by the
projection inequality (5) in the mark law and total
variance. Subtract the mean conditional covariance
from $F_{xy}$ to obtain the gauge term, and use (2).
Thus the [bounded-ratio estimate (5)](overlap_susceptibility_gain_dec13.md)
**593b04916c6f8c1c9209a09a82a5260fd583ff32**
has an absolute extension through $s/t=\infty$,
with the loss of its small factor. In the original
coupling range the upper bound is at most
$C_r V\beta^{-221/220}$.

## 2. Localizing both counts, including close large counts

A restriction on $|B-B'|$ still admits two arbitrarily
large adjacent counts. Write $D_{>K}$ for the same
nonnegative two-copy expression restricted instead to
$\max(B,B')>K$. For **every** $0\le v\le T$ one has

$$
 \boxed{\begin{aligned}
 \int_\triangle D_{>K}
 \le{}&\sqrt{RT(L-I(1))}\\
 &+R\left(T+\frac1{K+1}\right)
    \exp\big(F(v,v)+Rv-(K+1)(T-v)\big).
 \end{aligned}}                                                       \tag{4}
$$

For $y\le T$ use $D\le\sqrt{F_{xx}F_{yy}}$ by
Cauchy–Schwarz on the two differences. At fixed $y$,

$$
 \int_0^y F_{xx}\,dx=
       \mathbb E_{1,e^{-y}}A-\mathbb E_{e^{-y},e^{-y}}A\le R .
$$

Integral Cauchy–Schwarz and (1) give the first term.
The same first term bounds the integral in (3) restricted
to $y\le T$, by conditional and marginal Cauchy–Schwarz
and the decomposition of both variances.

For $y\ge T$ use
$D_{>K}\le R\,\mathbb E[B\,{\bf1}_{B>K}]$ by symmetry
and $|B-B'|\le\max(B,B')$. Write $h_{ij}$ for the
coefficient of $s^i t^j$ in $H_b/Z_0$. By positivity
the denominator is at least one. Dropping $e^{-ix}$
for terminal **integer** $i$ and integrating first in
$x$, then in $y$, gives the bound

$$
 R\sum_{\substack{0\le i\le R,\ j>K\\{\rm monomials}}}
          h_{ij}(T+1/j)e^{-jT}.
$$

Use $e^{-jT}\le e^{-(i+j)v}e^{Rv-(K+1)(T-v)}$ and
sum. This proves (4) even at $T=0$.
For an explicit choice take $v=0$,
$T=(L+1)/(K+1)$. Then

$$
       \int_\triangle D_{>K}
       \le\frac{\sqrt{R(L+1)(L-I(1))}}{\sqrt{K+1}}
                     +\frac{R(L+2)}{e(K+1)}.                         \tag{5}
$$

This bound applies to the actual absolute contribution
of excluded pairs with the full denominator.

There is also a version using only the retained counts.
Let $F^{[K]}$ be the log of the polynomial with $j\le K$
only, still divided by $Z_0$. Its Hessian is evaluated
in its own normalized law. Then

$$
 \boxed{\begin{aligned}
 \int_\triangle |F_{xy}-F^{[K]}_{xy}|
 \le{}& 2\sqrt{RTL}\\
 &+3R\left(T+\frac1{K+1}\right)
    \exp\big(F(v,v)+Rv-(K+1)(T-v)\big).
 \end{aligned}}                                                       \tag{6}
$$

For $y\le T$ use the same proof on the two polynomials,
each with log ratio at most $L$ at $(0,0)$. For $y\ge T$
let $q=\Pr(B\le K)>0$. The covariance contribution of
two retained copies is exactly $q^2 F^{[K]}_{xy}$.
Its change when restoring the truncated normalization
is bounded by $2\Pr(B>K)RK$, using $|F^{[K]}_{xy}|\le RK$.
Add $D_{>K}$ to obtain a bound by
$3R\mathbb E[B\,{\bf1}_{B>K}]$ and integrate as above.
The signed endpoint $H_b(1,0)$ itself is unchanged by
truncation. Equation (6) estimates the **absolute**
change of the mixed derivative over the entire triangle.

## 3. Calibrated cut and the finite-row estimates it uses

For a second choice let $u$ solve
$\mathbb E_{u,u}(A+B)=1$ and set $v=\log(1/u)$.
By the [calibration proof (1)–(4)](overlap_calibrated_sea_dec13.md)
**59bf085ff794429fb746a0aa82717348afa39556**,
$F(v,v)\le\log2$. With $K=0$ and
$T=(R+2)v$, (4) therefore yields

$$
       \int_\triangle D\le
       \sqrt{R(R+2)v(L-I(1))}
               +2R((R+2)v+1)e^{-v}.                                \tag{7}
$$

Indeed $D_{>0}=D$. The same bound with the last term
multiplied by three holds for (3), since at each point
$\mathbb E|\operatorname{Cov}_U(A,B)|\le R\mathbb E B$
by the conditional two-copy formula. Use the joint
Cauchy–Schwarz bound for the part below the cut.
The last term tends to zero. Thus the choice depends
only on the positive physical calibration and the
pressure ratio. A bound on $v$ independent of the
cutoff would contradict the bulk estimate.

For clarity we give the finite details of the calibration
when used also for the full terminal source comparison.
The lower bulk estimate $3V(x_b u)^2/128\le1$ gives
$u\le\sqrt{128/3}/(N^2x_b)\le64/N$.
Since $\beta/\log N$ stays in a fixed compact positive
interval, $u/\delta\to0$ for
$\delta=32^4\beta^{-1/220}(\log\beta)^4$.
For $0<\rho\le1$ the ratio of the comparison mass
$x_b\rho u^R$ to $m_0=x_bu$ is $\rho u^{R-1}\le1/2$
eventually. Thus the sum of its positive powers is
at most $2\rho u^{R-1}$. Each row expansion for $h<R$
uses at most $2^{2h}$ subsets of the $2h$ rows.

Here is explicitly the singular-value step in that
comparison. For a skew matrix $X$ and a matrix $J$ of
$2h$ unit rows, dependent rows give a zero Pfaffian.
Otherwise write $J=LW$ by orthonormalizing rows, with
$WW^\dagger=1$ and $|\det L|\le1$ by the Gram determinant.
For decreasing singular values $\sigma_i$, the rank
approximation characterization gives
$\sigma_i(WXW^T)\le\sigma_i(X)$ by compressing any rank
less than $i$ approximant with the two contractions.
Thus

$$
 |\operatorname{Pf}(JXJ^T)|^2
     =|\det L|^2\,|\det(WXW^T)|
     \le\prod_{i=1}^{2h}\sigma_i(X).
$$

Apply this to the compressed fine pairing in calibration
(5) and include the undivided vacuum before taking the
limit to singular $D_z$. The Berezin integrand is a
finite polynomial in $z$, and the quartet upper bound
there does not depend on an inverse at the singular
point. These details ensure the same calibration applies
to the entire row algebra. Equations (1)–(7) here require
only the positive count law and the scalar calibration.

## 4. What the pressure-sized bound permits

The order of the loss in (2) cannot be decreased to a
vanishing fraction of $L$ just from the homogeneous
small terminal fraction and the occupation algebra.
For an algebraic example take a positive number $P$,
an integer $n\ge1$, and use

$$
 H(s,t)=(1+x_b^2t^2)^n(1+e^P t^2+e^{P/2}s^2).
$$

The common factor is a product of complementary
quartets at squared singular value $1/2$, divided by
their zero-mass value. The remaining three terms are
obtained from identity blocks, one zero complementary
block or one zero terminal block, with the positive
mixture weights adjusted for $x_b^2$ as in the mark
law §4. The vacuum is one in these units. At any fixed
positive homogeneous count the expected terminal
fraction is at most $1/(1+e^{P/2})$, since the two
nonconstant terms of the second factor have the
same total degree. The mixed derivative is nonpositive:
writing $a=e^{P/2-2x}$ and $d=e^{P-2y}$ it is
$-4ad/(1+a+d)^2$. Consequently by the mark identity (3),

$$
 \begin{aligned}
 \int_\triangle |F_{xy}|
 &=\log(1+e^{P/2})
     -\frac{\log(1+e^P+e^{P/2})}{1+e^{P/2}},\\
 L&=n\log(1+x_b^2)+\log(1+e^P+e^{P/2}).
 \end{aligned}
$$

For instance take $n=V$ and $P=V\beta^{-221/220}$.
Then $n x_b^2/P\to0$ and the quotient of the two
displayed quantities tends to $1/2$. This is a test of
coefficient algebra only. It gives no such mixture of
the physical link laws. A cutoff-uniform bound on the
actual terminal ratio still requires more information.

[Exact checks](check_overlap_absolute_triangle_dec13.py)
test the two-copy inequalities, conditional terms,
truncation, tail integration and homogeneous example.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
