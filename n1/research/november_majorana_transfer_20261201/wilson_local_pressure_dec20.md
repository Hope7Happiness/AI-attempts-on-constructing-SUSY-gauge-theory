# A spatially local Wilson pressure estimate on both transfer cuts

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14,
C18 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **5ec17423dfd5d7266368b0d05151777d0621b012**.

## 1. The two exponential weights

Keep the physical signed integral of [weighted pressure §1](wilson_spread_pressure_dec19.md),
blob **06e9ae5725a4c14ae0eba28c8910e094da255aa0**, on side $N$,
$\beta=4/g^2\ge4$ with $\beta/\log N$ in a compact positive
interval and real $m\in J\Subset(-1,\infty)$. The negative
Majorana exponent, charge divisor, all temporal Haar integrals,
periodic spatial and gauge variables and antiperiodic temporal
spin are unchanged. Write $B=vF$ for spatial magnetic weight
times full canonical Fock density, $K$ for the kinetic convolution,
$G_R=B^{1/2}K^{1/2}$ on Gauss invariants with a list $R$ of static
fundamental pairs on spatial bonds, at most $D$ ends per vertex.
The empty list is denoted by $1$ and
$\|G_1\|_{2N}^{2N}=Z_1$ in Schatten norms.
Write $E_f=1-\operatorname{tr}_{\mathbf2}U_f/2$ on a spatial
face and $l_e$ for twice the electric spin on a spatial bond.
With $d(l)=l\log(1+l/\beta)$ take
$$
 H=\sum_{\substack{f\\\mathrm{spatial\ faces}}}a_f\beta E_f,\qquad
 Q=\sum_{\substack{e\\\mathrm{spatial\ bonds}}}b_e d(l_e).
$$
Suppose all selected faces and bonds are internal to a cube of
$M$ consecutive sites per spatial axis, at any translate, with
$8\le M\le N/16$. For some $c,C>0$ depending only on the
displayed fixed parameter bounds and $D$,
$$
 \boxed{\displaystyle
 0\le\log\frac{\|e^H G_R e^Q\|_{2N}}{\|G_R\|_{2N}}
 \le C\,(M^3+\beta M^2)\max(\|a\|_\infty,\|b\|_\infty),
 \qquad 0\le a_f,b_e\le c .}                                       \tag{1}
$$
The two maxima use the respective counting sets. There is no
cost depending on the number of static pairs outside the cube.
For example at $\beta\le M\le N/16$ weights of order $M^{-3}$
on a cube cost a constant, including when $M^3/N^2\to0$.

## 2. Choose a boundary after one kinetic measurement

The one-link kinetic eigenvalues and their relative energies are
$$
 \lambda_l=2e^{-\beta} I_{l+1}(\beta)/\beta,\qquad
 u_l=-\log(\lambda_l/\lambda_0).
$$
Here $I_\nu$ is the modified Bessel function. We use
[screening (25)–(29)](../wilson_physical_flux_current/screening.md),
blob **b94a1c81f6fa372c762f1f9b66c21eb205e77c36**,
with [bounded incidence §2](wilson_static_multiplicity_dec14.md),
blob **73ac4a4f1886bb37da757ee6214bab6a91dc2544**.
For a nonempty set $S$ of bonds and
$E(S)=\sum_{e\in S\ {\rm bonds}}u_{l_e}$ the needed form is
$$
 \|G_R{\bf1}_{\{E(S)\ge h\}}\|_{2N}
       \le C_0 e^{-c_0 h}\|G_R\|_{2N},\qquad h\ge A_0\beta |S|.     \tag{2}
$$
This is [sheet series (2)](wilson_sheet_series_dec14.md),
blob **4a8fe6fce059745c810a8ae5920e37935aa570dd**, with the
all-period verification in [thermal contacts §4](wilson_thermal_contacts_dec19.md).
In particular it is the bound on a projected half step, obtained
by taking the square root of (29). The proof with $D$ fixed uses
the bound $2+D/2$ on the interior exterior spins in the tile
comparison. No partition tilts are present in (2).

