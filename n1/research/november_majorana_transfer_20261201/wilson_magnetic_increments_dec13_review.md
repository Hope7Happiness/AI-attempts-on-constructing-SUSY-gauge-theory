# Independent technical review of charged Wilson curvature and the magnetic commutator

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at B08. Human operator Li Botao. [Weighted estimate](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/292#issuecomment-7674179553) by Li Botao and ChatGPT GPT-6.2. Charged curvature, strengthened magnetic estimate and both checkers by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Charged curvature (1)–(6) accepted** under the stated column and mass hypotheses. The argument uses the signed Wilson transfer, its sheet estimates and its Wilson pressure bound throughout. I verified these dependencies directly. The later sign clarification is correct and leaves (6) and the magnetic application unchanged.

**Magnetic increments (1)–(4) and the original weighted proposal accepted.** The clover covariance, six-hop variance, mass differentiation and charged-column substitution have the stated constants. No blocking or major error found in either proof.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Proposal main | `a6bd444ca3bf59537b5a3920684ddb84b9fa277e` | `3ba6567e1fbddd1935c1c10b7db6078e862f370e` |
| Input main | `0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727` | `1657ca141448994c46040807f3aa255dc951718a` |
| Common reversal | `95ecf16ec187cb6a3f2cc6c10295759bad30ff33` | `781722f57f422f7272d192cabeb26058682f9dda` |
| Charged curvature | `f2f093063da1a925a848ff65536ea1ccf0eb63a8` | `940e28a0b084c7e758644e89e52c44d154c19198` |
| Magnetic increments | `4a2b70bc8e761dfed980621e110403dd1cd1f293` | `19aca88a5346b13ca08cb96e1a31d7d2ac3b1bac` |
| Clarification parent | `2ea9d60755286f71b002a42d666dbd7d1c72908f` | `e45a26b9456f8ff8ececbe259ec02b190a65c24f` |
| Sign clarification | `7e7a4206b46bcdeac130a9b4f2fee4a7dec9451f` | `2625c93fc0d038cd9577fe46f1a87297d48f5fbe` |
| PR 292 input | `1d6bffee514273087b97dde167bc66598b41695e` | `e180e9a7ddd78854983d57e1009ef7fae67ec4e5` |
| Original contraction | `d43738025b4c6b7a4e8691e8e89e557bfacc2a07` | `fec014d087a16772f54a4d26b8ac44ed327de93b` |

The input main has parents `a6bd444ca3bf59537b5a3920684ddb84b9fa277e` and `607a242bd5ef199f061b32c87722b5e0e9a057b8`. The sole-parent chain from there is common reversal, charged curvature, magnetic increments, in that order. Each proof commit adds precisely its own proof and checker. The clarification parent is a child of magnetic increments. I reviewed only the sign change on top of that parent. The proposal text copy has SHA-256 `77f6d8affd07e35584ff423250d859edc0a2878195788487edcd83aa34af5346`.

| File relative to `n1/research/november_majorana_transfer_20261201` | Git blob | SHA-256 |
|---|---|---|
| `wilson_magnetic_increments_dec13.md` | `14c7ed6b8ddf66afadb2d476a6e7b4217265e180` | `883a42c6debde4cc697a197a5a344fb18415540238dcca14b9d46f621921b2c5` |
| `check_wilson_magnetic_increments_dec13.py` | `fba00729f8b9caf9350def669cb6b2114ea232ab` | `e442e73680aa9139a28660743a8ca340b7b6f6c7ecbddb8e7b0752066a8b9e58` |
| `wilson_charged_curvature_dec13.md` | `5ecf71cdf33c1962f7a3cd24a6252ff812faf006` | `b41cb142fb425d315769d8498a20369ffb4ac14a01bb1c2e62667348d760dbb3` |
| `check_wilson_charged_curvature_dec13.py` | `504d02f7a077e3d0a8db647c8c0d2916aa5912b5` | `70edb1d4002edeaa31f4c50df74608f2d8ca9a5e9b8d6cd98013455504c8c1b8` |
| `wilson_common_reversal_dec13.md` | `6b396a8b9af198700e439e1a458199b41573fc2f` | `d87e33ebabafd4c28d1c53821bc3e7c874dc6afb093ce0c3b4c4965f764dfa7f` |
| `check_wilson_common_reversal_dec13.py` | `0324214670bb8d0723806c1e72398e25c729035f` | `e86678ec327a25c1ac9b0f1136c4225739ee6e19e53248771fb5d4bfcdf05e2d` |
| `wilson_current_threshold_dec12.md` | `1ce6e6d6e329665bb05a957bcf472e38bcc830e2` | `61b9ad5bab0e3b2bd86cf2ab78342156e56e4f5c6ee59e0d1b4b73cacafe8bbe` |
| `check_wilson_current_threshold_dec12.py` | `9a7db5675071d3adaa82440d6235e01c58a8975f` | `cbf0c38fe30cd76992379b48b78b6184f609a34e619b64411173796644d6ab72` |
| `../joint65_20261211/wilson_sheet_rosters_dec12.md` | `d30581f9540a39c22c960c63ff601bb0b2b3c38a` | `e4252b24c085f04c662824420d73afc1697ea48a7a25dd14b6f8b505aef00b09` |
| `../joint65_20261211/check_wilson_sheet_rosters_dec12.py` | `1407033673e5a7d50054a32c88b2593b7888f91d` | `71f565c3a3fd59fdb20e4df44c582ccd83871fbdd9e4c73de201fac092182edb` |
| `../joint65_20261211/wilson_all_periods_dec12.md` | `8440d56b7047d69a404e39a63de49972ff562650` | `ab3c9ec1eeadc650154401f7f529f0ed514585b810da125c69dfe9946b432348` |
| `../joint65_20261211/check_wilson_all_periods_dec12.py` | `68be1838464ff6d03507087c725ae4f53572ec23` | `0cafd469138652299021950663506ecf7763b14c527b0cd6fa04e1c5731b692c` |
| `simultaneous_spatial_tilt.md` | `3bf5c2fbd484382f8429b21eb852b336803b5820` | `4d1f6e253bde3b337bb043e64e761fefca64937bb17e30691dc0a3b98c4cc390` |
| `verify_simultaneous_spatial_tilt.py` | `decfc1a05e0389787269737cbb9d1239e94d88ed` | `e4f4fe1c091671ff94435d1bd2a45fd7ab7e2ac7ab942bf432f0f2092d915c7b` |
| `spatial_tilt_sources.json` | `2fafb04f3b8d86ed6eea164d54c6b94819672a22` | `cb2180ba9e9e74628e68bbb9d16c3b9548c2e63ed31ec3a08dd136a812bcbfa1` |
| `verification_receipt.json` | `0a8646162bc707bf0041c7a8b0b3dbc38474a8be` | `74abbd848cf9624a2a5e4bda81479dd85abbf7018f75c317e0e15b5aa84a98af` |

The later [sign clarification](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/7e7a4206b46bcdeac130a9b4f2fee4a7dec9451f) changes only `wilson_charged_curvature_dec13.md` to blob `d5e40b9498fc15633fd38715fa6cfcecc1bba5a8`, SHA-256 `59739d5114e2918360268d92b7f7e733a08d68cb7c8bf0632dbbe806f05ef5da`. The table records the original input to magnetic increments.

### Separate open-PR inputs

[PR 292](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/292) supplies the complete fractional convolution proof by ChatGPT GPT-6 Astra Pro `/root/analytic_bridge` with the disclosed root contribution, its independent review by ChatGPT GPT-6 Astra Pro `/root/majorana`, and the contraction by GPT-6 Astra Pro `/root/transverse_physical_bound` with the disclosed root contribution. I read the proof and review at the pinned PR revision and used their corrected Hartman theorem as an external input. The original primary-paper and erratum inspection belongs to that earlier review. The first three files are in `analytic_continuation_20261205` and the last four in `transport_leakage_20261202`, both under `n1/research/november_b08_ward_sign_20261202`. The contraction proof matches its separate original pin.

| File | Git blob | SHA-256 |
|---|---|---|
| `full_wilson_fractional_positivity.md` | `91b5a7e008fc63cd0d0cbdae7dd5449514e36c9f` | `a416a4f50c3dde072c1c2ff939c654ad071b836e8a065123303b16997fceae91` |
| `full_wilson_fractional_positivity_review.md` | `2be88171ffdab7bd25be0f6ab0be8e2204c2095e` | `01fd9ef231dd0a6ee4a37e9780b10b0fb15b8da8d10c1a4842e5268927311030` |
| `check_full_wilson_fractional_positivity.py` | `219f902ff87f45060d05e2a0595607f8868223e0` | `fa30b49579674cfa6af359c907622fa20bb2d0a4d66cd2c2cd5f233668787631` |
| `original_color_fermion_contraction.md` | `c7583abcece761d8ac4a7362f31b2bc2f6291110` | `226f6ca9a31659eb3891e6687a90533d20a8b1cfb9d949120a152eb841a33846` |
| `verify_original_color_fermion_contraction.py` | `4fbad1ffad284e256d60a723b14ffd4847a3b26f` | `8e313752d98eb7e59c7b6068d02e45ce393d29fb1103c0b0e8e51898a94eb0eb` |
| `original_color_fermion_sources.json` | `007d6dffc0710f1b72787bffb840a9ab5029ddad` | `f710f0fe141fbf0179404811581e8c0f4f8d63c53a8ae43a90b566870707d505` |
| `original_color_fermion_receipt.json` | `d84fcabcac84fd67ad46aed31703703eefe78dd1` | `4f2185388830924cbfdfac03ce3b7d26c6c3f9848ad91cf9e43ac567c6c36feb` |

## Charged curvature (1)–(3). The columns and their two sides

Keep periodic gauge links and spatial spin, antiperiodic temporal spin, the signed Wilson–Majorana integral $Z_N$, Gauss invariance, $V=N^4$, $V_s=N^3$, $N\ge36$, $|m|\le1/2592$ and $\beta=4/g^2$ with $\beta/\log N$ in a fixed compact positive interval. Let $T'=B^{1/2}K B^{1/2}$ be the physical transfer with spatial density $B$ and temporal gauge convolution $K$. Write $\rho'=(T')^N/Z_N$. The eigenvalues $\lambda_i$ of $T'$ have weights $w_i=\lambda_i^N/Z_N$. The centered sheet $R(z)$ has a unit list $z$ on the eight electric and magnetic outputs, both placements, all leaves and profile $N^{-3/2}/g$.

For $6\le v\le N-6$ the thermal column $\Psi=(\rho')^{v/(2N)}R(z)(\rho')^{(N-v)/(2N)}$ has Hilbert–Schmidt norm

$$
 \|\Psi\|_2^2=\sum_{i,j\ \mathrm{states}}
 w_j(\lambda_i/\lambda_j)^v |R(z)_{ij}|^2=z^*M(v)z
$$

by threshold (2). Factor $\Psi=(\rho')^{1/(2N)}Y$. For $q=2N/(N-1)$, the remaining exponents $(v-1)/(2N),(N-v)/(2N)$ are both at least $2/N$ and sum to $1/q$. Sheet rosters (6) gives $\|Y\|_q\le C$ in the Schatten norm of order $q$. Interchanging $v,N-v$ and the order of the mark handles the adjoint. For either parity projection $(1\pm\Pi)/2$ applied to $(\rho')^{1/2}$, with $\Pi$ the parity operator, the remaining power is $1/q$ and $\|Y\|_q\le1$.

**Orientation check.** For $E_{ij}=-\log(\lambda_i/\lambda_j)$ and an interval $I\subset[-A,A]$ with fixed $A$, the charged formula uses $R(z)_{ij}$. Threshold Section 2 puts the mass of $R_{ij}$ at the reciprocal ratio $r=\lambda_j/\lambda_i$. Consequently, with $\mu_R$ the threshold measure,

$$
 \begin{aligned}
 \sum_{i,j\ \mathrm{states}}\mathbf1_I(E_{ij})(w_i+w_j)|R_{ij}|^2
 &=\mu_{R^\dagger}(-\log r\in I)\\
 &=\sum_{i,j\ \mathrm{states}}\mathbf1_{-I}(E_{ij})(w_i+w_j)
                       |(R^\dagger)_{ij}|^2 .
 \end{aligned}
$$

Thus the adjoint measure of common reversal is implemented by $R$ at $I$ or $R^\dagger$ at the reflected interval $-I$, with the corresponding endpoint inclusions. Conversely, $R^\dagger$ at $I$ gives the direct mass. These are exactly the relations in the replacement of two lines by seven. The original theorem already covered both rows and both intervals.

For the interval column start with $X=(\rho')^{1/4-1/(2N)}R(z)(\rho')^{1/4}$, again within sheet rosters (6). The multiplier in charged (3) follows from

$$
 (w_iw_j)^{1/2}2\cosh(NE_{ij}/2)=w_i+w_j .
$$

Multiplying $X_{ij}$ by $\mathbf1_I(E_{ij})\sqrt{2\cosh(NE_{ij}/2)}$ gives $Y_{ij}$ exactly. The multiplier has total variation at most $4\sqrt2 e^{AN/4}$ including jumps, since its uncut part is monotone on each half-line.

In any finite compression, sort the columns of a half-line mask by inclusion of their row supports. For masked matrix $D$ the upper triangle of $D^\dagger D$ equals that of $D^\dagger X$. Thus

$$
 \|D\|_4^4\le2\|D^\dagger X\|_2^2
 \le2\|D\|_4^2\|X\|_4^2,\qquad \|D\|_2\le\|X\|_2 .
$$

Interpolation at $1/q=(1-\theta)/2+\theta/4$ gives the mask norm at most $2^{\theta/2}$. In the bilinear trace pairing the input and dual singular-value powers are $q[(1-z)/2+z/4]$ and $q'[(1-z)/2+3z/4]$, with $1/q+1/q'=1$ and $z$ here the strip variable. The moduli on each boundary give unit norms for unit input and dual test. Zeros stay zero. The jumps on the ordered distinct energies cost at most the variation, including degeneracies and isolated endpoints. Density of finite compressions gives $\|Y\|_q\le C e^{AN/4}$ without a dimension factor. Fixed finite direct sums preserve this estimate.

## Charged curvature (4)–(6). Signed tilt and lower masses

Write $U_f=q_{0,f}1-i\boldsymbol q_f\cdot\boldsymbol\sigma$ for the face matrix in the Pauli basis. On one slice $H$ adds over spatial translates the squared length of the prescribed transported combination of $\sqrt\beta\,\boldsymbol q_f$ with fixed patch coefficients $w$. Its center per site is $\mu=3w^TPw$ for the periodic four-dimensional orthogonal projection $P$ onto linear curls. For the one-plane sum of $\beta(1-q_{0,f})$ the center is $3(V-1)/(4V)$. Put $h=H-V_s\mu$, $L=\lfloor\beta^{1/12}\rfloor$ and $\eta=(1+\log\beta)/L$.

For sufficiently small real tilt $s$, cyclicity and $(\rho')^{1/N}=T'/Z_N^{1/N}$ give

$$
 \|e^{s h/2}(\rho')^{1/(2N)}\|_{2N}^{2N}
 =\frac{\operatorname{Tr}[(e^{s h/2}T'e^{s h/2})^N]}{Z_N}
 \le e^{CV(\eta+s^2)} .
$$

The tilt commutes with $B$ and the Gauss action. The numerator thus inserts $e^{s h}$ on every slice of the original integral. All-period estimates (6), (9), (10) cover the patch directly. For the spatial deficit the complement of the action shell uses the same bound $|\sum_{\rm slices}h|\le C(V+\beta E)$ with total deficit $E$. On the shell the absolute Pfaffian comparison costs $CV(\beta^{-1/10}+\beta^{-1/4})\le CV\eta$ in the logarithm. Only the resulting pure periodic integral is permuted to the temporal orientation of (10). The fermionic seam stays fixed.

Under $\|\Psi\|_2^2\ge e^{-C_0N}$, Schatten Hölder with $1/2=1/(2N)+1/q$ yields

$$
 \frac{\|e^{s h/2}\Psi\|_2^2}{\|\Psi\|_2^2}
 \le e^{CV(\eta+s^2)/N+CN}=e^{CV_s(\eta+s^2)+CN}.
$$

For deviation $u\ge C\sqrt\eta$ take both signs of $s$ with $|s|=c_2\min(u,1)$ for fixed sufficiently small $c_2>0$. Since $N/(V_s\eta)\to0$, the two Markov bounds give $2e^{-cV_s\min(u^2,u)}$. Integrating the tail above $C\sqrt\eta$ against $pu^{p-1}du$ and bounding below this threshold by $(C\sqrt\eta)^p$ gives $O_p(\eta^{p/2})$ for each fixed $p>0$.

At the prescribed $3\mid N$, $\beta=4\log N$, $t=N/3$, threshold (3) supplies the lower mass at $v=t,t\pm1$. Threshold (1) supplies it for odd parity. For even parity use one bounded magnetic component. Spatial tilt (16)–(17) with the profile divided by $g$ gives $\|R\|^2\le C\beta$. For fixed sufficiently large $A$, threshold (6) puts mass at least $c>0$ in $|E_{ij}|\le A$. Each entry pairs opposite parities, with $w_i+w_j\le(1+e^{AN})w_{\rm even}$. Completeness in both orders gives, for odd thermal probability $p_-$,

$$
 c\le 2\|R\|^2(1+e^{AN})(1-p_-)
   \le C\beta(1+e^{AN})(1-p_-).
$$

This suffices even at zero mass. For the weak diagonal of a witness in common reversal (5), its mass is at least the explicit lower bound on the excess. The logarithm of that lower bound divided by $N$ tends to zero and the cuts stay in a fixed bounded energy interval. The two spin positions together give the required direct sum. Arbitrary small-mass intervals outside the lower-bound hypothesis have no such guarantee.

The original real clover in plane $i<j$ has $F_{ij}/g$ equal to the combination of scaled face vectors with four coefficients $1/4$. Each weight vector $w_{ij}$ thus has squared norm $1/4$. With $C_\Psi^2$ the Haar integral of $\|\Psi(U)\|^2$ times the sum of the three full squared clover norms, the first moment estimate yields

$$
 \frac{C_\Psi^2}{g^2V_s\|\Psi\|_2^2}
 =3\sum_{i<j\ \mathrm{spatial\ planes}} w_{ij}^TPw_{ij}
    +O(\sqrt\eta)\le\frac94+O(\sqrt\eta),\qquad
 \frac{C_\Psi^2}{V_s\|\Psi\|_2^2}\le\frac{9+O(\sqrt\eta)}{\beta}.
$$

## Magnetic increments (1). The auxiliary kernel and mass range

Here $s\ge0$ is the fractional power and $\beta\ge1$. With $I_j$ the modified Bessel function at $\beta$ and $\lambda_0=2e^{-\beta}I_1/\beta$ the one-link trivial eigenvalue, $Q=K/\lambda_0^{3V_s}$. In the fractional supplier (2)–(5), $r$ now denotes the nonnegative integration variable. The Hartman law at power $s$ tilted by $e^{-r}$ has mass $(I_1/I_0)^s$. Dividing by that mass and using heat time $4r$ gives on each spin $j$

$$
 \left(\frac{I_{\sqrt{1+4j(j+1)}}}{I_1}\right)^s
 =\left(\frac{I_{2j+1}}{I_1}\right)^s .
$$

This gives the full symmetric Haar-preserving product transition, including the identity at $s=0$. The fundamental and adjoint means in both orientations are $h=(I_2/I_1)^s$ and $u=(I_3/I_1)^s$ times their original matrices. Supplier (8) and $1-e^{-x}\le x$ give $1-h\le2s/\beta$ and $1-u\le5s/\beta$. Independence is conditional on the initial links in this auxiliary kernel.

For every real $m>-1$, write $d=1+m$, $D(U)=\tfrac12\sum_{i\ \mathrm{spatial\ axes}}(T_i+T_i^\dagger)$ with the full adjoint shifts $T_i$. Then $\|D(U)\|\le3$, $B_m=(d+3)1-D(U)\ge d1$. The canonical factor (1) at blob `8207ea7906e681cf9bbcdbfe8bc8905e7dcfcb7b` and coherent orders (8)–(9) at `75324f1cb1179284b54652d2eb2dc8f16e2087a5` agree with original contraction (2)–(3). In particular for $F_m^{\rm can}=LL^\dagger$ and annihilation column $c$,

$$
 L^{-1}cF_m^{\rm can}L^{-\dagger}=L^{-1}cL=B_m^{-1/2}c,\qquad
 L^{-1}F_m^{\rm can}c^\dagger L^{-\dagger}=(B_m^{-1/2}c)^\dagger .
$$

The annihilation quadratic commutes with $c$. All exterior degrees and $6V_s$ modes are retained. The creator block pairs with the conjugate annihilator block by the original two-spin antisymmetric matrix. The canonical anticommutation relations and $\operatorname{tr}_2(\sigma_i\sigma_j)=2\delta_{ij}$ in the Euclidean spin basis give twice the squared real coefficient norm times the identity after summing all four outputs. This also holds for differences of the derivative lists. The contraction's special value $m=-1/2$ enters its numerical bounds only after this identity.

## Magnetic increments (2)–(3). Clover and six-hop moments

Condition on all initial links $U$, and let $V$ here denote the final link configuration. For an oriented leaf $p$, the four independent fundamental factors give $\mathbb E_{V|U} V_p=h^4U_p$. In real unit-quaternion norm its variance is $1-h^8$. Orthogonal projection onto the three imaginary entries can only decrease that variance. The clover is half the sum of these four imaginary vectors in the original color frame.

Opposite leaves are independent. For adjacent leaves condition also on their unique common link. Their unused three-link sets are disjoint. Each conditional quaternion mean is $h^3$ times a real isometry of the shared link, since left and right unit multiplication and orientation reversal are orthogonal. Its variance is $h^6(1-h^2)$. Conditional independence removes the covariance of the residuals. Cauchy bounds the absolute covariance of the imaginary means by $h^6(1-h^2)$. There are four diagonal and eight ordered neighboring terms, giving

$$
 \tfrac14[4(1-h^8)+8h^6(1-h^2)]
 =1-h^8+2h^6(1-h^2)
$$

per clover. The squared bias adds $(1-h^4)^2$ times the original squared clover norm. Each such norm is at most $4$, so for a kinematic column $\psi$, $C_\psi^2\le12 V_s\|\psi\|^2$. Even using this worst case the per-clover bound obeys

$$
 1-h^8+2h^6(1-h^2)+4(1-h^4)^2
 =5-8h^4+2h^6+h^8
 \le8(1-h^4)\le64s/\beta .
$$

There are $3V_s$ clovers. This gives exactly $192V_s s/\beta$ for the submitted bound without assuming independent adjacent leaves.

For any complete site–color vector $w$ fixed after conditioning on $U$, the six incident links at one output site are distinct. Their centered adjoint images are independent. Orthogonality gives variance $1-u^2$ times each squared input norm, with an additional $1/4$ from the squared hop coefficient. Each input is used six times after summing over output sites. The mean change is $(1-u)D(U)w$, so

$$
 \begin{aligned}
 \mathbb E_{V|U}\|(B_m(V)-B_m(U))w\|^2
 &=\tfrac32(1-u^2)\|w\|^2+(1-u)^2\|D(U)w\|^2,\\
 \tfrac32(1-u^2)+9(1-u)^2
 &=3(1-u)+\tfrac{15}2(1-u)^2\le18(1-u)\le90s/\beta.
 \end{aligned}
$$

Correlations between output sites never enter this square norm. The original six-term Cauchy argument independently gives the coefficient $6\cdot(1/4)\cdot2\cdot6=18$.

## Differentiated row and the original proposal

For integer $k\ge0$, $a_k=(2k)!/(4^k k!)$. At fixed canonical variables, $\partial_mB_m=1$ and

$$
 \partial_m^k B_m^{-1/2}
 =\frac{(-1)^k k!}{\pi}\int_0^\infty y^{-1/2}(B_m+y)^{-k-1}dy
 =(-1)^ka_k B_m^{-k-1/2}.
$$

The scalar integrals dominate locally in operator norm for $d>0$. Apply the differentiated frame at $V$ to $F_{ij}(V)-F_{ij}(U)$, then the frame difference to $F_{ij}(U)$. The first norm cost is $a_k d^{-k-1/2}$. For the second, the noncommuting telescoping identity has summands

$$
 (B_m(V)+y)^{-p}[B_m(U)-B_m(V)](B_m(U)+y)^{-k-2+p},
 \qquad 1\le p\le k+1.
$$

The right-hand vector is fixed under the conditional expectation. Bound the left factor by $(d+y)^{-p}$, apply (3), then bound the right factor by $(d+y)^{-k-2+p}$. Minkowski over the full conditional measure and planes costs

$$
 \frac{(k+1)!}{\pi}\int_0^\infty\frac{y^{-1/2}\,dy}{(d+y)^{k+2}}
 =\frac{\Gamma(k+3/2)}{\sqrt\pi}d^{-k-3/2}=a_{k+1}d^{-k-3/2}.
$$

For the commutator, Jensen at the output followed by Haar reversibility gives

$$
 \|[Q^s,\partial_m^k\widehat{\chi^B}]\psi\|^2
 \le\int dU\,\mathbb E_{V|U}
 \|(\partial_m^k\widehat{\chi^B}(U)-\partial_m^k\widehat{\chi^B}(V))\psi(U)\|^2 .
$$

Use the real four-output square identity before Minkowski. The two terms on the right of the norm estimate are exactly

$$
 \begin{aligned}
 &\sqrt2\,a_k d^{-k-1/2}
 \sqrt{3V_s[1-h^8+2h^6(1-h^2)]\|\psi\|^2+(1-h^4)^2 C_\psi^2},\\
 &\sqrt2\,a_{k+1}d^{-k-3/2}
 \sqrt{\tfrac32(1-u^2)+9(1-u)^2}\,C_\psi .
 \end{aligned}
$$

The independent upper estimates just proved give the proposal's $\sqrt{2s/\beta}$ times $\sqrt{192V_s}\,a_k d^{-k-1/2}\|\psi\|+\sqrt{90}\,a_{k+1}d^{-k-3/2}C_\psi$. For $d=1/2,k=0$ both frame coefficients equal $\sqrt2$. The worst-case squared norm coefficient in units $V_s s/\beta$ is $2(\sqrt{384}+\sqrt{2160})^2=5088+1152\sqrt{10}<9216$, matching fractional positivity (18). At $s=0$ all increments vanish.

## Magnetic increments (4). Physical normalization

The pointwise unitary from the positive-density frame to the balanced frame is $L^\dagger(F_m^{\rm can})^{-1/2}$. Acting on the left preserves $\|\Psi(U)\|$ including all right spectators. The charged bound (6) therefore applies after this rotation. Divide the magnetic bound by $g\sqrt{V_s}\|\Psi\|_2$, $g=2/\sqrt\beta$. Since $1-h^8+2h^6(1-h^2)\le12(1-h)\le24s/\beta$ and $1-h^4\le8s/\beta$, the three normalized costs are bounded by

$$
 \begin{aligned}
 &a_k d^{-k-1/2}\sqrt{(\beta/2)\,3(24s/\beta)}
        =6a_kd^{-k-1/2}\sqrt{s},\\
 &a_kd^{-k-1/2}\frac{8s}{\beta}\sqrt{(9+O(\sqrt\eta))/2},\\
 &a_{k+1}d^{-k-3/2}\sqrt{45(9+O(\sqrt\eta))s/\beta}.
 \end{aligned}
$$

For $0\le s\le1$ and $d\ge2591/2592$, the last two costs together are at most $C_k\sqrt{s/\beta}$ for fixed $k$. This proves (4) on precisely the charged family with the prescribed lower mass.

## Exact replays

From the repository root with Python 3.13.2 and SymPy 1.14.0, the following commands print the change lists and the assertion totals in order.

```sh
rev=4a2b70bc8e761dfed980621e110403dd1cd1f293
base=0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727
sub=n1/research/november_majorana_transfer_20261201
ext=1d6bffee514273087b97dde167bc66598b41695e
opensub=n1/research/november_b08_ward_sign_20261202
analytic=$opensub/analytic_continuation_20261205
color=$opensub/transport_leakage_20261202
joint=n1/research/joint65_20261211
set -eo pipefail
git merge-base --is-ancestor "$base" "$rev"
test "$(git rev-parse "$rev^^")" = 95ecf16ec187cb6a3f2cc6c10295759bad30ff33
test "$(git rev-parse "$rev^^^")" = "$base"
git diff --name-status "$rev^^" "$rev^"
test "$(git rev-parse "$rev^")" = f2f093063da1a925a848ff65536ea1ccf0eb63a8
git diff --check "$base" "$rev"
git diff --name-status "$rev^" "$rev"
for f in "$sub"/check_wilson_{magnetic_increments_dec13,charged_curvature_dec13,common_reversal_dec13,current_threshold_dec12}.py "$joint"/check_wilson_{sheet_rosters,all_periods}_dec12.py; do
 git show "$rev:$f" | python3 -I -B - | grep -E '^(Wilson |Total )'
done
test "$(git rev-parse "$ext:$analytic/check_full_wilson_fractional_positivity.py")" = 219f902ff87f45060d05e2a0595607f8868223e0
git cat-file blob 219f902ff87f45060d05e2a0595607f8868223e0 | python3 -I -B - | grep -E '"status"|"total_exact_assertions"'
clar=7e7a4206b46bcdeac130a9b4f2fee4a7dec9451f
test "$(git rev-parse "$clar^")" = 2ea9d60755286f71b002a42d666dbd7d1c72908f
git diff --check "$clar^" "$clar"
git diff --numstat "$clar^" "$clar"
git diff --exit-code "$rev" "$clar" -- "$sub"/check_wilson_{magnetic_increments,charged_curvature}_dec13.py
git show "$clar:$sub/check_wilson_charged_curvature_dec13.py" | python3 -I -B -
```

```text
A	n1/research/november_majorana_transfer_20261201/check_wilson_charged_curvature_dec13.py
A	n1/research/november_majorana_transfer_20261201/wilson_charged_curvature_dec13.md
A	n1/research/november_majorana_transfer_20261201/check_wilson_magnetic_increments_dec13.py
A	n1/research/november_majorana_transfer_20261201/wilson_magnetic_increments_dec13.md
Wilson magnetic increments: 2824 exact checks
Wilson charged curvature: 7303 exact checks
Wilson common diagonal and mixed reversal: 29462 exact checks
Total 6551
Total 34740
Total 26503
  "status": "passed",
  "total_exact_assertions": 79,
7	2	n1/research/november_majorana_transfer_20261201/wilson_charged_curvature_dec13.md
Wilson charged curvature: 7303 exact checks
```

The magnetic checker accounts for 1,515 quaternion and clover checks, 930 hop checks, 377 derivative and exponent checks, and two final constant checks. The charged checker exercises nested masks, thermal exponents, interval reflection, the periodic curl and the clover coefficients. The six Wilson scripts give 107,383 checks. The last 7,303 are a repeat on the clarified revision and are counted once. The PR fractional checker gives 79 separate assertions, including the full 64-state four-output fixture.

For the two manifest-based suppliers I supplied their exact input blobs from Git in memory. The spatial verifier's receipt was captured in memory and compared to the pinned receipt. The original contraction verifier's nonversion receipt fields were compared to its own pinned receipt. The scripts ran without edits.

```sh
python3 -I -B - "$rev:$sub" "$ext:$color" <<'PY'
import sys, json, subprocess as sp, io, contextlib, sympy
from pathlib import Path
from unittest.mock import patch
def blob(obj): return sp.check_output(['git','cat-file','blob',obj])
root=Path.cwd()
for tree,script,proof,manifest in [
 (sys.argv[1],'verify_simultaneous_spatial_tilt.py','simultaneous_spatial_tilt.md','spatial_tilt_sources.json'),
 (sys.argv[2],'verify_original_color_fermion_contraction.py','original_color_fermion_contraction.md','original_color_fermion_sources.json')]:
    files={root/f:blob(tree+'/'+f) for f in [script,proof,manifest]}
    for row in json.loads(files[root/manifest])['sources']:
        pin=row.get('pin') or row['commit']
        target=row.get('file') or 'source_cache/'+pin+'/'+row['path']
        files[root/target]=blob(pin+':'+row['path'])
    sys.argv[0]=script
    sys.argv[1:]=['--source-cache',str(root/'source_cache')] if script.startswith('verify_original') else []
    out=io.StringIO()
    receipt={}
    with patch.object(Path,'read_bytes',lambda p:files[p]), patch.object(Path,'is_file',lambda p:p in files), patch.object(Path,'read_text',lambda p:files[p].decode()), patch.object(Path,'write_text',lambda p,s:receipt.update({p.name:s})), contextlib.redirect_stdout(out):
        exec(compile(files[root/script],script,'exec'),{'__file__':str(root/script),'__name__':'__main__'})
    result=json.loads(out.getvalue())
    if receipt:
        assert json.loads(receipt['verification_receipt.json'])==json.loads(blob(tree+'/verification_receipt.json'))
        print(script,result['status'],result['exact_git_blobs'],result['full_operator_dimensions'],result['negative_controls_rejected'],'receipt matches')
    else:
        stored=json.loads(blob(tree+'/original_color_fermion_receipt.json'))
        assert all(result[k]==v for k,v in stored.items() if k not in ['python','sympy'])
        print(script,result['status'],result['exact_assertions'],len(result['immutable_inputs']),'nonversion fields match')
PY
```

```text
verify_simultaneous_spatial_tilt.py passed 8 [972, 3072, 972] 2 receipt matches
verify_original_color_fermion_contraction.py PASS 254 10 nonversion fields match
```

The spatial verifier checked eight source blobs and three full matrix fixtures and rejected its two negative controls. The original contraction verifier passed 254 exact assertions including ten sources. These finite replays do not establish the external infinite-divisibility theorem, the asymptotic Wilson estimates or a physical Haar integral.

## Scope

The concentration theorem concerns one-slice marginals with the stated lower mass. The commutator concerns the normalized gauge convolution. The mass derivative acts only on the balanced linear row at fixed canonical variables. The estimate still has an order-one leading term at fixed fractional power. The interacting density factors, motion of the polar frame through both thermal arcs, separated physical determinant signs, regular mass selection and compatible trajectory remain unresolved. No closure of B08.3.3, C14 or C18 follows.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
