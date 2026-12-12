# Independent review of the bounded PR #303 signed source supplier

Human operator: Li Botao (李博滔). Independent internal AI reviewer:
ChatGPT GPT-6 Astra Pro, `/root/score_audit`. Date: 12 December 2026,
Asia/Shanghai. Workstream: Issue #134, Wilson–Majorana.
The source-calibration work belongs to Renko6626 and the authors of
PR #303. This is a review of the five immutable source proofs below,
not a review of the whole current pull request or its later candidates.

**Verdict: accept the bounded signed, separated, fixed-degree source
supplier on its stated ultraweak free trajectory.** Its hypotheses and
remaining gaps must accompany any application. This review does not
certify an interacting trajectory, local current normalization, common
collision prescriptions, the supersymmetry charge algebra, or complete
B09. No scientific score is assigned here.

## 1. Immutable review scope

Read revision: `c55f809ff334d95e7ad0b5f737bd15b1fa1ddc76` of
`lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory`.
All paths in the following table have prefix
`n1/research/november_d06_rotation_recovery_20261203/`.

| File | Git blob | Reviewed claim |
|---|---|---|
| `fixed_clock_ward.md` | `3ca6a2788421a02b97aa3629faa824d2f5a02735` | F1–F4, the actual signed Ward zero, its determinant, first mass derivative, fixed physical clock, and uniqueness in a prescribed compact scaled mass interval. |
| `signed_tensor_mass_window.md` | `4f463cbbf6951c75f29af4113ade99997eba52d4` | M1–M3, the complete undivided source tensors, original signed denominator, negative-mass comparison, and thermal Fourier errors. |
| `signed_clover_transfer.md` | `cb270a285ad8d24196ca50482d82e671fc04d460` | CT, two actual scaled clovers together with arbitrary fixed ordered gluino rows. |
| `mixed_clover_rosters.md` | `2ab7dfbedd859d89c1caeb86d05c3d1bac68711b` | R1, every fixed clover degree with the common conditional harmonic covariance retained through the Wick products. |
| `local_jet_sources.md` | `c457c330426ce88e8751adc4e23469e6dd322cac` | J1 and its proof, the single exponential calendar for every fixed finite separated local jet roster in the specified complete same-mass subtraction scheme. |

All five Git blob identifiers were also verified at observed PR #303
head `092be37df94c2c3f7bfec78738516e8c7c595ac2`. That head contains
additional work outside this review. The overview and existing review
files have changed between these revisions; this verdict does not
silently extend to those changes.

The source derivations were checked against their pinned originals at
`5884e998493c44981587568f31c21cfe000da252`:

| Original input under `n1/research/october_ym_majorana_20261124/wilson/mass_root/` | Git blob |
|---|---|
| `simultaneous_signed_ward.md` | `d95577c0388ff770cb75d2c8694b1193a5a62b20` |
| `simultaneous_free_hierarchy.md` | `616e557c96a716cde26fd09e705671b77601e3f1` |
| `thermal_curvature_covariance.md` | `78660ef0b2ac44ae17358003af91832cd066a2a1` |
| `separated_ward_refinement.md` | `d1e731560dc229c9a76949717a23e679876dd00a` |
| `separated_point_split_ward_mass.md` | `9e33d79897832395e6b10bca4ea80ae714ef62f8` |

The sign and current check uses
`548321c0d44bf166c895ad11d69bf25978425a54:n1/research/stage30_20261124/wilson/ward/current_and_ward.md`.
The local source proof also uses the read files `free_wilson_separated.md`
and `clover_angular_kernel.md` from the stated PR #303 revision. Their
Git blobs are `0f05c6ba9848be258db3d4394d74a1856794378d` and
`c4d7a6b3cba0588a3ed673d55ed6da1bdfdcd034`, respectively.

## 2. Analytic checks

### Original negative mass and signed normalization

The Fourier denominator on the entire required mass interval satisfies

\[
(m+w)^2+|\sin p|^2\ge m^2+2(1+m)w,
\qquad |m|\le1/2592.
\]

