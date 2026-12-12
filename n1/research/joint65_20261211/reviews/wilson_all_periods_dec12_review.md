# Independent AI technical review of Wilson estimates on every thermal period

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana · C14 with C18 and current interfaces.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(10) under the stated hypotheses. The exponential moments hold on every integer side $N\ge36$, $4\le\beta\le B_0\log N$, real $m\in J\Subset(-1,\infty)$. The two asymptotic second moments require $\beta\to\infty$ in that domain. The mixed moments, kinetic transport and pointwise contact bounds extend with their original support and degree restrictions. The proof leaves Ward mass selection, growing insertion rosters and continuum renormalization open.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/4d01fefe00c6e817c8ac07ce44c0dd16299f33eb) `4d01fefe00c6e817c8ac07ce44c0dd16299f33eb` has sole parent [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/4e13758411b0e111875feb77b2c05c567aabdb09) `4e13758411b0e111875feb77b2c05c567aabdb09`. Only the first two files below were added. I compared `git ls-tree` and `git hash-object` relative to `n1/research/joint65_20261211/`. I also checked that the change from the first draft `5aad20a0789ffaa5f52fc7fd78a067b0700904d0` specifies the correct rectangular surface estimate and seam comparison, with the checker unchanged.

| File | Git blob |
|---|---|
| `wilson_all_periods_dec12.md` | `8440d56b7047d69a404e39a63de49972ff562650` |
| `check_wilson_all_periods_dec12.py` | `68be1838464ff6d03507087c725ae4f53572ec23` |
| `wilson_thermal_tails_dec12.md` | `bdd92061d8a44a6f38bc55222cb440319b45cd2e` |
| `signed_surface_dec12.md` | `57d14e93a5474be5fd5cf7591344fdd4e6ce8c2f` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `signed_clover_contact_dec12.md` | `f566f9ef90c558fc077c7107b8b479861d59cf65` |
| `electric_thermal_law_dec12.md` | `8c04257a1db4009561a18ff25846855a63fec957` |
| `creutz_response_dec12.md` | `a9e8d13e15d12ecf0e5cbad2e574240345787795` |
| `wilson_mixed_moments_dec12.md` | `aba50ca419663d79fbac18cbc42ea8bcfc620948` |
| `wilson_kinetic_transport_dec12.md` | `638320f46db1e1318213e67d8cd290322bcb3a58` |
| `wilson_pointwise_contacts_dec12.md` | `331a0442da9136c7ff1f396ff487ad2bb89d8a99` |
| `wilson_static_frames_dec12.md` | `50a8bd4ef4273842443377c63415e876332d9eaf` |
| `../wilson_physical_flux_current/screening.md` | `b94a1c81f6fa372c762f1f9b66c21eb205e77c36` |
| `../wilson_signed_electric_flux/README.md` | `a05dd65782d515e86dafe15a0d18e70575f8b251` |
| `../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `../november_majorana_transfer_20261201/signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` |
| `../team_20261124/c14/canonical_source_metric_20261125/proof.md` | `91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9` |
| `../wilson_temporal_clover_sources/chessboard_review.md` | `ef236c2a48934eee5ab0c626a53b3e62c9bc5ff0` |
| `../wilson_spin_winding/operator_review.md` | `2880005bec5bd35c38bcb65a043be021f2619e9f` |

## Odd periods, signs and cuts

The negative Majorana exponent, division by $\operatorname{Pf}(C)$, normalized Haar measure and full temporal holonomy agree with the canonical transfer. Its source theorem gives ordinary trace for antiperiodic time and a single fermion parity $\Pi$ for periodic time at every integer length. A moved seam changes signs on twelve Majorana coordinates at a site. Its Jacobian is one. The proper spin rotation preserves $C$, and exchanging entire site blocks is even. The normalization per slice to the power of the period is independent of the chosen axis. The spatial signs still enter the other three shifts after an axis change.

With $n=2\lfloor N/8\rfloor$ there are $N-4n$ lengths five and $5n-N$ lengths four. Both counts are nonnegative and sum to the even integer $n$. There are $M=Nn^3$ marks. For the sum $H$ of commuting single-layer projections the logarithmic derivative in $y$ at zero is

$$
 \frac{N\operatorname{Tr}(H T_*^N)}{Z_1}=N n^3P_{\rm ev}.
$$

Right imaginary shifts are unitary in the Schatten expression for $Z_1(t)$, giving (3) with $y=\log(1+t)$. Each spatial projection commutes with the full spatial density $B$ and each bond-label projection commutes with the convolution $K$. Hence expansion over all subsets is exact with the physical Gauss restriction and holonomy. For a label set $S$, $|k_S|\le p_\beta(S)$ follows termwise from the character dimension bound. The ratio to the unmarked kernel is real, central, inversion invariant and bounded at fixed cutoff.

In a spatial transfer direction all affected vertices are strictly interior to the chosen slab. Marks that cross a step are scalar functions of its two endpoints. Reversal takes the adjoint. Hölder with $\|\Pi\|=1$ bounds the modulus by the product of the $n$ Schatten $n$-norms. Each powered norm is the ordinary trace of $(A_j^\dagger A_j)^{n/2}$, with period $nd_j$ and antiperiodic spin in that axis. This uses evenness of $n$ only. The other axes retain their spin conditions. No positivity of an unequal pair of half cylinders is needed.

In original time the spatial-mark word consists of self-adjoint $K^{1/2}B_iK^{1/2}$ factors. The crossing-mark word consists of $B^{1/2}K_iB^{1/2}$ factors. Cutting only the unmarked halves preserves every marked slice or transition, even for adjacent placements across the seam. Adjoint reversal permutes all $d_j$ placements bijectively. The initial temporal trace and the final replicated temporal trace are both ordinary.

## Weighted volumes and tails

A cell $b$ with axis lengths $d_{b,i}$ has $k_b\le5$ selected placements and replicated volume $V_b=n^4\prod_{i\ \mathrm{axes}}d_{b,i}$. Factoring the sums over the four original slab lists gives

$$
 n^{-4}\sum_{b\ \mathrm{cells}}V_b=N^4,\qquad
 n^{-4}\sum_{b\ \mathrm{cells}}\frac{V_b}{n d_{b,i}}=N^3
 \quad\text{for each axis }i .
$$

Thus the bulk pressure cancels exactly. The four surface terms in the signed surface estimate (3) cost $O_J(N^3)$ in total. Its single logarithmic term costs $O(\log(1+\beta))$. The original seam comparison (1) costs at most $72N^3/(1+m)$. This gives a single $O_{J,B_0}(N^3)$ loss before dividing by $M\ge N^4/125$.

Each nonempty cell has $k_b n^4$ distinct marked faces. In a transverse spatial axis the offsets alternate between one and $d-1$, so the minimum spacing is two, including the periodic join. Translating a removed crossing face forward there finds an intact opposite face. The four lateral orientations are retained as well. The ordered five-face disk, unitarity and Cauchy–Schwarz charge each missing deficit to five times the sum of the intact deficits. Each intact face is used at most twice, including consecutive times. This leaves at least $1/11$ of the action. For spatial indicators half the action suffices.

The pure comparison uses the multiplier factor $11^{3/2}$ once per plaquette, giving $11^{9V_b}$. The signed volume bounds apply to the replicated rectangle for every $m\in J$. After taking the root, charge the cost $\exp[(D_J+9\log11)5^4]$ once per selected mark, since $V_b/n^4\le5^4$ and $k_b\ge1$ there. The factors $p^{k_b}$ multiply to $p^{|A|}$. Summation over subsets gives (5).

For $t=1$ the $1/N$ loss is absorbed through $2\beta$ for the spatial event and through $A\beta$ for bond labels. Beyond that threshold the screening proof uses integer temporal periods at least three and tiles of two or three sites for odd spatial sides. Cutting each bond costs at most $12/(1+\min J)$ in log Fock comparison by the canonical two-row metric and the contraction of each reduced shift. The remaining singlet replacement and kinetic cost estimates are independent of mass. This closes both exponential tails uniformly.

## Absolute comparison and the two derivatives

The same-mass comparison uses an even auxiliary side of order $\beta^{1/10}$ for sufficiently large $\beta$. Passage back to $N$ uses only the signed and pure rectangular pressure estimates and the shifted free momentum grid. The temporal gap $\pi/N$ persists at odd $N$. All errors in (6) fit $O_J(\beta^{-1/10})$ on the stated running family.

At fixed spatial links the two-row norm controls the derivative of the entire Fock density relative to itself. Integrating the quadratic form inequality gives (7) by operator monotonicity of log. The holonomy is unitary in the coherent trace and independent spatial frames preserve each density norm. The translated trees charge at most $12R V_s$ face interchanges per slice in total, with $R=\lfloor\beta^{1/4}\rfloor$ and $V_s=N^3$. Averaging and applying Cauchy–Schwarz on the energy shell gives a log cost per site bounded by

$$
 \frac{6\log 2}{N}+C_{J,A}\left(R^{-1}+R/\sqrt\beta\right)
 =O_{J,A}(\beta^{-1/4}).
$$

The flat trace dominates $\|F_0\|^N$, proving (9). The omitted shell can pay the tilt, the absolute Pfaffian bound and denominator comparison by choosing its energy constant large. On the shell (6) and (9) both cost $O_J(V\eta)$, where $\eta=(1+\log\beta)/\lfloor\beta^{1/12}\rfloor$.

The open-box proof uses variable intervals, retaining each fixed patch and its paths with translation fraction $1-O(1/L)$ for $L=\lfloor\beta^{1/12}\rfloor$. Restriction to internal face coordinates maps the periodic curl range onto the direct sum of open ranges. Its intersection with the embedded open range has codimension bounded by the number of discarded rows in each range. Hence the difference of the two projections has trace norm $O(V/L)$. The retained quadratic matrix has bounded norm. The centered log determinant costs $O(Vs^2+V/L)$ and the bad-box estimate absorbs the discarded alternatives box by box. This proves (10) without a ternary divisibility requirement.

The periodic one-color curl rank is $3(V-1)$. The three-color half-energy mean per oriented face is $\mu=3(V-1)/(4V)$. The spatial derivative uses convexity of the physical transfer tilt at both signs of $\sqrt\eta$. For the temporal orientation the kinetic multiplier tilt uses $s=1-e^h$. The truncated multiplier is dominated by the sum of the original and perturbed multipliers, summable with multiplicities. The Bessel estimate and (1) then give, for $c_l=l+3/2$ and $\phi_{c_l}=\sqrt{\beta^2+c_l^2}-\beta$,

$$
 h\left[\mathbb E_Q\phi_{c_l}-3/2+\mu\right]
 \le C_J(\eta+h^2+|h|/\sqrt\beta).
$$

Taking $h=\pm\sqrt\eta$ yields $3/4+O_J(\sqrt\eta)$ for the mean of $\phi_{c_l}$. Its difference from $c_l^2/(2\beta)$ costs $O_J(\beta^{-1})$ by the fourth moment. Replacing $c_l^2$ by $l(l+2)$ costs $O_J(\beta^{-1/2})$ after scaling. This checks the $3/2$ in (2).

## Downstream scope

The mixed interpolation starts from the two marginal moments. The kinetic replacement uses their physical tail on the output, with a general fraction of $N$ in the Schatten exponent. The static comparison already admits arbitrary integer periods. The two-interval proof uses the larger unmarked gap of length at least $(N-s_1-s_2)/2$ for widths $s_1,s_2$. The required inequality $a\ge N/4$ holds for $N\ge2(s_1+s_2)$ without requiring equality. The smaller finite cases use compactness and positive partition. No other parity assumption enters these three extensions. The full joint Gaussian limits on a special sequence are outside the claim reviewed here.

## Checks executed

All **26,503** submitted assertions passed on the corrected pin. I separately ran **8,277** exact assertions.

* **252** compared recursive Berezin Pfaffians of paired two-mode coherent chains with their even and odd occupation traces at 18 periods from three through 65. Noncommuting slice matrices, identity or quarter-turn holonomy, both spin signs and a moved seam were included.
* **6,208** tested all sides 36 through 67 with two noncommuting transfer models for each placement type. Full tilt polynomials, derivatives, seam-adjacent subsets, reflected products and the integer-powered Hölder inequality with and without parity agreed. The crossing projection had negative off-diagonal entries in the configuration basis.
* **1,817** checked full replicated crossing sets at eight and ten slabs, temporal assignment and surface counting through side 126, and 266 Bessel parameter pairs. Positive rational power-series partial sums with geometric remainder bounds enclosed the adjacent ratios for the derivative tests.

The finite probes test the transfer algebra and constants. The uniform estimates use the analytic suppliers above.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
