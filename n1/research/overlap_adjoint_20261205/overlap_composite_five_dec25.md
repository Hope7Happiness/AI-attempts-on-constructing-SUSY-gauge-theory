# One marked insertion through dimension five in the adjoint theory

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D03.2.2, D04.2, D07.2 and D10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Input main **a105290b4bc5605acd85055a5f2d9d8755dfa016**.
Use [the dimension-four step](overlap_composite_step_dec25.md),
blob **00e1f47fca40616f1b903db9a731aa1e24dd7e00**,
[the odd step §§1–2](overlap_supercurrent_separated_dec25.md),
blob **c7243f773b7215c5e43a3654569860108ad099b8**,
[insertions §§1–2](overlap_division_insertions_dec24.md),
blob **580320f6fd4bbbce6466c0472710532b7ed59b82**, and
[linear §§1–4](overlap_division_linear_dec24.md),
blob **46cb5a1bb46922831f48fca12c52cc5c390f9c41**.
The gauge and flat two-leg computations adapt
[November (8.18)–(8.19), (13.7)–(13.13), (126.1)–(126.17), pp. 56–57 and 1022–1036](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02).
The single adjoint Majorana field permits all the charge types below.

Work on [the common trajectory §1](overlap_antiperiodic_common_dec25.md),
blob **7b906167516995dad0b39bbe0d74309ae5ea4eb4**,
with an antiperiodic spin sign on each axis and bare mass zero.
Take the fixed constants and delay for this note and its products
before choosing the target. The auxiliary column has four convolutions,
the gauge extension has $J\ge6$, and the measured column keeps its original
box. All statements about the interacting step use the cited estimates
of the packets and their November inputs.

## 1. Stencils and tests

Use $X_\alpha$, the clover $F_p$, the centered covariant difference
$\nabla_\mu$ and the dot of step §1, with the appropriate periodic
or spin transport. Here $p$ is an oriented coordinate plane in increasing
order and $\alpha$ is one of the four spin components.
Put the good indicators on the whole read stencil below the bare level.
At the bare level use the unmasked stencils in source order.
Retain all the older fields with their original readings.
For dimension $9/2$ use exactly (1) of the odd step, including
$h^{-3}\epsilon_{ijk}X_\alpha^iX_\beta^jX_\gamma^k$ in increasing
spin order with repetitions. Here $i,j,k$ are the three components
in the original color basis, and $\epsilon$ is its alternating tensor
with $\epsilon_{123}=1$.

For $V_5$ the stencils are
$$
\begin{array}{llr}
 &\text{indices}&\text{number}\\
 t_s^{-2} F_p\cdot\nabla_\mu F_q
    &p,\ (\mu,q)\ \text{modulo Bianchi}&6\cdot20\\
 h^{-2}\nabla_\mu X_\alpha\cdot\nabla_\nu X_\beta
    &(\mu,\alpha)<(\nu,\beta)&\binom{16}{2}\\
 h^{-2}X_\alpha\cdot\nabla_{(\mu}\nabla_{\nu)}X_\beta
    &\alpha,\beta,\ \mu\le\nu&4^2\cdot10\\
 (h^2t_s)^{-1}\epsilon_{ijk}F_p^iX_\alpha^jX_\beta^k
    &p,\ \alpha\le\beta&6\cdot10 .
\end{array}                                                         \tag{1}
$$
Parentheses average the two orders. The four counts sum to $460$.
An antisymmetric pair of derivatives on a continuum slot is
the curvature action already included in the last line.
No such identity for a pair of finite differences is needed.
There is no one-field invariant. For three fields of dimension
at most five the only possibilities are three gluinos or one curvature
with two gluinos, each with the alternating color tensor.
Two adjoint fields have the dot as their sole color contraction.
The curvature derivative contributes $4\cdot6-\binom43=20$ independent
tests. This proves completeness of the list of continuum polynomials
through five, before field equations and retaining total derivatives.

For a closed homogeneous curvature $B$ of degree $r=0,1$ in $z-o$ take
unit-edge integrals of
$$
                  (z-o)^\rho B_{\rho\mu}(z)/(r+2).
$$
Its curl is $B$ by closure and Euler's identity. Use $t_s$ times these
potentials in the logarithmic directions at identity. A clover
differentiated once gives $t_s B_p(o)$ since the average of the four
face integrals of an affine function is its central value.
A centered covariant difference of clovers gives $t_s\partial_\mu B_p$
since the undifferentiated clovers vanish. For three distinct axes the
three cyclic components of the linear curl add to zero. On their dual
use the representative with their average removed. The associated
stencils are projected with that same real orthogonal projection.
This makes the representatives equivariant. We use no exact nonlinear
lattice Bianchi cancellation.

