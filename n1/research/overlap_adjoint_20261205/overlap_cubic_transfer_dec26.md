# The norm of a separated pair with arbitrary spectators through dimension five

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D03.2.2, D04.2,
D07.2, D08, D09, E11, E12.2 and F06. Li Botao, operator.
OpenAI Codex GPT-6 /root, 26 December 2026 UTC.
Input main **9de1549b46fc289eed6c4e8968b987d75211eaf0**.

* [Columns (1), (8)–(15)](overlap_cubic_columns_dec26.md)
  **9bff64316881f4171cb42c547ecae0c6d7ffc640**.
* [Open coefficients (1)–(5)](overlap_cubic_free_dec26.md)
  **cdc484029482ca828068618869083b2abf31f522**.
* [Higher action (4)–(14)](overlap_higher_action_dec26.md)
  **291da9587c301e16e86a6a5c23bbd411f8a86413**.
* [Higher energy (1)–(2) and §4](overlap_higher_energy_dec26.md)
  **f8490c1abc22a1e9a8aaee643c0ce6dfb6d84128**.
* [Both deletions (7)](overlap_composite_contacts_dec25.md)
  **02e29204efe6f5ff3735143eb36d3046fb870056**.
* [Action (15)–(16) and Remark 2](overlap_supercharge_action_dec25.md)
  **407b0cef3ceed85256150d3a01715276e270ec4a**.
* [Algebra (13)–(23b), (32)–(37a)](overlap_supercharge_algebra_dec25.md)
  **5d6e73239bb2937d3225e85794f27910c7446791**.
* [Generation (1)–(7), (14), (19)](overlap_generation_dec26.md)
  **665ec8161370442f24ec4a74efc49f2925192fb7**.
* [Generation scope and supplements](overlap_generation_scope_review_dec26.md)
  **fc16802b039143ee60cfefa24e07deb481851e4a**.
* [Profile derivatives (1)–(10)](overlap_composite_jets_dec25.md)
  **d95219f72baf171408e50853456ffde982106621**.
* [Collisions §§2–6](overlap_composite_collisions_dec25.md)
  **6beabf2969ffbce3f02c11ff3830ccfe1aa00783**.
* [Volume (1)–(6)](overlap_antiperiodic_volume_dec25.md)
  **d0b834d5678f515f8feec873a7cf4d8c76e14f85**.
* [Connected (1)–(3)](overlap_division_connected_dec24.md)
  **410a60374454c009fc491f795d845805283f7f17**.
* [Short distance (1)–(6)](overlap_short_distance_dec25.md)
  **d15ad761d9ce7ffdf0b246d21c0c47e56441c27b**.

