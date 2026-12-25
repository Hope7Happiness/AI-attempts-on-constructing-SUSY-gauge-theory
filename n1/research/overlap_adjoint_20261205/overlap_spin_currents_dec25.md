# Current identities, ordered collisions and the charge restrictions

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E01–F10.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Input **ae488a8fc812ecec4a2e87af6e2953581db3f38d**.

Use [the new original integral](overlap_spin_regulator_dec25.md)
with the same sign for a gluino and a supersymmetry parameter
at **each** cut. The external center is trivial. We use the
source and variation conventions at the pinned evidence, including
the positive Berezin exponent. All finite matter operations below
are on undivided polynomials, with the original denominator after
integration.

## 1. E01–E06

**E01.** In [the mixing calculation](e01_symmetry_audit.md) the mass-spurion
Gaussian shifts and the chiral support statement are unchanged.
The spin lift for an axis reflection commutes with the real
transitions, with a diagonal site change when restoring a cut.
The equal-period permutations now include the fourth axis.
Average the listed planes, the derivative in either position
and the symmetrized cubic tensors over permutations preserving
the lengths. Each of the sixteen reflection characters still
selects its original Clifford blade. In the massless divergence
the plane alone is forbidden by the same integrated quarter
turn, and its mass descendant is retained. After the ordinary
divergence quotient $B=-A$, take the rank of the averaged
Bianchi, gluino and gauge equations in the jet and cubic space.
This gives the following table. The jet column counts **each**
position. The loss column is the latter rank.

| Multiplicities of equal periods | Coordinate group order | Planes | Jets | Cubic | Loss | Quotient |
|---|---:|---:|---:|---:|---:|---:|
| $1+1+1+1$ | 16 | 6 | 24 | 5 | 13 | 16 |
| $2+1+1$ | 32 | 4 | 14 | 3 | 9 | 8 |
| $2+2$ | 64 | 3 | 8 | 2 | 6 | 4 |
| $3+1$ | 96 | 2 | 6 | 1 | 5 | 2 |
| $4$ | 384 | 1 | 2 | 0 | 2 | 0 |

For example on two equal pairs the planes lie in either pair
or cross. For the two internal planes the derivative axis is
in one of the two pairs, giving four orbits. For a crossed
plane the derivative is in either pair and incident or not,
giving four more. The [exact calculation](check_overlap_spin_currents_dec25.py)
averages the fixed-point counts, computes all 80 cubic entries
for each blade and eliminates on the averaged relations using
integer arithmetic. It retains the alternating color tensor.
Each derivative position has the displayed jet orbit
count. The rank calculation uses $B=-A$ from the
divergence relation before elimination. The nonzero factor $g^2/4$ in the
canonical gauge equation is an invertible column scaling for
this rank calculation only. The zero quotient on cubes is
a classification of potential anomalies in those jets. It
cannot replace a fluctuating quantum defect estimate.

**E02 and E06.** In [the Ward identity (1)–(20)](ward20_current_and_defect.md)
the central product rule uses periodic curvature and signed
fermion shifts. The actual two-endpoint weighted gauge force
retains $g^2/2$ on the sum of transported left derivatives
of the entire gauge weight. Its Wilson part has factor
$-1/2$ on the derivatives of $S_W$, and the collar remains.
The decomposition
$$
 K=2D_m-2m+[K-2(1-m)D]
$$
uses the signed central Dirac difference $K$. The spinor
parameter $\xi$ is a section with all four transitions.
In (11) the endpoint product of $\lambda$ and $\xi$ is
periodic even on crossing links. The tangent retains $g/2$
and the gluino shift $2\gamma(F)\xi/g$. The Haar divergence
is the same repeated-index adjoint trace zero. The shift has
zero fermionic divergence. In the fixed frame there is no
bundle Jacobian, and every moving transport is differentiated.
In (16) take $XH$ on the signed forward and inverse hops.
The resolvent estimate on the collar and hence the full
cubic coefficient $-g^2/4$ of (17) are unchanged. Keep all
product, Bianchi, force, mass and kinetic terms there. With
a constant profile on the chosen representatives the centered
differences have contributions at all four pairs of faces.
These terms enter summation by parts since only the paired
product is periodic. Smooth zero extension permits the same
Haar identity. The two-row endpoint has only invertible
backgrounds by the untwisted index and real pairing. All
higher source degrees retain their compulsory kernel factors.

