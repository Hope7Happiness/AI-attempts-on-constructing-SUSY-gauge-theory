# Independent review of the complete Wilson source compatibility theorem

**Reviewer:** `stage35_compact_covariance`, 24 November 2026. The reviewer
did not author [wilson_source_compatibility.md](../sources/wilson_source_compatibility.md).
The map 1.0.0 B10 acceptance text, weight and dependencies were read unchanged.
This file records the mathematical and scope review; it does not edit the
ledger or award any other milestone.

**Verdict:** the candidate passes B10 as a structural theorem identifying
the complete normalized functional of the selected single Wilson measure.
This verdict is based on its complete source identity and explicit dictionary,
not on correcting the stale native/four-corner gap description. The theorem
does not prove a critical trajectory, quantitative blocking closure, or a
uniform bound on normalized physical source ratios.

## 1. The scope of the identity and the parameter intersection

The theorem quantifies over every finite ordered original-field polynomial
with bounded measurable compact-gauge coefficients, all of its source
subsets, and every finite number of inserted auxiliary kernels. At a fixed
cutoff this contains every presently specified subtraction coefficient,
including coefficients that grow with the cutoff. A uniformly bounded
coefficient is not required for an exact finite identity.

The transfer/positivity representation is restricted to its actual physical
source algebra, with gauge-invariant continuous slice coefficients and the
specified time ordering. It is not extended to an arbitrary colored
insertion. The canonical integral and exact kernel transport are defined
on the larger full polynomial algebra. The distinction is stated before
the theorem and retained in its list of representations.

For the common finite-cutoff interval \(|m|\le1/2592\), one has \(m>-1\),
so

\[
 0<\frac1{2(m+4)}<\frac16.
\]

This places the canonical/hopping conversion strictly inside the previously
proved transfer interval. It also lies in the complete lifted fine-gap
interval. The original Wilson plaquette weight meets the transfer theorem's
positivity hypotheses at every \(g>0\). These checks justify use of a
positive global physical thermal partition function, without a pointwise
claim about its negative-mass background Pfaffian.

## 2. Canonical normalization and the coincident source map

I independently retrieved and read the pinned
[source transfer theorem](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/dca73e7869c364b5a1a712f1da1ce65a6974ef6a/n1/research/stage25_20261124/source_transfer_theorem.md),
including its graded coherent integral, contact example and thermal trace.
The candidate uses the same conventions.

The substitution \(\lambda=\sqrt{2\kappa}\,\chi_{\rm hopping}\) on all
\(12V\) coordinates gives

\[
 d_C\chi_{\rm hopping}=(2\kappa)^{6V}d_C\lambda,
 \qquad Z_{\rm hopping}=(2\kappa)^{6V}Z_m.
\]

The hopping source row acquires \((2\kappa)^{-1/2}\) in canonical variables;
the reverse conversion acquires \(\sqrt{2\kappa}\). Thus the source factors
and partition factor are matched, rather than being canceled prematurely.

The transfer map is the full coherent integral conjugated on both sides
by \(F_\kappa^{-1/2}\). Its ordered monomial formula agrees with the pinned
formula, and every reordering sign precedes its application. In the displayed
one-mode example, the hopping contact is \(-b^{-1}\mathbf1\). The canonical
two-field contact is consequently \(-2\kappa b^{-1}\mathbf1\). The complete
many-mode polynomial continues to use the coherent integral; the one-mode
identity is not treated as a factorization of the gauge theory.

The retained temporal holonomies give precisely the trace on the invariant
physical Hilbert space in both numerator and denominator. The trace is the
ordinary antiperiodic thermal trace. No parity trace is substituted. These
facts identify the physical positivity functional with the same canonically
normalized source functional used below.

## 3. Full decorated-density transport

Both the old deterministic Haar disintegration and the new averaged kernel
insert identities before any original variable is integrated. The latter
has its actual successive reference marginal \(\pi_j\); the theorem does not
replace it by product Haar. The complete initial reference density has the
factor \(2^{6V}\), canceling the normalized reference Gaussian exactly.

For an arbitrary original insertion, transport the *product* of that
insertion and the initial physical density. Integrating all auxiliary
variables returns the original unnormalized source coefficient. With
insertion one it returns exactly \(Z_m\). The quotient by this same positive
global number is therefore the same complete normalized functional at every
depth. No division by a coarse scalar density is used, so the statement
continues through its zeros and retains saturation coefficients.

An arbitrary retained polynomial also has an exact forward-kernel pullback
to this original source class. At fixed depth and cutoff its compact gauge
coefficients are bounded because the kernel denominators have positive
minima. This establishes the advertised interface for the actual retained
source polynomials; it is not limited to a few already favorable observables.

