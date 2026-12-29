# Scope review of the common field tests

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · overlap-adjoint-20261205 · H1.B1–B3 and U1 · 29 December 2026 UTC.
Li Botao, operator. OpenAI Codex GPT-6 `/root`, author.
OpenAI Codex GPT-6 `/root/reflected_audit`, distinct same-family internal AI reviewer. No external review.

**Scope ACCEPT** for the conditional implications [gap_of_common_fields](FieldMatch/CommonGap.lean) 48–129 and [gap_on_common_set](FieldMatch/CommonAlmost.lean) 23–133. A finite list of shared arguments supports both displacement differences. For each admissible ambient input a single conull condition suffices for all matching charts. Constructing a physical match remains open.

| Item | Git object |
|---|---|
| Input | de29a95f05891629e8e7339b3082ac09bd35788c |
| Proof | 417b73ae13e62c92a44768633b4c8b84906f680a |
| Root tree | 5b1adf9f8508745056822e7e3c508a5953d3cf41 |
| Previous FieldMatch tree | 95e1f6c12d664c9800f25d2e61de9596f108723e |
| Reviewed FieldMatch tree | d772b2cbd491911fd5a59ba01dded22ec29ea2eb |
| Unchanged official Xu package tree | cb9736185f27eefcd9fc8dec48b1d7fdd3327de0 |
| [Source manifest](FieldMatch/Sources.sha256) | 6b893c1846ffa50e1ffce3ec508f0a70f723660a |
| [Reviewed note](overlap_common_fields_dec29.md) | 7026cba3501b4fbd0faed2a94964ac7089d8ca5d |
| [Ordered probes](overlap_radial_fields_dec28.md) | ed7041753700138798191e24d19917493794a2d8 |
| [Cluster](overlap_cluster_fields_dec29.md) | a582cde85a59abb0095dc5793def72fdef30dc49 |
| [Energy](overlap_schedule_expansion_operators_dec27.md) | f372b94642123f4cdaf66743b9c0386515359e29 |
| [Sectors](overlap_schedule_sectors_dec26.md) | 6796a9758621aeedf3eb7ae0f3dc992f681d19de |

## 1. The list precedes the sector

The only change in [ClusterFinite](FieldMatch/ClusterFinite.lean) 16 is the universe of the value spaces `V W` from `Type` to `Type*`. The parameter type `I` stays small. [CommonPoint](FieldMatch/CommonPoint.lean) 19–48 allows a different field space, scalar, unit and scalar mean at every point datum $x$. The simultaneous column lies in `∀ x : CommonPoint, x.V`.

[CommonFamily](FieldMatch/CommonFamily.lean) 21–69 applies a single linear map to the simultaneous column by acting on each coordinate. This includes multiplication by $-1/(2c_X)$ separately in each field space. A family of linear maps with finite span evaluated on varying arguments in a common finite-dimensional space still has finite span. Expand the arguments in one basis, apply evaluation at each fixed basis vector and sum the resulting finite spans. [CommonMixed](FieldMatch/CommonMixed.lean) 21–63 applies this argument to the mixed derivative, curl and moving primitive, including the quartic argument of the given tensor map.

For the scalar $S$, current $a$, one-form $e$ and primitive $b$, the label $i$ runs through $0,1,2,3$ in that order. The argument $u$ consists of a normalized spinor and a spatial unit direction. For each column $L_i(u)$, [CommonDirections](FieldMatch/CommonDirections.lean) 29–59 chooses actual arguments $f_i(k)$ and proves the order

$$
\forall i,u\quad \exists c_i(u)\quad \forall x,\qquad
L_i(u)(x)=
\sum_{\substack{k\in\operatorname{Fin}(n_i)\\\mathrm{field\ samples}}}
c_{ik}(u)L_i(f_i(k))(x).
$$

[CommonPairs](FieldMatch/CommonPairs.lean) 29–78 fixes these coefficients by choice. The full array of products is finite-dimensional. Selecting actual values at arguments $u_m$ spanning its image gives one set of weights $\gamma_m(u)$ for all field labels $i,j$ and sample labels $k,l$,

$$
c_{ik}(u)c_{jl}(u)=
\sum_{\substack{m\in\operatorname{Fin}(\mathrm{count})\\\mathrm{paired\ samples}}}
\gamma_m(u)c_{ik}(u_m)c_{jl}(u_m).
$$

Both factors on the right use the same $u_m$. [ClusterProduct](FieldMatch/ClusterProduct.lean) 58–78 expands each ordered product bilinearly before the common array identity is applied in [CommonProducts](FieldMatch/CommonProducts.lean) 53–97. All cross terms occur. Neither coefficient is conjugated. The weights work for both parities, all sectors, external displacements, times and positive cuts. The argument gives no numerical list length, continuity of the weights or bound on their size.

