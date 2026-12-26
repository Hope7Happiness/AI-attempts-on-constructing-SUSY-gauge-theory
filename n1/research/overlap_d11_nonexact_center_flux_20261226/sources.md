# Local physical readings and saturation

Use the same pins as [the pressure proof](pressure.md), in particular (3),
(12) and the [normalization convention](anchors.md). Here $a$ is the
physical spacing, $d=aN$ the physical side, $N=32\cdot3^i$ and
$a^{-1}=32\cdot3^j$. Use the pressure hypothesis on $\beta/\log N$,
and assume $a\to0$. All local estimates below hold within the following
geometries. Fix a compact lift in a tile of side $n=16\cdot3^{j+c_0}$
with a positive physical margin, for fixed sufficiently large $c_0$
and $i\ge j+c_0$. Use a common cut outside this tile's interior.
There are $(N/n)^4$ tiles, even in each direction. For fixed compact
support the onset may depend on the support. The sites assigned to
the charts can be translated on the original torus.

* **Ordered limit and a controlled delay.** First refine at any sufficiently
  large fixed $d$, then let $d\to\infty$. The same results apply along a
  diagonal with $d\to\infty$ and $d\le\beta^{1/3}$, after delaying refinement.
  The massless fitted family is [AP target §1](../overlap_adjoint_20261205/overlap_ap_target_dec25.md),
  $a=(n_0 L^k)^{-1}$, $d=3^l$, $m=0$, $\beta=\beta_k-2\kappa_{\rm collar}$
  from [trajectory (8)](../overlap_adjoint_20261205/overlap_occupied_trajectory_dec24.md).
  Keep the original allowed common target and actual depth- and
  period-dependent couplings of the **untwisted** fit at each $(k,l)$.
  Its bounds in §2 give $\beta\asymp k$ at large depth.
  [Spin limits §3](../overlap_adjoint_20261205/overlap_spin_limits_dec25.md)
  gives the original diagonal with $\beta/\log N\to 3/\pi^2$.
  For the extra delay, one may impose $d^3\le\beta$ while choosing depths
  at each listed side, retaining those logarithmic and finite-list onsets.
  We assert agreement with the iterated limit **on the readings proved here**.
  We do not assert that a previously chosen diagonal obeys the extra delay
  or that the twisted functional solves any calibration equations.
* **The faster massless D11 cubes.** Separately,
  $i=2j$, $d=3^j$, $m=0$, $\beta=3\log(1/a)/\pi^2$ as in
  [spin limits §5](../overlap_adjoint_20261205/overlap_spin_limits_dec25.md).
  Here $\beta/\log N\to3/(2\pi^2)$. Use the entropy estimate below.
  This geometry has no extra delay and does not use the fitted coupling.
* **Positive masses**, when mentioned, are separate finite readings in
  the parameter range of [clover target](../overlap_adjoint_20261205/overlap_clover_target_dec23.md)
  with the spin of [spin limits §§1–2](../overlap_adjoint_20261205/overlap_spin_limits_dec25.md).
  Keep its common allowed $\xi$ and
  $\beta=3\log(1/a)/\pi^2+\xi e^{-(32\cdot3^{2j})^8}$, in the ordered
  or delayed geometry. No massless assertion is deduced by exchanging
  a positive-mass limit and a cutoff limit.

## 1. From the extensive bound to a local tile

Use corrected plaquettes for intrinsic local observations. On the compact
lift with no background sheet they equal the literal plaquettes. In
another representative pull back the entire insertion, including any
fundamental spectator. For the canonical double-wrap field every internal
tile has trivial $B$. Put $P_{\rm op}$ equal to the pure open tile law,
with just the internal links and faces of that tile. Write $P$ for
$P^\natural_{B,m}$, $P_T$ for its internal marginal on one tile,
$\delta=\beta^{-1/60}$, $s=(1+\log\beta)^{33}\beta^{-3/2}$.

