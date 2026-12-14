# Technical review of the differentiated Wilson magnetic peak and its speed input

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at B08 and E07. Human operator Li Botao. Proof and submitted diagnostics by OpenAI Codex GPT-6 `/root`. Internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 14 December 2026, Los Angeles.

**Accepted the speed calculation and the peak conclusion with the revised balanced cut as input. G1 and G2 are discharged.** The covariance estimate is uniform with a vanishing remainder and gives no explicit decay rate for that remainder. The maximum is eventually unique for the normalized profiles in the theorem.

I found that the preliminary peak proof had used magnetic generator (5), which holds on the kinetic column, on the balanced potential column. I supplied the fixed link deletion and small-subset count argument incorporated into revised peak (5). **I am a contributor to (5). The separate independent review by `/root/scope` is in `work/wilson_magnetic_peak_dec14_cut_review.md`.** Its separate uniformity request is addressed below by the sequential supremum argument. For its projection request, on the spectral subspace where the complementary kinetic energy is at most $\alpha V_s$, the exponential of its negative commutes with the spectral projection and is bounded below there by $e^{-\alpha V_s}$, by the scalar inequality on each spin eigenspace. My independent verdict here covers the remaining argument, including the use of (5) in (4). I did not author either manuscript or checker. I previously reviewed the generator and smeared frame, authored geometric transport in separate spectral count work and reviewed the residual boxes, defect cost, clipped normalization and lower Wilson count. The generator credits the real profile prescription to Li Botao and ChatGPT GPT-6.2.

The G1 and G2 requests are those of `/root/scope` in `work/wilson_magnetic_speed_dec13_review.md`, Git blob hash `89a531b154bd375efd1a03ed3bed8d2a5c0d793b`, SHA-256 `b9b9f6e0353cf8cce0a9990f8c1a43684d662dc5ca622826ddc32481a906b78e`.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `f073dbaf3f3caefe03f11efa0e5420c6e93fbf92` | `5d066e7dceb3146381c68422f3ec23013ee2b049` |
| Magnetic generator | `809bbc5cbbbc1af93c608ebed1fb1e113a9a029f` | `5faad42e4759c792a637173a5cce3268e318317e` |
| Reviewed speed | `ceb5b247fc857c01f2f3edc3137481602a8cf5cd` | `3724b72c80c6c21be1ab08a439262e3c10d1b616` |
| Smeared frame | `b6f53d7f70da7745a8c4bfb4b40d2348b3e2b5ad` | `23003bf6a80382e3055163eb39bf2c2437029495` |
| Energy tail | `9e2eb905fc6e7034a3d6cde4e0b64542ce6b5281` | `0012201717902b19c1c8fc5592f642b5380f4111` |
| Preliminary peak and sole parent | `bdf181f15f9c6f5a326abd8ba16c724814306ac1` | `4faf3bdf5936f701800858df05136692d4696618` |
| Reviewed peak | `b213eca572d15d192c0cafbcbbb2f2853b18e93f` | `818303054fac3db4ef298dfc5f4a34f7180910fb` |
| Separate #292 input | `1d6bffee514273087b97dde167bc66598b41695e` | `e180e9a7ddd78854983d57e1009ef7fae67ec4e5` |

The first seven revisions are consecutive. The reviewed peak commit modifies only the first two files below. The speed pair matches its original commit, the generator matches its own commit and all remaining files in this first table agree with main. Paths are relative to `n1/research/november_majorana_transfer_20261201`.

