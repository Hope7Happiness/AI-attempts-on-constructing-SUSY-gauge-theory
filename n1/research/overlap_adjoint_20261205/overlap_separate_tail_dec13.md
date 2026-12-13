# Parity controls both terms of the mixed response separately

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and finite diagnostics. 13 December 2026, Los Angeles.
Input main **a6bd444ca3bf59537b5a3920684ddb84b9fa277e**.

## 1. A pointwise occupation bound

Retain the original thermal adjoint overlap, transported
terminal rows, positive Berezin exponent and smooth gauge
collar of [the two mass counts (1)–(8)](overlap_mark_covariance_dec13.md)
**3051cc570a56d7e46d332fb29ac1939ac7c57ec1**.
Keep $N=32b$, $b=3^j\ge3$, $\beta/\log N$ in a compact
positive interval, periodic links and spatial spin,
antiperiodic time spin. The terminal rank is
$r=12\cdot32^4$, $R=r/2$. The terminal and complementary
masses are $x_b s,x_b t$ with $x_b=2/(b+1)$.
At fixed links $U$ and $0<s,t\le1$ use the full tilted
occupation projection $\Pi'$ of mass-mark §3. Write $T$
for the terminal quaternionic lines and
$w_{ij}=\|\Pi'_{ij}\|_{\rm HS}^2/2$ with the original
complex Hilbert–Schmidt norm. The terminal and complementary
counts of mismatches from the positive-chirality reference
are $A,B$. They have the same parity in the untwisted law.

We prove a bound **before adding any signs**,

$$
  \boxed{\displaystyle
   |\operatorname{Cov}_U(A,B)|\le
     \sum_{\substack{i\in T,\ j\notin T\\{\rm line\ pairs}}}w_{ij}
     \le 3\,\mathbb E_U[B\,\mathbf1_{\{A\ {\rm odd}\}}].}            \tag{1}
$$

Here $\mathbb E_U$ and $\operatorname{Cov}_U$ condition on
the links under the two positive masses. No division at
zero mass occurs.

Let $X$ be the compression of $\Pi'$ to $T$ with
quaternionic eigenvalues $p_i\in[0,1]$. Denote the middle
sum in (1) by $v$. Since $\Pi'$ is a projection,

$$
   v=\tfrac12\operatorname{Tr}_{\mathbb C}(X-X^2)
     =\sum_{i\ {\rm terminal\ eigenvalues}}p_i(1-p_i)
     \le\mathbb E_U B .
$$

Indeed the sum over each complementary line is at most
its binary occupation variance by mass-mark (6), hence
at most its mismatch probability. That same formula
gives the first inequality in (1).

By the [occupation determinant (1)](chiral_occupation_source_integral.md)
**dee919763e5ed617ab148b797c2ae71b0ec7711c**,
the generating polynomial for the number of occupied
terminal lines is
$\prod_{i\ {\rm terminal\ eigenvalues}}(1-p_i+z p_i)$.
To see this use weight $z$ on the occupied terminal lines.
The compression to the occupied plane and $X$ have the
same nonzero eigenvalues by singular values. The formula
extends from $z>0$ by polynomial identity. Since $A$
differs modulo two from that number by a fixed parity,

$$
 |\mathbb E_U(-1)^A|^2
   =\prod_{i\ {\rm terminal\ eigenvalues}}[1-4p_i(1-p_i)]
   \le e^{-4v}.
$$

For $v\le1$ it follows that

$$
 \mathbb E_U[B\,\mathbf1_{\{A\ {\rm odd}\}}]
  \ge\Pr_U(A\ {\rm odd})\ge(1-e^{-2v})/2
  \ge v/(1+2v)\ge v/3,
$$

using parity of $B$ in the first step.

For $v\ge1$ condition on a mismatch on a single
complementary line $j$ of positive mismatch probability.
Writing $p=\Pi'_{jj}$ as a real quaternionic scalar
and $c=\Pi'_{Tj}$ as a column, the new terminal
occupation generating polynomial uses the compression

$$
    X'=X-cc^\dagger/p\quad\text{for occupation},\qquad
    X'=X+cc^\dagger/(1-p)\quad\text{for vacancy}.
$$

Indeed, for any set of terminal lines the probability
that all are occupied equals the quaternionic determinant
of their compressed projection. This follows by extracting
their joint multilinear term in weights $1+z_i$ from
the occupation determinant, or by scaling all their
weights by the same variable and taking its top coefficient.
With $j$ included take a Schur complement at $p$.
For vacancy subtract that joint probability from the
unconditioned one and use affinity in a rank-one update.
This affinity follows by factoring the positive definite
compression and using its single changed eigenvalue,
then by continuity on the positive semidefinite boundary.
Zero cross columns at $p=0,1$ give the deterministic cases.
Both compressions lie between zero and one by Schur
complements of $\Pi'$ and $1-\Pi'$. Expanding the
terminal generating polynomial in powers of $z-1$
now gives the stated rule.

