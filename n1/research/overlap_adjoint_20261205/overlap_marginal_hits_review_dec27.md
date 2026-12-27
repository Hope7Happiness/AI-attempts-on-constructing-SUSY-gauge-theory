# Independent review of the centered deletion through weight four

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2
and E12.2. Li Botao, operator. OpenAI Codex GPT-6 /root wrote
the proof. I am OpenAI Codex GPT-6 /root/folded_review, a
distinct same-family internal AI reviewer. I also reviewed
[the preceding variation scope](overlap_variation_scope_dec27.md)
**976e86c8785deb18fe1bbd484ceba4eea87d76e0**
and several of its inputs, including Spin and Zero.

**ACCEPT** [Hits (1)–(8)](overlap_marginal_hits_dec27.md)
**040b0ea1ceb9c61557941c00b36f3505e49a0d6d**
at **732c861b8974a7bcf8cac56e4530b9c7dc7f4b6d**, tree
**a706064ee36e31acc90b3958a1dcb3af12266c1e**, input
**cd0909ba6a615a55e88cf5d3aff8f90af1593874**.
I checked all 23 local proof inputs at both commits. I assume
the cited estimates from §§7–16 and 118–120 of the
[November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Proposition 118.6, (118.17) and Lemma 118.7, pp. 954–955, use
one substitution of the ordered insertion with all shared draws.
Keep the selected massless adjoint Majorana half-overlap, four
antiperiodic spin axes, periodic fundamental $SU(2)$ links,
angle zero, trivial imposed center, original vacuum division
and all saturations. The estimate is at fixed observing level
$s$ and selected period $d$.

## 1. What carries the physical labels

For the ordered list $I$ write $I_4$ for the labels of weight
four. Every $J\subseteq I_4$ is even label by label.
For the overlap column $D$ keep one passive slot from the
changed measured row $B_sDg_N$, with the spin matrix $g_N$
at the ordinary end and the actual column product $B_s$.
The first sign in Hits (8) follows by subtracting this
response from the one for $B_sg_N$.

At level $l$ a passive occurrence carrying $J$ is odd in
the ordinary slots. No numerical scalar can receive its
passive degree. At identity the common color form is the
adjoint pairing, and the two spin signs cancel on a translated
circuit. The constant reading of [Zero (1)–(5)](overlap_variation_zero_dec27.md)
**c9fda7d43d537854df5cdb593d15ebebfc653c5a**
therefore applies also for nonempty $J$. In particular the
ordinary end is tested with its band projection, with the
chiral restriction after the convolution identity (5) at a
raw end. The site term $X_l[m]$ reads the spin matrix $m$.
The split $G_l^J=A_l^J-X_l[\eta_l^J]$ has zero reading on
the **sum** of the old and raw lists. Keep the two costs
separate. Moving the negative term onto the projected list
would change its later hits.

In [Products (2)–(7)](overlap_schedule_products_dec26.md)
**6e9b4c707fe61b3e652d119cd70eb058fc749b41**
the physical arrays on any added part depend only on its own
labels, including their lower readings and derivative coordinates.
At each hit use the actual incident parent shares of
[Fixed marks §3](overlap_order_marks_dec26.md)
**8f15ec7cbb92f9f578b34d0b69d17cec24aed34b**.
They sum to one. For a fixed outgoing root and a chosen
incident anchor there are at most $L_l^4$ children at ratio
$L_l=a_{l-1}/a_l$. Each other vertex uses a hit bound.
The passive input need not be the chosen anchor. A parent
translation moves all its preimages with the same offsets,
the test polynomials, supports and assignments. Thus after
summing placements the readings $\eta_l^J$ are common to the
roots, independently of absent labels and of the terminal test.
No equality between different offsets is used.

## 2. Decay before and after the first error

Use $M_{l,N}=a_l/a_N$ for the ratios of spacings to cutoff
$N$. The divided cost in Zero leaves $h_l^{k-1}$ for $k$
ordinary ends at slot weight $h_l$. One linear step on the
zero reading costs $C_{J_l} L_l^4 L_l^{-5}=C_{J_l}/L_l$
at step index $J_l$. For a hit, [Hybrid (2)](overlap_original_current_hybrid_dec27.md)
**447ccfffabbbf4103f96167ce1f398de064e2c30**
and [Transport (2)–(4)](overlap_microscopic_marks_transport_dec26.md)
**286cb32a18c186b232083936c10b49cb99eee797**
retain the actual receiver, including an old packed entry.
The passive slot has no such receiver. The weight change
$h_l/h_{l-1}\le2$ and the one-step costs of both lists,
including the failed part of a raw letter, are covered by
[Step (1)–(4)](overlap_schedule_step_dec26.md)
**6733e4b85872a5f19ef58c725d7b51242c4d2bd8**
and Zero §2. The original grouped column has the short-reading
error $C e^{-c b_N}$ at cover radius $b_N$ by Zero §4.

A hit consumes a nonempty disjoint set, so there are at most
$|J|$ hits. The product of inverse ratios on the remaining
steps is $M_{l,N}^{-1}$ times the product of the missing $L_r$
at the hits. The linear constants cost at most
$C_J M_{l,N}^{1/4}$ by [Breaking (1)](overlap_schedule_breaking_dec26.md)
**0992360b2935d173f30409d694a615f25f76e188**.
Each added part has weight four in Products (2). Use (6)
there with arbitrarily small individual losses. The missing
ratios, hit polynomials and $(1+N)^{|J|}$ placements fit in
the remaining loss, giving Hits (3) for every $\epsilon>0$.
For the empty set use [Deletion (3)–(5)](overlap_variation_deletion_dec27.md)
**9d55ce21d0122ce06d91e4024b8cc3c24b1a2f38**
without the loss.

For the physical profiles $f_i$ on $J$ put
$f_J=\prod_{i\in J}f_i$. Freeze the tests at the **outgoing**
root $z$ only on terms adding weight-four labels exclusively
or on the linear term. For an incoming physical part the
descendant hull in [Columns §§1, 3](overlap_schedule_columns_dec26.md)
**0af3494e8e99bbc22130965f8848da43fbe0af50**
has diameter at most $C(1+n)b_l a_l$ at total cover $n$.
Join its incident supports and the passive path, including
inspections. Along a tree of the joined cover each ball costs
at most a fixed scale polynomial times $a_{l-1}$ in diameter.
The anchor belongs to this cover and the last move is within
its parent cell. A failed short lift costs the same bound
with the full torus by the long-cover criterion. The tests
here are periodic. This proves the distance estimate (4)
also when the anchor came from another part.

The zeroth order difference from the diagonal value uses
(4) times a first derivative bound. At positive derivative
order $k$ the frozen constant drops out. The norm supplies
$(b_l^2a_l)^k$, including for a test derivative in a starting
counterterm. A derivative in the field remains in the
constant-profile array. The profile supremum is inside
each coefficient sum. Thus the cost is at most
$C_I(1+n)p_{l-1} M_{0,l}^{-1}$ for a scale polynomial
$p_{l-1}$ including $L_l$. Use one difference at a time
and pay $1+n$ by the spare cover of Products (7).
The already consumed part uses just the first derivative
of $f_U g$ for its label set $U$.

If any new label is below four, its incoming part has
weight at most $7/2$. This gives $M_{0,l}^{-1/2}$ before
losses. Keep its actual profiles. On either error restore
the ordinary weight once. Transport (2) gives the first
bound for **both** ordinary parities, including a change of
parity after a low hit. The remaining hits still add disjoint
sets, now of weight at most four, and the intervening linear
intervals are disjoint. [Spin (7)–(8)](overlap_variation_spin_dec27.md)
**be65098bb0d708f185babdffaf05aed11c0ffb77**
then gives Hits (5) down to $s$. In particular
$$
 \sum_{\substack{s<l\le N\\\mathrm{input\ levels}}}
    M_{l,N}^{-3/4} M_{0,l}^{-1/2}
 = M_{0,N}^{-1/2}
    \sum_{\substack{s<l\le N\\\mathrm{input\ levels}}} M_{l,N}^{-1/4}
 \le \frac{M_{0,N}^{-1/2}}{1-3^{-1/4}} .
$$

## 3. Restoration and the common endpoint

At fixed passive degree one, continuation is linear in the
designated occurrence. Insert the positive raw term on the
left of the full incoming ket and its negative on the same
raw list inside the remainder. In the square-zero source
algebra the tag of $J$ kills every term of that ket already
using a label of $J$. Restricting to its complement commutes
with products, packing, scalar compensation and the exponential
of [Translations (5)–(6)](overlap_schedule_translations_dec26.md)
**5f988c639db34254db83b538ce41e709b3d2a66e**.
This proves restoration on $I\setminus J$ also for nonempty
$J$. The negative raw term keeps each possible hit in the
remaining calculation. No bare scalar bound is needed.

Every tag in $J$ is even. The passive source and its ordinary
letter together are even. Before identifying the two source
copies keep the permutation of [Words (1)–(3)](overlap_occupied_words_dec24.md)
**72170af7001bbbb355ebe1409d7f09eb4df5b1f1**.
By [Chain (2), (4)](overlap_occupied_chain_dec24.md)
**c9c0d637e7553f0a75746d932f12cff6a0d4211e**
one changed row, summed over its places, now has the form
$B_{s,l}(f_J\eta_l^J(g))_l B_l$ with the actual columns.
For $l=s$ the first factor is the identity and the action
is on the full exterior coefficient at $s$. This gives (7)
including the endpoint.

For the change to level $N$, Spin (3) on $I\setminus J$
has no positive excess of field weight. With loss $1/4$
the scale sum after factoring out $C_{\epsilon,s,d,I}
M_{0,N}^\epsilon\|g\|_{C^1}$ is bounded by
$$
 \sum_{\substack{s\le l<N\\\mathrm{levels}}}
 M_{l,N}^{-3/4} M_{0,l}^{-3/4}
 =(N-s)M_{0,N}^{-3/4}
 \le \frac{M_{0,N}^{-1/2}}{1-3^{-1/4}} .
$$
Run the same numerical recursion through zero. For $s>0$
the additional coefficients have bound, apart from the
constant and $M_{0,N}^{\epsilon}$,
$$
 \sum_{\substack{0\le l<s\\\mathrm{levels}}} M_{l,N}^{-3/4}
 \le \frac{M_{0,s-1}^{3/4}}{1-3^{-3/4}} M_{0,N}^{-3/4}.
$$
They multiply the uniformly bounded level-$N$ action at $s$
by Spin (9). The sum is empty at $s=0$. With the terminal
residual of Hits §4 and $\epsilon=1/6$, these estimates give
the $M_{0,N}^{-1/3}$ error and the same maps (8) for every
fixed observation. For $J=\varnothing$ keep the microscopic
short reading and sum the remaining geometric tail starting
with $L_N^{-3/4}$. The empty coefficient in (8) includes both.

Use [Limits §4](overlap_schedule_limits_dec26.md)
**6cb1cb6755310124994ad9b99596bf95b2c66336** for joint
profiles with the extra derivative at the matrix position.
[Weak graph (2)](overlap_variation_graph_dec27.md)
**ae47b6bfaefde288240025c3576c762f8f9ab318**
and [Graph (1)](overlap_microscopic_marks_graph_dec26.md)
**634e9b24acb79b9589793c1cc9b97306c9a27d8e**
apply to the original terms on the two sides before comparison.
The common product Haar image preserves variation. Fixed
polynomial losses fit in the arbitrary powers there.

## 4. Finite checks and scope

With seed 3052714 I compared direct continuation with the
signed split in 168 integer recursions, one through four
labels, one through four steps and every observing level.
The model had two old coordinates and one raw coordinate
with independent transition columns on each added subset.
Dropping restored contributions on nonempty proper consumed
sets changed 89 results. Suppressing later hits of the negative
raw term on further weight-four labels changed 48. Omitting
the $l=s$ term changed 161. The extension below $s$ gave a
nonzero correction in 118 cases. I also checked 312 exact
scale sums and 1120 ordered exterior identifications, including
560 repeated-coordinate zeros. Dropping the identification
sign changed 322 results.

I ran the [microscopic](check_overlap_microscopic_marks_dec26.py)
**04f1a27ec11cecd99e46f902e0acb86c1ab9c626**,
[original current](check_overlap_original_current_dec27.py)
**081c39b81864cab572cdd00d4c8d673b21736fd4**
and [occupied word](check_overlap_occupied_words_dec24.py)
**8ba8f1d3e7b93960e147d2a84dfd42fb059f96a6**
checks with Python 3.13 and `-I -B -W error`. They passed
11 tests, 16 tests and 70784 checks modulo 1009 respectively.
These controls address finite identities.

The nonempty maps in (8) have the stated growth bound.
Their individual limits, a uniform estimate on growing
periods, and the separate gauge action do not follow.
Under [map 1.34.0](../../milestones/ledger.json)
**8fbec700aa52d0577beda717670de3bf9ebd3e2b**
I hold full E10.2, E08.2 and E12.2. No grade action.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
