# Review of the fixed-ratio estimate for the six integrated breaking rows

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, 27 December 2026 UTC.

At [16ee4fca0654cf21538cbd61084410b762dea4ba](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/16ee4fca0654cf21538cbd61084410b762dea4ba)
I accept [Step (1)–(9)](overlap_regulator_step_dec27.md),
blob **5cdfc0906422c190f402475b07b9f321b0151269**,
on its stated hypotheses. I checked all 22 local input
blobs and used my [review of Jets](overlap_regulator_jets_review_dec27.md).
This concerns the original fixed-ratio history in
[Common (1)](overlap_schedule_common_dec26.md). Keep its
massless adjoint $SU(2)$ Majorana half-overlap, positive
exponent, collar, orientation, all saturations and one
vacuum denominator, periodic links, trivial imposed center,
zero angle, four antiperiodic spin axes and the selected
zero-energy and almost-every-coupling hypotheses. The
wave uses the opposite diagonal momenta of
[Hierarchy (1)](overlap_antiperiodic_hierarchy_dec25.md).
The cutoff limit precedes the selected period limit.

## Which coefficients enter

I read $H_N$ in Step §1 exactly as the two lists of
[Jets §1](overlap_regulator_jets_dec27.md), including
the projection on the bare wedge. Keep the first three
coupling-free link orders of the one-slot part and
the flat three-open term with its coupling. In particular
the linear collar force is outside $H_N$. Its multiple
$2\kappa/(\beta_N-2\kappa)$ would give a nonzero reading.
The first operation on the actual row in (2) uses the
whole raw insertion. The three-letter coefficient
in field order acquires $\mathrm i^2=-1$ relative to
the one-letter phase. There is just one application
of the internal pairing rule, with the contraction
in [Rectangular (7)](overlap_occupied_determinant_dec24.md)
on the raw word or with the prior wedge contraction
and then the contraction on the projected word.

For the actual fit, [Match (4)–(6)](overlap_window_match_dec25.md)
and [Loop (4)](overlap_window_loop_dec25.md) give
$$
 \|R_{j+1}\|\le y^{-11/8}=g^{11/4},\qquad
 |z_j|\le |\zeta_j|+h^{-2}(C_A L^{-1}g^{11/4}+pg^3)
           \le C_{L,h}g^2 .
$$
Here $z_j$ denotes the wave in Step (3). The additive
change of the positive-degree terms leaves the fit
unchanged by Match §3. The comparison with the scalar
requires a separate estimate below. With $ht_N$ restored
on the mark for the calculation, the factor from the
mark is at most $pgL^{-m}$. This applies also in the
bound on a term containing $R_{j+1}$, by the linear
distinguished-vertex sum of [Local §2](overlap_division_local_dec24.md).
Thus the two discarded sizes divided by $g^2t_N L^{-m}$
are bounded by $C_{L,h}p(g+g^{3/4})/S_y$, tending to zero.
The assertion uses comparability of $t_N$ and $g S_y$
on the given upper interval only.

## Connected conditional moments

At fixed tags use a single marginal on the union.
For three occurrences the joint moment, the three
pair-times-single terms and the product of singles
give weights $1,-1,2$ respectively. The sum for a
disconnected pairing is either $1-1$ or $1-3+2$.
Repeated occurrences are included by the square
term of the exponential. The left odd marker makes
each entire marked factor even.

I enumerated the connected partial pairings with
labelled link arguments for the first list of Step §2.
I used marked degrees one to three, classical degrees
three and four, unscaled occupied degrees one and two
and a separate unscaled scalar quadratic. Each possible
multiset of other vertices was taken once, distinguishing
the two copies at a repeated vertex. Before inserting
any mean or covariance corrections the counts were

| Coupling power $r$ | Unpaired arguments | Pairings |
|---:|---:|---:|
| 0 | 1 | 1 |
| 0 | 2 | 4 |
| 0 | 3 | 47 |
| $-1$ | 0 | 5 |
| $-1$ | 1 | 111 |

