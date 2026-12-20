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
support interior. For every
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
 \int_{\{\sum_{f\ {\rm faces}}s_f^{-p}>C_p(V+z^p)\}}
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

The remaining slab bounds concern the support, spin signs
and Wilson gap only. Thus the recursion (2) of cut rank
holds with the same form and uniform constants. Its descending
induction and the mass expansion of cut vacuum §1 give (4).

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
exactly $\log p_{m'}$, by trace additivity.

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
at additional cost $e^{-z} Z_m/2$ by the full-torus estimate
following local gauge (4), using $p_m^{[r]}\le1$ and
$Z_m\ge Z_0$.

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
the scales, independent boxes, crossing-factor counts,
sorted ranks, kernel slots and pressure powers. This result
improves the first margin moment of collective contact (4).
It does not give the eighth moment of collective terminal (4)
or an unrestricted bound on the full source-to-vacuum ratio.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
