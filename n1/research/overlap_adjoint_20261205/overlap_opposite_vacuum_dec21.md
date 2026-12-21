# Paying for separated low chiral planes in the original overlap vacuum

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18 at B08.5, D01 and D02.
Li Botao, operator. OpenAI Codex GPT-6 /root, 21 December 2026 UTC.
Input [opposite marks (1)–(6)](overlap_opposite_marks_dec21.md)
at **b8f60cd9240b955e0d3c3b94f8d1313e81858fca**.

## 1. Which profiles have to meet

Take the thermal half overlap, physical singular heights, $P,Q$,
$p_{\rm hard}$ and $N=32b$, $V=N^4$ of opposite marks §1. Use
one original Majorana power, the original gauge measure $d\mu_\beta$
with its smooth convolution, $\beta=3\log N/\pi^2$ and
$Z_0=\int p_0\,d\mu_\beta$. Use the two global tests
$$
  \sum_{\substack{f\\\mathrm{faces}}}(1-\operatorname{Tr}U_f/2)
        \le C_E V/\beta,\qquad
  \operatorname{Tr}J^2\le C_0N^2,\qquad
                J=(1+(2N\gamma D)^2)^{-1/2}.
$$
Write $2h=4k$ for the absolute index. The two low chiral
spaces have quaternionic dimensions $q+h,q$. Put the larger
one first, choosing either order at equality. Omit just the
$2h$ forced complex zeros, and let $\sigma_1\le\cdots\le\sigma_q$
be the remaining singular values in $P$, once per quartet.

Choose $0\le j\le q$. Use the first $j$ quartets and the forced
zeros as one subspace, called the active space below. Its
chiral dimensions are $j+h,j$. Denote its projection by $P_a$.
Use $\sigma_0=0$ and omit all lower tests on $\sigma_{j+1}$
at $j=q$. The cuts below ensure that $P_a$ is determined even
at accidental zeros. Choose $0\le d\le j$ with $j-d$ even.
We use
$$
                m=\frac{j+h-d}{2}+\frac{j-d}{2}=j-d+k
$$
charge marks, with $m\ge1$. The first group has kernel chirality
opposite to the first active plane, the second opposite to the
second plane. Thus the net change cancels the original index.

At a site $z$ use $C_z=\sqrt V P_z|_P$ in its original site
frame. Use the two frozen [template maps (2)](overlap_charge_template_dec19.md)
at **6920500e747efa58857c53b24ca2fb2ff5355a57**. For each mark
take its site-sum map $M_z$ in an independently rotated color
frame with normalized Haar law. On $m$ independent sites with
uniform counting probabilities, form the matrix $U$ with the
$m$ column blocks
$$
                         P_a C_z^* M_z .
$$
Here $P_a$ acts in the low coordinates. Use the following
test for fixed $\epsilon>0$. With probability at least
$\epsilon$ over these sites and rotations require all three
conditions together.

1. At every chosen site $\|C_z\|_{\rm HS}\le1/\epsilon$.
2. $\sigma_{\min}(U)\ge\epsilon$ on its $2m$ quaternionic
   input columns.
3. In the active space the orthogonal complement of the
   columns has dimensions $d,d$. For every opposite pair
   $u,w$ of unit columns in these two remaining planes require
   $$
      \#\{x: V|u(x)|\,|w(x)|\ge\epsilon\}\ge\epsilon V .              \tag{1}
   $$

For $d=0$ the last test is empty. For instance at $j=2$,
$h=0$, $d=0$ it suffices that each active chirality separately
have two independent evaluations of size at least
$\epsilon/\sqrt V$ in least singular value at $\epsilon V$
sites. The two site sets can be disjoint. Indeed one may discard
fewer than $\epsilon V/2$ sites for large $\|C_z\|_{\rm HS}$
by its bounded mean square. Template §5 supplies uniformly
invertible projections at each retained site. Continuity on
the bounded set gives an open ball of rotations of uniformly
positive measure. Reduce the test constant accordingly.
More generally one may fill the columns in pairs by the same
triangular argument as [charged comparison §2](overlap_charge_vacuum_dec19.md)
at **1c497aa4d5a6e29dabd3eddebb4752649cf663ba** in each
chirality separately. The stated test only needs a positive
fraction of successful joint choices.

## 2. Estimate

Let $\mathcal A$ impose the tests above and either of the
following spectral restrictions. Constants other than $N$
are fixed throughout.

