# Independent technical review of the Wilson kinetic generator on the magnetic row

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at the B08 and E07 interfaces. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. The manuscript credits Li Botao and ChatGPT GPT-6.2 for the [profile prescription](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7687341324). Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(6) in the measured norms on both stated columns. No correction required.** The derivative at zero is the right derivative. The damping is relative to the original column norm. No comparison divided by the damped signal follows.

I previously authored geometric transport in the spectral count work and reviewed the residual boxes, defect cost, clipped normalization and lower Wilson count. I did not author this magnetic argument, its checker or the cited #292 work. I checked the supplier statements and their application here, with a separate derivation of the frame, spin, support and time estimates.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main and sole parent | `f073dbaf3f3caefe03f11efa0e5420c6e93fbf92` | `5d066e7dceb3146381c68422f3ec23013ee2b049` |
| Reviewed commit | `809bbc5cbbbc1af93c608ebed1fb1e113a9a029f` | `5faad42e4759c792a637173a5cce3268e318317e` |
| Separate #292 input | `1d6bffee514273087b97dde167bc66598b41695e` | `e180e9a7ddd78854983d57e1009ef7fae67ec4e5` |
| Canonical electric connection origin | `7afea40e945d02113c0045ad58025cbc67d4ed1d` | `412b5b992dbdd26af7e767b25983d6e5854b876a` |
| Original color contraction origin | `d43738025b4c6b7a4e8691e8e89e557bfacc2a07` | `fec014d087a16772f54a4d26b8ac44ed327de93b` |

The commit on `work/270-wilson-current-pressure` adds only the first two files below. The other files in this table agree with the parent. Paths in both tables are relative to `n1/research/november_majorana_transfer_20261201`. I calculated Git blob and SHA-256 hashes on the pinned bytes.

| File | Git blob | SHA-256 |
|---|---|---|
| `wilson_magnetic_generator_dec13.md` | `7f7f715d36921086cab865a35b4e9a3a9ba06564` | `16660338db07d16e9d5ed82c1a7523087a39b03ddaaece5bed7de408faa434a0` |
| `check_wilson_magnetic_generator_dec13.py` | `1dac4e8f9f11fc33a1b46b1d7e21a087db4f9148` | `f2eaa4470e703c9b2946a50eca3ed12f1b7f222da0042ad6c66906456ded7c7b` |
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

The following files were read from the separate #292 Git commit. Its connection and color contraction match the corresponding origin commits above. The full density connection is by ChatGPT GPT-6 Astra Pro `/root/vacuum_margin`, the electric connection by `/root/halo_source_transport`, and the color contraction by `/root/transverse_physical_bound`. The argument here only needs the ordinary one-step kernel, its spectrum and the measured estimates. No fractional Markov kernel theorem is needed for this proof.

| File | Git blob | SHA-256 |
|---|---|---|
| `../november_b08_ward_sign_20261202/analytic_continuation_20261205/complete_car_density_connection.md` | `9e5cc1d84873bb039fba306cca41d0905d825ce9` | `204993088b7c9da1d200fb09f564cb0014e750f2cfb1fb91a29828fdc0e6cc2a` |
| `../november_b08_ward_sign_20261202/transport_leakage_20261202/original_color_fermion_contraction.md` | `c7583abcece761d8ac4a7362f31b2bc2f6291110` | `226f6ca9a31659eb3891e6687a90533d20a8b1cfb9d949120a152eb841a33846` |
| `../november_b08_ward_sign_20261202/current_normalized_heavy_halo/connection/canonical_electric_metric_connection.md` | `8207ea7906e681cf9bbcdbfe8bc8905e7dcfcb7b` | `a11eede503f217134280cb098467f3114e7908c95c2b4d84703018e7621a49f1` |
| `../november_b08_ward_sign_20261202/analytic_continuation_20261205/full_wilson_fractional_positivity.md` | `91b5a7e008fc63cd0d0cbdae7dd5449514e36c9f` | `a416a4f50c3dde072c1c2ff939c654ad071b836e8a065123303b16997fceae91` |
| `../november_b08_ward_sign_20261202/analytic_continuation_20261205/full_wilson_fractional_positivity_review.md` | `2be88171ffdab7bd25be0f6ab0be8e2204c2095e` | `01fd9ef231dd0a6ee4a37e9780b10b0fb15b8da8d10c1a4842e5268927311030` |
| `../november_b08_ward_sign_20261202/analytic_continuation_20261205/check_complete_car_density_connection.py` | `3e304073958bf5165818afaf58bd513fd4c50c96` | `69ccf7936cbd907b34e298d105767edb7c6cd9a4eaf5756fb9ed452651bcdc40` |

All manuscript identifiers match the specified commits and blobs. KaTeX 0.16.21 parsed 12 displayed and 145 inline manuscript expressions in strict mode.

## Measured columns and transfer powers

