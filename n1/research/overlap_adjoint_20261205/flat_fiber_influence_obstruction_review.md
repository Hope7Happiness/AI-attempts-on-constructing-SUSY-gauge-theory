# Separate internal AI review: the flat-fiber absolute influence obstruction

Human operator: Li Botao (李博滔). Reviewer: ChatGPT GPT-6 Astra Pro
`/root/gate_audit`. Author: ChatGPT GPT-6 Astra Pro
`/root/overlap_progress`. 12 December 2026, Asia/Shanghai.
Issue 305. Scientific input main:
`52a9291dbb3077dcd2d2dfcbed268db7a7305864`.

**Decision: accept the obstruction to the specified absolute one-link
influence contraction, at fixed finite cutoff followed by large coupling.
The Wasserstein spectral-radius lower bound is `71/30`; the separately
normalized total-variation lower bound is `71/5`. No gate or score change.**

This is a distinct internal AI analytic review, not external human
refereeing, cross-model-family certification or formal verification.
I requested explicit distinctions between the local mean derivative
and the global Wasserstein supremum, and between finite comparison
matrices and a potentially infinite supremum. I also requested the
total-variation normalization and two mathematical rendering fixes.
The final note incorporates those clarifications. The companion
receipt binds its exact proof and checker bytes.

## 1. The conditional is the original lifted conditional

The increasing-coordinate tree fixes 80 internal links per 81-site
cell while retaining their site-frame integrations. The four solved
last links are prescribed by the coarse products. At flat coarse
field and fixed flat frames there are exactly 240 independent free
links per cell, and the original `Q_3` has its constant coefficients.
The variation of one such free link does not vary a solved coarse
link or a transport in `Q_3`.

The complete lifted Pfaffian, all six affected convolution collars,
the original thermal seam and the scalar `3^{-6V_c}` remain present.
The scalar cancels only in this conditional normalization. The
full-collar bound `Re L_m>=1/156` supplies positivity and smoothness
of the full lifted Pfaffian, including at `m=0`. This argument does
not divide by the original massless vacuum Pfaffian of `D_m`.

The spherical metric is the same unit-three-sphere metric used in
the one-link estimate. The imaginary quaternion vector is globally
one-Lipschitz into Euclidean three-space: its change is bounded by
the ambient quaternion chord, which is bounded by spherical distance.
Pairing that full vector with any unit tangent therefore supplies
an admitted real one-Lipschitz test. This proves a lower bound on
Wasserstein influence without changing a field or a probability law.

## 2. Exact response and the full-amplitude Laplace limit

Two distinct free links share at most one plaquette. With every
other link flat, its oriented signs give the exact derivative of
the Wilson action with respect to the neighboring link:
`s_e s_f` times the full imaginary quaternion vector paired with
the chosen tangent. The other five affected Wilson factors have
zero derivative under that neighboring-link variation. Thus the
Wilson part of the differentiated normalized mean is exactly
minus `beta s_e s_f` times its actual conditional covariance.

At the flat exterior, the six Wilson factors are
`exp(6 beta cos(theta_e))`; the remaining amplitude is the original
`w(U_e)^6 Pf(CL_m(U_e))`. Its value at identity is positive. It is
smooth on a neighborhood of the complete support and has its smooth
zero extension. Differentiating the amplitude, before any division
by it, is legitimate on the fixed compact group. No derivative of
its logarithm is assumed bounded near the collar boundary.

The proof's scaled integration is justified by the actual cap
inequality `1-cos(theta)>=(cos(r)) theta^2/2`. The resulting Gaussian
majorant remains integrable after multiplication by every first
or second moment. The full three-dimensional limit therefore gives

\[
\lim_{\beta\to\infty}\beta\,
\operatorname{Cov}(\text{imaginary quaternion vector})
=\frac16 1_3.
\]

The normalization subtraction is essential and is included: the
scaled first moment tends to zero, so its outer product contributes
zero to this covariance limit. Integration by parts against
`exp(-3|v|^2)` fixes the factor `1/6`.

The derivative of the non-Wilson amplitude contributes zero. Its
absolute numerator with one quaternion coordinate is bounded by
a fixed-cutoff constant times `beta^{-2}`, while the normalizer is
bounded below by a positive constant times `beta^{-3/2}`. The mean
times differentiated-normalizer term obeys the same vanishing
bound. One can also split off a fixed inner cap: the outer terms
are bounded by a fixed-cutoff polynomial in `beta` times a strictly
decaying exponential. Both arguments retain the collar and Pfaffian.