We claim for an internal event $F$ with
$P_{\rm op}(F)\le e^{-c n^4\delta^4}$ that
$$
 \begin{aligned}
 \operatorname{Ent}(P_T\mid P_{\rm op})&\le C n^4 s,\\
 P_T(F)&\le C(s+n^{-4})/\delta^4,\\
 P_T(F)&\le e^{-c' n^4\delta^4}\quad\text{if } d\le\beta^{1/3}.
 \end{aligned}                                                       \tag{13}
$$
Divide the weights by $e^\beta w(1)$ as in (5). For this proof let $Q$
be independent pure open tiles and independent Haar joining links.
The pure untwisted boundary-bin construction in (5) on this tiling
costs $C(1+\beta)V/n$, since all directions have an even tile count.
The pure bound of (3) then gives
$dP_{g,B}/dQ\le e^{CVs}$ pointwise by dropping crossing weights, since
$(1+\beta)/n=o(s)$. Thus (12) gives $\operatorname{Ent}(P\mid Q)\le CVs$.
By the chain rule this dominates the sum of the entropies of the
tile marginals relative to $P_{\rm op}$.

All internal tile marginals coincide after translation. In detail, move
each outgoing wrap cut to the translated position by taking the difference
of the two axis-cut one-cochains. It is the coboundary of the indicator
of the intervening strip. For the product of two cuts forming a sheet,
changing the first gives a coboundary of that strip times the second cut.
Its bond signs live on the second cut. Then change the second with signs
on the new first cut. If the translation is by whole tiles, all these
bonds are joining links. This works by addition for every period.
The AP seams move independently by site signs, preserving the Pfaffian
and its coefficients. Thus the entropy bound divides by the tile count.
For a general placement it suffices to center the chart and choose cuts
at tile boundaries from the start. The binary entropy inequality now
gives the second assertion. For the last apply Cauchy–Schwarz to (3)
and $dP_{g,B}/dQ$ on the single event. Its cost $CVs$ is
$o(n^4\delta^4)$ since $d^4s/\delta^4\le \ell^{33}\beta^{-1/10}$,
$\ell=1+\log\beta$. This proves (13).

## 2. A nondegenerate local matrix

Take the original six clovers $F_p$ of
[the current (1)](../overlap_adjoint_20261205/ward20_current_and_defect.md),
with $T_i=-i\sigma_i/2$, all four leaves per plane and $g^2=4/\beta$.
Let $Y=(F_p^i/g)_{i,p}$ and $P_{\rm pol}=(YY^T)^{-1/2}Y$, zero
at row rank loss. For a column $h_{I,p}$ of either type $I=Y,P_{\rm pol}$
write $v(x)=a^2 h_{I,p}(x)\otimes f(ax)$ in spin and color order, where
$f$ is a unit $C^1$ spinor profile on the fixed support. For two rows put
$$
 M_{ij}=v_i^T C^{-1}v_j,\qquad
 M^*_{ij}=G_{I_i I_j}\mathbf1_{p_i=p_j}
             \int f_i(X)^T C_{\rm spin}^{-1} f_j(X)\,d^4X .          \tag{14}
$$
Here $C$ includes the site and color identities. Write $u_\mu=4\sin^2(k_\mu/2)$,
and for a plane $\rho\sigma$ set
$$
 \kappa=\int_{[-\pi,\pi]^4}
  \cos^2(k_\rho/2)\cos^2(k_\sigma/2)
  \frac{u_\rho+u_\sigma}{\sum_\mu u_\mu}\frac{d^4k}{(2\pi)^4},
 \qquad
 G=\begin{pmatrix}
  3\kappa & \mathbb E\operatorname{tr}\sqrt{Y_GY_G^T}/6\\
  \mathbb E\operatorname{tr}\sqrt{Y_GY_G^T}/6 & 1/2
 \end{pmatrix},
$$
where $Y_G$ has eighteen independent $N(0,\kappa)$ entries.
In particular $\kappa>0$ and $\det G>0$ by strict Cauchy–Schwarz
(the Gaussian norm is nonconstant whereas the polar norm is fixed).
These are the actual clover factors, with no Hodge-star cross term.

The physical smeared matrix approaches (14) in each of the stated sectors.
$$
 \begin{array}{ll}
 \|M_{ij}-M^*_{ij}\|_{L^r(P)}\le C_r\delta
  & (1\le r<\infty,\ d\le\beta^{1/3}),\\
 \|M_{ij}-M^*_{ij}\|_{L^2(P)}\le C\delta
  & \text{also on the faster D11 cubes}.
 \end{array}                                                       \tag{15}
$$
For two polar columns the first bound also holds on the faster cubes
for each fixed $r$ with the right side replaced by
$C_r[\delta+((s+n^{-4})/\delta^4)^{1/r}]$.
All bounds are uniform over the stated unit profiles.

Here we import only the **pure open gauge** estimates of
[six planes §§1–3, (1)–(4)](../november_majorana_transfer_20261201/wilson_clover_planes_dec23.md).
Their proof includes the smooth collar divided by its identity value,
$n\asymp a^{-1}$, $L_0=\lfloor\beta^{1/12}\rfloor$, and costs
$O(n^4\ell/L_0)=o(n^4\delta^4)$ in comparing to Gaussian curls.
It needs no fermionic estimate on that other regulator.
Specifically, take $F$ to be their common exceptional set.
On its complement $\beta E_T\le C n^4$ for the internal Wilson deficit
sum $E_T$. The omitted sites and bad boxes cost $C n^4\delta^2$ in
the sum of $1+|Y|^2$ on the observation region. On good interiors
the sum of box volumes times the absolute discrepancies of the
column-product means from $G_{IJ}\mathbf1_{p=q}$ is $\le C n^4\delta$.
The polar definition is exactly theirs. Freeze the profiles in each
box at cost $CaL_0$ by the energy bound. Apply those mean estimates,
undo freezing and use quadrature. This gives (14) with pointwise
error $C\delta$ off $F$ and row norms $\le C$. It works identically
for any unit Lipschitz weight replacing the spin pairing. Everywhere
the norms are $\le C\sqrt\beta$, so the exponential bound in (13)
proves the first line. The polar bound follows by boundedness.

For the second line the crude $O(\beta)$ entry on the exceptional
set would be too expensive. Put $X=\beta E_T/n^4$.
By [the pure tile estimate §2](../overlap_adjoint_20261205/overlap_slice_gaussian_dec23.md),
$\log\mathbb E_{\rm op} e^{n^4 X/2}\le C n^4$.
This follows there by retaining half the action and the Gaussian
lower partition bound. Thus for $y$ beyond a fixed $C_1\ge1$,
$P_{\rm op}(X>y)\le e^{-n^4 y/4}$. Binary entropy from (13) gives
$P_T(X>y)\le C(s+n^{-4})/y$. Deterministically $X\le C\beta$.
By fixed leaf incidence, $|M_{ij}|,\|v_i\|^2\le C(1+X)$.
Using the bounded part $X\le C_1$ on $F$ and integrating the tail,
$$
 \mathbb E_P\big[\mathbf1_F(1+X)^2\big]
 \le C(s+n^{-4})(\delta^{-4}+\beta)=o(\delta^2).
$$
This proves (15) on the faster family. More generally the same
argument with $y^{r-1}$ shows convergence to zero of the error
in $L^r$ for $1\le r<5/2$. The factor $\beta^{r-1}s$ from the upper
tail explains this restriction. We do not infer arbitrary unbounded
moments from entropy.

## 3. Original source coefficients

Use odd sources on the left. With rows $v_i^T$ take the equations
$a^{-1/2}v_i^T D_m\lambda$ first, ordinary $a^{1/2}v_j^T\lambda$ second.
For the equation rows stack $F_i=a^{-1/2}v_i^T$. Multiply the ordered
source exponential by the original correction
$\exp(-\xi^T F D_m C^{-1}F^T\xi/2)$.
Write $\mathcal Z_m(U)$ for the resulting **undivided** polynomial.
Square completion at positive mass and polynomial continuation, as in
[series §1](../overlap_adjoint_20261205/overlap_thermal_rows_series_dec23.md),
give
$$
  \mathcal Z_m=e^{\xi^T M\eta}\mathcal Z_{{\rm ord},m} .
  \tag{16}
$$
For $m>0$ the ordinary skew matrix after factoring out $p_m$ is
$a V_o D_m^{-1} C^{-1}V_o^T$ with $V_o$ the ordinary row stack.
For arbitrary $m$ use the complementary products of
[bands §1, (2)](../overlap_adjoint_20261205/overlap_clover_bands_dec23.md).
Specifically for $CD_m=Q(\oplus_j s_j(m)J)Q^T$,
$J_{12}=-J_{21}=1$, the coefficient of $2r$ selected ordinary sources
is the sum over $r$ skew pairs $I$ of
$$
 (-a)^r\det Q\ \det(V_{\rm selected}\bar Q_I)
                           \prod_{j\notin I}s_j(m).
$$
Keep the common spectral splitting of $|D|$ and group terms with the
same list of selected singular values if recording those labels.
This includes every kernel direction in the selected columns whenever
the coefficient is nonzero at mass zero. There is no conditional inverse
at a vacuum zero. The sign for conversion of a degree $b$ source
coefficient to field order is $(-1)^{b(b-1)/2}$.

**Balanced response.** In degree $k$ equations and $k$ ordinary rows,
(16) is exactly $p_m$ times the corresponding part of $e^{\xi^T M\eta}$.
Extra equations vanish, as do odd total degrees. At $h=0,m=0$ divide
the integrated balanced coefficient by $Z_{B,0}$. At $h=1,m=0$ its
unadjusted value is zero. For the odd balanced comparison use
$[m]\mathcal Z_m$ divided after integration by $[m]Z_{B,m}$.
This operation differentiates **also** the prescribed equations
and contact subtraction with $m$ before setting $m=0$. Since $M$ is
independent of $m$ it leaves the same mixed exponential times
$p^\natural_0$. It is a coefficient reading of the external response.
It does not assert a nonzero constant term. At any positive mass use
the original $Z_{B,m}$ in that sector.

For these readings the limiting **field-order** functional without a
spectator, for equations first, is
$$
       (-1)^{k(k-1)/2}\det[-M^*_{ij}]_{1\le i,j\le k}.               \tag{17}
$$
On the ordered and delayed geometry the error is $O_{k,K}(\delta)$
for every fixed $k$ on support $K$. On the faster D11 cubes this bound
holds for $k=1,2$, and also for every fixed $k$ when all columns are
polar (use the bounded entries and their $L^1$ error).
With any measurable gauge spectator of modulus at most one the same
error holds after multiplying (17) by its **own sector's** expectation
under $P$. Thus the comparison concerns normalized local factors and does
not equate arbitrary gauge marginals. To prove it telescope the determinant
using (15), Hölder for products, and the deterministic bounds for the polar
columns. More generally use a joint $C^1$ test on the $2k$ positions,
with a fixed finite spin tensor. At each pairing restrict to its diagonal,
then replace the $k$ independent weighted site sums by integrals. For
each replacement the error as a functional on unit Lipschitz weights is
bounded by the same random majorant $C[\delta+(1+X)\mathbf1_F]$
from §2. Each remaining signed measure has total variation at most
$C(1+X)$, bounded uniformly for polar columns. This proves the same
estimates by telescoping and includes intersections of the diagonals.
Each pair has the original $a^4$ weight, so the limiting functional
has one physical Lebesgue measure per pair. For example the first
same-plane $Y,Y$ contact is $-3\kappa\int f^TC_{\rm spin}^{-1}g$,
nonzero for suitable profiles. This contact uses the positive-exponent
sign. A nonzero contact alone is no interaction test.

**Saturated odd response at zero mass.** For $h=1$ take *actual*
$[m^0]$ numerators, with scalar reference $Z^\natural_{B,0}$.
Let $P_0$ be the orthogonal kernel projection of $D$. Then
$$
 \begin{aligned}
 \int d\lambda\, e^{\lambda^T CD\lambda/2}\lambda\lambda^T
     &=-p^\natural_0 P_0 C^{-1},\\
 L_x=\tfrac12\lambda^T C\Pi_x\lambda,\qquad
 \int d\lambda\, e^{\lambda^T CD\lambda/2}L_x
     &=\tfrac12 p^\natural_0\operatorname{Tr}(\Pi_x P_0) .
 \end{aligned}                                                       \tag{18}
$$
Here $\Pi_x$ selects all twelve slots at $x$. For the first identity
take the constant term of $-p_mD_m^{-1}C^{-1}$ **at fixed links**, using
$mD_m^{-1}\to P_0$ by normality. The second is the skew contraction.
Fields with $q>2$ give zero in both identities and still contribute to
higher exterior coefficients. On the $p^\natural_0$ law the nonnegative
diagonal weights $\operatorname{Tr}(\Pi_xP_0)/2$ sum to one.
Signed translation and the compensating central changes imply that
their expectation is $1/V$ at every site. In particular the total
saturated insertion $\sum_xL_x$ integrates to exactly $[m]Z_{B,m}$.
The scalar mass derivative uses $C(1-D)$, which agrees on this kernel.

For a smooth physical compact test $\varphi$ fitting in the lift we obtain
$$
 \frac{d^4}{[m]Z_{B,m}}\int d\mu_B\!\int d\lambda\,
   e^{\lambda^T CD\lambda/2}\sum_x\varphi(ax)L_x
       =a^4\sum_x\varphi(ax)\ \longrightarrow\ \int\varphi(X)\,d^4X .
 \tag{19}
$$
The $d^4$ is displayed explicitly to convert a unit total mass on the
torus to a density per physical volume. Without it a bounded compact
insertion is $O_K(d^{-4})$ even with any bounded gauge spectator.
This is a saturation profile in coefficient units, with no fitted
condensate or renormalized scalar identification. On the ordered or
delayed geometry, (19) also factors against any fixed product of
the gauge entries $M_{ij}$ from (14), replacing them by $M^*_{ij}$
at error $O_{k,K,\varphi}(\delta)$. Indeed on $F^c$ the replacement
is pointwise, and (19) with $|\varphi|$ bounds its integral. On
$F$ the factor is bounded by $C d^4(1+\beta)^k$ before using the
exponential estimate (13). These extra factors are gauge functions.

For $k$ equations and $k+2$ ordinary rows the odd massless coefficient
has exactly one unpaired ordinary pair after (16). By (18) its
**source** block is $a p^\natural_0 V_o P_0 C^{-1} V_o^T$.
For fixed $k$ its integrated absolute value in coefficient units
is at most $C_{k,K} a$ on the delayed or ordered family, by the row
moments just proved. On either family a direct bound for the same
quantity is $C_{k,K} a(1+\beta)^{k+1}d^{-4}$. Indeed
$\|\Pi_K P_0\Pi_K\|\le\operatorname{Tr}(\Pi_K P_0)$ on the support sites,
whose trace has mean $\le C_K d^{-4}$ by (18). The same estimates allow
bounded gauge multipliers. No chirality restriction is needed here.
For $h=0$ a singular field has at least four slots, and the same-chirality
two-excess ordinary term on invertible fields costs only the contact
$a V_o C^{-1}V_o^T$ times $p_0$ since $D^{-1}-1$ flips chirality.
This last identity does not bound unrestricted opposite-Weyl propagation.

## 4. What can be removed in the full local source polynomial

This section uses only the **ordered or delayed geometry** and the local
$Y,P_{\rm pol}$ tags above. It retains both chiralities, all marked
singular values including zero and the full undivided polynomials.
Use the sum of absolute exterior coefficients with tag radii $r_i$
of total sum $\le R$, and total variation after grouping equal spectral
lists in (16). A mixed pairing has empty list. Denote this norm by
$\|\cdot\|_{r,\mathrm{var}}$ and for the zero-mass polynomial put
$\mathcal N_B(H)=(Z^\natural_{B,0})^{-1}
\int\|H\|_{r,\mathrm{var}}d\mu_B$.
This is a norm estimate on coefficient measures in the chosen units.
There is no division by a fieldwise mass coefficient.

Set $w=a\beta^{-1/40}$. In (16) retain in $\mathcal Z_{\rm low}$ all
ordinary lists consisting only of values $\le w$ of $|D|$, keeping the
whole mixed exponential. The error is relative to the retained norm.
$$
 \boxed{\mathcal N_B(\mathcal Z_0-\mathcal Z_{\rm low})
 \le C_{K,R}\beta^{-1/120}\mathcal N_B(\mathcal Z_{\rm low})
         +e^{-c n^4\delta^4}.}                                     \tag{20}
$$
In particular no elements of an exact kernel have been excluded from
the low term. The low and discarded lists are disjoint. The first term
on the right can be large, so this is not an absolute bound for a
saturated quartet or higher saturation.

Here are the transfer details for
[clover bands §§2–3](../overlap_adjoint_20261205/overlap_clover_bands_dec23.md).
On $F^c$ of §2 we have
$$
 \|v_i\|\le C_K,\qquad
 \|\mathbf1_{[0,t]}(|D|)\bar v_i\|\le C_K\delta,\qquad t=\beta^{-1/10}.
 \tag{21}
$$
The argument of [projection §2](../overlap_adjoint_20261205/overlap_clover_projection_dec23.md)
uses only the local estimates and the deterministic form bound.
For clarity, cut a unit vector in that band by the function increasing
from zero at sites with local maximum $W>t^2$ to one at distance
$\lceil1/t\rceil$, with $W$ as in [low-mode count (1)](../overlap_adjoint_20261205/plaquette_low_mode_count.md).
The commutator cost is $O(t)$ by summing the exponential row bounds
from the finite-range approximation with one distance factor, also in
columns. The form bound then gives total squared covariant differences
$O(t^2)$. The number of attenuated support sites is
$O(n^4/(\beta t^8))$ by the tile energy bound applied on the enlarged
support. There the adjoint chord squared is bounded by eight times the
corrected face deficit. The loss in the row pairing is
$O(\delta+\sqrt\ell/(\sqrt\beta t^4))=O(\delta)$ by clamping $Y$
at $C_1\sqrt\ell$ with the squared excess of planes (3) and dropping
bad boxes and omissions. On each good box the tree-frame links cost
$O(L_0^{5/2}/\sqrt\beta)$, and all spin and flux seams lie outside.
Box Poincaré as in [slice projection (4)](../overlap_adjoint_20261205/overlap_slice_projection_dec23.md)
therefore gives total counting-norm error
$C L_0(t+L_0^{5/2}/\sqrt\beta)\le C\delta$ for replacement by box
constants. The projection of the row on these constants costs
$O(\delta+aL_0)$ by planes (2) for the box means. These estimates
apply to every band vector, even a zero mode, and prove (21).

In the ordinary factor the higher lists exponentiate using
$a V_o P_\sigma D^+ C^{-1}V_o^T$ on each $\sigma>w$, where $D^+$
is the inverse on the orthogonal complement of the kernel and zero
on the kernel. This follows by splitting the skew basis
in (16) into its low and high blocks. By (21), after weighting each
high column by $\sqrt{a/\sigma}$ the squared row bound is
$$
       B^2\le C_K(a\delta^2/w+a/t)\le C'_K\beta^{-1/120}.
$$
For $2j$ ordinary labels the sum over absolute paired column
determinants is at most $(jB^2)^j/j!\le e^j B^{2j}$.
Indeed Hadamard costs half the sum of the squared lengths in each
pair, followed by the elementary symmetric bound using their total.
The exterior sum costs $R^{2j}/(2j)!$. Thus the nonempty high
exponential costs $\cosh(\sqrt e R B)-1\le C_R\beta^{-1/120}$.
Multiplication is submultiplicative also on spectral lists, proving
the first term in (20) on $F^c$.

On $F$ the complementary product in (16) is bounded by
$C_0(u)u^{-j}$ since every restored pair costs at most $1/u$.
The full row bound is $C_K\sqrt\beta$, and the mixed exponential
costs at most $\exp(C_{K,R}\beta)$ by its entrywise bound.
The same column estimate therefore costs at most
$C_0(u)\exp(C_{K,R}\beta)\cosh(C_{K,R}\sqrt a\,\beta)$.
By (5) and the untwisted clipped second moment at zero sea mass,
$$
 \frac{\int_F C_0(u)\,d\mu_B}{Z^\natural_{B,0}}
  \le e^{CVs} P_{\rm op}(F)^{1/2}
  \le e^{-c'n^4\delta^4}.
$$
Here (3) controls the denominator and §1 the pure density. This step
is needed on sets where $p^\natural_0$ might vanish. It absorbs the
entire exceptional cost and proves (20).

At the separate positive masses $w\le m\le1$ the same column proof
uses all slots, since $\sigma(m)\ge\max(m,\sigma)$. On $F^c$ it has
the same $B^2$ bound. On $F$ the growth is at most
$\exp(C_{K,R}(\beta+\beta^{41/80}))$ after division by the strictly
positive $p_m$, absorbed by (13). Telescoping the mixed exponential
on $F^c$ uses (14) and the common $O(\delta)$ entry errors. Hence
$$
  \frac1{Z_{B,m}}\int
       \|\mathcal Z_m-p_m e^{\xi^T M^*\eta}\|_{r,\mathrm{var}}d\mu_B
       \le C_{K,R}\beta^{-1/120}.                                  \tag{22}
$$
At exactly zero mass for the balanced part of §3 this argument
requires only the mixed exponential and gives $C_{K,R}\delta$ in
the corresponding coefficient units. Finite lists of any length
obey the same estimate. Countable summable lists follow by exhaustion,
with degree tails at most $2^{-b}$ times the bound at radius $2R$
beyond degree $b$. In (20) a tail estimate on the low term still
requires its own bound. No propagation theorem for unrestricted
massless excess is obtained by taking $m\downarrow0$ in (22).

## 5. Fundamental transports and changes by compact surfaces

On the **faster D11 cubes** take each of the 64 probabilities
$P^\natural_{B,0}$ separately. At finite side record the actual fundamental
$SU(2)$ transports between vertices on the nested physical grids, and
the bounded translated cylinder fields of
[four-space equations](../overlap_adjoint_20261205/four_space_balanced_equations.md).
Keep all prescribed coincidences at a base point as a single cylinder.
Choose a representative with the winding seams outside the fixed lift.
On any fixed compact subset this works eventually.

One common subsequence works for all sectors on these variables. Indeed
for each law take countably many anchored paths and a countable dense
dictionary on each finite list of traces. Their target space is a
countable product of compact groups and weak-star unit balls of
$L^\infty(\mathbb R^4)$ with separable predual. It is compact metrizable.
Use sequential compactness of probabilities and a finite diagonal over
sectors. This chooses limits, with no coupling between sectors required.
Composition, reversal, endpoint gauge covariance and subdivision pass by
continuity and countability. For independent translated base variables,
finite sums of tensor products of $L^1$ tests suffice by product-space
density and the original uniform bounds. To check translation invariance
on compact traced tests one may compensate any finite lattice translation
by moving sheets on bonds outside the support once the torus is large.
The gauge argument is the strip operation of §1. Approximate a fixed
translation by such translations, using continuity of translates in $L^1$.
Anchored readings are kept distinct from evaluation of a weak-star field
at a point.

For any prescribed compact dual three-chain with boundary surface on the
grids, change the background from $B$ to $B+d\lambda$ by its crossing
bond signs as in [compact surfaces](../overlap_adjoint_20261205/four_space_center_surfaces.md).
The exact finite change preserves $Z^\natural_{B,0}$ even at odd parity,
by coefficient extraction. The entire original polynomial is pulled back,
including (18). A disjoint anchored closed polygon acquires
$(-1)^{\operatorname{link}_2}$ eventually, and a translated one has the
same eventual sign off its collision set. The set is null since each
difference of a two-face and a segment has dimension at most three.
Bounded convergence on the test factor gives the identity in the
same selected limits. With the mixed contacts of §3 at their stated
degrees first replace the entries by (14) against the bounded spectator,
then use the same signed test. For translated surfaces or additional
independent variables the conclusion uses vanishing collision measure
in the surviving variables. No arbitrary coincident weak-star product
is inferred. This retains the global distinction between an exact change
inside a sector and a change of the six periods. It does not assign a
continuum probability to a winding sector or prove equality of the
anchored path laws.