Take the readings $P_{9/2}$ of the odd step on all $96+80+20$
coordinates. Define $P_5$ on the short regular entries at the assigned
root, with the scalar value extracted as in linear §1, by the following
four coefficient tests.

1. For a scalar take its Hessian on the constant and linear curvatures
   respectively. Use the same color for the two arguments. This is
   the mixed coefficient of two independent parameters.
2. For a flat pair test its slots by two linear functions in the
   indicated spin directions and the same color.
3. Test the flat pair on a constant and the quadratic
   $(z-o)_\mu(z-o)_\nu/(1+\delta_{\mu\nu})$ in the same color.
4. Differentiate the pair on a constant radial curvature of color one.
   Test on constants of colors two and three.

Always project the polynomial tests by the corresponding free band
on the lift, as in step §2. Include $h$ for each slot.
Take the coefficient of the ordered exterior evaluation. In the last
test divide that evaluation by $1+\delta_{\alpha\beta}$. For the
three-slot test use successive colors one, two, three and divide by the
product of the factorials of the spin multiplicities. These are the dual
coordinates of the **unchanged** stencils. Indeed exchanging equal spins
gives one sign from the slots and one from the alternating color tensor.
Two different orders of equal spins contribute with the same sign.
**Lemma 1.** The readings through five are bounded by the cubic norm
of the odd step, uniformly in $L,h$, the dilation, period and cutoff.
Each of the new stencils has zero lower readings and is dual to the
corresponding test at its own dimension.

**Proof.** The two individual band projections have bounded absolute
third moments by [bands (3)–(4)](overlap_occupied_bands_dec24.md),
blob **f7332454fb005e30cec2a97a8cb97eaced2631b5**.
The cubic direction norm and farthest-slot weight therefore bound the
tests. The bare or intermediate $X$ reads its own chiral component
of the projected test. The corresponding diagonal block equals the
identity at zero with zero first derivative. On a quadratic it adds
only a constant. Both orders of the second difference annihilate that
constant. In a constant versus quadratic evaluation the constant in
the second slot gives zero under the two differences, and putting the
quadratic in the first slot leaves the differentiated constant zero.
The two first differences read only the two linear terms.
For the mixed reading on the third stencil of (1), the two radial
segments of a path in a single direction have zero integral.
For different directions the two orders on signed unit steps
$\sigma\mu,\sigma'\nu$ have integrals
$\sigma\sigma' B_{\mu\nu}/2$ and $-\sigma\sigma' B_{\mu\nu}/2$.
Their average vanishes. On the second stencil each undifferentiated
first difference of a constant is zero. Thus these transports do not
generate an additional mixed reading. The last stencil vanishes at
flat links. Its first derivative and the angular factors were computed
above. The corresponding first-order tests for $9/2$ are the clover
and linear-slot calculations already given. All lower readings vanish.

For the norms of the compact stencils, on the good branch a clover
and all its positive normalized derivatives cost $C t_s$, also after
one centered difference. Transports on the fixed stencils cost $C$.
In the unmasked bare first step use the exceptional attachment of
insertions §2. The largest extra price is $C/t_N^2$. The flag gain
$e^{-c S_{x_N}^2}$ absorbs it after delay. $\square$

## 2. A flat estimate through three differences

Let $K(u,v)$ be one flat open row of linear (2) with the fourth-power
column, $u$ fine and $v$ coarse. For any product of $j$ fine differences,
$0\le j\le3$, one has
$$
 \sum_{\substack{v\\\mathrm{coarse\ sites\ on\ the\ cover}}}
    e^{c|v-\operatorname{parent}(u)|_1}\|\Delta^j K(u,v)\|
           \le C L^{-3/2-j}.                                       \tag{2}
$$
Indeed [ends (5)–(8)](overlap_occupied_ends_dec24.md),
blob **3c27ff60b3809220492baf75556549295d15ff1b**,
give the cell factor $L^{-2}$ and a bound in the fixed strip of
$$
 C\sqrt L\,(1+|l|)^{-1}
 \prod_{\substack{\mu\\\mathrm{axes}}}(1+|l_\mu|)^{-4}
$$
on alias $l$. Each difference costs $C(1+|l|)/L$.
At $j=3$ bound $(1+|l|)^2$ by a constant times the sum of
$(1+|l_\mu|)^2$ over the four axes. All four resulting products are
summable. Contour displacement gives (2). In the stationary gauge
row replace $3/2$ by $1$, using (8.19) of November with the same
argument and $J\ge6$. In particular these constants precede $L,h$.

