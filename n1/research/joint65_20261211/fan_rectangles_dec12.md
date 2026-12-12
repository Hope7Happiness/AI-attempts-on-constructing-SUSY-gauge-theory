# Wide rectangles in auxiliary pure gauge boxes

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
Pure gauge input for C14 and C18. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **596e349550ee9921d83db491597bdb181b0ce8cb**.
Use the original pure factors on both routes. Fermion transfer
positivity plays no role here.

## 1. The rectangular estimate

Use Haar probability on each fundamental $SU(2)$ link. As in
[the strip calculation](long_strip_dec12.md), cancel the same
constant per plaquette in numerator and denominator. The weight
for a face of holonomy $U$ is

$$
 e^{-\beta E(U)}w(U)/w(1),\qquad E(U)=1-\operatorname{tr}_{\mathbf2}U/2,
$$

with $w=1$ on Wilson and [the original smooth convolution
square](../overlap_adjoint_20261205/gauge_weight.md) on overlap.
These weights are nonnegative and at most one. Only the pure
gauge system is considered in this proof. Write $Z$ for its
partition with the displayed weights. All lengths count lattice
steps. Take $L$ between fixed positive multiples of
$\beta/(1+\log\beta)$, and $\beta$ sufficiently large. Put
$r=\lfloor\beta^{1/4}\rfloor$.

There is an even rectangular torus of first period $2L$ for
integer $L$, and other periods between $2L\lceil1+\log\beta\rceil$
and $4L\lceil1+\log\beta\rceil$, with the following property.
Along any of axes $2,3,4$ take length $1\le l\le L$ and in any
other axis width $1\le d\le r$. For the fundamental rectangle
$U_{d\times l}$, fixed $0<h<1$ and any fixed $b>0$,

$$
 \boxed{\displaystyle
 \mathbb P_{\rm g}\{\|1-U_{d\times l}\|_{\rm op}\ge h\}
 \le C_b\beta^{-b}+ C\exp(-c h^2\beta/L).}                           \tag{1}
$$

The Gaussian exponent here uses $L$ even when only a short
subinterval is marked. The constants $c,C>0$ can be chosen
independently of the fixed multiples defining the range of $L$.
The starting cutoff may depend on those multiples, $h,b$.
Crucially the exponent contains no factor $d$ in the denominator.
The choice of the three auxiliary periods is part of the result.

## 2. Selecting the periods

In a transfer direction write $F(n)=\log Z(n)$ at period $n$
with all other periods fixed, and let $V_s$ be the transverse
volume. The [positive scalar transfer](../overlap_adjoint_20261205/original_plaquette_one_face_comparison.md)
makes $F$ convex on integer periods by Cauchy–Schwarz on the
eigenvalue sum, and $F(n)/n$ nonincreasing by the power norms.
One also has for $n\ge4$

$$
                   F(2n)\ge2F(n)-C V_s(1+\log\beta).                \tag{2}
$$

Indeed open the torus between two slices, dropping the crossing
faces of weight at most one. In that open cylinder, record all
spatial links on both boundary slices in bins of diameter
$\beta^{-1}$, at most $C\beta^3$ choices per link. Take the
joint bin of largest mass. Use two independent copies restricted
to the bin and reflect the second in the open direction.
On closing both joins, integrate the new crossing links in unit
balls of radius $\beta^{-1}$ around identity. Each costs at most
$C(1+\log\beta)$ in negative log measure. The crossing plaquettes
have chord at most $C/\beta$ since the tangents are matched.
The collar is smooth positive there. This proves (2).

Take $B=2L\lceil1+\log\beta\rceil$. Choose the other three
periods independently and uniformly among even integers of
$[B,2B]$. Conditional on the two other choices in these three
axes, the sum of the nonnegative quantities

$$
                   F(n+2)+F(n-2)-2F(n)
$$

