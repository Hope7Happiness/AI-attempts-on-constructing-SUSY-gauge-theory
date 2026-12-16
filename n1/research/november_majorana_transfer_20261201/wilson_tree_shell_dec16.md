# A larger Wilson chart and a sharper two-mass pressure estimate

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and C18 at B08.
Li Botao, human operator. OpenAI Codex GPT-6 /root/wilson, analysis and tests,
16 December 2026. All project citations refer to input main
**125b45d224da4b2048b0c9db72365ae645ed1376**.

## 1. Bounds used below

Keep the periodic fundamental links, Wilson action, pure probability,
charge divisor, negative exponent and spin seams of
[the two pressures §§1–4](wilson_curvature_pressure_dec16.md).
Use $V=N^4$, $\beta=4/g^2$, $\beta/\log N$ in a fixed compact positive
interval, $\ell=1+\log\beta$. Set

$$
 H=2^{\lfloor(\log_2\beta)/8\rfloor},\qquad
 \alpha=251/450,\qquad \delta=1/49.
$$

For every fixed $c_0>0$ we prove the following changes to the previous suppliers.

* [Tree roots (1)](wilson_tree_roots_dec16.md) holds with this larger
  $H$ for $2H\mid N$ and $32s\mid H$, with the same bounded-overlap
  rectangle lists and spin-color matrices. Its reflected cell conclusions
  hold whenever $\beta u^2\le C_*$ and $u\ge c_0\beta^{-\alpha}$.
* For $c_0\beta^{-\alpha}\le u\le1/2592$ the thermal mass trace estimate
  [lower height (1)](wilson_lower_height_dec16.md) holds with the error
  $C_B u\beta^{-1-\delta}$, and a new common bounded center specified
  below. For $\beta u^2\le C_*$ in that interval both estimates (1) and
  the failure estimate (2) of the two pressures hold with this center,
  $H$ as above and log price per site $C_p u\beta^{-1-\delta}$ in (1).
  The old power in the price beyond $u/\beta$ was $1/2000$.

The input algebra is [WilsonFrame, self_inc, lap_pair_err,
cross_bound and gap, lines 21–216](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L216).
The adjoint color shifts with flat spin phases are unitary, commute
with the Hermitian Euclidean Clifford generators and chirality, and the
latter anticommutes with the generators. We keep the six pair remainders
before taking norms as in [local moments §1](wilson_curvature_moments_dec16.md).
The gap for passing cells below uses this square at Wilson mass minus one.
No chiral donor determinant or positivity property of an overlap measure
enters the signed calculation.

## 2. Integrating the chart error

In an open $H$-cube write $E$ for its internal sum of fundamental
plaquette deficits, $X$ for fundamental logarithms in the tree frame
with quaternion norm, $B$ for the linear curl and $Q=\|BX\|_2^2/2$.
Use $G$ for the open Gaussian mass at precision $\beta$ with Haar
density at zero. By [tree roots §§2–3](wilson_tree_roots_dec16.md)
its value is independent of the root. On $\beta E\le A H^4$ for
fixed large $A$, sum upper bounds over the $H^4$ roots satisfying
the simultaneous tree estimate (2) there. At least one exists. For
each such choice, putting $d=\max_e |X_e|$ on internal links gives

$$
 d\le C_A H^{5/2}\beta^{-1/2},\qquad
 \|X\|_2\le CH\sqrt E,\qquad
 |Q-E|\le C H d E,\qquad H d=o(1).                              \tag{1}
$$

Indeed the squared sum of the face remainders after linearization is
bounded by $C d^2\|X\|_2^2$ by bounded incidence, and
$H^{7/2}\beta^{-1/2}\le H^{-1/2}$. Keep the actual $d$ inside the integral.

For a quadratic addition $W(X)$ such that $|W|\le Q/2$, suppose the
integrand after division by the Haar density at zero is bounded on
this set by $\exp(-\beta Q+\beta W+C_A H^5d)$.
For the normalized Gaussian with exponent $-\beta(Q-W)$
every coordinate has variance at most $6H/\beta$. Indeed each link
component is a signed sum of at most $3H$ distinct curls by tree roots
§2 and the curl covariance is bounded by $2/\beta$. If $a\ge0$,
bounding the exponential of the maximum by the sum over components
and both signs gives

