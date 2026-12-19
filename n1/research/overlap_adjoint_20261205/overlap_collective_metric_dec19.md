# Word rotations in the physical hard law up to the boundary of the gauge support

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **25a5c5338536ca36d70a1e318499826213f64ad5**.

Use [the site calculation (3)–(9)](overlap_collective_sites_dec19.md)
at **01006c5ee83848c53abb17d7079fec4ba2a63360**, with $A=1$,
fixed low ranks and separated windows. We now allow all links
to move. In particular the local bound (1) there is dropped.
Keep the [original gauge weight](gauge_weight.md), the unsquared
$p_{\rm hard}$, real Haar links and thermal seam.

All bounds below, including the allowed time intervals, are
uniform for arbitrary word length up to $4V$ and arbitrarily
small positive face margins. The word has distinct links.
The orders of differentiation, spectral separation, low ranks
and the relaxations of the spatial tests stay fixed. No log
density on a boundary face of zero gauge weight is used.

## 1. A variable link weight

Write $\theta_*=2\arcsin(1/480)$ for the radius of the original
bump. The convolution is positive up to angle $2\theta_*$.
For each unoriented plaquette $f$ in the support interior and
each positive link $e$ put
$$
 \begin{aligned}
 s_f&=\operatorname{Tr}(U_f)/2-\cos(2\theta_*),\\
 D_e&=1+N^2\|B_eJ\|_{\rm HS}^2,\\
 d_e&=D_e+\beta+
           \sum_{\substack{f\ni e\\\mathrm{incident\ faces}}}s_f^{-4}.
 \end{aligned}                                                       \tag{1}
$$
Here and below $d_e$ is in **raw** left angles and includes the
collar. For a raw Lie array $z$ define its norm at $U$ by
$$
      \|z\|_{d(U)}^2=
           \sum_{\substack{e\\\mathrm{positive\ links}}}d_e(U)|z_e|^2 .
$$
Along $U_e(t)=\exp(tz_e)U_e$ take ordinary derivatives at zero.
Suppose $\|z\|_{d(U)}\le1$. For every fixed $k\ge1$,
$$
 \begin{aligned}
 |d_e^{(k)}|&\le C_k d_e,\\
 \|P^{(k)}\|_{\rm HS}+\|(GP)^{(k)}\|_{\rm HS}
        +\|(J^2)^{(k)}\|&\le C_k,\qquad
 |\chi_{\rm sp}^{(k)}|\le C_k(1+\log N)^{3k},\\
 \left|\frac{d^k}{dt^k}\log(wp_{\rm hard})(U(t))\big|_{t=0}\right|
       &\le C_k\qquad(k\ge2).                                        \tag{2}
 \end{aligned}
$$
Here $w$ denotes the full original gauge product. We impose
**no bound on the first log derivative**. The spatial cutoff
is independent of $z$ and is used on the trace domain of
[the site calculation §1](overlap_collective_sites_dec19.md).

## 2. Weighted derivatives

For the first two lines of (2), the argument in the site
calculation works with $M=1$ after the following replacements.
All sign-contour terms with $l$ insertions in (6) there carry
one factor $|z_{e_j}|$ per insertion, and possibly higher powers
at an insertion. Since $\max_e |z_e|\le1$, discard just the
extra powers. Squaring with bounded incidence at the last
stencil now costs
$$
             C_k\sum_{\substack{e\\\mathrm{positive\ links}}}
                         D_e |z_e|^2\le C_k
$$
after including the $N$ of $G$. In the proof of (8) there,
for a path with $l$ moving labels use Cauchy–Schwarz with the
first factor $\prod_{j=1}^l\sqrt{D_{e_j}}|z_{e_j}|$.
Its square sums to at most one over all ordered tuples, including
repetitions. The other factor has the $l$ denominators
$\sqrt{D_{e_j}}$ required by the entries of $K$. This gives
(7)–(9) there with $M=1$ on every link, and therefore the
stated spatial cutoff bound. In particular
$\|B_e R_{\mathrm i}^{(k)}\|_{\rm HS}\le C_k\|B_e J\|_{\rm HS}$
for $R_\zeta=(\zeta-G)^{-1}$. This gives the derivative bound
for $D_e$. For a face let $a_f=\sum_{e\in\partial f}|z_e|$,
summing its four boundary links. Each $s_f^{(k)}$ costs
$C_k a_f^k$, with $a_f\le4s_f^2$. This proves the first line.
Products of the two imaginary resolvents give the $J^2$ bound.

