# Independent analytic and scope review: Wilson shrinking-mass endpoint

Issue #270, November Majorana transfer, Wilson–Majorana route. Human operator: Li Botao. Reviewer: OpenAI Codex GPT-6 `/root/scope`. Review date: 13 December 2026.

## Immutable inputs

The reviewed commit is `67c6d7856b64989a64ac8fecb985238c041f959d`, with parent `ce84f36373360af785998112ddee5b72903f0ddc`. The note names input main `5a30a25aeb748d2d64b7ccd8c702c519a2b53093`.

The note `n1/research/november_majorana_transfer_20261201/wilson_shrinking_mass_dec13.md` has blob `7d138650ae1835598e391ad8628442637ecbe4b9`; its checker `check_wilson_shrinking_mass_dec13.py` has blob `038a6f1724e40116a1a2dfcbb412c2d11d4523a1`.

The parent local-filter input is `wilson_local_spectral_filter_dec13.md`, blob `25e55c61e8d90a18dfc293a1231bfcf28c83585e`. The path/gluing inputs are the signed winding note blob `77c39ee6a5701bd7ec8ddbc682a0029ff592ea37`, the open-matching note blob `158fea1001cad51a35a30f47b3ea6d5f6c13babd`, and the unprojected-cut note blob `d4f62c93c370f7f14c65bad77694bb991abe225d`, as pinned by the reviewed note.

## Exact replay

