# A coercive second lift of the actual inherited quadratic, with complete source contacts

Human operator: Li Botao. Author: ChatGPT GPT-6.2 (scheduled research
continuation), 11 December 2026. Input main:
9190bc865d835b542d7673c72288c693a22b77cb (merged PR #433).
Workstreams: Issues #134 and #305, C15, with C14/C18 normalization
interfaces. Scope: this new note and its exact checker under the existing
joint65_20261211 packet. No ownership or criterion changes.

**Accepted at the stated bounded scope by the [distinct internal AI analytic and scope review](reviews/second_inherited_lift_scope_review.md). No scoring change.** This supplies a
second lifted inverse for the actual inherited gauge-integrated quadratic
on the original hard-product Wilson route (all compact coarse fields in a
specified mass interval) and for the overlap route (a small intrinsic
coarse domain at mass zero). It also gives the complete next Gaussian
mixed/contact transport and a counterexample to a pointwise transfer of
the hard-product proof to the auxiliary averaged compact kernel. Neither
the physical source/vacuum ratio nor full next-input membership follows.

## 1. Inputs and scope

The hard-product gauge disintegration and normalized factor-three Majorana
kernel are those of the existing exact-blocking proofs [W] and [O]. Use
the original spin/color charge forms, all twelve Grassmann coordinates
per site, all original fine links, periodic spatial and antiperiodic
temporal fermion boundary conditions, and all original source tags.
No physical field is eliminated other than by the original full
Berezin integrations. The estimates below use the actual ordered
transports, not an alternate average.

Write Q_1 and Q_2 for the two successive original coisometries (called Q
in the single-step sources). Their arguments on the hard route are the
original fine links and their actual ordered coarse link products.
Their composition is the actual Q_9 of [W,O]; it has weight 1/81 on each
of the 6561 fine sites in a side-nine cell. Use fine periods divisible by
nine, with the original compatible thermal periods. D denotes D_W(m)
on the Wilson route and the full half-overlap D at m=0 on the overlap
route. The original first lifted and retained operators are
\[
 L=D+Q_1^\dagger Q_1,\quad G=L^{-1},\qquad
 D'=3(1-Q_1GQ_1^\dagger).
 \tag{1}
\]
This is the full charge-compatible retained Dirac operator, with the
factor three included. The signs of the two Majorana exponents remain
different, as in the original references.

The original first scalar integrand is positive: on Wilson it is the
oriented lifted Pfaffian times the Wilson factor, with the kernel
normalization; on overlap it is the positive lifted Pfaffian times
the original collar and Wilson factors. On Wilson we use
\[
 -\frac1{2\cdot419904}\le m\le\frac1{2592}.
 \tag{2}
\]
This lies inside the first-lift domain of [W]; it includes the previous
shrinking tube -1/(12N^4) <= m <= 1/2592 for N >= 36. No identification
of this mass interval with the critical Ward mass is made.
The reality and orientation in [W] are unchanged. The real part of the
first lift is strictly positive on (2), as also follows from the
cell bound below with side three in place of nine. Continuing m to
large positive mass therefore fixes the lifted sign by its positive
leading coefficient. The physical unlifted Wilson Pfaffian need not be
pointwise positive. On overlap the original first-lift bound and
positive orientation at mass zero are those of [O-gap].

## 2. An elementary full-field bound on the actual nested average

Put
\[
 A=2\cdot32\cdot9^4=419904,\qquad
 W=\frac12\sum_{\mu=0}^3(T_\mu-1)^\dagger(T_\mu-1).
 \tag{3}
\]
Here T_mu is the actual adjoint covariant forward shift, with the
original seam sign; W is the Wilson kinetic real part at zero mass.
These operators act on the entire fine spin/color/site space.

For a fine spinor f in one side-nine cell, let y_x be its transport to
the root by its actual two-stage forest path. Each such path first
traverses the ordered three-link coarse paths and then the original
fine path inside its side-three cell. It has length at most 32 and is
contained in the side-nine cell. The root spinor is f_root. The mean
is \bar y=9^{-4}\sum_x y_x. By unitarity of the transports and
the exact variance identity,
\[
 \sum_x\|f_x\|^2-\|(Q_9 f)_{\rm cell}\|^2
 =\sum_x\|y_x-\bar y\|^2
 \le \sum_x\|y_x-f_{\rm root}\|^2 .
\]
The difference y_x-f_root is a telescoping sum of transported
differences across the actual fine edges of its path. Cauchy--Schwarz
bounds its squared norm by 32 times the sum of those edge squared
differences. Each fine edge occurs in at most 9^4 paths. Summing the
disjoint cells gives
\[
 \boxed{\ \|f\|^2\le\|Q_9 f\|^2+A\langle f,Wf\rangle\ }.       \tag{4}
\]
Every component and link is still present. This is an inequality on
the original norm, not a restriction to a subspace. All seam factors
on actual shifts remain in W; the internal paths used in the lower
bound do not cross a seam. At side three the same argument gives
2*8*81=1296 in place of A, proving
Re L >= 1/2592 on (2) and justifying the positivity argument above.

The earlier PR #293 supplies stronger depth-dependent pointwise native
Wilson bounds, including its fifth-power obstruction. Equation (4)
does not compete with those constants. Its purpose is to transfer a
fixed two-step estimate to the **actual integrated first quadratic**
in the following manner.

## 3. A full-space second-lift energy identity

For an arbitrary vector v in the first retained space put
\[
 f=\sqrt3\,GQ_1^\dagger v,\qquad
 r=Q_1f-\sqrt3 v,\qquad q=Q_2v .
\]
These are the actual first Gaussian mean, its kernel residual, and the
next mean before its physical dilation. In particular Lf=sqrt(3) Q_1^dagger v.
Taking the real part of this identity against f gives, with no
unlifted inverse,
\[
\begin{aligned}
 \operatorname{Re}\langle v,(D'+Q_2^\dagger Q_2)v\rangle
 &=\operatorname{Re}\langle f,D f\rangle+\|r\|^2+\|q\|^2,\\
 \|v\|^2&\le\tfrac23(\|f\|^2+\|r\|^2),\\
 \|Q_9 f\|^2&=\|Q_2 r+\sqrt3 q\|^2
                    \le2\|r\|^2+6\|q\|^2 .
\end{aligned}                                                       \tag{5}
\]
The first identity follows by expanding the residual square:
Re<f,Df>+||r||^2 = Re<f,Lf>-2sqrt(3)Re<v,Q_1f>+3||v||^2
=3||v||^2-sqrt(3)Re<v,Q_1f>. It does not require normality of D.

### 3.1 Wilson: all compact hard-product histories

Write w=<f,Wf>. Combining (4) and (5) gives
\[
 \|f\|^2\le 2\|r\|^2+6\|q\|^2+Aw,\qquad
 \|v\|^2\le 2\|r\|^2+4\|q\|^2+\frac{2A}{3}w .
\]
Since Re D_W(m)=W+m and m satisfies (2),
\[
\begin{aligned}
 \operatorname{Re}\langle v,(D'+Q_2^\dagger Q_2)v\rangle
 &\ge w+\|r\|^2+\|q\|^2-\frac{\|f\|^2}{2A}\\
 &\ge \frac12(w+\|r\|^2+\|q\|^2)
 \ge \frac{3}{4A}\|v\|^2 .
\end{aligned}                                                       \tag{6}
\]
This includes the compact complement, and is not a small-curvature
or principal-chart assertion.

Fix the first retained gauge configuration B. Let its positive first
lifted scalar density define the conditional probability on the original
hard fiber, with **every** original gauge factor and the lifted
Pfaffian retained. Let D_1(B) denote the Dirac operator appearing in
the retained quadratic term of the logarithm of the actual first
gauge-integrated full density. This term is exactly the average of
D'(U) under that conditional probability: expand the original full
exponential, note that its degree-two coefficient is its own quadratic,
and that taking the finite nilpotent logarithm changes no coefficient
of degree two. This observation does not assert that the full density
is Gaussian. The entire higher-degree polynomial is retained below.

On the hard route Q_2(B) is fixed throughout this conditional
integration. Thus (6), with its same constant, averages directly to
\[
 \boxed{\ \operatorname{Re}[D_1(B)+Q_2(B)^\dagger Q_2(B)]
                  \ge \frac{3}{1679616}\,1\ }.                     \tag{7}
\]
The actual inherited lifted inverse has norm at most 559872,
independent of B, volume and g in the stated domain. No arbitrary
selection of first-histories, spectral subspace, or gauge region enters
this bound. This conditional statement uses the lifted scalar, not the
physical vacuum. It applies to the original hard route of [W]; see
Section 6 for the separately normalized averaged compact kernel.

### 3.2 Overlap: a tighter collar estimate without discarding modes

The side-three gap in [O-gap] has an additive kinetic error
1-1/sqrt(2); using it unchanged in (4) cannot give a side-nine gap.
A smaller *local stationary* plaquette cap gives the following repair.

Let delta bound the norm of every commutator of distinct-direction
original adjoint shifts T_mu and T_nu, with either shift allowed to be
adjointed. It suffices to bound every adjoint plaquette chord by delta:
the corresponding shift commutator is the plaquette discrepancy times
unitaries. Thermal seam signs cancel in this closed elementary word.
Define c_mu=(T_mu+T_mu^dagger)/2,
s_mu=(T_mu-T_mu^dagger)/2, w_mu=1-c_mu, and let the full Wilson kernel
at the donor negative mass be
\[
 H_0=W-1+\sum_\mu\gamma_\mu s_\mu,\qquad W=\sum_\mu w_\mu .
\]
This is the kernel whose unitary polar factor gives the donor half-overlap
D=(1+H_0|H_0|^{-1})/2, in the normalization of [O-gap].
Every shift is unitary, the gamma matrices are Hermitian and obey
the Clifford relations, and spin commutes with the link shifts.
In particular ||H_0|| <= 7: H_0=3-\sum_\mu(c_\mu-\gamma_\mu s_\mu)
and each summand in parentheses is unitary.

Expanding the complete product, using -s_mu^2=2w_mu-w_mu^2, yields
\[
 H_0^\dagger H_0 =
 1+\sum_{\mu<\nu}(w_\mu w_\nu+w_\nu w_\mu)
 -\sum_{\mu<\nu}\gamma_\mu\gamma_\nu[s_\mu,s_\nu]
 +\sum_{\mu\ne\nu}\gamma_\nu[w_\mu,s_\nu].                  \tag{8}
\]
For each pair let a_mu=1-T_mu, so w_mu=a_mu^dagger a_mu/2.
The difference of w_mu w_nu and
a_mu^dagger a_nu^dagger a_nu a_mu/4 has norm at most
(2/4)(2 delta+2 delta)=2 delta, by commuting a_mu past
a_nu^dagger a_nu. Adding the adjoint shows that each pair
anticommutator in (8) is bounded below by -4 delta.
The two other commutator types in (8) each have norm at most delta,
by expanding their four terms with absolute coefficients 1/4.
The six pairs and twelve ordered distinct pairs consequently give
\[
 H_0^\dagger H_0\ge(1-42\delta)1,\quad
 |H_0|,|H_0^\dagger|\ge\sqrt{1-42\delta}\,1
 \quad(42\delta<1).                                            \tag{9}
\]
The second assertion uses invertibility and polar unitarity of the
complete square kernel.

For completeness the polar identity is
\[
 W=2D|H_0|D^\dagger+
             1-\tfrac12(|H_0|+|H_0^\dagger|).
\]
Indeed expanding D=(1+H_0|H_0|^{-1})/2 gives
2D|H_0|D^dagger=(|H_0|+|H_0^dagger|+H_0+H_0^dagger)/2.
Normality of the half-overlap gives D^dagger D=Re D.
If
\[
                  \delta\le\frac1{84 A}=\frac1{35271936},          \tag{10}
\]
then A(1-sqrt(1-42 delta))<=42 A delta<=1/2. Equations (4)
and (9) imply
\[
 \|f\|^2\le2\|Q_9 f\|^2+28 A\operatorname{Re}\langle f,Df\rangle.
\]
Substituting this in (5) gives
\[
\begin{aligned}
 \|v\|^2&\le\tfrac{10}{3}\|r\|^2+8\|q\|^2+
             \tfrac{56 A}{3}\operatorname{Re}\langle f,Df\rangle,\\
 \operatorname{Re}(D'+Q_2^\dagger Q_2)&\ge\frac{3}{56 A}\,1 .
\end{aligned}                                                       \tag{11}
\]
This is a small-adjoint-curvature sufficient condition, not an
additional physical collar imposed on the original gauge integration.
The original fine measure and its complement are unchanged.

We now use the **actual** inherited first density rather than the
operator on just one history. The intrinsic geometry [O-geometry],
Section 4, gives the stationary first fine field at each small
coarse B, with every fine fundamental plaquette chord at most
C theta(B), for a volume-independent C. The adjoint chord is at
most twice the fundamental chord (expand conjugation on matrices
as a difference of two unitary multiplications). Thus the fixed
intrinsic B cap can be reduced so that (10) holds at its actual
stationary fine field. This argument does not require a small global
link gauge or exclude flat torons.

The complete even-coupling remainder [O-remainder], (R) and (5),
is on this actual conditional first integration, mass zero and
fixed raw source radii. Its complete rooted logarithmic difference
is at most a_gas g^2/(2 r_g^2). Here a_gas and r_g are the gas
constants in that proof. At zero original sources its endpoint
quadratic is exactly the stationary D' (with charge C); arbitrary
orbit-dependent source terms are still in the full endpoint.
Every quadratic coefficient of the logarithmic difference has
its original rooted coefficient estimate. For a fixed row, all
atoms contributing to it contain its site; summing their absolute
quadratic coefficients is bounded by that rooted estimate, whose
support weights are at least one and retained radius is two.
Skew symmetry gives the same column estimate. The charge form is
unitary, so in operator norm
\[
 \|D_1(B)-D'(U(v^*,B))\|
      \le \frac{a_{\rm gas}g^2}{2r_g^2}.                         \tag{12}
\]
The weaker constant written here avoids using a radius improvement.
No field coefficient has been removed from the density. Choose g
in the original supplier interval and so small that the right side
of (12) is at most 3/(112A). Then
\[
 \boxed{\ \operatorname{Re}[D_1(B)+Q_2(B)^\dagger Q_2(B)]
                     \ge \frac3{112 A}\,1\ }.                     \tag{13}
\]
Its inverse norm is at most 15676416. This is a uniform actual
gauge-integrated quadratic estimate on the reduced intrinsic
coarse B domain. It uses the same complete first output, including
the compact first-fiber correction, as [O-remainder]. At every
other B of positive lifted scalar, (5) and Re D>=0 still give
nonnegative accretivity of the actual lifted quadratic by averaging,
but no uniform strictly positive lower bound has been proved
there. The next compact complement is therefore not controlled by (13).

## 4. Spatial decay of these actual inherited inverses

At fixed B the inherited quadratic entries decay exponentially in the
first coarse lattice distance, uniformly in volume, on both domains
above. For overlap this follows by averaging the uniform pointwise
first Schur entry bound in [O-locality] over its positive complete
fiber. For Wilson one may use Re L>=1/2592, ||L||<=10, and
t=1/(100*2592) in
\[
 \|1-tL\|^2\le1-2t/2592+100t^2=1-\frac1{100\cdot2592^2}.
\]
The inverse series t sum_{j>=0}(1-tL)^j is convergent. L has
fine range at most eight, so its first Schur entries decay
exponentially after the original two short average paths are
included. Positive conditional averaging preserves each entry bound.
Adding Q_2^dagger Q_2 adds a finite-range matrix.

Here is a full-space weighted inverse argument that also applies
to the averaged quadratic, without requiring that averaging
preserve a pointwise finite polynomial representation. Let alpha
be the positive lower bound in (7) or (13). Suppose C_0 exp(-kappa d)
bounds the site-block norm of the actual second lifted matrix at
distance d, with C_0,kappa uniform as just obtained. On a finite
torus let the multiplier at site y be exp(-t d(x,y)), for a fixed
site x, and conjugate the entire matrix as multiplier times matrix
times inverse multiplier. Both absolute block row and column
sums of the difference are at most
\[
 t C_0\sum_{n\ge0}C_{\rm dim}(1+n)^4 n e^{-\kappa n/2}
 \qquad (0<t\le\kappa/2).
\]
Here C_dim(1+n)^4 is any common upper bound on the number of
sites at distance n in the four-dimensional tori; the inequality
uses |d(x,y)-d(x,z)|<=d(y,z). Choose t no greater than alpha
divided by twice the displayed constant multiplying t. The
weighted difference has operator norm at most alpha/2, and the
inverse of the entire conjugated matrix has norm at most 2/alpha
by the resolvent identity. Its inverse entry from x to y equals
exp(t d(x,y)) times the original inverse entry. Taking that entry gives
(2/alpha) exp(-t d(x,y)) for the inverse. This proves spatial
entry locality at fixed B, not the still missing rooted real
gauge derivative bounds for the inherited conditional average.

## 5. Every mixed/contact block in the actual second integration

At fixed B write the complete first logarithm exactly as its scalar
plus
\[
 \frac{s}{2}\chi^T C_1D_1\chi+\eta^T M_1\chi+
                  \frac{s}{2}\eta^T H_1\eta+I .
\]
Here s=-1 for Wilson and +1 for overlap. M_1 and H_1 are the actual
mixed and contact coefficients of the gauge-integrated logarithm;
I is the exact rest, with all generated interactions, higher
source degrees, all scalar deformations/spectators if present,
and original sources retained. This is an exact identity of
finite even Grassmann polynomials with a positive first scalar
body. In particular the mixed/contact degree-two coefficients
for linear raw rows F are the same positive conditional averages
of sqrt(3) F G Q_1^dagger and F G C_f^{-1}F^T, respectively.
No orbit-dependent source coefficient is substituted by its
value at a chosen orbit. Additional composite insertions can
remain as the original polynomial spectators in I or multiplying
the density.

Put L_2=D_1+Q_2^dagger Q_2. On the domains of (7) and (13),
complete the second normalized Gaussian in the entire chi
space, keeping I under the integral. Its output scalar
before integration of I is exactly the first scalar times the
original second kernel normalization 3^{-6 V_2} times the lifted
Pfaffian of C_1 L_2 (with the original Wilson orientation ratio
to Pf(C_1), or the original overlap orientation). V_2 counts
second retained sites. The complete new quadratic exponent is
\[
\begin{aligned}
 &\frac{s}{2}\chi_2^T C_2\,3(1-Q_2L_2^{-1}Q_2^\dagger)\chi_2\\
 &\quad+\sqrt3\,\eta^T M_1L_2^{-1}Q_2^\dagger\chi_2
 +\frac{s}{2}\eta^T
       (H_1+M_1L_2^{-1}C_1^{-1}M_1^T)\eta .                    \tag{14}
\end{aligned}
\]
The factor multiplying this exponent is the exact normalized
lifted Gaussian integral of exp(I), with its argument chi
translated by
\[
 \sqrt3 L_2^{-1}Q_2^\dagger\chi_2
       +sL_2^{-1}C_1^{-1}M_1^T\eta .
\]
This translation follows by writing the full left row of odd
sources as eta^T M_1-s sqrt(3) chi_2^T C_2 Q_2 and completing
the skew quadratic. Thus (14) keeps both the inherited contact
and its new contraction, every mixed coefficient, and all
nonquadratic interactions; it is not an approximation to the
actual second integration. The shifted lifted Gaussian integrates
every original retained coordinate. Its normalized moments have
covariance -s L_2^{-1} C_1^{-1}, in the original Berezin convention.

Writing K for the corresponding inverse bound above, the two
new mixed/contact operator norms are bounded by
\[
 \sqrt3 K\|M_1\|,\qquad
 \|H_1\|+K\|M_1\|^2 .
\]
If the original raw rows have a uniform operator norm bound F_0,
the first pointwise bounds and the positive conditional mixture
give ||M_1||<=sqrt(3) G_0 F_0 and ||H_1||<=G_0 F_0^2,
with G_0=2592 or 156, respectively. All physical spacing and
coupling prefactors in F_0 must be restored, not absorbed into
a fictitious uniform physical source radius. These are coefficient
matrix estimates in conditional lifted units.

The remaining exact integral of exp(I) may change *all* quadratic
and scalar coefficients. A finite operator bound on L_2^{-1}
does not on its own bound that integral in the required
rooted real-jet, all-source connected norm. In particular the
first overlap O(g^2) gas difference at retained radius two
does not immediately absorb a covariance with the large constant
K above. Nor may the orbit-generated higher source terms at the
stationary endpoint be called O(g^2). Their actual input
budget, the next Gaussian integration, and the compact complement
still have to be paid in the same norm. This distinction is
necessary for the unchanged C15 second clause.

## 6. Why the averaged compact Wilson kernel cannot use (6) history by history

The auxiliary averaged compact gauge kernel [W-average] has strictly
positive density for *every* pair of fine and intermediate coarse
gauge configurations, rather than imposing the ordered products.
Its original Majorana map is unchanged, but Q_2(B) need not use
the actual fine ordered coarse links. The identity (4) therefore
does not apply to Q_2(B) Q_1(U) on arbitrary histories of this
other map.

There is a direct obstruction even with flat fine and coarse
gauge fields. Set every fine link to identity. Set every coarse
link B to identity except the spatial direction 1, where take
the same SU(2) element at every site whose adjoint action is a
rotation through 2 pi/3 about the third color axis. This is flat
and is a strictly positive-density intermediate gauge field
under [W-average] at finite g. For a unit coarse vector v
take the lowest antiperiodic temporal plane wave
exp(i pi X_0/N_c) times a fixed spinor and a unit color vector
with rotation eigenvalue exp(2 pi i/3). Here N_c is the coarse
temporal period. The original next mean Q_2(B)v is exactly zero,
because the sum of the three direction-1 color rotations is zero
on that vector, independently of the remaining three directions.

For the original first operator at m=0 take the fine trial
f_0=sqrt(3) Q_1^dagger v. It is block constant; its norm is
sqrt(3). Its forward and backward spatial differences vanish
and its two temporal difference norms are at most
sqrt(3)|exp(i pi/N_c)-1|, including the antiperiodic wrap.
The original free Wilson stencil therefore gives
||D_W(0)f_0||<=2 sqrt(3)|exp(i pi/N_c)-1|. Since
Lf_0=D_W(0)f_0+sqrt(3)Q_1^dagger v, the actual first operator
satisfies D'v=sqrt(3)Q_1G D_W(0)f_0. In consequence
\[
 \|(D'+Q_2(B)^\dagger Q_2(B))v\|
       \le 6\cdot2592\,|e^{i\pi/N_c}-1|
       \longrightarrow0 .
\]
The limit uses increasing compatible thermal periods. All
directions and spinor/color components of the operator remain.
This is a counterexample to a uniform **history-wise** second
lift gap for the averaged kernel, not to an integrated
second-lift estimate for its actual first conditional density.
Continuity gives positive-measure neighborhoods with small
history-wise gaps at each sufficiently large finite period.
Their weight relative to the actual lifted conditional scalar,
and the contribution of all other histories, need separate
control. The hard proof (7) cannot replace that analysis.

## 7. Verification and acceptance boundary

The adjacent exact JavaScript checker was executed in the
tool-enabled JavaScript runtime before publication. It passed
223421 exact assertions: all 6561 nested paths, 6560 used edges,
the maximum path length 32 and weighted edge load 76788,
integer noncommuting adjoint rotations on the full twelve
coordinates, the variance/energy identities, rational
two-stage Schur and contact identities and a separate
nonnormal energy fixture. The rational Schur fixture uses
sixteen abstract fine sites with two successive normalized
four-site averages and retains the full spin/color charge
multiplicity in its scalar equality. It is an algebra test,
not a simulation of the physical lattice. The analytic
bound uses the conservative A in (3), not the smaller
enumerated load. Reproduce with
node n1/research/joint65_20261211/check_second_inherited_lift.js
(the submitted checker prints the same receipt). The physical
compact gauge integrals and full coordination checkout were not
run here. No independent reviewer was available during the original scheduled
submission. It was published as a draft requiring distinct analytic review
of (8)--(13), the actual hard/averaged distinction, and the complete
source signs in (14). The later [distinct review](reviews/second_inherited_lift_scope_review.md)
accepts the repaired argument only at the bounded scope stated here; it
adds no score or full next-input claim.

The physical vacuum-normalized source/cofactor bound on the
actual critical trajectory remains missing. The scalar factors
here are conditional lifted ones; none has been equated to the
original fully integrated physical vacuum. For Wilson the global
quadratic result is restricted to the hard map and the mass
interval (2); the critical Ward mass and averaged kernel
normalization remain open. For overlap the result is restricted
to the reduced intrinsic domain, at the original mass zero and
small g. The complete generated interaction and source norms,
coarse derivative bounds and next compact complement still
need control. No arbitrary-depth induction is proved.

C14--C18 remain partial under unchanged map 1.7.0. The canonical
scores are exactly 1502/25=60.08 and 287/5=57.40. This proposed
research adds no credit; the next action is to bound the exact
Gaussian integral of exp(I) in the complete source norm and
establish the conditional large-field/physical-vacuum comparison.

## Source pins

All paths below are in this repository. Except for the stated
historical PR, the input commit is
9190bc865d835b542d7673c72288c693a22b77cb.

- [W] n1/research/joint65_20261211/wilson/inputs/04_exact_blocking.md,
  blob e002bf79664cbee709479407f7ae9a9728935fc1.
- [W-real] n1/research/joint65_20261211/wilson/inputs/01_conditional_density_and_full_sources.md,
  blob 2195f5cb7f72078265f789f89a6d5d365b467ab4.
- [W-average] n1/research/joint65_20261211/wilson/inputs/03_averaged_compact_block.md,
  blob 6344e448e447f0f84770451e227539759b0bad19.
- [O] n1/research/overlap_adjoint_20261205/uv20_exact_blocking.md,
  blob f1c9be16f985bef85869c7c86f04981537aa3ca4.
- [O-gap] n1/research/overlap_adjoint_20261205/donor334-first-lift-review.md,
  blob d0bd21d8692ef4d1de681883eb755b874efed6f1.
- [O-locality] n1/research/overlap_adjoint_20261205/first_lift_local_action.md,
  blob df0b6e1aa5025dd0c342fb6d0e286055647459f2.
- [O-geometry] n1/research/overlap_adjoint_20261205/continuation40/uv/intrinsic_hard_fiber_geometry.md,
  blob a67850ec843abc8e7ffcdafa965e80ceb9f71194.
- [O-remainder] n1/research/overlap_even_remainder_20261210/uniform_even_coupling_remainder.md,
  blob 53376ad07a14fd4da4136cc5ba07044273839811.
- PR #293, pointwise nested source relay, historical commit
  f4b67f9de02348fc877ae50cb2dc4aeb08f2d1b5. Its depth-dependent
  bounds and compact-complement limitation are credited; this
  note addresses the distinct fixed second integrated quadratic.
- Canonical assessment commit c94685fdb1c1a903d68e0e84207d3f901c680401;
  C15 acceptance and all other grades are unmodified.

