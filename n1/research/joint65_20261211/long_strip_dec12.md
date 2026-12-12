# Long thin rectangles and the original massless overlap denominator

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana (pure gauge estimate).
C14 and C18. Input main **8d61c01d1bac23727a7857fc99d3d63d059ebe52**.
[Curvature estimate](transported_resolvent_dec12.md) **1d4d1518e31079a6ccea5000a506700caa95be12**.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026.

## 1. Estimates and hypotheses

For either pure gauge factor on an even periodic four-torus of side
$n\ge4$ write $\mathbb P_{\rm g}$ for its probability. We include the
[original overlap collar](../overlap_adjoint_20261205/gauge_weight.md)
on that route and use no collar for Wilson. For a fundamental
$1$ by $\ell$ rectangular holonomy $U_{1\times\ell}$, $1\le\ell<n$,
$\beta\ge1$ and $h>0$,

$$
 \boxed{\mathbb P_{\rm g}\{\|1-U_{1\times\ell}\|_{\rm op}\ge h\}
 \le C\beta^{18\ell/n}\exp[-c\beta h^2/\ell].}                        \tag{1}
$$

The factor in the [single-slab estimate (5)](../overlap_adjoint_20261205/original_plaquette_one_face_comparison.md)
was exponential in $\ell$. We use the long direction for transfer.

Now on the physical overlap torus $N=32\cdot3^j$, $V=N^4$,
$\beta/\log N$ in a compact positive interval, use periodic gauge
links, periodic spatial spin and antiperiodic temporal spin.
Write $Z_0$ for the original massless Majorana vacuum, $Z_{\rm g}$
for its pure gauge integral and $p(D(1))$ for the free thermal
Pfaffian. For the complete clipped product $C(u)$ of the preceding
proof, put $R(u)=\int C(u)\,d\mu_\beta/Z_0$ with the full gauge
weight $d\mu_\beta$. At zero mass we obtain

$$
 \boxed{\begin{aligned}
 \left|\log\frac{Z_0}{p(D(1))Z_{\rm g}}\right|
   &\le C V(1+\log\beta)^2\beta^{-2/3},\\
 0\le\log R(u)&\le C V\big[(1+\log\beta)^2\beta^{-2/3}+u^4\big],
                         \qquad 0<u\le1 .
 \end{aligned}}                                                       \tag{2}
$$

Here the logarithm power uses a choice of side length below.
The comparison keeps exact kernels throughout. In particular
the terminal top-source integral at fixed resolution satisfies
the same upper log bound without $V u^4$ up to a fixed additive
constant as proved in §5.

## 2. A trace estimate with a skew-adjoint perturbation

For a compact operator $B$ write $\|B\|_p$ for the Schatten
norm with exponent $p\ge2$, the $\ell^p$ norm of its singular
values. If $A\ge0$ and $S^*=-S$, then

$$
 \|A+S\|_p^2\le\|A\|_p^2+4\|S\|_p^2 .                              \tag{3}
$$

Indeed take left and right unit singular vectors $u_i,v_i$ for
each nonzero singular value $\sigma_i$, orthonormal in each list.
Put $w_i=(u_i+v_i)/2$, $z_i=(u_i-v_i)/2$. Then

$$
 \begin{aligned}
 \sigma_i
 &=\langle w_i,A w_i\rangle-\langle z_i,A z_i\rangle
     +2\operatorname{Re}\langle z_i,S w_i\rangle\\
 &\le\|w_i\|\|A w_i\|+2\|z_i\|\|S w_i\|,\\
 \sigma_i^2&\le\langle w_i,(A^2+4S^*S)w_i\rangle .
 \end{aligned}
$$

We used $\|w_i\|^2+\|z_i\|^2=1$. The map with columns $w_i$ is
the average of two isometries and has norm at most one.
For $B=A^2+4S^*S$ use Jensen for $t^{p/2}$ in the spectral
measure of $w_i$, supplying missing probability at zero.
Thus $\sum_{i\ \mathrm{singular\ directions}}\sigma_i^p
\le\operatorname{Tr}B^{p/2}$. The Schatten triangle inequality
at $p/2$ gives (3).

