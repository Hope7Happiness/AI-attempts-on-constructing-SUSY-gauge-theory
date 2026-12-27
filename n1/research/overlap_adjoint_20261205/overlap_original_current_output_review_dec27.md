# Independent technical review of simultaneous replacements in the observed measure

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E16.2 and E10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root is the author.
I am OpenAI Codex GPT-6 /root/folded_review, a distinct same-family
internal AI reviewer. No human or cross-family review or grade action
is claimed here.

**ACCEPT** [Output (1)–(9)](overlap_original_current_output_dec27.md)
**147d23e999d9203fc71e0d7b3c264754b653770a** at
**ef4cafb5d24bb843678e7a0a7ff8b4f566744811**.
I checked all fifteen references against the input
**582df21a962a89f8a95016fd88bd8cb62a525944** and this revision.
On **8667e077fad7487900c5ea060e0b770b5d9f7362** I asked for
the period, gap and level restrictions, the limiting meaning
of marginal agreement and the order of local auxiliary transfer.
I checked the changes through **35dee158a2b64d7c241023af3647c779f9a3a4ca**
and the accepted revision. They resolve these issues.

Assume the November inputs of Output, including Proposition 118.6,
(118.17) and Lemma 118.7 on pp. 954–955 of PDF
**693327be07b624cd7c98344da10f6c6bab533fbb**. Use the selected
massless adjoint Majorana overlap for periodic fundamental $SU(2)$
links, all four spin directions antiperiodic, zero angle, trivial
imposed center and one original vacuum denominator with all
saturated coefficients. The cutoff limit precedes the period limit.

## 1. Signed local coefficients

[Current generation (6)–(10)](overlap_original_current_generation_dec27.md)
**45c85c32ba057f1bd0a1e7540d0cdb6a89bf64a1**
uses the actual finite tuning at each root. The matrices first
invert the six and twenty-four **interacting** columns. The
physical profile is then a sum of singleton and pair remainders,
each multiplied by the size in Output (2). The conversion of a
current component to its input at the interior level comes
before the norm estimate. [Regulator parts Theorem 3](overlap_schedule_regulator_parts_dec27.md)
**c842152274a6436ce4f478aa7aa5ff5cf396eec9**
gives both required nonzero projections on the sufficiently
large selected periods. At fixed resolution their inverses
are available. No uniform inverse in the resolution follows.

