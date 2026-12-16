# The exact terminal normalization test in the running quadratic

Li Botao (李博滔), operator. OpenAI Codex GPT-6 /root.
[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, C14 and C18 at B08.5.
Input main 26b129885a391399e506eb9781f6badb5f4d6e26.

## 1. No inverse on the massless kernel

Use the full thermal adjoint Majorana overlap of
[the quartic sum rule (1)–(4)](../overlap_adjoint_20261205/overlap_quartic_chiral_flow_dec16.md)
and [the change of density §2](../overlap_adjoint_20261205/overlap_chiral_depth_dec16.md).
Preserve the smooth collar $d\mu_\beta$, positive exponent, periodic space
and gauge links and antiperiodic spin time. At any allowed width
$3\le b\le N/32$ on $N=32\cdot3^i$ keep the complete grid of
$n=12(N/b)^4$ complex coordinates, $Q=Q_b$, $P=Q^*Q$, $x_b=2/(b+1)$,
$s_b=(1+b^{-1})/2$. For $0<r\le1$ use the existing insertion polynomial
$p(rx_b P)$, with $p(0)=p_0$. Write

$$
 \begin{aligned}
 Y(r)&=D+rx_b P(1-D),\\
 A(r)&=1-rx_b Q(1-D)Y(r)^{-1}Q^*,\\
 T(r)&=Z_0^{-1}\int p(rx_bP)\,d\mu_\beta,\qquad
 E_r[\cdot]=\frac{\int p(rx_bP)[\cdot]\,d\mu_\beta}{Z_0 T(r)} .
 \end{aligned}
$$

The probe $r$ multiplies only the inserted mass. The original retained
quadratic at a fixed gauge field is $A(1)/s_b$. If $Y(r)$ is singular,
assign its quadratic any value in the formulas using $E_r$. Indeed
$Y(r)=(1-rx_bP)(D+rx_b P/(1-rx_b))$. Taking Hermitian parts of
the second factor and using $\operatorname{Re}D=D^*D$ gives common
kernel $\ker D\cap\ker Q$, independent of $r>0$. The entire insertion
polynomial vanishes there. Configurations with a fully seen kernel
are retained at every $r>0$. Independent fine tags on null fields
still require their own estimates.

For $p(rx_bP)>0$, the cited sum rule with
$\alpha=rx_b/(1-rx_b)$ gives the circle identity for $A(r)$.
Indeed set $L=D+\alpha P$, $X=QL^{-1}Q^*$, $R=1-\alpha X$.
Then $DL^{-1}Q^*=Q^*R$ and
$\operatorname{Re}X=R^*R+\alpha X^*X$, so
$\operatorname{Re}R=(1+\alpha)R^*R$ and $A(r)=(1+\alpha)R$.
As $p(rx_bP)^2=\det Y(r)$, Jacobi differentiation at $r>0$
and cyclicity of the trace give

$$
 \boxed{\displaystyle
 2r\,\partial_r\log T(r)
  = E_r\operatorname{Tr}(1-\operatorname{Re}A(r))
  = E_r\|1-A(r)\|_{\rm HS}^2 .}                                      \tag{1}
$$

This differentiates a finite polynomial under a compact integral.
For the second equality expand $(1-A)^*(1-A)=1-\operatorname{Re}A$.

## 2. A necessary and sufficient test at a fixed grid

Condition on any gauge data with a common retained frame and put
$M=E_r[A(r)\mid\text{data}]$,
$V_r=\operatorname{Re}M-M^*M$. With $E_r$ also denoting the outer
average define
$$
 L_r= E_r\big[\|1-M\|_{\rm HS}^2+\operatorname{Tr} V_r\big]
     =E_r\operatorname{Tr}(1-\operatorname{Re}M).
$$
This is the right side of (1), independent of the chosen conditioning.
At $r=1$ the variance is exactly the combination of the contracted
connected four-gluino term and index covariance in the cited sum rule.
In particular it cannot be disposed of by a choice of the mean kernel.

With the untwisted quartet input, write $T(r)=1+\sum_{j=1}^{n/4}a_j r^{2j}$,
$a_j\ge0$, using [the complete terminal polynomial (1)–(2)](../overlap_adjoint_20261205/terminal_quadratic_response.md).
Give $j$ probability $a_jr^{2j}/T(r)$ with $a_0=1$. Then
$L_r=4E[j]$, $r\partial_r L_r=8\operatorname{Var}(j)$ and

$$
 \boxed{\displaystyle
 4(1-1/T(r))\le L_r\le n(1-1/T(r)).}                                \tag{2}
$$

In particular the following two conditions are equivalent for a sequence
of **fixed terminal dimension**.

* $T(1)$ is uniformly bounded.
* For some fixed $r\in(0,1]$, $\limsup L_r<4$.

For necessity use $T(1)\le B$ and
$L_r\log(1/r)\le 2\log(T(1)/T(r))\le 2\log B$ for $r<1$.
For sufficiency, if $L_r\le4-\delta$ then $T(r)\le4/\delta$
and $T(1)-1\le r^{-n/2}(T(r)-1)$. This last factor is costly for
growing grids. Formula (1) also gives the exact integral
$\log T(1)=\frac12\int_0^1 L_r\,dr/r$, valid at every rank.
It can be used without a finite-degree extrapolation. The threshold four
is the deficit trace of a single missing quartet. This test refers to
the **actual blocked insertion** and is distinct from a sufficient
comparison using uncompressed singular values.

## 3. A consequence for the whole retained logarithm

Take $b=N/32$ and $\beta/\log N$ in a fixed compact positive interval.
Assume bounded separated cubic tree moments $A_k^{\rm sep}$ of
[the position test](visibility.md) at each even order through $n/2$.
Equivalently use the [sector tests](forest.md) with three derivatives
per tree edge. The stronger ordinary uniform $C^3$ hypothesis is
[impossible](min_distance.md) at four or more lines. By
[the all-order coincidence estimate](augment.md) and position test (1),
$T(1)-1\le C\beta^{-1/220}$. Hence (2) implies
$$
 E_1\|1-M\|_{\rm HS}^2+E_1\operatorname{Tr}V_1
 \le C'\beta^{-1/220} .
$$

For every choice of the conditioned gauge data, the conditional
logarithm in the variables of the sum rule is
$F(\psi)=\log E_1[\exp(\psi^T C A(1)\psi/2)\mid\text{data}]$.
Its quadratic is $\psi^T C M\psi/2$. For every $j\ge2$ the outer
expected absolute coefficient sum at degree $2j$ is at most
$C_{n,j} E_1\operatorname{Tr}V_1$. To verify this, factor out the
mean exponential and put $q=\psi^T C(A(1)-M)\psi/2$.
The conditional linear term in $q$ vanishes. For $l\ge2$ the
absolute coefficient sum in the conditional mean of $q^l/l!$ is at most
$$
 \frac{(n/2)^l}{l!}(2\sqrt n)^{l-2}\operatorname{Tr}V_1 ,
$$
by Cauchy–Schwarz on the $n^2$ entries, coefficient submultiplicativity,
$\|A(1)-M\|_{\rm HS}\le2\sqrt n$ and the conditional second moment.
In the terminating series for the logarithm each product of $p$ such
terms costs at most one copy of $\operatorname{Tr}V_1$ times $(n/4)^{p-1}$
and the displayed numerical factors, since $0\le V_1\le1/4$.
This proves the claim. Returning to the original $\chi$ adds
$s_b^{-j}\le2^j$. The estimate holds in outer mean, without a
supremum over individual fibers. The original top density probability
differs from the massless vacuum in total variation by at most
$1-1/T(1)$, since $p(x_b P)\ge p_0$ pointwise and the former law
is a mixture with weight $1/T(1)$ on the latter.

Thus bounded separated moments force **both** the pure contact
quadratic and the disappearance of every higher interaction in this
fixed-grid retained logarithm in the indicated norms. Conversely a
fixed positive lower bound for $L_1$ forces a lower bound of order
$\beta^{1/220}$ on the largest separated cubic tree moment through
the fixed top degree, by (1) of the position test, (7) extended by
the all-order estimate, and (2) here. The same necessity follows for
a persistent expected absolute coefficient of any higher term by
the preceding variance bound. Neither a bound on those moments nor
a nonzero signal on the critical trajectory follows from these
identities. They concern the retained sector without independent
fine tags. The physical soft mass in the complete local theory remains open.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
