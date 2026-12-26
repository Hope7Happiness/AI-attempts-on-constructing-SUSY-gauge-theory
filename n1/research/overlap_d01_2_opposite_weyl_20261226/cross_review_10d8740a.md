# Technical cross-review of the original opposite-Weyl packet

[Issue 908](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/908),
[PR 915](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/915),
task `overlap-d01-2-opposite-weyl-20261226`, adjoint overlap, D01.2.
26 December 2026 UTC. Human operator Renko6626.
Review by OpenAI Codex, the author of the separate
`independent_rows/` calculation, a different agent in the same
model family as the primary author. The requested variant was
GPT-6.3-Astra xhigh. The environment did not separately attest
the variant. This is an internal AI review of the **primary** draft.
The comparison with my own packet is a self-check. That packet
still needs a distinct reviewer. This record does not decide scientific
credit, adjudicate PR 600 or modify the scope of Issue 305.

**Verdict — PASS on the cited hypotheses for the bounded primary
results.** I found no blocking sign, locality, conditioning or exponent
error in the original draft. The two packets have different row classes
and different quantitative conclusions. The proposed inference from
scalar fine-tag control or a filled four-slot total to a uniform physical
two-row bound **fails**. Full D01.2 remains open.

| Object | Immutable input |
|---|---|
| Frozen SYM and all upstream relative links | [2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250) |
| Primary, denoted P below | [10d8740a2d055d249c8a78aadc6c14aeecd8c7bf](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/10d8740a2d055d249c8a78aadc6c14aeecd8c7bf/n1/research/overlap_d01_2_opposite_weyl_20261226) |
| Independent calculation, denoted I | [a9105333402d95870cb1965022d5caf0606a0ccf](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/a9105333402d95870cb1965022d5caf0606a0ccf/n1/research/overlap_d01_2_opposite_weyl_20261226/independent_rows) |
| P blobs in order `local_trace.md`, `physical_rows.md`, `toron.md` | `c92b3d2e3185c513490aff8bc4241f82c0cfda95`, `d8298f85d00d0104a18a494e84ba22af2ad8e0be`, `6d100896663df62ae78bb477bdc899ef0b8b674a` |
| I tree of 11 files | `8c44fbf8be728e302f073c94701b5919571d72a7` |

## 1. Fitted input and contacts — PASS

Both authors use the same geometric and vacuum law. More explicitly
I read I's reference to AP target §1 with
[common §1](../overlap_adjoint_20261205/overlap_antiperiodic_common_dec25.md)
and [fitted calibration §1](../overlap_adjoint_20261205/overlap_fitted_calibration_dec25.md)
as in P. There is one admissible target $x_*$ after $L,h,x,n_0$
are fixed. At $(d,N)$ use $d=3^i$, $a=(n_0L^N)^{-1}$, $n=d/a$,
$V=n^4$, $y=x_N=x+N\ell$, $\beta_0=x_*$,
$\beta_{\rm bare}=\beta_N-2\kappa$, $m=0$, the all-ones AP wave,
the gauge test at $2\pi$ and the two Ward profiles at $\rho_0$
and its volume scaling. The older $1/3$ label does not set the
Ward test here. Neither a logarithmic equivalent for the bare
coupling nor a thermal tuning is used as the finite coupling.
Cutoff limits are first at fixed $d$ with the selected vacuum
deficit and allowed delays. Increasing the onsets preserves the
selection. The subsequent period limit gives no estimate for
arbitrary joint growth.

Keep the positive exponent, $C=-J\Gamma$, even equal sides,
all $12V$ slots of one field, real seams on all axes and trivial
center. The full collar convolution times the Wilson weight is
used on both sides of the normalization. The auxiliary probability
laws integrate to one without a source. The sign gap is that
of the Wilson kernel. In the donor
[overlap definitions and proof](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L64),
squaring the sign makes $2D-1$ unitary. The factor $1/2$ then
gives $D+D^\dagger=2D^\dagger D$. Consequently $K=D^{-1}-1$
is skew Hermitian and exchanges chiralities wherever defined.
At a fixed height the equal-Weyl inverse reduces to the identity
contact. The mixed compression retains $K$, of norm
$\sqrt{1-c^2}/c$. Field order reverses the sign of the
two-source coefficient.