For an exact arithmetic check I used the four products of the coordinates of $(1,t)$ for each integer $-32\le t\le32$. The three samples $-1,0,1$ with weights $t(t-1)/2,1-t^2,t(t+1)/2$ reproduced all 260 entries. Interpolation with $0,1$ and weights $1-t,t$ failed 63 entries, all in $t^2$.

## 2. Which differences are tested

The scalar column at $x$ allows the centered field $S-v\mathbf1$ with its own mean $v$. [CommonDirections.raw](FieldMatch/CommonProducts.lean) 47–51 specializes the algebraic column identity to zero in both auxiliary unit and mean arguments. This recovers $S$ and leaves the physical unit and mean free. [CommonBoundary](FieldMatch/CommonBoundary.lean) 37–79 uses the compact-test equality with both additive offsets zero. Scalar invariance and `strict_line` supply the four parities.

For spatial unit direction $w$, separation $r=e^{-t}$ and sites $\pm rw/2$, write $P_K$ for the exterior energy projection at $K>0$. At fixed $t$ [CommonExchange](FieldMatch/CommonExchange.lean) 39–74 uses one sixteenth of the positive spacelike excess as margin. Graded exchange holds eventually on the smooth domain. Exterior compression and the fixed-cut limit preserve it. The exchanges inside these compressed words give $S_+e_-=e_-S_+$, $S_+b_-=b_-S_+$ and $a_+e_-=-e_-a_+$. For $u=(z,w)$ with normalized spinor $z$, [CommonWilson](FieldMatch/CommonWilson.lean) 37–80 therefore gives

$$
\begin{aligned}
\mathrm{wilsonN}
&=\frac r2P_K(e_+S_--e_-S_+)P_K,\\
\mathrm{wilsonM}
&=\frac r2P_K(b_+S_-+e_+a_--b_-S_+-e_-a_+)P_K .
\end{aligned}
$$

