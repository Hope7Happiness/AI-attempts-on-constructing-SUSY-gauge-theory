# Local supercharge action with the dimension-nine-halves and dimension-five stencils

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E11, E12.2, F06,
F08 and F09. Li Botao, operator. OpenAI Codex GPT-6 /root,
26 December 2026 UTC. Input main
**262baa0898d80e85ebe41daffcd4daa0c3c03bd5**.

Use [higher energy §§1–4](overlap_higher_energy_dec26.md)
**f8490c1abc22a1e9a8aaee643c0ce6dfb6d84128** and
[projection §§1–5](overlap_higher_projection_dec26.md)
**b10f9f6848ef295404d57761261cc4d8e24e401d** on the same
massless four-axis antiperiodic fit. Take the cutoff limit
then the volume limit. Keep the original normalization, the
undivided ket including every rank and the hypotheses of
these notes. In particular $e=0$ when using the global charges.

* [Stencils §1](overlap_composite_five_dec25.md)
  **887396f0de5db114c2be7fd4cd506b53b65eb821**,
  [profile derivatives (1)–(10)](overlap_composite_jets_dec25.md)
  **d95219f72baf171408e50853456ffde982106621**,
  [collisions §§1–6](overlap_composite_collisions_dec25.md)
  **6beabf2969ffbce3f02c11ff3830ccfe1aa00783** and
  [both deletions §§1–5](overlap_composite_contacts_dec25.md)
  **02e29204efe6f5ff3735143eb36d3046fb870056**.
* [Short distance §§1–3](overlap_short_distance_dec25.md)
  **d15ad761d9ce7ffdf0b246d21c0c47e56441c27b**,
  [connected (1)–(3)](overlap_division_connected_dec24.md)
  **410a60374454c009fc491f795d845805283f7f17**,
  [products §§1–6](overlap_composite_products_dec25.md)
  **cbd49ed9fdf7295ae6f73b539d1163f0c75be4c6** and
  [volume (1)–(6)](overlap_antiperiodic_volume_dec25.md)
  **d0b834d5678f515f8feec873a7cf4d8c76e14f85**.
* [Action §§1–5](overlap_supercharge_action_dec25.md)
  **407b0cef3ceed85256150d3a01715276e270ec4a**,
  [algebra §§1–4](overlap_supercharge_algebra_dec25.md)
  **5d6e73239bb2937d3225e85794f27910c7446791**,
  [generation §§1–7](overlap_generation_dec26.md)
  **665ec8161370442f24ec4a74efc49f2925192fb7**,
  [separated §§3–5](overlap_supercurrent_separated_dec25.md)
  **c7243f773b7215c5e43a3654569860108ad099b8** and
  [sectors (a)–(e)](overlap_clustered_sectors_dec25.md)
  **ae5e9fe1fcda522f1bd1a6995dfafc151b35fb0b**.