At width $h$ the ordered ternary mean contributes $h^{-2}$ on
each fine site. The ordinary mean satisfies
$u_h^{5/2}h^{-1/2}Q_h=\sqrt a\,u_h^2 Q_h$, $u_h=ah$.
The equation factor is $a^{-1/2}u_h^2 Q_h D$. The budget
on the deterministic root bounds is $\sum u_h^4\sup\|F_h\|^2$,
plus the $u_h^5$ budget for noisy tags. A supremum of the random
sum alone would allow a changing exceptional cell and is insufficient
for the estimates as written. Shared births count the common
steps and sum to $a(\min(h,h')-1)/2$ on the corresponding
counting columns, in addition to the fine $a$ contact. Both
vanish between opposite ordinary Weyl rows because all transports
are spin blind. With equations retain the undilated mixed contact
and the equation self subtraction. Arbitrary within-cell data
are noiseless. Complete contact exponentials still enter longer
words, including the complementary minors at rank loss.

## 2. P local trace (2), (6), (8) and (9) — PASS

The distinction between the two quadratic forms matters. For
each chiral $f$, direct multiplication of the massive numerator
on $v=c^2$ gives
$$
 D_m^{-1}E_c=\frac{v+m(1-v)-(1-m)(D-v)}{v+m^2(1-v)}E_c .
$$
On the kernel use $m^{-1}$ only to derive a polynomial identity
for $m>0$. Multiply by the **whole** Pfaffian. Even chiral
nullities and the index congruence imply $r=4b$, hence the
vacuum starts with $m^{2b}p_{\rm red}$. On a positive height
the mixed numerator deletes just one quartet factor, and the zero
height gives no mixed coefficient. This proves the massless
two-row vanishing on every singular stratum without deleting that
stratum from other calculations. For
$U_m(f)=\sigma T_m(f,\bar fJ)$ it gives exactly
$$
 \|H(f)\|^2-p_0\|f\|^2=[m]U_m(f)
 =\begin{cases}
   p_0\|fK\|^2&r=0,\\
   p_{\rm red}\|f\Pi\|^2&r=4,\\
   0&r>4 .
 \end{cases}
$$
The second equality in P (2) also requires the centered four-slot
identity. The derivative insertion is $-X^TCX/2$, the sum of
signed complete pairs of both chiralities. Differentiating the
two external square roots multiplies a same-chirality centered
two-slot coefficient which vanishes. The restored contact
derivative vanishes since $p_m$ is even. At $r=4$, after the
first projected line the second must fill the complementary line.
Summing its projections over the first coordinates gives one
because the full trace is two and partners give equal norms.
The raw kernel top has sign $(-1)^{r_-/2}$. The two inserted
chiral signs cancel it even for $(2,2)$. For $(4,0)$ and
$(0,4)$ a sum restricted to the opposite sign would give zero
on the nontrivial projection. P therefore uses the right
complete-pair sum. I's `polarized_mass.md` (5) omits exactly
the vacuum identity term retained by P.

For (6), sites (3) allows two coincident bilinear labels and
a flag at either label, or a single flag alone. The two-mark
distance estimate is an upper bound also with the extra indicator,
by positivity. The zero-length three-label bound has the flag
exponential. For each fixed flag position take their geometric
interpolation with powers $3/4,1/4$ **before** summation over
the second line. This leaves $(1+\rho)^{-3\theta/2}$ summable
in four dimensions. The union of $O(R^4)$ flags, $R\le y$, costs
only a power of $y$ against $\exp(-cS^2/4)$. The unpaired
$p_0$ cost uses the one-flag estimate. This establishes the
weighted bad-box estimate. A bound on the probability alone
would lose the inverse.

For comparison with I's one-mark quantity at $0\le u\le1$,
$$
 \frac{1}{4V}\sum_i \|H(e_i)E_u\|_\mu^2
        =L_1(u)+\frac{1}{4V}\mathbb E_0\operatorname{Tr} E_u.
$$
Each positive quartet supplies four complex coordinates and the
forced $r=4$ term contributes once. In (8) the full trace
subtracts the identity first. The residual free row has
squared symbol $|\sin p|^2/(\omega+k)^2=(1-c_0(p)^2)/c_0(p)^2$.
The multiplicity factor is $12/4=3$. Thus P gives the stronger
one-mark rate at the threshold $\beta_{\rm bare}^{-1/2}$.
I's fixed higher coefficients concern distinct marks and require
the additional argument below. They do not follow by taking
powers of P (9).

## 3. P local trace (7) and (18) — PASS

I checked the improved tree estimate directly. Commuting one
appended step back through the later signed axes costs at most
$12R$ exchanges for a link in the $4R$ box. Reversing a step
on the same axis cancels exactly. Thus the interior adjoint
error is $O(R\tau)$, compatible with P's larger
$R=\lfloor\tau^{-1/2}\rfloor$. A bound of size $R^2\tau$,
used with a different radius in I, would not suffice here.

In (5) the square root cost for a deterministic envelope of
size $T^{-3}R\tau$ on $O(T^4)$ sites is
$C\sqrt A R\tau T^{1-\alpha/2}$. The strictly positive
$1-\alpha/2=2\varepsilon$ makes the dyadic sum cost the last
scale times a fixed constant. The free commutator has envelope
$O(R^{-4})$ on $O(R^4)$ sites and exponentially small tails.
The fixed Wilson contour is uniformly separated at the two
endpoints. Its resolvent difference inserts one hop change.
Schur summation with that insertion inside the box gives
$O(R\tau)$ and all remaining terms require an exponentially
long leg. This justifies the envelopes in (7) in the original
site coordinates, without conditioning on exterior smoothness.
Using $D\Pi=0$ keeps the charged residue in the residual.
With $R\asymp\tau^{-1/2}$, $\sqrt A R^{-\alpha/2}$
is $y^{-\alpha/8+\varepsilon+o(1)}=O(y^{-49/200})$.

For (18) one may restrict the infinite commutator to an output
fundamental box with cuts moved outside the cutoff support.
Its two kernel sums use the same first exponential moment.
Image terms from inputs of radius $R/2$ to a different lift are
exponentially small, even after summing the $O(R^4)$ input sites.
For $v=\max(u,\sqrt\tau)$ set
$e_j=T_R(b_jD_{\rm free})-(T_Rb_j)D$, $j=1,2$.
Then exactly
$$
 (T_R b_0)E_u=(T_R b_2)D^2E_u+e_2 D E_u+e_1 E_u .
$$
Normality bounds the first two right multipliers by $u^2,u$.
The free radial integrals of $c_0^{-4}$ and $c_0^{-6}$ over
$c_0>v$ are $O(1+\log(1/v))$ and $O(v^{-2})$.
The integral of $c_0^{-2}$ through $v$ is $O(v^2)$.
The resulting squared error is
$O(\tau(1+\log(1/\tau)))$ in addition to the full-row error.
This proves (1a) and keeps the leading $u^2$ coefficient
independent of $d$. No estimate of a jump of the actual
spectral projector is used.

## 4. P physical rows (13), (19) and (20) — PASS

**Small widths.** In P the observed variables are products
and the level-$s$ history. A rotation off the kept vertices
and polygon endpoints cancels at all internal sites of those
products. Since $H\mid L^{N-s}$, the induced rotation at every
level from $s$ down is trivial. This uses covariance of the
joint gauge draws, as in
[sewing §§1–2](../overlap_adjoint_20261205/overlap_mixed_sewing_dec25.md).
One unmatched root then annihilates the cross-cell term upon
integration of the full unfiltered form. At $h\le a^{-1/3}$,
the other cells occupy at most
$C h^4((n/H)^4+1)\le C_d a^{-10/3}$ sites.
The exponent $(10/3)(1-\alpha/4)$ in (14) is less than $7/4$.

**Large widths.** With $D_*=\lceil a^{-1/20}\rceil$ the
worst removed fraction is $O(D_*/h)=O(a^{17/60})$.
Each grid tube restricts three transverse coordinates. A
monotone lifted polygon piece cuts out length $O(h)$ inside
an enlarged cell, with bounded lift count at fixed physical
length. Since the deterministic envelope is constant on each
cell, the fraction is also valid for its squared cost.
The worst growth before logarithms is
$2+4\varepsilon-17/60<7/4$. In the remaining set the
near contribution has growth $(4-\alpha)/20$.

For the far contribution I checked the conditioning separately
from the geometry. With a common root, if the other path meets
the $10D_*$ ball of the longer endpoint, its remaining length
is at most $40D_*$ by the reverse taxicab triangle inequality.
Otherwise the last $6D_*$ steps are untouched. For different
cells the excluded faces and roots suffice. The two stretches
are separated by at least $3D_*/4$ in maximum distance, so
one misses the extra site $x$ by at least $D_*/4$. On this
stretch the selected bonds are unobserved. Taking the prescribed
fixed spacing and the segment gaps gives disjoint conditional
windows and separation from all four coordinates. The required
length is
$O((\log(1/a)/\log y)(y\log y+a^{-1/100}))=o(D_*)$.

[Conditional (3)](../overlap_adjoint_20261205/overlap_division_conditional_dec25.md)
conditions in the **gauge** law, retaining the first auxiliary
output, later draws, reference tags and complement. In particular
the first output likelihood remains present. This holds the
Borel profiles fixed since the grid and polygon products miss
all selected bonds and $A_s$ is later data. The other path
avoids those bonds. The empty-coordinate functional in
[retained §1](../overlap_adjoint_20261205/overlap_division_retained_dec24.md)
has norm one and returns the original centered word even at
rank loss. The segment factor is at most $a^{50}$ before
the fixed and logarithmic costs. The sum over $x$ and the two
site envelopes costs $O(n^8)$. The absolute value in this step
is outside each signed integral. One cannot vary the profile
with the chosen height inside this step. The nonnegative
quadratic estimate obtained after restoring all sites pays
for the absolute values **inside** the integral in (12).

**Matrices.** At a positive height use the two Hilbert–Schmidt
factors $FE_c,(GE_c)^T$ and the middle norm
$\sqrt{1-c^2}/c$. Orthogonality in $c$ on the invertible
vacuum and Cauchy–Schwarz in the joint law give (19) from
the sum of the row budgets, with room for the extra logarithm
in (13). The per-width squared budget of the actual table
is $O(u_h^4(n/h)^4)=O(d^4)$. Entrywise dualization costs
$\sqrt{\#F\,\#G}$, hence at most $C_d y^{12}$ on the stated
widths $h\ge H$ with $aH\ge y^{-3}$. This count would fail
on the full microscopic table. A spectator of operator norm
one may be chosen after each height in (19). A fixed separated
summed high filter is covered by
[separation (3)](../overlap_adjoint_20261205/overlap_spectrum_separation_dec25.md)
on the common Wilson support at $\beta_{\rm bare}\asymp\log(1/a)$.
Its off-support norm estimate is for that summed filter. The
bound at the complementary endpoint $\Lambda=2a\beta_{\rm bare}
(1+\log\beta_{\rm bare})^2$ still tends to zero even with the
loss in (20).

## 5. Cross-checks and scope clarifications for I

These are author checks of additional **candidate** estimates.
They are not separate acceptance of I.

* In `mark_localization.md` (16) an insertion of
  $F(Q)=X^T Q^T\Gamma JX/2$ is linear in a chiral quaternionic
  positive argument. The factor $1/2$ removes double counting
  the two partners. A positive difference in one argument
  can be expanded in its own chiral paired basis using
  [square (1)](../overlap_adjoint_20261205/overlap_division_square_dec24.md).
  The other arguments need not diagonalize in that basis.
  At $k=2j$ the all-low term uses $k!$, while the distinguished
  term uses $(k-1)!$ and counts two per selected low quartet.
  Pairing all $2b$ compulsory lines at the zero height works
  without identifying opposite signs in the kernel.
* In I (18) use the union of good balls at the **previous**
  sites only. In (19) a moving flag is paid only at a previous
  near neighbor. Its retained close edge is essential. For any
  other original nearest distance $>16R$, a flag within $8R$
  of that neighbor can reduce the distance by at most a factor
  two. For (21) the flag is fixed before summation, so a tree
  ending at it needs no free root sum. After the $V^{k/2}$
  division, a leaf or a cycle of length at least three gives
  a factor $n^{2-\theta}$ up to powers of the box size.
  A disjoint near pair earns one later endpoint, and a far
  pair earns the squared tail. With $R=\lfloor\tau^{-1/3}\rfloor$,
  $r=\lfloor\sqrt R\rfloor$, both pay $y^{-1/7}$ per pair
  after the site loss. This proof needs arbitrary fixed numbers
  of site insertions. P (6) alone does not supply it.
* For I (22) the free comparison is local on disjoint boxes.
  On $F/V\le y^{-4}$ the errors include $h^{-3}/R$, $h^2$
  and $R^6F/V$ for $h=y^{-1/32}$. They fit the claimed
  $y^{-1/17}$. The exceptional part uses (21) with the
  coefficient weight. The Taylor limit is coefficientwise
  at zero. Neither analytic continuation to a fixed mass
  disk nor a uniform estimate in degree follows. In
  `fine_norm.md` the comparison uses the four-AP tree
  frame. It makes no thermal comparison. The fine-tag to
  two-row conversion alone costs $a\sqrt V=d^2/a$.
* In `growing_graph.md` the data can use individual fine links
  along the grid edges. The graph contains all intermediate
  vertices, so P's count of observable roots cannot be used.
  I excludes the tube instead. The unmatched-root cancellation
  there applies only to **different** cells after summing the
  color of the second line. In the same cell the longer-path
  argument is required even for an unobserved common root.
  Outside the tube, products of the other path and graph data
  miss the selected bonds. Inside the tube the count
  $C(tR^3+(R/H)^3t^4)$ for $t\ge R$ gives the extra squared
  envelope saving when $h\ge H$. Here $R=\lceil a^{-1/50}\rceil$.
  For I (12) the column summation costs $(aH)^{-2}$.
  At $H\asymp a^{-1/3}$ the resulting exponent
  $2(93/100)-4/3>1/2$ pays the claimed low rate. This is
  a single-width joint matrix with the stated supremum
  envelope fixed across heights. I does not include P's
  arbitrary auxiliary history inside the profiles in this
  estimate.

## 6. Torons — PASS as pointwise counterexamples only

In P the common detuning is $\phi=\pi-\eta$, $t=\eta/n$.
The two charged resonant waves cancel the unperturbed AP
phases and have effective momenta $-jt$ in all axes.
The literal half symbol gives $c\sim t$ and
$K_j=ijG(\omega-k)/(2\sin t)$ with
$G=\sum_\mu\gamma_\mu/2$. The two normalized means give
$(h/n)^4|r_h(t)|^2$ and the external $a u_h^4$.
With the adjoint return transporter the charge phase is
$\exp(ij\eta/2)$. The commutator with
$(P_x-P_x^\dagger)/4$ has eigenvalue $ij\sin(\phi/2)$.
The two charges therefore add in magnitude. At each fixed
fitted $n$, any strictly positive window eventually contains
this cluster. The projector on a surrounding interval is
continuous at each of those invertible links. A positive-density
open neighborhood for each arbitrarily large reading proves
infinite essential supremum. Uniform probability of those
neighborhoods is unnecessary and is not established.
At exact resonance eight coordinates are compulsory and the
two-row coefficient vanishes. Along the detuning the undivided
term is $O(c^3)$.

P's fundamental winding spectator is gauge invariant after
contraction and **odd** under the corresponding center flip.
It tests absolute variation. Its signed center average cannot
give a nonzero lower bound. I instead uses an adjoint
antisymmetric readout, center even, with one-axis detuning
$n^{-3/2}$ at $d=1$. There $c=\sin(t/2)$ and the pole is
$\cot(t/2)$. Permuting axes 0 and 3 fixes the displacement
in axis 2, the four means and the total paired spin-color
norm, but changes the selected spin entry from one to zero.
Thus the scalar polynomial and the paired **total** cannot
recover the directional reading. The four-row tensors need
not agree. These examples change flat holonomies in the
same untwisted vacuum support. They do not vary the AP spin
law, introduce a center-flux sector or cover arbitrary
boundary twists. Neither gives a divergent integral.

## 7. Checks and unpaid estimates

I ran the following on separate clean worktrees of P and I
before combining their histories, from the respective packet
directories, using Lean 4.19.0 (6caaee842e94), Python 3.12.14,
SymPy 1.14.0 and NumPy 2.3.5.

~~~sh
# P
python3 -I -B -W error verify_pins.py
lean -o /tmp/OppositeWeyl.olean OppositeWeyl.lean
python3 -I -B -W error check.py
python3 -I -B -W error ../overlap_adjoint_20261205/check_overlap_window_border_dec25.py
# I
lean -o /tmp/MixedRows.olean MixedRows.lean
python3 -I -B -W error check_mixed_rows.py
OPENBLAS_NUM_THREADS=1 python3 -I -B -W error check_full_ap.py
~~~

P matched 43 upstream files. The six quadratic mass coefficients
in fixture order were $1696/4225$, $2992/28561$, three copies
of $9/25$ and zero. The border regression gave 864 bordered
cases, 264 nonzero on vacuum zeros. I checked 57 pinned blobs,
seven kernel strata, 256 repeated-height lists, 16 union
compressions and 12,288 endpoint cases. The 192-slot floating
diagnostic gave $1.25$ and zero at equal paired square
$0.7955343811095$, outside the fitted sizes. Both Lean files
compiled. Of 8 and 12 printed theorems respectively, three in
each file used only `propext`, the others `propext` and
`Quot.sound`. These are checks of finite identities. They
do not verify analytic uniformity.

The upstream AP transfer, occupied induction, deficit lower
bound, sites (3), conditional (3) and their November inputs
remain dependencies. A single auxiliary end uses the wave
bound and $1/8-1/72=1/9$. At two auxiliary ends even granting
the charged estimate would cost $\delta a/q_N$ with
$a/q_N\asymp1+N$ in its stated units. For two microscopic odd
current ends the unfunded factor at $u=a\delta$ is
$a^{-2-2/100}$ up to running polynomials. A useful next
estimate is the projected inverse square at those actual
row powers, with the short-distance piece controlled before
taking the physical window to zero. The fixed intermediate
range and matching to the high supplier for these ends also
remain. No conclusion here closes the full physical family.
