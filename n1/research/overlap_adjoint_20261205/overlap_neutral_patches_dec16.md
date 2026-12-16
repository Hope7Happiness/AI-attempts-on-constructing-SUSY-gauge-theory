# Charged massless words from marked neutral integrals

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, C14 and C18. Human operator Li Botao.
OpenAI Codex GPT-6 /root/topology, derivation and finite checks.
OpenAI Codex GPT-6 /root/sector_review contributed the neutral resolvent
comparison in §6. 16 December 2026. Input main
**26b129885a391399e506eb9781f6badb5f4d6e26**.

## 1. Statement for the original gauge law

Use the periodic fundamental links and spatial spin, antiperiodic time
spin, [smooth gauge collar](gauge_weight.md) $d\mu_\beta$, one complete
adjoint Majorana field with positive exponent and charge $C$,
$N=32b$, $b=3^i$, $V=N^4$. Choose $\beta=3\log N/\pi^2$ for this
estimate, without inferring trajectory matching. Use the original
thermal half overlap $D$, index $\nu=\operatorname{Tr}[\mathrm{chir}(1-D)]$,
[integer charge](nonabelian_center_index.md) $h=\nu/4$,
$x_b=2/(b+1)$ and [composed rows](uv20_exact_blocking.md) $Q_b$ of
rank $r=12\cdot32^4$. Write $A=D^*D$, $P=Q_b^*Q_b$ and $Z_0$ for the
massless vacuum integral. The [top density](terminal_normalization_equivalence.md) is
$$
 T_b=c_b^{r/2}\operatorname{Pf}\big(C[D+(bc_b)^{-1}P]\big),
 \qquad c_b=(1-b^{-1})/2 .
$$
Its bound also controls the absolute values of all ordered coordinate
words with a constant depending only on $r$, including bounded gauge
spectators of modulus at most one.

For $h\ne0$ take $k=|h|$, $\sigma=\operatorname{sign}h$. At $h=0$
take $k=0$ and either sign. For a nonnegative matrix $B$ commuting with
chirality use the full trace
$$
 G_\sigma(B)=\lim_{\epsilon\downarrow0}
 \exp\!\left(\tfrac14\operatorname{Tr}
 [(1-\sigma\,\mathrm{chir})\log(B+\epsilon 1)]\right).
$$
This is the square root of the determinant on chirality $-\sigma$.
It is monotone in positive matrix order by eigenvalue min–max.
The trace only evaluates an upper bound. All original physical rows
and the two chiralities remain present in $T_b$.

There are fixed disjoint translated buffers, in number between $cV$
and $CV$, with centers $z$. On each buffer let $B_z$ be the image
under insertion of charge $-\sigma$ of a fixed open tube of raw links
near identity, specified in §3. Put $L=\sum_z\mathbf1_{B_z}$.
For a set $J$ of centers define the diagonal multiplication operator
$$
 W_J(x)=\Lambda\sum_{z\in J}e^{-\kappa d_N(x,z)}1_{12}
$$
with periodic graph distance $d_N$ and fixed positive $\Lambda,\kappa$.
Define the following nonnegative test in the neutral sector, including
fields with accidental zeros,
$$
 H_{\sigma,k}=
 \frac{1}{Z_0}\int_{\nu=0}
 \sum_{|J|=k}\Big(\prod_{z\in J}\mathbf1_{B_z}\Big)
 G_\sigma(A+x_b^2P+W_J)\,d\mu_\beta .                            \tag{1}
$$
Use the empty set for $k=0$. No choice of a field with invertible
massless matrix is required. Each product of indicators may be averaged
over site gauge frames
since all other factors are invariant. The frame integrals in that
product factor by disjointness of the vertex buffers.

There is a fixed $\delta>0$ such that for $0\le k\le r/8$,
$$
 \boxed{\displaystyle
 \frac{1}{Z_0}\int_{\nu=4h}T_b\,d\mu_\beta
 \ \le\ C_k N^{-\delta k}H_{\sigma,k}+e^{-cV}.}                    \tag{2}
