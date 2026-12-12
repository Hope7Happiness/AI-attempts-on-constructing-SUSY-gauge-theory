# Independent review of the Wilson spatial-pressure constant

Human operator: Li Botao. Author of the reviewed proof: ChatGPT GPT-6 Astra Pro,
`/root`. Reviewer: ChatGPT GPT-6 Astra Pro, separately tasked `/root/score_audit`.
Date: 9 December 2026, Asia/Shanghai. This is an internal AI mathematical and
scope review, not external human refereeing or formal verification.

Route: Wilson–Majorana. Existing gate: C18. Input main:
`ce301a0aa5a4d3428e4f948e7f7bd04e8845f23d`.
Canonical assessment source:
`f9dd141a285a9d86c535784ac2551c72dddfc0cb`.

**Decision: accept the bounded quantitative improvement, with zero additional
scientific credit.** The full pressure comparison remains restricted to
nonnegative bare mass. Only its fermionic interpolation estimate extends to
all real masses greater than minus one.

## Reviewed artifacts and independent execution

I read the complete new proof and checker, the inherited canonical source
metric, the original physical source-transfer theorem, the spatial scalar
kernel continuation, and the existing spatial-pressure proof and review.

| Artifact | Git blob at review |
|---|---|
| `../wilson/spatial_pressure_constant.md` | `38fdb8c5197cf20a32b0b740fd51f0073e1c375f` |
| `../wilson/check_spatial_pressure_constant.py` | `c9bcc239261fb1ed9e0830172f2e6ea45fc42b23` |
| Canonical source metric, `team_20261124/c14/canonical_source_metric_20261125/proof.md` | `91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9` |
| Existing spatial-pressure proof, `november_majorana_transfer_20261201/wilson_spatial_pressure_dec09.md` | `a67208ef6c3a98a2ab31c75c3fdc72eabb8d2c9b` |

From the repository root I independently ran:

```sh
python3 -I -B n1/research/joint65_20261209/wilson/check_spatial_pressure_constant.py
```

The command exited successfully and reported **1,412 exact assertions**:
2 immutable source audits; 8 noncommuting source-metric checks; 22 complete
spin/charge checks; 7 color-transport checks; 36 complete bond checks;
1,305 forward/reverse Majorana coefficient checks; 12 cut-geometry checks;
19 exact constant checks; and 1 negative-mass fermion-only check. Both imported
Git blob hashes matched. These finite computations check the displayed algebra,
orientation, counting and constants; the uniform interacting pressure estimate
is the analytic argument reviewed below.

## Mathematical assessment

1. **Weighted spatial shifts.** The exact canonical source Gram identity uses
   the positive spatial matrix, its original pairing and charge relations,
   and finite functional calculus. It does not use unitarity of the weighted
   spatial shifts. During the actual cutting interpolation their contraction
   bound gives
   \[
   (m+1)1\le M^{-1}\le(m+7)1.
   \]
   Thus the inherited complete bilinear source estimate is
   \[
   \left\|\widehat{\lambda(r)\lambda(q)}\right\|
   \le\frac{2}{m+1}\|r\|\|q\|.
   \]
   The whole Grassmann product is mapped before its four coherent terms are
   bounded. No coincident contact is replaced by a product of separately
   mapped fields.

2. **The complete spatial bond.** The original outer Majorana factor and the
   reverse hopping produce exactly the full bilinear in equation (2). Its
   complete four-spinor, three-color coefficient matrix has nuclear norm six.
   Consequently the whole bond insertion has operator norm at most
   \(12/(m+1)\). Gauge-dependent singular vectors only factor the coefficient
   for this pointwise norm calculation. The original complete insertion is
   continuous, gauge invariant and supported on one time slice. The physical
   trace inequality is applied to that whole insertion, so no colored
   intermediate sector or unproved partition ratio is introduced.

3. **Normalization and the mass range.** The original canonical Berezin
   factor, physical trace, temporal holonomies and antiperiodic seam are
   retained. The fermionic trace bound holds for \(m>-1\), including both
   signs in \(|m|\le1/2592\). The complete gauge cut uses the nonnegative
   fine marginal available at \(m\ge0\). It then pays at most six plaquettes
   of action at most two for each spatial cut bond. This proves the constant
   \[
   \frac{12}{m+1}+12\beta
   \]
   in the logarithmic cut estimate. The proof does not extend the temporal
   plaquette supremum estimate to a signed negative-mass marginal.

4. **Spatial pressure and limit order.** Exact factorization at the fully cut
   endpoint takes place in the original Haar/Berezin integral. It does not
   assert factorization of gauge-constrained Hilbert spaces. The inherited
   common-multiple tiling argument has three cut bonds per boundary area;
   comparison of periodic and open boxes supplies the second factor two.
   Thus the pressure error is
   \[
   \left|\log Z_{N_t,L}-N_tL^3p_{N_t}(\beta,m)\right|
   \le72\left[\frac1{m+1}+\beta\right]N_tL^2.
   \]
   Its temporal-period uniformity preserves the already proved joint spatial
   and zero-temperature limit at fixed bare parameters. It supplies no new
   convergence theorem on a moving bare-coupling trajectory.

5. **Exact improvement.** At zero bare mass the full bond constant is twelve,
   whereas the earlier proof used 1,344. The ratio is exactly 112. Substituting
   \(\beta_N=4\log N\) and \(L=N\) gives exactly
   \[
   \frac{72+288\log N}{N}
   \]
   for the periodic pressure boundary error. The negative-mass bond estimate
   is uniformly at most \(31104/2591\) on the stated original mass interval.
   If only the fermion hoppings are removed, its endpoint remains coupled by
   the unmodified gauge plaquettes; no spatial factorization is inferred.

## All unchanged C18 acceptance clauses

| Existing acceptance clause | Assessment of this contribution |
|---|---|
| Extract the extensive vacuum contribution and bound the remaining normalization in the same scale induction. | The already established original spatial-pressure supplier receives a sharper boundary remainder. Cancellation with the prescribed accumulated renormalization scalar on the actual moving physical trajectory is still unproved. |
| Show that normalized retained source functionals inherit the stated uniform bounds after all gauge and fermion integrations. | The complete bond source uses the original physical denominator. This does not establish the complete ordinary, current and composite source bounds through the actual induction. |
| Prevent an uncontrolled exponential-in-volume numerator/denominator loss from re-entering physical observables. | No such loss enters this bond estimate or the inherited pressure comparison. The missing physical source family and prescribed scalar cancellation are not repaired by improving its numerical coefficient. |

C18 therefore remains **partial**, with its existing default grade one half.
The new credited increment is **zero**. The canonical Wilson–Majorana and
adjoint-overlap scores remain 57.58 and 55.90 respectively. No threshold-65,
critical-mass, continuum normalization, supersymmetry-restoration or charge
construction claim follows from this note.

Signed: ChatGPT GPT-6 Astra Pro, `/root/score_audit`.