Keep $V_s=N^3$, $\beta=4/g^2$ with $\beta/\log N$ in a fixed compact positive interval, $|m|\le1/2592$, periodic gauge links and spatial spin, antiperiodic time spin, negative Majorana exponent, charge divisor $\operatorname{Pf}(C)$ and the original signed partition $Z_N$. With $v$ the spatial weight, $L$ the canonical Fock factor and $K$ the full temporal gauge convolution, let $B=vLL^\dagger$, $G=B^{1/2}K^{1/2}=U T^{1/2}$, $T=G^\dagger G$, $T'=GG^\dagger$ and $\rho'=(T')^N/Z_N$. The transfer powers are physical, with right indices retained in the Hilbert–Schmidt norm $\|\cdot\|_2$.

I obtain exactly the domain of charged tails §1.

* The current columns have the form $(\rho')^{v/(2N)}R(z)(\rho')^{(N-v)/(2N)}$ or its adjoint, where in this formula $v$ denotes the real separation. The centered sheet $R(z)$ uses any unit polarization of the eight electric and magnetic outputs with constant spatial profile $N^{-3/2}/g$. For $0<\delta<1/6$ fixed, $\delta N\le v\le(1/2-\delta)N$ includes $N/3$ when $3\mid N$, and fixed shifts eventually.
* The compact signed-energy interval columns use the two weights $\sqrt{w_i+w_j}$, $w_i=\lambda_i^N/Z_N$, with transfer eigenvalues $\lambda_i$ of $T'$ and entry energy $E_{ij}=-\log(\lambda_i/\lambda_j)$. The entry with $R(z)_{ij}$ reads the reflected interval in the threshold convention. Adjointing the entire column also reflects the mask. Both orders of the sheet and either endpoint convention are allowed. The squared norm bound $e^{-C_0 N}$ from below applies to the total for a fixed finite direct sum. There is no separate bound required on every summand.
* With fermion parity $\Pi$ the two columns $(1\pm\Pi)(\rho')^{1/2}/2$ are included. All these classes allow the bounded real shifts with entry multiplier $e^{-r E_{ij}}$.

The full threshold (1)–(4) and §4 supply the current lower bound and shift comparability by the two exponential tails at integer clocks, covering any bounded real shift of the nearest integer. On a compact interval the weight ratio lies between $e^{-|r|A}$ and $e^{|r|A}$ for interval radius $A$. Parity commutes with $T'$, and the even probability lower bound uses charged curvature §4. The shift changes the current separation by $2r$ or $-2r$ in the adjoint case. In particular the further shifts by $\pm1/2$ used in charged slice remain permitted.

For $q=2N/(N-1)$ the charged tails (3) bound is $\|(\rho')^{-1/(2N)}\Psi\|_q\le C\|\Psi\|_2$. The fixed initial exponent in its interpolation is possible by sheet rosters (6), leaving both powers at least $2/N$. For the intervals the entry mask times $\sqrt{2\cosh(NE_{ij}/2)}e^{-r E_{ij}}$ has variation at most $Ce^{CN}$ on its compact support, including the jumps. The dual interpolation exponents give $1/q=1/2-1/(2N)$, so the exponential cost divided by the signal is raised to a power of order $1/N$. The polar change gives the same estimate for $\Xi=U^\dagger\Psi$ with $T^N/Z_N$. This permits the two exponential cut estimates for all listed columns. All constants may depend on the fixed bounds of these classes. An arbitrary profile in the multiplying row does not change the class of input signals.

## Frame and ordered angular derivatives

For the balanced potential column the change $L^\dagger\sqrt v B^{-1/2}$ has adjoint times itself equal to $B^{-1/2}vLL^\dagger B^{-1/2}=1$. Thus $X=L^\dagger\sqrt v B^{-1/2}\Psi$ has exactly the spatial marginal of $\Psi$. The alternative input $X=\Xi$ uses the kinetic centering unchanged.

The canonical electric metric connection (1)–(2) at #292 holds for $m>-1$. The signed pressure (2) density has exactly the required factor. For the complete annihilation column $c$, exterior power $\Gamma$ on all $6V_s$ modes and the pairing matrix $A_{\rm can}$ there,

$$
 L=e^{-c^T A_{\rm can}c/2}(\det B_m)^{1/2}\Gamma(B_m^{-1/2}),
 \qquad (1+m)1\le B_m\le(7+m)1 .
$$

The annihilation quadratics commute with the exponential. The exterior power gives the number coefficient in the order $B_m^{1/2}D(B_m^{-1/2})$. Thus for a one-link left derivative $D$,

$$
 \begin{aligned}
 L^{-1}DL
 &=\tfrac12\operatorname{Tr}(B_m^{-1}DB_m)1
   +c^\dagger B_m^{1/2}D(B_m^{-1/2})c\\
 &\quad-\tfrac12 c^T B_m^{-T/2}(D A_{\rm can})B_m^{-1/2}c .
 \end{aligned}
$$

The adjoint is $(DL^\dagger)L^{-\dagger}$. No bound on the large separate factors $L,L^{-1}$ is used. The #292 endpoint constants at $m=-1/2$ are unnecessary. Each positive-order hit of $B_m$ or $A_{\rm can}$ on the chosen link has bounded rank and norm from the two endpoint sites. In the inverse square root resolvent expansion put one hit in trace norm and each other hit in operator norm. With $j\ge1$ matrix hits the integral is bounded by

$$
 C_j\int_0^\infty y^{-1/2}(2591/2592+y)^{-j-1}\,dy<\infty .
$$

This controls every fixed ordered derivative of the connection in full Fock norm by singular-value decomposition of the quadratic coefficients and the canonical anticommutation relations. Leibniz applied to $DL^\dagger=((DL^\dagger)L^{-\dagger})L^\dagger$ gives the higher relative derivatives in the correct order.

Now use $Y=B^{-1/2}\Psi$, $d=D/\sqrt\beta$ and the incident-face weight $M$ of charged slice §2. For a spectator with transfer eigenvalue $\lambda_j$, the vectors $\xi_j=T^{-1/2}\Xi_j$ there obey $K^{1/2}\xi_j=Y_j$. For any fixed derivative power $n$ the two outer terms in mixed moments (6) become

$$
 \frac{(-1)^n}{2}
 \langle\xi_j,(d^{2n}T+Td^{2n})\xi_j\rangle
 =\operatorname{Re}
 \langle d^n\Xi_j^{[-1/2]},d^n\Xi_j^{[1/2]}\rangle .
$$

The reciprocal factors $\lambda_j^{\pm1/2}$ cancel. Charged tails (1) bounds the sum by $C_n\|\Psi\|_2^2$. The interpolation for $M^{n-i}d^i$ in charged slice §2 absorbs the lower orders, and polarization with $[d_i,d_j]$ equal to zero or a signed scaled derivative times $\beta^{-1/2}$ yields the ordered estimate

$$
 \|M^a B^{1/2}d_1\cdots d_bY\|_2\le C_{a,b}\|\Psi\|_2 .
$$

The left factor $B^{1/2}$ can be replaced by $L^\dagger\sqrt v$ inside this norm. Derivatives of $\sqrt v$ divided by $\sqrt v$ at scaled order $a$ are bounded by $C_aM^a$ by mixed moments §2. Only its local coefficient and polynomial identities are used. The period restriction in its earlier thermal theorem is avoided by the charged slice argument using all-period estimates. Leibniz on $X=L^\dagger\sqrt v\,Y$ and the relative derivatives above now bound all scaled derivative words on $X$.

For doubled spin $l_e$ on the link, $-4\sum_{j\ \mathrm{generators}}d_j^2=l_e(l_e+2)/\beta$. Integer powers give every required local spin moment, including odd orders by domination. On $\Xi$ this is immediate from charged tails (1). Once the undifferentiated damping in (3) holds, commutation of the labels with $Q=K/\lambda_0^{3V_s}$ gives

$$
 \|(1+l_e/\sqrt\beta)^r Q^t X\|_2^2
 \le \|(1+l_e/\sqrt\beta)^{2r}X\|_2\,\|Q^{2t}X\|_2 .
$$

This retains exponential damping after reducing its constant.

## Magnetic frame, spin support and odd locality

In the two coherent orders $c F_m^{\rm can}$ and $F_m^{\rm can}c^\dagger$, balancing gives $L^{-1}cL=B_m^{-1/2}c$ and its paired creator. For $A=g^{-1}\partial_m^k\widehat\chi_f$ the real coefficient in each plane is therefore

$$
 \frac{(-1)^k}{g}\frac{(2k)!}{4^k k!}\,
 B_m^{-k-1/2}(f_{ij}F_{ij}) .
$$

The profile multiplies the clover before the generally nonlocal frame. The derivative acts on the row at fixed canonical variables. The spin trace of two Pauli matrices and the creator pairing give twice the sum of squared coefficient norms times the Fock identity for the four outputs together, in either order, as in original color contraction (6). Each clover is half a sum of four imaginary unit-quaternion components, hence has color norm at most two. Using $g^{-1}=\sqrt\beta/2$ gives

$$
 \|A\|\le \sqrt{2\beta}\,\frac{(2k)!}{4^k k!}
     (2592/2591)^{k+1/2}\|f\|_2 .
$$

The norm $\|f\|_2$ sums squares over all three planes and all sites. In particular it is $\sqrt3$ for the stated physical profile.

For a fixed starting site the sum of absolute differentiated walk coefficients at length $n$, before $g^{-1}$, is at most

$$
 \frac{\binom{2n}n}{4^n}
 \frac{3^n}{(4+m)^{n+k+1/2}}
 \prod_{\substack{0\le d<k\\\mathrm{mass\ derivatives}}}
     (n+1/2+d)
 \le C_k(1+n)^k\left(\frac{3}{4-1/2592}\right)^n .
$$

This already counts the six choices per step. For the logarithmic multiplier $u_l=\log(I_1(\beta)/I_{l+1}(\beta))$, electric thermal law (11) and the Bessel recurrence give

$$
 \operatorname{arsinh}((l+3/2)/\beta)
 \le u_{l+1}-u_l\le \operatorname{arsinh}((l+2)/\beta)
 \le (l+2)/\beta .
$$

In fact $I_{l+1}/I_{l+2}=2(l+2)/\beta+I_{l+3}/I_{l+2}$ and the last ratio is bounded above by $\exp(-\operatorname{arsinh}((l+2)/\beta))$. The kinetic generator $H_K=-\log Q$ is the sum of $u_{l_e}$ over all spatial links. Tensor multiplication changes doubled spin by at most two per adjoint hop and one per fundamental factor, counting reversed steps and repeats. For a single clover leaf the total absolute change is at most $2n+4$, including windings. The support of the whole four-leaf row touches at most $n+16$ links. Only the tensor rule in kinetic transport (3)–(4) is needed, so its logarithmic walk cutoff does not enter.

For one bounded odd walk term $W$, choose the ordered $p$ links hit by the commutators. On their distinct members fix the label differences $\delta$. The input tuple projections $P_l$ and the output projections $P_{l+\delta}$ are each mutually orthogonal. Thus on any vector $Z$,

$$
 \left\|\sum_{l\ \mathrm{tuples}}P_{l+\delta}W P_l Z\right\|_2^2
 \le\|W\|^2\sum_{l\ \mathrm{tuples}}\|P_l Z\|_2^2 .
$$

With nonnegative input and output labels,

$$
 |u_{l+\delta}-u_l|
 \le\frac{|\delta|(l+|\delta|+1)}{\beta}
 \le C(1+n)^2\beta^{-1/2}(1+l/\sqrt\beta).
$$

Each hit contributes this scalar, including repetitions on a single link. The product of the final $p$ positive factors is at most the average of their $p$th powers. Applying the damped local moments to $Z=Q^t X$ costs $C_p(1+n)^{2p}\beta^{-p/2}e^{-cV_s\min(t,1)}\|X\|_2$ per choice. There are at most $(n+16)^p(4n+9)^p$ choices. This uses no decomposition over labels of all other links. The adjoint has the same bound since the commutator changes sign on adjunction.

Fix a walk shape, one plane and one output. The odd operators at two starts of periodic distance greater than $2n+8$ have disjoint fermion and gauge support, also after applying local Fourier multipliers. Their mixed anticommutator vanishes before any intermediate Gauss projection. For their profile sum $J$, use

$$
 \|JZ\|_2^2\le\langle Z,(J^\dagger J+JJ^\dagger)Z\rangle_2,\qquad
 \sum_{x\ \mathrm{sites}}|f_{ij}(x) f_{ij}(x-z)|
 \le\sum_{x\ \mathrm{sites}} f_{ij}(x)^2 .
$$

At the remaining displacements Cauchy uses the single-walk bounds for both adjoints and original terms. The square root of the displacement count costs at most $(4n+17)^{3/2}$. All polynomial factors are summable against the walk bound. The four outputs and three planes cost fixed constants. With the factor $\sqrt\beta/2$ this proves precisely the power $\beta^{(1-p)/2}$ in (1).

At each fixed cutoff $u_l\le l(l+3)/(2\beta)$, so all powers of $H_K$ act on the columns by the local moments and the finite number of links. The multiplying row is smooth there by the uniform lower bound for $B_m$. Finite harmonic truncations converge with each required product of spin weights. Ordinary Sobolev multiplication or the summable walk bounds therefore justify the unbounded commutators and their limits on these columns.

## Both cuts and damping

On the potential column let $H$ be the sum of the scaled plaquette deficits in one spatial orientation. Charged curvature (4)–(5) and the shifted factorization of charged tails (3) bound the log moment at small fixed $h>0$ by

$$
 CN+V_s\left[\frac{3(N^4-1)}{4N^4}h+C(h^2+o(1))\right] .
$$

The gap $4/5-3/4=1/20$ permits fixed $h$ with $Ch^2<h/40$, then sufficiently large $N$. Thus $H>4V_s/5$ has probability at most $Ce^{-cV_s}$. The pointwise frame change preserves this estimate. The cutoff commutes with $A$.

For a single normalized gauge step, Haar Cauchy bounds the conditional mean of a single plaquette Boltzmann factor by $\lambda_0(2\beta)/\lambda_0(\beta)$, which tends to $2^{-3/2}<e^{-1}$ by the one-link Haar density. The face graph has degree at most four in one orientation. Five-color Hölder gives conditional mean of $e^{-H/5}$ at most $e^{-V_s/5}$. The probability of the larger cutoff $H\le7V_s/8$ is then at most $e^{-V_s/40}$. Cauchy in the kernel gives the norm cost $e^{-V_s/80}$. Since $Q$ is a positive contraction, spectral Jensen on its square gives $e^{-V_s\min(t,1)/80}$ after this cutoff. This proves the potential damping in (3) and the corresponding estimate on $Q^t A X$ with the additional factor $C_k\sqrt\beta\|f\|_2$.

For the kinetic column, kinetic cut (6) at deviation $3/4$ implies an exponentially small probability for $H_K<3V_s/2$. This alone gives its undifferentiated damping in (3). To estimate $Q^s A\Xi$ take $j=\lceil\sqrt\beta\log\beta\rceil$ and $H_{\rm tr}$ from (5). Kinetic cut (4) controls the log moment at fixed positive $a$ of the sum of $l_e\log(1+l_e/\beta)$ over $l_e\ge j$ in each direction by $o(V_s)$. The shifted factorization already checked supplies kinetic cut (2), so the trace estimate continues to apply. Since $u_l\le4l\log(1+l/\beta)$, the probability that the high labels contribute more than $V_s/6$ in any one direction is at most $\exp(-aV_s/24+o(V_s))$. Outside the union of those events and the lower tail,

$$
 H_{\rm tr}\ge H_K-3V_s/6\ge V_s .
$$

Taking square roots proves (5). The capped one-link slope is at most $(j+2)/\beta\le1$ eventually. Every walk of length $n\le V_s/8$ takes this input to output energy at least $V_s-(2n+4)\ge V_s/2$, applying the support argument to each leaf individually. The omitted longer sum has norm at most $C_k\sqrt{\beta V_s}\,e^{-cV_s}\|f\|_2$ by the geometric walk estimate and Cauchy on the absolute profile. Subtracting this from the complete row leaves a short sum of norm at most $C_k\sqrt\beta\|f\|_2$. Splitting its input by (5) and using the output support on the good part proves the required kinetic estimate. No spatial cutoff is imposed on $\Xi$.

## Time expansion and Laplace integrals

For $\mathcal C_j=\operatorname{ad}_{H_K}^j A$ with $\mathcal C_0=A$,

$$
 \begin{aligned}
 \frac{d^p}{dr^p}(Q^r A Q^{s-r}X)
 &=(-1)^pQ^r\mathcal C_p Q^{s-r}X,\\
 Q^s A X-\sum_{\substack{0\le j<p\\\mathrm{Taylor\ orders}}}
    \frac{(-s)^j}{j!}\mathcal C_j Q^s X
 &=\frac{(-1)^p}{(p-1)!}
 \int_0^s(s-r)^{p-1}Q^r\mathcal C_p Q^{s-r}X\,dr .
 \end{aligned}
$$

Using the contraction on the left and (1) on the right proves (4), with $s^p/p!$. In particular the right derivative of the commutator on $X$ at zero is $-[H_K,A]X$.

For $u=\min(s,1)$ both ordered terms separately cost $C_k\sqrt\beta e^{-c_0 uV_s}\|f\|_2\|X\|_2$. Choose $L>4/c_0$, then $0<c<\min(c_0/2,1/(2L))$ also within the damping rate of (1). For $s\le L\log V_s/V_s$ use $p=2$. The first term after subtraction costs $C_k s e^{-csV_s}$ in the stated norm units. The remainder divided by $s e^{-csV_s}$ costs at most

$$
 C_k\beta^{-1/2}s e^{csV_s}
 \le C_k\beta^{-1/2}L(\log V_s)V_s^{-1+cL}.
$$

In the larger range the ratio of the separate bounds to $u e^{-cuV_s}$ costs at most

$$
 C_k\frac{\sqrt\beta\,V_s}{L\log V_s}V_s^{-c_0L/2},
$$

which is bounded as $\beta$ grows at most logarithmically. This proves (2), including zero by continuity. The supremum of $u e^{-cV_su}$ for $0\le u\le1$ is at most $1/(e cV_s)$.

For $b\ge1$ the inverse Laplace integral and the power integral after cancellation of the identity have the following bounds on $0<s<1$, for $0<\alpha<1$,

$$
 \begin{aligned}
 \int_0^1 s e^{-(b+cV_s)s}\,ds
 &\le (b+cV_s)^{-2},\\
 \frac{\alpha}{\Gamma(1-\alpha)}
 \int_0^1s^{-\alpha}e^{-(b+cV_s)s}\,ds
 &\le \alpha (b+cV_s)^{\alpha-1}.
 \end{aligned}
$$

Here $\Gamma$ denotes the scalar gamma function in this Laplace formula. The tails are bounded by $C_\alpha e^{-b-cV_s}$, proving (6). These are magnetic estimates for the normalized gauge convolution on prescribed columns. The mass derivative keeps the column and the canonical variables fixed. Neither the full two-arc Ward determinant comparison, the lower Ward sign nor a continuum claim follows.

## Reproduction

Run the shell block at the repository root under Python 3.13.2 with SymPy 1.14.0. The #292 checker reads two filenames for its own hashes. The in-memory adapter supplies the two unaltered Git blobs for those reads. No checkout of the separate commit is needed.

```sh
rev=809bbc5cbbbc1af93c608ebed1fb1e113a9a029f
sub=n1/research/november_majorana_transfer_20261201
up=1d6bffee514273087b97dde167bc66598b41695e
connection=n1/research/november_b08_ward_sign_20261202/analytic_continuation_20261205
git show -s --format='%H %T %P' "$rev^" "$rev" "$up"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in wilson_magnetic_generator_dec13.md check_wilson_magnetic_generator_dec13.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_wilson_magnetic_generator_dec13.py" | python3 -I -B -
python3 -I -B - "$up" "$connection" <<'PY'
import sys,subprocess
from pathlib import Path
from unittest.mock import patch
up,root=sys.argv[1:]
checker="check_complete_car_density_connection.py"
files={f:subprocess.check_output(["git","show",up+":"+root+"/"+f])
       for f in (checker,"complete_car_density_connection.md")}
with patch.object(Path,"read_bytes",lambda self:files[str(self)]):
    exec(compile(files[checker],checker,"exec"),{"__file__":checker,"__name__":"__main__"})
PY
```

```text
f073dbaf3f3caefe03f11efa0e5420c6e93fbf92 5d066e7dceb3146381c68422f3ec23013ee2b049 96d601d6f07390f0d1c848af32c4023ecf9e216e ee13550a197084151ea41fe2bf20ec1afe2a59c5
809bbc5cbbbc1af93c608ebed1fb1e113a9a029f 5faad42e4759c792a637173a5cce3268e318317e f073dbaf3f3caefe03f11efa0e5420c6e93fbf92
1d6bffee514273087b97dde167bc66598b41695e e180e9a7ddd78854983d57e1009ef7fae67ec4e5 8ff5abb41825ee199be224b8b0b541cc8d616796 bef3e2e6c60877b50d06715295cd48a310445365
A n1/research/november_majorana_transfer_20261201/check_wilson_magnetic_generator_dec13.py
A n1/research/november_majorana_transfer_20261201/wilson_magnetic_generator_dec13.md
7f7f715d36921086cab865a35b4e9a3a9ba06564
16660338db07d16e9d5ed82c1a7523087a39b03ddaaece5bed7de408faa434a0  -
1dac4e8f9f11fc33a1b46b1d7e21a087db4f9148
f2eaa4470e703c9b2946a50eca3ed12f1b7f222da0042ad6c66906456ded7c7b  -
{'support': 86672, 'capped slope': 86672, 'power difference': 86672, 'walk recurrence': 18, 'mass derivative': 108, 'commutator': 216, 'ordered Taylor': 216, 'orthogonal rows': 90, 'orthogonal columns': 90, 'disjoint supports': 64, 'shared link': 64}
Wilson magnetic generator: 260882 exact checks passed
{
  "status": "passed",
  "exact_assertions": 1660,
  "canonical_modes": 6,
  "all_fock_states": 64,
  "original_magnetic_outputs": 4,
  "original_coherent_orders": 2,
  "complete_magnetic_car_scalar": "1175257/1312200",
  "complete_frame_derivative_car_scalar": "568092269/537477120000",
  "proof_sha256": "204993088b7c9da1d200fb09f564cb0014e750f2cfb1fb91a29828fdc0e6cc2a",
  "checker_sha256": "69ccf7936cbd907b34e298d105767edb7c6cd9a4eaf5756fb9ed452651bcdc40",
  "scope": "exact full-Fock algebra; no physical gauge integral or separated-current sign"
}
```

The independent program below uses two spatial-color slots with two spins each, a nondiagonal positive inverse square root, a noncommuting tangent and complex skew pairing. It differentiates the exterior minors explicitly on all 16 Fock states and checks both four-output sums. The mass series is tested by squaring it. Separate rational bounds on the positive Bessel and exponential series include the geometric remainders. Products of torus characters give spin multiplicities, including repeat visits, and the final loop checks the Taylor remainder coefficients in both energy orders.

```python
from collections import Counter
from itertools import combinations,product
from math import factorial,comb
from fractions import Fraction
from sympy import Matrix,eye,zeros,I,Rational as Q,diag,expand,kronecker_product as kron,symbols

hits=Counter()
def check(key,ok):
    if not ok:
        raise ArithmeticError(key,hits)
    hits[key]+=1

# Two spatial-colour slots, two spins, all occupation degrees.
modes=range(4)
states=[S for j in range(5) for S in combinations(modes,j)]
unit=eye(16)
c=[]
for a in modes:
    f=zeros(16)
    for j,S in enumerate(states):
        if a in S:
            i=states.index(tuple(x for x in S if x!=a))
            f[i,j]=(-1)**S.index(a)
    c.append(f)
for i,j in product(modes,repeat=2):
    check("CAR",c[i]*c[j].T+c[j].T*c[i]==int(i==j)*unit)
def quadratic(B,number=False):
    return sum((B[i,j]*(c[i].T if number else c[i])*c[j]
                for i,j in product(modes,repeat=2)),zeros(16))
def exterior(B):
    return Matrix(16,16,lambda i,j:
        B.extract(states[i],states[j]).det() if len(states[i])==len(states[j]) else 0)
def eq(A,B):
    return (A-B).applyfunc(expand)==zeros(*A.shape)

J=Matrix([[0,1],[-1,0]])
R0=Matrix([[6,1],[1,4]])/8
R=kron(R0,eye(2))
dR=kron(Matrix([[1,-2],[-2,0]])/13,eye(2))
B=R**-2
dB=-R.inv()*dR*B-B*dR*R.inv()
check("noncommuting",B*dB!=dB*B)
A=kron(J,Matrix([[I,1],[1,2-I]]))/3
dA=kron(J,Matrix([[2,1-I],[1-I,1]]))/5
t=symbols("t",real=True)
W=R+t*dR
P=-quadratic(A+t*dA)/2
factor=(unit+P+P*P/2)*exterior(W)/W.det()
L=factor.subs(t,0)
dL=factor.diff(t).subs(t,0)
U=L.inv()
F=L*L.adjoint()
connection=(B.inv()*dB).trace()/2*unit+quadratic(R.inv()*dR,True)-quadratic(R.T*dA*R)/2
check("connection",eq(U*dL,connection))
check("adjoint connection",eq(dL.adjoint()*U.adjoint(),connection.adjoint()))
check("balanced isometry",eq(L.adjoint()*F.inv()*L,unit))
for i in modes:
    w=sum((R[i,j]*c[j] for j in modes),zeros(16))
    check("annihilator",eq(U*c[i]*F*U.adjoint(),w))
    check("creator",eq(U*F*c[i].T*U.adjoint(),w.adjoint()))

# Four output rows in the two coherent orders.
planes=[Matrix([[0,I],[I,0]]),-J,diag(I,-I)]
leaves=[Matrix([2,-1]),Matrix([-2,3]),Matrix([1,4])]
profiles=[[eye(2)]*3,[diag(2,-1),diag(0,3),diag(-1,1)],[zeros(2)]*3]
for k,test in product(range(5),profiles):
    coeff=(-1)**k*Q(factorial(2*k),4**k*factorial(k))
    Z=coeff*R0**(2*k+1)
    rows=[zeros(16) for _ in range(4)]
    target=0
    for matrix,f,y in zip(planes,test,leaves):
        w=Z*f*y
        target+=2*w.dot(w)
        for i,j,a in product(range(2),repeat=3):
            rows[i]+=w[a]*(matrix*J)[i,j]*c[2*a+j].T
            rows[2+i]+=w[a]*matrix[i,j]*c[2*a+j]
    check("full square",eq(sum((w.adjoint()*w for w in rows),zeros(16)),target*unit))
    check("reverse square",eq(sum((w*w.adjoint() for w in rows),zeros(16)),target*unit))
check("profile order",R0*profiles[1][0]*leaves[0]!=profiles[1][0]*R0*leaves[0])
# The normalized Taylor coefficients must square to the resolvent.
series=[(-1)**j*Q(comb(2*j,j),4**j)*R0**(2*j+1) for j in range(10)]
for j in range(10):
    check("mass derivative",sum((series[i]*series[j-i] for i in range(j+1)),zeros(2))
          ==(-1)**j*R0**(2*j+2))

# Disjoint fermion and gauge supports, allowing noncommuting contacts.
D=diag(0,2,5)
M=Matrix([[1,2,0],[-1,1,3],[1,0,2]])
for p in range(5):
    O=M.adjoint()*M
    S=kron(M.adjoint(),M)
    check("orthogonal shift sum",all(
        M[i,j]==(D[i,i]-D[j,j])**p*Matrix([[1,2,0],[-1,1,3],[1,0,2]])[i,j]
        for i,j in product(range(3),repeat=2)))
    for a,b in product(modes,repeat=2):
        L1=c[a]+I*c[a].T
        L2=c[b].T-2*c[b]
        if a!=b:
            check("odd locality",eq(kron(S,L1.adjoint()*L2)+kron(S,L2*L1.adjoint()),zeros(144)))
            check("common link",eq(kron(O,L1.adjoint()*L2)+kron(M*M.adjoint(),L2*L1.adjoint()),
                  kron(O-M*M.adjoint(),L1.adjoint()*L2)))
    M=D*M-M*D

# Rigorous rational intervals from positive series with geometric remainder.
from functools import lru_cache
R=Fraction
@lru_cache(None)
def bessel(x,n):
    term=R(x,2)**n/factorial(n)
    total=term
    for r in range(1,x+25):
        term*=R(x*x,4*r*(r+n))
        total+=term
    ratio=R(x*x,4*(r+1)*(r+n+1))
    assert ratio<1
    return total,total+term*ratio/(1-ratio)

def exponential(x):
    term=total=R(1)
    for n in range(1,4*int(x)+35):
        term*=R(x,n)
        total+=term
    ratio=R(x,n+1)
    assert ratio<1
    return total,total+term*ratio/(1-ratio)

for root,j in ((8,34),(12,60),(16,89)):
    beta=root**2
    check("threshold",exponential(R(j-1,root))[1]<beta<=exponential(R(j,root))[0])
    check("cap slope",j+2<=beta)
    check("one step",bessel(2*beta,1)[1]<2*bessel(beta,1)[0]*exponential(beta-1)[0])
    for l in list(range(17))+[j-1,j,j+1,beta,3*beta]:
        a,b=bessel(beta,l+2)
        d,e=bessel(beta,l+1)
        low,high=a/e,b/d
        check("Bessel upper",high**2+R(2*l+3,beta)*high<1)
        check("Bessel lower",low**2+R(2*l+4,beta)*low>1)

# Decompose products of SU(2) characters by their exact torus weights.
@lru_cache(None)
def spectrum(l,a,b):
    c=Counter({i:1 for i in range(-l,l+1,2)})
    for spin in [2]*a+[1]*b:
        p=Counter()
        for i,x in c.items():
            for j in range(-spin,spin+1,2):
                p[i+j]+=x
        c=p
    result={j:c[j]-c[j+2] for j in range(max(c)+1) if c[j]!=c[j+2]}
    check("multiplicities",min(result.values())>0 and
          sum((j+1)*m for j,m in result.items())==(l+1)*3**a*2**b)
    return tuple(result)

for n in range(16):
    # The four fundamental links of one leaf, with repeated adjoint visits.
    for l in (0,1,4,29,34,60,90):
        for pattern in ((n,0,0,0),(n//2,n-n//2,0,0),
                        (n//4,n//4,n//4,n-3*(n//4))):
            bounds=[]
            for i,a in enumerate(pattern):
                m=l+i
                out=spectrum(m,a,1)
                bounds.append(max(abs(j-m) for j in out))
                for j in out:
                    d=abs(j-m)
                    check("spin change",d<=2*a+1)
                    check("energy envelope",d*(max(m,j)+1)<=
                          24*(1+n)**2*(1+m))
            check("one leaf",sum(bounds)<=2*n+4)
            for cap in (34,60,89):
                budget=sum(max(abs(min(j,cap)-min(l+i,cap))
                         for j in spectrum(l+i,a,1)) for i,a in enumerate(pattern))
                check("truncated budget",budget<=2*n+4)

for side in (3,4,7,9,17):
    for n in range(12):
        near=[i for i in range(side) if min(i,side-i)<=2*n+8]
        check("periodic count",len(near)**3<=(4*n+17)**3)
        f=[((11*i+3*n)%17)-8 for i in range(side)]
        for shift in near:
            check("profile",sum(abs(x*f[(i+shift)%side]) for i,x in enumerate(f))<=sum(x*x for x in f))
        V=side**3
        check("cut margin",2*(V//8)+4<=R(V,2))

# Right-centered expansion with nonzero remainder at either sign of the gap.
for order in range(1,8):
    for left,right in product(range(7),repeat=2):
        for k in range(10):
            lhs=R((-left)**k,factorial(k))
            finite=sum(R((right-left)**j*(-right)**(k-j),factorial(j)*factorial(k-j))
                       for j in range(min(order,k+1)))
            if k<order:
                check("Taylor jet",lhs==finite)
            else:
                # Set z=1-r/s. Integrate z^(order-1+i)*(1-z)^(k-order-i).
                total=sum(R((right-left)**order*(-right)**i*(-left)**(k-order-i)
                            *comb(order-1+i,i),factorial(k)) for i in range(k-order+1))
                check("integral remainder",lhs==finite+total)
print(dict(hits))
print("Independent exact checks",sum(hits.values()))
```

```text
{'CAR': 16, 'noncommuting': 1, 'connection': 1, 'adjoint connection': 1, 'balanced isometry': 1, 'annihilator': 4, 'creator': 4, 'full square': 15, 'reverse square': 15, 'profile order': 1, 'mass derivative': 10, 'orthogonal shift sum': 5, 'odd locality': 60, 'common link': 60, 'threshold': 3, 'cap slope': 3, 'one step': 3, 'Bessel upper': 66, 'Bessel lower': 66, 'multiplicities': 228, 'spin change': 6788, 'energy envelope': 6788, 'one leaf': 336, 'truncated budget': 1008, 'periodic count': 60, 'profile': 480, 'cut margin': 60, 'Taylor jet': 1372, 'integral remainder': 2058}
Independent exact checks 19513
```

The 260,882 submitted and 19,513 independent exact checks total 280,395. The separate #292 checker passed 1,660 assertions, bringing the combined replay to 282,055. These calculations supplement the analytic review. No physical gauge simulation, formal verification, external human refereeing, milestone or score change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
