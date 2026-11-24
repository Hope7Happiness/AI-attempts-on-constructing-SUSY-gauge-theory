# A locally supported compact block on a coupled curvature–coupling domain

**24 November 2026. Human operator: Li Botao. AI author: ChatGPT,
GPT-6 Astra Pro, background-locality agent. Task: Issue 27.
Route: Wilson–Majorana. Milestones: C12/C13 interface.**

Input commit: `87d00813a98f6242ccf32d16198f39d3de8b7e2f` (PR 36).
The first missing estimate was actual coarse-background support of the
zero-mark compact activities. The stationary field and whitening matrix
used in that packet have global background dependence.

This note replaces that particular choice of integration coordinates by
the local staircase center. It proves a complete real-background-supported
one-step representation on an explicitly **smaller coupled domain**.
It does not assert the old fixed curvature rectangle, the analytic norm
of each mixed block, a later-depth admissible family, or completion of
C12 or C13. The scalar normalization, every Majorana degree and the full
original source/contact polynomial are retained.

The published inputs used below are:

- [Local staircase](../../stage35_followup_20261124/compact/staircase_reconstruction.md),
  equations (1)–(5).
- [Curved relative action](../../stage40_followup_20261124/integration/curved_relative_stability.md),
  equations (5), (11)–(13), (20), and (21).
- [Complete compact atoms](../../stage40_followup_20261124/compact/global_compact_inverse_logarithm.md)
  and [complete source atoms](../../stage40_followup_20261124/compact/global_compact_sources_and_surgery.md).
- [Finite polynomial change](../../stage40_followup_20261124/quartic/finite_range_whitening_and_actual_law.md),
  equations (5)–(9).
- [One-copy block identity](../../stage40_followup_20261124/quartic/one_copy_bad_block_bound.md),
  equations (6)–(16), and
  [connected grouping](../../stage40_followup_20261124/extraction/one_copy_connected_logarithm.md).

## 1. The exact local center and the coupled domain

Retain the original staircase `E(bar U)` and write every nonforest link
as in the cited relative-action proof:

\[
 U_e=E_e(\bar U)\exp(iu_e\cdot\sigma/2),\qquad |u_e|\le2\pi.
 \tag{1}
\]

All 244 nonforest links and all 80 independent forest Haar variables in
each cell remain. The source spinors are the complete `chi` and `eta`
of the cited source theorem. No spinor decomposition is used here.

The reference coordinate is now **exactly zero**. Define `H_0` by the
existing stationary-mean convention, namely the complete gauge Hessian
at the staircase, including the full normalized 81-path kernel:

\[
 H_0=\mathcal S''(0;\bar U),\qquad
 \mathcal H=\mathcal S-g^2\log\mathcal W_f.
 \tag{2}
\]

This is a new choice of reference coordinates in the unchanged integral.
The complete force `mathcal S'(0)` stays in the interaction.

Keep the earlier signed bare-mass interval `|m| <= 1/2592` and every
earlier small-curvature and coupling upper bound. Impose additionally

\[
 \boxed{\quad
 0<g,\qquad
 0\le\delta\le\min\left\{g^2,\frac1{13250304\pi^2}\right\}.
 \quad}                                                       \tag{3}
\]

Here `delta` bounds every fundamental coarse plaquette distance from
identity, exactly as in the input proof. Equation (3) is a coupled
subdomain, not a positive rectangle with a fixed curvature threshold as
`g` tends to zero. Arbitrary allowed holonomies and all periodic seams
remain. No condition has been added to the **fine** compact fields.

Use the constants already present in the cited proofs:

\[
 c=\frac1{30672\pi^2},\qquad
 \alpha=\frac c{32}=\frac1{981504\pi^2},\qquad
 \|\mathcal S'(0)\|_\infty\le F\delta,
 \qquad
 |\partial_{u_e^a}\log\mathcal W_f|\le124416.
 \tag{4}
\]

The last derivative bound holds on the entire compact fine domain and
uses only the actual lifted inverse. The complete fine Pfaffian is not
replaced by a quadratic reference in applying it.

## 2. Direct positivity at the local center

The relative action in the cited proof has value and first derivative
zero at `u=0` and obeys