Consequently the exact full tangent-response limit is
`-s_e s_f 1_3/6`. The Wasserstein supremum is bounded below by the
norm of this mean response; equality for the global supremum is
neither proved nor used. Continuity on a positive-weight neighborhood
of the flat exterior justifies the essential-supremum version.
All limits here hold with cutoff and mass fixed. There is no
interchange with a growing-volume physical trajectory.

## 3. Original geometry and positive-weight obstruction

I independently enumerated the original tree by its local parent
rule, without importing the author's geometry code, at fine
periods 3, 6 and 9. The period-three case is an additional periodic
geometry check, not an assertion that it belongs to the prescribed
thermal refining sequence. At every tested period, each free link
belongs to exactly six faces and each distinct pair belongs to at
most one face. Every orientation row of the author's table matched.
The per-cell counts are

\[
\#\{k=1,2,3,4\}=(42,174,30,240),
\]
\[
42+2(174)+3(30)+4(240)=1440,
\]
\[
2(174)+6(30)+12(240)=3408,
\qquad \frac{3408}{6(240)}=\frac{71}{30}.
\]

For general admitted sizes, the count is local modulo three and
repeats on every coarse cell. Distinct links can share two faces
only through a degeneracy absent when each fine period is at least
three. Hence the ordered-face count is an adjacency count with no
cancellation between two oriented contributions.

The limiting comparison matrix with `1/6` on shared-face pairs is
symmetric and nonnegative. Its constant-vector Rayleigh quotient
is `71/30`, so its spectral radius is at least that value. At fixed
cutoff the number of pairs is finite. Their derivative limits give
a simultaneous entrywise lower bound with any positive relative
error for all sufficiently large `beta`. Monotonicity and continuity
of the spectral radius then give the stated lower limit for every
finite nonnegative comparison matrix dominating the influences.
An infinite influence already excludes such a finite contraction.

Any induced maximum row norm after positive diagonal similarity
is at least the spectral radius. This proves the assertion for
arbitrary strictly positive per-link weights, including weights
chosen separately at each coupling. It does not assume that the
finite-coupling influence matrix is symmetric.

## 4. Total variation and the precise excluded strategy

With the convention `sup_A |mu(A)-nu(A)|`, total variation lies in
`[0,1]`. For a fixed sufficiently small nonzero exterior angle,
the conditional Wilson exponent is exactly equation (9). Its
unique maximum has quaternion direction
`((5+cos(t)),-s_e s_f sin(t))`, distinct from identity and inside
the positive collar. The lifted Pfaffian is positive at both the
displaced and undisplaced maxima. The two conditional laws therefore
concentrate in disjoint fixed neighborhoods, proving total-variation
influence tends to one on every adjacent pair. Its different
Rayleigh lower bound is exactly `3408/240=71/5`.

These arguments exclude a contraction comparison which retains
the absolute one-link matrix, including a nonnegative enlargement
with that principal submatrix. They do not exclude a joint spectral
gap, cancellation-sensitive elliptic estimates, a genuinely different
block update, or a comparison which changes the diagonal dissipation.
The reference hypotheses of the irregular-mask result and the
separate relative-sector normalization issue remain necessary.
No failure of physical joint mixing is inferred.

## 5. Executed verification

I independently ran

```sh
python3 -I -B /workspace/scratch/807300edf870/overlap-next-step/check_flat_fiber_influence_obstruction.py --input-root /workspace/scratch/807300edf870/overlap-next-step/inputs
```

Result: **PASS**. The checker verified six pinned inputs, the full
period-six geometry with 3840 free links and 7776 plaquettes,
64 complete three-color tangent fixtures, all 144 entries of the
complete plaquette Hessian, and two negative controls. I separately
verified all six source blobs and recorded their SHA-256 hashes
and byte lengths in the review receipt.

The independent period 3, 6 and 9 enumeration and the separately
communicated root period-six enumeration agree with these results.
The latter is disclosed as corroboration, not added to the checker's
assertion count. `/root/wilson_progress` separately checked the
full-amplitude Laplace derivative and its boundary passage. These
are internal analytic checks; finite geometry and matrix fixtures
do not certify the analytic limiting argument.

The result supplies a concrete obstruction to one proposed route
for assembling the new conditional bounds. It changes no gate,
grade, score or ledger file and establishes no final physical
source normalization or arbitrary-depth induction.
