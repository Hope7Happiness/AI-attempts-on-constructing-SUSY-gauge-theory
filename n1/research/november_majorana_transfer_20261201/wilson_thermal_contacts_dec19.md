# The Wilson parity bound at coincident currents on every thermal period

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08, D01 and E07. Human operator Li Botao. Proof and exact checks
by OpenAI Codex GPT-6 /root, 19 December 2026, UTC.
Input main **95a4f40d9412a1689e048af400cb8db41c2a6995**.
All local source links below are at that revision.

## 1. Uniform bound in the order

Use [parity series §§1–4](wilson_parity_series_dec14.md)
**4a58eaede9ee3e4a698146e3a3b8de7578235ed4**, now for **all**
integers $N\ge36$, $4\le\beta=4/g^2\le B_0\log N$,
$m\in J\Subset(-1,\infty)$ real. Keep the signed integral on
the $N^4$ torus, periodic gauge and spatial spin, antiperiodic
time spin, negative Majorana exponent, original charge divisor
and all twelve rows per spacetime site. The unitary shifts,
including wraps, have Wilson part the half sum of squared
differences by [WilsonFrame, lines 21–55](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L55).
Use the [original currents and probes (4)–(5)](../stage30_20261124/wilson/ward/current_and_ward.md)
divided by $g$, with bounded spinor readouts and all four leaves.
Write $A$ for the ordered, signed normalized product of $k=2h\ge2$
such components at times $t_i$ with arbitrary unit or smaller
spatial counting $\ell^2$ profiles. Odd products vanish.
Keep $p_-$ the odd probability in the physical thermal trace and
take $0\le a\le1$ with $p_-\le e^{-aN}$. Write $d(t,u)$ for
the shorter cyclic time distance. For every $0<\delta<1$,

$$
 \boxed{\displaystyle
 |A|\le \beta^{-1+\delta}(C_\delta\beta)^h
       \sum_{\mathcal M\ {\rm perfect\ pairings}}
       \prod_{\{i,j\}\in\mathcal M}e^{-a d(t_i,t_j)} .}             \tag{1}
$$

The exponent of $\beta$ in the earlier parity bound was
$(1+\delta)h$. Here the constant depends on $J,B_0,\delta$
and the readout bound, independently of $h,N,a$. The absolute
value is taken after the complete signed integration. In particular
one can take the spatial profile $N^{-3/2}$ at every insertion.
The gain in (1) is once per nonempty word.

Write $K$ for the temporal convolution, $B=vF$ for the spatial
Wilson weight times the canonical Fock density, $G=B^{1/2}K^{1/2}$
and $T=G^\dagger G$. Subscript $R$ indicates Gauss invariants
with the stated static factors. Subscript $1$ is neutral. Use
$\rho=T_1^N/\operatorname{Tr}T_1^N$, and $\rho'$ for the other
centering with $G_1G_1^\dagger$. Each half in the trace is divided
by $\|G_1\|_{2N}$, with subscripts on norms denoting Schatten
exponents, so their product divides by the physical partition.

## 2. Differentiating a shared transition

Use [the two endpoints of each temporal leaf](../wilson_temporal_clover_sources/operator_review.md)
**8b39b2633a2854968a06460b5e56ed7c710c90ba** and
[the temporal Haar rule through (38)](../wilson_physical_flux_current/ward_compression.md)
**ff8145f7bf99f077c344e5e0376721b78376ed99**.
Fix the temporal links first. On a forward transition from $U$ to
$V$ on one spatial bond, transport $V$ back with its two temporal
links when using the frame at $U$, or transport $U$ forward when
using that at $V$. The half trace $q_0$ is common and the kernel
is $k_\beta=e^{\beta(q_0-1)}$. With both links in one frame the
outgoing and incoming loops are $VU^{-1}$ and $U^{-1}V$.
Use $Q=q_0 1+2q^jT_j$ with $T_j=-i\sigma_j/2$ in the given
Pauli basis, and $D=L^j,R^j$ differentiating left and right
multiplication at the site of the row. For the real coordinate
of the corresponding loop,

$$
 L_U^j q_0=q^j(VU^{-1})/2,\qquad
 R_U^j q_0=q^j(U^{-1}V)/2 .