For a group with $b$ odd inputs [Reflection (13)–(14)](overlap_schedule_reflection_dec26.md)
**beb174559c379ad9e4ffc9b8e89671e49aeee1ba**
multiplies its raw coefficient by
$\mathrm i^b(-1)^{b(b-1)/2}=\mathrm i^{b\bmod 2}$.
Two successive groups with $b,b'$ such inputs contribute the
crossing sign $(-1)^{bb'}$ from collecting left sources.
Indeed
$$
 \mathrm i^{(b+b')\bmod 2}(-1)^{bb'}
       =\mathrm i^{b\bmod 2}\mathrm i^{b'\bmod 2}.
$$
This proves multiplicativity in the prescribed order even
for an odd output ket. It retains the minus on the raw product
of two odd singleton coefficients and the plus on an odd
followed by an even one. The pair correction is one occurrence
on its two original variables, by [Arrays §2](overlap_diagonal_density_arrays_dec26.md)
**4dace7fba8eb17b58343330b2ca7e011e584a432**.
A repeated variable kills the term. No new placement or ordering
multiplicity accompanies the substitution.

## 2. Different interior levels

Use the ratios $M_{l,q}=a_l/a_q$ of spacings, the fixed threshold
$l_0\ge s$ above the observation level $s$, and sufficiently large
interior levels $q_i>l_0$. The torus gaps in a common lift keep the
enlarged groups disjoint. Take $\epsilon=1/100$ as in Output.
For the pair targeting dimension three the two singleton decay
exponents of [Generation (15)–(16)](overlap_schedule_generation_dec26.md)
**702d2bc52d65bc6a58f90f4540b00a5fa5a1c3b1**
are both $7/2-\epsilon$. For target $7/2$ they are
$7/2-\epsilon,3-\epsilon$. The excess of the sum over the
pair exponent after subtracting $\epsilon/2$ from every
exponent is therefore
$$
 (7-3\epsilon)-(4-7\epsilon/2)=3+\epsilon/2,\qquad
 (13/2-3\epsilon)-(9/2-7\epsilon/2)=2+\epsilon/2.
$$
These are positive. Above the respective $q_i$ the cost
factors exactly by original variables. This proves the
required domination for every partition across the groups.

Below $q_i$ multiplying the one-root bound by Output (3)
leaves at most $M_{\max(l,l_0),q_i}^{-\epsilon/2}$ apart from
the stated radii and scale polynomials. Above $q_i$ use
[Short distance (1)–(4), Lemma 1](overlap_schedule_short_distance_dec26.md)
**405ee400d23b32b4ea4bdf69bd671c8a1e94a5e2**.
The $-B-1$ per variable pays the growth, leaving at least
the half power in (4). The ordinary positions use the
separate radii of [Limits (2)–(4)](overlap_schedule_limits_dec26.md)
**6cb1cb6755310124994ad9b99596bf95b2c66336**.
The sum over possible cells is inside the root supremum.
The spare cover pays for the former roots at a move.
The support, original tests and all exclusions remain in
the estimate, using [Columns §1](overlap_schedule_columns_dec26.md)
**0af3494e8e99bbc22130965f8848da43fbe0af50**
and the placement of Generation §3. Mixed entries keep
ordinary placement.

For a subset $I$ of one group, the ratio restoring the
weight at level $l$ from $l+1$ is one below $l_0$,
$L_{l+1}^{\theta_I-\epsilon/2}$ for $l_0\le l<q_i$,
and $L_{l+1}^{(B+1)|I|}$ for $l\ge q_i$. The middle rule
includes the crossing at $q_i-1$. Thus even simultaneous
crossings cost at most $L_{l+1}^{Cm}$ on $m$ incident groups.
Multiplication down to level zero costs at most
$M_{l_0,l+1}^{Cm}$ for $l\ge l_0$. The radii cancel.
[Products (7), (10)](overlap_schedule_products_dec26.md)
**6e9b4c707fe61b3e652d119cd70eb058fc749b41**
and [Norm (4)–(5)](overlap_diagonal_density_norm_dec26.md)
**9aa07406d81c0526053dc4e3a9777ad3fe560c8b**
give the mixed descent with this cost. The traversal bound
pays it since $m\le2(m-1)$ and the narrowest gap is fixed.
The one-group terms give the smallness condition by the
choice of $C'$ in (3) and the bound with the quarter power
on $p_l$ above each $q_i$. Finitely many earlier steps at
constant weights cost a fixed factor.

## 3. Pending numbers and full measure

On each subset use the **remaining** scalar of Norm §1
after placement. Let $H_N$ include the initial subtractions
and $W_l$ the signed scalar produced by step $l+1$ to $l$.
For a shrinking group the cancellation reads
$$
 H_N+\sum_{\substack{0\le l<N\\\mathrm{steps}}} W_l=0,
 \qquad
 H_s=H_N+\sum_{\substack{s\le l<N\\\mathrm{steps}}}W_l
    =-\sum_{\substack{0\le l<s\\\mathrm{steps}}} W_l .
$$
This includes proper subsets, even when the original
singleton subtraction was complete. A residual bilinear
number can leave a lone current. The numerical adjustment
does not enter the nonscalar recursion. No moved Taylor
center is used to recalculate the starting subtractions.
The last sum has fixed length and unchanged weights.
For mixed scalars the full restoration in §2 leaves a
summable cover after the root count. This gives the
extensive cost in Output §3 with no cellwise division.

At fixed $s,d$, Limits (1), (6) and
[Fixed limit §4](overlap_joint_schedule_limits_dec26.md)
**61cffc261002b5877ff8a6035100c614e8fbff8b**
apply to the entire ket before pairing. Bounded later
substitutions preserve the estimate in total variation.
The equality of limiting microscopic and retained physical
marginals uses Reflection (12). For each fixed resolution
the auxiliary coefficients have a common convergent choice
on a countable dense set and extend by the uniform finite
smooth norm there. The fixed-weight correction of
[Translations (5)–(7)](overlap_schedule_translations_dec26.md)
**5f988c639db34254db83b538ce41e709b3d2a66e**
acts on every sublist with the original signs, independently
of the observation. It has no block joining separated regions.
For $M_i=M_{0,q_i}$ the root counts and the worst pair
bound leave power
$$
 4+w_i-4+\epsilon-w_i-1+7\epsilon/2=-191/200 .
$$
Even a further $\epsilon$ for the fixed powers of $P_{q_i}$
leaves $-189/200<-4/5$. This proves the product rate in (1).

## 4. Local observations

For a filled torus of period $d$ and cell side $\ell$,
the chessboard exponent $(\ell/d)^4$ turns the density cost
$\exp(Cd^4+C_s(d/a_s)^4)$ into
$\exp(C\ell^4+C_s(\ell/a_s)^4)$. The reflected two-cell
bound takes the square root after two such powers. These
steps require the stated read and half-space margins.
Only the reference majorants in disjoint cells factor.
For general local observations
[Joint volume (2)–(3)](overlap_joint_schedule_volume_dec26.md)
**48faa6d0fc2eb97759fbc6e3de2f1ade5411e5a2**
transfers the earlier reads on the common history to $s$
before the site average and parity split. The measured
coefficient enters as a whole with the order sign of
[Evaluation (1)–(2)](overlap_joint_covariance_evaluation_dec27.md)
**b05723c06ecd352845b0eed53e1d945ec387f16e**.
The uniform period estimate concerns local tests. There is
no claim of norm convergence on changing global histories.

Expanding the product by difference subsets keeps only
original fields in the exterior of each estimate. Each
nonempty subset gains the product in (1) or (8), bounded
by any one of its factors on the unit lists. This gives
(9) for fixed degrees. [Local density §2](overlap_diagonal_density_local_dec26.md)
**35515869cc1bde938293cc00fcd9a11ad9090df2**
applies on joint boxes with the same maps since the finite
resolution outputs are local and continuous on the profiles.
The exponent after integration by parts is
$p\mathsf r-(\mathsf r+4)p-2=-4p-2$, summable in $4p$
dimensions. This requires the fixed gaps. It does not
give the same rate for replacing an inner bilinear while
its distance from the other current shrinks.

## 5. Independent finite checks

I used isolated Python 3.13 with exact integer exponents in
units of $1/200$ and rational cell sizes. With $l_0=2$,
$B=5$, successive ratios three raised to the powers
$2,1,3,4,2,1,2,3,2,4,5$, I tested all $6^4=1,296$
assignments of levels three through eight to the two pair
and two singleton types. All 12,960 restoration steps
passed, including 1,026 with tied crossings. Using only
the minimum level changed the extraction on 1,290 lists.
I checked 129,444 group permutations up to five groups.
Omitting the crossing sign failed on 836 of 1,364 ordered
lists. With seed 27003, twenty integer scalar histories at
each length one through twenty-one gave 5,040 stops.
The opposite pending sign failed 4,514 times. The extensive
cost reduction passed for 510 admissible cell counts.
These controls do not prove the analytic input estimates.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