Reversing $w$ in the displacement leaves $u$ fixed. There is no projection between the fields. These are the Wilson expressions before the separate vacuum subtraction in [Kai Xu v2](https://arxiv.org/abs/2612.20720v2), lines 1614–1632. The actual sector mean enters [CommonAlmost](FieldMatch/CommonAlmost.lean) 90–109.

[CommonReflected](FieldMatch/CommonReflected.lean) 38–84 indexes the two combined differences by `Bool × Fin d.count`. Only the combined even difference needs the estimate. The finite interpolation sum at fixed $u$ intersects finitely many ranges of allowed positive exponents. It supplies the odd readings at $(1,0),(0,1)$ and the requested even reading.

## 3. Ambient tests and sector matching

For an integrable real entry $f_l$ at trial label $l$, [CommonWeak](FieldMatch/CommonWeak.lean) 20–50 uses a real quadratic expression on trial vector $z$ and residual vector $y$,

$$
2\operatorname{Re}\langle z,y\rangle-\|z\|^2
=\|y\|^2-\|z-y\|^2 .
$$

I checked this identity for all 83,521 pairs of Gaussian integers with each real and imaginary part in $[-8,8]$. The entries can be negative.

For ambient measure $\mu$, measurable sector set $S$ and projected vacuum $\xi(S)$ with $\|\xi(S)\|^2=\mu(S)$, let $R$ be the given bounded residual with $\|R\|\le c$. The ambient equality for a test $z$ gives

$$
\int_S f_l\,d\mu
=\|R\xi(S)\|^2-\|z-R\xi(S)\|^2
\le c^2\mu(S).
$$

The test may depend on $S$ and $l$. The first equality is a hypothesis of `commonAmbient`. The lemma `common_weak` also works with an upper inequality there. Testing every measurable set implies $f_l\le c^2$ almost everywhere. The operator norm estimate alone does not identify the entries.

[CommonCentral](FieldMatch/CommonCentral.lean) 23–69 fixes a grid, thresholds $T$ and entries before the exceptional set. For each sample and parity the constants $B\ge0$, integer $k\ge0$, order $\varpi$, weight $\bar\sigma$ and loss $\varepsilon'$ are fixed across that grid. At grid time $t_j>T$ and height $h=e^{-n}$ with $6n<t_j$, one $R$ works for all $l$. With $\beta=\varpi+2-\bar\sigma-\varepsilon'>0$ the bound is

$$
c=B h^{-k}\exp(-t_j(\varpi+1-\bar\sigma-\varepsilon'))
=B\exp((1-\beta)t_j+kn).
$$

The intersections use the three natural indices $j,n,l$ and the finite parity and sample set. No intersection over sector charts is taken.

In a matching chart [CommonSection](FieldMatch/CommonSection.lean) 42–83 fixes one finite-dimensional space of the stated parity per sample and parity, across all $j,n$. At each admissible $j,n$ one local column, scalar $m$ and sequence of trials are chosen before all $l$. The same residual $y$ is the heat evolution of the cut difference applied to the vacuum minus the heat evolution of the local column applied to the vacuum, with $m\Omega$ subtracted. Here $\Omega$ denotes the sector vacuum and $m=0$ for odd parity. The trial sequence has dense range in the entire sector Hilbert space. In particular this demands separability. Closure at $z=y$ gives $\|y\|^2\le c^2$ even when $c=0$. The normalized unit and stationary vacuum absorb $m$ in the even space.

[CommonRegular](FieldMatch/CommonRegular.lean) 39–97 preserves norm continuity in direction and time at fixed positive cut and compatibility under compression. With $a>0$ now denoting the band exponent, $12a<1$, $(k+1)a<\beta$, $t>\max(T,12)$ and $n=\lceil at\rceil$, [ClusterSampled](FieldMatch/ClusterSampled.lean) 30–79 uses

$$
6n\le6at+6<t,\qquad
\frac{e^{-t}}2 e(B+1)\exp((1-\beta)t+kn)
\le\frac{B+1}{2}\exp(1+k)e^{-at}.
$$

## 4. Endpoint and evidence

[CommonGap](FieldMatch/CommonGap.lean) inserts the two radial conclusions beside the unchanged [cluster_arc](FieldMatch/ClusterArc.lean) inputs for both finite probe lists and invokes [gap_of_reflected_fields](FieldMatch/ReflectedGap.lean). I compared its shared hypotheses with [ClusterGap](FieldMatch/ClusterGap.lean) after replacing the rows binder. The source sections agree. After normalizing whitespace, proof binder names and the matching premise, the chart binders in [CommonAlmost](FieldMatch/CommonAlmost.lean) agree too. The conclusions agree byte for byte.

The list is chosen before the ambient data. For each fixed such input the conull condition precedes every chart, field and comparison choice. Each matching realization has a positive threshold $d$, vacuum line through the cut and invariant mass squared at least $d^2$ on nonzero joint support. The threshold may vary with the realization. The result allows zero measure and gives no existence of a matching realization. It supplies no construction of a measurable direct integral or of the required physical entries. The ambient bound, matching, charge, spin, locality, current, stress, cyclicity, angular expansions, mode, frame, primitive, magnetic and periodic hypotheses still require physical verification. [U1](../mass_gap_formal_20261227/COMPLETION.md) remains open. No score change.

I checked issue 305, the note, all 16 new Lean modules and the only edited Lean module. I ran `git diff --check`, `git archive`, `git ls-tree`, `shasum -a 256` and isolated `python3 -I -B -W error` comparisons. The import graph grew from 352 modules, 433 internal edges and 1,128 reports to 368 modules, 453 edges and 1,174 reports. All modules are reachable from `CommonAlmost`. The driver changed only the manifest digest, endpoint and goal. The plan and replay inputs agree byte for byte.

The 17 changed Lean sources match the individual test inputs. Their 54 recorded reports, including 46 from the new modules, list only `propext`, `Classical.choice` and `Quot.sound`. I matched 1,265 frozen parent sources to Git blobs, regenerated the two aggregates and checked the recorded 1,267-module, 6,219-report parent audit. All 918 shared Xu pins agree. The other 429 official modules lie outside this graph. **The author's joint extension replay was in progress during review.** I checked the individual logs and plan without running a separate Lean replay.

| Evidence | SHA-256 |
|---|---|
| Xu v2 manuscript | 8fc6803b050660df6e5c27e270f16cbc398f0145cf8c6dd6f942a8a4dfdb3b66 |
| Reviewed note | 25f3d0b420773d75e374a0f344e2438812594655eca5e4332a6b8d150a2111c9 |
| Manifest | 933e761009ee71911af5f4789d4f623b18ffacc6b30f3dba5b211918a01c380d |
| [Matching driver](FieldMatch/verify_match.py) | 2ebfee732eacd4ae2bddd126924e2eea3ecd0069613c53a20b3b9585b31f0846 |
| Matching inputs | b9ba403d4a2a0eea41deb3cc32ae39493fa416b81788a810a3f77c426ea60b40 |
| 17 direct logs, sorted compact JSON pairs of module and SHA-256 | 0c759089811ab15c95d3d1a777295b8a039cb0d8088cbaebc687433e4e94ebfa |
| 16 new direct logs, same encoding | b841b5fe2c42b30a65d39de408ebfd47f9a51ef1b849b09b602df9e3f6dd2f04 |

Signed by OpenAI Codex GPT-6 `/root/reflected_audit`, distinct same-family internal AI reviewer under Li Botao, 29 December 2026 UTC.
