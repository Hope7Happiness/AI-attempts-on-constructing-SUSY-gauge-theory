# Original signed Wilson pressure on the complete negative-mass transfer interval

Human operator: Li Botao. Authors: ChatGPT GPT-6 Astra Pro /root
(the delete-and-reclose construction) and /root/wilson_proof
(the transfer, orientation, boundary and limit derivation).
Date: 9 December 2026, Asia/Shanghai.
Input: ce301a0aa5a4d3428e4f948e7f7bd04e8845f23d.
Existing C18 supplier, Issues 270 and 16. No score is assigned here.

## 1. Statement in the original normalization

Retain exactly the original compact SU(2) Wilson gauge weight, one
complete Wilson adjoint Majorana field, canonical negative fermion
exponent and oriented Berezin measure. Temporal fermions are
antiperiodic; spatial fermions in the claimed endpoint are periodic.
The original onsite coefficient remains \(m+4\), including at every
temporary open boundary. For every
\[
 m>-1,\qquad \beta\ge0,\qquad N_t\ge2\ \hbox{even},\qquad
 L\ge3,
\]
the actual positive thermal partition has an infinite spatial-volume
pressure \(p_{N_t}(\beta,m)\), and
\[
 \boxed{\displaystyle
 |p_{N_t,L}(\beta,m)-p_{N_t}(\beta,m)|
 \le\frac{144/(m+1)+36\beta}{L}.}                             \tag{1}
\]
Here the existing notation is
\(p_{N_t,L}=\log Z_{N_t,L}/(N_tL^3)\).
The estimate is uniform in \(N_t\). At fixed bare parameters the joint
zero-temperature and infinite-spatial-volume pressure exists on these
periods. Every complete source coefficient and physical Pfaffian remains
in the underlying original functional. The theorem bounds its vacuum
normalization; it does not bound its complete normalized source hierarchy.

In particular, throughout the original physical mass window,
\[
 |m|\le\frac1{2592}
 \quad\Longrightarrow\quad
 |p_{N_t,L}-p_{N_t}|
 \le\frac{373248/2591+36\beta}{L}.                            \tag{2}
\]
This includes negative masses where individual fine Pfaffians can have
either sign. No absolute-Pfaffian denominator is used.

## 2. Exact imported transfer and source statements

The canonical complete source Gram bound and spatial-bond estimate
are proved in the adjacent
[spatial_pressure_constant.md](spatial_pressure_constant.md):
\[
 \|\widehat{\lambda(r)\lambda(q)}\|
 \le\frac{2}{m+1}\|r\|\|q\|,
 \qquad
 \left|\left\langle\partial_sS_{\rm fermion,e}\right\rangle_s\right|
 \le\frac{12}{m+1}.                                         \tag{3}
\]
The full coincident source map, not the product of separately mapped
fields, occurs in (3). Both original orientations of the differentiated
bond are included. Its complete twelve-coordinate coefficient has
nuclear norm six.

The underlying [canonical source metric](../../team_20261124/c14/canonical_source_metric_20261125/proof.md),
Git blob 91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9,
and the original
[physical source-transfer theorem](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/dca73e7869c364b5a1a712f1da1ce65a6974ef6a/n1/research/stage25_20261124/source_transfer_theorem.md),
Git blob 75324f1cb1179284b54652d2eb2dc8f16e2087a5,
were read with their complete source and physical-Hilbert-space
hypotheses. Equations (1)--(3), (19)--(24) of the latter show why
time-homogeneous deformations used below still give the same positive
thermal trace.

Indeed the weighted spatial shifts may have real weights in \([-1,1]\).
They remain contractions, the charge relations and real skew pairing
remain exact, and
\[
 (m+1)1\le M^{-1}\le(m+7)1,\qquad
 \kappa=\frac1{2(m+4)}<\frac16.
                                                               \tag{4}
\]
The original coherent density is strictly positive because its middle
factor contains the exterior powers of the positive spatial matrix.
Every temporal plaquette kernel with nonnegative coupling has
nonnegative character coefficients. Products of these kernels, and the
spatial positive multiplication factors, give a positive trace-class
transfer operator. It is nonzero on the physical space, also when
some temporal plaquette couplings vanish. The invariant boundary vector
in the original proof still has a strictly positive matrix element.
These arguments use the actual full density and apply to open spatial
bonds and signed spatial seam hoppings. They do not require a positive
many-time Pfaffian.

