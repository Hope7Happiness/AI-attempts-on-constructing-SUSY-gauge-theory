# Spatial moments that force the transported overlap hierarchy to pure contact

Li Botao (李博滔), human operator. OpenAI Codex GPT-6 /root, analysis and tests.
[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, C14 and C18 at B08.5 and D02.
[Input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/26b129885a391399e506eb9781f6badb5f4d6e26).
Earlier research references below refer to this revision.

The [support argument](augment.md) extends §5 from 228 to every fixed
even order. [Opposite-parity insertion](pairs.md) reduces the right
side to the separated moment at the same order. The
[terminal result](terminal.md) applies this to the complete fixed
grid, and the [localized lower bound](localized.md) rules out the
stronger separated quadratic test.

## 1. The test

Keep the full thermal adjoint half overlap $D$, periodic gauge and spatial
spin, antiperiodic spin time, positive exponent with charge $C$, and
the smooth collar $d\mu_\beta$. Take $N=32b$, $b=3^i\ge3$, $V=N^4$,
$\beta/\log N$ in a fixed compact positive interval.
Use the [ordered tree moment](../overlap_adjoint_20261205/overlap_tree_moments_dec15.md)
of the centered lines $\lambda^T C P_i\lambda/2-1$ with the original
$x_b=2/(b+1)$ per line and massless vacuum division $Z_0$.
A line is one quaternionic coordinate, a pair of complex coordinates.
Write $B$ for the undivided reading, $k$ for the number of lines.
Sum over **all** ordered lists of $k$ fine lines, including every chirality
assignment. Within each assignment the plus lines may be ordered first.
Write $X$ for their physical positions on the unit four-torus.
Repeated identical lines have value zero. The weight $w_N(X)$ is the
minimum over spanning trees of the product of
$t^4(1+\log(1/t))^2$ on edges, with
$t=\max(1/N,\min(1,\sqrt{q_{ij}}))$ and
$q_{ij}=\sum_\mu (2-2\cos(2\pi(X_i-X_j)_\mu))$.
We can also use $t^3$ throughout. Put

$$
 A_k=\frac{x_b^k}{Z_0}\int\sum_{\rm lists} w_N(X) B\,d\mu_\beta,
 \qquad A_0=1.
$$

On any fixed terminal site set let $Q$ be the original transported rows
and $p_k^Q=[x^k]p(xQ^TQ)$ the
[doubled insertion](../overlap_adjoint_20261205/overlap_consecutive_marks_dec13.md).
It sums the same centered readings over unordered terminal subsets.
This follows by expanding the product of $1+x(\lambda^T C P_i\lambda/2-1)$
in the mass polynomial, equivalently by
[centered minors §§1–2](../overlap_adjoint_20261205/overlap_centered_minors_dec15.md)
for each subset. For each fixed even $k\ge2$ and sufficiently large $N$,

$$
 \boxed{\displaystyle
  0\le \frac{x_b^k}{Z_0}\int p_k^Q\,d\mu_\beta
    \le C_k\beta^{-1/220} A_k .}                                      \tag{1}
$$

The same bound holds for each one of its nonnegative terms and for its
absolute integral with any gauge spectator of modulus at most one.
Constants may depend on the fixed terminal grid and the coupling interval.
The [untwisted quartet input](../overlap_adjoint_20261205/overlap_weighted_marks_dec16.md)
implies the odd readings vanish. There is no restriction to a tube or
to invertible configurations. A common positive rescaling on both sides
of (1) cancels. The proof preserves cancellations in **one** line before
taking absolute values in the others.

The [previous position estimate](../overlap_adjoint_20261205/overlap_terminal_density_dec15.md)
could leave a positive upper limit even for bounded tree moments and a
smooth limiting density. Here bounded moments at all fixed orders force
the full terminal algebra to pure contact. In particular the input is
directly a position-space test. No bound on a positive massive partition
quotient or on the total number of low modes is needed for (1).

## 2. One moving line

Fix a field. Use the full kernel inclusions $E_\pm$,
$K=D^+-(1-EE^*)$ and the augmented quaternionic matrix
$T$ of [centered minors (1)–(2)](../overlap_adjoint_20261205/overlap_centered_minors_dec15.md).
Here $D^+$ inverts $D$ on the kernel complement and is zero on the kernel,
and $p_{\rm red}$ retains every positive quartet. With the required
balance of the two chiralities, the reading is $p_{\rm red}|\det_{\mathbb C}T|$.
It vanishes otherwise. With the first plus line varying and all others
fixed on fine lines $Y$, delete the corresponding row of $T$.
If these remaining rows are dependent, all readings vanish. Otherwise
take a quaternionic unit column $u$ spanning their right null space.
Let $c$ be the square root of $p_{\rm red}$ times the square root of the
absolute complex determinant of the remaining rows restricted to $u^\perp$
in orthonormal frames. Split $cu$ into the components on the minus
columns and kernel columns. Call their images under $R_-$ and $E_+$
respectively $z$ and $e$. Then for the varying plus line $r$,

$$
 f_Y=Kz+e,\qquad
 \sqrt{B(r,Y)}=|r^*f_Y|,\qquad |(f_Y)_i|^2=B(i,Y).                 \tag{2}
$$

Indeed complete $u$ to the last column of a unitary, and expand along
that column. The lower rows give $E_-^*z=0$.
When the varying line is minus apply the same argument to the adjoint,
changing block signs as needed. In both cases $K$ maps the opposite
chirality to the moving one, with an immaterial common sign absorbed
in $z$. Formula (2) is a determinant evaluation. Its algebraic extension
to nonorthogonal intermediate rows is used only inside this expansion.

For each fine origin $x$ write $r_x$ for the first transported line.
Let brackets average over all $V$ origins, with the spin seam.
At each site a transported line has coefficient norm at most
$b^{-2}=32^2/\sqrt V$ in each fine coordinate.
Expand the other $k-1$ lines using the subadditivity proved in
[centered minors §4](../overlap_adjoint_20261205/overlap_centered_minors_dec15.md).
Keeping (2) intact gives

$$
 \sqrt{B(R_x)}
 \le C_k V^{-(k-1)/2}\sum_Y |r_x^* f_Y| .                          \tag{3}
$$

Here $R_x$ is the selected list of transported lines and $Y$ runs over
the corresponding ordered fine lists at the remaining slots. In
particular the vectors $f_Y$ are independent of $x$. This last property
would fail if the unmoved slots still contained the varying transports.

## 3. The rank estimate can be used with a position weight

Let $P$ be the average over origins of the full grid projections
$Q_{b,x}^TQ_{b,x}$ and $L$ its projection onto the leading $N^3$
complex eigenvectors, taking entire quaternionic lines at ties.
It may be chosen respecting chirality, since the transports are
spin independent. Write $S=\operatorname{Tr}(LP)$, so
$\operatorname{Tr}P=12\cdot32^4$. In quaternionic column notation
use the paired projector $r_xr_x^*$, bounded by the full grid projection.
Consequently

$$
 \langle\|Lr_x\|^2\rangle\le S,\qquad
 \big\langle|r_x^*(1-L)v|^2\big\rangle
 \le(12\cdot32^4) N^{-3}\|v\|^2 .                                  \tag{4}
$$

Either complex column of a paired vector gives its quaternion norm.
We used the full complex trace as an upper bound. Define
$A=\sum_{i,Y} w_N(i,Y)B(i,Y)$ at this field, for the chosen assignment.
For $\rho=N^{-1/(4(k-1))}$ call a tuple near if any clipped distance
is at most $\rho$. The leaf integration of
[tree moments (5)](../overlap_adjoint_20261205/overlap_tree_moments_dec15.md)
gives uniformly in the first line $i$,

$$
 V^{1-k}\sum_Y w_N(i,Y)^{-1}\le C_k,\qquad
 V^{1-k}\sum_{Y:\,(i,Y)\ {\rm near}} w_N(i,Y)^{-1}
           \le C_k/\log N .                                        \tag{5}
$$

Root the tree at $i$ and sum from its leaves. Each dyadic shell of
radius $2^{-j}$ has normalized count at most $C2^{-4j}$ including
the final mesh shell. Its inverse-weight cost is at most
$C/(1+j)^2$, or $C2^{-j}$ for $t^3$. A minimizing tree can contain
a shortest edge by cycle exchange. Restricting this edge gives the
tail in (5). Three color choices per slot are absorbed in $C_k$.

Split each $f_Y$ entrywise into near and far pieces. For the near piece
use $|r_{x,i}|\le32^2/\sqrt V$ in (3). Cauchy–Schwarz, with one factor
squared equal to $A$ at most, bounds this contribution squared by
$C_k A/\log N$ using (5). For the far piece put $L$ on the first line.
Cauchy–Schwarz in all $i,Y$ gives the squared cost at this origin

$$
 C_k A\, V^{1-k}\sum_i |(Lr_x)_i|^2\sum_Y w_N(i,Y)^{-1}
                 \le C'_k A\|Lr_x\|^2 .
$$

Only the **unprojected** line was bounded entrywise in the near term.
For the remaining far piece use Cauchy–Schwarz in $Y$ alone,
then the second inequality in (4). Its mean square costs at most

$$
 C_k\sum_Y\big\langle |r_x^*(1-L) f_Y^{\rm far}|^2\big\rangle
 \le C'_k N^{-3}\sum_Y\|f_Y^{\rm far}\|^2
 \le C'_k N^{-2} A ,
$$

because $w_N\ge \rho^{4(k-1)}=N^{-1}$ on the far set. The elementary
bound on the square of a three-term sum proves

$$
 \langle B(R_x)\rangle\le C_k(S+1/\log N) A.                         \tag{6}
$$

## 4. Integration with the original coefficient law

Sum the right side over assignments, writing $A_{\rm all}$ for the
resulting weighted sum. Write $p_k=[m^k]\operatorname{Pf}(C[D+m(1-D)])$.
The full unweighted ordered sum is $k!p_k$, by expanding the centered
product on the full fine basis. Equivalently use
[soft minors (1)](../overlap_adjoint_20261205/overlap_soft_minors_dec16.md)
and the kernel selection rule. Pointwise,

$$
 N^{-4(k-1)} k!p_k\le A_{\rm all}\le k!p_k .
$$

The [translated rank bound (1)](../overlap_adjoint_20261205/overlap_volume_rank_dec13.md)
at width $b=N/32$, rank $N^3$, $\epsilon=1$, gives
$\|S\|_{L^{r_b}}\le C\beta^{-1/220}$ in the probability with density
$p_k/\int p_k$, where $r_b=\lceil V\beta^{-1/220}/b\rceil$.
Here $k/2$ is fixed and below the allowed free count for large $N$.
The probability with density $A_{\rm all}/\int A_{\rm all}$ relative
to the former has mean one and maximum $N^{4(k-1)}$ at most. Thus
Hölder bounds its mean of $S$ by
$C\beta^{-1/220} N^{4(k-1)/r_b}\le C_k\beta^{-1/220}$.
Zero coefficients cause no division on an individual field.
The full gauge integral of the transported subset is invariant under
moving the origin by signed translation. Sum (6) over terminal subsets,
apply this comparison and multiply by $x_b^k/Z_0$ to prove (1).

## 5. Removing all exact site coincidences through 228 lines

For this section choose the weight $t^3$. Let $A_k^{\rm sep}$ keep only
tuples of pairwise distinct sites in $A_k$, with $A_0^{\rm sep}=1$.
The mesh may be approached at every positive distance. Then

$$
 \boxed{\displaystyle
 A_k\le C_k\sum_{j=0}^{k/2} N^{-j} A_{k-2j}^{\rm sep},
       \qquad 2\le k\le228,\quad k\ {\rm even}.}                    \tag{7}
$$

The finite order here comes from a uniform local lower bound, not a
truncation of the Majorana field. We first prove that every single-chirality
vector $v$ supported on at most 227 sites satisfies

$$
                         \|Dv\|^2\ge \|v\|^2/2000 .                 \tag{8}
$$

Use [WilsonFrame.H0 and H, lines 20–51](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L20-L51)
and [Safe.polar_square, Safe.polar_star and overlap, lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63).
The safe kernel diagonalizes with signs squaring to one. Thus
$D=(1+\mathrm{chir}\,\mathrm{sign}(H))/2$ and $2D-1$ is unitary.
The [adjoint extension §2](../november_majorana_transfer_20261201/adjoint_full_operator_audit.md)
gives $H^2\ge1/2$ and $\|H\|\le13$ under the collar with just the thermal
spin seam. For unit $v$ of chirality $\sigma=\pm1$, let $a(y)=\|v(y)\|$,
and let $J$ be ordinary scalar adjacency restricted to the support.
The gamma differences anticommute with chirality. The hopping inner
products are bounded in modulus by the products of site norms, so

$$
 \langle v,\sigma H v\rangle
 =3-\sum_\mu \operatorname{Re}\langle v,T_\mu v\rangle
 \ge 3-\tfrac12\langle a,J a\rangle .
$$

The torus is bipartite, hence a nonzero extreme eigenvalue occurs with
its negative. All 26-step closed walks lift to closed walks in four
dimensions since $N\ge96$. Summing over 13 positive and 13 negative
steps with the same axis counts gives

$$
 2\|J\|^{26}\le\operatorname{Tr}J^{26}
 \le 227\binom{26}{13}
  \sum_{n_1+\cdots+n_4=13}
   \binom{13}{n_1,n_2,n_3,n_4}^{\!2}
 =227\cdot349019710593278412800 < 2(37/5)^{26}.
$$

The scalar estimate is independent of color and the seam. Therefore the
expectation of $\sigma H$ exceeds $-7/10$. The spectral weight of
$\sigma H$ on the positive axis is
$(1+\langle v,\sigma\,\mathrm{sign}(H)v\rangle)/2=\|Dv\|^2$.
Bounding $\sigma H$ on the other axis by $-1/\sqrt2$ yields
$\|Dv\|^2>(1/\sqrt2-7/10)/(13+1/\sqrt2)>1/2000$, proving (8).

Now fix $Y$ as in (2) and let $S_Y$ project onto its occupied sites
in the moving chirality. Since $D K=1-EE^*-D$, $De=0$ and
$E^*z=0$, we have $D f_Y=(1-D)z$. Both $D$ and $1-D$ are contractions.
The squared norm of the $j$th opposite-line component of $z$ is exactly
the smaller $B$ with the moving line and that partner deleted. Indeed
insert a unit row at that partner column into the deleted-row matrix.
Expansion in the last null direction gives the component magnitude
times the common factor, and expansion on the unit row leaves the
smaller augmented minor. When the remaining rows are dependent, take
$f_Y=z=0$ and use the upper bound by the same nonnegative sum.
Consequently (8) gives

$$
 \begin{aligned}
 \|S_Y f_Y\|^2
 &\le 2000\|D S_Y f_Y\|^2\\
 &\le4000\left(\|(1-S_Y)f_Y\|^2+
       \sum_{j\ {\rm opposite\ in}\ Y} B(Y\setminus j)\right).
 \end{aligned}                                                       \tag{9}
$$

If the original balance fails the left side of the corresponding
reading inequality is zero. A minus moving line gives (9) by adjunction
as in (2). This step uses a restriction of the input of $D$, never an
inverse of a spatial subblock.

For fixed $Y$ the weight at **any** occupied site is exactly
$N^{-3}w_N(Y)$. A new copy can be joined by a shortest edge. Conversely
a minimizing tree may be taken to contain the duplicate edge and
contracting it leaves a tree on $Y$ of the remaining cost.
At any new site $y$ the weight is at least
$2^{-3(k-2)}N^{-3}w_N(Y)$. To see this, remove the vertex $y$
in a minimizing tree, keep its shortest incident edge for the lower
bound $N^{-3}$ and reconnect the other neighbors to that nearest
neighbor. The clipped distance obeys the triangle inequality, so
each new factor is at most eight times the old one.

Group weighted ordered tuples by the number of repetitions
$k-\#\{\text{occupied sites}\}$. For each group of positive count,
sum (9) times $N^{-3} w_N(Y)$ over the choice of a repeated slot
and over $Y$. Every tuple in that group is charged at least once.
The first term on the right has one fewer repetition, at a cost
bounded in terms of $k$ by the preceding tree comparison. In the
second term $w_N(Y)\le w_N(Y\setminus j)$ by extending a minimizing
tree with an edge of cost at most one, also using weight one for
zero or one remaining slot. Summing the deleted partner costs at most
$6V$ choices. In physical units this gives

$$
 6V N^{-3} x_b^2\le 6\cdot64^2/N .
$$

Iterate by repetition count to obtain
$A_k\le C_k(A_k^{\rm sep}+N^{-1}A_{k-2})$. Induction on even $k$
gives (7). The proof keeps exact contacts, with a controlled contribution
from the lower orders. The number 228 is a sufficient order for this
walk estimate. No sharpness claim is made.

## 6. Consequences for separated distributions and the full source norm

The first implication below uses a stronger hypothesis than needed.
The [later obstruction](min_distance.md) excludes that ordinary
hypothesis for four or more lines. The [tree-coordinate test](forest.md)
retains the conclusion with three derivatives per edge.

Let $\Delta$ be the union of pair diagonals. Suppose for every even
$2\le j\le k\le228$ that the **unweighted** ordered measures at strength
$x_b$ in §1 admit a uniform bound $C_j\|F\|_{C^3}$ on smooth tests
supported off $\Delta$. The support gaps in this hypothesis may be
arbitrarily small with one common constant. By the
[contact order criterion (1)](../overlap_adjoint_20261205/overlap_contact_order_dec15.md),
their integrals off $\Delta$ with weight $\min_{a<b}q_{ab}^{3/2}$
are bounded. There the $t^3$ tree weight is bounded above by this
function, by putting a shortest edge into a tree. Thus (7) and (1)
give $O_k(\beta^{-1/220})$ for the integrated terminal coefficient
at order $k$. In particular a positive lower limit for this coefficient
requires that some separated $C^3$ norm through order $k$ grow at
least as $c_k\beta^{1/220}$ along each sufficiently large cutoff
(the maximizing lower order may vary).

At arbitrary order use (1) directly. If all $A_k$ through the full
fixed terminal degree are bounded, apply
[all-weight supremum (4)](../overlap_adjoint_20261205/overlap_all_weight_supremum_dec13.md).
Writing $T$ for the full integrated doubled insertion divided by $Z_0$,
the excess above the contact in the original absolute exterior norm
is bounded by $\sqrt{(T-1)(T+1)}\le C\beta^{-1/440}$, uniformly over
the nonnegative site weights. Growth $A_k\le C_k\beta^{1/220}$ still
gives boundedness. The constant depends on the fixed grid. The
separated result through 228 lines by itself does not cover the top
of the $32^4$ grid. Uniformity of these physical position moments on
the actual trajectory, and separate renormalization of composite fields,
remain open. This does not establish C14.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
