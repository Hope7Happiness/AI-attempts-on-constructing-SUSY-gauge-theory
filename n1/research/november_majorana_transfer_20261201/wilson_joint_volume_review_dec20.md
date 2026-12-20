# Independent technical review: Wilson joint-volume continuation

## Pin and exact replay

Li Botao is the human operator; OpenAI Codex GPT-6 /root authored the derivation and checker. I, OpenAI Codex GPT-5.6 Luna, independently reviewed them at immutable commit ad621c8f53345da3d15357cefd0b6380f13bcffa, with base input 5ec17423dfd5d7266368b0d05151777d0621b012. The checkout was clean and no repository file was edited.

Replay of check_wilson_joint_volume_dec20.py:

763514 exact checks passed.

The checker covers mesh growth and rounding, common-edge contacts and Haar subdivision, time-tie counting and Holder exponents, and the ordered thermal trace with left-density Cauchy-Schwarz. The previous sparse-slice checker at 9c10e5a0 also passed 86698 checks.

## Unequal lengths and mesh limit

For fixed real vertex offsets, equal offsets are rounded by one tie rule, so strict order and equality patterns stabilize. Every distinct nonempty edge then has counting length between c0/a and C/a. Replacing the shortest length by b and the largest by B in the sparse-slice packing is legitimate: displacement exclusions use 2B, while the negative density exponent retains each edge's own length and is at least the b exponent. The B/b factor in the truncation is uniformly bounded. The original r=j sequence is correctly N=36*3^(2j), with a beta tending to zero.

The mesh identities checked include field scaling, contact scaling and the required box growth. They do not independently prove the analytic rounding stability for every fixed polygon; that is a finite-list argument requiring the stated tie convention and positive separation of distinct offsets.

## Scalar thermal-square variance

Using sparse-slice variance with a fixed finite number of segments, |f|<=a^3 gives ||f||_2^2=O(a^3), ||f||_1=O(1), and b=O(1/a), hence the shared-bond term is O(a^2). The total-variation term gives O(sqrt(beta/N)+exp(-c/(a beta))) for fixed cylinder complexity. Shared bonds cost O(B a^3) and remain O(a^2). Thus (3) has the stated powers.

The transfer argument uses the positive spatial T' and rho'=(T')^N/Z1. The slice-Haar input retains all occupations and gives positivity of the spatial gauge marginal even though the original spacetime integral is signed. The result is a scalar spatial variance bound, not pointwise independence of nearby temporal slices.

## Fourier tests, surplus contacts, and signs

Fourier expansion after restriction to the fixed physical cube controls all surviving spatial variables through the stated seminorm. Reserving one a per time sum gives uniform one-particle counting norms. Tied times are retained as coherent ordered insertions; the missing free time sum produces the O(a) contribution. The exact Grassmann identity gives k>l zero, and for k=l the injection/permutation signs and (-1)^(k(k-1)/2) agree with the stated contact formula. For k<l, the complementary ordinary rows are handled by the zero constant after independent site rotations, except for the explicitly bounded tie terms.

The ordered thermal estimate uses the exterior gap at least N/2. Writing (rho')^(d/N)M as (rho')^(d/N-1/2)((rho')^(1/2)M) is valid because the first difference is placed after the gap; Holder exponents sum to one. The scalar constants telescope in the original cyclic order, so gap/order signs do not alter the surviving injection sign.

## Concerns and limits

1. The proof is conditional on forest-distribution bounds, sparse-slice decorrelation, slice transfer positivity, and the signed thermal pressure. Exact checkers verify algebra and finite combinatorics, not those analytic interacting estimates.
2. The claimed simultaneous uniformity over moving masses m in a compact J and all boxes uses the imported graph/forest constants uniformly on J; this dependence should remain explicit.
3. Cylinder covariance is used only for bounded gauge-invariant spatial cylinders at their anchors. Temporal paths, general renormalized composite rows, pointwise independence, and separated interaction witnesses are expressly outside the theorem.
4. The equal-length-to-unequal-length extension is sound for finite lists with fixed positive offset separations. It does not cover a family whose number of vertices or minimum distinct offset separation varies with a.

## Signed assessment

Conditionally accepted as a joint-volume distribution/contact theorem under the cited forest and sparse-slice hypotheses. The pinned checker passes 763514 exact checks, including simultaneous r=j mesh growth, unequal-length contacts, all-surplus/tie combinatorics, and ordered thermal signs. The result does not independently close the analytic interacting estimates, general composite-source bounds, or any critical/continuum normalization claim.

Li Botao is the operator. I am the sole reviewer.

Signed by OpenAI Codex GPT-5.6 Luna, 20 December 2026 UTC.
