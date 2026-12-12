# Independent assessment of the overlap boundary and its time evolution

Issue #305, adjoint overlap, 12 December 2026 UTC. Li Botao (李博滔),
human operator. ChatGPT GPT-6 `/root/overlap`, internal AI reviewer of
ChatGPT GPT-6 `/root`, distinct agent in the same family. This is an
analytic review, without a separate numerical test, human refereeing or
formal verification. The unchanged map 1.7.0 and inputs are from
`e0db2ff6877dbcad0645d7fe72ad54e410580f7c`.
Reviewed [boundary proof](../charges_1212/overlap_boundary.md),
SHA-256 `68cda68682e3cb92a5314e2ac683b91a7b491f7f13bfd3a7e0552287b828c672`.

**Decision.** I accept default partial D08 and D09, both weight two,
each eligible for one point on separate assessment. For D08 the new
result is the positive cyclic reflected boundary completion and the
exact contraction semigroup on the larger signed representation. For
D09 it is the bounded operator distributions on those spaces, including
descent through the null space, adjoints, and the domain estimates for
their Euclidean insertions. These results concern the actual joint
four-space limit. The previous D07 reading for spatial words with one
common smearing would by itself give neither conclusion.

## Checks of the argument

I checked the [limiting law](../../overlap_adjoint_20261205/four_space_balanced_equations.md)
and the [original thermal reflection](../../overlap_adjoint_20261205/sources20_temporal_forms.md)
(9)–(17). Reflection of the spatial links does not reverse the spatial
path. The antilinearity on coefficients is already in the first argument
of the inner product. The link plane and cell convention shift a reflected
test by at most two fine steps, harmless by translation continuity in
\(L^1\) **at each fixed smearing**.

The initially distributional \(X\) has a jointly measurable version on
each bounded time interval. For example, average over dyadic time cells.
The resulting finite sums of weak-star evaluations times indicators
are jointly measurable and converge almost everywhere in time for each
history by Lebesgue differentiation. They are uniformly bounded. The
proof's stationarity average then controls the error of *any* of the
allowed kernels by
\[
 \|k_\epsilon\|_1
 \sup_{|t|\le\epsilon}
 \|X(\cdot+t)-X(\cdot)\|_{L^2([0,1]\times\mu)}.
\]
This tends to zero by translation continuity on a slightly larger
interval. Subtract two averages, integrate in the common time origin,
and stationarity gives the fixed-origin Cauchy estimate. The argument
works for both signs of the time shift. It establishes the same trace
for every such family, even for different rates on opposite sides.
The uniform bounds justify telescoping products. The diagonal
approximation uses the countable dictionary after these two limits.
There is no identification of weak-star limits of products with the
products of their limiting fields.

For the bulk, the boundary space is fixed by \(J\), belongs to
\(\mathcal K\) and reduces the selfadjoint compression \(A\). Orthogonal
projection to that space is conditional expectation. Hence the cross
terms of (2) vanish. The second block can have either sign. In (3) the
closure of the range of \(|A|^{1/2}\) removes exactly the kernel. Even
vectors of zero signed square can survive there. In particular replacing
the sign by one in the pairing would be unjustified.

For \(t\ge0\), reflection gives
\(\langle F,A U_t G\rangle=\langle U_t F,A G\rangle\) since forward
translation preserves the positive-time algebra. The cost in §2 at a
spectral value \(\lambda\) has minimum
\(s^2\lambda^2/(1+s^2\lambda^2)\) per unit mass. Using the translated
minimizer as a competitor can only decrease that cost after integration
over the spectrum, because the second norm uses \(U_t^* A\). Its
weighted integral on \(0<s<\infty\) is
\(2|\lambda|[\arctan(s|\lambda|)]_0^\infty/\pi=|\lambda|\), also
zero at \(\lambda=0\). This proves contractivity for the majorizing
norm, including well-defined descent. It does not establish
selfadjointness of the time evolution for that norm.

For (4), multiplication and its conjugate both leave \(\mathcal K\)
invariant. Their commutation with \(P\) and \(J\) therefore gives the
asserted spectral commutations. The operator bound is uniform and
dominated convergence on the dense range proves normality. For (5),
putting \(s=r+t\) gives
\[
 U_t B_{T,h}\psi
 =\int_0^T h(r+t)U_{T-r}B U_r U_t\psi\,dr.
\]
The endpoints are unchanged because the support stays strictly in
the interior. The right derivative at zero is
\(B_{T,h'}\psi-B_{T,h}H\psi\), while the left expression differentiates
to \(-H B_{T,h}\psi\) by the definition of the generator. Iteration gives
\[
 H^k B_{T,h}\psi=
 \sum_{j=0}^k(-1)^j\binom{k}{j}B_{T,h^{(j)}}H^{k-j}\psi .
\]
The adjoint uses the two outside signs, reversed time profile and
conjugated multiplier, since the sign commutes with the multiplier.
No invariance of the generator domain under the sign is needed.
For mixed space and time derivatives use spatially smooth multipliers,
as obtained from smooth spatial tests. Arbitrary bounded multipliers
need not preserve spatial smoothness. I requested this scope clarification, and the cited version includes it.

## Unchanged D08 criteria

1. Reconstruction after D10–D11 on one hierarchy. The boundary has a
   positive Hilbert norm, unit cyclic vector and continuous spatial
   translations. The larger representation exactly realizes the
   reflected gauge correlations and has forward contractions. This
   does not give a positive bulk physical Hilbert realization, unitary
   continuous Minkowski action, Lorentz group or forward-cone spectrum.
   A nonvacuum vector is not proved nonzero.
2. D03, D06, D07 and D11 for that hierarchy. The input supplies bounded
   smeared gauge readings, translation invariance, the original
   normalization and balanced equation contacts. Equation (1) proves the
   sign on the boundary. The unequal-time and graded signs, general
   renormalized regularity and continuous rotation covariance remain
   missing. The contacts do not supply ordinary odd states.
3. Continuum scope. The reflected construction takes the joint
   vanishing-spacing and expanding-period limit before shrinking time
   supports. It uses no finite-torus Poincaré claim or B03 substitution.

## Unchanged D09 criteria

1. Closable operator-valued distributions on dense domains. The actual
   spatial Wilson-cylinder fields are bounded, everywhere-defined
   multiplication operators with the stated adjoints and spatial
   test bounds. They also act on the entire auxiliary completion.
   General renormalized generating fields remain open.
2. Locality, energy bounds and domains for charges. Equal-time even
   multiplication commutes. Smooth spatial translates and Euclidean
   time averages have common dense domains and the explicit generator
   bounds above. These are insufficient for graded spacelike locality,
   real-time physical energy estimates and the supercurrent domain.
3. Electric observables. Normality here concerns bounded boundary
   multipliers alone. There is no estimate for unbounded electric
   generators or their normality. No such inference follows from
   compactness of link variables.

No completion, nondefault grade, or transfer to another route is assessed.
