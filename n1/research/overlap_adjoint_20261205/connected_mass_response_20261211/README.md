# Complete first-fiber mass-response supplier

Issue [305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305);
route adjoint overlap; original B08.5/C15 criteria. Human operator:
Li Botao (李博滔). Author: ChatGPT GPT-6 Astra Pro, /root/overlap.
Research input: 30547abd7e244914dc7db866fa854e93794b83bb.
Integration continuation: d7953d64058acec31b4937c3bfa89d5de879fc0b.
Date: 11 December 2026, Asia/Shanghai.

## Exact result and remaining boundary

[The proof](uniform_connected_mass_response.md) gives an absolute,
separately marked local-mass sum on the original first hard compact
fiber:

\[
\sum_x\left|
\operatorname{Cov}_{0,\mathrm{fiber}}
\left([3C_c(1-QGQ^\sharp)]_{Xa,Yb},
       \frac12\operatorname{tr}_x[G(1-D)]_{xx}\right)
\right|
\le \frac{a g^2}{8\rho r_g^2}.
\]

Here every symbol and the complete source norm have their original
meanings in the pinned C04, real-jet, and even-coupling suppliers.
In these displayed bounds \(a\) is the dimensionless gas budget.
The physical lattice spacing enters only when the original physical
row factors and Ward-mass conversion are restored.
The norm sums the marked insertion locations before the fixed-root
supremum. The proof uses full guarded finite networks and the same
positive compact rough-precision estimate as the original gas.
All twelve spinor/colour coordinates remain.

The estimate holds for \(\theta(B)\le\theta_0/2\), \(0<g\le g_0\),
fixed real-jet order \(k\ge4\), coarse periods at least nine and the
declared fixed raw-source domain. The choices of the positive radii
are independent of volume. The complete higher-source score responses
obey the same rooted estimate. Equation (17) additionally controls the
full first local mass jet relative to the unchanged stationary
endpoint, including derivatives of \(A_c,M,H\).
This norm assertion uses mass-independent raw rows. If a row or current
depends explicitly on mass, its derivative enters the exact formula;
the corresponding uniform bound also requires a finite rooted norm
for that first mass derivative and its prescribed gauge derivatives.
Gauge-response bounds for the unmarked row alone do not supply this
additional input.

For arbitrary rows, the stationary orbit integral can already contain
higher source terms. Its generally nonzero mass derivative remains in
the endpoint comparison. During review, /root/majorana identified the
need to make this explicit; the author repaired the argument by using
the mixed coupling derivative of the difference at \(g\) and zero.

The original mass-response note's equation (15) also asks for all
positive fibers on an admitted critical trajectory, with physical row
factors. That full supremum is still open. The coarse complement,
original physical vacuum denominator, changing-resolution bounds,
Ward-mass transversality and complete output reentry are not supplied.
**No additional milestone credit is requested.**

## Verification actually run

The [exact checker](check_connected_mass_response.py) and
[receipt](connected_mass_response_checks.json) record **104856 exact
rational assertions**:

- Complete twelve-coordinate fine and retained Majorana matrices with
  four independent original source tags; all **32768** even source
  coefficient slots are included.
- Full normalized Schur/Berezin kernel identities, including the
  exact \(3^{-6}\) scalar factor, and ordered quadratic coefficients.
- A separate **24-coordinate** two-site fixture with both
  \([G,D]\ne0\) and a local mass multiplication operator not commuting
  with \(D\). Its full Pfaffian derivative and independent dual-number
  inversion verify the local score and all \(A_c,M,H\) derivative signs.
- The full score-cumulant coefficients are compared with direct series
  division. A distinct exterior multiplication checks 57 complete
  coefficient identities, including maximal degree.
- The even two-fiber endpoint has a nonzero quadratic \(g^2\)
  logarithmic response, while every stationary connected score
  coefficient vanishes. At finite coupling the score response has
  nonzero coefficients through degree twelve, including mixed
  retained/original-source terms and quartic cumulants.

The fixture is finite rational Gaussian algebra, not a fluctuating
SU(2) compact gauge integral. These checks do not prove the analytic
volume bounds or any continuum limit.

