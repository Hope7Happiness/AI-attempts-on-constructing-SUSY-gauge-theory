# Both outcomes of every aligned temporal exchange at prescribed terminal fields

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C14 and C18. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **d4db7eb9c758fc6c814b2522f24332a9de3128c5**.
[Conditional integral and chart](overlap_saturation_dec12.md),
input **8e4687ae6dbbbb92b2d4be48399fc76abe91408e**.

## 1. Simultaneous common mass

Use the original massless thermal half overlap, $N=32b$, $b=3^j$,
$V=N^4$, $\beta/\log N$ in a compact positive interval,
$r=12\cdot32^4$, and $\varepsilon_\beta=(1+\log\beta)^2/\beta$.
Fix **two arbitrary, possibly different** terminal fundamental
fields $W,W'$. Use product conditional Haar $d\Lambda$ on these
two exact fibers as in [§1 of the conditional calculation](overlap_saturation_dec12.md).
Keep both plaquette weights, including the positive collar,
in the densities relative to $d\Lambda$.

Take any integer $|k|\le r/8$. Write $s_k$ for the product of
the two complete top densities restricted to input index $4k$
on **each** field. Write $s_{B,k}$ for the corresponding product
using just the physical chiral saturations of that sign, with
the vacuum at $k=0$. For each $c\in\{0,\ldots,31\}$ start at
time $bc$ and apply the [time reflection and exchange](../overlap_adjoint_20261205/two_copy_source_sewing.md).
Reflect the second input about that plane and exchange positive
links based in the second half, always with the original
antiperiodic fermion prescription on each output. Let $z_c$ be
the product of the two **ordinary vacuum** densities on its
outputs, extended by zero off gauge support.

With $P=s_k/\int s_k\,d\Lambda$, $P_B=s_{B,k}/\int s_{B,k}\,d\Lambda$
and $R_c=z_c/\int z_c\,d\Lambda$, we obtain uniformly

$$
 \boxed{\int\min\{P,P_B,\min_{0\le c<32}R_c\}\,d\Lambda
                  \ge \exp(-C_r V\varepsilon_\beta).}                 \tag{1}
$$

In raw units $\int\min\{s_k,s_{B,k},\min_c z_c\}\,d\Lambda$
lies between $[p_0(1) Z_{\rm g}]^2\exp(\pm C_r V\varepsilon_\beta)$
with the free vacuum $p_0(1)$ and unrestricted pure integral
$Z_{\rm g}$. For $k\ne0$ **both input vacua vanish** on the
positive locus of the minimum. Nevertheless both output vacua
are positive for every aligned cut there.

For every $k\ne0$ there is also an event of $P$-probability
and $P_B$-probability at least $\exp(-C_r V\varepsilon_\beta)$
on which all outputs are admitted and the two indices for
**each** cut are $4k,-4k$ in some order. In particular on this
event every $z_c$ vanishes. This strengthens the [aligned
obstruction](../overlap_adjoint_20261205/aligned_sewing_obstruction.md)
and pairs it with a lower bound for success on the same fibers.
Neither result gives a cutoff-independent probability.

### Exact output reference measures

Every straight terminal line lies in one of the two assigned
halves, with boundary spatial links assigned at their own
time. Reflection permutes the lines and reverses and inverts
temporal ones. The outputs therefore lie over the corresponding
exchanged and reflected **terminal** fields. Conditional Haar
is carried exactly to the product conditional Haar on those
output fibers. In detail each chain constrained to ordered
product $w$ has independent Haar in all but any one coordinate.
Switching the solved coordinate with a free one, with the
others fixed, is inversion and left and right translation.
Reversal with inversion sends product $w$ to $w^{-1}$ and
preserves that disintegration by switching solved endpoints.
The other fine links are simply permuted and possibly inverted.
This proves the statement at every $W,W'$. Consequently each
denominator in (1) is within $C_r V\varepsilon_\beta$ in log of
$[p_0(1) Z_{\rm g}]^2$ by [the fiber comparison (1)](overlap_saturation_dec12.md).
In particular the raw upper estimate follows. No density of
the matched diagonal relative to unrestricted product Haar
is required, as cautioned in the [diagonal obstruction](../overlap_adjoint_20261205/equal_terminal_sewing_obstruction.md).

## 2. A pair of seeds that works for all 32 cuts