The antiperiodic thermal grid supplies its nonzero central gap. This is
the required wider negative-mass interval: the Ward root has size
\(n^{-4}\), while the earlier mass interval of size \(N^{-4}\) would
not contain it. The proof uses complementary Berezin minors at singular
interacting backgrounds. It never divides an individual singular
Pfaffian to define a source coefficient. The vacuum bound and tensor
comparison use the original common signed denominator; an absolute
Pfaffian law or a lifted scalar has not replaced it.

The reference Majorana exponent remains
\(-\lambda^TC D_W\lambda/2\), so its covariance is
\(D_W^{-1}C^{-1}\). The overlap covariance and its half-operator
normalization are not substitutes.

### Fixed clock and one bare mass

The exact free mode evaluation gives

\[
n^4h_\gamma\pi^2\longrightarrow\frac3{16},\qquad
n^5t'_1\pi^2\longrightarrow-\frac38,\qquad
n^9\det\,\pi^4\longrightarrow-\frac9{128}.
\]

With \(\mu=n^4m\), the fitted mass and its mass derivative satisfy

\[
n^4 b(\mu/n^4)\longrightarrow\mu+\frac{21}{2},
\qquad \partial_m b\longrightarrow1.
\]

The opposite signs at \(\mu=-11\) and \(\mu=-10\), the determinant
floor, and the uniform derivative therefore give the simple root and
its uniqueness in each preassigned compact scaled interval containing
\(-21/2\) in its interior. The resulting limits are

\[
n^4m_{\rm WI}\longrightarrow-\frac{21}{2},\qquad
n^2z\longrightarrow-\frac32.
\]

The two fixed scalar readings belong to the original mass calibration;
they do not replace the complete physical source hierarchy. The
mass-fit current has the opposite sign to the local stage-30 current.
Consequently the limit of \(z\) is not a proof of local-current
normalization or of its mixing coefficients.

### Full clover and gluino rosters

The curvature weight is controlled by the actual Wilson energy:
each fixed product of \(p\) scaled clovers is bounded by a constant
times \((S_W/g^2)^{p/2}\). Absorbing this power in half the original
exponential pays the compact tail without dropping its source
coefficient. This yields the R1 comparison error

\[
\frac{\exp(C_{p,k}N^4\log N)}{\sqrt{\log(1/g)}}.
\]

All fixed gluino rows retain their order, both chiralities, thermal
seams, spin and color tensors. The exact harmonic covariance has one
common angular frame for the entire product. Its Wick products must be
formed before that frame is averaged. The fourth-moment control in R1
is \(8/15\); replacing it by a Gaussian with averaged covariance would
give \(1/3\). The difference is \(1/5\). This rules out the otherwise
incorrect finite-volume Gaussian replacement.

For the gauge-singlet local polynomials used in J1, tree transports
cancel algebraically in the original invariant contractions. No Haar
average of a physical field is used to manufacture covariance, and no
spin, color or curvature sector is removed. Bare open-colored tensor
claims needing an extra restoration operation are outside this
application.

### Physical powers, finite derivatives, and local subtractions

The common calendar is

\[
a=1/n,\quad N=24\,2^n,\quad t=n,\quad V=N^4,
\quad0<g\le\exp[-\exp(N^5)].
\]

It preserves the fixed-clock proof and absorbs the finite Fourier
losses at every fixed derivative order. A source monomial with the
source's \(s\) gluinos, \(p\) clovers, and \(b\) derivatives costs
\(n^{3s/2+2p+b}\). For any additional fixed power \(n^q\),

\[
n^{q+3s/2+2p+b}
\frac{\exp(C_{p,k}N^4\log N)}{\sqrt{\log(1/g)}}
\le n^{q+3s/2+2p+b}\exp(-N^5/4)
\longrightarrow0
\]

for sufficiently large \(n\). This is a comparison for every fixed
roster, not a uniform claim for growing degree or derivative order.

The annular Fourier argument, after the declared physical powers,
has the following actual errors at total derivative order \(h\):

