# The complete hard gauge fiber at each fixed ternary depth

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C15 with C14 and C18 interfaces. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **de23034a2fc588a3162b9f4f00da24f0eed106bc**.

## 1. Domain and exact disintegration

Write $b=3^j$, with $j\ge1$ **fixed**. Take fine periods divisible by
$b$, terminal periods at least ten and even terminal time. Gauge links
are periodic, the spin field is periodic in space and antiperiodic in
time. Use [Wilson §§1–5](wilson/inputs/04_exact_blocking.md) and
[overlap §§1–3](../overlap_adjoint_20261205/uv20_exact_blocking.md).
The terminal gauge field $B$ is the ordered hard product. Both laws
use the Wilson action $S_B$ on its fiber, the sum of
$E(P)=2(2-\operatorname{Tr}P)=2\|P-1\|_{\rm op}^2$ over original
fundamental plaquettes $P$. Its exponential is $e^{-S_B/g^2}$.
Overlap also has the unchanged smooth factor $w$ and
$e^\beta$ per plaquette, $\beta=4/g^2$. No collar is inserted on
Wilson. We seek positivity for arbitrary simultaneous collections
of the scalar factors entering the compact integration, not convexity
of the action everywhere.

Solve the last fine link of every length-$b$ edge by Haar invariance.
Use the increasing-coordinate tree inside each $b$-cell as a **gauge
coordinate change**. Its first $b-1$ axis links from the root in each
direction are tree links. The tree coordinates become independent
root-fixed frame rotations, by successive Haar translations from root
to leaves. Each solved last link is now $B$ and every tree link is
identity. The other links, conditional on those frames, are translates
of independent Haar links. With $V_b$ terminal sites there are per cell

$$
 4b^4\ \text{positive fine links},\qquad
 b^4-1\ \text{frames},\qquad 3(b^4-1)\ \text{free links}.
$$

Keep all frames in noninvariant source rows. The spin transformation by
the real orthogonal adjoint rotations has determinant one. The original
fermion row $Q_b$ still uses its **nested** ternary paths. At $b=9$,
for example, there are $19680$ free links and $6560$ frames, and the
nested paths need not be tree paths in these coordinates.
This is the same conditional integral as repeated Haar disintegration,
by the ordering of the products and Fubini. The reference $U^0$ is
identity internally and $B$ on each crossing. Its plaquette is identity
or the actual corresponding terminal plaquette. Allow arbitrary
holonomy.

For each free edge write $U_e=\exp(v_e^iT_i)U_e^0$, where $T_i$ are
the original $-i\sigma_i/2$ with $\sigma_i$ the Pauli matrices.
The Euclidean length of the three real coordinates is $r$. Use a
smooth nonnegative function $\sigma(r)$ equal to one for $r\le\pi$,
zero for $r\ge3\pi$, with $\sigma(r)+\sigma(4\pi-r)=1$ on $[0,4\pi]$.
For example take the normalized integral from $(r-\pi)/(2\pi)$
to $1$ of the symmetric bump $h(t)h(1-t)$, extended by constants,
where $h(t)=e^{-1/t}$ on $t>0$ and zero otherwise. The density in
$d^3v$ is

$$
                 J(v)=\sigma(r)\frac{\sin^2(r/2)}{4\pi^2r^2},
                    \qquad J(0)=\frac1{16\pi^2}.                   \tag{1}
$$

Indeed the unit three-sphere has radial angle $r/2$, angular area
$4\pi$ and total volume $2\pi^2$. At a generic group element the
preimages through radius $4\pi$ have opposite axes and radii $r$
and $4\pi-r$. Their Jacobian-weighted multiplicities sum to one.
The poles have Haar measure zero. Thus (1) is an exact smooth
representation of the original Haar integral even at large $b$,
where the single small logarithm chart need not cover the fiber.
No discontinuous choice of logarithm has to be differentiated.

## 2. Local filling against a small comparison field

