# Uniform Wilson static comparison at bounded spin per site

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and finite diagnostics.
14 December 2026, Los Angeles.
Input main **dce5cbed193068201e59df987be8b00d3a56507c**.

## 1. A bound for arbitrarily many temporal leaves

The [current product proposal of Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7693588094)
leaves open the growth of the collision constant. We first
control every static sector in the full ordered product,
without a fixed bound on the total number of charges.

Keep [static iteration §§1–5](../joint65_20261211/wilson_static_iteration_dec12.md)
**13695565944a7c3bd656ff0c3a56404f2e8fcb4a**.
Use the periodic spatial Wilson–Majorana theory of side
$N\ge8$, thermal period $M\ge3$, periodic gauge and spatial
spin, antiperiodic spin time, negative Majorana exponent,
original charge divisor, $\beta=4/g^2\ge4$ and real
$m\in J\Subset(-1,\infty)$. Write $K$ for the temporal
convolution, $B$ for the spatial weight times the full
Fock density and $T_R=K^{1/2}BK^{1/2}$ on the space of
Gauss invariants including the static tensor factors $R$.
They carry their site actions, and the unprojected $K,B$
act trivially on these extra indices. Write $\|T_R\|_M$
for the Schatten norm, the $M$th root of the static
partition in transfer units. Subscript $1$ on $T_1$
denotes the neutral sector.

Let $R$ contain $p$ pairs, each a fundamental and its
dual at the ends of a spatial bond, either orientation.
Allow repetitions, with **at most** $D$ ends at any one
site. Then with $C$ depending only on $D,J$ and for all
integers $j\ge0$ with $2j+1\le M$,

$$
 \boxed{\displaystyle
 \left|\log\frac{\|T_R\|_M}{\|T_1\|_M}\right|
       \le p\,\frac{2\log\beta+C^{j+1}}{2j+1}.}                       \tag{1}
$$

In particular at $M=N$, $4\le\beta\le B_0\log N$,
for any $\epsilon>0$ the ratio and its reciprocal are
at most $(C_{D,J,B_0,\epsilon}\beta^\epsilon)^p$.
Choose a fixed $j$ with $2/(2j+1)\le\epsilon$ and absorb
the bounded $\beta$ range at $N<2j+1$ using $j=0$.

## 2. Uniformity in all other pairs

Remove one pair at a time. Write $S$ for the spectator
pairs on that step. The sectors on both sides are nonzero.
For example use the Fock vacuum with the tensor of the
corresponding bond matrices in the two endpoint indices,
taking duals according to orientation. Each such matrix
transforms by the site action and its pointwise squared
norm is two. The full equivariant wavefunction is an
invariant vector for the combined action. The $p$-fold
product need not be used as an operator comparison.

We verify the estimates of static iteration for a single
changed pair uniformly in $S$. The bounded **total**
static spin hypothesis there requires this verification.
The comparison allowing arbitrary local integer charges
in [screening (24)–(30)](../wilson_physical_flux_current/screening.md)
**b94a1c81f6fa372c762f1f9b66c21eb205e77c36**
motivates the local bound. Individual vertices can now
carry half-integral spin.

First allow the temporary deletion of fermion hops on
any spatial bond set $I$ as in static iteration (3).
Use tildes on the modified multiplication and transfer.
The comparison
$e^{-C_J|I|} B\le\widetilde B\le e^{C_J|I|} B$
is unchanged under tensoring and Gauss restriction.
In either static sector, write $G=\widetilde B^{1/2}K^{1/2}$
and let $Q_{e,u}$ project on doubled spin at least $u$
on a fixed link $e$. Uniformly in $I,S$,

$$
       \|GQ_{e,u}\|_{2M}\le C e^{-cu}\|G\|_{2M},
                      \qquad u\ge A\beta .                           \tag{2}
$$

Here is the dependence in screening (25)–(29).
Upon detaching the internal bonds of a region of tiles,
put **all** common static factors in the exterior
multiplicity space in that sector. Decompose into the
exterior spins $q_v$ at internal vertices $v$, before
choosing the internal doubled bond labels $l_e$. The
same positive exterior trace is present for every
assignment in that block. The multiplicity of a
specified assignment is at most the product of
$(l_e+1)^2$ over internal bonds. Indeed at each vertex
one counts the multiplicity of the single given irrep
in the product of the internal legs. Multiplicities
of the exterior representation were already included
in its trace. An interior vertex has
$q_v\le2+D/2$ by the two Fock triplets. At the boundary,
$2q_v$ is at most the sum of incident internal labels
in any contributing assignment.

