# The terms hitting an overlapping measurement in the separate field equations

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **611157fc43dc9d81b7c708cdeab138de5f44d18b**.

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
* [Variation (1), (7)](overlap_joint_schedule_variation_dec26.md)
  **12bdbf486f0432f8c14c37b4f4e2107536bf0b27**.
* [Output (1)–(5)](overlap_variation_output_dec27.md)
  **797288575d8246151fb0da4e30a300594f51e840**.

## 1. Extracting the terms before taking a limit

Fix the complement, bases of rows and projection $V_N$ of a null
field $V$ of total weight $\bar w$ in Null §2. Use the same reference
levels, sublists, translation scalars, signs and profiles as there.
Keep the whole centered output at fixed level $s$ and period $d$,
its history $A$ down to zero, and the shared graph $W$ of Weak graph.
Let $u_Y$ be the pullback of a bounded Borel coefficient test
$Y(W,A)$ including the choice of exterior slots as in Output (5).

Use $T=T_N(e^{O(\eta)})$ with independent square-zero sources of
the corresponding parities in front of the fields. Thus $T$ is even.
For a row $R$ of Equations (13) or Null (15) let $\delta_R$ be its
operation (16) of Equations including its profile and coefficients.
In the following proof write the contact with the output as
$$
 \begin{aligned}
  \mathcal I_N(R,T;Y)
  &=\omega_{d,N}\big(\delta_R[T u_Y]-(\delta_R T)u_Y\big)\\
  &=\omega_{d,N}\big((R\,T-\delta_R T)u_Y\big).
 \end{aligned}                                                     \tag{1}
$$
Use multilinearity for a joint profile and take source coefficients
in the prescribed order. The second equality follows from the exact
Equations (17) and Weak graph (1). In particular no estimate for a
renormalized field has been used in (1).

For one gluino deletion or a link derivative, only the derivative on
$u_Y$ survives in the first line, with $T$ on its left after the
coefficient of the operation. For the double deletion write $B=\dot
D C^{-1}$, the antisymmetric matrix of Equations (3) for the varied
link. Write its entries as $B^{lm}$ to pair with the two left
deletions $\partial_l,\partial_m$ of the centered coordinates.
Expanding from the rightmost derivative gives
$$
 \begin{aligned}
 \partial_l\partial_m(Tu_Y)
  &=(\partial_l\partial_m T)u_Y
    -(\partial_m T)(\partial_l u_Y)
    +(\partial_l T)(\partial_m u_Y)+T\partial_l\partial_m u_Y,\\
 \tfrac12 B^{lm}\big(\partial_l\partial_m(Tu_Y)
                          -(\partial_l\partial_m T)u_Y\big)
  &=B^{lm}(\partial_l T)(\partial_m u_Y)
    +\tfrac12 B^{lm}T\partial_l\partial_m u_Y .                     \tag{2}
 \end{aligned}
$$
Multiply on the left by the full factor of the last term in the
gauge row in Equations (16), with its minus sign and with the
factor $1/2$ in (2) counted only once. In particular (1) includes
a term on two different words. A link derivative on the output
acts on the whole conditional expectation including the draw law.

Let $I$ be the ordered field list, $h$ its joint test including the
position $x_0$ of $V$, and $T_N(O_I)$ its completed product.
For nonempty $J\subseteq I$ use
$$
  W_J=\bar w+\sum_{\substack{i\in J\\\mathrm{fields}}}(\Delta_i-4),
  \qquad
  h_{J,\beta}=\left.\partial_\xi^\beta h\right|_{\xi=0},\qquad
  \xi_i=x_i-x_0\quad(i\in J)
$$
as in Null (5), (6). Construct $K(J)$ by Null (20) on these fields
alone. Use its Taylor coefficients $K(J)^\beta$ of (19). Write
$R_N(J,\beta)$ for **exactly** the row in (15) of Null for that
coefficient, including its sign there. All choices for this step
are made without using the output.

**Claim.** For any sufficiently large fixed Taylor order $p$, the
following sum of output contacts converges as a coefficient measure
in total variation at fixed $s,d$ on every stabilized graph,
$$
 \begin{aligned}
  &\mathcal I_N(R^{V_N},T_N(O_I);Y)(h)\\
  &\quad+
    \sum_{\substack{\varnothing\ne J\subseteq I\\\mathrm{incident\ sublists}}}
    \ \sum_{\substack{|\beta|\le p\\\mathrm{relative\ Taylor\ indices}}}
     \pm\mathcal I_N(R_N(J,\beta),T_N(O_{I\setminus J});Y)(h_{J,\beta}).
                                                                    \tag{3}
 \end{aligned}