We use the unrestricted receiver estimate discussed at the
start of higher energy for [November (126.22)–(126.25),
pp. 1038–1040](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
The two supports at spacing $a_q$ need not have distinct
receivers at the next step.

## 1. The assertion

Use the separated words of higher energy §1. Write $O(v;g)$
for a single renormalized insertion with the scalar subtractions
of collisions §3 and $\overline O(v;g)$ for higher energy (1).
The bar here denotes subtraction of the mean. The bar on
$\bar J,\overline Q$ denotes the opposite chirality. For top
dimension $w$, take all the **one-position** coordinates of
profile derivatives (1) with that top dimension. A coordinate
$(d,\gamma)$ is the field in $V_d$ on the profile
$\rho_0^{|\gamma|}\partial^\gamma g$ with the indicated
coefficient, $d+|\gamma|\le w$ in the parity of $w$,
$\rho_s=L^{-9s/10}$. Use the quotient by vectors for which
$\omega(\overline O(v;g)W)=0$ for every $g$ and every separated
$W$ away from $g$. Here $\omega$ is the four-space functional
before decomposition. The quotient and the centering are fixed
there throughout.

**Theorem 1.** For $w=3,7/2,4,9/2$ each spin component of
the two currents gives a unique linear map $\mathsf Q_\alpha$
or $\overline{\mathsf Q}_{\dot\alpha}$ from this quotient to
the one of top dimension $w+1/2$. For $f$ one on a neighborhood
of $\operatorname{supp}g$ and with compact support away from $W$,
$$
 \omega\big(J_{\mu\alpha}(\partial_\mu f)\overline O(v;g)W\big)
     =\omega\big(\overline O(\mathsf Q_\alpha v;g)W\big),           \tag{1}
$$
and likewise for the other chirality. The divergence contracts
coordinate components with the Euclidean metric. The same
coefficients work for every such $W$, including any number
of separated fields of dimension five. They work in almost
every component of higher energy Proposition 4. In particular
the action on the $85$ input stencils of dimension four is a
combination of the $196$ stencils of dimension $9/2$, the
$24$ lower ones of dimension $7/2$ and their first derivatives.
No numerical values of the new mixing matrices are stipulated.
Equations (4), (6) and (12) below specify them in the quotient.

Use the actual $J,\bar J$ of projection §3. Write
$\mathsf q_\alpha$ for a shell insertion as in projection §4
and $\mathsf Q_\alpha$ for its field coefficients. All supports
in (1) are disjoint at evaluation. No value of a product on
a new coincidence diagonal is used. Moving an odd shell past
a preceding word of parity $b$ gives $(-1)^b$.

## 2. One variable profile, through dimension five

Take first the $(w,0)$ coordinate with $|v|\le1$.
Use the functions $\phi,\chi$ of action (5) with $\phi=1$
on a neighborhood of $\operatorname{supp}\chi$ and
$\sum_{k\in\mathbb Z^4}\chi(y-k)=1$ over integer translates.
Write $a_q=a_0 L^{-q}$,
$f_x(y)=\phi((y-x)/a_q)$, $\chi_x(y)=\chi((y-x)/a_q)$.
For $q$ large enough the sum of the pair correlations
$$
       \sum_{\substack{x\in a_q\mathbb Z^4\\\mathrm{cell\ centers}}}
             J_{\mu\alpha}(\partial_\mu f_x)O(v;\chi_xg)              \tag{2}
$$
against $W$ gives the left side of (1) in four-space.
Indeed replace $f_x$ by $f$ in each pairing, using conservation
with $O(v;\chi_xg)W$. The difference in centering is zero by
conservation with $W$. For non-translation-invariant raw scalars
use this argument on centered fields first and apply conservation
separately to each number. At the cutoff use (2) as written,
without assuming conservation. In a fixed period take one
lift of the box with a positive margin and use the periodic
grid with spin transport for the arrays.

Use $p_q$ of short distance (1), allowed to increase by fixed
powers and fixed constants. In particular $\log p_q$ is bounded
by $C(1+\log\log x_q)^2$ for the running parameter $x_q$ there.
Use the one-position norm of profile derivatives §1 on the
**variable** $g$, with up to six derivatives. Take the supremum
inside each entry. The input sizes for the two marks at $q$,
up to $p_q$, are bounded by
$$
      L^{61q/100},\qquad
      L^{(w-4+21/100)q},\qquad
      P_q=L^{(w-7/2+32/100)q}                                      \tag{3}
$$
for the first, second and product respectively. Indeed for $s\ge q$
the lift of the current costs $L^{-49s/100}$ by profile derivatives
(9). Its differentiated profile costs $C L^q(1+\rho_s/a_q)$
in the one-derivative norm. For the other mark the lift costs
$L^{(w-4+1/100)s}$ and multiplication by $\chi_x$ costs at most
$C(1+\rho_s/a_q)^2$ in the required norm. Each term of the lift
uses at most two derivatives including the lower columns, by
(7) there. The product rule with the scaled derivatives on $g$
gives this same bound with the inner supremum. Since
$\rho_s/a_q\le a_0^{-1}L^{q/10}$, (3) follows with extra growth
at most $L^{51(s-q)/100}$ per mark above $q$. This computation
uses the original $\rho_s$ at **all** levels.

For $s\le q$ write $K_s$ for the marked array in (2) summed over
the centers, excluding extracted scalars. Include the spin
component and the sum over $\mu$. This array has one profile $g$.
Use the placements of connected §1, taking the incident root of
the mark containing $g$ at a reunion. The enlarged support
includes both parents. Then
$$
 \begin{aligned}
 K_s&=\mathcal T_s K_{s+1}+B_s\quad(s<q),\\
 |K_q|&\le p_q P_q,\qquad
 |B_s|\le p_q P_q L^{-9(q-s)/5}.
 \end{aligned}                                                       \tag{4}
$$
Here $\mathcal T_s$ sums the linear images of the children and
$B_s$ sums the connected two-input term before scalar extraction,
with the scalar taken out. The norms are the cubic norms with
the indicated profile test per root. Covariance by $a_s\mathbb Z^4$
holds after the sum since $s\le q$. For the definition on all
roots use the full translated array of the profile functional,
before evaluating at $g$.

To check (4), divide out the two separate factors of (3).
For fixed $x$ a term meeting both supports for $s\ge q$
has cover $1+n\ge c L^{19(s-q)/20}/b_q$ by short distance
Lemma 1(b), with $b_q$ the cover width. Thus above
$q+K_0$, $K_0\le C(1+\log\log x_q)$, a spare output exponent
pays both growth factors and the nonlinear price of connected
(3). In detail choose $E_s=c_1L^{19(s-q)/20}/b_q$ there
so $1+n\ge 4E_s$ and $E_s\ge C\log p_q+C(s-q)+C$ for a
large fixed $C$. Starting at zero, the normalized mixed
cost is bounded by
$$
   C'e^{-8E_s}
       \left(CL e^{-E_{s+1}}+C p_s L^{102(s+1-q)/100}\right)
       \le e^{-E_s}.
$$
On the remaining $K_0$ steps the linear products, growth
and forcing cost at most $p_q$ by short distance (1).
At $q$ a fixed center has total norm over roots at most
$p_q$ for each mark and the pair. Indeed the assigned root
descends from a mark in a box of side $C a_q$, or one can
use a spare cover exponent to sum the extra roots.
Below $q$ each **individual** mark at fixed $x$ therefore
has total norm at most $p_qL^{-29(q-s)/10}$ by the
one-occurrence bound $CL^{-3}$ of short distance Lemma 1(c).
This is a sum over roots without a child multiplier. The
same test on $g$ is allowed at every incoming level since
$\rho_s$ increases towards level zero. At a root of cover
$n$ the possible $x$ occupy at most
$C p_q(1+n)^4L^{4(q-s)}$ grid points. Charge the power of
$1+n$ to a spare cover exponent. This gives (4) since
$2(29/10)-4=9/5$. The estimates at fixed $x$ apply also
to the extracted scalars with their total norms as in short
distance Lemma 1(c). For the upper scalar sum use the
possible-root count $C p_s(1+n)^4L^{4(s-q)}$ against
the spare exponential above $q+K_0$. Thus after restoring
(3) the sum of absolute pair scalars at a fixed center is
at most $p_qP_q$.

Use the maps $\mathcal P,\mathcal D_s,\mathcal M_s,\mathcal L_{s,t}$
of profile derivatives (1), (7)–(9) at top $w+1/2$.
The exponents below are listed in hundredths. The column
$\xi$ is the gain of the zero-reading step including the
children, $\lambda$ bounds the lift exponent, $\eta$ is the
gain we retain, $\zeta$ the one used for volume transfer and
$\pi$ the exponent of $P_q$.
$$
 \begin{array}{c|r|r|r|r|r|r}
  w&100\xi&100\lambda&100\eta&100\zeta&100\pi&100(\zeta-\pi)\\\hline
  3&40&-49&35&25&-18&43\\
  7/2&80&1&75&60&32&28\\
  4&130&51&125&110&82&28\\
  9/2&170&101&165&150&132&18
 \end{array}                                                        \tag{5}
$$
Indeed $\xi=w_0+(9/10)(1+w+1/2-w_0)-4$ for the least
dimension $w_0$ of the **output** parity. The label of (2)
has this parity irrespective of its two input types.

Put $z_q=c_q=(\mathcal P\mathcal D_q)^{-1}\mathcal P K_q$
and $Q_q=K_q-\mathcal D_q[c_q]$. These $Q_s$ denote remainder
arrays, not charges. For $s<q$ put
$$
 \begin{aligned}
  A_s&=\mathcal T_s Q_{s+1}+B_s,\quad
  z_s=(\mathcal P\mathcal D_s)^{-1}\mathcal P A_s,\quad
  Q_s=A_s-\mathcal D_s[z_s],\\
  c_s&=L^4\mathcal M_s c_{s+1}+z_s,\qquad
           v_q=a_0^{-4} c_0,\\
  c_s-a_0^4\mathcal L_{s,0}v_q
      &=-\sum_{\substack{0\le t<s\\\mathrm{integration\ levels}}}
                          \mathcal L_{s,t}z_t .
 \end{aligned}                                                       \tag{6}
$$
The factor $a_0^4$ is the one in collisions (4).
All coefficients are read on the variable profile. They are
independent of the subsequent choice of $g$ and spectators.
Here $K_s=Q_s+\mathcal D_s[c_s]$ and $\mathcal P Q_s=0$.
By profile derivatives Lemma 1 and its triangular inverse
the cost of $Q_s,z_s$ is bounded by
$CL^{-\xi}|Q_{s+1}|+C|B_s|$. Take $C L^{-1/20}<1/2$ with
the fixed constants of the step. Since $\eta<9/5$ this gives
$|Q_s|+|z_s|\le p_qP_qL^{-\eta(q-s)}$, also at $s=q$.
The last sum in (6) costs at most
$p_qP_q L^{-\eta(q-s)}$ by $\lambda<\eta$. In particular
$$
 \begin{aligned}
  |\Delta_s|&=\left|K_s-\mathcal D_s[a_0^4\mathcal L_{s,0}v_q]\right|
                   \le p_qP_q L^{-\eta(q-s)}\quad(s\le q),\\
  |a_0^4\mathcal L_{q,0}v_q|&\le p_qP_q .
 \end{aligned}                                                       \tag{7}
$$
Here and below all constants may depend on fixed profiles
after evaluation. The powers are uniform in $q,N,d$.

## 3. Transfer without a sum over free labels at each step

Write $\Phi=O(v_q;g)$, and $S_q$ for the sum of the extracted
scalars of the pair (2) alone, with both single scalars already
subtracted. This notation for the number $S_q$ is local to the
transfer argument. The number is bounded by $C_g L^{4q}p_qP_q$
by §2. Put in every reflected cell a copy of
$$
                \mathcal Y=\big((2)-S_q-\Phi\big)W .                 \tag{8}
$$
Here $(2)$ means the ordered sum of products, before taking
expectation. First take $W$ a fixed homogeneous monomial with
$p$ raw marks. Use cells of fixed side $\ell$ as in volume §1,
large enough for all the supports in one cell, with fixed
positive margins from the faces and between the pair region
and all of $W$. The supports of different marks of $W$ have
a fixed positive separation as well. Take $q$ sufficiently large.
The reflected images carry the coefficients of the reflected
calculation, by collisions §6. For odd factors reverse their
order in the reflected word. We can also take the image of
the entire ordered block directly, which keeps its order
internal to that block.

**Regrouping.** Expand the integrations into their marked
operations and the final scalar and density products. In each
cell make one of two choices.

1. Include terms in which the two marks in (2) first belong to
   one connected coefficient **without** any other mark, and all
   the terms of $-\Phi$. Regard this pair of labels as a single
   label of parity $1+|O|$ modulo two. Its autonomous input
   at level $s$ is exactly the pure two-label coefficient summed
   over $x$ minus the single $\Phi$ coefficient. Thus for $s\le q$
   it is $\Delta_s$. For $s>q$ use the same difference without
   the low-level projection. The extracted scalars on this
   label alone cancel against $S_q$ and the single subtraction
   of $\Phi$.
2. Include the remaining terms of (2). Keep both labels, and
   **fix one common $x$** for the cell. Exclude the autonomous
   coefficient on these two labels together at every level,
   including its scalars. This includes the case in which they
   first meet simultaneously with a third mark, and also the
   case in which the two marks reach distinct final factors.
   In this choice the sum over $x$ is outside the entire
   integration and the final density estimate.

To see the identity, follow the labels from the bare end to
the first output in which they occur together. No join is
undone. On its own two-label set the sum of all histories at
a given level is precisely the autonomous coefficient there.
Every later operation involving this set depends multilinearly
on this one input. The two labels form a consecutive block in
the requested coefficient. Moving it across other labels
has the sign of their combined parity, so the subtraction of
$\Phi$ is made before taking absolute values. In the exponential
notation this is the coefficient with the external variables
moved to the left, converted back to field order as in collisions
§3. For a scalar on just the pair, the residual factor contains
none of its labels. The sum of these scalar terms cancels
the summand $-S_q$ of (8) exactly. Single scalars cancel in
the same way. This proves the two choices by multilinearity,
including products at the last observation. In particular one
never takes independent sums over two different centers for
the same pair.

For the second choice rescale the two labels by reciprocal
constants so both initial sizes in (3) become $P_q^{1/2}$.
Fix the choices and all centers of the second kind in every
cell. Call the pair region and the spectator region in each
cell two different groups. A set is mixed when it meets at
least two groups. Use the following radii, with $q\ge s_0$
and $l_s=(q-\max(s,s_0))_+$, $j_s=(s-q)_+$, where the plus
subscript takes the positive part. Write
$\Lambda_s=P_q^{-1}L^{\zeta l_s}$ and $r=r_*/p_q$ with the
power of the polynomial chosen sufficiently large.
$$
 \begin{array}{c|c}
  \text{label}&\text{radius at }s\\\hline
  \text{single block in choice 1}&r\Lambda_s L^{-2j_s}\\
  \text{each fixed mark in choice 2}
       &r\Lambda_s^{1/2}L^{2l_s}L^{-2j_s}\\
  \text{each spectator}&r L^{-2\max(s,s_0)}
 \end{array}                                                        \tag{9}
$$
All radii here are multiplicative within the selected expansion.
For a pure block one uses its computed autonomous array as an
input, with no second generation from separate marks in that
choice. For the other choice the pure pair is suppressed.
A mixed coefficient always starts at zero on the bare end.
At any later step its linear part is the step on that mixed
coefficient, and its nonlinear part is the usual multilinear
coefficient on the retained inputs. This follows from the same
first-join description. Only actual receivers with the prescribed
slot signs enter. For raw failures use the fixed number of
stencils at each flag before the independent overcount, as in
collisions §2 and connected §3.

**Pure costs.** With the weights (9) applied, the costs per
root summed on the pure input sets are bounded as follows,
with a fixed scale polynomial denoted here by $p_q'$.
For the pair region use
$$
 C r p_q'
 \begin{cases}
       L^{-(\eta-\zeta)(q-s)}+
             L^{-(29/10-2-\zeta/2)(q-s)}, & s\le q,\\
       L^{-99(s-q)/100},                 & s>q .
 \end{cases}                                                         \tag{10}
$$
Below $q$ this is (7) and the individual total-norm estimate of
§2. Both exponents are positive, the second at least $3/20$.
Above $q$ the $\Phi$ term uses (7) and the lift at the output
top with exponent at most $101/100$. The pure pair summed
over $x$ costs at most $p_q'P_q$ per root by the upper bound
of §2. At $s\ge q$ the centers meeting a cover at this root
number at most $C p_q'(1+n)^4$ since
$b_s a_s/a_q\le C b_q$. This count uses the spare cover
before the sum. The single marks of choice 2 are fixed
separately. For the spectator group use
$C_W r L^{-91s/100}$ by collisions (12)–(15) with its fixed
separations. A spare cover exponent sums possible cells in
all these bounds, as in collisions §6.

**Mixed costs.** Let $g_s,h_s$ be the resulting pure and mixed
sums, respectively, at the worst root, with the sum over
label sets **inside** that supremum. The groups are mutually
separated by a fixed distance. For a mixed entry meeting $m$
groups its cover at $s\ge s_0$ costs at least
$c_0(m-1)L^{19s/20}$ by products (13). Each group uses at
most $p+2$ labels and the ratio of new to old radius is at
most $L^3$ per label. With two spare output units we get
$$
 h_s\le\sup_{m\ge2}
 L^{6(p+2)(m-1)}e^{-2c_0(m-1)L^{19s/20}}
 \left(CL h_{s+1}+p_s(g_{s+1}+h_{s+1})^2\right).                     \tag{11}
$$
This is connected (2)–(3) on independently overcounted inputs
after receiver payment. Choose $s_0$ so the prefactor times
$1+CL$ is at most $\tfrac14 e^{-c_0 L^{19s/20}}$.
Using $p_s\le p_q' L^{(s-q)_+/10}$, choose the denominator
of $r$ to dominate the products of the finitely many scale
polynomials in (10)–(11). Then
$p_s(g_{s+1}+h_{s+1})\le1/2$ and
$h_s\le r_* e^{-c_0 L^{19s/20}}$ by downward induction for
$s\ge s_0$ and small $r_*$. Below $s_0$ all radii are
constant. The remaining finite number of steps with bounded
constants works upon decreasing $r_*$ independently of $q$.

The mixed scalar bound has the same right side. Transfer to
the radii at zero costs at most $L^{6(p+2)(s-s_0)(m-1)}$
for $s\ge s_0$, paid from another spare cover exponent by
increasing $s_0$ first. The sum over all levels and roots is
bounded by $C d^4$, using the summability of
$L^{4s}\exp(-cL^{19s/20})$ over levels. Pure spectator scalars
cost a fixed amount per cell by collisions §6. There are no
remaining pure scalars of the pair region. At observation
zero the density bound of volume (4)–(5) thus costs a fixed
constant per cell before coefficient extraction.

For each cell of choice 1 the inverse radius costs
$r^{-1}\Lambda_0^{-1}$. For choice 2, **after** extracting
both labels, the sum over its single common center costs
at most
$$
 C_g L^{4q}\big(r\Lambda_0^{1/2} L^{2(q-s_0)}\big)^{-2}
       = C_g r^{-2} L^{4s_0}\Lambda_0^{-1}.
$$
The most this adds is a fixed constant and a polynomial per
cell. The spectator radii and the two choices have the same
property. As $d^4$ divided by the number of cells is fixed,
the resulting bound for the filled value is
$(C_{g,W}p_q P_q L^{-\zeta q})^{(d/\ell)^4}$,
uniformly in all fixed choices after the indicated sums.

For the sign in choice 1 one can keep the actual exponential
coefficient $H_I$ of collisions §3. For $b_I$ odd external
labels the half-operator equals $\mathrm i^{b_I\bmod 2}H_I$.
Replacing the adjacent variables of the pair by one variable
of the same total parity leaves this factor unchanged in
**every** coefficient containing the pair. In particular on two
odd external labels the internal minus of the exponential
coefficient is kept in $K_s$. A cubic term still has its
original minus relative to a single slot when expressed on
the centered fields. No sign is put into a radius.

**Limits.** For fixed $q$ the inverse of $\mathcal L_{q,0}$
is bounded uniformly in the cutoff and period by the finite
product of profile derivatives (8) and (5). Thus (7) permits
one diagonal refinement at the cutoffs then periods for all
$q$ and a basis of the input vectors and all current rows.
The limit of $v_q$ at fixed $q$ will be denoted by the same
letter. For any fixed $g,W$ one may further select the
bounded scalar $S_q$ at each fixed $q$ while taking the
cutoff limit. The choice disappears by subtraction with
$W=1$. Indeed every term in (8) and its filled images for
fixed $q,d$ is a finite combination of products at positive
separations, to which collisions Theorem 3 applies. Apply
volume (6) to the limit at fixed period with one occupied
cell, then subtract its $W=1$ version multiplied by the
bounded $\omega_d(W)$. This gives
$$
 \left|\omega_d^{\rm c}\big([(2)]W\big)
         -\omega_d^{\rm c}\big(O(v_q;g)W\big)\right|
      \le C_{g,W} p_q L^{-(\zeta-\pi)q}.                              \tag{12}
$$
Here the superscript means subtraction of the product of
the expectation of the designated block and the expectation
of $W$. The same bound holds in four-space. Expanding centered
spectators into raw fields and numbers is allowed by the uniform
one-point bounds. Every change of subsequence retained the
same initial functional.

In four-space the left block in (12) has the value in (1)
after taking its connected pairing. Indeed (2) agrees by
conservation, and the pair with $W=1$ vanishes by projection
(7) around the single field. The functionals
$v'\mapsto\omega(\overline O(v';g)W)$ separate the finite
output quotient by definition. Select a finite basis of its
dual from these tests. On this basis (12) gives convergence
of the classes of $v_q$ at rate $C p_q L^{-(\zeta-\pi)q}$
to a unique class. In dimension zero take the zero class.
Taking the limit for each additional test gives (1) with
that same class. This proves linearity, uniqueness and
independence of the partition and of any coefficient
subsequence on the given functional. It is here that the
strict last column of (5) is needed.

