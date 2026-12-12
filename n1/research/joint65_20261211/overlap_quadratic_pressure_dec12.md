# The first fermion pressure correction in the original gauge integral

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C14 and C18. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **27a1f7ceeaf530c5507ea4d5674a9faf37d64b9c**.
[Large frames](overlap_large_frames_dec12.md)
**5e004b513c8b770cb243f12080a55533bebfed5e** and
[infrared subtraction](overlap_low_pressure_dec12.md)
**78868f967934a0407dc517ed4331fd2424d14520**.

## 1. The normalized estimate

Use exactly the [thermal grid and measures in §1](overlap_large_frames_dec12.md).
Thus $Z_m=\int p_m\,d\mu_\beta$, $Z_{\rm g}=\int d\mu_\beta$,
$p_m=\operatorname{Pf}(C D_m)$ for the positive exponent,
$D_m=m+(1-m)D$ for the November half overlap, $p_{m,\mathrm f}$
at identity links, and $\mathbb P_{\rm g}=d\mu_\beta/Z_{\rm g}$.
Keep $A=\mathrm{chir}\,D_m$ and
$F(t)=\tfrac14\operatorname{Tr}\log(A^2+t^2)$ as in the
infrared subtraction.

To specify the coefficient, use the [open-chart linear
curl in the fundamental quaternion coordinates](creutz_response_dec12.md)
now on the full periodic torus. For each color independently
let $X$ be a centered real link Gaussian, with covariance
the inverse of the ordinary positive lattice Laplacian
on nonconstant site arrays for each link axis, independent
across axes and zero on constants. Its symbol on the
periodic momentum grid is
$1/\sum_{i\ \mathrm{axes}}|e^{ik_i}-1|^2$ at $k\ne0$.
This choice realizes exactly the reference curvature
covariance $P$: at a nonzero momentum the curl is exterior
multiplication by the forward difference vector, with
every nonzero singular value the length of that vector.
At zero both vanish. Exponentiate the imaginary quaternion
$-i\boldsymbol X_e\cdot\boldsymbol\sigma$ on each fundamental
link, with the original Pauli matrices. Write $F(t;\exp(zX))$
for evaluation at that field. The coefficient below uses
only the Taylor derivative at zero on this real ray. Take
$t=\beta^{-1/1000}$ and denote

$$
        a_N(m,t)=\frac1{2V}\mathbb E_X
             \left.\frac{d^2}{dz^2}F(t;\exp(zX))\right|_{z=0}.
$$

This is an explicit free Gaussian trace at finite $N$, with
no gauge fixing applied to the interacting integral. Uniformly
for $0\le m\le1$ and $\beta/\log N$ in the stated compact
positive interval, for $\epsilon=1/100000$,

$$
 \boxed{\begin{aligned}
 \left|\frac1V\log\frac{Z_m}{Z_{\rm g}\,p_{m,\mathrm f}}
               -\frac{a_N(m,t)}{\beta}\right|
          &\le C\beta^{-1-\epsilon},\\
 0\le\frac1V\log\frac{\int C_m(\beta^{-1})d\mu_\beta}{Z_m}
          &\le C\beta^{-1-\epsilon},\\
 \frac1V\log \mathbb E_{\rm g}
       \left(\frac{Z_{\rm g} C_m(\beta^{-1})}{Z_m}\right)^2
          &\le C\beta^{-1-\epsilon}.
 \end{aligned}}                                                       \tag{1}
$$

The second and third lines use the **same** original denominator
including at $m=0$. Their log cost is still extensive. In
particular no volume-independent terminal source bound follows.

## 2. Locality and the Taylor coefficient

Write $f_y(t;U)=\tfrac14\operatorname{tr}_y\log(A^2+t^2)$,
the trace on the full twelve-coordinate diagonal block.
Let $l=\lfloor\beta^{1/500}\rfloor$. Use the open cube with
maximum-coordinate radius $l$ around $y$, with the usual
centered representatives. Gauge rotate its links to the
increasing-axis tree rooted at $y$, extending the site
rotations arbitrarily elsewhere. Define a comparison field
by keeping all its internal links in this frame and setting
all other links to identity. The spin seam is fixed. We
use this comparison only when the internal links in the
frame have maximum chord $o(1)$. Then the comparison field
has the same Wilson gap bound up to a constant by free
perturbation. It is allowed to differ from the given input
at every exterior link.

