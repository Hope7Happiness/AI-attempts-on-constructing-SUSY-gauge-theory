# Independent AI technical review of signed temporal Wilson strips

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana · C14, C18 and current interfaces.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(12) on the stated thermal family for $1\le d\le\beta^{1/64}$ and $0\le t\le N$. Uniformity is for fixed compact coupling-ratio and mass intervals. The upper comparison tending to one requires the additional sign hypotheses in section 6 of the submission.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/76d294acfe8492380b1bf0f139f6f7f7e8a7d24a) `76d294acfe8492380b1bf0f139f6f7f7e8a7d24a` has sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/3a18b8aa287b01a13bb543123e87b33fd20d711a) `3a18b8aa287b01a13bb543123e87b33fd20d711a`. Only the first two files below were added. The third is the revised static interval proof at the parent. All later entries agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/b6890d80f0ae15e2ecb77a7dd2d9c30a6d74a8b4) `b6890d80f0ae15e2ecb77a7dd2d9c30a6d74a8b4`. I compared `git ls-tree` and `git hash-object` relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `wilson_time_strip_dec12.md` | `3193016de526ce298b763bd2963018d619060ff5` |
| `check_wilson_time_strip_dec12.py` | `1222fe90f4e71c043908798c26bc5a0ef1d5381f` |
| `wilson_clifford_static_dec12.md` | `4bd4ee937c973d8279bdb4117bc687c3f00004b0` |
| `wilson_static_frames_dec12.md` | `50a8bd4ef4273842443377c63415e876332d9eaf` |
| `wilson_thermal_tails_dec12.md` | `bdd92061d8a44a6f38bc55222cb440319b45cd2e` |
| `creutz_response_dec12.md` | `a9e8d13e15d12ecf0e5cbad2e574240345787795` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` |
| `electric_thermal_law_dec12.md` | `8c04257a1db4009561a18ff25846855a63fec957` |
| `overlap_physical_tails_dec12.md` | `92039632f5cde84b7544a7acff655c59e5091c05` |
| `physical_1212/signed_radius.md` | `71057f789a1d39d6ef309601a30507b078cd8157` |
| `physical_1212/wilson_band.md` | `3b4068b22cef398a6cb682d3141c8e56540e6004` |
| `../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `../wilson_signed_electric_flux/README.md` | `a05dd65782d515e86dafe15a0d18e70575f8b251` |
| `../wilson_physical_flux_current/ward_compression.md` | `ff8145f7bf99f077c344e5e0376721b78376ed99` |
| `../overlap_adjoint_20261205/original_plaquette_one_face_comparison.md` | `a0c6b792741644cd0523cbc5f958e30d370370b7` |

## Kinetic domain and the one-link factors

On finite harmonic sums the path multiplier and its adjoint change the doubled label on each traversed bond by exactly one in absolute value. The straight path has distinct bonds here. The positive crossing multipliers never vanish. Hence $K^{\pm1/2}$, multiplication by $U$, the partial trace giving $H$, and $S$ preserve this core. The normalized color trace contracts the two common endpoint rotations. This proves gauge equivariance before the constraint is imposed. The marked crossing is the normalized trace of the ordered product, with both temporal endpoint transports restored by the site averages.

For $x\in[\beta,2\beta]$ the adjacent Bessel bounds give

$$
 \sqrt{x^2+(l+2)^2}-x-2
 \le x\partial_x\log\lambda_l(x)
 \le \sqrt{x^2+(l+3/2)^2}-x-3/2 .
$$

Rationalizing the differences bounds this derivative between $c u_l-C$ and $C(1+u_l)$ for $u_l=\min(l^2/\beta,l)$. Integration against $dx/x$ proves (6), since $\alpha/(2d)\le\log(1+\alpha/d)\le\alpha/d$. Thus $D^{-1/2}$ is bounded, including the product over all $d$ links. The commuting electric projections have a joint probability under $\rho$ even when they do not commute with $\rho$. As $u_l\le 2l\log(1+l/\beta)$, scalar Hölder gives