For a purely gauge insertion depending only on spatial links of that
transfer slice, the complete source map is just multiplication. Its
physical operator norm is at most its supremum. Thus
\[
 0\le1-\tfrac12\operatorname{tr}_{\mathbf2}U_p\le2
 \quad\Longrightarrow\quad
 \left|\left\langle1-\tfrac12\operatorname{tr}_{\mathbf2}U_p
             \right\rangle\right|\le2                       \tag{5}
\]
whenever that plaquette is spatial for a valid time-homogeneous
antiperiodic transfer representation of the same integral.
Temporal plaquettes cannot be inserted into (5) without that last step.

## 3. Controlled spatial spin changes

Hold the original temporal direction fixed. Change one spatial seam
hopping weight continuously from \(+1\) to \(-1\), applying the same
real weight to its forward and reverse hoppings. Its spatial shift
stays a contraction throughout. The interpolation is independent of
original time, so (3) applies with no positivity assumption on the
fine Pfaffian. Integration over this parameter interval of length two
gives a cost \(24/(m+1)\) per seam bond.

A spatial cubic box has \(N_tL^2\) such bonds for each direction.
Let \(Z^{\rm all\,AP}_{N_t,L}\) mean only the auxiliary full original
integral with the three additional antiperiodic spatial seams.
Sequentially changing all three gives
\[
 \boxed{\displaystyle
 |\log Z^{\rm all\,AP}_{N_t,L}-\log Z_{N_t,L}|
 \le\frac{72}{m+1}N_tL^2.}                                  \tag{6}
\]
Every interpolation has a strictly positive original ordinary thermal
trace. A periodic-time supertrace is never introduced. The notation
in (6) changes a stated spin structure temporarily; it is not a new
physical normalization.

## 4. The all-antiperiodic one-direction cutting bound

Work for now on a periodic rectangular box with all four fermion
directions antiperiodic. The original temporal length is even; every spatial period is at least three.
The original transfer theorem equation (20) applies to every positive integer
time period, so an odd spatial length is also a valid auxiliary time period.
Select complete
hyperplanes perpendicular to one spatial direction \(j\); cut every
positive \(j\)-bond crossing them at every other coordinate. Multiply
their two fermion hoppings by \(s\in[0,1]\), and multiply the coupling
of each plaquette containing a selected bond by \(s\), once per
plaquette. The geometry and every coefficient depend on coordinate
\(j\) only, apart from their covariant gauge variables.

For any affected plaquette in the \((j,\mu)\) plane, choose a coordinate
\(r\) different from both \(j\) and \(\mu\). That coordinate is uncut.
The same full functional has an antiperiodic time representation along
\(r\). All weights are independent of \(r\), all its temporal fermion
hoppings retain their original magnitude one, and all temporal gauge
couplings in that representation stay nonnegative. It therefore has
the positive transfer established in Section 2. The selected plaquette
is now spatial, so its expectation is bounded by two in the **same
normalized integral**, by (5). No probability measure is substituted.
Different plaquette terms may use different valid representations of
this one scalar expectation.

Changing the time coordinate preserves the canonical orientation.
Use a proper coordinate quarter-turn between the old time axis and
\(r\), with the corresponding Spin(4) matrix. It preserves the full
charge form, has determinant one, and conjugates the original complete
Clifford matrices. The all-antiperiodic spin structure is preserved by
axis reversal and permutation. Realize a reversed coordinate of period
\(R\) by \(x\mapsto R-1-x\); the antiperiodic wrap then maps to the
standard reversed wrap. Equivalently, moving a seam by a site sign
has determinant \((-1)^{12}=1\) on each complete Majorana site.
Reordering site blocks has sign one
because each block contains twelve Grassmann coordinates. Fundamental
link inversion or relabelling preserves normalized Haar measure.
The canonical factor \((2\kappa)^{6V}\) depends only on the same number
of sites. Thus there is no hidden spin, Pfaffian or scalar multiplier.

