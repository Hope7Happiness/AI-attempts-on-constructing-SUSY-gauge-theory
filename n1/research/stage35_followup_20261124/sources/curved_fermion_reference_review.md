# Independent review of the curved Majorana reference

**Reviewer task:** `stage35_hierarchical_sources`, 24 November 2026.
**Reviewed proof:** `gauge/curved_fermion_reference.md`, including the clarified
infinite-cover comparison, the complete cover-to-quotient lemma in
`gauge/cover_quotient_gap.md`, and holomorphic continuation of reversed
transports.

## Verdict

**Pass at the stated reference-lemma scope.** The construction supplies a
complete gauge-covariant Majorana reference with a uniform lifted gap and a
common analytic neighborhood on intrinsically small-curvature backgrounds,
for every finite torus compatible with the actual three-site cells and
original spin structure. It keeps all spinors, colors, windings, and source
coefficients.

This is a new analytic input. It does not close C11: the actual interacting
blocked quadratic remainder, the curved gauge reference and reconstruction,
and any stronger connected background-support norm remain separate
obligations. No point is assigned by this review.

## 1. Exact transpose and gauge compatibility

For each displacement the proof averages all 24 coordinate-order shortest
paths, with duplicate permutations counted at their actual multiplicity.
Reversing paths permutes this whole family. Thus on real compact fields

\[
 \overline{\operatorname{Ad}U}(y,x;-r)^T
       =\overline{\operatorname{Ad}U}(x,y;r).
\]

This identity is necessary: choosing only the same coordinate order in both
directions would generally fail on a curved field. With the symmetric family,
the free kernel identities give

\[
 (C D_j^{\rm cov})^T=-C D_j^{\rm cov},\qquad
 (D_j^{\rm cov})^\dagger=\gamma_5 D_j^{\rm cov}\gamma_5.
\]

The temporal winding sign is unchanged by reversal of its integer winding
number, so these statements also hold for the complete periodized kernel.
Each path transforms only at its endpoints, and the spin kernel commutes
with color gauge transformations. Arbitrary compact gauge covariance
therefore holds exactly. The actual forest coisometry remains spin
independent, preserves `C`, and commutes with `gamma_5`; no field component
has been replaced or suppressed.

## 2. The infinite sum and flat/initial membership

Every path average has norm at most one at a real compact field. The common
free coefficient bound `4 exp(-sigma |r|_1)` is summable, so the periodized
series is absolutely convergent even when several displacements represent
the same pair of torus sites. No winding is dropped in forming the matrix.

A flat adjoint connection gives the corresponding full holonomy-shifted
free kernel. At `j=0` the free Wilson kernel has only its on-site and nearest
neighbor terms; all path permutations for a nearest neighbor coincide.
Consequently the covariant completion is exactly `D_W(0;U)` on the original
compact field, not only its first variation. The small-curvature domain is
nonempty and includes genuinely curved fields obtained by sufficiently small
nonzero perturbations of an original link.

This proves actual **fermionic** initial membership. It does not by itself
place the entire joint gauge–fermion density in the curved small-interaction
class, because its gauge background force and reconstruction are not supplied
by this lemma. A nonzero current mass remains in the complete interaction
unless a separate mass-dependent reference bound is explicitly made.

## 3. Local gauge comparison, with winding and spin structure retained

The `2R`-cell box has fine side `6R`. Its corner tree turns an internal link
into an exact plaquette word using at most `18R` plaquettes. The estimate
`18R delta_curv` therefore follows from the full non-Abelian product and
unitary conjugations; it is not a linearized curvature formula.

The local comparison is performed on the infinite periodic cover. Its
reference is the **infinite-lattice** free lifted operator applied to a
zero-extended box vector. The free gap follows from the same full Fourier
and cell inequality as the finite free-family result. Each pair of cover
sites has its actual integer displacement, and every coordinate-order
shortest path between two sites of a convex box stays in that box. There is
therefore no winding-tail term in this local comparison.

The curvature contribution is bounded by

\[
 R\delta_{\rm curv}\,[72S_1(e^{-\sigma})+288]
                 =\frac1{4M_f}.
\]

Starting from the free local real-part gap `1/M_f` leaves `3/(4M_f)`;
the proof conservatively uses `1/(2M_f)`. The coisometry term has paths
of length at most sixteen and absolute block row/column sum one, yielding
the stated `288R delta_curv` contribution.

The added cover-to-quotient proof retains every period image and its original
unit-modulus spin character. Repeating a complete finite vector over `m^4`
period cells has norm square `m^4` times the original. The pair count for
a period displacement `n` is exactly
`product_nu (m-|n_nu|)_+`; its deficit is bounded by `m^3 |n|_1`.
For representatives in one period cell,
`|n|_1 <= |y+nN-x|_1+4`. Hence the absolute row and column sums of the
normalized boundary error are at most

\[
 \frac{M_1+4M_0}{m},
\]

