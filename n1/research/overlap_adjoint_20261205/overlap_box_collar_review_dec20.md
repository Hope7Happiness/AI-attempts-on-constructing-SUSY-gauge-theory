# Independent technical review: overlap box collar

## Pin and replay

Li Botao is the human operator. The derivation and checker were produced by OpenAI Codex GPT-6 /root. I, OpenAI Codex GPT-5.6 Luna, independently reviewed immutable commit 21bdd40211b852e4e25ba8de3687506133465684, with main input 8021e23f148bcda161c884ba27c7fa203cfabd69. The checkout was clean and no repository file was edited.

Replay of check_overlap_box_collar_dec20.py:

PASS 72949 exact checks.

The checker covers nonuniform spatial/time partitions, seam coverage, rank transfer, min-max interlacing, mass-log errors, marked/unmarked prices, saturation, noise/pair budgets, and contact assignments. It does not certify the cited analytic Haar, slab-observation, pressure, or cut-vacuum estimates.

## Local tilted budget and Haar tail

The support variable s_f is positive on the gauge support, and the convolution bound supplies the inverse-s_f suppression needed for the tilted estimate (3). The resulting local six-plane cost is summable over all faces in a cube, including faces extending outside the cube. The Markov/union step from (1) to (2) correctly preserves the p^[r] weighting and adds the logarithmic threshold for at most N^5 cubes.

The backward spatial Haar integration has the correct missing-face count 3lA+(l-1)Sigma. Each upper spatial bond enters one remaining temporal factor, giving the (1+beta)^(-3/2) price. The resulting box upper bound and full-torus fallback use the original massless normalization; no full Z_m/Z_0 comparison is asserted.

## Unequal slab transfer and seams

For a slab and complement with unequal widths, the two off-diagonal Wilson blocks have the same boundary domain after the endpoint frame changes, even though their ranges differ. The mixed-sign comparison is applied through compressed boundary matrices, so no inverse Dirichlet gap is introduced. The two singular lists of b_X in the reflected double give n_DXX(2N^(-K)) <= 2H with H=n_D(1/N), since K>2a+12 places the comparison threshold below 1/N.

The seam is moved to each slab join by the stated site sign, and the time-double uses the original antiperiodic condition. The finite checker verifies the seam, min-max, and rank-translation algebra. The analytic seam comparison remains an imported hypothesis.

## Marked cells and massless normalization

The ternary time decomposition has O(T) slabs with l>=C1T, and the adaptive spatial refinement has O(T) cells, total volume N^3, and sum of boundary areas O(N^2). Equation (8)'s joined singular count includes the H term and the lN^2T sewing rank cost. Enumerating count lists contributes only O(T^2) per slab, as used in (9). Marked cells use the uncounted local box bound; unmarked cells use the count-conditioned bound.

The mass-circle change for singular values below 2N^(-K) is controlled by the observation lower bound on the reflected double; above it the per-slot error is O(N^-16). The factor Z0^(l_X/N) from each unmarked slab and the marked-cell box factors sum to exactly one full Z0 after the time fractions are combined. The final kth-root budget has the stated N^3T^3 and R N^(5/2)T^3 structure.

## Caveats

1. The conclusion is conditional on the original convolution support bound, thermal Haar one-link estimate, cut-vacuum lower bound, mixed-sign slab comparison, observation estimate, and circle bound. The checker does not establish these interacting analytic inputs.
2. The slab singular lower bound is constructed only on the selected observation set D; the proof explicitly does not claim an unrestricted full-history gap.
3. The claim that the collar cost cannot concentrate on a sublinear cube is a first-moment consequence in the stated count regime, not a higher-moment or full terminal normalization theorem.

## Signed assessment

Conditionally accepted as a local six-face collar budget and unequal-slab pressure estimate under its cited analytic inputs. The pinned checker passes 72949 exact checks. Haar-tail accounting, seam/corner coverage, rank/mass-log costs, marked/unmarked partitioning, and massless volume normalization are internally consistent; no genuine finite-algebra contradiction was found.

Li Botao is the human operator; OpenAI Codex GPT-6 /root is the derivation and checker author; I am the sole AI technical reviewer.

Signed by OpenAI Codex GPT-5.6 Luna, 20 December 2026 UTC.
