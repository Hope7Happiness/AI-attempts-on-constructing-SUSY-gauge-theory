# Sparse sets of faces at a fixed spectral count

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14, C18 and E07.
Li Botao, operator. OpenAI Codex GPT-6 /root, 20 December 2026 UTC.
Input main **8021e23f148bcda161c884ba27c7fa203cfabd69**.
Use [box pressure (1)–(3)](overlap_box_pressure_dec20.md)
at **235c7150c9b6b1d5fd9d8c6f1029862e88ab631e** and
[box collar (3)–(6)](overlap_box_collar_dec20.md)
at **21bdd40211b852e4e25ba8de3687506133465684**.

## 1. All face sets in the original thermal law

Use $N=32\cdot3^i$, $V=N^4$, $T=1+\log N$, $0\le\beta\le BT$
for fixed $B$, and the original half overlap $D$ and spin
conditions of box pressure. For fixed $a\ge1$ let
$H=n_D(N^{-a})$ count all complex singular slots at or
below $N^{-a}$. For $0\le r\le12V$, $p^{[r]}$ deletes the
$r$ smallest slots from the original Majorana product.
Use the gauge measure $d\mu_\beta$, $Z_0=\int p^{[0]}d\mu_\beta$
and the open gauge support $\mathcal U$ of
[the inverse moment §1](overlap_collar_moment_dec20.md).
All readings and inverse margins are zero outside $\mathcal U$.
For each positive face $f$ use the margin
$s_f=\operatorname{Tr}(U_f)/2-\cos(4\arcsin(1/480))$
and deficit $E_f=1-\operatorname{Tr}(U_f)/2$.

For $z\ge0$, except for $p^{[r]}d\mu_\beta$ integral at most
$e^{-z}Z_0$, simultaneously for every set $F$ of $M$ faces,
$1\le M\le6V$,
$$
 \boxed{\displaystyle
 \sum_{\substack{f\in F\\\mathrm{faces}}}
              (\beta E_f+s_f^{-1})
       \le C[V^{6/7} M^{1/7}T^3+H N^{4/7} T+rT+z].}                    \tag{1}
$$
In particular the set can be selected from the field and
can occupy all six planes, an arbitrary number of trees or
all times. On the same complement, at fixed $r$,
$H\le C_0 N^{20/7}$ implies
$$
 \boxed{\displaystyle
  \sum_{\substack{f\\\mathrm{faces}}}s_f^{-p}
      \le C_p[V T^{3p}+z^p],\qquad 1<p<7/6 .}                       \tag{2}
$$
At $p=7/6$ replace $VT^{3p}$ by $VT^{3p+1}$.
The bound $\operatorname{Tr}J^2\le C_0 N^2$ with
$J=(1+(2N\,\mathrm{chir}\,D)^2)^{-1/2}$ suffices at $a=1$,
since $H\le5\operatorname{Tr}J^2$. There is no hypothesis
on the smallest nonzero singular value or spacing.
This is a stronger exponent than in the inverse moment
calculation, at a log cost and under a count condition.

## 2. The nonuniform decomposition

Fix a deterministic $F$. Choose $K>2a+12$ and
$m=N^{-K-8}$. The circle gives $p^{[r]}\le m^{-r/2}p_m$,
where $p_m=|\det(m+(1-m)D)|^{1/2}$, even at zeros.
Use the tilt $\exp[c(\beta E_f+s_f^{-1})]$ on $F$ with
the small $c>0$ of box collar (3).
Let $l_{\min}$ be the first power of three at least $C_1 T$
with $C_1$ as in box pressure, and put
$l_{\max}=3^{\lfloor i/2\rfloor}$. Work at sufficiently
large $N$ so $l_{\min}\le l_{\max}$. In particular
$N/96\le l_{\max}^2\le N/32$.
If $(V/M)^{1/7}<l_{\min}$, the whole-torus tilted integral
bound $e^{CV}Z_0$ of box collar §2 suffices, because
$V\le l_{\min} V^{6/7}M^{1/7}$. Otherwise use the following
partition, with the spin seam at the initial time cut.

