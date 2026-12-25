# Time first in the four reflections

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C14.2, C18 and D10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [switch (1)–(4)](overlap_volume_switch_dec25.md)
and [common (1)–(4)](overlap_volume_common_dec25.md)
through **e8bf5adb33895cbe9bb27772395f5aa42cf8691f**.
We give the thermal version of [November Lemma 124.1,
pp. 1003–1004](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02).
Write $A_j=(1+x_j+w_0)V_j$ as in
[division (2)](overlap_gram_division_dec25.md).
All estimates are at real fitted parameters and after
the onset of common (1). The switches are made on the
unnormalized integral.

## 1. Geometry and norm

Let $F$ be a gauge singlet on the auxiliary observations
of [buffer §§1–2](overlap_gram_buffer_dec25.md),
with coarsest and finest readings at $s,j$, $0\le s\le j<N$.
Use centered fields, a common ordered product or a finite
sum of such products, and bounded Borel coefficients.
Use lifts on one embedded rectangular box with widths
$w_\mu$ in physical units, $\mu=1,2,3,4$, time last in
this list. All link dependencies include both ends.
Place each prospective reflecting plane at an odd half
multiple of $a_s$. For the estimates choose a gap $g$
which is an integer multiple of $a_s$, sufficiently large
in units of $a_s$ that the following two conditions hold.

1. Distance $g$ from both boundaries implies the buffer
   of buffer §1 at every observed level.
2. A read pulled up to $j$ needs only the enlargement
   by $g/2$, and two such sets originally separated by
   $2g$ are independent in the reference link and tag
   law at $j$ including their separate draws below $j$.

For the second condition each refinement extends the
dependencies by at most $b_1$ child spacings by buffer §2.
Their total is at most $b_1a_s/(L-1)$. Add the fixed
finite independence radius of [repair §1](overlap_occupied_repair_dec24.md),
blob **675aca93ccc4f06c717cfcd21657901feff34368**,
and the same-level ranges in buffer §2, in units of $a_s$.
Choose $g/a_s$ larger than four times this sum plus
the buffer. Conditional sampling down from $j$ factors
on these cones at each step, including their instruction
fields, since unused draws have integral one. The
separation assertion applies also to a union on one
side. This is independence under the probability laws
before the ket enters.

Write $\mathcal B(F)$ for the following cost. Expand
$F$ in local products of individual rows. On each draw
take the sum over products of the absolute scalar
coefficient times the product of the Euclidean norms
of the input rows. Integrate against the level-$j$
reference law with the comparison probability kernels
down to $s$. This definition uses the displayed
expansion of $F$. It is sufficient for all the estimates.
A row sum over several levels can always be expanded
first. Reflections and changes of spin frame preserve the
cost on the lifted coordinates. Indeed row transformations
are unitary up to conjugation and ordering signs, and the
reference and conditional laws are invariant under
the corresponding grid maps. Signed paths in the row
substitution only change by endpoint signs. At fixed
draws the pull to $j$ costs at most this integrand by
[variation §3](overlap_division_variation_dec24.md).
The phases of field order have modulus one.

Put $H_\mu=w_\mu+2(g+a_s)$, and assume $d\ge4H_\mu$
for each axis. Let $q_\mu$ be the largest power of two
such that $q_\mu H_\mu\le d/2$. Thus
$$
                   \frac{d}{4H_\mu}<q_\mu\le\frac{d}{2H_\mu},
        \qquad q_\mu\ge2,\qquad Q=q_4q_1q_2q_3 .
$$
To double a union in direction $\mu$ put the near plane
just outside its occupied interval on the specified grid,
at distance in $[g,g+a_s)$. Orient the positive half
toward the occupied interval. For width $w$ the next
width is at most $2w+2(g+a_s)$. Hence after $q$ copies
it is at most $q H_\mu-2(g+a_s)$. Before the last doubling
the width is at most $d/4-2(g+a_s)$, so the opposite
boundary also has the required buffer. The other three
widths are unchanged. Every new pair of boxes has
separation at least $2g$ in the doubling direction.
Old separations within each half are preserved. The
whole union fits on one lift with widths at most $d/2$.
The seam moves are changes of variables on all spin
slots, including those of prior copies.

## 2. The cost at the first doubling of each spatial axis

For any already antiperiodic axis, switch (1) against
the unit gives
$$
           |\widetilde E_r(F)|^2
                \le \widetilde E_r((\Theta F)F).
