# The field-equation contact estimate before testing the auxiliary output

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **acc81f3cab246d1ec132d381fb4fb783a058dbb5**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7, pp. 954–955, for the
shared substitutions. Assume the estimates of §§7–16 and
118–120 used in the cited adjoint inputs. Use the selected
massless four-axis antiperiodic SU(2) adjoint Majorana
half-overlap, periodic fundamental links, angle zero,
trivial imposed center, original vacuum and all saturations.
Take the cutoff limit at fixed selected period first.

* [Equations (2)–(18a), Theorems 1–2](overlap_schedule_field_equations_dec26.md)
  **674823e519b703f01a1f50f78ac91f3258a65b38**.
* [Null (4)–(7), (13)–(22)](overlap_schedule_null_operators_dec26.md)
  **bd745e458279910f444eaa5ad59139a968b680b9**.
* [Products (3)–(12)](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Breaking (14)–(17)](overlap_schedule_breaking_dec26.md)
  **0992360b2935d173f30409d694a615f25f76e188**.
* [Translations (5)–(6)](overlap_schedule_translations_dec26.md)
  **5f988c639db34254db83b538ce41e709b3d2a66e**.
* [Limits (1), (8), §§2–4](overlap_schedule_limits_dec26.md)
  **6cb1cb6755310124994ad9b99596bf95b2c66336**.
* [Graph (1)–(3)](overlap_microscopic_marks_graph_dec26.md)
  **634e9b24acb79b9589793c1cc9b97306c9a27d8e**.
* [Weak graph (1)–(5)](overlap_variation_graph_dec27.md)
  **ae47b6bfaefde288240025c3576c762f8f9ab318**.

## 1. The equation with an unrestricted output at a fixed level

Use the reference $r$, parity and total weight $\bar w$
of Equations. Let $V_N\in\mathcal N_{d,N}$ be bounded
in its physical coordinates, in the basis of (12) there.
Thus the actual row $R^{V_N}$ is fixed by (13), with
$a_r^4\alpha_i$ multiplying its lattice rows, including
the indicated differences on the profile. Fix an ordered
list $I$ of arbitrary local polynomial fields $O_i$ of
weights $\Delta_i$. Use $f$ for the profile of the row
and $\Phi$ for the joint test of the other positions.
Let $T_N$ be the completed product of Products with
Translations on **every** sublist. Use the variants for
profile derivatives of Equations and Null §1. Positions
may coincide without restriction.

Fix $s,d$. Write $\mathcal H_{s,N}[L]$ for the full
centered output coefficient measure of Limits §2 with
insertion $L$, extended by the same draws from $s$
through zero. All output slots, including odd ones,
are available together. For a lattice equation with
a differentiated face this means its action in the
original density, as in Equations, Lemma 2(a).
Use the entire $c_N=c_N^{(1)}+c_N^{(2)}$ of Equations
(18), including all numerical terms. In source order,
with profiles $f\otimes\Phi$ on the indicated positions,
$$
 \begin{aligned}
 &\bigg\| \mathcal H_{s,N}[T_N(V_N O_I)]
          -\mathsf n_N(V_N;f)\mathcal H_{s,N}[T_N(O_I)]\\
 &\qquad -\mathcal H_{s,N}[R^{V_N}(f) T_N(O_I)]
        -\sum_{\substack{\varnothing\ne J\subseteq I\\
                           \mathrm{incident\ sublists}}}
             \pm\mathcal H_{s,N}[c_N(V_N;O_J)T_N(O_{I\setminus J})]
         \bigg\|_{\rm TV}
       \le C_{s,d}a_N^{1/20}.                                      \tag{1}
 \end{aligned}
$$
The sign is the permutation to the stated order, with
the same conversion to field order on the whole word
as in Products §2. The mean $\mathsf n_N$ is the scalar
of Equations (14b). The estimate is valid on the unit
balls of finitely many smooth test norms, with constants
depending on the list and on the bound for $V_N$.
There is **no distance assumption on the reads of the
output**. In (1) the row multiplies the product without
new subtractions. The displayed incident terms supply
its subtractions.

## 2. Proof at the observing level

Do not apply Equations (18) with an overlapping
spectator. Instead use the identities of insertions
(13) and (18a) there prior to their expectations.
The sum inside (1) is precisely
$$
 \begin{aligned}
   &-\mathcal H_{s,N}[(G^{V_N}(f))^{\rm ren} T_N(O_I)]\\
   &\quad-\sum_{\substack{\varnothing\ne J\subseteq I\\
                            \mathrm{incident\ sublists}}}
          \pm\mathcal H_{s,N}[c_N^{(2)}(O_J)T_N(O_{I\setminus J})]\\
   &\quad-\big(\mathsf s(R^{V_N}(f))+\mathsf n_N(V_N;f)\big)
                         \mathcal H_{s,N}[T_N(O_I)] .               \tag{2}
 \end{aligned}
$$
The last line costs $C_{s,d}a_N^{1/20}$ by Equations
(14b) with the **empty** spectator and Limits (1).
This step does not bound an unsubtracted scalar.
The sign in the first two lines follows from subtracting
$G^{\rm ren}$ and adding $c_N^{(1)}$ in (18a).