Use the [pure slice transfer](../overlap_adjoint_20261205/original_plaquette_one_face_comparison.md)
in the long direction of the rectangle. For $U\in SU(2)$ let
$\delta(U)=1-\operatorname{Tr}_{\mathbf2}U/2$. Remove only the
same constant per face from the numerator and denominator,
writing the weight as $e^{-\beta\delta(U)}w(U)/w(1)$,
where $w=1$ in the Wilson case. Let $e$ be the transverse bond
at the end of the rectangle. On the slice Hilbert space of
square-integrable functions of all transverse links, take the
product of the positive central crossing convolutions sandwiched
by the square roots of the transverse face densities. Average
over site gauge changes at all sites **except** the two endpoints
of $e$. Call this transfer $A$. These averages are commuting
orthogonal projections commuting with the unprojected transfer,
so $A$ is positive with a nonnegative kernel. Write $P$ for the
two remaining site averages together, commuting with $A$.
Then $\operatorname{Tr}P A^n=Z_{\rm g}(n)$, the pure partition
in the indicated constant convention. All kernels used here are
bounded on the compact space and the relevant powers are trace
class.

For the operator $\bar A$ with $\beta$ replaced by $\beta/2$
only in the crossing convolution at $e$, the
[character comparison (1), (4)](../overlap_adjoint_20261205/original_plaquette_one_face_comparison.md)
yields $0\le\bar A\le2^{3/2} A$ and thus
$\|\bar A\|_n\le2^{3/2}\|A\|_n$. The same argument applies with
constant collar. We also need

$$
 1\le\frac{\operatorname{Tr}A^n}{Z_{\rm g}(n)}\le C\beta^{18}.         \tag{4}
$$

For the upper bound, in one chosen gap replace the crossing
weights on the at most twelve transverse bonds meeting the two
endpoints by one. This increases the integral pointwise. The
remaining gap kernel is invariant under independent gauge
rotations at those two sites on either side, since its
transverse face multipliers are invariant. The omitted projection
$P$ can therefore be inserted in that gap and propagated to
all steps by commutation. On a single bond convolution by one
is the projection onto constants. The original convolution on
that subspace has eigenvalue at least $c\beta^{-3/2}$ by
integrating a sufficiently small ball of radius $c'/\sqrt\beta$
and using positivity of the collar near identity. All its other
eigenvalues are nonnegative. Thus the replaced operator is at most
$C\beta^{18}A$ in positive-operator order by tensoring and
sandwiching. Trace against $P A^{n-1}$ to get (4).

## 3. The rectangle tail

Take $f(X)$ to be any of the four real unit-quaternion coordinates
of the fundamental bond $X_e$ in the slice $X$. For real $t$
write $B_t$ for $A$ with kernel multiplied at $(X,Y)$ by
$\exp[t(f(X)-f(Y))]$. In the kernel of $A$ neither endpoint
of $e$ is averaged. The crossing weight there has argument
$Y_e X_e^{-1}$ up to inversion. Hence

$$
 |f(X)-f(Y)|\le\|1-Y_e X_e^{-1}\|_{\rm op}
              =\sqrt{2\delta(Y_e X_e^{-1})}.
$$

For $|t|\le\sqrt\beta$ write $B_t=A+S+R$ using the linear
term $S$ and the Taylor remainder $R$. The kernel of $S$ is
skew-adjoint, and pointwise

$$
 |S(X,Y)|\le C |t|\beta^{-1/2}\bar A(X,Y),\qquad
 |R(X,Y)|\le C t^2\beta^{-1}\bar A(X,Y).
$$

Indeed the other half of the bond exponent absorbs both a fixed
power of $\sqrt{\beta\delta}$ and $e^{\sqrt{2\beta\delta}}$.
Pointwise domination by a nonnegative kernel implies the same
bound on the Schatten $n$ norm for **even** $n$, by integrating
the absolute cyclic product for $\operatorname{Tr}(S^*S)^{n/2}$
and likewise for $R$. Apply (3) to $A+S$, then add $R$ by the
triangle inequality. For larger $|t|$ use directly
$|B_t(X,Y)|\le\exp(t^2/\beta)\bar A(X,Y)$ by completing the
square, absorbing $2^{3/2}$ into the exponential. In both cases

