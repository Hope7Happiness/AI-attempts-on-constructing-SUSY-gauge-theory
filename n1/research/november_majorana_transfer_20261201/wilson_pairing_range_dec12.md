# Wilson pairing decay at every source degree

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
task `november-majorana-source-pressure-20261201`, C14 and C18.
Input `46e4833947d6dbacaab3a176084274671ddeb27a`. Li Botao, operator.
OpenAI Codex, GPT-6, derivation. Internal AI research.

## The estimate

Use the [original Wilson action](../stage30_20261124/wilson/ward/current_and_ward.md)
and both domains of [the signed proof, §§1–3](../joint65_20261211/physical_1212/wilson_band.md).
Space is periodic, gluino time antiperiodic, $N$ even, $V=N^4$, $\beta=4/g^2$.
For sufficiently large $N$ use either

- $b_0\log N\le\beta\le BN^2$, $-c/\beta\le m\le 1/2592$ with the same small $c$, or
- $\beta=4\log N/K$ for fixed $K>0$, $\sqrt\beta\le L\le2\sqrt\beta$ with $N/L$ even integral, $-b/\beta\le m\le1/2592$ for fixed $0<b<b_{\rm pole}$.

For $2k$ ordered rows $H_i$ let $I_m(H)$ be the [full signed minor (4)](wilson_signed_source_moments_dec12.md)
before division by the comparison Pfaffian $P_*$. The row cost is
$\rho(H_i)=\min(\|H_i\|_{4/3},\sqrt\beta\|H_i\|_2)$ with the site spin–color Euclidean norm.
For each pair use the minimum ordinary periodic graph distance between its two supports.
Let $L_*$ be the least sum of these distances over perfect pairings. **No other row
provides a shortcut.** The empty pairing has length zero. A zero row gives zero directly.
For the original thermal partition $Z_m$ and any scalar gauge spectator $f$,

$$
\boxed{
\frac{\int e^{-S_W/g^2}|f I_m(H)|\,dU}{Z_m}
\le 4 C_1^k\sup_U
 \left(|f|e^{-\kappa L_*/\beta}\prod_{i=1}^{2k}\rho(H_i)\right),
\qquad 0\le k\le 6V .}                                                   \tag{1}
$$

The supports, rows and spectator can depend measurably on all links.
Compared with [the earlier matching estimate](../joint65_20261211/physical_1212/matching.md),
the per-pair constant and cutoff threshold are independent of $k$.
For one row on $\{x,y,z\}$ and three rows at the distinct sites $x,y,z$,
the earlier collapsed distance is zero. Here the pairing must pay
$\min(d(x,y),d(y,z),d(z,x))$.
The proof works directly with the supports even when their set distances violate
the triangle inequality.

## A polynomial with controlled weighted remainder

Take the signed proof's lift $D_{\rm lift}=D_W(m)+h$, with $0\le h_x\le h_0/\beta$
on the $M$ marked sites and zero elsewhere. Its oriented Pfaffian $P_{\rm lift}$
is positive. The imported estimates (2) there are
$\|D_{\rm lift}^{-1}\|\le A_0\beta$ and, for every **fixed** $u\ge0$,

$$
 Z_m^{-1}\int e^{-S_W/g^2}P_{\rm lift}\exp(uM/\beta)\,dU\le4
$$

eventually. These retain the original spin seam. With $W$ the covariant
Wilson Laplacian in that proof, $B_1=W+\beta^{-1}1$ is real symmetric and
commutes with the charge form $C$ and chirality $\gamma_5$.
The [November WilsonFrame and lap_factor, lines 21–55](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L55)
factor each Laplacian term as half the squared unitary difference, including
the real seam. We use no negative-kernel gap from that source for this mass.

Write $H=\gamma_5D_{\rm lift}$ in the following operator calculation.
Hermiticity follows from the Wilson adjoint relation and the real scalar lift.
Each of the eight hopping terms has norm at most one and the onsite norm is
at most five eventually, so $\|H\|\le16$. At zero tilt the two estimates in
§3 of the signed proof and the row bound there give

$$
 \|B_1^{1/2}H^{-1}\|\le C_2\sqrt\beta,\qquad
 \|B_1^{1/2}H^{-1} B_1^{1/2}\|\le C_3,\qquad
 \|H_i B_1^{-1/2}\|\le C_4\rho(H_i).
