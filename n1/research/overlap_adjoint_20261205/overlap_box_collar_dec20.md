# All six face directions in a local massless overlap pressure estimate

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14, C18 at D02.
Li Botao, operator. OpenAI Codex GPT-6 /root, 20 December 2026 UTC.
Main input **8021e23f148bcda161c884ba27c7fa203cfabd69**.
Use the measure, half overlap, spin conditions, $V=N^4$,
$T=1+\log N$, $0\le\beta\le BT$ and constants of
[box pressure](overlap_box_pressure_dec20.md) at
**235c7150c9b6b1d5fd9d8c6f1029862e88ab631e**.

## 1. A local budget

At each positive face $f$ of the original torus put
$$
 s_f=\operatorname{Tr}(U_f)/2-\cos(4\arcsin(1/480)),\qquad
 E_f=1-\operatorname{Tr}(U_f)/2 .
$$
Use $s_f^{-1}$ only on the positive support of the gauge
measure $d\mu_\beta$. Let $\mathcal Q$ be a translate of
$R$ consecutive sites per axis, $1\le R\le N$. Count all
six planes with positive orientations and base in this cube,
even if the rest of a face extends outside it. Denote the sum
of $\beta E_f+s_f^{-1}$ on these faces by $S(\mathcal Q)$.
Keep $p^{[r]}$ of [cut rank §1](overlap_cut_rank_dec19.md),
the product of the square roots of the largest $12V-r$
complex singular values of $D$. Take $r$ from zero to $12V$.
With $n_D$ counting all small complex slots, including zeros,
put $H=n_D(1/N)$. We prove, for fixed $c,C>0$,
$$
 \boxed{\displaystyle
 \int p^{[r]}\exp\{c S(\mathcal Q)-C N T H\}\,d\mu_\beta
   \le Z_0\exp\left\{C\left[R^4+
             (N^3+R N^{5/2})T^3+r T\right]\right\}.}                \tag{1}
$$
The fields in this integral have **no** count restriction.
In fact the proof allows $H=n_D(N^{-a})$ for any fixed
$a\ge1$, with constants depending on $a$. We use this
version throughout. The count penalty can be omitted on
$H\le C_0 N^2$ by increasing the $N^3 T^3$ constant there.
In particular at $a=1$ the test
$\operatorname{Tr}J^2\le C_0 N^2$ of
[collective terminal](overlap_collective_terminal_dec19.md)
suffices, since $J=(1+(2N\,\mathrm{chir}\,D)^2)^{-1/2}$
and $H\le5\operatorname{Tr}J^2$.

For all $t\ge0$, off a set of $p^{[r]}d\mu_\beta$ integral
at most $e^{-t}Z_0$, the following holds for every cube at once:
$$
 \boxed{\displaystyle
 S(\mathcal Q)\le C\left[R^4+(N^3+R N^{5/2})T^3
                                +NT H+rT+t\right].}                  \tag{2}
$$
Indeed sum the exponential tail of (1) over at most $N^5$
cubes with additional threshold $5\log N$. The estimate
includes the hard product on a separated low sector of rank
$r$, as well as any complete $r$-slot unit-row Pfaffian minor
in absolute value by [graphs §2](overlap_cut_graphs_dec19.md).
For a fixed terminal list take the finite contact expansion
of [two cuts §4](overlap_cut_integral_dec19.md), with a
constant depending on its length. No pointwise vacuum division
is involved.

## 2. The tilted gauge factors

By [the original convolution bound (1)](sewn_gauge_surface_probability.md)
there is $c_0>0$ with $w(U_f)\le C\exp(-c_0/s_f)$.
For sufficiently small $c>0$ one therefore has
$$
 W_\beta(U_f)\exp\{c(\beta E_f+s_f^{-1})\}
       \le C e^\beta\exp[-\beta E_f/2].                             \tag{3}
$$
This also bounds the unmarked gauge factors. The modified
weight is zero outside the original support. We always keep
the geometric support until an upper bound permits its removal.

Consider $A$ spatial sites of a rectangular cell of time
length $l$, with $\Sigma$ as in box pressure. An integral
of its internal gauge factors, tilted on any subset, is at
most
$$
     e^{6\beta l A+C l A}
         (1+\beta)^{-3(l-1)(3A-\Sigma)/2}.
