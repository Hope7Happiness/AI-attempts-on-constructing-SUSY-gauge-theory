# A single absolute scalar difference for restoring every overlap weight profile

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **96d601d6f07390f0d1c848af32c4023ecf9e216e**.

## 1. Full and low sources at their original scale

Use [the all-weight supremum (1)–(4)](overlap_all_weight_supremum_dec13.md)
**d602d6f8eb6379a033603e6922dfbb6c0ac78212** and [saturated rows (1)](overlap_saturated_rows_dec13.md)
**f3908e5c8912b28f3e2cba70c52d6b438a9e5ba1**. This keeps the full adjoint
half overlap $D$ at $N=32\cdot3^i$, periodic gauge
and spatial spin, antiperiodic time spin, the
positive Majorana exponent, original auxiliary
division and smooth gauge collar $d\mu_\beta$.

At ternary width $b\le N/32$ choose the prescribed
$2R$ rows $Q$ on any nonempty set of terminal sites.
Keep $x_b=2/(b+1)$, $s_b=(1+b^{-1})/2$, $0<h\le1$.
For arbitrary nonnegative site weights $W$ use
the original ordinary polynomial $F(W)$, its
low factor $F_h(W)$ with all high scalar factors
and their common contact $G(W)$ at $H=s_b W^2$.
Write $\|\cdot\|_1$ for the Hilbert norm of all
ordered coefficients. At fixed links keep the
two mass insertions $p(x_b)$ and $p_h(x_b)$
at $x_b Q^T Q$ with the same row set for all
weight choices. Set

$$
               \epsilon=x_b\sqrt{e R(h^{-2}-1)}
$$

where $e$ is the natural exponential base. Then

$$
 \boxed{\begin{aligned}
 |p(x_b)-p_h(x_b)|
   &\le\sup_W \frac{\|F(W)-F_h(W)\|_1}{\|G(W)\|_1}\\
   &\le |p(x_b)-p_h(x_b)|+\epsilon\min(p(x_b),p_h(x_b)).
 \end{aligned}}                                                       \tag{1}
$$

The two scalars inside the absolute value refer
to the **same field**. No inflated low mass or
power of a likelihood ratio occurs in (1).

## 2. Remove the change of top scalar before differentiating

Use the kernel image $\mathcal V=Q\ker D$.
If $Q$ is not injective on the kernel then all
sources in the numerator vanish and so do both
scalars. Otherwise use $\omega>0$, $L,E$ of
saturated rows (1), with the factors $x_b$ already
in both compressed matrices on $\mathcal V^\perp$.
For real $t$ put $X=L+tE$ and

$$
       P(t)=\omega\det(1+X^\dagger X)^{1/4}.
$$

Thus $P(0)=p_h(x_b)$, $P(1)=p(x_b)$ and
$P(t)>0$ even at zero vacuum. Let $F(t,W)$
use a multiple $t$ of the original high quadratic
so $F(0,W)=F_h(W)$ and $F(1,W)=F(W)$. We claim

$$
 \boxed{\displaystyle
 \left\|\frac{d}{dt}\frac{F(t,W)}{P(t)\|G(W)\|_1}\right\|_1
       \le\sqrt{\frac e2\operatorname{Tr}
                       [(1+X^\dagger X)^{-1}E^\dagger E]} .}         \tag{2}
$$

To see this, continue only the numerator to
$t+z$ for complex $z$. It is entire. Put
$M=1+X^\dagger X$ and
$\gamma=P'(t)/P(t)=\tfrac12\operatorname{Tr}(M^{-1}X^\dagger E)$.
The trace is real since $M^{-1}X^\dagger$ and $E$
are anti-Hermitian by $X^\dagger=-X$. By the
all-weight supremum (3),

$$
 \begin{aligned}
 \frac{\|F(t+z,W)\|_1}{P(t)\|G(W)\|_1}
   &\le \left(\frac{\det(1+(X+zE)^\dagger(X+zE))}{\det M}\right)^{1/4}\\
   &\le \exp\left(\operatorname{Re}(\gamma z)+c|z|^2\right),\qquad
           c=\tfrac14\operatorname{Tr}(M^{-1}E^\dagger E).
 \end{aligned}                                                       \tag{3}