Let $w_e$ in this section denote comparison **coordinates**, with
$|w_e|\le\pi/16$, and let $u_e=v_e-w_e$. Take $|v_e|\le7\pi/2$.
In these two different balls one has

$$
                |u_e|\le32\|U_e(v)-U_e(w)\|_{\rm op}.               \tag{2}
$$

For $|v_e|=r\le\pi$ and $|w_e|=t$, the squared chord is
$4\sin^2((r-t)/4)+2\sin(r/2)\sin(t/2)(1-\cos\omega)$, with
$\omega$ the angle of the axes. This is at least $|u_e|^2/\pi^2$
by concavity of sine on the first quadrant. For $r\ge\pi$ the chord
is at least $2\sin(\pi/8)-\pi/32>1/2$, while $|u_e|<4\pi$.
In the other direction the exponential integral always gives the
bound $|u_e|/2$ for the chord. The smallness of the **comparison**
coordinates in (2) is essential.

Append a free hop in direction $\mu$ to the root path with local
site coordinates $r_\nu\in\{0,\ldots,b-1\}$. Commute the hop past
the higher-coordinate suffix. For a crossing also commute the entire
$b$-run past the lower-coordinate prefix. Each swap replaces a
two-edge word by the other order, with a conjugated elementary
face on the left. The final path is the terminal tree path, preceded
at a crossing by the coarse edge. Thus $U_e(v)(U_e^0)^{-1}$ is a
product over a list $A_e$ of at most $n=3b(b-1)$ faces. In fact the
swap count is

$$
 \sum_{\substack{\nu>\mu\\\mathrm{axes}}}r_\nu
   +{\bf1}_{\rm crossing}\ b
                 \sum_{\substack{\nu<\mu\\\mathrm{axes}}}r_\nu .
$$

The conjugator for occurrence $p$ is the prefix at that swap,
denoted $A_{ep}$, of length at most $8b$ since the whole word has
length at most $4(b-1)+1$. Use lifted paths, reducing periodically
after multiplication. The word lies in the same two neighboring
cells and repeated occurrences are counted throughout.

Put $\theta_p=\|P_p(w)-1\|_{\rm op}$ and
$G_p=2\|P_p(v)-P_p(w)\|_{\rm op}^2$. Inverting a face preserves
both chord norms. For unitary conjugators $A,A'$ the error from
changing the conjugator on $P_p(w)$ is at most
$2\theta_p\|A-A'\|$, by conjugating $P_p(w)-1$.
For the two prefixes use $\|A-A'\|\le\frac12\sum_{f\in A_{ep}}|u_f|$,
with fixed links contributing zero. Telescoping the whole product,
then squaring by Cauchy–Schwarz twice in (2), gives

$$
 |u_e|^2\le C_f\sum_{\substack{p\in A_e\\\mathrm{occurrences}}}
 \left(G_p+\theta_p^2
        \sum_{\substack{f\in A_{ep}\\\mathrm{free\ hops}}}|u_f|^2\right),
 \qquad C_f=2\cdot32^2 n\cdot8b .                                  \tag{3}
$$

This extends [the intrinsic fill, §§1–2](../overlap_adjoint_20261205/continuation40/uv/intrinsic_hard_fiber_geometry.md)
and [the width-nine comparison, §5](overlap/inherited_classical_reference.md)
to unrestricted Wilson histories and removes the factor-nine chart
restriction. All constants below can depend on $b$.

## 3. Stationary point as actual functions of finite sets

For small enough terminal plaquette chord $\theta$, the comparison
$w=0$ has $\theta_p\le\theta$. A bound for both the maximum multiplicity
of a face in the lists and of a free link in all prefixes is
$D=9\cdot3(b^4-1)n\cdot8b$, since the root cell is the cell of the
occurrence or one of its neighbors. Differentiate (3) on the ray
$v=tz$ at zero by dividing by $t^2$ and taking the limit. For
$C_f D\theta^2\le1/2$ this gives

$$
 \|z\|_2^2\le4 C_fD
       \sum_{\substack{p\\\mathrm{fine\ faces}}}
                    \|P'_p(0)z\|_{\rm op}^2.