\[
 \frac1{15336\pi^2}\sum_e|u_e|^2
 \le\mathcal S_{\rm rel}(u)
 \le\frac{217}{18}\sum_e|u_e|^2.
 \tag{5}
\]

The difference between the actual action and this comparison has the
complete linear term `mathcal S'(0)u`. Its quadratic remainder is bounded
by `432 delta sum |u_e|^2`. Differentiating at zero therefore gives

\[
 \left(\frac2{15336\pi^2}-864\delta\right)\mathbf1
 \le H_0\le
 \left(\frac{217}{9}+864\delta\right)\mathbf1.
 \tag{6}
\]

The exact integer product is

\[
 432\cdot30672=13250304.
\]

Thus (3) implies

\[
 \boxed{\quad 2c\mathbf1\le H_0\le
                 (217/9+2c)\mathbf1<32\mathbf1.\quad}
 \tag{7}
\]

No stationary solution, its derivative, or its coarse-background support
is an input to (7).

Use the finite polynomial of the published change-of-variables proof,
with `H` replaced by the actual `H_0`:

\[
 q=1-c/32,\qquad
 P=\mathbf1-H_0/32,\qquad
 T_N=\frac1{\sqrt{32}}\sum_{n=0}^N
       \frac{\binom{2n}{n}}{4^n}P^n,
 \qquad u=gT_N\phi.
 \tag{8}
\]

The positive lower bound `T_N >= 1/sqrt(32)` makes this an exact
invertible change of every fine integration coordinate. Every finite
residual quadratic remains. The published row/column estimates give

\[
 \|T_N\|_\eta\le B_T,\qquad
 \|T_NH_0T_N-\mathbf1\|_\eta\le2B_HB_T\epsilon_N,
 \qquad
 \epsilon_N=B_T(N+2)^4q^{(N+1)/2},
 \tag{9}
\]

once `B_R epsilon_N <= 1/2`. In these formulas the finite range and the
corresponding constants may be increased before selecting `N`; the next
section makes the additional **background** support explicit.

## 3. Actual finite background support

Each original plaquette term and each 81-path kernel is a function of
its actual finite fine-link support and adjacent coarse links. At the
staircase, every fine factor is identity or a single prescribed coarse
link. Consequently each summand of `H_0` is a function of those links
only. In particular, its matrix range and its background range are both
bounded before the volume is chosen.

For an entirely explicit enlargement, take `R_0=40` in the existing
fine-link metric and in the finite-polynomial constants. The 81-path
term is contained in two adjacent side-three cells; the root connectors
have at most eight edges in either cell. A fine plaquette uses at most
four adjacent cells. Twenty fine steps cover these local supports;
forty covers the supports together with both endpoints of their coarse
links and all possible within-cell connector placements. This conservative
choice is used for both the variable and background ranges.

For a product of `n` summands of `H_0`, join the consecutive matrix
endpoints and include the full support of each summand. A function
contributing to `(P^n)_(ef)` depends only on the radius-`n R_0+4` cell
neighborhood of its starting link. This holds also for the sum over
all intermediate endpoints: the finite union is still in that same
neighborhood. The finite polynomial `T_N` therefore has genuinely
finite background dependence, not just off-diagonal matrix decay.

For the remainder of this note use the following enlarged versions of
the geometry constants from the earlier one-copy parameter proof:

\[
 \begin{split}
 R_N&=NR_0,& L_N&=N+162,&v_N&=(2R_N+9)^4,\\
 D_N&=2R_N+2L_N+R_0+8,&n_N&=(2D_N+1)^4,&
 \Delta_N&=(4D_N+1)^4,\\
 b_N&=\min\{a/(64v_N),1/(64n_N),1/64\},\\
 H_N&=244v_N,&K_N&=162v_NJ_\chi,\\
 d_N&=2R_N+R_0+4,&Q_N&=244(2d_N+1)^4.
 \end{split}                                                    \tag{10}
\]

Every support includes integration variables, actual coarse base links,
forest Haar variables, and retained/original-source endpoints. A scalar
coefficient is not assigned a small support merely because it has no
fermion endpoints. When a background-only site is added to a support, it
is also included as a dummy cell in that factor's good indicator, just
as the published one-copy proof already does for connecting paths.