We record two bounds used below. If admitted input and
comparison agree on the cube,

$$
 |f_y(t;U)-f_y(t;U_{\rm comp})|\le C t^{-C}e^{-c t l}.               \tag{2}
$$

For a real field $Y$ of link logarithms in the fundamental
quaternion coordinates, with maximum length $\|Y\|_\infty$,
the quadratic coefficient $[z^2]f_y(t;\exp(zY))$ has
absolute value at most $C t^{-2}\|Y\|_\infty^2$. When
$\|Y\|_\infty\le c t$, the remainder through this coefficient
at $z=1$ costs $C t^{-3}\|Y\|_\infty^3$. There is no linear
term. These estimates at zero hold for the full periodic
field or any restriction to a cube.

Here are proofs. For differences of $f_y$ integrate
$-\operatorname{Im}\operatorname{tr}_y(G-G')/2$ from
$t$ to infinity, with $G=(A-is)^{-1}$ and $G'$ at the
comparison. Use the exponential Wilson contour from
[the transported resolvent §3](transported_resolvent_dec12.md).
Conjugating $A$ by multiplication by
$\exp(\pm a d(\cdot,y))$ changes it by at most $Ca$
in operator norm by the summable exponential kernels.
Thus the two weighted resolvents have norms at most $2/s$
for $a=c\min(s,1)$. The difference of the two $A$ matrices
is a contour integral of two gapped Wilson resolvents with
a changed Wilson stencil between them. That stencil has
both endpoints at distance at least $l$ from $y$, and the
two contour resolvents admit both weights with bounded
norms. In $G-G'=G(A'-A)G'$ each endpoint therefore supplies
an exponential and the two $G$ norms cost $C/s^2$.
Integrating proves (2). The same argument at complex fields
within $c t$ in maximum log norm of the free field uses
the free gap and a Neumann series for the resolvents.
For complex continuation replace the imaginary part by
the difference at $is,-is$ divided by $2i$, using inverse
reverse hops. For the local function subtract the free
value before integration.

In this complex ball the contour change of $A$ from free
is at most $C\|Y\|_\infty$ at $z=1$, by the uniform stencil
bound. The integrated diagonal difference then costs at
most $C\|Y\|_\infty/t$. Cauchy on the ray at radius
$c t/\|Y\|_\infty$ gives the coefficient and remainder
bounds, reducing the admissible constant for the remainder.
At $Y=0$ the claims are immediate. The linear form is
invariant under simultaneous color rotations, so it
vanishes by averaging each link vector over these rotations.
This proves the asserted Taylor estimates.

## 3. From the original faces to a translation average

Use $X_f^{\rm face}=\beta E_f$ for the scaled face deficit
in [the pure tail (4)](overlap_physical_tails_dec12.md).
By that estimate, except on a set of pure probability at
most $e^{-c V\beta^{-99/100}}$,

$$
 \sum_{\substack{f\ \mathrm{faces}\\
                  X_f^{\rm face}\ge\beta^{1/20}}}
                         X_f^{\rm face}
             \le V\beta^{-99/100}.                                    \tag{3}
$$

A bad center has a face in its cube at or above this
threshold. The number of bad centers is at most
$C l^4 V\beta^{-99/100-1/20}$. Their total cost in
$F(t)-F_{\mathrm f}(t)$ is bounded by this number times
$C(1+\log\beta)$ by $A^2\le1$. This permits all singular
fields.

For each internal link in the increasing-axis tree frame,
commute the final added step through the later coordinate
runs. The link is an ordered product of $C l$ or fewer
face holonomies and inverses, with transports to $y$
within the cube of length at most $C l$ for each face.
Indeed every individual interchange of two unit steps
contributes the elementary loop conjugated by the path
from the root to that interchange. Prefixes can be taken
from the successively reordered original word, of length
at most $4l+1$. Each elementary face occurs at most a
fixed number of times in one link filling, since the
step crosses a monotone run once in each later axis.
These prescriptions are fixed by positions and directions.
One may use the same based face for all fillings by
choosing once and for all the increasing-axis path from
$y$ to its positive base vertex. We account for the
resulting rebasings below.

