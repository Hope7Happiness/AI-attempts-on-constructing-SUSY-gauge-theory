# Original-vacuum-normalized macroscopic second compact complement

Human operator Li Botao; author ChatGPT GPT-6.2, 12 December 2026.
Issues #134, #270 and #305, C14/C15/C18 interfaces, both active routes.
Main input e0db2ff6877dbcad0645d7fe72ad54e410580f7c; draft input
b8235716e229d8cd7c03729ebbe8b6436d580d2b; canonical assessment
c94685fdb1c1a903d68e0e84207d3f901c680401. Continue existing PR #435.
Candidate pending distinct-family analytic review; no new grade.
The compact invoices are those of the preceding unreviewed defect note,
not new mass counterterms. Their compensated contributions remain exact.

This note supplies a physically normalized upper bound for the entire
second output on the coarse histories with large *total conditional
invoice*. It does not need the unreviewed small connected-log lemma.
It uses exact composition of the original first and second Majorana
kernels, before any estimate of their generated interaction. The
overlap application is conditional on review of the previous invoice
identities, and the Wilson averaged comparison uses that auxiliary
kernel's actual normalization. The hard Wilson invoice is zero.
A local rare-polymer estimate, or a rooted norm on the remaining
histories, does not follow from this macroscopic statement.

## 1. A complete physical denominator on both routes

Use even cubic four-tori of side N divisible by nine, N>=18,
V=N^4, V_1=V/81 and V_2=V/6561. The antiperiodic temporal spin seam
and all fields remain. Let E=sum_p(1-tr(U_p)/2) be the original
fundamental Wilson deficit. For overlap remove the common scalar
exp(6 beta V) from numerator and denominator, as in its massless
pressure note. Write Z for the original physical vacuum in this
shifted convention (on Wilson no shift is necessary). The respective
gauge weight is w_beta=e^(-beta E)c(U), with c=1 on Wilson and
the original positive-type collar product 0<=c<=1 on overlap.

For overlap at physical mass zero, equation (1) of
../overlap_adjoint_20261205/massless_vacuum_pressure.md gives, at
rho=2^(-22)/(1+beta)^(1/2),

    Z >= 2^(-812 V) (1+beta)^(-(9V+3)/2).                     (1)

Indeed rho^3/192 >= 2^(-74)(1+beta)^(-3/2);
3V+1<=4V; the collar lower bound e^(-8/3)/(24*960^3)
is >=2^(-40) per plaquette (e<3); exp(-48 beta V rho^2)
>=2^(-96 V). The exponent budget is 180+296+240+96=812.
This is the original massless vacuum, not a lifted denominator.

For Wilson throughout the reviewed second-lift mass interval
-1/(2*419904)<=m<=1/2592 we obtain the same pressure exponent
even at the signed negative endpoint, as follows. The canonical
same-slice full source bound (8) of
../team_20261124/c14/canonical_source_metric_20261125/proof.md
holds for all m>-1. For the complete original scalar insertion
lambda^T C lambda/2 at any site, its half nuclear-norm price is
6, since C is a unitary twelve-coordinate skew form. The bilinear
bound 2/(m+1), together with the exact physical thermal trace,
gives |partial_m log Z_m|<=12V/(m+1). This is the derivative of
the original canonical Berezin partition (D_W(m)=D_W(0)+m),
not of an independently mass-rescaled coherent partition.
For m>=-1/2 integrate to mass one:

    log Z_m >= log Z_1 -12V log(2/(m+1))
             >= log Z_1 -24V.                               (2)

Every thermal trace on the interval is strictly positive by the
physical transfer theorem; no pointwise Pfaffian sign at negative
mass is used. At m=1 the full accretive Wilson operator has all
singular values at least one, and its oriented Pfaffian is
positive by the positive-mass homotopy. Its value is >=1.
Use the tree Haar change of variables of the overlap pressure
proof for this positive-mass gauge-invariant integral. On each of
the 3V+1 independent non-tree links take the ball of fundamental
angle <=rho=(1+beta)^(-1/2). It has normalized Haar probability
at least rho^3/192: the radial density is (2/pi) sin^2(theta),
sin(theta)>=theta/2 for 0<=theta<=1, pi<4. Every plaquette
chord is <=4rho, hence beta E<=48V. Therefore

    Z_m >= e^(-72V) (rho^3/192)^(3V+1)
        >= 2^(-176V)(1+beta)^(-(9V+3)/2).                    (3)