$$

The two $V$ derivatives have the opposite sign in their own
frames by cyclicity of trace. Each leaf including its scale
$q^j/(2g)$ thus equals the logarithmic derivative
$\pm D\log k_\beta/(2\sqrt\beta)$, plus at $U$, minus at $V$.
After integration by parts the $V$ sign is canceled by skew
adjunction. For example the symmetric part of
$L_U^j q^l(VU^{-1})$ is $-q_0\delta_{jl}/2$. For two such
leaves the kernel with both factors is exactly

$$
 \frac{\{L_U^j,L_U^l\}}{8\beta}k_\beta+
                \frac{\delta_{jl}}{16}q_0 k_\beta .                 \tag{2}
$$

Here braces add the two operator orders. The last coefficient
uses $g^2=4/\beta$.

Expand at fixed positions first. More than twelve original
labels at a site and time vanish by the exterior product before
any expansion. Any one bond of one transition therefore carries
at most $4\cdot12=48$ leaves. For its list of $r$ differentiations,
including the signs just given, use the ordered product identity

$$
 \frac{D_1\cdots D_r k_\beta}{k_\beta}
   =\sum_{\pi\ {\rm set\ partitions}}
       \prod_{I\in\pi} \beta D_I q_0 .                              \tag{3}
$$

The operators in $D_I$ retain their relative order. The first
derivative either creates a singleton or joins one of the blocks
of the remaining list, proving (3) even for noncommuting fields.
Solve for the product of singletons. Thus the original product
times $k_\beta$ is the all-derivative kernel and the **negative**
of every other partition term times $k_\beta$, each with the
common signed factor $(2\sqrt\beta)^{-r}$. In a term with
$b<r$ blocks the scalar price is at most

$$
                   C^r\beta^{r/2-(r-b)} .                          \tag{4}
$$

Each differentiated trace contains the same two temporal links
once, and the original spatial matrices with inserted generators.
It uses one fundamental pair across the bond, whatever the
number or frames of the derivatives in that block. Keep all
$b$ pairs and their joint Haar projection. The number of
partitions is bounded by $C^r$ since $r\le48$. This method
retains even the singleton factors of a corrected bond as
ordinary matrix entries. It avoids identifying the adjoint
coordinates at different vertices.

On the all-derivative kernel put the $U$ and $V$ derivatives
on their respective sides, reversing the order for operators
acting on the right of the kernel by skew adjunction. The factors
on each side commute with the kinetic square root in that frame.
In detail the unprojected kernel at fixed temporal links consists
of $K^{1/2}$, the site action, and $K^{1/2}$. Derivatives at the
two ends act outside these factors. The site action with all
remaining temporal entries integrates to the simultaneous Gauss
projector. The temporal seam has the original spin action. No
derivative was commuted through this projection or through an
endpoint coefficient. A whole circle of marked transitions is
allowed.

## 3. Sorting the differential operators at a slice

Use [sheet series §§2–4](wilson_sheet_series_dec14.md)
**4a8fe6fce059745c810a8ae5920e37935aa570dd**.
Partition the labels by the neighbor test of that §3
(cyclic time distance at most two and spatial graph distance
at most ten). Fix all centers having a neighbor, keeping the
twelve-row cap. For the others use the independent random
restrictions of that proof. The possible centers of each such
label stay farther than ten spatial steps from every other
label at times within two steps. In particular a corrected
bond in (4) can involve only fixed labels. During this calculation
take out the norm of each nonzero restricted profile, leaving
norm one. Every fixed label is now a point row.

With $d=D/\sqrt\beta$ each slice between kinetic halves has
a differential word on the left, a joint multiplication $C_*$
and a word on the right. In $C_*$ include all spatial entries,
including ends of (4), and all ordered coherent rows at that
slice. There is one $B$ with the stable annihilator list on the
left and creator list on the right, with the permutation sign.
Use the following exact sorting procedure.

1. Move all right derivatives to the left of $C_*$ with
   $C_*d=dC_*-[d,C_*]$. Preserve their order in every surviving
   subword.
