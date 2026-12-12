# A gauge transport estimate beyond length beta for the original collar

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C14 and C18. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **27a1f7ceeaf530c5507ea4d5674a9faf37d64b9c**.
Pure gauge input for the massless denominator. The first estimate
needed is a box comparison whose surface log cost is $o(V/\beta)$.

## 1. The paths and the estimate

Use the [original overlap gauge probability](../overlap_adjoint_20261205/gauge_weight.md)
on a rectangular torus with normalized Haar measure on each link.
In partition comparisons divide each face weight by its value at
identity. Use unit quaternions in the fundamental representation.
Their Euclidean chord is the operator norm of their difference.
For a path from $x$ to $y$ its link product maps color at $y$
to color at $x$. Set

$$
 L=\lfloor\beta^{103/100}\rfloor,\qquad d=\lfloor\beta^{1/5}\rfloor,
 \qquad r=\lfloor\beta^{27/100}\rfloor .
$$

Take first period $2L$. Choose the other three even periods in
$[B,2B]$, $B=2L\lceil1+\log\beta\rceil$, as in
[the auxiliary period calculation, §2](fan_rectangles_dec12.md).
That selection (2)–(4) holds for these lengths as well. In fact
for a variable period $n$ and transverse volume $V_s$ the mean
second difference of the log partition divided by $n$ is bounded
by $C V_s(1+\log\beta)/B^3\le C'$, since $V_s\le8LB^2$.
Thus we can impose in each of the three directions

$$
 \log Z(n+2)+\log Z(n-2)-2\log Z(n)\le Cn,                           \tag{1}
$$

holding the transverse periods fixed. Here $Z$ is the pure
partition with the common constants removed.

In one such direction called time, at a transverse site $x$
choose a product of three integer intervals of $d$ sites each,
containing $x$. Use the same choice in each slice. From $x$
to a uniform point $a$ of this cube take the increasing-axis
path, with steps of either sign as necessary. Denote its
transport on a slice $X$ by $P_{xa}(X)$. For temporal links
$U_0(a)$ from the next slice $Y$ back to $X$ use the unit quaternion

$$
 R_x(X,Y)=\frac{M_x}{|M_x|},\qquad
 M_x=\mathbb E_a P_{xa}(X) U_0(a) P_{xa}(Y)^{-1}.                    \tag{2}
$$

The expectation here is a finite uniform average. At zero use
$U_0(x)$ instead. This is a covariant link and reverses to
its inverse under time reversal. Use $R_x[0,l]$ for the ordered
product over $l$ steps. Write $U_{xy}(X)$ for a straight
transverse path between $x$ and $y$ on the indicated slice.

For every fixed $b>0$, for $\beta$ sufficiently large, except
on an event of probability at most $C_b\beta^{-b}$, simultaneously
in all three choices of time, all starts, cubes and $1\le l\le L$,

$$
 \boxed{\begin{aligned}
 |R_x(X,Y)-U_0(x)|&\le C_b\sqrt{d(1+\log\beta)/\beta},\\
 |U_{xy}(X_0)-R_x[0,l]U_{xy}(X_l)R_y[0,l]^{-1}|
 &\le C_b\beta^{-1/200}
             &&(1\le |x-y|\le r).
 \end{aligned}}                                                       \tag{3}
$$

For the second line use any allowed cube at each endpoint. This
allows the construction right up to an open box boundary.
The long sides use (2). There is no assertion of this bound
for two straight long sides.

## 2. Cancellation of the endpoint derivatives

First restrict the transverse distance to at most $d$. Take
independent uniform points $a,c$ in the cubes at $x,y$.
Connect $a$ to $c$ by a path of increasing transverse axes,
with transport $P_{ac}$. Write

$$
 F(X)=\mathbb E_{a,c} P_{xa}(X)P_{ac}(X)P_{yc}(X)^{-1}.
$$

