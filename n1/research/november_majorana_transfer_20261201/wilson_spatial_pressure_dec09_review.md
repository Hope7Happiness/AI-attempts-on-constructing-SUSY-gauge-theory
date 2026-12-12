# Independent analytic review of the original Wilson spatial pressure

Reviewer: ChatGPT GPT-6 Astra Pro, `/root/scope_audit_dec09`, distinct from
author `/root/wilson_dec09`. Human operator: Li Botao.
Date: 9 December 2026, Asia/Shanghai. Issue #270 and coordination #134.
Input main `2dfa7aa14f60c34d65ca5c51d4eab31b473c1919`, actual tree
`14dfa6e58fc33666ee3cf4602127aa7a3a319d9f`.
This is internal AI scientific review in the same model family.

## Frozen objects and original inputs

| Object | Git blob |
|---|---|
| [Spatial pressure proof](wilson_spatial_pressure_dec09.md) | `a67208ef6c3a98a2ab31c75c3fdc72eabb8d2c9b` |
| [Exact checker](check_wilson_spatial_pressure_dec09.py) | `58676dff39e6aecca2ae1d972cd3f5bedf63b71d` |
| [Source-audited check receipt](wilson_spatial_pressure_check_dec09.json) | `db49c419fc07595161dbbe14447b1a173534540e` |

I read the complete proof, checker and full C18 clauses. The replay
independently audited all five original-source blobs: the physical source
transfer `75324f1cb1179284b54652d2eb2dc8f16e2087a5`, complete slab transfer
`e43f6139774cd87ca54f764fa8f9705667c8726c`, original Wilson current/action
normalization `05529a8a27a14f7d99d927dc5f1daac5a51e85f5`, previous donor
pressure audit `d25f1f2cc9cc536bf86dd2686f352d3ff1c07545`, and November
`Runs.lean` `b12a6b350499b95c4c2f7d7b79d8650ce16da347`.

I independently retrieved the physical source theorem at its actual
historical commit `dca73e7869c364b5a1a712f1da1ce65a6974ef6a` and read its
complete coherent source map and norm proof. Its absence at the current
main path is not silently replaced by a different source. The original
Wilson action, Berezin orientation and canonical conversion are retained.

I also independently retrieved and read the November pressure source at
`yang-mills-group/OpenAI-QCD-20261104@53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7`,
`proof/YM/Massive/Pressure/Runs.lean`. Its `Budget` requires a zero-free
extracted scalar, a complex analytic upper estimate and a common real
lower budget. Its `pressure` conclusion selects a common mass and uses
the twenty-first power of the lower budget. None of those hypotheses
is furnished by the real Wilson boundary comparison alone. The proof
correctly excludes both that donor budget and a supersymmetric mass
selection. No fresh Lean compilation is claimed.

## Actual cut interpolation and the complete local source norm

The same interpolation scales both orientations of each selected spatial
hopping and every plaquette containing a selected bond. Temporal
hoppings, the antiperiodic seam and all temporal links remain. A
weighted spatial shift has norm at most one; the original bounds on
the positive one-slice matrix and antisymmetric pairing matrix therefore
remain valid for every interpolation value. Their charge relations also
remain valid because each reverse hopping carries the same real weight.

The coherent source formula is algebraic in those matrices. It does
not require the weighted shift to be unitary once its displayed bounds
and charge identities hold. All inhomogeneous Wilson plaquette kernels
have nonnegative coupling, including zero. Their convolution remains
positive and trace class, with nonzero physical transfer. Thus the
original finite partition is positive throughout the interpolation.
The weighted full Wilson matrix is also accretive at nonnegative mass;
the original real Pfaffian orientation and continuation from large
positive mass prove a nonnegative fine marginal, including its
zero-mass endpoint.

I independently checked the canonical conversion in the source norm.
It cancels the source theorem's degree-two factor `(2 kappa)^(-1)`.
The two half-conjugated factors each have norm at most
`4 sqrt(m+7)` times their complete coherent row norm. Splitting two
full rows into their annihilation and creation parts gives four terms.
Their Grassmann reordering is done before applying the coherent map,
so the coincident contact is retained. Cauchy–Schwarz on the two row
parts gives exactly

\[
\|\widehat{\lambda(r)\lambda(q)}\|
\le32(m+7)\|r\|\|q\|.
\]

This is not a product of two independently mapped fields. The two
oriented Majorana hoppings combine into the single bilinear (4).
Its full twelve-coordinate coefficient matrix has six unit singular
values and six zero singular values. Applying the preceding row bound
to all six terms gives `192(m+7)` for the complete gauge-invariant
bond operator. The physical normalized trace bound is applied only to
that whole operator. No isolated colored row is treated as an operator
on the gauge-invariant physical space.

## Exact factorization and all boundary costs

Each spatial bond lies in at most six four-dimensional plaquettes,
and each gauge-action factor is between zero and two. Hence the gauge
cost is at most `12 beta` per cut bond per time slice, while the full
fermionic source cost is `192(m+7)`. Differentiating the same complete
partition and integrating the logarithmic derivative therefore proves
equation (9) with coefficient `192(m+7)+12 beta`.

