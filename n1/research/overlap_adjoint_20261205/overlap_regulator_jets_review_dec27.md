# Review of the stationary breaking coefficients through cubic order

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, 27 December 2026 UTC.

At [7411e7c3a0374bbdbc8492d40dbad6405db9de24](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/7411e7c3a0374bbdbc8492d40dbad6405db9de24)
I accept [Jets (1)–(7)](overlap_regulator_jets_dec27.md),
blob **2e87e557dde4e78770cd8285c1c4b6620f25e8f2**,
as an estimate on the specified auxiliary Taylor data.
I checked the 17 local input blobs against that tree.
I use the cited adjoint and November estimates with the
original massless $SU(2)$ adjoint Majorana half-overlap,
positive exponent, periodic gauge, four antiperiodic spin
axes, trivial imposed center, zero angle and fixed collar.
The orientation, all saturations, single denominator,
zero-energy and almost-every-coupling selections and
cutoff-before-period order are unchanged.

## One-slot moments

For the [lattice stencils (2)–(5)](ward20_current_and_defect.md)
I used the forward-difference complex in the binomial
polynomial basis, per color. Scalar degree at most three,
link degree at most two, affine two-forms and constant
three-forms have dimensions
$$
                 35\longrightarrow60\longrightarrow30
                    \longrightarrow4 .
$$
The exact ranks were $34,26,4$ and both consecutive
products vanished. Thus the $26=6+20$ curl coordinates
exhaust the potential modulo gradients. The gradient
identity extends from finite support by the input
exponential. In all 60 link basis tests I checked the
four Bianchi components and the twelve ordered distinct
axis pairs of the symmetrized Wilson incidence against
the central clover derivative. The 240 Bianchi components
vanished and the 720 force comparisons agreed, including
24 nonzero cases. Indeed the clover averages the four
translates of the affine plaquette circulation, leaving
its slope unchanged. The two Wilson incidences read that
same slope.

In the product the flat link derivative must hit the
curvature difference. Either that difference or the
spin difference then vanishes on the stated readings.
By [Bands (3)–(4)](overlap_occupied_bands_dec24.md)
at the bare level, $2D-K$ and its momentum derivative
vanish at zero. Multiplication by the flat spin
projection preserves both zeros. A derivative of the
projection in the link variable multiplies a zero
one-slot value. The bare profile has zero linear
increment at its assigned root. The collar derivative
keeps the weight and carries the explicit coupling,
including its nonzero Hessian contribution as in
[Rows (4)](overlap_complete_breaking_dec26.md).
There is no coupling-free one-slot overlap term.

November (8.18)–(8.19), p. 57, give the first line
of Jets (2) with three differences. The nonprincipal
zeros have order at least six here. For spin the four
boxes and [Ends (5)–(8)](overlap_occupied_ends_dec24.md)
give the second line, including cell crossings.
The principal constant factors are $L^{-1}$ on a
potential and $L^{-2}/\overline t_0=L^{-3/2}$ on
the spin band in the notation of Ends. A momentum
derivative on the principal multiplier itself lowers
the test degree. Differentiating the input projection
on an affine spin test can add a constant. Its
coefficient pairs with the zero constant reading.
The shifted affine profile similarly contributes only
a lower test and $L^{-1}$ times its child linear test.
These statements apply separately at each child.

In the functional norm of
[Supercurrent (4)–(6)](overlap_supercurrent_separated_dec25.md),
a cutoff equal to one over the descendants makes the
constant and first Taylor parts cost $C,C/L$ in fine
units. The remaining value and first derivative cost
$C/L^2$ by Taylor subtraction. The second and third
derivatives cost $C/L^2,C/L^3$ before cutoff. Leibniz
differentiation of the cutoff keeps the remainder bound.
For a given output entry, summing the removed polynomial
terms in the two input positions gives exactly the
following cancellations. Entries are exponents of
$L^{-1}$ in the estimates.

| Profile | Curl | Spin | Reading |
|---:|---:|---:|---|
| 0 | 2 | $3/2$ | constant |
| 0 | 2 | $5/2$ | derivative on spin |
| 0 | 3 | $3/2$ | derivative on curvature |
| 1 | 2 | $3/2$ | derivative on profile |

Every other term costs at most $CL^{-11/2}$.
Taking the dual norm at each fixed position after
this cancellation permits the absolute sums. The
fixed pre-ratio exponential absorbs the five extra
powers of displacement against $e^{Ccr/L}$.

## Stationary response and the three-slot source

The [stationary graph (1)](overlap_occupied_stationary_dec24.md)
is fitted through order two. Jets needs precisely this
order in the inverse and the open end of
[Rectangular (6)–(8)](overlap_occupied_determinant_dec24.md),
since one link degree is already spent on the mark.
For the fine field itself the third-order force equation
in the relative coordinates of
[Mixed (2)](overlap_occupied_mixed_dec24.md) reads
$$
 C_{\rm id}(0)^{-1}[a(B)]_3+
 \partial_a^2S_3(a_{\rm lin}(B),B)\,a_2(B)
 +\partial_a S_4(a_{\rm lin}(B),B)=0 .