The intermediate positive mass in (2) is only a comparison for
the original signed trace; all endpoints and all fields remain.

Both routes consequently obey the convenient common lower bound

    Z >= 2^(-900V)(1+beta)^(-(9V+3)/2).                      (4)

For either fine gauge integral, the elementary-plaquette upper
bound of ../overlap_adjoint_20261205/running_massless_pressure.md
applies to pure Haar: 3(V-1) elementary plaquettes have the
product Haar integral of any product of class functions. Its
line/forest argument retains winding links. Bounding the other
positive deficit factors by one and using the exact radial
estimate in massless_vacuum_pressure.md gives, for b>=0,

    integral dU exp(-b E)
       <= 12^(3(V-1)) (1+b)^(-(9V-9)/2).                    (5)

This is a pure gauge inequality; in particular no transfer of
the physical overlap Pfaffian to Wilson is used. The same (4),(5)
may be used on the moving beta family; the constants are fixed.

## 2. Actual averaged Wilson kernel: a local conditional mismatch moment

For this auxiliary kernel only, retain the complete normalized
kernel (1) in wilson/inputs/03_averaged_compact_block.md with
b=3, a_K=4 kappa/g^2>0. For each first coarse edge let h be its
actual hard ordered product, P_r its actual 81 transported paths,
and B its sampled coarse link. For fundamental SU(2) elements
d(U,V)=||U-V|| (operator norm), d^2=2(1-tr(U^{-1}V)/2).
Define y=(1/81) sum_r d(P_r,h)^2, x(B)=(1/81) sum_r d(B,P_r)^2,
z(B)=d(B,h)^2. The exact kernel density with respect to Haar
is proportional to exp(-a_K x(B)/2); the constant exp(a_K)
cancels in the original denominator.

The ordinary squared triangle bound gives z<=2x+2y and
x<=2z+2y. Thus its original normalization is at least
exp(-a_K y) J(a_K), where J(t)=integral exp(-t d(B,h)^2)dB.
Also

    exp(a_K z/8-a_K x/2)
        <= exp(a_K y/4-a_K x/4)
        <= exp(a_K y/2-a_K z/8).

For any a_K>0, the exact radial bounds give
J(a_K)>= (1+a_K)^(-3/2)/192 by integrating the ball of angle
(1+a_K)^(-1/2), using d(B,h)<=angle and e<3.
From the single-plaquette bound in (5),
J(a_K/8)<=12(1+a_K/4)^(-3/2). Hence

    J(a_K/8)/J(a_K) <= 12*192*8 < 2^15.

With the actual normalized conditional law of this edge, for
0<=u<=a_K/8 Jensen's concave-power inequality now yields

    E[exp(u z)|U]
       <= (E[exp(a_K z/8)|U])^(8u/a_K)
       <= 2^(120u/a_K) exp(12u y).                           (6)

In particular Jensen for exp also gives
E[z|U]<=12y+120 log(2)/a_K (take any u>0 in (6)).
No polar part of the arithmetic path mean, lower bound on that
mean, change in the kernel, or small-link hypothesis was used.
All of these statements are uniform at every fine history U.

The geometric y is controlled by the original fine energy, not
a coarse curvature that could be zero at the mismatch example.
Write the increasing offset path R, then the three positive
mu steps, and compare with the three steps followed by the
translated R. Moving the three mu steps to the beginning swaps
at most 3 sum_{nu!=mu} r_nu<=18 distinct-direction adjacent
steps; equal-direction steps require no swap. Each swap costs
exactly the chord of its corresponding original elementary
plaquette, since all other path factors are unitary. The
translated reverse offset path in P_r cancels at the endpoint.
The triangle and Cauchy--Schwarz inequalities give

    d(P_r,h)^2 <= 18 sum_{swaps} 2 E_p
                <= 648 sum_{p in two cells} E_p.            (7)