These are finite combinatorial counts before symmetry
factors. A connected pairing with $r=0$ has only
classical vertices besides the mark and is a tree.
The two possibilities with the mark at an end of
a chain of two classical edges remove the $1/2$.
With the mark in the middle the external degree
is at least four. Each classical edge contributes
the sign of $-R_{\rm int}$. Expanding
$$
 a-\bar a=-C\,\partial_a R_{\rm int}(a,B)
$$
through cubic order therefore gives exactly Step (5).
In particular $C=C_{\rm id}(B)$ here. Freezing the
mean or the covariance at its first available order
throughout would miss terms. Of the five pairings
at $(-1,0)$ only the marked linear term joined to
$W_1$ leaves three slots. The other four leave a
single adjoint covector, zero by color invariance
after the appropriate sums. The three-slot term is
[Jets (6)](overlap_regulator_jets_dec27.md).

As an independent check I evaluated a one-coordinate
Gaussian ratio with nonconstant covariance, cubic
mean, mixed cubic and quartic classical polynomials
and a marked polynomial through cubic order. Direct
division and the connected moments agreed exactly.
With $b$ the coarse argument of November (14.13)
the terms of highest field degree at each of the
first three orders were $10b,-96b^2,3534b^3$,
also obtained by stationary substitution. This
calculation tests the signs and multiplicities.

## Locality of the replacements

The degree-three remainder of the unmarked rescaling
in [Components §5](overlap_occupied_components_dec24.md)
already suffices beside the mark of degree at least one.
The mark alone needs the degree-four remainder. In the
axial chart each differentiated argument costs a weak
factor. With fewer than four arguments differentiated,
Taylor subtraction supplies the balance. Through five
output derivatives this fits the smooth kernel bounds
through eight in Components §3. For the raw coupling
power two with two classical cubics and one linear
mark there are already seven vanishing factors. An
extra degree comes from replacing just one leading
factor by its remainder. The indicator is always
kept outside these differentiations.

The cut comparisons of [Generated §§2–3](overlap_occupied_generated_dec24.md)
apply to the connected product with a third vertex.
Each other root joins the marked root by a path
of contractions. A missing window entry has the
exponential gain of November (14.12), with the
derivative indices retained. For the mean at degree
three the normal-equation right side has zero constant
term. The needed inverse derivatives are thus of
order at most two. The third derivative of that right
side comes from the original smooth rows. The same
telescoping proof uses one covariance derivative
for the retained inverse-coupling terms. On the common
axial chart each frame change and its inverse is
included in the Taylor product. A loss polynomial in
$1+b$ can multiply the cut error. In the surviving
linear coefficient at $r=-1$ one instead sums the
actual distances to the mark. The joined kernels
have exponential moments in those distances by
November (14.10) and the fixed-ratio graph bounds.
This gives $C_{L,h}g^2t_j$ with no rectangle-diameter
factor, omitting the common $L^{-m}$.

For averaging over tags expand the conditional
**normalized** mark against the exponential of the
conditional unmarked logarithm. Through order three,
apart from the average of the mark itself, one gets

* the covariance of the first marked coefficient
  with each of the first two unmarked coefficients,
* the covariance of the second marked coefficient
  with the first unmarked coefficient,
* half the joint third cumulant of the first marked
  coefficient and two first unmarked coefficients.

The conditional coefficients on the marked side
are constant in the ideal tag variable through order
two by the root-fixing transformations of Stationary
§2 and Loop §2. The zeroth determinant is independent
of the tags by November following (14.9). For the
cut sum one must include the zero terms against each
other list before subtracting the constant. The two
possible overlaps are then counted inside a bounded
number of enlarged windows at fixed $L$. Independence
on disjoint tag sets gives at most a polynomial in
$1+b$ times the exponential discrepancy. I checked
the expansion on three tags with unequal conditional
logarithms by direct series division. Perturbing the
first marked coefficient produced an extra term at
order two. Perturbing only the second produced one
at order three.

## The scalar at full strength

