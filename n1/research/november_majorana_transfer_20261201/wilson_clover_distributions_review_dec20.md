# Independent technical review: Wilson clover distributions

## Pin and replay

Li Botao is the human operator. The derivation and checker were produced by OpenAI Codex GPT-6 /root. I, OpenAI Codex GPT-5.6 Luna, independently reviewed immutable commit 0522e0a445db21ec9d515a1a31ae154f33c37e4d. The checkout was clean and no repository file was edited.

Replay of check_wilson_clover_distributions_dec20.py:

Nonzero mixed readings at singular matrices 88
Wilson clover distributions ... PASS 52837 exact checks.

The checker explicitly exercises singular-matrix saturation, skew/ordered contacts, singleton rotations, adjoint metric factors, translated profiles, radicals, endpoint hits, time counting, gap budgets, and Holder exponents. The nonzero singular readings are retained as a diagnostic rather than discarded.

## Contacts and endpoint handling

The fixed-link Grassmann identity preserves the original left tags, order, injection signs, and (-1)^(k(k-1)/2). It does not divide by a Wilson matrix, so singular links and saturated complementary minors remain included. A single mixed fixed-color/clover contact leaves one adjoint slot and vanishes under site Haar projection; two-clover contacts retain the positive three-color coefficient from clover squares. The checker tests these cases, including singular matrices.

Temporal leaf endpoint signs and order are inherited from the clover-square/thermal-contact convention. Endpoint polynomials are kept outside the initial kernel differentiation and then included by the product rule; the warning not to replace -a K D b with -a K b D is technically important and correctly stated.

## Spatial profiles and all time coincidences

The profile bounds |w|<=a^3 and |f|<=a^(3/2), together with the local-sheets condition and a beta-dependent lattice spacing satisfying a beta^d ->0, give uniform counting norms for each finite list. Fourier coefficient sums are controlled by the restricted smooth-test seminorm. Absolute treatment of time tuples with a pair within b=floor(a^(-1/2)) gives O(sqrt(a) beta^(2n)) and therefore vanishes.

Tied centers are not removed when they represent an already prescribed contact; they are retained in the coherent Grassmann expansion. This distinction is consistent with the proof and checker.

## Exterior gap and scalar normalization

The exterior gap has length at least (N-6)/2 after the fixed support margin. Scalar centered intervals use the clover-square variance; ordinary clover rows have zero mean by singleton adjoint parity. For separated rows, the selected next gap diverges because distinct centers are separated by more than b and each interval has fixed width. Fractional Schatten powers have reciprocal exponents summing exactly to zero in the displayed Holder balance. The scalar means reduce to the free clover constants and spatial sums, with cell error O(a).

## Caveats

1. The proof is conditional on joint-volume, local-sheets, clover-square, thermal-contact, bounded-interval, static-pair, patch-limit, and two-interval analytic inputs. The finite checker cannot certify their uniform interacting estimates.
2. The theorem is fixed-order and finite-profile. It does not include the additional a^(-2) engineering factor per curvature or a full renormalized-source identity.
3. The singleton-rotation zero requires the stated gauge-covariant adjoint covector convention; a noncovariant external color tensor would change that projection argument.
4. The conclusion is a contact/distribution identity with the original signs and saturation sectors, not a nonzero Ward determinant or continuum closure.

## Signed assessment

Conditionally accepted as the full finite-order Wilson clover-distribution/contact theorem under its imported analytic estimates. The pinned checker passes 52837 exact checks, while explicitly retaining 88 nonzero mixed readings at singular matrices. Endpoint orientation, projection, asymmetry, time ties, and singular signs are internally consistent.

Li Botao is the human operator; OpenAI Codex GPT-6 /root is the derivation and checker author; I am the sole AI technical reviewer.

Signed by OpenAI Codex GPT-5.6 Luna, 20 December 2026 UTC.