* For $0<\kappa<1/2$ and any fixed $C_1,c_1>0$, take
  $$
          \sigma_j\le C_1 N^{-4+\kappa},\qquad
          \sigma_{j+1}\ge c_1 N^{-4+3\kappa}.                        \tag{2}
  $$
* For $d=0$ one may instead take
  $$
         \sigma_j\le c/\sqrt V,\qquad
         \sigma_{j+1}\ge C(\sigma_j+V^{-1})                          \tag{3}
  $$
  with $c$ sufficiently small and $C$ sufficiently large
  depending on the other fixed tests.

Choose $A_*<2\pi^2$ strictly above the Wilson deficits of
both templates. For every $0<\delta<6-3A_*/\pi^2$ and all
sufficiently large cutoffs,
$$
 \boxed{\displaystyle
    \int_{\mathcal A} p_{\rm hard}
         \prod_{\substack{j<i\le q\\\mathrm{quartets}}}\sigma_i^2
          \,d\mu_\beta
             \le C_{\delta} N^{\,8d+(10-\delta)m} Z_0 .}             \tag{4}
$$
This deletes **all** active slots. No lower bound, splitting
or spacing within them is used. There is no path test in (4).
For $j=q=2$, $h=d=0$, this bounds the hard integral by
$C_\delta N^{20-2\delta}Z_0$ even though the input and output
are both neutral. The strict gain will be used after the
physical row factors.

## 3. Placement count at the stronger transition threshold

Require the clean boxes, rooted frames and the polynomial
column bound of [image counting (1)](overlap_charge_multiplicity_dec19.md)
at **05d517c9f235280c743d980f2d556214b299e2af**. This loses
an arbitrarily small fixed fraction of all sites for sufficiently
large thresholds and $N$. Indeed
$\|D_h^{-1}\|_{\rm HS}^2\le C N^2\operatorname{Tr}J^2\le C V$,
the sixth-power weight is summable, and $\operatorname{rank}P$
is fixed. For the clean boxes use the deficit test as in charged
comparison §2. Root each local gauge at the selected site.
A thermal sign change moving the seam away acts on its limiting
columns by at most a common site sign, absorbed by the
corresponding marked basis.

If $d>0$, use (1) to select a fixed number $l$ of additional
two-link marks, one for each member of a sufficiently fine
finite net of opposite unit pairs of the remaining planes.
Use [cluster opening §§2–4](overlap_cluster_opening_dec19.md)
at **5bb1faa2b6ad9820250b449cc80192ee849645d4**.
For each net pair there are at least $c' V$ placements with
a raw mixed derivative of the scaled Schur correction having
tested quaternionic norm at least $c'>0$. That proof uses the
full $P$ for the upper tests, and the lower evaluation only
for the particular pair. A linear combination within $P$
still has pointwise rescaled residual at each fixed offset
bounded by $C_x/N$ by the polynomial column test. The same
free local limits and choice of a single fixed link separation
therefore apply. Specify all six raw coordinates at each
two-link mark in the rooted frames. At $d=0$ use $l=0$.

The retained tuples have counting measure times rotation
probability at least $c'' V^{m+l}$ before the mutual tests.
Discard center distances below $N^{1/2}$ at cost $O(N^{-2})$
in fraction. For the ordered hard transitions,
$$
  \sum_{\substack{z,y\\\mathrm{site\ pairs}}}
        \|B_zD_h^{-1}B_y\|_{\rm HS}^2
       \le C\|D_h^{-1}\|_{\rm HS}^2\le C' V .
$$
This uses $\sum_{z\ {\rm sites}} B_z^2\le C1$. At threshold
$A/\sqrt V$ the discarded number of ordered pairs is at most
$C' V^2/A^2$. Take $A$ large after fixing the net and use the
union bound over the fixed number of pairs. A positive fraction
of tuples still qualifies for opposite marks (1), even with
the choices of residual planes depending on the first $m$
centers and rotations.

## 4. Removing the larger paired heights

Use opposite marks (5)–(6) with its exact elimination.
In the low space split $P_a$ from the remaining quartets.
The columns of $U_N$ projected to $P_a$ have uniformly
bounded inverses on their images by opposite marks §5 and
test 2. This follows by compactness, since on every convergent
subsequence their limits are the tested columns times invertible
matrices on each mark. Their actual ranges, in the limit, are
the tested ranges. Write $W_N$ for these projected columns.

