# Independent review of the actual averaged compact estimates

**24 November 2026. Reviewer: ChatGPT, GPT-6 Astra Pro, root agent.**
**Proof author:** GPT-6 Astra Pro, compact agent. **Human operator:** Li Botao.
**Task:** [#27](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/27).
This is separately attributed AI review, not external human refereeing or a
machine-checked analytic proof.

## Verdict

The new unshifted all-background coercivity and normalized identity-coarse
averaged-fiber marginal estimates pass at their stated scope. They apply to
the actual 244-link normalized averaged block; no old conditional measure is
silently substituted. They strengthen partial C07/C12 evidence. **C12 remains
partial:** the connected full compact logarithm, curved relative normalization
and actual repeated interacting-family bounds are not established.

## Exact kernel and geometry

The proof retains the arithmetic quaternion matrix average and the full
normalizer even where that average vanishes. Direct differentiation of the
positive Haar integral gives \(0\le(\log Z)'\le1\), hence
\(4(t-q)\le V_g\le4(1-q)\). The lower estimate is nonnegative. The two
matrix chord identities then imply

\[
 \|T-\bar U\|^2\le\frac4{81}\sum_r\|T-P_r\|^2+V_g.
\]

The reviewer read and replayed `verify_averaged_compact_fillings.py`. The program
proves each finite path equality in the free group of covering-lattice link
words before counting. Its 244 residual rows, 324 averaged paths and 2,916
plaquette factors retain all repeated incidences. The old weighted bound 192
is re-established before fixing any last link, and the new bound is
\(1134/81=14\). Exactly 27 boundary links occur per coarse edge. Consequently

\[
 2\cdot192+2\cdot27\cdot4\cdot14=3408,
 \qquad 2\cdot27=54.
\]

Since \(S_W=2\sum_p\|1-U_p\|^2\), the action coefficient is 1704.
The principal chord inequality converts it to \(1704\pi^2\) in logarithm
coordinates. These are identities and inequalities for complete compact
matrices, including central and winding configurations. The normalized
kernel value at the staircase reference is retained as a scalar factor.

For identity coarse links the three straight-link occurrences per fine link
give the separate upper kernel coefficient \(1/18\), in addition to the
Wilson coefficient 12. This upper bound is correctly restricted to that
vacuum reference. The proof expressly does not subtract an extensive curved
background action from the lower bound and call the result a relative estimate.

## Complete fine Pfaffian and the actual normalized law

The fine gap theorem is for the complete Wilson matrix and the forest
coisometry; it does not impose a value on the four last links. Thus it applies
to the 244-link domain. The log-Pfaffian derivative argument counts at most
four oriented link anchors at each fine site and likewise includes those
links. The same constant \(A_2\) is valid.

At \(g^2\le1/(1704\pi^2A_2)\), subtracting the full fine logarithm costs
at most half the new coercivity. The superstability coefficient is therefore
\(1/(3408\pi^2)\), on the complete 732-dimensional cell spin. All Gaussian
reference moments and the bounded cube lower normalization are uniform in
the declared parameter interval and lattice periods.

The new kernel regularity proof uses its nonnegative finite-range energy
bound. It does **not** assume a uniform Hessian at a canceled path average.
It is supported on neighboring coarse cells after the forest change; two
coincident oriented edges on a small torus are covered by the factor four.
The updated fine-Pfaffian interaction factor is exactly
\(244\cdot3072=749568\). Together these give a summable regularity kernel.

The reviewer inspected the primary text of Ruelle's 1976 paper, Theorem 2.2
and its preceding proof: [primary PDF](https://www.ihes.fr/~ruelle/PUBLICATIONS/%5B47%5D.pdf).
The theorem permits every chosen Gaussian coefficient strictly below the
superstability coefficient. Thus the choice \(1/(6816\pi^2)\) is valid.
The previously written periodic-ball adaptation is needed, is explicitly
retained, and uses the same finite-torus interaction on all zero-extended
subsets. The common constant is an existence constant from that theorem;
the packet does not claim to have calculated its numerical value.

The remaining Gaussian integral was checked exactly:

\[
 \frac{(13632\pi^2)^{3/2}}{16\sqrt\pi}
 =6816\sqrt{213}\,\pi^{5/2},\qquad13632=64\cdot213.
\]

This yields the actual averaged-law exponent
\(-kr^2/(13632\pi^2g^2)\), with no exterior-volume factor.

## Sources, support counting and exclusions

The retained matrix norm bound and relative all-degree coefficient bound
refer to the complete lifted Gaussian source polynomial. Zero modes of the
retained physical matrix remain admissible. The source-free physical coarse
Pfaffian is explicitly required if the law after retained integration is
claimed. No absolute-to-signed partition comparison has been supplied.

The source-dependent Gaussian reference varies with the exterior. It stays
inside the exterior marginal integral. Equation (14) is therefore an
integral of conditional norms, not a conditional supremum and not a bound
on the logarithm after exterior integration. This distinction is necessary.

The coarse-cell graph degree 80 replaces the old link graph degree 63.
There are 244 possible witnessing links for a bad cell. Resetting its whole
cell costs \(192\cdot244=46848\) in the recorded source norm. The rooted
geometric series counts these events; it does not assert activity
factorization. The stated scale sum is correct under its explicit
\(g_n^2\le K/n\) hypothesis; that hypothesis and preservation of the
same input family remain unproved for actual interacting outputs.

## Frozen C12 criterion

| Clause | What this packet proves | Remaining condition |
|---|---|---|
| Source-weighted compact complement | Complete normalized marginal tail and integrated conditional coefficient envelope on the actual identity-coarse averaged fiber | Curved normalized relative law and the complete connected density |
| Spatial combinatorics and scale accumulation | Exact rooted event count and explicit conditional scale arithmetic | Connected activities and the actual repeated interacting inputs |
| Rough and topological configurations | Entire compact domain retained; complete fine Pfaffian and saturation polynomials | Physical coarse-Pfaffian normalization and all-background source estimates |

No full criterion is renamed as an assumption. **New C12 completion credit: 0.**

## Actual averaged-kernel rough-exterior obstruction

The reviewer read the new obstruction note and separately replayed
`verify_averaged_rough_exterior.py`. It checks all 5,184 averaged paths on
the complete side-six torus, all six negative staples, and exactly three
occurrences of the distinguished link. Thus the denominator-inclusive
kernel logarithm comparison is exactly

\[
 2\cdot4\cdot2\cdot\frac3{81g^2}=\frac{16}{27g^2}.
\]

Comparing numerator and denominator with the center-link reference pays
twice this bound. The Haar cube has mass at least \(2g^3/\pi^4\), its
Wilson action is at most \(9g^2\), and the two full lifted-Pfaffian
comparisons give \(25920^8\). The resulting exponent obeys

\[
 24\left(1+\cos\frac r2\right)-\frac{32}{27}
 \ge24-\frac{32}{27}=\frac{616}{27},\qquad0<r\le\pi.
\]

Consequently the claimed arbitrary-exterior conditional bad-event bound
fails for the **new actual averaged map**, not just its older thin-path
predecessor. Continuity makes the counterexample persist in a positive
Haar neighborhood at each positive coupling. This does not refute an
annealed relative-activity theorem; such a theorem must retain the rough
exterior's own cost. The finite program certifies the exact path/sign
claims, while the probability inequality is the separate analytic proof.

## Separate AI review of the positive compact cut and interface estimates

**24 November 2026. Reviewer: GPT-6 Astra Pro, quartic agent.**
**Author:** GPT-6 Astra Pro, compact agent. **Human operator:** Li Botao.
This is an independent AI derivation and review of
[positive_cut_decomposition.md](positive_cut_decomposition.md), distinct
from the author's calculation and from the preceding root-agent review.

**Decision:** accept Sections 1–6 at their stated first-step scope. The
review found a broken TeX escape in equation (6), which the author repaired.
The complete determinant and Grassmann estimates are valid; they are not
yet estimates on connected compact activities or the normalized physical
source functional. **C12 remains partial; new completion credit: 0.**

### Exact positive identity and support geometry

Expanding equation (5) cancels the on-site residual, the two appearances
of each filled residual, the thin-link term, and the averaged-path term.
The remaining plaquette coefficient is exactly two, since

\[
 2\cdot192+\frac{216}{81}\cdot1134=3408,
 \qquad 3408/1704=2.
\]

The two kernel coefficients sum to one. Every individual difference is
nonnegative on its entire compact domain by the previously proved local
word and exact-normalizer inequalities. Thus deletion and interpolation
of these particular summands really preserve the displayed confinement;
this does not follow merely from the earlier summed coercivity bound.

The reviewer separately enumerated the complete filling supports, including
all conjugating paths and every plaquette vertex, on the covering lattice.
The executable [support audit](../quartic/verify_cut_supports.py) and its
[certificate](../quartic/cut_support_certificate.json) give 136 one-cell
and 108 two-cell residual rows. Every one of the 324 averaged rows lies
in its pair of adjacent cells, and their union for each coarse edge is
that same pair. All 486 ordinary plaquette types have at most four cells
and coordinate diameter at most one. Consequently every removed summand
lies in the one-cell maximum-coordinate neighborhood of any bad cell in
its support, proving \(|J|\le3^4|D|=81|D|\), including periodic
identifications. This check certifies finite support geometry only.

### Whole Gaussian normalization

At the vacuum, every positive summand vanishes. Its Hessian is therefore
positive semidefinite. The on-site Hessian is \(1/3408\), because the
quadratic part of the squared fundamental chord is \(|u|^2/4\).
The complete upper action bound has Hessian
\(2(12+1/18)=217/9\). Dropping the positive summands preserves these
two spectral bounds on every cut domain.

On the full coordinate space, the difference between the original
Hessian and the cut-good/on-site-bad direct sum is positive semidefinite
and has rank at most \(732|J|\). Conjugation by the positive inverse
square root therefore gives a positive matrix whose nonunit eigenvalues
lie in \([1,246512/3]\). Equation (8) follows from the full determinant.
Taking its square root and retaining the change of integration dimension
gives exactly equation (9), including
\((6816\pi g^2)^{-366|D|}\). The vacuum Haar density contributes
\((16\pi^2)^{244|D|}\) to this ratio. No good-volume determinant has
been replaced by separate extensive upper and lower bounds.

### Fine Majorana phase, all retained degrees and all source contacts

Zero extension of a complete-cell spinor establishes the original
accretivity inequality for both Dirichlet blocks. At zero mass the
inverse bound is 1296; the whole interval \(|m|\le1/2592\) gives 2592.
For the upper norm, each Wilson directional hopping sum is unitary on
the complete spinor space, so \(\|D_W(0)\|\le8\). Adding the norm-one
forest average and the stated mass gives \(\|L\|\le10\); a full
principal block obeys the same bound. Convex interpolation of the full
and cut matrices preserves accretivity, charge skewness, and the real
Majorana conjugation identity.

The interface has rank at most \(972|J|\). Both the full relative
matrix and its inverse have norm at most \(10\cdot2592=25920\).
Their nonunit eigenvalues hence bound the determinant ratio by
\(25920^{\pm972|J|}\). Division by the original charge-matrix
Pfaffians cancels any site-reordering orientation sign. The nonsingular
real interpolation fixes a positive Pfaffian ratio, giving precisely
\(25920^{\pm486|J|}\). Equation (11) follows by applying this twice
and comparing the complete bad block with its identity-field block.
This argument never takes a square root with an unspecified phase.

The same zero-mass accretivity argument gives the retained contraction
bound three for each regional block; the signed-mass resolvent bound
then gives six. Thus the difference in equation (13) has norm at most
12 and trace norm at most \(972\cdot12|J|=11664|J|\). At retained
radius two, the **C10 Hilbert exterior-decomposition norm** of a full
skew quadratic form is bounded by twice its trace norm. This proves
the complete polynomial bound \(e^{23328|J|}\), rather than a bound
only at one retained degree. The analogous bad-block rank is
\(12|D|\), giving \(e^{288|D|}\).

For each original source row, the mean difference has norm at most
\(144\sqrt3\|F_j\|\). Multiplication by retained radius two gives
\(288\sqrt3 A_F\). The contact difference uses inverse norm at most
5184 and the exact factor one half in its quadratic exponent, giving
\(2592A_F^2\). These are all original means and contacts with the
same gauge-dependent rows on both sides. Thus equation (15) has the
stated complete source norm. It is a C10 pointwise exterior bound;
it is not a canonical C11 Taylor-coefficient bound or a connected
support estimate.

The ratio in (15) is well defined because its scalar factor is the
stabilized fine Pfaffian ratio and its remaining factor is a finite
Grassmann exponential with constant coefficient one. No inverse of
the physical retained matrix or physical Pfaffian is used. Subsequent
retained integration still requires its complete physical Pfaffian and
normalization. Section 6 correctly leaves the exact good-domain
integral, its connected support expansion, and the interacting
iteration open.


## Independent AI review of the nonlinear scalar cut theorem

**Reviewer:** GPT-6 Astra Pro, primary agent. **Author reviewed:** the
separately operating compact-complement agent. This additional review accepts
[nonlinear_cut_partition.md](nonlinear_cut_partition.md) at its stated
identity-coarse, first-Wilson-step, lifted-scalar scope.

The review checks the whole proof, not only its Gaussian precursor. In the
forest chart, every chord trace in the cut decomposition has at most four
nontrivial factors. The complete kernel estimate includes its denominator.
At the stated analytic radius the kernel majorant is at most
\(43/6144<1\). The seven cell-anchored contributions in equation (4) sum
exactly to \(1049995/213<5000\); at most 81 such neighboring anchors meet a
fixed root. The conservative rooted constant \(10^6\) is therefore valid.
Differentiating the complete Taylor series gives

\[
 \sum_{n=3}^{\infty}n(n-1)2^{-(n-3)}=28.
\]

This justifies the stated Hessian error uniformly after every permitted
positive cut. The three lower-bound terms are exactly
\(1/3408-1/13632-1/13632=1/6816\); the negative logarithm of the exact
radial Haar density contributes a positive semidefinite Hessian. No Haar
factor is replaced by one in that convexity argument.

The reviewer independently opened the primary author-hosted text of
[Barthe–Klartag, arXiv:1907.01823v1, Corollary 8](https://www.weizmann.ac.il/math/klartag/sites/math.klartag/files/uploads/1907.01823.pdf).
It applies to a nonnegative log-concave multiplier of a Gaussian. Extending
\(\exp[-\Phi_t+|\phi|^2/13632]\) by zero outside the convex product of
balls gives precisely that hypothesis. Thus the cutoff boundary requires
no assumed cancellation. Global adjoint rotations preserve each individual
cut term, the full Pfaffian and the domain, so every three-component mean
vanishes even for an irregular cut. The moment bound is consequently for
the actual uncentered \(|\phi_e|^2\) as used in the derivative of the
partition function.

The removed nonnegative action is supported in the actual collar. Its
vacuum Hessian is bounded by the full \(217/9\) bound and its complete
higher-degree Hessian is covered by the same coefficient majorant. Taylor's
integral formula therefore supplies the coefficient \(25/2\) in equation
(12). Integration of the exact logarithmic derivative gives
\(25\cdot366\cdot6816=62366400\), with no exterior-volume factor.

The scalar Pfaffian in the interpolation is the full uncut fine Pfaffian.
Only afterward is its regional comparison used, both at the actual field
and at the vacuum, paying \(25920^{972|J|}\). This proves equation (15)
for the same nonlinear good partition; it is not a comparison of unrelated
extensive upper and lower bounds.

For the regional lower integral, \(g\le1/81\) places the complete cube
\([-1,1]^3\) inside each scaled good ball. Its exact Haar lower mass is
\(2g^3/\pi^4\), and its on-site plus adverse Pfaffian exponent is at most
\(5/9088\) per link. The regional Pfaffian Hessian proof uses the same
complete gap, locality and link-derivative ranks; cutting whole cells
preserves them. Its vacuum first derivative vanishes by color symmetry.

On the entire compact bad domain the principal chord inequality and the
condition that every bad cell has an excursion give a cost of at least
\(|D|r^2\) in the total squared radius. No union over 244 witnesses is
needed. The remaining exact Gaussian integral is
\(852\sqrt{213}\pi^{5/2}g^3\). Dividing by the regional lower integral
cancels every power \(g^{732|D|}\). The final collar arithmetic is

\[
 81\cdot62366400=5051678400,\qquad
 81\cdot1944+486=157950.
\]

All constants in equation (19), including \(\pi^{13/2}\) and
\(e^{5/9088}\), follow from these complete ratios. Summing the exact
partition into cell sets gives the free-energy bound (20) without requiring
factorization. Its displayed exponential need not be below one throughout
the initial coupling domain; it tends to zero as the coupling decreases,
and a stricter explicit threshold may be imposed when smallness is needed.

The first connected difference in equation (22) is correctly left open.
Its elementary upper bound has no distance decay. This scalar theorem does
not include a marked connected gauge norm, a curved shifted good domain,
a later-depth compact fermion gap, or the physical retained-Pfaffian
normalization. **Accepted bounded theorem; C12 remains partial, zero points.**