2. Group the derivatives now on the left by the site of their
   color. Different sites commute, including the left and right
   actions on the same bond. At one site sort the annihilator
   derivatives before the creator derivatives, keeping matching
   canonical rows inside $C_*$ for now. In a swap keep both
   $d_j d_l=d_l d_j+[d_j,d_l]$ terms. On a nonzero commutator
   stop sorting **that site** in this term and keep its remaining
   derivatives on the left. With $\epsilon_{123}=1$, the left
   commutator on one bond is $-\sum_{i\ {\rm adjoint\ metric}}\epsilon_{jli}d_i/\sqrt\beta$
   and the right one is $+\sum_{i\ {\rm adjoint\ metric}}\epsilon_{jli}d_i/\sqrt\beta$ in the
   real color frame. Indeed the function arguments in $L^j L^l$
   have the generator exponentials in reverse order.
3. At every unstopped site move the surviving creator derivatives
   through the multiplication to the right using
   $dC_*=C_*d+[d,C_*]$. They commute with frozen derivatives
   at other sites. Collect the matching annihilators at the far
   left and creators at the far right through their like-type
   lists with the original signs. The derivatives do not act
   on these constant canonical matrices. The surviving matched
   pairs give exactly the contracted rows
   $\sum_{j\ {\rm adjoint\ metric}}c^j D^j/\sqrt\beta$ or
   $\sum_{j\ {\rm adjoint\ metric}}c^{j\dagger}D^j/\sqrt\beta$ with
   the given adjoint inner product, as in
   [sheet contacts (2)–(3)](../joint65_20261211/wilson_sheet_contacts_dec12.md).
   At stopped sites keep the rows inside. A derivative spent on
   the multiplication also leaves its row inside.

Let $b_1$ count the bonds corrected by (4), and $b_2$ the stopped
sites, counting time in each. At a stopped site there were at
most twelve matched derivatives. Replacing two by one and the
explicit $1/\sqrt\beta$ together save a factor $\beta^{-1}$
against $\sqrt\beta$ per derivative once we have bounded each
remaining derivative by $C\sqrt\beta$ in the half-factor
estimate below.

Here is the multiplication estimate with all hits included.
Use [joint odd blocks (1),(3)–(5)](wilson_joint_odd_blocks_dec14.md)
**cc6dac600abbedcea6c5fbd9a239033720b0cbf2**.
The relative multiplication is taken between $B^{-1/2}$ on
each side. A derivative of the coherent density inserts the
derivative of the negative spatial hopping exponent, a local
two-row polynomial, inside the joint integral. Multiple derivatives
use the ordered product rule on this exponent and on the
already inserted coefficients. This follows by differentiating
the finite Berezin polynomial before the coherent map. The
normalization is link independent. An identical rule applies
to the scalar exponent $\log v$. A block of $s\ge1$ scaled
derivatives on one term of these exponents therefore costs

$$
 C^s\beta^{-s/2}\quad\text{on a fermion hop},\qquad
 C^s\beta^{1-s/2}\quad\text{on a spatial gauge face}.
$$

A derivative hitting a preexisting link entry costs
$C/\sqrt\beta$ besides its prior bound. In particular a
magnetic multiplier initially costs $C\sqrt\beta$. There
is at least a factor $\beta^{-1}$ of saving against
$(\sqrt\beta)^s$ for every nonempty fermion block, every
gauge block of size at least two and every hit on a preexisting
entry. The remaining gauge singleton is bounded by
$C\sqrt{2\beta E_f}$ for the incident face deficit
$E_f=1-\operatorname{tr}_{\bf2}U_f/2$, by inserting the generator.
The same bound holds for each magnetic leaf including its scale.

These expansions cost at most $C^k$ terms after allowing for
all coefficients. Indeed each scaled derivative belongs to one
of at most twelve labels at its site. It sees a bounded number
of plaquettes, hops and preexisting entries at fixed distance.
Each such local factor can have hits only from a bounded number
of labels. Thus the choices of block partners, generators and
hit targets per label are bounded. Sorting costs a bounded
number of choices per occupied site. Index dimensions, numbers
of leaves and canonical row choices are fixed per occurrence.
For a restricted profile the targets at its possible centers
are translations of the same local list, disjoint from any
other label's hits at this slice. Its inner row with any added
pair is an odd block of bounded length. For fixed labels the
bounded local factors can be expanded into entries and fixed
rows. Reorder even inserted pairs in the exterior algebra before
applying the one vacuum compression of joint odd blocks. Its
operator bound costs $C$ per row or unit odd block, even for
overlapping canonical variables. All profiles remain in their
actual word positions and the sign for fixed row types is
independent of the restricted positions.

