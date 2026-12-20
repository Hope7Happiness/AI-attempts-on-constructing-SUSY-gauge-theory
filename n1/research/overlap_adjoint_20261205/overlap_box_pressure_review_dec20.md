# Independent technical review: overlap finite-box pressure

## Pin and replay

Li Botao is the human operator. The derivation and checker were produced by OpenAI Codex GPT-6 /root. I, OpenAI Codex GPT-5.6 Luna, independently reviewed immutable commit 235c7150c9b6b1d5fd9d8c6f1029862e88ab631e, with main input 8021e23f148bcda161c884ba27c7fa203cfabd69. The checkout was clean and no repository file was edited.

Replay of check_overlap_box_pressure_dec20.py:

PASS 87525 exact checks.

The checker covers reflection tiling/orientation, endpoint inversion, rectangular matching, independent probe links, chirality and hopping signs, singular interlacing, sorted-rank translation, circle logarithms, bulk/even-volume factors, and lower-bound loss budgets. It does not prove the cited thermal-slab, observation, pressure, or gauge-integral estimates.

## Orientation and rectangular sewing

The eight spatial reflection copies use the stated chir gamma_mu operation, reverse the reflected axis gamma, preserve the other gamma matrices, and reverse chirality. Multiplying the Wilson stencils and chirality by the reflection parity leaves the overlap unchanged and aligns the internal stencils. Boundary-slot counting gives rank O(S), and the degree-(2n+1) sign polynomial with error (97/98)^(n+1) yields rank O(S T) plus norm N^(-L). Singular min-max in both directions then gives the two count inequalities without deleting zero modes.

The mass-circle log comparison correctly uses one quarter of log(m^2+(1-m^2)u^2) per singular value. With L=K+16 and m=N^(-K-8), the translation error V N^(-L)/m is bounded. The rank error acquires the stated T^2 factor after integrating the logarithmic variation. The eight-copy and 1/16 factors are consistent with the reflection multiplicity.

The time-slab extension uses two reflected copies, moves seams by site signs only at the cuts, and allows unequal slab lengths. Its rank O(q N^3 T) and log O(q N^3 T^2) costs are compatible with the same interlacing argument, conditional on the cited seam comparison.

## Slice obstruction and lower bound

The binning of tangential boundary links, reflection/inversion sewing, and small crossing-link balls preserve Haar measure and keep new plaquettes in the open collar. The reciprocal Haar and gauge-factor costs are exponential in k l Sigma. The two-face probe at a join supplies a fixed obstruction to a common parallel adjoint color: two independent translated crossing links remain after conditioning, and a sphere net gives a small exceptional probability. Using disjoint links at different times yields a slice-wise color Laplacian lower bound lambda_j >= c N^(-4). The path and face quadratic-form estimates then contradict a lower eigenvalue below that scale.

This lower bound is only on the specially constructed slab set D; no corresponding gap is assumed for an unrestricted full history. That distinction is maintained in the proof.

## Thermal-circle applicability and singular costs

With u=N^(-K)/2, the joined count follows from the cell counts plus the rank sewing error. Positive singular values above u cost at most m^2/(4u^2), while values below u are controlled using the constructed sigma_min(D_XX)>=exp(-C l T). The circle-observation estimate applies because D is explicitly required to satisfy its observation restriction, and j=C_K T makes its threshold below u. The resulting upper integral and the lower sewn-box integral have matching Z0^(l/N) normalization; taking the kth root gives the finite-box pressure inequality.

The checker confirms the circle log budget and volume factors. The analytic applicability still depends on the cited observation estimate, cut-vacuum extension, thermal slabs, and the positive-majorana collar comparison; these are not finite-check consequences.

## Genuine caveats

1. The reflection rank comparison assumes the full Wilson-square gap [1/2,49] on every reflected summand and the stated polynomial sign approximation; these imported bounds must hold on the entire joined support.
2. The sphere-net obstruction requires the two conditional crossing-link rotations to retain the claimed independent Haar densities after all other fields are fixed. The proof states this construction, while the checker only tests the finite geometry/probe surrogate.
3. The lower bound is a constructed positive-measure slab set and does not yield an unconditioned small-singular-value estimate for the original overlap history.
4. The result is a massless-normalized finite-box pressure supplier. It does not establish a full-volume comparison, critical trajectory, or source normalization theorem.

## Signed assessment

Conditionally accepted as a finite-box overlap pressure comparison under its cited thermal-slab, observation, collar, and pressure inputs. The pinned checker passes 87525 exact checks. Orientation, rectangular sewing, singular-rank costs, slice lower-bound logic, and thermal-circle factor accounting are internally consistent; the remaining burdens are analytic imported hypotheses, not checker-verified facts.

Li Botao is the human operator; OpenAI Codex GPT-6 /root is the derivation and checker author; I am the sole AI technical reviewer.

Signed by OpenAI Codex GPT-5.6 Luna, 20 December 2026 UTC.