By [adjacent ratios](wilson_forest_kinetic_dec19.md), §1,
$u_l\ge \sum_{j=0}^{l-1}\operatorname{arsinh}((j+3/2)/\beta)$
where the sum is over successive doubled spins. Keeping
$j\ge\lfloor l/2\rfloor$ gives $u_l\ge d(l)/4$ by
$\operatorname{arsinh}(x)\ge\log(1+x)$ and
$(1+x/2)^2\ge1+x$ for $x\ge0$.
Fix $c>0$ sufficiently small that $4c\le\min(c_0/2,1/4)$
and $2c\le1$. We first prove (1) with the last maximum
omitted. We may truncate $d$ from above in both the argument
and (1), retaining these constants.

Lift the support to $[0,M-1]^3$ in lattice units. For integers
$j=M,\ldots,2M-1$ form the cubes of sites
$[-j,M-1+j]^3$. Write $I_j$ for their internal bonds and
$S_j\subset I_j$ for the bonds incident to the outermost
layer of sites of that cube. Each has $|S_j|\le C M^2$.
The sets $S_j$ are disjoint since their bonds have maximum
endpoint distance exactly $j$ from the initial cube in the
maximum norm. Put $S=I_{2M-1}$, so $|S|\le C M^3$.
If all $E(S_j)>A\beta M^2$, then $E(S)>A\beta M^3$.
Let $P_*$ project onto this simultaneous failure event.

Both $Q$ and these projections are in the commuting resolution
of the kinetic labels. In the interval $n\le E(S)<n+1$ we
have $Q\le4c(n+1)$, and $\|H\|\le 6c\beta M^3$. By (2)
and projection onto the subevent on the right, for $A$
sufficiently large,
$$
 \frac{\|e^H G_R e^Q P_*\|_{2N}}{\|G_R\|_{2N}}
 \le C_0 e^{6c\beta M^3}
   \sum_{\substack{n\ge\lfloor A\beta M^3\rfloor\\
                       \mathrm{integer\ energies}}}
                 e^{4c(n+1)-c_0 n}\le1.                            \tag{3}
$$
On the complement take the first successful $j$.
The corresponding projector is a subprojection of
$P_j={\bf1}_{\{E(S_j)\le A\beta M^2\}}$.
By the Schatten triangle inequality and right multiplication
by contractions, it suffices to bound $\|e^H G_R e^Q P_j\|_{2N}$
for each $j$. The extra count is $M$, absorbed in the log bound.

## 3. Upper bound with the exterior multiplicity spaces retained

Fix $j$. Write $I=I_j$ and let $\partial$ be the outermost
site layer. Delete spatial fermion hops on $I$ and keep all
other hops. Denote the new Fock density by $F_0$.
The relative form estimate
$$
                 e^{-C_J|I|}F_0\le F\le e^{C_J|I|}F_0                \tag{4}
