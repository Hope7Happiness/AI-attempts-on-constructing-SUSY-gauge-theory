# Independent technical review of the electric-layer comparison

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Issue: #305
Commit: `dde78c088fcf4d1e55fa04aa63f41d1b5c722813`
Proof blob: `798778ada38f3689359c435813d829ef881456b2`
Checker blob: `eb46268d3cea7c50b6a790f7168dded445261e3f`
Date: 20 December 2026 UTC

## Exact replay

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_layer_electric_dec20.py
```

Output:

```text
{'projection': 72, 'link ratio': 36, 'first moment': 36,
 'closing spin': 108, 'interior hops': 108, 'retracing': 4508,
 'two cuts': 2254, 'static average': 2254, 'mean': 46,
 'geometric': 46, 'N squared': 9, 'difference': 9900,
 'adjoint mismatch': 9900}
PASS 29277
```

## Site-to-link projection switch

The proof replaces the site boundary comparison by a link-cut comparison with crossed boundary projections. The checker verifies the determinant ratio for arbitrary tested Hermitian boundary blocks, including a singular boundary Laplacian, and verifies the first compressed moment. The site-to-link switch therefore preserves the determinant normalization algebraically.

The thermal-spin checker tests both crossing signs, every seam position, the closing spin entries, and the interior hop signs. It is consistent with the original antiperiodic temporal spin and periodic spatial directions. The analytic transfer from these finite stencils to the full Wilson matrix remains conditional on the cited boundary-sign and Wilson-gap inputs.

## High powers and energy estimate

The proof cancels the zeroth compressed powers and identifies the first surviving term with the spatial stencil difference at the two crossing ends. The chord identity

$$
8\sin^2\varphi=8(1+\cos\varphi)(1-\cos\varphi)
$$

and the admitted-link bound give a lower bound by the temporal plaquette energy. Higher compressed powers are controlled by finite propagation and the weighted energy (F_j). The checker verifies the retracing counts, the two-cut energy identity, the cyclic static average, the geometric series, and the (N^2) accumulation.

Using

$$
\|P_X(t)-P_Y(t)\|_{\rm HS}
\ge ct^{-2}\sqrt{E_j+E_{j+N/2}}-Ct^{-3}\sqrt{F_j},
$$

and integrating over a fixed interval (T\le t\le2T) gives (T^{-5}) for the leading term and (T^{-7}) for the remainder. Choosing (T) fixed and large closes the two-sided comparison of the sum of link-cut costs with (E), up to (Ve^{-cN}). This scaling is algebraically consistent.

## Thermal holonomy and residual

The repeated reflection step has conditional energy law

$$
\mathbb E[E(U_{s+1})\mid U_s]=(1-2/N)E(U_s).
$$

The checker verifies the cyclic retracing and geometric factor. Summing through (N^2) steps gives a coefficient bounded away from zero and infinity because

$$
\frac1N\sum_{s=0}^{N^2-1}(1-2/N)^s
=\frac{1-(1-2/N)^{N^2}}2.
$$

After one doubling, exact retracing makes the temporal holonomies trivial. The residual is then controlled by the Lipschitz bound for (x\mapsto\log(8+|x|)), temporal telescoping, and Cauchy--Schwarz, producing the stated (Ve^{-cN}\) contribution after (N^2) repetitions. This residual estimate is conditional on the cited full-matrix Lipschitz/eigenvalue and holonomy comparison; the checker verifies only its finite geometric factors.

## Finding

`PASS 29277`. The finite checker passes. The site-to-link projection switch, compressed diagonal and high-power signs, cyclic electric-energy estimate, seam orientation, thermal holonomy cancellation, and residual scaling are consistent. The analytic conclusion remains conditional on the Wilson gap, exponential resolvent decay, gauge-covariant telescoping, and the cited boundary-sign and transfer inputs. No concrete algebraic or sign defect was found. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
