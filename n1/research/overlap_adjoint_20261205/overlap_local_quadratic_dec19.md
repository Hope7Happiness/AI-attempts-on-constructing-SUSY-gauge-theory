# Localization of the free second variation in the overlap pressure

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01, D02 and E11. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior repository inputs at
**fcf3f2d092f3446d3b4547941baa4109aa82f4bf**.

Use [corner frames §1](overlap_corner_frames_dec19.md) and
[vertical trace §1](overlap_vertical_trace_dec19.md) for the original
thermal half overlap. For the rest of this argument take
$$
 H=3^{\lfloor\log_3(\beta^{1/4}/\ell^{10})\rfloor},
 \qquad t=\ell^2/H,\qquad q=\ell^4/\sqrt\beta .
$$
Eventually $2H\mid N$, $\beta^{-1}\le t\le1$ and $q/t\to0$.
In an $H$-site cube let $\phi$ be the restriction to sites of
a fixed smooth nonnegative bump at coordinate scale $H$, bounded
by one, supported inside $(3/8,5/8)^4$ in scaled coordinates
and one on a smaller open cube. Extend it by zero periodically
on the $N$ grid. Define $W_\phi$ by the original diagonal blocks
$$
 f_y(t;U)=\tfrac14\operatorname{tr}_y\log(A^2+t^2),\qquad
 W_\phi(U)=\sum_{\substack{y\\\mathrm{sites}}}
                       \phi(y)(f_y(t;U)-f_y(t;1)).
$$
Here $A=\mathrm{chir}\,D_m$ and $0\le m\le1$. The trace at $y$
includes every spin and color. If $X$ is a real link array in
the original fundamental Lie coordinates $-{\rm i}\sigma_j$,
write $T^\phi$ for the symmetric matrix of the quadratic form
$$
          [z^2]W_\phi(\exp(zX))=\langle X,T^\phi X\rangle .
$$
The brackets are the real Euclidean inner product of link
coordinates, with each positive link counted once. In particular
$T^\phi$ includes the Taylor factor $1/2$. Write $T^1$ for the
same matrix with unit site weights everywhere.

## 1. Two bounds for a local reading

Let $E$ denote the sum of internal fundamental plaquette deficits
$1-\operatorname{tr}_{\bf 2}(U_f)/2$ in the cube. Uniformly on
the admitted gauge support,
$$
                |W_\phi|\le C\ell^2 E+C_L\beta^{-L} H^4             \tag{1}
$$
for each fixed $L>0$. If the internal links in some frame have
logarithms $X$ of maximum norm at most $C_0q$, extend $X$ by zero
off the internal links. Then
$$
 |W_\phi-\langle X,T^\phi X\rangle|
       \le C_{C_0}H^4 q^3+C_L\beta^{-L}H^4 .                         \tag{2}
$$
Both estimates concern the original field, including fields on
which the massless fine operator is singular.

For (1), reflect the links of the $H$-site cube in adjacent
cubes with identity connecting links as in
[reflected pressure §2](overlap_reflected_pressure_dec16.md).
The full energy is $(N/H)^4 E$. The same comparison of
diagonal blocks as there costs $C H^4 t^{-C}e^{-ctH}$ by
[locality (2)](../joint65_20261211/overlap_quadratic_pressure_dec12.md).
Use the indicator estimate of reflected pressure §2 on the
$(N/(2H))^4$ copies of each level set $\{\phi>s\}$,
$0<s<1$, in the same orientation. Their contributions are
identical since the spin seam moves by site signs. Integrate
over $s$. This gives $C\ell^2(E+(2H/N)^4)$ before the
locality cost. Both errors satisfy (1) because $tH=\ell^2$.

For (2), extend the gauge rotation arbitrarily beyond the cube.
Use the same locality bound to pass to $\exp X$. Along the real
path $\exp(zX)$, $0\le z\le1$, the Wilson contour gives
$\|\partial_z^j A\|\le C_j q^j$ for $1\le j\le3$, by the
product rule on the eight hops and the inverse derivative.
For $G_s=(A-\mathrm i s)^{-1}$, $s\ge t$, Neumann comparison
with the free inverse has factor at most two, since $q/t\to0$.

