# The original and conserved current products on all polynomial diagonals

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2, E08.2 and E10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **162c625a361760113aaae4d3f4897855623f6c65**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Assume the November estimates of §§7–16 and 118–120 used
in the common schedule, in particular Proposition 118.6
and Lemma 118.7 on pp. 954–955, and the cited adjoint
inputs. Use the massless SU(2) adjoint Majorana overlap,
periodic fundamental links, antiperiodic spin in all four
directions, zero angle with trivial imposed center, all
saturated terms and the original single vacuum denominator.
Take the cutoff limit at fixed period before the selected
period limit at the same physical scale.

* [Supercurrent (7), (9)–(10), (14)](overlap_supercurrent_separated_dec25.md)
  **c7243f773b7215c5e43a3654569860108ad099b8**.
* [Full rows (1)–(3), (14)](overlap_complete_breaking_dec26.md)
  **5a929d45142dc5b2042a37236fb186f63c0bc7cb**.
* [Breaking (2), (4), (7)–(18), Corollary 2](overlap_schedule_breaking_dec26.md)
  **0992360b2935d173f30409d694a615f25f76e188**.
* [Regulator parts (1)–(11), Theorems 1–3](overlap_schedule_regulator_parts_dec27.md)
  **c842152274a6436ce4f478aa7aa5ff5cf396eec9**.
* [Conservation §§2–3, (2)–(3)](overlap_physical_current_breaking_dec26.md)
  **477bdb1d3696b666bd5bb1da8248c4c04b4c15c4**.
* [Line §§1–3, (5)–(8)](overlap_physical_current_line_dec26.md)
  **033ce6d20691f5d7dcf0cb69eda3142b63755f15**.
* [Matching (1)–(7)](overlap_current_comparison_matching_dec26.md)
  **9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**.
* [Products §§2–5, (2)–(11)](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Translations (5)–(6)](overlap_schedule_translations_dec26.md)
  **5f988c639db34254db83b538ce41e709b3d2a66e**.
* [Limits (1), §§3–5](overlap_schedule_limits_dec26.md)
  **6cb1cb6755310124994ad9b99596bf95b2c66336**.
* [Pair (1)–(5), (14), §5](overlap_schedule_pair_contact_dec27.md)
  **4dbf7a9d6d18680eb6120b44600230a80212d871**.
* [Null operators (5)–(12), Proposition 1](overlap_schedule_null_operators_dec26.md)
  **bd745e458279910f444eaa5ad59139a968b680b9**.
* [Applications (1)–(7)](overlap_dimension_four_applications_dec27.md)
  **b489b2071233e84bd24a85cc9af2ab35f85c9fd4**.
* [Stability (10)](overlap_dimension_four_stability_dec27.md)
  **53ca13eca07363abcf7cf8c168a544aa1d5a3b15**.
* [Evaluation (1)–(3)](overlap_joint_covariance_evaluation_dec27.md)
  **b05723c06ecd352845b0eed53e1d945ec387f16e**.

## 1. The original clover and the two spin components

Use the current $J^u$ of Regulator parts,
before multiplication by the constant
$\kappa$ of Pair. In this section write
$J$ for this current, as in Regulator parts.
Use its charge $-1$ and plus output spin
first. Exchange the charges and spin spaces
for the other case. Use the coefficients
of each channel separately.

With $S_\mu,T_\mu$ the two microscopic
currents of Supercurrent (7), use the physical
smearing $[g]$ of Regulator parts §1,
including $a_N/(ht_N)$. Here $a_N$ is the
spacing, $h,t_N$ are the slot and link units
there, and $g$ has the corresponding spin
transition. Use $k_1,\hat u$ of Breaking (8),
its current scale $a_N\Lambda_N$ and
$Z_N=k_1/(a_N\Lambda_N)$. As in Pair use the
actual current $J_N^{u_N}$ of reference
vector $u_N$ at the cutoff,
$$
  J_N^{u_N}(g)=
       \frac{\hat u_1 S[g]+\hat u_2 T[g]}{a_N\Lambda_N}.
