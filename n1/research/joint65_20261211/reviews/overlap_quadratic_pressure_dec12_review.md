# Independent AI technical review of the first overlap pressure correction

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · Adjoint overlap · C14 and C18.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(8) for $N=32\cdot3^j$, $V=N^4$, $\beta/\log N$ in a fixed positive compact interval and $0\le m\le1$. This includes both estimates with the original denominator at $m=0$. The constants are uniform in mass. The exceptional set in (7) may depend on mass. The second moment has an extensive log cost.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/16ec45c23aa836428c0f20e2c5e948104ce7c4ae) `16ec45c23aa836428c0f20e2c5e948104ce7c4ae` has sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/78868f967934a0407dc517ed4331fd2424d14520) `78868f967934a0407dc517ed4331fd2424d14520`. It adds just the first two files. The next two agree with the infrared and [large-frame](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/5e004b513c8b770cb243f12080a55533bebfed5e) submissions already reviewed. The others agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/27a1f7ceeaf530c5507ea4d5674a9faf37d64b9c) `27a1f7ceeaf530c5507ea4d5674a9faf37d64b9c`. I compared `git ls-tree` with `git hash-object` on each blob relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `overlap_quadratic_pressure_dec12.md` | `4bc500ff62b9341f393e884095f4fc19c1f15b34` |
| `check_overlap_quadratic_pressure_dec12.py` | `b8dda4766bb96b305f20398c86194f51bc255008` |
| `overlap_low_pressure_dec12.md` | `30ce1de85f69981e1420aa98f6262a5bd2394123` |
| `overlap_large_frames_dec12.md` | `2329ed4ed2b03197588092f2a03a57d37b38b7fb` |
| `creutz_response_dec12.md` | `a9e8d13e15d12ecf0e5cbad2e574240345787795` |
| `overlap_physical_tails_dec12.md` | `92039632f5cde84b7544a7acff655c59e5091c05` |
| `transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` |
| `overlap_full_pressure_dec12.md` | `8bc165e0bf9b4ba6b79d799f3881e03383acb758` |
| `../overlap_adjoint_20261205/plaquette_low_mode_count.md` | `eabdc56e95619b72c8ac73711bea90fe9a2a365f` |
| `../overlap_adjoint_20261205/gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `../overlap_adjoint_20261205/measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `../overlap_adjoint_20261205/free_anchor.md` | `a6630ce6ec7a0ac0f3a639699374b2165152c787` |

## Localization and expansion

At real fields the derivative of the local shifted log with respect to the shift $s$ is $\tfrac12\operatorname{Im}\operatorname{tr}_y(A-is)^{-1}$. The full twelve-coordinate trace gives the same divergent constant at infinity for the two inputs. In the subtracted integral the endpoint term therefore vanishes. The two gapped Wilson contour resolvents admit both exponential weights with rate $c\min(s,1)$. The changed stencil is supported at distances at least $l$ on **both** sides, including a hop from the boundary to its exterior. Moving a weight from each side gives the integrated bound

$$
 C\int_t^\infty s^{-2}e^{-2c\min(s,1)l}\,ds
 \le Ct^{-1}e^{-2ctl}.
$$

For complex link logs use inverse reverse hops and replace the imaginary part by the difference of the two resolvents divided by $2i$. At radius $ct$ the perturbation of $A$ in operator norm is bounded by $Cct$, uniformly in $V$ because the Wilson stencil has bounded degree and both contour resolvents have bounded norms. Shrinking $c$ preserves the Neumann estimates for every $s\ge t$, with the weights as above. Relative to free, the integral then costs $C\|Y\|_\infty/t$. Cauchy gives the stated quadratic and cubic bounds. The color-invariant linear form has zero restriction to each link because the adjoint representation has no invariant real vector.

## Tree, covariance and errors

The good-center cutoff implies face chord at most $\sqrt{2}\beta^{-19/40}$. A single appended step crosses at most $3l$ later steps, giving the link chord bound in (4). A path to a changed base uses at most $Cl$ such links, so its discrepancy from the fixed path in the tree frame costs $Cl^2\beta^{-19/40}$. Multiplication by the face chord and summation over the crossings gives $Cl^3\beta^{-19/20}$. The ordered product and principal log add $Cl^2\beta^{-19/20}$. Bounded multiplicity for a single link gives $\|T_y x\|_\infty\le C\sqrt l\|x\|_2$. Polarization with each argument rescaled separately thus proves (5) and the norm bound on $Q_y$.