The complete repeated auxiliary contact is
\((1-b^{-1})C^{-1}/2\), with \(b=3^j\). Physical rescaling by \(R^{-3/2}\)
gives the source exponential coefficient
\(-(1-b^{-1})/(4R^3)\). The terminating inverse separates this auxiliary
contact from the physical mean-source coefficient without removing either
from the identity. Every intermediate gauge history stays inside the
normalized integral.

## 4. The lifted-to-physical normalization dictionary is necessary and correct

The positive fine law uses \(\operatorname{Pf}(CL)/\operatorname{Pf}(C)\)
with \(L=D_W+Q^\dagger Q\). Its normalizer is not the physical partition.
After the complete fine Gaussian integration the retained matrix is
\(D'=3-3QL^{-1}Q^\dagger\), and the physical empty coefficient is exactly

\[
 Z_m=3^{-6V_c}\int \pi_1(U_1)dU_1\,Z_{\rm lift}(U_1)
 \mathbb E_{\rm lift}
 \left[\frac{\operatorname{Pf}(CD')}{\operatorname{Pf}(C)}\right].
\]

The power \(3^{-6V_c}\) is the normalized Majorana kernel factor. The full
retained Pfaffian comes from integrating every retained variable. The mixed
source and source-contact terms in the decorated version are exactly those
of Gaussian completion with left source tags. No positive-lifted-law bound
is automatically a normalized physical bound: the displayed retained
expectation remains part of the physical numerator and denominator.

The theorem explicitly declines bounds on its inverse, on
\(Z_{\rm lift}/Z_m\), or on a conditional physical ratio at every coarse
field. Those are analytical obligations outside the identity. Later
non-Gaussian steps use decorated-density transport, retaining every degree,
rather than iterating a quadratic determinant formula.

## 5. Ward words, reflected words, sectors and subtractions

The finite gauge, axial and supersymmetry identities are identities of the
original Wilson integral. Transporting each whole insertion preserves their
normalized sums, including Wilson breaking and contact terms. The axial
breaking insertion remains the complete anticommutator with the Wilson
matrix. No continuum chiral symmetry is inferred.

A reflected product is formed in the original algebra, with its order
reversal and odd signs, before transport. The candidate explicitly rejects
the product of separately transported factors. It likewise keeps derivatives
of the normalized gauge kernel and its denominator in a partial block.
Only their complete auxiliary integral has zero derivative. These statements
are required to preserve contacts and are included in the theorem.

The E03 subtraction was checked against
[positive_mass_contact.md](../../stage35_20261124/currents/positive_mass_contact.md).
Its coefficient is the Wilson expectation of the same complete clover square,
divided by the same \(Z_m\). The E05 bounded high covariance, its terminating
source factor, the full residual and its actual local subtraction were checked
against
[local_high_energy_subtraction.md](../../stage35_20261124/currents/local_high_energy_subtraction.md).
All these gauge-dependent objects are transported together inside the
original decorated density. Their estimates keep their nonnegative-bare-mass
domain. They are not recomputed in the lifted law or in an independently
chosen coarse theory.

The unchanged SU(2) domain and original thermal holonomies retain every
original compact field. Any original measurable sector indicator remains a
spectator in the identity. This statement makes no unjustified integer
topological assignment on arbitrary rough Wilson fields. The fixed oriented
Berezin polynomial preserves its Pfaffian sign changes, zeros and all
saturated source coefficients.

## 6. Clause-by-clause B10 assessment

| Unchanged acceptance clause | Assessment |
|---|---|
| Same complete normalized source functional in scale estimates and positivity/chirality construction, including normalization, counterterms, sectors and contacts | Passed by the parameterwise decorated-density theorem and the explicit canonical, trace, contact, subtraction and lifted-to-physical dictionaries. The exact Wilson Ward law is retained with its breaking terms. |
| Convergence of a difference when a second regulator or the four-corner action is imported | No such regulator is imported. The added normalized kernels are auxiliary integrations of the same measure, with an exact zero difference at every cutoff and source coefficient. |
| Single-measure alternative; unrelated favorable properties do not suffice | Passed at the structural identity level: each listed Wilson representation and already used input is tied to one explicit integral by an exact coefficient identity. No native or corner property is transferred by resemblance. |

The workflow permits a finite-cutoff identity to precede later dependencies
when its own hypotheses are proved. B09 still asks for a common critical
trajectory, C15 for quantitative output-to-input closure, and C18 for uniform
normalized source control. Requiring their conclusions as part of this
structural identity would conflate different acceptance statements. Equally,
the identity cannot be cited as proving those conclusions.

This review supports B10 completion only with the stated Wilson measure and
the already specified observable subtractions. A future change of the actual
regulator action or source algebra must undergo a fresh compatibility and
positivity check; the present theorem does not preapprove unknown changes.