$$
For $k>r/8$ the left side vanishes. At $k=0$ the factor $C_0$ can
be taken one and the error zero. In (1) one may omit
$L>K V\beta^{-441/220}$ at an additional cost $e^{-V\beta^{-221/220}}$
for sufficiently large fixed $K$ and $N$. With the reflected pressure
estimate in this packet the cutoff and error can be taken as
$K V\beta^{-103/50}$ and $e^{-V\beta^{-53/50}}$, respectively.
Section 6 gives a second choice for $W_J$ with exponentially decaying
singular values, determined by the neutral Wilson matrix and the
geometry of the selected stencils.
These are unrestricted inequalities on the interacting law. The positive
power in (2) uses the running coefficient in $\beta$. It persists for
$\beta=(3/\pi^2+o(1))\log N$ with a smaller $\delta$.

The neutral bound $H_{\sigma,0}=O(1)$ together with
$H_{\sigma,k}=O(N^{\delta k})$ for the finitely many $k>0$ would
suffice. Neither estimate follows from (2). In particular (1) is a
**sum**, with its actual image multiplicities. Bounding it by the
number of all possible placements would consume the gain.

## 2. Retaining the physical average on the opposite chirality

The [November chiral construction](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63),
`Safe.polar_square`, `Safe.polar_star`, `WilsonFrame.overlap` and
`WilsonFrame.gw`, uses the sign of the gapped Hermitian Wilson matrix.
The sign squares to one and is self-adjoint by diagonalization.
Hence $2D-1$ is unitary, $D^*=\mathrm{chir}\,D\,\mathrm{chir}$,
$D$ is normal and $A=\operatorname{Re}D$ commutes with chirality.

First, on every field, including every zero stratum,
$$
             T_b\ \le\ x_b^{2k}G_\sigma(A+x_b^2P).                  \tag{3}
$$
Use the [full saturation identity (1)](profile_ordered_terminal_source.md).
Write $E$ for an orthonormal kernel frame respecting chirality, $q$ for
its dimension, $p_{\rm red}$ for the product of square roots of the
nonzero singular values of $D$. When $Q_bE$ is rank deficient the left
side vanishes. In particular the excess chirality has at most $r/2$
terminal coordinates, so $4k>r/2$ is impossible for a nonzero word.
Otherwise use $J_0$ for the orthogonal complement of the span of
$Q_bE$ in the terminal space and $K_0$ for $D^{-1}-1$ off the kernel,
extended by zero. The notation $+$ and $-$ below means $\sigma$
and $-\sigma$ respectively. The two kernel dimensions obey
$q_+-q_-=4k$, $q/2=q_-+2k$.