$$
 \|B_t\|_n\le\exp(Ct^2/\beta)\|A\|_n .                               \tag{5}
$$

Fix the two temporal lines at the endpoints of $e$ to identity
on the $\ell$ consecutive gaps of the rectangle. These open
chains are a forest, so successive site gauge changes have
unit Haar Jacobian. Integrating the other temporal variables
gives the kernels $A$ inside this interval and $PA$ outside.
The rectangle chord is now the norm of the difference of the
two transverse link quaternions at times zero and $\ell$.
The coordinates are read in this gauge. Their differences
telescope through the tilted kernels. For each coordinate,
Schatten Hölder and (4)–(5) give

$$
 \begin{aligned}
 \mathbb E_{\rm g} e^{t[f(X_0)-f(X_\ell)]}
 &=\frac{\operatorname{Tr}[(PA)^{n-\ell}B_t^\ell]}{Z_{\rm g}(n)}\\
 &\le\frac{\|PA\|_n^{n-\ell}\|B_t\|_n^\ell}{Z_{\rm g}(n)}
 \le(C\beta^{18})^{\ell/n}\exp(C\ell t^2/\beta).
 \end{aligned}
$$

Here the expectation of the coordinate expression is in the
specified forest gauge. A chord at least $h$ requires a signed
coordinate difference at least $h/2$. Optimize the exponential
Markov inequality at $t$ of size $\beta h/\ell$ and sum the eight
bounds. This proves (1). No fermion transfer has been used.

## 4. A radial estimate after removing three traces

Take the largest ternary side $L\le\beta^{2/3}/(1+\log\beta)$.
In a periodic pure box of side $2L$, use the sixteen reflected
increasing-coordinate trees on its subboxes of side $L$.
By the [tree path argument](../overlap_adjoint_20261205/square_root_terminal_pressure.md),
each internal link in its tree frame is a product of at most
three conjugated strips of width one and length at most $L$.
This follows by moving one appended step across each later
run. Use (1) with
$h=C_0\sqrt{L(1+\log\beta)/\beta}$.
Choosing $C_0$ sufficiently large makes the probability of
any failure among $O(L^4)$ strips at most $1/2$ eventually.
Consequently every one of the sixteen boxes simultaneously
has link logs of size at most $C\beta^{-1/6}$ with probability
at least $1/2$.

The [matching argument (2)–(3)](../overlap_adjoint_20261205/square_root_terminal_pressure.md)
now gives a set of relative pure weight at least
$\exp[-CV(1+\log\beta)/L]$ on the physical torus with that
same bound on **all** logarithms, in the box tree frames.
For precision, dropping crossing weights bounds the periodic
good integral by the sixteenth power of the good open integral.
The unrestricted periodic integral is at least the sixteenth
power of the unrestricted open one times
$\exp[-CL^3(1+\log\beta)]$. Indeed record the $O(L^3)$ boundary
tangents in bins of diameter $\beta^{-1}$ and take a common bin
of maximal mass. Reflect alternate boxes and integrate crossing
links in identity balls of that radius. Crossing faces are
within $C/\beta$ of identity and cost at most $C/\beta$ in
negative log weight per face. The bin and ball losses cost
$CL^3(1+\log\beta)$ per box. These two comparisons bound the
good open mass below. Choose a common bin again in the good
set, and join on the physical lattice where $N/L$ is even.
The unrestricted physical pure integral is at most the product
of the unrestricted open integrals. Internal tree gauge fixing
and the transformation of crossing links preserve product Haar.

For such an array $X$ of fundamental link logs, tree entries
zero, consider the [November half overlap, lines 52–64](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64)
on $\exp(zX_e)$ in every link. Denote its Hermitian form on the
real axis by $A(z)=\mathrm{chir}\,D(\exp(zX))$ and let
$A_{\mathrm f}=A(0)$. For complex $|z|\le4$ take inverse hops
on reversed links and continue the sign by the positive Wilson
Riesz projection as in the [quadratic comparison](../overlap_adjoint_20261205/quadratic_pfaffian_comparison.md).
For $d=C_1\beta^{-1/6}<1/2$ with $C_1$ fixed sufficiently large,

