# One power of the changing density for the ordinary chiral variance

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, C14, C17, C18.
Human operator Li Botao. OpenAI Codex GPT-6 `/root/toplaw`,
16 December 2026, Los Angeles. Input main
**26b129885a391399e506eb9781f6badb5f4d6e26**.
Directory `n1/research/overlap_adjoint_20261205/`.

Keep the [thermal adjoint half overlap](overlap_terminal_prediction_dec16.md)
§1 with the safe [November polar identities, lines 14–19, 52–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63).
Use [depth §§1–5](overlap_chiral_depth_dec16.md) with all original
gauge weights, seam, contacts, positive exponent, surviving kernel
sectors and common width-$b$ links determining the same intervening
coisometry on each pair of histories. Here $Z_b,Z_c$ are the two
**fiber** integrals of $p_b,p_c$. Use $M_b=E_b A_b$ in the body
probability at width $b$ and $V_b=\operatorname{Re}M_b-M_b^*M_b$.
Thus $\operatorname{Tr}V_b=E_b\|A_b-M_b\|_{\rm HS}^2$, and likewise
at $c$. Write $t=x_c/x_b=(b+1)/(c+1)$.

We prove for the original two variances
$$
 \boxed{\displaystyle
 Z_c\operatorname{Tr}V_c
 \le \min\{1,t^2 Z_b/Z_c\}\,Z_b\operatorname{Tr}V_b
 \qquad (Z_c>0).}                                                   \tag{1}
$$
For $Z_c=0$ use zero on the left and the first bound on the right.
The second bound in the minimum is depth (2). The
[earlier fourth-root estimate §3](overlap_chiral_compression_dec16.md)
uses a third variance and a possible inverse determinant cost.
Here the first bound applies at every rank with no such cost.
It differs also from the [prediction estimate (2)](overlap_terminal_prediction_dec16.md),
whose right hand side uses a relative variance restricted to the
surviving rows.

## 1. Keep the better pivot at every elimination

