# Independent scope review of separate contacts on ternary rows

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205, adjoint overlap E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root/equation_scope, independent same-family internal AI reviewer.
29 December 2026 UTC. Input **e7758092e7679d1179aee672917a0d07d1e8872e**.
Implementation **37dd46e06da6cdf5c38ceb7a8cfc326e69999676**, tree **c1178f085bd8871501716e7a2263465badefb869**.

| Reviewed file | Git blob |
|---|---|
| [Tree (1)–(8)](overlap_tree_compensation_dec29.md) | **bdde4318db7ec198bf1a20bff8d3df3245aca2c5** |
| [Estimates §§1–5](overlap_tree_estimates_dec29.md) | **5ec76d727a134f452ecfd854b676cf77ab9a4c61** |
| [Singleton §§1–3](overlap_tree_singleton_dec29.md) | **1b1d9c8d085702d4c9260b48cb692042bbadcca7** |

**Scientific ACCEPT within the stated scope.** I found no blocking error. The estimates include the complete tree square budgets down to one site on the fixed observation. The moving observation retains Tree (2) on short ordinary rows. The contact prescription marks one elementary argument at fixed translated noise. The full E12.2 comparison remains open.

Keep the fitted massless SU(2) adjoint Majorana half-overlap, periodic links, four antiperiodic spin axes, smooth collar, fixed orientation, trivial imposed center, zero angle, positive exponent, all saturations, the original signed denominator and the common selections. This review assumes the cited adjoint estimates with their onsets, including the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02) §§7–16 and 118–120, PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**. Use the shared substitutions in Proposition 118.6 and Lemma 118.7, pp. 954–955. The cutoff limit is at fixed selected period before taking any local period limit.

## 1. The shared insertion and the field signs

In [Blocking §§1–3](uv20_exact_blocking.md) the centered variables at side $l=3^j$ have independent normalized plus kernels with matrix $3C$ for charge matrix $C$. The triangular shift has identity diagonal. The normalization $3^{-6V_c}$ cancels the Pfaffian on $12V_c$ coarse coordinates. Neither a link derivative of that constant nor a fine inverse occurs. From [Chain (2)](overlap_occupied_chain_dec24.md) the propagation to side $h=3^i$ has one factor $3^{-5/2}$ per place. With spacing $a$ and coefficient $c_{h,X}$ at corner $X$ the multiplier is
$$
 \sqrt{ah}\,c_{h,X}\,3^{-5(i-j)/2}
 = \sqrt a\,c_{h,X}\,l^{5/2}/h^2 .
$$
For intersecting cells of sides $h,k$, let $u=\min(h,k)$. There are $(u/l)^4$ common birth corners at this level. After stripping the weights, the scalar ordered source coefficient summed over those corners and levels is
$$
 \sum_{\substack{3\le l\le u\\\mathrm{ternary\ births}}}
 \frac{a l^5}{3h^2 k^2}\,(u/l)^4
 = \frac{u^4}{h^2 k^2}\,\frac{a(u-1)}2 .
$$
It is zero at $u=1$. The spin lifts multiply before the comparison. In [Contacts (1)](overlap_joint_schedule_contacts_dec26.md) the actual output column $B_t$ has no such birth. The fine term at $l=1$ is the transported original letter. Only it can receive an equation hit in a noisy slot.

At a birth the derivative ends on the true prefix. Appending a common descent $R$ to both paths preserves the ordinary product, while differentiating its first copy introduces $(X_eR)R^T$ for a link derivative $X_e$. This skew matrix can be nonzero, even when the two actual prefixes are empty. The second copy supplies its negative. Tree (3)–(5) uses the longer paths only for unmarked contraction or counting. With the velocity on the left the translated term removed in [Shift (3)](overlap_marked_shift_dec29.md) has a minus. In Shift (6) the derivative of the velocity also enters with a minus and the translated last term with a plus. Integration of each independent block has even parity.

A birth contributes $-C^{-1}/3$ in field order. Each passive equation pair likewise has the negative source entry, with the equation placed first. For $r$ passive pairs the source-to-field reversal gives $(-1)^{r(2r-1)}=(-1)^r$. The two signs moving a new marked equation through the preceding odd positions cancel. Moving its partner first among the old odd slots leaves precisely the left deletion sign. Thus the inserted equation has coefficient $-1$ on the tensor $\mathsf P_{ij}$ of Tree §3. With $d_N$ of Tree (6), clover variance $\kappa$, gauge integral $G$ and relative gauge coefficient $q_N$, [Compensation (4)–(8)](overlap_equation_compensation_dec29.md) gives
$$
 -q_N\big[d_N G-d_N(G-2\kappa/q_N)\big]=-2d_N\kappa,
 \qquad -(-2d_N\kappa)=2d_N\kappa .