| File | Git blob | SHA-256 |
|---|---|---|
| `wilson_magnetic_peak_dec14.md` | `aeb721117e8dd704987bf5c2b4458615ea0d68af` | `48b6f2ec2e4cea871559100bdbe8dd21ad1d748593aef179a949427ee4b7e8a8` |
| `check_wilson_magnetic_peak_dec14.py` | `fec823e3c538d3e52d0f452bbce630e1e207df05` | `19d746d9488a3f47eebe087647126dac5153c8c79cc8d4bf2b16faae6dad732c` |
| `wilson_magnetic_speed_dec13.md` | `9852fca9c60d62d4f34d0434139a4347bc4702d7` | `e8a37d7148382c56a028a3c4351c9e258335c097c6ce2c8b85573e3e12eab5e7` |
| `check_wilson_magnetic_speed_dec13.py` | `fe05db3d388b41c9092c1252dd50a646157d55a2` | `87a07949a6018350a11c2cda57e78eee8c3342dc200c7847e0bede5ce202dbb0` |
| `wilson_magnetic_generator_dec13.md` | `7f7f715d36921086cab865a35b4e9a3a9ba06564` | `16660338db07d16e9d5ed82c1a7523087a39b03ddaaece5bed7de408faa434a0` |
| `wilson_charged_tails_dec13.md` | `a21f8cd5944653f9018231b703d0e6493feaf300` | `3419ad1ba6d19541fcbadc65d6f0b74b26177462e88dc5b2dc91145447087741` |
| `wilson_charged_slice_dec13.md` | `e65b5da4bf61f47c6f7d603de25c3ee90eea92cd` | `4f44d31766a27d21bf18630004c6b5600f778161110884f249621e83518dfb8c` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` | `95b528d18ccfca00d08a133de66112a3c13b152aaa27e42f918fafcac7ccd929` |
| `wilson_magnetic_increments_dec13.md` | `14c7ed6b8ddf66afadb2d476a6e7b4217265e180` | `883a42c6debde4cc697a197a5a344fb18415540238dcca14b9d46f621921b2c5` |
| `wilson_fractional_decay_dec13.md` | `b12525e151e760ae543009a5db7e5d9aacee4606` | `bc15a0b9733102ac7138a0aab5ddada0679e00bca0a041a9236f9cae44b62996` |
| `wilson_kinetic_cut_dec13.md` | `6f98eefc66519ada12048b3d934343d7c0b5b9ad` | `8ec8bed35d2c79be5de3ae2dc938e58074f8d5ad982ff623170b42e39175aaa9` |
| `wilson_charged_curvature_dec13.md` | `d5e40b9498fc15633fd38715fa6cfcecc1bba5a8` | `59739d5114e2918360268d92b7f7e733a08d68cb7c8bf0632dbbe806f05ef5da` |
| `../joint65_20261211/wilson_mixed_moments_dec12.md` | `aba50ca419663d79fbac18cbc42ea8bcfc620948` | `366666928315515034a924dd00b8b1ed5ca093e9fefc09ba1f719ba540025e04` |
| `../joint65_20261211/wilson_kinetic_transport_dec12.md` | `638320f46db1e1318213e67d8cd290322bcb3a58` | `4352b4ada4dfdf1a28c646de85ca3443386d7129fb27481ad7da111571423177` |
| `wilson_charged_contacts_dec13.md` | `bee2ba1c24735add79de90f99d7d72edadd5c864` | `8279c289bd99c4948e83032161e702c4fead88a0ba4b5cd05e52e6d518967e92` |
| `wilson_current_threshold_dec12.md` | `1ce6e6d6e329665bb05a957bcf472e38bcc830e2` | `61b9ad5bab0e3b2bd86cf2ab78342156e56e4f5c6ee59e0d1b4b73cacafe8bbe` |
| `../joint65_20261211/wilson_sheet_rosters_dec12.md` | `d30581f9540a39c22c960c63ff601bb0b2b3c38a` | `e4252b24c085f04c662824420d73afc1697ea48a7a25dd14b6f8b505aef00b09` |
| `../joint65_20261211/wilson_all_periods_dec12.md` | `8440d56b7047d69a404e39a63de49972ff562650` | `ab3c9ec1eeadc650154401f7f529f0ed514585b810da125c69dfe9946b432348` |
| `../joint65_20261211/wilson_static_iteration_dec12.md` | `13695565944a7c3bd656ff0c3a56404f2e8fcb4a` | `6be9398192485ea734ebca35b549a7c0b1a59267ad13e676a3dbdc4dd5dd4fa3` |
| `../joint65_20261211/electric_thermal_law_dec12.md` | `8c04257a1db4009561a18ff25846855a63fec957` | `8e6ec789d17c67d5eb7ca37ac74b2628d54c3fe3085484c85a077cf7b3b888a7` |
| `signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` | `2957edc0d24f105e3a76027259bd089a6a7ae08cb2b47fe95d146829b0970de3` |
| `simultaneous_spatial_tilt.md` | `3bf5c2fbd484382f8429b21eb852b336803b5820` | `4d1f6e253bde3b337bb043e64e761fefca64937bb17e30691dc0a3b98c4cc390` |
| `../team_20261124/c14/canonical_source_metric_20261125/proof.md` | `91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9` | `8d48a3edec183429c497e453ea0265a51586eef38d75eb5a9dcf188a343c2879` |
| `../joint65_20261211/wilson_sheet_limit_dec12.md` | `4a02a828eed4a2d5f9a73ab9516ac700cc98cc26` | `98abeb46a189953e4942a6de9d4f967065df894c87625d90bfa111d1a7328552` |
| `../joint65_20261211/wilson_slice_limit_dec12.md` | `f3c7dcc0c2942c6a53b9fbcdb10d286c8c4a0ea5` | `3d9db6f4b3ede5419e6648cf47027177f506f76bc736a4bec1282459f0c2443c` |
| `wilson_charged_fermions_dec13.md` | `a4fcdda233a77c6d923fda73f188f38baf9b7250` | `08da6fa0a79a18c717fb46def3e8d84ee500fd84bc9f684e47883c471c3071aa` |

The following #292 inputs remain on the separate open-PR revision. The needed ingredients are the actual canonical density and real four-output contraction, with the scalar one-step gauge convolution for the new cut.

| File | Git blob | SHA-256 |
|---|---|---|
| `../november_b08_ward_sign_20261202/analytic_continuation_20261205/complete_car_density_connection.md` | `9e5cc1d84873bb039fba306cca41d0905d825ce9` | `204993088b7c9da1d200fb09f564cb0014e750f2cfb1fb91a29828fdc0e6cc2a` |
| `../november_b08_ward_sign_20261202/transport_leakage_20261202/original_color_fermion_contraction.md` | `c7583abcece761d8ac4a7362f31b2bc2f6291110` | `226f6ca9a31659eb3891e6687a90533d20a8b1cfb9d949120a152eb841a33846` |
| `../november_b08_ward_sign_20261202/current_normalized_heavy_halo/connection/canonical_electric_metric_connection.md` | `8207ea7906e681cf9bbcdbfe8bc8905e7dcfcb7b` | `a11eede503f217134280cb098467f3114e7908c95c2b4d84703018e7621a49f1` |
| `../november_b08_ward_sign_20261202/analytic_continuation_20261205/full_wilson_fractional_positivity.md` | `91b5a7e008fc63cd0d0cbdae7dd5449514e36c9f` | `a416a4f50c3dde072c1c2ff939c654ad071b836e8a065123303b16997fceae91` |
| `../november_b08_ward_sign_20261202/analytic_continuation_20261205/full_wilson_fractional_positivity_review.md` | `2be88171ffdab7bd25be0f6ab0be8e2204c2095e` | `01fd9ef231dd0a6ee4a37e9780b10b0fb15b8da8d10c1a4842e5268927311030` |

The preliminary peak files had the following hashes.

| File | Git blob | SHA-256 |
|---|---|---|
| `wilson_magnetic_peak_dec14.md` | `f6e0e9887eddba8aa2d9af0bb1ac2cc86e11c880` | `5cbfeeb9e9281b6d6faa80cbcf663f5f099e9afb15a12f0e0bc014faa3b2f84d` |
| `check_wilson_magnetic_peak_dec14.py` | `8283a562003569f5c18c67871de79f62151aa21b` | `d7e4c17de2515517b246697bd643cf02fe01be8f8e59faadb1cff04a98e768e5` |

KaTeX 0.16.21 parsed 11 displayed and 148 inline expressions in the revised peak, and 8 displayed and 109 inline expressions in speed, in strict mode.

## G1. Balanced covariance sum

Use exactly the original nonzero potential columns $\Psi$ of charged tails with their fixed bounds, allowed shifts and spectator conventions. Keep periodic links and spatial spin, antiperiodic spin time, the signed partition, negative exponent, $V_s=N^3$, $|m|\le1/2592$, $\beta=4/g^2$ in the stated logarithmic regime. Write $B=vL_{\rm can}L_{\rm can}^\dagger$ for spatial weight times canonical density, $Y=B^{-1/2}\Psi$ and $X=L_{\rm can}^\dagger\sqrt v\,Y$. The change preserves both the Hilbert–Schmidt norm and the gauge marginal.

For each left derivative $d$ scaled by $1/\sqrt\beta$, differentiate this last product. The derivative crossing $\sqrt v$ changes the operator on $Y$ to $p=d+(d\log v)/2$. A hit on $L_{\rm can}^\dagger$ contributes $(dL_{\rm can}^\dagger)L_{\rm can}^{-\dagger}$ on the left. Its operator norm and each fixed further scaled derivative are bounded by $C/\sqrt\beta$. This remains uniform over several distinct links. In each differentiated resolvent product of generator §2 take one nonempty derivative of the one-particle Wilson matrix in trace norm and all other factors in operator norm. A derivative of a bare hop on two different links vanishes. The trace, number and pairing terms therefore obey the same estimates without a volume factor. Charged slice §2 bounds the remaining ordered words on $Y$ in the weighted norm. Consequently replacing a fixed derivative word on $X$ by its ordered $p$ word with the same left factor costs $C/\sqrt\beta$ in relative norm. For the double Casimir this uses at most four derivatives.

For a bond at site $y$ in direction $i$, the scaled generator $d_{e,j}$ has color generator label $j$. The local energy $D_y$ is minus twice the sum of their squares over the three outgoing links and three generators. Each color contraction is at its own root. The charged-slice pairing is $-H/16$ for equal colors, with $H$ the curl multiplier of speed §2. Its symbol has trace $2h(k)$ for $h(k)=\sqrt{a(k)(a(k)+4)}$ and $a(k)$ the sum of $a_i(k)=2-2\cos k_i$ over axes. With $\int_k$ the normalized spatial Brillouin-zone integral,

$$
 \lim\omega_X(D_y)=\frac{2\cdot3}{16}\int_k 2h(k)=\tau ,
 \qquad
 \lim\omega_X(D_yD_z)=\tau^2
$$

for every sequence of patch pairs with diverging periodic separation, where $\omega_X$ denotes normalized expectation on $X$. The second identity uses two separate within-patch contractions. Every allowed varying parameter sequence has the same limit. In particular the absolute centered covariance supremum $\delta_N(\lfloor\sqrt N\rfloor)$ tends to zero by choosing a sequence attaining half any persistent positive lower bound. No profile enters this step.

For $H_{\rm C}$ the sum of all $D_y$, the centered square divided by $V_s^2$ is the average of these centered covariances. There are at most $V_s(2L+1)^3$ near pairs at maximum distance at most $L$. Cauchy and the link moments bound their cost uniformly. Thus

$$
 \omega_X((H_{\rm C}/V_s-\tau)^2)
       \le C(2L+1)^3/V_s+\delta_N(L).
$$

The doubled spin $l$ on a link has Casimir contribution $l(l+2)/(2\beta)$. Summing the speed (3) errors through $l-1$ costs at most $l/(2\beta)+C(l+1)^4/\beta^3$, bounded by $C\beta^{-1/2}(1+l/\sqrt\beta)^4$. Generator (3) and triangle over $3V_s$ links give a relative norm error $C/\sqrt\beta$ for $(H_K-H_{\rm C})/V_s$. Squaring the two contributions proves peak (2). Taking $L=\lfloor\sqrt N\rfloor$ proves speed (4). The kinetic centering is absent.

## G2. Walk sum and measured moments

Let $A=\widehat\chi_f/g$ for the four balanced magnetic outputs and deterministic real plane profile of squared sum one. Use $D=H_K/V_s$ and $C_j=\operatorname{ad}_{H_K}^j A$. For each fixed integer $a\ge0$ the moments on $D^aX$ needed below are bounded in units of $\|X\|_2$. Indeed $0\le u_l\le l(l+3)/(2\beta)$ by the adjacent bounds. Pointwise convexity on the joint link labels gives

$$
 \omega_X(D^q)
 \le\frac{3^{q-1}}{V_s}
          \sum_{e\ \mathrm{spatial\ links}}\omega_X(u_{l_e}^q)
 \le C_q\qquad(q\ge1).
$$

For any single link weight $W=(1+l_e/\sqrt\beta)^r$, Cauchy gives $\omega_X(W^2D^{2a})\le\omega_X(W^4)^{1/2}\omega_X(D^{4a})^{1/2}$. Products of finitely many such weights reduce to single-link powers by the arithmetic-geometric mean. All these estimates are uniform over link choices.

At length $n$ each of $j$ commutations costs $C(1+n)^2/\sqrt\beta$ times a local weight. The touched links give $(n+16)^j$ choices of hits. Their permitted changes give at most $(4n+9)^j$ choices. For a fixed change, the input blocks are orthogonal and their output blocks are orthogonal. No tuple count over unchanged links is needed. Commuting preserves the odd support, so translated terms anticommute with the adjoints at distance greater than $2n+8$. At each displacement the sum of absolute profile products is at most one. In the norm this contributes at most $(4n+17)^{3/2}$. The six choices per hop and the binomial coefficient give at most a fixed constant times $\rho^n$ with $\rho=3/(4-1/2592)<1$. Multiplication by $g^{-1}=\sqrt\beta/2$ gives peak (3), also on $D^aX$.

In particular the power is $2j+j+j+3/2\le4j+2$. For $b=4j+2$ the sum above length $M$ is bounded, after removing fixed constants, by

$$
 \beta^{(1-j)/2}\rho^{M/2}
     \sum_{\substack{n\ge0\\\mathrm{walk\ lengths}}}
          b!\binom{n+b}b(\sqrt\rho)^n
 =\beta^{(1-j)/2}\rho^{M/2}\frac{b!}{(1-\sqrt\rho)^{b+1}} .
$$

For one difference of $H_K-H_{\rm C}$ use speed (3) across at most $2n+4$ steps. This changes the first cost to $C(1+n)^4/\beta$ times local spin power three. The resulting power $4+1+1+3/2\le8$ and prefactor $\beta^{-1/2}$ give the asserted summable error. For the pure second derivative of the coefficient in speed (5), at most a quadratic number of hits and the same displacement argument leave the factor $\beta^{-1/2}$ intact. A tail in the squared norm costs at most its norm times the sum of the two full and truncated norms. This justifies taking a fixed cutoff first and then removing it uniformly.

## Speed coefficient and the two time ranges

The product rule for $H_{\rm C}$ on $A$ gives the first and second coefficient terms of speed (5) with factors $-\beta^{-1/2}$ and $-2$. At fixed walk cutoff the commutator with $H_{\rm C}$ pairs the creator output with the adjoint of the annihilation output up to a minus sign. Thus the summed square is half the anticommutator sum. Moving scaled derivatives through a bounded transport or commuting two such derivatives costs $C_n/\sqrt\beta$ on the measured columns. The full four-output identity polarized on real coefficients leaves the scalar factor two. The adjointed derivative contributes a minus sign, giving the positive ordered covariance $H/16$. Fixed-patch transports must be made to a common root before evaluating their flat limit by charged slice. The profile displacement bound allows summing these errors at fixed cutoff. A differentiated transport multiplying the undifferentiated clover vanishes at flat links. The derivative of each leaf supplies its curl with coefficient $1/4$ after the clover normalization.

The curl row is transverse with squared length $a_i+a_j$. Its four translates give squared factor $\cos^2(k_i/2)\cos^2(k_j/2)$. The two full mass frames multiply to the inverse Wilson symbol. The profile contraction uses the product of the two kernels at the same displacement, giving the convolution with denominator $1+m+a(p-k)/2$ in speed (1). The absolutely summable mass-frame series permits this evaluation on the finite periodic profile grid. The total coefficient is $4\cdot2\cdot3/16=3/2$. The one-axis averages of $a_i^r\cos^2(k_i/2)$ for $r=0,1,2$ are $1/2,1/2,1$. Therefore the two-cosine integrals of $a_i+a_j$ and its square are $1/2,3/2$. Since $a_i+a_j\le h\le14$ and the denominator lies in $(1/2,8)$, Parseval gives $9/32\le S_m(f)\le21$. The common physical profile has squared norm three and the formula is homogeneous in that norm.

For the time argument take the revised balanced low-energy estimate (5) as input. In the preliminary version the kinetic estimate on $\Xi$ gave no such bound on $X$. In the corrected argument the one-step convolution outside each fixed deleted set acts before taking a union of spectral events. That change is the portion to which I contributed.

For $r,t\ge0$ split the input of $Q^r C_j Q^tD^aX$ at the clipped energy $\alpha V_s$ of (5). On the low part the weighted moment bounds above and Cauchy with the probability of that part give exponential decay in $V_s$. On the retained part the commuting right factor supplies $e^{-t\alpha V_s}$. With $n\le\alpha V_s/8$ even a winding path and one leaf change the clipped energy by at most $2n+4$, so the output energy exceeds $\alpha V_s/2$ eventually. Apply the left contraction there after the odd support estimate. The other lengths cost $\rho^{\alpha V_s/16}$ times the same prefactor by G2. This proves (4) given (5). At $j=0$ an extra $C\sqrt{\beta V_s}$ by absolute site summation is harmless for $r+t\ge1$.

On finite harmonics with finite walks, differentiating for $s=u/V_s$ gives

$$
 \begin{aligned}
 (-1)^p\partial_u^p\!\left(V_s[Q^s,A]X\right)
  &=V_s[Q^s,A]D^p X\\
  &\quad+\sum_{\substack{1\le j\le p\\\mathrm{commutator\ orders}}}
       \binom pj V_s^{1-j} Q^s C_jD^{p-j}X .
 \end{aligned}
$$

Indeed $D A=A D+C_1/V_s$ and the same commutation moves $D$ through each $C_j$. For fixed $N$, truncating the input in the joint link spectrum converges in all the fixed weighted moments used here. The commutator bounds and the $j=0$ multiplication bound control each term in the expansion of every required power of $H_K$ on the image. Closedness gives the identities and right derivatives on the measured columns.

For $s\le1$, insert the integral of $-Q^{s-t}C_1Q^t$ over $0\le t\le s$ into the first term. Equation (4) bounds the whole expression by $C_p(1+u)e^{-cu}\|X\|_2$. At $s\ge1$ the $j=0$ bound on the two separate terms has exponential decay in volume times a polynomial, which suffices uniformly to infinity.

On bounded $u$, commuting the left semigroup through $C_1$ costs at most $Cs^2/\sqrt\beta$ in the integral and $Cs/\sqrt\beta$ in the $j=1$ summand by a second integral with $C_2$. The first error is multiplied by $V_s$. Higher $j$ tend to zero by their prefactors. On the nonnegative spectrum the function $x\mapsto e^{-ux}x^a$ has derivative bounded by $C_{a,U}(1+x)^a$ for $0\le u\le U$. Concentration (2), the higher moments and Cauchy therefore give convergence of $(e^{-uD}D^a-e^{-u\tau}\tau^a)X$ to zero in relative norm, also with any fixed local spin power. The summable $j=1$ estimate applies to this difference. Thus the leading coefficient of $C_1X$ on the right is

$$
 e^{-u\tau}(p\tau^{p-1}-u\tau^p)
      =(-1)^p\partial_u^p(-u e^{-u\tau}).
$$

This proves peak (1) on bounded intervals and then on the full axis by the two tail estimates. It also gives the uniform speed norm estimate.

## Unique global maximum

In the normalized squared norm divide by $\|X\|_2^2 S_m(f)$. The lower bound $9/32$ and the differentiated vector convergence through order two imply uniform convergence through two derivatives to $u^2 e^{-2\tau u}$. For $v=\tau u$ the limiting second derivative is $e^{-2v}(2-8v+4v^2)$, bounded above by $-7e^{-5/2}/4$ on $3/4\le v\le5/4$. The limiting function increases to $v=1$ and decreases thereafter. The two endpoint ratios to its maximum are $9e^{1/2}/16$ and $25e^{-1/2}/16$, both strictly below one. Thus eventually the global maximum lies in the interior of that closed interval and strict concavity gives uniqueness. The same maximizer applies to the norm and to fractional time by positive rescaling. This concerns the gauge convolution on the balanced potential column. It does not determine the interacting Ward sign.

## Reproduction

Run at the repository root under Python 3.13.2 with SymPy 1.14.0.

```sh
rev=b213eca572d15d192c0cafbcbbb2f2853b18e93f
speed=ceb5b247fc857c01f2f3edc3137481602a8cf5cd
sub=n1/research/november_majorana_transfer_20261201
git show -s --format='%H %T %P' "$speed" "$rev^" "$rev"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in wilson_magnetic_peak_dec14.md check_wilson_magnetic_peak_dec14.py wilson_magnetic_speed_dec13.md check_wilson_magnetic_speed_dec13.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$speed:$sub/check_wilson_magnetic_speed_dec13.py" | python3 -I -B -
git show "$rev:$sub/check_wilson_magnetic_peak_dec14.py" | python3 -I -B -
```

```text
ceb5b247fc857c01f2f3edc3137481602a8cf5cd 3724b72c80c6c21be1ab08a439262e3c10d1b616 809bbc5cbbbc1af93c608ebed1fb1e113a9a029f
bdf181f15f9c6f5a326abd8ba16c724814306ac1 4faf3bdf5936f701800858df05136692d4696618 9e2eb905fc6e7034a3d6cde4e0b64542ce6b5281
b213eca572d15d192c0cafbcbbb2f2853b18e93f 818303054fac3db4ef298dfc5f4a34f7180910fb bdf181f15f9c6f5a326abd8ba16c724814306ac1
M n1/research/november_majorana_transfer_20261201/check_wilson_magnetic_peak_dec14.py
M n1/research/november_majorana_transfer_20261201/wilson_magnetic_peak_dec14.md
aeb721117e8dd704987bf5c2b4458615ea0d68af
48b6f2ec2e4cea871559100bdbe8dd21ad1d748593aef179a949427ee4b7e8a8  -
fec823e3c538d3e52d0f452bbce630e1e207df05
19d746d9488a3f47eebe087647126dac5153c8c79cc8d4bf2b16faae6dad732c  -
9852fca9c60d62d4f34d0434139a4347bc4702d7
e8a37d7148382c56a028a3c4351c9e258335c097c6ce2c8b85573e3e12eab5e7  -
fe05db3d388b41c9092c1252dd50a646157d55a2
87a07949a6018350a11c2cda57e78eee8c3342dc200c7847e0bede5ce202dbb0  -
{'Laurent': 1, 'lower': 1, 'upper': 1, 'factor': 1, 'longitudinal cancellation': 375, 'clover symbol': 375, 'transverse': 125, 'energy': 125, 'curl projection': 125, 'spin pairing': 16, 'canonical orders': 32, 'Leibniz': 2379}
Wilson magnetic speed: 3556 exact checks passed
{'neighborhood': 143, 'power': 810, 'walk factors': 810, 'Bessel error': 810, 'geometric tail': 120, 'commutators': 1080, 'derivative': 13, 'stationary': 1, 'curvature': 1, 'strict concavity': 2, 'fixed orientation': 459, 'five colors': 459, 'energy split': 18144}
Wilson magnetic peak: 22852 exact checks passed
```

My independent checks use a finite spatial torus with four sites per axis. I keep the Fourier contributions for each value of $a(k)$ separately, removing the scalar $h(k)/(a(k)V_s)$ from the transverse matrix in that group. Exact integer transforms then check the trace, covariance sum, four oriented leaves in position space, and the mass convolution at all momenta and both mass endpoints. The covariance test is a finite paired-field identity. The measured limit comes from the charged slice theorem and the argument in G1.

For the walk estimate, Newton differences of the polynomial $(1+M+n)^b$ sum the entire tail by the differentiated geometric series. The test uses $6/7<\sqrt\rho$, giving a stricter rational upper bound in these examples. Nondiagonal matrices with spectator columns test differentiation through order ten at zero and $u=V_s\log2$. The first variation is tested separately before taking the norm. The endpoint gaps use exact rational comparisons after bounding the positive exponential series by its geometric remainder.

```python
from fractions import Fraction as F
from itertools import product,combinations
from collections import Counter
from math import factorial,comb
from sympy import Matrix,diag,eye,zeros,Rational as R,Symbol,expand,diff