$$
 \mathbb E\exp(a d)\le C H^4 \exp(C a^2 H/\beta).
$$

After removing all restrictions and taking $a=C_A H^5$, the extra log
cost including root multiplicity is bounded by
$C_A(\log H+H^{11}/\beta)\le C'_A H^3$.

Apply this first to the $k$ disjoint compressed marks in a repeated
array of [local moments §§2–3](wilson_curvature_moments_dec16.md).
Use its linear map $A_{\rm box}$ on $BX$ and a small tilt $c>0$.
The squared error of the stacked output is at most
$C d^2(\|X\|_2^2+H^2 E)$ by tree roots §3, which uses only bounded
incidence and the frame change along paths of length $O(H)$. Thus
the error in the doubled square costs at most
$C_A H^4(Hd)^2\le C_A H^5d$ in log. Take
$W=2c\|A_{\rm box}BX\|_2^2$ with $W\le Q/2$.
The Gaussian mass ratio costs at most $\exp(Ck)$ by the rank bound
$288k$ there. The Haar density ratio is at most one. The region
$\beta E>A H^4$ costs at most $G\exp(-c_A H^4)$ by the same independent
face estimate as tree roots §3 since the tilt spends at most $1/4$
of the action.

For the lower partition argument use tree roots §4 with a fixed
corner tree, precision $\beta(1+1/H)$ and the same boundary multiplier.
The log cost is $O(H^3\ell)$ per cube. Retain the constraints
$\|X\|_2^2\le C H^6/\beta$ and boundary maximum at most $\beta^{-1}$.
Tighten the global restriction to $d^2\le C H^4/\beta$.
The excluded probability for this condition is at most
$C H^4 e^{-c H^3}$ by the coordinate variances there, so the joint
restrictions still keep probability at least $1/2$. The squared error
times $\beta$ is at most $C H^{10}/\beta\le C H^2$. Young's inequality
with loss $1/H$ costs at most $C H^3$ in log. Keep the boundary constraint
and crossing Haar balls of radius $\beta^{-1}$. For arbitrary periods
use $\lfloor N/H\rfloor$ complete cubes per axis and leave the rest in
those balls, adding $O(VH\ell/N)$ in log. For $M=\lfloor N/H\rfloor^4$,

$$
              \log Z_{\rm g}\ge M\log G-CV\ell/H.                  \tag{2}
$$

The repetition, Hölder and large-energy steps of local moments §§2,4
prove tree roots (1) with this $H$. For the reflected test of
[the sign proof §§2–5](wilson_curvature_sign_dec16.md) its internal
side $s_0=2^{\lfloor(\log_2\beta)/32\rfloor}$ obeys
$32s_0\mid H$ and $s_0^4\ge H/16$. For $r=\lceil u^{-1/2}\rceil$
the two costs there satisfy

$$
 \frac{r^4}{\beta}(s_0^{-4}+\ell/H)
           \le C\ell\beta^{2\alpha-1-1/8}\to0,\qquad
 \frac{r^3}{\beta}\le C\beta^{3\alpha/2-1}\to0 .
$$

Also $s_0^4/\beta=o(u)$ and $s_0/r\to0$. The deterministic form (3)
there uses only the smaller rectangles, unchanged. This proves
the reflected claims including the sign at all real spin seams
with the same untwisted index input as its §5.

## 3. A local rule at smaller imaginary height

Use the notation of [lower height §§1–3](wilson_lower_height_dec16.md),
with $A=\mathrm{chir}\,D_W(m)$, $G_t=(A-\mathrm i t)^{-1}$
in the thermal seam and $F_m(t)=\frac14\operatorname{Tr}\log(A^2+t^2)$.
The subscript $\mathrm f$ denotes identity links. Keep the
transported free inverse $K_t$ and residual $L_t$ of
[mass trace §2](wilson_mass_trace_dec15.md), with cutoff as there.
Set

