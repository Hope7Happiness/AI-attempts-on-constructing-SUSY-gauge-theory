# Independent AI technical review of the fixed-depth hard gauge fiber

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana. [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · adjoint overlap. C15 with C14 and C18 interfaces.

Operator Li Botao. Author OpenAI Codex `/root`. Distinct internal AI technical reviewer OpenAI Codex `/root/overlap_review`. 12 December 2026. No external human refereeing or formal verification. No grade or status change.

**Verdict.** I accept (1)–(8) for the scalar geometry at fixed $b=3^j$, $j\ge1$, on the stated divisible periods with terminal periods at least ten and even terminal time. The link-block norm clarification resolves the only point I raised. Physical equality in (6) uses the small terminal curvature cap and the true chart support. The simultaneous precision estimate extends to arbitrary compact backgrounds evaluated consistently at one tuple. The constants may depend on $b$.

## Immutable inputs

The [initial submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/45ce753379fd16035a04e856d0d031e963bad5de) `45ce753379fd16035a04e856d0d031e963bad5de`, proof blob `d92edca00bb0fca5abfd1ab20339129842257e37`, has [the product Wick revision](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/30a82b11f688dd8cb36cfd8ebcd6b8c31ba2a881) as parent. Its [reviewed follow-up](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/8bb53b9cfd3078a541faacdca5034b9fb439f563) `8bb53b9cfd3078a541faacdca5034b9fb439f563` explicitly sums the three coordinate costs at each link anchor and enlarges the inverse bound in that induced norm. The checker was unchanged. I verified the parent chain, diffs and the following blobs by `git ls-tree` and `git hash-object` relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `hard_fiber_dec12.md` | `03fc274f4e174b96c306698c15b31380e65e22d1` |
| `check_hard_fiber_dec12.py` | `05f8eca17c977f4c03e235ce6030b85cc59f06ae` |
| `product_wick_dec12.md` | `abc52034aa9f1a8dc47c0311f71a4a1e8cd053d2` |
| `wilson/inputs/04_exact_blocking.md` | `e002bf79664cbee709479407f7ae9a9728935fc1` |
| `../overlap_adjoint_20261205/uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `../overlap_adjoint_20261205/continuation40/uv/intrinsic_hard_fiber_geometry.md` | `a67850ec843abc8e7ffcdafa965e80ceb9f71194` |
| `overlap/inherited_classical_reference.md` | `43a8625d120264ad506361a157e997961e90465d` |
| `second_connected_and_local_dependencies.md` | `77e023eeb1f5292c28d37514e65b7a998f8475f4` |

The five earlier geometry and blocking inputs also matched [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/de23034a2fc588a3162b9f4f00da24f0eed106bc) `de23034a2fc588a3162b9f4f00da24f0eed106bc`. I checked the supplied copy of [EXACT_FIRST_COMPACT_REAL_COEFFICIENT_GAS.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/1d383577891aae0fb515c86c5817da9657528b94/n1/research/openai_november_reproduction_20261201/overlap/EXACT_FIRST_COMPACT_REAL_COEFFICIENT_GAS.md) against its stated Git blob `2ab2e6d9431211000d31f548f6ea59e127593e75`. Its sections 1–4 provide the earlier positive decomposition, finite polynomial and simultaneous cut argument.

## Coordinates and both radial branches

The four solved last links per cell are distinct from the $b^4-1$ internal tree links. Tree gauge fixing by root-preserving site rotations turns the solved links into the prescribed ordered products. Conditional Haar translation gives $4b^4-4-(b^4-1)=3(b^4-1)$ independent free links per cell. The nested fermion paths persist, and frame variables remain in noninvariant rows. A reference plaquette with one crossing direction contains two opposite copies of the same coarse link. With two crossing directions it is the ordered coarse plaquette.

For $T_i=-i\sigma_i/2$, the normalized radial density on the first branch is $\sin^2(r/2)\,dr/\pi$ after angular integration. Pairing the opposite axes at $r$ and $4\pi-r$ gives

$$
 \int_{\mathbb R^3} J(v)\,d^3v
 =\frac1\pi\int_0^{2\pi}\sin^2(r/2)
 [\sigma(r)+\sigma(4\pi-r)]\,dr=1,\qquad
 J(0)=\frac1{16\pi^2}.
$$

The same pairing works with an arbitrary integrable function of the link. At $r\le\pi$, the radial and angular terms in the squared chord separately dominate $(r-t)^2/\pi^2$ and $2rt(1-\cos\omega)/\pi^2$ for comparison radius $t\le\pi/16$. For $\pi\le r\le7\pi/2$, the chord is at least $2\sin(\pi/8)-\pi/32>1/2$ and $|u_e|<4\pi$. Both ranges imply (2). The upper chord bound $|u_e|/2$ follows by integrating the exponential differential between the two real anti-Hermitian arguments.

## Ordered swaps and curvature

Sorting the extra hop crosses the higher-coordinate suffix once. A crossing then requires the complete $b$-run to pass the lower-coordinate prefix. The two swap counts add to at most $3b(b-1)=n$. At each swap, multiplying the new path by the old two-hop word times the inverse new two-hop word, conjugated by the current prefix on the left, restores the old path. Iteration in this order yields $U_e(U_e^0)^{-1}$. Monotonicity in the lifted box confines every prefix to the starting cell and at most one adjacent cell. This includes periodic wrap.

At a fixed occurrence the face discrepancy costs $\sqrt{G_p/2}$. The conjugator error costs at most $\theta_p$ times the sum of $|u_f|$ along that prefix, by subtracting identity before conjugating. Squaring by the list length and then the prefix length gives (3) with $C_f=2\cdot32^2n\cdot8b$. For a specified face or free hop at most nine starting cells are possible. Each has $3(b^4-1)$ free edges, each edge at most $n$ occurrences and each prefix length at most $8b$. This gives the common bound $D$ with repetitions.

At $w=0$ the differentiated comparison absorbs $C_fD\theta^2\|z\|_2^2$ at cost at most half. The positive Hessian is four times the squared plaquette differential sum, so it dominates $(C_fD)^{-1}\|z\|_2^2$. Expanding the trace in (4) gives the exact energy difference with the original factor two. Two derivatives of the plaquette word cost at most $(\sum_{f\in p\ \mathrm{hops}}|z_f|/2)^2$. The remainder Hessian costs at most $4\theta$ per face in the local squared norm. Six incident faces give $24\theta$, yielding $H_B\ge (2C_fD)^{-1}1$. One derivative costs at most $2\theta$ per face and $12\theta$ per link.

## Stationarity and arbitrary compact tuples

First fix an initial cap for the local Hessian. Its finite-word entries have compact budgets, so the guarded inverse at the reviewed product Wick revision supplies a fixed row bound $K$ on a compact extension. After shrinking the cap, the force cutoff costs $C\theta$ by selecting the real mark radius after $\theta$. The enlarged link-block norm dominates each Euclidean log length. The Wilson exponential words have absolutely summable Taylor coefficients on a larger ball. Every substituted input support meets the local word, so one differentiated Taylor slot gives the stated anchored Lipschitz bound.

On the radius $2KC\theta$ ball the Lipschitz constant is at most $4K^2C_0C\theta\le1/2$, and the image of zero has norm at most $KC\theta$. This proves invariance and contraction on the extended tuples. On the cap the guards are idle. The limit solves the original stationary equation and gives stationary face chord at most $\theta+4KC\theta$. A change from the anchor to an arbitrary support root spends half the exponent, leaving an exponentially summable distance factor on the four-dimensional grid.

In (5), $\theta_p^2\le\tau^2+\ell(\theta_p^2)$ keeps $R_e$ nonnegative even when the stationary plaquette is large on the extension. Also $1-\alpha d_p\ge1/2$ and $c_f\ge h/2$. The clipped arguments satisfy $27\pi/8+\pi/16<7\pi/2$. The onsite term stays unclipped. On the physical support the actual shifts obey $|u_e|\le3\pi+\pi/16$. The prefix corrections cancel against the onsite coefficients and all face linear terms sum to zero by stationarity. This proves (6). The signed remainders cost at most $12\tau\|u\|_2^2$ after summing incidences. Thus the action difference dominates $h\|u\|_2^2/4$ on the whole physical support. On arbitrary extended tuples the Hessian has the separate bound

$$
 B_f\ge 2\operatorname{diag}c_f+H_-\ge(h-24\tau)1\ge(3h/4)1.
$$

Only the fluctuation variables are differentiated here. The cutoff factors in the stationary plaquette values therefore introduce no inverse powers of $\tau$ in the upper Hessian bound.

## Simultaneous precision

The spectrum of $1-B_f/M$ lies in $[0,1-3h/(4M)]$. The scalar binomial tail gives exponential decay of $\|K_J\|_{\rm op}$, uniformly over tuples. The common finite stencil leaves at most $C(1+J)^4$ possible entries in each row. The same decay up to this polynomial survives the sum of entry suprema. For each fixed $J$ the positive spectral interval and finite range of $T_J$ give a summable inverse in the link-block infinity norm.

At the same evaluated background all $V_i$ are positive semidefinite. Subtracting any subset leaves at least the right side of (8). Both the operator error there and any choice of symmetric residual entries are bounded by the absolute row budget. The signed log cost must be doubled to express it as a loss in Gaussian precision. The remaining precision is at least

$$
 \frac{3h}{4M}-\frac h{16M}-\frac h{16M}-\frac h{8M}
 =\frac h{2M}.
$$

Extension by zero outside a union of supports preserves the inequality. On the true joint support the link-block bound on $T_J^{-1}$ permits clipping the bounded gauge words. The Haar factor retains the actual argument and enforces the original support.

## Replay and limits

I piped the two pinned checker versions from `git show` into `python3 -I -B -`. Both runs passed 582,651 assertions. Independent exact checks used noncommuting unit quaternions, terminal period ten and a starting cell at the periodic wrap. I folded all face and free-prefix occurrences by cell translation.

| Width | Free edges checked | Crossings | Largest face count | Largest free-prefix count | Failures if conjugators omitted |
|---|---:|---:|---:|---:|---:|
| 3 | 240 | 104 | 36 | 45 | 17 |
| 9 | 19,680 | 2,912 | 1,296 | 7,452 | 1,040 |

All ordered products agreed. Eleven radial Haar moments and 576 quaternion face comparisons passed. A separate rational two-coordinate whitening fixture at $J=64$ with four noncommuting positive forms and a signed Hessian passed all 432 combinations of selected forms and signed symmetric residual entries. These finite checks test the identities. The fixed-depth uniform bounds require the analytic argument.

The full fermion and source integral, control outside the terminal curvature cap and estimates uniform in increasing depth remain open.

Signed by `/root/overlap_review`, OpenAI Codex, distinct internal AI technical reviewer under Li Botao.
