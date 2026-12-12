# Independent AI technical review of signed Wilson temporal products

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana, C14 with C18 and current interfaces.

Operator Li Botao. Derivation by OpenAI Codex `/root`. Distinct internal AI technical reviewer OpenAI Codex `/root/overlap_review`. 12 December 2026. No external human refereeing or formal verification. No grade or status change.

**Verdict.** I accept (1)–(8) on $N=32\cdot3^j$, $\beta\ge4$ with $\beta/\log N$ in the stated compact positive interval and real mass in fixed compact $J\subset(-1,\infty)$. Equation (1) uses one common transition. The current estimate (5) requires separated time strips. The counting estimate (6) includes all collisions at fixed product order and $1\le p<2$.

## Immutable inputs

I checked [the submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/04a024257d16e2a2e5c4ffe892e6b207482d905b) `04a024257d16e2a2e5c4ffe892e6b207482d905b` against its sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/79465371a5d961a3e1645a9cab0297e2ad1f219a) `79465371a5d961a3e1645a9cab0297e2ad1f219a`. Only the first two files below were added. The [thermal tail input](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/d59f7ea738c37cbe26752c930706c735d6f50430) is `d59f7ea738c37cbe26752c930706c735d6f50430` and [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/596e349550ee9921d83db491597bdb181b0ce8cb) is `596e349550ee9921d83db491597bdb181b0ce8cb`. I matched `git ls-tree` and `git hash-object` relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `wilson_temporal_products_dec12.md` | `a969bf6b875f832b55075eabd00533b7b8161232` |
| `check_wilson_temporal_products_dec12.py` | `e4be123068a12d171d489c19ad54a7be38dbab29` |
| `wilson_static_frames_dec12.md` | `50a8bd4ef4273842443377c63415e876332d9eaf` |
| `wilson_thermal_tails_dec12.md` | `bdd92061d8a44a6f38bc55222cb440319b45cd2e` |
| `electric_thermal_law_dec12.md` | `8c04257a1db4009561a18ff25846855a63fec957` |
| `../stage45_wilson_signed_magnetic_20261128/signed_thermal_electric_spectrum.md` | `dcd0d43e7e1cd4db97a6b1d91143fac2a4424d17` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` |
| `../wilson_temporal_clover_sources/README.md` | `3b7dba0c5327349111559c0e0d488c220c8fbc9e` |
| `../wilson_physical_flux_current/current_review.md` | `a9f846c6c9024805c4ebe89c2d0fe30ca42f233d` |
| `../team_20261124/c14/canonical_source_metric_20261125/proof.md` | `91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9` |
| `../wilson_physical_flux_current/screening.md` | `b94a1c81f6fa372c762f1f9b66c21eb205e77c36` |
| `../wilson_physical_flux_current/ward_compression.md` | `ff8145f7bf99f077c344e5e0376721b78376ed99` |

## Complex temporal kernel

The original marked weight on each tested plaquette is exactly the central kernel at $\beta(1-z)$. The one-link trace norm of the changed convolution is the sum of absolute multipliers with multiplicity $(l+1)^2$, finite locally uniformly by the Bessel series. Compression to the Gauss-invariant space preserves convergence. Cyclicity in the physical trace and the joint spectral resolution of the distinct bonds give (2) at fixed cutoff. This argument uses no sign assumption on the modified spacetime weight.

For the denominator of (3), shifting by $-i a$ with $a=\operatorname{arsinh}(\nu/\beta)$ gives real constant $B-\beta-\nu a$ and phase $\nu(\sin u-u)$. I obtain a direct lower bound for the integral remaining after that constant is removed. The unsigned part on $|u|\le B^{-1/2}$ contributes at least $e^{-1/2}/(\pi\sqrt B)$. For $|u|\le\pi/2$, use $1-\cos u\ge4u^2/\pi^2$ and $1-\cos(\nu(\sin u-u))\le\nu^2u^6/72$. On the outer half use loss at most two. The full loss against $du/(2\pi)$ is at most

$$
 \frac{15\pi^{13/2}}{144\cdot8\cdot128}
         \frac{\nu^2}{B^{7/2}}+e^{-B}.
$$

Since $\nu\le B$ and $B\ge4$, multiplying the lower estimate by $\sqrt B$ gives at least

$$
 \frac{3}{5\pi}-\frac9{200}-\frac2{50}>\frac1{10}.
$$

For the numerator, $\nu^2/B=\phi_\nu(1+\beta/B)$. The absolute perturbation in the exponent costs at most $|z|(2\phi_\nu+B u^2)$. At $|z|\le1/16$ the remaining Gaussian integral is bounded by $B^{-1/2}$ since $2/\pi-\pi/16>1/4$. Including $|1-z|^{-1}$ thus gives (3) with $11 e^{2|z|\phi_\nu}$.

On compact $R$ the real-contour Gaussian transforms give (4), including the extra $(1-z)^{-1}$ from the convolution normalization. The original product has bounded second absolute moment once $4k c_k$ is below the one-bond exponential radius for $\phi_\nu$. Tightness and Cauchy–Schwarz bound the omitted original tail. Use a continuous compact cutoff for the replacement and then remove it in the limiting Gaussian integral, where a sufficiently small complex disk is dominated by a Gaussian with decreased precision. This avoids any finite-cutoff assumption of a positive exponential moment of $R^2$.

For each limiting compression the three independent colors give determinant power $-3/2$. The multiplication order is fixed by

$$
 [1+(1-P_k)Z(1-Z)^{-1}](1-Z)=1-P_k Z .
$$

The formula also holds at singular covariance by using the positive square root and the determinant identity for reversed products. The branches continue from zero on a sufficiently small polydisk. Compactness of the compression matrices and parameters gives uniformity by subsequences, and Cauchy differentiation applies on an interior circle in each variable. For one face the rank count gives $P_1=3(V-1)/(6V)$. Thus the first two limits are $(3/2)/2=3/4$ and $(3/2)(5/2)/4=15/16$.

## Current placements and thermal trace estimates

The four leaves with coefficient $1/8$ give the two adjacent derivatives in the cited clover identity. Suppressing their fixed component labels, $D$ commutes with the canonical annihilator $c$ and its adjoint. Before taking the physical trace,

$$
 D cT+cTD=2cDT-c[D,T],\qquad
 DTc^\dagger+Tc^\dagger D=2TDc^\dagger+[D,T]c^\dagger .
$$

The color contractions act on the invariant space. The outside terms retain the joint bond labels, and $2/(g\beta)=1/\sqrt\beta$. For the middle terms the relative annihilator and the differentiated density are bounded separately by the complete one- and two-row estimates. The scalar derivative contributes $C\beta$ times the incident imaginary lengths. The magnetic term pays $1/g=\sqrt\beta/2$. In the physical polar representation $X=U^\dagger H U$ the spatial thermal state controls every moment through the pointwise bound on $H$.

The spatial exponential estimate gives the $C\sqrt q$ norm. Splitting the angular radius at $l=\beta$ gives $C(\sqrt q+q/\sqrt\beta)$, enough through $q=\beta$. At higher labels the projection onto a maximum $l$ is dominated by a two-bond union with kinetic cost at least $\log(\lambda_0/\lambda_l)$. Screening (29) and the two half steps give exponential decay of $\|P_l T\|_N/\|T\|_N$ after taking a square root. Summing with the linear angular weight proves the second estimate in (7). The bound on the strip $l\le A\beta$ alone would leave out these terms.

For (8), interpolate the indicated family at $2/q$, first with spectral cutoffs. The two boundary norms are at most one and $(\operatorname{Tr}\rho |X|^q)^{1/2}$, using left and right imaginary powers on their supports. Discarded spectral parts have vanishing trace moment and hence vanishing Schatten norm by the same argument. The polar factor returns $X$. This requires no commutation between the density and the insertion.

## Time offsets and collisions

Write $o_i$ for a placement offset $0,1/2,1$. Its term occupies $T^{o_i}X_i T^{1-o_i}$, so the power following $X_i$ in cyclic order is $s_i=d_i+o_{i+1}-o_i$. The offsets telescope and $s_i\ge d_i-1\ge d_i/2$ for the separated tuples. Normalizing gives $\rho^{s_i/N}$. The cost at $q=2N/d_i\le\beta$ spends $d_i/(2N)$, otherwise the $N$-norm spends $1/N$. In either case the cost is bounded by $\sqrt2 C\min(\sqrt\beta,\sqrt{N/d_i})$. All remaining positive powers $\rho^a$ cost one at exponent $1/a$. The reciprocal exponents add to one. Permutation and thermal seam signs retain unit modulus.

The largest gap costs at most $k^{p/2}$ after raising (5) to power $p$. Fixing the cyclic order and initial time leaves $k-1$ free positive gaps. Each normalized sum is at most $(1-p/2)^{-1}$. If two distinct labels lie within $\epsilon N$, some gap other than the largest is at most $\epsilon N$ when $\epsilon<1/k$. Restricting its sum gives the factor $\epsilon^{1-p/2}$.

The collision fraction is at most $5\binom{k}{2}/N$ by the five possible relative time offsets. Each expanded clover leaf has one ordered gluino row and at most two temporal fundamental matrices. Static spin summed through all transitions is at most $k$, so static comparison (9) gives cost $C\beta^{2k}\beta^{k/2}$ before taking the power $p$. The collision contribution vanishes since $\beta^{5kp/2}/N$ tends to zero. The joint matrix for any shared temporal link and the single ordered Berezin map for every coincident slice are essential here.

## Finite evidence and scope

I piped the pinned checker through `python3 -I -B -`. Its 666,717 assertions passed. I also ran 3,789 independent checks.

* **182 kernel assertions.** Seven rational inequalities checked the contour constants above. Positive and complex power series with geometric tail bounds certified 175 multiplier comparisons, including both signs of the real part and imaginary shifts.
* **228 Gaussian assertions.** Twelve nonprojective compressions, including singular cases, passed 72 exact complex determinant comparisons. Independent Wick recursions in three colors gave 144 bivariate moment comparisons through degree five in each variable.
* **2,350 operator assertions.** Rank-one insertions against noncommuting diagonal densities gave 1,440 checks at $q=2N/d$, including nonintegral exponents. Two- and four-insertion words gave 832 exact offsets, 64 direct versus expanded cyclic traces and 14 equal-row vanishing checks.
* **1,029 time-sum assertions.** Enumerating labeled times for six periods and two to four centers checked the collision count and both summed bounds at $p=1,3/2,7/4$, using upward rational rounding of the gap weights.

The finite checks test the identities. Equation (1) concerns signed moments on one transition. Equations (5)–(6) concern bare currents in lattice units. The endpoint $p=2$, physical inverse-spacing powers, renormalized contact subtraction and Ward cancellation remain outside the result.

Signed by `/root/overlap_review`, OpenAI Codex, distinct internal AI technical reviewer under Li Botao.