For the gauge logarithm, a derivative of order $k\ge1$ of the
log convolution along the moving face costs at most
$C_k a_f^k s_f^{-2k}$. Here is the higher-order argument.
Near the support boundary $s_f$ is comparable to the angular
margin by the mean value theorem. By
[the collar estimate (1)](sewn_gauge_surface_probability.md)
the convolution is bounded below by $c s_f^3\exp(-C/s_f)$.
In the differentiated bump put
$Q=[1-240^2(2-\operatorname{Tr}U)]^{-1}$ on its interior.
The derivative of order $k$ of $\exp(-Q)$ costs at most
$C_k a_f^k Q^{2k}\exp(-Q)$ by the chain rule, and vanishes
at and beyond the boundary. Where $Q\le C'/s_f$ integrate
against the other bump. Where $Q>C'/s_f$, use
$Q^{2k}\exp(-Q)\le C_k\exp(-Q/2)$ with $C'>2C$.
Division by the lower bound gives the claimed power for the
derivative divided by the convolution, hence also for the log.
Away from this boundary use positivity on compact subsets.
For $k\ge2$ the gauge log derivative is therefore bounded by
$$
       C_k\sum_{\substack{f\\\mathrm{faces}}}
         \big(\beta a_f^k+(a_f/s_f^2)^k\big)
          \le C'_k\|z\|_{d(U)}^2 ,
$$
by $\max_f a_f/s_f^2\le4$ and bounded incidence.

For the hard product use [the determinant identity (7)](overlap_quartet_rotations_dec19.md)
with the fixed low rank $4q+2h$ in place of four. In traces with
two or more insertions of
$(G+\mathrm iP)^{(l)}(G+\mathrm iP)^{-1}$, each such factor
costs $C_l$ in Hilbert–Schmidt norm by the last-stencil
calculation, since $|(G+\mathrm iP)^{-1}|\le C J$.
Take two Hilbert–Schmidt factors and operator norms on the
rest. The terms involving only the bounded-rank derivatives of
$P,GP$ also cost $C_k$ by §2 and the shifted inverses.
For a single insertion of $G^{(k)}$ against $(G+\mathrm iP)^{-1}$
use the explicit stencil expansion with positive derivative
orders $j_1,\ldots,j_l$ summing to $k$. The trace is bounded
in absolute value by a fixed multiple, depending on $k$, of
$$
   \sum_{\substack{e_1,\ldots,e_l\\\mathrm{ordered\ links}}}
   \sqrt{D_{e_l}}
      \prod_{\substack{1\le i\le l\\\mathrm{insertions}}}|z_{e_i}|^{j_i}
      \prod_{\substack{1\le i<l\\\mathrm{transitions}}}
                                      e^{-c d(e_i,e_{i+1})}.
$$
Indeed the last endpoint times the inverse has Hilbert–Schmidt
norm $C\sqrt{D_{e_l}}/N$, the other endpoint has bounded
Hilbert–Schmidt norm and the sign contour supplies $N$.
For $l=1$ use $k\ge2$. For $l\ge2$ keep just the first and
last velocity factors, sum out the intervening links, and
apply the uniform row and column sum bound for the exponential
kernel in the counting $\ell^2$ norm. This costs at most
$C_k\|z\|_2\|\sqrt D z\|_2\le C_k$. This proves (2).

## 3. Short motions in the weighted norm

All constants can be chosen on nested fixed relaxations of
the tests with separated spectral margins. For an initial
field in the inner event, any displacement of norm at most
$c_0$ in the initial metric, for fixed sufficiently small
$c_0>0$, stays inside a prescribed outer event along the whole
product geodesic. In particular,
$$
            1/2\le d_e(U(t))/d_e(U)\le2
              \qquad(0\le t\le1,\ \|z\|_{d(U)}\le c_0).             \tag{3}