$$
There are $3A-\Sigma$ internal spatial bonds per slice.
Fix the temporal links, bound the shifted spatial factors
by one and integrate the last spatial slice first, backwards
to the first slice. Each upper spatial bond enters a single
remaining temporal factor. Its Haar integral of the shifted
exponential in (3) is at most $C(1+\beta)^{-3/2}$ by the
one-link integral of [vacuum pressure (1)](massless_vacuum_pressure.md)
at $\beta/2$. Multiplying by $p_{\Lambda,m}^{1/16}\le1$
does not increase this estimate. The lower bound
[cut vacuum (1)](overlap_cut_vacuum_dec19.md) gives
$$
 \boxed{\displaystyle
 \int w_\Lambda^{\rm tilted}p_{\Lambda,m}^{1/16}dU_\Lambda
       \le e^{l A P_N(0,\beta)+C[l A+(A+l\Sigma)T]}.}              \tag{4}
$$
The missing face count in the Haar power is
$3l A-(l-1)(3A-\Sigma)=3A+(l-1)\Sigma$. The same argument
on the full torus omits the last time crossing and uses
$3N^3$ spatial bonds per slice. This gives the whole-torus
upper bound $e^{C V}Z_0$ even after dropping $p^{[r]}$.
It proves (1) directly when $R+1>N/32$ for large $N$.

Let $S_X$ be the spatial observation cost in a time slab $X$,
the sum over its slices of $\log^+(1/\lambda_j)$ with
$\lambda_j$ the least spatial color Laplacian eigenvalue.
Discard histories where the full sum over time exceeds
$C_2 NT$. This costs at most $e^{-VT}Z_0$ even with (3),
since the proof of [observation (6)](overlap_cut_observation_dec19.md)
used just the Haar exponential moment and an upper bound
$e^{6\beta V}$ on the gauge product. Here the extra
$e^{C V}$ is absorbed by increasing $C_2$. On this exception
use $p^{[r]}\le1$ directly.

## 3. Separate reflected counts even for unequal time widths

Fix $K>2a+12$ and the comparison mass $m=N^{-K-8}$.
Order the singular slots and use the mass circle at every
one of them, giving $p^{[r]}\le m^{-r/2}p_m$. This costs
$C r T$ in the exponent and holds on singular histories too.

For any one consecutive slab $X$ with $l_X$ and $N-l_X$
at least two let $XX$ be its reflected time double.
We need the bound
$$
                  n_{D_{XX}}(2N^{-K})\le 2H.                        \tag{5}
$$
For this purpose cut into just $X$ and its complement and move
the antiperiodic seam to the second join. Remove crossing
links by the two endpoint frame changes on the complement.
The interior variables of $X$ are unchanged. The two
off-diagonal blocks of the full Wilson matrix are
$L_X L_Y^\dagger$ and $L_Y L_X^\dagger$ in the reflected
frame of $Y$, the complementary slab. Both inclusions have
the same boundary domain even though their ranges lie in
spaces of different dimensions. The reflected-double gaps
follow from the plaquette condition. Apply
[mixed signs (1)–(2), (5)](overlap_cut_mixed_dec19.md).
For clarity, its separate Dirichlet resolvents act in
the two different slab spaces. Only the compressed boundary
matrices are added or multiplied across them. The proof
of the first-column estimate in (5) there uses, on the
small right singular space of $b_X$ at height $u$,
$$
        \|T_X^\dagger v\|^2\le u\|v\|^2,\qquad
        \|a_Xv\|\le(u+\sqrt u)\|v\|.
$$
Here $T_X,a_X,b_X$ are the boundary row, real part and
complex matrix of observation §§2–3. Inserting $(v,0)$
in mixed (2) therefore costs $C\sqrt u\|v\|$ on the full
matrix, with no inverse gap of either Dirichlet stencil.
Hence $n_{b_X}(u)\le n_D(C\sqrt u)$. The two equal singular
lists of $b_X$ in $2D_{XX}$ give (5) at $u=4N^{-K}$.

In an unmarked slab with $2l_X$ dividing $N$ and
$l_X\ge C_1 T$, (5) and observation (3) give
$$
       p_{XX,m}^{1/2}\le p_{XX}^{1/2}
                         \exp[C(1+H(l_X+S_X))].
$$
Indeed use the observation lower bound $e^{-C(l_X+S_X)}$
below $2N^{-K}$ and the per-slot circle error at most
$C N^{-16}$ above. The constants refer to the
$2l_X$-slice proof, whose observation uses $l_X$ steps.
By [circle (4)](overlap_cut_circle_dec19.md), at a fixed
$j=\lceil C_K T\rceil$ as in box pressure §4,
$$
 \int_{\{S_X\le C_2 NT,\ n_{D_{XX}}(2N^{-K})\le2H\}}
          w_X p_{XX}^{1/2}\,dX
          \le Z_0^{l_X/N}\exp[C(N^3 T^2+HT)].                      \tag{6}
