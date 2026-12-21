# Integrated bounds for the norm of the low overlap derivatives

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18 at B08.5, D01 and D02.
Li Botao, operator. OpenAI Codex GPT-6 /root, 21 December 2026 UTC.
Input main **b8c532040053065ea2f7ac75730d706403520c14**.

## 1. The estimate in vacuum units

Use the [original low product (1)](overlap_collective_words_dec19.md)
at **40ff49004786869a5071c29f8765cf6e4eabd328** on the
thermal adjoint half overlap. Keep $N=32b$, $b=3^i$, $V=N^4$,
periodic gauge and spatial spin, antiperiodic time and
$\beta/\log N$ in a fixed compact positive interval. The
absolute index is $2h$, the number of forced complex zeros.
Use any fixed number $q\ge1$ of paired quartets, including
accidental zeros. In the window $\mathcal W$ take all their
heights $z_j=2N\sigma_j\le s_0$ and all the remaining heights
at least $g$, with $0<s_0<g$ fixed. The low projection $P$
of rank $4q+2h$ includes the forced zeros. For the original
gauge measure $d\mu_\beta$ put
$$
   d\lambda=(2N)^{-2q}p_{\rm hard}\,d\mu_\beta,\qquad
        B_0=\prod_{\substack{1\le j\le q\\\mathrm{quartets}}}z_j^2 .
$$
Here $p_{\rm hard}$ is the product of the square roots
of all singular values outside $P$. Thus $B_0\,d\lambda$
is the original measure with only the forced zeros deleted.
Write $Z_{\rm red}$ for its mass on the whole signed index
sector, using the analogous deletion off the window.
At $h=0$ this is exactly $Z_0$, the unmodified vacuum.

Use $G=2N\gamma D$ with chirality $\gamma$, $J=(1+G^2)^{-1/2}$
and the exponential endpoint multipliers $B_e$ of
[the site estimate (6)](overlap_collective_sites_dec19.md)
at **01006c5ee83848c53abb17d7079fec4ba2a63360**.
On the open gauge support take the weight of
[cubic rotations (3)](overlap_collar_rotations_dec20.md)
at **2e36d0760e17253db78b3e45d2556e96522a0d2a**,
$$
 d_e=1+N^2\|B_eJ\|_{\rm HS}^2+\beta+
               \sum_{\substack{f\ni e\\\mathrm{incident\ faces}}}s_f^{-3},
 \qquad s_f=\operatorname{Tr}(U_f)/2-\cos(4\arcsin(1/480)).
$$
An index $i$ specifies a positive link $e$ and a unit
Pauli axis on its three-sphere. Let $X_i$ be the raw left
rotation derivative and $d_i=d_e$. For an ordered list
$I=(i_1,\ldots,i_r)$, allowing repetitions, put
$$
 X_I=X_{i_1}\cdots X_{i_r},\qquad
 a_I=\prod_{\substack{1\le j\le r\\\mathrm{list\ positions}}}
                          d_{i_j}^{-1/2},\qquad
 h_r^2=\sum_{\substack{|I|=r\\\mathrm{ordered\ axis\ lists}}}
                          a_I^2|X_I B_0|^2 .
$$
In particular $h_0=B_0$. This uses derivatives of the
product, with no logarithm at a zero. Neither a spatial
overlap nor a trace, path or individual margin test is imposed.

Fix $A,\eta>0$ and an integer $K$ with $K\eta>A+2$.
Write
$$
 H=\left(\sum_{\substack{0\le r\le K\\\mathrm{derivative\ orders}}}
                         N^{-2r\eta}h_r^2\right)^{1/2}.
$$
We prove
$$
 \boxed{\displaystyle
        \int_{\mathcal W\cap\{H\ge N^{-A}\}} H\,d\lambda
                          \le C_{A,\eta,K} Z_{\rm red} .}             \tag{1}
$$
Consequently at any fixed order $r$, for any $B,\rho>0$,
$$
 \boxed{\displaystyle
   \int_{\mathcal W\cap\{h_r\ge N^{-B}\}} h_r\,d\lambda
                           \le C_{B,r,\rho} N^\rho Z_{\rm red}.}      \tag{2}
$$
Take $\eta$ with $r\eta\le\rho$, $A>B+r\eta$ and then $K>r$
as above. In particular each cutoff in (1) or (2) is at
an arbitrary fixed inverse power. No estimate on the
unweighted hard mass where all these tests fail is implicit.

## 2. Uniform sums at every fixed order

All constants below are uniform on a fixed finite enlargement
of the spectral window with a positive separating gap. We claim
$$
                           h_r\le C_r .                              \tag{3}
