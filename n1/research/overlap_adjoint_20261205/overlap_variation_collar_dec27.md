# A local multiplier for the differentiated plaquette weight in the full source integral

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input main **92e1021e962cf5cbbd181a5baaa4892b09dde6a8**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7, pp. 954–955, for the
shared substitutions. Assume the estimates of §§7–16 and
118–120 used in the cited adjoint inputs. Use the selected
massless four-axis antiperiodic SU(2) adjoint Majorana
half-overlap, periodic fundamental links, angle zero,
trivial imposed center, original vacuum and all saturations.
Take the cutoff limit at fixed selected period first.

* [Weight §§1, 4](gauge_weight.md)
  **b48862a87ad76d1e70707bb647f582671a73238f**.
* [Measure §§1–5](measure_and_chiral.md)
  **1fd51842e3580d4434ec28a75565c891257b1d13**.
* [Locality §§1–2](marked_locality.md)
  **0b5c0f5b8866befacdf4454b1467a008cdf697c7**.
* [Hierarchy §§1, 3](overlap_antiperiodic_hierarchy_dec25.md)
  **d952bce1348f10fc89a440d6ccea41c82a26e0b8**.
* [Common (1)–(3)](overlap_schedule_common_dec26.md)
  **c07cdcd69795530093b3566ba10ce8640ca61923**.
* [Variation (1), (7)](overlap_joint_schedule_variation_dec26.md)
  **12bdbf486f0432f8c14c37b4f4e2107536bf0b27**.
* [Graph (1)–(2)](overlap_microscopic_marks_graph_dec26.md)
  **634e9b24acb79b9589793c1cc9b97306c9a27d8e**.
* [Passage §1](overlap_microscopic_marks_passage_dec26.md)
  **a77fcfe5a7fd0940fa4e20453389234f87b0aa31**.

## 1. A bound on the actual convolution

Let $a=a_N$ be the microscopic spacing, $d$ the period and $n=d/a$
the even side in sites. Use $X$ for an ordered list of $j\ge1$
unit link derivatives on a face, including reversed occurrences.
Constants may depend on $j$. For the face product $U$, Weight gives
$$
 w(U)=\int dV\,f(V)f(U^{-1}V),\qquad
 f(V)=
 \begin{cases}
  \exp(-1/u),&u=1-240^2(2-\operatorname{Tr}V)>0,\\
  0,&u\le0.
 \end{cases}
$$
Haar measure has mass one. On the positive set a derivative of order
$j$ of the second bump is bounded in modulus by $C_j u^{-2j} f$
with $u$ at its argument. Indeed differentiating $u^{-l}e^{-1/u}$
gives $(-l u^{-l-1}+u^{-l-2})e^{-1/u}$ times the derivative of
$u$, and all fixed derivatives of $u$ are bounded on the compact
product. On the complement all derivatives vanish.

For $z=f(V)f(U^{-1}V)>0$ one has $1/u\le-\log z$ for the second
argument. Put $m=2j$. On $0<z\le1$,
$$
 \frac{d^2}{dz^2}\big[z(m-\log z)^m\big]
   =-\frac m z (m-\log z)^{m-2}(1-\log z)\le0 .
$$
The continuous value at zero is zero. Jensen's inequality therefore gives
$$
                 |Xw|\le C_j w(m-\log w)^m .                     \tag{1}
$$
The right side has the same continuous interpretation at zero.
For $W_\beta=e^{(\beta/2)\operatorname{Tr}U}w$ the product rule gives
the bound $C_j(1+\beta)^j W_\beta(m-\log w)^m$ at $w>0$ and zero
elsewhere. This allows an unbounded ratio at the boundary.

Fix a smooth real cutoff on the nonnegative half-line with values
in $[0,1]$, equal to one through 1 and zero from 2 onwards. Write
$\chi$ for this function. On $w>0$ put
$$
 b_{X,N}=\chi(-a^8\log w)\frac{XW_\beta}{W_\beta},
 \qquad r_{X,N}=XW_\beta-b_{X,N}W_\beta .
$$
Set both equal to zero at $w=0$. These are smooth at each fixed
cutoff. The first vanishes on a neighborhood of the zero set.
Use $\beta\le C_d\log(1/a)$ from Passage. For sufficiently small $a$,
$$
 \begin{aligned}
 |b_{X,N}|&\le C_{d,j}a^{-17j},\\
 |r_{X,N}|&\le C_j(1+\beta)^j e^\beta
       \sup_{t\ge a^{-8}} e^{-t}(2j+t)^{2j}
        \le C_{d,j} e^{-a^{-8}/2}.
 \end{aligned}                                                     \tag{2}
