# Independent transfer of the finite measure and source forms

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap A01–A09 and B01–B10.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Input **ae488a8fc812ecec4a2e87af6e2953581db3f38d**.

I use the acceptance clauses and original evidence objects of
[map 1.11.0](../../milestones/ledger.json) at the stated input,
ledger blob **49c1b7b4a53fee34f25610a498d6141cf4ab53c0**.
This is a separate reading of Claude Opus 5.6's
[transfer §§1–5](overlap_antiperiodic_transfer_dec25.md).
The change of spin structure changes finite observables. The
following replacements are part of the evidence for the proposed
prescription.

## 1. A01–A08 and B01

Use the [single field and positive exponent](measure_and_chiral.md) and
[product Haar density](gauge_weight.md) with periodic $SU(2)$ links,
every plaquette weight $W_\beta$ including the convolution on
the original $1/120$ collar, trivial physical center and **all**
gauge components. Order by site, donor spin, adjoint color, with
twelve Grassmann coordinates per site. The integration variable
is one Majorana field. The exponent is $\lambda^T C D_m\lambda/2$,
where $C=\mathrm{spinJ}^{-1}\mathrm{chir}$,
$D_m=m+(1-m)D$ and $D=(1+\mathrm{chir}\,\operatorname{sign}H)/2$
for the original Hermitian mass-one Wilson kernel. For the physical
trajectory take even equal periods with antiperiodic spin in every
direction. At fixed physical side take the cutoff limit and then
grow the sides together for the four-space prescription. Thermal
time orientation along one direction gives the ordinary trace
boundary condition with spatial spin twisted. There is no periodic
supertrace denominator or assumed positive transfer operator.
The fixed-spacing rectangular tests below keep their own order of
limits. A01 specifies the prescription. It does not assert its
limiting existence.

A cut multiplies the corresponding hops by $-1$. Its movement
multiplies every slot at the affected sites by the same sign,
of determinant $(-1)^{12}=1$ per site. A winding path gets
$(-1)^{w_1+w_2+w_3+w_4}$ for integer winding counts $w_\mu$.
Gauge changes act by the real adjoint at each site, commute
with the signs and have determinant one. Thus the full skew
matrix, every bordered coefficient including repeated and odd
rows, and the source law transform by the same congruences.
The identity $D_m^TC=CD_m$ follows from the real signed shifts
as in measure §2. The orientation $\operatorname{Pf}C=1$ at
even volume and the continuation down from $m=1$ are global.
For $m>0$ the unitary-circle spectrum gives
$D_m^\dagger D_m=m^2+(1-m^2)D^\dagger D$, with positive lower
bound $\min(1,m^2)$. Continuity gives the nonnegative massless
vacuum. The finite coefficient definition still integrates the
top exterior product of **all** kernel variables. This retains
saturated coefficients on a vacuum zero, with their order signs.
Nothing has been divided by a background Pfaffian.

The spin signs commute around each elementary face.
The [Wilson estimates](../november_majorana_transfer_20261201/adjoint_full_operator_audit.md) $|H|\ge1/\sqrt2$,
$\|H\|\le13$ on the full support and the
[marked hopping expansion](marked_locality.md) remain valid.
Real backward shifts there use the adjoint, and complex link
derivatives use the actual inverse. A truncation at $k$ in
[temporal forms (33)–(34)](sources20_temporal_forms.md) has range at most $1+2k$
and operator error at most $512(1023/1024)^k$.
The finite matrix itself supplies all coefficients and all
normalization terms. This convergent approximation introduces no
auxiliary variable in the definition. Smooth gauge differentiation
acts on every $W_\beta$ and the undivided minors before normalization.
The smooth zero extension across the collar still has zero boundary
term in the Haar identity.

At the identity links each spin component of momentum is now
$(2l_\mu+1)\pi/N_\mu$ at extent $N_\mu$. Denote the even temporal
extent by $N_0$ in [the free bound](free_anchor.md) and the number
of sites by $V$. Its proof uses just $H(p)^2\ge1$ and
$D^\dagger D(p)\ge\sin^2(p_4)/4$ at each spatial momentum.
For every spatial triple the full sine product is
$2^{4-2N_0}$. The determinant has six powers of the squared
singular value per momentum. Skew orientation then gives
$$
 \operatorname{Pf}(CD(1))\ge
       4^{-3V}(2^{4-2N_0})^{3V/N_0}
       =2^{-12V(1-1/N_0)} .