over the choices of $n$ is at most $C V_s(1+\log\beta)/B$.
Indeed it telescopes into the difference of two two-step
increments. The upper increment divided by two is at most
$F(B)/B$ by power norms. The lower one divided by two is at
least $(F(B)-F(B/2))/(B/2)$ by convexity. Apply (2) at $B/2$.
Since $V_s\le 2L(2B)^2$, the conditional mean of this sum's
summand divided by $n$ is bounded by a universal constant.
Markov's inequality and a union bound select a single torus
with, in every one of the three directions,

$$
               F(n+2)+F(n-2)-2F(n)\le C n .                         \tag{3}
$$

The transverse periods will be held fixed when using $n\pm2$.

We record also the corresponding open-box comparison. Let
$p_\infty$ be the infimum of the pure log partition per site
on periodic boxes of periods at least four, at the same
$\beta$. It is finite, with $-C(1+\log\beta)\le p_\infty\le0$
by small balls on all links. For an open rectangular box of $v$
sites, sides $l_i\ge4$, let $Z_{\rm op}$ integrate its internal
links and faces. Then

$$
 \log Z_{\rm op}\le
       v p_\infty+C v(1+\log\beta)
                         \sum_{i\ \mathrm{axes}}l_i^{-1}.             \tag{4}
$$

Indeed reflect $2^4$ independent open boxes in alternate
coordinates with a common maximal joint bin of boundary
tangents. The proof of (2), with four small crossing links at
each two-seam face, gives a lower bound for the periodic doubled
box. Divide by its volume. Now repeatedly double its four sides,
one at a time. Equation (2) bounds the decrease in pressure by
$C(1+\log\beta)$ divided by the side being doubled. Sum the
geometric series and use monotonicity in each side to reach the
infimum. This proves (4).

## 3. A spread of paths between fixed endpoints

Choose time in one of the three selected axes of period $n$,
with width in a transverse direction. On a transverse slice
join vertices at distance $d$ in the width direction.
For $0\le j\le d$ put $h_j=\min(j,d-j)$. For two independent
uniform numbers $a,b$ in $[0,1)$ prescribe the two other
transverse offsets at level $j$ to be
$(\lfloor a h_j\rfloor,\lfloor b h_j\rfloor)$.
Go forward one step in width at each level, then adjust the
two offsets in order, omitting zero steps. At decreasing height
use reversed order, so the transverse walk by itself retraces.
These paths have length at most $3d$. They do not wrap onto
themselves at the given periods.

For a slice $X$ of links, let $f(X)$ be one real quaternion
coordinate of the mean of the fundamental path products. The
mean is a finite combination since the offsets are piecewise
constant. Reversing an edge takes quaternion conjugation.
Extend to ambient real quaternion variables by this same
polynomial. Write $g_e(X)$ for its four-coordinate gradient
on transverse bond $e$, and $g$ for the concatenation.
If $\pi_e$ is the probability of using $e$, then on the product
of unit spheres

$$
 \|g_e(X)\|\le\pi_e,\qquad
                  \sum_{e\ \mathrm{bonds}}\pi_e^2\le C .              \tag{5}
$$

In fact at each level the initial position has maximal mass
at most $4/(1+h_j)^2$. The adjusting steps have only a bounded
number of possible predecessors at that level. The sum of
the probabilities per level is at most three. Sum the product
of these bounds over the levels, each height occurring at most
twice. The derivative bound uses multiplication by unit
quaternions on either side.

For $\Delta=X-Y$ and $u=f(X)-f(Y)$ we need two Taylor bounds.
Let $\mathbb E_\gamma$ denote the above finite path average.
Then

$$
 \begin{aligned}
 |u-g(X)\cdot\Delta|
   &\le C d\,\mathbb E_\gamma\sum_{e\in\gamma\ \mathrm{steps}}|\Delta_e|^2,\\
 \left|u^2-(g(X)\cdot\Delta)(g(Y)\cdot\Delta)\right|
   &\le C d^3\,\mathbb E_\gamma\sum_{e\in\gamma\ \mathrm{steps}}|\Delta_e|^4 .
 \end{aligned}                                                       \tag{6}