$$
 \operatorname{Tr}(\rho D)
 \le e^{C\alpha}
 \prod_{e\ \rm path}
 \left(\mathbb E_\rho e^{C\alpha u_{l_e}}\right)^{1/d}\le C_J
$$

for sufficiently small fixed $\alpha$. The expectation can be defined first on finite label sets and increased to the full set. At fixed volume the factorial Bessel decay also makes $K^{1/2}D$ trace class on the path.

The shift factors for $A_e$ on the input $l$ are $\sqrt{\lambda_{l\pm1}/\lambda_l}$. For the adjoint the block ratios reverse. In either direction the adjacent ratio bound proves (7). For the linear term, multiplying the central square-root kernel by half the fundamental character gives exactly (8), including the dimension weights $l+2$ and $l$. For $l\le\beta$ the two first-order terms after taking their weighted sum contribute

$$
 \frac{-(l+2)l+l^2}{4(l+1)\beta}
 =-\frac{l}{2(l+1)\beta}.
$$

The remaining error is bounded by $C[\beta^{-1}+(l+1)^2/\beta^2]$. The same bound for $l>\beta$ follows directly from (7).

## Ordered products on the common doublet

Only scalar factors on other bonds commute past a given path matrix. This yields $\prod_e A_e=K^{1/2} U K^{-1/2}$ in path order. With exactly one change on bond $e$, all earlier unchanged matrices cancel with their adjoints. The later ones conjugate $U_e^\dagger\Delta_e$ or its adjoint by ordinary multiplication matrices on other links. Their entries commute with those on $e$, so the normalized trace removes this conjugation. The weight $D^{-1/2}$ is still outside on the right. Equation (6) and the scalar linear bound then cost at most $C_\alpha d/\beta$ per changed bond.

For terms with at least two changes, fix a changed bond and split its right occurrence into shifts $+1,-1$. For output label $l'=l\pm1$, the original weight uses argument $l'\mp1$ after passing that occurrence. The change of $u_l$ in one allowed step is at most two. If both occurrences change, give each a fourth inverse power of that bond's $D_l$. If just the left occurrence changes, move the whole half inverse power across the right occurrence. Splitting at most once per changed bond costs a factor at most two each. For $l\le\beta$ the weighted bound uses a Gaussian in $l/\sqrt{\beta d}$. For $l>\beta$ the exponential is in $l/d$, giving $C_\alpha d/\beta\le C_\alpha\sqrt{d/\beta}$. This proves the stated uniform bound per change, also at the lower label wall.

Every unchanged appearance has norm one, and the product of the scalar losses $e^{C\alpha/d}$ costs $e^{C\alpha}$. The normalized partial trace has norm one. In particular no color factor grows exponentially in the number of untouched bonds. For $y=C_\alpha\sqrt{d/\beta}$ the terms of order at least two cost

$$
 (1+y)^{2d}-1-2dy\le 2d^2 y^2 e^{2dy}\le C_\alpha d^3/\beta .
$$

The last inequality uses bounded $d^{3/2}/\sqrt\beta$. Including the linear terms and multiplying by $\beta$ gives a bounded extension of $SD^{-1/2}$ from the core and proves the first part of (3).

## Positive deformation and signed derivative

A finite joint label projection $P$ commutes with $D$ and $K$. The core bound on $S$ implies $(PSP)^2\le b^2 PDP$ on its range. Completing the scalar square gives $1+x+2x^2\ge7/8$. For the inverse comparison in (4),

$$
 1-\frac1{1+x+2x^2}-x+2x^2
   =\frac{3x^2+4x^4}{1+x+2x^2}\ge0 .
$$

Use inverse order and functional calculus on $S_P$. No simultaneous diagonalization with $D_P$ is needed. Extend the compressed deformation by identity on the complement. The path factors commute on disjoint bonds and each preserves the physical constraint, even when endpoints meet.