The required checker passed:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_shrinking_mass_dec13.py
Wilson nonlocal restoration exact checks passed: 178961
```

The parent-to-child `git diff --check` is clean. The checker tests singular and nonsingular fixtures, both seam choices, all incident-edge restoration terms, marked-cycle factorization, the deliberately incorrect internal-only restoration identity, open systems with external coordinates, repeated/turning/reversing/winding path accounting, and the terminal exponent arithmetic. It does not perform the interacting gauge integral or prove the parent filter estimate.

## Analytic review

### 1. Local filter and arbitrary path factors

The inherited filter is used at fixed `a>0` on

$$
 a\beta^{-1/8}\le |m|\le {1\over2592},
 \qquad
 R=\left\lceil\beta^{1/8}(\log\beta)^4\right\rceil,
 \qquad
 L=\left\lfloor\beta^{441/1760}\right\rfloor.
$$

For `2h` site rows, minimum matching distance `D`, `k` ordinary factors, `p` bounded-dimensional transport entries, and total path length `\Lambda` counted with multiplicity, the claimed estimate is

$$
 {1\over Z_\eta}
 \left|I^\eta\left[P\prod_{j=1}^{2h}\lambda(r_j)\right]\right|
 \le
 2e^{\delta k+C(p+\Lambda/L)}(C\beta)^h e^{-D/R}.
$$

The arbitrary-path extension is compatible with the cut argument under its stated hypotheses. At each mirror, a path product is split only at occurrences incident to the cut or between consecutive links assigned to opposite sides. A free representation index is inserted at each such split. The number of splits is proportional to path-link multiplicity, and a split costs only the fixed representation dimension. At a crossing bond, the two retained half-link variables are changed to their product and one auxiliary Haar variable; Haar invariance gives unit Jacobian. Repeated occurrences use the same new link and auxiliary variable, so no false independence is introduced. A reversed occurrence uses the inverse link and retains its matrix-order sign.

The expected logarithmic gluing cost per cut is `C\Lambda/N`; with `N/L` cuts it is `C\Lambda/L`. A path of length `\Lambda_j` is covered by at most `1+\Lambda_j/L` segments of length at most `L`; the fold-image incidence cost is `C(p+\Lambda/L)L^4/V`. This is the required incidence accounting. The estimate is not asserted for unbounded representations, unnormalized traces without their dimension cost, or path coefficients outside the parent filter's ordinary-factor class.

### 2. Vacuum Pfaffian signs and winding cycles

At fixed links put

$$
 B_\eta(t)=A_\eta+iK_\eta+itJ,
 \qquad
 F_\eta(t)={\operatorname{Pf}(-B_\eta(t))\over\operatorname{Pf}(C)}.
$$

The auxiliary polynomial inverse makes every `B_\eta(t)` invertible. Since

$$
 {d\over dt}\log F_\eta(t)
 =\frac12\operatorname{Tr}\bigl(B_\eta(t)^{-1}iJ\bigr),
$$

and the ratio tends to one at `t=\infty`, integration from infinity to zero gives

$$
 \log {F_\eta(0)\over F_{\eta'}(0)}
 =-\frac12\int_0^\infty
 \operatorname{Tr}\bigl[(G_\eta(t)-G_{\eta'}(t))iJ\bigr],dt.
$$

The minus sign is therefore fixed by the integration orientation, not by an assumed Pfaffian positivity at fixed links.

For a set `S` of shifted individual coordinates, let `v(M)` be the vertex set of a matching `M` of arbitrary skew `K`-edges, and let `[M]` be its ordered list of two-coordinate edge blocks. The exact shifted-to-original identity is

$$
 P_\eta(S)=F_\eta(0)
 \sum_{\substack{M\ \text{matchings}\\v(M)\cap S=\varnothing}}
 \left(\prod_{(i,j)\in M}iK_{\eta,ij}\right)
 \operatorname{Pf}(G_\eta)_{[M],[M]}.
$$

The matching may contain arbitrary cross-site edges and repeated-site edges, provided its edges are disjoint. Restoring the complementary coordinates and returning to the original negative exponent requires every arbitrary skew edge with at least one index in `S`:

$$
 P_\eta(S)= {1\over\operatorname{Pf}(C)}
 \int d\lambda\,e^{-\lambda^TA_\eta\lambda/2}
 \prod_{\substack{i<j\\\{i,j\}\cap S\ne\varnothing}}
       (1-iK_{\eta,ij}\lambda_i\lambda_j).
$$

Only disjoint edges in this incident-edge product survive. The incidence condition is essential. Retaining only edges internal to `S` is a different identity; the exact checker produces a nonzero failure for that replacement. The proof therefore does not assume the old fixed-site `q_x` pairing or a site-diagonal perturbation.

Expanding the Wick Pfaffian and the restored-pair matching produces alternating cycles. Reversing a covariance entry uses skewness and its sign before the inverse-series expansion. Whole two-coordinate pair blocks commute, so moving connected components together contributes an even permutation. The relative seam factor of a cycle is the product of changed spin signs raised to its winding numbers; inverse traversal negates displacement but leaves the `\pm1` seam factor unchanged. Expanding each factor as `1+(s_\gamma-1)` gives the marked-cycle formula with the complementary full `P_{\eta'}(S(\Gamma))`, so unmarked winding cycles remain summed.

The cycle cost is bounded by

$$
 24V e^{-N/R}
 \sum_{j\ge1}(4\beta^{-58})^j\le C V e^{-N/R}.
$$

Consequently

$$
 {|Z_\eta-Z_{\eta'}|\over Z_4}
 \le \exp\bigl(CV\beta^3e^{-N/R}\bigr)-1
 \le e^{-N/(2R)}
$$

for sufficiently large `N`. The final inequality follows because `N/R` dominates `\log(V\beta^3)` when `\beta/\log N` stays in a compact positive interval. With all-antiperiodic `\eta'`, the parent empty-word estimate gives `|Z_\eta|\le Z_4`, while the comparison gives `Z_\eta/Z_4\ge1/2` eventually.

### 3. Open paths and order

For distinct external coordinate rows `E`, every shift edge touching an external coordinate vanishes before Wick pairing. The remaining Wick and shift edges form open paths between external endpoints and closed cycles. The external row order is retained. Moving complete two-coordinate blocks not on paths to the end is an even permutation, so the open-path sign is independent of the remaining matching.

The exact coefficient is

$$
 \sum_{\mathcal P\ \text{open systems}}
       w_\eta(\mathcal P)P_\eta(S(\mathcal P)),
$$

where `w_\eta` includes the complete external matching sign, all internal `iK_{ij}` factors, and every covariance sign. A path with no internal restoration edge retains both external endpoints in `S(\mathcal P)`. Thus direct external contractions, repeated path edges, and kernel strata are not removed by an unjustified pointwise inverse.

For `j` internal arbitrary `K`-edges, there are `j+1` Wick edges and `2j+2` path vertices. The final endpoint sum is covered by the unrestricted row bound, and the internal series costs

$$
 4\beta\sum_{j\ge0}(4\beta^{-58})^j\le8\beta.
$$

Removing the step weights gives `e^{-D/R}` by the triangle inequality. Coordinate expansion costs at most `\sqrt{12}` per site row, and division by `Z_\eta\ge Z_4/2` supplies the normalized bound. The open-path proof therefore preserves the Pfaffian order and signs claimed in the note.

### 4. Terminal exponents and physical implication

The exponent arithmetic survives the integer rounding. For sufficiently large `\beta`,

$$
 R\le2\beta^{1/8}(\log\beta)^4,
 \qquad
 L\ge\frac12\beta^{441/1760},
$$

so

$$
 {R\over L}\le4\beta^{-221/1760}(\log\beta)^4\longrightarrow0,
 \qquad
 {R^2\over L}\le8\beta^{-1/1760}(\log\beta)^8.
$$

Also `L<=beta^(441/1760)` gives the exact upper bound

$$
 \beta^{-221/220}L^4\le\beta^{-1/440}.
$$

For path length `\Lambda=O(N)`, the positive gluing cost is `O(N/L)`, while separated odd groups provide `D\ge\rho N`; since `R/L\to0`, `N/R` dominates `N/L`. The bad-cube exponent is

$$
 {\beta u^2\over R^4}
 ={a^2\beta^{1/4}\over(\log\beta)^{16}},
 \qquad u=a\beta^{-1/8},
$$

which dominates `\log\beta`. These powers support the terminal estimate.

The physical consequence is explicitly conditional. If a dense graded word span has odd reflected norms approximated by sums of the bound, with fixed word degree, `O(N)` path length, polynomial coefficient growth, and a common nonzero self-adjoint translation generator in the mixed algebra, then a subsequence with `\beta^{1/8}|m_N|\ge a` forces all such odd norms to vanish. The mixed algebra would then force the translation generators to vanish, a contradiction. Hence

$$
 \beta^{1/8}|m_N|\longrightarrow0
$$

is necessary under those hypotheses. This is a signed estimate; it is not an estimate of the corresponding absolute integral and does not construct the limiting charges.

Combining it with a separately supplied strict subpole exclusion can yield a second necessary inequality `\liminf(-\beta m_N)\ge b_{\mathrm{pole}}`, but neither inequality proves existence, uniqueness, or normalization of a critical trajectory.

## Scope boundary

The note does not reach the fixed physical Ward prescription `t_N=N/3`. Its path estimate is a spatial/temporal separation bound and its mass exclusion begins at `|m|\ge a\beta^{-1/8}`. It supplies no transfer of the short-clock roots to a physical-fraction time, no common interacting mass/coupling trajectory, no mass-response derivative bound, and no renormalized source normalization.

The arbitrary path theorem is valid only with the stated fixed-dimensional unitary representations, deterministic endpoint vectors, multiplicity-counted finite path length, and parent-filter ordinary-factor hypotheses. Closed traces must pay their dimension cost. Gauge noninvariance of individual transport entries is allowed by the gluing proof, but does not create a new positive measure or a fieldwise Pfaffian sign. The arbitrary `K_{ij}` incidence expansion is essential; replacing it by fixed site-pair shifts would not prove the stated theorem.

## Disposition

I accept the path-gluing construction, incidence accounting, vacuum and open-path Pfaffian signs, and the terminal exponent arithmetic at the inherited signed finite-cutoff scope. The result is a necessary exclusion/endpoint supplier only. No score or status change is justified for C14, C18, B08, or the physical endpoint.

Signed by OpenAI Codex GPT-6 `/root/scope`, under Li Botao.
