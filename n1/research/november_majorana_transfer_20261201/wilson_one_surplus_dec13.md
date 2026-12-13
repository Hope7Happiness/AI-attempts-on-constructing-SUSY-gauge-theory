# One more Wilson equation than ordinary tests at either mass sign

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**2e304602a1040db9a389b5f5fcf8d2ed04d8318c**.

The [one-surplus calculation by Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7676701308)
identifies three classes of pairs and proposes inverse
estimates at nonnegative mass. We use its ordering and
counting. We obtain signed bounds on the **whole mass cap**
for spatial polynomial rows, with a temporal spin condition
specified below. The argument needs neither of the inverse
estimates in that comment.

## 1. The physical coefficient

Use the [full Wilson defect (1)–(5), (8)–(13)](../joint65_20261209/wilson/equation_surplus_defect_dec09.md)
**1562c0e1fdadac919f4fa5e91f5d79759179b694**
and [current and force (1)–(21)](../stage30_20261124/wilson/ward/current_and_ward.md)
**05529a8a27a14f7d99d927dc5f1daac5a51e85f5**.
Thus $B$ denotes the full defect, $\lambda$ the canonical
Majorana field, $D_W(m)$ the Wilson matrix, $C$ the charge
form. Keep the full signed thermal integral divided by
its partition, with negative exponent, Berezin division by
$\operatorname{Pf}(C)$, periodic links and spatial spin,
antiperiodic time spin. Take

$$
 a=a_n=(36\cdot3^n)^{-1},\qquad N=36\cdot3^{2n},\qquad
 g=g_N=1/\sqrt{\log N},\qquad \beta=4/g^2,\qquad
                          |m|\le1/2592 .
$$

Put $B$ first, followed by $k=l+1$ equations $D_W(m)\lambda$,
$l$ ordinary fields $\lambda$ and $h$ gauge spectators.
Use the complete contact exponential on the combined list
before extraction. The physical factors in this order
are $a^{-1/2}/g$, $a^{3/2}$ per equation, $a^{5/2}$ per
ordinary field and $a^4$ per spectator.

Use smooth compact joint spacetime tests $\Phi$ of all
anchors. At its own anchor each test row contracts to a
gauge invariant, with coefficients polynomial in spatial
link entries and their conjugates on the same slice.
The same condition applies to each spectator. Degrees,
lattice radii, coefficient bounds and counts are fixed.
For example a spatial clover contracted in color with
a field or equation is allowed, with no factor $1/g$.
No fermion variable is restricted.

In the cubic term the contact expansion leaves two ordinary
slots. Classify it by the number of original ordinary tests
among those two. Uniformly in the cap we have

$$
\begin{array}{c|c|l}
 \text{number}&\text{physical bound}&\text{equation tests}\\ \hline
 2&C_\Phi g&\text{all spins}\\
 1,\ \text{spatial link}&C_\Phi g&\text{all spins}\\
 1,\ \text{temporal link}&C_\Phi g&
                 \text{one common temporal spin half}
\end{array}                                                          \tag{1}
$$

The last condition means that the equation covectors all
use only the upper two or all use only the lower two
components in the basis $\gamma_0=\operatorname{diag}(1,1,-1,-1)$.
It suffices that the two equations hitting the cubic in
that term use the same half. Ordinary tests have arbitrary
spin in all cases. All time coincidences are included.

In class zero and the five linear terms, exactly one
equation hits the defect at its center or a nearest neighbor.
In each pairing, write $X=ax$ for the physical defect
position and $Y=X+az$ for this equation anchor. Replace
**only the test** in these terms by

$$
 \sum_{\substack{0\le j\le3\\\rm Taylor\ orders}}
     \frac{a^j}{j!}(z\cdot\partial_Y)^j
                \Phi(\ldots,X,\ldots,Y,\ldots)\big|_{Y=X}.             \tag{2}
$$

For any fixed $\epsilon>0$ the change in these terms
costs at most $C_{\Phi,\epsilon}a\beta^\epsilon/g$,
with all spins. In particular with a common half for the
equations, the entire physical defect coefficient differs
from the actual integrated moments (2) by at most
$C_\Phi g$. If the test and its first three derivatives
in each individual equation position vanish at coincidence
with the defect, the complete coefficient tends to zero.
The moments keep the actual shifted fields, multipliers
and signs. Their vanishing has not been assumed.

