# Independent crosscheck of the factor-nine scalar-reference repair

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/majorana65`; distinct internal AI review of `/root/overlap65`.
Date: 11 December 2026, Asia/Shanghai.
Input main: `caf5d4954de9e26069f46a8622224f4e525a65bb`.
Reviewed proof: `../overlap/inherited_classical_reference.md`.
SHA-256: `e1da4738c52b61ad69ee0f2537dc2cf47e6e19af0d92ae3c41a02d98a494b477`.
Git blob: `43a8625d120264ad506361a157e997961e90465d`.

## Disposition

Accept the corrected fixed-factor-nine scalar-reference estimate at its
stated scope. The earlier 65-independent-factor coordinate count was
insufficient because the first relative fine variables depend on the
intermediate coarse field. The final 130-factor argument includes that
dependence in both directions. I found no remaining mathematical gap in
the requested incidence, Hessian, relative-energy and logarithm-chart
arguments.

The geometric row and column sums in this review mean sums of the operator
norms of the three-by-three derivative blocks over free links. Each Lie
coordinate has its Euclidean norm, and the corresponding coordinate sup
norm is the supremum of those link norms. These block sums imply the
stated Euclidean spectral bounds by the Schur inequality. A claim about
raw scalar-entry absolute row or column sums would need an additional
norm conversion; it is not used here.

The final author text explicitly states the block-norm convention before
(22f); it agrees with the convention checked here.

This does not close the complete second physical block, the arbitrary-depth
induction, the unlifted physical source normalization or any new scoring
gate. The default additional credit is zero.

## 1. Incidence and the full relative filling

I read the exact pinned `intrinsic_hard_fiber_geometry.md`, including its
conjugated-plaquette difference identity and global relative-energy identity.
The factor-nine word proof uses the same identities with the actual longer
paths. The interchange maxima are 216 faces and 33 path edges. A fixed
face or edge belongs to words based in at most nine neighboring cells,
with at most 19680 free-edge words per cell. Repeated occurrences count.

The logarithm bound 100, the exponential bound one half and the factor
two in the conjugating-path difference give, for each complete free edge,

\[
\begin{aligned}
|v_e-w_e|^2\le{}&20000\cdot216
       \sum_{\text{face occurrences}}\|U_p-V_p\|^2\\
&+20000\cdot216\cdot33\,\theta^2
       \sum_{\text{path occurrences}}|v_f-w_f|^2.
\end{aligned}
\]

The two global occurrence bounds are respectively
`9·19680·216` and `9·19680·216·33`. Thus the single enlarged constant

\[
20000\cdot216^2\cdot33^2\cdot9\cdot19680
=179983619481600000=C_9
\]

bounds both global coefficients in (23). No independence of faces and no
uniform smallness of the other comparison field are assumed.

## 2. The Hessian constants and the stationary ball

For one original Wilson plaquette, the complete third variation has
absolute value at most one half of the product of the three sums of
incident link-variation norms. The factor is the original trace/action
factor four times three Lie-insertion factors of one half. Fixing one
edge leaves four choices in each of the other two slots and six incident
plaquettes. Hence the required Hessian Lipschitz constant is

\[
\frac12\cdot4\cdot4\cdot6=48.
\]

At the step reference the positive Hessian part is four times the sum
of squared plaquette differentials. The signed curvature term is bounded
by `24θ` times the complete coordinate squared norm. Differentiating the
relative filling therefore gives the lower coefficient

\[
\frac4{C_9}-4\theta^2-24\theta
\ge\frac3{C_9}-\frac1{144C_9^2}
\ge\frac1{C_9},
\qquad\theta\le\frac1{24C_9}.
\]

The positive part has upper bound 24 and its curvature error at most
`24θ`, so 48 is a valid upper endpoint. The reference force bound is
`6·2θ=12θ` per link. The 49 in the inverse series is consequently strictly
above the upper spectral endpoint. Its displayed rational sum is exactly
the sum of `12(4n+1)^4 q^n/49`.

The ball radius `24L_{9,0}θ` has fixed-point Lipschitz constant at most
`48·24L_{9,0}²θ≤1/2`. Its nonlinear image contribution is at most one
quarter of its radius, in addition to the one-half-radius force term.
The second restriction in (22d) bounds the Hessian change by
`1152L_{9,0}θ≤1/(2C_9)`. Thus the stationary spectral window
`[1/(2C_9),49]` follows with the stated constants.

## 3. Global energy is not inferred from a global Hessian

The relative trace identity is used at the actual stationary center.
The stationary comparison plaquette chord is bounded by
`(1+48L_{9,0})θ`. Its first-order signed remainder cancels after summing
all faces. The integral Taylor remainder has the factor one half; the
four-edge and six-plaquette incidences give the stated global coefficient
`12(1+48L_{9,0})θ`.

Write that existing stationary chord bound explicitly in the calculation:

\[
\begin{aligned}
&\frac2{C_9}
-2[(1+48L_{9,0})\theta]^2
-12(1+48L_{9,0})\theta\\
&\qquad\ge\frac3{2C_9}-\frac1{288C_9^2}
\ge\frac1{2C_9}.
\end{aligned}
\]

This proves the global relative-energy reserve on every supported field
in the principal chart. It uses the small curvature of the stationary
comparison field, not a Hessian bound throughout the large chart. The
coordinate segment needed for the action Taylor formula stays in the
Euclidean principal-log ball; it need not stay in the physical collar,
and no overlap inverse is evaluated on that segment.

## 4. The logarithm chart and the corrected hierarchical variables

For chord radius `19/10`, the scalar trace coordinate is at least
`−161/200`. The denominator in the logarithm integral is at least
`39(1+s)²/400`, giving

\[
2\left(\frac{400}{39}+\frac{160000}{4563}\right)
=\frac{413600}{4563}<100.
\]

This endpoint formula proves the claimed Lipschitz estimate even though
the set of matrices in that chord ball is not convex. The corresponding
Euclidean Lie-coordinate ball is convex.

Each based-tree root path has at most 32 physical edges, so a gauge-changed
physical edge uses at most 65. In the actual forward map, a crossing fine
link contains its relative fine exponential and an intermediate coarse
link; that coarse link contains its independent exponential and fixed
terminal reference. Thus 65 physical positions cost at most 130 variable
factors. In the inverse map, the two initial fine links of an intermediate
three-link hard product are tree identities. The intermediate reference
is therefore its solved last physical link, with one 65-link transformed
word. Dividing the transformed fine link by that reference costs at most
130 factors. Both words stay in the same two neighboring nine-cells.

Consequently the corrected block-norm constant is

\[
J_9=50\cdot130\cdot9\cdot19680=1151280000.
\]

Starting at the canonical stationary point, its coordinate radius is at
most `1/(96C_9)`. The inverse word therefore has chord at most
`65/(96C_9)<1/10`, strictly inside the declared logarithm domain. The
canonical coordinates are already inside that domain. The two Jacobian
bounds thus apply in a neighborhood of this stationary point. Since the
full force vanishes there, the Hessian transforms by congruence, without
an omitted second-coordinate-derivative force term. This gives exactly
the bounds `b_{9,-}` and `b_{9,+}` in (24).

The first relative-coordinate block of that transformed Hessian is the
actual first stationary Hessian with intermediate-field dependence kept.
The subsequent complete square and determinant identities therefore
identify the actual inherited Schur complement. They do not replace it
by its diagonal block or by another bare Wilson action.

## 5. Independent finite replay

I copied the exact checker, proof and manifest bytes to a temporary
directory and ran both checkers there, using the supplied immutable source
cache. This kept all author files unchanged. The replay passed 121257
exact assertions and all 15 byte/hash checks for the five source files.
The checker SHA-256 is
`8768a522775c779b4b98fd98a1dc0b5fdac4ee77bac70995f69b5a9028246412`.

The finite replay checks all 26244 fine-edge word identities, their
interchanges and lengths, the hierarchical tree, the stated counts and
the exact rational Schur examples. The independent analytic calculations
above justify the estimates that those finite identities alone do not
prove. No interacting physical integral, arbitrary-depth convergence,
human review or external formal verification is claimed.
