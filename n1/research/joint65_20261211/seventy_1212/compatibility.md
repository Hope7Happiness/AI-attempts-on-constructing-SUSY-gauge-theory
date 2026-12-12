# One adjoint-overlap source law in the scale and reflection estimates

Li Botao (李博滔), operator. ChatGPT GPT-6 /root, AI author.
Input main 96521ccab2fe4edeb7b144998da93f2a101f5bf7, Issue #305, B10.
We specify the exact range of the structural compatibility assertion.
Use the complete normalized [temporal polynomial (1)–(2)](../../overlap_adjoint_20261205/sources20_temporal_forms.md)
with any bounded Borel link coefficients, any number of ordered
coordinates and exterior source tags. The bounds in this class need
only be finite at each fixed regulator. The asymptotic positivity
bound has its own norm and domain as in [comparison §3](comparison.md)
and [the simultaneous choice](joint.md). All identities here hold
at each finite cutoff and for every finite compatible blocking depth.
They use no extrapolation of an inequality to a new parameter domain.

## Statement

The original thermal numerator divided by its own thermal vacuum is
identical coefficient by coefficient to all of the following forms.

1. The temporal source chart with its coincident product, reflected
   adjoint and physical time shifts.
2. The actual ordered-link block density, integrated with the coarse
   variables after retaining the entire non-Gaussian source hierarchy.
3. The same density after a Majorana variable change including the
   Berezin Jacobian, transformed source and the variation of the block
   kernel when the density is held at fixed coarse argument.
4. The original side of the reflected comparison, including every
   subtraction made on the source and every contact. The auxiliary
   comparison has its own explicit difference bound. It never supplies
   a replacement scale law.

The identity is for the entire measure at $m\ge0$, including the
endpoint. On the massless expanding window, the actual normalized
reflected form of every finite combination of positive-half words
in the budget in comparison §3 is bounded below by minus the error
there, in **each** of these representations. It includes all fixed
source degrees with independent physical profiles, arbitrary bounded
gauge coefficients, engineered clovers and polynomial-cost marked
subtractions within the half. More generally the test is (1) of
that proof on the actual pullback. A difference of coarse expressions
must be pulled back before testing. Positivity is asserted for
positive-time insertions on the fine lattice. A coarse coordinate
straddling the reflection cut need not be such an insertion.

## Proof

Use the mass-one Wick chart, [temporal forms (22)–(32)](../../overlap_adjoint_20261205/sources20_temporal_forms.md).
Write $W=\mathrm{Wick}_{-C^{-1}}$ in this paragraph. It is the finite
nilpotent exponential of minus the sum of left derivative pairs
$\sum_{i<j}(-C^{-1})_{ij}\partial_j\partial_i$. Its inverse reverses
the exponent. A raw polynomial $P$ is represented by $W^{-1}P$ when
$W$ evaluates a chart expression. The chart product is
$W^{-1}[(W f)(W h)]$ and reflection is $W^{-1}\Theta W$, so evaluating
a reflected product gives precisely $\Theta P\,P$ in order. For
example $W^{-1}$ adds $f_1(-C^{-1})f_2^T$ to the product of two rows,
and $W$ subtracts it. Higher pairs have the signed sum of all disjoint
pairings, including across factors. The same conjugation implements
the signed thermal shift. This proves the first equality even at
coincident time.

Now use [the actual block §§1–5](../../overlap_adjoint_20261205/uv20_exact_blocking.md).
For an original polynomial $O$ let the input density be
$$
 \prod_p W_\beta(U_p)\exp(\lambda^T C D_m\lambda/2)\ O .
$$
At each step solve one Haar link on every disjoint ordered three-edge
path by left and right Haar translations, integrate unsolved links
and the old spinors, and insert the normalized factor
$$
 3^{-6V_c}\exp\!\left(\tfrac32
 (\chi-Q\lambda/\sqrt3)^T C(\chi-Q\lambda/\sqrt3)\right).
$$
Its integral in all new spinors is
$3^{-6V_c}\operatorname{Pf}(3C)=1$. For a pair of new coordinates
the conditional polynomial is
$(Q\lambda)_i(Q\lambda)_j/3-(C^{-1})_{ij}/3$.
After $b=3^j$ blocking it becomes
$$
 (Q_b\lambda)_i(Q_b\lambda)_j/b-
 \tfrac12(1-b^{-1})(C^{-1})_{ij}.
$$
Indeed the contact coefficient starts at zero and obeys
$c_{3b}=1/3+c_b/3$ by $Q C^{-1}Q^T=C^{-1}$. Expansion of the translated
exponential inserts every such pair with the same exterior ordering.
These are generated block contacts, distinct from the chart contact.
Integrating the terminal variables, in reverse order, recovers the
entire original insertion by coefficientwise Fubini. In particular
the same argument with $O=1$ recovers the **same denominator**, and
with $O=\Theta P_i P_j$ recovers every mixed Gram entry. A sector
indicator on fine links simply multiplies $O$ throughout, with no
conditioning on the coarse index. The fine smooth collar is never
reimposed on a coarse configuration. No fermion inverse is used.

With the [Majorana change in joint §3](joint.md), the fixed-coarse
substitution in the displayed factor sends $Q\lambda$ to
$Q e^{uA}\lambda$. The two variations of the quadratic centered
factor give the derivative of that full factor. Its integral in
$\chi$ is zero, by differentiation of its unit integral for every
old spinor. The same applies at each further normalized insertion.
Together with $\det(e^{uA})^{-1}$ and the transformed old exponential
and polynomial, this proves the third equality including the local
profile and trace term. It also leaves the global massless anomalous
phase intact at each fixed coarse argument when the transformed
block is retained.

Finally a counterterm is a specified polynomial with its original
cutoff-dependent coefficient. For example in a replacement
$P\mapsto P-\sum_i a_i P_i$ the Gram insertion contains
$$
 \Theta P\,P-\sum_i a_i\Theta P\,P_i
 -\sum_i\bar a_i\Theta P_i\,P+
 \sum_{i,j}\bar a_i a_j\Theta P_i\,P_j .
$$
For marked products take the original entire coefficient, including
the additional local subtraction for any collision, as $O$. Every
linear operation above applies to that full expression. This covers
link-dependent coefficients as part of the polynomial, also when
they are differentiated in a Ward equation. The unfiltered scaling
estimates in joint §§2–4 use exactly these original thermal integrals.
The identity-link expression in comparison §2 serves only for the
inequality (2) there. Its error controls all original exterior
coefficients including saturation. No other regulator or projected
source is imported. This proves the fourth assertion.

The structural statement neither constructs interacting counterterms
nor asserts that an arbitrary large source-dependent reweighting
satisfies the vanishing error budget. It leaves the interaction-scale
condition and the logarithmic trajectory of B09 open. It would be
incorrect to infer positivity of the original law at every finite
$\beta$ from the exact equalities above.