$$

Indeed on the straight line from $Y$ to $X$ each factor has
norm at most one. With $W_\gamma=\sum_{e\in\gamma\ \mathrm{steps}}
|\Delta_e|$, derivatives of order $j=1,2,3$ along this line are
bounded by $\mathbb E_\gamma W_\gamma^j$ by the product rule.
The mean of the endpoint first derivatives differs from $u$
by at most $C\mathbb E_\gamma W_\gamma^3$ by the trapezoid
remainder. Their difference is bounded by $\mathbb E_\gamma
W_\gamma^2$. Subtract the square of their mean and use Hölder
at power four. This proves the second bound, including the
cancellation of the cubic error.

## 4. Upper forms from the Gaussian crossing kernel

On the slice let $A_0$ be the product crossing convolution
sandwiched by the two square roots of spatial weights, before
Gauss projection. Let $P$ average the site rotations except
at the two endpoints of the paths, and $P_{\rm G}$ average
all sites. Write $A=P A_0 P$ and $A_{\rm g}=P_{\rm G}A_0P_{\rm G}$,
so $\operatorname{Tr}A_{\rm g}^n=Z(n)$. For any list of at
most four omitted sites the corresponding transfer $A_*$ obeys,
for integer $p\ge4$,

$$
       Z(p)\le\operatorname{Tr}A_*^p\le(C\beta)^{C} Z(p).             \tag{7}
$$

The proof of [the endpoint comparison (4)](long_strip_dec12.md)
applies unchanged. Dropping the crossing factors incident to
the omitted sites in one gap increases the integral, and permits
inserting all missing site averages there. Each dropped
convolution is replaced by the projection to constants, bounded
in form order by $C\beta^{3/2}$ times the original convolution
by its trivial coefficient. At most 24 such factors occur.
The lower inequality follows from projection and positivity.

If a function of $X,Y$ multiplies a kernel, the product in the
following displays means pointwise multiplication **before**
compression by $P$. Denote the Schatten $p$-norm by $\|\cdot\|_p$.
For a single transverse link $e$ and $j=2,4$,

$$
 |\Delta_e|^j A_0(X,Y)\le C_j\beta^{-j/2}\bar A_{0,e}(X,Y)
$$

where the bar halves only the Wilson coefficient on that link
in the crossing product. The [positive character comparison
(1), (4)](../overlap_adjoint_20261205/original_plaquette_one_face_comparison.md)
gives $0\le P\bar A_{0,e}P\le2^{3/2}A$. Pointwise domination
by its nonnegative kernel after averaging implies the same
Schatten bound at **even** powers by integrating the absolute
cyclic kernel product. This argument also holds for sums of
such majorants. In particular the compressed error from the
first line of (6) has norm at most $C d^2\|A\|_p/\beta$, and
that from the second has norm at most $C d^4\|A\|_p/\beta^2$,
for these even $p$.

For a multiplier $a$ on a slice write $M_a$ for multiplication.
Use the following kernels on the partially projected space,

$$
 \begin{aligned}
 H&=P[u^2 A_0]P,\\
 D&=P[(g(X)\cdot\Delta)(g(Y)\cdot\Delta)A_0]P,\\
 L_0&=P[(g(X)\cdot\Delta)A_0]P,\\
 A_{\nabla f}&=\sum_{\substack{e,j\\\mathrm{bonds,\ real\ coordinates}}}
                     P M_{g_{e,j}} A_0 M_{g_{e,j}} P .
 \end{aligned}
$$

The sum uses the real quaternion coordinates of the gradient. One has