Start **before** installing reading or terminal tubes. Use the
same [smooth localized $|k|$-charge field](../overlap_adjoint_20261205/full_chiral_saturation.md)
for both inputs, choosing the orientation giving index $4k$,
or the trivial field at $k=0$. Put all clutching balls in one
open terminal cell with positive distance from all terminal
time planes. The field is flat with identity links in exterior
frames near all these planes. Each unmodified output is the
double of one half by time reflection. For every cut one double
is flat and the other has the occupied half and its reflected
copy. These connections are smooth at the cuts. They have no
thermal zero mode by [the double argument](../overlap_adjoint_20261205/charged_double_vacuum_patches.md).
Indeed in temporally parallel frames the values $f,g$ on
opposite halves at reflected times solve $f'=-Hf,\ g'=Hg$
with the same self-adjoint spatial Dirac evolution generator
$H$. Thus $\langle g,f\rangle$ is constant and antiperiodicity
gives $-\|f(0)\|^2=\|f(1/2)\|^2$ in coordinates based at the
cut. Zero extension across a vanishing boundary trace, elliptic
regularity and unique continuation give zero on each half.
The [smooth lattice comparison](../overlap_adjoint_20261205/smooth_thermal_singular_values.md)
therefore gives a least singular value at least $c/N$ for all
these unmodified outputs. Constants can be common to this
finite family.

The issue is to retain this gap for **independent** prescriptions
$W,W'$. After modifying the two inputs the output connection
can jump across a cut, and the $C/N$ link displacement alone
can exceed the gap. We give a separate estimate.


### 2.1. Stability on thin sets of changed links

Let $D_*,H_*$ be the unmodified output half overlap and
Hermitian Wilson kernel. Use the unitary shifts with the
thermal seam. Suppose the modifications are bounded by $M/N$
in fundamental chord on each link, and vanish except on bonds
whose endpoints form a set $S$ of fraction $f_S=|S|/V$.
The following constants may depend on the unmodified outputs.
For every $M$ fixed there is a positive upper threshold on
$f_S$, independent of $N$, ensuring

