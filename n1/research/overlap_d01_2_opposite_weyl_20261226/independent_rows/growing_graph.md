# A shrinking measured grid with Borel row coefficients

This is an analytic consequence of two pinned estimates in the
[common zero-mass AP experiment](README.md). It does not use the
mass predictions of PR 600. Its purpose is to permit dependence on
a **growing** graph at the two-row spectral cut, without first
expanding every measured gauge coordinate. Compare
[family (3)–(4)](../../overlap_adjoint_20261205/overlap_mixed_family_dec25.md)
and [the earlier path estimate (3)](../../overlap_adjoint_20261205/overlap_spectrum_paths_dec25.md).
The latter uses deterministic row data and the vanishing of all
unmatched roots. Here many or even all roots can be observed.

## 1. Statement and physical units

At fixed physical period $d$ use fine side $n=d/a$, the selected
depths $N$, the unmodified fitted $\beta_{\rm bare}$ and the original
gauge product $d\mu$ from the packet. Use a common grid of ternary
width $H\le n/32$ in fine sites. Write $S$ for the union of its
straight lifted grid edges, including all fine vertices along them.
Thus at least three coordinates of points of $S$ are multiples
of $H$ modulo $n$. Permit in the following row data **arbitrary
bounded Borel functions of all the links on those edges**. This
includes the measured grid, coarser products, Wilson paths on the
graph and their joint repetitions. No observation of a link
outside these edges is allowed in the data of the first row.
The transports themselves still use all their original links.
The final spectator in the absolute estimate may depend on
everything.

Use disjoint cells at each ternary width $1\le h\le n/32$.
At $y$ in the cell with root $X$ let the row before the physical
$\sqrt a$ be
$$
 f_{h,y}=h^{-2} w_{h,X}\,b_{h,X,y}(U|_S)R_{h,X}(y),\qquad
 \|b_{h,X,y}\|\le1,\qquad \sum_{h,X}|w_{h,X}|^2\le1.                \tag{8}
$$
The envelopes $w_{h,X}$ are deterministic. $R$ is the prescribed
signed real adjoint transport back to the root. Use the actual
ordered digit paths. The proof works also for a fixed choice
of coordinate-monotone paths inside each cell. It makes no
change of path in the measured theory. Restrict to one chirality
and set $f=\sum_h f_h$ in fine coordinates. Let $J_*$ count
the widths present. For a noisy measured tag at spacing $u_h=ah$
the actual row $u_h^{5/2}h^{-1/2} F_{h,X}Q_h$ has
$w_{h,X}b_{h,X,y}=u_h^2 F_{h,X}$, constant within the cell
before transport. Thus a sufficient cost is the square root
of $\sum_{h,X}u_h^4\sup\|F_{h,X}\|^2$. Keep also the original
$u_h^5$ budget for noisy rows. Only noiseless profiles may vary
within the cell. The norm used here takes the envelope **before**
the sum. A bound on the random sum alone is weaker.

With $\epsilon=10^{-9}$, $\theta=3-2\epsilon$, $p=2\theta-4$,
$\lambda=(4-p)/2=1+2\epsilon$, put
$$
 R=\lceil a^{-1/50}\rceil,\qquad
 \varphi=\min\{1,(R/H)^3\},\qquad
 \mathcal B_\alpha=C_d\, a^{1-1/2000}\sqrt{J_*}
                     (R^\lambda+\varphi^\alpha n^\lambda).
$$
After the period-dependent onset,
$$
 \boxed{\quad a\sqrt{\mathcal M(f)}\le\mathcal B_{1/2}
     \quad\text{and if all } h\ge H,\quad
           a\sqrt{\mathcal M(f)}\le\mathcal B_{1}.\quad}            \tag{9}
$$
Here $\mathcal M$ is the integral of the first mass coefficient
in [polarized mass (5)](polarized_mass.md), **including** all
four-zero-slot terms with either orientation of the complementary
line. The result applies to the actual bare mass zero without
choosing a mass window. At fixed $d$ the constants may depend
on its vacuum deficit. No bound uniform in the volume at fixed
cutoff is asserted.

