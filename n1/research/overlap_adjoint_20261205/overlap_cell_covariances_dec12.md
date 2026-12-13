# Site-diagonal covariance mixtures for the original transported overlap fields

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap C14, C15 and D01–D02.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026. Input main **a12e81edfbcd431d654f358c5e98c66e9dcae058**.
[Aligned sources](aligned_terminal_sources_dec12.md)
**1f16729e649c301c792d1d18f56cf4205ca50539**.
[Arbitrary rows](overlap_arbitrary_rows_dec12.md)
**58aa2ee6366091a50d1654a9fca5940d8cb8df5f**.

## 1. A reduction of every fixed-resolution word

Keep [the same thermal measure and physical blocking](aligned_terminal_sources_dec12.md)
on $N=32\cdot3^j$, with $0<m\le1$. Allow any fixed
observation period $n=32\cdot3^i$, $0\le i\le j$.
In this note $b=N/n$, so the physical mean at an
observed site is $b^{-1/2}Q_b\lambda$ and the centered
covariance is $-c_b C^{-1}$ with $c_b=(1-b^{-1})/2$.
Use $\nu_J$ of the aligned estimate on this grid,
for an ordered word $J$ of $h$ coordinate fields
$\chi_b$. Its measure variable is the whole set
$W$ of $4n^4$ straight fundamental gauge products.

Let $k$ be a power of three dividing $b$ with
$1\le k\le\log\log\beta$. Use the intermediate
width $\ell=b/k$ and $M=k^4$ children $Y$ inside
each observed cell $X$. At the **actual** fine gauge
field $U$ put

$$
  H=m Q_\ell D_m^{-1}Q_\ell^T,\qquad
  H_X=\frac{1}{3M}\sum_{Y\in X\ \mathrm{children}}
                                   \operatorname{tr}_{\rm color}H_{YY}.
                                                                         \tag{1}
$$

The color trace keeps all four spin coordinates.
Use on site $X$ the skew covariance
$-[c_b1+(bm)^{-1}H_X]C^{-1}$, tensoring the spin
matrices with color identity. Write $K$ for their
direct sum and $K_J$ for restriction to the indicated
ordered slots. Then at all sufficiently large $N$,

$$
 \boxed{\displaystyle
  \|\nu_J-(\mathbb E_m\operatorname{Pf}K_J)dW\|
 \le C_{n,h}(1+(bm)^{-1})^{h/2}
       \left(k^{-2}+\frac{k^{2h+4}}{\sqrt{\log\log\beta}}\right).}     \tag{2}
$$

Here $dW$ is product Haar, the norm is variation mass
and $\mathbb E_m$ uses the original fine thermal law.
In particular by taking the largest power of three
$k\le(\log\log\beta)^{1/(4h+12)}$, the parenthesis
is bounded by $C_h(\log\log\beta)^{-1/(2h+6)}$.
Whenever any observed site has odd multiplicity in $J$,
the Pfaffian on the left is identically zero. Thus
every such raw coefficient tends to zero in variation
at $m=\mu/N$ with fixed $\mu>0$. This includes any
gauge dressing of modulus at most one made from
the observed links. Even words at separate sites
can still correlate through the law of (1).

The right side also tends to zero at fixed degree
on positive trajectories with $Nm\to0$ and
$(Nm)^{-1}=o((\log\log\beta)^\epsilon)$ for every
$\epsilon>0$. This last conclusion concerns the
approximation error and the odd-site vanishing.
The approximating even coefficients need not be
bounded by this estimate on those trajectories.

## 2. Local spin matrices under a single gauge integral

The fine [November overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L63)
has $\operatorname{Re}D=D^\dagger D$ and is normal.
For $P=mD_m^{-1}$ one has

$$
      \|P\|\le1,\qquad
       (1+m)\operatorname{Re}P=m1+P^\dagger P .                    \tag{3}
$$

Indeed at a spectral value $z$ of $D$,
$|m+(1-m)z|^2=m^2+(1-m^2)|z|^2$
and $\operatorname{Re}(m+(1-m)z)=m+(1-m)|z|^2$.
Use $\operatorname{Re}P=(P+P^\dagger)/2$.
Compression by a coisometry and the normalized color
and site averages in (1) give