Let $x_y$ list all $\sqrt\beta\,\boldsymbol q_f$ in that
last prescription, and write $T_y x_y$ for the signed
sums in the link fillings, extended by zero outside
the internal links. For the linear curl, $T_y$ applied
to the curl gives exactly the tree-gauged links at first
order. For general arrays
$\|T_y x\|_\infty\le C\sqrt l\,\|x\|_2$ by the multiplicity
bound. On a good center every face chord is bounded by
$C\beta^{-19/40}$. Hence all internal chords in the tree
frame cost at most $C l\beta^{-19/40}$. The difference
between any two allowed transports of one face, evaluated
in that same frame, costs at most $C l^2\beta^{-19/40}$
in transport chord, including any small change of base
vertex. Conjugation changes its imaginary part by at most
this times $C\beta^{-19/40}$. Expanding the ordered product
and taking the principal logarithm costs an additional
$C l^2\beta^{-19/20}$ beyond its linear part. Consequently
the comparison logs $Y$ satisfy

$$
 \|Y\|_\infty\le C l\beta^{-19/40},\qquad
 \|Y-\beta^{-1/2}T_y x_y\|_\infty
                          \le C l^3\beta^{-19/20}.                    \tag{4}
$$

Put $Q_y(x)=[z^2] f_y(t;\exp(zT_y x))$. These are real
quadratic forms invariant under simultaneous color
rotation, of operator norm at most $C l t^{-2}$ by §2.
For maximum-log arguments the associated bilinear bound
is $C t^{-2}\|Y_1\|_\infty\|Y_2\|_\infty$ by polarization
after rescaling both arguments to unit size. Thus on a
good center

$$
 \left| f_y(t;U)-f_y(t;1)-\beta^{-1}Q_y(x_y)\right|
 \le C t^{-C}e^{-c t l}
       +C(t^{-3}l^3+t^{-2}l^4)\beta^{-57/40}.                         \tag{5}
$$

The quadratic replacement also has negligible total cost
on bad centers. Indeed $\|x_y\|^2\le2\sum_{f\ \mathrm{cube}}
X_f^{\rm face}$. Summing its above-threshold part over
these centers costs $C l^4 V\beta^{-99/100}$ by (3).
The remainder costs at most $C l^4\beta^{1/20}$ per
bad center. It follows that

$$
 \frac1\beta\sum_{y\ \mathrm{bad}}|Q_y(x_y)|
       \le C V\beta^{-1-99/100} l^9 t^{-2}.                           \tag{6}
$$

Apply [the quadratic estimate (2)](overlap_low_pressure_dec12.md)
to $Q_y$ with $M=C l^5 t^{-2}$. Thus the error replacing
the sum by its reference mean after division by $\beta$
costs at most $C(V/\beta) l^5 t^{-2}\sqrt\eta$ off a
set of pure probability at most $e^{-V\eta}$. Here
$5/500+2/1000<1/24$. Combining (3)–(6) with [infrared
subtraction (1)](overlap_low_pressure_dec12.md) gives,
for each $m$, off a set of pure probability at most
$e^{-c V\beta^{-99/100}}$,

$$
 \left|\log\frac{C_m(\beta^{-1})}{p_{m,\mathrm f}}
   -\frac1\beta\sum_{y\ \mathrm{sites}}\mathbb E Q_y(\xi_y)\right|
 \le C V\beta^{-1-\epsilon}.                                         \tag{7}
$$

Constants are uniform in $m$ and the exceptional set at
this step may depend on $m$.

## 4. Restoring the complete Gaussian trace