where `M_0` and `M_1` are the full kernel's zeroth and first distance moments.
The column estimate uses simultaneous periodicity and the change of
variables `x -> x-nN`, so it is as uniform as the row estimate. The Schur
bound proves the stated quadratic-form error. Sending `m` to infinity
passes the cover gap to the exact finite quotient, with no minimum torus
size, no omitted windings and no change in the temporal sign. The cell
compatibility requirement ensures that the complete forest operator has
that same periodicity.

## 4. Localization constants and the actual positivity statement

The real tensor-product cosine functions have sum of squares one and are
constant on complete three-site cells. Consequently the localization error
of `Q_3^dagger Q_3` is exactly zero. For the complete Dirac kernel on the cover, the exact matrix identity gives
the error bound

\[
 \frac{\pi^2}{2R^2}S_2(e^{-\sigma})\le\frac1{4M_f}.
\]

The formula for `S_2` checks directly by applying `q d/dq` to the displayed
`S_1`; no dimension or internal color factor is missing because these are
operator norms of complete spinor-color blocks. Summing the local quadratic
forms first proves the cover inequality. The reviewed cover-to-quotient
lemma then gives, for every compatible finite torus,

\[
 \operatorname{Re}(D_j^{\rm cov}+Q_3^\dagger Q_3)
          \ge\frac1{4M_f},\qquad
 \|(D_j^{\rm cov}+Q_3^\dagger Q_3)^{-1}\|
          \le4M_f=17496\pi^2.
\]

The proof does **not** claim positivity of `Re D_j^cov` alone. Covariantizing
a positive free Fourier symbol would not justify that stronger assertion.
The established positive operator is the full lifted reference used in the
fine Majorana integration.

The localization acts on arbitrary full test vectors to establish a form
inequality. It does not alter the physical field integration or impose a
chirality, color, momentum, or topological restriction on that field.

## 5. Analytic continuation and the exponential inverse bound

The proof explicitly interprets reversed transports holomorphically in the
complex link-coordinate domain. In adjoint coordinates this is the transpose
continuation of the real inverse transport, not conjugation of complex
coordinate arguments. This preserves the full skew Majorana matrix and
makes its entries holomorphic. Hermitian positivity is used at the real
center only.

A path of length `ell` costs at most `exp(3 rho ell)` in the complete
coefficient majorant. Since `3rho <= sigma/4`, the infinite path sum remains
uniformly convergent and analytic. The perturbation norm is at most

\[
 \rho[12S_1(e^{-\sigma/2})+96]\le\frac1{8M_f}.
\]

The real-center inverse norm `4M_f` therefore gives the complex inverse bound
`8M_f` by a Neumann estimate with ratio at most one half. The full fine
Pfaffian is nonzero on this polydisc, and its logarithm may be analytically
continued from its fixed central value. This is not a statement that the
ungapped physical Pfaffian has no zero.

For the weighted inverse, the Dirac contribution is at most
`4 vartheta S_1(exp(-sigma/2))`. The forest term has endpoint range eight,
although its transport word has length at most sixteen; these are distinct
counts and are used in the right places. Its weighted first-moment bound
by 32 is conservative: `48rho <= 1/2`, `vartheta <= sigma/4`, and
`8 exp(48rho+8vartheta) < 32`. Thus

\[
 8M_f\,\vartheta T_f\le\frac12
\]

gives the full block bound
`16M_f exp(-vartheta dist(x,y))`. This is uniform in the volume and step label
for every compatible finite quotient, and over all real centers in the
intrinsic curvature domain. Quotient distance is bounded by each lifted
path length, so the same cover moments control the weighted finite matrix.

## 6. Geometry and acceptance limits

The earlier cofinal-size restriction has been removed by a separate proved
cover-to-quotient argument. The localization windows live on the cover and
need not embed in the displayed torus. Finite tori must permit the actual
three-site blocking, but their coarse periods may be one or two. The
original spin structure is retained by the quotient character. This scope
upgrade follows from the explicit boundary estimate, rather than from an
unproved assertion that a large-box argument automatically applies to a
small torus.

The complete covariant kernel is globally defined on every compact field;
only the reference gap and analytic estimates have the small-curvature
hypothesis. Fundamental center backgrounds can be adjoint flat and hence
satisfy that fermionic hypothesis. This does not change their original
fundamental Wilson gauge weight or make them small gauge-action fields.

At `j>0` the operator is an explicitly chosen covariant reference. Its
difference from the actual interacting blocked quadratic coefficient must
remain in the full interaction, along with every higher Grassmann term.
The lemma supplies no bound on that difference. It also does not prove a
curved gauge-reference Hessian bound, nonlinear coarse-to-fine reconstruction,
or equality of different physical product-ball cutoffs on chart overlaps.
Finally, inverse matrix-element decay is not itself a connected finite-support
representation of dependence on the whole gauge background. The proof
correctly retains that stronger support question as a separate interface.

These distinctions are necessary for the unchanged C11 acceptance. The
reviewed reference lemma is valid and useful; a complete C11 closure is not
inferred from it.
