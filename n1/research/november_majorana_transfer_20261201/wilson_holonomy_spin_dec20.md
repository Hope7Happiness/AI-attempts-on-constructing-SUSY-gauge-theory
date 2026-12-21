# Local static comparisons with independently chosen Wilson spatial spin signs

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5, D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**2723903ba33b75e43ae681bba77096e6dc7b3405**.

## 1. Two consequences needed on the rotated torus

Use [the original transfer and holonomy (1)](wilson_twist_charge_dec20.md)
at **53fdebba9f4738e347f6ccc1afb36fca0d40a4ff** on $N^4$ with
periodic gauge links, antiperiodic time spin and any of the eight
spatial spin choices $\eta$. Keep the negative Majorana exponent,
charge divisor $\operatorname{Pf}(C)$, $m\in J\Subset(-1,\infty)$
real, $h=1/\beta=g^2/4$, and $\beta/\log N$ in a compact positive
interval. At fixed $\eta$ write $Z_l^{\rm stat}=\tau_l^N$ for the
multiplicity trace with the irreducible doubled spins $l_x$ at the
spatial sites, $Z_0^{\rm stat}=Z_\eta$. Both cuts use the complete
Fock space and joint Gauss projector with the static factors.

First, with no parity restriction on the static labels, call a site
counted if its label is at least two or if it has label one and a
neighbor with nonzero label. There exist $L<\infty$ and $\gamma>0$
such that at every counted site of a list with $\max_x l_x\le11$
and positive trace, for all sufficiently large $N$, some list
$l'$ unchanged outside the ball of graph radius $L$ obeys
$$
                 Z_{l'}^{\rm stat}\ge e^{\gamma Nh}Z_l^{\rm stat}.     \tag{1}
$$
Output spins are unrestricted. Second, use the counting Green
function $G$ on $\mathbb Z^3$ and the spin operator of
[intertwiner (1)](wilson_static_intertwiner_dec20.md) at
**203e70e6f8feab9a260949ca9041c503cd78657f**,
$$
             H=2\sum_{x,y\ {\rm slots}}G(x,y)J_x\cdot J_y ,
$$
with the adjoint metric on the Hermitian spin generators and both
orders included. Suppose a bounded input list of positive trace has
fixed finite local limit in growing balls about the root. Assume
$\tau_{l'}\le e^{B_0 h}\tau_l$ with fixed $B_0\ge0$ for every change
inside the balls. After subsequence extraction, transport the local
spins to the root along a fixed tree and take their limiting kinetic
density matrix $\rho$ as there. For any energy copy of doubled total
spin $k$ at energy $\lambda$ of positive $\rho$ weight, and any
output copy of the same total spin at energy $\lambda'$ on replacing
those slots in a fixed box,
$$
                \liminf h^{-1}\log(\tau_{l'}/\tau_l)
                                          \ge\lambda-\lambda'.      \tag{2}
$$
In particular, (2) applies to the empty local input if its comparison
hypothesis holds. The constants in (1) and the hypotheses in (2) are
uniform in the signs. We give the boundary calculation for applying
the periodic-space proofs here.

## 2. Spatial shifts and charged cuts

Use the real seam factors of [signed pressure §§2–4](wilson_signed_pressure_dec12.md).
Moving the seam across sites conjugates the spatial shifts by the
diagonal site signs. The same canonical transformation on the two
spin components and three colors commutes with every site rotation
and all static matrices. On the original twelve Grassmann variables
per site its Jacobian is one. Thus cuts can be placed away from any
fixed box, also from boxes of side $o(N)$ about a given site.
No spin sign changes in the temporal trace.

With seam signs inserted, each covariant shift $T_i$ stays unitary.
The one-body spatial matrix and its weakened version satisfy
$$
 \begin{aligned}
 B_m&=(m+4)1-\tfrac12\sum_{i\ {\rm spatial\ axes}}(T_i+T_i^\dagger)
     =(m+1)1+\tfrac12\sum_{i\ {\rm spatial\ axes}}
                                  (1-T_i)^\dagger(1-T_i),\\
 (m+1)1&\le B_m^{\rm weak}\le(m+7)1 .
 \end{aligned}
$$
Indeed weakening individual hops by real factors of modulus at
most one gives contractions in each direction. The paired creation
matrix has norm at most three. Each differentiated bond hop gains
only its real sign, so the ordered row bound in
[transport (4)](wilson_static_transport_dec19.md) still gives
$\|F^{-1/2}(D^jF)F^{-1/2}\|\le C_J$ for $j=1,2$ on a bond.
Here $F$ is the full coherent density and $D$ a unit invariant
derivative. This uses the same two endpoint bilinears, including
their mutual contact for the second derivative. Deleting hops on
a set $I$ costs $e^{C_J|I|}$ in either relative form bound by
integration. In particular the tile estimate of
[static multiplicity (2)](wilson_static_multiplicity_dec14.md)
still holds. In the detached trace the full exterior weight stays
the same in each spin block while replacing the internal labels.
The Fock representation at an interior site still has spin at
most two, the internal labels and their parity tests are unchanged,
and restoring the original hops uses just the displayed bounds.

For the kinetic convolution $K$ and multiplication $B=vF$, $v$ the
spatial Wilson weight, the two bases are paired by $B^{1/2}K^{1/2}$.
On every static tensor the latter acts by identity on the added slots.
The exact two entry transformations in
[threshold (2)](wilson_static_threshold_dec19.md) therefore use
the same square root of the ratio of eigenvalues. In particular
[static sectors (6),(7)](wilson_static_sectors_dec20.md) at
**466e8887f495a26a188a6fed9f0680ac6ea0f2e0** apply with no
boundary correction. In their proof the Casimir increment, the
six outgoing generators and the convolution eigenvalues involve
no spatial fermion hop.

For completeness, the uniform $o(1)$ change of $\log\tau$ per
extra adjoint of [threshold (1)](wilson_static_threshold_dec19.md)
and [static limit §5](wilson_static_limit_dec19.md) at
**bc61922c6dc4d10b50f916a3a6abb32bd3e88500** applies at each fixed
site cap here. In the two alternatives of threshold §1 the comparison
with other charge positions is inside the same $\eta$. Relocating
the chosen center transports the seams as above. The short paths
and their label bounds use only $K$, the spin product rule and the
tile tail. In [the transfer spectrum](wilson_static_spectrum_dec19.md)
all magnetic derivatives and their Hessian are unchanged.
The extra commutators with the coherent weight use the relative
derivative bounds above. In static limit §1 the detachment and
restoration use the same exterior block and $F\ge e^{-C|I|}F_0$
with $F_0$ the cut density. In §§2–4 the Fourier test is on the
spatial **gauge** curl with the same periodic links. Its polynomial
columns and their angular variations use only that magnetic action.
These are all the ingredients depending on boundary conditions in
the contradiction for either sign of the adjoint log change.
Nonvanishing on adding a triplet uses the same site Clifford
isometry, which intertwines the unaltered local Fock action.

## 3. The local Gauss term

In [replacement §§2–4](wilson_cube_replacement_dec20.md) at
**ee30d686022cb4f02d100529e4d7e5a1cf066cb5**, the cost of allowing
even output spins uses the adjoint comparison just checked, the
label reduction and the same on-site representation. The fixed
link rotations commute with $K$ in the stated orientation. They
cost the same relative change of $F$ by §2. Hence replacement (1),(2)
and the gauge-only cube filling give [flatness (1),(4)](wilson_cube_flatness_dec20.md)
on the two cuts, using [static pairs (4)](wilson_static_pairs_dec19.md)
for the electric label. [Tree transport](wilson_cube_paths_dec20.md)
uses the same adjoint comparisons and label tails. The trees rotate
colors and commute with all scalar spin signs.

The one change to [occupation (1)–(4)](wilson_cube_occupation_dec20.md)
is the free momentum grid. In a direction with seam $\eta_i$ use
$k_i=(2\pi n_i+\theta_i)/N$, $\theta_i=0$ for periodic and
$\theta_i=\pi$ for antiperiodic spin. The creation and annihilation
rows have the same real signs, and the grid is invariant under
$k\mapsto-k$. The one-body symbol is unchanged at each such point.
For $0<a\le1$ the count at energy at most $a$ is at most
$C_J(1+Na)^3$ by the same bound $|k|\le C_J a$ on the centered
cube. In the Fourier estimate of occupation §3, if
$f(k)=\sum_{z\in\mathbb Z^3\ {\rm modes}}\widehat f(z)e^{\mathrm i k\cdot z}$,
then
$$
  N^{-3}\sum_{k\ {\rm grid}} f(k)e^{-\mathrm i k\cdot y}
    =\sum_{p\in\mathbb Z^3\ {\rm images}}
                   e^{\mathrm i p\cdot\theta}\widehat f(y+Np).
$$
This follows by the finite geometric sums. With the radius $R$ of
that proof and $a=R^{-2/3}$, the omitted band still has squared
row norm at most $C R^{-2}$ and the sum outside distance $R$
is at most $C R^{3-36}a^{-38}$. The off-diagonal exponential
resolvent bounds use absolute stencil norms and the same gap of
$B_m$. The one-step inequalities compare to a triplet at the
chosen tree root in this same spin structure. Their iteration
thus gives (1) there, including possible zero energy.
The free two-row reading at one site remains scalar on color by
global rotation invariance. It annihilates the traceless generator,
so [local charge (2)](wilson_cube_charge_dec20.md) gives the same
$o(1)$ Fock term against bounded static and link coefficients.

## 4. Application

The local ratio tails of [static maxima §1](wilson_static_maxima_dec20.md)
use the unchanged joint site decomposition and the label tails in
§2. Its finite-band expansions are on the electric labels.
In [electric reality](wilson_static_reality_dec20.md) and
[the current](wilson_static_current_dec20.md) the coherent derivative
term has the bound in §2, all other coefficient derivatives use $v$,
and the flat restrictions use §3. This gives the same vanishing
current on differences of coefficients agreeing on pure gauges.
In [flow (2)](wilson_static_flow_dec20.md) the local Gauss sum
uses precisely the vanishing Fock term in §3. The remaining flow,
potential and [separation](wilson_static_separation_dec20.md)
arguments take place on fixed lifts in $\mathbb Z^3$. Thus if (1)
failed, counterexamples of radii tending to infinity with gains
tending to zero would be locally maximal at a counted site, excluded
by flow (1) and separation (1) with $p=1$. This is the selection of
[exclusion §2](wilson_static_exclusion_dec20.md) at
**eadb55ab0e92ecc9ab1ec85e25e69b92586f5373**.

For (2) the bounded deficit proof in
[potential §2](wilson_static_potential_dec20.md) uses the same
entry tails above $\exp((B_0+1)h)$, now directly for every fixed
change since no parity restriction was imposed. The bounded
matrix potential of [matrix current (2)](wilson_static_matrix_dec20.md)
at **2d15a2580d507bade6acc1e0fcce5127766985c2** uses the lifted
flows and the Gauss term in §3. The cancellation in intertwiner
(3)–(5) is in the static slots alone. Its final comparison uses
the paired cuts in §2 with $1/N=o(h)$. This gives (2) by
intertwiner (6), preserving the original thermal divisor.

[Finite checks](check_wilson_holonomy_spin_dec20.py) test seam
conjugation, shifted Fourier sums, the spin cap and center action.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