$$
 \|H_X\|\le1,\quad
 (1+m)\operatorname{Re}H_X\ge m1+H_X^\dagger H_X,\quad
 H_X^\dagger=\mathrm{chir}\,H_X\,\mathrm{chir},\quad
 H_X\,\mathrm{spinJ}=\mathrm{spinJ}\,\overline{H_X}.                 \tag{4}
$$

For the inequality apply (3) to the lifts of any
spin column through a fixed color, child and $Q_\ell^T$.
Projecting back decreases the squared norm, and
averaging squared norms dominates the squared norm
of the average. The equalities use the [original
reality and charge identities](measure_and_chiral.md)
and the real spin-trivial transports. In particular
$H_X^T C=C H_X$, so the covariance in (2) is skew.

For example the top-slot Pfaffian for all observed
sites in the fixed orientation is

$$
           \prod_{X\ \mathrm{cells}}
                 \det\!\left(c_b1+(bm)^{-1}H_X\right)^{3/2}.          \tag{5}
$$

Indeed all spin determinants are positive by (4) and
strict accretivity for $b>1$. The quaternionic symmetry
gives conjugate eigenvalues and even multiplicity
for any real eigenvalue. The determinant of the full
skew covariance is the product of their cubes, since
$C$ has determinant one. The Pfaffian sign follows
by continuous interpolation from zero coefficient
of the $H_X$ term, where the full contact has
Pfaffian $c_b^{6n^4}$ in the even-period orientation.
The joint average of (5) is taken after this product.

## 3. Replacing the intermediate links