For an input profile derivative use (1) on that differentiated
profile with the same plateau. Moving the derivative to the
output increases the allowed test degree by exactly the
amount available. If the input represents zero, test it on
the current shell and $W$, which are separated from the input.
Then the right side represents zero also. This proves
descent from all the one-position coordinates, including
their linear relations. Finally sectors (e) applies with the
exterior of $\operatorname{supp}f$ and the entire difference
in (1) inside. Use a countable exhaustion with strict margins
and continuity, or the defining closed conditions of sectors
(a)–(e). The same identities hold after decomposition with
the same centering. This proves Theorem 1.

## 4. Forty relations with the larger spectator list

**Lemma 2.** Through dimension four the null subspaces in
Theorem 1 equal the null subspaces of action §1.

**Proof.** The old and the present tests both contain all
separated old fields. These give the same upper bound as
algebra Lemma 1, by generation Corollary 1. Explicitly charge
modulo four and inversion separate $V_3$ from the higher
part of the even space. There are no null vectors in $V_3$
or $V_{7/2}$. The two upper bounds from the reflected free
tests in the even higher part are
$$
          21+32+16-(21+24)=24,\qquad
          32+8-(12+12)=16 .                                         \tag{13}
$$
Thus it suffices to produce these dimensions on the **union**
of the two test lists.