Partition time into lengths $l_{\max}$. Keep every interval
meeting a selected base. In each intervening stretch of
unselected intervals use as many slabs of width $L$ as
possible, where $L$ is the largest ternary power at most
$N^{4/7}$. Then use the ternary digits of the remainder
in units of $l_{\max}$. At large $N$ we have
$l_{\max}\le L\le N/32$.
These exterior slabs $X$ keep full spatial period.
Their number $q_0$ satisfies
$$
 q_0\le C[N^{3/7}+\min(N^{1/2},MT)],\qquad
 q_0N^3\le C V^{6/7}M^{1/7} T .
$$
Indeed there are at most $M+1$ stretches and each new slab
uses at least one old interval. At most $N/L$ full pieces
are used and the remainder per stretch uses at most $C T$
pieces. For the second bound use
$\min(x,y)\le x^{6/7}y^{1/7}$.
Every such length has twice its value dividing $N$.

In the kept intervals start with spatial cubes of side
$l_{\max}^2$, at most $96^3$ per interval. For a cell of
time length $l$ and spatial side $l^2$ meeting a selected
base, split time into three parts and each spatial axis into
nine, until $l=l_{\min}$. Do not split other cells.
The volume, spatial slice, and spatial area sum of each
resulting cell $\Lambda$ are
$$
           l^7,\qquad A=l^6,\qquad \Sigma=3l^4 .
$$
Both $2l$ and $2l^2$ divide $N$. The number at each width
is at most $C\min(M,V/l^7)$ by counting their selected
parents and using disjointness. Thus
$$
 \begin{aligned}
 \sum_{\substack{\Lambda\\\mathrm{cells}}}l_\Lambda^6
   &\le C V^{6/7}M^{1/7},\\
 \sum_{\substack{\Lambda\ {\rm selected}\\\mathrm{cells}}}l_\Lambda^7
   &\le M l_{\min}^7\le C T V^{6/7}M^{1/7}.                         \tag{3}
 \end{aligned}
$$
Sum $C M l^6$ up to $(V/M)^{1/7}$ and $C V/l$ above it.
A selected face whose corners leave its cell is a crossing
factor. Every other selected face belongs to a last cell.
No transverse alignment of selected sites is assumed.

## 3. Counts on incomplete spatial slices

For each fixed width $l$ group the final cells by their
exact time interval $X$. These intervals are disjoint at
this width because all time subdivisions are aligned.
Fix one such interval. Form the whole spatially periodic
slab on it, **including** sites of cells of other widths.
Its reflected time double $XX$ is admitted since the input
lies in $\mathcal U$. By box collar (5),
$n_{D_{XX}}(2N^{-K})\le2H$. Write $D_\Lambda$ for the
massless operator of the sixteenfold reflection of each
cell, as in box pressure. We claim
$$
  \sum_{\substack{\Lambda\ {\rm at}\ X\\\mathrm{cells}}}
        h_\Lambda
   \le 16 H+C l T
             \sum_{\substack{\Lambda\ {\rm at}\ X\\\mathrm{cells}}}\Sigma_\Lambda ,
        \qquad h_\Lambda=n_{D_\Lambda}(N^{-K}).                       \tag{4}
$$
Only the cells of the group are included. They need not
fill the slice. We will use the sharper first term
$8 n_{D_{XX}}(2N^{-K})$ before summing.

Indeed embed their reflected spin spaces isometrically into
eight copies of the whole time double. Assign the eight
spatial parts of each reflection to the eight copies as
in box pressure §2, identifying internal sites by reflection
and applying $\mathrm{chir}\,\gamma_\mu$ for each reversed
axis $\mu$ in fixed order. The two time halves use the same
frames and seam as $XX$. Spatial images in a given copy
are disjoint. Denote the isometry by $U$ in this paragraph.
On the target multiply both the Hermitian Wilson stencil
and chirality by the corresponding parity sign in each
copy. The overlap is unchanged. For source and target
stencils $H_1,H_2$ in these coordinates the chirality
intertwines exactly and
$$
 \operatorname{rank}(H_2 U-U H_1)
       \le C l \sum_{\substack{\Lambda\ {\rm at}\ X\\\mathrm{cells}}}
                                   \Sigma_\Lambda .
