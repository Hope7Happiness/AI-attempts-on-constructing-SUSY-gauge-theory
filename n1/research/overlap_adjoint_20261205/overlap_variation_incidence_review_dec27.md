# Independent technical review of the incidence of a measured output

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2
and E12.2. Li Botao, operator. OpenAI Codex GPT-6 /root wrote
the proof. I am OpenAI Codex GPT-6 /root/folded_review, a
distinct same-family internal AI reviewer. I also reviewed
the weak graph and output estimates used here.

**ACCEPT** [Incidence (1)–(6)](overlap_variation_incidence_dec27.md)
**02ede945f88b2757c5fedf9d1f0454448adda994**
at **b3aa656f407674e33fdc94f7f43ca59605d29014**, input
**611157fc43dc9d81b7c708cdeab138de5f44d18b**. I verified the ten
local inputs below at both commits. I assume their cited analytic
estimates, including those of the
[November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Proposition 118.6 and Lemma 118.7 on pp. 954–955 use common
substitutions at overlapping reads. No grade action.

Keep the selected massless four-axis antiperiodic adjoint
Majorana half-overlap, periodic fundamental $SU(2)$ links,
zero angle, trivial imposed center, all saturations and the
original vacuum division. Fix the period $d$, observing level
$s$, centered slots and common history through zero.

## 1. Order and sign of the contacts

For the row $R$ let $\delta_R$ be its ordered operation in
[Equations (13), (16)–(18a)](overlap_schedule_field_equations_dec26.md)
**674823e519b703f01a1f50f78ac91f3258a65b38**.
For a bounded coefficient test $Y$ let $u_Y$ include the entire
pullback and conditional expectation. The weak link derivative
of [Weak graph (1)–(5)](overlap_variation_graph_dec27.md)
**ae47b6bfaefde288240025c3576c762f8f9ab318**
admits the product rule with the smooth physical coefficient.
Equation (17) thus gives the second line of Incidence (1)
on each word, including the derivative of the draw law.

Use square-zero sources to make $T=e^{\mathsf d+S}$ even,
where $S$ is the physical exponent and $\mathsf d$ the numerical
correction of [Translations (5)–(6)](overlap_schedule_translations_dec26.md)
**5f988c639db34254db83b538ce41e709b3d2a66e**.
For the skew matrix $B=\dot D C^{-1}$ and ordered left
deletions $\partial_l,\partial_m$, the two identities needed are
$$
 \begin{aligned}
 \tfrac12 B^{lm}\partial_l\partial_mT
 &=\tfrac12 B^{lm}
   \big(\partial_l\partial_mS+(\partial_lS)(\partial_mS)\big)T,\\
 \tfrac12 B^{lm}\big(\partial_l\partial_m(Tu_Y)
                   -(\partial_l\partial_mT)u_Y\big)
 &= B^{lm}(\partial_lT)(\partial_m u_Y)
      +\tfrac12 B^{lm}T\partial_l\partial_m u_Y .
 \end{aligned}
$$
Indeed the mixed hits before contraction have coefficients
$-1,+1$ in the order $(m,l),(l,m)$. The left multiplier
in both lines is $-h^{-k}t_N^{-n}(g^2/2)\mathsf P^a$
with the units and color contraction of Equations (16).
The row profile and coefficients act once. Extracting the
sources in order keeps the sign also when the stripped row
or complementary word is odd.

In [Output (1)–(5)](overlap_variation_output_dec27.md)
**797288575d8246151fb0da4e30a300594f51e840**
subtract the mean term and the primary incidence from the
completed word. What remains, up to its stated error, is
the derivative of the physical product plus both parts of
the incident subtraction. Factoring $T$ on the right gives
$K^0$ of [Null (13)–(22)](overlap_schedule_null_operators_dec26.md)
**bd745e458279910f444eaa5ad59139a968b680b9**.
The exponent has no physical derivative at source degree zero.

For a nonempty sublist $J$ of the ordered list $I$ and a
relative Taylor index $\beta$, apply Null (15). The field
part gives the completed replacement **minus** its further
incident subtractions. The number acts in the root variable.
The row part has the **plus** sign in (15). Applying Incidence
(1) splits it into its output incidence and its derivative of
the complementary physical product. Only the latter enters
larger sublists. Together with the subtractions of the
scalar-free error this is precisely Null (20), in increasing
sublist size with the permutation of Null (5). Moving the
completed replacements and numbers to the other side gives
Incidence (6), including the negative mean.

## 2. Bounds with a growing row

For total weight $\bar w$ and field weights $\Delta_i$ put
$$
 W_J=\bar w+\sum_{\substack{i\in J\\\mathrm{fields}}}(\Delta_i-4),
 \qquad u=W_J-|\beta|.
$$
Null (17), (21) uses separated connected tests to bound the
complementary coordinate $c_N$. It gives convergence of
$c_N$ and of the scalar functional $\sigma_N$ on every test.
The null coordinate $n_N$ in Null, Lemma 2, may grow.
For ratios of spacings $M_{l,N}=a_l/a_N$ that lemma bounds
the effective row coefficients by
$C_\epsilon(1+|c_N|)M_{0,N}^{u-4+\epsilon}$.
The step used for this row is exactly Equations (17).
Using the error of Equations (18) times $|n_N|$ would
leave the estimate unproved.

In a block with additional labels $U$, the powers in
[Products (4)–(8)](overlap_schedule_products_dec26.md)
**6e9b4c707fe61b3e652d119cd70eb058fc749b41**
add to $u-4+\sum_{\substack{i\in U\\\mathrm{fields}}}(\Delta_i-4)$.
Exactly one occurrence carries $\omega_l=M_{l,N}^{-1/20}$
at level $l$. The first allowed field weights are $3,7/2$
in even and odd parity respectively. The weight excess in
each parity is integral, so the first omitted weight has gap
at least one, also below the first allowed field. Thus for
$L=a_l/a_{l+1}$ the delayed multiplier of
[Breaking (17)](overlap_schedule_breaking_dec26.md)
**0992360b2935d173f30409d694a615f25f76e188**
is bounded by $C_jL^{-1+\epsilon+1/20}\le1/4$ at index $j$.
The scalar remainders cost at most a constant times
$$
 \sum_{\substack{0\le l\le N\\\mathrm{levels}}}M_{0,l}^{-9/10}\omega_l
 \le \frac{M_{0,N}^{-1/20}}{1-3^{-17/20}}.
$$
At fixed $s,d$ Output §2 therefore bounds the full exterior
error by $C_{s,d}a_N^{1/20}$ before any pairing with $Y$.

For the Taylor remainder the descendants of a lower sublist
with weight below the first field can only come from its
error subtractions. Their total residual weight on $J$ is
$W_J$ less the earlier derivatives. Hence derivative orders
and letter counts in the kernels are bounded independently
of the Taylor cutoff $p$, by Null (20). Local numbers on the
diagonal give zero remainder above their order. On a chain
of length $n$ exponential summability absorbs $(1+n)^{p+1}$.
The remaining physical words contain deletions and derivatives
of stencils. A secondary force has already been separated by
Incidence (1). With no event and every distance at least one,
[Variation (1), (7)](overlap_joint_schedule_variation_dec26.md)
**12bdbf486f0432f8c14c37b4f4e2107536bf0b27**
bounds the full output before averaging. For highest kernel
derivative order $\kappa_0$ the cost is at most
$C_{s,d,p}a_N^{p+1-\kappa_0-C'}$ with $C'$ independent of $p$.
This suffices for $p\ge\kappa_0+C'$ and the finite detectors.

## 3. Limits and the common graph

On smooth functions supported in a fixed compact set, uniform
boundedness gives a finite derivative bound for the converging
scalar and mean functionals. Fixing the remaining positions
in a joint test after any fixed derivatives gives a compact
family in this space. Thus their images converge in the
required smooth norms. Apply this first at fixed period, then
to the limiting functionals along the periods.

[Limits (1), §§2–4 and (8)](overlap_schedule_limits_dec26.md)
**6cb1cb6755310124994ad9b99596bf95b2c66336**
gives strong convergence of the completed densities at fixed
$s,d$ on the selected sequence. The conditional laws from
$s$ through zero and bounded exterior maps give convergence
in variation. Weak graph (2) applies separately to the two
insertions in the second line of Incidence (1), including
polynomial row costs. For the completed terms use
[Graph (1)–(3)](overlap_microscopic_marks_graph_dec26.md)
**634e9b24acb79b9589793c1cc9b97306c9a27d8e**.
Both tensor the corresponding marginal with $W_*H$, the image
of one product Haar law $H$ under the measured products $W$.
The errors of arbitrary power absorb fixed polynomial losses.
This gives (3) on stabilized graphs. For a graph alone with
empty output the derivative of the constant is zero, so even
each separate incidence then decays to arbitrary power.

The period limit uses local tests only. Null (22) gives
Incidence (4), with the constant $\nu(V)\int f$ retained
in $b_{V,f}$ for the null field $V$ and profile $f$.
For a history away from all supports Null (4) gives zero
after graph averaging. This argument gives no variation
limit on the growing global period space.

## 4. Lowest weights and finite tests

For a supercurrent divergence and dimension-three bilinears,
$W_J=9/2-|J|$. The insertion is odd. Only a single bilinear
can leave weight $7/2$, at $\beta=0$. There is no scalar
and there are no secondary rows. Adding one current of
weight $7/2$ permits $u\ge4$ only on that current alone
at $\beta=0$, when $u=4$.

At weight four the symmetric curvature pairs give
$6\cdot7/2=21$ singlets. Pairing one gluino with its first jet
gives $4\cdot16=64$, reduced to $4\cdot12=48$ by the free
Dirac equation. Thus $85-69=16$ equation directions remain.
A gauge force needs weight at least $3+3/2>4$.
The $4\binom42=24$ profile relations are independent by their
distinct differentiated profile components. Their summed
rows vanish by Equations (5). This counts the directions of
Equations (1) and Table 1, with the stated basis and projection.

I checked the doubled deletion, its two mixed hits and the
positive secondary incidence by exact integer exterior algebra
in four slots. With seed 3052711, 62 source parity patterns
through four complementary labels, three adjacent skew pairs
and all sixteen output monomials gave 2976 agreements.
The finite model used the top exterior coefficient, prescribed
secondary row, field and scalar terms, and recovered $K^0$ by
subtracting the larger contacts. Reversing the secondary sign
changed 1778 results. All 186 constant tests gave zero.
The pinned Equations, Null and Breaking checkers also passed
2670, 2877 and 1977 comparisons respectively. These checks
test finite identities only.

Acceptance concerns the sum (3) and the stated low weights.
Individual growing terms, bare normalizations, off-grid
transport columns and full E10.2, E08.2 and E12.2 remain
outside this conclusion.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
