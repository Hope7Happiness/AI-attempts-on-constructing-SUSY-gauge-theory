# Ordered inverse errors for the complete thermal overlap

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **999fd6460215c329e1c815440620d8f3c0f4580d**.

We prove the [positive probe estimate (1) of Li Botao
and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7676713805)
at **2e304602a1040db9a389b5f5fcf8d2ed04d8318c** with
a smaller leading error for every $1\le p<2$. The proof
also gives higher powers and separates the high part at zero.

## 1. Statements

Use [the complete laws in §1](overlap_logarithmic_cost_dec13.md)
**fab3712802ffa5f5e131a1cf3d86986ab8e60672**.
Thus $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ ranges in a
fixed compact positive interval. The gauge and spatial spin
fields are periodic and the temporal spin is antiperiodic.
Use the original smooth collar and positive Majorana exponent.
Take expectation in **any** sea at mass in $[0,1]$, or any
joint coefficient law $\pi_j$, $0\le j\le j_{\rm f}(1/2)$.
Independently choose a test mass $0\le m\le1$ and put

$$
 A=\mathrm{chir}\,D_m,\qquad D_m=D+m(1-D),\qquad
 T=\sqrt\beta,\quad q=\frac{\log\beta}{\sqrt\beta}.
$$

Here $D$ is the original adjoint half overlap. Use the
entire averaged parametrix $K$ and residual $L=AK-1$
of [geometric transport §§1–3](../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md)
**fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497**
at this test mass. Write $s_i(X)$ for singular values in
decreasing order with multiplicities, starting at one.
Thus $\|X\|_p^p=\sum_{i\ {\rm singular\ slots}}s_i(X)^p$
and $\|X\|$ is the largest singular value.
For every fixed $1\le p<\infty$, $0<m\le1$, put $u=\max(q,m)$.
Then

$$
 \boxed{\displaystyle
 \frac1V\mathbb E\|A^{-1}-K\|_p^p
 \le C_p\left[\frac{q^4}{m^p}+
 \begin{cases}
 \beta^{-p/2}&1\le p<2,\\
 \beta^{-1}\log^3(2+1/u)&p=2,\\
 \beta^{-p/2}u^{4-2p}\log^p(2+1/u)&2<p<4,\\
 q^4 u^{-4}\log(u/q)&p=4,\\
 0&p>4 .
 \end{cases}\right]}                                               \tag{1}
$$

In particular every bounded gauge-dependent matrix $J$ of
norm at most one satisfies
$V^{-1}\mathbb E|\operatorname{Tr}J(A^{-1}-K)|\le C/\sqrt\beta$
for $m\ge\beta^{-3/2}(\log\beta)^4$, by trace duality.

Use $|D|=(D^\dagger D)^{1/2}$ and the spectral projection
$\Pi_>=\mathbf1_{\{|D|>q\}}$. At $m=0$ read $\Pi_>A^{-1}$
as inversion on this spectral space and zero on its complement.
This makes sense since $A$ is Hermitian and commutes with
$|D|$, by the sign formula and
$A^2=m^2+(1-m^2)|D|^2$ (at $m=1$, $\mathrm{chir}$ commutes
with $|D|^2=(D+D^\dagger)/2$). For $0\le m\le1$,

$$
 \boxed{\displaystyle
 \frac1V\mathbb E\|\Pi_> A^{-1}-\Pi_>K\|_p^p
 \le C_p
 \begin{cases}
 \beta^{-p/2}&1\le p<2,\\
 (\log\beta)^3/\beta&p=2.
 \end{cases}}                                                       \tag{2}
$$

## 2. Keeping the distance in the transport error

