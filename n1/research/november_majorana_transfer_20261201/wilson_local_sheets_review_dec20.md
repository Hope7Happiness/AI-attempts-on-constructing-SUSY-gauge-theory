# Independent technical review: Wilson local current sheets

## Pin and replay

Li Botao is the human operator. The derivation and checker were produced by OpenAI Codex GPT-6 /root. I, OpenAI Codex GPT-5.6 Luna, independently reviewed immutable commit 27af1d116a8101dca529ad2ed10e0a09c93fafda. The checkout was clean and no repository file was edited.

Replay of check_wilson_local_sheets_dec20.py:

195617 exact checks passed.

The checker exercises profile partition/support counts, incidence, piece rescaling, diagonal norms, convex interpolation, factorial bounds, contact splitting, cycle pairing, asymmetric gaps, and thermal powers. It does not prove the imported analytic interval, pressure, contact, or all-time comparison estimates.

## Profile condition and convex pressure interpolation

The box condition b^3 sum_P max_P |f_i|^2 <= C0 is the correct replacement for the old pointwise 1/N bound. A profile supported on a cube of side M with amplitude M^(-3/2) satisfies it for b<=M, subject to the unit L2 bound. Splitting into boxes of side between b and 2b gives a finite-incidence coefficient bound and total rescaled weight O(C0/b^3). Local pressure on each rescaled piece costs O(b^3), so the total logarithmic price is uniform. Convexity along the common nonnegative coefficient ray is valid because imaginary parts are unitary on both cuts; truncation can be removed by the imported kinetic tails.

This argument is for finite lists of bounded current readouts, with constants depending on C0, fixed order, paths, and admitted mass interval. It does not automatically cover an order-dependent profile family or an unbounded composite.

## Large-order bounds and contacts

The weighted-row block estimate uses a fixed derivative exponent s=12+D' and the joint kinetic tail independent of profile. The exponential splitting of square roots supplies sqrt(r!) and sqrt(v!) factors, while the contact expansion charges at most 6k pair factors and keeps L^s fixed. The factorial inequality c_t! r_t! s_t! v_t! <= n_t! is exact. Fixed contacts preserve the original fermion order and derivative readouts.

The first current-series bound uses the shorter alternating time-gap sum D_* and the unmarked-run parity placement. The second uses perfect pairings and the shorter cyclic distance. Repeated times and crossings are included by the stated contact expansion. These reductions are internally consistent, but the simultaneous all-order constants depend essentially on the imported weighted-row/contact estimates; the finite checker only tests their combinatorial surrogates.

## Arbitrary-time comparison and free cycles

The profile diagonal operator norm is at most sqrt(C0)b^(-3/2), and its Hilbert-Schmidt norm is at most one. Thus free alternating cycles of length at least four gain powers of b^(-3/2); length-two cycles retain the original Pfaffian sign. The imported bounded-interval edge decay supplies the 1/(1+d) time separation factor. Products of bounded-width groups factor when their mutual time gaps diverge.

The centered transfer function F(v) is nonnegative and log-convex by its positive spectral expansion. The endpoint bounds at fixed gap l and reflected gap N-2s-l, followed by l tending to infinity, give decay when both gaps diverge. The subsequence decomposition into bounded or diverging cyclic gaps and the Holder interpolation are valid at fixed order, provided the all-time comparison estimate applies uniformly to the admitted masses and readouts.

## Precise caveats

1. The local pressure input controls positive H_i and Q_i weights for each profile, but its extension to all derivative/contact blocks relies on the imported weighted-row and contact-series statements; this is not independently derived by the finite checker.
2. The profile box condition controls spatial counting amplitudes, not the renormalized factor a^(-7/2). The proof explicitly leaves the physical-scale current estimate open.
3. The all-time limit uses fixed-order subsequences and then a convergent factorial series. It does not by itself provide uniformity in order for a non-fixed composite family beyond the stated R0 series.
4. The result is an additive free-comparison/contact estimate. It does not certify a nonzero Ward determinant or interacting continuum current.

## Signed assessment

Conditionally accepted as a full fixed-order current-sheet comparison under the imported local-pressure, weighted-row, contact-expansion, and all-time interval estimates. The pinned checker passes 195617 exact checks. Convex interpolation, large-order counting, contact signs, dimensions, and asymmetric time-gap handling are internally consistent; the analytic imported hypotheses remain the decisive unverified inputs.

Li Botao is the human operator; OpenAI Codex GPT-6 /root supplied the derivation and checker. I am the sole technical reviewer.

Signed by OpenAI Codex GPT-5.6 Luna, 20 December 2026 UTC.
