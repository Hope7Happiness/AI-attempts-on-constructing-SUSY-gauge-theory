# Rooted bounds with one response removed on the original product

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E07.2, E08.2, E10.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 28 December 2026 UTC.
Input **e7db1f6d2b0de9b82d78787e7297ec7be25505a0**.

Keep the fitted massless SU(2) adjoint Majorana half-overlap, four
antiperiodic spin axes, periodic gauge links, fixed smooth collar and
orientation, zero angle, trivial imposed center, positive exponent,
all saturations and one original signed vacuum division. Use the
almost-every-coupling and zero-energy selections of the increasing
schedule. Take the cutoff limit at fixed selected period before the
period limit. Assume the hypotheses of the cited adjoint results,
including [November](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
blob **693327be07b624cd7c98344da10f6c6bab533fbb**, §§7–16 and
118–120, in particular Proposition 118.6 and Lemma 118.7, pp. 954–955.

* [Registry §§1–3](overlap_collision_registry_dec28.md)
  **83d1e2117f7a077d4a060be1e04f6446dfe6a533**.
* [Pairs (2), (4)–(7)](overlap_local_pairs_dec28.md)
  **5ef2d39173643b9b93c1ed3a5336e2309d5cf2f3**.
* [Graph §§1–2](overlap_local_pair_graph_dec28.md)
  **d4a822ddc90f02618319e2c82b346e1d887d2099**.
* [Insertions §§1–3](overlap_hybrid_insertions_dec28.md)
  **974301ecf432123d82985cc23e99df681997397c**.
* [Six (1) and §§2–4](overlap_local_equation_six_dec28.md)
  **6935fe8d0bd0b785795ed6de11901e2427cea8b2**.
* [Amplitudes §§1–4](overlap_hybrid_amplitudes_dec28.md)
  **78e74ec49f99385db825301a6f38ec4541dc3b61**.
* [Products §§1–4](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Mixed (2)–(4)](overlap_breaking_multiple_products_dec28.md)
  **e601c272cdd860351a63a6103559cb2939bde2b9**.
* [Expansion (1)–(3)](overlap_breaking_multiple_rows_dec28.md)
  **48920715959bb98c7ecb04967ebad418c799a75e**.
* [Action (2)](overlap_reconstruction_release_dec27.md)
  **11b7924b4e19107648f7b350fa9fd15cd46f6103**.
* [Local §2](overlap_joint_schedule_local_dec26.md)
  **b2fa9955f2a05b98345fa2e6112b989148dfae21**.
* [Count §1](overlap_cubic_count_dec28.md)
  **754ab821fb82ba63845a55dbcbf29566f809fd5d**.
* [Step (3)–(4)](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.
* [Joint raw §§1–2](../overlap_e10_original_physical_bilinears_source_release_dec29/E10-2-one-nonlocal-equation-all-local-equation-ordinary-and-coincident-six-bilinears-raw-dec28.md)
  **3b05ba402e3bd45b93a64a77e2f83fa064f072ff**.
* [Smooth §§1–3 and §6](../overlap_e10_original_physical_bilinears_source_release_dec29/E10-2-colliding-physical-six-bilinears-smooth-component-release-original-Products-source-dec28.md)
  **32e97655c97bc49a0555b92dac3c522842375112**.
* [Velocity §§1–2 and §4](../e10_local_polynomial_typed_contact_recursion_20261228/E10-2-one-local-equation-arbitrary-finite-weight3-physical-bilinears-mixed-scalar-induction-dec28.md)
  **5e777356564f9cf9632d3426afe5f270fd830f9a**.
* [Held first step](../e10_local_polynomial_typed_contact_recursion_20261228/E10-2-actual-held-local-Borel-h-arbitrary-fixed-weight-first-push-dec28.md)
  **6267414f811fc0584838bb44f8728b49189443eb**.

## 1. Two estimates with different uses

Use Registry. First take its local polynomial $X$ without
extra observations. For a nonempty subset let $u$ be zero
or one according as $U$ is absent or present, $k$ the number
of $B$ positions, $h,j$ the equation and ordinary counts,
$n=h+j$. Let $G_s$ denote a connected increment with scalar
extractions removed and $W_s$ the new scalar exponent on
arrival at $s$, including starting terms once. Keep the
weighted support and slot norms at the original order,
with the extra endpoint reserves of Pairs. The bounds
are **per anchor**, before counting positions of that anchor.
Use the full position tests of Products and Smooth, with
fixed orders at least those of Products §1 and a derivative
in each of two incident arguments for Six. Any profile
derivative specified before the source calculation counts
on the given test. Equivalently in the current column
allow one more derivative in the original argument.

For $t\le s\le N$, for every $\epsilon>0$, both costs
are bounded by the indicated entry times $C_\epsilon M^\epsilon$.
At $N$ use raw powers in the initial estimate, including
terms paid on a first integration, as specified below.
$$
\begin{array}{c|c|c}
 & n=0 & n>0\\ \hline
 u=0 & m_s^{-k} & M^{-n-j}m_s^{-k-n/2}\\
 u=1 & m_s^{1/2-k} & M^{1-n-j}m_s^{-k-(n+1)/2}
\end{array}                                                        \tag{1}
$$
A scalar requires $u+n$ even. Use the full centered
coefficient, including the adjoints of Pairs §2, in (1).

There is a stronger estimate. Use the degree with **one
local equation and no local ordinary**, suppressing its
output multiplication before any integration. Keep the
negative field of Registry (1). Then for $u=1$ one can use
$$
                    M^{-1}m_s^{-k}                                \tag{2}
$$
in place of the entry in (1), with the same loss.
This version gives the *actual vacuum* in this degree:
the omitted multiplication has a factor of the external
output source on every draw. It is not omitted when using
(1) on a general observation.

## 2. The full bound

We give details of the extension of Joint raw (1)
to the signed negative entry, the other rows of
Registry and the required profile norms. For an
unchanged pure physical subset use Products (6) and
Mixed (4). For clarity these give the following more
precise bound for $n=0$,
$$
                  C_\epsilon m_s^{u/2-k+\epsilon},                \tag{3}
$$
allowing the fixed physical coordinate factors.
For a difference use Mixed (4) and drop its gain.
For $O(V_N)$ in Expansion (3) use Products (6)
at $9/2$ with the same physical sublist.
For a projected current use dimension $7/2$ on
the already differentiated profile. At scale $s$
the difference on the input profile can cost
$C(1+b_s)^C m_s$ in passing to the scaled test
norm, where $b_s$ is the block parameter of Products.
In fact the two shifted arguments are within one
fine spacing and the fundamental theorem of calculus
charges one derivative of the profile there.
An additional fixed enlargement at this spacing is
allowed in the test hull. The same bound holds up to
the prescribed derivative orders by taking one extra
derivative initially. The power of the current before
this cost is $-1/2-k$. Factors polynomial in $b_s$
fit a smaller loss at $s$. Use the bounded physical
coordinates in Expansion at fixed detector and period.
A factor with the arbitrarily slow growth of Amplitudes
can also be carried separately if using such a vector.
There is no loss depending on $N$ needed in (3) for
the original bounded physical fields. For a starting
$L_i$ the signed compact estimate of Registry applies.
In particular the correction is used once, as part of
this completed input.

At the first push use the whole combined prescription
as in Pairs §2. A local direct shift costs
$M^{-3/2}$ or $M^{-5/2}$ for equation or ordinary.
The same powers apply to elementary letters and to the
individual terms in the left list, and add on a scalar
pair. An active $B$ starts at $M^{-1}$, before the
additional shifts. Its slots are on its own site.
A shifted $L_i$ starts with $M^{-1/2}$ and the one
true shift, with the same assigned site. For $U$
start with $M^{1/2}$ and the actual grouped kernels,
including the linear and force terms. A direct hit
fixes its measured position to the incident slot.
The grouped chains of Pairs §3 cost no new volume
for any of these tied positions. Registry (1)
has raw size $M^{-1}$ with the indicated loss by
Six (4) and Amplitudes §4. This equals $M^{1/2}$
times the one equation price. All these counts
are before absolute summation of independent roots,
which on the initial step have only the fixed
delayed ratio's child count per parent.

Use the true joint list of prescribed Borel columns
at these sites, with the shared fine-link protectors.
The change of variables and bounded tests are those
of Pairs §3 and Held first step. A position derivative
acts only on the external smooth argument. There is
no derivative of a rank convention, gauge choice or
tuple decision. Original force and exceptional
estimates retain their weights, with the same
failure charged only at its actual incidences.
The new passive pair is an ordinary centered word
on this same first step. Keep the full profiles
on their covers, including the diagonal profile of
the negative term. Its profile is a pullback by
the diagonal in the two arguments. A derivative
of order $l$ there uses only derivatives of total
order $l$ on those arguments. Thus the first bound
uses the original complete test norm also on that
entry. A fixed power of the first ratio and the
slot weights can be spent from the loss by Step.

For later steps use the rooted joins of Products (7),
with the actual fixed number of factors, and linear
transport of Local §2 with child counts. A nonempty
even block costs at most $L$ and an odd one at most
$L^{1/2}$ per linear step of ratio $L$, apart from
the pre-ratio constants. When $n>0$ these powers
are bounded by $L^{k+(n+u)/2}$. In the only case
where the exponent is less than one the block is
odd. At a join the exponents $k+(n+u)/2$ add.
If the vertex bearing $U$ first joins an elementary
component, its earlier physical bound uses $m_s^{1/2}$
instead of $M m_s^{-1/2}$, gaining $m_s/M\le1$.
All elementary powers multiply. At a scalar extraction
the last single step may spend one more ratio.
There are boundedly many joins and only a fixed
power of $1+N$ possible choices of their levels.
Count §1 pays for the pre-ratio products on every
linear interval. Applying the smaller losses before
summing gives (1). This argument includes arbitrarily
many fixed repeated and coinciding insertions.
No power estimate on a single open slot replaces a
signed physical singleton estimate.

## 3. The degree with a single equation

Here drop its output multiplication. Consider first
$u=1,k=0$. No equation hit is possible except the
single shifted $U$. There is no independent measured
letter or equation square in this degree. The
nonscalar incoming array is the whole direct
single hit minus (1) of Registry. Six (3)–(4)
give size $C_\epsilon M^{-1+\epsilon}$ at
every step, since its factor $a$ multiplies
$Q_s-\mathcal D_s[r_s]$ in that proof.
This is the estimate for the *difference
propagated from the raw end*. It uses the fixed six
readings, with no field subtraction on later steps.
It also bounds each newly extracted scalar, by the
one-input bound with at most a single extra
ratio. The initial scalar and the first
integration use the raw direct price and the
first-push estimate of Six §2. An earlier scalar
is already factored and cannot join another block.

This use of Six requires both full child sums and
the displacement argument of its zero-reading proof.
For the higher position test orders here, use its
bound on the weaker test requirement at two
arguments. On a hull of size $1+l$ the test minus
its constant restriction has the ratio gain
$C(1+l)\rho_{s+1}/\rho_s$ there, with
$\rho_s=b_s^2a_s$. For every extra nonzero
derivative on a child, its weight ratio supplies
at least this one power apart from the hull
factor. Only the undifferentiated constant test
enters its weight-three projection. The two
argument positions and the lifted diagonal remain
those of Six. In particular a fixed sharp
restriction on the measured slot before this
projection would not follow from this argument.

Now let $k\ge1$. The $u=0,n=1$ bound in (1)
is $M^{-1}m_s^{-k-1/2}$, including a direct
shift on an active $B$. At a joining step where
$U$ and the equation are in different inputs,
multiplying this bound by (3) on the physical
side and including any other $B$ inputs gives
$M^{-1}m_s^{-k}$ up to losses. If they are
together in a proper input, use (2) on that
input by induction and (3) on the other inputs.
The same powers result. The bare product on the
first step has size $M^{-1-k}$, also for
the direct shift of $L_i$ and for a shift on a
$B$ outside $L_i$. Its sign and occurrence
are those of the actual compact roster.

After the last join at scale $r\ge s$ the
nonconstant block is even. Its transport costs
at most $m_r/m_s$ besides pre-ratio constants.
Hence its bound at $s$ is
$$
              M^{-1}m_s^{-k}(m_r/m_s)^{1-k}.
$$
The ratio power is nonpositive, with the level count
retained at equality. This proves (2), including on
a new number by the same endpoint argument. It is
the high estimate of Velocity (H) here for the
direct-shift polynomial with the full six-component
entry removed. No extra low coefficient is required
on a collision of weight $3-k\le2$.

For a restriction to profiles localized at $s$
apply these bounds to the full inputs with those
smooth profiles in place. In particular the
displaced argument and the physical one can
have different profiles. The complete derivative
bound of Smooth §6 applies when all arguments
in the block stop at $s$ and the others are
parameters. The available scale weights down
to that cut absorb derivatives of the smooth
bumps up to endpoint polynomials. One must
retain their derivatives in the numerically
subtracted terms as well. We next treat those
terms separately.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