$$
For the resolvent $R_\zeta=(\zeta-G)^{-1}$ on a fixed
separating circle take $R$ to be $R_\zeta$, $P R_\zeta$
or $(1-P)R_\zeta$. Each has $|R|,|R^*|\le C J$.
For every site column $v$ in the full space and $s\ge1$,
$$
   \sum_{\substack{|I|=s\\\mathrm{ordered\ axis\ lists}}}
               a_I^2\|R(X_I G)v\|^2\le C_s\|v\|^2 .                  \tag{4}
$$
Indeed expand the fixed Wilson sign contour as in site (6).
For each ordered distribution of the derivatives among
stencil insertions, each insertion lies on one link. All
labels in that group must use the same link. There are only
a bounded number of axis choices per group at fixed $s$.
For successive links $e_1,\ldots,e_l$ the summand before
$R$ is $N B_{e_1} F B_{e_l}$ with
$$
        \|F\|\le C_s
               \prod_{\substack{1\le i<l\\\mathrm{consecutive\ insertions}}}
                            e^{-c\,{\rm dist}(e_i,e_{i+1})}.
$$
This also follows directly for ordered noncommuting derivatives
since differentiating an existing hop adds a bounded generator
on that same two-endpoint block. Keep just one $d_{e_1}^{-1}$
from $a_I^2$. It absorbs $N^2\|R B_{e_1}\|^2$. Sum out the
first $l-1$ links using exponential summability and the last
one using $\sum_{e\ {\rm links}} B_e^2\le C1$. Squaring the
finite sum over distributions first costs only $C_s$. This
proves (4) also for the adjoint derivatives of $G$ since the
derivatives are real and $G$ is Hermitian.

For every positive integer $j$ the power sum of $z_i^{2j}$
over the $q$ quartets is $\operatorname{Tr}(G^{2j}P)/4$.
Use the Riesz integral with numerator $\zeta^{2j}$. After
differentiation its trace is a sum of products of resolvents
and nonempty groups $X_I G$. Split each resolvent by $P,1-P$
at the evaluation point. The all-complementary integral is zero
by analyticity inside the circle. In any other term rotate
the trace so one low resolvent supplies the finite-rank end.
Explicitly the product starts and ends with a resolvent, so
the two adjacent resolvents in the cyclic reading can be
combined. If either is low and the term is nonzero their
product is low. Break one low factor into a bounded resolvent
and $P$, cycling the latter to the far right. Each remaining
resolvent preceding a differentiated group still obeys
$|R|,|R^*|\le C J$, also for a product of two.
Evaluate the trace against an orthonormal basis of $P$.
Successive applications of (4), summing the leftmost group
first, cost only a fixed factor per group. Each group uses
disjoint **positions** of the derivative list, so equality
of links across groups causes no additional multiplicity.
Cauchy–Schwarz on the fixed circle gives the same square-sum
bound for each power sum. Newton's identities express $B_0$
as a polynomial of the first $q$ power sums. The ordered
product rule and the same separation of positions prove (3).
Without the low factor, a full trace estimate here could grow
with volume.

## 3. A polynomial mass bound to start the iteration

