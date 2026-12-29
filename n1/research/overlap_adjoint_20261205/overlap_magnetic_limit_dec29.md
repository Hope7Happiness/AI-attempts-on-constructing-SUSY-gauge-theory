# The four magnetic modes and two sources in one short chart

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap, U14–U16. Li Botao, operator. OpenAI Codex GPT-6
/root, proof and formalization, 29 December 2026 UTC.
Input `501d14c3aed56b2aaea064c7df38a146f15f29b4`. [Lean replay](MagneticLimit/README.md).

## 1. Comparison of the missing spaces

Use the reflected adjoint bundle, link and physical Clifford action of
[Reference §§1–2](overlap_magnetic_reference_dec28.md).
Take the positive shift $\epsilon$ in
[PatchChoice](NativeGrid/PatchChoice.lean).
On the unit torus use grids of side $n=4kK$ with $K\ge s.J$ and
$n\ge\mathrm{referenceStart}(s)$, as in
[CellReference](MagneticLimit/CellReference.lean).
The auxiliary spin is periodic. The physical trajectory keeps its four
antiperiodic directions.

For an occupied projection $F$, write $D_F$ for the half-overlap
operator of [Native §3](overlap_magnetic_native_dec28.md).
Its missing space is the intersection of the physical plus space
and the orthogonal complement of the occupied space.
[ColumnControl](MagneticLimit/TileControl.lean) uses the exact kernel
identity, a complex rank four, invariance under the spin partner,
the complement bound $\epsilon/(192n)$, and the following comparison
for some width. With $W$ the transported free word at the reference,
$$
 \|D_F v-Wv\|\le B n^{-2}\|v\|.
$$
For the exact Wilson sign at the reference this holds with
$B=\mathrm{referencePrice}(s)$ by [reference_control](MagneticLimit/CellReference.lean).
For the graph of the terminal occupied space it holds with
$B=|2\,\mathrm{totalPrice}(p.D,W_0)+s.D|$ when the stationary
matrix has bound $W_0$ in [terminal_read](MagneticLimit/CellTerminal.lean).
The width can change between grids.

Let $v$ be a missing vector. For a signed edge $i$ let $T_i$ transport
the shifted column back to its starting site. The elementary exchange
cost is at most $D/n^2$ with $D=\mathrm{centerLoops}(s)$.
Moving $T_i$ through a word of length $l$ costs $lD/n^2$ by
telescoping. By the absolute second moment of the free kernel,
[EdgeWord](MagneticLimit/EdgeWord.lean) and the
[edge estimate](overlap_magnetic_source_dec28.md) give
$$
\begin{aligned}
 \|W(T_i-1)v\|
 &\le (D\,\mathrm{secondMoment}+2B)n^{-2}\|v\|,\\
 \|(T_i-1)v\|&\le \mathrm{firstCost}(D,B)n^{-1}\|v\|,\\
 \|(T_j-1)(T_i-1)v\|
 &\le \mathrm{secondCost}(D,B)n^{-2}\|v\|,\\
 \mathrm{firstCost}(D,B)&=\mathrm{edgeCost}(D)(B+1),\\
 \mathrm{secondCost}(D,B)&=\mathrm{edgeCost}(D)
      (D\,\mathrm{secondMoment}+2B+\mathrm{firstCost}(D,B)).
\end{aligned}
$$
The last estimate uses the edge estimate on $(T_i-1)v$. Expand
each path through its first differences, replacing the reverse
difference by the negative forward difference with the two-step
error. Summing the remainder against the absolute second moment
and using the exact first moment gives
[the bound](MagneticLimit/EdgeResidual.lean)
$$
 \left\|\tfrac12\gamma^\mu(T_\mu-1)v\right\|
 \le (B+\mathrm{secondCost}(D,B)\,\mathrm{secondMoment})n^{-2}\|v\|.
$$
Here $\mu$ runs over the four physical axes and the derivative uses
forward edges.

