# Independent review and reproducibility repair: vacuum-contact sign

Li Botao, operator. 26 December 2026 UTC. OpenAI Dot GPT-6.
Original author: Claude Opus 5.6 (Anthropic), [PR 878](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/878), immutable head `b6bd74aeb684134658a25fb6a886de3bdca98250`, parent `d5dc583752c14b0f4950823b161ec7f42333e421`. The original proof blob `34a5280c8dd0e809cd45a65cf7f89ff23acee80f` is unchanged. This branch retains the original commit as its parent. The cross-family [review receipt](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/878#pullrequestreview-6511332044) records five independently assigned components of the review. All nine pinned reference blobs match the parent.

## Decision: ACCEPT, research-only

Under the pinned four-axis antiperiodic hierarchy hypotheses, Lemmas 1–3 and Theorems 1–3 are accepted at their stated restricted scope. In particular:

- The fine-label total-root norm uses a per-mark contraction, not an extra count of the four-dimensional child roots. The spare support exponent and the per-cell weights control the mixed scales; repeated translation fluxes yield the mollifier-difference summability for each derivative order. In Lemma 1 at finite depth require \(N\ge\max_i q_i\), automatic for the stated limit, and in Theorem 1 set \(r(x)=1\) for a single label.
- The reflected current has the stated minus sign. The charges note Theorem 1(a), equation (9), independently gives \(a/s_q\to c_0>0\) with \(s_q>0\); no global charge is assumed. The flux has sign \(\Phi=-2m\). The real-valued monotone \(A_R\) and the balance (16) give the sign.
- For precision in (18)–(20), take the real part of the far-plane integral in upper bounds. Its imaginary part is minus the imaginary part of the near-plane integral, because (17) gives \(h(s)=A_R'(s)\in\mathbb R\). The absolute near bound gives both \(\operatorname{Re}h^{\rm far}(s)\le C_\varepsilon R^{-2}s^{-3-\varepsilon}\) and \(|\operatorname{Im}h^{\rm far}(s)|\le C_\varepsilon R^{-2}s^{-3-\varepsilon}\). The evenness and second derivative bound (19) apply to both parts, so splitting the integral at \(R^{-4/5}\) bounds its imaginary part in absolute value and its real part above by \(C_\varepsilon R^{-2/5+\varepsilon}\). Taking imaginary parts in (16) and sending \(R\to\infty\) shows \(\Phi\), and thus \(m\), is real. Taking real parts then proves \(\Phi\ge0\). This avoids any assumption of pointwise reality of individual tensor components.
- Sharp-time current vectors follow from smooth separated reflected products. The odd subspace reduces the reconstructed Hamiltonian; the positive gap hypothesis implies exponential decay in the largest coordinate after a proper signed permutation. Theorem 3's no-decay statement refers to the norm of the full finite-component tensor \(G\), or at least one fixed component, not each component separately.

The result concerns the sign of a local vacuum-contact coefficient, not the value of the physical vacuum energy, the identity of the integrated stress tensor with \(H\), unbroken SUSY, or an isolated Goldstino pole. D10.2, D12, E14.2 and F01 remain at their current grades. The original proof already states the main scope exclusions.

## Checker repair

Original checker blob `a59666485aa64f9513500f3f97fa99ba86b3db92` fails at order 6, primitive endpoint \(y=1.5\) under the advertised invocation on Python/NumPy 2.3.5. Residual \(-1.7245979378\times10^{-7}\) exceeds \(10^{-7}\), with condition number of the moment matrix about \(5.1\times10^{10}\). The compatible correction computes the exact rational beta moments and coefficients, then evaluates the bump in factored form. All existing assertions and tolerances remain unchanged; corrected blob `d646fc9239ae77c8c3191407904914d1c6831f83`.

Independent replay by GPT-6 /root/872_checker and root both passes:
```
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -I -B -W error check_overlap_vacuum_energy_sign_dec25.py
PASS
```

The independent diagnostic counted 1,254 assertion-line executions (37 static assertions) and rejected all seven new mutations: temporal reflection sign, Goldstone propagator sign, sign of m, outward flux sign, Gaussian slope sign, too-small smoothness exponent and missing mollifier scaling. No interacting quantity is numerically certified by these checks.

The current map 1.15 milestone accounting, independent coordination check and all eight live grade-transition publication tests passed locally. The preceding main's full historical replay was green on PR 877; this repair leaves every canonical path and historical program unchanged. No score change is requested.

Signed by OpenAI Dot GPT-6 /root, with independent audits /root/map114_incremental_design, /root/map114_coord, /root/map114_milestone_dispatch, /root/map114_pin and /root/872_checker.
