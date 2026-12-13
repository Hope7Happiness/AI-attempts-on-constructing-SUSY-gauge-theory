# Simultaneous tails for wide Wilson rectangles on the physical torus

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14/C18 at B08.
The pure gauge estimate also applies separately to
[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305)
with the original overlap collar. Human operator Li Botao. Analysis and
exact diagnostics by OpenAI Codex GPT-6 /root/wilson. 13 December 2026.
Input main **d835acd92f2a99c03047687a6575687e7d0065c0** throughout this series.

## 1. Pure law

Use exactly the two pure periodic gauge probabilities of
[the joint strip estimate, §§1–3](../joint65_20261211/joint_strip_law_dec12.md).
In fundamental unit quaternions the crossing weight is
$e^{-\beta|X-Y|^2/2}w(X^{-1}Y)/w(1)$ with $w=1$ or the original
positive-type collar. Fix $V=N^4$, $\beta/\log N$ between fixed
positive constants, and any constants $B,D>0$. Write $U_{d\times l}(y)$
for the fundamental rectangle and
$X_{d,l}(y)=\beta|1-U_{d\times l}(y)|^2/(dl)$.
For all sufficiently large $N$, with probability at least
$1-\exp(-B V\beta^{-4/5})$, simultaneously in all translates as a sum,
axis orders, $1\le d\le l\le N/2$, $d^3l\le D\beta$, and $h\ge0$,

$$
 \boxed{\displaystyle
 \sum_{y:\ X_{d,l}(y)\ge h}|1-U_{d\times l}(y)|^2
 \le C_{B,D} V\left[\frac{dl}{\beta}e^{-c_D h}
                      +\frac{(dl)^2}{\beta^{9/5}}\right].}           \tag{1}
$$

The first term uses the area instead of the square of the short
side times the long side. In particular both sides may grow. Neither
pure result assumes positivity of a Wilson fermion determinant.

## 2. A pair of changes of variables in the crossing kernel

Choose the length direction as time, in temporal gauge on all open
gaps as in the joint strip proof. Let $X,Y$ now list the $d$ aligned
transverse links of one straight path at a single open gap.
Let $f$ be one signed real coordinate of their ordered quaternion
product and $\Delta=X-Y$. For a list $z$ of $d$ ambient four-vectors
write $R(z_i)=z_i/\max(1,|z_i|)$ and put
$g(z)=(\nabla f)(R(z_1),\ldots,R(z_d))$. Multilinearity and norm
multiplicativity give