$$
 \sup_{|z|\le4}\|A(z)-A_{\mathrm f}\|\le d .
$$

Indeed the Wilson stencil changes by $O(\beta^{-1/6})$ in
operator norm, and the fixed free contour keeps its resolvents
bounded by the inverse perturbation series. The real rays stay
inside the collar eventually.

The radial loss needed here is a loss from *small singular
values*. To separate it from the first three traces, use a
fixed invertible Hermitian matrix $B$ obtained from
$A_{\mathrm f}$ by raising eigenvalue moduli below $d$ to $d$
with their signs retained. There are no zero eigenvalues on
the free antiperiodic grid. For $0\le s\le d$ put

$$
 Y_s(z)=(A(z)-is-B)B^{-1},\qquad
 f_s(z)=\det(1+Y_s(z))
     \exp\operatorname{Tr}[-Y_s(z)+Y_s(z)^2/2-Y_s(z)^3/3].
$$

The free count through height $h$ is at most $C V h^4$.
By dyadic summation from $d$ and the bounded free norm,

$$
 \|B^{-1}\|_4^4\le C V(1+\log(1/d)),\qquad
 \log|f_s(z)|\le C\|Y_s(z)\|_4^4
       \le C V d^4(1+\log(1/d))=H_* .                               \tag{6}
$$

For the determinant inequality apply
$\log|1+w|+\operatorname{Re}(-w+w^2/2-w^3/3)\le C|w|^4$
to each eigenvalue. Use the convergent series within radius
$1/2$ and the triangle bound outside. The sum of fourth powers
of the eigenvalue moduli is bounded by the fourth Schatten
power by triangularization and Jensen on the diagonal of
$Y_s^*Y_s$. At $z=0,s=0$ the only nonzero corrections have
eigenvalues $q/d-1$ for free singular values $q<d$.
Each subtracted trace costs $CVd^4$, and summing $\log(d/q)$
by the free count gives the same bound. Thus
$\log |f_0(0)|\ge-C V d^4$.

For real $z$ in $I=[1-\beta^{-2},1]$ let $\mathbb E_I$ be
uniform interval mean. Apply the [radial Jensen–Blaschke
argument (3)](../overlap_adjoint_20261205/massless_relative_pressure.md)
to $f_0/f_0(0)$. Explicitly choose a circle of radius between
two and three avoiding zeros. Jensen at radius four bounds the
number of interior zeros by $CH_*$ since each costs at least
$\log(4/3)$. Divide out their Blaschke factors for the chosen
circle. The zero-free log modulus is bounded above by $CH_*$
and is nonnegative at the center. Harnack applied to its
difference from this upper bound gives a lower bound $-CH_*$
on $I$. Each Blaschke factor contributes mean log at least
$-C-2\log\beta$ by integrating $\log|z-\operatorname{Re}z_0|$
for its zero $z_0$. Therefore

$$
 \mathbb E_I\log|f_0(z)|\ge-C H_*(1+\log\beta).
$$

Take $s=\beta^{-2}$. Since $\|Y_s\|,\|Y_0\|\le3$ and
$\|Y_s-Y_0\|\le s/d$, telescoping the three traces between
these two parameters costs at most $CVs/d$ in absolute value.
The common $\log|\det B|$ cancels. Using the upper bound for
$f_s$ and the mean lower bound for $f_0$ gives

$$
 \mathbb E_I\big[\log|\det(A(z)-is)|-\log|\det A(z)|\big]
 \le C H_*(1+\log\beta)+CVs/d .                                     \tag{7}
$$

The possible isolated real zeros have integrable logarithms.
The fourth power in (6) is essential at this choice of $L$.

## 5. Restoring the full original integral