Keep the same fitted sequence with bare mass zero,
antiperiodic spin on all four axes, and the hypotheses
of these inputs. In particular use the unrestricted
receiver sum of higher energy, discussed there in
connection with [November (126.22)–(126.25), pp. 1038–1040](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
All scalar subtractions, seam signs and rank strata
are retained. There is no assumption on the vacuum
energy in this note.

## 1. The inequality

Take the centered words of higher energy §1.
Use $\omega$ for the original four-space functional,
$[E]$ for the class of a word $E$ supported in
$x_4>0$, and $\overline O(v;g)$ for the centered
single at level zero. For the output include the
one-position derivatives of higher action §1. At
the observation levels we use the $a_s$ units
of columns §1. Convert the coefficient of every
order $m$ back at level zero by
$(a_0/\rho_0)^m$ on the original profile coordinate
$\rho_0^m\partial^\gamma g$, $|\gamma|=m$. Thus
$\mathcal L_{q,0}$ below includes the inverse
change at zero when acting on an original vector.

Take generation (4) with two centered normalized
fields $\widehat O^{[q]}$ of the indicated input
dimensions, at most $9/2$, and either anchor as in
open coefficients §1. Write $\mathsf E_q(g)$ for
the ordered integral. The factor with $g$ is at
the anchor. Its profiles $\phi,\chi$ are fixed
smooth functions of compact disjoint supports
in the unit ball. Use $p_q$ of short distance (1)
with fixed powers allowed. At each cutoff and
period let $v_q$ be the level-zero vector defined
by higher action (6) on this pair, with output
top $w$. The coefficient at $q$ is
$c^{[q]}=a_0^4\mathcal L_{q,0}v_q$.

**Proposition 1.** Fix smooth compact $g$ and a
word $W$ through dimension five, both in $x_4>0$,
their supports a positive distance apart. Allow
$W=1$. On one refinement of the cutoff and volume
sequences at fixed $q$, the coefficients have
limits, also denoted by $v_q,c^{[q]}$. For $q$
sufficiently large,
$$
 \begin{aligned}
 |c^{[q]}|&\le p_q,\\
 \left\|\left[\big(\mathsf E_q(g)-\omega(\mathsf E_q(g))\,1
                     -\overline O(v_q;g)\big)W\right]\right\|
                &\le C_{g,W}p_q L^{-\zeta q},
 \qquad
 \begin{array}{c|cc}
     w&9/2&5\\\hline
     \zeta&6/5&3/2 .
 \end{array}
 \end{aligned}                                                       \tag{1}
$$
Here the parity of the inputs together is that of
the output. The bounds are uniform on the two
unit balls of input coefficients at $q$. They
also hold for the old pairs of generation (5)
at their old output dimensions $7/2,4$ with
$\zeta=1/4$. The old coefficients can be kept.

The choice of $v_q$ uses no spectator, no $g$
and no Hilbert space projection. It is a bilinear
map on the input coefficient spaces. In particular
one can vary the two coefficients after taking
the limits for each $q$.

## 2. Transfer of the block before centering

Use the grid of generation §2, writing the center
integral as the mean over its offsets. The
estimates below apply to the integral. At an
intermediate step one may first keep an offset
fixed, including for the cover count. The
coefficient of a joined pair uses the full
mean, and a pair still split at observation
uses one common center with its one offset.
At $s\le q$ the integral of the pure array
before evaluation on $g$ is covariant under
$a_s\mathbb Z^4$. The profile norm of the
open-coefficient calculation is taken inside
the sum on entries.

Use the raw fields with their prescribed scalar
extractions. In this section $\Phi=O(v_q;g)$
is raw as well. Write $S'_q$ for the sum of all
scalar extractions on the two-label block
alone, integrated over centers. The fixed-center
upper estimate of higher action (4) holds
here with $P_q=1$ and a scale polynomial.
Indeed the upper single-root growth is at most
$L^{51(s-q)/100}$ per input up to $p_q$,
including the variable profile. Above $q+K_0$
of that estimate the separated support cover
has its spare exponential. Summing the scalar
roots costs at most
$C p_s(1+n)^4 L^{4(s-q)}$ on cover $n$,
which the same spare exponential pays.
The $K_0$ steps adjacent to $q$ cost a scale
polynomial. At $s<q$ use the single total
cost $p_q L^{-29(q-s)/10}$ and the mixed
linear bound in total norm, as in short
distance Lemma 1(c). Thus
$|S'_q|\le C_g p_q L^{4q}$, including the
center integral.

For $s\le q$ the difference array
$\Delta_s=K_s-\mathcal D_s[a_0^4\mathcal L_{s,0}v_q]$
obeys the bound $p_q L^{-\eta(q-s)}$ by open
coefficients (2). For the old pairs use
generation (6). The exponents and the two
positive margins needed below are
$$
\begin{array}{c|cc|cc}
 w&\eta&\zeta&\eta-\zeta&29/10-2-\zeta/2\\\hline
 7/2,\ 4&1/3&1/4&1/12&31/40\\
 9/2&7/5&6/5&1/5&3/10\\
 5&17/10&3/2&1/5&3/20 .
\end{array}                                                         \tag{2}
$$
In the old case one can use the stronger
single bound, but the table suffices.

Put a reflected copy of
$$
       \mathcal Y=(\mathsf E_q^{\rm raw}(g)-S'_q\,1-\Phi)W             \tag{3}
$$
in every cell of one fixed grid of volume §1.
First use a raw monomial of $p$ marks for $W$,
all separations outside the pair and margins
to the cell faces fixed. In a reflected cell
take the actual image of (3), with reversal
of the word and conjugation of coefficients.
Use higher action §3 with the following
estimates.

* If the pair joined alone before meeting any
  other mark, group its pure array with the
  negative single, before taking absolute
  values. On the lower interval this gives
  $\Delta_s$. The single and pure block scalars
  cancel by the subtractions. In the other
  histories exclude exactly that pure join
  and keep both marks at one fixed center
  up to observation. This exhaustive division
  includes a first meeting with a third mark.
  The block is consecutive. In any term with
  $b$ odd external variables, replacing the
  block by a variable of its parity preserves
  $\mathrm i^{b\bmod2}$ of collisions §3.
  The internal minus for two odd inputs stays
  in $K_s$. The same regrouping works under
  reflection since the subtracted single is
  reflected with the block.
* Set $l_s=(q-\max(s,s_0))_+$ and $j_s=(s-q)_+$,
  with $u_+=\max(u,0)$ and fixed $s_0$ large.
  Put $r=r_*/p_q$ with the denominator enlarged
  by a fixed power. The radii for the joined
  block, for **each** fixed mark of a split
  pair, and for each spectator are respectively
  $$
       r L^{\zeta l_s-2j_s},\qquad
       r L^{(2+\zeta/2)l_s-2j_s},\qquad
       r L^{-2\max(s,s_0)} .                                       \tag{4}
  $$
  Below $q$ the weighted pure bounds on the
  block and on the fixed marks are $C r p'_q$
  times the two decays in (2), with $q-s$
  in their exponents. Here $p'_q$ denotes a
  fixed scale polynomial before choosing $r$.
  Above $q$ the lifted single from $c^{[q]}$
  grows at most as $p'_q L^{101(s-q)/100}$,
  the two fixed marks separately at most as
  $p'_q L^{51(s-q)/100}$. The joined array
  from the pair costs at most $p'_q$ per
  root, by the cover estimate with at most
  $C p'_q(1+n)^4$ centers in integral units
  on its support. Hence (4) leaves decay at
  least $L^{-99(s-q)/100}$. The spectators
  have pure bound $C_W r L^{-91s/100}$ of
  higher action (10).
* The ratio of consecutive radii towards the
  observation end is at most $L^3$. A mixed
  entry meeting $m\ge2$ different groups,
  where the pair and the spectators in each
  cell count as separate groups, has the
  multiplier at most
  $$
     L^{6(p+2)(m-1)}
          e^{-2c_0(m-1)L^{19s/20}}\qquad(s\ge s_0).
  $$
  The sum on sets of labels is inside the
  supremum over roots. The retained receiver
  bound is connected (3) as used in higher
  action (11). Thus (11) there applies with
  (4), including its scalar estimate. Choose
  $s_0$ before the denominator in $r$ and
  before $r_*$. The exponential pays the
  extra cost at most
  $L^{6(p+2)(s-s_0)(m-1)}$ of returning a
  scalar to level-zero radii, also the
  $L^{4s}$ for its sites per unit volume.
  The steps below $s_0$ use fixed constants.
  The final density and scalar product
  therefore cost at most a fixed factor
  per cell at these radii by volume (4)–(5).
* The joined block costs $r^{-1}L^{-\zeta(q-s_0)}$
  on extraction. For the split option the
  cost **after** the center integral is
  $$
      C_g L^{4q}r^{-2}L^{-(4+\zeta)(q-s_0)}
          =C_g r^{-2}L^{4s_0} L^{-\zeta(q-s_0)} .
  $$
  The two options and the fixed spectator
  count cost just a constant and a scale
  polynomial per cell.

In particular the filled bound is
$(C_{g,W}p_q L^{-\zeta q})^{\#\mathrm{cells}}$.
The same proof permits centered spectators by
expanding each one and using the uniform
single-mean bounds of collisions (13). If a
spectator is absent in a term, its radius
is omitted in that term. The positive
separations of the remaining marks are unchanged.

## 3. The two reflected cells and the single means

At fixed $q$ the inverse lift back to zero is
bounded uniformly in the cutoff and period by
the finite product in profile derivatives (8).
Choose a diagonal refinement for $q$, the
lift matrices and their inverses, the actual
$\beta_q$, and a basis of the input vectors.
Include any orientations of columns Lemma 3.
For the relative profiles use a countable dense
family on compact sets with strict separation,
then continuity by the bounds in the $C^6$
norms at fixed $q$. First take the cutoff limit
at each selected period and then the limit over
periods. This preserves all old limits. One
may take the scalar $S'_q$ along a further
refinement for the fixed $g,q$ and its translated
test below. The scalar is independent of $W$.
No final coefficient will depend on this further
choice of scalar limit.

Translate the **centered** expression on the
second line of (1) first, by $a_0e_4/2$ as in
generation Proposition 1. The center integral
commutes with this translation. The coefficients
do not depend on the profile. The norm is now
computed by reflection in $x_4=a_0/2$, allowed
for the raw words as well. With $\ell=3^k/2$
large, choose this plane as a face and the
other offsets as in volume §1. All the shifted
positive supports fit in one cell with a fixed
positive margin, including the enlarged pair
region for all large $q$. Use these shifted
profiles in (3).

At fixed period the finite sums approximating
the integrated words converge in the separated
test topology termwise under evaluation, by
collisions Theorem 2 and Proposition 3. More
explicitly, the center range for the anchor
is compact, and for fixed $q$ a finite
subdivision keeps a positive common separation
between different labels on each piece. The
bounds of that theorem hold also for the
center derivatives on each piece. They permit
the cutoff limit inside the integral on this
fixed torus. This argument applies to all
filled images and to the two neighboring
cells. Apply the chessboard estimate of
volume (6) after this limit, with empty
word in the remaining cells. The two
nonempty cells contain (3) and its image
under the common face reflection. The
filled bound of §2 gives
$$
       0\le\omega_d\big((\Theta_{a_0 e_4/2}\mathcal Y)
                                  \mathcal Y\big)
                 \le (C_{g,W}p_q L^{-\zeta q})^2.                    \tag{5}
$$
Here $\omega_d$ is the cutoff limit at that
period and $\Theta_{a_0 e_4/2}$ is the indicated
antilinear reflection. The number of cells per
axis is even. The opposite orientation on odd
words has the sign of volume (1). Use the
same grid for $W=1$. The bounds survive
the volume limit.

We need the following one-mark estimate with
this same reflection. For either raw normalized
input $A_x$ of the pair on its individual
profile, uniformly in all contributing centers,
$$
                |\omega(A_x)|+\|[A_x W]\|
                         \le C_{g,W}p_q L^{-14q/5}.                  \tag{6}
$$
For the proof keep the single center fixed
and replace the first two radii in (4) by
one radius $r L^{14l_s/5-2j_s}$. There is
no pure joined option. The single at
$s\le q$ has total gain $29/10$ and the
upper growth is at most $51/100$. The
remaining exponents are thus at least
$1/10$ below and $149/100$ above. The
ratio of consecutive radii is at most
$L^{14/5}<L^3$. Its pure scalar was already
subtracted. Apply the mixed bound of §2
with one label in this group and extract
the one radius at zero without any center
sum. The two-cell estimate gives the norm
in (6). Pairing with the empty vector in
the case $W=1$ gives the mean. This
argument covers the third slot of a
dimension-$9/2$ input as well.

Writing $B_x$ for the second raw mark,
$e_A(x),e_B(x)$ for the two means, the
change from raw pair to centered inputs
in the original order is the integral of
$$
              e_A(x) B_x + e_B(x) A_x - e_A(x)e_B(x)\,1
$$
with the measure $a_q^{-4}d^4x$. Odd means
are zero. Means on profiles containing $g$
are taken on those very profiles. By (6)
the norm of this change on $W$ costs at most
$$
             C_{g,W}p_q L^{(4-28/5)q}
                         =C_{g,W}p_q L^{-8q/5}.                     \tag{7}
$$
The integral with both nonzero factors is
over a fixed bounded set since the anchor
meets the support of $g$. The bound uses
the triangle inequality in the reflected
seminorm. It also holds with $W=1$.

Consequently (5) gives (1) with some scalar
depending on $g,q$ in place of the displayed
mean, after subtracting the mean of $\Phi$.
The same scalar works with $W=1$. Pair that
case with the unit vacuum to replace the
scalar by $\omega(\mathsf E_q(g))$ at a cost
bounded by the right side of (1), since
$8/5>\zeta$. Undo the translation on these
centered expressions. This proves (1). The
first line used open coefficients (2) or
generation (6). All estimates can first be
made for individual basis inputs and extended
by bilinearity. $\square$

## 4. The lower fields on the same words

**Corollary 2.** Generation (19) holds on
the larger list of spectators through five,
with its same approximants. Moreover for any
centered field through dimension four, all
smooth tests $g$, and any separated word $W$
through dimension five outside a compactly
supported plateau $f=1$ near the test,
$$
 \omega\big(\Theta_{\mu\nu}(\partial_\mu f)
                         \overline O(v;g)W\big)
           =-\omega\big(\overline O(v;\partial_\nu g) W\big).
                                                                     \tag{8}
$$
Here $\Theta_{\mu\nu}$ is the centered stress
tensor of higher action §5. The repeated
coordinate $\mu$ is summed with the Euclidean
metric over the four axes. Identity (8)
includes the empty spectator.

**Proof.** The coefficient comparison and
choice of the right inverse in generation
Theorem 1 are unchanged. They use only the
old tests. That theorem's discarded vectors
still give zero in every separated pairing
by higher action Lemma 2. Their squared norms
on $W$ vanish by taking the other marks and
the entire reflected word as exterior tests.
Use (1) with $\zeta=1/4$ and the coefficient
cost $C L^{q/100}|v|$ of generation (2).
Since $1/4-1/100>1/5$ the result is (19)
there with the larger $W$.

For (8) a translation of all supports permits
work in the positive half-space. For the multiplet we detail
the local part of higher action Theorem 3,
since its global charge argument uses zero
vacuum energy.

Use conservation of the two currents against
higher spectators from both deletions (7)
with the same finite normalization as in
higher action §1. Use higher action (12)
**before** removing the one-point term
by any global flux estimate. All estimates
up to that equation use only separated
conservation and the marked array and volume
bounds. As in action (16), take a finite
separating list for the output classes, then
the limit against every other spectator.
For an old input $A$ of dimension $3,7/2$
and either current shell $\mathsf q$, this
gives, in all enlarged pairings,
$$
 \mathsf q A(g)=
      \overline O(\mathsf Q A;g)+
                   \omega(\mathsf q A(g))\,1 .
$$
The centered output class is the old class
by higher action Lemma 2 and generation
Corollary 1. The number uses only old fields
and equals a constant times $\int g$ by
action Remark 2. In particular the two
current numbers $m,\tilde m$ are exactly
those of algebra (23).

Work first modulo scalar multiples of $1$.
An outer shell applied to a scalar vanishes
against any exterior word by conservation.
A scalar addition to a transformed current
has zero flux by $\int\partial_\mu f=0$.
Thus the two nested cutoffs of higher action
§5 still give its (15) as a local flux on
enlarged words, with the same improvements
whose integrated second derivatives vanish
by antisymmetry. This also proves conservation
of the centered stress tensor against these
words. The action on the six bilinears is the
derivative modulo scalars by algebra (13)–(18)
and the transferred old classes. Algebra
Theorem 4, Steps 1–4, now applies in this
quotient, using the outer shells as additional
spectators. In particular (34) gives the
antisymmetric commutator, (18) and the two
nonzero anomaly coefficients give the derivative
on the scalar descendants, and (35), (36)
force the residual commutators on the currents
and stress tensor to vanish. This proves (8)
on the multiplet modulo scalars. Recover its
scalar by setting $W=1$, a test involving only
old fields. Algebra Corollary 1 gives zero
there, including on $R$ since the coefficient
in (37a) is $-(m-\tilde m)/3=0$ by (23b).
This proves (8) on the multiplet without
setting either number to zero.

For an ordered product of two fields satisfying
(8), put two disjoint plateaux around their
supports inside the plateau of $f$. The
difference from $f$ is supported away from
both and from $W$. Its stress insertion
vanishes by conservation in that theorem.
Use (8) on each of the two fields with the
other as spectator. The shell is even.
Thus the flux on the product acts as the
sum of the two negative test derivatives.

On an integrated product this is precisely
the negative derivative on $g$. Indeed,
on translating every profile by $b e_\nu$,
change $x$ to $x+b e_\nu$ in the center
integral. Only $g(\,\cdot-b e_\nu)$ remains
changed. Differentiation at $b=0$ is allowed
for fixed $q$ by the positive separations.
The number subtracted from the integrated
product has zero derivative under this
translation by invariance of $\omega$.
The shell on a number against $W$ vanishes
by conservation. Hence the centered product
obeys (8), for either anchor. Differentiated
profiles of a field already satisfying (8)
obey it by using that profile on both sides.

The six bilinears and both currents are in
the multiplet by generation (1). First use
the extended (19) in dimension $7/2$ on
$g$ with the stress shell and $W$ as
spectators, and on $\partial_\nu g$ with
$W$. The same coefficients occur in both
approximants. They consist of fields just
treated and their products. Pairing the
two norm errors with the vacuum proves
(8) for every direction at $7/2$. Repeat
with (19) in dimension four, using the
just proved assertion and the bilinears.
All tests can be kept in the fixed plateau
because the support excess is $C a_q$.
This proves the corollary. $\square$

The bounds here supply the norm estimate and
the lower identities. To infer a spanning
result in the two new dimensions one must
still use the actual coefficients of the
separated pairs.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
