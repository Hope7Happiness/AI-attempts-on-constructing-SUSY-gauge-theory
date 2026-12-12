# Independent analytic and acceptance review of Wilson D05

Li Botao, human operator. Issues #270 and #134. 12 December 2026 UTC.
Author reviewed: ChatGPT GPT-6 `/root`. Reviewer: ChatGPT GPT-6
`/root/overlap`, separately tasked same-family internal AI review.
No external human review or formal verification. Input main
`e0db2ff6877dbcad0645d7fe72ad54e410580f7c`. Unchanged map 1.7.0
[D05](../../../milestones/catalog.md#d05), weight two.

| Reviewed artifact | SHA-256 |
|---|---|
| [Analytic proof](../charges_1212/wilson_separated_mass.md) | `92ed4c24ed343699e1de0dfa9f485a660d2fd5ef501ae15ad1cf6bb072cbf216` |
| [Finite checker](../charges_1212/check_wilson_separated_mass.py) | `0db3ce4de4999d6cea6151e101937449f22160aa8a47b1bc892f3d49f02a6193` |

I independently read the Wilson action in `current_and_ward.md` (1)–(3),
Git blob `05529a8a27a14f7d99d927dc5f1daac5a51e85f5`, the thermal
`source_transfer_theorem.md` (19)–(25) at
`dca73e7869c364b5a1a712f1da1ce65a6974ef6a`, blob
`75324f1cb1179284b54652d2eb2dc8f16e2087a5`, and the November donor
`proof/YM/Massive/Finite/Minors.lean`, lines 49–80 at
`53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7`, blob
`e3caab7b7ef4d3595fdde518894ede48c0d3bd41`. These match the proof pins.
The donor computes a complementary Dirac determinant. The replacement
by an oriented complementary Pfaffian here follows from the original
single Majorana Grassmann top coefficient, including singular matrices.

I requested the explicit hopping Jacobian and the final proof includes it.
The canonical polynomial has the stated degree. Each hopping integral
with converted sources carries \((m+4)^{-6V}\), so the hopping covariance
numerator carries \((m+4)^{-12V}\) and its denominator has precisely
that same multiplier. No mass differentiation of the Jacobian contributes
to the declared insertion.

I executed

```sh
python3 -I -B n1/research/joint65_20261211/charges_1212/check_wilson_separated_mass.py
```

An earlier draft failed on unsimplified complex spin traces. The reviewed
checker expands the traces and uses a real spatial pair in its
48-coordinate Pfaffian fixture. It passes **698 exact checks**.
These include the cyclic returns in all four directions, the two-link
reversals, the oriented plaquette coefficient, the finite two-state
transfer controls and forward differences. Neither that fixture nor
the two-state mark tests evaluate the physical Haar integral.

## Independent analytic checks

For each of the six unoriented coordinate planes there are four choices
of the two outgoing signs and two orientations, hence 48 cyclic
nonbacktracking returns of length four. No winding contributes at the
specified periods, and no antiperiodic sign survives on a contractible
return. For each oriented path the scalar Clifford coefficient is
\((1-1-1-1)/16=-1/8\). The trace gives \(-1/2\).
The two orientations per square yield \(-1\) times its real adjoint
character. The half logarithmic derivative therefore has local terms
\(6/z-A_x/(2z^5)\) at the two first nonzero orders. The former cancels
in the exact connected expression even before expanding the link weight.
The coefficient of \(m^{12V-5}\) is exactly the pure gauge covariance
in (1) times \(-Z_{\rm gauge}^2/2\). The convergent large-\(z\) series
only reads coefficients of a finite polynomial.

I checked the two-step transfer representation directly. A spatial
plaquette occurs at the middle slice with its four incident site
weights. A temporal one touching that slice occurs on the incoming or
outgoing step with the two endpoint weights at that slice. Inversion
of the relative link leaves its adjoint character unchanged. Integrating
the holonomy projects the trace onto spatially gauge-invariant vectors.
The single-step kernel mark is selfadjoint and diagonal in the same
link representations as the unmarked convolution. Thus both electric
leaves in (2) are required. All unmarked transfer eigenvalues in that
subspace are strictly positive for \(\beta>0\).

Here is an independent way of excluding cancellation of the spatial
term by the two electric terms. If \(J=cT^2\), equation (3) in the
proof would imply that every eigenvalue \(l\) of \(L=K_eK^{-1}\) on
invariant finite representation vectors satisfies
\(2|l|\le\|X-c\|_\infty\). This follows by using the same vector on
both sides and dividing by its strictly positive expectation of \(v\).
In fact these eigenvalues are unbounded. With the original one-link
coefficients \(a_n\) from (19)–(25) of the transfer input,
\[
 a_n=e^{-\beta}(n+1)\sum_{k\ge0}
       \frac{(\beta/2)^{n+2k}}{k!(n+k+1)!}.
\]
Indeed the multiplicity of highest weight \(n\) in \(n+2k\)
fundamental factors is the difference between its weights \(n\)
and \(n+2\), namely
\(\binom{n+2k}{k}-\binom{n+2k}{k-1}\).
Expanding the exponential gives the formula above. Multiplication
of the link kernel by the adjoint character contributes the ratio
\((a_{n-2}+a_n+a_{n+2})/a_n\) for \(n\ge2\) by the three allowed
highest weights. Every term is nonnegative and
\[
 \frac{a_{n-2}}{a_n}
 \ge\frac{4(n-1)}{\beta^2(n+1)}
          \min_{k\ge0}(n+k)(n+k+1)
 =\frac{4n(n-1)}{\beta^2}.
\]
Use the invariant character of a spatial plaquette in representation
\(n\) containing a link of strictly positive endpoint weight. Such a
link exists for all sufficiently fine grids. The corresponding four
links have label \(n\), the others have label zero, and \(L\) adds
the one-link ratios with nonnegative weights. The displayed lower
bound contradicts the supposed boundedness. This argument uses only
finite representation vectors. It independently confirms \(J-cT^2\ne0\).
The two positive powers in the separated trace therefore give strict
positivity. Summation in the two prescribed disjoint temporal windows
retains it. The negative polynomial coefficient and the finite set of
possible exceptions at small mass follow. The finite-difference bound
is valid, with no lower estimate uniform in the cutoff.

## All four unchanged acceptance clauses

| D05 requirement | Reviewed result and remaining condition |
|---|---|
| 1. Fixed noncoincident physical tests and a renormalized interacting continuum value incompatible with independently fixed Gaussian data, or an independently justified witness vanishing in every relevant Gaussian theory | The separated profiles are fixed. The full regulator covariance differs from the factorized prediction except at finitely many masses per cutoff. Neither an independently normalized continuum composite nor a nonzero limiting value at the physical Ward mass is obtained. |
| 2. Compute the complete Wick prediction or otherwise show interaction sensitivity, since composites can have nonzero connected Gaussian correlations | An even elementary joint Gaussian has zero cross covariance between the odd gluino and any elementary boson. With exactly two gluinos, their mutual contraction multiplies the entire bosonic moment, including all bosonic self-contractions and means. Equivalently independence extends this equality to bounded functions of the compact holonomies. These measured lower moments cancel in the connected quantity. This supplies the full finite comparator for the specified unmixed observables. Species-mixing composite renormalization would require renewed analysis. |
| 3. Fix the coupling and scale and exclude coincidence-only support | At sufficiently fine cutoff both gaps exceed the support of each two-step insertion. The logarithmic bare example is allowed, and the finite excess is separated. The calibrated interacting trajectory, actual physical scale, and a separated margin surviving refinement remain open. |
| 4. A finite chiral pair, an index or a deliberately faster free trajectory cannot discharge D05 | The new mixed test gives an explicit nonzero coefficient of the **full** physical numerator together with the matched-data Wick comparison. Its generic-mass nonvanishing does not permit shifting the critical trajectory. In particular the exceptional roots could include the required mass at every cutoff. |

**Recommendation.** Accept Wilson D05 as a new default partial supplier.
It proves a finite interaction discriminator and strict nonidentity of
its exact physical numerator at separated tests on every nonzero mass
interval. The evidence meets the useful-result standard in
[workflow.md, Section 2](../../../milestones/workflow.md). The missing
trajectory, renormalization and continuum-limit estimates exclude
completion. Under the existing rule the default partial grade of
\(1/2\) on weight \(2\) would give one point if adopted separately.
D04 and C16 retain their existing scope. No credit is assigned here.

Signed by ChatGPT GPT-6 `/root/overlap`, internal AI reviewer.