This addition is important for the residual quadratic. Its coefficient
may depend on the **whole finite matrix-path neighborhood**, even when
its two remaining fluctuation endpoints coincide. It is not sufficient
to assign only a shortest path between those two endpoints. We use a
ball of radius `d_N`, with cardinality at most `(2d_N+1)^4`, and pay
that cardinality in the exponential weight below.

All compact inverse, logarithm and source atoms can now be composed
with `E(bar U) exp(ig T_N phi/2)`. An original support `Y` expands to
at most `v_N |Y|` cells. A fixed cell can be charged to at most
`81v_N` original fine roots. The resulting coefficients depend only on
the coarse links in this expanded support. These are elementary
composition facts, not assertions about a stationary mean.

## 4. Zero-centered global stability with a local support cost

Combining (3)–(5) and integrating the Pfaffian derivative along the
straight real coordinate segment gives, on the complete original
compact domain,

\[
 \mathcal H(u)-\mathcal H(0)
 \ge c\sum_e|u_e|^2
       -(F\delta+124416g^2)\sum_{e,a}|u_e^a|.
 \tag{11}
\]

This inequality is valid for arbitrary fine rough fields. The segment
used for the derivative estimate consists of compact exponential links;
it does not require an admissible fine chart.

Let `phi` vanish outside a set of whole cells `Gamma`. The block-column
bound in (9) and Cauchy–Schwarz in the three real gauge directions and
the 244 links of a cell give

\[
 \begin{split}
 \sum_{e,a}|(T_N\phi)_e^a|
 &\le\sqrt3 B_T\sum_e|\phi_e|\\
 &\le\sqrt{732}B_T\sum_{x\in\Gamma}|\phi_x|.
 \end{split}                                                   \tag{12}
\]

The complete cell vector has 732 real entries, as in the input proof;
this is gauge-coordinate counting and does not expand the spinor.
By (3), the linear coefficient in (11) divided by `g` is at most
`(F+124416)g`. Equations (8), (11), (12), and
`xy <= alpha x^2/2 + y^2/(2 alpha)` then prove

\[
 \boxed{\quad
 \frac{\mathcal H(gT_N\phi)-\mathcal H(0)}{g^2}
 \ge\frac\alpha2\sum_{x\in\Gamma}|\phi_x|^2
 -\frac{366(F+124416)^2B_T^2g^2}{\alpha}|\Gamma|.
 \quad}                                                       \tag{13}
\]

There is no exterior-volume constant. In particular the nonlocal
stationary field need not be used even as a comparison center.

Impose the additional positive coupling restriction

\[
 g^2\le\frac{\alpha}{366(F+124416)^2B_T^2}.
 \tag{14}
\]

Then the last term in (13) costs at most `|Gamma|`. This cost will be
paid by the collar cardinality, before the bad-center sum is taken.

## 5. The complete compact integral and bad blocks

With `v=0`, the exact scalar prefactor of the changed integral is

\[
 K_0^{4V_c}e^{-\mathcal S(0)/g^2}\mathcal W_f(E)
  g^{3N_f}\det T_N(16\pi^2)^{-N_f},\qquad N_f=244V_c.
 \tag{15}
\]

The exact source factor retains `3^(-6 V_c)`, the complete retained
Gaussian at `E`, and the original contact polynomial of the source
theorem. These factors are not included in an asserted unit
normalization. In particular the physical retained Majorana integral
is still required for the physical partition.

The actual Haar/hard factor is now

\[
 h_e(\phi)=J(g(T_N\phi)_e)
                  \mathbf1_{|g(T_N\phi)_e|\le2\pi},
 \qquad 0\le h_e\le1.
 \tag{16}
\]

Unlike the earlier coordinate choice, (16) depends only on its declared
finite background support. Its real measurable dependence is all that
is claimed in this section.

Use exactly the one-copy identity (6)–(8) of the cited bad-block proof,
with these enlarged supports, `u=g T_N phi`, and every non-Haar atom
subtracted at zero. Source-dependent central terms involving orbit Haar
variables remain inside the joint integral. The `chi`-only central
quadratic is retained as the exact external Gaussian.