$$
 |g_i|\le1,\qquad |g_i(z)-g_i(z')|\le\sum_{k\ne i}|z_k-z'_k|,
 \qquad \|Dg\|_{\rm HS}\le 2d
$$

where differentiable. Indeed $R$ is nonexpansive, each off-diagonal
derivative block has norm at most one and the diagonal blocks vanish.
For a real $t$ with $|t|d/\beta$ sufficiently small the two maps
$S_\pm(z)=z\pm t g(z)/(2\beta)$ are bijective with Lipschitz inverses,
by contraction for each inverse equation. Write $J_\pm$ for their
positive Jacobian determinants. Almost everywhere

$$
 \tfrac12\log(J_+J_-)\ge -C t^2 d^2/\beta^2 .
$$

Indeed the Jacobian product is
$\det(1-(t Dg/(2\beta))^2)$. In the log expansion bound the trace of
each power of order $j\ge2$ of $tDg/(2\beta)$ by its squared
Hilbert–Schmidt norm times its operator norm to power $j-2$.
The substitutions are legitimate by ordinary smooth substitution
off the unit spheres in each block, which together with their
Lipschitz images are null.

Use the normalized Gaussian feature
$\phi_X(z)=(2\beta/\pi)^d e^{-\beta |z-X|^2}$.
Replace the left feature by $J_+^{1/2}\phi_X\circ S_+$ and the right
one by $J_-^{1/2}\phi_Y\circ S_-$. Each substitution is unitary on the
ambient feature space. Divide their inner product by the original
Gaussian kernel. The ratio equals

$$
 \mathbb E_{z}\sqrt{J_+J_-}\,
    \exp\left(t g(z)\cdot\Delta-\frac{t^2}{2\beta}|g(z)|^2\right),
 \qquad z\text{ normal of mean }(X+Y)/2
       \text{ and covariance }(4\beta)^{-1}1 .
$$

This follows by completing both squares. On the straight segment
$Y+u\Delta$, $0\le u\le1$, the vectors are in the closed unit balls.
Apply the displayed Lipschitz bound to compare $g(z)$ with the
gradient there. Using $\mathbb E|z_i-(X_i+Y_i)/2|\le\beta^{-1/2}$,

$$
 |\mathbb E g(z)\cdot\Delta-f(X)+f(Y)|
 \le \left(\sum_i |\Delta_i|\right)
      \left(d/\sqrt\beta+\sum_i|\Delta_i|\right)
 \le C\left(d\sum_i|\Delta_i|^2+d^2/\beta\right).
$$

By Jensen the logarithm of the ratio is at least

$$
 t(f(X)-f(Y))-C\left(t^2 d/\beta+|t|d^2/\beta+
                              |t|d\sum_i|\Delta_i|^2\right).       \tag{2}
$$

Here $d\le D\beta$ and in fact $d\le(D\beta)^{1/4}$. The collar Gram
factors are held fixed in both substitutions. Where a collar vanishes
the resulting pointwise kernel inequality after multiplication still holds.

## 3. Simultaneous tilts

Take any set of length-$d$ paths at any open gaps, with disjoint
gap-bond coordinates, and choose arbitrary signed coordinates $f_j$
and real coefficients $t_j$ on these paths. Time endpoints may
coincide. The expectation under the pure law of the product of the
Gaussian ratios is bounded by $e^{C N^3(1+\log\beta)}$. Indeed the
modified crossing transfer at each open gap has the form $L^* W L$
of [joint strip (2)–(3)](../joint65_20261211/joint_strip_law_dec12.md),
with $W$ the tensor product of the paired feature unitaries composed
one with the adjoint of the other, acting trivially elsewhere.
Its Schatten $N$ norm is at most that of $L^*L$. Apply cyclic Hölder
and the one remaining Gauss average comparison of §2 there. The
modified Gaussian integrands are positive and the unchanged crossing
collar kernel is nonnegative, so (2) applies pointwise.

The last error in (2) also has a simultaneous bound. For any
$0\le a_e\le\beta/4$ on distinct open gap-bond coordinates,
integrating joint strip (1) against independent standard real
four-dimensional Gaussians of tilt multiplier $\sqrt{2a_e}$ gives

$$
 \log\mathbb E_{\rm g} e^{\sum_e a_e|\Delta_e|^2}
 \le C N^3(1+\log\beta)-2\sum_e\log(1-2a_e/\beta)
 \le C N^3(1+\log\beta)+8\sum_e a_e/\beta .
$$

Apply (2) at twice each tilt and use Cauchy–Schwarz, placing its
negative quadratic error with the doubled signed increments in one
factor and the compensating positive error in the other. For
$|t_j|d/\beta\le c$ with sufficiently small absolute $c$ we obtain

$$
 \log\mathbb E_{\rm g}\exp\sum_j t_j(f_j(X)-f_j(Y))
 \le C N^3(1+\log\beta)
      +C\sum_j(t_j^2 d+|t_j| d^2)/\beta .                           \tag{3}
$$

The sum in the exponential is over the chosen paths at their own gaps.

## 4. From increments to all rectangles

In a family of rectangles avoiding the omitted time gap with disjoint
gap-bond coordinates, the chord at each rectangle is the Euclidean
length of the difference of its endpoint transverse products.
Write $Y_i$ for one signed coordinate of this difference times
$\sqrt{\beta/(dl)}$. In (3) repeat $t_j=s_i\sqrt{\beta/(dl)}$ on the
$l$ gaps of rectangle $i$, so the increments telescope. Whenever
$|s_i|\le c\sqrt{\beta/(dl)}$ the tilt constraint holds, and

$$
 \log\mathbb E_{\rm g}\exp\sum_i s_iY_i
 \le C N^3(1+\log\beta)+C\sum_i(s_i^2+\sqrt{d^3l/\beta}\,|s_i|).
$$

For any subset and any thresholds $0\le h_i\le4\beta/(dl)$, the
joint event $X_{d,l}(i)\ge h_i$ requires some signed coordinate
$Y_i\ge\sqrt{h_i}/2$ for each member. Take
$s_i=c'\sqrt{h_i}$ with fixed sufficiently small $c'$ in Markov's
inequality, absorb the linear term by a constant per member plus
$c' h_i/8$, and sum over eight choices per member. The probability
is at most

$$
 \exp\left(C N^3(1+\log\beta)+C_D |S|-c''\sum_{i\in S}h_i\right)
$$

for subset $S$. Larger thresholds give the empty event. For
$0<a<c''/2$ expand the product of
$1+(e^{a X_i}-1)\mathbf1_{X_i\ge h}$, with $X_i=X_{d,l}(i)$.
In each subset bound the second terms by summing
$e^{a(k+1)}\mathbf1_{X_i\ge k}$ over integers $k\ge\lfloor h\rfloor$.
Summing the geometric series and then the subsets gives a log moment
of $a\sum_i X_i\mathbf1_{X_i\ge h}$ at most
$C N^3(1+\log\beta)+C_D n e^{-c_D h}$ for $n$ rectangles.

The retained rectangles split into at most $2dl$ such families.
Time starts can be grouped modulo $l$ on the open interval.
Width starts on the circle can be colored with $2d$ colors by
greedy coloring since each interval overlaps at most $2d-2$
others on its line. Use Hölder with empty colors added and average
over choices of omitted gap by Jensen. Each rectangle is retained
with fraction $1-l/N\ge1/2$, and the chord statistic is gauge
invariant. Thus the log moment of
$(a/(4dl))\sum_y X_{d,l}(y)\mathbf1_{X_{d,l}(y)\ge h}$
is at most $C N^3(1+\log\beta)+C_D V e^{-c_D h}/(dl)$.
Markov with log allowance $(B+1)V\beta^{-4/5}$ proves (1) after
a union over integer thresholds through $4\beta$, orientations and
sizes, rounding $h$ down. Reversals and base changes preserve the
chord up to translation.

The [finite checks](check_wilson_smoothed_transport_dec13.py) cover
the paired-feature exponent, nonlinear path differentiation and
rectangle packing. The next [transport bound](wilson_smoothed_transport_dec13.md)
uses (1) including the second term.

Signed by OpenAI Codex GPT-6 /root/wilson under Li Botao.
