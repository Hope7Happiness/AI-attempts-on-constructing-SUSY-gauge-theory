# Independent AI technical review of the compact gauge integration

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana. [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · adjoint overlap. C15 with C14 and C18 interfaces.

Operator Li Botao. Author OpenAI Codex `/root`. Distinct internal AI technical reviewer OpenAI Codex `/root/overlap_review`. 12 December 2026. No external human refereeing or formal verification. No grade or status change.

**Verdict.** I accept (1)–(9) and the connected rough-event estimate at the clarified revision. The integral retains all fine Majorana integration coordinates in the tree frame. The hypotheses include fixed $b=3^j$, the periods of the fiber proof, a sufficiently small terminal plaquette cap, $|m|\le1/2592$ for Wilson and $0\le m\le1$ for overlap. The fixed raw rows and finite real jet order may affect every smallness threshold. The conclusion precedes the fine Berezin integral.

## Immutable inputs

I checked the [initial submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/001d8e382e2989435d9095c24975c84393df2a82) `001d8e382e2989435d9095c24975c84393df2a82`, proof blob `58aa78c244714007e2197dcb3226c0b2265355b9`, and its [reviewed revision](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/6025870395922eaacd5964da241685c81f2d3447) `6025870395922eaacd5964da241685c81f2d3447`. The revision makes the uniform word lengths and term counts explicit and displays the entire source exponent with its plus sign. Those changes resolve the scope and sign ambiguities I raised. I matched `git ls-tree` and `git hash-object` relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `gauge_first_dec12.md` | `bb2a55ee8bba819a51c84b72efc9c6e51e30897c` |
| `check_gauge_first_dec12.py` | `523743a8f8cbfe7e60379da7fd44007fa76d9dc3` |
| `hard_fiber_dec12.md` | `03fc274f4e174b96c306698c15b31380e65e22d1` |
| `product_wick_dec12.md` | `abc52034aa9f1a8dc47c0311f71a4a1e8cd053d2` |
| `wilson/inputs/04_exact_blocking.md` | `e002bf79664cbee709479407f7ae9a9728935fc1` |
| `../overlap_adjoint_20261205/uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `gevrey_collar_and_pair_source.md` | `8f12de5097acfbc962615203d52d9a272d237e57` |
| `../overlap_adjoint_20261205/overlap334-gap-review.md` | `1b396bd3aaa4aadceb57264674a95232204ae472` |
| `../overlap_adjoint_20261205/gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `../overlap_even_remainder_20261210/uniform_even_coupling_remainder.md` | `53376ad07a14fd4da4136cc5ba07044273839811` |

The four source blobs cited at [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/de23034a2fc588a3162b9f4f00da24f0eed106bc) matched. The geometry and Wick inputs agree with [the corrected fiber](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/8bb53b9cfd3078a541faacdca5034b9fb439f563) and [the corrected product calculation](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/30a82b11f688dd8cb36cfd8ebcd6b8c31ba2a881). I checked the supplied copies of the [historical overlap inputs](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/1d383577891aae0fb515c86c5817da9657528b94/n1/research/openai_november_reproduction_20261201/overlap) by Git blob.

| Supplied source | Git blob |
|---|---|
| `GUARDED_CHUNK_NETWORK_EXPANSION.md` | `076f60f1139c421823687f582f4d9afa046122e6` |
| `EXACT_FIRST_COMPACT_REAL_COEFFICIENT_GAS.md` | `2ab2e6d9431211000d31f548f6ea59e127593e75` |
| `REAL_COARSE_JETS_OF_COMPACT_COEFFICIENT_GAS.md` | `bc584e9c0b2b13110dc5350ff4b01bfa2c514103` |
| `C04_FULL_SOURCE_SCHUR_AND_ROOTED_NORM.md` | `8497573c13a93bec3cfa5aca769949ec03b0c01f` |

## Fields and normalization

Repeated ternary blocking gives $c_b=(1-b^{-1})/2$ from $c_{3b}=(1+c_b)/3$, with kernel scalar $c_b^{6V_b}$ on both routes. The two quadratic exponents carry the same route sign. The rotated fine variables have unit Berezin Jacobian. In these coordinates the retained average follows the actual nested paths, while noninvariant insertions retain the frame variables. The exponent left inside the product integral is exactly $\mathcal A(U)-\mathcal A(U_*)+\eta^T F_\omega(U)\lambda$.

The $N_f=3(b^4-1)V_b$ free links give $3N_f$ real variables. The change $u=gT_J\phi$ against a standard Gaussian produces $(2\pi g^2)^{3N_f/2}\det T_J$. For the overlap gauge law every fine face supplies the additional constant $e^\beta$, hence $e^{6\beta V}$. The Wilson hopping conversion and its source multiplier remain explicit outside the canonical formula. No fine Pfaffian has yet been extracted.

## Two support sets and compact extensions

At fixed terminal links, disjoint $X$ supports have independent Gaussian and frame variables. Overlap of the larger $Y$ sets is harmless because their shared link arguments are fixed. Products take unions in both labels. The weight at $Y$ is submultiplicative and is absent from the tree incidence counts.

The Gevrey bound for the basic bump follows on the radius-$t/2$ disk from Cauchy and $\operatorname{Re}(1/z)\ge2/(9t)$. The real convolution for the collar differentiates only a compact Haar integral. Smooth cutoffs with the indicated derivative bounds and finite analytic words give some finite order $p$. Integrating the Fourier coefficient by parts in a largest frequency coordinate gives decay $Ce^{-c|l|_\infty^{1/p}}$. After the split at $R=O(1+\log(2+|l|_\infty))$, the long phase exponential costs at most $e$. The short phase has unit modulus and its positive jets grow polynomially at fixed order. The ball cost is bounded by $\exp[C(1+\log(2+|l|_\infty))^4]$. Their product with the Fourier decay is summable. This supplies true link functions with their specified compact extensions.

For regrouping, the short sum has supremum at most the supremum of the complete function plus $M_0e^{-aR/2}$. Taking $R$ first and $d$ second makes its weighted cost arbitrarily close to the desired bound. Applying this to the divided difference preserves a small factor $|g|$. The larger balls alter only $Y$. At the end, a root displaced from an $X$ anchor costs $e^{-d\,\mathrm{dist}(x,y)/2}$ upon halving $d$. Its sum over the four-dimensional grid is uniform.

## Support, cuts and the rough estimate

The extra cutoff is one on the joint Haar support by the inverse whitening bound. Wherever the inserted product is nonzero, the clipping of $g\phi$ is idle. Thus the natural Haar zeros and collar zeros continue to enforce the exact compact measure. The onsite quadratic, Gaussian change of variables and Hessian subtractions retain their original arguments. Equation (4) equals one at zero displacement throughout the extension. On the cap its denominator is the actual stationary collar.

For a centered scalar atom $P$, the vanishing of its value and first derivative gives (5) at fixed $y$, even if $y$ depends on $g$. The unclipped region near $g=0$ gives the correct quadratic subtraction. Differentiating the integral at fixed $\phi$ costs only polynomial envelopes. On the good support the third-order remainder costs $C_J|g|r^3$ and the local density deviations cost $C_J|g|r$.

For each rough log $A=A_0+A_1$, the cost of replacing the short exponential by the full one at a common link tuple and then bounding the tail exponential separately is at most

$$
 \exp[2\epsilon(1+\|\phi_X\|^2)] .
$$

All short exponentials of one component stay together until the simultaneous precision bound is applied. Any assignment on their dependency union admits a common compact completion. The precision estimate is uniform in that completion. The summed quadratic loss is at most $2\epsilon D_J\|\phi\|^2$, which fits the stated slack. Taking independent suprema of the favorable quadratic terms first could destroy this argument.

After extracting $p^{N_f}$ each coordinate has the normalized good alternative and the bad restriction divided by $p$. A bad core determines all incident finite factors. Other finite deviations avoid the core and may meet its union. Long deviations remain unrestricted. Grouping intersecting integration supports and reversing this grouping recovers precisely the choices of core and deviations. The products are even, so the grouping preserves exterior signs. At remaining precision $\lambda$ the bad restriction keeps $\exp[-\lambda r^2m/4]$ for $m$ bad coordinates. Integrating the other half gives $(2/\lambda)^{3|X_C|/2}$ and the normalization costs at most $2^{|X_C|}$. This proves (7) with the free-link multiplicity included.

## Constants, derivatives and event tags

The collar bounds $1/2\le H^2\le49$ give $0\le 1-H^2/64\le127/128$. Equation (6) has the required prefactor $H/8$. Choose the chunk length before the whitening range. The entry cutoff is idle on the entire admitted support. The scalar row count is at most $12(4N+1)^4$ for a chunk of length $N$. At $\sigma=c(1+J)^{-4}$ the expanded $X$ balls cost at most two. Regrouping at sufficiently small $d$ yields the stated row and column bound $1/4$. Rooting at a chosen factor uses at most $C(1+J)^4$ possible anchors. The position count is absorbed in the tail $C(1+J)^4 2^{-l}$.

With $l=\lceil C_1\log(2+J)\rceil$, one may take $C_1\log 2>8$ to beat the order of $\delta=\sigma/4$. Incidence and the short-support union size grow at most polynomially in $J$. Short fermion exponent costs are summed at the bad anchor. A sufficiently high fixed polynomial for $r^2$ beats the walk count and remaining rough costs. The residual quadratic still decays exponentially in $J$ after paying this polynomial. One can then fix $J,l,r$, choose the source radii and decrease $g_0$. The five unmarked budgets sum to at most $5\delta/16<\delta/2$. The choices of $Y$ tolerances and $d$ can realize these bounds without changing $X$.

Through real orders $(k,2)$ at most $k+2$ occurrences receive derivatives. Marked chunks cost a fixed polynomial in the number of positions times geometric decay. Polynomial Gaussian losses at these positions fit a single reserved part of the rough precision even if they touch the same core. Good coordinates cost a bounded factor per marked occurrence. The fluctuating collar and Haar derivatives act on the factors directly. Shrinking positive mark radii gives room for both rooted tree sums. The rough indicators have no coupling or link dependence in this differentiation.

The stationary cutoff for an event tag stops at chord $3\epsilon/8$ and the fluctuating tag is zero through $\epsilon/2$. The difference forces at least one local $|g\phi_e|\ge\gamma$ by the finite word and row bounds. This implication holds on all extended tuples. Multiplying the representation by the common threshold indicator preserves all real link jets. The tagged estimate takes no coupling derivatives. Distinct input tags have at most $D'_J$ incidences per argument. Their radius costs at most $\exp[(cD'_J/\gamma^2)\sum_{e\ \mathrm{bad}}|\phi_e|^2]$, paid by the stated reserve. Repetitions in the logarithm are paid in each polymer occurrence. At unit radii the nonconstant tag series gains $e^{-c/g^2}$.

