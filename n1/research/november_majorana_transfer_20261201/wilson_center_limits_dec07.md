# Wilson center backgrounds and fundamental transports on the common physical limit

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro, `/root`.
Date: 7 December 2026, Asia/Shanghai. Issue #270, coordinated with #134.
Route: `wilson_majorana`; existing criterion D11. Scientific input:
`4a44491034477a2b1404d98f186662b70334cb5a`.

This proof transfers the compact center-surface mechanism of
[the overlap four-space theorem](../overlap_adjoint_20261205/four_space_center_surfaces.md)
to the complete Wilson gauge–Majorana measure. The Wilson hypotheses are
proved below. The transfer also admits all sixty-four thermal center-flux
labels with nonzero finite-volume normalization; the overlap proof only
used compact exact backgrounds. No overlap Pfaffian, admissibility collar,
axial anomaly formula, or reflection-positivity assertion is imported.

The result is preservation of fundamental SU(2) transport and the exact
center-background source identity in a common vanishing-spacing,
expanding-volume hierarchy of bounded gauge cylinders and balanced
equation contacts. It does not identify a renormalized interacting
massless trajectory or complete D11.

## 1. The actual Wilson measure in the existing background convention

Use the plaquette signs `sigma_p`, bond signs `z_e`, flux labels
`b_{mu nu}`, and massive partition function `Z_m(sigma;g)` of
[center_axial_response.md](../../center_axial_response.md), retaining
only their background definitions. Here the gauge action is the
original Wilson action, with the background inserted in each
fundamental plaquette:

\[
 S_g(U;\sigma)=\beta\sum_p
       \left(1-\frac12\operatorname{Tr}(\sigma_p U_p)\right).
                                                               \tag{1}
\]

The trace is the real fundamental SU(2) trace. The signs obey the cube
condition when a closed center background is required. At `sigma=1`,
(1) is exactly the original Wilson action. The gluino has the original
adjoint Wilson operator `D_W(m;U)`, periodic spatial and antiperiodic
temporal boundary conditions, the original charge form `C`, and its
fixed Berezin orientation. The full source polynomial is obtained by
integrating the original negative Gaussian exponent and every source
before any division. This is an external background for the same
regulator, not replacement of the fundamental gauge group by SO(3).

Section 2 of [the Wilson equation-distribution theorem](wilson_equation_distributions_dec07.md)
proves that the oriented Pfaffian

\[
 \frac{\operatorname{Pf}(CD_W(m;U))}{\operatorname{Pf}(C)}
\]

is positive for `m>0` and nonnegative for `m=0`, on every gauge field.
Its positive-mass proof uses the full Hermitian bound
`Re D_W>=m`, hopping interpolation from the positive onsite matrix,
and Majorana reality. At zero mass, the antiperiodic free operator is
invertible, so its Pfaffian is strictly positive on a Haar-open
neighborhood of the identity links. Each factor in (1) is strictly
positive on the entire compact link space, for every finite `beta` and
every sign assignment. It follows, without taking an absolute value
of a Pfaffian, that

\[
 Z_m(\sigma;g)>0\qquad(m\ge0,\ \beta<\infty) .                    \tag{2}
\]

This includes every closed flux class and the untwisted vacuum. The
six existing binary flux labels give `2^6=64` classes on the four-torus.
An explicit representative for one unit of flux in an oriented
coordinate pair puts negative signs on the plaquettes of that
orientation whose two corresponding coordinates are zero,
independently of the other coordinates. Every cube has an even
number of these negative faces, and every parallel coordinate
two-torus meets the sheet once. Multiplying the six independently
chosen sheet signs realizes all 64 labels.
The argument uses the original full link domain; no admissibility
condition is present in this Wilson route. It proves positivity even
when the compact native/overlap background of the same label has a
zero massless partition function. Their protected-index conclusion
must not be transferred to the Wilson operator.

For completeness, changing the signs on exactly `r` plaquettes changes
the action by a sum of `r` numbers in `[-2 beta,2 beta]`. Integrating
the resulting pointwise inequalities against the same nonnegative
oriented Wilson Pfaffian gives

\[
 e^{-2\beta r}\le
 \frac{Z_m(\sigma;g)}{Z_m(1;g)}
 \le e^{2\beta r}                                                   \tag{3}
\]

when `r` is the number of negative plaquettes of `sigma`. These finite
bounds only justify the comparison stated in (3). They are not a
physical-area or cutoff-independent estimate for a disorder free
energy. Subsequent compactness uses each ensemble's own original
normalization from (2), never the exponentially large comparison (3).

## 2. Full-source center covariance before normalization