Keep \(n_{\rm cut}\) as the original number of selected spatial bonds
on one original time slice. There are \(N_tn_{\rm cut}\) selected
spacetime bonds and exactly \(3N_tn_{\rm cut}\) affected plaquettes. Each selected
bond has six incident plaquettes, and every affected plaquette has
two selected bonds because the cuts are complete hyperplanes.
The fermion expectation uses (3), in the original temporal direction.
The gauge expectations use the just-established perpendicular
representations. Consequently
\[
 \boxed{\displaystyle
 |\partial_s\log Z(s)|
 \le\left[\frac{12}{m+1}+6\beta\right]N_tn_{\rm cut}.}         \tag{7}
\]
This count is for complete parallel hyperplanes, not an arbitrary set
of cut bonds. At \(s=0\), the integral factors exactly into open
slabs. The onsite coefficient stays \(m+4\). Cut-link Haar integrals
are one; complete Berezin and reference-charge orientations factor
with no sign.

## 5. Close each slab before cutting another direction

Leaving slabs open in direction \(j\) and then making arbitrary cuts in
all other directions would destroy the needed periodic perpendicular
time coordinate. We instead compare periodic boxes to periodic boxes.

Suppose the original period in direction \(j\) is a multiple of an
integer \(L\ge3\). Perform the complete cuts every \(L\) sites,
including the original wrap plane. The resulting open slabs retain
the antiperiodic seams in all the other directions.

For each open slab, introduce new independent fundamental Haar links
from its last \(j\)-slice to its first \(j\)-slice. Their normalized
integrals are one while their hopping and plaquette couplings are zero.
Now reverse the same cutting interpolation on the smaller periodic
slab, with an antiperiodic fermion sign on its new closing \(j\)-bonds.
That reverse path is exactly a periodic all-antiperiodic box with
only its closing hyperplane varied. Its signed hopping is \(-s\);
its magnitude remains at most one, so (3)--(7) still apply.
All other coordinate periods stay unchanged and uncut.

The intermediate open integral in the two comparisons is identical,
including its original onsite matrix, temporal links, complete
Majorana orientation, and all scalar factors. Removed old wrap links
have Haar integral one, just as the newly introduced inactive links do.
No relation between the old and new Haar variables is assumed.
All physical fields in each endpoint are integrated completely.
Applying (7) once on each side and using the triangle inequality gives
\[
\begin{aligned}
&\left|\log Z^{\rm all\,AP}_{\rm larger\ box}
       -\sum_{\rm slabs}\log Z^{\rm all\,AP}_{\rm periodic\ slab}\right|\\
&\qquad\le
 2\left[\frac{12}{m+1}+6\beta\right]N_tn_{\rm cut}.            \tag{8}
\end{aligned}
\]
This is a comparison of two exact positive original thermal integrals,
via their common open-boundary integral. In particular it does not
require a transfer representation of a graph carrying old and new
closing edges simultaneously.

After this comparison each factor is periodic in every coordinate
again. Apply the same construction to the next spatial direction,
separately in each resulting factor. At the third direction, every
smaller box still has two other uncut periodic spatial coordinates,
and all four spin directions are antiperiodic. Thus the perpendicular
transfer used for a temporal plaquette is available at every stage.
No cut time direction is reused as if it were periodic.

Start from a spatial cubic box of side \(M\ge3\), with \(L\mid M\).
In each of the three stages the total spatial cut-bond count is
\(M^3/L\), including the closing interfaces. Previous factorizations
do not alter that sum. The final product contains exactly
\((M/L)^3\) identical periodic cubes of side \(L\).
Divide (8), summed over all three stages, by \(N_tM^3\). With the
superscript indicating the same auxiliary spin structure as in (6),
\[
 \boxed{\displaystyle
 |p^{\rm all\,AP}_{N_t,M}-p^{\rm all\,AP}_{N_t,L}|
 \le\frac{72/(m+1)+36\beta}{L},\qquad L\mid M.}               \tag{9}
\]

## 6. Spatial and joint zero-temperature limits