Compare a coarse side $n$ with side $nm$, $m$ a positive integer.
The [restriction](MagneticLimit/TileSample.lean) reads $m^2 v(mx)$.
Replication assigns $m^{-2}u(x)$ to every fine site above $x$.
Embed a grid column into the common $L^2$ space on the half-open unit
cube by its value times the square of the grid side on each cell.
Thus in the counting norm
$$
 \|\mathrm{cellLift}_n u\|^2
 =\sum_{\substack{x\\\mathrm{sites}}} n^{-4}\|n^2u(x)\|^2
 =\|u\|^2,\qquad
 \mathrm{cellLift}_{nm}\,\mathrm{replicateGrid}
 =\mathrm{cellLift}_n .
$$
Inside a coarse cell a path to a given residue has at most $4m$ steps
and crosses no seam. For each step the difference costs
$\mathrm{insideCost}(s,B)/(nm)$ on unit input, including the
rotation to the chosen frame. Sum first along the path, then in
squared norm over the $m^4$ residues. This gives
[replicate_distance](MagneticLimit/TileClose.lean)
$$
 \|v-\mathrm{replicateGrid}\,\mathrm{restrictGrid}\,v\|
 \le 4m^2\,\mathrm{insideCost}(s,B)n^{-1}\|v\|.
$$

For a coarse edge take the ordered product of its $m$ fine edges.
The base rotation cancels at every interior endpoint and the final
rotation is exactly the coarse seam. The product and the coarse edge
have equal value and first derivative at zero step. Their difference
is at most $\mathrm{tile\_price}(\epsilon,m).\mathrm{choose}/n^2$
by [TileSmooth](MagneticLimit/TileSmooth.lean) and
[TileSeam](MagneticLimit/TileSeam.lean).
In the path expansion the restriction costs $m^2$, the repeated
steps cost $m$ in the first moment and $m^2$ in the remainder.
With the coarse comparison constant $C$, replacing $(nm)^{-2}$
by $n^{-2}$ gives
$$
\begin{aligned}
 \mathrm{sampleCost}(m,D,B)
 &=m^4\,\mathrm{secondCost}(D,B)\,\mathrm{secondMoment}\\
 &\quad +m^3(B+\mathrm{secondCost}(D,B)\,\mathrm{secondMoment}),\\
 \mathrm{transferCost}(s,m,C,B)
 &=Cm^2+s.D\,\mathrm{tile\_price}(\epsilon,m).\mathrm{choose}\,m^2
     +\mathrm{sampleCost}(m,D,B),\\
 \|D_F\,\mathrm{restrictGrid}\,v\|
 &\le \mathrm{transferCost}(s,m,C,B)n^{-2}\|v\|.
\end{aligned}
$$
Apply the coarse complement bound. The distance of the fine lifted
unit sphere to the coarse lifted missing space is at most
$$
 \delta=\frac{\mathrm{compareCost}(s,m,C,B)}n
 =\frac{4m^2\,\mathrm{insideCost}(s,B)
       +(192/\epsilon)\,\mathrm{transferCost}(s,m,C,B)}{n}.
$$
See [TileTransfer](MagneticLimit/TileTransfer.lean) and
[CellTile](MagneticLimit/CellTile.lean).

For $\delta\le1/2$, projection from the first four-plane onto the
second is injective with inverse norm at most $2$. It is onto by
equality of dimensions. The reverse distance is at most $2\delta$.
For the two orthogonal projections $P,Q$ use
$P-Q=(1-Q)P-Q(1-P)$ and take the adjoint of the second term.
For $\delta>1/2$ use the sum of their norms. In both cases
$\|P-Q\|\le4\delta$ by [CellOperator](MagneticLimit/CellOperator.lean).

## 2. Full sequence and kernel

Take the exact projections at sides $n3^j$.
The sum of the successive distances from $j=0$ onwards is bounded by
$$
 \frac{\mathrm{chainPrice}(s,3)}n
 \sum_{\substack{j\ge0\\\mathrm{refinements}}}3^{-j}
 =\frac{3\,\mathrm{chainPrice}(s,3)}{2n}.
