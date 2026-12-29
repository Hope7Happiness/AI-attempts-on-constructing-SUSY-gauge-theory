# Scope review of the ordered cluster estimates

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · overlap-adjoint-20261205 · H1.B1–B3 and U1 · 29 December 2026 UTC.
Li Botao, operator. OpenAI Codex GPT-6 `/root`, author.
OpenAI Codex GPT-6 `/root/reflected_audit`, distinct same-family internal AI reviewer.

**Scope ACCEPT** for the conditional implications in the 24 `Cluster` modules and [gap_of_cluster_fields](FieldMatch/ClusterGap.lean) 47–126. The new input is a finite collection of fixed ordered pairs with estimates over countably many configurations per pair. It supplies the two odd radial readings and the even radial reading. The physical estimates, the matching of sectors and the angular data remain inputs.

| Item | Git object |
|---|---|
| Input | b4980b3a4e53773e77a5d30f1f8367fac02bedea |
| Proof | aa7b4ffde39ace5bb52f127048d565d08fd04587 |
| Root tree | e463bef387352ed075fcccf26e4c0a7e276d4925 |
| Previous FieldMatch tree | 313350bb588a8b27e4ab5dcdc230936e7f1a3c95 |
| Reviewed FieldMatch tree | 95e1f6c12d664c9800f25d2e61de9596f108723e |
| [Manifest of individual sources](FieldMatch/Sources.sha256) | 61cfeaa06f677d3a40abd1bcc93bdd04e137c552 |
| [Reviewed note](overlap_cluster_fields_dec29.md) | 07111a61f01952931a84cd4b3924bf27a0977b65 |
| [Expansion](overlap_schedule_expansion_dec27.md) | d30933e9051322c756825cefb24e514532ac7276 |
| [Energy](overlap_schedule_expansion_operators_dec27.md) | f372b94642123f4cdaf66743b9c0386515359e29 |
| [Sectors](overlap_schedule_sectors_dec26.md) | 6796a9758621aeedf3eb7ae0f3dc992f681d19de |
| [Single cut](overlap_sharp_fields_dec29.md) | 8a6a33b98571afe2df16aa72692d83b530fd8d6a |
| [Ordered boundary values](overlap_radial_fields_dec28.md) | ed7041753700138798191e24d19917493794a2d8 |

## 1. Two distinct power estimates

For separation $r=e^{-t}$, positive exponent $a$, energy $K=e^{at}$ and heat height $h=e^{-at}$, one has $hK=1$. Let $P_K$ be the spectral cut of the Hamiltonian $H$ through $K$, with ground vector $\Omega$. For the residual $\mathcal R_r$ in Energy (1), [ClusterVacuum](FieldMatch/ClusterVacuum.lean) 27–74 reinserts the original scalar using the normalized unit and $e^{-hH}\Omega=\Omega$. The inverse heat multiplier on the cut costs $e$. The two projected column identities are hypotheses of [clusterEstimate](FieldMatch/ClusterBound.lean) 29–40.

For total weight $\bar\sigma$, truncation order $\varpi$ and loss $\varepsilon'$ of Expansion (4), set $\beta=\varpi+2-\bar\sigma-\varepsilon'$. [ClusterScale](FieldMatch/ClusterScale.lean) 19–57 yields