$$

The positive part of $D_v^2 S_B(0)$ is four times the sum on the
right without its prefactor. Indeed for any comparison $w$ the exact
local energy difference is

$$
 G_p-2\operatorname{Tr}
     [(P_p(w+u)P_p(w)^{-1}-1)(P_p(w)-1)].                            \tag{4}
$$

The second term has Hessian bounded in form by
$4\theta_p\sum_{f\in p}|z_f|^2$, since the second derivative of
the word costs at most $(\sum_{f\in p}|z_f|/2)^2$. Count the
six faces per link. Require $24\theta\le1/(2C_fD)$.
Then $H_B=D_v^2S_B(0)\ge1/(2C_fD)$, and $H_B$ has a fixed finite
upper bound and range. The force $f_B=D_vS_B(0)$ has each link
block bounded by $12\theta$.

Use the [compact atom and inverse estimates, §§1,4](product_wick_dec12.md)
at any prescribed real mark order $k$. Here and below a global
extension agrees on the indicated small-curvature domain only.
One may decrease the domain with a strict margin. Choose an initial
small cap for $H_B$ as just above. Its entries are exact local words
on all compact tuples. Thus the compact inverse construction gives
an inverse extension with a fixed positive exponent and finite
weighted row bound $K$, also for real jets after reducing the mark
radius. Next take a smaller cap $\theta$. Multiply each local
force block by a smooth cutoff equal to one at norm up to
$12\theta$ and zero from $24\theta$ on, using its squared norm.
Its anchored cost is at most $C\theta$ in the same global compact
norm, shrinking the positive mark radius after fixing $\theta$.
For each link anchor sum the costs of all terms in its three
coordinates, including that anchor in the assigned supports. Use
the maximum over links. Enlarge $K$ for this induced matrix norm.
This dominates the maximum Euclidean link-block norm used for the
chart and the $T_J^{-1}$ estimate below. No cutoff is applied
to the physical integral.

The nonlinear force $N_B(v)=D_vS_B(v)-f_B-H_Bv$ uses the original
uncut local coefficients of orders at least two. In anchored
arrays on a ball of radius $r_0>0$,

$$
 \|N_B(v)\|\le C_0\|v\|^2,\qquad
 \|N_B(v)-N_B(y)\|\le C_0(\|v\|+\|y\|)\|v-y\|.
$$

Indeed the finitely many local variables in the exponential words
have an absolutely convergent Taylor series on a larger fixed ball,
including the finitely many link jets. Every input support touches
the local word. For the difference telescope one argument, paying
the degree by the reserve of that larger ball. Choose
$2KC\theta\le\min(r_0,\pi/16)$ and
$4K^2C_0 C\theta\le1/2$. The map
$-H_B^{-1}(f_B+N_B(v))$, with the indicated extensions in the inverse
and force, preserves this ball of radius $2KC\theta$ and is a contraction
in the complete absolute array norm. As in the
[stationary construction, §2](second_connected_and_local_dependencies.md),
its limit $v^*$ solves the physical stationarity equation on the cap.
The contraction works on **all compact tuples** for the extensions.
At fixed torus size the series and its derivatives converge uniformly,
so they are actual jets of the limit. All arrays may be taken real
on real links. The stationary plaquettes on the cap have chord
at most $\theta+4KC\theta$ by the exponential bound.

An anchored sum at exponent $a$ controls the sum with a root anywhere
at $a/2$. For an anchor $x$ and root $y$ the cost loses at least
$e^{-a\,{\rm dist}(x,y)/2}$ by connectivity, summable over $x$
with the fixed multiplicity per cell. This also proves the bound
for nonsymmetric endpoint or seam placements.

## 4. A positive decomposition on every extended tuple