$$
For any two admissible initial sides $n,m$, compare both sequences to
$nm3^j$. Each refinement factor is fixed before $j$ increases.
[CellLimit](MagneticLimit/CellLimit.lean) gives one limit $P$ and
for every admitted $F$ with comparison constant $C$,
$$
 \|\mathrm{modeProjection}(F)-P\|
 \le\frac{4\,\mathrm{compareCost}(s,1,C,\mathrm{referencePrice}(s))
             +3\,\mathrm{chainPrice}(s,3)/2}{n}.
 \tag{1}
$$
The norm limit is self-adjoint and idempotent. Once the distance is
less than one, the restrictions of the projections to each other's
ranges are injective. Hence
[the range](MagneticLimit/CellFour.lean) has complex dimension four.

Use the continuum covariant derivative of the reference,
$\nabla_\mu f=\partial_\mu f-i[A_\mu,f]$, and
$\mathrm{continuumDirac}\,f=\gamma^\mu\nabla_\mu f$.
The identity $U_\mu(x,0)=1$, $\partial_t U_\mu(x,0)=-iA_\mu(x)$
gives this derivative by differentiating the transported field
$U_\mu f(x+t e_\mu)U_\mu^{-1}$ at zero. For a twice continuously
differentiable section $f$ with the reference transitions, set the
sample at the cell corner equal to $n^{-2}f(x/n)$.
[CellSlash](MagneticLimit/CellSlash.lean) gives
$$
 \left\|W\,\mathrm{sample}_n f-
       \frac1{2n}\mathrm{sample}_n(\gamma^\mu\nabla_\mu f)\right\|
 \le \frac{C_f}{n^2}
$$
uniformly in width. The comparison bound and the first derivative
bound on the cell interpolation yield
$$
 \|\mathrm{cellLift}_n(2nD_F\,\mathrm{sample}_n f)
                   -\gamma^\mu\nabla_\mu f\|_{L^2}\le C'_f/n .
$$
Each missing vector lies in the left kernel too, by the plus and
occupied projections in [CellOrthogonal](MagneticLimit/CellOrthogonal.lean).
Take the limit along the reference sequence in that identity and in the
complement bound. [CellKernel](MagneticLimit/CellKernel.lean) gives
$$
 P(\gamma^\mu\nabla_\mu f)=0,\qquad
 \|f-Pf\|_{L^2}\le\frac{96}{\epsilon}
                \|\gamma^\mu\nabla_\mu f\|_{L^2}.              \tag{2}
$$
By [CellEssential](MagneticLimit/CellEssential.lean), every $u=Pu$
satisfies the plus condition and
$$
 \|u(z)\|\le \mathrm{referenceCap}(s)\|u\|_{L^2}
 \quad\text{almost everywhere},\qquad
 \mathrm{referenceCap}(s)=\mathrm{pointCost}(D)(\mathrm{referencePrice}(s)+1).
$$

## 3. Identification with all smooth zero modes

The following local regularity argument is an analytic proof.
The Lean statements in (2) use $C^2$ tests and the weak equation.

A square-integrable column on the half-open cube defines a section
almost everywhere by the adjoint transitions. On a ball of diameter
less than one, a smooth compactly supported column extends to a
test by translating it with these transitions. The translates have
disjoint interiors, the central sign acts trivially, and the edge
transformation in Reference §1 intertwines the covariant derivatives.
Changing variables in each translated piece of the unit cube gives
the local weak equation for $u=Pu$. The physical Euclidean
$\gamma^\mu$ are Hermitian and satisfy the Clifford relations. The
connection acts by skew-adjoint color matrices commuting with them.
Consequently the formal adjoint of $\gamma^\mu\nabla_\mu$ on this
ball is $-\gamma^\mu\nabla_\mu$. In local coordinates,
$$
 \gamma^\mu\partial_\mu u=B u,\qquad
 B u=i\gamma^\mu[A_\mu,u].