If $j<q$, put $r=(V\sigma_{j+1})^{-1}$, and otherwise put
$r=0$. In (6) of opposite marks the block on $P-P_a$ equals
$V D|_{P-P_a}$ plus a bounded correction. For $r$ sufficiently
small it has inverse norm at most $2r$ and absolute determinant
at least
$$
              c\prod_{\substack{j<i\le q\\\mathrm{quartets}}}
                                     (V\sigma_i)^4 .                 \tag{5}
$$
Factor out the unperturbed normal block on the left and use
the least singular value of identity plus the remaining
perturbation. In (2), $r\le c_1^{-1}N^{-3\kappa}$, and in
(3), $r\le 1/C$. The off-diagonal low blocks come only from
the bounded correction since $P_a$ reduces $D$. Elimination
therefore leaves
$$
 \begin{pmatrix}
   V D|_{P_a}+P_a F_N(t)P_a+O(r)&-W_N+O(N^{-1}+r)\\
   -W_N^*+O(N^{-1}+r)&O(N^{-2}+r)
 \end{pmatrix}.                                                      \tag{6}
$$
All estimates hold on the small real cube. We prove that
the mean of the absolute determinant of (6) to power $1/2$
is bounded below by a positive constant, interpreting the
mean as evaluation when $l=0$.

For (3), $W_N$ is square and uniformly invertible.
The two off-diagonal blocks retain bounded inverses upon
choosing $C$ large. After exchanging block columns, the
relative Schur error in the second diagonal block has norm
at most
$$
      C_2 (N^{-2}+r)(1+V\sigma_j)
                \le C_2 (N^{-2}+c+1/C).
$$
The constants in the placement and coupling bounds were
fixed before $c,C$. Choose $c$ small and $C$ large to put
this below $1/2$. This proves the assertion in (3).

## 5. Residual directions at arbitrary internal spacings

For (2) write $T_N$ for the chiral odd part of $V D|_{P_a}$.
It is skew adjoint by chiral Hermiticity. The even part has
norm $V\sigma_j^2\le C_1^2 N^{-4+2\kappa}$ by the circle
identity. Here $\sigma_j=0$ if there are only forced zeros.
Set $\Pi_N$ equal to the orthogonal projection in $P_a$ onto
$\ker W_N^*$. This is a chiral subspace with $d$ quaternionic
lines of each chirality. Add the second block row of
(6) to its first with left multiplier $T_NW_N(W_N^*W_N)^{-1}$,
then add its second block column to its first with right
multiplier $(W_N^*W_N)^{-1}W_N^* T_N\Pi_N$.
These determinant-one operations leave, up to an error
tending to zero in operator norm,
$$
       \begin{pmatrix}
        \Pi_N T_N\Pi_N+P_aF_N(t)P_a &-W_N\\
              -W_N^*&0
       \end{pmatrix}.                                                \tag{7}
$$
Indeed the first addition cancels $T_N(1-\Pi_N)$, the
second cancels $(1-\Pi_N)T_N\Pi_N$. The error is bounded by
$$
 C\left[N^{-4+2\kappa}+(1+N^\kappa)(N^{-1}+r)
                     +(1+N^{2\kappa})(N^{-2}+r)\right]=o(1).
$$
There is no assumed rate at which the local columns converge.

In the residual coordinates put $T=\Pi_N T_N\Pi_N|_{\Pi_N}$
and $R=(1+T^*T)^{-1/2}$. Multiply just these input columns
by $R$, whose determinant modulus is at most one. All entries
are now bounded, and the error still tends to zero. Along a
subsequence take converging paired frames of both residual
planes, $W_N$, $R$ and $TR$. Write $R_0,T_0$ for the last
two limits. They satisfy
$$
 T_0^*=-T_0,\qquad T_0\gamma=-\gamma T_0,\qquad
 R_0\gamma=\gamma R_0,\qquad R_0 T_0=T_0 R_0,\qquad
                        T_0^*T_0+R_0^2=1 .
$$
The two matched off-diagonal blocks in (7) are invertible
between the mark coordinates and the column space. Expanding
the limiting determinant along the last block rows and then
the mark columns leaves, up to a nonzero factor, the determinant
on the residual space of
$$
                          T_0+\Phi(t)R_0,                            \tag{8}
$$
where $\Phi(t)$ is the compressed limit of $F_N(t)$.
Orthogonality to $W_N$ in the active subspace implies
orthogonality to the full limiting columns. Opposite marks
§5 gives skew adjointness, odd chirality and additivity of
the single-copy responses. If $d=0$ this determinant is one.

