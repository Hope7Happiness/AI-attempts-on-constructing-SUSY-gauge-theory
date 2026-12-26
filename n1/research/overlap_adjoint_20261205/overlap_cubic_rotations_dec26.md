# Angular stress flux on the enlarged separated fields

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D03.2.2, D04.2,
D07.2, D08, D09, E11, E12.2 and F06. Li Botao, operator.
OpenAI Codex GPT-6 /root, 26 December 2026 UTC.
Input main **9de1549b46fc289eed6c4e8968b987d75211eaf0**.

* [Generation through five (1)–(15)](overlap_cubic_generation_dec26.md)
  **24f73b8d3d96abf7bcd961073323e04b9f25583e**.
* [Pair transfer (1)–(8)](overlap_cubic_transfer_dec26.md)
  **6f13d2be78c429b30bcdad94ad9b430f1252cc27**.
* [Open coefficients, Lemma 1](overlap_cubic_free_dec26.md)
  **cdc484029482ca828068618869083b2abf31f522**.
* [Columns (1)](overlap_cubic_columns_dec26.md)
  **9bff64316881f4171cb42c547ecae0c6d7ffc640**.
* [Higher action (1)–(16)](overlap_higher_action_dec26.md)
  **291da9587c301e16e86a6a5c23bbd411f8a86413**.
* [Higher energy §§1–4](overlap_higher_energy_dec26.md)
  **f8490c1abc22a1e9a8aaee643c0ce6dfb6d84128**.
* [Projection (7)–(11)](overlap_higher_projection_dec26.md)
  **b10f9f6848ef295404d57761261cc4d8e24e401d**.
* [Generation through four (19)–(25)](overlap_generation_dec26.md)
  **665ec8161370442f24ec4a74efc49f2925192fb7**.
* [Algebra (17), (38)–(39a)](overlap_supercharge_algebra_dec25.md)
  **5d6e73239bb2937d3225e85794f27910c7446791**.
* [Rotations (1)–(4), (22)–(27)](overlap_rotations_dec26.md)
  **85f13a2f3805d247d5966581607b14f31523f1a6**.
* [Stencils (4)](overlap_composite_five_dec25.md)
  **887396f0de5db114c2be7fd4cd506b53b65eb821**.
* [Profile derivatives (1)–(10)](overlap_composite_jets_dec25.md)
  **d95219f72baf171408e50853456ffde982106621**.
* [Collisions (12)–(16)](overlap_composite_collisions_dec25.md)
  **6beabf2969ffbce3f02c11ff3830ccfe1aa00783**.
* [Sectors (a)–(e)](overlap_clustered_sectors_dec25.md)
  **ae5e9fe1fcda522f1bd1a6995dfafc151b35fb0b**.
* [Selected sequence, Theorem 1](overlap_vacuum_energy_zero_dec26.md)
  **d87fb1310b7d3b671f2ba9de82f79f0a4be96c0a**.