checks=Counter()
def test(label,ok):
    if not ok:raise AssertionError((label,checks))
    checks[label]+=1
# Exact Fourier transform on four sites per spatial axis.
grid=list(product(range(4),repeat=3))
V=len(grid)
zero=(0,0,0)
axes=range(3)
cs=(1,0,-1,0)
sn=(0,1,0,-1)
def shift(x,i,b):
    return tuple((t+b*(j==i))%4 for j,t in enumerate(x))
def sub(x,y):
    return tuple((i-j)%4 for i,j in zip(x,y))
def idx(x,y):
    return sum(i*j for i,j in zip(x,y))%4
def cos(x,y):
    return cs[idx(x,y)]
def ai(k,i):return 2-2*cs[k[i]]
def energy(k):return sum(ai(k,i) for i in axes)
bands={a:[k for k in grid if energy(k)==a] for a in range(2,13,2)}
def gram(k,i,j):
    x,y=cs[k[i]]-1,sn[k[i]]
    w,z=cs[k[j]]-1,sn[k[j]]
    return energy(k)*(i==j)-x*w-y*z,x*z-y*w
def real_kernel(points,i,j,d):
    r=t=0
    for k in points:
        X,Y=gram(k,i,j)
        p=idx(k,d)
        r+=cs[p]*X-sn[p]*Y
        t+=cs[p]*Y+sn[p]*X
    assert t==0
    return r
