# Uniform high-mode expansion at arbitrary terminal weights with independent fine tags

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and exact diagnostics. 13 December 2026, Los Angeles.
Input main **f073dbaf3f3caefe03f11efa0e5420c6e93fbf92**.

## 1. Two expansions of the unmodified joint source

Keep [joint contact §§1–3](overlap_joint_contact_dec13.md)
**a12142651cb00a9047d38adf5149cf9e5c763b5d** and the
[proposal and derivation by Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7687360465).
Take the full adjoint thermal half overlap $D$, $N=32\cdot3^i$,
$V=N^4$, original positive Majorana exponent, periodic gauge
and spatial spin, antiperiodic time, smooth gauge collar
$d\mu_\beta$ and auxiliary division. Keep independent tags
on $\lambda,\chi,\chi_b$ at mass zero, now with arbitrary
nonnegative real diagonal weights $W,W_{\rm aux},W_t$
constant on sites within each list. The terminal weights
can be arbitrarily large. Use $2R$ tested terminal slots
with coisometry $Q$ at ternary width $3\le b\le N/32$.
Put $s=\|W\|_{\rm op}^2$, $s_b=(1+b^{-1})/2$,
$x=x_b=2/(b+1)$ and $H=s_b W_t^2$.

For $0<h\le1$ let $K_{\rm hi}$ be the fine operator
$D^{-1}-1$ on singular values greater than $h$, zero
elsewhere. The circle gives $\|K_{\rm hi}\|_{\rm op}\le1/h$.
Take either $\delta=1$ to expand all the high covariance
or $\delta=0$ to keep the pure fine high quadratic exactly.
In both cases put

$$
 \begin{aligned}
 E&=\begin{pmatrix}
   \delta W K_{\rm hi}W&\sqrt x\, W K_{\rm hi}Q^T\\
   \sqrt x\,Q K_{\rm hi}W&xQ K_{\rm hi} Q^T
 \end{pmatrix},
 & L&=\begin{pmatrix}1&0\\0&H^{1/2}\end{pmatrix},\\
 d&=\frac{\|E\|_{\rm HS}^2}{2(1-x)^2},
 &2(1-x)^2d&\le
 \frac{\delta\sum_{i\ {\rm fine\ slots}}W_i^4+2R(2sx+x^2)}{h^2}.
 \end{aligned}                                                       \tag{1}
$$

Here $\|\cdot\|_{\rm HS}$ is the Hilbert–Schmidt norm.
In its fine block use $2W_i^2W_j^2\le W_i^4+W_j^4$
with both row and column square sums bounded by $h^{-2}$.
In the other blocks use $\|Q\|_{\rm HS}^2=2R$.
All auxiliary tags stay in their original Gaussian.
Use $\eta$ for the other two lists together and $C$
for the charge on them. With $F$ the complete original
polynomial and $z$ complex set

$$
      F(z)=\exp[(z-1)\eta^T L E L C^{-1}\eta/2]F .
$$

This preserves every contact, all high vacuum factors
and all kernel insertions. At $\delta=1$ the value at
zero is the joint low polynomial. At $\delta=0$ that
value also contains the original pure fine high factor,
an explicit Gaussian independent of the terminal tags.

Use the coefficient Hilbert norm $\|\cdot\|_1$ at squared
radius one. At any field where $F$ is nonzero define

