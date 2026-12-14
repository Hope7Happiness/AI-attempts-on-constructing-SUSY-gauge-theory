# Sharp clipping and rational subtraction in the original signed Wilson normalization

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D06 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proofs and exact diagnostics.
13 December 2026, Los Angeles. Input main
**468ccf41cf0011d40676fa10e60f9961fd9c7ca2**.

We prove [the proposal of Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7685283276),
including both comparisons and the
[joint diagnostics](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7685293660),
and reduce the upper cost using a singular-value
count on every exact defect sector. The spectral
functions are precisely those of Renko6626 and
native ChatGPT Astra,
[R176 §§1–2 on #303](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/4f2905c5e93940df2e8d74f299713e95af7d1d8f/n1/research/november_d06_rotation_recovery_20261203/sharp_clipping_uv176.md)
**a52295f277b8d37f842e59d9fc41aa47a681889d**.
Only that definition and its scalar calculation
enter below. We reproduce the calculation so this
comparison does not depend on any branch integration.

## 1. All sixteen spin signs

Keep the [residual inverse (1)–(3)](wilson_residual_inverse_dec13.md)
**6d453ad30ab30b8d115e12e9153796c43f855654**
and [defect cost (1)–(2)](wilson_defect_cost_dec13.md)
**ddf655349c3d4c094d74a606e9473ce096e3d07a**.
On $V=N^4$ take periodic gauge, any of the sixteen
real spin signs $\eta$ including thermal time with
periodic space, $\beta=4/g^2$ with $\beta/\log N$
in a compact positive interval,
$0<c<c'<2G_0+4I_W$, $-c g^2<m\le1/2592$.
Put $d=(c'-c)g^2$, $D=D_W^\eta(m)$ and keep

$$
 d\mu_{\rm g}=e^{-S_W/g^2}dU,\qquad
 P_m=\operatorname{Pf}(-C D)/\operatorname{Pf}(C),\qquad
 Z_m=\int P_m\,d\mu_{\rm g}>0
$$

with product Haar probability and the original
charge divisor. Let $s_i$ be the singular values
of $D$ once per Majorana pair, including zeros.
The pair structure follows from the skew form
$-C D$ by unitary congruence, as $C$ is unitary.
In particular $\prod_{i\ {\rm pairs}}s_i=|P_m|$.

For $u>0$ use $M_u=\prod_{i\ {\rm pairs}}\max(s_i,u)$.
For fixed integers $\ell\ge1$, $K\ge0$, put
$p=\ell(K+1)$ and

$$
 \begin{aligned}
 r(s)&=\frac{u^{2\ell}s^{2\ell}}{(u^{2\ell}+s^{2\ell})^2},\\
 G^{[K]}_{u,\ell}
  &=\prod_{i\ {\rm pairs}}(s_i^{2\ell}+u^{2\ell})^{1/(2\ell)}
       \exp\!\left[-\frac1{2\ell}
         \sum_{\substack{1\le j\le K\\{\rm Taylor\ orders}}}
          \frac{\binom{2j}{j}}{2j}r(s_i)^j\right] .
 \end{aligned}
$$

The exponential is inside the product. At all
large $N$ and $0<u\le d/2$,

$$
 \boxed{\displaystyle
  0\le \frac{\int M_u d\mu_{\rm g}}{Z_m}-1
    =\frac{\int |M_u-P_m|d\mu_{\rm g}}{Z_m}
                       \le C V e^{-\kappa/g^4}.}                     \tag{1}
$$

For $0<u\le d/4$ put $H_1(d)=1+\log(1/d)$
and $H_p(d)=d^{2-2p}$ for $p>1$. Then

$$
 \boxed{\displaystyle
 e^{c_{\ell,K} V u^{2p}}\le
 \frac{\int G^{[K]}_{u,\ell}d\mu_{\rm g}}{Z_m}
 \le e^{C_{\ell,K} V u^{2p} H_p(d)}
                 (1+C V e^{-\kappa/g^4}).}                          \tag{2}
$$

Here $c_{\ell,K}>0$ and the ratio minus one
is again the integrated absolute difference
from $P_m$ divided by $Z_m$. Relative to using
only the sector gap $d/2$, the power cost
in the upper exponent gains $d^2$ for $p>1$.
The gauge measure and original sources are unchanged.

## 2. One determinant comparison on each sector

Through the upper residual endpoint $m_1$ use the
exact event $\Omega_S$ with bad boxes $S$,
their site projection $P_S$, total size $n_S$,
and $G=\Omega_\varnothing$. On it set

$$
 M=D+c'g^2 P_S,\quad
 p_S=\operatorname{Pf}(-C M)/\operatorname{Pf}(C),\quad
 B=D M^{-1}=1-c'g^2P_S M^{-1}.
$$

The cited residual bounds give
$\sigma_{\min}(M)\ge d/2$ and
$\|B-1\|_{\rm tr}\le C g n_S$ in the trace norm,
using the one-sided projection estimate. Above
$m_1$ take $S=\varnothing$ everywhere. Then
accretivity gives $\sigma_{\min}(D)\ge m_1\ge d/2$
eventually. On $G$ the real Pfaffian is positive
by defect cost §2 and positive-mass continuation.

Write $\sigma_j(A)$ for **all** singular values
of a matrix on $n=12V$ slots, in decreasing order.
For $0<u\le d/2$,

$$
 \begin{aligned}
  M_u^2
  &= \max_{0\le k\le n}
       u^{n-k}\|\wedge^k(B M)\|_{\rm op}\\
  &\le |\det M|\prod_{j\ {\rm slots}}\max(1,\sigma_j(B))
   \le |p_S|^2 e^{\|B-1\|_{\rm tr}} .
 \end{aligned}                                                       \tag{3}
$$

Indeed the exterior norm in degree $k$ equals
the product of the $k$ largest singular values
by singular-value decomposition, including one
at degree zero. Use submultiplicativity and
$u^{n-k}\|\wedge^k M\|\le|\det M|$. Finally
$\sigma_j(B)\le1+\sigma_j(B-1)$ by the variational
principle. On $G$ we have $M_u=P_m$ exactly.
On the remaining sectors bound $|M_u-P_m|$
by $2M_u$ and use (3) and defect cost (1)–(2)
with a sufficiently large fixed coefficient of
$g n_S$. This proves (1) since $M_u\ge|P_m|$.

## 3. Counting through the gap of the shifted matrix

For $v\ge d/4$ the number of full singular
values of $M$ at most $2v$ is bounded by $C V v^2$.
Indeed on their right singular subspace the
quadratic form of the zero-mass Wilson real part is
at most $2v+\max(0,-m)\le C v$ on unit vectors,
since the shift is nonnegative. The returning-walk
heat bound in residual inverse §3 at time $1/v$
and the variational principle give $C(1+V v^2)$.
The one is absorbed by $V d^2$ for large $N$.
Below $d/4$ the count is zero.

The dimension of the right singular subspace of
$B$ below $1/2$ is at most $2\|B-1\|_{\rm tr}$.
Indeed on that subspace $B-1$ has norm at least
$1/2$ on unit vectors. Intersect the orthogonal
complement of the small subspace of $M$ with
the inverse image under $M$ of the complement of
the small subspace of $B$. Every nonzero vector
there has image under $D=B M$ of length strictly
greater than $v$ times its own. Codimensions add
as an upper bound, giving at every $v>0$

$$
       \#\{i:s_i\le v\}
             \le C g n_S+C V v^2\mathbf1_{\{v\ge d/4\}} .            \tag{4}
$$

The count now uses one slot per pair and the
inequality also covers exact singularities.

## 4. The exact scalar remainder

For each factor with singular value $s$ the
unsubtracted logarithmic excess over the sharp
factor, times $2\ell$, is

$$
 -\log\frac{1+\sqrt{1-4r(s)}}2
       =\sum_{\substack{j\ge1\\{\rm Taylor\ orders}}}
             \frac{\binom{2j}{j}}{2j}r(s)^j .
$$

Indeed the argument of the logarithm equals
$\max(s^{2\ell},u^{2\ell})/(s^{2\ell}+u^{2\ell})$.
Differentiate the left side in $r$ to get
$[(1-4r)^{-1/2}-1]/(2r)$ and use the binomial
series. At $r=1/4$ use monotone convergence to
$\log2$. After subtraction the remaining scalar
logarithm is at least its first retained term
and at most $(4r)^{K+1}\log(2)/(2\ell)$ by factoring
out $(4r)^{K+1}$ from the positive tail.
In particular for $s\ge u$ it is between
$c_{\ell,K}(u/s)^{2p}$ and $C_{\ell,K}(u/s)^{2p}$
since $(u/s)^{2\ell}/4\le r\le(u/s)^{2\ell}$.
At $0\le s<u$ it is nonnegative and bounded.

By (4) the cost below $d/4$ is at most $C g n_S$.
For the rest sum over $v\le s_i<2v$ with
$v=2^j d/4$, $j\ge0$, through $13$, the uniform
stencil norm bound. The cost is at most

$$
 C_{\ell,K}
  \sum_{\substack{d/4\le v\le13\\{\rm dyadic\ bands}}}
        (u/v)^{2p}(g n_S+V v^2)
       \le C'_{\ell,K}[g n_S+V u^{2p}H_p(d)] .
$$

Multiply by (3) after taking its square root and
exponentiating this cost. Summing sectors by
defect cost (1)–(2) proves the upper bound in (2).

For the lower bound the onsite stencil is
$(4+m)1$, so
$2\sum_{i\ {\rm pairs}}s_i^2=\|D\|_{\rm HS}^2\ge108V$
at these masses. Since $s_i\le13$, at least
$48 V/13^2$ pairs exceed one. Their first retained
terms give the lower exponent in (2) on every field
relative to $M_u$. Integrate using (1). Pointwise
$G^{[K]}_{u,\ell}\ge M_u\ge P_m$, proving the
absolute-difference assertion.

In particular for constants $0<c_0\le C_0<\infty$
and $c_0 N^{-1/2}\le u\le C_0 N^{-1/2}$, the ratio
in (2) tends to one **exactly when** $p\ge5$.
Indeed then its upper exponent is at most
$C N^{4-p}\beta^{2p-2}$, while for $p\le4$ its
lower exponent is at least $c N^{4-p}$. This
includes the subtraction $\ell=1,K=4$ without
any change of pole scale. At $p=4$ the lower
bound distinguishes convergence to one from
mere boundedness. This normalization result
does not put the Ward mass in the stated band
or pay the source factors of a two-link estimate.

[Exact checks](check_wilson_clipped_normalization_dec13.py)
test clipping, rank defects, the rational tail and
the first retained term.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