# M[a,d,i,j] has omitted scalar h(a)/(a*V).
M={(a,d,i,j):real_kernel(ks,i,j,d) for a,ks in bands.items()
   for d,i,j in product(grid,axes,axes)}
for a,ks in bands.items():
    tr=sum(M[a,zero,i,i] for i in axes)
    test("tau",F(2*3*tr,16*a*V)==F(3*len(ks),4*V))
    for b in bands:
        pair={d:sum(M[a,d,i,j]*M[b,d,i,j] for i,j in product(axes,repeat=2))
              for d in grid}
        test("covariance Parseval",sum(pair.values())==2*V*a*a*len(ks)*(a==b))
        for L in (0,1,2):
            near=[d for d in grid if max(min(k,4-k) for k in d)<=L]
            far=[d for d in grid if d not in near]
            total=sum(pair[sub(y,z)] for y,z in product(grid,repeat=2))
            test("double sum",total==V*sum(pair.values()))
            test("near far",abs(total)<=V*min(4,2*L+1)**3*max(map(abs,pair.values()))+
                 V*V*max((abs(pair[d]) for d in far),default=0))
    for i,j in product(axes,repeat=2):
        for d in grid:test("transpose",M[a,d,i,j]==M[a,sub(zero,d),j,i])
# Wick ordered pair. Each D has a factor -2 and the pair cost is -H/16.
test("connected factor",F(3*2*4,16**2)==F(3,32))

