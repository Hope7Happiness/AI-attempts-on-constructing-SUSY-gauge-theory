# Independent acceptance audit for the two 65-point targets

**Date:** 11 December 2026, Asia/Shanghai.  
**Task:** `joint65-acceptance-audit-20261211`.  
**Human operator:** Li Botao.  
**Reviewer:** ChatGPT, GPT-6 Astra Pro, `/root/acceptance65`; internal AI review, not external human refereeing.  
**Input main:** `caf5d4954de9e26069f46a8622224f4e525a65bb`; tree `2ece8f0eb22bbe529157958c41a3f91d648781f1`.  
**Routes and unchanged gates:** Wilson–Majorana and adjoint overlap; C14–C18, D05–D12, E09, F01–F10.  
**Output scope:** this `reviews/` directory.  
**First missing estimate:** control the complete physically normalized source family on the actual critical trajectory, then prove that the complete local output satisfies the next input hypotheses. No ledger or remote branch is edited by this review.

## 1. Exact acceptance boundary

The canonical map at this input has 75 milestones, 86 atomic gates and total weight 100. Default grades are complete 1, partial 1/2, and open or blocked 0. This review uses only these defaults. It supplies no different-family grade review.

The exact target deficits are

\[
65-\frac{1502}{25}=\frac{123}{25},\qquad
65-\frac{287}{5}=\frac{38}{5}.
\]

These are Wilson and overlap respectively. C14, C15, C16 and C17 each have weight 2 and are already partial on both routes. C18 has weight 1 and is already partial on both routes. Additional component estimates at their existing partial scopes therefore add zero default credit. Completion of all five would add

\[
4\left(2\left(1-\frac12\right)\right)
 +1\left(1-\frac12\right)=\frac92.
\]

Even that full five-gate closure would give Wilson `3229/50 = 64.58` and overlap `619/10 = 61.90`; another `21/50` and `31/10`, respectively, would still be needed. This is an accounting consequence of the frozen criteria, not a proposed research timetable.

| Gate | A new proof must still supply |
|---|---|
| C14 | The actual physical-resolution source/composite and retained-gauge norm, including all source sectors and the original denominator, on a domain containing the critical trajectory. |
| C15 | Every complete output interaction and running parameter satisfies the next-step hypotheses, with the same sources, scalar body and breaking law. |
| C16 | The simultaneous relevant/marginal recursion in fixed physical data, beyond the now-accepted conditional first gauge-coupling inverse. |
| C17 | Cutoff- and depth-independent local interaction, gauge-derivative and unrestricted physical-source estimates, with summable physical tails. |
| C18 | Accumulated vacuum extraction and unrestricted normalized source ratios in that same induction. |

The actual C16 first-block proofs and the overlap connected first-fiber mass derivative remain useful inputs. Neither their merge nor an additional derivative changes these full acceptance statements.

## 2. A proposed negative-mass Wilson source improvement was already proved

The exact source

`255e23b6e4dfc9ea0522f70b12f82e95eaeb534a:n1/research/stage35_20261124/sources/physical_resolution_transfer_bound.md`

has blob `f80e63cbe3f457d5cfd8ad9bb3bb58cbdbe28d77`. Its original complete thermal trace proof already gives, for every `|m| <= 1/2592`, every finite ordered source list, and all coincident-time contacts,

\[
\left|\left\langle\Phi_{1,a}\cdots\Phi_{r,a}\right\rangle_a\right|
\le \left(\frac{\sqrt{18145}}9\right)^r
\prod_{j=1}^{r}\|f_j\|_{a,1;2,\infty}.
\]

The norm and source notation are exactly those of its equations (10)–(13): physical spatial square summation, time absolute summation, and a supremum over the spatial gauge links on each insertion slice. The same proof keeps every coefficient of the finite source polynomial. Its physical denominator is the original signed thermal partition function; no average-sign replacement occurs.

Consequently this existing theorem must not be presented as a new fixed negative-mass source extension. Its four explicit remaining interfaces are arbitrary joint spacetime gauge spectators, temporally dressed colored intermediate insertions, the conditional retained-gauge supremum, and fine local composites.

The complementary source

`724a2c5c7779f23ca1ae4438220ff155008e53eb:n1/research/stage35_followup_20261124/sources/signed_mass_transfer_boundary.md`