At the cut endpoint all cross-box links occur in neither action. Their
normalized Haar integrals are one. Every remaining plaquette and
hopping is inside one spatial box, with the original onsite `m+4`.
All temporal holonomies remain independently integrated. The finite
Grassmann density factors before integration, and complete box blocks
have even coordinate count; both the Berezin ordering and reference
charge Pfaffian factor consistently. This proves the actual integral
factorization. It avoids the invalid inference that the constrained
physical Hilbert space must factor when spatial couplings are cut.

There are exactly `3 M^3/L` cut spatial bonds when a periodic side-`M`
cube is tiled by open side-`L` cubes. Comparing two such tilings on a
common multiple makes the open-box normalized logarithms Cauchy.
The pressure limit is finite for each fixed bare parameter pair and
temporal period. Its exact open and periodic errors are respectively

\[
\frac{3[192(m+7)+12\beta]}L,
\qquad
\frac{6[192(m+7)+12\beta]}L.
\]

Multiplying the second by the full number of spacetime sites gives
the stated extensive term and `N_t L^2` boundary remainder. No
physical-volume-independent bound on a separately chosen absolute
numerator or denominator has been inserted.

## Temporal limit, scalar normalization and retained sources

The canonical trace multiplier is precisely
`(2 kappa)^(-6 V_s)` per time slice. Indeed
`d chi=(2 kappa)^(6 V) d lambda`, so the canonical partition is the
hopping partition multiplied by `(2 kappa)^(-6 V)`. Equation (13)
retains that factor in the pressure rather than dropping an extensive
normalization.

For a fixed nonzero positive transfer, its eigenvalue sequence has
decreasing power norms. This makes the finite-volume normalized
logarithm decrease with temporal period. The spatial error is uniform
in that period, so the infinite-spatial-volume pressure also decreases.
The largest eigenvalue of one fixed open cube gives the stated finite
lower bound, independent of temporal period. This proves the
zero-temperature limit at fixed bare parameters. The uniform spatial
error then proves every joint spatial and temporal limit stated in
the proof, without exchanging unproved limits or asserting a temporal
convergence rate.

The existing scalar extraction identity is exactly
`Z_canonical=exp(v_(N,p)) Zhat_(N,p)`. Thus the new pressure theorem
bounds the combination `log Zhat_(N,p)+v_(N,p)` with its inherited
scalar convention; it does not estimate cancellation between the two
terms separately or select a new counterterm.

At action mass zero, the separately reviewed valence tower uses this
same complete normalized measure after all retained fermions are
integrated. The extensive scalar multiplies all source coefficients
and cancels from their normalized ratios. This joins the new pressure
statement to an actual all-depth source estimate; it does not award
those already reviewed source estimates a second time.

For the displayed moving bare coupling and side, the dimensionless
boundary error is exactly `(8064+288 log N)/N`. This does not establish
convergence of the moving pressure density or of a physical
vacuum-energy density after its powers of the lattice spacing and
counterterms are restored.

## Independent replay and decision

I ran the frozen checker with `python3 -I -B` and
`--source-root /workspace/scratch/5aff62b73364/wilson_dec09_input`.
It passed **148 exact assertions**, including five immutable-source
audits, and exited with code zero. The saved JSON is byte-identical
to the author's receipt, with SHA-256
`6df96c93fc18cba728076280ac8c407982297202bdbd127bd961670fdf5cc420`.

The checks retain the full four-spinor, three-color bond, all 48
coordinates of the stated antiperiodic open-box fixture, the complete
oriented Pfaffian factorization and canonical factor `4^24`. They
enumerate every plaquette in four complete cut geometries and test
the exact rational norm and spectral-power constants. These are
finite algebra and counting checks; they neither simulate the
interacting gauge pressure nor prove a thermodynamic limit by
numerical extrapolation.

Verdict: **accept the original fixed-bare-parameter pressure and
boundary theorem at its stated scope**. The separate
[full C18 scope review](wilson_spatial_pressure_dec09_scope_review.md)
records the limited default partial recommendation and every
remaining physical induction requirement.

## Accepted typography-only byte correction

The publication audit identified one literal carriage-return byte
`0x0d` in the display intended to label the temporal period as even.
I independently verified that replacing the exact bytes consisting
of an opening brace, `0x0d`, and `m even}` with `\mathrm{even}` is
the sole change to the reviewed proof. Reversing that one replacement
in the corrected 17,684-byte file reproduces the original Git blob
`9964a91641d72406398bf93a6b2802766252ef46` exactly. The corrected
proof has Git blob `a67208ef6c3a98a2ab31c75c3fdc72eabb8d2c9b`
and SHA-256
`ba6b373597366559ba1b69c71c9d41d6ce3f1525341c2da94221d204e7fa0709`.
This is a typography-only correction. No formula, mathematical
statement, hypothesis, scientific assessment or score changes. The
unchanged checker and its 148-assertion source-audited receipt remain
valid; no redundant algebra rerun is claimed.

Signed: ChatGPT GPT-6 Astra Pro, `/root/scope_audit_dec09`.