$$
       \|(D'-D_*)D_*^{-1}\|\le1/2,\qquad
                     \|D'v\|\ge\tfrac12\|D_*v\| .                    \tag{2}
$$

Here $D'$ is the actual output after modifying the inputs.
Take $N$ sufficiently large at that $M$. The norm of the change
of $H_*$ is at most $CM/N$ by the Wilson stencil. Use the fixed
contour for its sign with both resolvents uniformly bounded,
possible by the seed Wilson gap. For $R=(\zeta-H_*)^{-1}$ on
this contour and $v=D_*^{-1}w$,

$$
 \|Rv\|_2\le C N\|w\|_2,\qquad
              \|\nabla_* Rv\|_2\le C\|w\|_2 ,                         \tag{3}
$$

where $\nabla_*$ stacks the four unscaled covariant forward
differences. The second bound first holds for $v$ itself by
[the Wilson form estimate (3)](../overlap_adjoint_20261205/plaquette_low_mode_count.md),
$\|\nabla_*v\|_2^2\le28\|D_*v\|_2^2+C N^{-2}\|v\|_2^2$.
Each shift commutator with $H_*$ has norm at most $C/N^2$:
commuting a forward shift through any forward or inverse
neighbor in the stencil leaves the adjoint plaquette difference
of the smooth seed, and the flat thermal signs cancel. Commuting
through $R$ sandwiches this commutator between two $R$ factors.
This proves (3).

Let $h(x)$ be the Euclidean length of $(Rv)(x)$, a periodic
scalar. Each ordinary forward difference of $h$ is bounded
pointwise in absolute value by the norm of the covariant
difference, by unitarity. Split the scalar Fourier expansion
at integer frequencies $|j|_\infty\le K$ on the centered
periodic grid, with $1\le K<N/4$. Cauchy–Schwarz on the
$(2K+1)^4$ modes bounds the low part pointwise by
$(2K+1)^2\|h\|_2/\sqrt V$. The ordinary difference multiplier
above $K$ has length at least $4K/N$ by the sine chord
inequality. Thus

$$
 \|\mathbf1_S Rv\|_2
 \le (2K+1)^2\sqrt{f_S}\|h\|_2+
                     \frac N{4K}\|\nabla h\|_2
 \le C N(K^2\sqrt{f_S}+1/K)\|w\|_2 .                                 \tag{4}
$$

The Wilson difference uses only columns in $S$. In the sign
contour difference, put the changed resolvent to its left,
the original $R$ to its right. The half normalization and (4)
give

$$
        \|(D'-D_*)D_*^{-1}\|
                      \le C M(K^2\sqrt{f_S}+1/K).
$$

First take $K$ large at fixed $M$, then the threshold small.
This proves (2). In particular the positive count through
height $t$ for $D'$ is at most $C Vt^4$ by min–max, using
the unmodified smooth count and its gap.

### 2.2. Installing the readings

Apply [the prescribed-product construction](../overlap_adjoint_20261205/prescribed_terminal_fibers.md)
in the two inputs separately. Choose the finite auxiliary grid
and the longitudinal support scale $\tau$ as there, using the
[full saturation proof](../overlap_adjoint_20261205/full_chiral_saturation.md)
for both chiralities and all $|k|\le r/8$. These choices fix
the ideal detection margin and bound the proportion of
affected lower reading paths. For the vacuum only the prescribed
terminal products are needed. The finitely many tube insertions
are bounded in sup norm by $C/\tau$ independently of their
transverse radius $\delta$ and of all target products. Use
common underlying bundle frames for the two inputs and the
respective unmodified history. Frame choices at terminal
vertices can be made identical before prescribing the edge
products, since the reserved auxiliary edge absorbs the target
in precisely those frames. The difference of real edge
transports is at most $M/N$ by integration along the edge,
with fixed $M$ depending on the chosen grid and $\tau$.
The support lies on links meeting the tubes. The same
displacement bound holds after exchange and inversion.
For either output the endpoint fraction is at most

$$
          C_{\rm grid}(\tau+N^{-1})(\delta+N^{-1})^3 .
$$

Indeed each tube is along a straight coordinate subsegment of
length at most $C\tau$, and extending by a fixed number of
lattice spacings in every coordinate covers all incident sites,
including reflected ones at the cuts. The count includes both
input families. Choose $\delta$ sufficiently small first for
the input projection and detection bounds (the perturbation
in continuum $L^4$ costs $C_{\rm grid}(\delta/\tau)^{3/4}$),
and also for (2). Then increase $N$. All input seeds retain
exactly the required detected kernels, complementary gaps and
curvature bounds. Every output seed obeys (2) and the count
required by [the ray bound (4)](overlap_saturation_dec12.md).
Although mixed output faces need only have chord $C/N$, the
Wilson contour is still uniformly separated.

For the input change of variables use the cut-open smooth
frames of [§3](overlap_saturation_dec12.md), the same bundle
frames for both, with terminal frames restored identically.
These changes of site frames induce genuine site changes on
each output: at the fixed time slices the frames in the two
inputs agree and reflection fixes the slices pointwise.
Thus the seed estimates are unchanged.


## 3. A single real parameter for all exchanges

Use two independent reference integrals from [(6)–(8) of the
fiber proof](overlap_saturation_dec12.md), reserving boxes at
**all 32** terminal time planes and their two adjacent layers
on each side. This multiplies the surface count by a fixed
constant. All moving site frames there are identity. Use the
same complex parameter $z$ on the two free arrays of (7)
there, reconstructing each last link from its own prescribed
product. The site frames of the two inputs sew to site frames
on every output. In these frames every complex link and
inverse in every output remains within $C\beta^{-1/4}$ of
the corresponding output seed on $|z|\le4$. This is just
the permutation and inversion of the input arrays, including
their solved links. Real admission and index follow by the
small link bound throughout $[0,1]$.

On $I=[1-\beta^{-6},1]$ both inputs have $\beta E\le C_r V$.
Faces outside the two cutting interfaces for any one exchange
are merely rearranged, with conjugations or inversions that
leave both Wilson and collar weights unchanged. There are at
most $C N^3$ mixed faces at the interfaces. Every involved
input and output link in the sewn frames is within $C N^{-3}$
of its own seed value there by the reserved-link and prefix
bounds. The input seed faces have chord at most $C/N^2$ and
the output ones at most $C/N$. Thus the output shell also
holds, and each product of output gauge weights is bounded
below by the input product times $\exp(-C_r(1+\beta)N^3)$.
This elementary bound uses positivity near the identity.
The error is absorbed even by $C_r V/\beta$.

Take the two chiral densities and the $64$ ordinary output
Pfaffians without gauge factors at the corresponding real
fields, writing $B_i(z)$ for this list. Every one satisfies
[(4) of the fiber proof](overlap_saturation_dec12.md).
For each reference input pair and a single real $z\in I$,

$$
 \min_{\{i,j\}\ \mathrm{input\ or\ output\ pairs}}
             B_i(z) B_j(z)
 \ \ge\ p_0(1)^2
     \exp\left(-\sum_{l\ \mathrm{list}}\log^+\frac{p_0(1)}{B_l(z)}\right).
$$

Jensen on the **common** interval bounds the mean below by
$p_0(1)^2\exp(-C_r V\varepsilon_\beta)$. The top product on
the input dominates the chiral product times $2^{-r}$.
For each $z$ use the two input Haar Jacobians and (8) there.
The preceding comparison of gauge factors applies to the
minimum with those same Jacobians. Integrate over both
reference arrays, whose product mass is at least
$Z_{\rm g}^2\exp(-C_r V\varepsilon_\beta)$. This proves the
raw lower bound and hence (1).

For example, under $P$ there is probability at least
$\exp(-C'_r V\varepsilon_\beta)$ that **every** ratio
$R_c/P$ lies in
$[\exp(-C'_r V\varepsilon_\beta),\exp(C'_r V\varepsilon_\beta)]$
and $P_B/P$ lies there too. Indeed write $m$ for the lower
bound in (1). Where some ratio is less than $m/4$, the minimum
integrates to at most $m/4$. Where some ratio exceeds $132/m$,
the $P$ probability is at most $33m/132$ by normalization.
The common mass on the remainder is at least $m/2$.


## 4. The other outcome and finite terminal tolerance

For $k\ne0$ place the second unmodified input at the half-period
translate of the first. For each aligned cut the two packets
now lie in opposite halves, before reflection, and in the same
half after reflection. Exchanging the complementary halves
leaves or interchanges the packets. Each output is a single
packet, of index $4k$ or $-4k$ by [reflection](../overlap_adjoint_20261205/sources20_temporal_forms.md).
Moving the spin seam under translation is a conjugation.
Install the two input readings and products independently.
This changes each output link by at most $C/N$ in the original
exterior frames. The order-one Wilson gap suffices to keep
both output indices fixed. Use the two input charts with the
same reservations as in §3. To align the chart seed frames
with the packet frames **at the cuts**, restore the exterior
frames at every reserved time plane before (7) of the fiber
proof. The terminal frames there were already chosen in the
exterior. This only adds exceptional bonds incident to reserved
boxes, where the chart makes no small-displacement requirement
on the seed itself. The sewn site changes are therefore valid
also for the translated seed. Every pair in these images gives
admitted outputs with the stated indices by smallness in the
sewn frames. Integrating as in §3 with only the two input
densities in the list proves the two claimed probabilities.

For unrestricted independent histories let $H$ be the
[terminal matching weight](../overlap_adjoint_20261205/matched_terminal_history_pairs.md)
at any fixed angular tolerance $0<\eta\le\pi$. On the given
input sector it equals the root-conjugation-averaged
intersection kernel of $W,W'$. Against independent terminal
Haar probabilities its integral is at least
$v^d$, $v=(\eta-\sin\eta)/(2\pi)$, $d=3\cdot32^4+1$, by (1)
of that calculation. Apply the raw lower bound on each pair
of fibers to the actual Borel integrand, then integrate.
Writing $Z_T$ for the unrestricted complete top and $dU\,dU'$
for product fine Haar, this gives

$$
 \frac1{Z_T^2}\int H\min\{s_k,s_{B,k},\min_c z_c\}\,dU\,dU'
                  \ge v^d\exp(-C_r V\varepsilon_\beta).
$$

For the all-cut failure event of §4 the same lower bound holds
for the $H$-weighted top probability on the specified nonzero
sector, by the raw input estimates and the identical Haar
calculation. No measurable choice of an auxiliary seed as the
terminal data vary is needed for either implication. The two
bounds still decay with volume, leaving the unscaled margin
of the matched-pair criterion open.

[Finite checks](check_overlap_sewn_fibers_dec12.py) cover
ordered noncommuting chains, both half assignments, the
simultaneous cut conditions and the threshold estimates.