$$
Indeed until first exit from these factor-two bounds the speed
in the instantaneous metric is at most $\sqrt2 c_0$. Integrate
the first bound in (2) and use homogeneity of each derivative
in $z$. The face margins cannot vanish under these bounds.
For the spectral tests, on circles strictly between the initial
and relaxed thresholds the weighted last-stencil bound holds
with fixed constants at the input. For the finite difference
of stencils use one factor $C|z_e|$ at each changed hop and
the original sign resolvent on the side next to the initial
$R_\zeta$. The resolvent identity then gives
$\|(G(t)-G(0))R_\zeta(0)\|\le C c_0$.
Thus the ranks inside these two circles stay fixed, proving
the relaxed spectral bounds, also when the low space is empty.
The trace of $J^2$ changes by a factor at most $(1-Cc_0)^{-2}$
using the imaginary resolvent in the same estimate.
The index is locally constant by the Wilson gap.

The change of the total deficit is at most
$C\sqrt V \|z\|_2\le C c_0\sqrt V$, small compared with $V/\beta$.
The low projections change by at most $C c_0$ by (2) or the
fixed-circle inverse identity. Pair their orthonormal chiral
frames by polar projection. For each unit column the mean
square over sites of the difference of the rescaled evaluations
is at most $C c_0^2$. On a prescribed positive fraction of
witnesses discard those where a rescaled column exceeds a
large fixed number, then those where its change exceeds a small
fixed tolerance. By Markov's inequality these two losses are
arbitrarily small for large fixed number and small $c_0$.
This preserves the prescribed relaxation of the opposite-pair
test. For the two-plane test use the same estimate on its four
complex columns and the singular-value inequality. The argument
is uniform over the columns. Thus all the asserted bounds hold
up to time one by continuation. Only the original tests, not
the auxiliary smooth cutoff values, have to persist.

## 4. Rotating a word

Take any ordered word of distinct positive links. For its product
$W$, write $W_e$ for the strict prefix before $e$. Fix one
fundamental generator $X=\mathrm i\sigma_j$ for a Pauli matrix.
Write $Y_e=W_e^{-1}X W_e$. At fixed real angles $z_e$ on the
word, the transformations
$$
    U_e\longmapsto \exp(z_eY_e)U_e,\qquad
    W\longmapsto\exp\left(
        X\sum_{\substack{e\\\mathrm{word}}}z_e\right)W               \tag{4}
$$
form a commuting torus action preserving product Haar, fixing
all other links. Indeed each prefix acquires just its preceding
left exponential, so all axes $Y_e$ stay fixed. A single slot
is a left translation at fixed prefix, preserving Haar, and
these slot actions compose to (4). In particular each orbit
has the independent angular coordinates modulo $2\pi$.
Use the following real input-dependent velocities on this orbit:
$$
       \omega=\sum_{\substack{e\\\mathrm{word}}}d_e^{-1},\qquad
       v_e=\frac{d_e^{-1}}{\sqrt{1+\omega}},\qquad
       F_t(U)_e=\exp(t v_e(U)Y_e(U))U_e .                            \tag{5}
$$
Off the word use zero velocity. The motion for varying $t$ uses
the **same input velocities**. Thus
$\|v\|_{d(U)}^2=\omega/(1+\omega)\le1$ and its angular speed
on the product is $\omega/\sqrt{1+\omega}$.

Let $E_f$ denote the unit infinitesimal angular action of the
slot $f$ in (4). In the next two displays $e,f$ index word
links. Use the square array $T_{ef}=E_f v_e$ and let $S$ be
diagonal with entries $\sqrt{d_e}$. We have
$$
          \|S T S^{-1}\|_{\rm HS}\le C.                              \tag{6}
$$
In fact the first derivative bound of (2) and duality give
$\sum_f |E_f\log d_e|^2/d_f\le C$ over the word, and the same
holds for $\log(1+\omega)$ by the triangle inequality with
weights $d_e^{-1}/(1+\omega)$. Applying this to $\log v_e$
and summing with weights $d_e v_e^2$ proves (6).

