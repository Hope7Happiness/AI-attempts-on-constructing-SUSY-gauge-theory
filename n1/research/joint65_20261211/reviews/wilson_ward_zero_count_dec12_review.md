# Independent AI technical review of the Wilson Ward complex zero count

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) and [#149](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/149) · Wilson–Majorana · C14 and C18 at the B08 interface.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(8) for the four stated full polynomials. The count includes multiplicities. Both determinant factors retain the original signed gauge integrations. The witnessing mass and the list of zeros in (8) can depend on the polynomial. This result locates no individual real zero and asserts no common-zero cancellation.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/f05a0c1712f3832a3db5bf1ce0579825eac6911a) `f05a0c1712f3832a3db5bf1ce0579825eac6911a` adds only the first two files to its sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/bd6fa51405f7a1e0d809066b6c435d500f00e602) `bd6fa51405f7a1e0d809066b6c435d500f00e602`, the third file's source. The next seven files agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/3e219cd4244fdb40c252ff0aa2697d4fa638cf06) `3e219cd4244fdb40c252ff0aa2697d4fa638cf06`. The last two are from [frozen PR239](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/9942eea8a4cdf52620a997b54ae41ccb4e47ddd1) `9942eea8a4cdf52620a997b54ae41ccb4e47ddd1`. I compared `git ls-tree`, the specified revision and `git hash-object` on each file relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `wilson_ward_zero_count_dec12.md` | `989b89e4a3f325ea80894641fa856504b4780cf9` |
| `check_wilson_ward_zero_count_dec12.py` | `775823cc53a80941e98e56e1ac9eaf35060eb42c` |
| `wilson_leading_pressure_dec12.md` | `eb1b7d0b5a1bfb6837f438c7bf87ab340066fe82` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` |
| `physical_1212/signed_radius.md` | `71057f789a1d39d6ef309601a30507b078cd8157` |
| `physical_1212/terminal.md` | `f4c6e9518e9e1178599a58cbfaf37fcf8608cee4` |
| `../overlap_adjoint_20261205/quaternion_averaged_gauge_frame.md` | `758052dfaf547cfd86084803f55afc19a83d09f7` |
| `wilson_all_periods_dec12.md` | `8440d56b7047d69a404e39a63de49972ff562650` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `../wilson_signed_magnetic_contact/README.md` | `0abbd3a91a4703fc628123cb4ee857b5f7d7bd21` |
| `../cliff40_20261126/15/b08_bv_current_defect_20261201/mass/complete_heavy_mass_polynomial_margin.md` | `0178745115361ae7ba320b086b4eeb1d8d71af35` |
| `../cliff40_20261126/15/b08_actual_tuning_20261128/tuning/sources/full_ward_numerator_calibration.md` | `7045cdbdfecc4a2fb134032bbe202d44d89764ef` |

## Integrated vacuum and minors

The negative exponent contributes $(-1)^{6V}=1$ to the leading vacuum term. Division by $\operatorname{Pf}(C)$ makes that coefficient one at each field. Integration gives $Z_{\rm g}$. The signed highest coefficients in the parent are $-2B(t-1)E(t-1)$ and $-4B(t)E(t-1)$ with respective degrees $12V-2t$ and $12V-2t-1$. Their difference of degrees is one. In $P'\widehat\delta-P\widehat\delta'$ the top coefficient is therefore their product at degree $24V-4t-2$. In particular the four normalized top coefficients are positive and have logs bounded below by $-CN$.

For complex mass $CD$ is skew under transpose. Charging by $C$ preserves singular values. In the unitary skew decomposition each nonzero pair contributes its common singular value once to the absolute Pfaffian. Unit rows give a wedge of norm at most one. Completing orthonormal rows to a unitary frame leaves the complementary Pfaffian up to phase. The squared modulus is bounded by the exterior norm of order $n-2k$, attained by saturating the smallest $k$ pairs. Remaining zero pairs make both sides zero. This verifies the use of the terminal calculation for the present possibly singular interacting matrix.

For the comparison factor, $\|\bigwedge^{n-2k}D_*\|\le|\det D_*|\,\|D_*^{-1}\|^{2k}$. On $1+A$ sum $\log x\le(x^2-1)/2$ over retained singular values. The sum of their squares is at most $n+2\operatorname{ReTr}A+\|A\|_{\rm HS}^2$. Thus the log cost for the **square** of the row maximum is at most $k+\operatorname{ReTr}A+\|A\|_{\rm HS}^2/2$ besides the comparison factor. Taking its square root yields (2).

The periodic frame bounds the squared adjoint chords. For a link rotation $R$, orthogonality gives $\operatorname{Tr}(R-1)=-\|R-1\|_{\rm HS}^2/2$. The free comparison is color scalar, so one has this exact trace cancellation for each forward and backward shift. A normalized thermal wave has uniform site amplitude $V^{-1/2}$ including the seam. Squaring the eight errors and summing over input waves costs the normalized inverse-square sum in (3). In the trace the inverse first moment is bounded by the square root of (3). The resulting cost is $C(V/N^2+\sqrt{VE})$.

I checked the pure comparison in the signed magnetic source. The ratio of the full convolution eigenvalues at half and full coupling is maximal at the scalar sector by monotonicity of the adjacent Bessel ratio. Its derivative is a tilted variance. The scalar radial substitution gives $2^{3/2}$ per link. Positive comparison and min–max for one orientation give $2^{3V/2}$ per halving. Halving each of the six orientations once gives $2^{9V}$ for all periods. Applying Hölder with exponent $\sqrt\beta$ after the quadratic inequality in the submission therefore costs at most $CV/\sqrt\beta$ in log.

The clover bound is $4\cdot6\cdot4=96$ in squared Hilbert–Schmidt norm. Distinct spatial sites occupy disjoint input columns, so the two profiles of amplitude $N^{-3/2}$ preserve this bound separately. Translation gives the original point versus sum **after** integration, also at complex mass. Periodic spatial differences telescope and the two temporal weights have absolute sum one. These estimates give the claimed upper bounds by integrating absolute values. The mass polynomials still use the two independent signed integrals in each determinant.

## Complex free comparison and arc

The free symbol is normal since its spin term is $i$ times a Hermitian matrix. Squaring that Hermitian matrix gives the sum of the four squared sines times the identity. Expanding the modulus gives the displayed six-pair identity. Saturation requires every pair of cosines to have product one. The temporal shift excludes the zero corner. The period parity excludes simultaneous $\pi$ in either the temporal or the three spatial directions. Each corner is at distance at least $\pi/N$.

Near each corner the absolute cosine sum is $4-r^2/2+O(r^4)$ and the sine norm is $r+O(r^3)$. Thus $1-|\lambda|$ is bounded below by $c r^2$ and the unsigned angular displacement is $r/4+O(r^3)$. For $1/2\le |z|\le1$, the polar square is the squared radial deficit plus $2|z\lambda|(1-\cos(\arg(z\lambda)))$. Circular distance dominates the difference of unsigned displacements. Absorb the cubic term using the radial deficit. This gives the uniform lower bound in the paper, including angular alignment. For $|z|<1/2$ the deficit is at least $1/2$.

Thickening the annular intersection by a thermal cell gives outer radius at most $2h+C/N$ and width at most $8w+C/N$. A populated shell has $1/N\le 2h/\pi$. Its normalized count is at most $Ch^3(w+1/N)$. Starting the angular bands at $h^2$, the normalized contribution is at most

$$
 C h^3\left(\frac{2}{h^2}+\frac{4}{3Nh^4}\right).
$$

Both geometric series over dyadic $h$ are bounded down to $h\ge\pi/(2N)$. The radial deficit alone gives the $CN^2$ operator bound. This proves the complex form of (3).

Writing the normalized reverse polynomial as $(z/4)^d Q(4/z-4)$ shows its constant coefficient is the original leading coefficient. The corresponding free reverse polynomial has constant one. Thus $F_Q$ is holomorphic through zero with the stated positive value. On the circle, $|4+m|=4+s$. A mass variation of radius $N^{-4}$ stays in $|4+m|\ge4$. The free Pfaffian log derivative is half the trace of the free inverse, bounded by $6V\|D_{\rm f}^{-1}\|$. The variation costs at most $CVN^{-2}$ and one Cauchy derivative costs $4\log N$ in log. These costs and the reversal powers $0,2t,2t+1,4t+2$ fit in (4).

The negative part of the circle log has normalized integral at most $CV/\sqrt\beta+CN$ by subharmonicity and (4). The arc has normalized measure $s/(16\pi)$. At a witness there, $|m_0-s|\le (4+s)s/16\le s/2$ and $1/(s\sqrt\beta)\le s^4$. Removing the reversal power costs at most $CN\le CVs^4$, which proves (5).

## Comparison at zero and analytic factor

On the upper band the massless lower bound exceeds $80s$ and is at least a fixed multiple of $|p|$. A complex shift of magnitude at most $32s$ leaves at least three fifths of that lower bound. On the lower band each comparison inverse has norm $1/s$ and at most $CVs^4$ waves contribute. This costs at most $Cs^2$ in (3). The extra free-to-comparison difference times $D_*^{-1}$ has bounded norm there since $|p|\le Ks$. Its rank, trace modulus and squared Hilbert–Schmidt norm are bounded by $CVs^4$. The cross term in the squared norm is absorbed by twice the two individual squares.

The spin determinant per wave is the square of the quadratic in the displayed $L_s$. Three colors and the determinant square root give its third power. On a scalar wave the square root is $s^6$. All factors are nonzero on the stated disk. At $m_0$ the real part is at least $s/2$ and the low-wave norm is at most $C_Ks$, giving a log comparison with $p_{\rm f}$ of magnitude at most $CVs^4$. For (6) the differentiated products cost at most $CVN^{-4}/s+4\log N$ in extra log using the same Cauchy circle inside the $32s$ disk. This fits in $CVs^4$.

Jensen about $m_0$ at radius $24s$ or slightly larger stays inside $30s$. Each listed zero contributes at least $\log2$ and $|m|\le s$ lies inside the list disk. After removing the Blaschke factors, the zero-free quotient has a holomorphic logarithm. Its real part is bounded above on the boundary and below at the center as claimed. The Harnack factor to $8s$ is at most $(10+8)/(10-8)=9$. The radius-$s$ Poisson gradient bound at $|w|\le6s$ costs a constant times $1/s$. For $|a_j|<r$ there,

$$
 \frac{16}{9}\le
 \left|\frac{32sr}{r^2-\overline{a_j}w}\right|\le8,\qquad
 \left|\frac{\overline{a_j}}{r^2-\overline{a_j}w}\right|
 \le\frac1{4s}.
$$

Multiplying each removed factor back as $(w-a_j)/(32s)$ times the displayed ratio proves (8) using (7), since $|m|\le4s$ implies $|w|\le11s/2$. The common $L_s^2$ cancels from the quotient on its domain.

## Checks executed

All **11,824** submitted assertions passed. My independent exact calculations passed **11,159** assertions.

* **990** checked complex unitary congruences, direct complementary Pfaffians at zero, one or two vanishing pairs, attainment, exterior products and the trace budget with nondiagonal comparison matrices.
* **7,254** checked exact shifted-grid shell histograms at both corners on twelve odd and even periods from 36 through 258, thickened annuli, rational angular bands and dyadic bounds.
* **596** checked the charge and Clifford identities, complex spin symbols, saturation, determinant powers and differentiated determinants.
* **1,200** checked rational quaternion rotations, chord traces, clover norms and finite translation averages with the two sheet normalizations.
* **1,119** checked the differentiated polynomial, reversal through infinity, arc and disk geometry, Blaschke removal and the recovered logarithmic derivative.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