## 4. Kinetic norms, including the unpaired colors

At a stopped site let all residual derivative colors pass
together through the left kinetic half. For example the column
of derivatives maps invariant inputs to simultaneous invariants
with an additional adjoint per derivative at its generator
site. This is the transformation law of the full three-component
derivative under a site rotation. On the opposite side use its
adjoint, keeping the signs of skew adjunction. The alternating
tensor in a commutator and the original color contractions
belong to the multiplication. This is the open-index construction
of [pointwise contacts §2](../joint65_20261211/wilson_pointwise_contacts_dec12.md)
at bounded multiplicity. It never projects a single unpaired
color to the neutral space. Each extra adjoint embeds isometrically
in two oppositely oriented fundamental pairs on one incident bond,
using the singlet at the far end and the triplet at the given
end. Both unmarked half factors act trivially on the extra
indices, so the enlarged-sector norm is an upper bound. In
particular every local Fock spin is retained, including the
spin-two contribution coupling to total spin three in
[Clifford static (8)](../joint65_20261211/wilson_clifford_static_dec12.md).

For clarity, consider a half with a product $Y$ of $r$ outer
derivatives, including any matched rows. On doubled label $l_e$
put $R_e=(l_e+1)/\sqrt\beta$ and
$u_l=\log(I_1(\beta)/I_{l+1}(\beta))$ with the modified Bessel
functions. The matrix of a derivative with all output components
has norm at most $C R_e$ in that block. Matched fixed rows satisfy
the same bound. A matched restricted sum has squared bound
$C\sum_{e\ {\rm bonds}}w_e R_e^2$ with $w_e\ge0$ of sum at most one
after absorbing a fixed constant, by the canonical anticommutator
in sheet contacts (3). Multiply these scalar bounds in order on
the full label blocks. Congruence with $G_R$, the Schatten
triangle inequality on the positive sum and a square root reduce
the half estimate to products with multiplicities $r_e$ totaling
$r$. This works in either direction, by using $YY^\dagger$ or
$Y^\dagger Y$ on the side of $G_R$ in the appropriate enlarged
sector. The derivative tuple preserves the labels.

For $r>0$ the occupied bonds form $S$ with $r_e\le D$ for a
fixed constant. Indeed a bond has two endpoint sites with at
most twelve labels each at that slice, and the possible supports
of the remaining profile sums are disjoint there. By arithmetic
and geometric means and $l+1\le C(\beta+u_l)$,

$$
 \prod_{e\in S}R_e^{r_e}\le
 (C\sqrt\beta)^r
 \left(1+\frac{D}{\beta r}
       \sum_{e\in S\ {\rm bonds}}u_{l_e}\right)^r .
$$

Use [sheet series (2)](wilson_sheet_series_dec14.md) for the joint
tail of $G_R$. Its proof uses the arbitrary-period screening
estimate (29) and [static multiplicity §§1–2](wilson_static_multiplicity_dec14.md)
**73ac4a4f1886bb37da757ee6214bab6a91dc2544**. Both apply here.
The bound on static ends there can be increased to any fixed
constant. On each transition a bond supplies at most 48 pairs
from (4), and each endpoint can add at most 24 pairs per
incident half from its stopped site. One may use 2000 ends
per site even including both halves. Thus the same proof with
this fixed bound gives $C e^{-ch}$ for total energy at least
$h\ge A_0\beta |S|$, relative to $\|G_R\|_{2N}$. On shells
$j\beta r\le\sum u_{l_e}<(j+1)\beta r$ above integer $A_0$,
the remaining sum is bounded by
$\sum_{j\ge A_0\ {\rm shells}}(1+D(j+1))^r e^{-cj\beta r}
\le C^r$. Use the supremum below this range. Hence

$$
 \max\{\|G_R Y\|_{2N},\|Y^\dagger G_R^\dagger\|_{2N}\}
                   \le (C\sqrt\beta)^r\|G_R\|_{2N} .                \tag{5}
