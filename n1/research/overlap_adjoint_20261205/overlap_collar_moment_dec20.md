# An inverse collar moment above one without a spectral or geometric cut

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14, C18 and E07.
Li Botao, operator. OpenAI Codex GPT-6 /root, 20 December 2026 UTC.
Base **8021e23f148bcda161c884ba27c7fa203cfabd69**.
Use [the local gauge estimate (3)–(4)](overlap_box_collar_dec20.md)
at **21bdd40211b852e4e25ba8de3687506133465684**.

## 1. The unrestricted law

Keep the original $N=32\cdot3^i$, $V=N^4$, periodic gauge
and spatial spin, antiperiodic time spin, positive Majorana
exponent, half overlap $D$, and $0\le\beta\le B(1+\log N)$.
For any $0\le m\le1$ use $D_m=m+(1-m)D$ and
$p_m=|\det D_m|^{1/2}$ with the original charge orientation.
Let $p_m^{[r]}$ be the product after deleting the $r$ smallest
complex singular slots, keeping the power $1/2$ on each
remaining slot. We use any fixed nonnegative $r$ at all
sufficiently large cutoffs. Write $Z_m=\int p_m\,d\mu_\beta$,
where $d\mu_\beta$ is the complete unmodified gauge measure.
The physical probability $\mathbb P_m$ uses $p_m/Z_m$ against
this measure.

For each positive face let $s_f$ denote the margin
$\operatorname{Tr}(U_f)/2-\cos(4\arcsin(1/480))$ on the
interior of the **gauge** support. Explicitly let
$\mathcal U$ consist of the histories with $w(U_f)>0$ for
every face, with $w$ the convolution of [gauge weight §1](gauge_weight.md).
Two open balls of radius $\theta_*=2\arcsin(1/480)$ in
the unit three-sphere overlap in a set of positive Haar
measure exactly when their center distance is below
$2\theta_*$. Thus $\mathcal U=\{s_f>0\text{ for all }f\}$.
Extend all readings, including the tilted densities and
each inverse power $s_f^{-p}$ in the events below, by zero
off $\mathcal U$ before integration. Indeed on
$\mathcal U$ the circle gives all singular values of $D_m$
in $[0,1]$, so for any measurable set $A$,
$$
   0\le\int_{A\cap\mathcal U}p_m^{[r]}\,d\mu_\beta
                  \le \mu_\beta(A\cap\mathcal U)=\mu_\beta(A).
$$
Deleting slots changes only the fermion factor. A history
in $\mathcal U$ with $p_m=0$ has every $s_f>0$ and can
contribute with $p_m^{[r]}>0$. No absolute continuity with
respect to $\mathbb P_m$ is used for $r>0$.

For every
$$
                     1<p<\frac4{6-\sqrt5}
$$
there is $C_p$ independent of $N,m,\beta$ such that
$$
 \boxed{\displaystyle
              \sup_f\mathbb E_m\,s_f^{-p}\le C_p .}                 \tag{1}
$$
More precisely, for $z\ge0$,
$$
 \boxed{\displaystyle
 \int_{\{U\in\mathcal U:\,\sum_{f\ {\rm faces}}s_f^{-p}>C_p(V+z^p)\}}
                     p_m^{[r]}\,d\mu_\beta\le e^{-z}Z_m .}           \tag{2}
$$
Constants can also depend on $B,r$. This includes $m=0$.
There is no bound assumed on the least singular value,
number of small modes, index, placement of faces or number
of nearly saturated faces at a link. The tail is in the
original vacuum units even for the deleted product. In
particular it bounds the exceptional contribution of any
fixed ordered $r$-row unit-norm complementary minor, including
a saturated kernel. It gives no bound on the total deleted
product integral by a constant times $Z_m$.

## 2. Pressure at the scale of a mask

We need the pressure price for a mass below a prescribed
scale, uniformly when the coupling and that scale are varied
independently. Put
$$
       a=(\sqrt5-1)/2,\qquad a^2=1-a,\qquad
       a(1-a)=\sqrt5-2,\qquad (2+a)(1-a)=1.
