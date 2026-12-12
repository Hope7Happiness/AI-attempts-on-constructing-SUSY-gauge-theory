# Independent AI technical review of Wilson Ward spectral estimates

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana · C14, C18 and B08 source interfaces.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(8) for $3\mid N$, $N\ge36$, $t=N/3$, $g^2=1/\log N$, $\beta=4\log N$ and $|m|\le1/2592$. The lower bound (2) holds at each fixed $\epsilon>0$ uniformly on this cap. The logarithmic and vanishing relative limits (3) require $m_N\to0$. The result leaves open the sign at the negative endpoint, a lower bound for $|\widehat\delta|$ and the critical or small-residual mass condition.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/5c88ed7a9c493fd699a8a9493cc877a9376e79af) `5c88ed7a9c493fd699a8a9493cc877a9376e79af` has sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/30ff0933db1c2f6d78970fee6d571e58189da144) `30ff0933db1c2f6d78970fee6d571e58189da144`. Only the first two files below were added. The next six are previously reviewed suppliers. The remaining entries agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/4e13758411b0e111875feb77b2c05c567aabdb09) `4e13758411b0e111875feb77b2c05c567aabdb09`. I compared `git ls-tree` and `git hash-object` relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `wilson_ward_spectrum_dec12.md` | `97f6c47e5794e30a89ba47fc406adecfbc8832a6` |
| `check_wilson_ward_spectrum_dec12.py` | `3a1ea52a7f45bf59bcdf61877b0a20ad064a8054` |
| `wilson_sheet_limit_dec12.md` | `4a02a828eed4a2d5f9a73ab9516ac700cc98cc26` |
| `wilson_odd_spectrum_dec12.md` | `1636635cdf20454b26a61d527e62a8ed91c01581` |
| `wilson_all_periods_dec12.md` | `8440d56b7047d69a404e39a63de49972ff562650` |
| `wilson_slice_limit_dec12.md` | `f3c7dcc0c2942c6a53b9fbcdb10d286c8c4a0ea5` |
| `wilson_patch_limit_dec12.md` | `626607a1cbf3dc60934ca61aba658e8ec6a4ce16` |
| `wilson_fock_limit_dec12.md` | `f16b0bda11775e81fbec2a49f78dcd4f758888c7` |
| `wilson_mixed_moments_dec12.md` | `aba50ca419663d79fbac18cbc42ea8bcfc620948` |
| `wilson_kinetic_transport_dec12.md` | `638320f46db1e1318213e67d8cd290322bcb3a58` |
| `wilson_pointwise_contacts_dec12.md` | `331a0442da9136c7ff1f396ff487ad2bb89d8a99` |
| `wilson_thermal_tails_dec12.md` | `bdd92061d8a44a6f38bc55222cb440319b45cd2e` |
| `wilson_clifford_static_dec12.md` | `4bd4ee937c973d8279bdb4117bc687c3f00004b0` |
| `../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `../november_majorana_transfer_20261201/signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` |
| `../team_20261124/c14/canonical_source_metric_20261125/proof.md` | `91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9` |
| `../wilson_physical_flux_current/screening.md` | `b94a1c81f6fa372c762f1f9b66c21eb205e77c36` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` |
| `../stage41_physical_20261125/mass/physical_ward_reflection_and_spectrum.md` | `559730c22753e2559903b381b06d4f3cdb5af2f7` |
| `wilson_1212/README.md` | `35bc4641bc7d7274a3780ebf60c6cb26e8c2ce7c` |
| `../wilson_temporal_clover_sources/README.md` | `3b7dba0c5327349111559c0e0d488c220c8fbc9e` |
| `../wilson_temporal_clover_sources/operator_review.md` | `8b39b2633a2854968a06460b5e56ed7c710c90ba` |
| `../continuum_20261124/all_slab_majorana_transfer.md` | `e43f6139774cd87ca54f764fa8f9705667c8726c` |

I also retrieved both historical files at the exact linked commits from GitHub. Recomputing the Git hashes of the returned contents gave the following matches.

