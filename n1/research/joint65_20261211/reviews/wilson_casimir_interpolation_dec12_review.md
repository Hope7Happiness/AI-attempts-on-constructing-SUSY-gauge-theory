# Independent AI technical review of the Wilson kinetic interpolation

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana · C14 with C18 and current interfaces.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(4) for $\beta=4/g^2\ge4$ and finite integer band widths. Identity (3) holds on finite harmonic sums in both neutral and charged sectors. The stated bounded extensions for differential polynomials are at fixed volume. The output coefficients retain their label dependence. No thermal Schatten estimate for an unrestricted insertion follows from (3) alone.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/ec93e181de11ab354b4a03ef786b7d8817e5c375) `ec93e181de11ab354b4a03ef786b7d8817e5c375` has sole [parent and input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/f05edd12652ce05f09b14cd6e60ed7b399e4714e) `f05edd12652ce05f09b14cd6e60ed7b399e4714e`. Only the first two files were added. The remaining blobs agree with that parent. I compared `git ls-tree` with `git hash-object` on the files relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `wilson_casimir_interpolation_dec12.md` | `aaf1fc5d886d43630c7ebf7727ea3ea12b1a8f03` |
| `check_wilson_casimir_interpolation_dec12.py` | `2853ad1c78db3b843847ff5a47ad3eff949531f9` |
| `wilson_kinetic_transport_dec12.md` | `638320f46db1e1318213e67d8cd290322bcb3a58` |
| `wilson_temporal_products_dec12.md` | `a969bf6b875f832b55075eabd00533b7b8161232` |
| `wilson_mixed_moments_dec12.md` | `aba50ca419663d79fbac18cbc42ea8bcfc620948` |
| `wilson_static_frames_dec12.md` | `50a8bd4ef4273842443377c63415e876332d9eaf` |
| `../wilson_physical_flux_current/screening.md` | `b94a1c81f6fa372c762f1f9b66c21eb205e77c36` |
| `../wilson_signed_electric_flux/README.md` | `a05dd65782d515e86dafe15a0d18e70575f8b251` |
| `../wilson_physical_flux_current/ward_sectors_review.md` | `3bd2083dad01695b7132085f25759913261e3f6e` |
| `../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |

## Separation and interpolation

For $d\ge1$ and $y+d>\beta/8$ I get an explicit separation constant. If $y>2d$, then $y>\beta/12$ and $|n^2-n'^2|\ge y$. Otherwise $\beta<24d$ and $\beta+y<26d$, while distinct positive integers satisfy $|n^2-n'^2|\ge3$. In both cases

$$
 |x_n-x_{n'}|\ge\frac{1+y/\beta}{13(1+d)},\qquad
 |x_n|\le d(2y+d)/\beta .
$$

This also covers the band truncated at $n=1$. Thus the coefficient sum of $(x-x_{n'})/(x_n-x_{n'})$ is at most $C(1+d)^3$. The adjacent Bessel ratio is at least one by the monotonicity in integer order. The recurrence gives
$I_a/I_{a+1}=2(a+1)/\beta+I_{a+2}/I_{a+1}\le1+2(a+1)/\beta$.
For $n<y$ there are at most $d$ such factors, each at most $1+2y/\beta$. For $n\ge y$ the ratio is at most one. Multiplying the Lagrange factors and summing over at most $2d+1$ nodes proves (1) in this range.

## Complex disks at small spin

The integral defining $F$ is entire in $z$ by its even cosine series. At integer order the Fourier coefficient gives $I_n$ exactly. Only that discrete identification is needed. For $a$ in the indicated interval and $\mu^2=\beta z$ with $\operatorname{Re}\mu\ge0$,

$$
 |\mu+a|^2-|\mu-a|^2=4a\operatorname{Re}\mu\ge0,\qquad
 |\mu+a|\ge a,\qquad
 |\mu-a|\le\min(\sqrt\beta,\beta/a).
$$

In particular $u|\mu-a|\le1$ for $u=\operatorname{arsinh}(a/\beta)$. On the displaced segment the real exponent is $R\cos t-u\operatorname{Re}\mu+t\operatorname{Im}\mu$. The stated Gaussian bound follows, and the change of variable $\sqrt\beta\,t$ leaves a fixed integrable majorant times $\beta^{-1/2}e^{R-au}$.

With $s$ increasing from zero to $u$, the original horizontal integral minus the shifted one, before division by $2\pi$, is exactly

$$
 2\sin(\pi\mu)\int_0^u e^{-\beta\cosh s-\mu s}\,ds .
$$

For example $\mu=1/2$ at disk center parameter $a=1$ is allowed and gives a strictly positive difference. On either individual side the real exponent is $-\beta\cosh s-s\operatorname{Re}\mu\pm\pi\operatorname{Im}\mu\le-\beta+\pi\sqrt\beta$. Since $a\le\beta/8$ gives $R-au\ge\beta-a^2/\beta\ge63\beta/64$, the side contribution is absorbed uniformly. At $\mu=y$ the sine vanishes.

For this integer lower bound, removing $e^{R-yu}$ leaves the oscillatory phase $y(\sin t-t)$. The unsigned integral is at least $e^{-1/2}/(\pi\sqrt R)$ by restricting to $|t|\le R^{-1/2}$. The cosine deficit costs at most

$$
 \frac{y^2}{144\pi}\int_{\mathbb R} |t|^6 e^{-2Rt^2/\pi^2}\,dt
 \le C y^2 R^{-7/2}\le C R^{-3/2}.
$$

This proves the lower bound for large $R$ since $R/\beta$ is bounded. Compactness and the positive series cover the finite remaining orders. For the two exponentials one has $d(R-au)/da=-u$ and $|a-y|\le d$. Cauchy's unit disk bound divided by $I_y$ thus bounds each derivative divided by its factorial by $Ce^d$. The real divided differences obey the same bound by Rolle's theorem. Each Newton factor costs at most $1+d/4$ in coefficient sum since $2(y+d)/\beta\le1/4$. Summing through degree $2d$ proves (1) also at close nodes. At $d=0$ and at an unchanged label the multiplier is one.

## Order, scaling and physical projection

On spin $l/2$ the negative sum of generator squares has eigenvalue $l(l+2)/4$ in the stated Pauli normalization. Consequently $Xt_e-t_eX$ multiplies the input-to-output harmonic block by $x_n=(n^2-y^2)/\beta$. Different links commute in these left and right actions. The two output half convolutions contribute the full output eigenvalue. Multiplication by all interpolation polynomials restores exactly the input eigenvalue, including spectator links. Thus (3) uses no inverse convolution. At fixed volume the factorial Bessel series dominates every polynomial weight and every fixed order of differentiation. For the right side the adjoint places these derivatives after the smoothing multiplier, proving the stated bounded extension for differential polynomials.

On a single fundamental entry or its conjugate $f$, the commutator with multiplication gives

$$
 \delta_e f=-\frac3\beta f+
 8\sum_{\substack{1\le i\le3\\\mathrm{Pauli\ generators}}}
         (D_{e,i}f)\,D_{e,i}/\beta .
$$

Here $f$ is on the indicated link, and the coefficients in each $D_{e,i} f$ have absolute sum $1/2$. The new coefficient cost is at most $3/\beta+12$. The link Casimir commutes with its individual left derivatives, even though the derivatives themselves need not commute. The commutator product rule therefore keeps the factor order, increases length by at most one and costs at most $C$ times the present length. At most $2b$ applications give length at most $3b$. There are at most $3^b$ tuples since $2d_e+1\le3^{d_e}$. Multiplication of (1) and $\sum_e d_e\le b$ give the last inequality in (4), with the empty list giving the identity.

The harmonic projectors commute with both endpoint gauge actions and act trivially on Fock and static indices. Hence the Gauss projections commute with $K$, $t_e$ and $H_j$ on their own spaces. The iterated commutator of an end-projected word is the end projection of its iterated commutator. A single generator can leave the invariant space. Inserting extra physical projections between the letters would therefore change the calculation. The submitted proof keeps the two end projections, which is valid even for summands that are individually noninvariant.

## Checks executed

All **22,706** assertions passed from the pinned checker. My separate exact calculations passed **14,206** assertions.

* **7,402** used 176 bands at integral and rational couplings, with rational lower and upper enclosures of the positive Bessel series by summing until the first omitted term was below $10^{-90}$ times the partial sum and bounding the tail by a geometric series. They checked the gap, adjacent ratios, Lagrange coefficients, node evaluation and small-band divided differences.
* **5,328** checked 1,776 rational complex-order samples in the unit disks, including the square-root bounds and real side estimates.
* **1,214** used all three left quaternion vector fields on polynomials, checking the fundamental eigenvalue, centrality, the commutator coefficients, and nested operations on ordered multiplication and derivative words.
* **262** used explicit two-endpoint singlet projectors on the spin-zero and spin-half harmonics with static sectors. Rational trial spectral data tested the full rectangular identity and end projections. The reversed sign failed the controls. A projected single generator vanished where its projected square was nonzero.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