$$
Write $P_n(m,\beta)=n^{-4}\log Z_m(n,\beta)$ for a full torus
of side $n$, and $P(m,\beta)$ for its thermodynamic pressure.
By [cut vacuum §§1–2](overlap_cut_vacuum_dec19.md),
blob **bd9abb94fc5553e6d8735b348e4c8aaf4667f36c**,
with the uniformity checked below, for every $t\ge1$,
$\beta\ge0$,
$$
 0\le P(e^{-t},\beta)-P(0,\beta)
         \le C [1+\log(2+\beta+t)]^{2+a} t^{-a}.                  \tag{3}
$$

We give the extension in the coupling explicitly. For the
auxiliary finite tori $n=32\cdot3^j$ the bound in cut vacuum
(2) holds uniformly on $0\le\beta\le n$ with $T_n=1+\log n$:
$$
 0\le P_n(e^{-t},\beta)-P_n(0,\beta)
       \le C[n^{-a}T_n^2+T_n^{2+a}t^{-a}],
                             \qquad t\ge4\log(12n^4).               \tag{4}
$$
Here are all changes to [cut rank (1)–(2)](overlap_cut_rank_dec19.md),
blob **ee734eca47bbc40c51723d3ca4cfd209b6e4eb4a**.

* Factor out $e^\beta$ on **every** face in both integrals
  of the comparison. This extracts exactly $e^{6\beta n^4}$
  on the common torus. The remaining factors are at most
  one. The first two estimates of cut vacuum (1) use
  $\rho=2^{-22}/\sqrt{1+\beta}$ in
  [massless vacuum pressure (1)](massless_vacuum_pressure.md)
  and hold at every $\beta\ge0$. The only incomplete Haar
  power costs $C n^3\log(1+\beta)\le C n^4$. Thus the
  initial all-rank bound still costs $C n^4$ in the log.