* [Complete current (1), (2), (16)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/7e9f165bab5eae628409d158ba6c9ec9f38cc2ce/n1/research/cliff40_20261126/15/b08_complete_current_20261128/normalization/actual_current_logarithmic_normalization.md), commit `7e9f165bab5eae628409d158ba6c9ec9f38cc2ce`, blob `6ddfebdf8bf9503cf610cc08bca8af00546bdbca`.
* [Declared family and products (1)–(3)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/9942eea8a4cdf52620a997b54ae41ccb4e47ddd1/n1/research/cliff40_20261126/15/b08_bv_current_defect_20261201/mass/complete_heavy_mass_polynomial_margin.md), commit `9942eea8a4cdf52620a997b54ae41ccb4e47ddd1`, blob `0178745115361ae7ba320b086b4eeb1d8d71af35`.

## Full source normalization and the two readouts

Translation invariance makes the double spatial sum with both coefficients $N^{-3/2}$ equal to the unrestricted sink sum against the probe at zero. Each displacement occurs $N^3$ times. Restoring the canonical field factors multiplies the pairing by $g^2$. With $B=vF$, $R_\alpha=B^{1/2}W_\alpha B^{-1/2}$ and $T'=B^{1/2}KB^{1/2}$,

$$
 gN^{3/2}T'R_\alpha T'
 =B^{1/2}K\bigl(gN^{3/2}BW_\alpha\bigr)KB^{1/2}=T_{\chi_\alpha}.
$$

The middle electric mark has coefficient $g/(2\sqrt\beta)=1/\beta$ on both compositions of the endpoint derivative with the coherent density. The magnetic mark retains the four leaves. These are precisely the operators in complete current (1). The adjoint relation (2) there follows with the temporal-diagonal spinor frame. The electric curvature sign cancels the extra sign from its Clifford matrix.

In complete current (16), writing $\lambda_i$ for transfer eigenvalues, the two-step squared weight becomes

$$
 \lambda_i^{t-2}\lambda_j^{N-t-2}\,
                 g^2N^3(\lambda_i\lambda_j)^2
 =g^2N^3\lambda_i^t\lambda_j^{N-t}.
$$

To check the sign independently, collect the four entries $(R_\alpha)_{ij}$ in the column $R_{ij}$. Then $R_{ij}=(-C\gamma_0)\overline{R_{ji}}$. Putting the origin probe ahead of the positive-time sink in coherent transfer order exchanges two odd insertions. Its minus sign gives the pairwise readouts

$$
 -R_{ij}^{T} C R_{ji}=R_{ji}^\dagger\gamma_0 R_{ji},\qquad
 -R_{ij}^{T} C\gamma_0 R_{ji}=\|R_{ji}\|^2=\|R_{ij}\|^2 .
$$

The first form is bounded in modulus by the second. Exchanging the two spectral indices in the square and dividing by $N^3Z_N g^2$ gives precisely the integral in (4) since $w_i r^t=(w_i+w_j)r^t/(1+r^N)$. This works at every fixed admissible shift. Taking the centered difference before absolute values inserts $\sinh(\log r)$ for this order, proving (6).

## Uniform support near the threshold

The free dispersion gives $E_m(0)=|\log(1+m)|=E_*$. In Fock limit (5), subtracting $\cosh E_*$ from $\cosh E_m(k)$ leaves a nonnegative expression. Indeed the coefficient of the sum of $1-\cos k_i$ in the numerator with denominator $2H(k)(1+m)$ is $2(1+m)^2-m^2>0$, and the pair products have positive coefficient. The two-particle energy thus has infimum $E_*$ at total spatial momentum zero.

Take the axis point $(0,0,q)$ and the first transverse polarization, $0<q<\pi$. In plane $31$ the factor $(e^{iq}-1)(1+e^{-iq})/2=i\sin q$. In plane $01$ the two bonds have identical phase. Multiplying both amplitudes by $\sqrt h$ gives the full spin matrix

