# Review and execution of the signed-star continuation

Human operator Renko6626. OpenAI Codex authors and internal AI reviewers, 3 December 2026. This continuation starts at the reviewed branch commit `8653fea1a2375d4932538160622012f54138ded7` for [Issue #299](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/299). The axial, semi-chiral and six-hop proofs in the initial packet retain their [original review](review.md).

| Scope | Independent mathematical checks |
|---|---|
| Original angular sea and growing two-star window | The continuum lane derived the boxed estimate. The distinct review lane checked the open Gaussian determinant, lower clamp, source tails, pure-to-absolute entropy and the tilted all-orientation estimate before restriction to rare faces. It checked original Fock trace, full star including both electric halves, mesh and exponents. It approved the signed and pure results. The November lane separately audited the mass-window hypothesis and all-orientation signed variation bound. |
| Transfer spectrum | The continuum lane derived the anchored Maxwell coefficient. The lead supplied the Laplace-limit proof. The November reviewer independently found the signed coefficients of all six planes, checked the zero momentum and return terms, the compact moment problem and endpoints, and approved the annular asymptotic. |
| Calibrated Wick upper | The lead derived a same-sea two-point prescription. The independent review lane verified coherent rooting, concentration only after path replacement, the measured positive Gaussian covariance and full Wick contraction. Its exclusive-edge argument supplies the uniform lower eigenvalue for the marked face roster. A separate continuum lane formalized the edge multiplicities and time separation. |
| Selected smooth slabs and countermodel | The lead supplied the smooth profile, spatial Fourier argument and periodic replica selector. The continuum and review lanes checked the spatial transfer, both time arcs, exact label probabilities and scope. The continuum reviewer identified the need for a centered spatial sampling grid; the corrected statement uses that grid. |
| Full mixed upper | The lead and lattice lanes derived the weighted thermal Schwarz inequality. The independent review lane checked the positive mass mark, true unequal widths and the physical-gap rate from the absolute comparison at the larger lag, with the equal-time variance used only as an upper bound. |
| Low-spin polarization | The lattice lane derived the operator bound and the restricted large-spin strategy cost. The independent November reviewer checked the fusion cancellation, the conditional single-link estimate, asymptotic coefficient, and all large-spin exponents. |
| Mass intervals | The algebra lane derived the checkerboard factorization, sublevel constant and local dimer. The independent review lane verified the parity, positive-mass variable Jacobian, every constant, the dimer Pfaffian and the local score sign. |

Independent native Astra work also derived a subexponential pure point-star bound from **fixed-lag** Maxwell convergence and a pure smeared bound by positive Fourier weights. The growing-lag absolute error estimate, signed thermal application, measured Wick matrix and limiting spectral density here have the scopes above. The native high-spin polar construction and the pressure-derivative interface concern different pure-transfer estimates.

## Local execution

From this directory, the coordinating author ran the following using the pinned Lean 4.19.0. Each module returned exit 0.

```sh
for module in SlabBounds CheckerboardMass PeriodicGreen ReplicaSelector SpectralConstant StarGram; do
  /tmp/lean-4.19.0-linux/bin/lean -DwarningAsError=true -t 0 -o "/tmp/d05-main-$module.olean" "$module.lean"
done
python3 -I -B verify_mesoscopic.py
python3 -I -B verify_selector.py
python3 -I -B verify_parity_mass.py
python3 -I -B verify.py
```

The modules reported 5, 5, 2, 4, 5 and 7 public axiom audits respectively. Only `propext` and `Quot.sound` occurred. Four spectral constant declarations and the star boundary multiplicity, face/edge counts and time-support declarations used no axioms. The proofs formalize finite algebra, incidence and specified inequalities. The open-box replacement, infinite-dimensional transfer, spectral convergence, smooth source and compact-group estimates are mathematical proofs outside these builds.

The programs checked 2,945 exact cyclic Green identities, 759 transfer identities and log-convexities, five exponent comparisons, 80 periodic selector traces, 400 matching probabilities and 1,316 bounds. The checkerboard replay passed nine rational interpolation cases, 90 direct 24-dimensional Pfaffians, actual site mass derivatives and 27 signed numerators. The initial packet verifier reproduced its prior output, including the coefficient −1/48. The remaining estimate is a cutoff-independent, physically normalized separated mixed or complete Wick-defect lower bound on the independently fixed interacting trajectory satisfying D04/C16.

## Imported signed-source and pressure results

The [19-file independent source-pressure packet](independent_source_pressure/README.md) is reproduced byte-for-byte from [ce9ba36e2b2c1f7fe1e983df19c38c46c33d5dc3](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/ce9ba36e2b2c1f7fe1e983df19c38c46c33d5dc3), Git subtree `30e495890be7d64f630913556a1860684de73fcf`. Its authors' derivations, attributions, commands and pinned Lean 4.19.0 build are in that packet. The pressure projection gives a sixth-moment bound for the signed mass cofactor projected to a spatial cut one third of a period away. The full-history estimator divided by the Pfaffian has infinite variance, separately on each sign, in the specified negative-mass examples.

Native Astra reviewers independently approved the stated scopes at that exact source. The `astra_exact` review checked the analytic projected sixth-moment theorem, replayed 144 moments and 72 endpoints and the thermal control, and compiled the six algebra declarations strictly under Lean 4.36. That version's axiom reports additionally included `Classical.choice`. The distinct counterexample review checked transversality, both signs of the infinite variance, and the local exact zero-response gauge control. The `astra_referee` review checked the pressure stencil and the donor sources; this reviewer had contributed the global pressure lower calculation. The analytic projected-moment proof was not formalized in Lean.

On integration the coordinating author reran all seven `check_*.py` files with `python3 -I -B` from the imported directory. All returned exit 0, with the counts and coefficients in its [verification receipt](independent_source_pressure/verification.md). No imported file was edited. This integration preserves the scientific conclusions and the open D05 gate.

## Mixed reading at a preassigned mass

The continuum lane derived the nonzero microscopic coefficient at $m_0=2^{-24}$; the lead derived the physical-slab extrapolation, the separately self-normalized ratio and the source with a fixed physical collar. The lattice lane derived the angular parametrix bound. These results are additions to the signed-star continuation at `14bdbb44e56b50c8757cd2220304671768781827`.

Three separate Codex AI reviewers, the review, algebra and November lanes, approved the simultaneous microscopic limit on the authored draft with SHA-256 `3cbde6232ed5551326616ec35ef03fc1bd3f4e7fe04326b41c7c97e85092e575`. They checked the aggregate hopping-operator derivatives and their tails, the growing tree patch, concentration and entropy, the uniform pressure transfer, the low-frequency Hessian, the plane and Majorana normalizations, and the explicit sign margin. A correction identifies the raw squared-curvature sum and clarifies that phase averaging concerns the quadratic variation. The independent review lane checked the corrected proof (Git blob `21b5a550e8959fe60dc7a0088b3ed3939b96ffb8` before whitespace cleanup). The compiler lane independently derived the spin trace and sign and checked the lattice-to-continuum free coefficient error. The two-cut physical extrapolation and the separately self-normalized ratio were independently approved by the review and November lanes. The review lane also checked the fixed smooth physical path-length cutoff, for which the error decays exponentially in $N$. The spatial profile must be sampled about its specified origin. The physical source derivative holds the gauge polynomial coefficients fixed.

The distinct review lane checked the [angular parametrix](angular_mass.md), including the two-mass cofactor through possible Pfaffian zeros, against the exact PR #268 source. It approved the bare physical-gap upper estimate on the mass window. These are internal AI mathematical reviews. They do not independently reprove the underlying angular normalization or establish the tuned mass.

The coordinating author ran the following from this directory.

```sh
/tmp/lean-4.19.0-linux/bin/lean -DwarningAsError=true -t 0 -o /tmp/d05-main-ScalarVacuum.olean ScalarVacuum.lean
python3 -I -B verify_microscopic_mass.py
```

Both exited 0. The strict Lean 4.19.0 audit reported five declarations. The complete Clifford trace and rational mass window used no axioms. The other finite identities used only `propext` and `Quot.sound`. The symbolic replay passed 16 Euclidean Clifford entries, three spin/radial identities, two exact radial integrals and the preassigned rational mass margin. The interacting measure estimates and the asymptotic spectral, microscopic and physical-slab theorems remain analytic work outside the Lean declarations.

The independently measured *bare* mixed ratio tends to one at the auxiliary positive mass. Its normalized reflected Gram matrix has rank one, and a gauge representative cancels the mass reading up to a superpolynomial residual at separated supports. Physically matched operators, complete composite subtraction and the independently prescribed D04/C16 trajectory remain open. The work changes no score.

The compiler also checked `MassParametrix.lean` with the same Lean 4.19.0 flags. The general two-sided inverse identity and disjoint-support identity use no axioms; the geometric-filter telescope uses only `propext` and `Quot.sound`. The [angular polynomial](angular_mass_polynomial.md) uses the already established local even-source representation principle and gives a direct comparison for the three covariance entries. Its exponentially small absolute error on the signed angular window does not pay the independent two-point normalization at a tuned mass.

The reviewer approved the final microscopic proof at Git blob `ae367f7f01bc8983a3bb84d71524b271f2f4f5a4`, the fixed-collar and rank-one proof at `45562f9dbb0e5cd4e5c2e39d7f07c077fde473d8` before adding a link to the angular polynomial comparison, and the signed angular mass estimate at `2cdb977ad355eafbb752af24afb1c89f0c7d45e9`. The review lane also verified the elementary geometric filter and its relation to the earlier, shorter-range Chebyshev result. The November lane independently approved the lattice lane's [adaptive-root pressure proof](adaptive_boxes.md) for the specified color-invariant star norm tests. It verified the expected strip multiplicity, the unimodular tree changes, the averaged Taylor error, the lower clamp and the final exponents.

The coordinating author compiled `MixedGram.lean` with the same strict 4.19.0 flags. Its four audited declarations include the denominator-cleared reflected ratio lower bound, its sharp positive Gram example, and the determinant error. Only `propext` and `Quot.sound` occur; the sharp example uses no axioms. Running `python3 -I -B verify_mass_parametrix.py` passed 72 exact nonnormal geometric-filter and range checks. These are finite checks of the mathematical steps named here.

The final coordinating-author replay at `a15ce33da0fe199d09d075e5d3349afd8d473ccd` compiled all 13 top-level Lean files in the packet, each with `-DwarningAsError=true -t 0` under Lean 4.19.0. All 13 exited 0, with 57 public axiom reports. The four pre-existing modules account for 17 of those and the nine added modules for 40. The imported mathlib-based file retains the separate build receipt in its own directory. The generated-index, coordination, milestone and Git whitespace checks all passed.