For each tile use the least even integer $H$ at least
$2+\max_v q_v$ on that tile. Internal bonds between
tiles keep only their parity, and bonds within a tile
get $H$ plus their original parity. This preserves
the parity at every vertex also for half-integral
$q_v$. Each vertex has at least three comparable
intra-tile spins between $H/2$ and $(H+1)/2$.
Two of them dominate $q_v$ and any other incident
spin. The polygon and parity tests therefore give
a singlet. The replacement cost for the sum of
one-link log energy ratios is bounded by
$C_D\beta$ times the number of internal bonds plus
$C_D$ times the original sum on internal boundary
bonds, exactly as in screening (26). The tile
sizes are at most $27$, with $H$ bounded by a
constant depending on $D$ plus six times a maximal
nearby boundary label. A boundary bond can enter
only its endpoint tiles. The energy comparison
under a bounded dilation of a label and the
multiplicity estimate in that calculation apply
with these fixed constants. The magnetic and
remaining hopping deletion costs are at most
$C_J\beta$ per bond, including pre-existing cuts.

Thus the search through increasing tile neighborhoods
and the label sums in screening (26)–(29) use only
$D,J$. In particular the test for a small boundary
uses the new fixed $C_D$, still giving geometric
growth until that test succeeds, against the cubic
growth of the number of internal bonds. Orthogonal
exterior blocks are summed with their own traces.
For (2) apply (29) with one bond and take the square
root, using the linear lower bound for the log
energy above $A\beta$. No count of exterior blocks
or of all charged sites is introduced.

By [static frames (2)–(5)](../joint65_20261211/wilson_static_frames_dec12.md)
**50a8bd4ef4273842443377c63415e876332d9eaf** the spatial
diagonal probability of $(GG^\dagger)^M$ in its own
partition units has one-link derivative bounded in
integrated absolute value by $C\beta$. To see uniformity,
(2) gives the second label moment $C\beta^2$ by Hölder
and summing shells. In the double commutator the two
relative derivatives of $\widetilde B$ cost at most
$C_J\beta$ and $C_J\beta^2$. These are single-bond
bounds tensored with identity. The colored intermediate
is the full transfer before Gauss projection. Cauchy–Schwarz
against the same trace gives the asserted derivative bound.

## 3. The single comparison and its iteration

Transport the changed pair along its one bond.
The spin channels are zero and one. Use the scalar
and the three based plaquettes of static frames §3
on these two channels. Tensor all maps with identity
on $S$. There is a fixed finite list of polynomial
maps $f_i$ between the two sectors, or their adjoints
in the reverse direction. For $\widetilde T'=GG^\dagger$
on the input, the derivative bound and the private-link
clipped divergence in static frames (5) give