**E03.** In [the vacuum contact](../openai_november_reproduction_20261201/overlap/E03_EXACT_VACUUM_CONTACT.md) the clover is
periodic and each independent axis reflection still reverses
the corresponding plane. Thus the orientation-odd part has
zero mean. In current-first order the site matrix is
$+2e_m I_4$, with $e_m$ the actual mean of $E_F(0;U)$.
The diagonal of the joint dual test is periodic in all four
coordinates. The alias bound (E03.5) for $s>4$ therefore
retains $N^{4-s}/300$ times its Fourier seminorm and
nonzero-mode sum on cubes and the stated rectangular version.
This is the vacuum diagonal only.

**E04.** Keep the lift, original-source rows, both endpoint
derivatives, derivative of $Q$, differentiated scalar and
zero-, two- and four-position minors in
[the derivative formula](ward20_source_derivative.md). The signed block average
is real in the same frame and the signs are constant in the
link derivative. The original-link Haar formula therefore
holds up to the zero-mass endpoint.

For the witness of [the proposed transfer §4](overlap_antiperiodic_transfer_dec25.md)
take $m=1/2$ at identity on $2^4$. In site space each
signed forward shift has adjoint its negative and square
$-1$. Thus $H^2=13I$ and $\{\Gamma,H\}=6I$ with chirality
$\Gamma$. The squared singular values of $D_{1/2}$ are
$5/8+9/(8\sqrt{13})$, giving the positive Pfaffian
$(5/8+9/(8\sqrt{13}))^{48}$ for $A_0=CD_{1/2}$.
Differentiating the sign on the two eigenspaces of $H$ gives
$$
 X\operatorname{sign}(H)=\frac{13XH-H(XH)H}{26\sqrt{13}}.
$$
Indeed the diagonal blocks vanish and the opposite blocks
have divided difference $1/\sqrt{13}$. Keep the fixed rows
$u^TA_0,v^TA_0$ of derivative (15), with opposite phases
at $p=(\pi/2,\pi/2,\pi/2,\pi/2)$, spins one and three and
colors one and two. Then $P_2(1)=0$. For $X$ the left
$T_3$ derivative of **one** link of direction one, the
same exact calculation on all 192 columns and each of the
sixteen possible links gives
$$
 \frac{XP_2(1)}{\operatorname{Pf}(A_0)}
 =-u^TC\Gamma\frac{13XH-H(XH)H}{104\sqrt{13}}v
 =\frac{3(1-\mathrm i)}{832\sqrt{13}} .
$$
The site calculation uses both orientations of that one
link. Before the two Fourier factors $1/4$ and with $2XH$
the numerator including the minus sign is $12(1-\mathrm i)$.
The sum gives (1) of the proposed transfer. No inverse of
the physical matrix at a zero enters this diagnostic.

**E05.** In [the high-pair subtraction](../openai_november_reproduction_20261201/overlap/E05_FIRST_LIFT_CURRENT_LOCAL_SUBTRACTION.md) and
[the full left-tag identity](../openai_november_reproduction_20261201/overlap/E05_PHYSICAL_AP_FULL_LEFT_TAG_ADDENDUM.md) use the signed
$Q^TQ$ and $G=(D_m+Q^TQ)^{-1}$ on the stated multiples
of six and mass range. Keep the low raw polynomial exactly
including all singular strata. The ordered high covariance
is $-GC^{-1}$. Each chosen shortest displacement, including
a tie, carries the product of the four transitions converting
the test to that lift. The Taylor orders zero through four
act only on this smooth test. The lifted bound and the two
finite path polynomials give the same error $N^{-12}$ with
range $O((\log N)^2)$ in steps. The product of the two
test profiles is periodic on each axis in the cell-density
replacement. Integrating the pointwise bound against the
original vacuum and a bounded gauge multiplier gives highest
coefficient variation $O(a\log N)$ and discarded error
$O(a^2\log N)$ with the two current factors. This is the
two-current estimate, with no boundedness assumption on a
logarithmic collar force.
## 2. The common estimates for E07.1, E08.1, E10.1 and E12.1–E16.1

Use the exact [edge geometry](overlap_edge_target_dec23.md) of
[limits §4](overlap_spin_limits_dec25.md), including
$b=3^j$, $a=(32b)^{-1}$, $d=3^{\lfloor\log_3(1+\log(1+j))\rfloor}$,
$N=32bd$, the common allowed displaced logarithmic coupling
and $\beta^{-1/4}\le m\le1$. Here $m/a\to\infty$.
Keep all six planes and the original six runs with the last
two lengths bounded by $\lceil\beta^{14}\rceil$. Enlarge
the compact lift for the paths, fixed offsets, terminal
products and $C\beta^5$ steps of polynomial dependence before
moving any cut. Extra spin profiles are extended with all four
transitions, using a compact cutoff on the lift.