$$

Use the appropriate input column in (5) for each half. Empty
lists incur no constant. Finite spin cutoffs first justify the
products. Convergence follows from the shell sums and the
factorial decay of the kinetic eigenvalues at each finite
cutoff in position space.

Each corrected bond costs at most 48 pairs on two halves.
Each stopped site costs at most 24 on one half. Static
multiplicity (1) with $\epsilon=\delta/48$ therefore costs at
most $C_\delta^k\beta^{\delta(b_1+b_2)}$ in the product of
normalized half norms, since $\|G_R\|_{2N}=\|T_R\|_N^{1/2}$.
Call a term a correction if either count is positive or if
any of the extra savings in §3 occurs. From (4)–(5) the cost
of **all corrections** before the blank steps and the spatial
count is at most

$$
                         C_\delta^k\beta^{k/2-1+\delta} .           \tag{6}
$$

Every half uses reciprocal Schatten exponent $1/(2N)$.
This estimate needs no uniform comparison of the isolated
spin-three sector to the neutral partition.

## 5. Two ends of a long gap

Consider the terms left after (6). All their cuts are neutral.
At a slice the marked part, in normalized transfer units, is

$$
           Y_{\rm left}\,\rho^{1/(2N)}
               U^\dagger H U\,\rho^{1/(2N)}Y_{\rm right},
        \qquad G_1=U T_1^{1/2} .
$$

Here $U$ is the polar unitary. Each $Y$ is an ordered product
of matched endpoint rows, and $H$ contains the remaining
joint relative multiplication. Empty groups are identities.
Every label occurs in exactly one of the three groups.
For $X$ any one nonempty group, with $s$ labels, and real
$q\ge2$, $sq\le\beta$,

$$
 \max\{\|\rho^{1/q}X\|_q,\|X\rho^{1/q}\|_q\}
                         \le (C\sqrt{sq})^s .                        \tag{7}
$$

For the endpoints the scalar bounds before (5) commute with
the block moduli. For the middle, at each field apply joint odd
blocks (5) after absorbing the sitewise coefficient bound of §3
in each profile. The square of the scalar bound per label is
$C\sum_{x\ {\rm sites}} |f(x)|^2
 (1+\sum_{f'\ {\rm incident\ faces}}\beta E_{f'})$
with a uniformly bounded incident list. Use the spatial state
$\rho'$ for this multiplication. The two scalar bounds have
$L^p$ norms after square roots at most $C\sqrt p$ for
$2\le p\le\beta$ by [all periods (1)](../joint65_20261211/wilson_all_periods_dec12.md)
**8440d56b7047d69a404e39a63de49972ff562650**,
as in [sheet rosters (2)–(5)](../joint65_20261211/wilson_sheet_rosters_dec12.md).
For $s$ factors use scalar Hölder at $p=sq$, with no independence
assumption. This bounds both thermal moduli to power $q$.
The [two-sided Schatten inequality (8)](../joint65_20261211/wilson_two_sided_time_dec12_second.md)
of ChatGPT GPT-6 Astra Pro /root/wilson_supplier2 gives (7)
also for the unbounded endpoint products by spectral truncation.

Order the $k$ labels cyclically, with forward gaps $d_i$ totaling
$N$. Use zeros at ties and last gap $N$ at total coincidence.
Cover the three-slice intervals of all labels. As in parity
series (2)–(4) a gap has $(d_i-3)_+$ blank steps. A blank
run of $l$ steps assigned odd parity has norm $p_-^{l/N}$
at exponent $N/l$, hence costs at most $e^{-al}$. Even runs
cost at most one. Each covered component changes parity by
its number of labels modulo two, also for (6) because the
extra fermion blocks are even. Hence the two possible odd-gap
sets are exactly the two alternating classes, ignoring blank
lengths zero. Write $D_*$ for the smaller of their two sums
of **directed** lengths. Without using any blank power for
(7) the parity factor is bounded by
$2 e^{3ah-aD_*}$, also for a fully covered circle where
$D_*\le3h$. This proves the required bound for (6).