On the common geometric event the estimates below hold
simultaneously in $m$. Write $r=1+d(x,y)$ for the periodic
graph distance plus one. In geometric (4) the widths double
from one to $W=\min(r,1/q)$ after inactive terms cancel.
The number of active terms is at most $C\log(2r)$, including
the at most two transition terms. The last ratio $r/W$ is
one for $r\le1/q$ and at most $3\log\beta$ for $1/q<r\le3T$,
where $\log(2r)\ge c\log\beta$. Thus the sum of square roots
of successive ratios is at most $C\log(2r)$.
With $b_1,b_2$ the two bounds on the hop defect in (5)
there, the same rectangle estimate (3) gives for $h\ge1$

$$
 b_1^2\le C h\frac{\log^2(2r)}{\beta},\qquad
 \frac1V\sum_{y\ {\rm sites}} b_2^2
 \le C\left(\frac{\log^2(2r)}{\beta}e^{-ch}
                                 +\frac{r^2 q^2}{\beta}\right)      \tag{3}
$$

at fixed displacement. The last term uses the unchanged
width sum at most $Cr$. Constants may depend on the fixed
exception exponent in geometric (1).

For any orthonormal list of length at most $Vv^4$ write
$S(X)^2=\sum_{i\ {\rm list}}\|X^\dagger u_i\|^2$.
For $q\le v\le4$ we claim

$$
 S(K)\le C\sqrt V v,\qquad
 S(L)\le C\sqrt{V/\beta}\,v\log(2+1/v).                             \tag{4}
$$

The first bound is geometric (8). For the second, its
contour identity bounds the residual apart from the cutoff
commutator by the exponential convolution of the hop
defect times $Cr^{-3}$. Shifts by distance $d$ multiply
radii and the logarithms in (3) by at most $C(1+d)$,
absorbed by exponential decay. On a dyadic shell
$R\le r<2R$ the first contribution to $S(L)/\sqrt V$
therefore costs at most $C v^2 R \sqrt{h/\beta}\log(2R)$
by both block row and column sums. The second costs at most

$$
 \frac C{\sqrt\beta}
      \left(\frac{\log(2R)}R e^{-ch/2}+q\right)
$$

by weighted Cauchy–Schwarz, (3) and at most $CR^4$
displacements in the Hilbert–Schmidt sum. For $vR\ge1$
use both Hilbert–Schmidt bounds with $h=1$. For $vR<1$
take $h=1+C_0\log(1/(vR))$ with $cC_0\ge4$, using
$(vR)^2\sqrt h\le C(vR)^{3/2}$. Including the commutator
and exponentially small tail as in geometric §3 gives

$$
 \frac{S(L)}{\sqrt V}
 \le \frac C\beta+\frac C{\sqrt\beta}
  \sum_{\substack{1\le R\le4T\\ {\rm dyadic\ shells}}}
 \left[\frac{\log(2R)}R\min(1,(vR)^{3/2})+q\right]
 \le C\left[\frac{v\log(2+1/v)}{\sqrt\beta}+q^2\right].
$$

Up to $R=1/v$ the first sum grows at least geometrically.
Above this radius its extra logarithm increases at most
linearly in the shell number against geometric decrease.
The additive $q^2$ is absorbed since $v\log(2+1/v)$
is increasing and $\log(2+1/q)\ge c\log\beta$.
This proves (4).

## 3. Singular value comparison

For $m>0$ one has, on **all** fields,

$$
                   \|K\|\le C\min(T,1/m).                         \tag{5}
$$

Indeed the free kernel obeys $C r^{-3}(1+mr)^{-8}$.
In [the shifted grid proof §2](../joint65_20261211/transported_resolvent_dec12.md)
**29b4b06c515540e9473371e487e814a2859debd6**
use $A_{\rm f}^{-1}$ at mass $m$, stopping at scale
$\max(m,1/N)$. The [free symbol in variational counts §4](overlap_variational_counts_dec13.md)
**1af1e364563d6ac58782112b98aec6d471d609f7**
and the mass identity give least singular value at least
$c(|k|+m)$ on the principal cube at momentum $k$.
Derivatives of the direct symbol of every fixed order
are bounded. Hence order $l$ derivatives of its localized
inverse on scale $h$ cost $C_l h^{-1-l}$, excising
$|k|<\pi/(2N)$ smoothly when $m<1/N$ as in that proof.
The bound per piece $C_l h^3(1+h d(x,y))^{-l}$ gives
the asserted decay on summing for $l>11$. The transport
is contractive, so summing $C R(1+mR)^{-8}$ in dyadic
shells through $2T$ in both directions proves (5).
The bound $CT$ alone holds also at $m=0$.