~~~sh
python3 -I -B n1/research/overlap_adjoint_20261205/connected_mass_response_20261211/check_connected_mass_response.py
python3 -I -B n1/research/overlap_adjoint_20261205/connected_mass_response_20261211/check_sources.py --source-root /workspace/scratch/8da3094b663a/connected-mass-inputs
~~~

The second command checks ten immutable source files against their
Git blobs, SHA256 hashes and byte lengths: **30 provenance checks**.
The source-root layout is COMMIT/REPOSITORY_PATH; obtain each exact
file at its pinned revision before replaying in another checkout.
[Manifest](sources.json) · [Provenance receipt](source_checks.json).

## Source pins and exact uses

| Source | Immutable commit | Imported statement |
|---|---|---|
| [Complete local mass response](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/30547abd7e244914dc7db866fa854e93794b83bb/n1/research/overlap_adjoint_20261205/local_mass_full_output_identification.md) | 30547abd7e244914dc7db866fa854e93794b83bb | Equations (14)--(15), including both differentiated Schur and scalar-score terms |
| [Local mass spurion](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/30547abd7e244914dc7db866fa854e93794b83bb/n1/research/overlap_adjoint_20261205/local_mass_spurion_full_sources.md) | 30547abd7e244914dc7db866fa854e93794b83bb | Local mass family; \(1/1248\) tube; lifted inverse bound 312 |
| [First lifted local action](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/30547abd7e244914dc7db866fa854e93794b83bb/n1/research/overlap_adjoint_20261205/first_lift_local_action.md) | 30547abd7e244914dc7db866fa854e93794b83bb | Full first lifted operator and thermal-path locality |
| [C04 source polynomial](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/1d383577891aae0fb515c86c5817da9657528b94/n1/research/openai_november_reproduction_20261201/overlap/C04_FULL_SOURCE_SCHUR_AND_ROOTED_NORM.md) | 1d383577891aae0fb515c86c5817da9657528b94 | Exact full scalar, Schur, mixed and contact blocks and norms |
| [Guarded finite networks](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/1d383577891aae0fb515c86c5817da9657528b94/n1/research/openai_november_reproduction_20261201/overlap/GUARDED_CHUNK_NETWORK_EXPANSION.md) | 1d383577891aae0fb515c86c5817da9657528b94 | Actual finite supports; weighted product, trace and rooted estimates |
| [Full compact gas](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/1d383577891aae0fb515c86c5817da9657528b94/n1/research/openai_november_reproduction_20261201/overlap/EXACT_FIRST_COMPACT_REAL_COEFFICIENT_GAS.md) | 1d383577891aae0fb515c86c5817da9657528b94 | Exact rough/good decomposition and common positive precision |
| [Real coarse jets](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/1d383577891aae0fb515c86c5817da9657528b94/n1/research/openai_november_reproduction_20261201/overlap/REAL_COARSE_JETS_OF_COMPACT_COEFFICIENT_GAS.md) | 1d383577891aae0fb515c86c5817da9657528b94 | Smooth exact guards and stationary/marked-site response trees |
| [Intrinsic hard fiber](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/bd345f8212dc5bd2f684d497edde3888f98a10cb/n1/research/overlap_adjoint_20261205/continuation40/uv/intrinsic_hard_fiber_geometry.md) | bd345f8212dc5bd2f684d497edde3888f98a10cb | Actual coarse domain and stationary geometry |
| [Input stability](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/bd345f8212dc5bd2f684d497edde3888f98a10cb/n1/research/overlap_adjoint_20261205/continuation40/uv/real_compact_input_stability.md) | bd345f8212dc5bd2f684d497edde3888f98a10cb | Exact globally expanded even insertion factors |
| [Even-coupling remainder](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/64911eb18b25fcc04419b0b864dbc9ea8f7acb10/n1/research/overlap_even_remainder_20261210/uniform_even_coupling_remainder.md) | 64911eb18b25fcc04419b0b864dbc9ea8f7acb10 | Full stationary endpoint, shared rough precision and two coupling marks |

## Separate reviews

The distinct internal AI reviewers are ChatGPT GPT-6 Astra Pro
/root/majorana for the [analytic compact-gas supplier](analytic_review.md)
and /root/acceptance_audit for the
[finite algebra and unchanged-criterion scope](finite_algebra_and_scope_review.md).
Internal AI review is not external human refereeing or formal verification.