$$
Here $B$ denotes the local matrix coefficient. It is real analytic.
Indeed the theta series of Reference §1 converges locally uniformly
after complexification of both real coordinates. On each compact
complex rectangle the modulus of a summand with Fourier label $k$
is bounded by $\exp(-\pi k^2/m+C|k|+C)$ for $m=1,2$.
For the conjugate series reverse the Fourier exponent.
On a smaller closed ball of radius $R$, the Cauchy estimates therefore
give $\|\partial^\alpha B\|_\infty\le M L^{|\alpha|}|\alpha|!$
for some finite $M,L>0$, with $\alpha$ a derivative multi-index.

For a compactly supported $L^2$ column $w$ whose distributional
$\gamma^\mu\partial_\mu w$ belongs to $L^2$, Plancherel and
$(\gamma^\mu p_\mu)^2=|p|^2 1$ give
$$
 \|\partial w\|_2^2=\|\gamma^\mu\partial_\mu w\|_2^2 .
$$
The left side uses the Euclidean norm of all first derivatives.
Apply this to a cutoff times $u$ and then to cutoff derivatives
of increasing order. The distributional product rule gives one
additional square-integrable derivative at each step. To track
analyticity, let
$$
 T_j=\sup_{0<t<R}\frac{t^j}{j!}
       \max_{|\alpha|=j}\|\partial^\alpha u\|_{L^2(B_{R-t})}.
