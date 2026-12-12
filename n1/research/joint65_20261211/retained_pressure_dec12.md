# Source pressure through a growing number of exact blocks

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana.
[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap. C14 and C18.
Input main __52a9291dbb3077dcd2d2dfcbed268db7a7305864__, 12 December 2026.
Human operator Li Botao. OpenAI Codex GPT-6, derivation and checks.

## 1. Two estimates on the unmodified gauge integrals

The first missing comparison is between a source coefficient at growing block
width and the **original** vacuum at the same coupling and mass. In the
[November QCD pressure argument, moves, Budget and pressure, lines 74–135](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Pressure/Runs.lean#L74-L135),
conservation relates the joint integral at different stops. An analytic
upper bound, nonvanishing extracted factors and a common lower anchor
are separate inputs. Here the normalized blocking kernels conserve the
joint integral. The scalar with retained spinors set to zero need not be
conserved. We estimate it directly, simultaneously at real stops. We use
no donor complex-source budget, mass gap or conclusion about a selected
marker.

Use the periodic gauge torus of side $N=32\cdot3^j$, $V=N^4$, with
periodic spatial spin and antiperiodic gluino time. Let $\beta/\log N$
range in a fixed compact subinterval of $(0,\infty)$. Write $d\mu_\beta$
for each route's original gauge weight with normalized link Haar,
$E=S_W/4$ for the sum of the fundamental half-trace deficits and $D$ for
the actual fermion matrix on that route.

* [Wilson (1)–(3)](../stage30_20261124/wilson/ward/current_and_ward.md)
  uses $D_W(m)$ with $|m|\le M/\beta$ for **any fixed** $M$ and
  $\beta=4/g^2$. Use the negative exponent and divide the ordered measure
  by $\operatorname{Pf}(C)$. In particular there is no strict subpole
  restriction on $M$.
* [Overlap](../overlap_adjoint_20261205/measure_and_chiral.md)
  uses zero bare mass, the positive exponent, the
  [smooth plaquette product](../overlap_adjoint_20261205/gauge_weight.md)
  and the [November half overlap, lines 52–64](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64).
  In particular $\beta=3\log N/\pi^2$ is included. The charge form has
  Pfaffian one.

For either route let $p(D)$ be the oriented vacuum coefficient, so
$|p(D)|=|\det D|^{1/2}$. Keep $Z=\int p(D)d\mu_\beta$, including its
sign convention. Write $D_0$ for the **identity-link massless** matrix
on the same thermal grid. All free comparisons below keep that seam.
Constants may depend on $M$ and the fixed coupling interval.

### All source degrees, including degree zero

Use [the signed radius notation](physical_1212/signed_radius.md).
For each singular value $\sigma_i$ of the charge-skew matrix counted
once per skew pair let

$$
 C(u)=\prod_{i\ \mathrm{skew\ pairs}}\max(\sigma_i,u)
     =\max_{0\le k\le6V} u^k W_k,\qquad
 R(u)=Z^{-1}\int C(u)\,d\mu_\beta .
$$

Here $W_k$ is the maximum modulus of the undivided ordered coefficient
on $2k$ unit rows, including singular fields. The equality follows by
taking the top exterior power on the complementary coordinates in skew
normal form. In the product $C_0(u)$ use $D_0$ instead of $D$.
For $0<u\le1$ and sufficiently large $N$ we obtain

$$
\boxed{
 \left|\log R(u)-\log\frac{C_0(u)}{p(D_0)}\right|
 \le C V\left(\frac{1+\log\beta}{\sqrt\beta}
                  +\frac{u^2}{\beta^{1/4}}\right).}                    \tag{1}
$$

This includes $u$ below the thermal grid spacing. In particular the price
of the Wilson absolute-to-signed partition ratio in the logarithm is at
most $C V(1+\log\beta)/\sqrt\beta$ throughout this mass interval. The
[stronger strict subpole bound](physical_1212/signed_radius.md) still
applies in its own windows.

For $u\to0$ with $u^4\sqrt\beta/(1+\log\beta)\to\infty$,

$$
 \lim_{j\to\infty}\frac{\log R(u)}{Vu^4}
 =\begin{cases}
 3/(64\pi^2)&\text{Wilson},\\
 3/(4\pi^2)&\text{overlap}.
 \end{cases}                                                       \tag{2}
$$

### Physical averaging, including the Gaussian contact

For $b=3^s$, $1\le s\le j$, let $Q_b$ be the actual composed hard-product
average, $P=Q_b^\dagger Q_b$, $r=12V/b^4$, $c_b=(1-b^{-1})/2$ and
$t=(bc_b)^{-1}$. Use [the Wilson block](wilson/inputs/04_exact_blocking.md)
or [the overlap block](../overlap_adjoint_20261205/uv20_exact_blocking.md).
The coefficient at zero retained spinor, integrated over all gauge links,
is

$$
 Z_{\rm lift}(b)=c_b^{r/2}\int p(D+tP)\,d\mu_\beta .
$$

Indeed the covariance scalar satisfies $c_{3b}=(1+c_b)/3$,
the mean is $Q_b/\sqrt b$ and the two signs agree with their
respective fine exponents. The ordered top insertion has this
same modulus. Let $P_0$ be the free projector at this width.
For every $b^4\le\sqrt\beta$ on the stated grid,

$$
\boxed{\begin{aligned}
 &\left|\frac1r\log\frac{Z_{\rm lift}(b)}{Z}
       -\frac12\log c_b
       -\frac1{2r}\log|\det(1+tP_0D_0^{-1})|\right|\\
 &\hspace{12mm}\le C\left(\frac{b^2}{\beta^{1/4}}
                    +\frac{b^4(1+\log\beta)}{\sqrt\beta}\right).
\end{aligned}}                                                       \tag{3}
$$

The constants are independent of $s,j$. Up to any largest width
$B$ with $B^4(1+\log\beta)/\sqrt\beta\to0$, the sum of the absolute
errors in (3) over all ternary stops tends to zero. This follows
by summing the two geometric series, with factors $9/8$ and $81/80$
at their largest terms. In particular the largest ternary width
below $\beta^\theta$ works for every fixed $0<\theta<1/8$.
The [earlier overlap comparison](../overlap_adjoint_20261205/mesoscopic_source_pressure.md)
used the last power below $\beta^{1/256}$.

## 2. Gauge comparison and the common vacuum anchor

Set $Z_{\rm g}=\int d\mu_\beta$. For any fixed $a>0$ take $A$ large
enough that $E>A V/\beta$ has pure-gauge probability at most $e^{-aV}$.
To verify this for either law remove only the common per-face constants
in the overlap weight. Bound the indicator with the exponential of
$\beta E/2-AV/2$. The [tree lower bound and independent-face upper
bound](../overlap_adjoint_20261205/running_massless_pressure.md)
give a partition ratio between $\beta/2$ and $\beta$ at most
$e^{CV}(1+\beta)^6$. For the pure lower bound simply integrate
the $3V+1$ off-tree links on balls of radius $c/\sqrt{1+\beta}$.
Every plaquette stays in the interior where the collar has a positive
lower bound. For Wilson the extra factor is identically one.

On $E\le AV/\beta$ the [periodic quaternion frame (1)](../overlap_adjoint_20261205/quaternion_averaged_gauge_frame.md)
gives, with $d^2$ the sum of squared adjoint link Hilbert–Schmidt
chords from identity divided by $V$,

$$
 d^2\le C(N^{-2}+\sqrt{E/V})\le C/\sqrt\beta .
$$

The frame uses just the fundamental links and is periodic. Transform
the fermions and the actual rows together. Neither the seam nor $P$ as
an operator on the transformed fine space is replaced by a free choice.

Write $A_1=(D-D_0)D_0^{-1}$, and use $\|\cdot\|_{\rm HS}$ for the
Hilbert–Schmidt norm. Then

$$
 \|A_1\|_{\rm HS}^2+|\operatorname{Tr}A_1|
 \le CV(d^2+|m|)\le C V/\sqrt\beta,                                  \tag{4}
$$

where $m=0$ for overlap. The overlap bound is
[the resolvent and trace estimate (3)](../overlap_adjoint_20261205/quadratic_pfaffian_comparison.md).
For Wilson the free squared singular symbol is
$(\sum_{\mu\ \mathrm{axes}}(1-\cos p_\mu))^2+
 \sum_{\mu\ \mathrm{axes}}\sin^2p_\mu$.
The singular symbol on either route is bounded below by $c|p|$
on the principal cube, by the expansion at zero and absence of
other zeros. The number of momenta of norm at most $h$ is at
most $CVh^4$ by the thermal shift, including $h<\pi/N$ where it
is zero. In particular the sums over momenta of inverse first and
second powers of the singular symbol are at most $CV$.
On a normalized plane wave each hopping difference costs $Cd$.
In its diagonal matrix element the color trace of each link
difference is minus half the squared adjoint chord. The scalar
mass costs $|m|$ on that wave. These bounds give (4) and also
$|\log p(D_0)|\le CV$ by summing the logarithm.

We need the two-sided estimate

$$
 \left|\log\frac{Z}{p(D_0)Z_{\rm g}}\right|
 \le C V(1+\log\beta)/\sqrt\beta .                                    \tag{5}
$$

For the upper bound even $|p(D)|$ works. On the energy shell
apply $\log|\det(1+A_1)|\le\operatorname{ReTr} A_1+
\|A_1\|_{\rm HS}^2/2$ to (4). Outside use the absolute operator
bound $10$ and choose $a$ large compared with the free log bound
and $6\log 10$. For overlap the lower bound is the
[square-root pressure estimate (1)](../overlap_adjoint_20261205/square_root_terminal_pressure.md).

For Wilson at $m=0$ the same **gauge** construction applies with
the collar replaced by one. Here are the steps and the required
fermionic check.

1. Take the largest ternary $L\le\epsilon\sqrt\beta$ for small
   fixed $\epsilon$. On the periodic pure torus of side $2L$ fix
   the increasing trees in its sixteen open boxes. The [one-slab and
   rectangle estimates (2), (4), (5)](../overlap_adjoint_20261205/original_plaquette_one_face_comparison.md)
   apply with constant collar, since the Wilson character difference
   there is itself of positive type. Each tree-gauge link is a product
   of at most three conjugated width-one rectangles of lengths at
   most $L$. Thus the sum of squared link chords has expectation
   at most $CL^5$. For a fixed small rectangle chord threshold $h$
   the union bound is $CL^4\exp[L\log(2^{3/2})-\beta h^2/(4L)]$.
   Choosing $\epsilon$ small and applying Markov to the sum gives
   probability at least $1/2$ of a fixed small log chart with squared
   log sum at most $CL^5$ in each box.
2. The [boundary-bin proof (2)–(3)](../overlap_adjoint_20261205/square_root_terminal_pressure.md)
   uses only weights at most one and a lower bound on the matched
   crossing faces. In detail, in one open box record the $O(L^3)$
   boundary tangents in bins of diameter $\beta^{-1}$. A common bin
   costs at most $CL^3(1+\log\beta)$ in negative log weight. Reflect
   alternate copies and integrate crossing edges on identity balls
   of radius $\beta^{-1}$. The crossing faces now cost $C/\beta$
   each. This first gives a lower bound on the periodic $2L$ integral
   by the sixteenth power of the open integral with this boundary cost.
   Dropping crossing weights on the event in step 1 bounds its
   integral above by the sixteenth power of the good open integral.
   Thus the good open integral incurs at most the same order of log
   loss. Repeat the bin choice on good boxes and glue on the thermal
   grid, where $N/L$ is even. Dropping all crossing weights bounds
   the unrestricted pure integral above by the product of open ones.
   We obtain a domain of relative gauge mass at least
   $\exp[-CV(1+\log\beta)/L]$, with squared link-log sum at most
   $CV L/\beta$ in its box frames. Independent root gauge choices
   preserve the crossing Haar integrals.
3. Denote the real fundamental link logs by $X_e$. On $\exp(zX_e)$,
   $|z|\le4$, use inverse links in reverse hops. The massless Wilson
   Pfaffian is holomorphic there. The plane-wave argument in (4)
   works with the squared chord replaced by $C|X_e|^2$ because
   $\operatorname{Tr}\operatorname{ad} X_e=0$ and the exponential
   tail starts at degree two in that trace. The log modulus relative
   to $p(D_0)$ is at most $CVL/\beta$ on the disk and is zero at
   the center. On the real radius the massless Wilson Pfaffian is
   nonnegative by accretivity and continuity from positive mass.
   The [radial log estimate (3)](../overlap_adjoint_20261205/massless_relative_pressure.md)
   on $[1-\beta^{-2},1]$ gives a lower bound on its mean relative to
   $p(D_0)$ of $\exp[-CV L(1+\log\beta)/\beta]$. Indeed there are
   at most $CVL/\beta$ Blaschke zeros inside radius three, each with
   mean negative log cost at most $C+2\log\beta$ on that interval.
   The zero-free part costs $CVL/\beta$ by Harnack on a circle
   between two and three. Rescaling all off-tree and crossing logs
   by the same real radius changes the Haar densities and inverse
   Jacobian by factors bounded above by $e^{CV/\beta^2}$ and the
   gauge weight by at most $e^{CV/\beta}$. Enlarge each real image
   to the full integral by positivity. This proves the Wilson lower
   bound in (5) at zero.

For signed Wilson masses use [the actual slice source bound](../team_20261124/c14/canonical_source_metric_20261125/proof.md)
in the positive thermal trace. The onsite mass derivative has six
unit charge pairs, each costing at most $2/(1+m)$. Therefore
$|\partial_m\log Z_m|\le12V/(1+m)$, as in
[the full denominator calculation (2)](conditional_compact_tail.md).
Integration to $m$ costs at most $24V|m|$ eventually. This proves
(5) without a positive pointwise vacuum at negative mass.

## 3. Separating a small rank without charging the whole determinant

The following comparison is on the energy shell. In a singular value
decomposition of $1+A_1$, replace each singular value below $1/2$
by $1/2$ while keeping the same left and right unitaries. Call the
result $Y$ and set $X=YD_0$. This replacement is a matrix estimate
only. Put $H=V/\sqrt\beta$ for the size in (4), and let $k$ count
the replaced singular directions, with ordinary complex multiplicity.
For singular values $s_i$ of $1+A_1$,

$$
 \sum_{i\ \mathrm{singular\ directions}}(s_i-1)^2
 \le\|A_1\|_{\rm HS}^2,\quad
 k\le CH,\quad
 \|Y^{-1}\|\le2,\quad
 \|Y-1\|_{\rm HS}+\|Y^{-1}-1\|_{\rm HS}\le C\sqrt H .
$$

The first inequality follows by expanding the square and using
$\operatorname{ReTr}(1+A_1)\le\sum_{i\ \mathrm{singular\ directions}}s_i$.
The scalar difference between $\log\max(s,1/2)$ and $(s^2-1)/2$ is
bounded in modulus by $C(s-1)^2$ on $[0,\infty)$. Hence (4) gives

$$
 |\log|\det Y||\le CH,\qquad
 D=(1+J)X,\quad J=(1+A_1)Y^{-1}-1,\quad
 \operatorname{rank}J\le k,\quad \|J\|\le1 .                         \tag{6}
$$

In fact $1+J$ is positive semidefinite and contractive. These
statements allow zero singular values of $D$. Also
$\|X\|\le\|D\|+\|D_0\|/2$ because the edited part has norm at most $1/2$.

For any matrix $B$ write $s_i(B)$ in **decreasing** order and use
$\log_+s=\log\max(1,s)$. The log of the clipped determinant of $X$
is $\log|\det X|+\sum_i\log_+ s_i(uX^{-1})$, summing all complex
singular directions. In this paragraph a clipped determinant uses
all singular values, so the corresponding log Majorana weight is
half as large. The last sum is the maximum over $l\ge0$ of the log
of the largest $l$-fold singular product. At its maximizing degree
one can take $l\le CVu^4$, since $X^{-1}=D_0^{-1}Y^{-1}$ and
the free count in §2 applies with threshold $2u$. The same bound
holds for the free maximum. The norm on the $l$th exterior power
is submultiplicative. Multiplication by $Y^{-1}$ on the right costs
at most

$$
 \sum_{\substack{1\le i\le l\\\mathrm{largest\ singular\ values}}}
       \log_+s_i(Y^{-1})
 \le \sqrt l\,\|Y^{-1}-1\|_{\rm HS}.
$$

For the converse use $Y$ at the free maximizing degree. With (6)
the difference of clipped log determinants for $X,D_0$ is bounded
by $C(H+u^2\sqrt{VH})$. Going from $X$ back to $D$ can only
decrease the clipped log determinant by contractivity in (6).
It decreases by at most $Ck(1+\log(1/u))$ by rank interlacing,
since $s_{i+k}(X)\le s_i(D)$ and $\|X\|$ is bounded.

For $u\ge\beta^{-1}$ the last loss is at most $CH(1+\log\beta)$.
Integrating the two shell estimates costs the same log errors.
Indeed the pure-gauge complement probability is at most $e^{-aV}$,
and there $C(u)\le10^{6V}$. The free product is at least $p(D_0)$.
Divide by (5) to obtain (1). For $u<\beta^{-1}$ the upper argument
is unchanged. For the lower bound use $R(u)\ge1$ and
$\log[C_0(u)/p(D_0)]\le CVu^4$ by integrating the free count
against $dh/h$ from zero to $u$. This avoids a log divergence at
arbitrarily small clipping heights.

For the leading coefficient let $q(p)$ be the free singular symbol.
Taylor expansion gives $q(p)/|p|\to1$ on Wilson and $1/2$ on
overlap, uniformly in direction. For fixed $0<y\le1$, the grid
count divided by $Vu^4$ at threshold $uy$ tends to
$y^4/(32\pi^2)$ or $16y^4/(32\pi^2)$ respectively. The ball volume
is $\pi^2/2$ at unit radius, the grid cell volume is $(2\pi/N)^4$
and $Nu\to\infty$. Squeezing between balls with radii enlarged
and reduced by the cell diameter justifies the count. The bound
$Cy^4$ permits integration against $dy/y$. Each momentum has six
skew pairs. Thus the first coefficient is
$6/(4\cdot32\pi^2)=3/(64\pi^2)$ and the second is sixteen times
as large. This proves (2).

## 4. Comparing the actual composed transports in the same periodic frame

In a side-$b$ block let $G_x$ be the actual adjoint transport from
site $x$ to its root. Its path is coordinate-monotone in reverse,
even though the order of the runs changes at every ternary scale.
The block entries of $P-P_0$ are $b^{-4}(G_x^\dagger G_y-1)$ on
color, tensored with the spin identity. No comparison of the gauge
at different roots is necessary. We claim

$$
 \frac{\|P-P_0\|_{\rm HS}^2}{r}
 \le C(b^2d^2+b^6 E/V)
 \le C b^2/\sqrt\beta,\qquad b^4\le\sqrt\beta .                       \tag{7}
$$

For $x,y$ in one block take the coordinate-ordered path from $x$ to $y$,
with the direction of each run chosen to reach the corresponding
coordinate of $y$. Compare it with the two root paths. First sort
each root path in increasing coordinate order. Adjacent interchanges
of a given pair of directions move a definite unit step of one
past a definite unit step of the other at most once. Their two
coordinate levels specify those steps, hence a given elementary
face occurs at most once in each sorting. Next append the ordered
$x$ to $y$ path to the sorted root to $x$ path. Move its first
run left across later directions, combine it with the like run
by cancellation or concatenation, then move its next run, and
continue. All intermediate paths stay in the block. For each
distinct pair of axes this stage uses one rectangular grid of
swaps with no repeated face. The result is the sorted root to $y$
path. The loop comparison has at most $Cb^2$ faces, with multiplicity
at most three. Conjugation by arbitrary prefixes leaves chord
norms unchanged. By Cauchy–Schwarz the squared discrepancy is at most
$C b^2$ times the internal face energy in this block.

For the ordered path itself use Cauchy–Schwarz with length at most
$4b$. At a fixed edge in direction $\mu$, coordinates before
$\mu$ fix the corresponding entries of $y$ and those after $\mu$
fix the entries of $x$. At most $b^5$ ordered pairs can use that
edge. Thus the sum of squared path chords over pairs and blocks
is bounded by $Cb^6 Vd^2$. The loop error summed over pairs
and blocks is at most $Cb^{10}E$. Multiplication by $4b^{-8}$
and division by $r$ give (7). The paths do not cross the exterior
thermal seam. The periodic gauge applied in (4) conjugates the
holonomies used here with precisely their endpoint frames.

## 5. Two determinant comparisons for the transported rows

The free count implies, for every orthogonal projection $P'$ of
rank at most $2r$,

$$
 \|P'D_0^{-1}\|_{\rm HS}+\|D_0^{-1}P'\|_{\rm HS}\le C b\sqrt r .
                                                                    \tag{8}
$$

Indeed the $i$th largest inverse singular value is at most
$C(V/i)^{1/4}$, and the sum of the first $2r$ squared is at most
$C\sqrt{Vr}$. Use weights between zero and one of total mass at
most $2r$ in the singular basis. In particular for the trace norm
$\|\cdot\|_1$,

$$
 \|t(P-P_0)D_0^{-1}\|_1
 \le C\sqrt r\,\|P-P_0\|_{\rm HS}.                                    \tag{9}
$$

Insert the projection on the sum of the two ranges to the left of
$D_0^{-1}$ and use $bt=1/c_b\le3$.

We also need the **operator** bound

$$
 \|(1+tP_0D_0^{-1})^{-1}\|\le C.                                      \tag{10}
$$

Here are the details, since an inverse bound only on the compressed
space would not suffice. At free coarse momentum $p$ in the principal
cube the fine aliases are $(p+2\pi n)/b$ in that cube, $n$ integral.
The column $U=Q_b(1)^\dagger$ on that fiber is isometric with scalar
alias weights given by the geometric sum

$$
 |U_n|^2=\prod_{\mu\ \mathrm{axes}}
 \left|\frac{\sin((p_\mu+2\pi n_\mu)/2)}
 {b\sin((p_\mu+2\pi n_\mu)/(2b))}\right|^2 .
$$

Continuous values are used at removable zeros. The weights sum to
one and $|U_0|^2\ge(2/\pi)^8$. Write $K=tD_0^{-1}$ on this fiber.
All nonprincipal alias blocks have norm at most $C$, whereas the
principal block has norm at most $C/|p|$ and smallest singular value
at least $c/|p|$ by the free symbols and $2\le bt\le3$. Thus
$1+U^\dagger K U$ has minimum singular value at least
$c'/|p|-C'$ by the principal term, and at least one by accretivity.
The thermal shift excludes $p=0$. Its inverse therefore has norm
at most $C\min(1,|p|)$. Substitution in
$1-U(1+U^\dagger K U)^{-1}U^\dagger K$ proves (10), including
all off-diagonal blocks. No bound on $\|D^{-1}\|$ is used here.

### Upper bound with all singular strata

By (6), with $G=1+tP_0D_0^{-1}$,

$$
 (D+tP)X^{-1}
 =G+J+t(P-P_0)D_0^{-1}+tP D_0^{-1}(Y^{-1}-1).
$$

By (6), (8) and (9), the total trace norm after $G$ is at most
$C(H+\sqrt{rH}+\sqrt r\|P-P_0\|_{\rm HS})$.
Use (10), $|\det(1+B)|\le e^{\|B\|_1}$, and
$\log|\det X|=\log|\det D_0|+\log|\det Y|$. It follows on the shell that

$$
 \log\frac{|p(D+tP)|}{p(D_0)}
 \le \tfrac12\log|\det G|
      +C(H+\sqrt{rH}+\sqrt r\|P-P_0\|_{\rm HS}).                       \tag{11}
$$

The right side is uniform on the shell by (7). The determinant
inequality includes a vanishing left density. The shell complement
is again negligible compared with $p(D_0)Z_{\rm g}$ by the operator
bound, increasing $a$ if necessary. Also $|\det G|\ge1$ by compression.

### Lower bound relative to the actual vacuum at zero mass

For either massless operator it suffices to work where $D$ is invertible,
since both undivided densities are nonnegative and the right hand
side below is multiplied by $p(D)$. The added positive charge-compatible
form preserves the orientation by continuation from strictly positive
scalar mass, including at kernels. In this paragraph put

$$
 F=1+tP D^{-1}P,\qquad F_0=1+tP_0D_0^{-1}P_0,\qquad
 F_X=1+tP X^{-1}P.
$$

Both $F$ and $F_0$ have singular values at least one by accretivity,
$\det F_0=\det G$, and $p(D+tP)=p(D)|\det F|^{1/2}$.
The difference $F-F_X$ has rank at most $k$. In contrast $F_X-F_0$
is bounded in trace norm by
$C(\sqrt{rH}+\sqrt r\|P-P_0\|_{\rm HS})$. Indeed, use
$X^{-1}=D_0^{-1}Y^{-1}$, the final term of the preceding upper
bound, and expand the two projector changes with (8).

For clarity, $\log_+$ is increasing and one-Lipschitz on the
nonnegative real axis. Rank interlacing gives

$$
 \log|\det F|\ \ge\
 \sum_{\substack{i>k\\\mathrm{singular\ directions}}}\log_+s_i(F_X)
 \ \ge\
 \log|\det F_0|-\|F_X-F_0\|_1
 -\sum_{\substack{1\le i\le k\\\mathrm{largest\ singular\ values}}}
                          \log_+s_i(F_0).
$$

The second inequality uses the trace-norm singular value inequality
$\sum_i|s_i(A)-s_i(B)|\le\|A-B\|_1$ over all singular directions.
One proof takes the Hermitian dilation with off-diagonal blocks
$A,A^\dagger$ and likewise for $B$. Add the positive and subtract
the negative parts of their difference successively. Ordered
eigenvalues move monotonically at each addition or subtraction,
so the sum of absolute changes is at most the sum of the two
traces. The symmetric dilation spectrum gives the claimed inequality
after division by two. The last sum is at most
$\sqrt{k}\,\|F_0-1\|_{\rm HS}\le C\sqrt{rH}$ by (8). Thus

$$
 p(D+tP)\ge p(D)|\det G|^{1/2}
 \exp[-C(\sqrt{rH}+\sqrt r\|P-P_0\|_{\rm HS})].                        \tag{12}
$$

Integration loses only the massless vacuum of the shell complement,
at most $e^{-cV}$ times its original partition by (5). This step
keeps all extra positive contributions on vacuum-null fields in the
left integral.

## 6. Wilson mass transport through the lift

Let $W=\operatorname{Re}D_W(0)$ be the covariant Wilson Laplacian.
For the actual rooted average at side $b$,

$$
 \|f\|^2\le\|Q_b f\|^2+8b^5\langle f,Wf\rangle .
$$

Subtract the root value from every transported value to bound its
variance, telescope along each path of length at most $4b$ and use
at most $b^4$ paths per edge. This is the
[full cell argument](second_inherited_lift.md) without a smoothness
assumption. Since $t\ge2/b$ we have $W+tP\ge(8b^5)^{-1}1$.
For $b^4\le\sqrt\beta$ and $|m|\le M/\beta$, eventually
$|m|\le(32b^5)^{-1}$. Thus uniformly between zero and $m$,

$$
 \operatorname{Re}(D_W(m)+tP)\ge W/2+(32b^5)^{-1}1 .
$$

The lifted Pfaffian is strictly positive at every link field
by continuation to positive mass. A bound by the worst inverse
norm on every coordinate would lose $b^5$. Instead, for an invertible
matrix $L$ of positive real part,
$\operatorname{Re} L^{-1}\le(\operatorname{Re}L)^{-1}$.
Conjugate by the inverse square root of the real part and use
$\operatorname{Re}(1+iB)^{-1}=(1+B^2)^{-1}$ for Hermitian $B$.
Consequently

$$
 0\le \partial_m\log p(D_W(m)+tP)
 =\tfrac12\operatorname{ReTr}(D_W(m)+tP)^{-1}
 \le \tfrac12\operatorname{Tr}[W/2+(32b^5)^{-1}1]^{-1}
 \le C(V+b^5).
$$

For the last inequality the nearest-neighbor path expansion bounds
the heat trace of $W/2$ by twelve times the scalar periodic one,
also with the spin sign. It is bounded by $CV$ for times $0\le v\le1$
and $C(Vv^{-2}+1)$ thereafter by the one-dimensional Gaussian sum
in the [four-dimensional count](../overlap_adjoint_20261205/plaquette_low_mode_count.md).
Integrate with $e^{-v/(32b^5)}$. The mass comparison therefore costs
at most $CV/\beta$ in the log of the lifted integral. Use the
**unlifted** thermal derivative estimate of §2 independently in the
denominator. No sign of the pointwise unlifted Wilson density at
negative mass has been assumed.

Combining (5), (7), (11), (12) and this mass transport gives (3).
Indeed $H/r=b^4/(12\sqrt\beta)$ and
$\|P-P_0\|_{\rm HS}/\sqrt r\le Cb/\beta^{1/4}$ in this range.
The prefactor $c_b^{r/2}$ is restored exactly.

## 7. The two limiting responses and the unresolved physical scale

When $b\to\infty$ in the vanishing-error range of (3), let $s(p)$
be the free centered block symbol norm from the
[overlap source pressure (1)](../overlap_adjoint_20261205/mesoscopic_source_pressure.md),

$$
 s(p)=2\left|\sum_{\substack{n\in\mathbb Z^4\\\mathrm{Fourier\ aliases}}}
 \frac{p+2\pi n}{|p+2\pi n|^2}
 \prod_{\mu\ \mathrm{axes}}
 \left[\frac{\sin((p_\mu+2\pi n_\mu)/2)}
 {(p_\mu+2\pi n_\mu)/2}\right]^2\right|.
$$

With $p$ integrated over the principal cube, equation (3) gives

$$
 \lim_{j\to\infty}\frac1r\log\frac{Z_{\rm lift}(b)}{Z}
 =-\frac{\log 2}{2}
   +\frac14\int_{[-\pi,\pi]^4}
    \begin{cases}
      \log(1+s(p)^2)&\text{Wilson},\\
      \log(1+4s(p)^2)&\text{overlap}
    \end{cases}
    \frac{d^4p}{(2\pi)^4}.                                           \tag{13}
$$

In fact, for fixed nonzero $q=p+2\pi n$ the free inverse at $q/b$
divided by $b$ tends to $-i\gamma\cdot q/|q|^2$ on Wilson and twice
that expression on the half overlap in its own spin basis. This follows
by expanding the Wilson stencil and the [free polar symbol](../overlap_adjoint_20261205/free_anchor.md).
The scalar part tends to zero. The limits of the weights in §5 are
the squared sine factors in $s(p)$. The tail over $|n|>J$ is bounded
by $C/J$ by the singular symbol bound and the sum of weights.
Convergence is uniform off any neighborhood of zero. Since $bt\to2$,
the two limiting anti-Hermitian Clifford parts have norms $s(p)$ and
$2s(p)$. Each squared singular value after adding the identity is
one plus the square of that norm. The determinant square root gives
the factor $1/4$. The shifted grid normalized log contribution from
$|p|<h$ is at most $Ch^4(1+|\log h|)$ by the same dyadic ball count
as in §2. This justifies the integral. No field or spinor rescaling
has been inserted to match the two answers.

For any fixed block side the finite free answer in (3) also applies.
At $b=N/32$ on the logarithmic family the error estimate in (3)
is unavailable. At $u$ of order $1/N$ the absolute error in (1)
can grow like $V(1+\log\beta)/\sqrt\beta$. A bounded physical ratio,
a signed critical Ward zero, an interacting continuum limit and
full next-input estimates for the generated interactions remain
open. The pressure result does not change either score.