$$
The superscript $\flat$ on a vector spinor $J$
denotes $\tfrac14\gamma_\mu\gamma_\nu J_\nu$
in component $\mu$, with the Euclidean metric
on the repeated vector index. The superscript
$\sharp$ denotes the complementary projection.
The Clifford relations give
$$
 \begin{aligned}
   S^\flat&=0,\qquad
   T'=T+\tfrac12 S,\qquad (T')^\flat=T',\\
   \boxed{\displaystyle
   Z_N S[g]} &=
     \frac{k_1}{\hat u_1-\hat u_2/2}\,(J_N^{u_N})^\sharp(g),
       \qquad
   \boxed{\displaystyle
     \frac{\hat u_2}{a_N\Lambda_N}T'[g]}=(J_N^{u_N})^\flat(g).
 \end{aligned}                                                     \tag{1}
$$
These identities hold in the microscopic source
polynomial. Indeed $T'_\mu=\tfrac12\gamma_\mu
\gamma(F)\cdot X$ by Regulator parts (9).
Contract with $\gamma_\mu$ in that equation
and use $\gamma_\mu\gamma_\mu=4$ in the
Euclidean metric. No equations of motion
are used. By Breaking (9) the first ratio
in (1) is defined at all sufficiently large
cutoffs and tends to one. By Regulator parts
Theorem 3(b) the second coefficient is nonzero
eventually at every sufficiently large selected
period. Its inverse will not be used to pass
to the limit.

## 2. The full matrix of completed products

Use $T_N$ for the Products prescription with
the scalar correction of Translations, and
$T$ for its limit. The symbol $T_\mu$ with a
vector index continues to denote the second
bare current. Take any fixed ordered list of
the three inputs on the left below, with either
chirality at each position. Their respective
completed limits are
$$
 \boxed{\displaystyle
 \begin{pmatrix}
   Z_N S\\[2pt]
   \hat u_2 T'/(a_N\Lambda_N)\\[2pt]
   J_N^{u_N}
 \end{pmatrix}
 \ \longrightarrow\
 \begin{pmatrix}
    J^\sharp\\ J^\flat\\ J
 \end{pmatrix}.}                                                   \tag{2}
$$
The statement is simultaneous multilinear
convergence, including any further polynomial
positions of fixed dimensions and arbitrary
smooth compact joint profiles. The operation
at a current position on the right is the
spin projection **of the entire completed
tensor**, including its numerical parts.
For the physical image of the older current,
multiply the three inputs and outputs in
that channel by the same $\kappa$ of Pair.
Then the last output is exactly the current
of Pair. This also applies to its chosen
product, as specified below.

In particular at the ordered dotted and
undotted positions use the tensor
$T(\bar J J)$ in the normalization of
Pair, with both vector and spin indices
left open. Suppress the other positions.
For the
first and third choices in (2), now with the
physical factors, the four entries are
$$
 \begin{pmatrix}
  T(\bar J^\sharp J^\sharp) & T(\bar J^\sharp J)\\
   T(\bar J J^\sharp) & T(\bar J J)
 \end{pmatrix}.                                                    \tag{3}
$$
For example the restored two-current
coefficient is the sum of the four
$\sharp,\flat$ projections of $T(\bar J J)$. There
are two separate cross terms. These are
left actions on the respective vector spinor
slots, with the appropriate Weyl blocks
of the Clifford matrices. They are even
operations. Antisymmetrizing in current
positions still exchanges the entire
labels and profiles. The same calculation
works for the other orders.

**Proof.** The reference reading in
Conservation §3 is the transport of the
literal summed low current in Supercurrent
(7). Products (3) lifts this reading back
by the inverse matrices. A current has no
lower field and no singleton scalar. Thus,
as in Pair §5, this gives the actual bare
field. It remains true after either spin
projection by linearity in all components.
This step would fail for a general bare
stencil with an unread remainder.

At each independent nilpotent source
apply the indicated linear map of (1)
to the open components of the singleton.
In the exponent of Products §4 the
coefficient for each set of labels is
separately linear in those labels. This
follows successively from the linear
lift and the multilinear partition
forcing on disjoint subsets. The scalar
extraction and translation average are
linear on the resulting coefficient.
Hence a map on one slot applies once
also when that slot lies in a multiple
counterterm. On expanding the exponential
there is exactly one block containing
that slot. This proves the finite tensor
assertion, including the first ratio of
(1) **for each** first choice in the
input. No ratio is applied to an
unsubtracted product after a limit.

The reference vectors $u_N$ converge by
the selection of Regulator parts §3
and Pair §5. Expand in a fixed basis
of the 24 low odd fields. The completed
coefficients are bounded on each fixed
compact set by Limits (1), first at fixed
period and then in the volume estimate.
They converge on tensor tests and joint
tests. There are only finitely many
basis terms for the fixed list. Thus
(1) proves (2) and (3). If one applies a
fixed admissible change as in Null
operators (12), apply (1) on its input
positions too, including the ones that
enter numerical or field blocks of this
change. The proof then applies on every
surviving sublist with its indicated
derivatives. In particular the result
holds for the prescription of Applications
§1 with $e=0$.

On that prescription the mixed divergence
of the bottom right entry of (3) is exactly
Pair (14) on the pair, including the stress
coefficient $a$ and both improvement and
derivative terms. The same divergence of
the bottom left entry is its projection
in slot two. For the upper right entry one
must subtract the divergence of $T(\bar J^\flat J)$
from Pair (14), then project in slot two
for the upper left. For example the first
current in the subtracted term on a positive
profile derivative $\partial_\mu f$ is
$\tfrac14\gamma_\mu\gamma_\nu
\bar J_\nu(\partial_\mu f)$. The contraction
in $\mu,\nu$ uses the Euclidean metric.
Regulator parts Theorem 3(a) excludes
dropping this term even at positive
distances in general. The divergence is
local for the full conserved field.

## 3. One unresolved row in the unmodified identity

We give the remaining term with its exact
coefficient. Return to the normalization of
Regulator parts and the original product $T$.
Take one distinguished insertion on $f$
beside $T_N(O_I)(\Phi)W$ as in Pair (5),
with its charge projection and positive gap
to $W$. Here $I$ is a fixed list of local
polynomial fields. Write $\mathcal B_N$ as
in Regulator parts (4). For a current
divergence, its contact coefficients in
$\mathcal B_N$ will always be the completion
of that current on its actual profiles.
For a small remainder use Breaking (14).
Use precisely the same convention for
the corrected numbers in both operations.

For the moment retain $\mathcal B_N(Z_N
\mathcal E_2^{(-)})$ unevaluated. It can be
the original unsubtracted expression or
can include one chosen list of coefficients.
In either case use it identically on both
sides. For the charge $-1$ row and any one
of the six parts $b_i$ of Full rows we have
$$
 \begin{aligned}
 &\mathcal B_N(Z_N b_i^{(-)})
            -e_N^i\mathcal B_N(Z_N\mathcal E_2^{(-)})\\
 &\quad =
 -\frac{k_1(\kappa^i_{N,1}-\kappa^i_{N,2}/2)}
           {\hat u_1-\hat u_2/2}\,
  \omega_{d,N}\big(T_N((J_N^{u_N})^\sharp_\mu O_I)
                  (\partial_\mu^c f\otimes\Phi)W\big)\\
 &\qquad
 -\ell_N^i\,
  \omega_{d,N}\big(T_N((J_N^{u_N})^\flat_\mu O_I)
                  (\partial_\mu^c f\otimes\Phi)W\big)
   +O_{d,f,\Phi,W,I}(a_N^{1/20}).
 \end{aligned}                                                     \tag{4}
$$
Use $e_N^i,\kappa_N^i$ of Regulator parts
(2) and $\ell_N^i=k_1\kappa^i_{N,2}/\hat u_2$
of its (8). The centered profile derivative
is $\partial_\mu^c f(x)=(f(x+a_Ne_\mu)-
f(x-a_Ne_\mu))/(2a_N)$ with the signed
lifts. The vector sums use the Euclidean
metric throughout.

Specifically the coefficients for the first
term on the left are $e_N^i$ times those
for the gauge row, the two actual current
completions on the right with their displayed
multipliers, and those for $Z_N\Delta_N^i$
of Regulator parts (2). They come from
one rule linear in the row. On deleting all
coefficients the corresponding formula with
the full remainder is the exact raw identity
there, by (1) and the sign of Regulator
parts (1). Restoring them gives (4), since
$|k_1|\le1$ and Regulator parts (5) bounds the
completed remainder. For charge $+1$, use
Regulator parts (5) directly for each
$Z_N b_i^{(+)}$ with its own coefficients.
Thus no unbounded current coefficient is
used to estimate the error in (4). Each
completed projection on the right tends to
its value with the ordinary profile derivative,
first at fixed period. In particular the error
after making that replacement in the *limiting
reading* for an individual part is
$o(1+|\ell_N^i|)$ at that period.

The exact sums from Regulator parts (3) are
$$
 \begin{aligned}
  \sum_{\substack{i=1,\ldots,6\\\mathrm{breaking\ parts}}}
       e_N^i &=q_N-1,\qquad
  \sum_{\substack{i=1,\ldots,6\\\mathrm{breaking\ parts}}}
       \ell_N^i=1,\\
  \frac{k_1}{\hat u_1-\hat u_2/2}
   \sum_{\substack{i=1,\ldots,6\\\mathrm{breaking\ parts}}}
         (\kappa^i_{N,1}-\kappa^i_{N,2}/2)
        &=1-\frac{k_1}{\hat u_1-\hat u_2/2}.
 \end{aligned}                                                     \tag{5}
$$
Add **before** the limits. It follows that
$$
 \boxed{\begin{aligned}
  &\lim_d\lim_N\big[
      \mathcal B_N(Z_N b)
       -(q_N-1)\mathcal B_N(Z_N\mathcal E_2^{(-)})\big]\\
  &\qquad=-\omega\big(
          T(J^\flat_\mu O_I)(\partial_\mu f\otimes\Phi)W\big).
 \end{aligned}}                                                    \tag{6}
$$
One may replace the last gauge superscript
by the full equation in (6) if its charge
$+1$ completion is the one of Breaking
(16a), since that completion is small.
The rule for $b$ in (6) uses the same
choice for the $-1$ gauge part as in (4).

Here is the direct check against the
original Ward row. Since
$O_1=\operatorname{div}_N((1,0);\cdot)$,
its completed $Z_N O_1$ tends to the
negative of the $\sharp$ reading on
$\partial_\mu f$. Add it to (6). With the
charge $+1$ completions just specified
this gives
$$
 \boxed{\begin{aligned}
  &\lim_d\lim_N\big[
        \mathcal B_N(Z_N(\mathcal E_1-\mathcal E_2))
         -(q_N-1)\mathcal B_N(Z_N\mathcal E_2)\big]\\
  &\qquad=-\omega\big(T(J_\mu O_I)
                        (\partial_\mu f\otimes\Phi)W\big).
 \end{aligned}}                                                    \tag{7}
$$
The coefficients for the unmodified
difference are obtained by adding the
ones for $b$ and $O_1$. Equivalently one
can use the exact variation of the whole
word in Breaking (2). The sign is negative
because Pair's $R_N$ includes $-\kappa$.
To compare the profiles with Pair without
a premature Taylor replacement, its
$\mathcal D_N[w]$ in this channel equals
$$
 \operatorname{div}_N(\hat u;f)
        + (v_1 S_\mu+v_2 T_\mu)
                  [(\partial_\mu-\partial_\mu^c)f],
$$
by Supercurrent (7) with $w=(v;x_1,x_2,0)$.
Complete the second term as a current on
exactly this difference. After division by
$a_N\Lambda_N$ its reference vector on
bounded smooth tests has norm at most
$C_{\epsilon,d}a_N^2M_{0,N}^{2\epsilon}$
by Pair §5, where $M_{0,N}=a_0/a_N$
and $a_0$ is the reference spacing. Hence
it vanishes **with its own coefficients**.
Formula (7) agrees with Pair (5) with the
factor $-\kappa$ restored. It retains the
bosonic coefficient $+4$ of the variation
of $S_\nu$ before normalization, the link
coefficient $q_N$, and the contractions
and breaking terms. It gives (3) also when
the other current is the physically scaled
original clover.

For a fixed change of products use
Applications §5. Expand each test first.
A current surviving alone has the
comparison above. A field or numerical
block already containing it has its own
completed term, with the same linear
projection. Independent removal of
overlapping separation events in these
limiting expressions obeys Stability (10),
with derivatives on the indicated initial
profiles as in Applications (6). On the
joint physical words of Evaluation (2)
the limiting polynomial equalities hold
after the retained measured evaluation.
This last assertion concerns the retained
start only.

The subtraction exhibited in (6) isolates
the gauge row. It does not estimate that
row. In particular $q_N\to1$ does not
justify discarding the term in either
(6) or (7). The statements do not bound
the individual $\ell_N^i$, claim a
separate limit of the raw gauge variation,
or exchange integrations with a limit
of unsubtracted products.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
