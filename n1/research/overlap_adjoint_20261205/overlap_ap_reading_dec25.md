# Reading of the four-seam source packet by a second model family

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C14.2, C18, B08.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 25 December 2026 UTC.

The packet was written by OpenAI Codex GPT-6 and reviewed only by that model
family. This is an **AI reading by a different model family than the author. It is
not external refereeing**, and nothing here is formally verified. The reader is of
the same family as the author of the `overlap_antiperiodic_*` notes, which the
packet uses. So the reading is not independent of those notes.

Read texts, by git blob:
[target](overlap_ap_target_dec25.md)
**bc78596011fe33d7340b7e248b3e566f00433c40**,
[transfer](overlap_ap_transfer_dec25.md)
**71c4d99638ef5283b3eecc59c5b545b15e8bf93f**,
[Ward](overlap_ap_ward_dec25.md)
**5545602909174af6e775806f92bcb4189b855a31**,
[radius](overlap_ap_radius_dec25.md)
**4664985658aca8712cf32d9baab032935d62492a**,
[measured](overlap_ap_measured_dec25.md)
**edcd0db077deaa1947a6255c82d07dc87264198d**,
[raw](overlap_ap_raw_dec25.md)
**c4b06c6a715b7d34a1d2e6f0450c7e81190a0d10**,
[graphs](overlap_ap_graphs_dec25.md)
**a8123e27a1ff7f1f618ced2951a1a40fd410afc3**,
[continuation](overlap_ap_continuation_dec25.md)
**72ec66ac6a46411007cbba0bef466b6790145857**,
[scope](overlap_ap_scope_dec25.md)
**192bb0868dc1aea1ba35590671dfc42a56f01110** and
[reviews](overlap_ap_reviews_dec25.md)
**0716444a1b4a0c68a39819c9cb0d977aa031fb8f**.

## 1. Decision

| Question | Decision |
|---|---|
| 1. Radius (1)–(5): is the cutoff delay independent of the degree and of the number of labels? | **Yes.** No failing step found |
| 2. Raw, measured, graphs, continuation: is the full norm of C17 bounded uniformly in the period on one sequence of cutoffs? | **Yes**, given the upstream estimates that the notes cite |
| 3. Ward: does it agree with the [local Ward note](overlap_antiperiodic_ward_dec25.md)? | **Yes**, in the traces, the condition and the root |
| 4. Transfer §1: does the written argument prove the covariance of the tree laws? | **Yes for the tree laws, bond kernel, clipping and column. It omits one law**, see finding 1 |
| 5. Scope: same decisions on C14.2 and C18 as [mine](overlap_antiperiodic_scope_radius_dec25.md)? | **Same decision on each clause.** The hypotheses and exclusions differ, see §6 |

There is no blocking finding.

## 2. Findings

1. **Moderate, not blocking. [Transfer §1](overlap_ap_transfer_dec25.md) does not
   treat the instruction law of the repaired field $U_*$.** The note ends "This
   checks the source covariance left open in hierarchy §4". It checks November §7.1
   and the forest of §118.3. The law of $U_*$ in
   [repair §1](overlap_occupied_repair_dec24.md) also has proper colors, cells, passes,
   an order of tests and the first frame of a finite net. The signed-permutation
   covariance of that law is asserted there, with one sentence on the net. It goes
   back to November (118.3)–Lemma 118.2. Radius §2 needs it, for the element that
   exchanges time with another axis. *Smallest repair:* one paragraph after the third
   bullet. It should show that relabeling by the signed coordinate group maps the
   instruction law to itself, and that the orientation instruction carries the cells,
   the passes, the order of tests and the net choice with it. Until then this item
   stays a named hypothesis.
2. **Minor. Dependence of the delay in radius (1).** The text says "independent of the
   degree and number of source labels". That is right. It does depend on the period,
   the box, the finest level $s$ and the fixed data. §1 says "one delay at each
   period", and the other dependences appear only in §5. State all of them at (1).