On a good slice every transverse strip of width one and length
at most $10d$ has chord at most $h=C_b\sqrt{d(1+\log\beta)/\beta}$.
By [the strip estimate (1)](long_strip_dec12.md) and a union
bound we can require this for every slice and also for the
strips involving time at a cost smaller than any prescribed
inverse power, by choosing $C_b$ large. All periods are even
and larger than $10d$ eventually. The strip proof uses only
the long period in its exponent. Each path in $F$ differs from
the straight product by at most $Cdh$. Indeed the concatenated
word consists of at most nine runs of lengths at most $3d$.
Sort the runs by axis, crossing two whole runs by moving a
single step at a time across the other run. Each such exchange
costs at most $3dh$, and like-axis runs combine exactly after
sorting. Use unwrapped coordinates on this local set.
Likewise each term of $M_x$ differs from $U_0(x)$ by at most
$3h$ by the three temporal strips. Normalization then costs
at most a further $3h$, proving the first bound of (3).

In one transition set all temporal links to identity before
site averaging. Then $\Delta=X-Y$ is the list of real
quaternion differences of transverse links. Define

$$
 H(X,Y)=|F(X)-R_x(X,Y)F(Y)R_y(X,Y)^{-1}|^2 .
$$

It is symmetric even with noncommuting factors. Extend the
formula to nearby ambient links by normalizing each to a unit
quaternion first. Let $g(X)$ be the real four-output
derivative in the first variable of the difference inside
the norm at $(X,X)$. For an ambient variation $\delta X$,

$$
 g(X)\delta X=\delta F(X)-
  \big(\mathbb E_a\delta P_{xa} P_{xa}^{-1}\big) F(X)
  +F(X)\big(\mathbb E_c\delta P_{yc} P_{yc}^{-1}\big).              \tag{4}
$$

Indeed the derivative of either mean at identity is imaginary,
so the radial projection in (2) leaves it unchanged.
The variation of $P_{xa}$ in $\delta F$ combines with the
second term to multiply the difference between the full
sample path and its mean. The variation of $P_{yc}$ gives the
same difference on the other side with the negative sign.

Let $p_e$ be the expected total number of occurrences of the
unoriented bond $e$ on the two endpoint paths and $q_e$ the
probability it occurs on the middle path. Their sums are at
most $Cd$, $p_e\le2$, and $q_e\le d^{-2}$. Indeed at a middle
step the two coordinates perpendicular to that step are
specified components of $a$ or $c$, independent and each
uniform on an interval of size $d$. The good-slice bound now
gives, with Hilbert–Schmidt norm on the real derivative blocks,

$$
 \|g_e(X)\|_{\rm HS}\le C(dh\,p_e+q_e),\qquad
 \sum_{e\ \mathrm{bonds}}\sup_{X\ \mathrm{good}}\|g_e(X)\|_{\rm HS}^2
       \le C(d^3h^2+d^{-1})\le C_b\beta^{-1/5}(1+\log\beta).          \tag{5}
$$

The suprema are taken separately. Discarding the endpoint
subtractions in (4) would destroy the gain.

## 3. A positive upper form for the squared change

Let $A_0$ be the pure transfer before projection, with spatial
square roots on both sides and all temporal links set to
identity. Let $P$ average all transverse site rotations.
Write $A=P A_0 P$, so $\operatorname{Tr}A^p=Z(p)$.
In a pointwise kernel product below perform the indicated
multiplication **before** applying $P$ on both sides.
The rotations reinsert integration over temporal links. More
precisely, the kernels multiplied into $A_0$ will be invariant
under simultaneous rotations of both slices. Thus the two
independent endpoint averages reduce to the single relative
rotation, Haar at every site, with the displayed quantities
computed in that transition's temporal gauge. For $H$ this
follows directly from (2) and the covariant endpoints of $F$.

Use the restriction $I$ that both slices are good and
$|\Delta_e|\le\beta^{-7/20}$ on the union of the paths in
§2. The latter condition is on the corresponding temporal
plaquettes when the rotations are restored. Use the symmetric
nonnegative kernel