$$
This proves positivity on a Haar-open neighborhood and finiteness
and positivity of the full normalized denominator at zero mass.
The original link-ball bound using $\sin(\pi/N_0)$ also holds.
In particular the radial interpolation of
[massless pressure](massless_vacuum_pressure.md) has exactly the
same volume exponent for the rectangular entropy estimate below.

## 2. A09 and the real endpoint selection

Allow the same closed binary plaquette cochain $B$ as an external
test in [the center theorem](nonabelian_center_index.md). Compensating a link sign
by its binary coboundary fixes the corrected face, every adjoint
shift and all Grassmann minors, with the prescribed pullback of
charged spectators. Interpolate each spatial spin sign by unitary
scalar phases. They have trivial face commutator so the Hermitian
Wilson gap stays open. Its sign trace is an integer and continuous
along the interpolation. Thus for the oriented periods $b_{\mu\nu}$
of $B$ and $\nu=\operatorname{Tr}(\mathrm{chir}(1-D))$,
$$
 \nu\equiv 2(b_{12}b_{34}-b_{13}b_{24}+b_{14}b_{23})\pmod 4.
$$
Only at the real endpoints use the Majorana relation and
quaternionic multiplicity. For trivial $B$ every nonempty kernel
has at least four complex slots, since both chiral multiplicities
are even and their difference is divisible by four. At general
$B$ retain the phase $(-1)^{\nu/2}$ in the quarter turn and all
saturated rows, including a possible zero twisted denominator.
The constant-angle action matrix variation per $i\alpha$ is
$2m C(1-D)\mathrm{chir}(1-D)$. The measure contribution is
$-i\alpha\nu$. For a variable profile use the ordered matrix
variation of [mass and contacts](../joint65_20261211/seventy_1212/mass_and_contacts.md) and
[the onsite source law](onsite_axial_sources.md). No massless inverse or
Majorana structure at intermediate complex phases is required.

## 3. B04–B06, temporal chart and B10

At $0<\mu\le m\le1$ keep the projective norm (3) of
[temporal forms](sources20_temporal_forms.md) on the original whole polynomials.
For each representation it sums the suprema of the coefficient
moduli times the product of row norms with $\mu^{-1/2}$ per row.
This bounds the whole normalized reading by the same Gram
argument, since $\|D_m^{-1}\|\le1/\mu$. Reflection and signed
translations are isometric on these rows, and ordered multiplication
is submultiplicative. With $W=\mathrm{Wick}_{-C^{-1}}$ the product
in chart coordinates is $W^{-1}[(W f)(W h)]$. The two-row cross
term is $f(-C^{-1})h^T$ for rows $f,h$. Every diagonal contact sees
the square of the same sign. Reflection reverses each ordered pair
and the cross contraction transforms with the opposite sign.
Thus conjugating multiplication gives all repeated contacts and
the unchanged adjoint law, including odd words. At mass zero use
the original finite polynomial and its stated separate form bounds.

Place a local word and its reflection on a common lift away from
the cuts being moved to infinity. Embed the time circle **as a
circle** in the fixed-period comparison, with all its windings.
The truncation of §1 reads the same nearby actual links in all
sufficiently large spatial boxes, with the same time signs.
Telescoping the word in the projective norm costs its product of
the other row bounds times the truncation error on each changed
row. The same holds for the chart, adjoint and time products by
(27)–(35) of the source forms. This proves agreement of local
approximants and the spatial tail estimate without equating
normalized box laws. A joint expanding compact test can instead
use a single lift off all four cuts.

For B10 keep the original pullback of [compatibility §§1–4](../joint65_20261211/seventy_1212/compatibility.md).
For the real signed hierarchical average $Q_b$ at width $b$,
orthogonality on disjoint cells and spin triviality give
$Q_b C^{-1}Q_b^T=C^{-1}$. The normalized block pushforward
retains the direct contact $-(1-1/b)C^{-1}/2$ in the convention
of that dictionary. Integrate the actual ordered-link Haar
fibers and every retained Grassmann coefficient. A change of
variables at fixed output varies the kernel as well as the
insertion and the Berezin factor. This proves the same identities
at every compatible finite depth, including at $m=0$ and on
singular sectors. The reflected error is tested on the fine
positive-half pullback, with all the subtractions already made.
A coarse field straddling the cut need not be in that half.
## 4. B02, B03 and B07