For example take $H$ the first ternary width above $a^{-1/2}$.
At all late cutoffs it divides $n$. In the order of absolute
values of [polarized mass (6)](polarized_mass.md) the total variation
against **any** opposite row $\sqrt a\,g$ with
$\mathbb E_0\|g\|^2\le1$ is at most $C_d a^{71/100}$. If
both rows obey (8) the variation on every subset of
$0<c\le a\delta$, $0\le a\delta\le1/2$, is at most
$C_d\delta a^{142/100}$. If all widths in both rows are at
least $H$, the two exponents can be replaced by $97/100$
and $194/100$. These statements include sharp, irregular and
link-dependent partitions. Indeed $J_*=O_d(1+\log(1/a))$,
$\varphi\le C a^{1.44}$ and $n^\lambda=d^\lambda a^{-\lambda}$.
The loss $1/2000$ and the logarithm fit in the quoted powers.
There is no variation estimate here for a derivative of a
spectral projector.

## 2. The two imported estimates

All citations in this calculation refer to the immutable
[pin list](source_blobs.json). The gauges and signs in both
estimates are those in [AP measured §2, items 1–3](../../overlap_adjoint_20261205/overlap_ap_measured_dec25.md).
We give the specialization because the placement of the absolute
value in the second estimate is essential.

* For rows of norm at most one at $y,z$ and any coordinate
  line $e$ at $x$, polarize $P(f,e)$ in the first line.
  On the stated sequence,
  $$
   Z_0^{-1}\int |P(f_y,f_z;e)|\,d\mu
       \le A(1+\rho(x,y))^{-\theta}(1+\rho(x,z))^{-\theta},          \tag{10}
  $$
  with $\rho$ periodic maximum distance and $A\le a^{-1/1000}$
  after delay, allowing fixed enlargements. This uses
  [rows (2),(4)–(5)](../../overlap_adjoint_20261205/overlap_spectrum_rows_dec25.md)
  also for a same-sign $e$. For clarity, positivity and the trace
  of the line form at $y$ bound each diagonal value by twice
  the sum of its three color lines. Sum also over the three
  colors at $x$. [Sites (1)–(3)](../../overlap_adjoint_20261205/overlap_division_sites_dec24.md)
  allows **either** sign at each site. For the two labels use
  $\omega_j=1$, $C_*=2$, and both lengths equal to the largest
  integer through $N$ with $K b_N L^{l_j}\le\rho(x,y)$ or zero
  if necessary. The cap $L^N=1/(n_0 a)$ and rounding cost fixed
  period factors and powers of $1+x_N$. This gives the squared
  decay at $x,y$. Apply positive polarization and integral
  Cauchy–Schwarz for $y,z$. The same argument works for bounded
  link-dependent row directions and at coincidences. Summing
  (10) over $x$ and the finite coordinate choices gives
  $C A(1+\rho(y,z))^{-p}$ by the two near balls and the
  doubling annuli with ratio $2^{4-2\theta}<1$.