$$
 q=\beta^{-2/5},\quad J=\lfloor\beta^{1/24}\rfloor,\quad
 z=\min(q,u\beta^{-\delta}),\quad h=\ell^2/J .
$$

Use exactly the local real observable $F_y$ of lower height (5),
with these three replacements $J,z,h$. Thus the free columns are
formed on the graph ball of radius $\lceil\beta^2\rceil$, the
interacting middle $G_h$ on the ball of radius $3J$, and both
residual columns are restricted to $r=1+\mathrm{dist}(x,y)\le J$
after application of the stencil. It uses the real trace of
$\mathrm{chir}[(K_{-z}^{(J)})^* L_z^{(J)}
 -(L_{-z}^{(J)})^*G_h L_z^{(J)}]/2$ integrated in $m$ from $-u$ to
$u$ and divided by $2u$. Its sign is for the negative mass minus
the positive mass. The rule is gauge invariant, vanishes at identity
and depends only on links of a cube about $y$ of radius $C_0 J$.

Here are the errors on the same pure event as lower height §2.
Equations (2)–(3) there are unchanged. The shell sums of mass trace
§2 for the two discarded tails are still bounded by
$C_B\beta^{-1}J^{-1/2}$ for the traced second term per volume and
$C_B\beta^{-1}J^{-3/2}$ for the squared residual per volume. Indeed
$J\le 1/q$, $\beta^{-7/5}\ell\le\beta^{-1}J^{-1/2}$,
$\beta^{-9/5}\ell+q/\beta\le C\beta^{-1}J^{-3/2}$,
and the cutoff errors there are smaller. Replacing the middle
resolvent at $z$ by that at $h$ costs
$C_B(q^4/z+\sqrt h/\beta)$ by lower height §2.

To truncate the residuals **after** this replacement keep the spectral
weights. For either full $L_{\pm z}$,

