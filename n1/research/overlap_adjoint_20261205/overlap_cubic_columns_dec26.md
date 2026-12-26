# The same-chirality pair one order below the free estimate

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D03.2.2, D04.2,
D07.2, D08, D09, E11, E12.2 and F06. Li Botao, operator.
OpenAI Codex GPT-6 /root, 26 December 2026 UTC.
Input main **9de1549b46fc289eed6c4e8968b987d75211eaf0**.

* [Higher action §§1–4](overlap_higher_action_dec26.md)
  **291da9587c301e16e86a6a5c23bbd411f8a86413**.
* [Generation (4), (6a), (19) and §7](overlap_generation_dec26.md)
  **665ec8161370442f24ec4a74efc49f2925192fb7**.
* [Short distance (1)–(3), (12a)–(18)](overlap_short_distance_dec25.md)
  **d15ad761d9ce7ffdf0b246d21c0c47e56441c27b**.
* [Profile derivatives (1)–(10)](overlap_composite_jets_dec25.md)
  **d95219f72baf171408e50853456ffde982106621**.
* [Stencils and cubic norm (1)–(5)](overlap_composite_five_dec25.md)
  **887396f0de5db114c2be7fd4cd506b53b65eb821**.
* [Odd step §§1–2](overlap_supercurrent_separated_dec25.md)
  **c7243f773b7215c5e43a3654569860108ad099b8**.
* [Matching (1)–(3)](overlap_division_matching_dec25.md)
  **061511da4e56bdaf8803377ff2c4d9539ff4e5ce**.
* [Inverse (1)–(5)](overlap_division_inverse_dec24.md)
  **f12ef0115a40495304f9fa842698258455c299b8**.
* [Linear (1)–(4)](overlap_division_linear_dec24.md)
  **46cb5a1bb46922831f48fca12c52cc5c390f9c41**.
* [Tree §§1–4](overlap_window_tree_dec25.md)
  **002b3d6d8e26d18537b122bae1a9df1d572a4d68**.
* [Common rectangles and fits §§1–4](overlap_window_match_dec25.md)
  **e3d30da0d8f82675dcd1fe6be16ec830ece9209b**.
* [Stationary (1)–(3)](overlap_occupied_stationary_dec24.md)
  **be6db9289afcec35ad04616a858153b785a437dd**.
* [Ends (1)–(8)](overlap_occupied_ends_dec24.md)
  **3c27ff60b3809220492baf75556549295d15ff1b**.

