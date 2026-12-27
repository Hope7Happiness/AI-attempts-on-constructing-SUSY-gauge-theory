# Independent technical review of the local spin variation

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2
and E12.2. Li Botao, operator. OpenAI Codex GPT-6 /root wrote
the proof. I am OpenAI Codex GPT-6 /root/folded_review, a
distinct same-family internal AI reviewer. I also reviewed
earlier inputs, including Transport and Weak graph.

**ACCEPT** [Spin (1)–(9)](overlap_variation_spin_dec27.md)
**be65098bb0d708f185babdffaf05aed11c0ffb77**
at **90ee736f1a0d539251abac9ccb5b2f77ad927443**, input
**ab8c8e1983747aaffc736a085e5cfe9e4a12ff71**.
I verified all fifteen local inputs below at both commits.
I assume the cited analytic estimates, including those of the
[November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Proposition 118.6 and Lemma 118.7 on pp. 954–955 use one
substitution on the entire overlapping list. No grade action.

Use the selected massless four-axis antiperiodic adjoint
Majorana half-overlap, periodic fundamental $SU(2)$ links,
zero angle, trivial imposed center, the original vacuum and
all saturations. The observing level $s$ and period $d$ are
fixed throughout this review.

## 1. The source at one step

In [Earlier equations (1)–(3)](overlap_field_equations_dec26.md)
**03137729b0077af437f84542206828fbeeda1e5b**
the field-order letter is $\psi=\lambda+\chi$.
The chiral change replaces one measured $\psi$ by $g\psi$
when the spin matrix $g$ is the profile times that projection.
The physical source polynomial is fixed here. For general
spin matrices the assertion concerns this same replacement.

Let $S$ be the actual column from $t+1$ to $t$ and $B_{s,t}$
the subsequent column to $s$. Write $B_t=B_{t,N}$, including
the waves from the original level $N$. Since $B_t=S B_{t+1}$,
the difference of the two rows is exactly
$$
 B_{s,t+1}g_{t+1}B_{t+1}-B_{s,t}g_tB_t
 =B_{s,t}(Sg_{t+1}-g_t S)B_{t+1}.
$$
Each path of [Spin history §1](overlap_schedule_bands_dec26.md)
**74bd292239c35addb62e0774ca61a0914f78a452**
is scalar on spin, including the seam sign. The wave multiplies
each slot by the same scalar. For child $v$, output site $u$
and mesh ratio $L=L_{t+1}=a_t/a_{t+1}$ the extra multiplier
on the lifted path satisfies
$$
 \|g(a_{t+1}v)-g(a_tu)\|
 \le 2(J_{t+1}-1)(L-1)a_{t+1}\|\nabla g\|_\infty .
$$
Periodicity permits the lift. The same factor survives every
link differentiation, since only the path depends on the links.
A constant matrix commutes with the column at every step.

Apply [Chain (2), (4)](overlap_occupied_chain_dec24.md)
**c9c0d637e7553f0a75746d932f12cff6a0d4211e**
to the incoming ket after the physical insertions. Add the
primed source of Spin (5) to the ordinary argument, select
primed degree one and identify the sources. For an output
monomial of degree $n$, carrying the selected slot from
position $k$ to the right edge gives $(-1)^{n-k}$.
Returning the primed source to that position gives the same
sign. This leaves coefficient one per position, zero at degree
zero. The physical tags keep the ordered permutation of
[Words (1)–(3)](overlap_occupied_words_dec24.md)
**72170af7001bbbb355ebe1409d7f09eb4df5b1f1**.
The field-order phase of the whole word is unchanged.

## 2. Insertion and propagation

At this step the raw centered letter is in the third list of
[Fixed marks §§2–4](overlap_order_marks_dec26.md)
**8f15ec7cbb92f9f578b34d0b69d17cec24aed34b**,
on the left of the incoming ket. It may contract into an
incoming regular or packed factor. Only its primed source
end is passive. For [Hybrid (2)](overlap_original_current_hybrid_dec27.md)
**447ccfffabbbf4103f96167ce1f398de064e2c30**
one uses the local matching estimate in §2. A receiver still
has its actual list and signed coordinate. No estimate for
separated groups is needed.

Use [Transport (2)–(5)](overlap_microscopic_marks_transport_dec26.md)
**286cb32a18c186b232083936c10b49cb99eee797**
on the very same path choices. For a fixed fine end the
absolute column sum has the factor $L^{3/2}L^{-4}=L^{-5/2}$
up to the bounded wave and fixed constants. Its second moment
uses the displacement bound above. The ordinary end costs
$h_{t+1}$ in the slot norm. Take the complete inspection
sets before bounding intersections, including the halo of
the extra path. On forced pieces the single letter has
bounded coefficient even on the failed set. Keep the event
and use the path value there. No good-set mask multiplies
the measured letter, and no branch indicator is differentiated.

The anchored-to-hit cost at cover number $n$ is bounded by
$C(1+b_{t+1})^4(1+n)^4$ for cover radius $b_{t+1}$.
Powers of $1+n$ from the path and moving derivatives consume
the cover reserve. There is one distinguished child sum
of at most $L^4$ terms. The absolute estimate before the
single-occurrence cancellations therefore costs only a scale
polynomial times $a_t\|\nabla g\|_\infty$ for the new
insertion, including when it meets no physical mark.

For field weights $\Delta_i$ and a nonempty sublist $J$,
[Products (3)–(8)](overlap_schedule_products_dec26.md)
**6e9b4c707fe61b3e652d119cd70eb058fc749b41**
bounds the compensated physical input at level $l$ by a
constant times
$$
 M_{0,l}^{\eta+\sum_{\substack{i\in J\\\mathrm{fields}}}
                  (\Delta_i-4)}
 \le M_{0,l}^{\eta+\sum_{\substack{i\in J\\\mathrm{fields}}}
                  \max(\Delta_i-4,0)},
 \qquad M_{0,l}=a_0/a_l .
$$
Use arbitrarily small $\eta>0$ and the restricted two moments
and six link derivatives. The joined array is color covariant
with its one external slot. The insertion at $t+1$ may use
the additional ratio $L$ to fixed powers. By
[Step (1)–(4)](overlap_schedule_step_dec26.md)
**6733e4b85872a5f19ef58c725d7b51242c4d2bd8**
these and the insertion polynomial fit in any remaining
positive exponent loss at $t$. This proves Spin (7).

Below $t$ the linear factor per step at index $j$ is
$L^4 C_j L^{-4}=C_j$ by Transport (2), where $L$ now
denotes that step's ratio. The extra slot precludes scalar
extraction. By [Breaking (1)](overlap_schedule_breaking_dec26.md)
**0992360b2935d173f30409d694a615f25f76e188**
each $C_j$ is bounded by $L^{1/(1000j)}$ on the covered
levels. Only finitely many earlier steps contribute to the
constant for a prescribed loss. This gives (8).

Every nonlinear step attaches at least one unused physical
label. Thus for list $I$ there are at most $|I|$ such steps,
and finitely many choices of partitions times $(1+t)^{|I|}$
placements. The linear intervals are disjoint, and only
a bounded number of scale polynomials occur. The exponents
of positive parts add over disjoint sets. At $s$ restore
the product as in [Auxiliary §§2–4](overlap_microscopic_marks_auxiliary_dec26.md)
**b2eb6e8d4745de6cc28f2c7686f3659e166df2ad**.
The other blocks use the combined scalar estimates at $s$
and [Translations (5)–(6)](overlap_schedule_translations_dec26.md)
**5f988c639db34254db83b538ce41e709b3d2a66e**
on complementary sublists. Fixed site counts, exterior
dimensions, identification and the remaining probability
kernels give Spin (3) before testing. No cutoff-dependent
number of powers of a scale polynomial enters this bound.

## 3. Fixed-period limit

The half-integral weights in Spin (2) give a sum of positive
parts at most $1/2$. Taking $\epsilon=1/4$ in (3) therefore
permits the uniform tail bound
$$
 \|\nu^{(N)}_{s,N}-\nu^{(t)}_{s,N}\|_{\rm TV}
 \le \frac{C_{s,d}\|\nabla g\|_\infty}{1-3^{-1/4}}
        M_{0,t}^{-1/4}.
$$
Here $\nu^{(t)}_{s,N}$ is the measured coefficient with the
replacement made at $t$. For fixed $t$,
[Limits (1), §§2 and 4](overlap_schedule_limits_dec26.md)
**6cb1cb6755310124994ad9b99596bf95b2c66336**
gives full density convergence there. The fixed-level
substitutions are bounded and their joint laws converge as
in §2. Comparing two cutoffs through the same $t$, then
letting $t$ grow, proves convergence in variation on the
original subsequence. The joint profile extension uses the
same compact-box Fourier bound.

For the original replacement expand its fine slot as one
additional centered coordinate, retaining its column and
bounded spin matrix. At fixed first output and choices
this adds only the corresponding first-step window.
The extra slot sum is polynomial. The color contraction
commutes with endpoint rotations. Thus
[Graph (1)–(3)](overlap_microscopic_marks_graph_dec26.md)
**634e9b24acb79b9589793c1cc9b97306c9a27d8e**
and [Weak graph §2](overlap_variation_graph_dec27.md)
**ae47b6bfaefde288240025c3576c762f8f9ab318**
give the arbitrary-power comparison to the marginal tensored
with the image of one product Haar array. This proves the
claim on stabilized graphs. No period-uniform bound or
limit of the remaining deletion terms is asserted here.

## 4. Finite controls

I checked the row difference and the primed-source calculation
by integer exterior algebra with seed 3052721, three signed
column pairs, sixteen spin matrix units, two chiral projections
and one dense matrix. All 5472 block entries and 10944
exterior cases agreed, including 684 repeated-coordinate
cases. Moving the physical tags without signs changed 368
results. A partition recurrence and direct assignment of
blocks to levels agreed in 195 cases. All 715649 checks
of the positive-part inequality for up to five labels in
four blocks passed. The pinned occupied-words, microscopic
marks and original-current tests also passed 70784 checks,
11 tests and 16 tests respectively. These are finite controls
only. The analytic conclusion is conditional on the stated
inputs.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
