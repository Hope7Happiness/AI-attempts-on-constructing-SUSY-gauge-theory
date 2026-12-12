# Independent AI technical review of the Wilson Ward leading-coefficient bounds

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) and [#149](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/149) · Wilson–Majorana · C14 and C18 at the B08 interface.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(7). The signs, degrees, normalizations and transported endpoint frames agree with the frozen PR239 inputs. The new lower bound applies for sufficiently large periods of the declared running family. Its log cost is sublinear in $t=N/3$ after division by $Z_{\rm g}^2$. These are highest-coefficient bounds. They assign no sign to either polynomial at a prescribed finite mass.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/bd6fa51405f7a1e0d809066b6c435d500f00e602) `bd6fa51405f7a1e0d809066b6c435d500f00e602` adds the first two files to its sole [parent and input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/3e219cd4244fdb40c252ff0aa2697d4fa638cf06) `3e219cd4244fdb40c252ff0aa2697d4fa638cf06`. The next five files agree with that main. The final three files were read from [frozen PR239](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/9942eea8a4cdf52620a997b54ae41ccb4e47ddd1) `9942eea8a4cdf52620a997b54ae41ccb4e47ddd1`. I compared `git ls-tree` and `git hash-object` on the files relative to `n1/research/joint65_20261211/` at the specified revisions.

| File | Git blob |
|---|---|
| `wilson_leading_pressure_dec12.md` | `eb1b7d0b5a1bfb6837f438c7bf87ab340066fe82` |
| `check_wilson_leading_pressure_dec12.py` | `bb20a87fc3d1e90955383b5ab77e6d246b0bda68` |
| `creutz_response_dec12.md` | `a9e8d13e15d12ecf0e5cbad2e574240345787795` |
| `electric_thermal_law_dec12.md` | `8c04257a1db4009561a18ff25846855a63fec957` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` |
| `../team_20261124/b08/README.md` | `d816ea77ee0583dfcd8c400ff978b31adf7b27d1` |
| `../continuum_20261124/all_slab_majorana_transfer.md` | `e43f6139774cd87ca54f764fa8f9705667c8726c` |
| `../cliff40_20261126/15/b08_bv_current_defect_20261201/mass/complete_heavy_mass_polynomial_margin.md` | `0178745115361ae7ba320b086b4eeb1d8d71af35` |
| `../cliff40_20261126/15/b08_actual_tuning_20261128/tuning/sources/full_ward_numerator_calibration.md` | `7045cdbdfecc4a2fb134032bbe202d44d89764ef` |
| `../cliff40_20261126/15/b08_physical_conditioning_20261128/inputs/absolute_original_determinant_anchor.md` | `78763b28c179c38dea01e473f99fcab8df8c4a31` |

## Highest powers, orientation and signs

The vacuum Pfaffian in the original $d_C\lambda$ convention is monic of degree $6V$ at each link configuration. In the two-row coefficient at temporal separation $u=t,t-1,t+1$, the first possible inverse power is $(m+4)^{-u-1}$. The time coordinate alone requires at least $u$ hops because $N-u>u$. At equality all hops run straight in time and the spatial endpoint is the origin. The spin projection is $(1+\gamma_0)/2$ to every positive path length by idempotence. The color factor carries the inverse adjoint of the ordered positive time product from the initial frame to the final one. Orthogonality gives the same real dot product upon transporting the final clover back to the initial frame with the positive time product. The longer route carries the spin seam sign at lower mass degree.

I evaluated the original spinor contraction with $C$ and $C\gamma_0$, using the charge transpose of the probe bivector. In the two readouts an equal electric plane gives $(2,-2)$ and an equal magnetic plane gives $(2,2)$ for either the $\chi$ or $S_0$ sink. The last equality follows from $\gamma_0(1+\gamma_0)=1+\gamma_0$. The $T_0$ sink gives $(-2,2)$ on matching electric planes and has no magnetic term. All unequal-plane traces vanish. The earlier slice of the centered difference carries $-1/2$ and the later slice loses two degrees. Consequently the highest possible coefficients of $\widehat c_1,\widehat c_2$ are $2(E(t)+B(t)),2(B(t)-E(t))$ at degree $6V-t-1$. Those of $\widehat s_1,\widehat s_2,\widehat\tau_1,\widehat\tau_2$ at degree $6V-t$ are

$$
 -E(t-1)-B(t-1),\quad E(t-1)-B(t-1),\quad E(t-1),\quad -E(t-1).
$$

Substitution into the two independent products gives $-2B(t-1)E(t-1)$ and $-4B(t)E(t-1)$ at the degrees in (1). The shift from $m+4$ to $m$ preserves each top coefficient. The leading vacuum coefficient removes the fermionic factor from these particular gauge integrals without changing the original integration in either product.

## The growing transported clover

The clover has coefficient $q^j/2$ per leaf in the basis $-i\sigma_j/2$. Dividing by $g=2/\sqrt\beta$ gives $x_f^j/4$. Moving a leaf to a common base uses its oriented transport. The additional positive temporal product carries the second clover to the first frame. A site-gauge change rotates both resulting vectors by the same adjoint matrix. Their dot product therefore permits a single open tree frame on each retained pattern.

The pure open-box proof uses internal Haar coordinates and boundary counts that apply to odd and even periods. Distributing the remainder gives sides in $[L,2L]$ for the stated large cutoffs. In each good box the logarithms satisfy the paper's estimates by the tree filling and the quadratic face bound. In particular $D\le C_A\beta^{-7/24}$ and

$$
 \sqrt\beta D^2\le C_A/L,\qquad
 (2R+1)D\le C_A\beta^{1/100-7/24}\le C_A/L .
$$

The first error bounds the additive error in a scaled face. Telescoping the product of unitaries gives the second error times the length of the corresponding linear face vector. Each oriented face occurs in at most a fixed number of translated endpoint lists, even at $u=0$. Thus the sum of squared linear endpoint lengths is at most $C_A v$, and Cauchy–Schwarz gives the claimed $C_A v/L$ change in the entire quadratic sum. Overlap of the transporting paths does not enter this multiplicity.

The expectation is exactly $M H(u)$ because one sums only whole translates and the unmodified periodic measure is translation invariant. The periodic Gaussian mean on this same set is $M H_{\rm f}(u)$. The boundary count enters through $M\ge V/2$ alone. It does not require bounding an omitted endpoint observable by a growing uniform supremum.

The absolute mark bound $C\beta E_{\rm box}$ leaves at least three quarters of the action on a bad box for sufficiently small real tilt of either sign. The pure bad-box estimate compares its integral to the Gaussian mass of that box, including the correct number of off-tree coordinates. On good boxes the projected real quadratic form has bounded norm and squared Hilbert–Schmidt norm at most $CV$ by endpoint multiplicity. Expanding the Gaussian log determinant at either sign gives its mean times $s$ plus at most $CVs^2$.

Deleting the crossing face rows from the periodic curl leaves exactly the open curl with unused link columns zero. The common range has codimension at most the number of deleted rows in each of the two ranges. The squared Hilbert–Schmidt distance of their projections is therefore at most $CV/L$. The mean error from the change of projection is at most $CV/\sqrt L$ by trace Cauchy–Schwarz, with the relative precision change costing at most $CV/L$. Multiplying by $|s|$ is paid by $CV(s^2+1/L)$. Removing the bad-box means costs at most $C|s|v_{\rm bad}$ in log, absorbed in the bad-box exponential. The sum over their choices fits in $CV\eta$ in log along with the pure partition comparison. Jensen at both signs of $\sqrt\eta$ now gives (3).

## Fourier calculation

Off the zero mode the curl projection diagonal is $(a_\mu+a_\nu)/(a_0+a)$. The four spatial or temporal base offsets multiply it by $\cos^2(p_\mu/2)\cos^2(p_\nu/2)$. For $a>0$ the coefficient of the inverse denominator at time $u$ is $e^{-|u|\omega}/h$, since $h=2\sinh\omega$. For an electric plane the constant in $1-(a-a_i)/(a_0+a)$ leaves only the coefficients $1/2,1/4,1/4$ at times $0,1,-1$ after the temporal clover average. For $u\ge2$ the remaining coefficient in the infinite integral, including the sign in $-E$, is

$$
 (a-a_i)\cos^2(k_i/2)\frac{e^{-u\omega}}h
       \frac{2+e^\omega+e^{-\omega}}4 .
$$

This gives the electric entry of (4). Two magnetic leaves give the stated spatial entry directly. The factor three counts the independent color columns. The spatial origin is a null set in this integral. For the finite sum one must retain the error there. The four-dimensional comparison before temporal integration has a bounded symbol, with gradient bounded by $C(1+u+|p|^{-1})$ away from the origin. The shell integral of $|p|^{-1}$ is finite, and the cells near the origin cost at most $C/N^4$. This gives the stated uniform $C(1+u)/N$ error.

Near zero, summing $a_i+a_j$ over spatial planes or $a-a_i$ over spatial axes gives $2a$ before the bounded positive clover factors. The radial measure times numerator divided by $h$ is bounded above and below by constants times the third power of the radius there. The stated annulus gives the lower bound and the exponential integral gives the upper bound. Uniformly up to $2R$ the combined absolute error is smaller than the lower scale because

$$
 R^4\sqrt{\eta}\le C\beta^{-1/600}\sqrt{1+\log\beta}\longrightarrow0,
 \qquad R^4(1+R)/N\longrightarrow0 .
$$

This proves (5) with the electric sign reversed before taking the positive estimate.

## Thermal extrapolation

I checked the unnormalized trace dictionary in the frozen determinant anchor (16)–(20). The final holonomy projects to invariant functions outside the line and equivariant adjoint vectors along it. The color inner product performs the entire endpoint contraction, with no extra dimension factor. Both two-step marks retain their two convolutions. Reversing the magnetic mark gives its adjoint, and reversing the electric mark gives minus its adjoint since the derivative is skew and the spatial weight is real. Thus $B(u)$ and $-E(u)$ have positive spectral expansions with $N-u-2$ neutral powers and $u-2$ adjoint powers. The remaining four steps are exactly the two marks.

Each summand in (6) is a nonnegative constant times $(\mu_j/\lambda_i)^u$. The transfer eigenvalues are strictly positive, so a positive sum at one separation stays positive throughout the stated range. Cauchy–Schwarz gives the neighboring log convexity. The secant slope from $R$ to $2R$ is bounded below by $R^{-1}\log(c/(16C))$ from (5), and every subsequent slope is at least that large. This proves (7) at the original thermal period without any replacement of the two distinct spectra. The upper bound follows by Cauchy–Schwarz in the positive gauge integral and the equal-time clover bounds from (3), reversing the electric sign there. Applying (7) at $t-1$ and $t$ and restoring $g^2Z_{\rm g}$ for each factor yields (2) for both polynomials.

## Checks executed

All **43,397** submitted assertions passed. My independent exact calculations passed **20,149** assertions.

* **637** checked full charge and Clifford contractions before simplifying the probe transpose, unequal planes, shortest temporal walk counts and both polynomial coefficients.
* **1,190** checked rational unit quaternion links on odd and even periods, all four orientations, gauge changes at both endpoints, the order of the temporal product, the coupling normalization and the color Cauchy bound.
* **4,096** checked positive finite convolutions in distinct symmetry sectors, skew electric reversal, full cyclic traces, both remaining transfer powers, log convexity and extrapolation beyond the initial interval.
* **3,612** checked direct cyclic matrix inversions with temporal clover averages, the contact terms, both signs away from contact and the growing-window exponents.
* **10,599** checked periodic and open incidence ranks over the two-element field, arbitrary remainder partitions, whole-pattern counts and bounded temporal endpoint multiplicity. Another **15** checked real orthogonal projections exactly over the rationals in two through four dimensions, including the Hilbert–Schmidt comparison.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