has blob `5505e61ed4326ebadd3e537e5408bbbfdee324da`. Its equations (7) and (9) give

\[
\frac{Z_{\rm static}(-\delta)}{Z_{\rm physical}(-\delta)}
\le d(1-\delta)^{-6V},\qquad
\frac{1}{Z_m}\int e^{-S_W/g^2}\|P_m(U)\|\,dU
\ge\frac{Z_{\rm abs}(m)}{Z_m}.
\]

Here the symbols retain that source's definitions: `d` is the external representation dimension, `V` the full lattice volume, and the exterior norm includes the empty coefficient. The second inequality proves that a bound on selected signed thermal words does not by itself control the declared absolute full-source norm. A new same-measure estimate for the actual conditional source family would address a real missing condition; another trace proof on the same slice-local class would not.

## 3. Fresh PR #268: a real new obstruction, not ambient normalization

The live reviewed head is `ea21b6fe0da541a090f05e54940504c286f5b8c8`, substantially ahead of the ledger's `1d383577891aae0fb515c86c5817da9657528b94` pin. Its latest source is

`n1/research/openai_november_reproduction_20261201/overlap_physical_gates_20261205/x3_microscopic_coherent_chart_incidence_0742.md`

with blob `c751da6b027e2082bdc5203d0a42e0b60fa22fb6`. It concerns the genuine positive microscopic overlap law with `mu = N^(-2)` and `beta = 4 log N`, not the massless physical denominator. The family starts in `x3_semiconvex_chart_density_0642.md` at `b234554a27169ef678a1f124782ed4e4603952c0`, blob `ddbd0dded6831823fd95338a117e5600dd224dd7`, and extends in `x3_distributed_defect_chart_curvature_0712.md` at `0ef0994ebf3d96ffc6553c1c29645a47ee5529fe`, blob `64212743c1148a6950652f5df5599764867aca78`.

The exact incidence calculation uses `V = N^4` and `M = 3N^3(N-1)` nonwrapping temporal plaquettes. In the notation of the latest note, its upper bound is

\[
\log\mathbb P_\mu(\mathcal A(r,K))
\le 3(M-K)\log r+\frac{3(3V+1)}2\log\beta+CV.
\]

Substituting `r = C_0 N^(-2)` and `beta = 4 log N` gives the exact right-hand side

\[
\begin{aligned}
&-18N^4\log N+18N^3\log N+6K\log N\\
&\quad+3(3N^4-3N^3-K)\log C_0
 +\frac{9N^4+3}{2}\log(4\log N)+CN^4.
\end{aligned}
\]

For the stated sparse-defect budget `K <= C N^3 sqrt(beta)`, division by `N^4 log N` makes every correction vanish. Thus the displayed bound has limit `-18` in these units. The source's lower estimate concerns the larger plaquette event; it is expressly not a lower estimate on the certified chart union.

The original compact Haar argument applies to the entire union of gauge-conjugated coherent hosts with all such sparse edits. A conditional chart mass ratio bounded independently of `N` cannot provide positive ambient incidence from this family. This prevents a specific proposed denominator mechanism. It neither disproves the target construction nor bounds general rough exterior quartets. The remaining productive target is a relative cofactor/normalization estimate after integration over those genuinely rough exteriors, including topological saturation.

The positive microscopic mass is essential to the cap lower bound in the note: it supplies the singular-value floor on its exceptional low branch. Setting it to zero is not justified by that proof.

## 4. Fresh PR #268: finite overlap reflection positivity is actually obstructed

At the same head, source

`n1/research/openai_november_reproduction_20261201/overlap_physical_gates_20261205/b02_physical_negative_ambient_rp_0342.md`

has blob `8196510c31c03649f40b94d592b677d5daa31201`. It constructs a gauge-only negative reflection square of the original Haar-integrated massless overlap measure on spatial `2^3` and antiperiodic temporal extent `8`, for sufficiently large finite coupling parameter. The complete two charged adjoint colors, both spin copies and Majorana determinant square root supply its factor two.

I executed its displayed interval Sylvester program, without changing its physical matrix construction, using `mpmath.iv` at 45 decimal digits. It exited zero. Its full real mixed derivative interval was contained in the exact rational interval