$$
Only the spatial boundary slots and their immediate
neighbors occur, including those outside the image.
All reflected gauge plaquettes are internal images or the
identity, even at the time ends. Thus both squares lie in
$[1/2,49]$. The sign polynomial of
[the inverse moment §3](overlap_collar_moment_dec20.md)
of degree $2n+1$ has error at most $98(97/98)^{n+1}$.
For a power of degree $j$ the intertwining defect has range
in the span of $H_2^k\operatorname{ran}(H_2 U-U H_1)$
for $0\le k<j$, by telescoping. Choose $n\le C_K T$
so the overlap defect is the sum of an error of norm
at most $N^{-K-16}$ and a matrix of rank at most the
displayed bound times $C_K T$. On the small right singular
space of the source intersect with the kernel of that
matrix. The isometric image then has target norm ratio
at most $2N^{-K}$. Min–max and the eight copies prove (4).

In fact, for **any disjoint family** of whole spatial
slabs with both slab and complement lengths at least two,
$$
 \sum_{\substack{X\\\mathrm{disjoint\ intervals}}}
                 n_{D_{XX}}(2N^{-K})\le2H .
$$
By the first-column estimate in box collar §3, the small
right singular space of $b_X$ at $4N^{-K}$ embeds in the
original torus on the sites of $X$, with $D$ norm ratio
at most $C N^{-K/2}$. Its dimension is half the indicated
count. The site signs, spin and endpoint frame changes
preserve the support on $X$ upon returning to the original
coordinates. Thus these subspaces are pairwise orthogonal.
On their entire sum the triangle and Cauchy–Schwarz
inequalities give norm ratio at most
$C\sqrt{N}N^{-K/2}\le N^{-a}$ even without orthogonality
of the images. This proves the claim.

Use it on all the groups of each width in the sharper
form of (4). Multiply by $l$ and sum over widths, using
$\sum_{l\ {\rm widths}}l\le 3l_{\max}/2$. Thus
$$
      \sum_{\substack{\Lambda\\\mathrm{cells}}} l_\Lambda h_\Lambda
           \le C H N^{1/2}+C T
                    \sum_{\substack{\Lambda\\\mathrm{cells}}}
                                               l_\Lambda^6 .        \tag{5}
$$
The second term pays for modes created at the incomplete
spatial boundary. Counting a full $H$ separately at every
spatial cell would not give this estimate.

## 4. The original massless normalization

Compare sixteen copies of the original torus with the
direct sum of all reflected cells and **eight** copies
of each exterior time double. For the cells use all four
reflections, with the same ordered spin reflections and
parity convention as in §3. For an exterior slab identify
each of the eight spatial copies with a full spatial
slice after its spatial frame has been undone. More
explicitly one may reflect the **entire** corresponding
spatially periodic slab and its links in those spatial
directions, then conjugate back by the same spatial and
spin reflection. Its singular list and determinant modulus
are unchanged. The time reflection acts on both types of
pieces. All seams are at cuts, so only time-end and spatial
boundary rows and columns can differ. The number of affected
slots is bounded by a constant times
$$
       q_0 N^3+
          \sum_{\substack{\Lambda\\\mathrm{cells}}}(A_\Lambda+
                                l_\Lambda\Sigma_\Lambda)
         \le C\left(q_0 N^3+
          \sum_{\substack{\Lambda\\\mathrm{cells}}}l_\Lambda^6\right).
$$
Rows on a nonmatching pair of boundaries are charged to
their own cell faces, regardless of the subdivisions on
the opposite side. The isometry here is onto by the site
count. The two-way min–max argument of §3 gives interlacing
with this last cost times $C_K T$ slots and translation
$N^{-K-16}$. The log weight per complex slot
$\tfrac14\log(m^2+(1-m^2)v^2)$ has variation
$\tfrac12\log(1/m)$ and Lipschitz constant at most $1/m$
on $0\le v\le1$. Thus, with $p_{XX,m}$ the positive-mass
weight on each exterior double,
$$
 \begin{aligned}
 \log p_m
 &\le \tfrac12\sum_{\substack{X\\\mathrm{exterior\ slabs}}}
                    \log p_{XX,m}
       +\tfrac1{16}\sum_{\substack{\Lambda\\\mathrm{cells}}}
                     \log p_{\Lambda,m}\\
 &\quad+C T^2\left(q_0 N^3+
         \sum_{\substack{\Lambda\\\mathrm{cells}}}l_\Lambda^6\right)+C .
 \end{aligned}                                                       \tag{6}