Write $X=A^{-1}$ for (1) and $X=\Pi_> A^{-1}$ for (2).
In each case the error is $-XL$. On the good event, for
$i\ge C_1 Vq^4$ with $C_1$ sufficiently large and
$v=(i/V)^{1/4}$,

$$
 \begin{aligned}
 s_i(X)&\le C/\max(v,m),&
 s_i(L)&\le\frac{C\log(2+1/v)}{\sqrt\beta\,v},\\
 s_{2i-1}(XL)&\le s_i(X)s_i(L).
 \end{aligned}                                                       \tag{6}
$$

Indeed the geometric count through $c_1 v$ is strictly
less than $i$ by taking $C_1$ large and $c_1$ small.
Use also the mass gap. Apply (4) to the first $i$ left
singular vectors and divide by $\sqrt i$ for $L$.
For the product restrict to vectors orthogonal to the first
$i-1$ right singular vectors of $L$ whose images under $L$
are orthogonal to the first $i-1$ right singular vectors of
$X$. The codimension is at most $2i-2$, giving (6) whenever
$2i-1$ is in range.

The first $O(Vq^4)$ values for (1) cost at most $C_p Vq^4/m^p$
by (5) and the gap. For (2) the corresponding cost for $X$
is $C_p Vq^{4-p}$. For $\Pi_>K$ the squared sum through
the same rank is at most $CVq^2$ by (4) with enlarged
parameter and contraction on the left. Hölder gives
$C_p Vq^{4-p}$ for $p\le2$. These estimates add with a
constant by restricting to the first left singular vectors
of the difference and using the triangle inequality for
the Schatten norm there. Compression decreases each singular
value by the subspace characterization.

For the rest group (6) by dyadic values of $(i/V)^{1/4}$
and divide by $V$. The cost is at most

$$
 \frac{C_p}{\beta^{p/2}}
 \sum_{\substack{q\le v\le 4\\ v/q\ {\rm dyadic}}}
  \frac{v^{4-p}\log^p(2+1/v)}{\max(v,m)^p}.                         \tag{7}
$$

For $v\ge u$ the power is $4-2p$. The sum before the
prefactor is bounded by a constant for $p<2$, by
$C\log^3(2+1/u)$ at two, and by
$C_p u^{4-2p}\log^p(2+1/u)$ above two. For $q\le v<m$
and $p<4$ the increasing power $4-p$ gives at most
$C_p m^{4-2p}\log^p(2+1/m)$ by summing back from $m$,
again with a polynomial factor in the shell number.
For $p\ge4$ bound each $\log(2+1/v)/\sqrt\beta$ by $Cq$.
The high part then costs $C_p q^p u^{4-2p}\le C_p q^4/m^p$,
since $q\le u$ and $m\le u$. For $q\le v<m$ the cost
at four is $C q^4 m^{-4}(1+\log(m/q))$, and above four
the decreasing power gives $C_p q^4/m^p$.

Finally [coefficient laws (2)–(3)](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**
and Cauchy–Schwarz transfer the exceptional probability
to at most $e^{-V q^2/3}$ under each law, since
$\beta^{-221/220}=o(q^2)$. There the per-volume costs
are at most $C_p/m^p$ in (1) and $C_p(T+1/q)^p$ in (2).
This finishes both estimates even for arbitrarily small
positive test mass. The projector in (2) leaves an unestimated
low inverse at zero. No uniform physical susceptibility
or rescaled two-cutoff statement follows here.

[Exact checks](check_overlap_ordered_inverse_dec13.py)
test the subspace comparison, residual and shell sums.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