For two arbitrary sizes \(L_1,L_2\ge3\), take any common multiple
in (9) and use the triangle inequality. The resulting bound is
\[
 |p^{\rm all\,AP}_{N_t,L_1}-p^{\rm all\,AP}_{N_t,L_2}|
 \le[72/(m+1)+36\beta](L_1^{-1}+L_2^{-1}).                   \tag{10}
\]
This is a Cauchy estimate for the entire spatial-size sequence. Its limit
is finite because each original finite thermal partition is finite
and strictly positive. Let larger multiples of a fixed \(L\) tend
to infinity in (9). Then (6), divided by \(N_tL^3\), proves that the
original spatial-periodic pressure has the same limit and satisfies
(1). Equivalently, its exact vacuum normalization obeys
\[
 \boxed{\displaystyle
 |\log Z_{N_t,L}-N_tL^3p_{N_t}(\beta,m)|
 \le[144/(m+1)+36\beta]N_tL^2.}                             \tag{11}
\]
All constants are uniform in the original even \(N_t\).

For the temporal limit return to the original spatial-periodic
endpoint. Its canonical transfer is exactly
\[
 \mathcal T_\lambda=(2\kappa)^{-6L^3}\mathcal T_\chi,
 \qquad Z_{N_t,L}=\operatorname{Tr}_{\rm physical}
                        \mathcal T_\lambda^{N_t}.            \tag{12}
\]
The positive trace-class operator has a nonzero largest eigenvalue.
The monotonicity of the positive spectral power sums makes
\(p_{N_t,L}\) decreasing as \(N_t\) increases. Equation (1) passes
this monotonicity to \(p_{N_t}\).
Use one fixed even periodic cube, for example side four. Its largest
canonical eigenvalue gives the finite lower bound
\[
 p_{N_t}(\beta,m)\ge
 \frac1{64}\log\|\mathcal T_{\lambda,L=4}\|
 -\frac{144/(m+1)+36\beta}{4}.                              \tag{13}
\]
Thus \(p_{N_t}\) has a finite zero-temperature limit at fixed bare
parameters. The spatial error (1) is uniform in \(N_t\), so every
joint sequence \(N_t\to\infty\), \(L\to\infty\) with the original even temporal
periods has that same pressure limit. No interchange of an unproved
limit or temporal convergence rate is used.

On the prescribed moving-coupling family the useful boundary statement
is, for any \(m_N\) in the original full mass window,
\[
 \left|p_{N_t,N}(4\log N,m_N)
             -p_{N_t}(4\log N,m_N)\right|
 \le\frac{373248/2591+144\log N}{N}.                         \tag{14}
\]
This estimates the boundary loss at those parameters. It does not
prove convergence of the varying bulk density, select a critical
mass, or supply a continuum vacuum subtraction.

## 7. What is newly supplied, and what remains

The prior pressure theorem used nonnegativity of the fine Pfaffian
to bound the temporal plaquette derivative. Its spatial-volume and
joint pressure conclusions were consequently restricted to \(m\ge0\).
Here that use is replaced by (5) in a perpendicular antiperiodic
transfer representation of the same complete integral. Reclosing
each slab preserves the needed representation for every successive
cut. The spin comparison (6) returns to the original physical thermal
law at an explicit surface cost. This proves vacuum pressure control
throughout \(m>-1\), including the original negative-mass window.

The original
[pressure-source proof](../../november_majorana_transfer_20261201/wilson_spatial_pressure_dec09.md),
Git blob a67208ef6c3a98a2ab31c75c3fdc72eabb8d2c9b,
retains its full-field normalization. If the prescribed induction
extracts its existing scalar \(v_{N,p}\), the consequence of (11)
is only the same identity with its actual retained normalization:
\[
 |\log\widehat Z_{N,p}+v_{N,p}-N_tL^3p_{N_t}|
 \le[144/(m+1)+36\beta]N_tL^2.                              \tag{15}
\]
The cancellation of that prescribed scalar against the extensive
density, the common tuned mass/coupling trajectory, and uniform
ordinary-gluino and current sources remain open.
The already accepted default partial C18 status is therefore not
upgraded by this note. This is a new physical-domain theorem, not
a change of acceptance or a repeated award for a finite identity.

Run the adjacent check_negative_mass_pressure.py in isolated Python
mode. It checks the original full-spinor charge-preserving coordinate
rotation, all affected-plaquette counts and perpendicular time choices,
old-cut/new-wrap factorization including corner plaquettes, the complete
seam counts and exact rational constants, and source Git blobs.
These finite checks support the analytic proof above; they do not
simulate the interacting Haar integral or certify continuum construction.
