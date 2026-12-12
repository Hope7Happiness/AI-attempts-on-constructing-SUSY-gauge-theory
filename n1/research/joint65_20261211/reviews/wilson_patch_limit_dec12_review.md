# Independent AI technical review of the signed Wilson spacetime patch limit

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana · C14 with C18 and current interfaces.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(10) for the stated fixed gauge-invariant polynomials of bounded degree, support diameter and coefficients, with the **whole product** in a time interval of bounded lattice width. The error is absolute and uniform in placements and $m\in J\Subset(-1,\infty)$ on the all-period family as $\beta\to\infty$. The proof includes temporal coincidences and repetitions. It leaves growing time separation in the interacting trace, relative decay, Ward mass selection and continuum normalization open.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/871e55e5485584950c62382a0ef690c997978b81) `871e55e5485584950c62382a0ef690c997978b81` has sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/9e455e2e567f9afe4a45af68665d32a9b0cc72b0) `9e455e2e567f9afe4a45af68665d32a9b0cc72b0`. Only the first two files were added. The following six files are the ordered slice, Fock and all-period suppliers. All remaining listed files agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/4e13758411b0e111875feb77b2c05c567aabdb09) `4e13758411b0e111875feb77b2c05c567aabdb09`. I checked `git ls-tree` and `git hash-object` relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `wilson_patch_limit_dec12.md` | `626607a1cbf3dc60934ca61aba658e8ec6a4ce16` |
| `check_wilson_patch_limit_dec12.py` | `901ce2b8c1190d0335175e0289399e4feaaa58bc` |
| `wilson_slice_limit_dec12.md` | `f3c7dcc0c2942c6a53b9fbcdb10d286c8c4a0ea5` |
| `check_wilson_slice_limit_dec12.py` | `92d629273a23424a4a3a75d0a19c78a5b8fd5ff3` |
| `wilson_fock_limit_dec12.md` | `f16b0bda11775e81fbec2a49f78dcd4f758888c7` |
| `check_wilson_fock_limit_dec12.py` | `81168e099d94511335f444baae5c461890c4ad4d` |
| `wilson_all_periods_dec12.md` | `8440d56b7047d69a404e39a63de49972ff562650` |
| `check_wilson_all_periods_dec12.py` | `68be1838464ff6d03507087c725ae4f53572ec23` |
| `wilson_thermal_tails_dec12.md` | `bdd92061d8a44a6f38bc55222cb440319b45cd2e` |
| `signed_surface_dec12.md` | `57d14e93a5474be5fd5cf7591344fdd4e6ce8c2f` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `wilson_mixed_moments_dec12.md` | `aba50ca419663d79fbac18cbc42ea8bcfc620948` |
| `../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `../november_majorana_transfer_20261201/signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` |
| `../team_20261124/c14/canonical_source_metric_20261125/proof.md` | `91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9` |
| `wilson_clifford_static_dec12.md` | `4bd4ee937c973d8279bdb4117bc687c3f00004b0` |
| `wilson_pointwise_contacts_dec12.md` | `331a0442da9136c7ff1f396ff487ad2bb89d8a99` |
| `wilson_kinetic_transport_dec12.md` | `638320f46db1e1318213e67d8cd290322bcb3a58` |
| `wilson_static_frames_dec12.md` | `50a8bd4ef4273842443377c63415e876332d9eaf` |
| `../wilson_physical_flux_current/ward_compression.md` | `ff8145f7bf99f077c344e5e0376721b78376ed99` |
| `../wilson_physical_flux_current/screening.md` | `b94a1c81f6fa372c762f1f9b66c21eb205e77c36` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` |
| `seventy_1212/wilson/README.md` | `5543ea40d2d18b003196af2e14a6cbd082c1d408` |

## Ordered reduction

Moving the fermionic seam outside the interval multiplies each affected odd row by its continuation sign and preserves the twelve-variable site Jacobian. Temporal gauge keeps the exterior holonomy. Static indices through internal gaps are transmitted unchanged. The open components must retain the joint static invariance until contracted. The static comparison applies since each bounded original gauge singlet has even sum of doubled spins across a cut, and added derivative legs carry integer spin. The full coincident coherent map puts annihilators on the left and creators on the right of the density, with the original permutation signs.