Every potential assigned to a short factor touching a bad center is
kept in that center's whole collar. Every omitted short potential is
evaluated on good variables. The zero extension outside a collar lies
in the actual hard domain because hard factors touching a bad center
were retained and all other hard factors have only good arguments.
Thus the same exact algebraic identity and zero-extension argument
apply, with the lower bound (13) replacing the older stationary bound.

If the omitted short and long scalar potential majorants sum to at
most one, (13)–(14) give the explicit complete decorated block bound

\[
 \|\nu_B^{\rm decorated}\|
 \le e^{(H_N+K_N)|B|}
    \left[2e^2(2/\alpha)^{366}\right]^{|\Gamma_B|}
                    e^{-\alpha r^2|B|/4}.
 \tag{17}
\]

The harmless positive `H_N` is retained to compare directly with the
published parameter selection; (16) would permit omitting it.
The factor `e^2` pays one unit from omitted potentials and one from
(14). The remaining Gaussian integral is exact:

\[
 (2\pi)^{-366}\int_{\mathbb R^{732}}
                 e^{-\alpha|\phi_x|^2/4}\,d\phi_x
                         =(2/\alpha)^{366}.
\]

The complete source decoration norm costs `exp(K_N |B|)` by the same
compact coefficient estimate as in the input proof. All higher
fermion degrees result from its complete exponential and stay present.

## 6. Ordered parameter choices and convergence in the real support norm

Keep the compact source constants `a,s,J,J_chi,J_eta` of the input
packet. For each `N`, define

\[
 \begin{split}
 r_N^2=2928+\frac4\alpha\bigg[&H_N+K_N
  +n_N\{\log2+2+366\log(2/\alpha)\}+3b_N n_N\\
  &+\log\left(2\Delta_N^2+\frac{16n_N}{b_N}\right)\bigg].
 \end{split}                                                    \tag{18}
\]

The rooted bad-center counting argument in the input proof, unchanged
at exponent `3b_N`, bounds (17) by `b_N/8`.

Choose the least positive integer `N` satisfying

\[
 \begin{split}
 B_R\epsilon_N&\le\tfrac12,\\
 324v_N(J+J_\chi)e^{-aL_N/2}&\le b_N/32,\\
 4Q_N e^{3b_N(2d_N+1)^4}r_N^2B_HB_T\epsilon_N
                                      &\le b_N/32.
 \end{split}                                                    \tag{19}
\]

The third line pays the **actual background ball support** of the
residual quadratic. Because `d_N <= D_N`, its exponential is at most
`exp(3/64)`. Every other displayed geometry factor and `r_N^2` grows
at most polynomially with logarithmic factors, while the two tails
in (19) decrease exponentially. Hence a finite such integer exists
independently of volume and the subsequent positive `g` choice.

Fix this integer. Write `b=b_N` and `r=r_N` only as in the source
parameter note. A sufficient complete short-potential constant is

\[
 \begin{split}
 G_N=81v_Ne^{3bv_NL_N}\big[&C_GB_T^3r^3+16B_Tr
       +(B_Tr/s)(J+J_\chi)\\
       &+244\sqrt3 F B_Tr\big],
 \qquad C_G=7000+2\cdot1920^3.
 \end{split}                                                    \tag{20}
\]

The last term keeps the exact gauge linear force. Its magnitude is
bounded by `F delta/g <= F g`; its full finite background support is
paid by the same root and support enlargement. The short Pfaffian
difference is already included in the third term and is not counted
as a vanishing force.

In addition to (3), (14), and the inherited coupling bounds, require

\[
 0<g\le\min\left\{\frac1{1920B_Tr},\frac{s}{2B_Tr},
                                         \frac b{64G_N}\right\}.
 \tag{21}
\]

Then the short complete Mayer family has rooted norm at most `b/32`.
The original-source radius and an optional complete compact interacting
input can be chosen exactly as in the published parameter theorem:

\[
 0<r_\eta\le\min\left\{1,\frac b{10368v_N(J_\eta+1)}\right\},
 \qquad \varepsilon_{\rm in}\le\frac b{10368v_N}.
 \tag{22}
\]

