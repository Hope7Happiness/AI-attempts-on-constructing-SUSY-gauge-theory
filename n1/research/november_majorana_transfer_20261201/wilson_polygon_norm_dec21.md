# Spatial Wilson polygons with one power of the mesh in a thermal column

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14,
C18, D02 and E07. Li Botao, operator. OpenAI Codex GPT-6 /root,
21 December 2026 UTC. Main **d3529c68751f59cd7086b320c8e428fb224bf428**.

## 1. Two different norms

Use [joint volume §§1–2](wilson_joint_volume_dec20.md)
at **ad621c8f53345da3d15357cefd0b6380f13bcffa**. In particular
keep $N=L/a$, $a=(36\cdot3^j)^{-1}$, $L=3^s\ge4R+4$,
$\beta=4/g^2=4\log N$, $m\in J\Subset(-1,\infty)$ real, the
original $N^4$ signed integral divided by $Z_1$, negative
Majorana exponent, charge divisor, periodic gauge and spatial
spin, antiperiodic time. Use the fixed list of closed spatial
axis-parallel polygons, rounded vertex offsets, common
subdivision, support margin and bounded gauge-invariant Borel
function $F$ there. Write $\mathcal H$ for the integral with
one independent probability Haar variable on each distinct
positive edge of the subdivision. A retracing uses the same
variable inverted. With $F_x$ the translated cylinder set
$$
 M=\sum_{\substack{x\\\rm spatial\ sites}} f(x)(F_x-\mathcal H),
 \qquad |f(x)|\le C a^3\mathbf1_{\{ax\in[-R,R]^3\}} .
$$
The same letter $M$ as in joint volume (3) denotes the
multiplication also on the spatial lift.

Use the neutral half $G=W K^{1/2}P_{\rm G}$,
$T=G^\dagger G$, $\tau=Z_1^{1/N}$ of
[the one-step estimate §1](wilson_adjacent_schatten_dec21.md)
at **1f223f4320aedbea77c2ccd67e241a5629fefaba** and the
Hilbert–Schmidt column $\Phi_*=G T^{(N-1)/2}/\sqrt{Z_1}$.
In operator norm $\|M\|\le C$. For constants $C,D$ independent
of $j,m$ we have
$$
 \boxed{\begin{aligned}
  \|M\Phi_*\|_2+\|M^\dagger\Phi_*\|_2
      &\le C\beta^D a &&(s=j\ \text{or fixed }L),\\
  \|MG\|_{2N}+\|M^\dagger G\|_{2N}
      &\le C_L\sqrt\tau\,\beta^D a &&(\text{fixed }L).
 \end{aligned}}                                                     \tag{1}
$$
The first constant may depend on $L$ in the fixed-volume case.
Subscripts are Schatten exponents. In particular the second
line implies $\|G^\dagger M G/\tau\|_N\le C_L\beta^D a$.
The constants use only the sup bound on the cylinder function
at fixed geometry. No smoothness or cutoff on spins of $F$
is used.

## 2. Two varying blocks