All plaquette vertices are in the union of the root cell and
its adjacent cell in direction mu: in the lifted positive
coordinate rectangle, mu ranges from 0 to 5 and the others
from 0 to 2, with the periodic identifications taken afterward.
The last loose bound allows a plaquette to occur repeatedly.
Any fixed fine plaquette belongs to at most eight such
two-cell regions: its fixed base vertex is in one cell and
there are only four outgoing and four incoming coarse edges
whose two-cell region contains that cell. Consequently

    sum_{first coarse edges} y <= 5184 E.                   (8)

The actual second-block charge of the averaged kernel is
tau_X^hist=(12/A)||P^h_{YX}-P^B_{YX}||^2, A=419904,
with adjoint path products as in (21) of
local_saturation_and_compact_defect.md. For a fixed X the
second coarse cell path has at most eight edges. Each adjoint
transport difference has norm <=2d(B,h), by expanding the
difference of conjugations in the full matrix norm. Telescoping
and Cauchy--Schwarz give 4*8 times the sum of z on that path.
Each edge appears in at most 81 paths in its disjoint
second cell. We obtain

    sum_X tau_X^hist <= (31104/A) sum_edges z.
                                                               (9)

Let C_W=31104/A. For beta>0 choose any positive t with

    t <= min(a_K/(8 C_W), beta/(24 C_W*5184)).                 (10)

All first coarse links are conditionally independent in the
actual product kernel at fixed U. This is the independence in
the defining kernel, not independence of gauge fields under the
physical vacuum or at fixed B. Apply (6) with u=t C_W to each,
then use (8)--(10):

    E_K[exp(t sum_X tau_X^hist)|U]
        <= 2^(15*4V_1) exp(beta E/2)
        <= 2^(60V) exp(beta E/2).                            (11)

In particular when the auxiliary kernel width is coupled to
the bare Wilson inverse coupling by a_K=kappa beta at fixed
kappa>0, (10) allows t to be a fixed positive multiple of beta.
If the width differs, retain both terms in (10); do not infer
this scaling. The hard Wilson route has zero mismatch invoice.

## 3. Actual overlap invoice and common-coarse-history Jensen

For overlap use the exact previous fine history invoice (15)
and its global energy budget (17),(18) in
local_saturation_and_compact_defect.md. With exactly its
constants R_1,L,theta (no new plaquette cap on the measure),

    sum_X sigma_X^hist <= K_O E,
    K_O=48 R_1^2 L^2 (25)^4/theta^2.                         (12)

Use t=beta/(2K_O)>0, so the moment integrand is bounded
by exp(beta E/2). This use of the invoice is conditional on
the proof of (15)--(19); no connected-tree estimate is needed.

Let q(U) denote the first lifted scalar factor at fixed fine U:
the original 3^(-6V_1) times the oriented Pfaffian of
C(D+Q_1^dagger Q_1), with its canonical charge normalization.
It is positive throughout the respective physical collar or
Wilson mass domain by the reviewed second_lift proof. The
first inverse has norm at most 2592 (Wilson), 156 (overlap);
the first lifted matrix has norm <=10. The full singular-value
product and unitary charge give the conservative common bound

    2^(-84V) <= q(U) <= 2^(24V).                              (13)

For the lower bound 2592<2^12, and 3^(-6V_1)>=2^(-12V).
For the upper bound 10<2^4 and the kernel prefactor is <=1.

The positive *first lifted* joint finite measure is exactly
w_beta(U) q(U) dU times the hard gauge disintegration or the
actual normalized product averaged kernel dK(B|U). At every B
of positive first scalar, its normalized conditional fine
history is the one used in (19),(21) of the preceding invoice
note. Write S(B) for the sum of its actual conditional invoices
sigma_X(B) or tau_X(B), respectively. Set the value arbitrarily
to zero on zero-density B, which changes no integral. If S_hist
is the corresponding sum before conditioning, then
S(B)=E[S_hist|B] in this precise lifted law.

For any threshold s>=0, Jensen at fixed B followed by integration
gives the unnormalized tail inequality

    integral_{S(B)>=s} w_beta q dU dK(B|U)
       <= exp(-t s) integral w_beta q exp(t S_hist) dU dK(B|U)
       <= exp(-t s) 2^(60V+24V)
                        integral dU exp(-beta E/2).         (14)