The threshold in the pure rough-face moment contributes $CV\exp(-\beta^{1/20}/8)$ to the log. Exponential Markov gives (3). A rough face can spoil $Cl^4$ centers. On each bad center the residual below threshold contributes at most $Cl^4\beta^{1/20}$ to the squared array norm. Together with the rough part this gives (6). I obtained the following powers of $\beta$ after factoring out $V$, suppressing only logarithms.

| Term | Power |
|---|---|
| Bad-center log | $-129/125$ |
| Bad-center quadratic | $-197/100$ |
| Cubic Taylor term | $-177/125$ |
| Bilinear replacement | $-283/200$ |
| Centered patch error | $-1-89/3000$ |

All are strictly below $-1-1/100000$. The infrared estimate supplies the final exponent. The patch bound applies with $M=Cl^5t^{-2}$ since the internal faces are listed once and the prescribed paths have length at most $Cl$.

At nonzero periodic momentum the forward difference vector has entries $e^{ik_i}-1$ in the four lattice directions. Exterior multiplication by it followed by its Hermitian adjoint, divided by the squared length, is the orthogonal projection onto its curl range. Its zero mode vanishes. This gives exactly the three-color covariance in the infrared estimate with no harmonic addition. Complex tree rotations preserve the diagonal trace by analytic continuation. At zero the first derivative of the rotated internal log is the filling of the curl. Its second derivative is paired with the zero linear form. Cauchy applied to the discarded exterior costs $C(l\|X\|_\infty/t)^2t^{-C}e^{-c'tl}$. Summing the four-dimensional shells of the inverse Laplacian gives bounded coordinate variance, hence $\mathbb E\|X\|_\infty^2\le C(1+\log V)$. Since $tl\ge\tfrac12\beta^{1/1000}$ eventually, the expected error is smaller than every inverse power of $\beta$. The sum of expected local coefficients is consequently $V a_N(m,t)$ within that per-site error. The factor $1/2$ in the derivative is required for the Taylor coefficient.

## Exceptional integral and the original denominator

For $k=1,2$ the log of the $2k$ moment in free units is bounded by $CV(1+\log\beta)^2/\beta$ using the all-face tilt at $1/4$ and concavity. This is $o(V\beta^{-99/100})$, so Cauchy–Schwarz gives exponentially small exceptional contributions. To compare against the good contribution even at a negative center, the crude coefficient bound $Cl^5t^{-2}$ would give exponent $-247/250>-99/100$ after division by $\beta$. On the nonempty intersection of (7) and the pure shell $\beta E\le CV$, the two-sided fieldwise log bound instead gives $|a_N(m,t)|\le C(1+\log\beta)^2$. This proves both directions of (8).

The large-frame event has pure probability at least $e^{-CV\beta^{-51/50}}$. Removing the bad set of (7) leaves at least half that mass. On the intersection both the loss in the log of the density and the log cost of restricting the integral are bounded by $C'V\beta^{-51/50}$. Since $51/50>1+1/100000$, the upper bound $p_m\le C_m(\beta^{-1})$ and this restricted lower bound give the first line of (1). Subtracting it once and twice from (8) gives the two remaining estimates. This never divides by $p_m$ on a singular configuration.

## Checks executed

All **19,705** submitted assertions passed. My separate exact checks passed **50,253** assertions.

* **43,651** used quaternion products through order two on wrapped cubes of radii one and two, including 4,864 oriented internal links. They checked the ordered swaps, actual rebased holonomies, first-order agreement and examples where rebasing changes the quadratic term.
* **1,792** used Gaussian-integer forward differences on the full side-four periodic grid, checking the two Gram identities, rank, range, gradient cancellation and zero mode.
* **4,810** checked rational exponents and 600 finite weighted models for the intersection and moment inequalities, each retaining a positive-probability exact kernel.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