$$
holds on the full space. In fact vary the two oriented hops
of each bond together, always retaining the contraction
bound on the shift. The derivative of the density inserts
the six Schmidt pairs of [signed pressure (8)](wilson_signed_pressure_dec12.md),
with relative norm at most $12/(1+m)$ by the coherent
source bound. Integrate on each vector as in
[the one-bond form comparison](../wilson_physical_flux_current/tube_review.md#disconnecting-the-spatial-bond-in-fixed-gauge-charge-sectors).
The magnetic weight is separate in (4).

At strictly interior sites all incident hops have now been
deleted. There the density factors as the independent onsite
densities, whose eigenvalues $(4+m)^{6-n}$ for $n$ occupied
modes lie between $e^{-C_J}$ and $e^{C_J}$ per site.
This follows directly from $B_m$ and $A_{\rm can}$ in
signed pressure (2), by the direct sum of one-particle spaces.
All terms are even. Use identity on these isolated Fock spaces
at cost $e^{C_J M^3}$ in either direction.

Keep every magnetic face disjoint from $I$ and all remaining
Fock modes in the exterior. The residual kinetic bonds outside
$I$ together with these multiplications define the exterior
transfer in kinetic centering. Put all pairs whose bond is
outside $I$ in the exterior list $R_{\rm out}$. No such
endpoint is strictly interior. Impose all outside Gauss laws
except at $\partial$, and decompose the remaining action there
into irreducible spins $\boldsymbol q=(q_v)_{v\in\partial}$.
The exterior transfer is identity on the representation
factors. Write $Z_{\rm rest}(\boldsymbol q)$ for the trace
of its $N$th power on the multiplicity space. This is the
same decomposition as screening (25), with the isolated
Fock spaces and the pairs on $I$ included on the internal side.
All exterior factors are unchanged in the lower bound below.

The squared operator of the projected half is
$$
 P_j e^Q K^{1/2} (e^{2H} v F) K^{1/2} e^Q P_j .
$$
Use (4), and drop the spatial magnetic weights meeting $I$
for the upper bound. Their product including $e^{2H}$ is
at most one. By congruence and positive eigenvalue min–max
the price in the $N$th-power trace is at most $e^{C N M^3}$.
The detached internal convolution at label $l$ on bond $e$
now costs
$$
          \lambda_l e^{2b_e d(l)}\le \lambda_0 e^{-u_l/2}.
$$
The same holds for truncated weights. For an internal label
assignment the dimension after taking singlets with the
exterior representation at $\partial$ is at most
$$
         64^{(5M)^3}\, 2^{D(5M)^3}
              \prod_{e\in I\ {\rm bonds}}(l_e+1)^2 .
$$
Indeed the multiplicity of a prescribed representation in
the internal tensor space is bounded by its dimension before
projection, counting two ends per bond, all isolated site
modes and all internal static ends.

Let $\mathcal A$ be the exterior label lists admitting at
least one such singlet with $E(S_j)\le A\beta M^2$. For each
list in $\mathcal A$ choose one witnessing assignment. Then
$$
 \sum_{\substack{v\in\partial\\\mathrm{sites}}}2q_v
       \ \text{is even},\qquad
 2q_v\le D+\sum_{\substack{e\in I,\ e\ni v\\\mathrm{bonds}}} l_e .
                                                                    \tag{5}
$$
The parity follows by the simultaneous central element at
all sites of the cube. Every internal bond and internal pair
has two ends and site Fock colors are integer spin. The
inequality is the spin triangle bound at a boundary vertex.
For the upper estimate sum freely over all internal labels
**after** restricting the exterior sum to $\mathcal A$.
By screening's scalar estimates
$\sum_{l\ge0\ {\rm spins}}(l+1)^2e^{-Nu_l/2}
\le C(1+\beta)^3$ for $N\ge4$. For example count directly up
to $C\beta$ and use $u_l\ge c_1 l$ above that cutoff.
Thus the log per bond divided by $N$ is bounded. We obtain
$$
 \|e^H G_R e^Q P_j\|_{2N}^{2N}
 \le e^{C N M^3}\lambda_0^{N|I|}
       \sum_{\substack{\boldsymbol q\in\mathcal A\\
                        \mathrm{exterior\ spins}}}
                   Z_{\rm rest}(\boldsymbol q).                    \tag{6}
$$

## 4. An invariant vector on the inner cube

For the lower bound first use the unweighted $G_{R_{\rm out}}$.
Keep the same exterior and apply (4) in the lower direction.
Tile the cube in each coordinate by intervals of two or three
sites, taking exactly two sites at each outer end. The remaining
interval length is at least two and admits such a partition.
The tiles touching $\partial$ form the two-layer shell.
The remaining sites are the core. Drop every magnetic face
meeting $I$ except the faces entirely in the core, at a
lower price $e^{-C\beta M^2}$ per step. Indeed each removed
face meets the shell, and its deficit is at most two.
Keep the full core magnetic potential $v_{\rm core}$.
The outside, shell, and core now have separate operators.
Use the trivial label on each bond between shell and core,
giving exactly $\lambda_0$ there. Use the invariant empty
vector in every isolated Fock space.

On the core bonds write $K_{\rm core}$ for their product
convolution. Let $\varphi$ be the indicator that every such
link is within angle $\beta^{-1/2}$ of identity. Pointwise,
$$
 K_{\rm core}\varphi
           \ge (c_2\lambda_0)^{|I_{\rm core}|}\varphi .             \tag{7}
$$
Here $I_{\rm core}$ is the set of core bonds. For output
in the indicated ball each relative angle is at most
$2\beta^{-1/2}$, hence its kernel is at least $e^{-2}$.
The ball has Haar mass at least $c_3\beta^{-3/2}$ by the
radial density $(2/\pi)\sin^2\theta$, and
$\lambda_0\le C\beta^{-3/2}$ by
$1-\cos\theta\ge2\theta^2/\pi^2$. Outside the ball the
right side is zero. All these inequalities concern the
unweighted positive pure convolution.

Average $\varphi$ over the site gauge group of the core.
The resulting function $\psi$ is nonnegative and nonzero
by preservation of its integral. It is invariant and still
satisfies (7) in place of $\varphi$ since gauge rotations
commute with the convolution. On its support each core
plaquette has chord at most $4\beta^{-1/2}$ by the unitary
triangle inequality in the ball and invariance of the chord.
Thus $v_{\rm core}\ge e^{-C M^3}$ there. In the positive
kernel of $v_{\rm core}^{1/2}K_{\rm core}v_{\rm core}^{1/2}$
use this lower bound on the two supports of $\psi$.
By (7) its Rayleigh quotient on $\psi$ is at least
$e^{-C M^3}\lambda_0^{|I_{\rm core}|}$. The same lower
bound holds for the largest invariant eigenvalue of
$K_{\rm core}^{1/2}v_{\rm core}K_{\rm core}^{1/2}$ by the
two positive squares. Only a single eigenvalue is needed.
Replacing the entire core magnetic weight by its minimum
over all links would instead incur a cost of order $\beta M^3$.

## 5. Match every required exterior sector in the original denominator

For each $\boldsymbol q\in\mathcal A$ extend its spin list
by zero on the second layer of the shell. The graph of shell
bonds is connected. Assign a parity to each shell bond
so that the sum of incident parities agrees with $2q_v$
modulo two at every shell vertex. For a spanning tree take
off-tree parities zero, assign the edge to the parent by
the sum of $2q_v$ in the subtree modulo two and use (5)
at the root.

For each shell tile take the least even integer
$H_0\ge2+\max_v q_v$ in that tile. Give every intra-tile
bond doubled spin $H_0$ plus its parity and every other
shell bond just its parity. Each vertex has at least three
incident intra-tile spins between $H_0/2$ and $(H_0+1)/2$.
Two such spins dominate $q_v$ or any other single spin.
Together with parity this gives a singlet at each vertex
by the Clebsch–Gordan interval in screening (25)–(26).
The replacement energy is at most
$$
             C_D\beta M^2+C_D E(S_j)\le C_{D,A}\beta M^2 .           \tag{8}
$$
Indeed (5) bounds each tile's maximal $q_v$ by a fixed
constant plus three times a maximal incident boundary label
of the witness. A bond belongs to at most two endpoint
tiles and tile sizes are bounded by $27$. Apply
$u_{D' l+D'}\le C_{D'}(\beta+u_l)$ from screening with
a sufficiently large fixed integer $D'$. This proves (8)
even when individual boundary spins are unbounded.

The core eigenvector, trivial connecting bonds and this
one assignment contribute in each of the same exterior
multiplicity spaces. Different lists are orthogonal, even
if their internal trial subspaces agree. Applying positive
min–max to the lower comparison gives
$$
 \|G_{R_{\rm out}}\|_{2N}^{2N}
 \ge e^{-C N(M^3+\beta M^2)}\lambda_0^{N|I|}
        \sum_{\substack{\boldsymbol q\in\mathcal A\\
                         \mathrm{exterior\ spins}}}
                    Z_{\rm rest}(\boldsymbol q).                   \tag{9}
$$
Now [static pairs (3)](wilson_static_pairs_dec19.md), blob
**3dd5c957085c1588b6efc8c0719a9208ee4adf32**, restores the
$p_{\rm in}\le D(5M)^3/2$ pairs on $I$ with
$\|G_R\|_{2N}\ge e^{-p_{\rm in}/\beta}\|G_{R_{\rm out}}\|_{2N}$.
Both of these are full unmodified transfers with the actual
fermion operators. Combining (3), (6) and (9) proves
the constant-weight upper bound. No common exterior factor
was cancelled across two unrestricted sums.

Finally interpolate the weights from zero to maximum $c$
along their common ray. On each vertical line imaginary
parts act by unitary multiplication on the two respective
cuts. The Schatten three-lines inequality gives (1)
after enlarging $C$. Truncations can be removed at fixed
cutoff by the bound $\lambda_l e^{2b_e d(l)}\le
\lambda_0 e^{-u_l/2}$ and the factorial Bessel tails. The
lower bound zero follows by multiplying the tilted half
on its two sides by the inverse contractions.

The [finite checks](check_wilson_local_pressure_dec20.py)
test boundary selection, parity, the singlet construction,
the two positive squares and the necessity of the exterior
restriction. Equation (1) is an insertion bound in the
original thermal normalization. It does not identify the
critical trajectory or the full renormalized vacuum scalar.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