This is a nonempty all-degree input ball, with scalar terms retained.
It is an allowed perturbation of this first Wilson block, not a proof
that a later physical output belongs to the ball.

The three lines of (19), (20)–(22), and the bad-block bound give

\[
 \sup_x\left[
  \sum_{B:x\in\Gamma_B}e^{3b|\Gamma_B|}
                     \|\nu_B^{\rm decorated}\|
 +\sum_{X\ni x}e^{3b|X|}\|w_X\|_{\infty,2,r_\eta}
             \right]\le\frac b4.
 \tag{23}
\]

Now all supports in (23) contain their actual coarse base-field
arguments. The original one-copy connected-grouping theorem therefore
applies in the Banach algebra of bounded measurable functions of those
arguments, with the compact supremum and complete canonical exterior
norm. It proves an exact connected representation satisfying

\[
 \boxed{\quad
 \sup_x\sum_{P\ni x}e^{b|P|}
       \|(\log\Xi)_P\|_{\mathrm{sup\ in\ base\ links};2,r_\eta}
                  \le\frac b4.
 \quad}                                                       \tag{24}
\]

The scalar zero-mark coefficients in (24) are genuinely supported in
`P`; they do not retain a hidden `v(bar U)` or `T_N(v(bar U))` argument.
This is the improvement over the earlier frozen-center statement.

The exact external factors (15) also have supported logarithms. The
classical term is `9 S_W(bar U)` by the staircase identity. The compact
Pfaffian and retained Gaussian are obtained by substituting the local
staircase into their already proved compact atoms. For `log det T_N`,
the finite-support positive matrix (8), its uniform lower bound, and
its finite background coefficient norm meet the connected inverse/
logarithm lemma at fixed `N`. Its resulting exponent may be smaller
than `b`; use the minimum. There is no assertion that these extracted
reference coefficients are small. The relative bound (24) is the small
part of the exact density.

## 7. Covariance and the precise limitations

The staircase is covariant under coarse root-frame changes extended
constantly over a cell. Its local `H_0` transforms by the corresponding
orthogonal adjoint changes of all gauge-coordinate vectors. The
polynomial (8) obeys the same transformation. Whole-cell Euclidean good
indicators, the compact hard factors, and all gauge scalar terms are
unchanged. The complete Majorana/source tensors transform with their
original endpoint matrices; no spinor/color channel is deleted.
The compact gauge-frame supremum supplies the canonical coefficient
bound, as in the existing joint norm.

The theorem has three explicit limitations.

1. **The coarse domain is smaller.** It is (3), including
   `delta <= g^2`, rather than the earlier fixed positive-curvature
   rectangle. Nothing here bounds the omitted coarse-field region.
   All fine rough/topological configurations remain in the conditional
   integral, but that statement does not control the full later coarse
   ensemble.
2. **Equation (24) is a real measurable background norm.** The factors
   (16) have moving hard domains under complex changes of `T_N`.
   Finite support does not make their individual integrals analytic.
   The complete original compact integral has the separately proved
   original-kernel response expansion, but identifying its full
   analytic norm with the sum of these individual activities requires
   an additional argument. This note does not make that identification.
3. **This is a fixed first-block theorem.** It neither proves a fixed
   spatial exponent for a coupling-dependent sequence of these local
   coordinates nor checks the compact gap/stability hypotheses for
   later-depth interacting references. The existing first-block input
   ball in (22) is kept distinct from such a family.

Consequently this result closes a concrete **real one-step background
support** subproblem. It does not meet every existing C12/C13 acceptance
condition and must not be assigned either milestone's two points.

## 8. Next calculation

The remaining useful analytic target is an exact locally supported
representation of the compact boundary contribution with a fixed
background-independent integration domain. It must retain the complete
scalar and source density before applying the marked coefficient norm.
A bound on the total original-kernel response or on endpoint decay alone
does not provide this representation. Independently, an all-depth
admissible reference family must verify the all-compact fine gap and
relative stability rather than import them from the first Wilson block.

No numerical program was used to turn the analytic statements into a
claim of uniformity. This note is an analytic proof proposal requiring
separately attributed scope review; the publication manifest records
which checks and reviews were actually completed.