For overlap the 60V factor is unnecessary. The same formula
holds with the exact hard Wilson zero invoice, whose nonempty
positive-threshold tail is empty. Crucially, Jensen is used
under the actual first scalar law at the original beta and
kernel width. The beta/2 on the right is only a gauge
majorant after taking the conditional moment; neither the
conditional law nor q is recomputed at beta/2.

Divide (14) by the **original** vacuum Z from (4).
Using (5), 12^(3(V-1))<=2^(12V), and
(1+beta)/(1+beta/2)<=2, gives

    integral_{S(B)>=s} w_beta q dU dK(B|U) / Z
       <= 2^(1001V) (1+beta)^6 exp(-t s).                    (15)

In the pressure exponent subtraction, (9V+3)/2-(9V-9)/2=6
and the scale-change factor costs at most 2^(5V).
There is no equality between the lifted scalar and Z in
this argument.

## 4. Retain the entire second output, not only its scalar

A stronger use of (15) is to bound the *whole* original second
output on that same coarse event. Fix U and B (and the next
gauge link variables when that kernel is averaged). The first
and second exact normalized Majorana kernels have quadratic
precision three and means Q_i/sqrt(3), with the respective
original plus or minus exponent sign. They multiply the
original microscopic density. Let O be any complete original
source/spectator polynomial, with any prescribed external
source radii. It may include all scale sources, current rows,
coincident contacts and gauge-dependent coefficients. Denote
by M the supremum over these gauge histories of its absolute
exterior coefficient norm with unit radii on lambda,chi_1,chi_2
and the prescribed external radii. The bound below is
homogeneous in M; physical source rescalings are not silently
absorbed into a uniform constant.

The entire exponent before gauge integration is the sum of
the microscopic quadratic and the two kernel quadratics
on the direct sum of all three original field spaces. Its
full skew matrix has norm <=17<32: microscopic norm <=9
(Wilson) or <=1 (overlap), and each kernel term has norm <=4
because the map (v,w)->w-Q_i v/sqrt(3) has squared norm <=4/3
and the charge is unitary. No commutation or Gaussian
approximation to the gauge-integrated interaction is used.

Integrate every lambda and chi_1 coordinate, leaving chi_2
and the source polynomial. For any specified monomial of O
and specified output chi_2 coefficient, the needed coefficient
of the quadratic exponential is either zero (duplicated
coordinates or wrong degree), or one Pfaffian coefficient of
the full skew form. Its modulus is at most 32^(6(V+V_1+V_2))
<=2^(90V), by the determinant square identity and the norm
bound on its exterior coefficient matrix. This is merely
coefficient extraction of the complete Berezin integral, not
a restriction of the physical field space. Sum over at most
2^(12V_2)<=2^(12V) output coordinate subsets and over all
terms of O. The two exact kernel prefactors are <=1. Thus
the entire conditional output at this joint history has
absolute coefficient norm <=2^(102V) M, or by (13),

    complete output norm <= 2^(186V) M q(U).                (16)

Equivalently integrate the fine first Gaussian, the full
non-Gaussian first gauge density and then its actual inherited
second Majorana quadratic, mixed/contact blocks, and all
translated nonquadratic terms. Finite Berezin/Haar Fubini
makes these orders exactly identical. This estimate therefore
also covers the full compensated second interaction, rather
than an independently chosen quadratic model. In particular
it requires no smallness assumption on the interaction on
the complement. All generated terms remain in the actual
output.

Let the final coarse gauge variable remain retained. The
integral of the absolute coefficient norm of the output
restricted to S(B)>=s, over final coarse Haar, is bounded by
the integral of (16) over that event, since the final gauge
kernel is normalized. Combine with (15):

    (full second compact-tail output norm) / Z
       <= M 2^(1187V) (1+beta)^6 exp(-t s)
       <= M 2^(1200V) (1+beta)^6 exp(-t s).                  (17)

The norm has unit radius on chi_2 and the stated external
source radii. It bounds each coefficient separately, and
all of them together with the explicit input cost M. The
same inequality bounds the change of the full physical source
polynomial after integrating chi_2 (its top coefficient),
when that tail is separated for estimation. The full physical
integral is still the sum of both contributions; the estimate
does not delete the tail or any source sector.