$$

Let $n$ be the least odd integer at least $32\beta\max(1,A_0)$.
For the Chebyshev polynomial $T_n(\cos\theta)=\cos(n\theta)$ take

$$
 R(x)=(-1)^{(n-1)/2}\frac{T_n(x/16)}{n x/16},\qquad R(0)=1.
$$

Indeed $T_n'(0)=n(-1)^{(n-1)/2}$. Thus $R$ is even of degree $n-1$.
On the spectrum, $|x|\ge(A_0\beta)^{-1}$, so $|R(x)|\le1/2$ and
$|xR(x)|\le16/n$. For integers $j\ge1$ the second estimate pays for
the two one-sided square-root losses,

$$
\begin{aligned}
 \|B_1^{1/2} H^{-1} R(H)^j B_1^{1/2}\|
 &\le \|B_1^{1/2} H^{-1}\|^2\|H R(H)^j\|\\
 &\le C_2^2\beta(16/n)2^{1-j}\le C_2^2 2^{-j}.
\end{aligned}                                                          \tag{2}
$$

This uses $H^{-1}(H R(H)^j)H^{-1}$ in the middle. No commutation of
$H$ with $B_1$ is required.

## Mark the propagation range before taking the Pfaffian

In a complex variable $z$ use the convergent matrix series

$$
 K(z)=\sum_{\substack{j\ge0\\\mathrm{geometric\ series}}}
 z^{n(j+1)}
 \left[\frac{1-R}{x}R^j\right](H)\gamma_5 C^{-1}.
$$

At $z=1$ this is exactly $D_{\rm lift}^{-1}C^{-1}$, with the
negative Wilson exponent. Every summand is skew. Indeed
$H^T(C\gamma_5)=(C\gamma_5)H$ and $\gamma_5 C^{-1}=(C\gamma_5)^{-1}$.
Each bracket is a polynomial of degree at most $(n-1)(j+1)-1$
because $R(0)=1$. Its lattice range is at most that degree, including wrap paths.

Take $\kappa=\log(4/3)/(34\max(1,A_0))$. Since $\beta\ge1$ eventually,
$|z|\le e^{\kappa/\beta}$ gives $|z|^n\le4/3$. With (2),

$$
\begin{aligned}
 \|B_1^{1/2}K(z)B_1^{1/2}\|
 &\le \tfrac43(C_3+C_2^2/2)
 +\tfrac43\cdot\tfrac32 C_2^2
    \sum_{\substack{j\ge1\\\mathrm{geometric\ series}}}(2/3)^j\\
 &=\tfrac43(C_3+7C_2^2/2).
\end{aligned}
$$

Take $C_1$ equal to this last constant times $C_4^2$. For any ordered
list of $2k+2l$ rows, sandwich $K(z)$ between the row matrix and
its transpose. Gram's determinant inequality, followed by the absolute
square root, bounds its Pfaffian by $C_1^{k+l}$ times the product
of row costs. Indeed the two outside factors carry $B_1^{-1/2}$ and
the middle factor has the displayed norm. This uses the whole skew
matrix, with no sum of absolute Wick terms.

Expand the exact mass restoration into subsets of the six canonical
pairs per marked site as in [the signed proof, §4](../joint65_20261211/physical_1212/wilson_band.md).
Each additional pair contributes two site rows of cost one, at one
site, and a coefficient of modulus $h_x$. In a Pfaffian matching,
join the two extra rows of each such pair by an edge of length zero.
The graph consists of cycles and paths joining original rows. Along
each path the sum of series exponents pays at least the distance
between its original supports, since every intermediate join is at
a **single site**. The paths pair all original rows. Thus all powers
below $L_*$ vanish. Only finitely many terms enter each coefficient.

Apply the maximum modulus principle to the Pfaffian divided by $z^{L_*}$
and evaluate at one. Summing the restoration subsets now costs at most

$$
 \prod_{x\ \mathrm{marked}}(1+C_1 h_x)^6
 \le e^{6C_1 h_0 M/\beta}.
$$

Use the imported moment once with $u=6C_1h_0$. This proves (1)
including zero and exceptional Pfaffians of the original matrix.
There is no bound uniform in $b$ at the pole and no conclusion on
the sign of the critical Ward numerator. The [physical endpoint
exclusion](wilson_critical_endpoint_supplier_audit_dec12.md) still applies.
