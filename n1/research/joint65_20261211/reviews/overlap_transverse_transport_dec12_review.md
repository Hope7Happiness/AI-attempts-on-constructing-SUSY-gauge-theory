# Independent AI technical review of transverse overlap gauge transport

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · Adjoint overlap · C14 and C18.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(12) and the simultaneous pure-gauge estimate (3) on the selected auxiliary rectangular torus. The long transports use the normalized quaternion means, with each endpoint cube fixed across slices. The result does not establish the corresponding estimate for two straight long sides, positivity after coupling the overlap Pfaffian or a bound on the massless denominator by itself.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/df7596cbc11f3d3c421a8212630a3d9fc3de5dfa) `df7596cbc11f3d3c421a8212630a3d9fc3de5dfa` has sole [parent and input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/27a1f7ceeaf530c5507ea4d5674a9faf37d64b9c) `27a1f7ceeaf530c5507ea4d5674a9faf37d64b9c`. Only the first two files below were added. I compared `git ls-tree` and `git hash-object` relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `overlap_transverse_transport_dec12.md` | `c8fe8cd4573bc29961c4aade5e47efafc16ccd54` |
| `check_overlap_transverse_transport_dec12.py` | `9307fd6c849f1f70bae4570d0f31401be746d28a` |
| `fan_rectangles_dec12.md` | `9e8efbf63f58b728916bc1caad30dffbe8054780` |
| `long_strip_dec12.md` | `7411edf29001ac00b3cb33d19dc6acf319ec6ba5` |
| `../overlap_adjoint_20261205/gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `../overlap_adjoint_20261205/original_plaquette_one_face_comparison.md` | `a0c6b792741644cd0523cbc5f958e30d370370b7` |

## Periods, strips and endpoint cancellation

With the original smooth collar divided by its identity value, the crossing convolution is positive and its kernel nonnegative. The one-bond halving comparison retains the entire collar. The period argument uses the boundary comparison from the fan calculation at $B/2$. The sum of the second differences over the even choices telescopes to the difference of two increments. Convexity bounds the lower increment using the secant from $B/2$ to $B$, and monotonicity of the log partition per slice bounds the upper one by $2\log Z(B)/B$. Thus the mean of the second difference divided by the selected period is at most $C V_s(1+\log\beta)/B^3$. Since $V_s\le8LB^2$, a single choice works in all three directions. The strip proof needs even period only in its transfer direction, and its two omitted sites cost at most twelve incident bonds for the present rectangular sections.

For distance at most $d$ there are at most nine runs, each at most $3d$ long, in the path from $x$ via $a,c$ to $y$. One run interchange uses at most $3d$ strips of width one. The good-slice error is therefore bounded by $Cdh$. Transport through one time gap uses at most three strips, giving $3h$ before normalization and $6h$ after it. This also excludes a zero mean there.

For a sample transport $P_{xa}P_{ac}P_{yc}^{-1}$ write its difference from $F$ as the parenthesized factor below. The endpoint contribution to the derivative in (4) is exactly

$$
 \mathbb E_{a,c}\left[
 (\delta P_{xa}P_{xa}^{-1})(P_{xa}P_{ac}P_{yc}^{-1}-F)
 -(P_{xa}P_{ac}P_{yc}^{-1}-F)(\delta P_{yc}P_{yc}^{-1})
 \right] .
$$

The remaining term differentiates $P_{ac}$. The two means in (2) have imaginary first variation at the identity. Ambient radial variation of an individual normalized link vanishes. The two fixed perpendicular coordinates of a middle step cost $d^{-2}$ by independence of the cube coordinates, even for overlapping endpoint cubes. Summing the squared individual suprema gives

$$
 C\left(d^2h^2\sum_{e\ \mathrm{bonds}}p_e^2+
                 \sum_{e\ \mathrm{bonds}}q_e^2\right)
 \le C(d^3h^2+d^{-1})\le C_b\beta^{-1/5}(1+\log\beta).
$$

## Reversal, remainder and projections

If the next slice is rotated by its temporal links, the path $P_{xa}(Y)$ becomes $U_0(x)P_{xa}(Y)U_0(a)^{-1}$. The temporal-gauge mean thus equals the original mean multiplied on the right by $U_0(x)^{-1}$. This relation also holds for the fallback prescription. It proves the scalar equality used when reintroducing the temporal Haar integral. Under reversal each mean becomes its quaternion conjugate. Multiplying the reversed difference on the left by $R_x$ and on the right by $R_y^{-1}$ gives the negative original difference. Thus the squared distance and the jump restriction are symmetric.

On the allowed segment $d\beta^{-7/20}\le\beta^{-3/20}$. All bond and mean normalizations stay regular. Four powers of the sum of chord increments on any sample path cost at most its length cubed times the sum of fourth powers. Averaging gives $CW$ with $W$ of Section 3. For the midpoint variation the difference vanishes on the diagonal, so its derivative there is $g(M)\Delta$. The symmetric square at parameter $t$ is even with coefficient $|g(M)\Delta|^2$ at order two. Its fourth derivative costs $CW$ by the product rule. The product of the two endpoint derivatives along that segment is even with the same constant coefficient and second derivative bounded by $CW$. Evaluation at one proves (7). The cutoff on bad slices is applied after this expansion.

Each fourth power costs $C\beta^{-2}$ against the halved crossing factor. Summing its coefficient gives $Cd^4\beta^{-2}$. On the remaining failed jumps the union of the paths occupies at most $Cd^3$ bonds and the absolute multiplier costs at most $Cd^2$, absorbed by the tail $\exp(-c\beta^{3/10})$. Compression preserves pointwise majorants and the even cyclic trace yields (8).

The mixed derivative of the Gaussian crossing kernel, divided by $\beta^2$, has the stated Gram multiplier $\beta^{-1}g_i(X)\cdot g_i(Y)-(g_i(X)\Delta)(g_i(Y)\Delta)$. Tensoring with the unchanged collar and compressing gives $D\le\beta^{-1}A_g$. There is no differentiation of the good-slice indicator. Under site rotations the output of each derivative block rotates at $x,y$ and the input at the endpoints of $e$. Every entry of that block times an invariant vector therefore survives projection over all remaining sites. The fan comparison (7) costs at most $(C\beta)^{C/p}$ in norm for these at most four omitted sites. Applying (5) proves the second bound in (9).

For interpolation, $\log Z(n+2)+\log Z(n-2)-2\log Z(n)$ is the sum of the unit second differences at $n-1,n,n+1$ with weights $1,2,1$. Each is nonnegative, so (1) absorbs every interpolation ratio after the Schatten root. The form upper bound $K\le\beta^{-1}A_g+|K-D|$ bounds the positive eigenvalues at $p=n\pm1$. At either odd exponent the cyclic integral is nonnegative. Hence $\|K\|_p^p$ is at most twice the sum of the positive eigenvalue powers. Interpolating to $n$ proves (6). No positive spectrum of $K$ is assumed.

## Tilted rotations and cyclic traces

The map $u\mapsto R_x^{-1}uR_y$ is a Haar isometry. The mass of the part of cell $i$ sent into $j$ equals the mass of the part of $j$ returned to $i$ by reversal. This gives the adjoint in the cell-probability inner product and Jensen gives contraction. The original temporal links must remain in this matrix transition. The scalar majorants can subsequently be integrated using the preceding gauge identity.

The representative jump is bounded by $\sqrt H+2\delta$, and the largest permitted tilt times the path bound costs $C\beta^{-7/100}$. The linear coefficient $S$ is skew-adjoint. In the even cyclic integral the trace over cells costs at most $m$ times the product of their operator norms. Cauchy–Schwarz against the unmarked integral leaves $\operatorname{Tr}A^n$ and at most $C^n\operatorname{Tr}(K+\delta^2A)^n$ before square roots. The quadratic remainder uses $Ct^2(K+\delta^2 A)$ directly. This yields (10). Since $B_0^2$ is positive and $B_0S+SB_0$ skew-adjoint, the strip perturbation inequality and Schatten Hölder give (11). The rest of the square contains two linear terms or one remainder and $|t|\sqrt{k_\beta}\le1$.

The projection $J$ integrates the initial cell with its probability and sums freely over the final cell. Thus the marked interval in (12) has precisely the conditional chain law with the indicators retained. The unmarked factor has norm $\|A\|_n^{n-l}$ at exponent $n/(n-l)$. Each pair uses exponent $n/2$, and an odd leftover uses $n$. The cell cost $m^{l/n}$ stays bounded since $m\le C\beta^{12}$ and $l/n\le1/(2\lceil1+\log\beta\rceil)$. The exponent in $lt^2 k_\beta$ is $103/100+4/25-6/5=-1/100$ before its logarithm.

A chain of positive entries differs from the exact transported initial quaternion by at most $(2l+1)\delta$. This is bounded by $C\beta^{-197/100}$, below the threshold $\beta^{-3/40}$. A Haar cap of fixed positive probability detects half the norm of any nonzero difference. With the mesh error the detectable fraction of the threshold is at least one third. The exponential tail therefore has exponent power $2/25-3/40=1/200$. Polynomially many starts, lengths and cubes cost no fixed inverse-power accuracy after increasing the strip constants. Reusing the same intermediate cube cancels the two interior rotations exactly. The two final errors have powers

$$
 27/100-1/5-3/40=-1/200,\qquad
 27/100+(1/5-1)/2=-13/100 .
$$

The second allows its additional square root of a logarithm. This proves (3).

## Checks executed

All **17,354** submitted assertions passed. My separate exact calculations passed **21,805** assertions.

* **2,801** used actual overlapping cube paths, normalized ambient link variations, noncommuting quaternion links and independent site rotations. In 123 derivative blocks the raw path mean derivative differed from the required result.
* **1,142** used rational expansions through fourth order with repeated and reversed links. All 60 one-sided squares had a nonzero cubic term. The mixed endpoint product canceled it in each case, leaving a nonzero fourth-order remainder in the symmetric calculation.
* **8,564** used 24 unit quaternions, five cells of unequal mass, all 576 rotation pairs and a matrix model with three possible slice configurations. Direct path enumeration agreed with the tilted trace in 18 cases including odd and even marked lengths. Replacing $J$ by the identity failed each control.
* **8,538** tested neighboring partition ratios, odd positive and negative spectral powers, even interpolation, skew perturbations of squares of indefinite matrices, Gaussian mixed derivatives and rational exponents.
* **760** checked the temporal-gauge and reversal identities with independent endpoint rotations, including 40 forced zero means.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