Use the cited estimates on the fitted massless antiperiodic
sequence of higher action, including [November Theorem 8.1 and §122.2, pp. 47–48 and 992–994](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
All four signs, the original vacuum divisor and the undivided
coefficients on every rank are kept. The comparisons in the
proof are in the marked arrays on this history. A constant
test below is a reading on the lift. No zero spin momentum
is added to the torus. No score is assigned.

## 1. Why this pair

At level $q$ take the normalized fields of short distance
(2) multiplied by $h^{n_\lambda}\widehat S_q^{n_F}$
as there. For a triple of gluinos use $h^3$. Use
the order of $X$ in the stencils. Write $J$ in this note
for any one component $F_p\cdot X_\alpha$ with $\alpha$
plus and $B$ for $X_{+,1}\cdot X_{+,2}$, or reverse both
chiralities. No restriction to the conserved current is
made. The mixed array of this pair in the **flat logarithm**
is identically zero. There is no contraction of two slots
of one type, and just one of the two marks uses a curl.
In particular the uncontracted four-letter product is
absent from that logarithm.

Use $x_s,b_s,S_s,t_s,p_s$ of short distance (1). A factor
$p_s$ can increase by any fixed power, but never a power
depending on the length of a scale interval. Thus
$$
       p_s x_s^{-\epsilon}\longrightarrow0\quad(\epsilon>0),
       \qquad t_s\le p_s x_s^{-1/2}.
$$
For the first-order calculation the small parameter is
$\beta_q^{-1/2}$ of the fitted history. Its ratio to
$x_q^{-1/2}$ is bounded above and away from zero.
In particular the noise measured in units $t_s$ cannot
be bounded by $p_s x_s^{-1/2}$ just because it tends to
zero. We retain its Gaussian contractions.

Use the cubic norm of the odd step, the supports and fixed
reserves of inverse §1, and at **one** profile the norm
of algebra (11) as used in higher action §4, through six
derivatives if needed. Thus the derivative of order $m$
is weighted by $a_s^m$ at level $s$. The variable profile
is read in the descendants of its assigned root. In a pair
put it on the mark used for that root, following generation
§2. The distances to the root are at most $C a_s$, also
for a linear combination before evaluation. In profile
derivatives §§1–3 this permits $\rho_s=a_s$, $\nu=1$ for
the single variable. All powers of $L^{-\nu}$ come from
the ratio of consecutive profile lengths. In (2) there,
the remainder on these descendants costs
$C L^{-(1+w-w_0)}$ by Taylor's formula. For the numerical
terms the cubic bounds of stencils (4) apply unchanged.
The same proof therefore gives after the sum over children
$$
 \|\mathcal T_s G\|_{A,s}\le C_A L^{3-w}\|G\|_{2,s+1}
           \quad(\mathcal P G=0).                                    \tag{1}
$$
This includes extracted scalars. The proof with profile
derivatives (3)–(9) is then unchanged with $L^{-1}$
in place of $L^{-4/5}$ in (5) there. The conditions in
(3) there are homogeneous in each test. These are the
original columns, with the lower derivative coordinates
rescaled by the exact change of units. At level zero
$a_0^{|\gamma|}\partial^\gamma$ means
$(a_0/\rho_0)^{|\gamma|}\rho_0^{|\gamma|}\partial^\gamma$
in the original coordinates. There is no change to the
scheme on any coincidence diagonal.

## 2. A comparison at every resolution

**Lemma 1.** For $w=3,7/2$ there are flat columns with
the following properties.

1. Use the flat projected stencils at $N$. Transport by the
   flat ends and, on a curl, the response $\Psi$ of Theorem
   8.1. At each step take the child average and divide by
   $L^{-w}H_w$ of linear (1), including the factor
   $t_s/t_{s+1}$ on the curl. Subtract scalar contractions.
   Denote the result by $D_s^0$ in the corresponding
   dimension. It has the identity reading and bounded
   absolute kernel sums with weight $e^{c r}$, $r$ the
   sum of distances of the arguments from the root in
   lattice units. The bound holds with arbitrary profile
   values of supremum one on the descendants.
2. Realize $D_s^0$ on the regular chart by the endpoint
   transports of tree §3, the scaled plaquette coordinates
   of stationary §3, and the reference projections, with
   the common masks below. Denote this realization, adjusted
   to the exact reading, by $\mathcal C D_s^0$. For $s<N$,
   $D_s=D_s^{(w)}$ of profile derivatives (3)–(4) satisfies
   $$
       \|D_s-\mathcal C D_s^0\|_{A,s}
                  +\|L^wM_s^{(w)}-H_w\|\le p_s x_s^{-1/2}.           \tag{2}
   $$
   Here for $w=3$ use the six directions separately.
   Only the first two same-type directions require no
   scalar extraction.

**Proof of 1.** For a slot take the ambient tensor in its
flat particle or hole band, including the fixed spin factors
of the original slot. For an input plaquette keep its type
and apply $\Psi$ directly on its curl argument. It gives
$L^{-2}$ on constant curvature at **every** input plaquette.
Indeed the response on curls is $\mathrm d_1 A_0$ on a
coarse potential. Apply it to a linear potential, by
differentiation at momentum zero. All nonprincipal aliases
vanish there with their first derivatives, the principal
amplitude is $L^{-1}$, differentiation of the wave gives
a further $L^{-1}$ and a constant potential contributes no
curl. Each flat end gives $L^{-3/2}$ on its constant
band by ends (5)–(6). This proves the reading assertion
on every offset. On constant profiles the bare matching
term at any root has bounded weight, including its band
projections. One may use the plaquette clover for the
curvature. Its four weights add to one.

For a bilinear the proof of tree (2) applies to both
choices of band on each leg. In the opposite-type case
discard the scalar each time. For the curvature times
a slot the identical subtraction uses the following
two rows at one step, with the factor $t_s/t_{s+1}$
taken out:
$$
 \begin{array}{c|cc}
       &\text{row}&\text{one fine difference}\\ \hline
    \Psi&C L^{-2}&C L^{-3}\\
    E_p,\ E_h&C L^{-3/2}&C L^{-5/2}.
 \end{array}
$$
These are the exponentially weighted row sums of stationary
(2)–(3), ends (8) and stencils (2). The rates and the
constants here precede $L,h$. For a tensor with zero
reading, summing the positions gives zero in each
plaquette type and free spin component. Indeed a
projected sum is in the zero-momentum bands. Arbitrary
constant two-forms give the six independent curl
tests, including for a representative of a curl identity.
Subtract the product of the rows at the assigned root
with each type unchanged. Telescope the positions one
at a time. Multiplication by $L^w$ now costs at most
$$
    C L^{-1}\sup_{r\ge0} r\,e^{-c(1-C/L)r}                          \tag{3}
$$
on the zero-reading part in the exponential norm.
The outgoing distances cost $C+C r/L$ plus the row
distances. Polynomial moments can be included by spending
a fixed fraction of the row rate. Take $c$ small and
$L$ large. The image of the bare matching tensor has
bounded cost by the two undifferenced bounds. This proves
the uniform bound on constant profiles.

For arbitrary profiles the old descendant record need
not be summed before the absolute value. In fact fix
**one** microscopic descendant and omit the successive
$L^{-4}$ child weights along its history. At every step
the reading after division is exactly the initial one
by the offset assertion. Thus (3) and the bounded
matching term apply on this history alone. Restore
the weights. They sum to one. This proves 1.

**Proof of 2.** Work with the signed lifts, shortening only
the comparison, at connected length $\delta_L b_s$.
Use one good rectangle per root as in common rectangles
§1. Include the transports in the fine chart and the
output guards, and the difference terms of linear §2
for actual entries whose masks change. In particular we
do not take the derivative of a good-set indicator.
The comparison uses the original ambient slot tensors
on the reference wedge. A final band projection implicit
in this evaluation is not a new unguarded link argument.
When written explicitly in a kernel calculation, its
guarded expansion and its tail are taken as in the
proof of common rectangles §2. At identity a repeated
projection has no effect. The value of the projected
constant test at an endpoint is independent of the
endpoint. Consequently the error in the reading from
the length cut costs $C_{L,h}e^{-c_L b_s}$, with the
same bound on using the lifted coefficients instead
of the finite mesh. Correct it by the corresponding
short stencil on the profile at the root. Use the
bare stencils at the initial integration with their
prescribed exceptional attachment.

The realized column has bounded norm with a constant
preceding $L,h$ after the delay. For the slot weights
use $h^{-1}$ per letter in the tensor. On the short
branch a scaled plaquette costs a constant times the
third power of one plus its distance, including the
fixed number of normalized derivatives. Use the
exponential sum of 1. Transports at zero order are
isometries. Their positive normalized derivatives and
the difference from the flat transports in the axial
chart have the additional factor $p_st_s$. The
rectangle has bounded cover. The same argument with
fixed $L,h$ allows $p_s$ instead of the constant in
any estimate carrying a small power of $x_s^{-1}$.

Let $B_s^0$ here denote the child average of the
**true** transfers of these realizations at $s+1$.
Then
$$
       \|B_s^0-L^{-w}(\mathcal C D_s^0)H_w\|_{A,s}
                          \le p_s x_s^{-1/2}.                       \tag{4}
$$
Indeed apply short distance Lemma 3 on a single
root with $q=s$. Before the final covariantization
the curl has conditional mean exactly the stationary
curl. Its noise mean is zero. The only other possible
contraction internal to a mark is the scalar of an
opposite-type pair. Remove it in both calculations.
Writing an input curl with a different base point
or by axial strips has the same linear value and gives
an error at most $p_s t_s$ on the common chart. A
change of a slot transport has that same bound. The
full position sum of the leading answer uses precisely
the rows in 1. To apply the estimate to the cubic norm
and a test functional, on the common rectangles allow
one more power of $1+b_s$ for each of the six derivative
directions and the slot weight. On a cover $n$ this
uses also a fixed power of $1+n$, paid from the spare
exponent. The tail in (14a) there still costs
$p_s e^{-c_L b_s}$, as do the omitted comparison
lengths of 1. On regular differences with small
unmarked inputs use the same rescaling of the hit
majorants as for (14) there. The exceptional mask
changes have the compulsory flag gain of linear §2,
including for the unmasked bare input. Take each
profile evaluation before the estimate, using the
absolute weighted sum over descendants proved in 1.
Thus the test supremum can be taken **inside** the
entry sum. This proves (4) on common array positions.
At the first integration one can use the raw clover
in this proof, with (4) referring to its transfer,
by the bare calculation of linear §1. Its difference
from the linear curl on the good set, after division
by $t_N$, costs $p_N t_N$.

Subtract this comparison from profile derivatives
(4). The incoming difference has zero reading on
the constant profile. Write $R_s=D_s-\mathcal C D_s^0$.
By (1), now for a child average, and (4),
$$
 \begin{split}
  \|L^w M_s^{(w)}-H_w\|
         &\le C_A L^{-1}\|R_{s+1}\|+p_s x_s^{-1/2},\\
  \|R_s\|&\le C_A' L^{-1}\|R_{s+1}\|+p_s x_s^{-1/2}.
 \end{split}                                                       \tag{5}
$$
For the second bound project the difference of the
averages along the **true** $D_s$, then multiply on
the right by $H_w^{-1} L^w$. This removes the
difference of the multipliers exactly. In particular
there is no $p_s$ in the contraction factor. On the
bare step the first term is absent. Take the factor
below $1/2$. The growth bound of short distance
(1) with $L^\delta<2$ sums the forcing. This proves
(2). $\square$

### A shorter comparison for the next odd dimension

For later use, at $w=9/2$ one has, for every fixed $m$,
$$
 \|L^wM_s^{(w)}-H_w\|+
        L^w\max_{d,\gamma}\|\beta^{(w)}_{s,d,\gamma}\|
       \le C_m(1+\log x_s)^{-m}.                                   \tag{6}
$$
Here and below the profile coordinates in this calculation
are those of (1). In (6) an estimate by an inverse
power of $\log x_s$ is sufficient. We will not divide
this error by $\beta_s^{-1/2}$.

To prove it, restart at
$r=\min(N,s+\lceil(1+\log\log x_s)^6\rceil)$.
If $r<N$, the difference of the normalized recursions
at $s$ costs $C L^{-(r-s-2)/20}$ by profile derivatives
(10) with the improved single-profile estimate (1).
If $r=N$ there is no restart error. For the new
columns keep the flat polynomial with one curl
and one slot or the three slots with the alternating
color tensor. The first differences are taken on
the stencils at $r$. There are no internal flat
contractions. A contraction of any two of the three
slots has the color trace of an alternating tensor.
At subsequent steps this remains true by the
color-diagonal flat rows. The projection on $P_{7/2}$
of a propagated first difference vanishes on **each**
initial position by the constant tests in 1. It
therefore vanishes also on every linear profile
and on the constant. The homogeneous reading at
$9/2$ on the constant profile is multiplied on
each child by $L^{-9/2}H_{9/2}$, by the linear tests
of the odd step (2) and the three constant ends.
The translation offsets there multiply only the
vanishing lower readings. Thus all flat lower
subtractions vanish. This is true before taking the
average over descendants.

For precision, the proof of (4) on such a polynomial
needs no long product bound. Its weighted flat kernel
sum after one normalized step costs at most $C_{L,h}$
times the previous sum by the undifferenced rows in 1,
also for the product of three. Projected tensors,
curvature representatives and guards are as in (4).
A Wick contraction of three slots leaves one slot and
is zero in the flat term by the color trace just given.
On the gauge-dependent terms the fixed three slots
add only polynomial factors to the errors of (4).
Use a finite expansion in the two types of polynomials
before summing. Each remainder is propagated by the
linear bound on the actual arrays. The bounded triangular
inverse of profile derivatives (6) and the normalized
inverse of (5) there multiply the new errors by a fixed
constant. In this subtraction one can again use the
true columns on all changed multipliers, leaving only
the prescribed flat inverse on the column difference.
Hence the error at $s$ is bounded by
$p_s^{C(1+r-s)}x_s^{-1/2}$. This and the restart
error give (6). The same proof gives on the restarted
interval the flat polynomial comparison with this
error for a single constant or variable profile.
The pure three-like-slot columns may alternatively
be treated by (3) with three ends.

In particular on any interval $q\le s\le q+C\log x_q$
the composition on the **top quotient**, dropping all
lower fields and their profile derivatives, is
$$
       L^{(9/2-4)(s-q)}\mathcal L_{s,q}^{-1}
                   =1+O_m((1+\log x_q)^{-m}).                      \tag{7}
$$
Here $\mathcal L^{-1}$ goes from $s$ to $q$.
The diagonal factors on the first two types telescope
to $t_q/t_s$, and on the triple they are one.
Indeed $x_s-x_q=O(\log x_q)$, and the definition of
$t_s$ in components §1 gives a relative change bounded
by $p_q/x_q$ there. Use (6) with $m+2$ on the other
factors. The same bound holds for the inverse after
the reciprocal scaling. In fact with
$K=\lceil(1+\log\log x_q)^3\rceil$ the errors in (6) and
(7) on this interval are bounded by $L^{-cK^2}$ for some
$c>0$, by the two displayed costs in the proof of (6).
This also beats any fixed power of $p_q$.
The restriction to the top quotient in (7) is essential.

## 3. Gaining the small parameter before the late projection

Use generation (4) with the two labels of §1. The variable
profile $g$ here is the test function in (4) there, never
the bare coupling. Thus for $\phi,\chi$ with disjoint smooth
compact supports the two tests at center $x$ are
$\phi((y-x)/a_q)$ and $\chi((y-x)/a_q)g(y)$.
Use the average over offsets of the $a_q$ grid as there,
or its integral. Use the raw fields with their single
scalars subtracted. Write $K_s$ for the mixed array in the
logarithm summed over the centers with weight $a_q^{-4}d^4x$,
and $B_s$ for its forcing from the two single arrays,
as in higher action (4). The subscript distinguishes $B_s$
from the bilinear $B$. One may instead put the variable
profile on the first mark and use its root.

**Lemma 2.** With the above choices,
$$
 \begin{split}
       |K_q|&\le p_q\beta_q^{-1/2},\\
       |B_s|&\le p_q\beta_q^{-1/2} L^{-9(q-s)/5}\quad (s<q).
 \end{split}                                                       \tag{8}
$$
Both are in the per-root profile norm of §1. Write $v_q$
for the coefficient at level zero in higher action (6),
with the present pair and top dimension $9/2$, and put
$c^{[q]}=a_0^4\mathcal L_{q,0}v_q$ in stencil coordinates.
Then
$$
    |c^{[q]}|\le p_q\beta_q^{-1/2},\qquad
    |K_s-\mathcal D_s[\mathcal L_{q,s}^{-1}c^{[q]}]|
      \le p_q\beta_q^{-1/2}L^{-7(q-s)/5}\quad (s\le q).              \tag{9}
$$

**Proof.** First work at one center. For $s\ge q$ compare
the single arrays with the flat columns of Lemma 1 lifted
by $L^{w-4}H_w^{-1}$ per step, in the same freely chosen
orientation at $q$. In replacing the inverse factors use
(2) and the exact difference of inverses. A true or flat
one-step lift costs at most $L^{w-4+1/100}$, after delay.
In the telescope use
$p_r x_r^{-1/2}\le C_\delta p_q x_q^{-1/2}
L^{\delta(r-q)}$ for $r\ge q$. The geometric sum with
$\delta=1/100$ gives, per root, for a normalized single
and for its difference from the realized flat model,
respectively,
$$
    p_q L^{(s-q)/10},\qquad p_q\beta_q^{-1/2}L^{(s-q)/10}.          \tag{10}
$$
Here the small factors $L^{(w-4)(s-q)}$ may be discarded.
Multiplication of a profile by the cutoff at the center
costs a constant in this norm since $a_s\le a_q$. At $s=N$ use the
same raw stencil with the two lifted multipliers in
(10). The comparison with its projected flat image
is made **at the first transfer**, including the
flag payment as in (4). No unmasked raw coefficient
is compared directly with a projected one. The
product rule also works under the entry supremum.
The flat models have the indicated bound without the
small factor in the exponential length sum. Keep the
chosen type on every flat step. In (10) the differences
include any change of type on the actual history.

For $s<q$ continue the leading model by the unnormalized
flat linear maps on each mark separately. Use the sum
over all roots. At $q$ there are boundedly many roots
of each mark, since the profile meets only their descendant
cells. At each next step in the flat exponential norm the
factor is $C L^{-w}$ by the two row bounds in §2. In the
true cubic norm the single factor is at most $C_A L^{-3}$
by linear (1) in that norm. No factor for the children
is present in either total norm. Take both below
$\tfrac12 L^{-29/10}$. On $q/2\le s<q$ the error of
one step on the comparison has the bound of (4) times
its incoming exponential norm, with $x_s^{-1/2}\le
C\beta_q^{-1/2}$. For a non-normalized comparison omit
the correction of its reading and keep the discarded
exponentially small lengths as errors. The recursion
with these two factors gives the two estimates in (10)
with $L^{-29(q-s)/10}$ in place of $L^{(s-q)/10}$.
For clarity, the convolution for the error at distance
$n=q-s$ is bounded, after the common factor is removed,
by $(1+n)2^{1-n}L^{-29n/10}$. For $s<q/2$ the ordinary
total bound $\tfrac12 L^{-29/10}$ iterated from $q$
itself pays $\beta_q^{1/2}$ by $2^{-(q-s)}$. No
uniform small-coupling estimate at level zero has been
used.

For a term joining the two single arrays use the mixed
part of short distance (14) at one step. This means
the bilinear forcing alone, with zero incoming mixed
array. For the two flat inputs the main term in (13)
there is zero as observed in §1. Its error is bounded
by $p_s x_s^{-1/2}$ times their exponential norms.
For a term with a differenced input use the ordinary
product bound in connected (3), as in the proof of
(4). These estimates apply with either fixed root
or total roots, with fixed powers of $1+b_s$ on the
local sums. In the per-root estimate one can give
the second root the sum over the enlarged neighborhood
before estimating the tail. The neighborhoods have
polynomial size and a longer attachment has its
spare length sum as in short distance (14a)–(14b).
For a separated output the additional cover gain
can be taken **after** this estimate. Indeed the
actual forcing has the prescribed support of both
labels and the flat mixed comparison is identically
zero, also before estimating a norm with a larger
fixed output exponent. Thus taking the larger
exponent and returning to exponent two costs no
part of the small factor.

For $s<q$ use the two total bounds at a fixed center
and charge at most $C p_q(1+n)^4 L^{4(q-s)}$ centers
to the spare cover at a root of cover $n$. This gives
the second line of (8) by $2(29/10)-4=9/5$.
For $s\ge q$ the cover lower bound is $4E_s-1$,
$E_s=c_1 L^{19(s-q)/20}/b_q$ of short distance
Lemma 1. Above $q+K_0$, $K_0\le C(1+\log\log x_q)$,
one additional pair of spare units absorbs the growth
in (10), all power costs and the linear multiplier
$CL$ on the previous mixed array. Starting at zero,
the mixed bound at fixed center is at most
$\beta_q^{-1/2}e^{-E_s}$ there, by increasing $K_0$.
On the remaining steps use the sum of the forcings
times $(CL)^{K_0}\le p_q$. At a given root the
assigned mark determines the possible centers at
level $q$ up to boundedly many grid points per
offset. This proves the first line.

Finally use the recursion of higher action (6),
with $C L^{-3/2}$ from (1) on the zero-reading part
after projection. Take $C L^{-1/10}<1/2$. The
bounds $9/5>7/5>51/100$ sum first the downward
recursion for $Q_s,z_s$ and then the lifts of $z_s$
back to the observation level. All terms carry the
same small factor. This proves (9). $\square$

## 4. A restart whose cost is smaller than the signal

Take
$$
  K=\lceil(1+\log\log x_q)^3\rceil,\qquad H=K^2,\qquad
      j=q-K,\qquad t=q+H<N .                                       \tag{11}
$$
In particular $p_q L^{-cK}\to0$ for every $c>0$,
and $p_q^{C(H+K)}L^{C(H+K)}=x_q^{o(1)}$ for fixed $C$.
These two different estimates will be used on different
errors.

**Lemma 3.** Start the two labels at $t$ with the
realizations of the flat columns of Lemma 1. Use the
flat inverse multipliers between $q$ and $t$, including
the actual normalization at $q$. With $n_F=0,1$ their
weights on $D_t^0$ are
$$
          h^{n_\lambda}L^{(w-4)H}
                  (t_t\sqrt{\beta_q})^{n_F} .                        \tag{12}
$$
Set the mixed term at $t$ to zero. Use the **true**
unmarked parameters and transfers below $t$.
One can choose actual single orientations at $q$
differing from the requested ones by at most
$p_q\beta_q^{-1/2}$, independently of the profiles,
such that the mixed arrays at $j$ in this calculation
and for these actual fields satisfy
$$
           |K_j^{\rm start}-K_j|
                    \le \beta_q^{-1/2}L^{-H/100}.                    \tag{13}
$$
The conclusions (8)–(9) hold for these actual fields.

**Proof.** Normalize the restarted columns by their
true readings at each step from $t$ down to $q$,
writing tildes on the resulting columns and
multipliers. Their costs are bounded by the same
induction as inverse (2) and profile derivatives (5),
since the initial columns are bounded with the
prescribed readings. At $t$ the difference has
exactly zero reading and size $p_t x_t^{-1/2}$
by Lemma 1. By matching (2) with (1) above,
$$
 \|\widetilde D_s-D_s\|
      +L^w\|\widetilde M_s-M_s\|
       \le C p_q\beta_q^{-1/2} L^{-(t-s)/20}\quad(q\le s<t).
$$
The fixed shift by one in the multiplier estimate
is absorbed in $C$. Here $p_t\le C p_q$ with
an allowed choice of the power. Compare the
product of the forward factors $L^4\widetilde M_s$
on (12) with the corresponding flat product.
After dividing by $L^{4-w}$ and the scalar
$H_w$ the change of one factor is bounded by
$p_q\beta_q^{-1/2}$ by (2). The norm of the product
difference is at most
$(1+p_q\beta_q^{-1/2})^H-1\le p'_q\beta_q^{-1/2}$.
Choose as actual orientations exactly the restarted
ones obtained at $q$, divided by the common label
weights of §1. This proves the assertion on their
size. In particular, if a bilinear acquires any
opposite-type component, it too is included in
this estimate. We do not need integer charge of
the nonperturbative arrays. The proof of (8)
now includes an additional term of the same
size in (10), so (8)–(9) still hold.

At $q\le s\le t$ telescope the two normalized
**inverse** products on this common orientation.
As in (10), the difference of the single arrays
is bounded by
$$
     p_q\beta_q^{-1/2} L^{(s-q)/10}L^{-(t-s)/20}.                    \tag{14}
$$
All factors from the initial weights at $q$ are
included in $p_q$. The mixed difference above
$q+\lfloor H/2\rfloor$ can be bounded by the
sum of the two absolute mixed bounds from
separation, including at $t$. Its bottom value
there is smaller than
$\beta_q^{-1/2}L^{-2H}$, since
$E_{q+\lfloor H/2\rfloor}/\log x_q\to\infty$.
On the lower half use (14) in one input of each
differenced product. Between $q+K_0$ and the
midpoint the proof of (8) pays the growth in
$s-q$ from the spare exponential, retaining
$\beta_q^{-1/2}L^{-H/40}$ throughout, up to
a fixed constant. From $q+K_0$ to $q$ the
loss is at most $p_q$. Below $q$ the same
difference of single arrays propagates with
the actual linear maps in total norm from
each fixed center. For the mixed array use the
ordinary bound $CL$ on its linear part and
the product difference bound of (8) for
the forcing. The resulting loss through level
$j$ is at most $p_q L^{C K}$. This proves
(13) for all sufficiently large $q$.

The argument compares like supports and like
profile sites as in matching §1. A new starting
column is a linear functional of its own
descendant profile, truncated at the stated
kernel lengths. Ordinary disjoint tests at
the bare level have no joint counterterm.
All reaching joint inputs **above** the restart
have been paid by the upper cover estimate.
No assertion is made that the restarted profile
is itself an observed insertion at $t$. $\square$

Taking $g=1$ locally in (9), the only possible
effect of lower coordinates on the top reading
at $j$ comes from the undifferentiated $V_{7/2}$
column. The exact relation, writing $P_d$ for
the constant-profile reading at $j$, is
$$
 \begin{split}
 (\mathcal L_{q,j}^{-1}c^{[q]})_{9/2,0}
    &=P_{9/2}K_j-
       P_{9/2}D_j^{(7/2)}(1)\, P_{7/2}K_j\\
    &\hspace{5mm}+
              O(p_q\beta_q^{-1/2}L^{-7K/5}).
 \end{split}                                                       \tag{15}
$$
This follows by (3), (6) of profile derivatives.
The top dimension has no profile index other
than zero. All differentiated profiles vanish
on this test. In (15) one may use the two
restarted readings by (13). Returning to $q$
on the top quotient costs $L^{K/2}$ times a
matrix satisfying (7), applied with bottom
$j$. Thus the error from (9) after return
is bounded by $p_q\beta_q^{-1/2} L^{-9K/10}$.
A bare restart error $L^{-H/100}$ without
the additional factor in (13) would be
insufficient.

The coefficient of the first order in the
restarted calculation remains to be evaluated.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