The smaller and larger compressions are $Y$ and
$Y+dd^\dagger$ for a quaternionic column $d$. With
$q=d^\dagger d$ one has $0\le q\le1$ and
$0\le d^\dagger Yd\le q-q^2$. Thus the change of
half the complex trace of the matrix minus its square
from smaller to larger is

$$
          q-q^2-2d^\dagger Yd\in[-1/4,1/4].
$$

The new value is at least $3/4$. The same parity
calculation gives conditional odd probability at least
$(1-e^{-3/2})/2\ge1/3$ since
$1+3/2+(3/2)^2/2>3$. Multiply by the probability
of the conditioning mismatch and add over complementary
lines. This gives $\mathbb E_U[B\,\mathbf1_{\{A\ {\rm odd}\}}]
\ge\mathbb E_U B/3\ge v/3$, proving (1).

## 2. Integrating the odd degrees without a logarithmic loss

Write $H_b(s,t)$ for the full integrated mass polynomial.
Use the [common calibration (1)–(2)](overlap_common_tail_dec13.md)
**18d50f00321de7be1eaa9802447a977cddd82b94**,
$0<\lambda\le1/(4R)$,
$t_*=\min_{0\le s\le1}t_\lambda(s)$,
$\delta=\lambda/(1-\lambda)$, where the complementary
mean at $t_\lambda(s)$ is $\lambda$. Take $0<t\le t_*$.
For odd $i\in[1,R-1]$ write $c_i(t)$ for the coefficient
of $s^i$ in $t\partial_t H_b(s,t)$. Then

$$
     \int_0^1\frac{c_i(t)s^i}{H_b(s,t)}\frac{ds}{s}
            \le \pi\,\delta\,t/t_* .                                 \tag{2}
$$

To prove it replace the denominator by $H_b(s,0)$.
The resulting integrand against $ds/s$ is at most
$\delta t/t_*$ by the **undivided** first moment at
$t_*$ and $H_b(s,0)\ge(1-\lambda)H_b(s,t_*)$.
For nonzero $c_i(t)$ it attains its maximum at some
$u\in(0,1]$, since $H_b(0,0)=Z_0>0$.
At this point $\mathbb E_{u,0}A=i$ for $u<1$ and
$\mathbb E_{u,0}A\le i$ for $u=1$, by differentiation.

Set $x=\log(s/u)$. All possible $A-i$ under the law
at $(u,0)$ are odd integers. Outside $(-1,1)$ the
exponential $e^{x y}$ lies above the line through its
values at $y=\pm1$, by convexity. Consequently

$$
 \frac{H_b(s,0)}{H_b(u,0)}(s/u)^{-i}
  =\mathbb E_{u,0}e^{x(A-i)}
  \ge\cosh x+(\mathbb E_{u,0}A-i)\sinh x\ge\cosh x.
$$

At $u=1$ one uses $x\le0$. The integral of
$1/\cosh x$ over the line equals $\pi$ by
substitution $e^x$. This proves (2).

## 3. Two absolute bounds in the original gauge law

For $0<L\le t_*$ put the two integrals on
$0<t\le L$, $0<s\le1$. All expectations now include
the gauge marginal $H_U(s,t)d\mu_\beta/H_b(s,t)$.
Write $a_U,b_U$ for the conditional means and
$\operatorname{Cov}_{\rm g}$ for covariance in this
marginal. Adding the $R/2$ odd degrees in (2) yields

$$
 \begin{aligned}
 \int_0^L\frac{dt}{t}\int_0^1
     \mathbb E_{s,t}|\operatorname{Cov}_U(A,B)|\,\frac{ds}{s}
 &\le \int_0^L\frac{dt}{t}\int_0^1
                          \mathbb E_{s,t}v\,\frac{ds}{s}
 \le \frac{3\pi}{2}R\delta L/t_* ,\\
 \int_0^L\frac{dt}{t}\int_0^1\!
  \left(|\operatorname{Cov}_{\rm g}(a_U,b_U)|
       +\mathbb E_{s,t}|\operatorname{Cov}_U(A,B)|\right)
                    \frac{ds}{s}
 &\le (1+3\pi)R\delta L/t_* .                                      \tag{3}
 \end{aligned}
$$

For the second line subtract the mean conditional
covariance from the full covariance and apply the
common calibration (2). The estimate needs no
cancellation between fields, lines or the two
covariance terms on the left of (3). In particular
the fieldwise part allows arbitrary measurable line
pair multipliers of modulus at most one in mass-mark
(6). The bound on the gauge term concerns the given
two conditional means.

These estimates retain all charged and vacuum-null
contributions. They control the endpoint for a varying
$\lambda$ without a factor $\log(1/\lambda)$.
They do not yet control the intermediate masses or
the absolute terminal normalization.

[Exact checks](check_overlap_separate_tail_dec13.py)
test the parity and conditioning argument, the
cross sum, and the odd-degree envelope.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
