# Independent technical review of weak link variations on the measured graph

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2
and E12.2. Li Botao, operator. OpenAI Codex GPT-6 /root authored
the proof. I am OpenAI Codex GPT-6 /root/folded_review, a
distinct same-family internal AI reviewer.

**ACCEPT** [Weak graph (1)–(5)](overlap_variation_graph_dec27.md)
**ae47b6bfaefde288240025c3576c762f8f9ab318**
at **318bf92c49f8a052de8ce47e6378897dcd939a33**, parent
**d08963f1599d50b15d5fcf92750f0fe0cd1454ec**. I verified all
ten local source pins at both commits. I use the
[separate collar review](overlap_variation_collar_review_dec27.md)
**dad6efb9ae99a3e5f518e3aaf9516ffeb39ff58d**
and the cited estimates of the
[November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**,
§§7–16 and 118–120, including the common substitutions of
Proposition 118.6 and Lemma 118.7 on pp. 954–955.
No grade action.

## 1. Domain of the weak derivative

Use the selected massless four-axis antiperiodic adjoint
Majorana half-overlap with periodic fundamental $SU(2)$
links, zero angle, trivial imposed center and all saturations.
Fix the physical period $d$, observation level $s$ and physical
list. Keep the original vacuum division. With spacing $a=a_N$
and coupling variable $y=x_N$, the graph $W$ has the full
ternary grid with $y^{-3}\le ah<3y^{-3}$ and the fixed
polygons of [Graph §1](overlap_microscopic_marks_graph_dec26.md)
**634e9b24acb79b9589793c1cc9b97306c9a27d8e**.
The history $A$ starts at $s$ and runs through zero. Every
output coordinate at $s$ is allowed. The exterior space has
$12(d/a_s)^4$ generating slots, fixed in this limit.

In [Ward §1](overlap_original_current_ward_dec27.md)
**5ebe06f7204ec638758fd011d6a364b08e2ecc68**
the Borel pullback $u_Y$ of a test $Y(W,A)$ includes the
output rows, contractions and conditional probability at
fixed original links. In the notation of (1), $p_e^i$ contains
the smooth physical factors and weight with the velocity at
link $e$ in color direction $i$. At fixed cutoff the collar
permits smooth extension by zero. Product Haar invariance
gives the weak pairing
$$
 \int p_e^i\,\mathcal X_e^i u_Y=-\int(\mathcal X_e^i p_e^i)u_Y
$$
for each term before summation. Differentiation is even.
Leave the odd velocity in its specified place. The right side
integrates the original conditional kernel after differentiation
of the supported physical density. Every coefficient is a finite
signed or complex measure by integration and image. No derivative
of a pointwise conditional probability, or of the earlier
total variation inequality, is needed.

[Equations (2)–(4), (16)](overlap_schedule_field_equations_dec26.md)
**674823e519b703f01a1f50f78ac91f3258a65b38**
and [Both deletions §2](overlap_composite_contacts_dec25.md)
**02e29204efe6f5ff3735143eb36d3046fb870056**
use the outgoing derivative plus the transported incoming one.
Retain their signs, factors and transport derivatives on returning
to those contacts. For [the force (2)–(4)](ward20_current_and_defect.md)
**b329e53892664337843c780a5750c964309e57af**
the generators $T_i=-\mathrm i\sigma_i/2$ with Pauli matrices
$\sigma_i$ have adjoint operator norm one. Expanding into
individual link derivatives therefore uses the unit-direction
bounds below. With the positive Berezin exponent the kinetic hit
in field order is $+\lambda^TC(\mathcal X_e^i D)\lambda/2$
before the outer weak minus, for charge matrix $C$ and
half-overlap $D$. The two added raw gluino letters $\lambda$
give the relative phase $\mathrm i^2=-1$ in the ordered
operator convention.

## 2. Uniform cost before projection

[Words (2)–(3)](overlap_occupied_words_dec24.md)
**72170af7001bbbb355ebe1409d7f09eb4df5b1f1**
gives the raw half form and the canceling form for the
centered $\lambda+\chi$ with auxiliary variable $\chi$.
Expanding their difference on the stacked rows retains each
mixed incidence once. In [Contacts (1)](overlap_joint_schedule_contacts_dec26.md)
**24bc7c181e95df09246f538a18e4f703027665f6**
a pair removes two letters, gives a column for a mixed deletion,
or gives a pulled-back charge pairing for two output rows.
The latter costs at most $12(d/a)^4$ summands. The same column
bound applies to extracting a letter derivative. This works at
every rank of the original occupied state.

At fixed first output and choices the columns of
[Variation (7)–(8)](overlap_joint_schedule_variation_dec26.md)
**12bdbf486f0432f8c14c37b4f4e2107536bf0b27**
read only their first windows in the original links. The
remaining history is retained. Graph (2) pays for all physical
site sums, including the scalar compensation on each sublist,
and the fixed finite degree pays for all additional pairings.
The trace term and finite stencils or their derivatives add
only polynomial costs. [Collar (2)–(4)](overlap_variation_collar_dec27.md)
**30afa9221d0039ece64f9da0b28b25cc7f932016**
supplies a local multiplier bounded by $C_da^{-17}$ per
first face derivative and a residual of arbitrarily high order
in variation. This residual estimate holds before either image.

For [Locality §§1–2](marked_locality.md)
**0b5c0f5b8866befacdf4454b1467a008cdf697c7** the full series
starting at order $k$ has operator norm at most
$512(1023/1024)^k$. Cauchy on the coordinate circle of radius
$1/6144$ gives exactly the multiplier $6144$ in (3).
The truncated polynomials use radius at most $1+2k$. Clip
outside the bound on admitted fields only after differentiation.
For each error telescope one full entry at a time. Variation
(1) with zero events bounds the integral of the norm of the
remaining ket divided by the original vacuum by
$C_{s,d,m}y^{m\varepsilon}$ for $m$ fixed microscopic slots,
since each distance factor is at most one. This avoids the
volume loss in the proof of the collar estimate.

For total polynomial loss $a^{-K}$ and target $P>0$, choosing
$k$ as in §2 of the proof gives
$$
 a^{-K}(1023/1024)^k\le a^{P+3},\qquad
 1+2k<\lfloor a^{-1/100}\rfloor
$$
eventually. Thus every term has only a fixed number of
excluded windows, also after an insertion of either equation
row or an algebraic deletion. No summation of absolute path
weights in the overlap kernel is involved.

## 3. Exact marginal and free endpoint

At each long product use [Passage (1), (5)–(7)](overlap_microscopic_marks_passage_dec26.md)
**a77fcfe5a7fd0940fa4e20453389234f87b0aa31**
with exponent above $P+K+3$. The varied link is excluded from
the selected bonds along with every window and occupied site.
A choice may depend on the term. Only the common product and
remaining arguments survive the projection. The full ket can
depend on all selected bonds. If the input differs in variation
by $\epsilon$ from its truncated sum, the replacement costs
at most the estimated error for that sum plus $2\epsilon$.
Both projection and multiplication by probability Haar are
contractions. Hence the next step uses the **exact** remaining
marginal.

At a fixed site rotation the derivative directions and the
velocity transform by the same orthogonal adjoint matrix.
Contraction gives the identity matrix on the two indices
also in the term differentiating the velocity, since the
rotation is fixed. The other physical slots contract to
singlets. The output columns and charge pairings are equivariant.
Use the sum with these contractions before applying symmetry.
By [Sewing (1), §3](overlap_joint_schedule_sewing_dec26.md)
**599d8226d8e7f5990d673531c3631825515b9c8b**
$h$ divides the spacing ratio $M_{s,N}$. A rotation away from
the grid vertices fixes $A$ and the output.

Remove the nonaxial and off-line long products of Graph §3.
An off-line endpoint is then free on its own descent, even if
visited internally by another path. Split the remaining grid
edges once at each actual interior vertex and share every
interval among all its occurrences. The fixed separated
vertices give at most one split per edge eventually and
$h>2\lceil a^{-1/20}\rceil$. After removing the long intervals
a short nonempty interval has its own free off-vertex end.
Haar rotation at that end removes it exactly, even for one
active bond traversed repeatedly. A private stretch on the
active bond was never needed. The count $C_d(1+y^{12})$
times the per-step cost $C_{d,s,P}a^{P+2}$ fits (2).
Use the same product Haar array $H$ and the same composition
map for all repetitions and inverses.

Testing (2) gives (5) against the actual marginal $\nu_{s,N}$
on $A$. For the empty output with no history dependence,
a constant test has zero derivative. This makes the marginal
in that contraction zero and proves (4). A graph-centered
test at each history also kills the product term. General
output marginals may be nonzero or divergent. The proof
does not isolate a derivative of the graph with a conditional
kernel held fixed. It covers neither an arbitrary shrinking
loop nor unrestricted growth of $s,d$, and establishes no
full E08.2, E10.2 or E12.2 conclusion.

## 4. Finite checks

I tested the weak pairing exactly on circle Laurent polynomials
with coordinate $z=e^{i\theta}$ and derivative $(1/i)d/d\theta$.
I used density $2+(z^2+z^{-2})/2$, velocity $2+z$, conditional
weights $1/2\pm(z+z^{-1})/8$, output columns $1,z,z^{-1}+2z^2$
and graph tests $z^j$ for $-4\le j\le4$. All 54 identities
held. Omitting the derivative on the conditional weight,
output column or velocity changed 48, 32 or 42 results,
respectively. With unit column and unit graph test the two
conditional contributions were $-3/16,+3/16$.

In the eight-element quaternion subgroup I used a short
factor $y$, long factors $x,z$ and a signed coefficient
$w+\epsilon(8\mathbf1_{\{yx=z\}}-1)$ with $(w,\epsilon)$
equal to $(3,2)$ or $(-3,-1)$. All 8192 checks of the endpoint
rotation $(x,y)\mapsto(gx,yg^{-1})$ passed. Averaging $x$
gave exactly $w$ in all 1024 input cases. Replacing the
reversed copy of $y$ by a fresh inverse broke the identity
product in 7168 of 8192 checks.

I reran the pinned microscopic marks, joint schedule,
composite contacts, schedule field equations and occupied
words checkers with Python 3.13, `-I -B -W error`. All passed,
respectively 11 tests, 13 tests, 32940 word choices,
2670 comparisons and 70784 checks modulo 1009. These are
finite controls. The arbitrary power estimate uses §§1–3.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