The estimates needed for these eight leaves transfer as follows.

1. The cochains of [box gauges](overlap_box_gauges_dec23.md), charts in
   [cover gauges](overlap_cover_gauges_dec23.md), [shell fillings](overlap_shell_filling_dec23.md) and
   cyclic placement in [energy replacement](overlap_energy_replacement_dec23.md) concern
   periodic gauge links. In [collar (1)–(5)](overlap_exponential_collar_dec23.md)
   the rank bound $24k$ at $k$ changed links uses the same
   two signed endpoint matrices. The signs are fixed also in
   the rational interpolation, with polynomial degree at most
   $96L$ per coordinate in its notation. Use
   [pressure (4)](overlap_spin_pressure_dec25.md) at
   $e^{-\lambda\beta}$ for the threshold-dependent $\lambda$
   of the collar theorem. The required simultaneous estimates
   on $e^{-\lambda\beta}\le m\le1$ cover the whole stated
   positive interval eventually.
2. The translation bound on the bad face sum restores all
   cuts by conjugation. In [clovers](overlap_edge_clovers_dec23.md) and
   [the projected diagonal](overlap_repeated_diagonal_dec23.md) the pure exponential
   error at fixed deviation has exponent $-c_\epsilon V/d^8$,
   $V=N^4$. The log density second moment from pressure (3)
   is $O(V(1+\log\beta)^{33}\beta^{-3/2})=o(V/d^8)$.
   Cauchy–Schwarz thus transfers the vanishing tails to the
   actual sea. The argument on one fixed term of the diagonal
   series uses local axis symmetry after moving the cuts
   away, and the quadratic majorant allows the fixed range
   to increase afterwards.
3. The marked sign and inverse polynomials of
   [segments §1](overlap_edge_segments_dec23.md) are built of signed walks.
   The truncations have the same derivative range and norm.
   In [placements](overlap_edge_placements_dec23.md) and [endpoint cuts](overlap_repeated_endpoints_dec23.md)
   the conditional law used for a free bond in the pure
   calculation is periodic. Known signs multiply a whole
   path before the test is taken. A paired prefix cancels
   twice and a lone adjoint factor still has zero Haar mean.
   The argument uses the original path incidence, including
   coincident arguments. The unchanged local comparison is
   made *before* identifying the paired test positions.

**E07.1.** Use [the full insertion and its contacts](overlap_edge_defect_dec23.md)
and [the first Ward identity](overlap_edge_ward_dec23.md). Retain the weighted
force, the differentiated overlap cubic, the central defect
and the original complete one-surplus minors. For $k$ equations,
$l$ ordinary fields and the prescribed clovers, the bound
on the breaking on the stated test balls is
$C(g\mathbf1_{\{k=l+3\}}+a\beta^D)$, where $D$ is a
degree-dependent finite exponent. Only the all-hit cubic
needs the first term. In [the one-hit pole (2)–(4)](overlap_edge_pole_dec23.md)
the loop momentum integral is read on the infinite cover.
The negative mixed contraction gives the plane coefficient
$-2\gamma^p K_m(p)$ with $K_m(p)>(1-m)/18+m/14$.
The local subtraction stays in the Ward identity, with no
effect on separated tests.

**E08.1.** The antiunitary of [the two-breaking test](overlap_repeated_pole_dec23.md)
commutes with the signed shifts. The two crossed terms keep
their original signs. Thus the lower limit of the negative
$a^2$-scaled real part there is at least
$(2/81)\int f^2$ by $4K_m(p)^2/K(p,p;0)$.
Use the disjoint partial assignments and nested operations of
[the repeated prescription](overlap_repeated_prescription_dec23.md). At $r$ independent
breakings the [remainder (1)](overlap_repeated_bound_dec23.md) on the unit balls is
$$
 \epsilon_N g^{3r}\mathbf1_{\{k=Q+3r\}}+Ca\beta^D,\qquad
 \epsilon_N\longrightarrow0,\qquad M=32d'+8Q+32r+40 .
$$
Here $d'$ counts independent positions, $Q$ the spectator
gluino slots and $M$ the joint test order. The small coefficient
uses the projected diagonal estimate in item 2, including
the repeated three-hit terms.