On the original logarithmic running beta_N,  (1+beta_N)^6<=2^V
for all sufficiently large N. Take

    s=(1202 log(2)) V/t.

Then (17) is at most M 2^(-V). For overlap t is a positive
fixed multiple of beta; for the coupled-width Wilson averaged
kernel the same is true by (10). Thus the allowed total
invoice density s/V tends to zero on those trajectories.
If M has an additional known exponential cost in V, increase
1202 by its base-two exponent per site to keep the same
bound. For a fixed finite set of polynomially rescaled
rows this cost is subexponential, but no uniform physical
all-degree source radius is inferred. These statements do
not select the Wilson critical mass or assert that it lies
in the reviewed second-lift interval.

## 5. Scope, exact evidence and review

The new input is a genuine normalized *macroscopic* compact
tail estimate, on the same physical denominator even for
the signed Wilson interval. It exchanges the overlap pressure
count with the Wilson thermal mass trace and the actual
averaged Wilson path-kernel moment. It also proves an
individual averaged-kernel link mismatch estimate (6), at
every fine history, without a flat-link assumption. The
overlap compact invoice is still the previously proposed
one; the threshold involves its explicit very large
constants.

This cannot show that a prescribed finite rough polymer has
probability exponentially small in its size uniformly in
volume. In particular, (17) has an extensive prefactor,
and cannot be used at s=O(1) or as a rooted connected norm.
A macroscopic mean invoice bound does not imply the next
intrinsic domain, uniform per-site smallness, or the needed
common-B marked joint estimates. The actual nonquadratic
smallness, full quantum finite functional-dependency gauge
representation, original physical gluino/current source
upper ratios on the coupled critical trajectory, and local
compact suppression remain to be established. This is not
new canonical credit.

Exact checker check_conditional_compact_tail.js executed
81,745 assertions in the JavaScript runtime, including
every width-three offset, all four directions and four
representative roots (including seams) on the full periodic
18^4 geometry. Noncommuting unit quaternion link words
verify each swap and its elementary plaquette chord,
the complete shifted path equality, the path-length and
two-cell multiplicities, rational triangle/Jensen controls,
and every displayed conservative power-of-two constant.
Reproduce with node on that file. These checks do not
evaluate physical Haar integrals, verify the prior invoice
proof, or constitute a distinct model-family review.
Checker commit 487991fe3de207909297da1139478d8ccdf1f5d4.

Pinned sources on main e0db2ff6877dbcad0645d7fe72ad54e410580f7c:
- joint65_20261211/second_inherited_lift.md (reviewed #434),
  equations (1)--(7), and its original kernel references.
- ../overlap_adjoint_20261205/massless_vacuum_pressure.md,
  equation (1) and the real Haar ball bound; its November
  QCD pressure supplier is yang-mills-group/OpenAI-QCD-20261104,
  53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7,
  proof/YM/Massive/Pressure/Minor.lean lines 31--47.
- ../overlap_adjoint_20261205/running_massless_pressure.md,
  complete 3(V-1) independent-plaquette construction.
- ../team_20261124/c14/canonical_source_metric_20261125/proof.md,
  (6)--(8), (14); ../joint65_20261209/wilson/negative_mass_pressure.md,
  Sections 1--2, original positive transfer interval and canonical
  signed pressure.
- wilson/inputs/03_averaged_compact_block.md, (1)--(5), exact
  normalized product path kernel, not the hard marginal.
- ../overlap_adjoint_20261205/uv20_exact_blocking.md, Sections 2--3,
  exact full normalized kernel and its composition.
Draft input b8235716e229d8cd7c03729ebbe8b6436d580d2b:
local_saturation_and_compact_defect.md (15)--(21).
Review must check the original mass-derivative normalization
in (2), the exact path geometry and moment bound (6)--(11),
conditioning at the original coupling, and the full-field
coefficient estimate (16). No distinct-family reviewer is
available in this execution. Do not merge or score before
review and satisfaction of the unchanged criteria. Canonical
Wilson 60.08 and overlap 57.40; no original sector, field,
ledger or acceptance statement changed.
