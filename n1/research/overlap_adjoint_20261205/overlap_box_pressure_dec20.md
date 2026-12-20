# A finite-box pressure bound in units of the original massless overlap integral

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18.
Li Botao, operator. OpenAI Codex GPT-6 /root, 20 December 2026 UTC.
Input main **8021e23f148bcda161c884ba27c7fa203cfabd69**.
All local references below are at that commit.

## 1. An internal rectangle

Use the original [gauge weight](gauge_weight.md) $W_\beta$,
$N=32\cdot3^i$, $V=N^4$, periodic gauge and spatial spin,
antiperiodic time spin, the positive Majorana exponent and
the original charge. Take $T=1+\log N$, $0\le\beta\le B T$
for fixed $B$, and sufficiently large $N$. Write $Z_0$ for
the complete massless integral and $P_N(0,\beta)=V^{-1}\log Z_0$.
Keep the full [November overlap, lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
$D=(1+\mathrm{chir}\,\mathrm{sign}(H))/2$. Write
$D_m=m+(1-m)D$, $p_m=|\det D_m|^{1/2}$ and $n_D(u)$ for the
count of singular values at most $u$, with complex multiplicity.

Let $\Lambda$ have spatial sides $d_1,d_2,d_3$ and time length
$l$, all in lattice sites. Take $2d_1,2d_2,2d_3,2l$ dividing
$N$, $d_i\ge4$ and $l\ge C_1 T$ for the constant in
[thermal slabs §1](overlap_cut_slabs_dec19.md). Write
$$
 A=d_1d_2d_3,\qquad
 \Sigma=d_1d_2+d_1d_3+d_2d_3,\qquad k=N^3/A .
$$
Only the internal links of $\Lambda$ are integrated, with
product probability Haar $dU_\Lambda$. Let $w_\Lambda$ be the
product of $W_\beta$ on the internal plaquettes. Reflect the
box across its end link planes in all four directions to
periods $2d_1,2d_2,2d_3,2l$, assigning identity to crossing
links. Use the original spin conditions on this doubled torus.
Write $D_\Lambda$ for the massless operator there and
$p_{\Lambda,m}$ for the corresponding mass-$m$ weight.
These matrices are used on $w_\Lambda>0$. Every new face
is identity or an oriented image of an internal face.

Fix $K\ge 10$ and take the auxiliary mass $m=N^{-K-8}$.
For any integer $h\ge0$,
$$
 \boxed{\displaystyle
 \int_{\{n_{D_\Lambda}(N^{-K})\le h\}}
          w_\Lambda\,p_{\Lambda,m}^{1/16}\,dU_\Lambda
 \le \exp\left\{l A P_N(0,\beta)+
             C\left[(A+l^2\Sigma)T^2+h l T\right]\right\}.}         \tag{1}
$$
The exponent $1/16$ assigns one copy out of the sixteen
reflected boxes. The right hand side uses the **original**
$N^4$ massless partition function with exponent $l A/V$.
There is no full-volume comparison between $Z_m$ and $Z_0$.
The constants depend on $B,K$ and the fixed cut conventions.
A subset on the left can be arbitrary.

## 2. A spatial change of the cuts

For a slab $X$ of spatial period $N$ and time length $l$ let
$XX$ be its time double, with the original antiperiodic seam
and identity crossing links. Partition its spatial sites
into disjoint rectangular cells, using the same partition
at every time. The internal boxes are $\Lambda_i$. Here we
also allow unequal cell sizes. Put
$S=l\sum_{i\ {\rm cells}}\Sigma_i$, where $\Sigma_i$ uses
the three side lengths as above. Assume the joined field
is admitted. We compare
$$
            \bigoplus_{1\le j\le8} D_{XX}
             \quad\hbox{and}\quad
            \bigoplus_{i\ {\rm cells}} D_{\Lambda_i}
$$
after coordinate and spin identifications. The eight copies
on the left are indexed by three spatial reflection choices.
Inside each reflected cell identify the sites and spin frame
by that reflection. On a reflected axis $\mu$ the spin
operation is $\mathrm{chir}\,\gamma_\mu$ as in
[massive cuts §2](overlap_cut_pressure_dec19.md), with
$\gamma_\mu$ the original Euclidean Clifford matrix.
It sends the axis gamma matrix to its negative, fixes the
other gamma matrices and reverses chirality. For a sequence
of reflections take a fixed order. The time double and its
seam agree inside each such cell, including at both time ends.

In particular, in comparing the Hermitian Wilson stencils
first multiply each of the eight by the sign of its reflection
parity, and transform its chirality by that same sign.
This leaves its overlap unchanged and makes the chirality
common after the identification. The stencils then agree
on all internal hops. Their difference has rank at most $C S$
by counting the boundary slots. Both Wilson squares are in
$[1/2,49]$ by [the full gap (2)–(3)](plaquette_low_mode_count.md)
on every summand. The degree $2n+1$ polynomial for the sign
from [massive cuts §1](overlap_cut_pressure_dec19.md) has error
$C(97/98)^{n+1}$. Telescoping all powers puts the difference
in the span of the first $2n+1$ powers of one stencil applied
to the range of the difference. Thus for each fixed $L>0$
the two full overlap matrices differ by a rank at most
$C_L S T$ matrix plus norm at most $N^{-L}$.

By the singular min–max principle in both directions, for
$u\ge0$,
$$
 \begin{aligned}
 8n_{D_{XX}}(u)&\le
      \sum_{\substack{i\\\mathrm{cells}}} n_{D_{\Lambda_i}}(u+N^{-L})
                                                       +C_L S T,\\
 \sum_{\substack{i\\\mathrm{cells}}} n_{D_{\Lambda_i}}(u)
        &\le 8n_{D_{XX}}(u+N^{-L})+C_L S T .                         \tag{2}
 \end{aligned}
$$
For the second inequality, for example, intersect the small
right singular space of the right-hand direct sum with the
kernel of the rank perturbation. The other operator is bounded
there by $u+N^{-L}$. No deletion of zero modes is made in
the comparison of weights. Indeed the circle identity gives
one log contribution $\tfrac14\log(m^2+(1-m^2)u^2)$ at a
massless singular value $u$. Its variation on $[0,1]$ is
$\tfrac12\log(1/m)$ and its Lipschitz bound is $1/m$.
Integrate the two count inequalities or interlace the sorted
lists. With $L=K+16$ the translation error is at most
$C V N^{-L}/m$, bounded uniformly. The rank error is at
most $C S T^2$. Dividing by sixteen proves
$$
 \left|\frac12\log p_{XX,m}
       -\frac1{16}\sum_{\substack{i\\\mathrm{cells}}}
                      \log p_{\Lambda_i,m}\right|
                   \le C S T^2.                                     \tag{3}
$$
The same rank proof works for the full temporal circle
partitioned into time slabs and their separate time doubles.
Use two copies related by time reflection. In each copy move
the spin seam to cuts between slabs. On the opposite copy
the reflected seam can first be put at a cut by a site sign.
Both changes affect only the comparison at the cuts. With
$q$ slabs the rank bound is $C_L q N^3 T$, and the log error
between the whole log weight and half the sum of the doubled
log weights is at most $C q N^3 T^2$. The slab lengths need
not agree. This assertion concerns positive $m$ only.

## 3. Independent boxes with an observable spatial slice

We construct a lower bound for a slab integral from $k$
independent boxes of the size in §1. Write $I$ for the left
side of (1) and assume $I>0$. Bin the internal tangential
bonds on every spatial boundary layer, including tangential
time links, by chord cells of a sufficiently small fixed
diameter $\delta$. There are at most $\exp(C l\Sigma)$
joint bins by compactness of $SU(2)$. Keep a bin of integral
at least $e^{-C l\Sigma} I$.

Place independent fields in this bin in all $k$ spatial
cells of $X$ with reflections on odd cell indices in each
spatial direction. The numbers of cells per axis are even.
Use the same reflections on the link variables including
inversion of backward bonds. Haar measure is preserved.
The two tangential bonds at each join come from the same
reference bond in the same orientation, possibly both
inverted. Keep every spatial crossing link in a fixed small
ball about identity. Faces meeting two distinct joining
planes then have all four links near identity. Other crossing
faces have the two tangential bonds within $\delta$ and
the other two links near identity. Choose both tolerances
so all these plaquettes belong to a fixed compact subset
of the open collar close to identity. The product of the
added gauge factors is at least $e^{-C k l\Sigma}$ by positivity
of the convolution there and positivity of the trace. The
Haar price is also at most $e^{C k l\Sigma}$ in reciprocal
units. This construction uses a bin of positive mass and
independent samples throughout.

We additionally require a fixed positive obstruction to a
parallel adjoint vector on every time slice. At a join
normal to axis 1 choose one base with its positive steps
in directions 2 and 3 in the tangential interior. Use the
two spatial faces in planes 12 and 13 starting at this base.
They share the normal crossing link. Conditional on this link
and the cell interiors, each holonomy still contains its
own independent translated crossing link in the chosen ball.
Its Haar density is bounded by a fixed constant. For any
unit color the probability of displacement at most $\epsilon$
under one of these rotations is at most $C\epsilon^2$, by
the spherical cap area. A net on the color sphere with
$C\epsilon^{-2}$ points, using twice the tolerance, bounds
the probability of **some** common such color by $C'\epsilon^2$.
Choose a fixed small $\epsilon$ and keep the complement at
cost at most two per slice. Different times use disjoint
crossing links. No interior restrictions have been added.

Consequently the smallest spatial color Laplacian eigenvalue
$\lambda_j$ on each slice is at least $c N^{-4}$. In fact a
real unit lowest vector has maximum length at least $N^{-3/2}$.
Its discrepancy along a path of length at most $3N$ is at
most $\sqrt{6N\lambda_j}$ by the quadratic form, and along
a four-link face at most $\sqrt{8\lambda_j}$. If
$\lambda_j<cN^{-4}$, its value at the chosen base therefore
has length at least $N^{-3/2}/2$. Normalizing there contradicts
the two displacements for small $c$. Thus the slab cost
$S_X=\sum_{j\ {\rm slices}}\log^+(1/\lambda_j)$ satisfies
$S_X\le C l T$. The observation estimate
[(3)](overlap_cut_observation_dec19.md), applied over $l$
steps as in [slabs §2](overlap_cut_slabs_dec19.md), gives
$$
                         \sigma_{\min}(D_{XX})\ge e^{-C l T}.        \tag{4}
$$
This lower bound is for the slab double in the comparison.
There is no corresponding lower bound assumed for $D$ on
a full input history.

## 4. Charging the new small singular values

On the slab set just constructed, put $u=N^{-K}/2$ in (2)
with $L=K+16$. Every input cell has its own count at most
$h$, so
$$
                     n_{D_{XX}}(u)\le C k(h+l\Sigma T).
$$
At a singular value $v>u$ the positive change in log weight
from zero to $m$ is at most $m^2/(4u^2)$ by the circle formula.
This costs at most $C V N^{-16}$ over the complete list.
At $v\le u$ it costs at most $C l T$ by (4). With (3),
$$
 \sqrt{p_{XX}}\ \ge\
       \left(\prod_{i\ {\rm cells}}p_{\Lambda_i,m}^{1/16}\right)
       \exp\{-C k[(l^2\Sigma)T^2+h l T]\}.                          \tag{5}
$$
The count added by spatial sewing is essential here. The
individual cell counts alone do not bound the joined count.

Let $\mathcal D$ be the resulting set of spatially periodic
slabs with their internal gauge product $w_X$. It satisfies
the observation restriction in [the circle bound (4)](overlap_cut_circle_dec19.md),
blob **980db8239f21da4b2b85dbbc9026b89f4d9c50db**.
In that bound take $j=\lceil C_K T\rceil$ with $C_K$ large
enough for its threshold $e^{-c_0 j/2}$ to be below $u$.
The count $h_X$ for $b_X$ there is bounded by
$n_{D_{XX}}(u)$, since $2D_{XX}$ up to unitaries has the
two singular lists of $b_X$ and its adjoint. With
$2s=N/l$ that bound reads
$$
       \int_{\mathcal D}w_X\sqrt{p_{XX}}\,dX
       \le Z_0^{l/N}
                 \exp\{C[N^3 T^2+k(h+l\Sigma T)T]\}.
$$
Here and above $C_1$ for the time width is chosen for the
fixed observation and matching constants of that bound.
The extension to $0\le\beta\le BT$ follows from
[cut vacuum §1](overlap_cut_vacuum_dec19.md).
The lower bound for this same integral is
$I^k\exp\{-Ck[l^2\Sigma T^2+h l T]\}$ by §3 and (5).
Take the $k$-th root. Since $N^3/k=A$ and
$(l/N)/k=l A/V$, this proves (1).

[Finite checks](check_overlap_box_pressure_dec20.py) cover
the reflection tiling and orientation, the probe links,
singular interlacing, count and log budgets and volume factors.
The integrated estimate uses the analytic inputs cited above.
It concerns the original massless normalization. It does
not provide an unconditioned estimate on the number of small
singular values.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