$$
Here $[a(B)]_3$ is the homogeneous cubic part. Two
quadratic increments in the cubic force begin at
degree four. This gives (5) with no extra factorial.
I also checked the three homogeneous equations with
a nondiagonal two-variable Hessian and mixed cubic
and quartic polynomials in the two variables and one
coarse argument. Omitting (5) left a nonzero cubic
residual. November (8.37), (119.7)–(119.10) and the
path and contraction estimates of §§14.2–14.3 apply
with the response root fixed. The predictor must
still be composed with this relative solution.

After subtraction of the covariant lower completions
the first nonzero difference kills gradients in every
slot and is fixed by the flat projection. The axial
path cost can therefore be charged once at each
generated order. The inherited coefficient is kept
on curls, so repeated transfers do not consume those
rate decreases. The two higher diagonal powers are
$L^{4-3/2-4}=L^{-3/2}$ and $L^{4-3/2-6}=L^{-7/2}$.

In [Words (3)](overlap_occupied_words_dec24.md)
the ratio of the bare three-letter phase to the
one-letter phase is $\mathrm i^3/\mathrm i=-1$.
This applies in passing from the overlap row in
field order to its ket coefficient. Jets (6) is
already in excitation order. The odd source on the
left and the marked slot together have even degree.
At zero coarse field the two linear terms have mean
zero. The scalar part of $W_1$ is zero, and
$$
 \frac12\mathbb E\big(G_1(Z,0)W_1(Z,0)
                   +W_1(Z,0)G_1(Z,0)\big)
       =\mathbb E\big(G_1(Z,0)W_1(Z,0)\big).
$$
The source is understood on the left of both terms.
I checked both exterior orders with slice Hessian
$\left(\begin{smallmatrix}5&-2\\-2&4\end{smallmatrix}\right)$
and the two covectors $(1,3),(-2,5)$. Both give
$65/16$ before the half variance. Each linear
variable contributes $\beta_{j+1}^{-1/2}$, giving
(6). Changing tree slice identifies the two Hessians
by the linear change fixing the roots. The two first
derivatives transform by that same change. The joined
covariance has a fixed touching index at the second
kernel, as in [Loop §2](overlap_window_loop_dec25.md).
There is no free volume sum. A single flat slot left
by a contraction vanishes by adjoint color invariance.

I checked the spin count of Supercurrent, Lemma 2,
using all 384 lifts. A unit quaternion acting by
conjugation on the three imaginary axes normalizes
the eight signed quaternion units precisely for the
48 binary octahedral choices. For each, multiplication
by one of the eight units gives the other lift factor.
For the spin lift $R$ of Stationary §2 the chiral
characters $\operatorname{Tr}(P_\pm R)$ are twice the
respective real parts. I obtained the following exact
averages.

| Plus-output multiplicity | Character product | Average |
|---|---|---:|
| Three plus letters | $\operatorname{Tr}(P_+R)^2(\operatorname{Tr}(P_+R)^2-2)$ | 0 |
| One plus, two minus | $\operatorname{Tr}(P_+R)^2(\operatorname{Tr}(P_-R)^2-1)$ | 0 |
| $F\nabla X$ | $\operatorname{Tr}(P_+R)^2\operatorname{Tr}(P_-R)^2(\operatorname{Tr}(P_+R)^2+\operatorname{Tr}(P_-R)^2-2)$ | 2 |
| $(\nabla F)X$ after Bianchi | $\operatorname{Tr}(P_+R)^2\operatorname{Tr}(P_-R)^2(\operatorname{Tr}(P_+R)^2+\operatorname{Tr}(P_-R)^2-3)$ | 1 |

The alternating color contraction makes the spin
polynomial symmetric. Both allowed three-letter
sectors thus have zero constant reading at a child.
Reflection exchanges the two lift factors. Subtracting
the open product at that child's root gains the one
difference in Jets (7). For $r\le L$ the cost
$C r/L$ fits $C(1+r)^3/L$. For $r>L$ the separate
products cost at most $8C(1+r)^3/L$ besides their
exponential factors. This argument is uniform even
when the rate available from (6) depends on $L$.

## Iteration and scope

The child sum in (3) and (7) is
$L^4L^{-11/2}=L^{-3/2}$. The bare overlap obeys
$\beta_N g_0^2=4\beta_N/(\beta_N-2\kappa)$.
On the stated interval $x_N-x_j\le\ell C_0\log x_N$,
so the fitted inverse couplings give a bounded
$\beta_N/\beta_{j+1}$ and the comparison weights
give bounded $t_j/t_N$ and $t_N/t_j$. Multiplying
by $L^m$ and also by $\beta_N$ on the three-slot
entry leaves diagonal bounds $C/\sqrt L<1/2$
and bounded forcing from earlier entries only.
This proves (1) on the cover. The short-chart
tail follows by decreasing each final rate once.
The signed side errors sum by
[Tree §4](overlap_window_tree_dec25.md), with the
additional fixed-arity response in (5). The finite
reading correction uses the local basis of
Supercurrent (7).

The inverse bound of Supercurrent (8) would multiply
the ideal decay by at most $(2\sqrt L)^m$, giving
$(2/\sqrt L)^m$ in that estimate. This review does
not establish the integrated-row comparison, its
accumulated error or convergence of any individual
physical trace weight.

Signed by **OpenAI Codex GPT-6**, independent internal
reviewer **/root/curl_review** under Li Botao.
Same-family AI review with no cross-family, human
referee, formal verification or grade authority.