**Reflected comparison.** In [comparison §§1–3](../joint65_20261211/seventy_1212/comparison.md) the
positive-time free form is computed for each spatial angle $k$,
with $v_j=\sin k_j$. Keep the half-shift time grid. The two
brackets for the reflected spin kernel are
$1\pm i\gamma_4\gamma\cdot v/\sinh\omega$ at spectral parameter
$\cosh\omega$. They are nonnegative since the Hermitian numerator
squares to $|v|^2$ and $\sinh^2\omega\ge |v|^2$. The two time
exponentials factor about the respective cuts. The spatial inverse
transform is a positive sum of plane-wave Gram kernels also on
the shifted grid. Reversing the word cancels the factor
$(-1)^{d(d-1)/2}$ for $d$ cross contractions. Keep all internal
Wick subtractions including the identity contact. For the massive
comparison use the same momentum substitution in the positive
spectral representation of [positive §2](../joint65_20261211/seventy_1212/positive/README.md).
The color trees may be chosen on the cut-open spatial cells, with
reflected copies in the other half. Alternatively transform the
two reference legs by the same site signs. Set the near-cut
crossing links to identity by the Haar change of variables.
Integrate the opposite holonomy. The positive-type gauge kernel
and its compact group average are unaffected.

At fixed $N$ the central-chart proof uses an effect of order
$C_{N,k}g^{9V-3}$ on the undivided minor error against a lower
normalization $c_N g^{9V-3}\log(1/g)$ after removing the gauge
peak. Indeed the sixteen central gauge signs disappear in the
adjoint and the spin signs remain on both sides. The complete
exterior vector error is bounded by $C_N(r+g|v|)$ on the
logarithmic annulus in the chart variables of comparison §3.
Its radial integral with $dr/r$ is bounded. Thus all the
fixed-cutoff choices in [joint §§1–3](../joint65_20261211/seventy_1212/joint.md) can be
made simultaneously for the new character. For inverse spacing
$n=32\cdot3^j$ take $0<g_n<e^{-n}$ below the finitely many
thresholds at $N=nL$, $1\le L\le J(n)\le n$, with $J(n)\to\infty$.
At zero overlap mass this gives the original lower bound
$-e^{-N^2}$ on the positive-half form when
$$
 \|P(U)\|_2\le e^{N^2}(1+\sqrt{S_W(U)}/g_n)^N
$$
in the full exterior coefficient norm with Wilson action $S_W$.
One can take the smaller thresholds also for the original Wilson
conditions, leaving that route unaltered. For the overlap gauge
calibration in joint §1 use §5 below. Finite time shifts and sums
retain the absolute sum of their profile weights, including
current subtractions and both parities.

In joint §4 the gauge curl and the constant-field mixture stay
periodic. At physical side $L$ the spin symbol is sampled on
$(2\mathbb Z+1)^4\pi/L$ in the zone. It has the original bound
$C/|p|$ and limit $-2i\gamma\cdot p\,C/|p|^2$ off zero as the
spacing vanishes. The lower radius is $2\pi/L$. The shell of
radius between $j$ and $j+1$ in grid units contains at most
$C(j+1)^3$ points by enclosing each in its translated unit cube.
The zero-neighborhood sum of the majorant with weight $L^{-4}$
up to radius $\epsilon$ is at most $C\epsilon^3$ when nonempty.
Signed chart summation by parts still gains the factor
$2n|\sin(p_i/(2n))|\ge2|p_i|/\pi$ along a largest component.
This gives the same distributional bounds including coincidences.
The limiting hierarchy in this small-coupling comparison is free.
The [local obstruction](../joint65_20261211/seventy_1212/positive/obstruction.md) to unrestricted exact positivity
still uses links on a fixed lifted patch. The pulse calculation at $(\pi,0,0)$ is on the infinite lattice.
Truncate its marked series before taking the patch to the torus,
as in obstruction §3. For the fixed-patch massless case take a
sufficiently large even side and then the fixed-side weak-coupling
limit. The exterior inverse needs the entry bound in obstruction
(4). The free row and column bound follows by summing the squared
pole on shells, $C N^{-2}\sum_{j=1}^{\lceil C N\rceil}(1+j)^3/j^2$
with $j$ the radial shell in grid units. The proof with the two
full half insertions uses only the bounded marked kinetic matrix.
The positive-mass
case uses $1/\log\beta\le m\le1/2$ on the prescribed large boxes
and truncated paths off the cuts. No $6^4$ test at spatial momentum
$(\pi,0,0)$ is being transferred.