For the remaining terms if $16k^2>\beta$, use the same parity
argument with (5) and the operator bound $(C\sqrt\beta)^s$
for the middle. The missing $\beta^{1-\delta}$ costs at most
$16k^2\le C^k$. Otherwise $16k^2\le\beta$. Take $N\ge24k$,
which holds for all sufficiently large $N$ by the logarithmic
upper bound. The remaining bounded periods use the same crude
argument since $\beta$ there is bounded.

For either parity assignment, if the even gaps total at least
$N/4$, select one such gap of length at least $N/(2k)$.
Otherwise the odd gaps total more than $3N/4$ and select an
odd gap of at least $N/(2k)$. Put $q=16k$. The selected run
has at least $N/(2k)-3\ge 2N/q$ blank steps. Reserve $1/q$
of the power of $\rho$ at each end. For an odd selection
the loss of $2N/q$ steps is within the excess over $D_*$
since that excess exceeds $N/2$. For an even selection the
odd weight is unchanged. Thus the bound $e^{3ah-aD_*}$
still applies to the remaining odd powers. Fractional powers
obey the same parity formula. Parity projections can be kept
on the outside of the reserved powers, using commutation
with $\rho$.

Starting into the occupied word from either end of this gap,
reach its first nonempty group. On the intervening segment
there are only powers of $\rho$ and possibly parity projections.
Use the reserved $1/q$ directly against that group in (7).
All intervening unused powers cost one by Schatten Hölder.
If there is just one group in the whole word use one reservation,
and return the other to the unused powers. Otherwise use both.
The other endpoint groups can still use their own incident
half powers in (5), and all other middle groups use their
operator bounds. Indeed an intervening empty group has no
half requirement, and a selected endpoint uses none of its
own half. Every power is spent exactly once. The selected
groups together contain at least two labels. Since
$\sqrt{sq/\beta}\le4k/\sqrt\beta\le1$, their cost compared
with $(C\sqrt\beta)^s$ gains at least the bound
$16k^2/\beta$. Absorb $16k^2$ into $C^k$. With (6) the
bound before summing the positions is therefore

$$
                C_\delta^k \beta^{k/2-1+\delta} e^{-aD_*}.          \tag{8}
$$

The assignments used in (8) only select norms. Cyclic
permutations of the fields and continuation across the spin
seam keep their actual signs.

## 6. Spatial sums and time profiles

At each time $t$ let $n_t$ be the total count. Apply sheet
series (5) to the fixed positions and (6) there to the
independently restricted profiles. These estimates use
Cauchy–Schwarz for matched neighbors and the exact probability
of retaining a mutually nonadjacent tuple of distinct vertices,
respectively. Their graph has the same bounded degree at
all $N\ge36$. The two factorials combine to at most
$\sqrt{n_t!}$ per time. The split into the two lists costs
at most $2^k$. Thus (8) acquires $\prod_t\sqrt{n_t!}$.

The shorter alternating class supplies an adjacent perfect
matching whose product of shorter-arc exponentials is at
least $e^{-aD_*}$. Permuting labels independently at ties
gives at least $2^{-h}\prod_t\sqrt{n_t!}$ distinct matchings
with this same product by [parity series (5)](wilson_parity_series_dec14.md).
Indeed an occupied time block has at most two external edges,
and its $b$ internal pairs satisfy $(b!)^2\le n_t!$.
This proves (1), including full coincidence.

Now let each spatial profile depend on time, with
$N^{-1}\sum_{t\ {\rm times}}\|f_i(t,\cdot)\|_2^2\le1$.
Use $B_{2h}=N^{-2h}\sum_{t\ {\rm time\ tuples}}|A(t)|$
with the actual profiles. Put $L=0$, or take two odd groups
whose profiles have mutual time separation at least $L$.
For $a>0$ set $q=\min(1,2/[N(1-e^{-a})])$, and for $a=0$
set $q=1$, as in parity series (6). For complex $z$,

$$
 \boxed{\begin{aligned}
 B_{2h}
 &\le e^{-aL}\beta^{-1+\delta}
            \frac{(2h)!}{2^h h!}(C_\delta\beta q)^h,\\
 \sum_{h\ge1\ {\rm pair\ counts}}\frac{|z|^{2h}}{(2h)!}B_{2h}
 &\le e^{-aL}\beta^{-1+\delta}
                 \big[\exp(C_\delta\beta q|z|^2/2)-1\big] .
 \end{aligned}}                                                       \tag{9}