## 2. Ordinary slots and signs

By [the undivided contact identity (3)–(6)](wilson_equation_distributions_dec07.md)
**3e30c28545f76b2563ca8681e35fe39fafca7275**
the equation–ordinary pair is $C^{-1}$ times a site
delta and the color metric. The contact exponential
removes all equation–equation pairs. The identity holds
as a polynomial also at negative mass. For instance at
fixed links it holds at all sufficiently large positive
mass and every coefficient is polynomial in the mass.

For a cubic monomial number its slots $0,1,2$ followed
by the $l$ test slots in order. For the two left over
$u<v$, the coefficient is the undivided two-field
integral in their order times the determinant on the
remaining columns in increasing order, with sign

$$
           (-1)^{3k+k(k-1)/2+u+v+1}.                                 \tag{3}
$$

Indeed the initial move costs $3k$ transpositions.
Moving $u,v$ to the end costs $(l+1-u)+(l+2-v)$.
Interlacing the ordered paired columns with equations
costs $k(k-1)/2$ before the determinant permutation.
In classes zero, one and two there are $3,3l,\binom l2$
choices of the pair, each with $k!$ determinant terms.
A linear monomial instead has sign $(-1)^{k+k(k-1)/2}$
and a complete determinant multiplying the vacuum.
This counts terms before zero entries or cancellations.

With the $g^2$ from the cubic coefficient extracted,
the common physical factor is

$$
     \frac{a^{-1/2}}g\,a^{3(l+1)/2}a^{5l/2}a^{4h}g^2
                         =g\,a^{4(l+h)+1}.                            \tag{4}
$$

All coefficients left in the local defect have bounded
degree and magnitude, by the original formula. Every
test–test pairing puts two covectors at one anchor
and gives a bounded invariant spatial multiplier.
Contract all colors in the part meeting the defect.
The resulting word is gauge invariant, also for one
fixed choice of paired slots with ordered spin types.
The invariant color sums in the differentiated hopping
must be kept in this assertion.

## 3. A summed fermion next to the kinetic operator

In this section use the transfer notation
$B=vF$ for the spatial weight times Fock density, $K$
for the kinetic convolution and $G=B^{1/2}K^{1/2}$.
Use [the temporal-link rule and joint slices, §2](../joint65_20261211/wilson_pointwise_contacts_dec12.md)
**331a0442da9136c7ff1f396ff487ad2bb89d8a99**
and [the odd spatial sums (5)–(8)](../joint65_20261211/wilson_sheet_contacts_dec12.md)
**dd8f6241c361890f95cbfe325402554f88dc5fd8**.
Temporal gauge inside the support leaves the outside
holonomy integral intact. For a neutral slice with
joint insertion the factors are $G^\dagger H G$,
where $H$ is its spatial multiplication normalized
on both sides by $B^{-1/2}$. The factors of a blank
slice have $H=1$. For a fixed number of bounded spatial
multipliers, fixed fields and individually summed odd
spatial blocks, the cited (5)–(6) bound $H$ by a
constant times the product of the spatial $\ell^2$
profile norms. This applies to coincidences in the
same joint map. Hölder uses $2N$ factors of index
$2N$, and $\|G\|_{2N}^{2N}$ is the thermal partition
on invariants.

We need one additional operation at a gap. Let
$M_x,M'_x$ be bounded-degree spatial link polynomial
multipliers of bounded coefficient sum near a spatial
site $x$, with finitely many contracted color indices.
The two endpoints are in temporal gauge. A single
annihilator $c_x$ on the left of the later density or
creator $c_x^\dagger$ on the right of the earlier density
can be placed next to $K$. Denote that operator by
$c_x^{(\dagger)}$. For each spin choice the intervening
factor between $G$ and $G^\dagger$ is

