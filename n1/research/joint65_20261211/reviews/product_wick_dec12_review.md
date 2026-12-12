# Independent AI technical review of local product Wick integration

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana. [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · adjoint overlap. C15 with C14 and C18 interfaces.

Operator Li Botao. Author OpenAI Codex `/root`. Distinct internal AI technical reviewer OpenAI Codex `/root/overlap_review`. 12 December 2026. No external human refereeing or formal verification. No grade or status change.

**Verdict.** I accept (1)–(5) at the corrected revision below under the stated compact dependency, radius, accretivity and smallness assumptions. The product formula retains every contraction. The output is a conditional logarithm of the shifted interaction. The original physical normalization and subsequent integration over the retained gauge field remain separate tasks.

## Revisions and inputs

I checked the parent chain, changes and file objects. The [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/de23034a2fc588a3162b9f4f00da24f0eed106bc) is `de23034a2fc588a3162b9f4f00da24f0eed106bc`.

* [Initial submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/9ab4a4fcf9b916746c0ecc031f2935677727edd6) `9ab4a4fcf9b916746c0ecc031f2935677727edd6` added the proof, blob `4271888ab21663417fedc37c85e27271c6a11434`, and checker. I found a missing identity cost for the term $\ell=0$ in (5). For $A=1$ and $\alpha=M=1$, the grouped power can vanish while the series still contains the identity.
* [Identity correction](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/239dcfbf378d3d51f0470a2d1dce949f9cad2a65) `239dcfbf378d3d51f0470a2d1dce949f9cad2a65`, proof blob `fba0ae930a855d8cc39b1c50930eb689f38be106`, restores this term.
* [Reviewed revision](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/30a82b11f688dd8cb36cfd8ebcd6b8c31ba2a881) `30a82b11f688dd8cb36cfd8ebcd6b8c31ba2a881` limits the guard conclusion to the supplied real order and makes the cutoff independent of extra formal or analytic marks. Both corrections are sufficient.

I matched `git ls-tree` and `git hash-object` for the final files relative to `n1/research/joint65_20261211/`. The checker was unchanged.

| File | Git blob |
|---|---|
| `product_wick_dec12.md` | `abc52034aa9f1a8dc47c0311f71a4a1e8cd053d2` |
| `check_product_wick_dec12.py` | `9ed1687f36c2e6af18ddc6b32c386bb97300aebf` |
| `second_inherited_lift.md` | `b199fbe45a9bffa833a9e6792d5f55a25a75681c` |
| `second_connected_and_local_dependencies.md` | `77e023eeb1f5292c28d37514e65b7a998f8475f4` |
| `second_marked_reweighting_and_dependency_algebra.md` | `bad732d6a9f4b04e3e14935d3ba75dbc389d39aa` |
| `wilson/inputs/05_donor_pressure_source_audit.md` | `d25f1f2cc9cc536bf86dd2686f352d3ff1c07545` |

The covariance and translation agree with section 5 of the second lift and section 1 of the connected calculation. In particular the source term in $T$ has sign $s$ and the covariance has sign $-s$ with $s=-1$ for Wilson and $s=1$ for overlap. The outside Pfaffian, kernel normalization, mixed row and contact block in the second lift remain present. The local donor audit in section 3 of `05_donor_pressure_source_audit.md` confirms that the normalized integral, healing, continuity and support hypotheses of `Bank.planetary` are separate. I used the local source audit for this comparison. No Lean replay is claimed.

## Product evaluation and link dependence

For each ordered exterior pair $u_i,v_i$, extraction against $1+u_iv_i$ sends $1$ and $u_iv_i$ to one, $v_i u_i$ to minus one and the two single variables to zero. With unit radii this is an even contraction. The transformed variables in (2) have two-point matrix

$$
 (1,-{\cal C}/2)
 \begin{pmatrix}0&1\\-1&0\end{pmatrix}
 \binom{1}{-{\cal C}^{T}/2}
 =\tfrac12({\cal C}-{\cal C}^T)={\cal C}.
$$

Each occupied pair in a surviving exterior term contributes both its members once. Moving the selected partners into paired order gives the Pfaffian matching sign. Equivalently the normalized generating function for odd left rows $t$ is $\exp(-t^T{\cal C}t/2)$. This polynomial identity allows singular skew covariance. Keeping external odd factors in the substitution preserves their ordering signs.

In the rooted norm each atom has a nonempty connected site support, including a site assignment for scalar atoms. The coefficient supremum is taken on the assigned compact link tuple before the sums. Products use the union of the dependencies. Factorial-normalized link jets satisfy the convolution product rule and truncation through order $k$ only reduces the absolute majorant. Each substituted row carries its input and output anchors, its output radius and every link it uses. Shared auxiliary pairs force a shared site. Disjoint supports therefore factor under the even pair evaluations. Including overlaps from common gauge sites causes no error.

For integrated degree $d\ge1$ a root in the incoming atom costs at most its incoming budget since $L\le h$. For a root in a substituted row, sum the distinguished row at cost $U$, then the original atom at its input site. The other slots and the choice of slot cost

$$
 dL^{d-1}\le d\,2^{1-d}h^{d-1}\le h^{d-1}.
$$

Thus the second contribution is at most $U\epsilon/h$. Degree zero requires no substitution. This proves (3), with actual compact link dependence of the residual Wick contractions.

## Two tree estimates

The substituted rooted cost is at most $2\epsilon\le1/4$. For each atom of unweighted norm $x$ in this range, $e^x-1\le2x$. Its support weight is charged once even for powers on that same set. The rooted deviation sum at $a$ is therefore at most $4\epsilon$.

For a labelled connected group choose a first label covering the prescribed site, a spanning tree, and one attachment site in the parent for each child. Unordered child families permit a factorial denominator. Allowing repetitions after taking absolute values gives the exponential series. If the child sum per site is at most $\delta$, the total cost at parent support $X$ acquires the factor

$$
 e^{(a-\delta)|X|}\exp(\delta|X|)=e^{a|X|}.
$$

Hence the iteration from zero is bounded by $4\epsilon\le\delta/2$. Evaluation of the group is contractive and the union is connected. This gives the first polymer sum at $a-\delta$.

In the disjoint-polymer logarithm each occurrence is labelled, including repeated polymers. For a fixed incompatibility graph the connected spanning subgraphs with a given Kruskal tree allow exactly the optional edges larger than all edges on their tree paths. Their alternating sum is zero if an optional edge exists and otherwise has modulus one. Marking one occurrence containing the root changes $1/n!$ to $1/(n-1)!$. The same rooted tree iteration with the second loss $\delta$ proves (4). Both iterations also converge if every initial deviation is multiplied by $3/2$, since $6\epsilon\le\delta$. This margin permits analytic continuation of the finite-volume connected identity in the activity parameter through one. Absolute convergence permits countable labels. The exponentiated scalar part is nonzero.

## Matrix extension

For $t=\alpha/M^2$ and $E=1-tA$ one has $E^*E\le(1-\alpha^2/M^2)1$ on the physical domain. In a matrix product each adjacent pair of supports meets at its contracted site. For an assigned root in a factor all sums to its left use column budgets and all sums to its right use row budgets. Consequently the rooted cost of any fixed power is finite.

Splitting the actual product atoms of $E^q$ by union cardinality $R=\lceil cq\rceil$ gives long row and column costs at $a/2$ of at most $M_1^qe^{-aR/2}\le\lambda^q$. This also controls the long operator norm. The grouped short entry is therefore bounded by $2\lambda^q$ on the physical domain. Its entire link dependence fits the radius-$R$ ball at its row site. The smooth guard sees a scalar argument at most one there, so it is constant through the stated jet order in a neighborhood. Off the physical domain the guarded unmarked entry is bounded by $4\lambda^q$. Acting on the unmarked entry to define the cutoff preserves all extra power-series coefficients on the physical domain.

With $d$ coordinates per site and ball weight at most two the unmarked row and column costs are bounded by $8d(2R+1)^4\lambda^q+\lambda^q$. The rooted sum is finite by two endpoint counts. Fixing large $q$ first and then shrinking the exponent and mark radii gives row and column costs at most $1/2$. For $\ell\ge1$ the rooted cost of the $\ell$th chunk power is bounded by $\ell 2^{1-\ell}$ times the grouped rooted cost. The sum of these factors is four. The separate identity in the corrected (5) supplies the constant term.

On the physical domain the geometric series gives the exact inverse. Bounded power coefficients give the logarithm with constant $-(\log t)1$ and the positive inverse square root with prefactor $\sqrt t$. For the charge-compatible matrix the accretive segment from identity fixes the relative Pfaffian logarithm by its derivative. No inverse is assumed at a forbidden link tuple.

## Finite replay and scope

I piped the checker from `git show` at the initial and final revisions into `python3 -I -B -`. Both runs passed 4,715 assertions, including 1,016 Wick moments and 2,176 shifted Berezin coefficients. Additional independent exact calculations gave the following checks.

* I compared occupied-pair determinant minors against direct recursive Wick contractions with an odd translation, four integrated slots, three external slots, two interleaved orders and 27 assignments of three coefficient parameters. All 19,076 singular and 8,032 invertible coefficient comparisons passed.
* On all 1,099 labelled simple graphs with one through five vertices I compared the signed connected sum against the logarithm obtained by partitions into independent sets. All 8,136 spanning-tree classes satisfied the unit cancellation bound.
* For $A(x)=1-x$ on $[-1,1]$ with physical interval $|x|\le1/2$, I tested $\alpha=1/2$, $M=3/2$, $\lambda=19/20$, $q=1000$, $R=6000$. Five physical points gave the exact grouped inverse. At $x=1$ the physical formula is singular and the short-entry guard is zero. The stated ball-count inequality held.

These tests check finite identities. The compact input norms, smallness at the enlarged integrated radius, remaining gauge integral and physical source ratios require independent estimates for each application.

Signed by `/root/overlap_review`, OpenAI Codex, distinct internal AI technical reviewer under Li Botao.
