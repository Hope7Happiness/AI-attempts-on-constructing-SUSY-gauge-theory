# Independent technical review: Wilson clover squares

## Pin and replay

Li Botao is the human operator. The derivation and checker were produced by OpenAI Codex GPT-6 /root. I, OpenAI Codex GPT-5.6 Luna, independently reviewed immutable commit 93146f2e39bff068e9fc9d71d1a92cac819f7648. The checkout was clean and no repository file was edited.

Replay of check_wilson_clover_squares_dec20.py:

Wilson quadratic clover checks ... PASS 85847 exact checks.

The checker covers endpoint orientation and signs, repeated temporal contact correction, direct-sum and adjoint routing, projection and scalar blocks, common clover phases, Fourier symbol, color average, and reflection/axis tests. It does not prove the imported thermal-contact, weighted-row, patch-limit, or two-interval analytic estimates.

## Endpoint orientation and static-adjoint routing

The left/right invariant derivative convention is consistent: a derivative at the final endpoint acts on the right of the transition kernel with the additional minus, while the initial endpoint acts to the right of the center density. The checker exercises both endpoint orientations and the repeated temporal leaf correction. The embedding of one adjoint into two fundamental pairs on an incident bond with a singlet at the other end preserves the required static-sector order under the stated incidence cap.

The direct-sum column over centers retains the adjoint component instead of projecting it to a neutral scalar. Dividing by Q_w^(1/2)L gives the stated uniform row/column bounds; magnetic columns are similarly controlled by H_w^(1/2). The finite direct-sum factor (N^3)^(1/(2N)) is uniformly bounded.

## Mixed leaves and signs

Magnetic-magnetic terms are dominated by H_w; same-side derivative terms by Q_w L^2; opposite-side derivatives use the two-adjoint direct sum with the original signs; mixed derivative-magnetic terms preserve the order d G^dagger F G or its right-end analogue. No derivative is commuted through B or a magnetic leaf. These distinctions are essential and are reflected in the proof and checker.

For a repeated temporal leaf, the second derivative correction and orientation reversal are retained before skew adjunction. The equal-orientation metric sum gives 3 q_0/16, with the two temporal links and actual Haar projection included. The correction costs C tau^3 in the N/3 norm, while unused transfers cost tau. The checker explicitly tests the endpoint/contact correction.

## Centered interval and scalar normalization

The three-slice insertion is centered by u rho^(3/N), and the adjoint interval reverses the word and exchanges crossing arguments. The cited fixed-width patch/two-interval limits are exactly the hypotheses needed to identify the mean with the free value up to o(1). The square estimate follows from the two free cross contractions and the spatial counting square norm.

The free clover symbol has the two oriented curl coefficients and the four-corner factor (1+e^(-ip_mu))(1+e^(-ip_nu))/4. Reflection kills off-diagonal plane covariance, the zero mode has vanishing measure in the limit, and the three adjoint colors give the factor 3. The final integral includes the original 1/g and 1/8 normalization as stated; the checker validates the multiplicity and scalar factors.

## Explicit caveats

1. The proof is conditional on the imported local-sheets/weighted-rows bounds, thermal-contact signs, fixed-width patch limit, and two-interval limit. The exact checker certifies finite algebra and symbols, not the analytic uniformity or Riemann-limit hypotheses.
2. The result controls a scalar insertion and its integrated square. It does not establish the engineering scaling of the renormalized curvature, a nonzero Ward determinant, or an unrestricted composite-current estimate.
3. The weights require ||w||_1 <= C0 and the stated local square-root profile condition. Constants are uniform only for the fixed admitted readouts, incidence cap, and finite clover list.

## Signed assessment

Conditionally accepted as a correctly normalized quadratic Wilson-clover estimate under its imported analytic inputs. The pinned checker passes 85847 exact checks. Endpoint orientation, Haar projection, static-adjoint routing, mixed leaves, signs, projection, and scalar normalization are internally consistent.

Li Botao is the human operator; OpenAI Codex GPT-6 /root supplied the derivation and checker. I am the sole technical reviewer.

Signed by OpenAI Codex GPT-5.6 Luna, 20 December 2026 UTC.
