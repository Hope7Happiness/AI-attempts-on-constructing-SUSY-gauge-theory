# Toward 40: complete compact and four-gluino calculations

**Reviewed score: Wilson–Majorana 35/100. The requested 40 is not yet proved.**

This packet advances the actual normalized averaged blocking map. It proves
new whole-domain estimates, calculates every quartic coefficient on a complete
finite lattice, and supplies complete small-field coefficient extraction.
The remaining full compact connected estimate is stated explicitly.
The milestone map is unchanged; partial results earn no completion points.

[Work packet and attribution](work_packet.md) · [Frozen score audit](score_audit.md) ·
[Issue #27](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/27)

Input assessment: `d64c0cdffbe046fd4fdcd7042a754d156ff189d6`.
Input proof: `724a2c5c7779f23ca1ae4438220ff155008e53eb`.
Concurrent upstream integration is preserved through
`76cceaa005b497bf3355ed6ad472d33e68477444`.

## 1. The actual averaged compact block is globally coercive

The new map integrates all **244 nonforest links per cell**, retaining the
80 forest Haar variables and every physical Majorana/source coefficient.
For a coarse edge, let the actual mean of its 81 path matrices have quaternion
norm \(t\), and let \(q\) be its real scalar part relative to the retained
coarse link. With the exact normalized SU(2) kernel and its Haar denominator
\(Z\), the compact potential relative to the staircase value is

\[
 V_g=4(1-q)+g^2\left[\log Z(4t/g^2)-\log Z(4/g^2)\right],
 \qquad 4(t-q)\le V_g\le4(1-q).
\]

This includes the canceled-average case \(t=0\). Exact noncommuting path
fillings prove, for every compact coarse field and its staircase refinement,

\[
 \boxed{S_W(U)+\sum V_g
 \ge\frac1{1704}\sum_{e\notin\mathrm{forest}}
                     \|U'_e-E(\bar U)_e\|^2
 \ge\frac1{1704\pi^2}\sum_{e\notin\mathrm{forest}}|u_e|^2.}
\]

The finite word certificate checks 244 residual rows, 324 averaging paths and
2,916 plaquette factors. The new weighted column count is exactly
\(1134/81=14\), combined with the residual bound 192 and 27 boundary links
per coarse edge. No assumption that the new law equals the former 240-link
conditional law enters this calculation.

On the identity-coarse fiber, the complete fine-Pfaffian probability of
\(k\) specified link excursions obeys the volume-independent marginal bound

\[
 \mathbb P\bigl(|u_e|\ge r\text{ at all specified }k\text{ links}\bigr)
 \le B_{\rm av}^{,k}
       \exp\!\left[-\frac{k r^2}{13632\pi^2g^2}\right].
\]

The domain and the existence constant \(B_{\rm av}\) are specified in the
proof; its numerical value is not claimed. The estimate carries the complete
retained-source polynomial in its stated integrated norm. It is a marginal
bound, not an arbitrary-exterior conditional or connected-logarithm bound.

[Compact coercivity](compact/averaged_compact_coercivity.md) ·
[Complete Pfaffian and sources](compact/averaged_full_pfaffian_tail.md) ·
[Independent review](compact/independent_review.md).

### Local cuts now retain exact normalization

The gauge action has an exact decomposition into on-site confinement plus
individually nonnegative functions of bounded support. Every specified cut
retains all physical variables in the original integral and has the complete
comparison Hessian bounds

\[
 \frac1{3408}\mathbf1\le H_{g,G}^{\rm cut}\le\frac{217}{9}\mathbf1.
\]

For a set of rough cells \(D\), its complementary cells \(G\), and its
one-cell collar \(J\), the full determinant ratio is

\[
 1\le
 \frac{\det H_g}{(1/3408)^{732|D|}\det H_{g,G}^{\rm cut}}
 \le\left(\frac{246512}{3}\right)^{732|J|},
 \qquad |J|\le81|D|.
\]

The complete fine-Pfaffian interface has bounds
\(25920^{-486|J|}\) and \(25920^{486|J|}\). The retained Gaussian and
every original source contact also have explicit collar bounds. These
comparisons cancel the exterior-volume normalization loss. Their connected
gauge integral is the remaining step.

[Positive cuts and exact interface factors](compact/positive_cut_decomposition.md).

The comparison extends to the actual nonlinear scalar good partitions,
including their full fine Pfaffian and exact Haar density. On the specified
common physical product balls, the normalized cut interpolation has Hessian
at least \(1/6816\), exactly zero color mean, and
\(1\le Z_0/Z_1\le\exp(62366400|J|)\). The resulting mixed compact
good/bad ratio has the explicit per-bad-cell decay
\(\exp[-g^{-1/4}/(3408\pi^2)]\) multiplied by the complete constant in
equation (19) of the proof. Every Gaussian power of \(g\) cancels in that
ratio. This bounds the scalar free-energy correction uniformly in volume;
the source-dependent connected differences still need spatial decay.
[Nonlinear normalization and full compact mixed-region bound](compact/nonlinear_cut_partition.md).

## 2. A complete nonzero quartic from the whole compact integral

The full quartic of the negative logarithm is exactly the alternating sum
of the three covariances of retained quadratic coefficients, under the actual
lifted compact law. The fine Pfaffian occurs in that law; the distinct
physical law includes the additional retained Pfaffian. All source contacts
are written before either integration.

On the complete thermal \(3^4\) lattice there are

\[
 972\text{ fine Majorana coordinates},\qquad
 732\text{ nonforest gauge coordinates},\qquad
 12\text{ retained Majorana coordinates},\qquad
 \binom{12}{4}=495\text{ quartic coefficients}.
\]

Every coefficient has been computed exactly: **78 are nonzero and 417 are
zero**. The first nonzero entry of the repository's fixed ordered convention
has the exact full-compact weak-coupling limit

\[
 \boxed{
 \lim_{g\downarrow0}g^{-2}
 [\chi_0\chi_1\chi_3\chi_4]
 \left(-\log\frac{\rho(1,\chi,0)}{\rho(1,0,0)}\right)
 =-\frac{3395}{6561}.}
\]

The entire rational catalog is certified by integer residuals in the original
complete linear systems. A second calculation solves the exact temporal
source equations and integrates the complete 324-edge gauge quadratic form
by a different method. It reproduces **all 495 rational values**, with shared
catalog SHA-256

`9061b94b2ba9cc217a2d6f9602f1fdf773e40be9189ee079f456edc1755b3dcd`.

The complete three global color Ward variations vanish exactly. The new
compact coercivity proves that the Gaussian result is the limit of the
**entire compact integral at fixed volume**. The leading full kernel also
has a volume-independent rooted bound. Its finite-coupling remainder in that
same rooted norm remains unproved; these two different uniformities are not
interchanged.

[Full analytic proof](quartic/actual_compact_quartic.md) ·
[All rational coefficients](quartic/rational_quartic_certificate.json) ·
[Different exact calculation and scope review](quartic/independent_review.md).

## 3. A globally positive reference with exactly the same free family

The complete compact reference is constructed by first taking the analytic
square root of the actual scalar free symbol, covariantizing its whole
winding sum, and taking the trace of the resulting Hermitian matrix square.
With the inherited \(\alpha=(2/\pi)^{12}\), it obeys

\[
 S_j^+(U)\ge\frac\alpha{722}S_W(U),\qquad
 S_0^+(U)=S_W(U),\qquad
 \operatorname{Hess}_{\rm flat}S_j^+=H_j.
\]

Every momentum alias, winding and block noise of the existing repeated free
family remains. Combined with the compact block estimate, this gives the
all-depth unshifted reference bound

\[
 S_j^+(U)+\sum V_g
 \ge\frac\alpha{1230288\pi^2}
                \sum_{e\notin\mathrm{forest}}|u_e|^2.
\]

The exact physical density keeps the entire difference
\((S_j^+-S_j)/g^2\) in its interaction. No bound on the actual changed
interaction is inferred from reference positivity. The finite certificate
uses rational complete fields to verify the construction identities; the
all-depth analytic result is the separate written theorem.

[Reference theorem](reference/positive_compact_reference.md) ·
[Exact checks](reference/positive_reference_certificate.json) ·
[Separate review](reference/independent_review.md).

## 4. Every extracted coefficient and source mark is retained

The good-field output's full scalar normalization, both determinants, Haar
Jacobian, retained quadratic and connected interaction are explicit. Its
complete coefficient norm gives every retained/source degree at once. At
retained radius \(h_\chi\le2\), the sum of all degrees at least \(n\) has
the bound

\[
 \|\text{all retained degrees at least }n\|_{a,h_\chi,\rho}
 \le(h_\chi/2)^n\epsilon_{\rm out}.
\]

The proof defines \(\epsilon_{\rm out}\) by the existing full small-field
estimate, including central-source terms; every higher degree remains in
this sum. A complete shortest-path family fixes the quadratic extraction,
including tied paths on finite tori and the exact thermal seam signs.

The increasing-coordinate forest has a nontrivial transformation under a
spatial permutation. The exact full-field rational counterexample gives
\(\|Q-Q'\|_F^2=429056/114075\). Thus the microscopic six-channel symmetry
reduction cannot simply be imposed on the retained auxiliary field. A
conservative complete complex tensor family has

\[
 1\text{ vacuum}+6\text{ mass}+40\text{ derivative}
     +21\text{ curvature-square}=68
\]

directions before additional proved symmetry or reality restrictions. This
does not assert 68 independently generated real physical couplings. The
original physical functional still has its microscopic symmetry through its
exact source dictionary.

[Complete coefficient extraction](extraction/complete_coefficient_extraction.md) ·
[Forest identity and allowed tensor family](extraction/forest_symmetry_and_channels.md) ·
[Independent review](extraction/independent_review.md).

Two further complete identities concern the whole compact law. The relative
Majorana boundary logarithm has a convergent connected representation in all
background variables, with each atom anchored at a crossing hopping and all
scalar, retained and original source terms explicit. Separately, every even
degree of the full retained negative logarithm is the alternating sum over
all pairings of their gauge cumulants. For \(2n\) unit complete retained
rows its absolute value is bounded by \((2n)!3^n/2\) at nonnegative mass,
and by \((2n)!6^n/2\) throughout \(|m|\le1/2592\). These are
individual-coefficient bounds; summability over separated positions remains
a separate requirement.
[Complete boundary insertion](extraction/connected_boundary_insertion.md) ·
[All-degree compact cumulants and original contacts](extraction/full_compact_cumulants.md).

## 5. Two exact boundaries on the next argument

An explicitly checked rough exterior of the **actual averaged map** gives
a conditional good-event upper bound with the positive exponent coefficient
at least \(616/27\), so its conditional bad probability tends to one.
A correct connected argument must retain the exterior's own cost.
[Calculation](compact/averaged_rough_exterior_obstruction.md).

Separately, entire local gauge-invariant interactions can have an arbitrarily
small complete C11 chart norm while their normalized compact law concentrates
outside that chart. The example retains all fine/coarse coefficients and
the augmented connected supports. It is a boundary on a proposed uniform
implication for candidate inputs, not an asserted physical Wilson output.
The actual initial interaction remains zero.
[Construction and exact probability bound](reference/small_chart_global_boundary.md).

The next theorem must bound the **connected relative compact activities**
with the proved cut normalizations, full Majorana factors and original
sources inside the same gauge integral, then establish its curved-domain
and interacting-step applicability. C07, C12 and C13 retain their existing
acceptance criteria and remain partial.

## Exact finite replays

```sh
python -I -B n1/research/stage40_20261124/compact/verify_averaged_compact_fillings.py
python -I -B n1/research/stage40_20261124/compact/verify_averaged_rough_exterior.py
python -I -B n1/research/stage40_20261124/quartic/verify_actual_gaussian_quartic.py
python -I -B n1/research/stage40_20261124/quartic/verify_rational_quartic.py
python -I -B n1/research/stage40_20261124/quartic/verify_independent_quartic.py
python -I -B n1/research/stage40_20261124/quartic/verify_cut_supports.py
python -I -B n1/research/stage40_20261124/extraction/verify_forest_channels.py
python -I -B n1/research/stage40_20261124/reference/verify_positive_reference.py
```

These programs passed at their declared finite scope. The independent review
files identify who replayed each result and distinguish those checks from
the written analytic proofs. The frozen score audit remains **35**, with no
change to either native route.