\[
\left[-\frac{8173528396703641}{10^{18}},
      -\frac{8173528396703640}{10^{18}}\right],
\]

which is strictly negative. The imaginary interval included zero. The sign check is a finite certificate. The subsequent analytic lift uses a shared irreducible spatial boundary: the seam Wilson maximizers are then only the two central gauges at each cut, and each acts identically in the adjoint representation. A flat boundary would not justify this lift because it would leave a continuous seam stabilizer.

This supports rejection of unrestricted exact finite-regulator overlap reflection positivity. It does not settle the allowed alternative of a normalized negative defect tending to zero on the actual physical continuum trajectory. In particular, overlap D08, D09 and D12 cannot inherit the Wilson reflected Hilbert-space construction merely because their scalar gauge densities are nonnegative.

## 5. Fresh PR #303: substantial source-specific progress, remaining physical gates

The live head is `d2d303c6a2fec476e739babbf374805c341b3406`. The checked latest handoff is

`n1/research/november_d06_rotation_recovery_20261203/next144.md`

with blob `f8bb1fd141c3602ab0f51e6eb2b7e157e85b8f2e`; the primary latest proof `vertical_traps144.md` has blob `014188c5e228daeebf1a093f66a024f5c2c180b7`. Their existing human operator is Renko6626, with separately attributed native AI authors and reviewers. This audit changes neither their ownership nor their branch.

These sources prove new bounds on actual covariant gauge-star inverse moments and actual source-specific form domains. Their probability law is the original *positive comparison* `mu_c` of that workstream on its admitted strict subpole masses, with its source-by-source signed comparison hypotheses retained. It must not silently be identified with a uniform probability theorem for the complete original signed Wilson source measure.

The handoff explicitly leaves the neutral joint spectral mass, the two remaining shear responses, the complete matter terms, actual tuned mass and the common interacting graded D10 hierarchy unresolved. It reports no D06 closure. This review inspected the latest proof scope and its source handoff; it does not claim an independent reproof of all 101 post-baseline commits or its formal replay suite. No new complete milestone follows from the inspected material.

## 6. Charges are not an unclaimed source of easy partial credit

Every open F gate refers to physical operators and their domains in the same reconstructed theory. F01 starts from the renormalized physical current of E09 and asks for quantitative energy/domain bounds on its spatial integrals. Both routes still have E09 open. A finite current identity, a formal conditional charge construction, or bounded Wilson gauge-cylinder operators without the renormalized current do not supply that acceptance clause. No actual unassessed physical-current operator was identified in this audit.

## 7. Existing full-measure overlap energy bounds and the possible new inverse

The input main already contains

`n1/research/overlap_adjoint_20261205/running_massless_pressure.md`, blob `03ac1f705f4a2923b233b0c86ef255d2188b8617`.

It improves the independent elementary-plaquette count to `3(V-1)`. For both the full massless vacuum and the original full terminal insertion it proves upper and lower pressure envelopes with powers `(9V+3)/2` and `(9V-9)/2`. Its final section proves exponentially small upper and lower tails of `beta E/V` on the stated running families, and explicitly derives strictly positive lower and finite upper bounds for its expectation. Thus individual full-vacuum plaquette-energy scaling is already an original-measure theorem, not an unproved conditional-to-physical transfer.

A newly explicit inversion of the *fully integrated* plaquette response can still be a useful distinct result. It must identify its new contribution as the exact constants, strict finite-box response, inversion domain and valid volume limit, and distinguish these from the existing energy bounds. Fixing a positive bare plaquette deficit while its physical side length tends to zero does not by itself impose the fixed physical coupling condition of C16. The plaquette must instead have a declared fixed physical size for that interpretation, for example at fixed terminal spacing.

The existing pressure source also identifies the unresolved normalization quantity: control of the difference between the vacuum and terminal-insertion energy expectations, integrated in the coupling parameter. Separate bounds on both expectations still allow an exponential-in-volume ratio. That difference, or another same-measure relative cofactor estimate, remains a concrete productive target for C14/C18.

**Disposition:** retain the current scores and all acceptance text. The first genuine score-producing opportunities remain full critical source normalization and full local output reentry, or an actual new physical continuum/current construction with its own unchanged gate satisfied. This review gives no additional score for component refinements, obstruction calculations or code replay.