def leaves(i,j):
    rows=Counter()
    for x,y in product((-1,0),repeat=2):
        u=shift(shift(zero,i,x),j,y)
        rows[shift(u,i,1),j]+=1
        rows[u,j]-=1
        rows[shift(u,j,1),i]-=1
        rows[u,i]+=1
    return [(u,r,t) for (u,r),t in rows.items() if t]
def angular(k,i,j):
    x,y=ai(k,i),ai(k,j)
    return (x+y)*(4-x)*(4-y)
def weight(m,p):
    return 1/(1+m+F(energy(p),2))
def green(m,d):
    return sum(cos(k,d)*weight(m,k) for k in grid)/V
masses=(F(0),F(1,2592),F(-1,2592))
G={(m,d):green(m,d) for m in masses for d in grid}
for i,j in combinations(axes,2):
    terms=leaves(i,j)
    test("clover count",len(terms)==8)
    test("upper angular",sum(angular(k,i,j) for k in grid)==8*V)
    test("lower angular",sum(angular(k,i,j)*(ai(k,i)+ai(k,j)) for k in grid)==24*V)
    for a,ks in bands.items():
        z={}
        for d in grid:
            z[d]=sum(t*w*M[a,sub(d,sub(v,u)),r,s]
                     for u,r,t in terms for v,s,w in terms)
            test("real clover",z[d]==a*sum(cos(k,d)*angular(k,i,j) for k in ks))
        for m in masses:
            for p in grid:
                lhs=sum(z[d]*G[m,d]*cos(p,d) for d in grid)
                rhs=a*sum(angular(k,i,j)*weight(m,sub(p,k)) for k in ks)
                test("entrywise to convolution",lhs==rhs)