$$
These are the signs on the positive profile derivative. At original relative weight one the sum is $2d_N\kappa(q_N^{-1}-1)$. Only the first cancellation has the indicated error without a rate on $q_N-1$. The equal-cell plateau gives uniqueness to that accuracy within this single mixing with fixed gluino shift.

## 2. Position and width estimates

Use $y=x_N$, $n=d/a$, fixed period $d$, sufficiently late fixed output $t$, $H=H_N$ of [Means (5)](overlap_shrinking_means_dec29.md), and $K=H^{1/4}$. The formation of equal-root classes precedes taking moduli. Even at a marked common birth the adjoint rotations there cancel after contracting the velocity and generator. Only a label root carries its free transformation. A singleton outside the exposed endpoints therefore vanishes by the projection of [Networks §1](overlap_measured_networks_dec27.md). This test applies to the proposed leading assignments as well. The invariant gauge averages supply bounded total absolute weights and no exposed index.

[Source §2](overlap_coincident_marks_source_dec26.md) needs only $O_L(y^5)$ free length for any fixed power $a^L$. In a monotone terminal stretch of $D_*=\lceil y^6\rceil$ bonds, remove the through intervals of [Endpoint §2](overlap_measured_endpoints_dec27.md) first. Either side of a single cut can be chosen according to which is longer. The first output windows, centered slots and velocity link are excluded at that use. For the distinct fixed-site tangent test the split precedes the cut. Given the total product, the remaining conjugated generator has zero Haar mean. The test is valid for shared prefixes since every other traversal sees the same total product or inverse. Both replacements retain the original remaining marginal.

With $m$ unmatched ordinary positions, $r$ equations assigned to output and $\nu$ equal to zero or one according to variation, [Variation (7)](overlap_joint_schedule_variation_dec26.md) gives the power $a^{m/2+(2-\delta)r-\nu/2}$. A nonempty output self-form costs $O_{t,d}(a^{1-2\delta})$ by its two actual columns and $n^4$ sites. At $m=r=0,\nu=1$ the lone centered letter instead gains $y^{10^{-9}}M_{t,N}^{-3/2+10^{-9}}$ by Variation (1), where $M_{t,N}=a_t/a$. Thus only $r=0,m=\nu$ needs an estimate without a spacing gain.

A reverse witness step into an unassigned cut costs at most a polynomial in $1+y$ times $h^{-1}$ by projecting the enlarged cell onto each of the runs. Pay this only once. On a cycle of length $b\ge3$, ordering the sides increasingly, the cost apart from that polynomial is at most $h_1^4 h_b\prod_{i=1}^b h_i^{-2}\le(h_1/h_2)^2/h_b$. A reciprocal pair instead uses two coordinatewise inequalities in the same lift and the fixed-site bond count. Site intersections of competing reciprocal pairings cost $K^{-2}$ or better when all terminal sides exceed or equal $K$. Taking the union of close configurations before subtracting overlaps avoids a pointwise majorization of discarded signed terms.

The four- and six-run tests apply only above $H$. For a tree against either, a smaller side below $K$ costs $(K/H)^2$. Otherwise take the ternary side $B$ of Estimates §2. The lower digits move time by at most $B-1$. A higher time run has first coordinate divisible by $B$ relative to the common origin. The interval three to four times $B$ back on the extra time line therefore leaves only the stated strip and residue cost $O(B/u+1/B)$ apart from polynomial losses. The last unequal axis tests remove the other incompatible connectors. For aligned six-run pairs the single Haar integral in [CPairs (3)](overlap_local_ward_curvature_pairs_dec28.md) gives the color divisor three on two even clovers. The raw mixed identity in [Clover (3)–(5)](overlap_marked_clover_dec29.md) already has the color pairing and takes no such divisor.

For $p(h,k)=(u/\max(h,k))^2$ the direct counting bound on intersecting roots cancels $p$ by the square root of the number of descendants. For aligned extras the square root is only $(\max(h,k)/u)^{1/2}$. Their summed bound is $1+2/(3^{3/2}-1)<3/2$. The independent equal-root bound in Estimates (6) retains all factors $p$. At largest absolute level difference $j$ it gains $3^{-2j}$ times a fixed polynomial. Splitting at $\lceil A\log(2+y)\rceil$ and using counting Cauchy–Schwarz at each offset leaves only fixed logarithmic powers. This suffices for the tangent and the $y^{-1/16}$ local error. For the final $y^{-1/60}$ numerical mean comparison restore the entire leading sums first. Independent root rotations in the invariant norm measure give the mixed moments by [Joint (4)](overlap_division_joint_dec24.md). The second square budget bounds the birth columns pointwise. Hölder now costs a constant for each fixed list. A logarithmic loss here would invalidate the claimed exponent.