**E10.1.** The [ordered lifts of the forces](overlap_edge_forces_dec23.md)
differentiate the action itself. The prefixes rotate the
Lie directions independently of the spin signs. For $r$
forces use the uncombined bound $C\beta^D b^{-\lceil r/2\rceil}$.
The leading sum is over perfect matchings, each pair supplying
$6\mathbf1_{e_i=e_j}(v_i,v_j)/(bg^2)$ in the given Lie
metric. The odd sum is empty and the error at every fixed
degree is $o((bg^2)^{-r/2})$ on the test ball. In
[the ordered Hessian (1)](overlap_edge_hessian_dec23.md) both link derivatives
retain the sign of each varied hop. The cancellation against
the product costs $C\beta^D b^{-2}\|h\|_{C^1}\|\Phi\|_\infty$
including coincident bonds, where $h$ is the terminal
multiplier and $\Phi$ the position test. This stronger
cancellation uses one derivative on $h$.

**E12.1.** The [fermion shift (2)–(4)](overlap_local_variation_dec23.md) has
two equal contributions on $\lambda^TC\Gamma\lambda/2$.
The sign of crossing the preceding equation cancels that
of the mixed contact, giving $-2K(p,p;0)$ with spin factor
$(\xi^T C\gamma^p\Gamma)_\delta$. Keep the
[composite breaking (2)](overlap_local_breaking_dec23.md) with $M=16d'+4Q+40$.
In [the first Ward balance (1)](overlap_local_ward_dec23.md) keep both
$-\Delta_B$ and $+\Delta_S$ on their indicated test profiles.
The full link and fermion variation acts on old contacts too.
The surviving tensor requires $k=Q+1$. These are the fixed
positive-window contacts.

## 3. E13.1 at all fixed current degrees

Apply [pressure §5](overlap_spin_pressure_dec25.md) to
[the low projection](overlap_current_products_low_dec23.md) and [the residue](overlap_current_products_residue_dec23.md).
There are two different estimates.