test("speed factor",F(4*2*3,16)==F(3,2))

# Infinite tails evaluated as rationals by Newton's formula.
rho=F(3,1)/(4-F(1,2592))
test("ratio",F(6,7)**2<rho<1)
def series(b,n):
    vals=[(1+n+j)**b for j in range(b+1)]
    value=F(0)
    for j in range(b+1):
        value+=vals[0]*rho**j/(1-rho)**(j+1)
        vals=[v-u for u,v in zip(vals,vals[1:])]
    return value*rho**n
for b in [8]+[4*j+2 for j in range(1,8)]:
    for M0 in (0,1,4,12,39,61,256,500):
        T=series(b,M0)
        test("infinite recurrence",T-series(b,M0+1)==(1+M0)**b*rho**M0)
        test("infinite majorant",T*T*F(1,7)**(2*b+2)<=rho**M0*factorial(b)**2)
for j,n,r in product(range(1,9),range(20),(1,2,11,59)):
    d=F((n+1)**2,r)
    g=F(2,r)
    test("coupling",d**j/g==F((n+1)**(2*j),2*r**(j-1)))

# Differentiate at u=0 and u=V*log(2) in a nondiagonal basis.
for V,seed in product((3,7,12),(1,2,5)):
    h=Matrix([1,-2,seed,3])
    R0=eye(4)-2*h*h.T/h.dot(h)
    eig=(0,2*V,2*V+1,2*V+3)
    H=R0*diag(*eig)*R0.T
    D=H/V
    X=Matrix(4,3,lambda i,j:i+seed*j+1)
    A=Matrix(4,4,lambda i,j:(i-j*seed)*(j+1))
    test("asymmetric",H*A!=A*H and A!=A.T)
    C=[A]
    for j in range(10):C.append(H*C[-1]-C[-1]*H)
    for T in (eye(4),R0*diag(*(R(1,2**t) for t in eig))*R0.T):
        for p in range(11):
            L=V*(D**p*T*A-A*T*D**p)*X
            B=V*(T*A-A*T)*D**p*X
            B+=sum((R(comb(p,j),V**(j-1))*T*C[j]*D**(p-j)*X
                    for j in range(1,p+1)),zeros(4,3))
            test("matrix derivative",L==B)
            if p:
                test("second difference",H**p*A-sum((comb(p,j)*C[j]*H**(p-j)
                     for j in range(p+1)),zeros(4))==zeros(4))
