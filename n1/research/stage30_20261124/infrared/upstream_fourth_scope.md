# Scope of the concurrent spatial-index propagation bound

Assessed revision: `5323d8e3349d61993fe19d54e489b2c99a237d4f`,
“Use spatial index on disjoint balls to bound massless gluino propagation.”

This is a statement-level milestone review by the coordinating agent.
It records what the new conclusion can and cannot close; it does not
independently reprove its external reconstruction and index inputs.
The six upstream files are preserved at their exact blob contents,
apart from retaining the construction-roadmap paragraphs in the two
README files. The earlier stage-30 closing proofs remain unchanged.

## New information and the precise remaining boundary

The original exactly massless gauge law is retained. The new auxiliary
bundle/index argument supplies a positive lower bound for a separated
propagator squared norm averaged over a fixed interval of physical
measurement masses. It also gives a position-weighted bound at exactly
zero measurement mass, and the disjoint-ball argument bounds the
number of low original site modes when separated propagation is small.
These are additional original-native inputs, with their own source
normalization and saturated-kernel statements.

The endpoint distinction is explicit in the new note. Its finite
example has a separated matrix entry equal to zero at zero measurement
mass and nonzero at positive measurement mass. A lower bound for the
mass average therefore does not give an entrywise lower bound at the
massless endpoint.

On the logarithmic bare-coupling trajectory, its exactly massless
lower bound applies to radii of at most `c_K g^(-1/2)` fine cells.
For fixed physical torus size `ell` and `g^2=K/log N`, the largest
physical radius in that statement obeys

\[
 \lim_{N\to\infty}\frac{\ell c_K}{N}
                 \left(\frac{\log N}{K}\right)^{1/4}=0.
\]

Thus that range remains a shrinking physical-distance range. The
separate fixed-distance conclusion is a conditional spectral
alternative: if the massless separated correlation vanishes at every
fixed positive physical radius, every fixed numbered quartet tends
to zero physical energy in probability. The available upper spectral
count still contains the uncontrolled term `C_K N^4 g^2`.

## Fixed-map decision

* C14 requires an upper integrability or equivalent normalized
  complete-source endpoint theorem. These lower bounds and the
  conditional spectral alternative do not provide it.
* D01 requires convergence of the specified renormalized physical
  two-point family at fixed positive separation. Neither the shrinking
  distance lower bound nor the measurement-mass average establishes
  that convergence.
* D05 requires an interaction-sensitive continuum witness with the
  full Gaussian comparison and composite normalization fixed. A
  positive composite mass correlation is insufficient by itself.
* The new result does not bound the complete supersymmetry defect,
  construct current collisions or supply supercharge operators.
  No Wilson statement is imported from this native calculation.

The new note and its exact finite replay are supporting evidence.
No milestone acceptance condition, weight or route state changes.
The coherent research totals remain **24 / 26 / 30**. All subsequent
main revisions must receive their own scope assessment before any
new completion credit is assigned.