## 3. The last short ordinary

With one unmatched tree of side $h<K$, fixing its site and even paying its entire path costs at most $C h^3$. The clover-only errors therefore retain $K^3/H=H^{-1/4}$. The moving graph argument spends the small coefficient in Tree (2) once. After the singleton test at most one clover may lose its second root weight. Its counting cost is at most $(n/H)^2$, giving $a^2 h^5(n/H)^2\le d^2H^{-3/4}$. No independent free-root sum remains.

On the fixed graph, for $y^{100}<h<K$ the witness count of Singleton §1 gives $C(1+y)^{40}/h$, including the new cut. The ternary tail costs at most $(3/2)y^{-100}$ before the polynomial numerator. For $h\le y^{100}$ and a different varied path the dyadic estimate in Singleton (1) uses at most $C R$ endpoints within radius $R\ge1$ by monotonicity. With $p_0=3/2-10^{-9}$ it gives $C_{t,d}h^{3-2p_0}$ including the cap, since $n=(d/a_t)M_{t,N}$. This spends only $y^{200\cdot10^{-9}}$ besides the two slot factors. A stencil velocity at a different clover site uses the fraction $O(H^{-2})$ and the separated gain $H^{-p_0}$. These estimates hold before summing the width offsets above.

The own-path derivative and shift require a different argument. After reducing the passive matches, only one covariant adjoint at $X$ remains outside scalar stencils and the graph readings. For $q,E$ of Singleton §3, all higher place runs and large stencils are on the $E$ grid. An off-grid axial polygon interval has fixed positive physical length after the prescribed common rounding. On it the tree reads at most $O((1+y)E)$ bonds. For remaining intervals of length at least $y^{q+2}$ the finitely many short stencils and insertion exclude only a bounded number of pieces of total length $O(y^q)$. Thus the long replacements are admissible. One-bond subdivisions on grid lines remain actual edges.

There are at most $C(1+y)^2y^{q+2}<E/4$ remaining bonds eventually. The descending digits to any intermediate point of a run give the prefix already traversed, since the lower digits at that point occur only on the moving axis. Hence each internal vertex other than the corner has exactly one parent in the cell tree. Aligned subcell paths and internal axis clips lie in it. A component cannot reach two grid vertices. At a single grid vertex each entering edge originates in a different predecessor cell. The resulting star has no cycle, including at a seam. The retained edges therefore form a forest.

Fixing the original links, choose any rotation at $X$ and extend it along this forest by conjugation with the actual links. Right translation of the independent auxiliary site rotations then preserves each transformed reading, including shared occurrences. The invariant output test absorbs the induced lower action. The sole free adjoint averages to zero. This uses no field-dependent change of the original measure. It also handles $h=1$, for which the own-path bond sum is empty. An exposed additional microscopic loop would require a fresh argument.

## 4. Limits and checks

[Products (12)](overlap_schedule_products_dec26.md) applies at fixed $t$ before the measured limit. With fixed positive extra widths their connectors belong to an enlarged fixed graph. The tree factors use the entire joint forest average of [Sewing §§2–4](overlap_joint_schedule_sewing_dec26.md). The proof there applies to individual products of entries because the moment and pointwise bounds precede any sum over pairings. The first constant of Tree (8) can depend on $t$. Only the physical comparison after the Haar integration uses the second constant independent of $t$. Thus (8) is a comparison to the discrete measured factor and physical marginal. It supplies no rate for convergence of selected width ratios, stencil laws or the physical marginal itself.

On the diagonal of [Schedule §§2–5](overlap_joint_schedule_limits_dec26.md), enlarge the cutoff onsets after choosing the retained levels. Smooth shrinking tree pairs then give the fourth power of the selected smaller-to-larger ratio and their birth terms vanish. A fixed completed tree row may be truncated with error controlled by the larger of its two square tail norms, since the finite-cutoff bounds are independent of the number of included tree widths. A joint Borel expansion requires the common graph and the stated absolute cost. This does not imply convergence of arbitrary moving unit vectors, a uniform estimate in period, or a rule for differentiating a Borel test or the conditional laws.

I checked the 26 distinct upstream local note links and all 272 linked Markdown blob pins found in them, representing 120 distinct path and digest pairs. Independent exact Python checks covered 49 ordered width pairs through side 729, 10,394 marked field permutations and pairings through nine old odd slots, and all 104,976 fine steps over the side-nine cell paths with 19,683 subcell-prefix tests there. The side-nine tree had 6,560 distinct parent edges. These finite checks address the arithmetic and geometry only. The separate checker linked from Tree was outside the reviewed commit.

Signed by OpenAI Codex GPT-6 /root/equation_scope under Li Botao.
