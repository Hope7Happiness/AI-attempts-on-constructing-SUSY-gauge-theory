# Independent AI technical review of the Wilson Ward relative estimates

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) and [#149](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/149) · Wilson–Majorana · C14 and C18 at the B08 interface.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept the corrected revision (1)–(6), the componentwise zero counts and the stated two energy restrictions. The relative and sign comparisons use (5) and the domain of (1). In particular the real endpoint parity assertion applies when both endpoints are in that domain outside the disks. A partner of a zero in $|m|\le s$ can lie outside this smaller disk.

## Immutable inputs and correction

The [first submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/cea775031a6eeacb649d0ae17d336845928dd123) `cea775031a6eeacb649d0ae17d336845928dd123` added only the proof and checker to its sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/f05a0c1712f3832a3db5bf1ce0579825eac6911a) `f05a0c1712f3832a3db5bf1ce0579825eac6911a`. I flagged the missing $\log(1/h)$ loss in the upper bound for ratios. The [corrected submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/54de4b3413ed556ff37aa0e4e7877aa68f2236f1) `54de4b3413ed556ff37aa0e4e7877aa68f2236f1` is its direct child. I checked the full diff and the corrected bound. This verdict applies to that corrected proof and unchanged checker.

Rows four through seven agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/3e219cd4244fdb40c252ff0aa2697d4fa638cf06) `3e219cd4244fdb40c252ff0aa2697d4fa638cf06`. The final two files are from [frozen PR239](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/9942eea8a4cdf52620a997b54ae41ccb4e47ddd1) `9942eea8a4cdf52620a997b54ae41ccb4e47ddd1`. I compared `git ls-tree`, the specified revision and `git hash-object` on each file relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `wilson_ward_relative_dec12.md` | `471ae69af8c7103c2615ce8fb776175bc32868a7` |
| `check_wilson_ward_relative_dec12.py` | `7c02b42f87eab928784add8aef26e4e5203205d3` |
| `wilson_ward_zero_count_dec12.md` | `989b89e4a3f325ea80894641fa856504b4780cf9` |
| `../wilson_compact_ward_root/wilson_current_relative_tail_20261212.md` | `cd4a28c268556d22e5960c87575541139b518eab` |
| `../wilson_compact_ward_root/README.md` | `db24747377d456be179062246e3d747adc75891a` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` |
| `../wilson_signed_magnetic_contact/README.md` | `0abbd3a91a4703fc628123cb4ee857b5f7d7bd21` |
| `../cliff40_20261126/15/b08_bv_current_defect_20261201/mass/complete_heavy_mass_polynomial_margin.md` | `0178745115361ae7ba320b086b4eeb1d8d71af35` |
| `../cliff40_20261126/15/b08_actual_tuning_20261128/tuning/sources/full_ward_numerator_calibration.md` | `7045cdbdfecc4a2fb134032bbe202d44d89764ef` |

## Covering and ratio bounds

All four zero lists, with repeated entries retained, have combined length $n\le CM$. At each of the finitely many scales one can choose disjoint marked disks until no further such disk remains. Each choice uses at least one previously unused entry, so selection terminates even for the continuum of possible centers. If a disk was skipped, it meets a chosen disk of at least its radius, and its center is covered by the chosen disk tripled. The total radius after tripling is at most $hs$ because the sum of the required entry counts is at most $n$.

Outside that cover the $j$th distance is at least $jhs/(3n)$. At $|m|\le2s$ every distance is at most $(2+3/2+12)s<16s$. Thus dropping factors $|m-m_j|/(32s)$ can only increase the product. For nonempty lists one common lower bound follows from

$$
 (h/96)^n n!/n^n
 \ge (h/96)^n\exp(1-n)
 \ge (h/(96e))^n .
$$

The empty total list gives product one. The real-part bound in (8) of the zero proof gives (1). In the first two ratios the partition powers are $2-2=0$, in the third $2-2=0$, and in the derivative $4-2\cdot2=0$. The same cancellations apply to $L_s$. Each ratio has an upper bound obtained by using the lower estimate on its denominator. Thus both directions can cost $CM(1+\log(1/h))$ in log as now stated. With $h=\alpha w/(32s)$ even doubled radii exclude length at most $4hs=\alpha w/8$. For $\alpha w\ge\beta^{-A}$ the per-volume log cost is at most $C_A\beta^{-2/5}(1+\log\beta)$ at the smallest scale.

## Restricting the actual integrals

A field-dependent gauge frame is valid for the pointwise norm estimate even when $\Phi$ varies under gauge change. The bound leaves $\Phi$ at the original field. The fixed probe and summed sink have cost at most $CN^3$ by the triangle inequality. If the multiplier is translation invariant one can use the two normalized sheets after summing translated configurations in the integral. The fixed-probe bound suffices for every multiplier in the statement.

On $|m|\le6s$ the pointwise vacuum and two-row estimates of the zero proof apply. Dividing by $|L_s|$, squaring, and increasing the fixed coefficient of $\sqrt{VE}$ still costs at most $CM$ in log after pure integration, since

$$
 V/\sqrt\beta\le Vs^5,\qquad
 V/N^2+\log(N^3/s)\le CM .
$$

The pure square mean of $1-\Phi$ is at most $e^{-D}$. Cauchy–Schwarz gives the one-factor error at most $\exp(-D/2+CM)$ in units $Z_{\rm g}|L_s|$. Every restricted or unrestricted factor has the same upper bound without the $-D/2$ term. Telescoping products of independently integrated rows therefore gives the determinant errors. For example the first differentiated product changes by

$$
 (P_\Phi-P)'\widehat\delta_\Phi+P'(\widehat\delta_\Phi-\widehat\delta).
$$

The second differentiated product changes by $(P_\Phi-P)\widehat\delta_\Phi'+P(\widehat\delta_\Phi-\widehat\delta)'$. The mass-independent restriction preserves polynomiality. For $|m|\le4s$, taking a Cauchy circle of radius $N^{-4}$ inside $6s$ costs at most $4\log N+CVN^{-4}/s$ in extra log. Thus (4) holds with the original $Z_{\rm g}^b|L_s|^b$ units also for the differentiated determinant combination.

After division by (1) the error exponent is at most $-D/2+CM(1+\log(1/h))$. Increasing $C_0$ in (5) gives $-D/4$. For the three relative errors of $P,\widehat\delta$ and the response numerator, the quotient involves one inverse denominator and the differentiated quotient its square. With $q=e^{-D/4}\le1/4$, the sum of their two induced error bounds is at most

$$
 q\left(\frac{2}{1-q}+\frac{3+q}{(1-q)^2}\right)
 \le \frac{76}{9}q<12q .
$$

For real masses the source traces are real also at a fixed field. In the canonical spin basis, conjugation by the block diagonal matrix with two copies of the real two-spin antisymmetric form sends each gamma matrix to its complex conjugate. It has determinant one and preserves the charge form. The adjoint link shifts, seam and clover components are real. The same spin change therefore intertwines conjugation for the normalized vacuum and the two traced readouts with $C$ and $C\gamma_0$, including their complementary minors. This argument survives a real measurable multiplier without imposing a symmetry on it. The individual relative errors are strictly smaller than one. Hence all four signs, and the sign of the derivative formed with a squared real denominator, are preserved off the cover.

## Matching and the two tails

Retained disks have distinct centers since the original selected open disks are disjoint. Pair tangencies exclude finitely many scale factors. For three noncollinear centers subtraction gives a point affine in the squared factor. The residual equation has nonzero quadratic coefficient if the linear vector is nonzero, and otherwise a nonzero linear coefficient from the first radius. For collinear centers the distinct projected midpoints give at most one consistent squared factor. Thus a common enlargement strictly between one and two can be chosen with transverse double intersections only.

The diameter of a connected component is at most the sum of its constituent diameters by chaining intersections. Hence a component meeting $|m|\le s$ has closure in $|m|\le(1+4h)s<2s$. Its boundary is outside the original cover, with finitely many piecewise circular curves. The strict comparison on every curve permits the stated straight-line homotopy without a boundary zero. The argument principle with outer positive and inner negative orientations counts exactly the zeros within the component. Matching with multiplicity on the whole component gives displacement at most $4hs$. Outside such components there are no other zeros in $|m|\le s$ by (1) and (6). On a real interval the endpoint product of signs detects parity with multiplicities. This admits a real double zero splitting into a conjugate pair.

The PR #518 multiplier equals one at $E/V\le3/2$. Half-coupling Markov gives exponent $V(9\log2-3\beta/4)\le-\beta V/2$ eventually. At $s=\beta^{-1/10}$ the cost $M(1+c\beta^{7/5})$ equals $V(\beta^{-2/5}+c\beta)$, sufficient for (5) at small fixed $c$. The displacement beats every fixed inverse power of $N$ since $\beta=4\log N$. For the stronger indicator the exponent is $-V(A/2-9\log2)$ and $M(1+c_A\beta^{2/5})=V(\beta^{-2/5}+c_A)$, as required for $A>18\log2$.

## Checks executed

All **13,849** submitted assertions passed. My independent exact calculations passed **28,385** assertions.

* **23,618** checked planar multisets, disjoint selection, tripled coverage, ordered distances, sublist products, generic enlargement and connected component diameters.
* **2,813** checked real polynomial rows with independent histories, nonconstant fractional restrictions, complex-mass square-mean inequalities, differentiation, telescoping and complex relative errors.
* **632** checked the charge and spin conjugations, source matrices, projected readouts and real traces.
* **1,322** checked a connected disk cycle enclosing a hole, strict boundary margins, translated multiple roots, excluded inner and outer roots, real parity and the two tail scales.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