$$
The last constant covers $CVN^{-K-16}/m$. All crossing
gauge factors, including tilted ones, cost at most
$C e^\beta$ by box collar (3), with their number bounded
by the same boundary count. The crossing links now use
probability Haar and all remaining internal link sets are
disjoint.

As in box collar §2 discard histories on which the sum
over slices of the positive log inverse spatial Laplacian
gap exceeds $C_2 NT$. The entire tilted integral with
$p^{[r]}$ on this exception is at most $e^{-VT} Z_0$.
Elsewhere keep the integer $H$ and all cell counts fixed.
Fix also the counts $n_{D_{XX}}(2N^{-K})$ on the exterior
slabs. They sum to at most $2H$ by disjointness. On each
slab [slabs (2)](overlap_cut_slabs_dec19.md) puts all but
$C l_X^2$ singular slots of the time double above
$e^{-C l_X T}$, by the two equal lists of $b_X$ in
$2D_{XX}$. The others are above $e^{-C N T}$ on the
observation event. This applies separately to each allowed
width, since the projection argument there uses only that
slab. Above $2N^{-K}$ the mass replacement costs at most
$CN^{-16}$ per slot. The total log cost of replacing the
exterior weights by their massless values is therefore at
most
$$
   C[1+HLT+ N^2 L T],
$$
using $\sum_{X\ {\rm exterior}}l_X^2\le NL$.
In box collar (6) take the actual individual count ceiling
in place of $2H$, which is allowed by circle (4) at the
same Fourier threshold. Their internal integrals then
cost at most
$$
       Z_0^{\sum_{X\ {\rm exterior}} l_X/N}
                            \exp[C(q_0 N^3 T^2+HT)] .
$$
On unselected cells use box pressure (1) with ceiling
$h_\Lambda$. On selected cells use box collar (4).
Every unselected cell contributes the bulk term
$l^7P_N(0,\beta)$ and log error at most
$C(l^6T^2+h_\Lambda lT)$. Each selected one has the same
bulk term with error at most $C(l^7+l^6T)$.
These integrations enlarge the original event to a
product of individual support, observation and count
conditions **after** bounding the coupled weights.
The list of counts at each cell has at most $192V+1$
choices. Thus the log number of lists is at most
$CT$ times one plus the total number of cells and slabs, including the
choice of $H$. Keep (5) on every list being summed.

The bulk exponents sum to $\log Z_0$ by the exact volume
partition. Combining (3), (5), (6), the exterior count,
and the initial $m^{-r/2}$ gives
$$
 \int_{\mathcal U} p^{[r]}
       \exp\left[c\sum_{\substack{f\in F\\\mathrm{faces}}}
        (\beta E_f+s_f^{-1})-C H N^{4/7} T\right]d\mu_\beta
   \le Z_0\exp\{C[V^{6/7}M^{1/7}T^3+rT]\}.                          \tag{7}
$$
In the exponent on the left the negative cost pays the
count on each list before summation. The exception was
already bounded without this cost.

The log number of choices of $F$ at fixed $M$ is at most
$M\log(6eV/M)\le C V^{6/7} M^{1/7}$ by boundedness of
$x^{6/7}\log(6e/x)$ on $0<x\le6$. Use exponential Markov
in (7) adding this cost and $\log(6V)+z$ to the threshold.
This proves (1). Since $N^{(4+20)/7}=V^{6/7}$, taking the
first $j$ inverse margins in decreasing order gives at
rank $j$ a value bounded by
$C[T^3(V/j)^{6/7}+z/j]$ under the stated count condition.
Summing the $p$-th powers proves (2) by the integral test,
with the single harmonic log at equality.

[Exact checks](check_overlap_sparse_collar_dec20.py) test
the adaptive rectangles, disjoint groups, boundary costs,
rectangular intertwining, singular counts and powers. The
integral estimate uses the cited analytic inputs. It leaves
the probability of the spectral restriction and the full
physical source integral open.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