Use (3) with $w=v^*$ and set $\theta_p=\|P_p(v^*)-1\|_{\rm op}$.
Fix a small $\tau>0$ and reduce the physical cap until
$\theta_p\le\tau/2$. Let $\ell(t)$ equal $t$ times a smooth cutoff
increasing from zero at $t\le\tau^2/2$ to one at $t\ge\tau^2$.
Thus $t\le\tau^2+\ell(t)$ for $t\ge0$. Below $\theta_p^2$ is smooth
because it equals $2-\operatorname{Tr}P_p(v^*)$. Put
$\alpha=1/(2D)$ and $h=\alpha/C_f$. Let $d_p$ count the total
occurrences of $p$ in the lists and $d'_f$ the total occurrences
of $f$ in the prefixes. On the chart take

$$
\begin{aligned}
 R_e(u)&=\alpha\sum_{\substack{p\in A_e\\\mathrm{occurrences}}}G_p
      -h|u_e|^2+
 \alpha\sum_{\substack{p\in A_e\\\mathrm{occurrences}}}
       [\tau^2+\ell(\theta_p^2)]
         \sum_{\substack{f\in A_{ep}\\\mathrm{free\ hops}}}|u_f|^2,\\
 R_p(u)&=(1-\alpha d_p)G_p,\qquad
 c_f=h-\alpha\tau^2 d'_f .
\end{aligned}                                                        \tag{5}
$$

Then $R_e,R_p\ge0$ on every tuple by (3), and $c_f\ge h/2$ for
$C_fD\tau^2\le1/2$. Extend the two $R$ families by smoothly clipping
each argument $u$ identically up to radius $3\pi+\pi/16$ and to
radius at most $27\pi/8$ beyond it. For example multiply by a
decreasing cutoff to zero by the latter radius. Hence $|v^*+u|$
for their clipped arguments is strictly below $7\pi/2$.
The onsite term $c_f|u_f|^2$ is always **unclipped**.

Let $H_p(u)$ be the second term of (4) minus its linear part,
using the same clipped tuple in both, multiplied by a smooth cutoff
of $\theta_p^2$ equal to one through $\tau^2/4$ and zero from
$\tau^2$ on. On the physical domain on the support of (1) all
clippings are idle, all $\ell$ terms vanish, and the subtracted
linear terms sum to zero. Thus

$$
 S_B(v^*+u)-S_B(v^*)=
 \sum_{\substack{f\\\mathrm{free\ links}}}c_f|u_f|^2+
 \sum_{\substack{i\\\mathrm{link\ and\ face\ atoms}}}R_i(u)+
 \sum_{\substack{p\\\mathrm{fine\ faces}}} H_p(u).                   \tag{6}
$$

On every extended tuple the sum of absolute $H_p$ is at most
$12\tau\|u\|_2^2$ by the same derivative bound as in (4).
The sum of their Hessians at zero has norm at most $24\tau$.
All $R_i,H_p$ vanish through first order there and each $R_i''(0)$
is positive semidefinite. Take $24\tau\le h/4$.
In particular the physical action difference is at least
$h\|u\|_2^2/4$ on the whole support, proving global minimality.
The extra term $\ell$ ensures the positivity of the local pieces
when a finite-support expression is evaluated on arbitrary compact
tuples.

Call $B_f$ the Hessian at zero of the right of (6). On the physical
domain this is $D_v^2 S_B(v^*)$. On all extended tuples
$B_f\ge3h/4$, it is finite range, and has a finite upper bound
independent of further decreases of $\tau$. Only $u$ is differentiated
in this assertion. The auxiliary smooth factors can all be taken of
Gevrey order two, meaning derivative bounds $C L^m(m!)^2$ at order
$m$, by using the bump of (1).

## 5. Simultaneous precision and bounded inputs to gauge words

Choose $M$ strictly above the uniform upper bound of $B_f$. Use the
finite whitening polynomial of the compact coefficient gas,

$$
 T_J=M^{-1/2}\sum_{\substack{0\le m\le J\\\mathrm{binomial\ series}}}
    4^{-m}\binom{2m}{m}(1-B_f/M)^m,\qquad
 K_J=T_J^T B_f T_J-1,\qquad u=gT_J\phi .                             \tag{7}
$$