For the first two lines take the extra label to be
$(G^{V_N})^{\rm ren}$ with its one-label scalar removed.
At a level $l$, let $M_{l,N}=a_l/a_N$ and
$\omega_l=M_{l,N}^{-1/20}$ as in Equations (14).
For a block containing this label and the fields $J$
write $w_J=\bar w+\sum_{\substack{i\in J\\\mathrm{fields}}}
(\Delta_i-4)$. The one-label bound of (14) and the
recursion of Breaking (17) give, per root, for its
array and projected coefficients,
$$
          C_{\epsilon,J} M_{0,l}^{w_J-4+\epsilon}\omega_l .          \tag{3}
$$
Precisely one input in every forcing partition carries
$\omega_{l+1}=L_{l+1}^{1/20}\omega_l$, where
$L_{l+1}=a_l/a_{l+1}$. The multiplier without readings
in these units is bounded by $C_jL_{l+1}^{-1}$ at
index $j$ by Products (6) and the argument of Breaking
(17). With the delays there the extra factor
$L_{l+1}^{1/20}$ and the fixed exponent loss leave
the bound $1/4$. In the upward recursion from lower
levels $i\le l$ use $\omega_i\le\omega_l$. This is
the application to general weight in the proof of
Equations (18). The scalars subtracted are just the
local parts of Products (8). Their remainders obey
$$
 \sum_{\substack{0\le l\le N\\\mathrm{levels}}}
       M_{0,l}^{-9/10}\omega_l
  =M_{0,N}^{-1/20}
    \sum_{\substack{0\le l\le N\\\mathrm{levels}}} M_{0,l}^{-17/20}
  \le \frac{M_{0,N}^{-1/20}}{1-3^{-17/20}}.                         \tag{4}
$$
At the fixed level $s$ retain the density instead of
integrating against a separated word. A coefficient
is a finite sum of products with one distinguished
block. Its contribution is bounded by (3) at $s$
or (4), times fixed site counts and Products (6)
for all its other blocks. The unmarked exponential,
exterior packing and vacuum bound are those used
in Limits (1), **before** any choice of bra. Scalar
terms still pending below $s$ have the same factor
by (3) at the finitely many lower levels. Thus in
the full exterior norm the density with these
subtractions has supremum at most $C_{s,d}\omega_s$.
The coefficients of the exponential change of
Translations are bounded at each fixed degree.
Applying it to the complementary sublist exactly
as in Equations (18) gives the first two lines
of (2) with this same bound. The extra draws are
probability kernels and the exterior maps at the
fixed levels are bounded. This proves (1) for
product profiles. The Fourier expansion on the
compact box in Limits §4 proves (1) for joint tests
after increasing the derivative order. This argument
only uses the admissibility and raw estimates
specified in Equations, including its correction
to the failed-plaquette price.

## 3. The measured variation

Keep the graph $W$ and history $A$ of Weak graph.
For a test $Y(W,A)$ of norm at most one including
its selected centered output slots write $u_Y$
for its full pullback. For use with Equations
(16) write it in centered coordinates after taking
the conditional expectation at fixed original links.
The coefficient of each such word is a bounded Borel
function at fixed cutoff. Apply Equations (17) with
$$
                  E=T_N(O_I)(\Phi)\,u_Y .                         \tag{5}
$$
Use the ordinary Grassmann Leibniz rule on this
ordered product, including the two-deletion cross
terms. In particular the second derivative is
never replaced by a derivation. Use Weak graph
(1) for the derivative on $u_Y$. The product rule
with the smooth physical stencil is valid by
that identity. The algebraic deletion identities
are pointwise in the link coefficients and extend
to (5) by linearity. Equivalently first take smooth
approximants at fixed regulator in the finitely
many link coefficients of $u_Y$, then take their
Haar $L^1$ limit using the smooth adjoint expression.
This proves (17) with the full variation on (5).

Let $\mathcal H^W_{s,N}$ denote the preceding output
with $W$ also kept. The norm in (1) with this replacement
satisfies the same estimate. In fact Graph (1) applies
to the completed terms, Weak graph (2) applies to
the row, and both give the same tensor factor $W_*H$
with $H$ product probability Haar. For the nonscalar
parts of $c_N$ the polynomial bound in Graph (2) follows
from Products (6) for $c_N^{(1)}$ and (3) at $l=N$
for $c_N^{(2)}$. Their numerical terms cost at most
a fixed power by Products (8), (12), (3) and summation
over the site counts, with Translations bounded on
the tests. Thus one may use the arbitrary powers in
the graph estimates also on these individual summands.
Tensoring with $W_*H$ preserves variation. Taking
the supremum over $Y$ gives the measured version of
(1), and (5) replaces the third term by the exact
variation of the whole measured product.

Consequently for $V_N$ the projections of a fixed
null field of Null §2 the sum of this variation
and all the incident terms has a limit in variation
at fixed period on every stabilized fixed graph.
It equals the completed insertion minus its
mean times the product. This follows from Limits
§2, Graph §4 and the convergence of the finite
coordinates and the mean in Null §2. The same
formulas apply to a bounded converging choice of
coordinates in the moving spaces. For the prescribed
local tests the subsequent period limit and its
box bound follow from Limits (8) on these two
completed expressions. The error in (1) is used
only at fixed period.

This treats also the empty physical list. In that
case the whole variation on $u_Y$ alone has the
stated limit with no incident physical terms.
At nonempty degree the result retains the whole
sum. It does not separate a growing row into its
two bare components or identify the variation
of the history by itself beside coincident fields.
The fixed-output estimate is for centered slots.
A new system of elementary rows with microscopic
transport paths cannot be inserted by treating
its columns as bounded functions of $W,A$.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
