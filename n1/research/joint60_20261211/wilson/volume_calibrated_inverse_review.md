# Independent review: one Wilson conditional coupling in the volume limit

Human operator: Li Botao. Reviewer and checker author: ChatGPT GPT-6
Astra Pro `/root/acceptance_audit`. Proof author: ChatGPT GPT-6 Astra
Pro `/root`. Date: 11 December 2026, Asia/Shanghai. This is a distinct
internal AI review; it is not a different-model-family or external
human review.

Input main: `caf5d4954de9e26069f46a8622224f4e525a65bb`.
Reviewed proof: [volume_calibrated_inverse.md](volume_calibrated_inverse.md).
Its Git blob is `192d8fe249d6e502258076d3f1d6293bdd84d96b` and SHA-256 is
`ed937ec17d299b31d169ac626342f72df16defed296874848ee4fe33bc1e1831`.

## 1. Decision and functional being reviewed

The bounded claim is accepted: at the fixed terminal spacing and
prescribed conditional one-link datum, the original first Wilson
soft-block integral has a unique calibrated coupling in each admitted
box, and these couplings converge to the same strictly positive value
when every coarse period tends to infinity. The explicit comparison
constants in equations (10) and (11) are correct on the common domain
declared in equation (3).

The scalar reading remains the scalar body of the effective density,
equivalently its saturated retained-Grassmann reading. It is not the
physical gauge marginal obtained by integrating the retained field.
The proof preserves the full 81-path kernel, the 244 independent fine
links and 80 forest Haar variables, the original lifted Majorana scalar,
all retained source sectors and the thermal spin signs. This distinction
is necessary for the stated conclusion and is explicit in the proof.

## 2. Analytic dependencies and exact graph comparison

The two conditional-inverse notes and the five older analytic inputs
are pinned by both Git blob and SHA-256 in
[volume_calibrated_inverse_checks.json](volume_calibrated_inverse_checks.json).
The checker independently recomputes all fourteen digest equalities.
The recorded Git blobs also agree with the immutable input tree.

The cover theorem supplies more than a volume-independent norm:
finite matrix powers and their support boxes, stationary coefficient
trees, compact and forest Haar integrals, finite Gaussian marginals,
the complete constant covariance-tail series and the connected
logarithm are constructed by the same local rules on the cover and
torus. The Gaussian inverse is the inverse on the whole active finite
collar union. A graph with its full lifted diameter below one quarter
of the least period can therefore be identified coefficient by
coefficient. The remainder includes both unmatched tails. Wrapping
collars do not acquire a false local equality, and temporal winding
signs are retained. This proves the factor `2 K(g)` in equation (4),
using the cited analytic theorem; uniform boundedness alone would not.

The present zero-coupling factorization and the older guarded
factorization represent the same complete finite-box integral.
Therefore the older cover theorem may be used for its output after
intersecting their domains. No agreement between two approximate
actions is being assumed.

The reference bound must be equation (23) of
`complete_reference_budget.md`. That is the guarded-staircase branch
supported by the cited finite-collar theorem. The proof uses that
branch explicitly. Equation (19), the alternative stationary-Hessian
budget, is not silently substituted. In equation (23), the Haar
factor and stationary quadratic correction are already in the
guarded activity; adding another `C_J` would double-count them.

## 3. Common interval and complete reference bound

The lower endpoint is established before any volume limit. From the
finite-box inverse bounds and the absolute endpoint bound (9),

\[
g^2\geq\frac{729}{6554[\text{prescribed response}+\text{bound (9)}]}.
\]

The strict target condition gives a nonempty admitted interval below
the common `g_0`. Both representations' coarse radii, support reserves
and small-coupling domains are intersected before selecting a target.
Consequently the same interval and constants apply to every box.

The normalized Haar integral satisfies `1<=Z(t)<=exp(t)` for `t>=0`.
Thus the scalar reference combination obeys the one-sided bound

\[
0\leq16g^{-2}-4\log Z(4/g^2)\leq16g^{-2}.
\]

Substituting the common positive lower endpoint bounds both `g^-2`
and `|log g|`. The constants `366=732/2` and
`104864=16*6554` in equation (7) follow without losing a scalar
normalizer. Together with `epsilon_guarded<=sigma/2`, the displayed
formula bounds the entire reference-plus-remainder output. The
remaining constants are those already fixed in the source theorem;
none is selected after the volume or the solution coupling.

## 4. Differentiation and passage to the inverse

The response uses two marks on one coarse link. Their Cauchy cost is
`2! rho^-2`, and the two endpoint roots cost at most two. Multiplying
these costs by the two unmatched tails yields exactly

\[
2\times2!\times2=8.
\]

No displacement moment is being summed, so this estimate consumes
no additional half of the available exponential decay reserve.

The finite-box derivative bound is integrated first. It yields

\[
\text{response}(g_1)-\text{response}(g_2)
\geq\frac{729}{3277g_0^3}(g_2-g_1),\qquad g_1<g_2.
\]

Uniform convergence transfers this finite-difference inequality to
the cover. It also transfers the endpoint brackets, and the limiting
response is continuous. Existence and uniqueness follow without
interchanging a derivative and a volume limit. The inverse constants
are therefore

\[
8\frac{3277}{729}=\frac{26216}{729},\qquad
16\frac{3277}{729}=\frac{52432}{729}.
\]

The second constant bounds two boxes by their separate comparisons
with the same cover root. This argument handles arbitrary aspect
ratios provided the minimum period tends to infinity.

## 5. Independent finite checks and their limits

The reviewer wrote [check_volume_calibrated_inverse.py](check_volume_calibrated_inverse.py)
and ran it with Python exact integer and rational arithmetic. Its
SHA-256 is
`17ce7f634fc3bf5da0ecbe9c5612c34979b1371017a2cbc824cbfe19e1c73b9d`.
The receipt reports **10,875 passed assertions**:

| Check | Assertions |
| --- | ---: |
| Rational inverse constants and inequalities | 10,371 |
| Complete signed periodic walks, compared with all lifted winding sectors | 298 |
| Alternating local coefficients with a uniform norm but no volume limit | 192 |
| Immutable analytic source hashes | 14 |

The walk control independently compares finite signed matrix powers
with the full binomial lift sum, including once-winding contributions.
The alternating-coefficient control shows concretely why a uniform
rooted bound cannot replace exact local coefficient matching. These
are finite abstract controls, not evaluations of the interacting
Wilson gauge integral. The rational grid tests do not replace the
analytic inequalities in Sections 3 and 4, and the checker is not a
formal verification of the cited cover theorem.

## 6. Milestone boundary

C16 remains partial. The result closes the previously declared
common-volume conditional-inverse supplier, but does not integrate
the retained coarse field, calibrate the simultaneous physical mass
and wavefunction, identify bare mass zero with the interacting
critical Wilson mass, admit the output to a next step, or iterate to
arbitrary ultraviolet depth. No default score increase and no
completion of either score-65 target is certified by this review.