In a $T$ eigenbasis the diagonal of $T^{1/2}\mathcal R T^{1/2}$ is the eigenvalue of $T$ times the diagonal of $\mathcal R$. Convexity of the $N$th power on the positive axis, followed by concavity of the logarithm with the normalized thermal weights and then with each spectral measure of $\mathcal R$, gives (9). All logarithms at this stage are bounded on the compressed deformation at fixed cutoff.

For one path the sandwiched extended deformation is precisely

$$
 K+z\beta P(K-H)P+2z^2b^2 P K D P .
$$

The last product $KD$ is the coupling-increased convolution. The three uncompressed terms are trace class, including $H$ by unitary multiplication and finite partial trace. The resulting trace-norm convergence survives the finite tensor product, spatial multiplication, projection and thermal power at fixed volume. With only one linear insertion the same argument identifies the limit of $\operatorname{Tr}(\rho S_P)$ with the original signed mean of $F$. The quadratic lower cost from (4) is bounded by $C_J z^2 b^2$ per path uniformly in the projection. The lower bound on the finite log ratios then keeps the limiting partition positive. This proves (5) and (10) without taking logarithms of an unbounded deformation or assuming positivity of the fieldwise Pfaffian.

## Sparse pressure comparison

For every strip $F\le d\sum_{f\ \rm strip}X_f$ by ordered filling and Cauchy–Schwarz. At $|z|=\sqrt\eta\,d^{-5/2}$ the quantity $|z|d^2 h$ tends to zero uniformly for the prescribed logarithmic $h$. A strip with any face at threshold has total energy at most $d$ times the energy above threshold. Distinct marked strips use disjoint faces. This proves the absolute product bound in section 5 for both signs, with $2qz^2b^2\le C V\eta$.

On the energy shell the absolute numerator in the original signed units costs at most $C_JV\eta$ in extra log by the same-mass pressure and the clipped upper estimate. The two required scales $\beta^{-1/10}$ and $\beta^{-1/2}$ fit in $\eta$. Outside the shell one can reserve a quarter of the action for the mark and a quarter for the tail, retaining the pure half-coupling integral. The fixed mass-dependent exponential bound on the Pfaffian and the cost of centering are absorbed by increasing the fixed shell threshold. The pure rough-face exponential comparison follows with constant collar by the same single-bond positive comparison and four-axis Hölder. Its use after Cauchy–Schwarz is valid since $4|z|d^2\le1/8$ eventually. No absolute-to-signed partition bound at arbitrary negative mass is assumed.

For a strip filling the Fourier variance in the proof has the factor $(a_i+a_0)/\sum_\nu a_\nu$. Symmetry among the three transverse axes and the $3/2$ color factor replace it, inside the periodic sum, by $1/2+a_i/\sum_\nu a_\nu$. The constant part gives $d/2-d^2/(2V)$ and the second gives the stated reciprocal-symbol correction. That correction is uniformly bounded by summing four-dimensional shells. At $d=1$ the result is $3(V-1)/(4V)$.

Write $q_{\rm int}$ for the translated internal row count. For the uniform distribution of partition translations the exact centering is

$$
 \mathbb E_{\rm translations}
 \frac{\sum_{\rm internal\ strips}F-q_{\rm int}\mu_{d,1}}{\theta}
 =\sum_{\rm strips}F-q\mu_{d,1}.
$$

This needs common marginal retention probability only. Jensen can therefore be applied before discarding the crossing weights. On a bad box the tilt takes at most $|v|d/\theta$ of the action. In a good box the boundary product error after multiplication by $\sqrt\beta$ is at most $C d^2/\ell$ by the link-log bound and the $2d+2$ boundary factors. Squaring costs $C(Y+d^4)/\ell$ for the Gaussian reading $Y$. Summing the constant part over $q\le V/d$ gives the term $C|v| Vd^3/\ell$.