Use precisely the rows of action (21), (22) and algebra (10).
There are $16+8$ averaged link differences, with respectively
opposite and equal chiralities on the antisymmetric pair of
spin slots. For each,
$$
 \begin{aligned}
  K_{\alpha\beta\mu}(o)-K_{\beta\alpha\mu}(o)
     &=\tfrac12\big(\ell_{\alpha\beta\mu}(o)
                      -\ell_{\alpha\beta\mu}(o-\mu)\big),\\
  0&=\sum_{\substack{o\\\mathrm{bare\ sites}}}
     \left[g(a_No)(K_{\alpha\beta\mu}-K_{\beta\alpha\mu})(o)
       +\tfrac12\big(g(a_N(o+\mu))-g(a_No)\big)
                       \ell_{\alpha\beta\mu}(o)\right].
 \end{aligned}
$$
Here $\ell_{\alpha\beta\mu}$ is the transported link bilinear
of action §5. Each spin seam occurs twice. The identity survives
the prescribed signed-permutation average and every spectator.

The other $8+8$ rows are the neutral and charge-two spin
projections of the equation for $X_\alpha(o)\cdot(DX)_\beta(o)$
and their mirrors, as in the cited formulas. In the original
$X$ order, move $DX$ past the first slot and use both deletions
(1). Its contraction with that first slot is
$[(D-1)C^{-1}]_{\beta\alpha}$ at $(o,o)$ with the color trace
understood. The sign follows from this one exchange.
Subtract this trace for the neutral row. For the charge-two row
the trace is paired with a charge-two spectator and hence
vanishes by the fixed-link rule. More explicitly decompose
$W$ into charges **before** deleting any slot. Only the component
balancing the row contributes, and the other projection of $DX$
drops out on that component. Every remaining deletion has a
distant endpoint. By both deletions (5)–(6) and its proof
including the microscopic count for the higher lifts, the
summed remainder for each fixed period is bounded by
$C_{g,W,d}\exp(-c\delta_0/a_N)$ for separation $\delta_0>0$.
The same holds with $W=1$ after trace subtraction or projection.
This uses the first deletion formula and its absolute bound,
without any inverse at a zero of the vacuum coefficient.
The trace and row norms are those of algebra (10) and action
(22), with the grouped connected paths of both deletions §5.
In particular the trace's constant drops out of a connected
value and its curvature-pair reading costs $C h^{-2}t_N^2$,
where $t_N$ is the gauge scale in short distance §1.