$$

For each matching sum the profile norms on its disjoint
pairs. The kernel $e^{-a d(t,u)}/N$ restricted to $d(t,u)\ge L$
has row and column sums bounded by $q e^{-aL}$ by the trivial
bound and the two geometric series. Apply Cauchy–Schwarz
with those weights. Between odd groups at least one edge
is restricted, proving (9).

For $\beta\to\infty$ and $0<a\le1$, $q\le4/(Na)$. Fix
$\delta=1/2$ and choose $c>0$ with $2 C_{1/2} c^2\le1/4$.
For the nonconstant sum in (9),

$$
 \begin{array}{c|c}
 \text{disk}&\text{upper bound}\\ \hline
 |z|\le c\sqrt{Na\log\beta/\beta}
       & e^{-aL}\beta^{-1/4}\\
 |z|\le c\sqrt{Na(aL+\log\beta)/\beta}
       & e^{-3aL/4}\beta^{-1/4}.
 \end{array}                                                         \tag{10}
$$

In particular for $L\ge\rho N$ with fixed $\rho>0$ the second
disk contains $|z|\le c\sqrt\rho\,Na/\sqrt\beta$. The factor
$\beta^{-1/2-\epsilon}$ in the earlier separated disk can be
replaced by a fixed multiple of $\beta^{-1/2}$.

## 7. A necessary mass window for the series itself

Restrict to $\beta/\log N$ in a compact positive interval
and $|m|\le1/2592$. Write $\alpha_*=2G_0+4I_W$ for the
positive one-loop magnitude of [one-loop exclusion §1](wilson_one_loop_exclusion_dec13.md).
Use [the dual calculation](../chiral_flow_20261216/wilson/dual.md)
**2e763eb3e961aabf889ddec83056dd7ab6b81b29** by
OpenAI Codex GPT-6 /root/review_w, with its constant $C_0$,
and [curvature endpoint §§1,4](wilson_curvature_endpoint_dec16.md)
**62db9fa0358ff2794fe5726518dd16e89c8d5eca** with $\xi=1/4$.
Outside the interval

$$
 -K\beta^{-5/9}\sqrt{1+\log\beta}<m<
          -\alpha_*g^2+(C_0+1)g^{2+2/17},                           \tag{11}
$$

one can use $a=g^{2+2/17}/4$ throughout (9)–(10) for large
enough $N$. Indeed at the lower end the curvature estimate
gives $p_-\le e^{-3N|\log(1+m)|/4}$ with
$|\log(1+m)|\ge |m|/2$. At the upper end through zero,
$b=m+(\alpha_*-C_0g^{2/17})g^2\ge g^{2+2/17}$. Thus
$p_-\le C_1 N^3(1+b)^{-N}\le e^{-aN}$ by
$\log(1+b)\ge b/2$ for $0\le b\le1$ and
$\log N/(Na)\to0$. Positive mass uses one-loop exclusion
§2 with any fixed $0<c<c'<\alpha_*$ and its fixed positive
branch.

Consequently, with two odd groups separated by $L\ge\rho N$
for fixed $\rho>0$ at each order, even a lower bound
$\exp[-o(Ng^{2+2/17})]$ on the nonconstant sum in (9) at
$|z|\le c\sqrt\rho\,Ng^{2+2/17}/(4\sqrt\beta)$ forces (11)
eventually. Here $c$ in the disk is the constant of (10).
This follows since the upper bound on any subsequence outside
(11) is $\beta^{-1/4}\exp[-3\rho N g^{2+2/17}/16]$.
The same implication holds for a signed series bounded in
modulus by that majorant. This does not supply such a lower
bound.

The [exact checks](check_wilson_thermal_contacts_dec19.py)
test kernel derivatives, the ordered sorting, the spin
embeddings, the power budget and the two alternating gap
classes. The estimates leave the physical current rescaling
and subtraction of overlapping local products, the sign and
regularity of the mixed Ward quotient, and the normalized
source ratios through interacting blocking open.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