To estimate the third derivative repeat the array $X$ identically in each $H$-site cube with
zero logarithm on the crossing links. These links are used
only to calculate the Taylor bound. The repeated field is
within $Cq$ of identity everywhere and has the uniform contour
gap. The original local value and the new local value agree
up to $C_L H^4\beta^{-L}$ both at $z=1$ and in their
quadratic coefficients. For the latter, the complex disk
$|z|\le2$ is within $ct$ in log norm eventually. The complex
locality estimate in the cited proof followed by Cauchy gives
the same bound. For the repeated field the local reading is
$H^4/V$ times the trace with the repeated diagonal weight.
This follows from translation by whole cubes with the original
spin signs moved by conjugation.

For $t\le s\le1$, use the
[thermal count](../joint65_20261211/thermal_mass_response_dec12.md)
in dyadic bands and the same Neumann factor to get
$$
 V^{-1}\|G_{\pm s}\|_2^2\le C,\qquad
 V^{-1}\|G_{\pm s}\|_3^3\le C,\qquad
 V^{-1}\|G_{\pm s}\|_4^4\le C(1+|\log s|).
$$
The subscripts here are Schatten exponents. For $s\ge1$
use $\|G_{\pm s}\|\le1/s$. The difference of two local
logarithms is the integral from $t$ to infinity of minus half
the imaginary part of the weighted resolvent difference.
Differentiating three times gives ordered products with
$k+1$ resolvents and $k$ derivatives of $A$ whose orders add
to three, $1\le k\le3$. The weight costs at most one.
Schatten Hölder at $k+1$ and the factor $H^4/V$ give total
cost bounded by
$$
 C H^4 q^3\left(\int_0^1(1+|\log s|)\,ds+
                         \int_1^\infty s^{-2}\,ds\right).
$$
The linear variation vanishes because each color vector has
zero mean under simultaneous conjugation. Taylor's formula
proves (2). No loss $t^{-3}$ appears in the remainder.

## 2. Decay and two moments of the matrix

Let $e,f$ label a positive link and a color coordinate each.
Use distances between the initial sites, shifted by one in
power bounds. Write $T^y$ for the matrix of the single-site
weight at $y$. With $R=1+\operatorname{dist}(e,f)$, for
$j=0,1$ and every fixed integer $k\ge0$,
$$
 \sum_{\substack{y\\\mathrm{sites}}}
 (1+\operatorname{dist}(y,f))^j |T^y_{ef}|
                \le C_k R^{-6+j}(1+tR)^{-k}.                         \tag{3}
$$
One may also use any fixed power of the decay factor
$(1+t\,\operatorname{dist}(y,f))^{-1}$ inside the estimate
before summing.

To prove this use [free kernels (3)](../joint65_20261211/transported_resolvent_dec12.md)
and the Riesz derivatives of
[overlap pressure (2)–(3)](../joint65_20261211/overlap_pressure_integral_dec12.md).
We give estimates on the actual finite grids. On the
rectangle of [corner frames §4](overlap_corner_frames_dec19.md)
the free Wilson Riesz resolvent $R_\zeta$ has norm at most
two. Conjugation by the exponential of $c$ times distance
from any site changes the Wilson matrix by $C(e^c-1)$ in
operator norm by the eight hops. Take this below $1/4$.
The conjugated inverse has norm at most four and therefore
$\|R_\zeta(x,x')\|\le4e^{-c\operatorname{dist}(x,x')}$.
For the Wilson kernel derivatives $H_e,H_{ef}$ the first
has only the two endpoints of $e$ and the second vanishes
unless the links agree. Both have uniformly bounded norm.
The two Riesz integrands, besides the factor $1-m$, are
$$
 R_\zeta H_e R_\zeta,\qquad
 R_\zeta H_{ef}R_\zeta+
 R_\zeta H_e R_\zeta H_f R_\zeta+
 R_\zeta H_f R_\zeta H_e R_\zeta .