On the invertible part $K_0^*=-K_0$ and $K_0$ reverses chirality.
Its squared modulus is $A^+-1$ there, with $A^+$ denoting the
inverse off the kernel and zero on the kernel. On each eigenspace of
$A$ with $0<v<1$ the map $K_0$ therefore pairs the two chiralities
bijectively. Eigenvalue one contributes unit factors. Hence
$p_{\rm red}=\sqrt{\det' A_-}$, with the prime omitting zeros.
Let $R_\pm$ send a fine spinor of the indicated chirality through $Q_b$
to its coordinates in an orthonormal basis of $J_{0,\pm}$. Both are
contractions. The skew-Hermitian compression of $K_0$ has opposite
off-diagonal blocks $Y=R_+K_0 R_-^*$ and $-Y^*$. Each nonzero singular
value of $Y$ thus occurs twice in the compression. The cited identity
gives, since $c_b(1+(bc_b)^{-1})=(1+b^{-1})/2\le1$,
$$
 T_b\le p_{\rm red} x_b^{q/2}\sqrt{\det(E^*PE)}
                  \sqrt{\det(1+x_b^2Y^*Y)} .
$$
Here $Y^*Y\le R_- A_-^+ R_-^*$ and the positive-chirality factor
of $\det(E^*PE)$ is at most one. The exact remaining product is
$$
 \det(A_-+x_b^2 P_-)
 =\det' A_-\, x_b^{2q_-}\det(E_-^*P_- E_-)
              \det(1+x_b^2 R_- A_-^+ R_-^*).
$$
Indeed add $\epsilon 1$ to $A_-$, use the determinant lemma, and
split the resulting terminal determinant into the span of $Q_bE_-$
and its orthogonal complement. The leading $\epsilon^{-q_-}$ term
takes the kernel Gram determinant on that span times the displayed
complement determinant. It cancels the $\epsilon^{q_-}$ in the first
factor. This proves (3). Both the rank of the surviving physical
perturbation and its coefficient $x_b^2$ are unchanged.

## 3. A strictly sub-$2\pi^2$ fixed Wilson cost

Use $E_{\rm W}=\sum_p(1-\operatorname{Tr}U_p/2)$.
The [compact unit-charge family](thermal_charge_one.md) in a fixed
ball of the unit torus has size $\rho$. Use the unit quaternion norm
on the imaginary quaternion curvature, equal to the fundamental
operator norm. In the inner ball each of the six oriented plane
components (one orientation per plane) has magnitude
$2\rho^2/(|x|^2+\rho^2)^2$. This follows from the radial and
tangential formula there, since the map from the three orthonormal
self-dual directions to imaginary quaternions has equal singular
values and a unit simple plane has fixed self-dual length.
On the fixed cutoff annulus the curvature is at most $C\rho^2$.
Thus
$$
 \frac12\int\sum_{i<j}|F_{ij}|^2
 \le 12\rho^4\,2\pi^2\int_0^\infty
            \frac{r^3\,dr}{(r^2+\rho^2)^4}+C\rho^4
 =2\pi^2+C\rho^4.                                                  \tag{4}
$$

For a square of edge $a=1/n$ let $u=\int_{\rm square}|F_{ij}|$.
Its holonomy has geodesic distance at most $u$ from the identity.
Indeed in the square choose a frame by parallel transport first along
the bottom and then up the verticals. The vertical connection vanishes,
the bottom horizontal connection vanishes, and integrating the
curvature vertically bounds the norm of the top connection by that
vertical integral. The length of the top transport gives the claim.
For $u\le1$ the deficit therefore satisfies
$$
 1-\operatorname{Tr}U_p/2\le1-\cos u
 \le u^2/2-u^4/25
 \le \tfrac{a^2}{2}\int_{\rm square}|F_{ij}|^2-u^4/25 .           \tag{5}
$$
The middle bound uses $1/24-1/720>1/25$ in the alternating cosine
series. Average over a common grid offset uniform on $[0,a)^4$.
The sum of the first terms at the right of (5) averages to the
left side of (4), by tiling the two tangential coordinates and
averaging the two transverse ones. For every offset at least
$c(\rho/a)^4$ squares of a single orientation lie in the ball of
radius $\rho$ when $a/\rho$ is small, by counting base points inside
a cube of side $\rho/2$ centered there. Each has
$u\ge a^2/(2\rho^2)$. Consequently
$$
       \mathbb E_{\rm offset}E_{\rm W}
       \le 2\pi^2+C\rho^4-c(a/\rho)^4 < 2\pi^2
       \qquad(\rho=a^{2/3},\ a\text{ sufficiently small}).          \tag{6}
$$

Take $n=32\cdot3^j$ large. The
[fixed smooth index bridge](smooth_index_bridge.md), with its stated
external index input, is used only at one fixed small $\rho_0$ and
zero offset. For $a^{2/3}\le\rho\le\rho_0$ and every offset the
plaquette distances are at most $C(a/\rho)^2$. This tends uniformly
to zero, so the entire path stays inside the positive collar and
the Wilson sign gap. Frames at the finite vertex set can be continued
along any such path, and frame changes preserve the index. The
index therefore has absolute value four also at the favorable offset
in (6). Spatial reflection gives the opposite choice. Freeze this
single finite pattern at a sufficiently large $n$, in exterior flat
frames away from the seam.

The [index locality proof](local_charge_insertion.md) copies this
pattern to every sufficiently large period. Its truncation length
$\lceil C_1\log n\rceil$ fits the available free buffer, since the
support is in a fixed ball of diameter less than half a period.
The trace tail is bounded there by a constant times
$n^4(1+\lceil C_1\log n\rceil)(97/98)^{\lceil C_1\log n\rceil}$,
which can be made smaller than $1/8$. Then use the
[fixed blocked data construction](fixed_block_data_charge_insertion.md)
to put the pattern in tree frame on one fixed ternary cell.
This is a gauge change on the large lattice and preserves its energy.
Choose a new fixed buffer large enough for the changed stencil and
its index trace tail. Every translated multiplication along that
cell grid preserves $Q_b$ exactly for all sufficiently large $b$.

By the [cubical index inequality (1)](cubical_index_action.md)
the template costs at least $9\pi^2/5$. Choose a fixed upper price
$A_*<2\pi^2$ strictly above both template costs. On a sufficiently
small fixed open tube of raw links about identity in the buffer,
the left multiplication changes charge by the chosen sign, stays in
the positive collar and has
$$
           5\pi^2/3 < \Delta E_{\rm W} < A_* .
$$
This follows by continuity of the finitely many affected plaquettes
and of the truncated index difference with the two uniform tails
above. The affected collar factors have ratios bounded above and below
by fixed positive constants. All rank and distance constants may depend
on this one frozen template. Use a subarray of the translated cells
with disjoint buffers and positive limiting lower density. For each
center use $B_z$ as in §1. These constructions require no smoothness
of the exterior field.

## 4. Neutralization in the massless integral

Start at charge $h$ with $k$ eligible buffers $J$ and call the field
$U'$. Apply the opposite-sign multiplications there, obtaining $U$ of
charge zero. Each insertion still sees its eligible tube, since the
buffers are disjoint and the index comparison is uniform in the
exterior. For fixed $J$ the map preserves product Haar and
$$
   d\mu_\beta(U')\le C^k e^{k\beta A_*}d\mu_\beta(U),\qquad
   P(U')=P(U),\qquad A(U')\le A(U)+W_J .                           \tag{7}
$$
For the last assertion use $A=\operatorname{Re}D$. For one stencil
change at $z$ the sign difference has matrix blocks bounded by
$C\exp[-\kappa(d_N(x,z)+d_N(y,z))]$. Indeed the binomial expansion
in [the index locality proof](local_charge_insertion.md) has terms
of range $2l+1$ and norm at most $(97/98)^l$. A path contributing
to a difference must visit the changed stencil, so
$2l+1\ge d_N(x,z)+d_N(y,z)-C$. Summing gives the stated bound
with a smaller fixed exponent. Take Hermitian parts, apply
$2\|v_x\|\|v_y\|\le\|v_x\|^2+\|v_y\|^2$ in the quadratic form
and use $\sum_y e^{-\kappa d_N(y,z)}\le C_\kappa$. Addition over
the successive changes proves (7).

For clarity, the massless terminal density has an exponentially small
large-action tail in $Z_0$ units. Indeed $T_b\le1$ by singular-value
min–max for $D+tP$, $t=(bc_b)^{-1}$, using $\|D\|\le1$ on
$\ker P$ and $c_b(1+t)\le1$. Use the
[bare tail and pressure comparison](local_charge_insertion.md)
in its last section to discard $\beta E_{\rm W}>C_0 V$ with error
$e^{-cV}$ for a sufficiently large constant $C_0$.

On the remaining shell at least $cV$ disjoint buffers have all internal
faces arbitrarily close to the identity for a fixed prescribed tolerance
and all large $N$. Each failing buffer costs a fixed positive energy.
In a clean buffer axial tree gauge makes every internal link close
enough to identity for the tube by the bounded face words on that
fixed cube. Independent product Haar site changes reach the tube with
probability at least a fixed $p>0$. For each $k$-set of such clean
buffers the probability is at least $p^k$ by disjointness. The measure,
charge, shell and terminal density are gauge invariant. Averaging over
site frames shows that summing the shell integral with the eligibility
indicators over all $J$ dominates $c_k V^k$ times the unmarked shell
integral.

Apply (3) before each change of variables, then (7) and monotonicity
of $G_\sigma$. The image has every selected $B_z$, and dropping
the other restrictions enlarges the integral. After division by
$c_k V^k Z_0$ the resulting factor multiplying (1) is at most
$$
 C_k\left(\frac{x_b^2 e^{\beta A_*}}{V}\right)^k
 \le C'_k N^{-\delta k},\qquad
 \delta=6-3A_*/\pi^2>0,
$$
since $x_b=64/(N+32)$. This proves (2). This argument retains the
Wilson cost even though the variable change runs from the source
sector towards the vacuum sector. The two powers of $x_b$ per charge
in (3) are essential here.

## 5. A cutoff on image multiplicity under the actual integral

For the pure gauge probability $\mathbb P_{\rm g}$ the inverse
multiplications on any $d$ specified image buffers are injective,
save more than $5\pi^2/3$ in energy apiece and have bounded collar
ratios. Therefore
$$
 \mathbb P_{\rm g}(L\ge d)
 \le\mathbb E_{\rm g}\binom Ld
 \le\binom{CV}d (C e^{-5\pi^2\beta/3})^d
 \le (C'/N)^d .                                                     \tag{8}
$$
Here one may take $CV$ an integer upper bound on the number of
buffers. This is the [placement argument (3)](fixed_charge_placement_entropy.md)
on the retained-data array.

To pass (8) through (1), take $m=1/N$ and
$A_m=A+m^2(1-A)\ge m^2 1$. In the neutral sector
$G_\sigma(A_m)=p_m=\operatorname{Pf}(C[D+m(1-D)])$ by the
[chiral spectral pairing](spectral_mass.md) and the equal chiral
nullities. Thus
$$
 G_\sigma(A+x_b^2P+W_J)
 \le p_m\,\det(1+m^{-2}(x_b^2P+W_J))^{1/2}
 \le p_m\exp(C_{r,k}(1+\log N)^5).
$$
For the first inequality increase $A$ to $A_m$, factor the determinant,
exchange the two rectangular factors and use $A_m^{-1}\le m^{-2}1$.
Including both chiralities in the excess determinant only increases it.
The determinant of one plus a sum of positive matrices is bounded by
the product of their separate one-plus determinants, by the same
factorization. The $P$ term costs at most $(1+64^2)^{r/2}$.
For a single center sum
$6\log(1+N^2\Lambda e^{-\kappa d_N(x,z)})$ over sites.
Up to distance $4\kappa^{-1}\log N$ there are $O((1+\log N)^4)$
sites. Beyond it use $N^2e^{-\kappa d}\le e^{-\kappa d/2}$.

Put $s=\beta^{-221/220}$. The
[interacting pressure estimates in §§2–3](overlap_coefficient_laws_dec13.md)
give $Z_m/Z_0\le e^{CVs}$ and
$\mathbb E_{\rm g}[(Z_{\rm g}p_m/Z_m)^2]\le e^{CVs}$,
where $Z_{\rm g}$ integrates the original gauge weight alone.
By Cauchy–Schwarz, (8), and the bound $(CV)^k$ for the number of
terms, the part of (1) on $L\ge d$ is at most
$$
 (CV)^k\exp(C_{r,k}(1+\log N)^5+CVs)(C'/N)^{d/2}.
$$
Taking $d=\lfloor K V\beta^{-441/220}\rfloor+1$ with sufficiently
large fixed $K$ gives the asserted tail. The same proof works on
the stated running perturbation of $\beta$ with $N^{-1+o(1)}$ in (8).

For the sharper cutoff, apply the [reflected pressure bound (1)](overlap_reflected_pressure_dec16.md)
at zero mass and power two. Here $u=\beta^{-1}$ and $s=\beta^{-53/50}$.
In the neutral sector replace $A_m$ above by $\max(A,u^2 1)$ via
spectral calculus. Its $G_\sigma$ equals the clipped product $C_0(u)$
of that bound because each chirality contains half the multiplicity
of each squared singular value below one. It gives directly
$\mathbb E_{\rm g}[(Z_{\rm g} C_0(u)/Z_0)^2]\le e^{CVs}$.
The excess determinant proof now uses $u^{-2}$ in place of $m^{-2}$,
hence costs at most $\exp(C_{r,k}(1+\log\beta)^5)$.
Take $d=\lfloor K V s/\beta\rfloor+1$ in (8) and Cauchy–Schwarz.
The same exponent balance gives the sharper cutoff in §1.

## 6. A second positive matrix on the neutral histories

This variant uses the neutral field $U$ and the geometry of the
marked stencils. Let $H$ be the Wilson kernel there, $H'$ its value
on the field before inserting the opposite charges. The gap bounds
$H^2,(H')^2\ge1/2$ and the norm bound seven hold on both fields.
Use $S$ for the sites incident to changed links, $1_S$ for multiplication
by their indicator, and $\gamma=\mathrm{chir}$. Write
$$
 q_*=97/98,\qquad T_{2j}=q_*^{-j}(1-H^2/49)^j,\qquad
 T_{2j+1}=(H/7)T_{2j}.
$$
These matrices are self-adjoint contractions of range at most $2j+1$.
In (1)–(2) the diagonal $W_J$ may throughout be replaced by
$$
 \widehat W_J=C\sum_{j\ge0}q_*^j
 \sum_{l=2j}^{2j+1}
 (T_l 1_S T_l+\gamma T_l 1_S T_l\gamma).                             \tag{9}
$$
It commutes with chirality and transforms covariantly under gauge
changes on the neutral field. Each summand with fixed $j$ has rank
at most $48|S|$ and norm at most $4C q_*^j$. Truncation after $j$
therefore gives $s_i(\widehat W_J)\le C_k e^{-c_k i}$ for the
decreasing singular values at fixed $k>0$. It vanishes at $k=0$.
In particular $\log\det(1+u^{-2}\widehat W_J)\le C_k(1+|\log u|)^2$
by splitting the sum at a sufficiently large multiple of $1+|\log u|$
and bounding the tail by a geometric series. Also (9) is at most the
diagonal $W_J$ for suitable $\Lambda,\kappa$: each term before the
factor $Cq_*^j$ is bounded by four times the indicator of distance
at most $2j+1$ from $S$, by finite range and contractivity.

To prove (7) with (9), put $R_\pm=(H\pm it)^{-1}$ at $t\ge0$ and
define $R'_\pm$ using $H'$. The sign is
$\pi^{-1}\int_0^\infty(R_++R_-)\,dt$ by diagonalization. For
$\Delta=H'-H=1_S\Delta1_S$, the two resolvent identities give
$$
 R'_\pm-R_\pm=R_\pm(-\Delta+\Delta R'_\pm\Delta)R_\pm.
$$
The middle factor has bounded norm by the gap and is supported on
$S$ at both ends. The convergent series
$$
 R_\pm=\frac{H\mp it}{49+t^2}
       \sum_{j\ge0}\left(\frac{49}{49+t^2}\right)^j q_*^j T_{2j}
$$
and Cauchy–Schwarz with weights $q_*^j$ give
$$
 \|1_SR_\pm v\|^2\le\frac{C}{49+t^2}
 \sum_{j\ge0}q_*^j\sum_{l=2j}^{2j+1}\|1_ST_l v\|^2 .
$$
In the quadratic form of $\gamma(R'_\pm-R_\pm)$ use this bound on
$v$ and $\gamma v$, since $R_\pm^*=R_\mp$. Twice the product of
the two norms is at most the sum of their squares. Integration in
$t$, taking the Hermitian part and the half normalization prove
$A(U')\le A(U)+\widehat W_J$. Thus all the preceding estimates
apply also to the marked sum with (9), with power two in place of
five in the local logarithmic determinant costs.

This leaves the neutral determinants at smaller image multiplicity.
A pure gauge estimate of patch frequency alone does not bound their
correlation with small positive singular values or with exact kernels.
No normalization, convergence, supersymmetry or score gate is closed
by the reduction.

## Replay

Run `python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_neutral_patches_dec16.py`.
The finite checks exercise the chiral determinant inequality on rational
mixed frames, the zero strata, the strict cosine coefficient and the
balance of powers. The continuum index bridge and uniform estimates
above are analytic inputs or derivations, outside the finite check.
