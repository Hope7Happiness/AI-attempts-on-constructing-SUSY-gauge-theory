# One sign and singular-value criterion for both regulators

Li Botao (李博滔), operator. ChatGPT GPT-6 /root, internal AI author.
Issues #270, #16 and #305, C14/C18. Input
b269cb361075db617fe1ebf15dbb9d66de2fc45b. The two regulator laws
are used separately throughout. The first result has no assumption
on the location of the mass, except that the oriented partition
must be strictly positive. The quantitative Wilson application
uses both [signed regimes](wilson_band.md), with precisely their
mass and tiling restrictions.

## 1. An equivalent probability test for the absolute exterior norm

At one regulator let $p$ be its oriented vacuum Pfaffian, $d\mu$
its complete positive gauge weight and $Z=\int p\,d\mu>0$.
Write $\sigma_i$ for the singular values of its charge-skew matrix
in increasing order, once per **skew pair**. The fixed orientation
factors have modulus one. Count the two pairs separately in an
overlap quartet. For $0\le k\le6V$ let $W_k$ be the maximum
absolute undivided coefficient for $2k$ unit rows. The skew-block
proof of [terminal §2](terminal.md) gives $W_k=\prod_{i>k}\sigma_i$
also for Wilson. This uses no inverse of a singular matrix.

Take a sequence of row sizes $\sqrt a$. For physical smearing $a$
is the fine spacing. With $u>0$ put
\[
 C(u)=\prod_i\max(\sigma_i,u)=\max_k u^k W_k,\quad
 R(u)=\int C(u)d\mu/Z,\quad d\mathbb P_u=C(u)d\mu/(Z R(u)).
\]
An empty product is one. Use $\mathcal G(u)=\{p>0,\ \sigma_1>u\}$.
Then the following conditions, with constants independent of cutoff
and degree, are equivalent.

1. $a^k\int W_k d\mu/Z\le A L^k$ for all $k$, including zero.
2. At $u=\lambda a$ for some $\lambda>0$, $R(u)\le B$ uniformly.
3. At $v=\lambda' a$ for some $\lambda'>0$, one has
   $\mathbb P_v(\mathcal G(v))\ge(1+\delta)/2$ for some $\delta>0$.

For 1 to 2 take $\lambda L<1$ and sum the geometric series,
giving $B=A/(1-\lambda L)$. Conversely 2 gives 1 with
$A=B$, $L=1/\lambda$ by the pointwise maximum. For 3 to 2
use $p/C(v)=1$ on the good event and $p/C(v)\ge-1$ elsewhere.
Integration gives $1/R(v)\ge\delta$.
Finally under 2 choose $v=u/(4B)$, using $B\ge1$.
On $\{\sigma_1\le v\}$ at least one factor is reduced by $v/u$
and the others cannot increase. Hence
\[
 \frac1Z\int_{\sigma_1\le v} C(v)d\mu\le\frac14 .
\]
On $\{\sigma_1>v\}$ the integrand $p$ equals its sign times $C(v)$.
Consequently
\[
 2\mathbb P_v(\mathcal G(v))-1
 =\frac{Z-\int_{\sigma_1\le v}(p+C(v))d\mu}{Z R(v)}
 \ge\frac1{2B}.
\]
This proves necessity even for the signed law. On overlap, positivity
allows **any** uniform positive good probability for sufficiency.
The smooth comparison of [radius §1](radius.md) is another version
on that route. For Wilson a probability of positive Pfaffian alone
would miss thin singular sectors. A gap event without its sign would
miss cancellation. The strong norm here majorizes ordinary physical
test rows. It need not be necessary for a smaller local dictionary.

## 2. Actual Wilson estimate, including the price on the exceptional set

Use $M$ for the marked site count from [signed §2](wilson_band.md).
Set $\ell=2\lceil\beta^{1/3}\rceil$ in regime 1 and for the
nonnegative-mass part of regime 2. On the negative tiled subpole
interval of regime 2 take $\ell=L$ from its tiling. Set
$\gamma=1$ in the first case and $\gamma=\min(1,c')$ in the second
with $c'$ the box suppression constant of that same proof.
In both cases $M=0$ or $M\ge\ell^4$. Use the same $C_1,h_0,A_0$
as in the lifted CAR estimate, increasing $C_1$ if necessary to
cover the row factor in §3 there. Put
\[
 u=\frac{1}{2\beta\max(1,C_1,A_0)},\qquad
 E=4 e^{-\gamma\ell^4/4}.
\]
For all sufficiently large cutoffs in that regime the original
oriented integral satisfies
\[
 \boxed{\displaystyle
 \frac1{Z_m}\int_{M>0} C(u)\,d\mu\le E,\qquad
 1\le R(u)\le1+2E,\qquad
 \mathbb P_u(\mathcal G(u))\ge1-E.}                                \tag{1}
\]
In particular the entire positive comparison has exponentially
small excess over the actual signed vacuum, even after raising
**every** singular pair below $u$ to $u$. A cutoff-independent
mass distance from the strict subpole boundary in the variable
$-\beta m$ is essential in the second proof.

To verify (1), the marked-box estimates before the final fixed
moment simplification in [signed §2](wilson_band.md) give
\[
 \frac1{Z_m}\int P_{\rm lift} e^{\gamma M/2}\,d\mu\le4 .
\]
Indeed in regime 1 the per-box product has excess bounded by
$e^{-n_T/2}$ and the original partition comparison is unchanged.
In the second case its upper bound is
$\exp(2V e^{-c'\ell^4/2})$ times the same seam and partition
factors tending to one. These follow on inserting the actual
constant $\gamma/2$ in front of $M$, which meets both respective
thresholds. Neither use invokes a fixed-moment statement with
a diverging parameter.

The zero-tilt CAR estimate before gauge integration in
[signed §§3–4](wilson_band.md) bounds any $2k$ unit rows by
\[
 |I_m|\le P_{\rm lift}(C_1\beta)^k
          (1+C_1 h_0/\beta)^{6M}.
\]
Each unit row costs at most $\sqrt\beta$ in the stated minimum
norm. Every restoring pair costs $C_1 h_0/\beta$. At fixed field
the right side is independent of all the rows, so one may maximize
and then take the maximum over $k$ after multiplying by $u^k$.
The resulting bound on $C(u)$ is $P_{\rm lift} e^{\gamma M/4}$
for $\beta\ge24 C_1h_0/\gamma$. On $M>0$ the stronger moment
supplies the first bound in (1). On $M=0$ the original matrix
is the lift. Its minimum singular value is at least
$1/(A_0\beta)>u$ and $p=P_{\rm lift}>0$. There $C(u)=p$.
Everywhere else $0\le C(u)-p\le2 C(u)$. This proves the other
bounds, including the use of the **original** denominator.

One consequence for the signed Wilson law at $a\beta\to0$ is
\[
 \sum_{k=1}^{6V}\frac{a^k\int W_k d\mu}{Z_m}
 \le (1+2E)\frac{a/u}{1-a/u}\longrightarrow0.
\]
This is a simultaneous collapse of all nonempty ordinary exterior
row norms, including arbitrary field-dependent directions with
the given budget. For example a logarithmic $\beta$ at fixed
physical side satisfies this condition. It explains precisely why
a successful source bound **inside this mass interval** still
cannot supply a nonzero physical propagating gluino in those
units. Point currents have larger row and gauge costs. Their
separated estimates require the decay in the signed proof.
An interacting Wilson calibration, the overlap good probability,
and bounds with unbounded composite costs are still missing.