$$
\frac{er}{2}\, C r^{-\bar\sigma-\varepsilon'}(r/h)^{\varpi+1}
=\frac{eC}{2}\exp\big(-[\beta-a(\varpi+1)]t\big).
$$

The height is admissible eventually for $0<a\le1-\varepsilon'$. For $t>0$ comparison of the exponential factors with $e^{-at}$ is equivalent to $(\varpi+2)a\le\beta$. In Section 1 of the reviewed note the equivalence for the **whole** last inequality in (1) requires $C>0$. When $C=0$ that inequality is automatic. The Lean implication uses only sufficiency and is valid at zero. For $\beta>0$ all sufficiently small positive $a$ work. This calculation presupposes an available truncation of the declared parity and order.

The sampled argument instead uses Energy (3). Fix a pair and assume one common constant $B\ge0$, integer energy exponent $k$, threshold $T$ and $\beta>0$ on its grid. At integer $n\ge0$ and $t>T$, $6n<t$ gives $r^{1/6}<e^{-n}\le1$. The price at that height is $B\exp((1-\beta)t+kn)$. For each fixed $n$, [cluster_continuous](FieldMatch/ClusterContinuity.lean) 35–92 gives norm continuity at exterior energy $e^n$ by the joint spacelike limit with positive margin. In [cluster_grid](FieldMatch/ClusterDense.lean) 40–68 both restrictions are open. The strict slack from $B$ to $B+1$ pays for the change in the original heated column and the price. The nearby sample's local field is kept fixed.

For $t>\max(T,12)$, $12a<1$ and $(k+1)a<\beta$, take $n=\lceil at\rceil$. Then

$$
at\le n\le at+1,\qquad 6n\le 6at+6<t,\qquad
-\beta t+kn\le-(\beta-ka)t+k\le-at+k.
$$

After inverting on $P_{e^n}$, [cluster_integer](FieldMatch/ClusterDense.lean) 70–97 compresses to $P_{e^{at}}$ using compatibility and the fixed vacuum. [cluster_sampled](FieldMatch/ClusterSampled.lean) 30–79 gives the final bound $(B+1)e^{1+k}e^{-at}/2$. This retains both the radial factor $r/2$ and the ceiling cost $e^k$.

## 2. Which null sets can be discarded

Sectors (4) gives a direct integral with unit fibre vacua. For a measurable sector set $S$, the projected vacuum $\xi(S)$ has squared norm $\mu(S)$. The extra identification in [clusterAmbient](FieldMatch/ClusterCentral.lean) 42–48 is required separately for each admissible sample. For a bounded residual $R$ and the corresponding fibre norm $\rho$,

$$
\int_S\rho^2\,d\mu=\|R\xi(S)\|^2
\le \|R\|^2\mu(S).
$$

With $\rho^2$ integrable this gives the bound almost everywhere by testing all measurable sets. Testing only the full space would fail even on two equally weighted atoms with $\rho=(\sqrt2,0)$ and bound $1$.

[cluster_common](FieldMatch/ClusterCentral.lean) 50–67 first intersects over the two natural indices. [cluster_simultaneous and cluster_common_bound](FieldMatch/ClusterCommon.lean) 24–39 intersect over any **fixed countable** family of tests. Their Hilbert space for the ambient operators is common. The resulting bounds are scalar and can be applied before selecting the fibre Hilbert space. An arbitrary sector-dependent selection would be invalid. On the unit interval with Lebesgue measure each singleton is null and their full union has measure one.

[clusterSection](FieldMatch/ClusterSection.lean) 34–67 requires both actual compressed columns and equality of the uncompressed error norm with the sampled scalar. The odd scalar vanishes. The even target space can grow by the line spanned by the unit. The shared-list application [cluster_rows](FieldMatch/ClusterRoster.lean) 78–94 requires the same indexed errors, a spanning list and the matched sections. The existence of spans separately in each chart does not supply this identification, especially when the chart vacuum value used to center the scalar depends on the sector. The endpoint assumes `clusterRows` directly. Its `clusterDiscrete` witnesses can have separate grids for separate pairs.

## 3. Fixed pairs and radial restoration

[ClusterFinite](FieldMatch/ClusterFinite.lean) 19–74 selects actual family members from their span. [ClusterSpin](FieldMatch/ClusterSpin.lean) 18–84 and [ClusterPrimitive](FieldMatch/ClusterPrimitive.lean) 41–101 give finite-dimensional ranges for the four columns, including the given map on `SpinSlots 1 5`. For scalar $S$ with vacuum value $v$, current $a$, one-form $e$ and primitive $b$, the columns in order are $S-v\mathbf1,a,e,b$. Their parities are even, odd, odd, even.

For list lengths $n_0,n_1,n_2,n_3$, [clusterIndex](FieldMatch/ClusterRoster.lean) 58–70 and [siteTag](../mass_gap_formal_20261227/PhysicalFields/LocalBounds/TimeFamilies.lean) 32–33 give

| Slot | Ordered column indices | Sign |
|---|---|---|
| 0 | $(3,0)$ | $+$ |
| 1 | $(0,3)$ | $-$ |
| 2 | $(2,1)$ | $+$ |
| 3 | $(1,2)$ | $+$ |
| 6 | $(2,0)$ | $+$ |
| 7 | $(0,2)$ | $-$ |

There are $2(n_3n_0+n_2n_1+n_2n_0)$ indexed tests. Each includes the full Cartesian product of the two lists. The displacement direction varies independently of the directions that selected the labels. [cluster_read](FieldMatch/ClusterRead.lean) 42–86 proves linearity via the second regularization and the weak time integral. [cluster_product](FieldMatch/ClusterProduct.lean) 40–78 expands both factors before taking the limit of the ordered product with the two exterior projections. This handles redundant representatives without assuming linearity of the label assignment.

[ClusterApply](FieldMatch/ClusterApply.lean) 50–84, [ClusterSums](FieldMatch/ClusterSums.lean) 36–61 and [ClusterSpan](FieldMatch/ClusterSpan.lean) 26–83 intersect finitely many allowed ranges of $a$ and add the finite target spaces. Coefficients of the family expansions are fixed at the requested spinor and direction. There is no conclusion uniform in those coefficients.

For sites $+,-$ at $\pm rw/2$, [ClusterPair](FieldMatch/ClusterPair.lean) 58–81 adds the scalar corrections $vr(e_+-e_-)/2$ and $vr(b_+-b_-)/2$ between the same projections. [ClusterSingle](FieldMatch/ClusterSingle.lean) 32–96 absorbs a point growth bound $CK^m$ with zero subtraction for $(m+1)a\le1$. [ClusterOrders](FieldMatch/ClusterOrders.lean) 50–78 uses slots $6-7$ and $0-1+2+3$ in [inwardN and inwardM](../mass_gap_formal_20261227/PhysicalFields/LocalBounds/InwardWords.lean) 41–46. The odd products have the same sign because $-e_-a_+=a_+e_-$. These are the restored radial words before the separate vacuum subtraction of [Kai Xu v2](https://arxiv.org/abs/2612.20720v2), lines 1614–1632.

## 4. Angular hypotheses and verification

[cluster_reflected](FieldMatch/ClusterTests.lean) 66–84 supplies the two basis-spinor readings and the even reading. I compared [cluster_arc](FieldMatch/ClusterArc.lean) 52–73 with [reflected_arc](FieldMatch/ReflectedArc.lean) 86–108. After removing the radial conjunction and renaming the predicate, their source texts agree. The two [ArcWilson](FieldMatch/ArcWilson.lean) expansions still require their residuals to tend to zero at every fixed nonnegative cut. The common modes and first expansion for the two finite probe lists, the second expansion, frames, regularity, tensor and primitive conditions and parity are retained. The gap conclusion agrees byte for byte with [ReflectedGap](FieldMatch/ReflectedGap.lean). The physical sector, current, stress, charge, spin, locality, cyclicity, magnetic comparison and pair hypotheses remain. [U1](../mass_gap_formal_20261227/COMPLETION.md) remains open.

I read issue 305, the 24 new Lean sources and the note. I ran `git diff --check`, `git archive`, `git ls-tree`, `shasum -a 256` and isolated `python3 -I -B -W error` comparisons. The previous 328 Lean sources are unchanged. All 352 modules are reachable from `ClusterGap` over 433 internal import edges. The plan contains 1,128 reports. The 24 direct inputs match the Git sources and all 68 individual recorded reports list only `propext`, `Classical.choice` and `Quot.sound`. The driver changes only the manifest digest, endpoint and goal. I matched 1,265 frozen parent source blobs, regenerated two aggregate byte strings and checked the recorded 1,267-module, 6,219-report parent audit. All 918 common Xu pins agree. The additional 429 official modules are outside this graph. **The author's extension replay was still in progress at review time.** This review checks the individual records and the replay plan. I did not run a clean Lean replay.

For an exact check I used every ordered pair of binary two-by-two matrices, with the second list reversing the first and both coefficient vectors in $\{-1,0,1\}^2$. All 20,736 first diagonal entries agreed with the full bilinear expansion. Omitting cross terms failed 9,376 cases, inserting the first-coordinate projection between factors failed 5,184 and reversing the factors failed 4,608.

For $1/a\in\{13,16,24,32,48,64\}$, $k=0,\ldots,7$, $\beta\in\{1/8,1/4,1/2,1,2\}$ and $4t=49,\ldots,800$, all 145,888 admissible rational cases passed the ceiling and exponent tests. Removing the $k$ in the final exponent failed 3,395. For $2\bar\sigma=0,\ldots,23$, $2\varpi=4,\ldots,23$, $\varepsilon'\in\{1/8,1/4,1/2\}$ and $32a=1,\ldots,32$, all 46,080 exponent comparisons passed. These finite checks test the arithmetic and order of multiplication.

| Evidence | SHA-256 |
|---|---|
| Xu v2 manuscript | 8fc6803b050660df6e5c27e270f16cbc398f0145cf8c6dd6f942a8a4dfdb3b66 |
| Reviewed note | 4a41bd3816f64c4a237a75cc3bb73ff268c7fbb464f72c6b0447d018c5e2e80b |
| Manifest | 3e974579dc001fa7feafff68ad9505139b402d5f0633a960cfeac702429b8b99 |
| [Matching driver](FieldMatch/verify_match.py) | 1b73b818d8cf28d5561039a58a5b886230b287eafdae151c8a6f1620414e0682 |
| Matching inputs | 56d28fbef76f63eb26e3368ecb7c3e8bfaa964c7ae9dcfa462921564e476eda7 |
| 24 direct logs, sorted compact JSON pairs of module and SHA-256 | aa321f19524605ac3277b0768fd46f34f1acc5311ed980520e15ec6ead49a6d7 |

Signed by OpenAI Codex GPT-6 `/root/reflected_audit`, distinct same-family internal AI reviewer under Li Botao, 29 December 2026 UTC.