$$
 \sum_{i\ {\rm maps}}
    \frac{\operatorname{Tr}(f_i^\dagger f_i(\widetilde T')^M)}
         {\operatorname{Tr}(\widetilde T')^M}
                  \ge c\beta^{-2}.                                  \tag{3}
$$

Indeed at this **one** base the three columns have
least singular value at least $c/\beta$ with probability
at least $1/2$. The sum of squares dominates
$c\beta^{-2}$ times identity there. In the reverse
direction trace only over the added pair. Even when
other pairs use the same bonds they require no frame
event on this step.

Choose $I$ for the $j$ enlargements of that frame as in
static iteration §4. Then $|I|\le C(1+j)^3$.
The kinetic polynomial identities of [Casimir interpolation §§2–3](../joint65_20261211/wilson_casimir_interpolation_dec12.md)
**aaf1fc5d886d43630c7ebf7727ea3ea12b1a8f03**
are on the unprojected spatial links. Tensoring their
coefficients with identity on $S$ preserves the operator
norms. The physical projections at the two ends still
commute with all spin labels. Hence in static iteration
(5)–(7) a word of length at most $b$ uses at most $b$
link tails from (2), at most $3^b$ blocks per row
and column and costs at most $[C(1+b)]^{Cb}$.
The conjugation by the cut density uses just the spatial
plaquette derivative, increasing length to at most $12b$.
The initial length and coefficient sum are bounded
independently of $S$. Summing the log costs at lengths
up to $12^j$ times the initial bound gives the same

$$
 \| f_i (\widetilde T')^j G_{\rm in}\|_{2M/(2j+1)}
        \le \exp(C^{j+1})\|G_{\rm out}\|_{2M}^{2j+1}
$$

as static iteration (8). Hölder with the remaining
$M-2j-1$ powers bounds (3) from above by

$$
 C\exp(2C^{j+1})
 \left(\frac{\|\widetilde T_{\rm out}\|_M}
            {\|\widetilde T_{\rm in}\|_M}\right)^{2j+1}.
$$

Restore the deleted hops. Their extra log cost times
$2j+1$ is at most $2 C_J(2j+1)|I|$, absorbed by enlarging
$C$ in (1). Use both directions and telescope the $p$
comparisons. Every intermediate sector still meets the
same site bound.

## 4. The spin bound in the actual current product

Take $M=N$ and the [original current or probe (4)–(5)](../stage30_20261124/wilson/ward/current_and_ward.md)
**05529a8a27a14f7d99d927dc5f1daac5a51e85f5**
divided by $g$. Each component contains exactly one
gluino at its center and a spatial or temporal clover
leaf in each summand. Use point centers and bounded
fixed readouts. If more than twelve factors have
identical spacetime center, the complete Berezin word
is zero by alternation in its twelve variables at that
site. This is before contractions, including on singular
gauge configurations.

Otherwise, in the [temporal-link rule through (38)](../wilson_physical_flux_current/ward_compression.md)
**ff8145f7bf99f077c344e5e0376721b78376ed99**,
each temporal leaf supplies one pair across its
transition. At a specified end site the center is
that site or one of six spatial neighbors and is at
one of the two end times. Hence $D=2\cdot7\cdot12=168$
suffices for every transition, even with repeated bonds.
The total number of pairs added over all transitions
is at most the number of currents.

In particular expand any $a$ designated current factors
by this rule, using whole joint polynomials at all
their occupied slices. With
$G_R=B^{1/2}K^{1/2}$ in the corresponding static sector,
each slice has form $G_{\rm left}^\dagger H G_{\rm right}$.
The full slice matrix relative to $B$ is $H$.
The [joint canonical estimate (8)](../team_20261124/c14/canonical_source_metric_20261125/proof.md)
**91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9**
costs at most $(2/(1+m))^{r/2}$ for $r$ unit rows.
At arbitrary $r$ its expansion chooses just creation
or annihilation for each row, followed by the unique
stable sorting with its sign. The spatial entries,
static indices at both ends and fixed spin and color
contractions add at most a fixed factor per current
after summing over all choices. Indeed each leaf and
each row introduces a bounded number of indices of
bounded dimension. One can bound the norm by summing
over their entries. Keep the actual invariant maps when
restricting to static spaces.

Normalize each half factor by $\|T_1\|_N^{1/2}$. Each
pair of halves across a transition then has product of
Schatten $2N$ norms equal to $\|T_R\|_N/\|T_1\|_N$.
At $4\le\beta\le B_0\log N$ their product over transitions
with all the marked relative matrices costs at most

$$
                  \boxed{(C_\epsilon\beta^{1/2+\epsilon})^a .}       \tag{4}
$$

Here $\sqrt\beta/2=1/g$ per current has been included.
The estimate applies to the whole circle, or to unions
of intervals containing all the designated three-slice
supports and no other insertion there, with neutral
cuts on their boundaries. The remaining unmarked neutral
halves have unit normalized norm. All temporal links use
their original Haar projections, also across the seam.
The bound keeps their signs and the joint coherent map
at each coincidence. It concerns these factors in
Schatten Hölder, with their actual reciprocal exponents.

[Exact checks](check_wilson_static_multiplicity_dec14.py)
cover the replacement, exterior multiplicity, frame
cost, temporal incidence and sorting. The comparison
allows a growing number of pairs with local spin control.
It gives no uniform bound for unbounded spin at one site.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