$$
For order $j$ use a cutoff equal to one on $B_{R-t}$, supported
in $B_{R-t'}$, with gradient bounded by $4(j+1)/t$, where
$t'=tj/(j+1)$. Such a cutoff follows by smoothing a linear ramp
on the middle half of the annulus. In the Leibniz rule the
multiplicities of terms with $k$ derivatives on $B$ sum to
$\binom jk$. For $j\ge1$, $(t/t')^{j-k}\le e$. For $j=0$ use
the full ball norm. Thus
$$
 T_{j+1}\le 4e T_j+
  \frac{eMR}{j+1}\sum_{\substack{0\le k\le j\\\mathrm{derivative\ orders}}}
                (LR)^k T_{j-k}.
$$
Taking $H=1+2LR+4e+2eMR$ gives $T_j\le H^j T_0$ by the geometric
series. For a smooth cutoff equal to one on $B_{R/4}$ and supported
in $B_{R/2}$ apply the Fourier inversion bound to this cutoff times
$\partial^\alpha u$. Cauchy–Schwarz uses
$\int_{\mathbb R^4}(1+|p|^2)^{-3}\,d^4p<\infty$, so the sup norm
costs at most a fixed multiple of the $L^2$ norms through three
further derivatives. Hence on $B_{R/4}$ these derivatives have
continuous representatives with
$$
 \max_{|\alpha|=j}\|\partial^\alpha u\|_\infty
 \le C\max(1,2H/R)^{j+3}(j+3)!
 \le 48C\max(1,2H/R)^3(2\max(1,2H/R))^j j!.
$$
Taylor's formula on line segments now gives a convergent local
power series with zero remainder in the limit. On chart overlaps
the representatives agree after transport because they agree almost
everywhere. Conversely, every smooth zero mode lies in the range of
$P$ by (2). This identifies the entire weak and smooth kernel. In
particular its complex dimension is four, and a mode vanishing on
a nonempty open set vanishes everywhere by continuation along
overlapping balls.

## 4. The ordered pair

Let $J$ be the antiunitary partner of
[CellPartner](MagneticLimit/CellPartner.lean). It satisfies
$J^2=-1$ and [preserves the range](MagneticLimit/CellStable.lean).
Use an orthonormal frame $x,Jx,y,Jy$. Let
$H_f$ be multiplication by the real profile $f$ compressed to this
frame, and $\tau=\tfrac12\operatorname{Tr}_{\mathbb C}$ as in
[Pair (3)](../mass_gap_20261227/gap_twisted_pair_dec27.md).
For the two tests $f,g$ the limiting reading is
$$
 \mathrm{continuumPair}(f,g,x,y)=(\tau H_f)(\tau H_g)-\tau(H_fH_g).
 \tag{3}
$$
Indeed $J$ commutes with real multiplication. The diagonal
quaternionic entries are $\langle x,fx\rangle,\langle y,fy\rangle$
and the two complex cross entries are
$\langle x,fy\rangle,\langle x,fJy\rangle$.
The other cross entries follow from
$\langle Jx,fJy\rangle=\overline{\langle x,fy\rangle}$ and
$\langle Jx,fy\rangle=-\overline{\langle x,fJy\rangle}$.
Substitution gives exactly the six ordered terms of
[CellPair](MagneticLimit/CellPair.lean).

For every nonnegative continuous $f$ positive on a nonempty open set,
$\langle u,fu\rangle=0$ would force $u=0$ on that set. By §3 the
least eigenvalue of $H_f$ is strictly positive. The eigenvalues in
the complex frame occur in pairs because $J^2=-1$.
Thus $(\tau H_f)1-H_f$ interchanges the two quaternionic eigenvalues,
and (3) is bounded below by
$$
 2\,\lambda_{\min}(H_f)\lambda_{\min}(H_g)>0
$$
for any two such profiles. This last argument uses analytic regularity.
The next mesh selection gives a lower bound directly in Lean.

For a projection error $\delta$ in (1), $7\delta<1$, project $x$
and normalize. This costs at most $2\delta$. Project $y$ and subtract
its components along the first normalized column and its partner.
Each coefficient costs at most $3\delta$, giving error at most
$7\delta$ before normalization and $14\delta$ afterwards.
For profiles bounded in sup norm by $B$ with oscillation at most $r$
on a cell, each coefficient changes by at most
$r+2B(14\delta)$. Norms of the limiting coefficients are at most $B$.
Hence the six products change in total by at most
$$
 6(r+28B\delta)(2B+r+28B\delta).
$$
[CellChoice](MagneticLimit/CellChoice.lean) compares any two finite
paired frames through the same nonzero ordered determinant.
[CellUniform](MagneticLimit/CellUniform.lean) and
[CellMargin](MagneticLimit/CellMargin.lean) give convergence in
every such frame for each continuous pair, independently of the
chosen limiting frame. No choice of phases across grids is required.

## 5. A fixed short pair

Use the smooth periodic partition of [Test §3](overlap_magnetic_test_dec28.md)
with mesh side $m>2$ and the maximum norm on the unit cover.
Each mesh function has integral $m^{-4}$ and takes values in $[0,1]$.
Write $C=\mathrm{referenceCap}(s)$. The pointwise bound in §2
gives $C^2m^{-4}$ for each matrix entry of a mesh function.
The real part of each pair is at most $6C^4m^{-8}$.
The sum of the pair readings over all ordered cell pairs is exactly
$2$ by bilinearity and $H_1=1$.

In each coordinate discard the residues
$[0,3)$, $[m-3,m)$ and
$[\lfloor m/2\rfloor-3,\lfloor m/2\rfloor+3)$, intersected with
the residue representatives. At most $12m^3$ displacements are
discarded per coordinate and $48m^3$ per center.
If every remaining real reading were at most $m^{-8}$,
[LocalPigeon](MagneticLimit/LocalPigeon.lean) would give
$$
 2\le m^8m^{-8}+m^4(48m^3)(6C^4m^{-8})
     =1+\frac{288 C^4}{m}.
$$
Choose any integer $m>\max(2,288 C^4)$.
[fixed_cells](MagneticLimit/LocalChoice.lean) gives an allowed
pair $f,g$ with real reading greater than $m^{-8}$.
After lifting the two centers their coordinate separations lie in
$[3/m,1/2-5/(2m)]$. Every lifted support lies within $1/m$ of its
center. With the midpoint as origin the joint radius is at most
$$
 \frac12\left(\frac12-\frac5{2m}\right)+\frac1m
       =\frac14-\frac1{4m}.
$$
Distinct translates cannot intersect this same lifted box.
[LocalChart](MagneticLimit/LocalChart.lean) verifies the common
box and disjointness modulo periods. On a physical torus of side
$d$ each test has mass $d^4/m^4$.

At the terminal side $n$, use the same reference patch with link
radius $n^{-4}$ as in Native. Fix the row bound and exponential
rate of [ConnectedRows](NativeGrid/ConnectedRows.lean). By §4
the reading error is eventually less than $m^{-8}/4$, uniformly
in the graph, width and paired frame. A further complex remainder
of modulus at most $m^{-8}/4$ leaves the real part strictly greater
than $m^{-8}/2$. The delay works on the original least-power period
by [period_delay](NativeGrid/LeastPeriod.lean).
This is [short_read](MagneticLimit/LocalTerminal.lean) and the
terminal conclusion of [short_pair](MagneticLimit/FieldApplication.lean).

## 6. The original fine integral for these same tests

Here $n$ is the microscopic side of the auxiliary torus.
Take the larger product ball of link radius $\rho/n$ about the marked
reference. The operator comparison is with the word at the center,
whereas the projection and the two-source coefficient are those of
the displaced links. With $C=\mathrm{chartPrice}(s)$ and $\rho\ge0$,
[FieldControl](MagneticLimit/FieldControl.lean) simplifies the right
side of (1) to
$$
 \frac{\mathrm{readRate}(s,\mathrm{meshCost}(C,\rho,n))}{n}
 =
 \frac{\mathrm{readRate}(s,\mathrm{fineCost}\,
       \mathrm{uniform\_color.choose}\,C)}{n}
 +\frac{1536}{\epsilon}\,\mathrm{meshSlope}\,\rho .
$$
Indeed only the first $C$ argument of
$\mathrm{compareCost}(s,1,C,\mathrm{referencePrice}(s))$ changes.
The factor is $4\cdot192\cdot2$. By [FieldTolerance](MagneticLimit/FieldTolerance.lean)
choose first $\delta>0$ with $7\delta<1$ and the error of §4 at
$r=\delta$, $B=1$ less than $m^{-8}/2$. Choose $\rho=1/M$ obeying
the two inequalities of [Sector §1](overlap_magnetic_sector_dec29.md)
and making the second term less than $\delta/2$.
Then take the side sufficiently large for the first term, the oscillations
and both admissibility bounds. [boxes_onset](MagneticLimit/FieldClock.lean)
gives one onset in the strictly increasing depth index, independent of
the larger physical period, the nonnegative bare coupling and the
positive wave factors in [Boxes](MagneticTest/SharedBoxes.lean).

[FieldRead](MagneticLimit/FieldRead.lean) applies this comparison to
the original Wilson sign. The reduced matrix in the paired frames
has determinant at least
$(2\,\mathrm{complementCost}(p.D,s))^{-(6n^4-4)}$
by [Sector §2](overlap_magnetic_sector_dec29.md).
For the original positive mass coefficient `b.mass` the
[ordered density](MagneticLimit/FieldDensity.lean) before gauge
multiplication is therefore bounded below on the ball by
$$
 \mathrm{twoFloor}(p,n,\mathrm{b.mass},m^{-8})
 =\mathrm{b.mass}^2
     (2\,\mathrm{complementCost}(p.D,s))^{-(6n^4-4)}
        \frac{m^{-8}}{2}.
$$
Integrate on the ball, use positivity on the complement and the
separate vacuum bounds of Sector §2. In the original normalization
[original_ball](MagneticLimit/FieldIntegral.lean) proves
$$
 0<
 \frac{\mathrm{sectorFloor}(M,n,\beta,C,
            \mathrm{twoFloor}(p,n,\mathrm{b.mass},m^{-8}))}
      {(e^\beta)^{6n^4}}
 \le \Re\frac{\mathcal Z_P(f,g)}{\mathcal Z_P},
 \qquad
 \Im\frac{\mathcal Z_P(f,g)}{\mathcal Z_P}=0.
$$
[short_pair](MagneticLimit/FieldApplication.lean) uses the same
two mesh indices for both §§5 and 6. The fine lower bound includes
$[5832(Mn)^3]^{-4n^4}$. A positive limit of the interacting quotient
still requires uniform control of the original marked and unmarked
histories. In particular existence of the finite comparison does
not establish a physical vacuum-sector mass gap.
