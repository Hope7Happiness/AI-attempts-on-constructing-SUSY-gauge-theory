# Independent review of the physical source and positive-probe theorems

**24 November 2026. Reviewer: the separate quartic work stream.**

Reviewed files:

- [`physical_resolution_transfer_bound.md`](../sources/physical_resolution_transfer_bound.md);
- [`full_block_source_probe.md`](../sources/full_block_source_probe.md);
- [`hierarchical_majorant_obstruction.md`](../sources/hierarchical_majorant_obstruction.md)
  and [`forest_path_interface.md`](../sources/forest_path_interface.md);
- the pinned transfer/source theorem cited by the first file;
- the literal C14 acceptance and priority queue in map 1.0.0;
- [`joint_density_norm.md`](../../stage30_20261124/wilson/joint_density_norm.md),
  including its full coarse-gauge supremum and actual block scaling.

**Conclusion:** the two new analytic source theorems are valid on their
stated domains. They are substantial C14 inputs. They do not yet establish
the full unchanged C14 gate for the recorded Wilson blocking/critical
trajectory, so no C14 completion credit is recommended.

## 1. What the signed physical trace estimate proves

The transfer note uses the original full Majorana-to-coherent map.
Coincident products are mapped as complete Grassmann polynomials,
including their contacts. The canonical normalization cancels each
factor `(2 kappa)^(-1/2)` in the original map. Its half-conjugation
matrix and full CAR bound then give exactly

\[
 \left\|\widehat{(f_1\lambda)\cdots(f_r\lambda)}\right\|
 \le\left(\frac{\sqrt{18145}}9\right)^r
               \prod_j\|f_j\|_2.
 \tag{1}
\]

The additional square root of two for each full Majorana row pays
for both coherent halves. No spinor entry is suppressed. The bound
holds throughout `|m|<=1/2592`, including negative bare mass.

Spatial physical smearing gives the row `a^(3/2) f` and hence exactly
the physical spatial L2 norm. Time smearing gives the displayed L1
time sum of those norms. Schatten--Holder on the same physical
Hilbert space cancels precisely the original thermal partition
function. This establishes a cutoff-independent bound for complete
products of the specified slice-local gauge-invariant source
insertions. It does not replace an intermediate charged trace by
the physical trace.

The time dependence and gauge invariance requirements are substantive:
an arbitrary jointly spacetime-dependent coefficient is not a
bounded multiplication operator on one time slice. The signed
trace bound alone does not imply an absolute integral over all
gauge configurations.

## 2. The positive-probe mechanism is correct

For the second note, `F` denotes the displayed finite matrix of
complete original-field source rows, and `R=F^dagger F`. The four-row
enlargement verifies the charge and chirality relations directly;
it enlarges external source coordinates without removing or altering
original coefficients. In particular `R` is positive and charge
compatible, and commutes with chirality.

For `m>0`, accretivity of `D_W` makes
`G=F D_W^(-1)F^dagger` accretive. The full skew source covariance has
the same singular values as `G`. Its complete exterior norm obeys
the exact identity

\[
 \|P_m(U)\|_t^2
 =w_m(U)^2\det(1+t^2G^\dagger G)^{1/2}.
 \tag{2}
\]

The determinant inequality

\[
 (1+tG)^\dagger(1+tG)\ge1+t^2G^\dagger G
\]

and positivity of the oriented real probe give the claimed
pointwise domination by `Pf(C(D_W+tR))/Pf(C)`. Its extension to
`m=0` uses continuity of every complementary minor. It therefore
includes source-saturated physical kernels; no inverse at a kernel
is being defined by a limiting quotient.

For a compatible positive majorant of `R`, the real logarithmic
Pfaffian derivative is nonnegative: it is half the trace of an
accretive inverse against a positive matrix. The stated monotonicity
is valid, including its continuous endpoint at zero mass.

For a gauge-covariant time-local majorant, the complete quadratic
probe on each time slice is gauge invariant even if its individual
rows are colored. Its exterior two-form norm is half the trace of
the majorant. Applying (1) to its complete exponential and then the
physical trace inequality yields

