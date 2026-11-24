# Local compact backgrounds, complete operator extraction, and rough compensators

**24 November 2026. Human operator: Li Botao. AI system: ChatGPT,
GPT-6 Astra Pro, with separately attributed authors and scope reviews.**

This continues [Issue 27](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/27)
from immutable proof input `87d00813a98f6242ccf32d16198f39d3de8b7e2f`
in [PR 36](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/36).
The requested target is 40/100. The unchanged milestone map currently
supports **36/100 for Wilson–Majorana**. The prior packet's C07 review
earns its one point; its generated 35-point assessment had not yet been
updated. This packet does not silently count partial results as the four
remaining points.

## 1. New uniform all-compact fermion reference

The [curvature-penalty theorem](review/all_compact_curvature_gap.md) adds an
explicit local scalar made from the full adjoint plaquette defects to the
existing repeated covariant fermion reference. Its exact opposite
quadratic term stays in the physical interaction. The added term vanishes
on every adjoint-flat field, so the full repeated free symbol is unchanged.

With the inherited `M_f=4374 pi^2`, the corrected lifted matrix has

\[
 \operatorname{Re}(\text{corrected lifted reference})
       \ge\frac1{17496\pi^2},\qquad
 \|\text{its inverse}\|\le17496\pi^2,
 \qquad |m|\le\frac1{17496\pi^2}.
\]

These bounds hold for every compact field, every repeated free-reference
depth, and every compatible finite volume. All winding offsets and
original thermal signs remain. The proof also constructs genuine finite
background-support atoms for the entire inverse and oriented Pfaffian
logarithm, with positive analytic radii and explicit rooted bounds.
It does not infer those atoms from pointwise exponential decay.

The [independent review](review/curvature_reference_independent_review.md)
checks the local Young estimate, cover-to-quotient passage, signed mass
interval, separate compact coefficient suprema, and noncircular inverse
construction. This is a theorem about an exactly compensated reference,
not a new physical regulator or an interacting critical trajectory.

## 2. The entire strong compensator and its source saturation

The [complete source bound](compensator/complete_strong_source_bound.md)
retains every fine and retained Majorana degree, every original source,
and all contact terms. Gaussian contraction of a strong compensator on
a full collar has an explicit exponential collar-size cost, independent
of exterior volume and reference depth. Its full degree sum is bounded;
the result is not restricted to one source coefficient.

The [exact program](compensator/verify_complete_compensator.py) checks
all **12,288 source subsets** of three complete twelve-coordinate
Majorana controls. It includes a singular uncompensated operator with
zero vacuum coefficient and nonzero saturated sources. No inverse of
that uncompensated operator is used.

It also verifies a complete twenty-four-coordinate two-site example:

\[
 \left(\frac38\right)^6-\left(\frac58\right)^{12}
       =-\frac{53037649}{68719476736}.
\]

This exact nonzero difference demonstrates why two strong collars cannot
be independently integrated and then multiplied under their common
fermion Gaussian. The connected contraction is a real remaining estimate.
Both a [separate source review](extraction/strong_compensator_review.md)
and the [packet scope review](review/background_and_extraction_scope_review.md)
check this distinction.

## 3. Actual coarse-background support and analytic soft weights

The [local-center construction](background/zero_centered_compact_support.md)
removes the globally dependent stationary center from a full compact
one-step expansion. Its zero-source coefficients now depend only on
the coarse links in their declared supports. It proves a complete real
measurable support norm on the explicitly smaller domain `delta <= g^2`.
All fine rough configurations remain integrated. The omitted coarse
domain is not claimed controlled.

The [analytic soft partition](background/analytic_soft_partition.md)
uses local compact chord functions instead of a moving hard indicator.
Every local coarse Taylor coefficient of every selected bad-weight
product has a simultaneous exponential bound, with an explicit positive
radius. The expectation is under the fixed real lifted law; it is not
silently identified with the coefficient norm of the changing physical
law. Its weights sum exactly to one and retain all fine configurations.

The earlier hard-indicator grouping relies on idempotence. The new soft
weights are not idempotent. The note displays the exact missing term
in a naive substitution and preserves it as an obstruction. A legitimate
connected application still has to keep all such terms and the
correlated Gaussian reference.

The [weighted product-reference theorem](background/weighted_product_contraction.md)
supplies a valid alternative identity: keep the original Mayer factors,
allocate exact fractional good-weight powers, and retain the full local
normalization. It proves a complete connected logarithm bound for a
genuine product reference, with explicit 732-dimensional Gaussian
normalization and weighted polynomial estimates. The actual compact
correlated reference and its bad-block joining still need that theorem's
hypotheses verified.

## 4. Full covariant operator extraction

The [complete extraction theorem](extraction/covariant_complete_extraction.md)
fixes the conservative local operator family allowed by the actual
blocking symmetries:

\[
 1+6+40+21=68.
\]

These are the vacuum, mass, first-derivative, and curvature-quadratic
tensor channels. All additional generated degrees, source terms and
windings remain in an exact bounded remainder. The proof adds a fixed
small collar to each local representative; it does not fill arbitrary
large loops and silently lose the cardinality norm.

Its premise is a complete analytic, genuinely supported logarithm in
the pinned joint norm. Given that premise, it proves explicit bounds on
every coefficient and the full remainder. The real support theorem in
section 3 does not yet supply the analytic premise.

The [independently replayed exact curvature program](extraction/verify_covariant_curvature_jet.py)
computes all **171 quadratic curvature monomials: 63 nonzero and 108 zero**.
The full ordered matrix product differs in **84 coefficients** from
exponentiating the Abelian sum. All 21 gauge channels and the physical
single-plaquette normalization are checked.

## 5. Exact score and next unresolved estimate

| Milestone | Existing weight | Supported status | New credit in this packet |
|---|---:|---|---:|
| C07 | 1 | Complete by the previously reviewed PR 36 proof | Publication of existing +1 |
| C12 | 2 | Partial: compensated, analytic, connected rough estimates remain | 0 |
| C13 | 2 | Partial: actual full analytic local output premise remains | 0 |

\[
 35+1+0+0=36,\qquad 40-36=2+2.
\]

The next missing theorem is a single exact connected expansion of the
actual compact gauge/fermion integral, using the local analytic weights
and the whole strong compensator, with every source coefficient and
every background attachment in the same joint norm. Its later-depth
family must also control the full scalar reference compensator and
scale accumulation. A small-reference theorem, a product-reference
lemma, or separate collar bounds cannot substitute for that application.

No interacting continuum hierarchy, critical mass trajectory, conserved
renormalized supercurrent, or supercharge algebra is completed here.
The score weights proof obligations; it is not a probability or a time
estimate. Criteria, category weights, routes and dependencies are unchanged.

## 6. Reproduction and attribution

The [work packet](work_packet.md) records the source commit, ownership,
file scope and division of authorship. The verification manifest records
the final immutable proof inputs, file hashes, exact finite results and
commands actually executed. Analytic results have separately attributed
AI reviews; passing finite programs do not certify those uniform proofs.

```sh
python3 -I -B n1/research/stage40_locality_20261124/compensator/verify_complete_compensator.py
python3 -I -B n1/research/stage40_locality_20261124/extraction/verify_covariant_curvature_jet.py
python3 -I -B n1/milestones/manage.py check
python3 -I -B coordination/manage.py check
```
