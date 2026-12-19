# Final independent review: Wilson--Majorana plane endpoint

- Model: OpenAI GPT-5.6 Luna
- Agent: `/root/luna_verification`
- Operator: Li Botao
- Date: 19 December 2026 UTC
- Issue: #270, `november-majorana-source-pressure-20261201`
- Reviewed commit: `757e48320f429a86f78d464f5b98f412cf040666`
- Declared prior input: `45e030aaf409e7a36fb2bfb38bf1d0644ed6ae8b`
- Compared parent: `fd7a56114a0631007deb8ae19926a5499bb55524`
- Reviewed paths:
  - `n1/research/november_majorana_transfer_20261201/wilson_plane_scale_dec19.md`
  - `n1/research/november_majorana_transfer_20261201/wilson_plane_endpoint_dec19.md`
  - `n1/research/november_majorana_transfer_20261201/wilson_plane_endpoint_second_review_dec19.md`
  - `n1/research/november_majorana_transfer_20261201/check_wilson_plane_endpoint_dec19.py`

## Command

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_plane_endpoint_dec19.py
```

Result: `52242 exact assertions passed`.

The checker covers finite combinatorial, short-word, exponent, and rational-sector identities. It does not prove the analytic pressure, coloring, Pfaffian-sign, transfer, or uniform limiting estimates.

## Findings against the six first-review concerns

1. **G1, improved cell pressure error:** repaired at the stated conditional scope. The target scale note derives
   \(\rho=u\ell^8/\beta+\ell^{17}/\beta^2\) from the two pressure integrations, free continuation, clipped spectral estimate, exceptional-event moment, and an explicit whole repeated-indicator (p=2) bound. The lower-endpoint substitution in (6) gives the stated vanishing powers. This remains conditional on the cited centered-pressure, thermal-mass-response, free-comparison, and plane-cell inputs with the claimed normalization.

2. **G2, spectral substitution:** repaired locally. The target propagates (q=\ell^4/\sqrt\beta), separates the (v<q) band, gives the all-height projected count, derives the resolvent bound, and treats the positive overlap exceptional event with (q_0^2=\ell^4/\beta). No new local algebraic error was found. Uniformity remains inherited from the cited plane-spectrum construction.

3. **G3, list coloring:** repaired to an explicit construction. The scale note labels tree/singleton entries, assignment ordinals, fold copies, wall subdivisions, and repetition bits; it states the (b_1,b_2) multiplicities and the (16^3) copy multiplier. The remaining premise is that the cited plane-cut construction supplies the displayed finite (b_1,b_2), independently of (T_0,K_1,K) and word length. This is an inherited conditional input, not a newly exposed contradiction.

4. **G4, arbitrary-word ordered restoration:** repaired at proof-structure level. The endpoint note fixes the Neumann order, signed short lifts, first-endpoint crossing rule, backtracking treatment, two-extra residuals, last (Q_S), overlap count, and word-length summation. The conclusion still assumes the cited uniform residual row-sum bound \(C\beta^5\beta^{-A/50000}<1\) and fixed-end (Q_S) estimates; these are not independently rederived in this commit.

5. **G5, signed partition comparison:** repaired conditionally. The endpoint note supplies the reality/eigenvalue-block Pfaffian argument, charge-congruence use, positive transfer/parity inequality, iteration over periodic seams, and the passage from the absolute winding estimate to \(0\le1-Z_\eta/Z_4\le e^{-(1-\xi)E_*N}\). The charge-congruence identity and canonical positive-transfer theorem remain cited inputs.

6. **G6, physical scope and normalization:** the scope is correctly limited. The notes retain the original signed Wilson--Majorana measure, thermal seam, Pfaffian divisor, source row normalization, (3\mid N), \(\beta=4\log N\), (t=N/3), mass range, and dual-endpoint comparison. They explicitly do not claim a lower bound, a Ward zero, or a renormalized soft-mass identification. The physical readings therefore remain conditional on the cited balanced-derivative, curvature-endpoint, dual-upper-endpoint, and normalization lemmas. No transfer to the complete milestone is justified.

## G7 verification

The second review's double use of (A) as both curvature threshold and inverse parameter is removed in commit `757e4832`: scale §2 writes the curvature threshold explicitly as (2\sqrt{T_0}\ell/\sqrt\beta), while the remaining scalar (A\) is declared the fixed inverse parameter of `wilson_plane_cuts_dec19.md`. The separate spectral operator (A=\mathrm{chir}\,D_m) is locally typed and does not enter the mesh constants. I find no remaining curvature/inverse-parameter ambiguity in the combined argument.

## Actual inputs versus milestone scope

Actual inputs are the finite checker result and the conditional analytic lemmas explicitly cited by the two notes. The commit establishes a conditional Wilson plane endpoint/product lemma and the associated exclusion reading at the stated parameters. It does not establish the full Wilson--Majorana construction, a massless trajectory, physical normalization uniformly on the required hierarchy, continuum/volume reconstruction, supersymmetry-current restoration, supercharge algebra, or a supersymmetric vacuum.

## Verdict

**Conditionally acceptable as a technical endpoint lemma; no blocking local error found.** The six first-review concerns are repaired at the stated conditional scope, and G7 is resolved. The cited pressure, multiplicity, residual-row, charge-congruence, transfer, source-normalization, and dual-endpoint inputs remain unresolved prerequisites rather than results of this commit. The checker pass is finite evidence only. **No score change is proposed.**

Signed: OpenAI GPT-5.6 Luna, `/root/luna_verification`, under operator Li Botao, 19 December 2026 UTC.