$$
 K=P[I H A_0]P .
$$

We claim, with Schatten norm of order $n$,

$$
 \boxed{\|K\|_n\le C_b\,\beta^{-6/5}(1+\log\beta)\|A\|_n .}           \tag{6}
$$

On the allowed differences the two means in (2) have modulus
at least $1-Cd\beta^{-7/20}\ge1/2$ along the entire segment
between $X,Y$, normalizing the interpolated bonds. We use

$$
 |H(X,Y)-(g(X)\Delta)\cdot(g(Y)\Delta)|
 \le C d^3\sum_{e\ \mathrm{bonds}}(p_e+q_e)|\Delta_e|^4 .            \tag{7}
$$

To check the remainder put $M=(X+Y)/2$ and evaluate at
$M\pm t\Delta/2$ for $|t|\le1$. For each term in the averages,
the derivative of order $j$ along either segment, $1\le j\le4$,
is bounded by $C_j$ times the $j$th power of the sum of bond
differences in modulus on its paths. This follows by
differentiating the product, since the undifferentiated
normalized factors have norm one and single-bond normalizations
stay away from zero. By Hölder, the means of these powers
are bounded by $C_j W^{j/4}$ with
$W=d^3\sum_{e\ \mathrm{bonds}}(p_e+q_e)|\Delta_e|^4$.
These bounds persist under the two regular normalizations
of the means, conjugation, multiplication and addition.
For derivatives of $g(M\pm t\Delta/2)\Delta$ the bound is
$C_j W^{(j+1)/4}$ up to order two, counting the additional
directional derivative. The difference inside $H$
vanishes on the diagonal.
The first derivative of their difference along the symmetric
segment is $g(M)\Delta$ at zero by differentiation on the
diagonal. Hence $H$ is even with quadratic coefficient
$|g(M)\Delta|^2$ and fourth derivative bounded by $CW$.
The product in (7) is even with constant coefficient
$|g(M)\Delta|^2$ and second derivative bounded by $CW$.
Taylor expansion about zero evaluated at $t=1$ proves (7).

Put $g=0$ on bad slices for the remaining operator argument.
Write $D=P[((g(X)\Delta)\cdot(g(Y)\Delta))A_0]P$ and
$A_g=P[(\operatorname{Tr}g(X)g(Y)^T)A_0]P$.
For $p=n-2,n,n+2$ the [one-bond comparisons and cyclic
kernel bound in §4](fan_rectangles_dec12.md) give

$$
       \|K-D\|_p\le C d^4\beta^{-2}Z(p)^{1/p}.                        \tag{8}
$$

Indeed $|\Delta_e|^4$ costs $C\beta^{-2}$ by halving the
crossing Wilson coefficient on just that bond, with the full
collar in place. On good slices where the jump restriction
fails, the product in $D$ is bounded by $Cd^2$. A specified
failed bond costs $C\exp(-c\beta^{3/10})$ by the same comparison.
Only $C d^3$ bonds occur. Bad slices contribute zero to both
kernels. For $p=n\pm1$ interpolation gives (8) with a changed
constant. Use Cauchy–Schwarz in the singular-value list, then
(1) and log convexity of $Z$ to absorb the partition ratio
after taking the $p$th root.

As quadratic forms we have

$$
                 D\le\beta^{-1} A_g,\qquad
        \|A_g\|_p\le C_b\beta^{-1/5}(1+\log\beta)Z(p)^{1/p}
                      \quad(p=n\pm1).                               \tag{9}
$$

For the first inequality take the [Gaussian derivative
Gram block (8)](fan_rectangles_dec12.md) for each row of
$g$. The Gram kernel of the derivatives divided by $\beta$
has multiplier
$\beta^{-1} g_i(X)\cdot g_i(Y)
 -(g_i(X)\Delta)(g_i(Y)\Delta)$ for row $i$.