$$
Thus a first derivative of $A$ at $e$ has kernel bounded by
$C e^{-c(\operatorname{dist}(x,e)+\operatorname{dist}(e,x'))}$
between $x,x'$. A mixed derivative has the additional visit
to $f$ in either order, with exponential weight in the sum
of the three distances. This follows from the fixed contour,
two or three exponentially decaying resolvents and a stencil
derivative on the named link. The same-link second derivative
is included.

For the remaining free resolvents at $t\le s\le1$, the
thermal symbol at momentum $p$ has inverse norm at most
$C/(|p|+s)$ after the shift by $\pm{\rm i}s$ by the thermal
grid bound. All unshifted symbol derivatives are bounded
at each fixed order by the same fixed Wilson contour.
On a smooth dyadic momentum shell of radius $h$ down to $s$,
including one ball at that last scale, the order $j$ derivative
of the localized inverse costs $C_j h^{-1-j}$ by differentiating
the inverse. Use one smooth periodic outer piece. There are at
most $C V h^4$ samples per piece since $Ns\ge Nt\to\infty$,
including the final thermal ball. The $j$th forward difference
in momentum is bounded by $C_j N^{-j}h^{-1-j}$ and is supported
on at most $j+1$ translates of this support. Summing by parts
in a largest centered displacement coordinate supplies the
divisor $|1-e^{2\pi{\rm i}(x-x')_\mu/N}|^j\ge
(c\,\operatorname{dist}(x,x')/N)^j$. The shift by $\pi/N$
in spin time is unchanged under the grid translation. Together
with direct summation the cost of this shell at
$r=1+\operatorname{dist}(x,x')$ is $C_j h^3(1+hr)^{-j}$.
For $sr\le1$ sum $h^3$ through $1/r$ and
$h^{3-j}r^{-j}$ above it. For $sr>1$ the sum starts at $s$
and costs $C_j r^{-3}(sr)^{3-j}$. Thus for every fixed $k$
one has $C_k r^{-3}(1+sr)^{-k}$ by taking $j>3+k$.
Above $s=1$ the undivided momentum grid and the same difference
argument give $C_j s^{-1}r^{-j}$.

Twice differentiating the free resolvent under the logarithm
gives the two orders of three free resolvents with two first
derivatives and a term with two resolvents and one second
derivative. For the first two terms put
$r_e=1+\operatorname{dist}(y,e)$ and $r_f=1+\operatorname{dist}(y,f)$.
Up to constants the three factors cost
$$
 (r_e R r_f)^{-3}\big(1+s\max(r_e,R,r_f)\big)^{-k-2},
                     \qquad t\le s\le1 .
$$
All shifts next to the insertions are absorbed by their
exponentials, increasing the free decay power if necessary.
The second derivative term has $R^{-3}$ replaced by an
exponential and the same estimate after adjusting constants.
For $s>1$ use arbitrary spatial power and $s^{-2}$.
Integration gives a further factor at most
$C_k R^{-1}(1+tR)^{-k}$, retaining any prescribed decay in
$t r_f$ by starting with a larger exponent. Explicitly, for
$M=\max(r_e,R,r_f)$ and nonnegative integers $k,l$,
$$
 \int_t^1(1+s M)^{-k-l-2}\,ds
 \le \frac{(1+tM)^{-k-l-1}}{(k+l+1)M}
 \le R^{-1}(1+tR)^{-k}(1+t r_f)^{-l}.
$$
In the mixed derivative term $R\le r_e+r_f$ and
$e^{-cR}\le C_b R^{-b}$ at every fixed $b$, so the same
bound applies to its two resolvents. Finally
$$
 \sum_{\substack{y\\\mathrm{sites}}}r_e^{-3}r_f^{-3+j}
                         \le C R^{-2+j}.
$$
Within distance $R/3$ of either end sum the nearer power over
that ball. At comparable distances of size $R$ use its volume,
and beyond use dyadic shells of size $d$ with costs $C d^{-2+j}$.
This proves (3).

Write $d$ for the ordinary forward gradient and $B$ for the
linear curl on the periodic grid in the
[free link Gaussian](../joint65_20261211/overlap_quadratic_pressure_dec12.md).
They act separately in each color. Gauge covariance of each
diagonal trace and vanishing of its linear term give
$$
             T^\phi d=0,\qquad d^*T^\phi=0.
$$
Indeed a vertex rotation $\exp(zY)$ changes the vector of
first coefficients of the logarithms by $-dY$ without changing
the trace. Polarize the resulting equality of quadratic forms.

For fixed $f$, in each output direction and color, let $x_e$
be the initial site of $e$, and use centered integer lifts of
$x_e-x_f$ with any fixed tie rule. We claim
$$
 \begin{aligned}
 \left|\sum_{\substack{x_e\\\mathrm{sites}}}T^\phi_{ef}\right|
   &\le C_L N^{-L},\\
 \left|\sum_{\substack{x_e\\\mathrm{sites}}}(x_e-x_f)T^\phi_{ef}\right|
   &\le C\ell/H .
 \end{aligned}                                                       \tag{4}
$$
Here $L$ can be any fixed positive power. A unit constant link
component agrees with a gradient away from a transverse seam
at distance at least $N/3$ from $x_f$. Use the sawtooth
coordinate increasing by one except on that seam. The seam
difference costs $N$ per link and is controlled by (3), since
$t\ge N^{-1/2}$ eventually. This proves the first assertion for
any bounded site weight.

For the second assertion first take the unit weight. Translation
and simultaneous inversion of all four axes about $x_f$ preserve
the full logarithmic trace. Inversion conjugates spin by chirality,
and the time seam moves by site signs. A link in direction $\mu$
at $x$ goes at linear order to the negative of the link at
$2x_f-x-\hat\mu$, where $\hat\mu$ is the unit step.
Translate the resulting column back to $x_f$ if $f$ is in
direction $\nu$. The two minus signs cancel. Thus a displacement
$z$ pairs with $-z-\hat\mu+\hat\nu$. Ties and wrap corrections
in this pairing cost at most $C_L N^{-L}$ by (3). The first
moment is one half of $(\hat\nu-\hat\mu)$ times the zeroth
moment up to this error. Finally, by (3) with $j=1$,
$$
 |T^\phi_{ef}-\phi(x_f) T^1_{ef}|
        \le C_k H^{-1}R^{-5}(1+tR)^{-k}.
$$
For each shell of radius $R=2^j$ the first moment therefore
costs at most $C_k H^{-1}(1+tR)^{-k}$. Summing through $1/t$
costs $C(1+\log(1/t))/H$ and the remaining geometric tail
costs $C/H$. The earlier seam and tie terms have at most
$C N^4$ summands of modulus $C_k N^{1-6}(1+c tN)^{-k}$,
whose sum is at most $C_k N^{-1-k/2}$. Moving a thermal seam
amounts to multiplying every spin fiber between its two
positions by $-1$. The two signs at each diagonal trace
cancel before either link derivative. This proves (4).

## 3. Inverting the free curl energy

Let $\Delta$ be the scalar positive lattice Laplacian acting
componentwise, with $\Delta^{-1}$ zero on the constants.
The symbol on nonconstant components is the reciprocal of
$\lambda(p)=\sum_{\mu\ {\rm axes}}|e^{\mathrm i p_\mu}-1|^2$
for $\Delta^{-1}$, on the periodic **link** grid.
Write $L^\phi=\Delta^{-1}T^\phi$. For any fixed $C_0$ and
$1\le R\le C_0 H$, we have
$$
        |L^\phi_{ef}|\le C_{C_0}\ell R^{-4},\qquad
   |\nabla_e L^\phi_{ef}|\le C_{C_0}\ell R^{-5},                     \tag{5}
$$
where $\nabla_e$ is any unit spatial or temporal shift difference
of the output link at fixed direction and color.

For the scalar Green kernel the bounds on differences of orders
$j=0,1,2,3$ are $C(1+\operatorname{dist}(x,0))^{-2-j}$.
Indeed on a smooth momentum shell of radius $h\ge1/N$ the
reciprocal symbol times $j$ difference factors has derivatives
of order $l$ bounded by $C_l h^{-2+j-l}$. Remove zero by a
smooth cutoff equal to one on all nonzero momenta on the final
ball and vanishing near zero. At most $C Vh^4$ samples occur
on a shell or a fixed grid translate. Summation by parts in a
largest displacement coordinate, or direct summation at small
distance, costs $C_l h^{2+j}(1+h\operatorname{dist}(x,0))^{-l}$.
Summing the dyadic shells with $l>2+j$ proves the bounds.

Convolve the scalar kernel or its first difference, $j=0,1$,
against one column of $T^\phi$. For $R\ge8$ subtract from
that kernel its constant and linear terms in $z=x_{e'}-x_f$
at $z=0$, with $e'$ the summation link. Use forward differences
in $z$ in this linear term. By (4) the restored terms cost
$$
 C_L N^{-L}R^{-2-j}+C(\ell/H)R^{-3-j}.
$$
For $|z|_1\le R/3$ the remainder is at most
$C|z|_1^2 R^{-4-j}$ by telescoping the first differences along
an ordered path, including backward steps. Its convolution
costs $C\ell R^{-4-j}$ by (3). For $|z|_1>R/3$ the two
subtractions separately cost at most $C R^{-4-j}$ by the tails
of $(1+|z|_1)^{-6}$. On the part within $R/4$ of the output
site the kernel sum is at most $CR^{2-j}$ and the column entries
are at most $C R^{-6}$. On the rest use $C R^{-2-j}$ times
the tail $C R^{-2}$. Small $R$ follows by absolute summation.
This proves (5), which in particular gives absolute row sums
at most $C\ell^2$ when both links lie in the cube.

Take a second fixed smooth cutoff $\chi$ equal to one on the
scaled cube $[1/4,3/4]^4$, supported inside $(1/8,7/8)^4$
and valued in $[0,1]$. It acts by the same scalar on all
link components at one initial site. Put
$$
               Z=\chi L^\phi X
$$
for $X$ supported on the internal links, $\|X\|_\infty\le C_0q$.
This is a vector of Lie coordinates, prior to rotating back
to the original links. We claim
$$
 \begin{aligned}
 \|Z\|_\infty&\le C q\ell^2,\\
 |\langle B X,B Z\rangle-\langle X,T^\phi X\rangle|
        &\le C H^4 q^2\ell^2/H^2,\\
 |\operatorname{Tr}(\chi L^\phi)-
            a_N(m,t)\sum_{y\ {\rm sites}}\phi(y)|
        &\le C_L H^4\beta^{-L}.
 \end{aligned}                                                       \tag{6}
$$
Here $a_N(m,t)$ is exactly
[the thermal quadratic coefficient (4)](../joint65_20261211/overlap_pressure_integral_dec12.md).

For the middle line use the identity
$B^*B=\Delta-dd^*$, obtained by multiplying the curl symbols.
Thus $B^*B L^\phi=T^\phi$ up to the constant projection,
negligible by (4). Where $\chi\ne1$, the row of $T^\phi$ has
sum of absolute values at most $C_L\beta^{-L}$ by (3), since
its distance to the weight is at least $cH$ and $tH=\ell^2$.
Here and in the next estimate this stronger decay follows
from the exponential locality of the free resolvent at $s\ge t$.
In detail, conjugation by $\exp(ct\operatorname{dist}(\cdot,y))$
changes $A_{\mathrm f}$ by at most $t/2$ by its exponentially
summable kernel. The weighted resolvent norm is at most $2/s$.
In the two derivative formulas carry this weight out from
$y$ to the distant insertion, absorbing it in every intervening
contour kernel. Integration costs at most a fixed power of
$1/t$ times an exponential in that distance. Combining with
(3) by the geometric mean retains a summable power of $R$,
using any large $k$ at polynomial cost in $1/t$. This also
gives arbitrary decay in $\beta$ for a column far from $\phi$.

On the difference support of $\chi$ and its fixed-width
neighborhood, (5) gives
$$
                 |\nabla(L^\phi X)|\le C q\ell/H .
$$
Indeed the columns within $cH$ of such a site are far from
$\phi$ and cost arbitrarily little by the preceding bound
and bounded Green kernel. The others give at most
$C H^4\ell H^{-5}$ before multiplying by $\|X\|_\infty$.
In the commutator $[B^*B,\chi]L^\phi X$, the scalar second
difference costs $C H^{-2}\|L^\phi X\|_\infty$ locally, and
the products of first differences cost $C H^{-1}$ times the
last gradient bound. This follows by expanding each second
difference, including the mixed forward-backward differences
of $dd^*$, by the product rule. Summing against $X$ proves
the second line of (6).

Finally $\operatorname{Tr} L^\phi$ is the Gaussian mean of
$\langle X,T^\phi X\rangle$ at covariance $\Delta^{-1}$ on
the whole periodic array. By linearity in $\phi$ and translation
of the diagonal readings it equals
$a_N(m,t)\sum_{y\ {\rm sites}}\phi(y)$, with both Riesz
insertions and the same zero-mode deletion in that auxiliary
Gaussian. For the effect of $\chi$ in the trace, sum the
exponential bound for the distant column just proved over its
distance from the support. Explicitly, for each $y$ in the
support, summing the bound
$C t^{-C}e^{-ct\operatorname{dist}(x_f,y)}$ over
$\operatorname{dist}(x_f,y)\ge c'H$ costs at most
$C' t^{-C'}e^{-c''tH}$. The Green kernel is bounded and the
remaining insertion sum costs only a fixed power of $1/t$ by
the same resolvent estimates. This gives the last line of
(6) with no factor growing as $N^4$.

[Finite checks](check_overlap_local_quadratic_dec19.py) test the
curl, projection, trace, inverse and localization identities.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