$$
   \begin{pmatrix}
       A & -L_0^\dagger\\
       -L_0 & \beta^{-1} A_{\nabla f}-D
   \end{pmatrix}\ \ge0 .                                            \tag{8}
$$

To prove it, the crossing Wilson factor is
$\exp(-\beta|X-Y|^2/2)$ in the ambient real space. It is the
Gram kernel of the functions $\exp(i p\cdot X)$ under a centered
Gaussian of covariance $\beta 1$ for $p$. Pair this family with
its directional derivative in $g(X)$ divided by $\beta$.
The first derivative at $X$ is $-g(X)\cdot\Delta$ times the
kernel after division by $\beta$. The mixed derivative divided
by $\beta^2$ gives
$\beta^{-1}g(X)\cdot g(Y)-(g(X)\cdot\Delta)(g(Y)\cdot\Delta)$.
Only the exponential functions are differentiated. Tensor both
families with the same collar feature vectors, which exist by
the original positive-type convolution square, and multiply by
the same spatial square roots. Compress both blocks by $P$.
This proves (8), including the sign of $D$.

For $p=n-2,n-1,n,n+1,n+2$ we have

$$
                  \|A_{\nabla f}\|_p\le C Z(p)^{1/p}.                         \tag{9}
$$

Indeed $f$ is invariant under the rotations averaged by $P$.
Its extension is still invariant there since the internal
rotations cancel along every path for arbitrary quaternion
factors. Thus $M_{g_{e,j}} P$ is invariant away from the path
endpoints and the two endpoints of $e$. Insert precisely that
partial projection on both sides of $A_0$ in each summand.
Apply (7), the ideal property and (5), using
$(C\beta)^{C/p}\le C$. Omitting all site projections in this
argument would lose a volume factor.

## 5. Recovering the even Schatten power

We prove

$$
 \|H\|_n\le C\beta^{-1} Z(n)^{1/n},\qquad
 \|P[u A_0]P\|_n\le C\beta^{-1/2} Z(n)^{1/n}.                        \tag{10}
$$

The operator $H$ has a nonnegative symmetric kernel, but its
eigenvalues need not be nonnegative. From (6) and the even
power comparison,

$$
        \|H-D\|_p\le C\beta^{-1} Z(p)^{1/p},
                   \qquad p=n-2,n,n+2 ,
$$

using $d^4\le\beta$. For $p=n\pm1$ Schatten interpolation gives
the same bound. Indeed for any compact $Y$ the sum of singular
powers at an intermediate integer is at most the geometric mean
of its two neighbors by Cauchy–Schwarz. The error in replacing
this mean of the two partition functions by $Z(p)$ has logarithm
at most $C n$ by convexity and (3), absorbed after the $p$th
root.

In form order $H\le\beta^{-1}A_{\nabla f}+(H-D)$ by (8). Positive
eigenvalue min–max bounds the norm of the positive spectral
part at $p=n\pm1$ by $C\beta^{-1}Z(p)^{1/p}$ by (9).
Because these $p$ are **odd** and the kernel is nonnegative,
$\operatorname{Tr}H^p\ge0$ by its cyclic integral. Thus the
sum of $p$th powers of the negative eigenvalue moduli is at
most that for the positive ones. Interpolate the two resulting
bounds for $\|H\|_p$ to $p=n$, again using (3). This proves
the first inequality in (10).

The lower diagonal of (8) now has $n$-norm bounded by
$C\beta^{-1} Z(n)^{1/n}$. A positive block matrix is a Gram
matrix of two operators, obtained from the two columns of its
positive square root. Applying Schatten Hölder with exponents
$2n,2n$ to the cross product gives
$\|L_0\|_n^2\le\|A\|_n\|\beta^{-1}A_{\nabla f}-D\|_n$. Use (6) and
$d^2\le\sqrt\beta$ for the error in replacing $L_0$ by
$P[u A_0]P$. This proves (10).


## 6. The wide rectangle