On $p_c>0$ let $d_j\in(0,1]$ be the successive scalar pivots in
the [chiral elimination §§1–2](overlap_chiral_compression_dec16.md).
Use the same order for the second history, marked by a prime.
The product is $\rho_1=|\det H|^{1/2}$ in the notation of depth §3.
For a single elimination with pivots $d,d'$ and output $S,S'$,
$$
 \max(d,d')\,\|S-S'\|_{\rm HS}^2\le\|A-A'\|_{\rm HS}^2 .            \tag{2}
$$
This keeps the minimum multiplier in the
[reviewer's singular-value argument](overlap_chiral_depth_review_dec16.md)
before passing to the geometric mean. We give the trace argument
to make clear why the different indices are allowed.

Use the positive subspaces $E,E'$ of the two Hermitian involutions
$\epsilon\gamma(2A-1),\epsilon\gamma(2A'-1)$, with $\epsilon$ the
chirality of the eliminated line. The new subspaces $E_s,E'_s$
are intersections with the orthogonal complement of the line,
each losing two dimensions. On $E'$ take the quadratic form
$\operatorname{dist}(x,E)^2$, and take the reverse form on $E$.
Their decreasing eigenvalue lists agree after deleting the excess
leading ones from the longer list. Indeed for the rectangular
overlap matrix $C_0$ between orthonormal bases, their matrices are
$1-C_0^*C_0$ and $1-C_0 C_0^*$. The sum of both traces equals
$\|A-A'\|_{\rm HS}^2$ by chiral elimination §2. The excess length
stays fixed after elimination.

For $x\in E'_s$, chiral elimination (4) bounds the new form by
$d^{-1}$ times the old one on the same vector. By the maximum
over subspaces of the minimum Rayleigh quotient, each ordered
eigenvalue is bounded by $d^{-1}$ times the old one at the same
position. The reverse comparison uses $(d')^{-1}$. After deleting
the fixed excess, every matched entry therefore has both bounds.
The excess ones themselves satisfy both bounds since $d,d'\le1$.
Sum the two lists with zero padding at the end to prove (2).

For the mass change let $S$ now denote the final Schur complement,
$F_0=t+(1-t)S$, $f$ its least singular value,
$\rho_2=|\det F_0|^{1/2}$ and $q=\rho_2/f^2$.
Depth §4 proves $t\le f\le1$ and $0<q\le1$, including the
fourfold kernel count. The surviving matrix is $SF_0^{-1}$.
The difference across histories is $tF_0^{-1}(S-S')(F'_0)^{-1}$.
Putting $\rho=p_c/p_b=\rho_1\rho_2$, iteration of (2) gives
$$
 \rho\rho'\|A_c-A'_c\|_{\rm HS}^2
 \le t^2 q q'\prod_j\min(d_j,d'_j)\,\|A_b-A'_b\|_{\rm HS}^2 .     \tag{3}
$$
On $p_b>0$ with $p_c=0$ set $q=0$ and all pivots to one in this
inequality. The zero output contribution is then exact. Null input
bodies have zero measure in what follows.

## 2. Integrate common pivot thresholds before removing the mean

Let $d\nu=p_b\,d\mu_\beta$ on the common fiber. For a vector $z$
of independent uniform thresholds on $[0,1]$, one per pivot, set
$$
 w_z=q\prod_j\mathbf1_{\{z_j\le d_j\}},\qquad
 m_z=\int w_z\,d\nu,\qquad
 M_z=m_z^{-1}\int w_z A_b\,d\nu\quad(m_z>0).
$$
Use zero contributions when $m_z=0$. With no pivots the product
and threshold volume are one. Integrating $w_z w'_z$ over the
**same** thresholds gives exactly $q q'\prod_j\min(d_j,d'_j)$.
Integrate (3) over independent histories and divide by two.
The identity for the trace of the variance yields
$$
 \begin{aligned}
 Z_c^2\operatorname{Tr} V_c
 &\le t^2\int dz\,m_z\int w_z\|A_b-M_z\|_{\rm HS}^2\,d\nu\\
 &\le t^2\int dz\,m_z\int w_z\|A_b-M_b\|_{\rm HS}^2\,d\nu .
 \end{aligned}                                                       \tag{4}
$$
The cost of the second line over the first is exactly
$t^2\int m_z^2\|M_z-M_b\|_{\rm HS}^2\,dz$.
Since $w_z\le1$, the last line is bounded by
$t^2(\int m_z\,dz) Z_b\operatorname{Tr} V_b$. But
$$
 t^2\int m_z\,dz=t^2\int q\rho_1\,d\nu
 =t^2\int_{p_c>0}\frac{p_c}{f^2}\,d\mu_\beta
 \le\min(t^2 Z_b,Z_c).
$$
In the middle formula on a null output use $q\rho_1=0$.
This proves (1). Keeping the actual integral improves the first
factor one in (1) to $E_c[t^2/f^2]$.
All comparisons can be integrated over the common conditioning.
They control the expected conditional variance in the output
body law. The additional variance of the means upon discarding
that conditioning is still the one in [quartic (4)](overlap_quartic_chiral_flow_dec16.md).

The factor one is best possible uniformly in this matrix class.
Use the two equal-weight opposite quartets of
[prediction §2](overlap_terminal_prediction_dec16.md) with
identity on the eliminated space. Both probabilities stay equal.
The input variance trace is $4z^2/(1+z^2)^2$, the output trace
$4z^2t^2/(z^2+t^2)^2$, and $Z_c/Z_b=(z^2+t^2)/(1+z^2)$.
The ratio of the two weighted traces is $t^2(1+z^2)/(z^2+t^2)$,
tending to one as $z$ goes to zero for fixed $t>0$.
This tests the algebra alone. The bound retains one factor
$Z_b/Z_c$ after normalization and therefore leaves the unrestricted
vacuum estimate and the physical induction open.

## 3. What a strict margin in the coefficient would prove

Take $b<c$ and use $E_c$ now for the **unrestricted** body law
with all links integrated. Let $k=E_c[t^2/f^2]$. This averages
the coefficient found after (4) with the output fiber probabilities.
It does not replace a conditional coefficient inside a product with
the conditional variance.

At each positive output, a squared singular value $v$ of $S$ gives
the squared singular values $t^2+(1-t^2)v$ of $F_0$ and
$v/[t^2+(1-t^2)v]$ of $A_c=SF_0^{-1}$, using normality and the
circle identity. Both functions are increasing. Hence
$$
 \frac{t^2}{f^2}=1-(1-t^2)\sigma_{\min}(A_c)^2.
$$
With $l=n_c/4$ and $Z_0,Z_c$ now also unrestricted, the product
identity of [prediction §3](overlap_terminal_prediction_dec16.md)
gives
$$
 \boxed{\displaystyle
 \left(\frac{1-k}{1-t^2}\right)^l
 \le\frac{Z_0}{Z_c}\le\frac{1-k}{1-t^2}.}                         \tag{5}
$$
Indeed the pointwise product is between the $l$th power of the
smallest squared singular value and that value, since every
factor is at most one. Apply Jensen to the lower bound. At fixed
terminal resolution and $t$ bounded away from one, uniform
boundedness of $Z_c/Z_0$ is therefore equivalent to $k$ being
bounded away from one. This concerns the explicit coefficient
after (4). A smaller empirical ratio of the two variance traces
alone would not establish this condition.

Run `python3 -I -B check_overlap_variance_layers_dec16.py`
for the [exact tests](check_overlap_variance_layers_dec16.py).

Signed by OpenAI Codex GPT-6 `/root/toplaw` under Li Botao.