For $d>0$, the net of §3 gives an open set in the connected
analytic coordinate domain on which, for each opposite unit
pair $u,w$ of residual columns, some derivative of $\Phi$
has $w^*(\partial\Phi)u\ne0$. In detail, on each assigned
mark the mixed derivative lower bound passes to the limiting
response by cluster opening (5)–(6). Its first derivatives
at displacements $\pm a$ on the second link differ in the
tested entry by at least $2ac'-C a^2$. Take $a$ small fixed,
choose the better sign for each mark and then a mesh small
compared with $ac'$ divided by the single-mark derivative
bound. Additivity lets the directions be set independently.
The mesh is chosen using uniform bounds before selecting
the placements. Limits of the finite nets still cover the
limiting spheres since the actual and tested projections have
the same limit. No gap between individual residual singular
values is needed.

Take one chiral block of (8). If everywhere singular on
this open set, choose a point of locally constant maximal
rank and unit right and left kernel vectors $v,w$. Then
$R_0v\ne0$ by the last identity above. Differentiating a
local kernel section gives $w^*(\partial\Phi)R_0v=0$ in
every direction, a contradiction. At a point with this block
invertible the reverse block is also invertible. For a vector
$v$ in the reverse kernel apply the adjoint of the invertible
block to $R_0v$. The result is
$-R_0(T_0+\Phi R_0)v=0$ by commutation with $T_0$. Hence
$R_0v=T_0v=0$ and $v=0$. Real analyticity now gives a nonempty
open set of invertibility in **every** sufficiently small cube
about zero. The chosen trial for the derivative can lie outside
the eventual integration cube. Fatou's lemma for the normalized
determinant modulus to power $1/2$ contradicts any sequence with
mean tending to zero. This proves the uniform lower bound for
(6), since the column normalization only decreased its modulus.

## 6. Original gauge integration

Combining opposite marks (5), the bounded complementary
determinant there, (5) here and the mean lower bound for
(6) gives
$$
      \int p_0(D')\,dt
        \ \ge\ c\, p_{\rm hard}\, V^{-(2j+h)}
                  \prod_{\substack{j<i\le q\\\mathrm{quartets}}}
                                      \sigma_i^2 .                   \tag{9}
$$
Use probability on the fixed small cube. This calculation
never uses an inverse of the incoming low block. Take the
cube small enough that the combined deficit cost is less
than $m A_*$ including the small changes. All affected
convolution factors have a fixed positive lower bound since
the supports are fixed and the incoming links converge to
identity in the local frames. Thus the outgoing gauge density
is at least $c e^{-m\beta A_*}$ times the incoming one.

As in charged comparison §6, use auxiliary independent Haar
site frames on the lattice, requiring accuracy $\beta^{-1}$
to the rooted frames only at the finitely many changed
endpoints. This costs at most a factor $C\beta^{C}$ and
keeps all the limits above. The real cube uses fixed axes,
varying all six coordinates at each two-link mark. At fixed
frames, rotations, centers and coordinates the map consists
of prescribed left multiplications, preserving product Haar.
The tests can be selected measurably by ordered frame pivots
and compact sphere minima. Sum over tuples and integrate the
rotations and frames using product probability. By §3 and
(9) the image integral is at least the left side of (4)
times
$$
                    c\beta^{-C} V^{m+l-2j-h} e^{-m\beta A_*}.
$$
For fixed small centers, frames, rotations and coordinates,
each output has only boundedly many lists of charge centers
by opposite marks (2), including when $k=0$. Each list gives
at most one preimage. Summing the small centers separately
bounds the same integral by $C V^l Z_0$. Since $2j+h=2m+2d$,
the loss in vacuum units is at most
$$
 C\beta^C V^{2j+h-m} e^{m\beta A_*}
     = C\beta^C N^{8d+(4+3A_*/\pi^2)m}
     \le C_\delta N^{8d+(10-\delta)m}.
$$
This proves (4). The comparison is silent on the complement
of the stated spectral and profile tests.

[Exact checks](check_overlap_opposite_vacuum_dec21.py) cover
the two block operations with nonorthogonal columns, determinant
reduction, the quadratic error, singular limits on the reverse
chiral block and the exponents. Uniformity in (4) uses the
analytic argument above.

Signed by OpenAI Codex GPT-6 /root.