\[
 \frac1{Z_m}\int e^{-S_W/g^2}\|P_m(U)\|_t\,dU
 \le
 \exp\!\left(\frac{18145}{162}t B_F\right),
 \qquad 0\le m\le1/2592.
 \tag{3}
\]

Here `B_F` is exactly the sum of the slice trace budgets defined in
the proof. No exponentially extensive numerator/denominator
comparison enters (3). Multiplication by an arbitrary bounded
spacetime gauge spectator follows directly from the absolute
integral and the triangle inequality. This is a valid resolution
of that limitation for the stated source class and mass range.

## 3. Physical direct-forest normalization

For the direct time-first forest over a physical cube of side `R`,
the original source row is

\[
 F\lambda=a^{5/2}R^{-4}
       \sum_{n,x}\operatorname{Ad}(\text{direct path})\lambda(n,x).
 \tag{4}
\]

The temporal transport for a fixed slice is common to its spatial
rows and is unitary. Weighted Cauchy--Schwarz therefore supplies the
time-local majorant in the note. Each spatial slice contributes
`aR` times a matrix of trace `12 R^(-5)`, and there are `R/a`
slices. Thus the full budget is exactly

\[
 B_F=(R/a)(aR)(12R^{-5})=12R^{-3}.
 \tag{5}
\]

All twelve spin/color outputs occur. Overlapping fixed physical
blocks have additive budgets. An arbitrary bounded matrix on the
fixed output can be absorbed after the compatible enlargement at
cost at most `4 L^2` if its operator norm is at most `L`. These
statements justify the fixed-resolution curvature-output examples
and the conversion to the finite external source-tag norm.

## 4. Negative-mass endpoint: identity and actual counterexample

For every real mass, the imaginary chiral probe identity (26) is
valid. With `H=gamma_5 D_W`, the matrix `F H^(-1)F^dagger` is
Hermitian on the invertible set; its determinant modulus gives
exactly (2), now with `|w_m|`. Polynomial continuity supplies the
kernel values. This is an identity, not an estimate of its absolute
probe partition ratio.

The negative-mass counterexample is an actual full Wilson field.
On the `3^4` thermal lattice, the temporal seam holonomy `i sigma_3`
makes two adjoint colors periodic while the third stays
antiperiodic. The full physical block coefficient is `sqrt(3)/27`
at each site. On the eight constant spin/color directions,

\[
 D_W(m)=m,
 \qquad F^\dagger F=1/3,
 \qquad -1/2592+(1/864)/3=0.
 \tag{6}
\]

The real probe therefore has zero Pfaffian. The displayed original
Pfaffian product contains all `243` color-momenta and has polynomial
degree `486`; all its factors are positive at that mass. The full
source norm is at least its positive vacuum coefficient. This
disproves real-probe domination at negative mass even on the common
stage-30 interval and even when the original background Pfaffian
is positive. It does not disprove a different negative-mass source
bound.

## 5. Comparison with the unchanged C14 acceptance

| Requirement or recorded use | Result of this review |
|---|---|
| Retain the complete near-zero and saturated source polynomial | Satisfied for the specified finite row families: every coefficient is retained and continuity holds at kernels. |
| Supply an actual normalized infrared mechanism | Satisfied for slice-local gauge-invariant rows throughout the signed interval, and for direct time-first physical forest rows with arbitrary bounded gauge spectators at nonnegative mass. |
| Control the source class actually required by the existing blocking norm | Not fully established. The actual iterated `Q_b` is a composition of scale-three forests. Its paths can interleave temporal and spatial segments. The later obstruction proves that a pointwise slice-spatial-link-local majorant cannot have a uniform trace budget for those paths. No gauge-weighted or nonlocal substitute is proved. Exact transport of the original direct-forest spectator through blocking does not identify it with a retained coarse-field source. |
| Interface with the full conditional gauge norm | The absolute estimate gives a gauge-L1 measure after integration over retained links. C10's density/activity norm takes a supremum over retained compact gauge arguments. An integral bound does not supply that supremum, and no theorem proving that the weaker norm is sufficient for the existing next step has been provided. This is an interface to be proved, not an assertion that C14 must solve all of C11. |
| Recorded interacting tuned-mass use | The priority queue already requires the source estimate under the tuned trajectory. The new positive-probe argument covers only nonnegative bare masses; the critical trajectory has not been proved to lie there. The explicit negative-mass counterexample prevents extending this argument by continuity alone. |