Write $W'$ for all the length-$\ell$ fundamental
products on the period-$nk$ grid. Apply the proof
of [the aligned estimate §§3–4](aligned_terminal_sources_dec12.md)
to $2l\le h$ prescribed rows of $Q_\ell$, using
the $m^l$ weight of the arbitrary-row theorem with
no noise and no other dilation. We record the
dependence on $k$ explicitly. For any test
$|f(W')|\le1$ and the corresponding ordered reading
$J_\ell=m^l\langle\prod_{i=1}^{2l}\lambda(q_i)\rangle_{m,U}$
of those rows,

$$
 \left|\mathbb E_m\!\left[J_\ell
                 \left(f(W')-\int f\,dW'\right)\right]\right|
       \le C_{n,h} k^4(\log\log\beta)^{-1/2}.                        \tag{6}
$$

Use the last $L=\lceil\ell\beta^{-1/440}\rceil$
positions in each longitudinal cell, at cost
$\sqrt{L/\ell}$ per row by uniform weight.
Then $p=(\ell/3)^3$ transverse copies and
$k_0=\lceil p\beta^{-1/880}\rceil$ satisfy

$$
  k_0 L/\beta\ge
        V\beta^{-1-3/880}/(27n^4 k^4).
$$

This dominates the required
$C V\beta^{-1-4/880}$ since $k\le\log\log\beta$,
and $k_0 L/(\beta p)\to\infty$. The other hypotheses
in [the arbitrary-row estimate (1)](overlap_arbitrary_rows_dec12.md)
hold uniformly. The telescoping list has $4n^4 k^4$
terms and the loss per term is bounded as in that
proof. This proves (6) also for repeated or overlapping
rows. Translation of the tested locations and rows
in this argument keeps their common origin.

By [the exact composition §3](uv20_exact_blocking.md),
$Q_b$ is the upper average on $W'$ followed, as
matrix multiplication, by $Q_\ell$ on the fine
field. In each of its rows the upper map uses $M$
child positions with coefficient $k^{-2}$ and an
adjoint transport at each one. The sum of the absolute
coefficients of one row in the child basis is at most
$\sqrt3\,k^2$. First expand the original $h$-slot
reading into noise pairings with covariance
$-c_b C^{-1}$ and the remaining $2l$ mean slots.
For the latter apply (6) after expanding each
upper row. The test can include any $|f(W)|\le1$,
since $W$ itself is made of the $W'$ products.
More explicitly, at most $(3M)^{2l}$ terms with
coefficient bound $k^{-4l}$ occur. Their total
price apart from noise and mass factors is at most
$C_{n,h} k^{4l+4}/\sqrt{\log\log\beta}$.
The mass factor is $(bm)^{-l}$ as in (4) of the
aligned theorem.

We have therefore replaced the upper input links
$W'$ in the transports and test by **one common
independent Haar array**, leaving the fine covariance
$H$ in the original gauge law. The error is bounded
by the second term of (2). In this comparison each
mean pairing uses the matrix

$$
                -\frac1{bm}\,Q_k(W')H Q_k(W')^T C^{-1}.             \tag{7}
$$

Here $Q_k(W')$ denotes the upper hierarchical map.
Equation (6) was applied to a full ordered coefficient,
without assuming any independence of separate entries
of the fine inverse.

## 4. Independent rotations within each parent

In the independent array, each parent tree uses
only internal child-grid links. The hierarchy gives
a spanning tree. Initially this is the increasing
tree on each ternary cell. At each subsequent step
a coarse tree bond of length three uses two internal
axis links of its source child-cell tree followed by
one link to the target root. Adding those last links
connects the trees with no cycle, by contraction of
each tree and the coarse tree property. This proves
the assertion by induction with the prescribed paths.

Consequently each nonroot child's transport to its
parent root is independent Haar before taking the
adjoint, by successive translations of the edge
variables outwards from the root. The root transport
is identity. Denote the resulting real color rotations
by $g_Y$, understood to act trivially on spin.
The entire terminal $W$ is independent of these
rotations. Indeed each positive terminal line
contains its own last child bond entering another
parent, disjoint from the internal forest and all
other terminal lines. Conditional on every other
link, the last bonds give independent Haar terminal
products. This also covers winding cycles.

At fixed $H$ put $B=Q_k(W')H Q_k(W')^T$. Its block
between two parent sites $X,Z$ is

$$
     B_{XZ}=\frac1M\sum_{\substack{Y\in X,\ Y'\in Z\\\mathrm{children}}}
                         g_Y H_{YY'} g_{Y'}^T .
$$

We claim with $\mathbb E_g$ for these rotations that

$$
 \mathbb E_g\left\|B_{XZ}
        -\mathbf1_{X=Z}(H_X\otimes1_{\rm color})\right\|_{\rm HS}^2
                                                      \le C/M .     \tag{8}
$$

The diagonal child terms occur only for $X=Z$.
For a nonroot child, $\mathbb E_g g_Y=0$ and the
mean of each conjugated color matrix is its trace
times $1/3$ times identity, by invariance under all
rotations. Indeed signed half turns kill the
off-diagonal entries and axis permutations equalize
the diagonal. These independent centered deviations
after subtraction of the mean have squared sum in
expectation at most $C M$ before division by $M^2$,
since $\|H\|\le1$. The root discrepancy costs $C/M$
in norm.

For $Y\ne Y'$ both nonroots, in the squared sum an
unmatched child index has zero mean. Only identical
or reversed pairs survive. By Cauchy–Schwarz their
contribution before division by $M^2$ is bounded by

$$
      2\sum_{Y\in X,\,Y'\in Z\ \mathrm{children}}
                     \|H_{YY'}\|_{\rm HS}^2\le 24M .
$$

For terms using one root the sum over the other
index has expectation of its squared norm at most
12 for each fixed root and placement by the same
orthogonality and the row or column bound on $H$.
A possible root-root term has bounded norm.
Adding these estimates proves (8).

The Pfaffian on $h$ coordinates of the sum of (7)
and the original noise changes by at most
$C_h(1+(bm)^{-1})^{h/2}$ times the maximum entry
change of $B$ when $B$ is replaced by the indicated
site-diagonal matrix. This follows by telescoping
each pairing product, since both matrices have
norm at most one. By (8) the expected maximum over
the fixed list costs $C_h/\sqrt M$. Taking the
independent terminal gauge average now proves (2).

[Finite checks](check_overlap_cell_covariances_dec12.py)
test the rotated compression, exact forest, charge
sign, mass identity and scale exponents. This gives
a mixture of local Gaussian coefficients for these
transported fields. It does not show a pointwise
diagonal inverse in the physical fine field or
determine the distribution of the mixing matrices.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