The Jacobian relative to product Haar is exactly
$$
                       \mathcal J_t(U)=\det(1+tT).                   \tag{7}
$$
To see this, first differentiate the action with the angles
fixed, an invertible map of volume determinant one. Factor this
map out on the left. The remaining differential is identity
plus $t$ times the map taking a tangent vector to the derivative
of $v$ and then to the corresponding linear combination of the
slot fields at the input. This follows by commutativity of (4).
The rectangular determinant identity $\det(1+AB)=\det(1+BA)$
gives (7), positive for small fixed $|t|$ by (6). No derivatives
of a changing prefix have been omitted. In particular the only
dimension-sensitive linear trace in this determinant is kept
in $b$ below. In (6), the sum of row bounds costs exactly
$C\omega/(1+\omega)$ for the squared norm, independently of the
number of word links. No common lower bound on the $s_f$ occurs
in the derivative, injectivity or coverage estimates.

## 5. Multiplicity and coverage

Choose a domain $\mathcal D$ of the original tests with slack
on both sides. The required smooth cutoff support will lie in
an inner event with strictly stronger tests, and $\mathcal D'$
denotes a still larger relaxation. All three events are in the
same sector and have fixed gaps. Use open positive gauge support.
For fixed sufficiently small $t_0>0$ and $|t|\le t_0$ the map
$F_t$ is injective on $\mathcal D$, its image is in
$\mathcal D'$, and the image covers the inner event.

For the first two assertions, (3) and the norm bound in (5)
give the inclusion, with the metric at the common image
comparable to that at each preimage. Two such inputs are on
the same orbit and their angular difference, lifted by the
small displacements, is $t(v(U')-v(U))$ up to the choice
of sign. It has norm at most $C|t|$ in the first input metric.
The straight segment between these lifted angles therefore
obeys (3), by making $t_0$ smaller once. Along it the operator
norm of the derivative of $v$ in that fixed metric is bounded
by $C$ by (6) and metric comparison. Integration forces the
angular difference to vanish when $C|t|<1$.

Conversely, at a prescribed point $U_*$ in the inner event
write $U(z)$ for (4) applied there with angles $z$. On the
closed ball $\|z\|_{d(U_*)}\le2|t|$ the fields stay in
$\mathcal D$ by §3. The map $z\mapsto-t v(U(z))$ goes into
the ball by (3) and (5), and has Lipschitz constant at most
$C|t|$ there by (6). Its fixed point gives a preimage.
This proves coverage even at an accidental low zero.

## 6. The full hard density

For the positive ratio
$$
 R_t(U)=\mathcal J_t(U)
             \frac{(wp_{\rm hard})(F_t(U))}{(wp_{\rm hard})(U)}
$$
on $\mathcal D$, let $b(U)$ be its log derivative at zero.
Uniformly for $|t|\le t_0$,
$$
   \log R_t=t b+O(t^2),\qquad
   |(\log R_t)' - b|\le C |t|,\qquad
   |(\log R_t)^{(k)}|\le C_k \quad(k\ge2).                           \tag{8}
$$
For (7) use the log series after conjugation by $S$. Every
trace of degree $k\ge2$ is bounded by
$\|STS^{-1}\|_{\rm HS}^2\|STS^{-1}\|^{k-2}$,
which allows all fixed-order derivatives for $C t_0<1/2$.
The other derivatives are exactly those of (2) at the current
field with fixed velocity, with the norm bounded by (3).
The linear term is allowed to have either sign and arbitrary
size. In particular, for $|t|\le t_0/2$ and $k\ge0$,
$$
 \begin{aligned}
       |R_t^{(k)}|&\le C_k (1+|b|)^k e^{t b}
                 \le C'_k (R_{t_0}+R_{-t_0}),\\
 \int_{\mathcal D}(R_{t_0}+R_{-t_0})p_{\rm hard}\,d\mu_\beta
              &\le 2\int_{\mathcal D'} p_{\rm hard}\,d\mu_\beta .
 \end{aligned}                                                       \tag{9}
$$
The first line uses the two signs of the fixed time in (8).
The second is the ordinary change of variables with §5 and (7).
In particular no square of the physical gauge law is required.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