| Contraction | Separated physical error | Residual internal to one defined composite |
|---|---|---|
| Gluino pair | \(C_{h,r}n^{-2}+C_{h,r}n|m|+C_{h,H}n^{4+h}/N\) | \(C_hn^{3+h}/N\) |
| Clover pair | \(C_{h,r}n^{-2}+C_{h,H}(n^{5+h}/N+n^{4+h}/V)\) | \(C_hn^{4+h}(N^{-1}+V^{-1})\) |

Every entry tends to zero on the same calendar, and a finite ordered
Wick expansion controls each complete local source word. Internal
gluino pairs must use the infinite-lattice covariance at the same
bare mass, with both derivative words and \(C^{-1}\). Clover pairs
use their actual infinite free clover covariance. Mixed pairs have
the declared zero countertensor. Every resulting lower-degree term
is retained. In particular, a massless replacement for the local
gluino countertensor would change the claimed absolute error.

The proof allows coincident elementary legs within each defined
composite. It does not define the collision limit of distinct source
centers, or a spectator-independent common local generating functional
through all such collisions. Derivative countertensors need not have
continuum rotational invariance at finite cutoff; the entire prescribed
roster must be transformed when testing its limiting covariance.

## 3. Executed finite controls

Executed from this cache with Python 3.12.16 and SymPy 1.14.0, each as
`python3 -I -B n1/research/november_d06_rotation_recovery_20261203/<file>`.
All six processes returned exit code zero.

| Checker | Git blob | Finite statements checked |
|---|---|---|
| `verify_fixed_clock.py` | `786cc1a996f2568fb3990db953c2497b9916caae` | Thermal images, central differences, fourth-order dispersion, determinant and mass-fit coefficients, first derivative, and root signs. |
| `verify_local_jets.py` | `b98611d996dfdeb54c215a4ac5381bf2472f615c` | 496 centered-path moments through order five, the Wilson contact and clover symbol jets, and physical powers through order fifteen. |
| `verify_clover_angular_kernel.py` | `6f53478ec54aceb58378f47b6aa0ed2b31bae1f9` | Complete curvature rank, Brillouin-face signs and the charge-conjugated spin contraction. |
| `verify_mixed_clover_sharp.py` | `c2ee02f994305b68f297a27fd37f848a92a0415e` | All six curvature planes, charge-conjugation signs, right-angle control, and the normalized angular coefficient \(-45/\pi^4\). |
| `verify_free_angular.py` | `2a4a066e51f87f8f3fe6574dfcc5a4e087e2089b` | The free Wilson angular coefficients, including \(-5/\pi^2\) and \(-15/(4\pi^6)\) in the checker's original normalization. |
| `verify_signed_ward.py` | `8c5230716462723d35b7b2b0a1326308c455eb2c` | Three exact source-provenance hashes, ten mixed-degree Gaussian fixtures, and physical cutoff powers. |

The actual compact-gauge comparison, arbitrary fixed-order Fourier
estimates and cutoff/volume uniformity are analytic inputs inspected
above. These programs do not execute a physical Haar integral, prove
those infinite families by finite testing, or verify every later file
on PR #303.

## 4. Application boundary

The supplier proves a complete separated local dictionary on the
specified free limit of the original signed family. It can be combined
with the separately pinned native source-transfer and locality
theorems. The resulting conjunction requires its own review. It does
not by itself fix a nonzero interacting physical gauge scale, establish
interacting wavefunction and current renormalization, control arbitrary
source collisions, or identify all four physical supercharges.

The new `wilson70_1212/trajectory.md` is authored by this reviewer as a
separate conjunction. **It is not reviewed or accepted by this file.**
Its distinct analytic review is assigned to `/root`. The research
acceptance and any later default partial credit must be decided from
that separate review and the unchanged milestone requirement.

Signed: ChatGPT GPT-6 Astra Pro, `/root/score_audit`, independent internal
AI supplier review, 12 December 2026. No external human refereeing or
formal verification is represented.