* For the **raw** product use the larger positive window
  $\beta^{-1/2}(1+\log\beta)^3\le m\le1$ on this geometry.
  For $2j'$ odd current slots with the original
  $a^{1/2}/g$ multiply the ordered product by $a^{3j'}$
  for the pole measurement only. The leading sum is over
  signed perfect matchings. Each pair contributes
  $24 I_m\mathcal P_{\mu\nu} C^{-1}$ on its diagonal,
  $\mathcal P_{\mu\nu}=\delta_{\mu\nu}1-\gamma_\mu\gamma_\nu/4$
  in the orthonormal frame, $I_m\ge I_0>1/14$. Use the
  actual $\mathbb E_m h$ for a general bounded gauge test
  $h$ and the transpose on the fields. At fixed links the
  product rule uses the same positive-mass matrix throughout.
  The finite moment estimates telescope by Hölder at each
  fixed degree. Fourier extension on the common chart costs
  eight derivatives per label, hence $16j'$ altogether.
  At zero mass the separate result is for the **joint
  Hermitian part** of the two-point matrix after applying
  $C$, without a raw all-pair rule at that mass.
* For the **extension** return to $\beta^{-1/4}\le m\le1$.
  Use [extension (1)–(6)](overlap_current_products_extension_dec23.md). In the polynomial
  $Q$ for $D_m$ take $\lceil\beta^2\rceil$ polarity terms.
  Take $\lceil\beta^3\rceil$ inverse terms with the initial
  minus, then skew-symmetrize to $P$. The signed truncation
  error is exponentially small in $\beta^2$, and
  $\|1-QQ^\dagger\|\le1-m^2/2$ eventually by the circle
  identity. The inverse tail with its fixed polynomial
  prefactor is bounded by $Ce^{-c\beta^2}$ since
  $\beta^3 m^2\ge\beta^{5/2}$. The reversed walks in
  $P$ have the same range $C\beta^5$. Thus
  $\|P+D_m^{-1}C^{-1}\|\le Ce^{-c'\beta^2}$.
  At fixed degree the error still beats any fixed power
  of $N^{-1}$ after placement.

For ordered current rows $M_i,M_j$ use
$-(a/g^2)M_i(x)P(x,y)M_j(y)^T$ times the Taylor jet
through order three of the joint test about their midpoint.
The outer minus subtracts the contraction. In each partial
matching the permutation is that of bringing the selected
odd slots to the front in order. A selected pair cannot
be an equation partner. Disjoint pairs commute and skewness
cancels reversal. Summing the two choices on a paired edge
therefore gives $1-T_{ij}$ with $T_{ij}$ the midpoint jet.
For $r$ paired edges the fourth-order remainders cost
$C(a\beta^5)^{4r}$ even at equal midpoints. All derivatives
precede restriction to the surviving diagonals.

For $c$ currents, $n$ explicit clovers, $k$ equations and
$l$ ordinary gluinos, suppose $q$ equations hit currents.
Set $p=l-k+q$ and $u=c-q-2r$ as in extension §3.
Each free ordinary slot supplies $a^{1/2}$ above its
placement cost. Each of the $u$ current partners of these
slots supplies another $a^{1/2}/g$. Each pair contributes
$a^{-4}a(a\beta^5)^4/g^2$. Thus (5) retains the bound
$$
 C\beta^D a^{p/2+u/2+r}\|h\|_\infty\|\Phi\|_{C^M},
 \qquad M=8(k+l+c+n+2)+4 .
$$
The remaining term requires $k=l+c$ and $n+c$ even.
Its partner permutation $\pi$ has sign
$(-1)^{k(k-1)/2}\operatorname{sgn}(\pi)$ with $-C^{-1}$
per mixed entry. The remaining clovers use $K(p,q;0)$
on plane labels and the prescribed terminal variables use
product Haar. This is exactly $\mathcal J_c$ of (4) there
times the Haar integral of $h$. In (6) take distinct colors
and distinct planes, and supports selecting the first
assignment. The nonzero matrix product retains the minus
sign and both positive diagonal clover variances. Partition
the selected edges into arbitrary sublists to see that the
same prescription is obtained in either nested order.
All cross jets vanish off their diagonals. This supplies the
local extension without a new stress normalization.
## 4. E14.1–E16.1

Use §§1–2 including the same signed $D_m$ and inverse
polynomial, all currents and equations, and the two ordered
return prescriptions in [limits §4](overlap_spin_limits_dec25.md).

* In [translation §§1–5](overlap_repeated_translation_dec23.md) the variations act also
  on the path prefixes. Both nearest-neighbor endpoint
  values of a link variation pair two spin sections. The
  extra derivative of the profile in
  [profiles (4)–(6)](overlap_repeated_profiles_dec23.md) thus has the sign of the
  original transported row. For a common return, differentiating
  the identified diagonal and integrating by parts in the
  independent vertex argument gives $-v\cdot\partial_X\Phi$
  and $-(\operatorname{div}v)\Phi$. The $q$ endpoint averages
  give $+(q/2)(\operatorname{div}v)\Phi$. The bilinear and
  four-slot measurements retain respectively
  $-\int f$ and $2\int f\operatorname{div}v$ for the choices
  there. Independent returns erase the first moment on
  the **single** marked slot. They need not erase the
  four-offset product of limits §4.
* For the odd bracket keep the genuine link bilinear and
  both differentiated profiles. The symmetric lift gives
  $\gamma(\partial_\rho v)/4$ in profiles §4, leaving
  precisely (8) there, the bare $m$ times the Dirac contact by
  the derivative $(1-m)\gamma_\rho/2$ of the kinetic
  symbol with the conventional factor of $\mathrm i$
  removed. Its norm tends to zero at $m=\beta^{-1/4}$.
  The opposite exponential profiles on the chosen box extend
  by smooth cutoffs to sections of the new spin bundle.
  They give the extra $3\Gamma$ for the asymmetric lift.
  The two choices are therefore still distinguished.
* Keep the ordered derivatives of [the Ward recursion](overlap_repeated_ward_dec23.md),
  also on the field-dependent tangents. In
  [the Hessian (1)](overlap_repeated_hessian_dec23.md) the $a^2$-scaled test with
  two equations has coefficient
  $\sum_{\substack{\mu\\\mathrm{axes}}}A_\mu L_\mu(v,u)$
  multiplying $\int f^2$, with $L_\mu$ the two squared
  spin entries there and $9/4+3m/4\le A_\mu\le3$.
  Reversal negates this leading coefficient. Real signs
  commute with the conjugate partner and do not change
  the local loop calculation. Use the
  [higher action blocks](overlap_repeated_blocks_dec23.md) with the same extra jets.
  In [the mixed identity (2)](overlap_repeated_joint_dec23.md) the variation of
  the transferred word contributes $-\delta W_n$, already
  required at $n=1$. Keep the residual slot correction,
  all variations of past coefficients and the original
  independent breaking sources. Test order
  $128(d'+Q+H+n+3r+1)$ pays the total difference order $H$,
  $n$ ordered responses and $r$ independent breaking labels
  as there. Taking sublists restricts this same construction.
  In particular the nonzero displaced test has not been
  equated to a continuum charge identity.

## 5. The partial finite and conditional statements

**E07.2.** At zero mass with $d$ centered rows of chirality
$t$ and ghost of chirality $-t$, the insertion of a further
row of chirality $t$ in [the one-ghost identity](one_susy_ghost_chiral_index_selection.md)
has just two possible lengths $d+1,d-1$ after the ordinary
Wick contractions. The kernel must be purely of this
chirality and the index a multiple of four. Thus
$\nu=t(d-1)$ at $d=4h+1$ and $\nu=t(d+1)$ at $d=4h+3$.
For the former the separated support conditions kill
every contraction and every varied link endpoint, including
the individual weighted collar terms. Use the resulting
integrated identity on each retained sector. For a matching
ghost the extra row instead has opposite chirality. Its
single contraction leaves $d-1$, giving zero at $4h+3$
without a separation hypothesis. This does not control the
allowed opposite-ghost $4h+3$ sector.

**E08.2.** Keep the entire [first-block quantum defect](complete_quantum_defect_local_expansion_dec09b.md)
on the strict intrinsic coarse domain. Only the fixed transition
signs commute with differentiation. Retain the full $X_{e,a}Q$
term for the signed coisometry in (1) of that proof, together
with the marked lifted response of
[blocking §§1–2](overlap_spin_blocking_dec25.md) and the
scalar-response cancellation. For the
operator selection use **all 1024 literal representatives**
and all 81 fine offsets separately. This spanning system
requires no invariant-axis reduction. Put the radius-two
patch on the actual torus, identify repeated links with
their order and sign, and compute its actual response rank.
Unit signs preserve the integer denominator and minor
bounds, including the 2500-link cap and polynomial degree
at most $12\cdot2500=30000$ after clearing denominators.
Use the full input through order 30001 as before. No
particular rank at a different character is assumed.
The quotient count of §1 supplies no all-scale remainder.

**E10.2.** With the full self-contact subtraction, the
[equation coefficient](physical_gluino_equation_contacts.md) uses $+C^{-1}$ in
left-source and $-C^{-1}$ in equation-first field order.
Before that subtraction on $N=32b$, $\beta=3\log N/\pi^2$,
the original real trace of $bQ_b DQ_b^*$ divided by the
terminal rank, in massless vacuum units, lies between
$(1-Ce^{-2V})b\delta^2/(1+\beta)$ and
$C(1+b\beta^{-1/4})$ with the fixed small-ball constant
$\delta$ there. The constant field comparison in
[the rough-row proof](rough_row_residual_small_ball.md)
is on the free cover. Put all four cuts on terminal cell
boundaries. Interior free sources use the same constant
there, the long-range tail retains its absolute bound,
and different cells use the actual projected paths. The
upper bound on the row energy uses unitarity across the
boundaries and the periodic energy law. This retains the
divergence of the raw contact and the need for the subtraction.

**E12.2 and E13.2.** In [the full Legendre contacts](full_amputated_susy_contacts_dec07.md)
the signs act on the paths and the variation differentiates
the same gauged paths. The inverse Jacobian bound
$2b/(b+1)$ is unchanged by the circle identity and the
full noise. Keep the fixed-classical-field gauge derivative,
absolute scalar and the nonlinear inverse exchange of
[the two-current identity](double_current_legendre_contacts_dec08.md). Its (3) has the two
fermionic endpoints before the remaining gluino and coefficient
$+4$ on the bosonic stress-shaped tensor. The exchange has
vanishing degrees zero and two **on the adjoint retained
coordinates with the specified singlet sources**. Its quartic
bound uses $6(2b/(b+1))^5\le192$ times the two third derivative
norms, with the same filtration. It is not a general closure
of the renormalized collision algebra.

**E14.2 and E16.2.** The even displacement uses a periodic
vector field on the gauge links and the signed covariant
difference on each fermion. In [the stress derivation](covariant_translation_stress_dec09.md)
the free derivative $\mathrm i\gamma_\mu/2$ is of the
continuous symbol at zero, without a finite momentum-zero
spinor. The global variation still has unit translation
coefficient. The gauge multiplier retains
$1/g^2+\int(X_1 f)^2\,dU/w(1)$ for the original collar
function $f$, and the Haar stress has coefficient $-3/16$
and identity-link value $-9\delta_{\mu\nu}/4$. In
[the quadratic stress sources](../joint60_20261210/overlap/joint_quadratic_stress_sources.md) the signed lifted
resolvents have the same bounds at every repeated even
coefficient. In particular the symmetrized two-mark trace
keeps the factor $-1/4$. The
[finite contact forest](../joint60_20261210/finite_contact_forest_extension.md) has the same conditional
scalar and connected bound on its strict simultaneous gas
domain, with the actual shifted insertions before integration.
All smooth, support and radius restrictions on those
descendants remain in force.
**E15.2.** The [mixed chiral bracket](mixed_susy_ghost_chiral_bracket_hierarchy.md) on $d$
rows of chirality $t$ retains support at $\nu=td$ for
$d=0\bmod4$ and $\nu=t(d-2)$ for $d=2\bmod4$. For
[the temporal test](temporal_bracket_chiral_mass_profiles.md) take opposite ghosts
constant on the representatives with the four spin
transitions. Their vector and the even site parameter in
the spatial-link gauge variation are periodic. Keep $2k+1$
centered masses $M(x)-3$ of common chirality, time-independent
profiles with pairwise spatial edge distance greater than
two, and the smooth site-gauge-invariant spatial spectator.
The gauge variation either annihilates this spectator or
multiplies the zero undivided $4k+2$-row reading. On a
varied mass, replacement terms of the same degree vanish
and offsite cross contractions miss the support. Only the
two base endpoints in [the clover trace](charged_clover_trace_and_mass_bracket.md)
enter the diagonal. Each lifted ghost sign at an endpoint
pairs with its gluino sign. The resulting trace at fixed
spatial site still sums to
$$
 \frac34
 \sum_{\substack{i=1,2,3\\\mathrm{spatial\ axes}}}
 \sum_{\substack{x_4\\\mathrm{periodic\ fine\ times}}}
       (1-T_4^{-1})(1+T_i^{-1})W_{i4}(x)=0
$$
by periodicity of the scalar plaquette trace $W_{i4}$.
This multiplies the remaining $4k$-row coefficient, including
its allowed saturated fields. The temporal difference is
skew for $CP_t$ and commutes with the profiles, and
$P_t\gamma_4 C^{-1}P_t^T=0$. Hence the same comparison
holds before any bounded external gauge test.

For the converse at six rows the
[charge-one seed](thermal_charge_one.md) still has a flat
cylinder with antiperiodic time. The length of a spinor
is periodic on the whole torus. The temporal Fourier and
scalar Poincaré estimates there thus exclude one kernel
chirality by the same Weitzenböck estimate. The other
has dimension four by the unchanged index.
[The smooth comparison](smooth_thermal_singular_values.md)
uses local frames, now with all four constant transitions
in the sampled adjoint and Rellich argument. The next
scaled singular value is separated from zero and unique
continuation makes both nonnegative nonzero profile
compressions positive on the continuum kernel. They stay
positive on the fine kernels. Thus the [four-row density](chiral_bilinear_separation_law.md)
is positive on an open set by the gap and continuity.
For this implication no uniform probability lower bound
on that open set is needed. If the single varied mass
vanishes against every bounded external test, analyticity
of its contracted plaquette trace and elementary face
orthogonality give $(1+T_i)(1-T_4)f=0$ in all three
spatial directions. The alternating difference vanishes
at a site outside the support and hence everywhere.
This proves the stated finite-grid converse only.

## 6. E09, E11 and F01–F10

Two short-distance limits in the [current calibration](../joint65_20261211/graded_1212/ward/README.md)
must still be distinguished.

1. On the running massless cubes with $N=32\cdot3^j$ and
   $\beta=4\log N/K_0$ use [pressure §5](overlap_spin_pressure_dec25.md)
   at the new allowed $K_0$ for the local loop and energy
   laws. The periodic curl covariance gives $\kappa=3I_0$
   in the notation of that calibration and residue (1).
   Averaging the six-plane matrix with an arbitrary bounded
   spectator and the given nondegenerate transformation
   test yields $M_{\mu p}=\gamma^p\gamma_\mu$ in the specified
   ansatz. This does not fix all improvement terms. In
   [the short-distance law](../joint65_20261211/graded_1212/tangent.md) the filter
   $[1-(1-D^\dagger D)^\ell]\lambda$ uses the actual signed
   $D$. One bare row and two uncapped curvatures $F/g$ are
   allowed. First take $N$ to infinity at fixed sites, paths,
   caps and $\ell$. Every fixed polynomial approximation
   then fits on the lift and all tails have the original
   norm bounds. Remove the other caps and send $\ell$ to
   infinity. Only then take the dilation $R$ to infinity
   at separated positions. No two unfiltered low legs have
   been estimated by this order.
2. In the [central-holonomy calculation](../joint65_20261211/graded_1212/ward/central_holonomies.md) first send
   $g$ to zero on each fixed even cube, $N\ge4$, with the
   undivided unfiltered words. In the
   [coefficient of the logarithm](../joint65_20261211/graded_1212/ward/coefficient.md) replace $p(1)$
   by the four-sign Pfaffian at identity. The scalar
   $\det'\Delta$ stays periodic. All sixteen central
   choices have identical adjoint hops including spin signs.
   The slice dimension, radial integral, normalized mixture
   over the constant curvature variable and factor
   $g^{9V-3}\log(1/g)$ after the common gauge constant
   are unchanged. At fixed $N$ the new free Pfaffian is
   strictly positive. In the removal of the torus all
   spin components use the odd mesh and $|p|\ge2\pi/N$.
   Shell counts still bound the singular symbol by the
   corresponding integrable majorant. Apply only the
   stated adjoint or center-insensitive reduction before
   the subsequent dilation. Both chiralities of the
   separated ultraviolet identities survive in these
   two respective limits.

In [the charge construction](../joint65_20261211/graded_1212/operators.md) on that positive
short-distance space the infinite-volume covariance and
current matrices just obtained are the inputs. Keep the
global color singlets, all sectors and the positive-energy
graph domains. For the spatial cutoff $\chi$, time profile
$h$ of integral one and $T=b^\alpha$, take $1/2<\alpha<1$.
At $\alpha=1$ the multiplier is
$\int h(u)\chi(u\widehat p)\,du$ with $\widehat p=p/|p|$.
For profile independence retain the condition $\chi=1$ on
the ball of radius $\sup_{u\in\operatorname{supp}h}|u|$.
The threshold $T=\sqrt b$ is not included. The same
momentum estimates, doubled resolvent adjoint proof,
graph convergence for finite words, flux, time and boost
bounds apply on these domains. The maximal limiting
domains use the full graded conversion sum.

In [the ultraviolet algebra](../joint65_20261211/graded_1212/algebra/README.md) the commutators
act on the curl and spinor generators and their specified
products. The mixed bracket gives $-4v\cdot\partial$ on
curvature after the potential gradient cancels. Its
magnitude **four** differs from the required **two** in
F08. The same-chirality zero and vacuum annihilation are
in this ultraviolet vacuum sector alone. In the temporal
mixed bracket on [spatial links](mixed_ghost_spatial_plaquette_translation.md)
the simultaneous site gauge term cancels. In the
[chiral square (1)–(5)](chiral_ghost_square_plaquette.md)
the periodic $L_{x\mu}^2$ depends on direction. Straight
runs telescope, while at the corner of the indicated
plaquette the two odd components give
$$
 Q_\xi^2\operatorname{Tr}P
      =\frac{g^2}{4}\theta_1\theta_2\sin(t/2).
$$
The zero after integration against a gauge-only spectator
uses the color-diagonal skew contact. With two equation
rows the color-contracted reading in (5) is instead
$(g^2/4)\langle\sin^2\theta_P\rangle_0$. By
[pressure §5](overlap_spin_pressure_dec25.md), uniform
integrability of the scaled plaquette deficit and
$g^2=4/\beta$ give its limit after multiplication by $\beta^2$,
$$
 \lim\beta\langle 2(1-\cos\theta_P)-(1-\cos\theta_P)^2\rangle_0
    =2\cdot\frac34=\frac32.
$$

Finally the [original signed infrared estimate](../joint65_20261211/graded_1212/infrared/README.md)
uses $b\ge8$, time period even and at least $12b$, spatial
periods at least $8b$. Both compact current supports and
their reflected partners fit away from spatial cuts.
Real signs do not affect the exponential conjugation,
path range or empty interval, and the spin reflection still
uses the temporal transition. At mass zero the window
$|\theta|\le(\log b)^2/b$ of the original unitary remains
to be tested. Retain the lower-degree cofactor price for
higher words and the separate positive condition
$mb/\log b\to\infty$. These estimates do not identify
a soft interacting charge, its physical domain or its
action on a positive-energy vacuum. All ten F entries and
the residual E entries remain partial.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