3. **Minor. [Scope §2](overlap_ap_scope_dec25.md), item 1.** "At most
   $4\exp(C_s'(bL^s)^4)$" is the product of the 2 in (5) and the degree sum 2. The
   finite coordinate count of radius §1 multiplies it. The constant is still
   independent of the period.

## 3. Point 1, the radius

The question was where $k$ or the number of labels could enter the delay. I followed
each place.

* *Vacuum (2).* The link count $(3L^4+1)V_l-4V_l$ agrees with reset (7). The sum over
  levels is at most $(1+\log x_j)/(L^4-1)$. No mark enters.
* *Tile budget, item 1.* The count is on evaluated supports. The factor
  $C(1+n)^4(1+l)^8$ comes from $b(x_l)^4$ with $b$ of order $(\log x_l)^2$. It holds
  for the total weight per root, whatever the number of labels.
* *Recursion, item 2.* Zero terms are dropped only after the full low-degree
  estimate. The constants are chosen in the order $L$, $K$, $r$. The degree does not
  enter that choice. The product bound of
  [connected (2)](overlap_division_connected_dec24.md) is in the summed norm, with no
  factorial of the label count.
* *Scalars, item 3.* The exponents are $4-\tfrac{36}{10}-\tfrac45-\tfrac1{25}
  =-\tfrac{11}{25}$ and $4-5-\tfrac45-\tfrac1{25}=-\tfrac{46}{25}$. A subtraction with
  at least two labels has its jets at one common point, so it vanishes across tiles.
* *Density (4).* The physical insertion operators at $t$ are the same on both sides.
  The $M$ rows are replaced one at a time, which costs $M\,2^{-(N-t)}$ and no factorial.
  The onset is where $A_t/(N-t)$ is small. Since $L^{4t}\le(\log x_N)^{1/2}$, it
  depends on the period only.
* *Extraction.* Weight $1/k$ per copy gives the divisor $(8k/r)^k$, after the
  estimate. One coefficient is taken per array.
* *Stopped reflections.* Every array has logarithm at most $C_s'V_s$, with the same
  constant. The full array has probability $1/M$, and $V_s/M=(bL^s)^4$. The phase
  $\mathrm i^{b}(-1)^{b(b-1)/2}=\mathrm i^{b\bmod2}$ is right.
  A tile number that is not a power of two causes no problem, because the argument is
  stopped and not iterated a fixed number of times.
* *Return to the physical side.* (4) is used once, on the single initial list. It is
  an additive error below one on the weighted reading. After division by the weights
  it gives the same $(8k/r)^k$ as the main term. This is why (5) needs no delay in $k$.
* *Summation.* The subsets of size $k$ weigh at most $1/k!$, and $k^k/k!\le e^k$. At
  $\eta\le r/(16e)$ the terms are at most $2^{-k}$.
* *Microscopic return.* [Density (1)](overlap_mixed_density_dec25.md) and
  [matching (3), (7), (9)–(12)](overlap_division_matching_dec25.md) estimate
  the summed norm with exponent $1/20$. The delay absorbs one constant into the
  exponent $1/40$, once for all degrees.

## 4. Points 2 and 3

**Raw.** (2) has the powers $a^{9/10}$ and $a^{9/5}$ from the local columns and
$a^{3/2}$ from the paths, all at least as good as $a^{4/5}$. Each term of (5) uses an
output slot, so there are at most $12V_t$ powers. One selected equation row pays, and
no list is counted. The ratio in (6) tends to zero for a fixed period.

**Measured.** The shared births have covariance $a(\min(h,h')-1)/2$, and the joint
correction is taken once. (3) needs $e^{C'V_t}K_t'\le y^{1/1000}$ and
$y^{1/1000-1/60}\le y^{-1/100}$. Both hold after a delay. The passage estimate in its
[conditional form](overlap_division_conditional_dec25.md) conditions a gauge law only.
A constant spin sign on a crossing bond does not enter that law. The sides
$32\cdot3^{j}$ stay even at every permitted depth, so the
[original block map](uv20_exact_blocking.md) applies.

**Graphs.** The long products pay $y^{-b'/32}$, so the rounded vertices and
short intervals cost only finite powers of $y$. The gauge average is applied to the
coefficients of the difference. Its leading multiplier is bounded without a volume
factor. Both width budgets are used at their stated exponents.

**Continuation.** (1) is the pullback of the
[earlier continuation](overlap_division_continuation_dec25.md) with
$\exp(\eta'C^{-1}\eta'/6)$. Each depth is tested as one list, so norm constants do not
iterate. The factor $\exp(\cdot\,V_0)$ of the earlier estimate (4) sits only in
$\|F_N\|$, and radius (1) replaces it. The diagonal over periods then gives one
sequence. The onsets depend on the period and on the test class.

**Ward.** I computed the four leading traces again:
$$
 (c_2,\tau_1,s_2',\tau_2')=\frac{(-72y_4,\ 144,\ 144y_4,\ -72y_4)}{\pi^4|y|^8}.
$$
They agree with (7)–(8) of the local Ward note, which gives $\tau_2'$ only as a
bound $O(|y|^{-7})$. The numerator $2m\delta+b_1\tau_2-b_2\tau_1$ is the one there.
Both notes have $\delta(0)=-c_2\tau_1$ and the same root $m=0$. Neither claims a lower
bound for $\delta(0)$ that is uniform in the cutoff.

## 5. Point 4, the covariance argument

**I cannot see the November manuscript.** I judged only the written argument, on its
own description of the manuscript: centered blocks, an invariant $w$, and an invariant
law on p. 38. Given that description, the four bullets hold.

* The action permutes eligible labels, so equal values cause no loss.
* For a reversed bond, $w(x+Le_i-L(y+e_i))=w(x-Ly)$ is an identity. The trace
  identities pair $Q$ with $Q^{-1}$ under the same site frames.
* Parent vectors and heights are transported in both directions, so the forest map is
  a bijection.
* The two identities for the cutoff logarithm are right, on the outer branch too.
* The parity of $\sum_\mu w'_\mu$ is invariant under signed permutations. This uses
  that all four signs are equal.

The missing law is finding 1.

## 6. Point 5, the two scope decisions

The clauses 1–4 of C14.2 and 1–3 of C18 are met by the same mechanisms in both
decisions. Both ask for a versioned map revision and award nothing on map 1.11.0.
These are the differences.

| Item | Codex scope | My scope |
|---|---|---|
| Proof of the radius | Finite heat positivity, one tile budget, a rate | Limits first, then compactness. No rate |
| Signed permutations | Counted as checked by transfer §1 | A named hypothesis. After finding 1 only the law of $U_*$ is left |
| November integration inputs of C16, C17 | Named as dependencies not proved again | The same, as "their November inputs" |
| Lists | Also raw and centered auxiliary readings, rays, sixteen local columns, joint histories | The list of C17 for the measured hierarchy |
| Hypotheses in words | Refers to its target note | States $m=0$, $n_0\ge n_*$, $x_*$ in a set of full measure and equal sides $3^i$ |
| Limits stated by both | Four antiperiodic directions only. Compact observations at fixed auxiliary resolutions. Trivial external center background | Thermal spin excluded. No constants uniform in the cube or the level. No center flux |
| Excluded only there | No unrestricted fixed-spacing volume limit. No bound on the whole growing auxiliary array. No separately resolved renormalized index projection. No complete D03, D04, D07, D10 composite hierarchy | |
| Excluded only here | | Bounds below the onset. Cutoff-dependent gauge multipliers. Lower bounds for $\delta(0)$, $\mathfrak m'(0)$, $\tau_1(0)$. Uniqueness of the root or of the limit, clustering, gap. Positivity at finite cutoff |
| Composites | Only that last exclusion | A separate reading why C14.2 does not ask for them |
| B09 | Not decided | Decided |

No exclusion of one contradicts a claim of the other. A record should carry the union
of both lists of exclusions, and both lists of hypotheses.

## 7. What was not checked

* The November manuscript. The modified November local integration estimates.
* The upstream estimates were opened where a step rests on them. Most of their
  proofs were read for the place where the spin sign or the label count enters. They
  were not all proved again. The division notes on moving, bonds and inverse were read
  in part. Those on linear, tests, local, gauge and spectators were only searched for
  spin and seam statements.
* The notes on corner frames, resolvent and retained pressure were not opened. So
  transfer §2 was checked only for its algebra and its use. Transfer §3, on E01 and
  E04, is outside this task.
* Both programs of the packet passed here with warnings as errors, and their counts
  equal those in the reviews note. They test finite algebra only.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao, 25 December 2026 UTC.