$$
 \frac{\|G_{\pm h}L_{\pm z}\|_{\rm HS}^2}{V}
 \le \frac{C_B}{\beta}
 \left(h^{3/2}/h^2+
        \sum_{\substack{v=2^k h\le9\\k\ge0}}v^{3/2}/v^2\right)
 \le \frac{C'_B}{\beta\sqrt h} .
$$

Both signs are arbitrary. This follows from the $v^{3/4}$ bound of
lower height §2 for each restricted residual, grouping the whole
spectrum through $h\ge q$ first. Apply Cauchy–Schwarz to each mixed
term with one tail, and use $1/h$ only in the term with two tails.
The error per volume is at most

$$
 C_B\beta^{-1}(J^{-3/4}h^{-1/4}+J^{-3/2}h^{-1})
                      \le C'_B\beta^{-1}J^{-1/2}.
$$

The finite-ball errors are smaller than any power by lower height §3
since $hJ=\ell^2$ and $z\ge\min(c_0,1)\beta^{-\alpha-\delta}$.
We have $1/48>\delta$ and $8/5>1+\alpha+2\delta$, so that
$\sqrt h=o(\beta^{-\delta})$ and $q^4/z=o(\beta^{-1-\delta})$.
Integrating in mass, then in height by lower height §4, gives

$$
 \left|\frac{F_{-u}(\beta^{-1})-F_{+u}(\beta^{-1})-f(-u)+f(+u)}V
                    -\frac{2u}V\sum_y F_y\right|
                 \le C_B u\beta^{-1-\delta},                        \tag{3}
$$

where $f(m)=F_{m,\mathrm f}(0)$. In particular the vertical costs
$z/\beta+q^4\log(z\beta)+\beta^{-2}$ fit this bound. The probability
allowance of the cited event can be any fixed multiple of $Vq^2$
in the negative log.

## 4. Quadratic control using the path geometry

In one open $H$-cube use the sites $I$ at distance at least
$\lceil C_0J\rceil+2$ from its boundary, increasing $C_0$ by a
fixed factor so every path used below lies inside. Write $F_I=\sum_{y\in I} F_y$
and use superscript $(2)$ for the quadratic Taylor term at identity.
We prove

$$
 \begin{aligned}
 \sum_{y\in I}|F_y|&\le C J\ell E\quad\text{on all fields},\\
 |F_I^{(2)}|&\le C J\ell Q,\\
 |F_I-F_I^{(2)}|&\le C J\ell\,H d E\quad\text{in (1)}.             \tag{4}
 \end{aligned}
$$

Use the averaging weights of [smoothed transport §§2–3](wilson_smoothed_transport_dec13.md)
at $r\le J+1$, so $w=\sqrt r$. We give deterministic estimates on
the open cube. For a fixed displacement $x-y$, use the square-sum
norm over $y\in I$ of the Hilbert–Schmidt lengths of a color matrix.
Any two paths related by at most $a$ elementary interchanges and
deletion of backtracks have difference of transports bounded in this
norm by $Ca\sqrt E$, provided the paths and swaps are translates of
one list. Indeed each interchange at a face costs its represented
chord, with squared sum over the translates at most $CE$.
For paths of length at most $C J$ throughout these swaps the error
after subtracting the linear term on the chart (1) is at most
$Ca H d\sqrt E$. To see this for one interchange, the common
prefix and suffix differ from identity by at most $C Jd$, and the
squared sum of the Taylor errors of the swapped pair is at most
$C d^2\|X\|_2^2$ since only four links enter that difference.
Apply (1) and the triangle inequality over interchanges. The linear
term itself costs $Ca\sqrt Q$ by linearization. The same estimates
hold for reversed links and the adjoint representation, with fixed
constants for its derivatives.

Let $Q_y(x)$ denote the averaged path from $y$ to $x$ and $O(x,x')$
the adjoint link from a neighbor $x'$ to $x$. As in smoothed transport
§2, compare $O(x,x')Q_y(x')$ and $Q_y(x)$ by pairing equal weights at
the common intermediate site. Each such pair uses $C w$ swaps by
commuting one appended step. The remaining weights have total absolute
mass at most $C/w$ and signed sum zero. Subtract the direct ordered path
from each. Each difference uses at most $Cwr$ swaps by commuting the
short coordinate runs past the long runs, then combining collinear
steps. All lengths stay bounded by $C J$. Consequently the norm of the
total defect is bounded by $C(w+r)\sqrt E\le C' r\sqrt E$,
with error $C r H d\sqrt E$ from its linear term on (1).

The residual column at this displacement is a bounded sum of such
defects times spin factors of size $C r^{-3}$ since the cutoff is one,
the free column solves the local equation and $Q_y(y)=1$.
The uniform free bound holds also on the open ball by §3.
There are at most $C R^4$ displacements per dyadic shell
$R\le r<2R$. Summing squares gives at most $C\ell E$ for either
restricted residual over all bases and $C\ell(Hd)^2 E$ for the error
from linearization on (1). The middle inverse costs at most $1/h\le J$,
and its difference from the free inverse at the same height is bounded
by $C J^2 d$ by the resolvent identity. Applying Cauchy–Schwarz over the
bases gives the first and third bounds of (4) for the second part of
$F_I$, using the two linearized residuals and the free middle inverse
for its quadratic term.

For the first part of $F_I$ expand the two path averages independently.
Each color trace is the difference of traces of products $U^*V'$
of orthogonal matrices. Subtract the color dimension from each trace,
obtaining $-\|U-V'\|_{\rm HS}^2/2$. Each such pair has at most $Cwr$
swaps via the direct path as above. Its squared difference summed over
bases is at most $C r^3 E$, and the absolute error summed over bases
from retaining the squared linear term on (1) is at most $C r^3 H d E$
by Cauchy–Schwarz. With the two free factors of size $C r^{-3}$,
summing on one shell costs $C R E$ and $C R H d E$, respectively.
Summing through $J$ and averaging in mass proves the two corresponding
estimates. Both parts have vanishing linear term. Scaling the angles to
zero in the first bound gives the second bound of (4) everywhere.

## 5. One quadratic center on all periods

Use the real Gaussian expectation $\mathbb E_Q$ of §2 without tilt.
Put $a=\beta\mathbb E_Q F_I^{(2)}/|I|$. This number is independent
of the root. Indeed all linear tree changes differ by vertex
gradients, under which the linear path differences in §4 are unchanged
by common endpoints. The change on off-tree coordinates preserves
Gaussian mass as in tree roots §2. It is also independent of $N$ at
fixed $\beta,u$ by the finite balls in §3.

Take $t=\beta^{-13/125}$ and $|b|\le2t$. For the integral $Z_H(b)$
in one open cube with added exponent $b\beta F_I$, we have

$$
 \log(Z_H(b)/G)\le b |I| a+C H^4(H^{-1}+t^2 J^2\ell^2).            \tag{5}
$$

Indeed $tJ\ell\to0$, so (4) spends at most a quarter of the action
and the large-energy tail in §2 applies. On the other region use
$W=b F_I^{(2)}$ in §2. The additional log error is bounded by
$C_A tJ\ell H^5d$ by (4). In standard Gaussian coordinates the
quadratic form $\beta F_I^{(2)}$ has eigenvalues bounded by $C J\ell$
by (4), and dimension at most $C H^4$. Expanding the log Gaussian
mass ratio to first order with quadratic remainder gives the linear
term in (5) and error $C H^4 t^2 J^2\ell^2$. The omitted tail still
fits since $|b|\,|I|\,|a|\le C tJ\ell H^4=o(H^4)$.

Use all translates of the $M$ cubes in (2), with retained fraction
$p=M|I|/V\ge1/2$. Apply Jensen to the translation mean with
$b=\pm t/p$, exactly as in [local concentration §4](wilson_local_center_dec15.md).
Dropping the remaining Wilson face factors for the numerator and
using (2) gives

$$
 \log\mathbb E_{\rm g}\exp\!\left[\pm t
        \left(\beta\sum_y F_y-Va\right)\right]
       \le C V(\ell/H+t^2 J^2\ell^2).
$$

Here $13/125+\delta<1/8$ and $13/125>2/24+\delta$.
The log bound is $o(V t\beta^{-\delta})$. Exponential Markov
therefore bounds the probability of
$|\beta V^{-1}\sum_y F_y-a|>\beta^{-\delta}$ by
$2\exp(-Vt\beta^{-\delta}/2)$, within any prescribed allowance
$\exp(-B Vq^2)$ eventually. Combined with (3) at doubled allowance
this proves the claimed thermal trace estimate. The center is bounded
by taking one fixed allowance and using the derivative bound of lower
height (3) on the intersection as in its §3.

## 6. The signed pressure

Use the proof of the two pressures §§2–4 with this new center and
price $\rho=u\beta^{-1-\delta}$. We list the scale checks since both
the admissible mass and the pressure error have changed. The small
cell side $L_a=2^{\lceil(\log_2\beta)/3\rceil}$ is a multiple of $H$
with $8r\le L_a$ eventually, as $\alpha/2<1/3$.
The small-cell log price $C L_a^4\beta^{-221/220}$ remains $o(\beta)$.
Thus its repeated failure estimate (2) and its comparison of repeated
passage (3) follow unchanged using §2 here. On the intersection of
§3 and §5 with the low count of smoothed transport (1), the sum of
inverse singular squares per volume for gap $u/2$ is bounded by
$C(1+q^4/u^2+1/(Nu^2))\le C'$ since $2\alpha<8/5$.
The floor $\beta^{-1}$ is below the gap, and
$\beta^{-2}+\ell/N=o(\rho)$. Use the upper bound by the regularized
log for arbitrary numerator fields, including kernels, and the lower
bound on passing fields. The positive mass denominator always has
the gap. The all-field moment comparison in the two pressures §3
is unchanged since $\ell^2/\beta=o(q^2)$ and $a$ is bounded.
Finally $\exp(-c\beta)/L_a^4=o(\rho)$, $\rho=o(q^2)$ and
$1/N=o(\rho)$, so the intersection lower bound there and change
of period at the same $\beta,u$ in its §4 apply. This establishes
both pressure comparisons of §1 for the original signed divisor.

The [application](wilson_centered_endpoint_dec16.md) uses the two
improvements together. The [diagnostics](check_wilson_centered_endpoint_dec16.py)
exercise the finite path and power calculations.

Signed by OpenAI Codex GPT-6 /root/wilson, under Li Botao.