* In an integral of a centered **coordinate** word of length
  four one may keep a path matrix entry traversing many
  separated segments once, with a further bounded multiplier
  depending on their complement. By
  [passage (3)](../../overlap_adjoint_20261205/overlap_division_passage_dec24.md)
  the absolute value **after** the signed integral in vacuum
  units is bounded by
  $e^{C_0V_0} [C5^{13/100} y_N^{\epsilon/2}]^4 y_N^{-b'/32}$
  for $b'$ segments of $M=\lceil C_1\beta_{\rm bare}\log\beta_{\rm bare}\rceil$
  selected bonds per segment. No two share a plaquette. Distinct
  segments and the four word sites must be separated from the
  selected sets as in that statement, by $20a^{-1/100}$.
  Only the selected sets need separation from each other and
  from the word sites. The proof conditions on the complement
  in the **gauge product only**, uses the single-bond adjoint
  contraction and the centered derivative representation (2)
  there, then [bonds (2)](../../overlap_adjoint_20261205/overlap_division_bonds_dec24.md)
  on the undivided word. Complement multipliers are never
  differentiated. Four seams change hop and path signs, which
  are fixed, and the paired local frame changes cancel. The
  [AP transfer](../../overlap_adjoint_20261205/overlap_ap_measured_dec25.md)
  also permits the stronger conditional version. In
  [conditional (3)](../../overlap_adjoint_20261205/overlap_division_conditional_dec25.md)
  take the empty output coordinate of norm one and integrate
  all history laws. Its larger fixed bond spacing, separation
  $30a^{-1/100}$ and constant $K'_0$ at fixed period work below
  as well. The empty output restores the same microscopic word
  because output substitution preserves the empty coefficient.
  This last reading needs no reweighting from one spin law to
  another.

These are dependencies on the repository's local integration
and vacuum construction at its stated scope. No separate
proof of that induction is proposed here.

## 3. Removing the dependence on the number of observed edges

At a single width temporarily absorb $h^{-2}|w_{h,X}|$ into a
deterministic site envelope $l_y$. Its squared sum is
$\sum_X|w_{h,X}|^2$. Split $f_h$ into the part outside the tube
$T=\{y:\rho(y,S)\le20R\}$ and the part in $T$. Use the triangle
inequality of the seminorm $\sqrt{\mathcal M}$, valid by (5).
This split is performed in a proof of a norm, with the original
row restored in the final result.

Consider the outside part. Polarize (5) before summing over the
coordinate at $x$. If $\rho(y,z)\le100R$, (10) summed over $x$
has row and column sums at most $C A R^{4-p}$ in $y,z$.
Apply $2l_y l_z\le l_y^2+l_z^2$ to the symmetric majorant.

Suppose now $\rho(y,z)>100R$. Two different cells have
different roots. If either root is outside $S$, the integral
at fixed $x$ **after summing all three colors** there is zero.
A local gauge rotation at that root leaves the graph links
unchanged, the opposite or same-sign coordinate sum is a singlet
even at that root, and a single unmatched adjoint entry averages
to zero. The centered words transform on every rank. If both
roots lie in $S$, a path to $y$ outside $T$ has length greater
than $20R$. The paths in distinct cells use disjoint bonds.
When the cell is the same, choose the longer of the two paths,
say the one ending at $y$. Its length is greater than $50R$.
Within a cell the taxicab lift distances equal monotone path
lengths and the maximum distance is the periodic one. No point
of the last $6R$ steps to $y$ can be within $10R$ of a point on
the other path. Otherwise its remaining length to $z$ along
the other path is at most $6R+40R$ by comparison of distances
to the common root. The maximum separation of the ends is then
at most $6R+10R+46R$. This is the numerical implication
`no_second_path` in [Lean](MixedRows.lean).

In either case use the stretches $[R,2R]$ and $[5R,6R]$
steps back from $y$. They miss the observed edges, are untouched
by the other transport and stay at least $R/4$ from $y$ and
at least $94R$ from $z$. Their mutual separation is at least
$3R/4$, so one stays more than $R/4$ from $x$. This allows
$x=y,z$ and either sign in (5). Rounding a bond endpoint by
one step does not affect the needed margins.

On this stretch take every $d_L$th bond, with $d_L\ge4$
a sufficiently large fixed integer, in segments of $M$ separated
by gaps of $\lceil 300 a^{-1/100}\rceil$ steps. Take
$b'=\lceil1600\log(1/a)/\log y_N\rceil$. The required length
$b'(d_L M+\lceil300a^{-1/100}\rceil)$ is $o(R)$, since
$\beta_{\rm bare},y_N$ are comparable with $\log(1/a)$.
Also $4+b'\le a^{-1/2000}$ eventually. Monotonicity gives
at least one fourth of path distance as maximum distance.
Expand the polarized integrand into finitely many coordinate
words at $y,z,x,x$. Each uses the chosen transport once, with
the other factors and both Borel profiles fixed on its
complement. Formula (10) alone would not exploit this. The
second imported estimate gives at most
$C_d a^{32}l_y l_z$ after signed integration per $x$, since
$y_N^{-b'/32}\le a^{50}$. The total is at most
$C_d a^{32}n^8\sum l_y^2$ using $\sum l_y\le n^2\|l\|_2$.
This controls the full outside seminorm squared together
with the near contribution. No gauge-dependent spectral phase
has been placed inside the signed cancellation.

For the inside part no passage is required. For every center
and every radius $r\ge R$ the number of tube sites in the
maximum ball is at most
$$
             C\big(r R^3+\varphi r^4\big).
$$
For each possible axis of the grid line the other three
coordinates have at most $C R(1+r/H)$ choices each, and
the free coordinate has at most $C r$. The full ball bound
suffices when $R>H$. This counting holds through the periodic
cut. On doubling shells starting at $R$ the first term of the
weighted sum has ratio $2^{1-p}<1$, and the second is dominated
by the largest scale. Including smaller radii gives
$$
 \sup_y\sum_{z\in T}(1+\rho(y,z))^{-p}
       \le C\big(R^{4-p}+\varphi n^{4-p}\big).                     \tag{11}
$$
By (10) and the same symmetric inequality the inside contribution
to the squared seminorm is bounded by the right hand side of (11)
times $C A\sum_{y\in T}l_y^2$. For $h\ge H$ the fraction of
each cell in $T$ is at most $C\varphi$ by divisibility and
periodicity. Its envelope is constant on that cell. Thus in
this case the second term gains **another** $\varphi$.
In all other cases keep the full squared sum. Take square
roots, add the two parts and sum widths by Cauchy–Schwarz.
The original square budget proves (9).

## 4. A general two-site test on one growing grid

For $h=H$ let $i,j$ denote retained site, chiral spin and color
coordinates. Form the mixed physical reading with a matrix
$M_{ij}(U|_S)$ multiplying the contractions of the two ordinary
coordinates $u_h^{5/2}\chi$ and assume
$$
                 u_h^8\sum_{i,j}\sup|M_{ij}|^2\le1 .
$$
This includes bounded continuous joint profiles times arbitrary
unitary transport on the observed graph up to fixed period and
fiber constants. It imposes no factorization in the two sites.
Group by $j$ and put $u_h^4 M_{ij}$ in the first row of (8)
and a single root coordinate in the second. The $u_h^4$ accounts
for the two copies of $u_h^2$ before the fine $\sqrt a$ factors.
The envelope costs of these first rows have squared sum at most
one. The second rows have cost one each. Apply (6) to each column
and Cauchy–Schwarz to the columns. With $\mathcal B_1$ for one
width the bounds are
$$
 C_d (aH)^{-2}\mathcal B_1\quad\text{on all heights},\qquad
 C_d (aH)^{-2}\delta\mathcal B_1^2\quad\text{on }0<c\le a\delta\le1/2.
                                                                    \tag{12}
$$
These estimates allow a single additional arbitrary bounded
spectator per height outside the whole matrix contraction.
The entries $M_{ij}$ are fixed across heights. In particular
if $H$ is the least ternary width at least $a^{-1/3}$, then
$\mathcal B_1\le C_d a^{93/100}$ and the **low** estimate is
at most $C_d\delta a^{1/2}$. If instead $H$ is the least
one at least $a^{-11/20}$, then $\mathcal B_1\le C_d a^{97/100}$
and even the all-height estimate is $O_d(a^{7/100})$.
The graph sizes grow in both conclusions.

The mixed fine identity and ordinary shared birth have zero
opposite-chirality compression, also across intersecting or
equal cells. Their full matrices and the separate equation
contacts are retained as in the [packet](README.md). A growing
graph estimate on this two-row part does not give a joint
growing-resolution limit of the gauge or noise laws. The
low-only example in (12) does not import a high-energy theorem
for a different class of joint tests.