$$

Indeed conjugate the matrix in the numerator
by $M^{-1/2}$ and use $\log y\le y-1$ for each
positive eigenvalue $y$. The two linear traces
give $4\operatorname{Re}(\gamma z)$ before division
by four.

Multiply the entire vector on the left before
taking its norm by $\exp(-\gamma z)$. The derivative
at zero of this vector is exactly the derivative
in (2). Cauchy's formula bounds it by
$\rho^{-1}\exp(c\rho^2)$ for every $\rho>0$.
Take $\rho^2=1/(2c)$ if $c>0$, and let $\rho$
increase to infinity otherwise. This proves (2).
In particular it estimates the complex difference
with the original phase, including weight choices
where the vector itself vanishes.

By [quadratic restoration §1](overlap_quadratic_restoration_dec13.md)
**3884d7539f9c773d7aea2d245f5d59cf9ec483e9**, $\operatorname{Tr}(E^\dagger E)
\le 2R x_b^2(h^{-2}-1)$. Integrate (2) for
$0\le t\le1$. The endpoint vectors divided by
their respective top scalars and common contact
norm have norm at most one by all-weight supremum
(1). Their distance is at most $\epsilon$.
Subtract the smaller top scalar times each such
vector and apply the triangle inequality for (1).
The lower bound follows at $W=w\,1$ by the reverse
triangle inequality and passage to $w\to\infty$.

## 3. Consequences after gauge integration

Use the original massless partition $Z_0$.
Write $T,T_h$ for the integrals of $p(x_b),p_h(x_b)$
in units $d\mu_\beta/Z_0$ and put

$$
      A=\frac1{Z_0}\int |p(x_b)-p_h(x_b)|\,d\mu_\beta.
$$

Then

$$
 \boxed{\begin{aligned}
 A&\le\sup_W\frac1{Z_0}\int
     \frac{\|F(W)-F_h(W)\|_1}{\|G(W)\|_1}\,d\mu_\beta\\
  &\le\frac1{Z_0}\int\sup_W
     \frac{\|F(W)-F_h(W)\|_1}{\|G(W)\|_1}\,d\mu_\beta\\
  &\le A+\tfrac12\epsilon(T+T_h-A).
 \end{aligned}}                                                       \tag{4}
$$

Use Fatou's lemma along common weights for the
first line, and $2\min(u,v)=u+v-|u-v|$ on
nonnegative scalars for the last. In particular
$A\to0$ and boundedness of **either** $T$ or
$T_h$ suffice for both integrated errors to vanish
when $\epsilon\to0$. The converse implication to
$A\to0$ holds without any growth condition.
For all sites $R=6(N/b)^4$, so $N^4/b^6\to0$
suffices for this high factor at fixed $h>0$.

There is also a test without any boundedness
assumption on $T,T_h$. Let $\nu,\nu_h$ have
densities $p(x_b)/T,p_h(x_b)/T_h$ against
$d\mu_\beta/Z_0$. Their total variation distance
$d_{\rm TV}$ is half the integral of the absolute
difference of these densities. In (4) replace
$F(W),F_h(W)$ by $F(W)/T,F_h(W)/T_h$ respectively.
Both middle quantities are now between

$$
              2d_{\rm TV}
         \quad\text{and}\quad 2d_{\rm TV}+\epsilon(1-d_{\rm TV}).
$$

Indeed apply the endpoint argument following (3)
to these scaled vectors. The top probabilities
here describe relative errors. Returning to the
original normalization requires the sizes in
(4). No scalar variation or size estimate under
the physical gauge integral is assumed.

[Exact checks](check_overlap_scalar_difference_dec13.py)
test the cancellation in the logarithmic derivative,
the normalized tangent, the endpoint inequalities
and the two different absolute integrals.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