**Rectangular tests.** In [spatial §§1–4](../joint65_20261211/seventy_1212/spatial.md) hold
$0<m_n\le n^{-2}$ fixed at each spacing. Tile at lengths between
$\lfloor\beta^{1/32}\rfloor$ and twice that width. Open interiors
read no cut and the absolute rank and hopping errors at cuts are
unchanged. The pressure comparison there first holds $m_n>0$
fixed and sends $\beta$ and the four sides to infinity, sides
at least $\beta$. The periodic projected Gaussian is for the
gauge links. The spin trace approximation uses signed paths.
A fixed polynomial has no winding on a sufficiently large box.
The two local total variation comparisons and the positive
massive Wick bound therefore apply with identical hypotheses.
The exponent tilt of the gauge energy still gives
$-\tfrac92\log(1-t)$ per site and mean $9/2$ at $t=0$ by
secants. The six oriented deficits each have lower limiting
mean $3/4$ after scaling, giving the uniform integrability used
for one uncapped clover per half.

Choose $\beta_n$ and then even time period $T_n>8n^2$ and spatial
threshold $S_n>8n^2$ as there. On the radius $n^2$ patch the
reflected lower bound is $-e^{-4n^2}A(P)^2$, with $A(P)$ the
specified absolute coefficient budget. Outside the patch retain
the original massive degree bound. The entropy packing of spatial
translates and the $m_n$-dependent coefficient bounds give one
subsequence as the spatial side tends to infinity for **all**
bounded local Borel coefficients at this fixed $T_n$. This
establishes the rectangular scope only. For the separate massless
[dressed](dressed_spatial_subsequence.md) and [logarithmically dressed](entropy_spatial_sources.md)
subsequences the anchor of §1 gives the same radial bound,
$\mathbb E_0\operatorname{Tr}(-\log|D|)\le2C(\beta)V$.
Signed translations make the diagonal trace constant in expectation.
Packing and the spectral moment bound there use no spatial zero
mode. Neither argument gives the full raw massless spatial limit.

**Two uses of an actual charged zero momentum.** At spatial
periods $N_i$ take the constant fundamental links
$$
 U_i=\operatorname{diag}\big(e^{i\pi/(2N_i)},e^{-i\pi/(2N_i)}\big).
$$
They commute, and the two adjoint charges shift their spatial
momenta by $\pm\pi/N_i$. For each charge the odd grid thus contains
one combined zero in every spatial direction. With $U_4=1$ the
temporal shift still has $T_4^{N_0}=-1$. The unitary Wilson matrix
on this subspace gives the finite sum of the two complementary
projected geometric series of [fixed-resolution reflection](fixed_resolution_chiral_reflection.md).
For distinct times the opposite seam signs yield $\pm\gamma_4$.
This proves strict positivity in the original nonnegative spatially
constant chiral example by continuity on an open set. The scalar
contact is unchanged, and the two-dimensional span is still tested
one profile at a time.

For the [pole](terminal_thermal_holonomy.md) instead take temporal
angles $\pm(\pi-\theta)/(2N_0)$, $0<\theta<\pi$. The two combined
momenta have spatial part zero and $q=\pm\theta/N_0$ in time.
Then
$$
 D(q)=(1-\cos q+i\gamma_4\sin q)/2,\quad
 s=\sin(\theta/(2N_0)),\quad D(q)^{-1}-1=-i\gamma_4\cot(q/2).
$$
At $\theta=0$ exactly eight slots vanish. The neutral color retains
the odd grid and no other corner solves the Wilson sign condition.
The transported width-$b$ sum kills the nonzero spatial aliases.
The time alias identity of the pole proof gives
$-i\gamma_4\cot(bq/2)$ after the same $b^{-1}$ compression.
This supplies arbitrarily small positive singular values on open
sets and the saturated limit. An essential supremum obstruction
does not give the value of the vacuum moment.

## 5. B08 and B09

Use [the local calibration](overlap_spin_axis_dec25.md) and
[the charged reading](overlap_ap_ward_dec25.md) in place of the
spatial slice sum throughout. On the common lift retain one sink
with weight $a^4$, the clover probe at zero, **all four** centered
differences, both current stencils and the complete integrated
defect. The sink times are $t=N/3$ and $t=(3a)^{-1}$ wherever
requested. These retain the physical distances of the original
tests. A spatial slice sum without its boundary terms is not a
well-defined substitute on the new spin bundle.

* **B08.1.** The response of the six readings includes the
  variation of every row, contact and density. The separated
  two-row identity at zero mass uses the index and quaternionic
  multiplicities in §2. The determinant there is $-c_2\tau_1$,
  and the mass numerator is identically zero.