$$
Apply it until $q_4$ copies have been made in time.
Write $F_4$ for the resulting product with its actual
reflected orders. Thus
$|\widetilde E_0(F)|\le|\widetilde E_0(F_4)|^{1/q_4}$.
For direction 1 use switch (4) once and the preceding
inequality thereafter. With the $q_4 q_1$ copies called
$F_{41}$ we obtain
$$
 |\widetilde E_0(F)|\le e^{D_0/q_4}
                     |\widetilde E_1(F_{41})|^{1/(q_4q_1)} .
$$
Next do this in direction 2, then 3. There is one
change of character in each direction, regardless
of the number of doublings there. The last product
$F_{4123}$ has norm integral bounded by $\mathcal B(F)^Q$
in §1. In fact at level $j$ bound the entire ordered
evaluation by the product of the row norms by the
exterior Gram bound, and take absolute coefficient
sums. The resulting product of scalar majorants
integrates separately over the $Q$ enlarged sets.
This calculation leaves all the gauge correlations
in the density of common (1). That density divided
by $\widetilde Z_3$ has supremum at most
$e^{C A_j-D}$, where $D=D_0+D_1+D_2$. Consequently
$$
 \boxed{\displaystyle
 |\widetilde E_0(F)|\le\mathcal B(F)\exp\left\{
 \frac{C A_j-D}{Q}
       +\frac{D_0}{q_4}
       +\frac{D_1}{q_4 q_1}
       +\frac{D_2}{q_4 q_1 q_2}\right\}.}                            \tag{1}
$$
No ordering of the $D_r$ was assumed. The spatial axes
may be permuted with their spin frames, since the
comparison integral has identical sides and the same
scalar parameters in all directions. In particular
one can put a narrower spatial width earlier. Terms
of different degree within $F$ are covered by the
half-word inequality on sums at each doubling.

## 3. Removing the comparison

Use $\mathbb E$ for the original thermal reading.
Apply division (4) only on the **single** original
word. On the complement of the level-$j$ onset in
division §1 bound the two readings separately by
$e^{C_0 A_j}$ times the product costs from
[target (4)](overlap_division_target_dec24.md)
and common (1). There $2^{-(N-j)}e^{C' A_j}>1/2$,
so increasing the final exponent gives the stated
error on this complement too. For products of at
most $k$ slots let
$\mathcal B_\infty(F)$ denote the sum of the
products of the respective suprema above. Then
$$
 \begin{aligned}
 |\mathbb E(F)|\ \le\ &
 \mathcal B(F)\exp\left\{
 4^4 C(1+x_j+w_0)\prod_{\mu=1}^4 (H_\mu/a_j)
       +\frac{4H_4}{d}
           \left(D_0+\frac{4H_1}{d}D_1+
                          \frac{16H_1H_2}{d^2}D_2\right)\right\}\\
 &+C_k\mathcal B_\infty(F)2^{-(N-j)} e^{C A_j}.                     \tag{2}
 \end{aligned}
$$
The raw auxiliary contacts add the term of division §2
with $\rho^{2(N-j)}$ in place of $2^{-(N-j)}$.
For fixed $j$ and bounded physical boxes, delay $N$
so that $A_j/(N-j)\to0$ along the growing periods.
In the next two conclusions we use this delay to
suppress the additive error. Thus (2) suffices for a uniform local bound if
$$
              D_0\le C d,\qquad D_1\le C d^2,\qquad D_2\le C d^3 .  \tag{3}
$$
It suffices to have (3) on the selected growing sequence.
The finitely many smaller periods at a fixed support
are paid by division §1. Common (4) by itself gives
a bound of order $d^3$ on the **logarithm** of (2)
at fixed resolution and fixed support, improved from
the order $d^4$ bulk bound. It does not give (3).

At $s=j$ on a fixed number of mesh cells in each
direction, the first term in the exponent of (2)
is bounded by $C'(1+x_j+w_0)$ and the remaining cost
by $C' D/n_j$. In particular for
$j=\lceil 3\log_L d\rceil$ the latter is bounded
by a constant from common (4) alone. One may delay
$N$ so that $A_j/(N-j)\to0$ as in division §3.
This gives at most a power of $d$ on this shrinking
support. No transfer of a growing coefficient norm
through a shrinking support has yet been made.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