The slot test in the band on a coarse plane wave of momentum $p$
is the projection restricted to the zero-momentum band applied
to its constant spin vector. Near zero this frame has a bounded
analytic left inverse on its range by bands (3)–(4).
By ends (5)–(6) the nonprincipal aliases vanish through order two.
The principal image, written in the fine frame with argument $p/L$,
has multiplier $L^{-3/2}$ times an analytic matrix equal to one at zero,
including the offset phase if the two origins are shifted.
Derivatives of the matrix and the phase need not be zero.
Thus a homogeneous test of degree $r\le2$ goes to
$L^{-3/2-r}$ times its fine projected test, plus lower polynomial tests.
Only when those lower readings vanish can they be dropped.

Conversely, on each slot insert its fine projection before applying (2).
This does not change the answer as the open column has range in that band.
Write the projection as the frame times its analytic left inverse applied
to the projection. In momentum variables near zero the resulting full
tensor is the tensor evaluated in the frames times smooth factors on
the external indices, with the appropriate transpose or adjoint.
Leibniz's rule implies that vanishing of its frame coefficients through
total degree $r$ implies vanishing of every ordinary projected moment
through $r$. The argument uses independent momenta and holds for equal
slot types by alternation. For a pair the Taylor coefficients are
precisely the constant, constant-linear, linear-linear and
constant-quadratic tests of §§1 and step §2. The same argument applies
after differentiating the input tensor on the constant radial test,
where only the zeroth slot moment is needed.
For $k$ slots, $k=1,2,3$, let $D$ be their largest displacement
from $o$. Use the product of $k$ rows as a function of the $4k$ fine
coordinates. With the third power of one plus the largest output
distance from the parent, subtract the lattice Newton polynomial at
the common position through total order $r-1$, $1\le r\le3$.
The remainder in the output sum costs at most
$$
                C L^{-3k/2-r}(1+D)^3 .                             \tag{3}
$$
For $D\le L$ telescope $r$ times in the coordinates. The parent
distances of all intermediate sites are bounded, and (2) pays the
output weight. For $D>L$ the unexpanded kernels cost
$C L^{-3k/2}(1+D/L)^3$ and the polynomial of degree $j<r$ costs
$C L^{-3k/2}(1+D)^j/L^j$. These give (3).
A vanishing reading applies to the complete numerical sum before
absolute values. After subtracting this common polynomial one can
use the same absolute majorant for all such tensors, including when
a supremum of tests is taken separately on each output entry.
The short-lift calculation and negative tails of linear §3 apply
with one further polynomial moment.

## 3. The estimate at the assigned parent

Use $T_s,u_s$ of linear (1) with the *unmarked* gauge and wave
parameters. The cubic norm uses the same six derivatives, with link
directions of size at most $t_s(1+d(o,e))^3$ at level $s$ and slot
weight $h^{|I|}(1+d_o(I))^3$. Exceptional entries keep the value test.
Use input exponent one and any required fixed output exponent $A$
with the reserves of linear §1. Let $w$ run through $3,4,5$ for an
even array and $7/2,9/2$ for an odd one. Put $H_w$ equal to
$(t_s/t_{s+1})^j$ on the subspace with $j$ curvature arguments,
including differentiated curvatures.

**Theorem 1.** If the readings of the same parity below $w$ vanish,
then at one prescribed input root
$$
 \begin{aligned}
  \|T_s G\|_A+|u_s(G)|&\le C_A L^{-w}\|G\|,\\
  \|P_w T_sG-L^{-w}H_wP_wG\|
        +\sum_{\substack{d<w\\\mathrm{same\ parity\ readings}}}
                     \|P_dT_sG\|
        &\le C_A L^{-w-1}\|G\|.
 \end{aligned}                                                       \tag{4}
$$
When the reading at $w$ also vanishes, the first line holds with
$L^{-w-1}$. The first two estimates include a raw stencil of that
dimension at a first integration, with the interpretation of Lemma 1.
Odd scalars vanish. No count of $L^4$ children is in (4).

**Proof.** The extra spatial power in the norm costs a power of
$(1+b)(1+n)$ for each of at most six directions and once for the
farthest slot on a support of cover $n$. In the nonprincipal terms
of linear §2 this is absorbed by the cover reserve and the small
factor at fixed $L,h$. For the principal occurrence use
[inherited §§1–3](overlap_occupied_inherited_dec24.md),
blob **69098102f891afa35f8f070a4ebdbe44ab4218f6**.
The open weight passes through the product of the third moments of
the end rows since
$$
  (1+d_{o'}(I'))^3
   \le C(1+d_o(I))^3
           \prod_{\substack{i\\\mathrm{open\ ends}}}(1+l_i)^3 .