Only the Gaussian features are differentiated, so the good
indicator causes no boundary terms. Tensor with the unchanged
collar and apply the scalar spatial weights and projection.
For the second inequality, in each entrywise multiplier term
of $A_g$ insert the two averages over sites excluding $x,y$
and the endpoints of the marked bond. Indeed the derivative
in (4) transforms by the simultaneous rotations at the two
output sites and the two bond sites only. Ambient normalization
commutes with these rotations. Thus the multiplier applied
to a $P$-invariant vector is invariant at all other sites.
The [partial projection bound (7)](fan_rectangles_dec12.md)
costs $(C\beta)^{C/p}\le C$ in the Schatten norm. The ideal
property and (5) prove (9).

By eigenvalue min–max the positive spectral part of $K$ at
$p=n\pm1$ has norm bounded by the sum of the right sides of
(8) and $\beta^{-1}$ times (9). Since $p$ is odd and the
kernel is nonnegative, its cyclic trace $\operatorname{Tr}K^p$
is nonnegative. Thus the sum of negative eigenvalue moduli
to power $p$ is at most the corresponding positive sum.
Interpolate back to $n$ using (1). Since
$d^4\beta^{-2}\le\beta^{-6/5}$ this proves (6).

## 4. Accumulating the rotations over the long sides

One cannot replace the ordered product by a sum of the norms
of individual changes. We keep an extra unit quaternion $u$
with Haar probability. During a step its exact rule is

$$
 u'=R_x^{-1}uR_y,\qquad
 u\cdot F(X)-u'\cdot F(Y)
      =u\cdot(F(X)-R_x F(Y)R_y^{-1}).
$$

For a finite trace argument partition the unit sphere into
$m\le C\beta^{12}$ measurable cells of diameter at most
$\delta=\beta^{-3}$ by an ambient grid, ignoring Haar-null
cells. Use cell probabilities and a representative $u_i$
in each cell. Let $T_{ij}$ be the probability to land in
cell $j$ when starting uniformly in cell $i$ and applying
the exact rule. This matrix contracts the weighted $\ell^2$
norm by Jensen and Haar invariance. Reversing the transition
takes the weighted adjoint. For every positive entry the
representative error in one step is at most $2\delta$.

Here we must project the gauge variables **with their
endpoint rotations retained**. Define a matrix kernel $B_0$
on the product of slices and cells directly by integrating
$I T_{ij}$ against the original one-step pure kernel with
all temporal links integrated, using (2) in the actual
endpoint frames. In particular the cell labels are never
rotated by a separate projection. Its reverse is its adjoint.
The scalar absolute majorant in cell operator norm is $A$.
Put $f(X,i)=u_i\cdot F(X)$ and let $B_t$ multiply each entry
by $\exp(t[f(X,i)-f(Y,j)])$. Write $S$ for the linear
coefficient and $B_t=B_0+tS+E_t$. The linear coefficient
is skew-adjoint. Put
$k_\beta=\beta^{-6/5}(1+\log\beta)$ and
$M_n=m^{1/n}\|A\|_n$. For $|t|\le\beta^{2/25}$,

$$
 \|B_0\|_n\le M_n,\qquad
 \|S\|_n\le C_b\sqrt{k_\beta}\,M_n,\qquad
 \|E_t\|_n\le C_b t^2 k_\beta M_n .                                  \tag{10}
$$

For clarity, on a permitted step every representative
difference with positive transition entry is bounded in
modulus by $\sqrt H+2\delta$. Also $\sqrt H\le C d\beta^{-7/20}$
by telescoping each path and the Lipschitz normalization
near identity. Thus the exponent is bounded and the Taylor
remainder is at most $C t^2(H+\delta^2)$ in multiplier
modulus. Before temporal integration these scalar majorants
multiply the nonnegative transition matrix, so they also
bound the operator norms with that matrix removed.
After integration use the even cyclic formula for
$\operatorname{Tr}(B^*B)^{n/2}$ for each of the three
operators. The absolute cell trace is bounded by $m$ times
the product of the cell operator norms. For the remainder
the scalar kernel is bounded by $C t^2(K+\delta^2 A)$.
For the linear term use Cauchy–Schwarz on the cyclic scalar
integral, including temporal links, against the unmarked
one. Its two factors before the square roots are bounded
by $\operatorname{Tr} A^n$ and
$C^n\operatorname{Tr}(K+\delta^2 A)^n$ respectively,
using the squared jump bound. Now (6) proves (10).