$$
   \gamma=\frac{\langle F(0),F'(0)\rangle}{\|F(0)\|_1^2},
   \qquad G_j=[z^j]\,e^{-\gamma z}F(z),
$$

with the first argument conjugate linear. We prove

$$
 \boxed{\begin{aligned}
 \|e^{-\gamma z} F(z)\|_1&\le e^{d|z|^2}\|F(0)\|_1,\\
 \left|\log\frac{\|F\|_1}{\|F(0)\|_1}-\operatorname{Re}\gamma\right|
        &\le d,\\
 |\gamma|&\le2\sqrt{R d}\qquad(\delta=0).
 \end{aligned}}                                                       \tag{2}
$$

At $F=0$ take zero coefficients and omit the logarithm.
The first line yields the proposed centered series with
a cost uniform even at unbounded terminal weights.
The retained fine choice removes the fine fourth powers
from the error.

## 2. Uniform inverse with both contact factors

First take $D$ invertible. Write $T$ for the joint quadratic
at zero before right multiplication by $C^{-1}$, outside
the independent auxiliary. By joint contact (3),

$$
 \frac{T+T^\dagger}{2}=U=A A^\dagger+
                 \begin{pmatrix}0&0\\0&(1-x)H\end{pmatrix},
 \qquad A=\binom{W}{\sqrt x\,H^{1/2}Q}.
$$

Indeed the terms from the low inverse minus one and the
retained high block are anti-Hermitian. The same identity
holds at every real interpolation parameter. With $1$
the identity of the necessary size, set

$$
 B=\begin{pmatrix}1&T\\-T^\dagger&1\end{pmatrix},
 \qquad J=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
 \qquad L_2=\operatorname{diag}(L,L).
$$

The Hermitian part of $(1+J)^\dagger B$ is
$\operatorname{diag}(1+U,1+U)\ge(1-x)L_2^2$.
Take $y=B^{-1}L_2 v$ in this inequality. Since $J$
commutes with $L_2$ and $\|1+J\|_{\rm op}=\sqrt2$,

$$
   (1-x)\|L_2y\|^2\le\sqrt2\|L_2y\|\|v\|,\qquad
   \boxed{\|L_2B^{-1}L_2\|_{\rm op}\le\sqrt2/(1-x).}                 \tag{3}
$$

This uses neither a lower bound on the weights nor
an inverse of $H$. The positive terminal noise coefficient
$1-x$ remains essential in this proof.

## 3. The complex parallel coefficient and remainder

By the skew norm determinant in joint contact (3),
the fourth power of $\|F(z)\|_1/\|F(0)\|_1$ is
$\det(1+Y)$ with

$$
 Y=L_2B^{-1}L_2
         \begin{pmatrix}0&zE\\-\overline z E^\dagger&0\end{pmatrix},
 \qquad \|Y\|_{\rm HS}^2\le8 d |z|^2 .
$$

This follows by factoring out $B$ and exchanging factors.
Apply $\log\det P\le\operatorname{Tr}(P-1)$ on
$P=(1+Y)^\dagger(1+Y)$. The log norm ratio is at most
$\operatorname{Re}\operatorname{Tr}Y/4+\|Y\|_{\rm HS}^2/8$.
Its linear term equals $\operatorname{Re}(\gamma z)$
by differentiating the squared Hilbert norm at zero.
At $\delta=0$ the rank of $E$ is at most $4R$ from
its last rows and columns. Thus the trace bound with
rank $8R$ gives the last line of (2), by choosing
the phase of $z$.

For real interpolation parameter $t$ the second derivative
of the log norm is minus one quarter the real trace
of the square of the same matrix $Y$ with $z=1$
and $B$ evaluated at $t$. Its modulus is at most $2d$
by (3) and Hilbert–Schmidt Cauchy. Integration proves
the second line of (2).

For a singular field use the circle perturbation in
joint contact §3 with the **original fixed high subspace**.
It commutes with the perturbed operator and is stable
under the charge transpose, since $D^\dagger D$
is a polynomial in $D$ and $D^\dagger$, which commute
and obey the charge transpose. The high inverse therefore
converges on that fixed subspace. The undivided polynomial
and all Taylor coefficients converge. The exterior
multiplication defining $F(z)$ is invertible for each
$z$, so a nonzero $F$ has nonzero $F(0)$ also at the limit.
This proves (2) through exact saturation.

For all integers $j\ge1$ and $r>1$, Parseval on the
circle of radius $r$ and Cauchy give

$$
 \boxed{\displaystyle
 \frac{\left\|F-e^\gamma
       \sum_{\substack{0\le k<j\\{\rm Taylor\ orders}}}G_k\right\|_1}
      {\|F\|_1}
 \le e^d\,\frac{r^{-j}}{\sqrt{1-r^{-2}}}
                                  \sqrt{e^{2dr^2}-1}.}              \tag{4}
$$

Indeed subtract the constant squared norm from Parseval
before bounding the tail. Take zero absolute error
at a zero field. The bound relative to
$e^{\operatorname{Re}\gamma}\|F(0)\|_1$ omits $e^d$.
For $\delta=0$ one may instead use $F(0)$ without
the scalar correction. The relative error in original
norm units is at most the right side of (4) at $j=1$
plus $e^d(e^{2\sqrt{Rd}}-1)$, by (2).

## 4. Physical mass zero

Take $W=\sqrt{s}\,1$, $s\le m_0$ on the calibrated
family of joint contact §1. In particular $s\le C/N^2$.
The coefficient $\delta=1$ gives bounded $d$ for
$b\ge c N^{2/3}$ at fixed $h>0$, since $R\le6V/b^4$.
Thus at $r=\sqrt2$ the series has arbitrarily small
relative error by increasing $j$ uniformly in the cutoff.
With $\delta=0$,

$$
 d\le C_h(N^2/b^5+N^4/b^6),\qquad
 \sqrt{R d}\le C_h(N^3/b^{9/2}+N^4/b^5).
$$

The centered first term suffices at $b/N^{2/3}\to\infty$,
and the uncorrected value at zero suffices at
$b/N^{4/5}\to\infty$. In particular at $b=N/32$
the uncorrected relative error is at most $C_h/N$.
The pure fine high Gaussian is retained in these last
three statements.

All errors can be divided by $\|G_t\|_1\|G_{\rm aux}\|_1$,
maximized over the terminal weights and integrated against
$d\mu_\beta/Z_0$, with a bounded gauge spectator of modulus
at most one. By (1) of joint contact the resulting error
is bounded by the same uniform relative bound times

$$
       \frac{e^{3Vs^2+Rs x/2}}{Z_0}
                      \int p(s1+xP)\,d\mu_\beta .
$$

Here $P=Q^TQ$. The integral in original massless units
is still required for absolute convergence.
[Exact checks](check_overlap_joint_high_dec13.py)
test (3), the linear coefficient, curvature, rank
and singular limits.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