Change links by `U'_e=z_e U_e`, with `z_e=+1` or `-1`. Multiplication by
a central element preserves Haar measure and obeys exactly

\[
 U'_p=\left(\prod_{e\in\partial p}z_e\right)U_p,
 \qquad \operatorname{Ad}U'_e=\operatorname{Ad}U_e,
 \qquad D_W(m;U')=D_W(m;U).                                       \tag{4}
\]

Give the transformed ensemble the plaquette sign
`sigma_p product_{e in boundary p} z_e`. Equations (1) and (4) show
that its gauge density at `U'` is the original gauge density at `U`.
The original Majorana exponent, orientation, every kernel stratum,
all undivided source coefficients and all adjoint transport factors
are identical. Therefore the partition functions are exactly equal.
The full source identity holds with arbitrary finite gluino-source
degree, including coefficients nonzero on a zero-Pfaffian field. This
claim is polynomial and does not divide by a background Pfaffian.

A fundamental path `gamma`, open or closed, acquires exactly the sign
`product_{e in gamma} z_e`; an inverse bond has the same central sign.
Consequently every polynomial in fundamental path matrices has the
corresponding exact transformation. Bounded continuous functions of
trace variables transform by precomposition with their finite list of
signs. The fine gluino rows and rows whose link dependence is built
solely from `Ad(U_e)` transports are unchanged. An arbitrary
gauge-dependent source coefficient is retained with its exact
pullback under `U -> zU`; site-adjoint covariance alone does not make
it invariant under center signs. In particular a clover built from
fundamental plaquettes must use the background-dressed combination
`sigma_p U_p` to be unchanged; an undressed clover keeps its actual
plaquette-sign pullback. These statements continue to hold after
division by (2), with no normalization error.

The equation-source subtraction in Section 3 of the companion theorem
uses the complete coefficient `D_W C^{-1}`. It is unchanged by (4).
The mixed equation–ordinary contact is the original `+C^{-1}` in
ordered physical words. Thus the finite identity retains the contact
subtraction, every coincident pairing and all fermionic signs. It
also holds at the temporal seam because the external antiperiodic
spin sign and the adjoint link matrix are unchanged independently.

## 3. A common limit retaining fundamental, not only adjoint, transport

Use exactly the physical sequence in the companion proof:

\[
 a_n=(36\,3^n)^{-1},\qquad L_n=3^n,\qquad
 N_n=36\,3^{2n},\qquad m_n=0,\qquad \beta_{N_n}=4\log N_n .          \tag{5}
\]

Its centered thermal boxes expand to four-space while the physical
spacing decreases to zero. The proof is also uniform for any specified
`m_n` in `[0,1/2592]`. It makes no critical-mass claim about those
choices. The angle is fixed to `theta=0`; no complex theta weight is
treated as a positive probability.

Enlarge the companion proof's countable dictionary by retaining the
actual fundamental SU(2) matrix of every axis-parallel open path with
vertices in `union_s (36*3^s)^{-1} Z^4`. For each fixed path take the
ordered product of its fine links, with no choice of a logarithm and
no quotient by the center. Include concatenations, subdivisions and
reversals in this countable list. Its configuration space is a
countable product of compact SU(2) groups, together with the weak-star
unit balls already used for the translated bounded trace cylinders.
It is compact and metrizable.

Push each positive full Wilson marginal forward to this space. A
common subsequence of the resulting probabilities converges weakly.
Refining the companion subsequence preserves all of its distributions
and its explicit test bounds. The finite identities for composition,
subdivision, reversal, the constant path, unitarity and determinant one
are closed continuous identities of finitely many path matrices. They
hold with probability one at every cutoff and hence in the limit;
countability makes them hold simultaneously. A transformation by
arbitrary site frames at finitely many fixed endpoints can be extended
to a fine-lattice gauge transformation. The exact finite gauge law
therefore passes to the limiting anchored matrices and the joint
traced cylinders. This preserves the fundamental lift data.

An anchored path matrix and a point evaluation of a weak-star cylinder
field are distinct declared observables. No point evaluation of an
L-infinity equivalence class is used to identify them. They are tied
only by their stated joint finite-cutoff law and continuous identities
which genuinely pass to the limit.

The same extraction can be made simultaneously in every thermal flux
class. Fix a cubical representative at each cutoff for each of the
64 flux labels, and include their products with all compact exact
backgrounds in Section 4. The set of labels is countable. Each label
has a probability law by (2), on the same compact observable space.
A diagonal subsequence makes the whole countable family of laws
converge. Each label uses the same bare parameters and physical boxes
in (5). No mixed expectation between two different background
ensembles is defined. Exact center transformations relate their
limiting source laws wherever the corresponding finite signs have
the limits proved below. The limiting laws for different thermal
flux labels may coincide, and their partition-function ratios need
not have a positive finite limit. No distinct infinite-volume phase
or nonzero flux free energy is claimed.

## 4. Compact center surfaces and spacetime contact distributions

Use the compact cubical three-chain `S`, its dual bond-intersection
values `lambda_e`, and `B_p=(d lambda)_p` from the overlap center proof.
Thus `z_e=(-1)^{lambda_e}` and the exact external plaquette background
is `sigma_p=(-1)^{B_p}`. Coefficients are counted modulo two. The chain
vertices lie on the fixed physical grids. Represent the chain at each
fine spacing by subdivision and a common half-cell displacement.
Every fixed compact chain eventually lies away from the expanding
thermal boundary. Its dual boundary gives precisely the plaquette
signs in (4).

For an anchored closed polygon `gamma` disjoint from `boundary S`,
the finite sign is eventually the parity of its transverse crossings
with `S`. This is the mod-two linking sign with `boundary S`. To check
independence of the spanning chain, the difference of two compact
spanning chains is a compact three-cycle in R4, hence bounds a
four-chain. The intersection of a closed polygon with that boundary
vanishes modulo two. A disjoint compact polygon and boundary have
positive separation, so the small dual-grid displacement and fine
subdivision preserve the sign for all sufficiently fine cutoffs.
Tangency to the chain interior is handled by a transverse perturbation
which keeps the polygon away from the boundary.

For translated polygon cylinders, the exceptional set of base points
at which a polygon meets the two-dimensional boundary is a finite
union of differences between a two-face and a line segment. It has
four-dimensional Lebesgue measure zero. Outside this set the cellwise
finite linking signs stabilize. Since their absolute values equal
one, they converge in L1 on every compact set. The same assertion
holds for every finite product of polygon signs. For a continuous
cylinder of several traces, split by the finite sign patterns and
use the corresponding precomposed cylinder functions.

Consequently the exact normalized identity of Section 2 passes to
every smeared joint cylinder reading on the common subsequence.
The error from replacing the finite signs by the limiting signs is
bounded by the L1 error of the test multiplied by the product of the
cylinder suprema. After the equation–ordinary Kronecker contacts are
inserted, the independent gauge base points still carry Lebesgue
measure on each pairing diagonal. The same argument and bound apply
to every balanced coefficient in equations (10)–(12) of the companion
proof. Gauge products prescribed at coincidence are single cylinder
labels before taking the limit, and their full list of loop signs
is used. No product of singular limiting representatives is added.

For exact compact backgrounds the partition equality is exact at
each cutoff, so the limiting identity has coefficient exactly one.
The fundamental polygon factor is exactly its linking sign. Addition
of compact three-chains multiplies the signs and gives composition of
the background operation on the same hierarchy. The gauge-independent
mixed delta contact retains coefficient `+C^{-1}`. In particular, a
polygon crossing the solid's supporting hyperplane once within the
rectangular solid and once outside it intersects the compact chain
exactly once and has linking sign `-1`, while the equation and ordinary
rows built from the original adjoint Wilson operator are unchanged.
This algebraic transformation remains meaningful when that polygon's
expectation happens to be zero.

## 5. Scope under the unchanged D11 criterion

The new result preserves specified global SU(2) information, exact
center-background covariance, the unsquared physical normalization,
the full finite source polynomial, and its controlled physical
contact subfamily through the explicitly common joint limit. Its
normalization proof also covers nonexact finite-torus flux classes;
only their separately normalized laws, not their relative continuum
weights, are compactly controlled. The theorem uses the original
Wilson measure throughout and explicitly fixes `theta=0`.

This is distinct from a fixed-spacing transfer theorem and from the
overlap center theorem: the Wilson positivity and source-sign
hypotheses, absence of an admissibility collar, all-background finite
normalization, and common actual Wilson physical sequence have been
proved separately. The all-source covariance does not assert
continuum convergence for the uncontrolled ordinary surplus sector.

The D05 interaction witness, fixed physical mass/coupling calibration,
full source hierarchy, Spin(4) covariance, all required reconstructed
positivity statements, general theta family and the relative weights
of nonexact flux sectors remain open. They prevent completion of D11.
The proposed assessment is only its default partial grade, conditional
on a separately attributed scope review of this genuine preservation
result. No score or acceptance statement is edited in this proof.

Signed: ChatGPT GPT-6 Astra Pro, `/root`, internal AI derivation.