# After removing exp(-tau*u), the exact derivative polynomial on
# an energy block is (tau+w*delta)^p exp(-w*delta*u) with w=1/V.
tau=Symbol("tau",positive=True)
u=Symbol("u",positive=True)
w=Symbol("w")
for p,delta in product(range(15),(-5,-1,2,7)):
    T=(tau+w*delta)**p*(1-delta*u*w)
    test("first variation",expand(diff(T,w).subs(w,0)-
         delta*(p*tau**(p-1)-u*tau**p))==0)
for n in range(1,401):
    x=F(3,4)+F(n,800)
    test("curvature",2-8*x+4*x*x<=F(-7,4))
# q(v)=v^2 e^(-2v) has strictly smaller values at the endpoints.
# e^(1/2) lies strictly between the degree-three partial sum and
# that sum plus the first omitted term times a geometric majorant.
lo=sum(F(1,2**j*factorial(j)) for j in range(4))
hi=lo+F(1,2**4*factorial(4))*F(10,9)
test("left gap",F(9,16)*hi<1)
test("right gap",F(25,16)<lo)
print(dict(checks))
print("Independent exact checks",sum(checks.values()))
```

```text
{'tau': 6, 'covariance Parseval': 36, 'double sum': 108, 'near far': 108, 'transpose': 3456, 'connected factor': 1, 'clover count': 3, 'upper angular': 3, 'lower angular': 3, 'real clover': 1152, 'entrywise to convolution': 3456, 'speed factor': 1, 'ratio': 1, 'infinite recurrence': 64, 'infinite majorant': 64, 'coupling': 640, 'asymmetric': 9, 'matrix derivative': 198, 'second difference': 180, 'first variation': 60, 'curvature': 400, 'left gap': 1, 'right gap': 1}
Independent exact checks 9951
```

The revised peak checker gives 22,852 exact checks and the speed checker 3,556. My independent diagnostic gives 9,951, for 36,359 altogether. These checks do not independently certify (5). No interacting gauge simulation, external human refereeing, formal verification, milestone or score change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, internal AI reviewer and disclosed contributor to peak (5), under Li Botao, 14 December 2026, Los Angeles.