Restrict the glued set also to $\beta E\le A_0 V$. For fixed
sufficiently large $A_0$ the [pure energy tail](retained_pressure_dec12.md)
removed is at most $e^{-V}$ in pure units, so at least half
the stated relative lower mass remains for large $N$.
Throughout $I$ the change in $E$ is at most $CV\beta^{-2}$
by bounded link logs. For the logarithm in (7),
$\log|\det(A(z)-is)|=2F(s)$ at that field.
Apply [the curvature estimate (1)](transported_resolvent_dec12.md)
to get

$$
 \tfrac12\log|\det(A(z)-is)|
 \ge \log p(D(1))-C V(1+\log\beta)^2/\beta .
$$

Here $F_{\mathrm f}(s)\ge\log p(D(1))$. On real rays the
orientation gives $p(D(\exp zX))=|\det A(z)|^{1/2}$ by
[the original measure](../overlap_adjoint_20261205/measure_and_chiral.md).
Jensen and (7) now give

$$
 \mathbb E_I p(D(\exp zX))
 \ge p(D(1))\exp[-C V(1+\log\beta)^2\beta^{-2/3}].                    \tag{8}
$$

For each fixed $z\in I$, dilate the off-tree and crossing
logs in their injective charts by $z$. The tree frames stay
fixed. The Haar densities have bounded logarithmic derivatives
there and the Jacobian has log modulus bounded by $CV/\beta^2$.
The Wilson log weight changes by at most $CV/\beta$ and the
collar log by $CV/\beta^2$ since all face arguments stay in
a fixed positive neighborhood of identity. Thus the integral
of the left side of (8) over the chosen set with its original
gauge weight is at most $e^{CV/\beta}Z_0$, by positivity and
enlarging each image to the entire field space. The log cost
of the chosen set is at most $CV(1+\log\beta)/L$, bounded by
$CV(1+\log\beta)^2\beta^{-2/3}$. This proves the lower bound
of (2) without an inverse on the kernel of $D$.

For the two upper bounds use [the fieldwise clipping estimate
(2)](transported_resolvent_dec12.md) at $\max(u,\beta^{-1})$,
with $u=\beta^{-1}$ sufficient for the vacuum. Outside the
energy shell take $A_0$ large enough to absorb the free
exponential volume cost as in §6 there. This proves (2).
At fixed terminal complex rank $r=12\cdot32^4$ and
$b=N/32$ the [exact top density](../overlap_adjoint_20261205/terminal_normalization_equivalence.md)
uses $c_b=(1-b^{-1})/2$, $t=(bc_b)^{-1}$ and the composed
coisometry $Q_b$. Its expansion is bounded by

$$
 0\le T_b=c_b^{r/2}\operatorname{Pf}(C[D+tQ_b^*Q_b])
 \le c_b^{r/2}(1+t/u)^{r/2} C(u).
$$

Indeed in a paired terminal basis choose any subset of the
$r/2$ inserted charge pairs. A choice of $k$ pairs costs
$t^k W_k$ with $W_k\le C(u)u^{-k}$ by the
[complete exterior bound](physical_1212/signed_radius.md).
Sum all choices, also at exact zero modes. Take $u=\beta^{-1}$
to obtain the claimed top estimate. For the
[previous bound](../overlap_adjoint_20261205/square_root_terminal_pressure.md)
the cost per site was $C_r(1+\log\beta)\beta^{-1/2}$.

Finally at zero mass, if $u\to0$ with
$\beta^{2/3}u^4/(1+\log\beta)^2\to\infty$, the proof of
[the clipping limit (14)](transported_resolvent_dec12.md)
now applies verbatim with the first line of (2) as lower
anchor. Thus

$$
 \lim\frac{\log R(u)}{Vu^4}=\frac3{4\pi^2}.
$$

The cost in (2) still grows with the fine volume. A bound on
the entire normalized terminal source independent of this
volume, under the same gauge law, remains open. The pure
transfer argument does not prove reflection positivity after
coupling the overlap fermion.

[Exact checks](check_long_strip_dec12.py) cover finite trace
inequalities, the gauge projection count, the three subtractions
and their scales. Uniformity uses the argument above.