## Endpoint and independent tests

At $g=0$, recombining the measure alternatives gives the residual Gaussian and the full frame average. The exact identity $1+K_J=T_J^T B_fT_J$ yields $\det T_J/\sqrt{\det(1+K_J)}=(\det B_f)^{-1/2}$. The source-free body is positive on the physical cap. Reflection $\phi\mapsto-\phi$ fixes the reduced gas under $g\mapsto-g$ at fixed mass and raw rows. Integrating the uniformly bounded second derivative gives (9) and the factor $g^2/2$ in the norm estimate. Only the reduced gas is differentiated at zero.

I piped the checker from both revisions through `python3 -I -B -`. All 3,708 assertions passed with 101 polymers and 118 families. Independent exact tests gave the following results.

* Four two-state variables on three sites with good probability $2/3$, one shared external link argument, two event tags and one unrestricted long factor produced 723 polymers and 958 disjoint families. All eight direct and expanded partition comparisons agreed. Twenty logarithmic coefficients through degree ten checked repeated tags.
* There were 132 mixed derivative checks of the integral remainder, 516 subset precision checks at a common parameter and 1,057 forced-tag incidence checks.
* Averaging the three-color adjoint action of the quaternion group retained a nonzero degree-six left-source term despite a zero mean row. All eight subset coefficients agreed.

The finite fixtures check identities. The full gauge fiber is integrated over a small terminal field. Rough terminal fields in the physical vacuum, critical Wilson tuning and bounds uniform in depth remain open.

Signed by `/root/overlap_review`, OpenAI Codex, distinct internal AI technical reviewer under Li Botao.