* The spatial exception in [observation (6)](overlap_cut_observation_dec19.md)
  costs the Haar probability times at most
  $\exp[C n^4(1+\log(1+\beta))]\le\exp(C' n^4T_n)$
  in vacuum units. Increase the observation constant in
  the same exponential Markov bound. This still excludes
  the exception at cost $\exp(-n^4 T_n)$.
* In [circle §3](overlap_cut_circle_dec19.md) the joins
  of two matching slabs have crossing chord at most
  $n^{-60}$, since the crossing bonds have been removed
  by endpoint frame changes. The shifted gauge factor there
  is at least $c\exp(-\beta n^{-120}/2)\ge c'>0$ per face.
  The number of boundary bins and the determinant comparison
  are unchanged. Equivalently circle (4) holds with the
  shifted internal and full weights and the same exponent
  $C s(n^3 j+h)\log n$ for $2s$ slabs, Fourier threshold
  $j$ and count cap $h$. In the upper integration in cut
  rank §2 the shifted crossing factors cost at most one.
  The two comparisons therefore use the same extraction
  with all missing faces included.

Here is the exceptional probability with the normalization
kept throughout. For a spatial slice of side $n$ let
$Y=\log^+(1/\lambda)$, where $\lambda$ is the least spatial
adjoint Laplacian eigenvalue. Under product Haar, observation
§4 gives $\Pr(Y>u)\le(Cn^3e^{-u})^{c n^3}$ at $u\ge10\log n$.
Its proof uses disjoint pairs of spatial plaquettes, the
sphere net and the spatial quadratic form, all independent
of $\beta$. Integrating at $c' n^3$ with $0<c'<c/4$ and
using independence of slices gives
$$
 \mathbb E_{\rm Haar}\exp\left(c'n^3
      \sum_{\substack{j\\\mathrm{time\ slices}}}Y_j\right)
                           \le e^{C n^4 T_n}.
$$
Write $V_n=n^4$ and $\widehat Z_0=e^{-6\beta V_n}Z_0(n,\beta)$.
The tree-ball bound in cut vacuum (1) gives
$\widehat Z_0^{-1}\le\exp(C V_n T_n)$ on $\beta\le n$.
The shifted density, including any deleted product, is at
most one. The exceptional integral divided by $\widehat Z_0$
is consequently at most
$\exp[(C+C'-c'C_2)V_n T_n]$ for a threshold $C_2 n T_n$
on the sum of $Y_j$. This gives the asserted price on
choosing $C_2$ once.

For an allowed slab length $l=n/(2s)$, take
$C_5 T_n\le j\le\lceil C_4 n T_n\rceil$ as in
[slabs (3)](overlap_cut_slabs_dec19.md), and a deletion
increment $1\le h\le12V_n-r$. Outside that exception, on
$n_D(e^{-cj})\le r+h$, slabs (3) bounds $p_0^{[r]}$
by the product of the square roots of the reflected
Pfaffians times
$\exp(C[V_n j/l+r+h+n^3T_n+r l T_n])$.
This is a fixed-link statement about the support, the two
spin frames and the observation threshold. In particular
it has no Boltzmann coefficient. The slab counts $h_X$
there sum to at most $r+h$. For a specified list of these
counts, the lower integral in circle §3 with the shifted
matching factors above gives, separately for each slab,
$$
 \int_{\mathcal D(h_X)}
   e^{-\beta\,\#\{\mathrm{internal\ faces\ in}\ X\}}
                w_X\sqrt{p_{XX}}\,dX
   \le \widehat Z_0^{1/(2s)}
                  \exp[C(n^3j+h_X)T_n].
$$
Indeed the graph expectation and its exterior projections
in circle (1)–(3) apply to **any** one-bin probability.
Using the shifted weights in that probability leaves it
unchanged. Only the matching links outside the slab factors
use the new lower bound. Multiply over the $2s$ independent
variables after dropping the shifted crossing factors in
the upper bound. This uses one $\widehat Z_0$. Sum over at
most $(12V_n+1)^{2s}$ lists. On the remaining high-count
event the next $h$ slots each give a factor at most
$e^{-cj/2}$. Thus, for
$A_r=\log(\int p_0^{[r]}d\mu_\beta/Z_0(n,\beta))$ on this torus,
$$
 e^{A_r}\le e^{-V_n T_n}+
   \exp\{C T_n[V_n j/l+rl+h+n^3]\}
                          +e^{A_{r+h}-cjh/2}.
$$
This is the unchanged numerical recursion of cut rank (2)
with the initial condition above. Its descending induction
is independent of $\beta$ and gives
$A_r\le C[n^{4-a}T_n^2+V_n^a r^{1-a}T_n^{1+a}]$.
The expansion in cut vacuum §1 now bounds the finite mass
ratio by the sum of
$\binom{12V_n}{r}\exp(A_r-tr/2)$ over all $r$.
Use the stated lower threshold on $t$ and maximize
$C T_n^{1+a}y^{1-a}-ty/4$ at
$y=[4C(1-a)T_n^{1+a}/t]^{1/a}$, with $y$ the continuous
relaxation of $r/V_n$. This gives (4).

To get (3) take the least allowed auxiliary side
$n\ge C_0(2+\beta+t)^{2+a}$, so $n<3C_0(2+\beta+t)^{2+a}$
for $C_0$ large. First suppose
$t\ge C_1[1+\log(2+\beta+t)]$ for a large fixed $C_1$.
Then (4) applies. Subtract the infinite pressures at $e^{-t}$
and $e^{-2t}$. The two replacements by finite pressures
cost at most $C(1+\beta+4t^2)/n\le C't^{-a}$ by
[massive pressure (3)](overlap_cut_pressure_dec19.md).
Use monotonicity and (4) on the difference. Repeat at
$2^j t$ with $n$ chosen anew. The lower restriction on $t$
persists, and the series with terms
$2^{-ja}(1+j)^{2+a}$ converges. This proves (3) since
$P(0,\beta)$ is the infimum at positive mass. For the
remaining $t$ the pressure difference is bounded by an
absolute constant by the gauge upper and massless lower
bounds of cut vacuum (1), taking $n\to\infty$ at fixed
$\beta$. The right side of (3) absorbs this constant.

For the physical side $N$ take a number $1\le D_*\le N$
and use $t=D_*^{1-a}$, $m'=\max(m,e^{-t})$. Here $D_*$
denotes a length, unrelated to a boundary dimension.
From (3), monotonicity and the finite-size comparison of
cut vacuum (4),
$$
 \boxed{\displaystyle
 0\le P_N(m',\beta)-P_N(m,\beta)
    \le C D_*^{-(\sqrt5-2)}[1+\log(2+\beta+D_*)]^3 .}               \tag{5}
$$
Indeed if the mass changes, increase the difference to the
one from zero. The error $C N^{-(\sqrt5-2)}(1+\log N)^2$
is at most $C'D_*^{-(\sqrt5-2)}(1+\log D_*)^2$ by writing
$N=D_*y$ and bounding $y^{-(\sqrt5-2)}(1+\log y)^2$.

## 3. Independent interior integrals and exact crossing prices

For a cube $\Lambda$ of side $L\ge4$, use the local log
$\Phi_{m',\Lambda}$ of massive pressure §1 and its value
$F_{m'}$ in the infinite reflected extension of the cube.
For positive $m'$ the local log changes by at most
$C L^3(1+t)^2$ under any admitted change of the extension,
by (1) there. This includes a comparison with the actual
thermal torus, with the seam first moved to a cell boundary.
The sum of the actual compressed logs over a partition is
exactly $\log p_{m'}$. In detail with
$X=D_{m'}^\dagger D_{m'}$, and $P_\Lambda$ the orthogonal
site projections including all spin and color slots,
$$
 \begin{aligned}
 \log p_{m'}&=\tfrac14\operatorname{Tr}\log X
  =\tfrac14\sum_{\substack{\Lambda\\\mathrm{cells}}}
        \operatorname{Tr}(P_\Lambda\log X P_\Lambda)
  =\sum_{\substack{\Lambda\\\mathrm{cells}}}\Phi_{m',\Lambda}.
 \end{aligned}
$$
The log is taken **before** compression. For every original
history in $\mathcal U$ and **every** partition of §4,
all internal plaquettes of every cell belong to the open
gauge support. Reflect across the end link planes, assigning
identity links at the new joins. A plaquette crossing one
plane has two identical tangential bonds in opposite
traversal. One crossing two planes has four identity bonds.
All others give an internal holonomy up to conjugation
and possible inversion. This holds for the cells of any
depth, including those abutting the seam. The flat spin
signs cancel around plaquettes, and a finite tilt on the
open collar leaves its support unchanged. Hence all the
original and reflected operators simultaneously satisfy
$1/2\le H^2\le49$ for the Hermitian Wilson stencil $H$ by
[the local bound (2)–(3)](plaquette_low_mode_count.md).
On an infinite extension apply that quadratic form estimate
first on finitely supported columns and then by density.

In the direct sum of the torus and the extension swap the
two copies of $\Lambda$, commuting with chirality. Write
$H'$ for the conjugated stencil. Only the boundary slices
and their nearest neighbors occur in the range of $H-H'$,
so $\operatorname{rank}(H-H')\le R=C_0 L^3$. For $n\ge0$,
$$
 P_n(H)=\frac H7
  \sum_{\substack{k=0,\ldots,n\\\mathrm{binomial\ series}}}
       \binom{2k}{k}4^{-k}(1-H^2/49)^k,\qquad
 \|\mathrm{sign}(H)-P_n(H)\|\le98(97/98)^{n+1}.
$$
Indeed the coefficients are at most one and
$0\le1-H^2/49\le97/98$. The same holds for $H'$.
By telescoping powers, the range of $P_n(H)-P_n(H')$
lies in the span of $H^k\operatorname{ran}(H-H')$ for
$0\le k\le2n$. Thus the massive overlap difference has
an approximation of rank $(2n+1)R$ or smaller with error
$98(97/98)^{n+1}$, because its prefactor is $(1-m')/2$
times a unitary. For the two positive squares subtract
products in two terms using the **exact** contractions on
the outside. This gives rank at most $2(2n+1)R$ with error
$196(97/98)^{n+1}$, and proves compactness. For $j-1\ge2R$
take $n=\lfloor(j-1-2R)/(4R)\rfloor$. The rank is below
$j$, so the $j$-th singular value of the square difference
in decreasing order is at most $C e^{-c(j-1)/L^3}$.
For $j-1<2R$ use the norm bound two. The constants are
independent of the cell, extension, mass, coupling, depth
and torus size. For the difference of the resolvents
at $-u$, $u\ge0$, each singular value is at most
$$
     \min\{2/v,\ C e^{-c(j-1)/L^3}/v^2\},
                   \qquad v=(m')^2+u ,
$$
by the resolvent identity. For $v\le1$ split after
$\lceil C' L^3(1+|\log v|)\rceil$ slots, giving trace
norm $C L^3(1+|\log v|)/v$. Above one use $C L^3/v^2$.
Integrating these bounds in the log difference gives
$C L^3(1+t)^2$. Compression to the first copy proves the
asserted error for each cell. In the reflected extension
all new joins are identity links and all other bonds are
images of **that cell's internal variables alone**.
Thus the replacement uses no crossing variables. After
bounding the original crossings the internal factors are
independent under product Haar. No additivity of determinants
of compressed matrices is used.

Write $Q_L$ for the internal integral with weight
$w_\Lambda e^{F_{m'}}$ in massive pressure §2, where
$w_\Lambda$ uses just the internal plaquettes. If $N/L$ is
an even integer, and $b_L=6L^4-6(L-1)^2 L^2$ counts
the missing base-face slots per cube, then
$$
 \boxed{\displaystyle
       e^{\beta b_L}Q_L
       \le \exp\big\{L^4 P_N(m',\beta)
                  +C L^3[(1+t)^2+\log(2+\beta)]\big\}.}             \tag{6}
$$
In the lower proof of massive pressure (2), choose instead
boundary bin diameter and crossing ball radius
$\delta=c_1/\sqrt{1+\beta}$, $c_1$ small. The cost of the
bin of largest integral and the Haar price of the crossing
balls together have log at most $C L^3\log(2+\beta)$ per
cube. This follows by covering the three-sphere by
$C\delta^{-3}$ chord balls, and the ball mass lower bound
$c\delta^3$. Use independent internal samples from that
bin, with reflections on odd cells. Each crossing face
then has chord at most $4\delta$. Its unshifted weight
is at least $c e^{\beta-8\beta\delta^2}\ge c'e^\beta$.
There are exactly $(N/L)^4 b_L$ crossing faces, including
those meeting two planes. The temperature-independent
determinant estimate above gives (6) upon taking the
$(N/L)^4$-th root. The case $m'=1$ uses the constant zero
log directly.

For a cell with tilted internal faces we can instead use
$$
 e^{\beta b_L}\int w_\Lambda^{\rm tilted}e^{F_{m'}}\,dU_\Lambda
      \le \exp\{L^4 P_N(m',\beta)
                       +C[L^4+L^3\log(2+\beta)]\}.                 \tag{7}
$$
Indeed $F_{m'}\le0$ since the positive contraction
$D_{m'}^\dagger D_{m'}$ has log at most zero.
The tilt multiplies any selected faces by
$\exp[c(\beta E_f+s_f^{-1})]$ with $E_f=1-\operatorname{Tr}U_f/2$
and $c$ from local gauge (3). Apply its backwards Haar
integration to the $6L^4-b_L$ actual internal factors,
counting one $e^\beta$ per factor. The missing temporal
Haar power is at most $C L^3$, as in (4) there. Include
the displayed $e^{\beta b_L}$ and use the lower bound of
cut vacuum (1) and $P_N(m',\beta)\ge P_N(0,\beta)$.
This proves (7), without charging the nonconstant
$\beta b_L$ twice.

## 4. A partition adapted to any list of faces

Fix a deterministic set of $M$ distinct positive faces,
$1\le M\le6V$. Take
$$
          D_*=\max(1,(V/M)^{1/4}),\qquad t=D_*^{1-a}
$$
in (5). Start with $32^4$ cubes of side $N/32$, aligning
the spin seam with this partition. Subdivide any cube
containing a selected base site into $3^4$ equal children,
stopping at width nine. Keep the unselected cells at their
present scale. Every width divides $N/2$. At any width
$L$ the number of cells of the final partition is at most
$C\min(M,V/L^4)$, since each noninitial cell has a selected
parent. Consequently
$$
 \sum_{\substack{\Lambda\\\mathrm{cells}}}L_\Lambda^3
       \le C V/D_*,\qquad
 \sum_{\substack{\Lambda\ {\rm selected}\\\mathrm{cells}}}
                            L_\Lambda^4\le C M.                     \tag{8}
$$
For the first inequality sum $C M L^3$ below $D_*$ and
$C V/L$ above it as geometric series. The initial constant
$32^4$ is harmless. A selected face not internal to its
cell is among the crossing factors.

By the circle formula, $p_m^{[r]}\le e^{rt/2}p_{m'}$,
also at a kernel. Use the positive-mass local log on
every cell. Bound each crossing factor by $C e^\beta$
including the tilt by local gauge (3). The number of
crossings is exactly the sum of the $b_{L_\Lambda}$,
since every internal slot belongs to just one cell.
The remaining integrals split. Apply (6) to unselected
cells and (7) to selected ones. By (5) and (8),
$$
 \begin{aligned}
 &\log\frac{\int p_m^{[r]}
  \exp\!\left[c\sum_{f\ {\rm selected}}(\beta E_f+s_f^{-1})\right]
                                      d\mu_\beta}{Z_m}\\
 &\quad\le \tfrac12rt+C M+
     C(V/D_*)[(1+t)^2+\log(2+\beta)]
           +V[P_N(m',\beta)-P_N(m,\beta)]\\
 &\quad\le C_r V D_*^{-(\sqrt5-2)}
                       [1+\log(2+\beta+D_*)]^3.                     \tag{9}
 \end{aligned}
$$
Here $2(1-a)-1=-(\sqrt5-2)$ and $D_*\le N$. The set was
held fixed for the integration, so no selection rule was
differentiated or used as independent link data.

## 5. Sorted margins and the first moment improvement

Let $x_i$ be the decreasing list of $s_f^{-1}$,
$i=1,\ldots,6V$. There are at most $(6e V/M)^M$ choices
of $M$ faces. Its log is bounded by $C V D_*^{-(\sqrt5-2)}$.
Apply the exponential Markov bound in (9) over every such
choice and every $M$, adding $z+\log(12V)$ to the threshold.
Except for integral at most $e^{-z}Z_m/2$ in the units
of (2), for $1\le i\le V$,
$$
 x_i\le C\left[
          (V/i)^{(6-\sqrt5)/4}
          \{1+\log(2+\beta+(V/i)^{1/4})\}^3+z/i\right].              \tag{10}
$$
Use the average of the first $i$ entries. For $i>V$
replace $V/i$ in the first term by one. We also impose
$$
       \sum_{\substack{f\\\mathrm{faces}}}(\beta E_f+s_f^{-1})
                                               \le C(V+z)             \tag{11}
$$
at additional cost $e^{-z} Z_m/2$. Explicitly (3) of
local gauge on all faces, then $p_m^{[r]}\le1$ and the
backwards Haar integration, give
$$
 \begin{aligned}
 \int_{\mathcal U} p_m^{[r]}\exp\left[
      c\sum_{\substack{f\\\mathrm{faces}}}
                    (\beta E_f+s_f^{-1})\right]d\mu_\beta
 &\le e^{6\beta V+C V}(1+\beta)^{-9(V-N^3)/2}\\
 &\le e^{C' V} Z_0\le e^{C' V} Z_m .
 \end{aligned}
$$
The first line keeps $3(N-1)N^3$ temporal faces after
dropping the seam, and integrates their shifted upper
bounds. The incomplete Haar power in the second line costs
$C(N^3+1)\log(1+\beta)\le C' V$ by cut vacuum (1).
Exponential Markov gives (11). This estimate on the
original gauge integral applies directly to the deleted
product even if the vacuum factor vanishes.

For $z>V$ the $p$-th power of the right side of (11)
suffices for (2). Otherwise a face with
$s_f<(1-\cos(4\arcsin(1/480)))/2$ has $E_f$ at least this
same positive constant. By (11) there are at most
$C V/(1+\beta)$ such faces. For their ranks $i$ we have
$1+\beta\le C V/i$. Thus in (10) the log is bounded by
$C(1+\log^+(V/i))$. The other faces have bounded $x_i$.
Set $\gamma=p(6-\sqrt5)/4<1$. Splitting the ranks
$i\le V$ into $V2^{-j-1}<i\le V2^{-j}$ gives
$$
 \sum_{\substack{i\\\mathrm{face\ ranks}}}x_i^p
   \le C_p\left[V+
     V\sum_{\substack{j\ge0\\\mathrm{dyadic\ levels}}}
            2^{-j(1-\gamma)}(1+j)^{3p}
      + z^p\sum_{\substack{i\ge1\\\mathrm{ranks}}}i^{-p}\right]
   \le C'_p(V+z^p).
$$
This proves (2). Take $r=0$, integrate the exponential tail
in $z$ and use translation invariance separately for each
orientation. A change of seam under translation is a
unitary site sign. The six nonnegative orientation sums
are each bounded by the whole sum, proving (1).

[Exact checks](check_overlap_collar_moment_dec20.py) cover
the binomial tail, reflected faces, rank choices, scales,
independent boxes, crossing-factor counts,
sorted ranks, kernel slots and pressure powers. This result
improves the first margin moment of collective contact (4).
It does not give the eighth moment of collective terminal (4)
or an unrestricted bound on the full source-to-vacuum ratio.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