$$
The integer $H$ is held fixed in each application. Its total
cost from the preceding mass change over unmarked slabs is
$C(q+H N T)$ for $q$ slabs in all, since $\sum_X S_X\le C_2NT$.

## 4. Spatial cells in the marked slabs

Take $l$ the largest ternary power at most $\sqrt N$.
It divides $N/2$ and $l\ge C_1 T$ at large $N$.
Starting at the first base time of $\mathcal Q$, cover
$R+1$ consecutive times by the minimal number $q_1$ of
consecutive length-$l$ slabs. Mark just these slabs. Divide
the rest into $q_0\le C T$ slabs with lengths among the
powers of three from $l$ to $N/32$. Indeed use full $N/32$
pieces, then the ternary digits of the remainder in units
of $l$. Thus $q=q_0+q_1\le C(T+R/l)$. Use the final temporal
comparison of box pressure §2 before integrating, at cost
$C qN^3T^2$ in log units. It replaces $p_m$ by the product of
$p_{XX,m}^{1/2}$. All time joins, including marked faces,
can be dropped using (3) at cost $C qN^3 T$. Keep the
positivity and support of the individual internal factors.

In every marked slab partition space into $32^3$ cubes of
side $N/32$, choosing the spatial origin of one of them
at the first spatial base of $\mathcal Q$. Refine just the
containing cube into $27$ children at each scale until its
side $d$ is the first power of three at least $R+1$ and
at least four. This uses $R+1\le N/32$.
The total number of cells is at most $C T$ and
$$
              \sum_{i\ {\rm cells}} A_i=N^3,\qquad
              \sum_{i\ {\rm cells}}\Sigma_i\le C N^2,                \tag{7}
$$
by summing the squares of a geometric sequence. Only the
chosen cell at the last scale can have internal marked faces.
Spatial joining factors cost $C lN^2 T$ using (3).
For each slab use box pressure (3) at cost $C lN^2 T^2$.
By (2) there and (5), the cell counts
$h_i=n_{D_{\Lambda_i}}(N^{-K})$ satisfy
$$
                     \sum_{i\ {\rm cells}} h_i
                                \le C(H+l N^2 T).                     \tag{8}
$$
Keep every list of such counts. The log of the number of
lists per slab is at most $C T^2$ since each entry is at
most $192V$. Integrate the internal variables of each cell
independently for this upper bound. For unmarked cells use
box pressure (1) with the indicated count ceiling. For the
one marked cell use (4) without a count test. The total
log price per marked slab beyond $l N^3 P_N(0,\beta)$ is
at most
$$
 \begin{aligned}
 C\left[l d^3+(N^3+l^2N^2)T^2+l T(H+lN^2 T)\right]
   &\le C\left[l d^3+N^3T^2+l T H\right].                           \tag{9}
 \end{aligned}
$$
The new term from $lN^2 T$ in (8) has paid for possible
extra small modes of the reflected cells.

Finally $(l/N) q_1+\sum_{X\ \mathrm{unmarked}}l_X/N=1$,
so (6) and (9) use exactly one $Z_0$. The factor from
$\sum_X l_X T H$ is absorbed in $C NT H$ before summing
$H=0,\ldots,12V$, increasing the latter constant in the
left side of (1). The sum itself costs $C T$ in the log.
The remaining prices obey
$$
 \begin{aligned}
 q N^3 T^2&\le C(N^3+R N^{5/2})T^3,\\
 q_1 l d^3&\le C(R+l)(R+1)^3\le C(R^4+N^3).
 \end{aligned}
$$
This proves (1)–(2), including translates through the seam.

The volume term in (2) suffices at
$R\ge N^{5/6}T$ on $H\le C_0 N^2$ at fixed $r,t$.
The estimate also rules out concentration of an extensive
collar cost on any sublinear cube on that count regime.
It gives a local first-moment budget. A higher margin
moment and the remaining spectral estimates in collective
terminal (4) still require work.

[Exact checks](check_overlap_box_collar_dec20.py) cover
the nonuniform partitions, the two spectral count transfers,
the marked and unmarked exponents and the original contact
weights at singular matrices.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