$$
The sign is that of the corresponding term of Null (5), with the
sources moved as there. After the selected period limit on the
local tests of Limits (8), write $Z[\eta;Y]$ for the completed
functional of Null (2) with this measurement. In source notation
the limit of (3) is the corresponding coefficient of
$$
         \mathfrak D_{V,f}Z[\eta;Y]
         =(\partial_{\xi_{V,f}}-\partial_{X_{V,f}}-b_{V,f})Z[\eta;Y].
                                                                    \tag{4}
$$
The profile $f$ is the first factor of $h$ for product tests.
The vector field $X_{V,f}$ and number $b_{V,f}$ are those of
Null (22), including its constant term $\nu(V)\int f$.
The assertion on joint tests follows by continuity.
No common support condition relates the measurement and the list.

## 2. Proof with the full output

First leave out $W$, retaining the full output and history.
In Output (1) substitute (1) here for the expectation of the
row times the product. This leaves the first line of (3)
and the terms with $\delta_{R^{V_N}}T$ and the incident
$c_N(V_N;O_J)$ of Equations (18).
They are precisely $K^0(J)$ times the complementary product
in Null (20). Indeed $\delta_R T$ factors on the right by
$T=e^{\mathsf d+S}$ as in Null, Lemma 1. The coefficient on
the left contains the two hits on the exponent as well as
$\delta_R S$. There is no derivative of the output left in it.

Apply Null (19) in order of increasing $|J|$. Write
$u=W_J-|\beta|$. For each Taylor coefficient the exact decomposition
is
$$
 K(J)^\beta=O_N(c_N(J,\beta))+R_N(J,\beta)+E_N+\sigma_N(J,\beta).
                                                                    \tag{5}
$$
Here $c_N(J,\beta)$ is the coordinate in the complement and
$\sigma_N(J,\beta)$ the scalar functional of Null (15). They
are distinct from the incident subtraction of Equations (18).
Apply Null (21) with the separated detectors there. It gives
boundedness and convergence of these coordinates and convergence
on every test of the scalar functional, in the stated order of
limits. Nothing about (3) was assumed to obtain this input.

Multiply (5) by $T_N(O_{I\setminus J})$ and the measured word.

* The field term gives the completed product with label $c_N(J,\beta)$
  minus the same further incident subtractions as in Null, Lemma 3.
  This is the identity of insertions Equations (18a).
* For the row use (1). The derivative on the physical product
  gives the ordinary terms on nonempty further sublists in
  Null (14). What remains is the term of the second line of (3)
  for $J,\beta$. In particular the coefficient of the row may cost
  $C_\epsilon M_{0,N}^{u-4+\epsilon}$, where $M_{l,N}=a_l/a_N$.
  The potentially large null coordinate of Null (15) never
  multiplies an error from Equations (18).
* For the scalar use $\sigma_N(J,\beta)$ on $x_0$ with the other
  positions fixed.
* For the scalar-free $E_N$ use the subtractions of Null, Lemma 3.
  To verify the error with the present observation, use Null (16)
  at level $l$ with the bounded $c_N(J,\beta)$. The one occurrence
  costs $C_\epsilon M_{0,l}^{u-4+\epsilon}\omega_l$,
  $\omega_l=M_{l,N}^{-1/20}$. With further labels $U$ in its block,
  replace $u$ by $u+\sum_{\substack{i\in U\\\mathrm{fields}}}
  (\Delta_i-4)$ in this bound by Output (3). The gap to the first
  unremoved weight is at least one even if there is no field to
  subtract, by the parity calculation of Null, Lemma 3. Thus the
  contraction estimate there with the extra ratio
  $\omega_{l+1}/\omega_l$ and the geometric sum of Output (4)
  apply. Retaining the density at $s$ as in Output §2 gives a
  bound $C_{s,d}a_N^{1/20}$ in the whole exterior norm after
  all of these subtractions. This estimate precedes testing with
  $Y$. The subtractions themselves enter the larger sublists
  with their signs from Null, Lemma 3.

These further insertions give exactly the proper-subset sum
of Null (20), since the additional terms in (3) have already
been removed. This proves the induction for every nonempty
sublist without changing any physical contact.

