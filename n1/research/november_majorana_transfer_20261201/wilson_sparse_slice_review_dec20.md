# Independent technical review: Wilson sparse spatial slice

## Pin, scope, and replay

I audited immutable commit 9c10e5a09da5c0e42a15ec4e77438edf765efdc0 in /private/tmp/codex-susy-270.zZnv9xY8/susy, with main input 5ec17423dfd5d7266368b0d05151777d0621b012. The checkout was clean and no repository file was edited.

Replay of check_wilson_sparse_slice_dec20.py produced:

86698 exact checks passed.

Relevant imported checker replays at this pin also passed: graph density 113592 finite assertions; slice Haar 52956 finite assertions; signed pressure 337 exact assertions; slice covariance 41711 exact checks.

## Graph packing and simultaneous constants

The forbidden-offset count for same-axis segments is at most q^2(2b-1); different axes cannot share a bond. Greedy translation therefore gives p at least N^3/(2q^2 b), and h=floor(N/2) selected even time slices give D=ph at least N^4/(6q^2 b) for N sufficiently large. The finite packing checker tests the collision and layer inequalities on small periodic tori.

The graph-density input is stated for arbitrary finite no-repeat segment lists with universal constants and all doubled-spin entries. For b at least A beta, its positive log cost C_J b beta^(-221/220) is absorbed by the negative c_1 b l/beta uniformly for l>=1 at large beta. The remaining doubled-spin series has cubic weights and is summable as exp(-c b/beta). This supports the simultaneous coefficient estimate, conditional on the imported graph-density theorem and its event.

## Slice Haar transfer and positivity

The slice-Haar input supplies a positive spatial marginal rho despite the original signed spacetime integral. Its transfer T'=B^(1/2) K P_G B^(1/2) is positive trace class, retains all occupations, and gives the same polynomial trace formula used here. For |z|<=1/2, M(z) is positive; Jensen yields Q(t)>=exp(D(t E_rho G-t^2)), while Schatten Holder gives |Q(iy)|<=exp(D y^2/2). The interpolation step and Chebyshev bounds are algebraically sound and are exactly exercised by the checker.

A scope condition remains: positivity is for the spatial marginal after the stated transfer construction, not positivity of the original signed fine-history measure. The proof uses no spacetime probability, consistently with the slice-Haar input.

## Coefficient truncation and displacement control

Equation (2) pays the pressure ratio once and retains the original joint integral. With l chosen from the pressure term and the first coefficient exponent, the binomial tail gives exp(-c k b/(4 beta)); increasing A makes the unit-disk tail summable. The resulting l/D bound has the stated q^2 beta/N and q exp(-c b/(4 beta)) terms.

The displacement count in the variance estimate is at most 2q^2 b. Shared-bond pairs are bounded trivially and Cauchy-Schwarz gives the q^2 b ||f||_2^2 term. Nonshared pairs use the 2q-segment total-variation estimate; this is valid because the product of centered tests is a bounded Borel test and no bond is repeated. The covariance bound in (5) follows with the stated ||f||_1^2 term.

## Explicit concerns

1. The theorem is conditional on the graph-density, slice-Haar, signed-pressure, and transfer-positivity inputs. The exact programs test finite algebra and combinatorics; they do not prove the interacting graph-density event or the thermodynamic signed-pressure estimate.

2. The phrase 'constants do not depend on k' is justified only because the graph-density input is asserted simultaneously for all entries. It would not follow from a separate fixed-k estimate; the report should keep that dependence explicit.

3. The endpoint cases b<A beta and l>=D/4 are disposed of by the trivial total-variation bound. This is correct as a bound, but it makes (1) vacuous there; no nontrivial decorrelation is obtained in that regime.

4. Winding segments and shared vertices are allowed, but the no-bond-repeat hypothesis remains essential. The result does not cover repeated bonds or arbitrary closed word lists without a separate reduction.

## Signed verdict

Conditionally accepted as a spatial Wilson cylinder decorrelation and variance lemma under the pinned graph-density and slice-transfer hypotheses. The pinned checker passes 86698 exact checks, and the imported finite checkers pass. The graph packing, transfer positivity, truncation, displacement count, and covariance algebra are consistent. This does not independently establish the analytic density event, signed pressure, a full physical source normalization, or a critical/continuum conclusion.

Li Botao is the human operator; OpenAI Codex GPT-6 /root supplied the derivation and checker. I am the sole AI technical reviewer.

Signed by OpenAI Codex GPT-5.6 Luna, 20 December 2026 UTC.