We verify that the sum in (7) is $V a_N(m,t)$ to
exponentially small error in $t l$, up to polynomial
prefactors. Fix one realization of the periodic Gaussian
$X$ of §1. On the ray $\exp(zX)$ rotate the internal links
to the tree frame based at $y$, choosing identity site
rotations outside the cube. Denote the full rotated field
by $U'(z)$ and its internal restriction with identity
elsewhere by $U''(z)$. Both have all link logarithms of
norm at most $C l |z|\|X\|_\infty$ for
$l |z|\|X\|_\infty$ sufficiently small, also over complex
$z$ by the length of the products and analytic inversion.
The original diagonal trace is invariant under the full
rotation for real $z$, hence also in the analytic disk.
Apply the complex version of (2) on the circle of radius
$c t/(l\|X\|_\infty)$ and Cauchy. The quadratic coefficients
for the original field and $U''$ differ by at most

$$
         C(l\|X\|_\infty/t)^2 t^{-C}e^{-c' t l}.
$$

The derivative of the internal tree logarithm at zero is
$T_y$ applied to the linear curl. The second derivative of
that logarithm multiplies the vanishing linear form in §2.
Thus the coefficient for $U''$ is precisely $Q_y$ of
the linear curl of $X$. The Gaussian site variance is
bounded by $C$ by the four-dimensional momentum count
and the inverse Laplacian symbol. A union bound on the
$12V$ real coordinates gives
$\mathbb E_X\|X\|_\infty^2\le C(1+\log V)\le C'\beta$.
The expected per-site error decays faster than every
inverse power of $\beta$ since $t l$ grows as a positive
power. This proves the replacement. In particular, by the
norm of $Q_y$ and the Gaussian covariance,
$|a_N(m,t)|\le C l^5 t^{-2}$. We sharpen this crude bound
before discarding exceptions below.

## 5. Original integration and singular fields

We need an upper control even on the exceptional set in
(7). For $k=1,2$ the [fieldwise estimate (2)](transported_resolvent_dec12.md)
and [pure estimate (3)](overlap_physical_tails_dec12.md) give

$$
 \log\mathbb E_{\rm g}
       \left(\frac{C_m(\beta^{-1})}{p_{m,\mathrm f}}\right)^{2k}
            \le C V(1+\log\beta)^2/\beta .
$$

Indeed the fieldwise log has energy term
$C(1+\log\beta)^2 E$. Apply the pure tilted bound on all
faces at coefficient $\beta/4$ by concavity at power
$4C(1+\log\beta)^2/\beta\le1$, including the fixed moment
multipliers in $C$. By Cauchy–Schwarz the exceptional
contribution to either moment $k$ costs at most
$e^{-c' V\beta^{-99/100}}$ in the displayed free units.

For comparison with a possibly negative center one needs
$a_N(m,t)/\beta=o(\beta^{-99/100})$. The crude norm estimate
at the end of §4 alone has exponent $-1+12/1000$.
Use instead (7) after its Gaussian replacement on the
intersection with $\beta E\le C V$, of pure probability
tending to one. The **two-sided** fieldwise estimate on
that intersection implies
$|a_N(m,t)|\le C(1+\log\beta)^2$ uniformly. Thus for
$k=1,2$,

$$
 \left|\log\mathbb E_{\rm g}
       \left(\frac{C_m(\beta^{-1})}{p_{m,\mathrm f}}\right)^k
             - k V a_N(m,t)/\beta\right|
                   \le C V\beta^{-1-\epsilon}.                       \tag{8}
$$

The lower estimates here use the good set of (7) itself.

Finally $p_m\le C_m(\beta^{-1})$ everywhere, including
on singular fields. Intersect the event of [large frames
(1)](overlap_large_frames_dec12.md) with the good set of
(7). Its pure probability remains at least half the lower
bound in that result since $51/50>99/100$. On it the
uncapping log costs at most $C V\beta^{-51/50}$. This
gives the reverse bound for the actual $\mathbb E_{\rm g}p_m$
and proves (1) by (8). The change of denominator has been
made after integration. No comparison $C_m/p_m$ over the
whole space or removal of singular gauge sectors is used.

[Finite checks](check_overlap_quadratic_pressure_dec12.py)
test the tree filling, free color Hessian, covariance and
all error powers.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
