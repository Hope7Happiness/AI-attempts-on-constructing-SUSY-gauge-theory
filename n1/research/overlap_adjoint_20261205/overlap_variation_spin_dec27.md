# Local changes of each spin component on the full auxiliary output

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **ab8c8e1983747aaffc736a085e5cfe9e4a12ff71**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7, pp. 954–955, for the
shared substitutions. Assume the estimates of §§7–16 and
118–120 used in the cited adjoint inputs. Use the selected
massless four-axis antiperiodic SU(2) adjoint Majorana
half-overlap, periodic fundamental links, angle zero,
trivial imposed center, original vacuum and all saturations.
Take the cutoff limit at fixed selected period first.

* [Earlier equations (1)–(5)](overlap_field_equations_dec26.md)
  **03137729b0077af437f84542206828fbeeda1e5b**.
* [Words (1)–(3)](overlap_occupied_words_dec24.md)
  **72170af7001bbbb355ebe1409d7f09eb4df5b1f1**.
* [Chain (2)–(4)](overlap_occupied_chain_dec24.md)
  **c9c0d637e7553f0a75746d932f12cff6a0d4211e**.
* [Spin history §1](overlap_schedule_bands_dec26.md)
  **74bd292239c35addb62e0774ca61a0914f78a452**.
* [Step (1)–(4)](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.
* [Fixed marks §§2–4](overlap_order_marks_dec26.md)
  **8f15ec7cbb92f9f578b34d0b69d17cec24aed34b**.
* [Hybrid (2) and §2](overlap_original_current_hybrid_dec27.md)
  **447ccfffabbbf4103f96167ce1f398de064e2c30**.
* [Transport (1)–(5)](overlap_microscopic_marks_transport_dec26.md)
  **286cb32a18c186b232083936c10b49cb99eee797**.
* [Auxiliary §§2–4](overlap_microscopic_marks_auxiliary_dec26.md)
  **b2eb6e8d4745de6cc28f2c7686f3659e166df2ad**.
* [Products (3)–(12)](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Translations (5)–(6)](overlap_schedule_translations_dec26.md)
  **5f988c639db34254db83b538ce41e709b3d2a66e**.
* [Limits (1), (8), §§2–4](overlap_schedule_limits_dec26.md)
  **6cb1cb6755310124994ad9b99596bf95b2c66336**.
* [Graph (1)–(3)](overlap_microscopic_marks_graph_dec26.md)
  **634e9b24acb79b9589793c1cc9b97306c9a27d8e**.
* [Weak graph §2](overlap_variation_graph_dec27.md)
  **ae47b6bfaefde288240025c3576c762f8f9ab318**.
* [Breaking (1)](overlap_schedule_breaking_dec26.md)
  **0992360b2935d173f30409d694a615f25f76e188**.

## 1. One local replacement, with its own limit

In the integral of Earlier equations (2) the centered letter
is $\psi=\lambda+\chi$. Replace a single letter of the
**measurement only** by $g\psi$ and sum over its positions
in the measurement. Here $g$ is a smooth periodic matrix on
the four spin components, acting as the identity in color.
It can in particular be a scalar function times either
chiral projection, or times any of the sixteen matrix units.
This is the output term of the derivation in Earlier
equations (3c) for each chiral projection. Keep the
measurement and the physical fields centered. The physical
word $T_N(O_I)$ stays unchanged.

Use fixed level $s$ and period $d$, and the same conditional
history $A$ through zero as in Graph. At a fixed full history
write $B_{s,t}$ for the product of the actual columns with
waves from $t$ to $s$, with $B_{s,s}=1$. Write $B_t=B_{t,N}$.
Use $g_t$ for multiplication by $g$ evaluated on the level
$t$ sites. Thus the new measurement has one row from
$B_s g_N$ and the other rows from $B_s$, in their ordered
places, with the later substitutions left untouched.
For an intermediate $t$ use one row from
$$
                         B_{s,t}g_t B_t .                           \tag{1}
$$
All its occurrences use the same draws. Write $\nu^{(t)}_{s,N}$
for the resulting coefficient measure on $A$ after summing
once over the position of the changed row. The superscript
$N$ in parentheses will denote the original replacement.
At $s$ the term is the usual action of $g_s$ on the exterior
coefficient, after the physical polynomial has been inserted.
For a spatially constant matrix all three choices agree
exactly, by Spin history §1. On the empty measurement each
is zero.

Allow arbitrary coincidences of the finite list $I$ subject to
$$
              \sum_{\substack{i\in I\\\mathrm{physical\ labels}}}
                      \max(\Delta_i-4,0)<1.                        \tag{2}
$$
In particular any number of weight-four fields and one field
of weight $9/2$ are allowed with arbitrary bilinears and
curvature–gluino fields. Use the full products, derivative
profiles and numerical subtractions of Products and Translations.
Take $M_{l,t}=a_l/a_t$ in mesh spacings. For $s\le t<N$ and
any $\epsilon>0$ the difference with $t+1$ obeys
$$
 \boxed{\displaystyle
   \|\nu^{(t+1)}_{s,N}-\nu^{(t)}_{s,N}\|_{\rm TV}
   \le C_{\epsilon,s,d}\|\nabla g\|_\infty
       M_{0,t}^{-1+\epsilon+
        \sum_{\substack{i\in I\\\mathrm{physical\ labels}}}
                         \max(\Delta_i-4,0)} .}                     \tag{3}
$$
Here the gradient norm is a bound for the Lipschitz constant
on the torus. The constant includes fixed smooth test norms
and physical coordinate bounds. It is independent of $N,t$.
Consequently the full output action converges in variation
at fixed $s,d$ as $N\to\infty$ on the original subsequence.
The same convergence holds on the stabilized shared graph.
There is no choice of an output-dependent local counterterm.

## 2. The difference of two successive replacements

Let $S$ be the column from $t+1$ to $t$ with its wave.
In the difference of (1) replace this column once by
$$
                        Sg_{t+1}-g_t S .                            \tag{4}
$$
This identity uses $B_t=S B_{t+1}$.
Every path in the block from site $v$ to site $u$
has a scalar spin sign, an adjoint color transport and a
scalar weight. Thus its spin multiplier in (4) is exactly
$g(a_{t+1}v)-g(a_tu)$. Across the seam take the actual
lift of the path. Transport §3 gives a displacement at most
$2(J_{t+1}-1)(L_{t+1}-1)$ in child units, so the multiplier
costs $C_{J_{t+1}}a_t\|\nabla g\|_\infty$.
The same factor is available on every gauge derivative of
the column. Only $S$ is differentiated there.

To implement the difference, leave the usual source $\zeta$
of the output unchanged and take the part linear in a second
source $\zeta'$ at the output. In the centered generating
coefficient after the physical labels are inserted the extra
input to the linear source at $t+1$ is
$$
       (Sg_{t+1}-g_t S)^T B_{s,t}^T\zeta'.                         \tag{5}
$$
Identify $\zeta'=\zeta$ at the end, after fixing this degree.
This is just coefficient extraction from a linear substitution
by Chain (2) on the incoming ket at $t+1$. Equivalently insert
one raw centered letter at $v$ on this ket with the extra
column in (5). Moving it to the left gives the source permutation
of Words (1)–(3), including the permutation through all previous
physical tags. In the coefficient of an output monomial this
puts the changed row in every possible place with coefficient
one. It gives zero on the empty monomial. The second source is
passive in the occupied Wick rule. A contraction of the **raw
letter** with an incoming factor is still required.

## 3. Bound on the step of insertion

For a sublist $J\subseteq I$ use the sum of the positive parts
in (2) over $J$ as exponent. Products (6) bounds its nonempty
ordinary connected array at level $l$ per root by
$$
    C_\eta M_{0,l}^{\eta+
        \sum_{\substack{i\in J\\\mathrm{physical\ labels}}}
                              \max(\Delta_i-4,0)}
                  \qquad(\eta>0).                                  \tag{6}
$$
This is the array already compensated on all its own sublists.
Do not bound a separate unsubtracted numerical scalar by (6).

On the step $t+1\to t$ use the third raw list of Fixed marks §2
with the one new letter of (5), before the ordinary lists.
The additional end has cost $h_{t+1}$ and the column uses
Transport (4) with its two moments, multiplied by the
difference bound of §2. It has the same halos and smooth
weights as the ordinary external column. Include its full
inspection set before applying the cover bounds. A hit
between this letter and an earlier mark uses the target
coordinate and list, as in Hybrid (2). The external end
does not use that rule. Thus one new root has cost at most
a scale polynomial of Step (4) times $a_t\|\nabla g\|_\infty$,
including the child sum. In detail one may bound the
occupied step at this single new letter before cancellation
by Fixed marks §§2–3. For the simultaneous path multiply
by the absolute sums of Transport §3 on that same support,
with the added fixed powers of the cover paid by its spare
exponent. On a forced entry use its value and the assigned
event. This argument uses no pre-ratio gain on this step.
It also covers the term without any physical hit. Each
additional marked input costs its own (6) and a scale
polynomial by Hybrid (2) and Transport (3). Their label
sets are disjoint.

Normalize the bound by $\|\nabla g\|_\infty=1$, treating the
constant case directly. There is only one new slot. The
array containing that slot and exactly $J$ at $t$ is bounded by
$$
          C_\eta a_t M_{0,t}^{\eta+
              \sum_{\substack{i\in J\\\mathrm{physical\ labels}}}
                             \max(\Delta_i-4,0)} .                  \tag{7}
$$
Use smaller losses in (6) before taking the finite products.
All fixed powers of $L_{t+1},h_{t+1}$ and of the scale
polynomials fit in the remaining loss by Step (3)–(4).
This bound applies to $J=\varnothing$ too. The open color of
the letter has been contracted with the external column,
so a combined occurrence is covariant with all slots included.

## 4. Bound through the remaining integrations

Keep one external slot. In particular it cannot disappear
into a scalar. At $l+1\to l$, $s\le l<t$, Transport (2)
including the children costs at most $C_{J_{l+1}}$ on
such a single array. For every $\eta>0$ and $s\le u\le t$
$$
             \prod_{\substack{u\le l<t\\\mathrm{steps}}}
                          \max(1,C_{J_{l+1}})
                   \le C_\eta M_{u,t}^{\eta}.                      \tag{8}
$$
This uses the pre-ratio constants of Transport, as in
Breaking (1) for the common schedule. Fixed earlier steps
have fixed costs. A nonlinear term contains exactly one
input with the new slot. Each of its other inputs carries
a nonempty set of physical labels disjoint from the
previous ones. Apply (6) to each such input and Transport
(3) to the interaction. Unmarked insertions are already
in the one-occurrence bound, including the terms with
no physical hit.

Unroll along the unique input containing the new slot.
There are at most $|J|$ nonlinear steps, with disjoint
ordinary sets attached at those steps or at (7).
Their exponents in (6) and (7) therefore add to at most
the exponent of positive parts for $J$. There are at
most $C_I(1+t)^{|I|}$ placements, since the set partitions
and their ordering cost constants for the fixed list.
The intervening linear intervals are disjoint. Use (8)
and at most $|I|$ scale polynomials each bounded by
$C_\eta M_{0,t}^{\eta}$. Also $(1+t)^{|I|}\le
C_{\eta,I} M_{0,t}^\eta$ by $M_{0,t}\ge3^t$.
Taking all losses small enough proves the bound (7) at
each $l$ from $t$ down to $s$, with any prescribed final
loss. At $s$ restore the product. Each term has exactly
one such array and all other blocks have the bounded
ordinary estimates at $s$ or the combined compensated
numeric estimates of Products §4. This is the restoration
of Auxiliary §4, including Translations on complementary
sublists. There are only fixed counts of sites and exterior
slots at $s,d$. The output map identifying the second source,
and the kernels through zero, are bounded there. This gives
(3), since $a_t=a_0/M_{0,t}$. Joint test profiles follow by
the Fourier expansion of Limits §4.

## 5. Passage to the measured limit

At fixed $t$, (1) means applying $g_t$ to one output slot
at $t$ before substituting the sources through $s$. Limits
§2 gives variation convergence of that full coefficient at
$t$. Conditional draws through $s$ act on the same coefficient
and converge as there. The ordinary and the changed substitution
are bounded for this fixed $t$. Thus $\nu^{(t)}_{s,N}$ has
a limit for every fixed $t$, with no additional sequence.
Choose the loss in (3) so the total exponent is $-\delta$
with $\delta>0$. The tail from $t$ through $N-1$ is bounded by
$$
           \frac{C_{\epsilon,s,d}}{1-3^{-\delta}}\,
                    M_{0,t}^{-\delta}\|\nabla g\|_\infty .           \tag{9}
$$
Completeness in total variation gives the asserted limit.
In particular this recovers local profiles, including ones
which are nonconstant on the read sets.

For the measured graph apply the argument of Graph (2) at
the original cutoff with the one spin matrix on the
corresponding fine slot. Its entries are uniformly bounded.
It changes neither the endpoints nor the first-step windows
nor the number of excluded positions. All slot counts are
fixed at $s,d$ and the physical coefficients have polynomial
cost as in Weak graph §2. Thus the measure differs from
the common product-Haar graph law tensored with its actual
marginal by at most $C_{s,d,P} a_N^P$ for every fixed $P$.
This is applied to the original replacement. Equation (3)
was needed only for its graph-free marginal.

This proves convergence of the spin multiplication part of
a gluino contact. It does not discard the $D$ term in a
centered deletion, and it has not multiplied a converging
answer by a growing physical coefficient. Equation (9)
here uses fixed $d$.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