For $L=K^{1/2}$, $B=vF$ and $T=LBL$, use the kinetic replacement on the first two marked slices with the long neutral power to the left. For one endpoint component and with its scalar powers understood, the retained term is

$$
 T^{a+1}L\,\mathcal P(Wu_\alpha)v_\alpha C_2L
 =T^{a+1}LB
   \left[B^{-1}\mathcal P(Wu_\alpha)v_\alpha B\right](B^{-1}C_2)L .
$$

Thus (4) has the correct order. Multiplication by $u_\alpha$ is on the **right** of the incoming differential operator. Derivatives still act on the subsequent multipliers. Summing these terms and eliminating $s-1$ gaps leaves $T^{N-1}LBWL$ in the trace. The normalized reading is $\Phi(W)$.

At each step the inherited crude Schatten costs are polynomial in $\beta$ with fixed exponents before the next truncation. The tail of the incoming path series is exponentially small in the length cutoff. Choose $D$ first for the cutoff $D\log\beta$, then the kinetic error exponent above the crude costs including $\beta^{h/2}$, then the expansion order. The common active list includes all endpoints of every subtraction. The neutral gap begins at $N-s$ and only grows. The estimates use a bounded number of replacements. No static ratio is exponentiated over a growing gap.

## Repeated temporal faces and the limiting differential operation

In the ordered product rule each crossing leaf has its own internal summation. A leaf hit at neither endpoint contributes $\sum_{\alpha\ \mathrm{terms}}u_\alpha(U)v_\alpha(U)=0$ even when its bond is used elsewhere. For $k$ hits its factor is $\beta^{(1-k)/2}$. Thus at leading order every leaf is hit exactly once. Different assignments to distinct copies of the same face all contribute. Each later gap needs one hit per new leaf, so it cannot remove a negative power already present.

In the active Casimirs the common scalar $1/\beta$ cancels. Half the output minus input gives $-2\sum_{e,j\ \mathrm{bonds,\ colors}}[d_{e,j}^2,W]$. The first variation uses $d=\partial/2$ and the two opposite endpoint generators of $U_eV_e^{-1}$. Thus the leading exponential is (7). The terms of higher order in the multiplier quotient have explicit inverse powers of $\beta$. After the cancellations all remaining derivatives and scaled faces have bounded degree for each chosen order. Their mixed norms are bounded. The leading commutator lowers coordinate degree, so the exponential terminates at an order fixed by the incoming expression including the current crossing leaves.

For one real component write $A$ for multiplication by the bond coordinate and $\partial$ for differentiation. The exact leading replacement sends $A$ to $A-\partial$ and fixes $\partial$. One forward difference gives $-\partial$. Two copies give

$$
 (A-\partial)^2-2(A-\partial)A+A^2=\partial^2+1 .
$$

The unit term tests the order of the second endpoint and would be lost by squaring the single difference. The same commutator calculation holds with all previous operators still on the left.

Each scaled spatial face has the stated linear variation and the scalar remainder controlled in the ordered slice proof. In $B^{-1}d B$ the scalar derivative gives $-C_s^\dagger x/2$ and the relative differentiated Fock term contains $\beta^{-1/2}$. Unscaled differentiated paths have the same gain. In the local tree frame all comparisons are after differentiation. Conversion to transported components costs scaled hits on those rotations, again small. The inverse spatial Wilson matrix has geometric walk ratio $3/(m+4)<1$ uniformly on $J$. A fixed number of hits and convolutions changes the exponential length bound only by polynomial factors and a possible decrease of the exponent. The final mixed-norm estimate therefore permits a fixed finite truncation before the thermal limit, followed by removal of that truncation. This justifies the finite-patch analysis even for the inverse matrices.

Averaging coefficient tensors is also valid if the gauge invariance is stated only on actual links. For a check, realize the free curl by periodic Gaussian potentials with inverse scalar Laplacian covariance off the constant modes. Their curl covariance is $P$. Each potential has bounded local moments by the four-dimensional momentum count. Evaluating the original and averaged polynomials on links $\exp(-i\boldsymbol A_e\cdot\boldsymbol\sigma/\sqrt\beta)$ gives identical values. Taylor expansion of the finitely many factors differs from each corresponding free evaluation by $O(\beta^{-1/2})$ in every fixed moment, coefficientwise in the Grassmann rows. This controls any representation dependence of the local tensors.