For precision about the Taylor cutoff, use $p$ large enough for
the detectors of Null §3 and for the fixed output. The orders of
derivatives in the kernels and the number of letters are bounded
independently of $p$ by the induction following Null (20).
For a kernel on a chain of length $n$ the Taylor remainder after
the derivatives of order at most $\kappa_0$ costs
$C_p a_N^{p+1-\kappa_0}(1+n)^{p+1}$ against exponential decay.
The extra local numbers on the diagonal have zero remainder once
$p$ exceeds their derivative order. For every remaining original
word, apply Variation (1) before integrating any output slot.
Its distances are at least one. Together with the fixed number
of site sums, output column estimates and stencil factors this
costs at most $C_{s,d,p} a_N^{-C'}$ with $C'$ independent of $p$.
All forces in a secondary row are used through (1). The undecoupled
Taylor kernels $K(J)$ consist of the physical deletions, derivatives
on stencils and contact subtractions. A differentiated face is
unnecessary in this remainder estimate. Take $p\ge\kappa_0+C'$.

Consequently (3) differs, by at most $C_{s,d}a_N^{1/20}\|Y\|_\infty$
on bounded sets of the required test norms, from
$$
 \begin{aligned}
 &\omega_{d,N}\big(T_N(V_NO_I)(h)\,u_Y\big)
    -\omega_{d,N}\big(T_N(O_I)(\mathsf n_N(V_N;\cdot)(h))\,u_Y\big)\\
 &-\sum_{\substack{\varnothing\ne J\subseteq I\\\mathrm{incident\ sublists}}}
   \ \sum_{\substack{|\beta|\le p\\\mathrm{relative\ Taylor\ indices}}}
    \pm\Big[
    \omega_{d,N}\big(T_N(O(c_N(J,\beta))O_{I\setminus J})(h_{J,\beta})\,u_Y\big)\\
 &\hspace{39mm}
   +\omega_{d,N}\big(T_N(O_{I\setminus J})
             (\sigma_N(J,\beta)(h_{J,\beta}))\,u_Y\big)\Big].
                                                                    \tag{6}
 \end{aligned}
$$
The mean functional in the first line acts on $x_0$.
The two scalar operations in (6) have bounded order on fixed
compact sets by uniform boundedness, first at fixed period and
then for the limiting scalar operations along the periods.
Their convergence is uniform on compact sets of test functions,
in particular on the families obtained by fixing the other
positions and taking any fixed number of derivatives there.
This gives convergence of the resulting profiles in each
required smooth norm. Limits (1) and §2, with the joint expansion
of §4, now give convergence of (6) in the output norm.
Null (21)–(22) and Limits (8) give (4) on local tests in the
subsequent period limit. If $|\beta|>W_J$, both limiting terms
on that sublist are zero. A larger Taylor cutoff gives the
same (4) by Null §3.

## 3. The shared graph and the first weights

For each term of (3) use the second line of (1). The row and
the derivative of the physical product have the independent
Haar replacement of Weak graph (2). This applies before any
cancellation. The coefficients of the rows have the polynomial
bound following (5), and the number of original stencils,
derivatives, chains and site sums per term has the fixed-order
bounds used in Weak graph §2. For (6) apply Graph (1) to
the completed terms with their bounded coordinates and scalar
profiles. The common graph law is $W_*H$ with $H$ product
probability Haar on the bonds. These replacements cost
$C_{s,d,P}a_N^P$ for every fixed $P>0$ and tensoring with
$W_*H$ preserves variation. This proves the assertion including
the graph. Its period statement uses the stabilized local
geometry and the local reads of Limits §4. With only a graph,
the graph-free derivative of the constant is zero in each (1).
Every individual term of (3) then vanishes to arbitrary power.
For a centered history away from all the supports the limiting
expression (4) vanishes by Null (4), after averaging the graph.

Only sublists with $W_J-|\beta|\ge4$ can give a second row.
Indeed there is no null direction below four by Null (15).
For a supercurrent divergence and any list consisting solely
of dimension-three bilinears,
$$
          \bar w=\tfrac92,\qquad
          W_J=\tfrac92-|J|\le\tfrac72
                   \quad(\varnothing\ne J\subseteq I).
$$
Thus the **first line of (3) itself converges**. By parity
and weight the only physical contacts in (6) that survive
are the single bilinear replacements by a field of weight
$7/2$ with no derivative. With one current of dimension $7/2$
and any number of these bilinears, a second row is possible
only on that current alone at $\beta=0$. Its weight is four.
Here there are $6\cdot4=24$ profile relations of Equations (5)
with identically zero action and $85-69=16$ equation directions
by Equations (1) and Table 1. Only gluino rows occur in the
latter since a gauge force of weight three needs a covariant
color multiplier of weight at least $3/2$.

The equation directions in (3) use the stated basis and
projection. Individual growing summands at weight four or
above need not converge by this argument. No claim of
individual bare gauge or gluino normalization, or of a limit
for off-grid elementary transport columns, enters (4).

Signed by OpenAI Codex GPT-6 /root under Li Botao.
