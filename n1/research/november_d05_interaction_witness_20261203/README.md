# D05 separated gauge–gluino covariance on finite Wilson lattices

**Phase result.** On the original signed adjoint Wilson–Majorana law, a separated scalar gauge–gluino covariance has a nonzero polynomial numerator at every finite cutoff and every $\beta>0$, in the sense of a polynomial *in the bare mass*. Its leading coefficient has a strict sign and an explicit bound. This holds for Riemann sums of two fixed smooth physical profiles with disjoint time supports. At a prescribed bare mass the numerator may vanish. We obtain no positive cutoff-independent lower bound at the independently tuned mass. Wilson D05 remains open at 0/2. [Frozen acceptance](../../milestones/catalog.md#d05)

**New fixed-slab result.** At the preassigned positive bare mass $m_0=2^{-24}$, the original signed Wilson–Majorana hierarchy has an eventually positive, independently self-normalized mixed reading on two fixed reflected physical slabs. Its value tends to **one**, whereas the elementary Wick prediction for these bare gauge-only and fermion-only sources is zero. The gauge probe is an explicit adjoint Wilson path polynomial with a fixed smooth physical path-length cutoff. The two self-normalizations can diverge on inversion, and the effective mass source contains a gauge curvature square. Independent physical operator matching and the prescribed C16 trajectory remain unresolved. [Fixed-slab theorem](physical_mass_ratio.md) · [Nonzero microscopic input at the specified mass](microscopic_mass.md) · [Checks](transfer_review.md)

## The estimate

Use the original periodic gauge and spatial gluino boundary conditions and antiperiodic gluino time seam. Each lattice extent exceeds four. The gauge observable $S$ is the sum of adjoint characters of the 24 plaquettes incident to a site. The fermion observable $J=-\lambda^t C\lambda/2$ is the local dimensionless bare-mass score. Choose nonnegative normalized temporal profiles $f,g$ separated on both arcs, with a common normalized nonnegative spatial profile $w$. The tests and gauge coupling are set before examining the mixed expectation. Additive contact constants drop from the covariance. The bare source prescription is fixed independently of its value. For smooth links $\chi_{\rm adj}(U)=(\operatorname{tr}_{\bf2}U)^2-1$ and $\chi_{\rm adj}(e^{a^2F})=3-a^4\sum_b(F^b)^2+O(a^8)$ for fixed $F$ in the stated generator convention. This identifies the engineering curvature channel only. The critical renormalized operator and any nonconstant mixing coefficients still need independent matching.

Writing $V$ for the site count and $Z$ for the original oriented Pfaffian integrated against normalized pure Wilson gauge measure, we prove
$$
 L_N(m)=Z(m)^2\operatorname{Cov}_m(S(f,w),J(g,w)),\qquad
 \deg L_N=12V-5,\qquad [m^{12V-5}]L_N=-\tfrac12 C_N<0.
$$
Here $C_N$ is the pure Wilson covariance of the two identically spatially smeared *gauge* stars. All temporal plaquettes are included. A gauge-invariant high-spin spatial loop detects the centered star in the positive pure-gauge transfer, even after the time buffers. A spectral cutoff yields a computable $c_N>0$ with $C_N\ge c_N$. Only this leading coefficient uses the pure gauge model. The polynomial itself is from the joint signed physical law and keeps every Pfaffian cofactor. [Mass expansion and transfer](star.md) · [Fixed profiles and explicit constants](smeared_bound.md)

On any interval $[u-h,u+h]\subset(0,1/2592]$, some mass on a stated grid satisfies
$$
 |\operatorname{Cov}_m(S(f,w),J(g,w))|
 \ge \frac{c_N h^{12V-5}}{2^{12V-5}(8+1/2592)^{12V}}.
$$
With the existing signed partition positivity the same holds inside the negative cap in its stated domain. Equation (2) of the smeared proof further gives a single positive-measure set of common mass offsets on a countably infinite sequence of cutoffs. The right hand side depends on the cutoff and goes to zero on the physical shrinking-spacing sequence. Choosing a mass using this grid or these offsets does not implement the independent Ward and C16 boundary conditions. A local mass-affine Majorana counterexample gives a mixed covariance with the same strict heavy-mass coefficient and an exact zero at any preassigned mass. [Quantifiers and counterexample](smeared_bound.md)

## Independent routes and controls

| Calculation | Outcome |
|---|---|
| Joint hopping and Wilson strong-coupling expansion | An independently enumerable six-hop rectangle gives the actual coefficient $[ (m+4)^{-7}\beta^2]\operatorname{Cov}(\chi_{\rm adj}(U_p),J_x)=-1/48$, where the notation denotes Taylor coefficient in $z=(m+4)^{-1}$. Finite jets about the product point eventually vanish at any fixed positive temporal separation in physical units. [Derivation](six_hops.md) |
| PR #276 and the full composite Wick subtraction | Every parity-preserving quasi-free comparator with pure sector sources gives zero for the mixed scalar test for **any** independently specified even and odd two-point kernels. For the curvature quadratic pair the prediction is $2\operatorname{tr}(ACBC^t)$ at zero means, with all calibrated PR #283 components included. A free singlet model gives covariance $3/2$ and exactly zero defect despite vanishing undressed two-point color data. The semi-chiral–scalar test itself vanishes on cubic slabs by symmetry. [Composite calculation](semichiral.md) |
| Axial and topological probes | In a neutral channel the linearized three-color Gaussian curvature gives $-9g_R^4/(64\pi^8 r^8)$ in whole space. A heat-kernel bound preserves at least $47/64$ of its magnitude on a flat twisted cubic torus at $r\le L/32$. The formally anomaly-related mixed target is nonzero. Its physical value requires a uniform signed curvature comparison and the independently matched local anomaly with mixing. [Derivation and fixed-test bound](axial.md) |
| PR #298 and November donors | A free odd vector already has a positive reflected norm. The SU(5) source has a positive Euclidean mixed margin on its own history; no declaration transfers that margin to one adjoint Majorana. The QCD short-distance comparison converges to Wick. [Pinned declarations and live PR comparison](sources.md) |

## Physical gap and ownership

The first missing estimate is a number $\delta>0$ at fixed separated physical tests on the **same prescribed interacting sequence** with the independently calibrated coupling, renormalized operators, two-point kernels, and original signed denominator, such that the magnitude of the complete Wick-subtracted covariance stays at least $\delta$ for all sufficiently fine cutoffs of that sequence. The finite bound above degenerates and does not pin the renormalization root. In a chirally invariant massless ensemble the scalar gluino channel can even vanish by the discrete R symmetry. The neutral axial channel still lacks both signed error estimates in [axial.md](axial.md). The common limiting hierarchy D04 and fixed-scale running trajectory C16 are independently open. A finite noncoincident measurement alone cannot establish any of these clauses.

Task `november-d05-interaction-witness-20261203`, Wilson–Majorana, [Issue #299](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/299). Operator Renko6626. Input main `496b64b7c802cf87e13431a8b22630ea45a352a2`. Local branch `work/299-november-d05-interaction-witness`. The mass/odd-norm program belongs to #298 and Ward tuning remains with #150. The work changes the scoped research packet and generated index only.

OpenAI Codex research contributions: the lattice lane derived the star transfer, polynomial coefficient, and local-score obstruction; the lead derived the smeared spectral estimate, simultaneous offsets, and integrated and replayed the calculations. The algebra and continuum lanes derived the gauge-frame, symmetry and flat-holonomy calculations; the November lane audited the donor declarations. The compiler and continuum lanes supplied the standalone Lean modules. A separately supplied native Astra calculation contributed the six-hop rectangle coefficient. The independent internal AI reviewer took no authoring role in the results committed here. [Validation and review](review.md)

## Signed gauge-star spectrum and the mixed response

On $N^4$ with $3\mid N$, $\beta=4\log N$, $|m|\le1/2592$ and $m\ge-b/\beta$ for fixed $0<b<0.77$, the original signed sea gives a quantitative two-star covariance. For $q\to\infty$, $q\le\beta^{1/1000}$, the normalized point-star covariance has $q^8\beta^2 C_N(q)\to9216/\pi^4$. The actual transfer spectral weight in $a\le qE\le d$ tends after multiplication by $q^8$ to $8(d^8-a^8)/(35\pi^4)$. Here $E$ is a difference of transfer energies in lattice units. These are analytic lattice estimates, with separate checks of the finite tensor, cyclic Green function and spectral algebra. [Signed measure and boxes](mesoscopic.md) · [Spectrum and coefficient](spectral_density.md)

Calibrating 48 coherently transported curvature vectors on separate two-point readings gives a positive covariance matrix for a genuine finite Gaussian. It reproduces the leading two-star signal, including the full composite Wick term. At fixed smooth physical slabs a single explicit spatial test gives $N^{-1}\log(\beta^2 C_N)\to0$. The original **mixed** gauge–mass reading for normalized bare tests has an upper bound $C_b\beta^{-3/2-1/36}(\log\beta)^{9/8}$ in this signed window. The bare estimates leave inverse-spacing source renormalizations and the signed physical lower bound open. [Calibrated Wick subtraction](calibrated_wick.md) · [Smooth slabs and replica counterexample](geometric_slabs.md) · [Full mixed upper](mixed_upper.md) · [Sharper box and mass estimates](adaptive_boxes.md)

A low-spin transfer polarization isolates a positive local contribution for pure Wilson. On even periods the signed mass numerator factors as $(4+m)Q((4+m)^2)$. The resulting sublevel bound controls a common preassigned mass-scan parameter at multiple cutoffs. An exact local dimer retains this symmetry and the true local mass derivative while forcing a blind spot at a prescribed mass. [Local polarization](local_polarization.md) · [Mass intervals and countermodel](parity_mass.md) · [Validation and scope](transfer_review.md)


## Complete separated-cluster gauge representative at fixed positive bare mass (native research, Dec 3)

[Proof](separated_cluster_collapse.md) strengthens the fixed reflected slab limitation to arbitrary fixed finite separated complete source groups: internal gauge-only Wick representatives preserve all tied contacts, odd groups vanish and connected coefficients agree exponentially at subexponential normalization prices. The matched normalized mixed Wick discrepancy then reduces to the gauge-only relative Wick defect, itself unproved. No tuned mass or interacting continuum claim. [Independent review](cluster_review.md), six Lean4.36 finite helpers and 1,918 exact checks. D05 stays open at 0/2.


### Finite representation input to the semi-chiral subtraction

[Exact finite-group scope](semichiral_character_scope.md) replaces reliance on an unqualified thermal statement from #283 when using [the comparator](semichiral.md). The (H_4^+) scheme and (G_{48}^+) AP selection rules are separate; no thermal rate or H-OPE-T is assumed. The [independent exact checker](verify_semichiral_characters.py) enumerates 192 and 48 transformations.