## Fermion and Gaussian identifications

The leading fermion induction sends $W_{\rm F}$ to $F_0^{-1}W_{\rm F}C_{2,\rm F}$. Consequently the final free expectation gives the trace with $F_0^{N-s}$ followed by the ordered joint insertions. Multiplication of the coherent overlaps recovers the negative-exponent Berezin coefficient. For the skew matrix $-CD_m(1)$ the ordered two-row matrix is its negative inverse, namely $D_m(1)^{-1}C^{-1}$. Coincident and seam signs are preserved.

For the scalar auxiliary problem take $X=C_s^\dagger C_s$, $X_\epsilon=X+\epsilon 1$ and $H_\epsilon=[X_\epsilon(X_\epsilon+4)]^{1/2}$. Gaussian integration by parts gives $A K_{\rm G}=K_{\rm G}(A-\partial)$ and $\partial K_{\rm G}=K_{\rm G}\partial$. This proves (8) for all polynomial differential words. At fixed volume and positive $\epsilon$, the symmetric Gaussian transfer is positive trace class with a strictly positive kernel. Completing the square gives the top vector with exponent $-A^T H_\epsilon A/4$. Positivity of the kernel gives simplicity. One transfer next to the final differential insertion has a polynomial times decaying Gaussian kernel, so the remaining trace powers converge in the normalized top state.

Conjugating the uncentered derivative $\partial/2$ by the left half weight gives $\partial/2+X_\epsilon A/4$. The centered derivative has ordered contractions $-C_s/4$ and $C_s^\dagger/4$ with the face in the two orders, and $-H_\epsilon/16$ with itself. The extra $\epsilon A$ has covariance norm at most $\epsilon^2/\sqrt{\epsilon(\epsilon+4)}$ and derivative commutators of order $\epsilon$. This controls every fixed insertion, including previous conjugations.

At nonzero temporal frequency the full curl and the curl restricted to zero temporal potential have the same range by subtracting a gradient. In (10) the longitudinal spatial bond has squared singular value $2-2\cos t$ and both transverse directions have the additional spatial squared difference symbol. At zero temporal frequency and nonzero spatial momentum the restriction loses one direction. This exceptional set has zero measure after the time limit. The regularized covariance has norm at most one. The prescribed time, space and then $\epsilon\downarrow0$ limits give the full four-dimensional projection. There is no claim of equality at every finite temporal frequency before the limits.

Finally, separated spatial patches factor by the ordered slice theorem after fixed path truncation. On the free thermal grid the norm of the Wilson inverse is bounded by $C_J/|k|$. A ball of radius $\delta$ therefore costs $O_J(\delta^3)$ entrywise. The curl symbol is bounded. A uniform trigonometric approximation off the ball has vanishing coefficients eventually at every diverging periodic spatial displacement, since the antiperiodic shift changes only alias phases. Fixed local shapes have finitely many possibilities. Extracting bounded displacements or diverging distances for each pair proves uniformity by subsequences.

## Checks executed

All **2,274** submitted assertions passed. I independently ran **14,625** exact assertions.

* **7,744** used paired two-mode coherent chains at temporal periods three, four and five. Direct complementary Pfaffians agreed with both the ordered slice elimination and the signed inverse Wick calculation in 3,848 words, including reordered, repeated and coincident insertions.
* **3,054** used ordered quaternion derivatives of crossing products in all four endpoint orientations. Independent copies on the same bond reproduced the first-variation assignment sum, factorial multiplicities through five copies and exact diagonal cancellation.
* **2,100** used three Gaussian modes with distinct frequencies, mixed coordinates and up to six gaps. Direct time covariance agreed with ordered propagation of the linear operators. In 25 repeated crossing tests the incorrect unordered prescription missed precisely the squared length of the tested linear row.
* **1,727** used exact complex rational Fourier symbols, including zero temporal frequency and two positive regularizers. I checked the full projection, compressed covariance, longitudinal trace and exceptional rank loss.

These finite tests check signs, order and algebra. The uniform limit uses the analytic estimates above.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