For any fixed $A'>0$ on any fixed relaxed window,
$$
        \int_{\{H\ge N^{-A'}\}} d\lambda
                                \le C N^C Z_{\rm red}.               \tag{5}
$$
For this preliminary bound the power can depend on $K,A'$.
There are at most $(K+1)(12V)^K$ entries in $H$. Some
$a_I|X_I B_0|\ge N^{-C_1}$ on the event. For the empty list
use $B_0\,d\lambda$ directly. Otherwise $|X_I B_0|\le C_K N^K$
by the fixed resolvent contour and the finite-rank trace
argument of §2 before summation. Thus each $d_i$ in that
list is at most $N^{C_2}$. All incident margins have
polynomial lower bounds.

Use the iterated forward difference along these raw axes
with common step $t=N^{-C_3}$, in the order giving $X_I$.
In operator notation replace each $X_i$ by
$(e^{tX_i}-1)/t$ in the displayed order. For sufficiently
large fixed $C_3$ the error is below $N^{-C_1}/2$. Indeed
the difference is the mean mixed derivative of the ordered
product on the parameter cube. Its first further derivatives
are bounded by $C_K N^{K+1}$ by the same contour, since
each displacement is on a fixed number of links and the
spectral gap is preserved by $\|\Delta G\|\le C_K Nt$.
Repeated axes only conjugate the unit directions by bounded
rotations with bounded derivatives. Thus one of the finitely
many images has $B_0\ge c\,t^{|I|}N^{-C_1}$, by nonnegativity.
For every image the hard and gauge densities change by at
most a fixed factor on enlarging $C_3$. For the gauge density
use the polynomial lower margins and cubic rotations (4).
For the hard product use the trace logarithm of
$G+\mathrm i P$ and of $GP+\mathrm i1$ in
[rotations (7)](overlap_quartet_rotations_dec19.md)
at **1c899a4ce0f819e1ff64496280fb315961bbd4ad** with
the present fixed rank. The inverses are bounded and each
first log derivative costs at most $C VN$ by the contour.
The original component is preserved. Each fixed list and
corner is a prescribed product of Haar translations. Sum
the image integrals of $B_0\,d\lambda$ over at most a
polynomial number of choices to get (5). There is no
selection of one globally preferred direction.

## 4. Differentiating the cutoff

Use the norm $\|z\|_d^2=\sum_{i\ {\rm axes}}d_i |z_i|^2$
on velocities in the product of the three-spheres and the
dual norm with weights $d_i^{-1}$ on derivatives. Write
$\partial$ for the derivative along a product geodesic
with fixed raw velocity of norm at most one at the point.
By [real rotations (2)](overlap_collective_metric_dec19.md)
at **84e6309a52b9ce89bab7563304943c0e86a13125** and cubic
rotations §2, $|\partial^s d_i|\le C_s d_i$. The estimate
only uses the spectral separation and the local weights,
with no global trace test. Contracting the first $l$ derivative
positions with the velocity gives
$$
     \sum_{\substack{|I|=r\\\mathrm{ordered\ axis\ lists}}}
        a_I^2|\partial^l X_I B_0|^2\le h_{r+l}^2 .                   \tag{6}
$$
This is Cauchy–Schwarz with the specified link norm. Hence
on $H\ge N^{-A-1}$, for every fixed $s\ge1$,
$$
             |\partial^s H|\le C_s N^{s\eta} H .                    \tag{7}
$$
In fact the weighted list at order $r$ after $l$ more
derivatives on $B_0$ costs at most $N^{-r\eta}h_{r+l}$.
This is at most $N^{l\eta}H$ if $r+l\le K$, and at most
$C_l N^{l\eta}H$ otherwise by (3) and $K\eta>A+2$.
Derivatives on the weights cost fixed factors. Differentiate
$H^2$ and then its positive square root. In particular
$\|d\log H\|_{d^{-1}}\le C N^\eta$ where (7) applies.

## 5. The hard density and the divergence estimate

On the open window write $\operatorname{div}_\lambda$ for
divergence relative to $d\lambda$. In this paragraph $\nabla$
is the product round metric connection on the three-spheres.
For a real vector field $Y$ with components $Y^i$ in the
raw rotation frame, supported inside the spectral window,
$$
 \int|\operatorname{div}_\lambda Y|^2d\lambda
 \le C\int\left[
    \sum_{i\ {\rm axes}}d_i |Y^i|^2+
    \sum_{i,j\ {\rm axes}}\frac{d_i}{d_j}|X_j Y^i|^2\right]d\lambda . \tag{8}
$$
To verify this use the scalar weighted divergence identity
[Bochner (5)](../../../one_loop_work/overlap_terminal_bochner_score_dec21.md)
at **b71643b368f351d4638d377cecdcb79dd0c727ac**. For density
$\rho=d\lambda/dU$ relative to Haar its right hand integrand is
$$
       \operatorname{tr}((\nabla Y)^2)+
            \operatorname{Ric}(Y,Y)-\operatorname{Hess}\log\rho(Y,Y).
$$
Equivalently integrate the square once by parts, commute
the two covariant derivatives on $Y$, and integrate the
resulting derivative of $\nabla Y$ back. The first derivative
of $\log\rho$ multiplying $\nabla Y$ cancels. The log Hessian
costs at most $C\|Y\|_d^2$ by real rotations (2) and cubic
rotations (4) applied on geodesics. Those estimates apply
to $p_{\rm hard}$, including through all low zeros.
The Ricci form is bounded by a constant times the round
norm squared. In the cross trace use Cauchy–Schwarz
with weights $d_i/d_j$ and $d_j/d_i$ on transposed entries.
The connection coefficients from the invariant frame act
within one link only, with bounded coefficients and equal
weights on its three axes. This proves (8).

At each fixed cutoff the fields used below and their first
derivatives grow at most polynomially in the inverse margins.
To justify (8) and all integrations by parts first cut each
margin off below a common positive threshold. The extra
first derivatives have at most polynomial growth in the
reciprocals on their own transition sets. Each convolution
vanishes faster than every power at its boundary by cubic
rotations (1), and there are finitely many faces at that
cutoff. Dominated convergence removes these auxiliary cutoffs
before any uniform estimate is used.

## 6. Removing the polynomial cost

Take $\lceil\log N\rceil$ nested enlargements of $\mathcal W$
with fixed total slack and equal height increments. In set
number $i$ require also $H\ge2^{-i}N^{-A}$, starting at zero.
All these thresholds exceed $N^{-A-1}$ for large $N$.
For each successive pair use a smooth cutoff $\chi$ equal
to one on the inner set and supported in the outer one,
with $\|d\chi\|_{d^{-1}}\le C N^\eta$. For the $H$ cutoff
use (7). For the spectral cutoffs use the trace-power tests
of [cluster tree §2](overlap_cluster_tree_dec19.md) at
**0000eaca18f2a3336287b986ad3f6c54064191c4** with intermediate
thresholds and powers of order $C(1+\log N)^2$. The separating
circle for $P$ stays fixed. The ratios on either side of a
transition differ from one by at least $c/(1+\log N)$,
so the powers absorb the $12V$ slots. The bounded geodesic
derivatives of $GP,J^2$ from real rotations and trace Hölder
on the transition give first derivative $C(1+\log N)^2$,
absorbed by $C_\eta N^\eta$. These constants are common
to all steps.

For one step let $B$ be the integral of $H$ on the outer
set, and put
$$
       I_r=N^{-2r\eta}\int\chi^2 h_r^2 H^{-1}\,d\lambda
                         \qquad(0\le r\le K).
$$
Take zero where the cutoff vanishes. We have $I_0\le Z_{\rm red}$
since $H\ge B_0\ge0$. For $1\le r\le K$ we prove
$$
                           I_r\le C\sqrt{I_{r-1} B}.                 \tag{9}
$$
For each ordered list $J'$ of length $r-1$ write
$f_{J'}=X_{J'}B_0$, $u_{J'}=\chi a_{J'}/\sqrt H$, and
use the vector field with components
$$
               Y_{J'}^i=u_{J'}d_i^{-1}X_i f_{J'} .
$$
By (7) and the relative derivatives of the weights,
$\|du_{J'}\|_{d^{-1}}\le C N^\eta a_{J'}/\sqrt H$ on the
outer set. Summing (8) gives
$$
 \sum_{\substack{J'\\\mathrm{lists}}}
        \int|\operatorname{div}_\lambda Y_{J'}|^2d\lambda
  \le C\int_{\rm outer}
      \frac{N^{2\eta} h_r^2+h_{r+1}^2}{H}\,d\lambda
  \le C N^{2(r+1)\eta} B .                                          \tag{10}
$$
Indeed a derivative on $d_i^{-1}$ uses its relative dual
norm bound, one on $u_{J'}$ uses the preceding estimate,
and one on $X_i f_{J'}$ gives exactly the additional
ordered position of $h_{r+1}$. At $r=K$ use
$h_{K+1}\le C N^{(K+1)\eta} H$ from §4.

Integrate
$\sum_{J'\ {\rm lists}}\int u_{J'}\,df_{J'}(Y_{J'})\,d\lambda
=N^{2r\eta}I_r$ by parts. The term with divergence is
bounded by $N^{(r-1)\eta}\sqrt{I_{r-1}}$ times the square
root of (10). For the term with $du_{J'}$ factor
$u_{J'} f_{J'}$ out of $f_{J'}du_{J'}(Y_{J'})$. Its other
factor has summed squared integral bounded by
$C N^{2\eta}\int_{\rm outer} h_r^2/H\,d\lambda$
by dual Cauchy–Schwarz. This gives the same bound and proves
(9) with no factor counting the links.

The integral of $H$ on the inner set is at most the sum
of the $I_r$. If $Z_{\rm red}=0$, (5) suffices. Otherwise
divide by $Z_{\rm red}$ and take the maximum with one at
each step. For these numbers the inner one is at most
$C$ times the outer one to the power $1-2^{-K}$ by (9).
By (3),(5) the last outer number is polynomial in $N$.
The sum of the successive powers of $1-2^{-K}$ is at most
$2^K$, and $(1-2^{-K})^{\lceil\log N\rceil}\log N$ is
bounded for fixed $K$. This proves (1).

The estimate concerns the hard measure in a separated window.
It does not bound the Fisher information of the complete
terminal-top distribution.

[Exact checks](check_overlap_low_derivatives_dec21.py) integrate
polynomial vector fields on the round unit quaternions, including
the density Hessian, Ricci and cutoff terms. They also test the
noncommuting order, inverse weights and powers in the iteration.

Signed by OpenAI Codex GPT-6 /root.