Use the hypotheses of these notes and of
[November Theorem 8.1 and §122.2, pp. 47–48 and 992–994](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Take the selected massless four-axis antiperiodic
trajectory with $e=0$, where $e$ is the vacuum
energy density of the charge normalization.
In particular the outer angular flux of projection
(11) vanishes on every word through five. This
note identifies the **inner** action at an
individual field.

## 1. Coefficients and local fluxes

Use the parity spaces with top $w=9/2,5$ of
higher action §1. They include all lower
coefficients of that parity and all allowed
one-position derivatives of the profile. Denote
the centered field by $\overline O(v;g)$.
Take the quotient by the common kernel of
$$
          v\longmapsto\omega(\overline O(v;g) W)                     \tag{1}
$$
for all compact smooth $g$ and all words $W$
separated from its support. Here $\omega$ is
the original four-space functional and $W$
may use all the fields through dimension five.
The quotients are finite dimensional. The lower
field spaces embed modulo their own kernels,
since the tests are the same. Use the same
centering and coefficient spaces in the
components.

Use the centered symmetric stress tensor
$\Theta_{\mu\nu}$ of higher action §5. For a
plateau $f$ equal to one near an insertion
and supported away from its spectators, let
$\mathsf M_{\rho\sigma}$ denote insertion of
$$
       \Theta_{\mu\sigma}(x_\rho\partial_\mu f)
                      -\Theta_{\mu\rho}(x_\sigma\partial_\mu f),
               \qquad \rho\ne\sigma .                               \tag{2}
$$
All profiles here are smooth with compact
support. Repeated coordinate $\mu$ in a
divergence uses the Euclidean metric sum over
the four axes. The variable $x$ is the argument
of the stress profile. The choice of plateau
does not matter, by conservation and symmetry
of $\Theta$. Indeed for a difference $h$ of
plateaux, apply conservation to $x_\rho h$
and $x_\sigma h$ away from the marks. The
remaining terms are
$-\Theta_{\rho\sigma}(h)+\Theta_{\sigma\rho}(h)=0$.
Using disjoint plateaux, (2) on a word is the
sum of the individual actions. It is even.

**Theorem 1.** On each quotient (1) there
are unique linear maps $\Sigma_{\rho\sigma}$
such that in all separated exterior pairings
$$
 \mathsf M_{\rho\sigma}\overline O(v;g)
  =-\overline O\big(v;(y_\rho\partial_\sigma
                         -y_\sigma\partial_\rho) g\big)
                      +\overline O(\Sigma_{\rho\sigma}v;g).          \tag{3}
$$
Here $y$ is the argument of the field profile.
These are the infinitesimal actions on directions
of a continuous representation $D$ of
$\operatorname{Spin}(4)$. For every lifted
rotation $u$, writing $u$ also for the rotation
of positions, one has
$$
 \omega\left(\prod_{\substack{i\\\mathrm{ordered\ marks}}}
            \overline O(D(u)v_i;g_i\circ u^{-1})\right)
   =\omega\left(\prod_{\substack{i\\\mathrm{ordered\ marks}}}
            \overline O(v_i;g_i)\right).                             \tag{4}
$$
This agrees with the previously constructed
action through dimension four. On the central
lift of a full turn the sign is the original
parity. The identities hold with the same
matrices in almost every component. No choice
of irreducible decomposition for the new
quotients is required.

## 2. The gain from the relative position

Take a smooth $\chi$ of integral one supported
in a small ball about zero, and $\phi$ smooth
compact, one near that ball. Keep their supports
in the unit ball. Let $z$ be a center, and
write $\phi_z(x)=\phi((x-z)/a_q)$ and
$\chi_z(y)=\chi((y-z)/a_q)$ with
$a_q=a_0 L^{-q}$. For
$\eta\in\mathbb R^4$ let
$$
   u_\mu(\eta)=\partial_\mu\phi(\eta),\qquad
   u_{\rho\mu}(\eta)=\eta_\rho\partial_\mu\phi(\eta),
       \qquad \chi_\rho(\eta)=\eta_\rho\chi(\eta).
$$
A subscript $z$ on these functions again means
the translated and scaled test, with the
derivatives taken **before** scaling. Each
$u$ support is separated from both $\chi$
supports. Let $A(g)=\overline O(v;g)$ on
one of the two spaces of §1.

For each sufficiently large $q$ the difference
between the left side of (3) and its orbital
term, against fixed exterior $W$, equals
$$
 \begin{aligned}
 B_q(g)=a_q^{-4}\int d^4 z\,\big[&
       \Theta_{\mu\sigma}((u_{\rho\mu})_z) A(\chi_z g)
       -\Theta_{\mu\sigma}((u_\mu)_z) A((\chi_\rho)_z g)\\
       &-(\rho\leftrightarrow\sigma)\big] .
 \end{aligned}                                                       \tag{5}
$$
The exchange subtracts the two preceding
terms with the axes interchanged. To prove
(5), insert the partition
$a_q^{-4}\int\chi_z(y)\,d^4 z=1$ inside $A$.
Replace the outer plateau of each summand by
$\phi_z$ in the angular flux. Use the translation
identity of generation through five (2) on
$A(y_\rho\chi_z g)$ with the same plateau
and subtract the exchanged identity. On
integrating the translation contributions
one obtains
$$
 -A\big(\partial_\sigma(y_\rho g)
                     -\partial_\rho(y_\sigma g)\big)
         =-A\big((y_\rho\partial_\sigma-y_\sigma\partial_\rho)g\big).
$$
This works also if $A$ already has differentiated
profile coordinates. The derivatives then act
on the **entire** profile supplied to $A$.
The two residual terms have the difference
of multipliers $(x_\rho-z_\rho)/a_q$ and
$(y_\rho-z_\rho)/a_q$ on their respective
arguments. This is exactly (5), with no
inverse power of $a_q$ left outside the
profiles other than the center measure.
All identities are used only at separated
supports. The plateau substitutions hold
on the compact range of centers that
contribute for large $q$.

**Size of a pair in (5).** In the profile
units $a_s$ of columns §1, normalizing the
two fields at $q$ costs together at most
$$
        C p_q L^{q/100} L^{(w-4+1/100)q}
             = C p_q L^{(w-4+2/100)q}                              \tag{6}
$$
for bounded $v$. Indeed the stress tensor
has top four. Use profile derivatives (8)–(9)
with the unit change at zero of pair transfer
§1. In a coefficient of order $j$ on a profile,
$a_q^j\partial^j$ on the rescaled fixed part
costs a fixed constant. In a product with
$g$ the remaining derivatives are weighted
in those same units, by Leibniz. At $s\ge q$
the ratios $a_s/a_q\le1$ keep this bound.
For the single variable profile $g$ one needs
at most $1+w-w_0$ derivatives here, with
$w_0$ the lowest dimension in the output
parity, since $j$ on a lower field $d$
satisfies $j+1+d-w_0\le1+w-w_0$. The order
six available on the fixed functions suffices.

After division by these two sizes, the proof
of pair transfer (1) applies to (5) at the
same top $w$. We give the changes for a
**dimension-five input**, and for the
derivative coordinates.

1. In the upper interval the individual growth
   exponents are $1/100$ and $w-4+1/100$.
   The sum is at most $102/100$. Hence the
   spare cover of higher action (4) pays
   their product with exactly the exponent
   used there. Equivalently the last forcing
   in the display after that equation is at
   most $C p_s L^{102(s+1-q)/100}$. There
   is no restriction to five letters in this
   estimate. It is the full connected bound of
   that proof on two marked inputs. No flat
   comparison is being made. At $q$ the
   individual total costs are scale polynomials.
2. Below $q$ the individual one-root estimate
   of stencils (4), at the least dimension,
   gives total cost $p_q L^{-29(q-s)/10}$,
   also for an input with a differentiated
   fixed profile. For a derivative on $g$
   the ratio of fine to coarse profile units
   is at most one. The center count and the
   two independent totals give forcing
   $p_q L^{-9(q-s)/5}$. Project the mixed
   array with the actual single columns of
   the output, through $w$. The gains of
   columns (1) after summing the children
   are $3/2,2$. Therefore higher action (6)
   gives the difference and lift bounds of
   open coefficients Lemma 1 with the same
   retained exponents $7/5,17/10$.
3. In the filled argument of pair transfer
   §2 the radius of a fixed mark above $q$
   has decay $L^{-2(s-q)}$. The new largest
   pure growth exponent $101/100$ therefore
   still leaves decay $99/100$. The spectator
   and mixed estimates are unchanged, as
   are both lower margins in pair transfer
   (2). For the single-mean correction in
   pair transfer (6) the remaining upper
   margin is now at least $99/100$. The
   lower one is still $1/10$. This again
   gives the exponent $8/5$ in (7) there.
   These estimates apply to each coordinate
   of a lift with normalized profile derivatives,
   before restoring (6). For the derivative
   on the variable profile use its descendant
   sites in the anchor cell, just as for the
   undifferentiated profile. The order of
   derivatives used above leaves the six
   derivatives in the prescribed test norm
   sufficient. Shift the centered words for
   reflection as in that proof.

It follows by summing the finite set of
components, with (6) restored, that there
are single coefficient vectors $v_q$ at
level zero such that
$$
 \begin{split}
 &\left|\omega\big((B_q(g)-\omega(B_q(g))\,1
                       -\overline O(v_q;g))W\big)\right|\\
 &\hspace{16mm}\le C_{g,W}p_q L^{-(\zeta-w+4-2/100)q}|v| ,
 \qquad
 \begin{array}{c|cc}
             w&9/2&5\\\hline
             \zeta&6/5&3/2\\
             \zeta-w+4-2/100&68/100&48/100 .
 \end{array}                                                        \tag{7}
 \end{split}
$$
The vectors use the actual lift and the
fixed functions in (5). They are independent
of the test $g$ and $W$. For arbitrary
positions shift the pair and the word above
the plane before using the norm estimate.
This is possible since the center integral
of (5) commutes with translations. All new
coefficient limits at fixed $q$ require only
one diagonal refinement of the same convergent
sequence, as in pair transfer §3.

## 3. From the local identity to the rotation group

The expectation of (2) around the **single**
field is zero by projection (11) and independence
of the enclosing surface. The orbital term also
has zero expectation by centering. Thus
$\omega(B_q(g))=0$ for sufficiently large $q$.
For each fixed exterior test the first term in
(7) before the approximating single is now
independent of $q$, by (5). Choose a finite
basis of the dual from the functionals in
(1). Then the classes of $v_q$ converge in
the finite-dimensional quotient by (7).
Their limit is linear in $v$, and testing
again gives (3) with this same limit for
all the exterior words. If $v$ is zero
in the quotient, the shell in (2) is
an allowed extra spectator and the orbital
term is still zero. This proves descent,
linearity and uniqueness of $\Sigma$.

On the multiplet the original angular
identity of algebra (38) holds with the
enlarged spectators. In fact transfer any
one of its old identities to the enlarged
words by generation through five (1). Shift
the entire test configuration to the positive
half-space, applying the same shift to every
test including any coordinate factors.
Approximate a new spectator by old words
inside a region separated from the supports
of the plateau and all remaining marks.
Make this approximation simultaneously
for the finitely many terms of the identity,
moving the spectator by graded exchange
in each term. Taking the scalar product
with the vacuum suffices. Repeat on the
remaining spectators with the preceding
finite sums fixed. The shifted identity on
old words follows from the original one by
translation, with the shifted tests pulled
back. In particular the space generated by
the multiplet is invariant under (3), with
its original infinitesimal action. Also,
for the full quotient in (1), **tests with
only $\mathfrak G$ as spectators separate
points**. Indeed repeat the same replacement
for (1) if all the old tests vanish. The
approximants can be kept disjoint from the
field on the translated configuration, and
then translated back. An empty word is allowed.

Let $R_{\rho\sigma}(t)$ be the lift through
the identity of the rotation with infinitesimal
displacement $y_\rho e_\sigma-y_\sigma e_\rho$.
Then
$$
 \left.\frac{d}{dt}\right|_{0}
         g\circ R_{\rho\sigma}(t)^{-1}
        =-(y_\rho\partial_\sigma-y_\sigma\partial_\rho)g .
$$
Take the angular flux around an entire
word. It is zero in expectation by projection
(11), and equals the sum of (3) on its
factors. Consequently the simultaneous
transformation
$$
       v\longmapsto e^{t\Sigma_{\rho\sigma}}v,
        \qquad g\longmapsto g\circ R_{\rho\sigma}(t)^{-1}             \tag{8}
$$
preserves every word expectation. Indeed
at any $t$ its derivative is that same
vanishing sum on the transformed word.
The separated smooth test topology permits
this differentiation, and finite-dimensional
representatives can be chosen linearly
throughout. Changing representatives gives
zero by (1), also when several factors are
changed successively.

The lifted coordinate rotations generate
$\operatorname{Spin}(4)$, since the product
of the six one-parameter groups in a fixed
order has invertible differential at zero
and the group is connected. Form the matrix
product in (8) for any word in those lifts.
If the group element is one, the profiles
return unchanged and the matrix product
is the identity on $\mathfrak G$ by the
known multiplet action. Apply invariance
to one arbitrary field and old spectators.
Separation just proved forces the matrix
product to be the identity on the whole
quotient. Inverses are obtained by reversing
the product and negating the parameters.
This constructs a well-defined representation
$D$ with (4). The local coordinates from
the invertible differential give continuity.
There is no inference of a Lie bracket just
from a count of coordinates.

On the older fields through four compare (4)
with generation through four (21) on one
such field and old spectators. The other
factors have the same transformation in
both equations, and the transformed old
tests still run through the old tests.
Thus the transformations agree in (1).
This argument also gives agreement on
proper lifted signed permutations with
the original stencil transformations by
higher energy Lemma 1. For a full turn the
profiles return to themselves, and every
old word acquires its parity sign. By
parity of the functional and separation,
$D(-1)v=(-1)^b v$ on the entire parity-$b$
quotient, where $-1$ denotes the lift of a
full turn in the kernel of the covering.

Differentiated profile coordinates have
the expected transformation. For example
in (4) with one differentiated field,
the transformed test for $\partial_\mu g$
is $(\partial_\mu g)\circ u^{-1}$.
By the chain rule it is the derivative
of $g\circ u^{-1}$ along $u e_\mu$.
Comparing this with (4) applied to the
coordinate for the derivative proves the
claim by separation whenever that coordinate
is present. Repeating gives the second
derivatives. The lower spaces with profile
derivatives are therefore invariant.

Finally the local identity (3) transfers by
sectors (e), with exterior the complement
of the entire support of $f$. A null
representative in (1) transfers in the same
way using the complement of its test support.
Projection (11) holds in almost every
component with the inherited old estimates
of rotations §5 and higher energy §4.
Equivalently one can pair the original
outer bound with a component expectation
multiplier as in rotations (25). In the
latter argument the multiplier commutes
with the shifts and the projection on
invariant vectors. Generation through
five gives the whole old Hilbert space
on every axis, so rotations (22)–(24)
apply with this bounded multiplier on
the enlarged spectator vector. Testing
the resulting vanishing mean with the
reflected sum of (3) itself gives zero
integral of its modulus squared. Use
countable dense smooth tests with strict
margins and continuity as in that proof.
Thus (8) integrates in the components
with the same matrices. Possible additional
component kernels are invariant by (4).
This proves Theorem 1. $\square$

The construction determines the action on
the actual separated-field quotient. It
does not determine its new null dimensions,
identify all higher irreducible representations
or specify counterterms at coincidences.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