The sparse rows are orthogonal with squared length $d$. The open-to-periodic change in the projected trace thus costs at most $C Vd/\ell$ by the rank comparison, even with variable $q_{\rm int}$. The open covariance has trace at most $q d\le V$ and squared trace moment at most $Vd$. The relative precision change costs $CV/\ell$ in log. The logarithmic determinant remainder is bounded by $C v^2 Vd$ since $|v|d/\theta\to0$. The number of internal rows times $d$ is at most the box volume, so the tilted Gaussian lower comparison needed to absorb the omitted bad boxes costs at most a fixed exponential in box volume. This verifies (11).

Finally $V/(2d)\le q\le V/d$. Dividing the two-sided bounds by $q|z|$ gives the four errors in the proof. In particular,

$$
 \frac{d\eta}{|z|}=|z|d^6=\sqrt\eta\,d^{7/2},
 \qquad
 \frac{d^4/\ell}{\sqrt\eta\,d^{7/2}}
 =\sqrt{\frac d{\ell(1+\log\beta)}} ,
 \qquad
 \eta d^5\le 2(1+\log\beta)\beta^{-1/192}\longrightarrow0.
$$

Thus the error divided by $d$ tends uniformly to zero, including the largest allowed integer width.

## Temporal reconstruction

The path multiplication is isometric in the normalized matrix inner product and maps neutral invariant states to the required pair of static endpoint indices. It commutes with the spatial square root including the full Fock density. Projecting the time gaps inserts the actual endpoint holonomies and leaves the ordinary thermal spin seam. At $t=N$ the charged trace contains $Q Q^\dagger$, so the wrapped path need not have expectation one. This gives (12) throughout the claimed range.

The spectral weights are the neutral eigenvalues to power $N$, divided by $Z_1$, times the squared matrix elements of $Q$. They sum to one by isometry. Jensen for the nonnegative ratio gives the time lower bound, and Hölder at one step gives (2). A product of two fundamental characters has modulus at most four. The resulting absolute upper estimates yield the stated convergence for $td/\beta\to0$ with nonnegative mass or under the cited signed comparisons, preserving their mass, tiling and coupling hypotheses. For unrestricted $m\in J$ these lower bounds alone give no upper bound of one.

## Finite tests and scope

The pinned checker passed 48,727 assertions through `python3 -I -B -`. I independently ran 7,331 exact assertions.

* **3,497 harmonic checks.** Actual $SU(2)$ fundamental Clebsch–Gordan shifts in a rationally scaled matrix-coefficient basis and a positive test sequence of kinetic multipliers verified the weighted adjoint, the two half convolutions, the single-change trace and every distribution of changes on the tested paths of lengths one through three. Ten tested columns had nonzero off-diagonal output.
* **3,236 Bessel checks.** Positive series with rational geometric remainders and rational square-root enclosures at $\beta=4,8,16,32$ through $l=4\beta$ verified the adjacent, derivative, shift and cancellation estimates.
* **316 deformation checks.** A three-state model with noncommuting $S,D$ and two-dimensional positive spatial matrices had some negative ordered path weights. Three cutoff projections and six real tilts tested the compressed square, inverse lower bound, trace reconstruction and log pressure tangent. Some scalar crossing entries were negative.
* **213 curl and centering checks.** I solved the periodic discrete Green equation on sides three through eight and computed rectangle variances from boundary currents. Exact open curl projection on a $2\times4\times2\times2$ box tested the sparse trace bounds. At side eight and width three, translated internal row counts included both zero and 256, with the exact averaged center.
* **69 temporal checks.** A quaternion-group model with independent endpoint projections had neutral and charged dimensions five and eight. Direct Haar averaging agreed with the charged interval formula through a full turn for periods three through seven. Each full-turn value was strictly between zero and one.

The reduced models test the indicated identities. Uniformity uses the analytic proof above. The estimates do not determine a physical static-line renormalization or the Ward mass.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer under Li Botao.