$$
Here $t=-\log w$. The scalar cutoff is invariant under endpoint
rotations and reversal. The tensors of ordered derivatives transform
under the original adjoint actions, since the change of direction
under a fixed gauge transformation is constant. No derivative has
been commuted with another or with a field-dependent velocity.

## 2. Paying for the bad part with one denominator

Retain the full product of Weight. With $V=n^4$ now the site count,
the original massless vacuum $\mathcal Z$ obeys
$$
                    \mathcal Z\ge e^{-C_d V\log(1/a)} .            \tag{3}
$$
Indeed at trivial links the four momentum coordinates $p_\mu$ are
odd multiples of $\pi/n$ by Hierarchy. The free matrix $D$ of
Measure §5 is normal. By the imaginary part of its two eigenvalues
and $\|H\|\le13$ for the Wilson kernel $H$,
$$
 \sigma_{\min}(D(1))
  \ge \frac{\sin(\pi/n)}{26}\ge \frac1{13n}.
$$
Locality gives a common complex neighborhood and a uniform bound
for the full operator there. Restrict to one complex disk in the
direction of the entire array of link logarithms divided by the
maximum of their norms, omitting the trivial array. Cauchy's
inequality on half this disk gives
$\|D(U)-D(1)\|\le C\max_e\|1-U_e\|$ for small arrays, uniformly
in $n$. This uses the simultaneous bound of Locality, without a
factor for the number of links. On $\|1-U_e\|\le c/n$ at every
link, for a sufficiently small fixed $c$,
$$
 \sigma_{\min}(D(U))\ge 1/(26n),\qquad
 p_0(U)=\operatorname{Pf}(CD(U))\ge(26n)^{-6V}.
$$
Here $C$ in $CD$ is the unitary charge matrix. The inequality
uses $12V$ singular values, the Pfaffian square and the orientation
of Hierarchy. In particular $p_0$ is nonnegative also off this set.
A Haar ball of this radius has mass at least $c' n^{-3}$ by the
positive coordinate density near identity. Every face is within
$4c/n$ of identity, hence $w\ge w(1)/2>0$ and the exponential
Wilson factor is at least one for large $n$. The resulting lower
bound is
$$
        (c'n^{-3})^{4V}(w(1)/2)^{6V}(26n)^{-6V},
$$
which proves (3). Any common field-independent factors suppressed
in writing the Wilson product cancel in the normalized integral.

At fixed observation level $s$ use all the output slots of
Variation and a fixed number of additional original slots,
including arbitrary coincidences. Before gauge integration, the
absolute coefficients of every ordered raw microscopic word are
at most one. A repeated coordinate gives zero, and otherwise the
modulus is that of a Pfaffian minor of $CD$ with
$\|CD\|\le1$, by Measure §4. Its square in modulus is the absolute
determinant of a contraction. Centering inserts finitely many
pairings by the charge form. Each output row of the history
substitution has at most $12V$ entries bounded by a power of
$1/a$ by Variation (7). There are only $12(d/a_s)^4$ output
slots at this fixed $d,s$. Expand the rows and their half-form
contacts as in Graph §2. Even the sum over all output coefficients
in absolute value is bounded by $C_{d,s}a^{-K}$ with fixed $K$.
Any of the fixed physical products in Graph (2), in either order
with the prescribed phases, costs another fixed power. These
bounds include words saturating zero modes.

Apply an ordered list of a fixed total number of link derivatives
to the gauge density by the product rule. Each link meets at most
six faces. Use (2) on every differentiated factor. The terms with
no $r_{X,N}$ are the original density times a sum of bounded local
multipliers of polynomial cost, incident only on the varied links.
In each remaining term take one residual in absolute value. All
other faces cost at most $e^\beta$ apiece up to fixed powers
on the differentiated faces. Integrate the conditional draws as
probability kernels. With (3) the total variation of the normalized
error, including the whole output and after any measurable
contraction, is bounded by
$$
        C_{d,s}a^{-K}\exp\{-a^{-8}/2+C_d a^{-4}\log(1/a)\}
                   \le C_{d,s,P}a^P\qquad(P>0).                   \tag{4}
$$
A fixed polynomial number of site sums is harmless by increasing
$K$. This proves the replacement in the original source measure.
It requires no comparison of partition functions after removing
a face. The volume loss in (4) is used only with the indicated
exponential. It supplies no estimate on a kernel tail of
logarithmic range, on a derivative of the history law, or on
simultaneous unrestricted growth of the period and cutoff.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