$$
 \frac{h}{2}\gamma_0\gamma_1+i\sin q\,\gamma_3\gamma_1.
$$

Its Gram matrix is $(h^2/4+\sin^2 q)1+ih\sin q\,\gamma_0\gamma_3$. Since $i\gamma_0\gamma_3$ is a Hermitian involution of trace zero, the squared singular values are $(h/2\pm\sin q)^2$, each twice. Their lower value is strictly positive by $h^2/4-\sin^2 q=a^2/2$. The full coherent square matrix has Gram matrix $H(-k)^{-1}1$. The rank-two annihilation projection retains squared norm $2/H(-k)$. Restoring $1/\sqrt h$ gives the lower bound after (5), including the electric–magnetic interference.

Joint continuity of the energies allows one fixed $q$ with $\omega+E_m<E_*+\epsilon/2$ throughout the cap. At this nonzero point the row bound has a positive minimum in $m$. The full integrand and energies are continuous on a sufficiently small common closed ball avoiding zero. Shrinking that ball leaves positive volume, the strict upper energy bound, and a positive lower energy bound $b$. The two ramps of Section 3 give a compact family of continuous functions of $r/(1+r)$ by continuity in $m$. A finite uniform net and bounded masses justify using this family in the sheet comparison. The resulting common positive mass on $b/2\le-\log r\le E_*+\epsilon$ contributes at least half that mass times $e^{-t(E_*+\epsilon)}$ to (4). This proves (2) without testing a shrinking window.

## Relative and determinant estimates

For $x=\log r$ and $t=N/3$, the positive weight is bounded by $e^{-t|x|}$. On $|x|>E_*+2\epsilon$, multiplying by $|\sinh x|^j$ costs at most $e^{j|x|}$. After division by (2) the exponential is bounded by

$$
 \exp\big[-(t-j)(E_*+2\epsilon)+t(E_*+\epsilon)\big]
 =\exp\big[-t\epsilon+j(E_*+2\epsilon)\big].
$$

On the complementary interval use (4) directly. This proves (7). Taking the upper limit first at fixed $\epsilon$ gives a cap-uniform upper error tending to zero as $\epsilon$ decreases. For $m_N\to0$ this yields the relative part of (3). The logarithmic limit follows by dividing the logarithm of (2) by $N$ and using (1) for the upper bound.

The two spinor traces exchange under left multiplication of the sink by $\gamma_0$. Therefore $s_1=\partial_0^c c_2-2\tau_1$ and $s_2=\partial_0^c c_1-2\tau_2$. The original independently integrated products give

$$
 \frac{P}{Z_N^2}=(\partial_0^c c_1)\tau_1-(\partial_0^c c_2)\tau_2,
 \qquad
 \frac{\widehat\delta}{Z_N^2}=c_1\tau_2-c_2\tau_1 .
$$

The two mixing products cancel in the first identity. The sheet estimate at smaller gap $N/3$ gives $c_i/g^2\to0$, $N s_i/g^2\to0$ and $N\tau_i/g^2\to0$, hence both scaled products in (1). Equation (7) at order one and $|c_1|\le c_2$ give (8) even if the mixing column vanishes.

## Checks executed

All **33,205** submitted assertions passed. My additional exact calculations passed **9,411** assertions.

* **4,384** used complex reflection-related odd spinor columns at periods 36, 39, 45, 66, 93 and 120. They checked the two-step norm, odd order, both traces, winding, differences through order seven, sink mixing and the two oriented determinants.
* **1,656** checked the symbolic interference matrix and exact projected spinor traces at eleven axis points with $\tan(q/2)$ from $1$ to $10^{-6}$, for seven masses including both cap endpoints and zero.
* **2,775** tested positive symmetric ratio measures with a specified threshold contribution and both tails at five periods. Exact rational values of $e^\epsilon$ give algebraic tests of (7) through order eight.
* **596** used noncommuting density and derivative matrices, three spatial directions and three rational couplings. Both derivative placements and the adjoint of the complete scaled mark agreed for all four outputs.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