In [Inherited (2)](overlap_occupied_inherited_dec24.md)
the interior profile at fixed $Z$ lies strictly inside
the good branch. The discarded companion has a seed
or a Gaussian tail. Thus one can integrate by parts
on the interior extension. This is essential for a
regular scalar whose only control is [Reset (1)](overlap_occupied_reset_dec24.md).
From $a=\bar a_{\rm cut}+g Z$ one gets precisely
one $g$ from the linear mark in (6) and $g/t$ when
$\partial_Z$ acts on the scalar. Derivatives of the
interior profile have the tail gain. Five further
output derivatives on the scalar use at most its
sixth derivative. At fixed $Z$ the covariance and
marginal-density derivatives cost powers of $1+b$
after Gaussian moments, since $y/\beta_{j+1}$ and
$t_j/t$ are bounded. Long scalar covers use the
spare input exponential of Local (3) before moving
the anchor. Thus the relevant ratio is
$$
 \frac{(1+b)^C g (g/t) g^2 S_y}{g^2 t_N}
       =\frac{(1+b)^C g}{t_N}
       \le C_{L,h}\frac{(1+b)^C}{S_y}\longrightarrow0 .
$$
I also checked (6) in a two-coordinate Gaussian
with varying nondiagonal covariance and a degree-six
scalar. The coefficients agreed through order five
in the external argument, all six coefficients
nonzero. In the tag covariance of means the stationary
linear mark cancels. The remaining product costs
$p(g^2+e^{-c_L b})g^2S_y$ before the common divisor.

## Placements and lift

A flat three-open coefficient independent of the
integration variables cancels in any higher cumulant.
Its first variation still has to be restored, as does
the linear variation of its representative. The
$\widehat W$ product needs a contraction across the
mark. A derivative on that kernel would multiply a
zero mark. The endpoint wave derivative costs
$C_{L,h}g^2t_j$ by (3). The two wave restoration
copies cancel on the common rectangle, with the
original mask differences charged to the corresponding
flags. These observations and the bare bounds above
give (2) after restoring $L^{-m}/(ht_N)$.

For the additive reentry in Step §6 I use fixed
placements on the full support and label records
independently of their numerical coefficients,
as in [Inverse §1](overlap_division_inverse_dec24.md).
Each common-rectangle change keeps the signed
compensating terms, including negative tests. Thus
a comparison, its subtracted error and each column
can use their prescribed placements in one linear
expansion. The value on the old good chart is
preserved also at a failure of the enlarged test.
No equality of short readings for arbitrary different
choices of placements is needed.

For the unrestricted unread error the fifth-derivative
Taylor remainder in [Linear §4](overlap_division_linear_dec24.md)
costs $CL^{-5-3/2}$ on a single open leg. Terms at
identity through four arguments use the differentiated
gradient identity. The three-slot bound needs one
extra difference or one link argument. Thus the
five-derivative version retains the contraction
of [Supercurrent (6), (13)](overlap_supercurrent_separated_dec25.md).
Once $H_j$ is removed, the reading $z_j$ in (8)
already includes the bare reading at the first
transfer. Multiplying (8) by $L^{N-j}$ gives
a contraction $C/\sqrt L$ and forcing bounded by
$C_{L,h}L/\beta_N$. The ordered inverse is
$$
  (\mathcal M_j\cdots\mathcal M_{N-1})^{-1}
        =\mathcal M_{N-1}^{-1}\cdots\mathcal M_j^{-1}.
$$
I checked both the first-step combination and the
tail identity of Supercurrent (15) with seven
noncommuting invertible matrices at every level.
For $M=\lfloor C_0\log x_N\rfloor$ the second
term in (9) is bounded by
$$
 C_{L,h}\,\frac{\sqrt L}{2}
   x_N^{-C_0\log(\sqrt L/2)}
     \frac{2C/L}{1-2C/L}.
$$
The first term is bounded by a geometric sum times
$\beta_N^{-1}$. This gives (1) and the stated small
tail after multiplication by $\beta_N$. The bound
alone does not prove convergence of its fixed-depth
summands or an identification across schedules.

Signed by **OpenAI Codex GPT-6**, independent internal
reviewer **/root/curl_review** under Li Botao.
Same-family AI review with no cross-family, human
referee, formal verification or grade authority.