For clarity, the rank and the projection estimate must be
used together. The charged $16$ rows have rank $16$ already
on $P_4(1)$ by action Lemma 3. For the neutral rows use
algebra (11) with $\ell^a_\mu=(y-z)_\mu/a_s$, since the
first differences in the profiles of the link rows have
size $a_N$ and $a_N/\rho_N$ tends to zero. On the $16$
link rows $P_3(\ell^a)$ reads the $16$ independent neutral
bilinear derivatives. On the $8$ other rows it vanishes,
and $P_4(1)$ reads the independent Dirac slopes of algebra
Lemma 1, with an error tending to zero. This gives rank
$24$ with a uniform lower bound. On these neutral rows the
constant bilinear reading vanishes by inversion. The use
of $a_s$ here is restricted to this one-label calculation.
For the link rows the one-site offset of the profile is
carried with the root, hence still within $Ca_s$ at level
$s$. The other rows read at the root or its descendants.

Apply the expansions of action Lemma 2 for charge two and
algebra (11)–(12) for charge zero. In the latter coordinates
return to the prescribed derivative scale at level zero by
the fixed invertible conversion $a_0\partial_\mu g=
(a_0/\rho_0)\rho_0\partial_\mu g$. On unit vectors of the
resulting images the single difference arrays at level $s$
have bounds, respectively,
$$
        C_\varepsilon L^{\varepsilon N-(N-s)/3},
          \qquad C\,2^N(C'/L)^{N-s}.                                 \tag{14}
$$
The energy of an input word is irrelevant to this estimate.
For example take $\varepsilon=1/100$, $C'\ge1$ and $L$
with $2C'/L<1$. After division by
$L^{-(1/3-1/100)N}$ or $(2C'/L)^N$ the prices are bounded
by $C L^s$. The scalar of a lone difference cancels in
the connected value. A mixed array with a spectator starts
at zero. The linear multiplier and the forcing are bounded
by $CL\exp(-c\delta_0L^{19s/20})$ and
$C_{p,W,d} L^{C_p s}\exp(-c\delta_0 L^{19s/20})$ by induction
on the number of spectators, exactly as in both deletions
§5. This uses collisions (7), (11)–(12) on spectator subsets,
with their fixed separations. Above a fixed level the linear
multiplier is below $1/2$ and the root sum on the scalar
forcing converges, including $L^{4s}$. The lower levels are
finite. Observation at zero therefore costs a bounded
constant times the divided-out factor, including disconnected
terms in the density. The exponentially small bare errors
remain small under the inverse bounds $C_\varepsilon
L^{\varepsilon N}$ and $C2^N$ for the rows. On the old test
list these are exactly the estimates of the two cited proofs.

The images in (14) use no spectators. Take limits of the
same finite-dimensional subspaces first at fixed period,
then as the period increases. Compactness of each fixed-rank
Grassmannian and the estimates on its whole unit sphere
give subspaces of dimensions $24,16$ on the union. Equality
in (13) proves the claim. $\square$

Consequently the first two maps of Theorem 1 are the old
maps of action (15) with the identical physical normalization.
Indeed on old separated tests both give (16) there, and
the old separated tests already determine the output class.
This conclusion concerns the images as classes, including
the derivatives and both field-equation projections.

## 5. The two kinds of brackets

Write $\Theta_{\mu\nu}$ for the centered symmetric tensor of
algebra (17), using its $a>0$ and
$t^\nu_{\alpha\dot\alpha}=(\gamma_\nu C^{-1})_{\alpha\dot\alpha}$.
Here $C$ is the charge matrix. Write $\mathsf p_\nu E$ for
$\Theta_{\mu\nu}(\partial_\mu f)E$ with $f$ one near the
entire separated word $E$ and supported away from any exterior
spectators. This denotes a local flux. In the following
equations $\partial_{\alpha\dot\alpha}=t^\nu_{\alpha\dot\alpha}
\partial_\nu$ with the sum over the four coordinate directions.

**Theorem 3.** For every word of higher energy §1, in all
exterior pairings and on the enlarged positive word domain
$\mathcal D_0$ of projection Theorem 4,
$$
 \begin{aligned}
   \{\mathsf q_\alpha,\mathsf q_\beta\}E
       &=\{\bar{\mathsf q}_{\dot\alpha},
                     \bar{\mathsf q}_{\dot\beta}\}E=0,\\
   \{\mathsf q_\alpha,\bar{\mathsf q}_{\dot\alpha}\}E
       &=a\,t^\nu_{\alpha\dot\alpha}\mathsf p_\nu E .
 \end{aligned}                                                       \tag{15}
$$
The flux on the right is well defined and conserves the
vacuum. On the old multiplet it is the derivative even with
higher exterior spectators. The operators on $\mathcal D_0$
are the ones induced by the indicated shells. All assertions
hold also in almost every enlarged component.

**Proof.** Theorem 1 and Lemma 2 give the same currents
$\mathsf q_\beta J_{\mu\alpha}$ and
$\bar{\mathsf q}_{\dot\alpha}J_{\mu\alpha}$ as algebra
Theorems 1 and 2 in the old quotient. Test conservation by
taking the current profile $\partial_\mu h$ with $h$ supported
away from the spectators and the transforming shell one near
all of $\operatorname{supp}h$. The inner conservation law
makes the value zero. Since the classes agree on the enlarged
list, the first transformed current is an improvement as in
algebra (15), and the second is
$$
    a\,t^\nu_{\alpha\dot\alpha}
       \left(\Theta+\tfrac12\mathcal C^1+
                          \tfrac{\varsigma}{4}\mathcal C^3\right)_{\mu\nu}
$$
by algebra (17), with its orientation sign $\varsigma$ and
improvements (5) there. Each improvement has the form
$\partial_\rho\Sigma_{[\mu\rho]\nu}$ with antisymmetry
in $\mu,\rho$. Its flux at $f$ is zero since
$\partial_\rho\partial_\mu f$ is symmetric. This holds also
for the field in the first transformation and for the mirror.
The four matrices $t^\nu$ form a basis. Thus the stress
divergence vanishes away from the enlarged spectators, and
its shell is independent of $f$ there.

Let $f_1$ be one near the support of $f$ and $f_2$ one near
$E$, supported in the interior plateau of $f$. All three
cutoffs avoid the exterior spectators. The flux of the
transformed $J$ uses the difference $f_1-f_2$ as its
transforming function. For the opposite chirality the two
terms before evaluating are
$$
   \bar J(\partial f_1)J(\partial f)E
         -\bar J(\partial f_2)J(\partial f)E
     =\bar J(\partial f_1)J(\partial f)E
         +J(\partial f)\bar J(\partial f_2)E .
$$
Here the spin components are kept fixed. Both expressions
on the right are nested shells. This proves (15), including
the sign for an odd $E$, and also proves its same-chirality
version by replacing the outer current. The computation
uses (1) on the **current**. Thus even the inputs of dimension
five need no single-field action in a space of dimension
$11/2$. For positive words take all the supports in the
positive half, and test against arbitrary reflected words.
Projection (8) gives (15) on their classes. Since the $t^\nu$
are independent this proves descent and vacuum annihilation
for every $\mathsf p_\nu$. On products the bracket is an
even derivation by the cancellation of the two odd cross
terms, also directly by summing the disjoint cutoffs.

For the assertion about the old multiplet, all relations
of algebra (13)–(18) concerning fields of top at most four
have just been transferred. Scalar terms in a single action
are absent by projection (7) with (1). In particular the
mixed bracket $\mathsf D_{\alpha\dot\alpha}$ on the six
bilinears is $a\,\partial_{\alpha\dot\alpha}$ against
the enlarged list. Here and in the argument below derivatives
commute with the shells on the field inside, by keeping the
plateau fixed in a neighborhood of its support. The proof
of algebra Theorem 4 now applies directly in these pairings.
The relevant steps are as follows.

* From same-chirality vanishing, the Jacobi identity gives
  $[\mathsf D_{\alpha\dot\alpha},\mathsf q_\beta]
   =\epsilon_{\alpha\beta}\mathsf Z_{\dot\alpha}/2$ and the
  mirror relation, where $\epsilon$ is the antisymmetric
  Weyl block of $C^{-1}$ and $\mathsf Z$ is the coefficient
  of that block. On the scalar descendants use the nonzero
  anomaly coefficients $r,\bar r$ of algebra Theorem 3.
  In algebra (18), $\mathsf X-\bar{\mathsf X}=3\partial\cdot R$,
  $\bar{\mathsf q}\bar{\mathsf X}=0$ and
  $\bar{\mathsf q}\mathsf X=-2\bar r\slashed\partial\Lambda$
  by (17) and conservation of $\bar J$. Thus
  $\bar{\mathsf q}F=2a\slashed\partial\Lambda$ and the
  reflected equation holds. Here $\Lambda,F$ are the first
  and second descendants of $\varphi$, and the slashed
  derivative is algebra (4). Algebra (14), (16) now give
  $\mathsf D=a\,\partial$ on these descendants as in its
  Theorem 4, Step 2.
* Set $\mathsf D'=\mathsf D-a\,\partial$. Applying the
  commutator to $R$ gives
  $\mathsf D'_{\alpha\dot\alpha}J_{\gamma\dot\gamma\beta}
   =\epsilon_{\alpha\beta}\mathsf Z_{\dot\alpha}
          R_{\gamma\dot\gamma}/2$.
  The antisymmetric part in $\beta,\gamma$ on the left is
  zero by the result on $\bar\Lambda$. This forces
  $\mathsf ZR=0$, hence $\mathsf D'J=0$, and likewise
  $\mathsf D'\bar J=0$.
* Applying both commutators in (17), the improvements
  already have $\mathsf D'=0$, so algebra (36) makes
  $a\mathsf D'_{\alpha\dot\alpha}
     \Theta_{\gamma\dot\gamma;\beta\dot\beta}$ a multiple of
  $\epsilon_{\alpha\beta}\epsilon_{\dot\alpha\dot\beta}$
  with remaining indices $\gamma,\dot\gamma$. Symmetry in
  the two vector slots forces every such coefficient to
  vanish. This proves the multiplet assertion.

These are implications of identities with separated exterior
tests. They can be used inside further shells by taking those
shells as additional tests. They also hold after decomposition
by Theorem 1 and sectors (e). $\square$

## 6. Real-time action as a strong equality

Let $Q$ denote the **closure** of any one current component
on the enlarged $\mathcal D_0$. Use its corresponding map
$\mathsf Q$ of Theorem 1. Write $\mathcal D=\bigcap_kD(H^k)$
and take
$$
   \mathcal D(Q)=\{\psi\in\mathcal D\cap D(Q):Q\psi\in\mathcal D\}.
$$
Use $\varphi_v(h)$ for the spacetime field of higher energy
(11) with the coefficients $v$. For profile derivatives
use the field on the differentiated test as in §1, continuing
$\partial_4$ on fields as $\mathrm i\partial_t$ and spatial
derivatives without a change. Thus a factor $\partial_4$ on
the **test** in a coordinate of §1 becomes
$\mathrm i\partial_t$ on the real-time test. No complex
conjugation is applied to a test in this linear convention.

**Theorem 4.** For $v$ of parity $b$ and top dimension at
most $9/2$, $\varphi_v(h)$ preserves $\mathcal D(Q)$
for every Schwartz $h$, and there
$$
       Q\varphi_v(h)\psi-(-1)^b\varphi_v(h)Q\psi
                         =\varphi_{\mathsf Q v}(h)\psi .              \tag{16}
$$
This holds on the intersection for all four components and
extends to finite products of these input fields by the
graded Leibniz rule. On the old space every smooth energy
vector is in this intersection. In particular the right side
for $v$ of top four restricts there to the previously defined
charge commutator of generation §6.

**Proof.** The graph of $Q$ is invariant under the diagonal
heat semigroup by projection §4. Since the heat operators
are bounded self-adjoint, the graph reduces them. The
spectral resolution of $H$ is also that of $e^{-H}$ after
the inverse Borel change of variable. Thus the graph is
invariant under the diagonal real-time unitaries.

For $\epsilon>0$ sandwich the sharp field at time zero and
spatial test $g\in C_c^\infty$ by $e^{-\epsilon H}$ on both
sides, calling the bounded operator $A_\epsilon(v,g)$.
For a derivative coordinate use the corresponding derivative
of the translated insertion. On either side a positive heat
margin pays every fixed power of $H$ by
$\|H^j e^{-\delta H}\|\le(j/(e\delta))^j$ for $j\ge1$.
For a Euclidean time displacement $u$ the two heat lengths
are $\epsilon+u,\epsilon-u$. Thus the derivative of the field
is $-[H,\cdot]$, agreeing with $\mathrm i\partial_t$.
The coefficients of the output are understood in this
same sense.

First use a smooth compact time mollifier in
$|u|<\epsilon/2$, placing the field in the slab between zero
and $2\epsilon$ with the rest of the positive word shifted
by $2\epsilon$. Its action on words is the slab insertion
of higher energy §3. For $\psi\in\mathcal D_0$ split the
shell around this word into one near the slab field and one
around the shifted remaining word. The former equals the
output field by (1) in every reflected pairing. The latter,
moved past the slab field, is the original slab operator on
$Q\psi$ with sign $(-1)^b$. Hence the identity holds as
vectors. Mollifying down to $u=0$ gives operator-norm
convergence for both slab operators by higher energy (12)
with a strictly positive residual heat margin. Equivalently
the heat lengths above vary norm smoothly after reserving
$\epsilon/4$ on both sides. Closedness gives
$$
  Q A_\epsilon(v,g)\psi
      =(-1)^b A_\epsilon(v,g)Q\psi
                                +A_\epsilon(\mathsf Qv,g)\psi .
$$
Both bounded operators are fixed. Approximate in the graph
by $\mathcal D_0$ to obtain this equality for $\psi\in D(Q)$.
In particular a null output field has zero sharp sandwiches
by testing the same slabs without the charge.

Conjugate by $e^{\mathrm iHt}$ and integrate with $g=h_t$.
Spatial cutoffs and finite sums of tensor tests suffice by
higher energy (11), and convergence occurs on both entries
of the graph for fixed $\epsilon$. This gives the same
identity with
$e^{-\epsilon H}\varphi_v(h)e^{-\epsilon H}$ and its output.
For $\psi\in\mathcal D(Q)$, the heat operators converge to
the identity on $\psi,Q\psi$ in every power norm. Higher
energy (11) thus gives convergence on both graph entries.
Closedness proves (16) and shows that its output
$Q\varphi_v(h)\psi$ belongs to $\mathcal D$. The domain is
dense since $\mathcal D_0$ lies in it by positive heat margins
on a word and its shell. The Leibniz rule follows by using
(16) twice and cancelling the intermediate terms.

On the old space use projection (10), generation Theorem 4
and the old charge bound of the cone theorem cited there.
These give the smooth-domain assertion since the old charges
commute with $H$ and cost one half power. The old space
reduces the old fields by higher energy Proposition 4,
so both sides of (16) agree there for old inputs. The proof
works in the same enlarged components. $\square$

Equation (16) does not give a bound by $H^{1/2}$ on the
complement. Equation (15) identifies its mixed bracket with
stress flux. The equality of this flux with geometric
translations on arbitrary higher inputs remains to be shown.
The local single-field calculation stops before a dimension-five
**input**. No arbitrary coincidence scheme, full generating
hierarchy, mass gap or change of grade is asserted.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