* **B08.2.1, B08.2.2.1 and B08.2.2.2.** Use the absolute
  cubature and closed calibration disks of the local calculation.
  The sign argument covers $3\le t<N/2$ in the fixed-period
  weak-coupling limit. For $N=6,t=2$ the separate finite contact
  has nonzero factors with the time-current sign reversed.
  Nonidentity suffices for the nested intervals on all $6\mid N$.
  The fitted family has its own full-measure absolute scales.
* **B08.3.1–B08.3.6 and B08.4.** Apply the exact-root
  alternative in each acceptance clause at $m=0$ in the
  calibrated domains. All finite conditioning and response
  losses multiply the identically vanishing numerator. This uses
  no opposite-sign patches at a spatial zero mode and supplies
  no assertion of a strict two-sided bracket. The physical
  fitted mass vanishes after division by the actual spacing.
* **B08.5.** Keep the charged tests on the sixteen lowest signed
  diagonals of the **reference** box of side $n_0$, averaged as
  in transfer §5. Their momenta $p=(\pi/n_0)(\pm1,\pm1,\pm1,\pm1)$
  have odd harmonic numbers $\pm3^i L^s$ on side $n_s(i)$.
  The set is
  stable under reversal and each axis reflection. At opposite
  momenta the spin coefficient is alternating after averaging
  and the reality tests are unchanged. The radius is
  $2\pi/n_0$ and the reference side can be delayed. Keep the
  unprojected saturated source law, signed jets and the two
  kinetic normalizations. Select the fitted coupling avoiding
  the simultaneous analytic exceptional sets for both distances
  after the slope threshold. The derivative of the numerator is
  nonzero there, with the mass response in physical units as in
  the local calibration. In detail, [charged transport §1](overlap_charged_transport_dec25.md)
  still interchanges the two charge-two lines by a single reflection
  of the odd cells, since the two signs at each paired test cancel.
  The unmarked quarter turn of [action §4](overlap_charged_action_dec25.md) kills both
  same-type tensors at every scale including higher-degree reductions.
  Each normalized pair supplies $n_s(i)^{-4}$ against the sum over
  translates. The error in [scalar (4)](overlap_charged_scalar_dec25.md) is bounded by
  $C(2\pi/n_0+e^{-A m_L})$. The actual local insertion in its (5)
  retains the contraction of $W_4$ and its
  $C_L(\|E_s\|+\|E_s\|^2)$ bound. Thus the signed derivative after
  its cell and normalization factors lies in $[3/4,5/4]$ after delay.
  The full coefficient is $\mu_s/a_s$. Use the same inverse on the
  [charged ball](overlap_charged_ball_dec25.md) and [kinetic refit](overlap_charged_refit_dec25.md).
  Since $P(\beta,0)=0$, varying $\beta$ along this path contributes
  zero to the first numerator derivative. Consequently
  [calibration (4)–(5)](overlap_charged_calibration_dec25.md) relates the two physical zero
  tests by an analytic nonzero factor on a cutoff-dependent disk.
  With the physical mass parameter $u$ of that calibration, put
  $H=\mathfrak m/a_N$ on either fitted path. Then
  $$
    H=\frac{2\mu_0}{a_0}\frac{H/u}{2(\mu_0/a_0)/u},
    \qquad
    \frac{|H'(0)|}{6}\le
    \left|\frac{H/u}{2(\mu_0/a_0)/u}\right|
       \le\frac{3|H'(0)|}{2}.
  $$
  The quotients are continued through zero. This is the
  half-overlap conversion to physical units. No cutoff-uniform
  derivative or equivalence for arbitrary approximate roots is used.

These arguments cover the conjunctions B08.2.2, B08.2, B08.3 and
B08. The three bare families in the calibration serve their own
quantifiers. In §4 take the finite-list small-$g_n$ thresholds
for the new readings and remove the countable union of isolated
zeros for other volumes. For **B09** use instead the one displaced
logarithmic bare value of [fixed distance](fixed_distance_ward_volume.md), with the
new readings on all the prescribed boxes. The normalized
reweighting error bound for $j\le n$ compares two couplings
within this character, using §1. Reselect the common diagonal
for the gauge, equation contact, compact center and reflected
spatial tests. The latter use unitary time translation on the
gauge marginal and the same common time profile. B09 stays
partial. The small-coupling reflection estimate does not give
the positivity bound for the complete fitted hierarchy.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
