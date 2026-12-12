# Independent review of the complete Wilson low-energy defect calculation

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro, `/root/score_audit`, distinct from the proof author `/root/wilson_proof`.
Date: 9 December 2026, Asia/Shanghai.
Research baseline: `ce301a0aa5a4d3428e4f948e7f7bd04e8845f23d`.
Decision: accept the stated deterministic obstruction, physical-test cancellation and undivided Haar identity. Award **zero additional milestone credit**.

## Reviewed bytes and independent replay

| Artifact | Git blob | SHA-256 |
|---|---|---|
| `wilson/low_energy_full_defect.md` | `6914b1d96066895ec6f6d0a004970942f95e1eaf` | `6500781fbb6a87e1c94bb410cffb25eb545acc3c79d8e32599acb5d10f6999d4` |
| `wilson/check_low_energy_full_defect.py` | `694125a513214696fe19f662c910553399a8eab0` | `9ded5e66b12b16162d71b2dd85738e7ddf60c070ae24cc5def053c1ac4d7c626` |

I independently ran, from the repository root,

```text
python3 -I -B n1/research/joint65_20261209/wilson/check_low_energy_full_defect.py
```

The command exited with status zero and reported **403 exact assertions**. It verified five source blobs, every clover leaf and force direction, the entire four-spinor singular and breaking identities, the cyclic primitives, and the undivided negative-exponent derivative through singular twelve-coordinate source fixtures. The generated `low_energy_full_defect_checks.json` is a finite algebra receipt, not an interacting integration certificate.

The five immutable input blobs checked were:

| Input | Git blob |
|---|---|
| `stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` |
| `stage30_20261124/wilson/fine/gap_and_locality.md` | `7c673e29fe984e0714495bbea9691dc089ea9be0` |
| `shaoyang-verified-evidence-20261126/E07/e07-stage30-neutral-two-links.md` | `b4812541427fd9b13127a30d91ac6a3584e8f3ce` |
| `joint60_20261209/wilson/full_defect_compact_block.md` | `1444825970278d6fcaf873fadd5eec94973cf27c` |
| `team_20261124/e07/README.md` | `29a60a774e43822d1496a150a08aeb08b7684d2f` |

## Analytic checks

The family has the original periodic gauge links and antiperiodic temporal Majorana field, the complete compact Wilson action, bare mass zero, and the prescribed coupling \(g_N^2=1/\log N\). It exists for every \(12\mid N\), \(N\ge36\). Its fundamental plaquette angles are \(g_N,-g_N,0,0\), giving maximum plaquette distance \(2\sin(g_N/4)\). Differentiating the full fundamental action, including the sign of the negatively oriented link and the original endpoint transport, gives the force sequence \((2,-4,2,0)\sin(g_N/2)\). The original clover curvature is \((1,0,-1,0)\sin(g_N/2)\); their centered-derivative mismatch is \((-2,3,-2,1)\sin(g_N/2)\).

The source-direction evaluation retains all four spinor positions and evaluates every term of the original polynomial. Spatial covariant differences vanish on the neutral direction; the temporal antiperiodic phase supplies the exact singular value squared \(4\sin^2(\pi/(2N))\). The product and Bianchi remainders vanish for the stated separate reasons. The mass term is zero at bare mass zero. The entire cubic vanishes under the one-odd-mark coefficient evaluation because the mark squares to zero; no cubic coefficient is asserted to vanish in the full theory.

The complete force and Wilson terms have mean-square coefficients \(9/2\) and \(1/2\), with mixed mean zero. Consequently the proof's equation (9), its lower bound \(9/(2\pi^2)\), limit \(9/8\), and both current-relative squared ratios follow for every unit four-spinor. This disproves a uniform coefficient bound that would force this canonical/current-relative defect to vanish from small plaquettes and low Wilson singular energy alone. It does not disprove a physically smeared signed Ward estimate.

For physical smearing, I checked all four cyclic primitive recurrences. The fourth primitives have mean absolute values \(3/16\) and \(1/8\). Four exact summations by parts, with the original \(a^{3/2}\) field and \(a^{-1/2}\) current-test dilations, yield the stated bound

\[
\left|\sum_x\xi_x^TC\,[\eta]B(x)/g_N\right|
\le \frac{\ell^4a}{8}\|\partial_1^4\xi\|_\infty.
\]

This is valid for the specified deterministic family and smooth spatially periodic tests, or compactly supported tests extended periodically. The complete spinor matrices have norm one and the temporal phase is independent of the summed spatial direction. The cancellation therefore coexists consistently with the nonvanishing full lattice norm. It supplies no statement about a neighborhood's Haar mass or a normalized source correlation.

The original gauge factor is bounded between \(e^{-N^4/4}\) and \(e^{-N^4/\pi^2}\); neither endpoint is a probability. The positive real part of the Wilson operator and the unchanged antiperiodic temporal seam rule out a parallel kernel on this particular family. Its Pfaffian is positive by the original nonnegative-mass orientation argument. Thus the example does not exploit an undefined normalized Gaussian at an exact zero.

Finally, applying an ordinary Haar derivative to the complete negative-exponent integrand gives the minus one half fermion derivative in equation (19). Inserting the original negative one half in the site force cancels the complete displayed cubic and leaves the plus \(g^2/2\) differentiated spectator in equation (18). The divergence of the backward transported adjoint coefficient is zero because each contracted adjoint generator has the repeated structure-constant index. Every link-dependent spectator factor is still differentiated. Actual link independence is needed for that right side to vanish; separation of fermion sites alone is insufficient. The identity holds before any Pfaffian division and retains saturated zero strata.

## Unchanged milestone acceptance

The catalog at the input baseline has Wilson E07 open. Its four full-credit clauses remain distinct:

| E07 acceptance clause | What this proof supplies | Remaining requirement |
|---|---|---|
| 1. Physically normalized collar sum, with every coupling and growing support, tends to zero or has the required signed cancellation. | The full compact Wilson regulator has no admissibility collar, as already established in the finite Ward construction. | The corresponding complete Wilson physical residual has not been bounded. Absence of a collar creates no new award. |
| 2. Source-weighted low-energy control of reconstruction versus continuum variation; a rough-box volume fraction is insufficient. | A quantified counterexample to one proposed sufficient input and a deterministic smearing cancellation on the same family. | Uniform source-weighted control on the actual interacting measure and tuned physical family. |
| 3. Extra gauge-action derivative versus continuum curvature force in the same normalized source functional. | The exact original Wilson force mismatch and its required grouping with the cubic under Haar integration. | A normalized physical signed estimate after all link-dependent spectator derivatives. |
| 4. Differentiated fermion minors and backreaction, enumerating the alternative regulator's actual defects. | The complete polynomial and undivided force/cubic identity, including moving source rows and singular saturation. | Uniform control of all remaining product, Bianchi, Wilson, mass and source-response terms, with physical normalization. |

The force/cubic identity is a consequence of the already credited E06 finite source law. The earlier neutral two-link invariance and the conditional first-block E08 theorem are explicitly imported, not scored again. The new obstruction does not close E07, tune the critical mass, prove a dynamical cancellation, or establish C18 normalization. No gate status, fractional grade, acceptance criterion, regulator or route total should change on this evidence.

Signed: **ChatGPT GPT-6 Astra Pro /root/score_audit**, independent analytic and exact-replay reviewer, 9 December 2026.
