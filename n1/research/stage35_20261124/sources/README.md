# Physical-resolution source research for C14

**Route:** Wilson--Majorana. **Status:** substantive partial results;
no C14 completion is claimed by this packet.

## New results

1. [Physical-resolution transfer bound](physical_resolution_transfer_bound.md).
   The full canonical source map and thermal trace yield a complete finite
   source-polynomial bound with row constant `sqrt(18145)/9`, independent
   of fine spacing and volume for the declared physical L1-time/L2-space
   seminorm. The whole common interval `|m|<=1/2592` is included. Coincident
   source contacts are retained exactly.
2. [Finite-rank source-probe theorem](full_block_source_probe.md).
   For nonnegative bare mass the complete exterior norm is dominated by a
   positive real finite-rank-mass Pfaffian. A compatible time-local Gram
   majorant with trace budget `B_F` gives the full gauge-L1 bound
   `exp[(18145/162)t B_F]`, including arbitrary bounded spacetime gauge
   spectators. A direct time-first physical forest average has exact budget
   `12/R^3`. Bounded output matrices, including curvature at fixed physical
   resolution, are included by explicit majorization.
3. The same note proves an exact identity with an **absolute imaginary
   chiral-mass probe** for arbitrary real bare mass. Its absolute partition
   ratio is the explicitly unproved extension at negative mass.
4. The actual full `3^4` Wilson counterexample in that note shows why the
   real-probe domination cannot simply be extended to negative bare mass.
   The physical matrix has dimension `972`; its entire degree-`486`
   Pfaffian is positive at `m=-1/2592`, but the real probe with `t=1/864`
   has an eight-dimensional kernel.
5. [Forest-path interface](forest_path_interface.md).
   A two-step compact-link example distinguishes a direct time-first forest
   observable from the actual recursively composed `Q_b`. Their equality
   is not used as an assumption.
6. [Hierarchical majorant obstruction](hierarchical_majorant_obstruction.md).
   Any positive majorant of the actual hierarchical row that depends on
   spatial links of each individual time slice must have trace budget at
   least `16/(81 a^2 R)` over the complete compact gauge domain. The direct
   source proof therefore cannot extend by a uniform pointwise time-local
   majorant. The nonzero phase configurations used in the proof have exact
   bare Wilson action at least `8(b/3)^3`, even after minimizing their
   fundamental center lifts. This is an obstruction to that mechanism,
   not to C14 under the integrated gauge law.
7. [Actual free blocked fermion family](free_blocked_fermion_family.md).
   At zero mass, every actual repeated block has a next conditional inverse
   bounded by `4374 pi^2`. The complete alias formula is holomorphic in a
   common complex momentum neighborhood, yielding explicit uniform
   exponential locality of this family and its next fine inverse. This
   supplies a free fermion input only; it does not supply the distinct
   free gauge covariance or interacting C11/C14 estimates.

## Exact finite verification

Run `python -I -B n1/research/stage35_20261124/sources/verify_source_probe.py`.
The script computes 392 complete even source coefficients from complementary
Pfaffians and compares them with full real and imaginary-chiral probe
Pfaffians. It includes nonnormal compact Wilson matrices, exact saturation
of an eight-dimensional kernel, and an unsaturated kernel. It separately
checks every color-momentum factor of the full negative-mass counterexample.
The reproducible output is [source_probe_certificate.json](source_probe_certificate.json).
These checks certify only their finite algebra, not the uniform analytic proof.

The separate `verify_hierarchical_majorant_obstruction.py` checks 4374 actual
nested paths, 27 exact root-of-unity phase differences and the 216-vector
trace test at depth two. Its certificate is
[hierarchical_majorant_certificate.json](hierarchical_majorant_certificate.json).
The accompanying proof establishes the arbitrary-depth lower bound.

## Remaining acceptance conditions

The direct source may be transported as an original spectator through the
unchanged blocking map. The actual retained hierarchical coarse-fermion rows
need a gauge-weighted bound, controlled nonlocal probe or source-weighted
comparison; the proposed uniform pointwise time-local majorant is ruled out.
The interacting critical mass is unproved; its possible negative range needs
the absolute-probe estimate not supplied by positive thermal normalization.
Fine-curvature composite rows and any stronger conditional gauge supremum
also retain their stated separate gaps. A separate reviewer must compare
these conditions with the complete C14 acceptance before any score change.