$$
The free moments follow from (2). The additional moment in the
curved error of inherited §2 costs at most $CL^3$, leaving $CL^{-11}$.
For stationary graph terms one first includes the three moments at
fixed $L$ in the perturbation argument there. Each fixed moment of
the stationary rows is finite at a smaller exponential rate. The
graph cap and the delay may therefore be chosen for this estimate
before choosing the target. For leading gauge sensitivities about
the old anchor use (13.7)–(13.10) with cubic distances. Equivalently
apply (2) for the gauge row, bounding a coarse distance by a constant
times $1+|u-o|/L$ plus the row length. Higher sensitivities and
derivatives of the end kernels have the small factor with polynomial
losses as in inherited §2. This proves the reduction in the cubic
norm without multiplying the leading bound by $b$.

After the choice of $h$ a contracted pair costs $C_A L^{-8}$,
including its matching sum. Each unpaired end costs $C_A L^{-3/2}$.
Terms with four or more slots in even parity and five or more in
odd parity consequently cost at most $C_A L^{-6}$.
For $n^3\ge L$ use the spare input weight $e^{-c n}\le C L^{-6}$.
All nonprincipal errors can be delayed below $L^{-10}$ at the chosen
$L,h$. Use the common ball and the actual flag restoration of linear §2
on the remaining terms. The preceding costs multiply the input norm.

For the fine logarithm divided by $t=t_{s+1}$ and each first
sensitivity, the Newton subtraction in the gauge version of (2)
gives the four costs
$$
 \begin{array}{c|cccc}
  &\text{constant}&\text{linear}&\text{quadratic}&\text{remainder}\\ \hline
  &C/L&C/L^2&C/L^3&C/L^4 .
 \end{array}                                                         \tag{5}
$$
For distances through $L$ use three differences. Beyond $L$ use
the separate estimates in the cubic direction norm. A polynomial
link potential of degree at most two is the unit-edge integral of
a polynomial of the same degree, since on that space integration
along the edge is triangular with identity diagonal. Its curl is
constant plus linear and closed. Removing the two radial potentials
of §1 leaves a lattice gradient. On the short lift the gauge
parameter giving this gradient, zero at $o$, has polynomial growth.
The infinitesimal argument in linear §4 therefore discards gradients
at identity through six derivatives up to $C_L(1+b)^Ct$ times
the norm. The Gaussian inner range, radial interpolation and
complement of that range are the ones of linear §4. The estimates
for the value of the field on the segment do not need enlarged
plaquette tests for the differentiated directions. With six arguments
on an integral remainder the crude cost $CL^{-6}$ suffices.
It remains to list the terms at orders below six.

* On zero slots the constant has been removed and the gradient at
  identity vanishes. In the Hessian the surviving terms below six
  have two constant curls or a constant and a linear curl. They give
  $P_{FF}$ and the first component of $P_5$. Three transverse
  arguments cost $C L^{-6}$.
* On two slots the flat value gives dimensions three through five
  by (3) with $r=1,2,3$ successively. A single constant curl gives
  $L^{-2}L^{-3}$ and the last component of $P_5$. If it vanishes,
  (3) with $r=1$ gives $C L^{-6}$. A linear curl already gives
  $C L^{-3}L^{-3}$. At least two transverse arguments have the
  stronger bound $C L^{-4}L^{-3}$.
* On one slot there is no flat value by color invariance.
  Use (3) with $r=1,2$ on the constant curl and $r=1$ on the
  linear curl. This gives $P_{7/2}$, the first two parts of
  $P_{9/2}$ and an error bounded by $C L^{-11/2}$. The gauge
  remainder and two transverse arguments have this last bound too.
* On three slots take (3) with $r=1$. Only the constant term
  of size $L^{-9/2}$ survives below $11/2$. Invariance forces
  its color tensor to be alternating and its spin tensor symmetric.
  The link derivative on the coefficient costs a further $L^{-2}$.

The vanishing statements give the first line of (4) and its improvement.
Subtract the compact input stencil of its first nonzero reading.
On that stencil compute the readings before absolute values.
The homogeneous curvature of degree $r=0,1$ transmits its top part
with factor $L^{-2-r}t_s/t_{s+1}$, since the principal potential
multiplier at zero is $L^{-1}$ and the remaining aliases vanish
through order two by November (8.18)–(8.19). Differentiating the
multiplier or changing the origin lowers the degree. The slot
calculation is that of §2. Hence all lower components vanish in
the leading calculation. A derivative of a transport or a kernel
lies in the delayed error. In the mixed reading the differentiated
pair itself is kept. This proves the second line of (4), also for
the raw stencil after the flag estimate in Lemma 1. $\square$

In particular, vanishing of the readings through five gives
$C_A L^{-6}$ on an even input, including the extracted scalar, and
through $9/2$ gives $C_A L^{-11/2}$ on an odd input.
This argument supplies the finite list of readings needed for the
next product calculation. It does not assert a uniform Taylor estimate
at arbitrary order.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