We have self-adjointness of $B_0$ and require no positivity
of its spectrum. In $B_t^2$ the leading term $B_0^2$ is
positive and $B_0S+SB_0$ is skew-adjoint. Apply [the skew
perturbation inequality (3)](long_strip_dec12.md) at $n/2$
and Schatten Hölder to obtain

$$
 \begin{aligned}
 \|B_0^2+t(B_0S+SB_0)\|_{n/2}^2
    &\le M_n^4(1+C_b t^2 k_\beta),\\
 \|B_t^2\|_{n/2}
    &\le M_n^2\exp(C_b t^2 k_\beta).
 \end{aligned}                                                        \tag{11}
$$

In the second line every further term contains $E_t$ or
two $tS$ factors, and $|t|\sqrt{k_\beta}\le1$.
For one remaining odd step use $\|B_t\|_n\le C_b M_n$.

Start the cell chain with its stationary probabilities,
sample using the actual links on the marked interval,
and require $I$ on every step of that interval. Let $J$
project to cell constants. The exponential moment of the
telescoping difference of $f$ with these indicators included
is exactly

$$
 \frac{\operatorname{Tr}((A^{n-l}\otimes J)B_t^l)}{Z(n)}
 \le C_b\,m^{l/n}\exp(C_b l t^2 k_\beta)\le C'_b .                     \tag{12}
$$

The first inequality uses Hölder with exponents $n/(n-l)$,
$n/2$ per pair and $n$ for a possible last step.
For the last use $l/n\le1/(2\lceil1+\log\beta\rceil)$
and $103/100+4/25-6/5=-1/100$.
All kernels here are finite matrix kernels of bounded
functions at each fixed cutoff.

Condition now on the gauge field. Couple the initial cell
to a Haar quaternion. Along any chain of positive entries,
the final representative differs from the exact evolution
of this initial quaternion by at most $(2l+1)\delta$ by
isometry. If the norm of

$$
       F(X_0)-R_x[0,l]F(X_l)R_y[0,l]^{-1}
$$

exceeds $\beta^{-3/40}$, a fixed positive fraction of initial
quaternions have projection on this difference at least
$\beta^{-3/40}/2$. On every corresponding cell chain the
difference of $f$ exceeds $\beta^{-3/40}/3$ for large
$\beta$. Hence by (12) at $t=\beta^{2/25}$ the probability
of the displayed excess with all indicators is bounded by
$C_b\exp(-\beta^{1/200}/3)$. Failed transverse slice tests
and failed temporal plaquette tests together have probability
smaller than any prescribed inverse power by the strip
estimate with sufficiently large constants. The latter
tests have threshold $\beta^{-7/20}$ at length one.

## 5. Returning to actual transverse paths

The number of possible cubes, sites, lengths, axes and
choices of time origin is polynomial in $\beta$. Choose the
strip constants with the required extra power and take the
union bound. At both transverse ends replacing $F$ by the
straight path costs at most $C d h$ for distances at most $d$.
For any straight segment of length at most $r$, split it
into at most $1+r/d$ such pieces and use the identical cube
at each shared site on the two incident pieces. All interior
ordered products cancel exactly. The error is bounded by

$$
 C_b(1+r/d)(\beta^{-3/40}+d h)
 \le C'_b\beta^{-1/200}.
$$

This proves (3). The only transfer used here was that of the
pure gauge measure. In particular the argument imposes no
reflection hypothesis on an interacting overlap Pfaffian.

[Finite checks](check_overlap_transverse_transport_dec12.py)
test the path incidences, covariant endpoint cancellations,
jump expansion, cell adjoint, two-step skew term and powers.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