$$
 Y=\sum_{x\ {\rm spatial\ sites}} f(x)
        (K^{-1/2}M_x K^{1/2}) c_x^{(\dagger)}
        (K^{1/2}M'_x K^{-1/2}).                                      \tag{5}
$$

We require the full contraction to be invariant under
simultaneous time-independent site rotations. Indeed
multiplication on the left and right by $K^{1/2}$
recovers $M_x K M'_x$ with the canonical row, since
that row commutes with the gauge kernel. The equality
first holds on finite harmonics. Start with the full
space on this gap and perform the color sum before
restricting the outside ends to invariants. The charged
colors inside the gap have no separate neutral projection.
If other rows occur at an endpoint, place the indicated
row outermost in its like-type list with the full sorting
sign. The remaining jointly ordered map on each slice
then has exactly the other insertions. This uses only
like-type interchanges, including when the row labels
coincide.

We claim

$$
       \|G Y G^\dagger\|_N
                       \le C\|f\|_2\|G\|_{2N}^2 .                     \tag{6}
$$

Use [static iteration (4)–(5) and §3](../joint65_20261211/wilson_static_iteration_dec12.md)
**13695565944a7c3bd656ff0c3a56404f2e8fcb4a**
with no cut bonds and
[the adjacent Bessel comparison, §1](../joint65_20261211/wilson_casimir_interpolation_dec12.md)
**aaf1fc5d886d43630c7ebf7727ea3ea12b1a8f03**.
For each $x$ only the bounded set of links in the two
multipliers matters. On those links use doubled spin
labels. In a block of output maximum label $u$, input
and intermediate labels differ by bounded amounts.
The norms on this shell of the product in (5) without
$f(x)$ are at most $C(1+u/\beta)^C$. Indeed each
fundamental entry changes a label by at most one,
the adjacent kinetic ratios and their reciprocals are
bounded by $1+2(u+C)/\beta$ on the band with enlarged
$C$, and row and column block counts are bounded.
Schur gives the same bound for the entire output
through $u$. An empty link set needs no estimate.

Retain the output through $\lceil A\beta\rceil$ on
these links separately for each summand, with $A$
fixed large. The resulting odd operators have uniformly
bounded norm and bounded spatial support. Before any
outside projection, the anticommutator of one with
the adjoint of another vanishes for disjoint supports
by the canonical anticommutation relations and
commutation of different link factors. Squaring the
sum by its anticommutator therefore costs at most
$C_A\|f\|_2^2$, by the bounded number of neighbors.
The local cutoffs commute with the site actions.

For each higher output shell, its projection on the
neutral left factor $G$ costs at most $Ce^{-cu}\|G\|_{2N}$
by the cited (4), taking a union on the fixed link list.
Use Hölder term by term, with the right $G^\dagger$
unchanged. The total relative cost is at most

$$
 C N^{3/2}\|f\|_2
     \sum_{\substack{u>A\beta\\\rm maximum\ doubled\ labels}}
             (1+u/\beta)^C e^{-cu}
       \le C'\|f\|_2 ,
$$

choosing $A$ large since $\beta=4\log N$. This proves
(6) and convergence with the two formal inverses removed.
The same proof works for an even scalar on the gap at
a **fixed** site, omitting the canonical row and taking
the ordinary low block norm. No sum of even marks is
estimated by an odd anticommutator.

## 4. Time orientation and spatial sums

Use [the temporal spin and hopping algebra (2)–(6)](../continuum_20261124/all_slab_majorana_transfer.md)
**e43f6139774cd87ca54f764fa8f9705667c8726c**
and [the joint source map (8)](signed_pressure_dec12_inputs/source_transfer_theorem.md)
**75324f1cb1179284b54652d2eb2dc8f16e2087a5**.
The change $\lambda=\sqrt{2\kappa}\chi$ of current (3)
cancels the hopping-field factors per row. In increasing
time order to the right, an upper component is a linear
combination of creators on the right of its density.
A lower component is an annihilator on the left.
The two differentiated temporal hopping slots are
one upper on the earlier slice and one lower on the
later slice, by (6) there. Differentiating changes only
the color matrix. Both link choices in the defect
have this property.

In class one two equations hit the cubic. Since $C^{-1}$
is off-diagonal in these halves, under the stated
condition at most one of the two temporal hopping slots
can be hit. The factor $\gamma_0\lambda$ must be hit.
The remaining hopping slot is therefore exactly adjacent
to the gap as in (5). All coefficients from the two
equations, the differentiated link and the output are
products of bounded fixed-degree spatial polynomials
in temporal gauge, contracted invariantly with the
remaining component. Use (6) on this one gap, leaving
$2N-2$ factors of index $2N$ for the rest. The other
unpaired field is a standard summed odd row. For a
spatial differentiated link the entire remaining
defect is one odd block of bounded spatial diameter.
Both sums then use the joint estimate of §3. With
opposite test halves on a temporal hop the surviving
field could instead be the initial $\gamma_0\lambda$
on the side away from the gap. Equation (5) was not
proved for that placement.

In class two the three cubic slots are all hit.
The remaining local scalar at the defect is kept
at fixed position before summing absolutely. A
temporal hop uses the fixed scalar version of (6).
Both unpaired fields use the joint estimate of §3.
In particular, the two summed odd blocks need not
occupy distinct time slices in either class.

For the spacetime sums extend the test periodically
on a fixed box larger than its compact support and
multiply by individual smooth cutoffs inside that
box, equal to one on the support projections. Its
Fourier coefficients are absolutely summable by
repeated integration by parts in the largest frequency.
We obtain product tests with uniformly bounded factors
and summable scalar weights. After site identifications
each free anchor still has its own factors, including
the prescribed shifts for the defect anchor. Put the
seam outside the box and its collar.

In class one there are $l-1$ paired test–test anchors
and $h$ spectators besides the two odd sums. In class
two there are $l-2$ paired test–test anchors, $h$
spectators and the defect besides the two odd sums.
Each absolute sum costs $C_\Phi a^{-4}$. For each odd
anchor, summing over at most $C_\Phi a^{-1}$ times
with spatial norm at most $C_\Phi a^{-3/2}$ costs
$C_\Phi a^{-5/2}$. Hence (4) gives in either case

$$
       C_\Phi g\, a^{4(l+h)+1} a^{-4(l+h-1)} a^{-5}
                   = C_\Phi g .
$$

This proves (1) with the actual thermal normalization.
All determinant terms and spin components have bounded
counts at fixed $l,h$.

## 5. Local terms

Return to $B$ for the defect. In class zero the two
remaining fields are both in the fixed local cluster
at the defect. The linear terms leave no fields.
Use the original local formulas, which have bounded
coefficients after extracting $g^2$ from the cubic.
For the linear terms use also the force, equation
and central current divergence expression in current
(10),(19) with its full color contractions and axis
sums. This puts every
linear field at the center or one of the eight neighbors.

At fixed anchors, including the arbitrary $l$ paired
test–test positions and $h$ spectator positions, the
integrated coefficient after these extractions is
bounded by $C_\epsilon\beta^\epsilon$. Indeed use the
uncollapsed trace of the temporal-link rule in §3.
Only the fixed-width local cluster at the defect can
require static colors. Its bounded list on each gap
has even total doubled spin by the center action on
one side of the invariant word. Keep every such
projector. Each joint slice has bounded relative norm
because all entries are unscaled and there are only
boundedly many fields. Each charged gap costs at most
$C_\delta\beta^\delta$ by static iteration (2).
Choose $\delta$ with total exponent at most $\epsilon$.
Every other multiplier acts in its own slice and
requires no additional charged gap, regardless of time.

There are $l+h+1$ independent positions. The Taylor
remainder in (2) costs $C_\Phi a^4$ with all other
arguments fixed. Thus the complete error here is at most

$$
   C_{\Phi,\epsilon}\beta^\epsilon
      (g+g^{-1})a^{4(l+h)+1}a^{-4(l+h+1)} a^4
              \le C'_{\Phi,\epsilon} a\beta^\epsilon/g=o(g).
$$

For the [single clover equation (1)–(5)](wilson_clover_equation_dec13.md)
**61a5244b3ed8b7378bc85d9a8ddd8f3a819aa791**
the sharper calculation through order two applies.
Here (2) is an estimate in terms of the original
integrated coefficients. No new contact prescription
has been applied to the Ward identity. Common
renormalized mixing, its source variations and the
unrestricted E07 limit remain open.

[Exact checks](check_wilson_one_surplus_dec13.py)
cover the ordered pair signs, both temporal orientations,
the kinetic factorization, odd anticommutators and
physical powers.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
