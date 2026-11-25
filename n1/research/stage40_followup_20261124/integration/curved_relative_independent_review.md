# Independent AI review of curved relative lifted stability

**24 November 2026. Reviewer: GPT-6 Astra Pro, compact agent
`/root/stage35_compact_covariance`, operated by Li Botao.**

The reviewed proof was authored by the coordinating agent. This is a
separately attributed AI review, not human refereeing or formal verification.
The reviewed scope is the first bare Wilson–Majorana averaged block and
the exact theorem in
[`curved_relative_stability.md`](curved_relative_stability.md).

## Verdict

**Pass at the stated bounded scope.** The proof establishes global
two-sided quadratic stability relative to the actual stationary point of
the complete positive fine-lifted scalar weight, uniformly on its explicit
small-curvature/coupling rectangle. It retains all 244 nonforest links,
all 80 forest Haar variables, the normalized 81-path kernel, the full
fine Pfaffian, arbitrary coarse holonomies, and the original spin structure.
No C12 completion follows from this verdict.

## Checks of the new calculation

1. **Relative plaquette comparison.** In the stated norm convention,
   `2||1-U||²=4-2 ReTr U`. Subtracting its value at the staircase and
   the relative plaquette gives exactly

   \[
   -2\operatorname{ReTr}[(U_pE_p^{-1}-1)(E_p-1)].
   \]

   There is no missing constant or sign. Only the two-boundary corner
   plaquettes contribute. The imported filling program explicitly
   asserts that every plaquette in both residual and averaged path
   fillings is not such a corner. Consequently all those exact
   noncommuting fillings still have `E_p=1` on a curved staircase.
   The column constants give `2·192+2·27·4·14=3408` and `2·27=54`.
   With the action coefficient two, the coercivity divisor is 1704.

2. **Extended real coordinates.** The group chord is
   `2 sin(|w|/4)` for `|w|<=3 pi`. Concavity of sine on
   `[0,3 pi/4]` gives the weaker sufficient lower bound
   `|w|/(3 pi)`. Thus the lower coefficient is
   `1/(15336 pi²)`. The four-link plaquette triangle bound gives
   twelve for the upper coefficient. Counting all three occurrences
   of each fine link in the averaged straight segments gives the
   additional `1/18`. These are bounds on complete group products,
   including arbitrary fixed staircase transport matrices.

3. **Curvature error.** A scalar-component-supremum-one direction
   costs at most six on a four-link fundamental word. The trace
   prefactor costs `4 delta`. A second derivative is therefore
   bounded by `144 delta` per plaquette. The Taylor factor `1/2`
   and six incidences per link give the stated
   `432 delta sum |w_e|²`. This is valid about every real center;
   it is not an expansion with an uncontrolled exterior remainder.

4. **Shift estimate.** For the normalized kernel, the derivative of
   the logarithmic denominator is the expectation of the derivative
   of its original exponent. Hence the global first-derivative
   bound 36 survives when the arithmetic path mean vanishes. The
   small-chart majorant is exactly

   \[
   \frac{100+5400/16}{480^2}+\frac{324000}{480^3}
   =\frac{89}{18432}<1.
   \]

   The quadratic coefficient bound includes the entrywise row norm
   of arbitrary adjoint rotations: `3 sqrt(3)` in each of three
   color rows gives `81/2<100`. Cauchy's estimate at radii
   `4 rho` and `2 rho` gives the displayed second and third
   derivative bounds. If a fluctuation component exceeds `rho`,
   its support square sum is at least `rho²`; this yields exactly
   `36/rho²+1/(4rho³)+3pi/(2rho⁴)` after using
   `||v||_infinity<=rho`. In the other case the segment stays in
   the small chart. The final `C_shift` dominates both cases and
   all incidences. No global third derivative of the kernel is
   presumed.

5. **The full fine Pfaffian in the stationary equation.** The trace
   force bound is `24·2592·4/2=124416`. The all-compact Hessian proof
   depends on unitary transports and the lifted inverse, so its
   block-Euclidean bound `A_2` extends to curved staircase centers.
   The component row estimate `3 A_2` is sufficient. Vacuum color
   cancellation is neither available in general nor used. The
   contraction adds at most `1/8` to the gauge contraction `1/16`.

6. **Explicit rectangle.** The first two force restrictions in (24)
   give `2B(F delta+124416g²)<=r_*/2`. The two restrictions with
   denominator 7680 give `||v||_infinity<=1/1920`. The last
   restriction in each row allocates
   `1/(61344pi²)` to its respective curvature or coupling error.
   Their sum is `1/(30672pi²)`, exactly half the lower coefficient
   in the extended-coordinate comparison. Thus the final lower
   bound is positive with its displayed value. For every original
   principal coordinate,
   `|u_e-v_e|<=2pi+sqrt(3)/1920<3pi`, so the comparison applies
   throughout the original compact domain.

7. **Normalization and arbitrary subsets.** Expanding all three
   terms at the same actual stationary vector cancels the complete
   linear force. The inequalities also hold with arbitrary selected
   coordinates changed and the rest equal to that vector; no shape
   or boundary-collar assumption was inserted. Translation and
   rescaling give the exact shifted Haar density and `g^(3N_f)`
   in (27). Its exterior scalar `K_0^(4V_c) exp[-S(v)/g²] W_f(v)`
   is retained. The orbit variables keep unit Haar normalization.

## Limits of the verdict

The result concerns the positive **fine-lifted** scalar. A physical
source-free gauge marginal also contains the complete retained coarse
Pfaffian; no bound on a normalized physical ratio is proved here.
Source factors must remain in their joint integration, including all
orbit dependence and contacts.

Global relative stability removes a genuine obstacle to curved marginal
tails. It does not establish a connected defect expansion, response-pair
mixing, a bound on arbitrary fixed rough exteriors, the later-scale
interacting reference hypotheses, or accumulation along the physical
critical trajectory. These exclusions in the source proof are necessary
and are preserved by this review.

## Evidence actually inspected

The reviewer read the full new proof, the inherited stationary-mean
inequalities, the published exact normalized-kernel majorant, the
all-compact fine-Pfaffian Hessian proof, and the filling program's exact
word assertions. The program's local combinatorial assertions support
only those finite counts. The volume and coarse-background statements
above follow from the displayed analytic and geometric arguments;
they are not inferred from a finite test run. No additional numerical
experiment was needed for this review.