Let $h=1/a$. After rounding, every distinct nonempty edge
has length between $c_0 h$ and $C_0 h$. The orders of all
distinct real coordinate levels are eventually preserved.
In particular edges on the same line are either identical
or have disjoint interiors. There is no winding by the
margin. Treat $F$ as a function of the distinct positive
edge products. For each edge let $E_e$ average that variable
in Haar measure. Expand the product of $E_e+(1-E_e)$
over the finite edge set. The term with every $E_e$ is
$\mathcal H$. Every other term depends only on edges with
$1-E_e$, has zero average separately in each, and has sup
bound $2^{\#\{\mathrm{edges}\}}\|F\|_\infty$.

These operations preserve independent vertex gauge invariance
by left and right Haar invariance. A vertex with exactly one
retained incident edge forces independence of this edge, and
then its zero average kills the term. A nonempty graph with
only parallel edges would have a degree-one vertex by taking
an extremal endpoint on one line. Thus a surviving term has
two perpendicular retained edges. Fix them and call their
axes $i,j'$ and the remaining axis $k$. All subsequent
estimates are on one term. They include the complex conjugate.

Use the partitions into $H$-blocks of
[the joint diagonal §§3–4](wilson_diagonal_joint_dec21.md)
at **794dee2156f4a2c220caa983d6afc6982dd79403**, with $H$
the least ternary length at least $\beta^3$. On each chosen
edge select a complete partition block uniformly among those
in its middle half. The selections are independent, with
probabilities per block at most $C H/h$. For each partition
block draw one independent Haar element $g=\exp(t'X)$, where
$X$ has fundamental norm one, using a fixed measurable choice
of direction and angle. Use these same elements for all
translates. Replace the function by its difference under
left multiplication of the **block** product by $g$ at each
of the two selected blocks, taking the two differences in
succession. Average over these elements and the selections.
This restores the function since each changed edge product
then has Haar measure with all other edge variables held
fixed. The two blocks share no bonds.

For a fixed draw, each difference has zero mean on its own
prefix circle. Indeed the product on its block runs through
$\exp(HtX)V$ and its translate just shifts $t$ by $t'/H$.
The dependence on that circle has period $2\pi/H$. Thus the
double difference has no low-to-low matrix elements in
either block separately, with low defined by $|D_X|<H/2$
as in [spatial path §5](wilson_thermal_path_dec20.md)
at **2bcde819154a86d15390a706eab59620652c1d04**.
The argument integrates bounded multiplications against
characters and applies to Borel functions. Write $P_e$ for
the complementary projection on a block. The decomposition
$A=P_e A+(1-P_e)A P_e$ on each selected block requires
one high projection on its assigned side. Both decompositions
commute as operations on multiplications since the block
projections commute. All middle norms are bounded by a
constant. Work before averaging directions and after summing
positions and block choices at those directions.

## 3. The operator norm in a band of the total count

Use all blocks meeting a single box containing the support
and every translated polygon, of side at most $C h$ with
a one-block margin. Allow the periodic image. With
$Q=\sum_{e\ {\rm blocks}} P_e$ in that box, put $Q_\nu$
equal to the sum on the $i$-blocks at coordinate
$\nu+\delta_1$ and $j'$-blocks at $\nu+\delta_2$ along
axis $k$. Here $\delta_1,\delta_2$ are the rounded offsets
on $k$ of the two chosen edges. The planes are indexed by
$\nu$ modulo $N$. They need not be the same physical plane.
Then
$$
             \sum_{\nu\ {\rm planes}} Q_\nu\le Q .
$$
At position $x$ use $\nu=x_k$. Each summand can change
either count by at most $C_1 h$ since its whole list uses
only $C_1 h$ bonds. In detail all blocks missing these bonds
commute with that term, so matrix entries between simultaneous
indicator patterns vanish outside the stated count differences.

Take a **right** band of $Q$ and of $Q_{x_k}$, of sizes $q,r$.
For each use the first band $[0,C_2 h)$, then $[u,2u)$
at $u=2^j C_2 h$, $j\ge0$, distinguishing the two bands of
size $C_2 h$. Fix $C_2>4C_1+4$. The left counts necessarily
obey $Q\le 4q$, $Q_{x_k}\le 4r$, and $Q\ge q/4$ or
$Q_{x_k}\ge r/4$ for the respective nonfirst bands. These
bounds hold on both sides. Insert these necessary projections
on the left. They all commute with the selected projections.

For each side separately fix an indicator pattern and count
the allowed $x$ with weight $h^{-3}$ and the two independent
selection probabilities. With $\gamma=q/h^3$ the bounds are
$$
\begin{array}{c|c}
 \text{assigned high blocks}&\text{upper bound}\\ \hline
 \varnothing & C\min(1,q/(hr))\text{ in a nonfirst plane band},
                                       \quad C\text{ otherwise}\\
 \text{either one} & C H\gamma\\
 \text{both} & C H^2 qr/h^5 .
\end{array}                                                         \tag{2}
$$
For the first row count at most $16q/r$ planes of at most
$C h^2$ anchors each. In the second, a chosen block fixes
the two transverse coordinates after subtracting the fixed
offsets. There are at most $C h$ sites on its axis and the
selection probability is bounded by $C H/h$. In the last
row a pair fixes all three coordinates. Its two fixed
transverse indices on $k$, after subtraction, must agree.
The number of eligible pairs is bounded by
$\sum_{\nu\ {\rm eligible\ planes}} Q_\nu^2\le 16qr$
on the pattern. Use the two selection probabilities.
The lifted support has at most bounded multiplicity modulo
$N$. These are the two equal-scale counts of
[the plane estimate (10)–(11)](wilson_diagonal_planes_dec21.md)
at **10f2fd86329323aadeb673d03d81936e966a5838**
with the two offsets retained.

For complementary assignments the product of the two
bounds is at most
$$
                 C H^2\gamma(\gamma+h^{-1}).
$$
For both on one side use $r=C_2h$ in the first plane band
and cancel $r$ using the empty assignment otherwise.
Pair the sum against any two unit vectors. Apply
Cauchy–Schwarz in $x$ and the block selections to their
projected lengths. The integrated squared length on either
side is bounded by its row in (2), by summing the orthogonal
pattern probabilities of that vector. This argument applies
also when the right vector is supported in the prescribed
total band and the left vector is unrestricted.

Write $M_X$ for the sum with the differences at the fixed
draw, including selection averages, and $P_q$ for the
right total band. Summing the plane bands and four assignments
gives the **operator** estimate
$$
      \|M_X P_q\|\le C\beta^D\sqrt{\gamma(\gamma+h^{-1})}.           \tag{3}
$$
The same fixed draw is used throughout (3). We will average
only after applying the bound to the relevant column.

## 4. Returning to the signed denominator

On the joint sequence $s=j$, $h=6\sqrt N$.
By joint diagonal (7), with the present box and directions,
$$
 p_q=\|P_q\Phi_*\|_2^2\le1,\qquad
          \gamma p_q\le C(\beta/N+h^{-2}).
$$
The first band uses $\gamma=C_2 h^{-2}$ directly. Since
$\gamma\le C$ for occupied bands, (3) gives
$$
 \|M_X P_q\Phi_*\|_2
        \le C\beta^D\sqrt{\beta/N+h^{-2}}\le C'\beta^{D+1}/h .
$$
Take the sum over the $O(\log N)$ bands and average. This
uses the same thermal column in every band, with no assumption
on correlations between indicators.

For fixed $L$ use the stronger tail
$$
    \|\mathbf1_{\{Q>N^2\}}G\|_{2N}
                      \le C\sqrt{\tau}\,e^{-c N^2\beta^2}.          \tag{4}
$$
Here are the details before closure of the physical trace.
For $n$ fixed parallel blocks prescribe one high sign in
each. On their joint projection the signed continuation
of the column in plane estimate (4) has inverse of norm
at most $e^{-\kappa nH/(2\beta)}$, using the signs for
growth. Use the Schatten ideal inequality on the continued
half. The scalar ratio there and
[adjacent halves (2)](wilson_holonomy_halves_dec20.md)
at **b18c1a0f97fd126e70ccc6004e83fa76f480534e** give
$$
 \frac{\|P_{\rm signs}G\|_{2N}}{\sqrt\tau}
 \le (Z_2/Z_1)^{1/(2N)}
        \exp\left((C\kappa^2-\kappa/2)nH/\beta\right)
 \le \exp\left(C'N^2-c_1 nH/\beta\right)
$$
for small fixed $\kappa>0$. The last inequality uses the
single extra spin comparison in the plane estimate.
Choose $n=\lfloor N^2/3\rfloor$. The high set in (4)
is covered by at most $3(6N^3)^n$ such projections,
since one orientation has that many high blocks.
Refine the union disjointly by the commuting projections
and sum the norms. As $H/\beta\ge\beta^2$, this proves (4).

For $q\le N^2$ one has $\gamma\le L^2/h$. On each band
multiply (3) by $\|G\|_{2N}=\sqrt\tau$. On the union of
the remaining bands use $\|M_X\|\le C$ and (4). Summing
and averaging proves the second line of (1). Finally
$\Phi_*=(G/\sqrt\tau)(T/\tau)^{(N-1)/2}$ and the second
factor has norm one in exponent $2N/(N-1)$. This gives
the fixed-volume first line by Hölder. The same proof
applies to the complex conjugate function and weights.

[Exact finite checks](check_wilson_polygon_norm_dec21.py).
The result controls a spatial average with no extra local
curvature normalization.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