For real $|t|\le C_0(1+\log\beta)$ set
$B_t=P[e^{tu}A_0]P$. We show

$$
                     \|B_t\|_n\le e^{Ct^2/\beta}\|A\|_n .             \tag{11}
$$

The linear term $tP[u A_0]P$ is skew-adjoint. Estimate its sum
with $A$ by [the skew perturbation inequality (3)](long_strip_dec12.md)
and (10). For the remainder split into $|tu|\le1$ and its
complement. The first part is dominated in kernel modulus by
$C t^2 H$ after compression. On the complement some link in
the union of the paths has $|\Delta_e|\ge1/(3d|t|)$ by
telescoping, with the case $t=0$ empty. Since $|f|\le1$, after
dividing the Taylor remainder by $t^2$ its kernel modulus is
at most

$$
       C\exp\left(2|t|-\frac{\beta}{36 d^2 t^2}\right)
            \sum_{e\ \mathrm{path\ union}}(P\bar A_{0,e}P)(X,Y).
$$

There are at most $C d^3$ links. The negative exponent dominates
any fixed multiple of $1+\log\beta$ for every fixed $C_0$.
The even-power comparison and (10) therefore give remainder
norm at most $C t^2\|A\|_n/\beta$. This proves (11) with an
absolute constant after increasing the starting cutoff for $C_0$.

Set the two temporal lines through the endpoints to identity
on the $l$ consecutive transitions. These are two open chains
and Haar gauge fixing of this forest preserves the integral.
The other site rotations are still averaged. Since $f$ commutes
as a multiplier with $P$, the exponential factors telescope,
giving as in [the strip proof, §3](long_strip_dec12.md)

$$
 \mathbb E_{\rm g}\exp[t(f(X_0)-f(X_l))]
 =\frac{\operatorname{Tr} A_{\rm g}^{n-l} B_t^l}{Z(n)}
 \le (C\beta)^{C l/n}\exp(C l t^2/\beta).
$$

The first factor is bounded because $l\le L$ and
$n\ge2L\lceil1+\log\beta\rceil$. For a difference with either
sign of size at least $h/4$ use $|t|=c_1 h\beta/L$ with a
sufficiently small absolute $c_1$. This fits the range of
(11) for an appropriate fixed $C_0$, and gives probability
at most $C\exp(-c h^2\beta/L)$.

It remains to return to the actual straight paths.
Move each transverse step of an averaged path to the far end
through the later width steps, starting with the last transverse
step. This uses at most $2d$ rectangles of width one and
length at most $d$. The transverse walk at the end cancels by
its reverse ordering. The same procedure works in the other
endpoint slice. There are only polynomially many relevant thin
rectangles, even on taking every translate. For length at most
$r$ their chords are all at most
$C_b\sqrt{r(1+\log\beta)/\beta}$ outside an event of pure
probability at most $C_b\beta^{-b}$, by
[the strip bound (1)](long_strip_dec12.md). That bound holds
on these rectangular tori as well. Its time period is the
period of the long direction, every such period is even and
at least $2L$, and the two-site proof (7) has no transverse
size dependence. Endpoint gauge choices conjugate loops without
changing the chord.

Thus the difference between each true path and its mean in
quaternion norm is at most
$C_b r\sqrt{r(1+\log\beta)/\beta}$ there, tending to zero.
The rectangle chord is the distance between the two straight
unit quaternions in the stated forest gauge. For large enough
$\beta$ a chord at least $h$ entails that a signed coordinate
difference of the averaged paths is at least $h/4$.
Sum the eight possibilities. This proves (1).

The original pure laws, the two collars and Wilson coefficients
are unchanged throughout. The selection (3) concerns auxiliary
periods. It places no assumption on a physical fermion
partition at those periods. [Finite tests](check_fan_rectangles_dec12.py)
exercise the pressure selection, paths, mixed derivative block
and odd-to-even norm argument.
