# Terminal mass marks and the gauge term in the mixed response

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and finite diagnostics. 13 December 2026, Los Angeles.
Input main **2082233b05a2929de465b934b5455ffeccfe7989**.

## 1. A conditional probability in the full integral

We check the [terminal marking proposal by Li Botao and
ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7669074450)
and prove bounds for the mixed response and the exact
contribution of the gauge mixture.

Keep $N=32b$, $b=3^j\ge3$, $V=N^4$, $r=12\cdot32^4$,
$x_b=2/(b+1)$ and $s_b=(1+b^{-1})/2$. The original gauge
measure $d\mu_\beta$ includes the smooth collar. Space
and gauge links are periodic and gluino time antiperiodic.
Use the [positive-exponent mass polynomial (1), (7), (9)](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905**
at the complete thermal adjoint half overlap $D$.
The [November polar identities, lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
**87963f7dd352d0ef4ef29b075298251b2d95ad86**
use a safe Hermitian kernel. Its sign is a self-adjoint
involution by the spectral theorem. Hence $2D-1$ is
unitary, including the exact zero modes of $D$.

In the whole fine space put $P=Q_b^T Q_b$ for the
original transported rows. Complete them in site and
color by ordered Gram–Schmidt on the remaining coordinate
vectors, skipping zero remainders and keeping the
identity on spin. This gives a measurable frame.
For nonnegative $s,t$ write

$$
  H_U(s,t)=p\!\left(x_b[sP+t(1-P)]\right),\qquad
  H_b(s,t)=\int H_U(s,t)\,d\mu_\beta .
$$

In the frame above the coefficient $p_\alpha(U)$ of a
monomial in the independent four-spin block masses is
nonnegative. Each exponent is in $\{0,1,2\}$. Their sum
is even by the quartet identity and the untwisted index.
Let $A$ be the sum on the terminal blocks and $B$ the sum
elsewhere. Thus $0\le A\le r/2$.
At positive $s,t$ the joint law of $U,\alpha$ is

$$
   \frac{p_\alpha(U)x_b^{A+B}s^A t^B}{H_b(s,t)}\,d\mu_\beta
$$

with counting over monomials. Write $\mathbb E_{s,t}$
for expectation and use the same subscripts for covariance.
The joint polynomial identities extend to the square
boundaries by finite sums, using $H_b\ge Z_0>0$.
Fixed-field conditionals are used only at positive masses.
On the diagonal the gauge law is exactly that of physical
mass $m=x_b t$, namely density $p(m1)/Z_m$ against
$d\mu_\beta$ with $Z_m=\int p(m1)\,d\mu_\beta$.

Write $T_b$ for the [true terminal top](terminal_normalization_equivalence.md)
**ef6705e3d242dbf45e254e813260a56b1f1575b1**.
The scalar identities of the exterior formula give

$$
 H_b(1,1)=Z_{x_b},\qquad H_b(0,0)=Z_0,\qquad
 s_b^{r/2}H_b(1,0)=\int T_b\,d\mu_\beta .
$$

At $(1,1)$, conditioning on $B=0$ gives the normalized
top gauge law. Conditioning on $A=B=0$ gives the
normalized massless vacuum. In particular

$$
 \boxed{\displaystyle
   \frac{\int T_b\,d\mu_\beta}{Z_0}
        =\frac{s_b^{r/2}}{\Pr_{1,1}(A=0\mid B=0)}.}                 \tag{1}
$$

The event $B=0$ includes contributions at $p(0)=0$.
No change of the physical source contact or division
by a vanishing density has been used.

## 2. Susceptibility and tilted masses

Logarithmic derivatives in $s,t$ give respectively
$\mathbb E A,\mathbb E B$. The mixed logarithmic
derivative is $\operatorname{Cov}(A,B)$. For $y\ge1$
define the following integral on a ray of fixed
terminal to complementary mass ratio,

$$
       I(y)=\int_0^{1/y}\mathbb E_{yt,t} A\,\frac{dt}{t}
           =\int_0^1\mathbb E_{s,s/y} A\,\frac{ds}{s}.
$$

It has an exact endpoint and an exact derivative,

$$
 \begin{aligned}
 I(\infty)&=\log\frac{H_b(1,0)}{Z_0},\\
 -y I'(y)&=\int_0^{1/y}\operatorname{Cov}_{yt,t}(A,B)\,\frac{dt}{t}.
 \end{aligned}                                                       \tag{2}
$$

Indeed at $t=0$ the second representation integrates
$\partial_s\log H_b(s,0)$. Differentiate that
representation before the endpoint to get the second
line. Both $\mathbb E A/s=\partial_s\log H_b$ and
$\operatorname{Cov}(A,B)/(st)=\partial_s\partial_t\log H_b$
are continuous on the closed square at fixed cutoff.
This justifies the limit, differentiation and absolute
integration on the triangle. Thus

$$
 \boxed{\displaystyle
 \log\frac{H_b(1,0)}{Z_0}
 = I(1)-\int_0^1\frac{dt}{t}\int_t^1
                     \operatorname{Cov}_{s,t}(A,B)\,\frac{ds}{s}.}   \tag{3}
$$

For the physical first term differentiate the terminal
mass at the common mass. Formula (7) of the exterior
estimate gives

$$
 I(1)=\frac12\int_0^{x_b}\frac{dm}{m}\,
  \mathbb E_m\operatorname{Tr}\left[
      Q_b\frac{m^2(1-D^\dagger D)}
            {D^\dagger D+m^2(1-D^\dagger D)}Q_b^T\right].            \tag{4}
$$

Here $\mathbb E_m$ uses the full gauge law at $m$.
The full fine fraction on the kernel is one.
The derivative in (2) follows the two masses at a
fixed ratio, whereas (3) sums every ratio.

## 3. A pointwise fluctuation estimate

For $s,t>0$ write $a_U,b_U$ for the conditional means
of $A,B$ at fixed links and $\operatorname{Cov}_U$,
$\operatorname{Var}_U$ for the conditional covariance
and variance. We prove

$$
  \boxed{\displaystyle
 |\operatorname{Cov}_U(A,B)|\le
              \min(\operatorname{Var}_U A,\operatorname{Var}_U B),
 \qquad
       \operatorname{Var}_U A\le 2a_U,\quad
       \operatorname{Var}_U B\le 2b_U.}                              \tag{5}
$$

This is for the full mass law at each field, even when
the massless coefficient vanishes. It is stronger than
the geometric-mean covariance bound when the variances
are different.

Use the [quaternionic occupation identity (1)](chiral_occupation_source_integral.md)
**dee919763e5ed617ab148b797c2ae71b0ec7711c**.
A line is a pair of complex coordinates related by the
antiunitary squaring to $-1$. Let $W$ be an isometry onto
the positive spectral subspace of the original Hermitian
Wilson kernel. At fixed links the occupation probability
of a set of lines of the prescribed size is the positive
square root of the complex Gram determinant of its rows
of $W$. The mass weight multiplies each occupied
negative chirality line and each empty positive chirality
line by its mass $m_i=x_b s$ or $x_b t$. Thus the mismatch
counts in the two groups are exactly $A,B$. This also
follows by the determinant square in exterior (1), since
$D=P_+\Pi+(1-P_+)(1-\Pi)$ for positive chirality $P_+$
and Wilson projection $\Pi=WW^\dagger$. The positive
polynomials agree after grouping both chiral lines
of each block.

Take a diagonal matrix $L$ with entries $\sqrt{m_i}$
on negative chirality and $1/\sqrt{m_i}$ on positive
chirality. After extracting the constant product of
all positive-chirality masses, the reweighted law is
again the same occupation measurement with isometry

$$
   W'=LW(W^\dagger L^2 W)^{-1/2},\qquad \Pi'=W'W'^\dagger .
$$

Indeed row scaling multiplies a full minor weight by
the product of the squared line scales. Right
normalization contributes the same inverse Gram
factor for every set. It is defined at every field
for positive masses whatever the kernel dimension.

For an occupied-line indicator $n_i$ define
$w_{ij}=\|\Pi'_{ij}\|_{\rm HS}^2/2$, using the
two-by-two block and squared Hilbert–Schmidt norm
$\operatorname{Tr}X^\dagger X$. For $i\ne j$,

$$
  \operatorname{Cov}_U(n_i,n_j)=-w_{ij},\qquad
  \operatorname{Var}_U n_i=\sum_{j\ne i\ {\rm lines}}w_{ij}.
$$

In fact the log generating function in the occupation
variables $z_i^{n_i}$ is
$\frac12\operatorname{Tr}\log(W'^\dagger\operatorname{diag}(z)W')$.
Two distinct derivatives at one give the first identity.
The fixed total size gives the second. Thus the variance
of a real linear combination with coefficients $f_i$ is
$\sum_{i<j\ {\rm line\ pairs}}w_{ij}(f_i-f_j)^2$.

For the mismatch on a line write $e_i=1$ for negative
chirality and $e_i=-1$ for positive, so its variable part
is $e_i n_i$. Let $T$ denote the terminal lines, $T^c$
the complementary ones. Then exactly

$$
 \begin{aligned}
 \operatorname{Cov}_U(A,B)
   &=-\sum_{\substack{i\in T,\ j\in T^c\\{\rm line\ pairs}}}
                                     e_i e_j w_{ij},\\
 \operatorname{Var}_U A
   &=\sum_{\substack{i\in T,\ j\in T^c\\{\rm line\ pairs}}}w_{ij}
     +4\sum_{\substack{i<j,\ i,j\in T,\ e_i\ne e_j\\{\rm line\ pairs}}} w_{ij}.
 \end{aligned}                                                       \tag{6}
$$

The analogous formula holds for $B$. Each variance
dominates the cross sum. Also
$\operatorname{Var}_U A\le2\sum_{i\in T\ {\rm lines}}
\operatorname{Var}_U n_i\le2a_U$ since the variance
of a binary mismatch never exceeds its mean. This
proves (5).

## 4. What survives gauge integration

Write $\operatorname{Cov}_{\rm g}$ for covariance of
conditional means in the **tilted gauge marginal**
$H_U(s,t)d\mu_\beta/H_b(s,t)$. Total covariance and (6)
give two nonnegative remainders exactly,

$$
 \begin{aligned}
 &\operatorname{Var}_{s,t} A \ \pm\ \operatorname{Cov}_{s,t}(A,B)
       -\operatorname{Cov}_{\rm g}(a_U,a_U\pm b_U)\\
 &\qquad =
 \mathbb E_{s,t}\left[
   \sum_{\substack{i\in T,\ j\in T^c\\{\rm line\ pairs}}}
                   (1\mp e_i e_j)w_{ij}
  +4\sum_{\substack{i<j,\ i,j\in T,\ e_i\ne e_j\\{\rm line\ pairs}}}w_{ij}
                \right]\ge0 .                                      \tag{7}
 \end{aligned}
$$

In particular any negative response larger in magnitude
than $\operatorname{Var}_{s,t}A$ requires negative gauge
covariance with the conditional **total** count.
For each fixed $0<t\le1$, integrating the conditional
term in absolute value gives

$$
 \int_t^1 \mathbb E_{s,t}|\operatorname{Cov}_U(A,B)|\,\frac{ds}{s}
 \le\int_t^1\operatorname{Var}_{s,t} A\,\frac{ds}{s}
 =\mathbb E_{1,t} A-\mathbb E_{t,t} A\le r/2.                        \tag{8}
$$

The first step uses (5) and total variance. No fixed
gauge approximation enters (8). The integral of the
last constant against $dt/t$ would diverge.

For clarity, a gauge mixture cannot in general be
omitted even if every individual occupation is rigid.
As an algebraic test use separate four-spin blocks
with $D=0$ or $D=1$ on each, so the mass polynomial
of a block is respectively $m_i^2$ or one. Take one
terminal block and $k$ complementary blocks. At a
fixed pair of positive masses choose a mixture so the
tilted law gives equal probability to a field with only
the terminal zero block and a field with just the $k$
complementary zero blocks. The two outcomes have
$(A,B)=(2,0),(0,2k)$. Then the complete variance of $A$
is one, the covariance is $-k$ and both conditional
variances vanish. The unweighted probabilities can
be chosen inversely proportional to the respective
positive mass monomials. Giving also positive weight
to an all-identity field restores a positive vacuum
and keeps the strict violation for $k>1$ at small
enough weight. This example tests the occupation
algebra only. It assigns no probabilities to physical
link configurations.

[Exact checks](check_overlap_mark_covariance_dec13.py)
test the tilted projection law, signed lines, mixture
and endpoint identities. The full normalized top
still requires a bound uniform in the cutoff on (3).

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
