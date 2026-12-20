# A lower integral from two complementary row volumes

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **eaca3d64be76d40d22a4b2b896387c53ae7ffec1**.

This finite estimate will be used on the **relative** determinant
of [boundary sign (4)](overlap_boundary_sign_dec20.md). Its
diagonal modulus is the input. Neither a positive-type assertion
about an inverse determinant nor an inverse of a mixed massless
matrix is required.

## 1. The analytic variables

Let $P$ be an orthogonal projection of finite rank $D>0$ on
a Hilbert space. Each sample $A$ supplies a trace class operator
$\Delta_A$ with $\|\Delta_A\|_1\le K$, and a list $t(A)$ with
$|t_i(A)|\le r_i\le1/2$,
$$
                 \sum_{\substack{i\\\mathrm{variables}}}\sqrt{r_i}
                    \le L .
$$
Take $K,L\ge0$. Suppose $M(t,u)$ is bounded by $C_0$ on
the two open unit polydiscs, holomorphic in every finite
selection of coordinates. In the countable case require
norm convergence at the given arguments on setting every
coordinate past $m$ to zero and sending $m$ to infinity.
Write $M_{AB}=M(t(A),t(B))$. Here the letter $M$ is reserved
for this auxiliary inverse. Assume joint measurability of
the data being integrated. Put
$$
 F_{AB}=\det\nolimits_{P}\!
     \left(1+P(\Delta_A+\Delta_B) M_{AB} P\right).
$$
The determinant is taken on $\operatorname{ran}P$. Suppose
$|F_{AA}|\ge3/4$ everywhere. For every probability law of
the samples and independent $A,B$ with this law,
$$
 \boxed{\displaystyle
 \mathbb E |F_{AB}|^{1/2}
 \ge \exp\{-C H[1+\log(1+D/H)]\},\qquad H=1+K+L .}                  \tag{1}
$$
Only $C_0$ enters the constant. In particular no support
condition on the singular values at $A\ne B$ occurs here.

## 2. The row expansion

Write $X=P\Delta_A M_{AB}P$, $Y=P\Delta_B M_{AB}P$ on the
common finite space. By finite cycling,
$$
 F_{AB}=\det\begin{pmatrix}1+X&X\\Y&1+Y\end{pmatrix}.
                                                                    \tag{2}
$$
Indeed the addition to the identity factors as
$\binom X Y(1\ \ 1)$. Expand on the first $D$ rows.
For each $0\le k\le D$ use the minors of $(1+X\ \ X)$
taking $k$ columns from the second half. Pair them with
the **complementary** minors of $(Y\ \ 1+Y)$ taking $k$
columns from the first half, with the Laplace signs included
in the latter list. This is an ordinary bilinear product of
two vectors of length $\binom Dk^2$.

Holding $A$ fixed, in the first vector replace $t(B)$ by
a variable $u$. Holding $B$ fixed, in the second replace
$t(A)$ by $t$. Both vectors on their full polydiscs have
Euclidean norm at most
$$
                              2^{-k} e^{3 C_0 K}.                   \tag{3}
$$
For example double the second half of $(1+X\ \ X)$.
The squared volume of the resulting rows is the sum of
squared moduli of all maximal minors by Cauchy–Binet, with
factor $4^k$ on the stated list. The rows are an isometry
in row convention plus $(X\ \ 2X)$ of trace norm at most
$\sqrt5 C_0 K$. In decreasing order each singular value is
bounded by one plus the corresponding singular value of
the perturbation by min–max. Their product is at most
$e^{3 C_0 K}$. Double the first half for the second list.
This proves (3), which also bounds the norm of each Taylor
coefficient by the finite Cauchy formula on radii tending
to one. For countably many coordinates take coefficients
on the finite restrictions at the origin. Their absolute
majorant at the given lists is summable since
$\prod_i(1-r_i)^{-1}\le e^{2L}$. Thus the series equals
the specified norm limit. Variables of radius zero can be
omitted.

Let the multi-indices $\alpha,\gamma$ of the two series
have finite support. With $r^\alpha$ the product of the
corresponding powers, put
$$
                    w_{k,\alpha,\gamma}=4^{-k} r^{\alpha+\gamma}.
$$
Each term is the bilinear pairing of the first coefficient
at $A$ times $t(A)^\gamma$ with the second at $B$ times
$t(B)^\alpha$. Its vector norm product is at most
$e^{6 C_0 K} w_{k,\alpha,\gamma}$. Moreover
$$
 \sum_{\substack{k,\alpha,\gamma\\\mathrm{minor\ and\ series\ labels}}}
              \sqrt{w_{k,\alpha,\gamma}}
      \le 2\prod_{\substack{i\\\mathrm{variables}}}
                   (1-\sqrt{r_i})^{-2}
      \le 2 e^{8L}.                                                 \tag{4}
$$
The last bound uses $-\log(1-x)\le4x$ up to $1/\sqrt2$.

## 3. The diagonal and the integral

Take any $n$ samples $A_i$, allowing repetitions, and form
the matrix with entries $F_{A_i A_j}/n$. A term above has
rank at most $\binom Dk^2$ and trace norm at most
$e^{6 C_0 K}w_{k,\alpha,\gamma}$.
In fact the product is a matrix of first rows divided by
$\sqrt n$ times the transpose of the matrix of second rows
divided by $\sqrt n$. Bound its trace norm by the product
of Hilbert–Schmidt norms. This uses no conjugation in (2).

Keep the terms with $w_{k,\alpha,\gamma}\ge e^{-C_1 H}$.
By (4) the discarded trace norm is at most
$2\exp(6 C_0 K+8L-C_1 H/2)\le1/4$ for large fixed $C_1$.
The retained terms number at most $2\exp(8L+C_1H/2)$ and
have $k\le C_1H/\log4$. Their total rank is bounded by
$$
                 R=\left\lceil\exp\{C H[1+\log(1+D/H)]\}\right\rceil .
$$
Use $\binom Dk\le(eD/k)^k$ for $k>0$ and monotonicity
of $k\log(eD/k)$ up to $D$, or $2^D$ if $D\le C_1H$.
All these bounds are independent of $n$.

The trace norm of the original sample matrix is at least
$3/4$, by pairing with a diagonal unitary removing the
diagonal phases. Its singular values after the first $R$
sum to at most $1/4$ by rank interlacing with the remainder.
Consequently the sum of the first $R$ singular values,
padded by zeros if needed, is at least $1/2$. Cauchy–Schwarz
gives
$$
 \frac1{n^2}\sum_{\substack{1\le i,j\le n\\\mathrm{sample\ pairs}}}
                            |F_{A_i A_j}|^2\ge \frac1{4R}.           \tag{5}
$$
For independent draws average (5) and send $n$ to infinity.
The diagonal part vanishes because $|F_{AB}|\le e^{2 C_0 K}$
by the singular product bound. The off-diagonal expectation
therefore obeys the same lower bound. Finally
$|F_{AB}|^2\le e^{3 C_0 K}|F_{AB}|^{1/2}$, proving (1).

The [exact checks](check_overlap_relative_volume_dec20.py)
include nonsymmetric complex inverses, complementary minors,
zero mixed determinants, phases and the trace and rank
estimates. The comparison with the original infinite
spectral space is made separately.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