Here $\phi$ has three real standard Gaussian coordinates per free link
in the reference integration. Uniformly, $M^{-1/2}\le T_J\le
(4/(3h))^{1/2}$. The operator norm of $K_J$ is at most
$C(1-3h/(4M))^{J+1}$, by the scalar binomial tail. Each row has
at most $C(1+J)^4$ entries by the range, hence the absolute row
bound, even summing individual entry suprema over the extended
tuples, decays exponentially. $T_J^{-1}$ has uniformly summable
rows for each fixed $J$, by its positive spectral bounds and the
finite range Neumann expansion with polynomial endpoint counts.

For a set of rough factors keep the exact exponential
$\exp[-R_i(gT_J\phi)/g^2+\phi^TV_i\phi/2]$ at each selected $i$,
where $V_i=T_J^T R_i''(0)T_J\ge0$. Write $H_-$ for the sum of the
$H_p''(0)$. For **every subset** of positive factors one has

$$
 1-\sum_{\substack{i\\\mathrm{selected}}} V_i
 \ \ge\ T_J^T(2\operatorname{diag}c_f+H_-)T_J-K_J
 \ \ge\ (3h/(4M)-\|K_J\|_{\rm op})1 .                              \tag{8}
$$

The signed factors and their quadratic subtractions together have
absolute log cost at most $24\tau\|T_J\|^2\|\phi\|^2$. Any selection
of residual quadratic entries costs at most half the absolute row
bound of $K_J$ times $\|\phi\|^2$, taking symmetric pairs together.
First decrease $\tau$ so $48\tau\cdot4/(3h)\le h/(8M)$, then choose
$J$ so the absolute row bound is at most $h/(16M)$. These choices
leave Gaussian precision at least $h/(2M)$, also on any union of
supports by setting the outside coordinates to zero. This argument
uses the same evaluated $B$ for all selected Hessians. Taking
separate absolute suprema of all their entries before (8) would
lose the result.

Finally on the joint support of (1), $\|u\|_\infty\le3\pi+\pi/16$.
In all bounded gauge words one can therefore smoothly clip each
$g\phi_e$ above the common bound
$(3\pi+\pi/16)\|T_J^{-1}\|_{\infty\to\infty}$, taken uniformly over
backgrounds. Keep (1) itself with the true, unclipped $v^*+gT_J\phi$
to enforce that support. Equation (6), its subtractions and (8)
continue to use their stated arguments. Clipping only in the
remaining words controls the parameter range of the full overlap
expansion without a factor exponential in $|\phi|^2$ per occurrence
of a repeated matrix chunk. It has no effect on the compact integral.

## 6. Inputs and limits

At the input main the Git blobs of the Wilson block, overlap block,
intrinsic fill, inherited reference and stationary construction are
respectively `e002bf79664cbee709479407f7ae9a9728935fc1`,
`f1c9be16f985bef85869c7c86f04981537aa3ca4`,
`a67850ec843abc8e7ffcdafa965e80ceb9f71194`,
`43a8625d120264ad506361a157e997961e90465d` and
`77e023eeb1f5292c28d37514e65b7a998f8475f4`.
The [original positive cut and whitening construction, §§1–4](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/1d383577891aae0fb515c86c5817da9657528b94/n1/research/openai_november_reproduction_20261201/overlap/EXACT_FIRST_COMPACT_REAL_COEFFICIENT_GAS.md)
has Git blob `2ab2e6d9431211000d31f548f6ea59e127593e75`.
The local matrix extension in §3 uses [the product Wick note](product_wick_dec12.md)
at `30a82b11f688dd8cb36cfd8ebcd6b8c31ba2a881`, blob
`abc52034aa9f1a8dc47c0311f71a4a1e8cd053d2`.

[Finite checks](check_hard_fiber_dec12.py) test the ordered fillings,
multiplicities, radial partition and precision inequalities. The
statements above concern scalar geometry and the simultaneous
rough estimate at fixed $b$. They leave the full fermion and source
integral, terminal rough backgrounds and scale dependence to be
estimated separately.