Thus the positive-probe theorem is a genuine new alternative
normalization mechanism, but its current application domain is
smaller than the recorded C14 use. Crediting C14 now would require
silently identifying two different forest observables or dropping
the unresolved norm/trajectory interface. Neither is justified.

## 6. The actual hierarchical majorant obstruction checks

The second-stage path example already separates the direct forest
from the actual composed map. The subsequent arbitrary-depth
obstruction is stronger and is valid under exactly its displayed
pointwise locality hypothesis.

For a slice `n=3k+r`, `r=1,2`, all coarser temporal path segments
end at or before `3k`. The last fine forest traverses the marked
temporal link at its own spatial child root exactly once. There
are `(b/3)^3` independent roots, each feeding 27 fine spatial sites.
Setting all spatial links to identity leaves the proposed
slice-local majorant fixed while these temporal branches vary.

The SU(2) Fourier phases in the note then give one fixed
orthonormal family of `8(b/3)^3` test vectors: both conjugate color
phases and all four spinors. Each is tested in an allowed compact
gauge configuration and forces a quadratic form of at least
`c^2 b^3` against that same fixed positive majorant. Its trace is
therefore at least `8/(27aR^2)` on each selected slice. Summing the
`2b/3` selected slices gives exactly

\[
 \sum_n\sup_{U_n}\operatorname{Tr}R_{{\rm loc},n}(U_n)
 \ge\frac{16}{81a^2R}.
 \tag{7}
\]

It is legitimate to use different allowed temporal configurations
for these separate tests: the right-hand-side slice matrix depends
only on the identical spatial links. The full source matrix still
has all twelve output coordinates and all original columns.
Untested directions only add nonnegative terms to the trace.

Thus the proposed uniform pointwise majorant strategy is impossible
for the actual hierarchical row on the full compact domain. The
proof says nothing about the probability of those phase fields,
so it is not an impossibility theorem for C14 or for a
gauge-weighted source estimate.

The later bare-action calculation also checks. Every marked
temporal link belongs to six temporal-spatial plaquettes, and
the separation by three spatial spacings prevents two marked
links from sharing a plaquette. The action-minimizing center
lifts preserve the adjoint phases. For their nonzero odd phase
order \(q\), the principal-residue cosine sum is exactly
\(1/[q\sin(\pi/(2q))]\). Since \(q\sin(\pi/(2q))\ge3/2\),
their full Wilson action is at least \(8(b/3)^3\). This evaluates
the configurations' bare weight only; it gives neither a
normalized neighborhood probability nor the source-weighted
partition comparison needed by C14.

## 7. Concrete remaining targets

1. For the actual composed `Q_b`, prove a gauge-weighted source
   comparison with the direct forest in (4), including every
   rectangle holonomy and contact term, or construct a genuinely
   nonlocal probe with its own normalized ratio theorem. A
   universal pointwise slice-spatial-link-local majorant with
   bounded trace budget is ruled out by (7).
2. Prove precisely which normalized source norm the next blocking
   theorem needs and how (3) provides that norm. If a background
   supremum is needed, provide that estimate; if it can be replaced
   by an integrated norm, prove the corresponding conditional
   operations rather than relabeling the norm.
3. Establish a common mass domain containing the actual tuned
   trajectory and a normalized complete-source estimate on that
   domain. At negative mass, the exact imaginary-probe identity
   identifies the absolute ratio that remains unbounded by the
   present proof.

The signed trace theorem and the positive-probe theorem should be
retained as partial evidence. They do not earn C14's two completion
points in their present form.
