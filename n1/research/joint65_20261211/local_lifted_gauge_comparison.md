# Local conditional compact comparison without an extensive Pfaffian price

Human operator Li Botao; author ChatGPT GPT-6.2, 12 December 2026.
Continuation of Issues #134/#270/#305, C14/C15/C18, existing PR #435.
Latest main e0db2ff6877dbcad0645d7fe72ad54e410580f7c, previous draft
a0a2b77ec017a708df61a8423f7cc7a825f94251. Canonical assessment
c94685fdb1c1a903d68e0e84207d3f901c680401. No score requested.
Candidate for distinct-family review, not accepted science.

The preceding macroscopic complement bound has an extensive prefactor.
Here we obtain a different, local result: the actual positive lifted
Pfaffian changes by a fixed factor per edited fine link, on both routes,
even between disconnected portions of the overlap collar. It gives a
conditional compact comparison at fixed *other fine links and coarse B*,
and an actual local energy-excess tail on the hard Wilson route through
two steps, with no total-volume prefactor. Overlap has the first-step
version on its original collar, with an explicit local replacement
hypothesis for the energy tail. These are lifted-scalar comparisons,
not physical massless vacuum ratios. They do not depend on the previous
draft's connected tree or compact invoice lemmas.

## 1. Full endpoint trace-norm estimate

Write ||.||_1 for the sum of singular values of the complete matrix,
and ||.|| for its operator norm. In particular ||AB||_1 <= ||A|| ||B||_1
and the analogous inequality with the factors reversed. All matrices
act on their original full finite spaces. If two fine configurations
differ on k positive fine links, their Wilson matrices at the same
mass satisfy

    ||D_W(U)-D_W(U')||_1 <= 48 k.                         (1)

For one link the forward covariant shift difference has image in one
complete 12-coordinate site and norm at most 2. The backward shift
has the same trace-norm bound 24. Each hopping coefficient has norm
one, and the antiperiodic seam changes neither estimate. Sum all
changed links. The same estimate holds for the negative-mass Wilson
kernel H_0 and for the Hermitian kernel chir H_0 of the overlap.

For the overlap, let H,H' be these complete Hermitian kernels at two
admitted endpoints. Both have squared gap at least 1/2 by the original
collar theorem. The symmetric sign-resolvent identity, subtracted
before integration, yields

    ||sign(H)-sign(H')||_1
      <= ||H-H'||_1 / pi * integral_R dt/(1/2+t^2)
      = sqrt(2) ||H-H'||_1.

This follows by the resolvent identity and the two endpoint resolvent
operator norm bounds; trace norm makes the difference integrable.
The literal half-overlap factor and unitary chir imply

    ||D(U)-D(U')||_1 <= 48 k.                             (2)

In particular this does not assume that a gauge interpolation
between the two histories is inside the collar. For an alternate
full-matrix algebra check, if H_0=U_0 P and H'_0=V_0 R are their
polar decompositions, P,R positive and U_0,V_0 unitary, write
X=I-U_0^dagger V_0 and delta=H_0-H'_0. The identity

    P X+X R=U_0^dagger delta-delta^dagger V_0

has the unique solution integral_0^infty
exp(-tP)(U_0^dagger delta-delta^dagger V_0)exp(-tR) dt.
The endpoint gap >=1/2 gives ||X||_1<=2||delta||_1, which
also proves (2) by the exact factor 1/2. Both arguments retain
all coordinates of the physical half-overlap; no mode deletion.

For the actual first average Q_1, changing one link affects at
most one cell row, because all its paths remain inside its cell.
The rank of the difference is at most twelve and its norm at most
two (both full averages have norm one). For the two-step hard
average Q_9 this is also true: the actual concatenated paths are
inside the disjoint side-nine cells, as proved in second_inherited_lift.md.
Intermediate links in the hard composition are evaluated at their
actual fine products. For either average the trace-norm difference
is at most 24k by changing the fine links successively; the average
is defined on all compact link histories even outside the overlap
collar. Hence

    ||Q^dagger Q-Q'^dagger Q'||_1 <= 48k.                 (3)

For the actual first fine precision L=D+Q_1^dagger Q_1 combine
(1)--(3), giving trace-norm difference at most 96k.
The reviewed first-lift bounds give Re L >= 1/2592 on the stated
Wilson mass interval (including negative masses) and Re L>=1/156
on the overlap collar at physical mass zero. For any two endpoint
matrices L,L', their affine segment has the same accretivity bound.
Its full inverse is bounded by the corresponding G=2592 or 156.
The charge-compatible real Pfaffian has the same positive orientation
along this matrix segment: it remains nonzero by accretivity.
The exact logarithmic derivative then proves

    |log(q(U')/q(U))| <= (G/2)||L'-L||_1 <= C k,
    C_W=124416, C_O=7488.                               (4)

Here q is the original first lifted scalar, with the normalized
kernel prefactor and the original charge orientation. The prefactor
cancels; the matrix segment is only a determinant estimate, not an
integration of an interpolating gauge measure. One can alternatively
use half the derivative of log|det L|, so no new sign convention
enters. In particular the physical massless Pfaffian, which can
vanish, is **not** used in (4).

## 2. The actual composed second hard Wilson Gaussian

Use the complete normalized composition (9),(10) in
wilson/inputs/04_exact_blocking.md. The side-nine kernel has mean
Q_9 lambda/3 and covariance factor c_9=4/9. Consequently its actual
fine lifted precision is

    L_9=D_W(m)+(1/4) Q_9^dagger Q_9.

The factor 1/4 is (1/9)/(4/9). Let A=419904 and W be the kinetic
real part of the Wilson operator as in (3),(4) of the reviewed
second_inherited_lift.md. For m>=-1/(2A), since A>=4,

    Re <f,L_9 f>
      = <f,W f> + m||f||^2 + ||Q_9 f||^2/4
      >= (1/A + m)||f||^2
      >= ||f||^2/(2A).                                  (5)

The estimate uses the entire hard compact measure, including all
rough histories. Thus the actual **two-kernel** scalar q_9, with
prefactor c_9^(6 V_2) and the original Pfaffian, is positive.
Its orientation is fixed by the same mass homotopy as the
first lift. The direct endpoint trace-norm bound is 48k+48k/4=60k
by (1),(3). Equation (4)'s argument now gives

    |log(q_9(U')/q_9(U))| <= 25194240 k.                  (6)

This is a bound for the actual full second gauge-integrated density
at zero final retained fields and zero odd sources, before the
last Haar integration. The original intermediate Haar and Berezin
integrations are exactly those of the composed kernel. It is not
the Pfaffian of the average of the first retained matrix. In
particular the inherited quadratic and its complete nonquadratic
interaction are implicitly included, by exact composition.

The same composition on overlap gives L_9=D+Q_9^dagger Q_9/4.
For histories obeying the reduced fine-curvature condition (10)
of the reviewed second lift, its full-field estimate
||f||^2<=2||Q_9 f||^2+28A Re<f,D f> gives Re L_9>=1/(28A).
Thus for two endpoints on that reduced domain the same comparison
gives 30*28*A=352719360 per edited link. It does not require the
segment of gauge configurations to remain there. This **does not**
supply a uniform lower bound for L_9 on the full original collar,
or a conditional q_9 comparison on a set including rough histories.
No overlap compact sector is omitted; this is an endpoint estimate
at the stated fine histories only.

## 3. Local conditional law comparison on the actual hard fibers

Fix the coarse gauge field B at scale three (either route), or
at scale nine (hard Wilson). The exact hard Haar disintegration
solves the last fine link along every ordered coarse edge.
Keep every independent fine Haar variable except a specified
set of k free variables fixed. Changing the free variables
changes at most 2k actual fine links, since any free link
participates in at most one of those disjoint ordered edge
paths and can change at most its one solved last link.
This is valid through the seam, with the separate original
fermionic boundary sign unchanged. Reference Haar is the
actual product Haar on those k variables. In the overlap case
restricting a probability to its positive-density support
just means using the original compact weight; it vanishes
outside that support.

Define the pure gauge conditional measure on these variables
by exactly the same gauge weight, coarse B, fixed other free
variables and Haar coordinates, without the lifted Pfaffian.
This is an auxiliary measure only for comparison. Denote its
normalized expectation by E_g and that with the actual lifted
scalar q or q_9 by E_lift. On fibers of positive gauge mass,
their densities exist and the lifted one is positive.
Equations (4),(6) give sup(q)/inf(q)<=exp(2 C k) over the
positive-weight histories (use q_9 and its constant for scale
nine). Thus for every nonnegative measurable F on the k variables,

    exp(-2 C k) E_g F <= E_lift F <= exp(2 C k) E_g F.    (7)

The argument is just bounding q in numerator and denominator
of the exact conditional ratio. Constants do not depend on the
remaining fine links, B, total volume, spacing or beta on the
stated mass domains. Conditional versions are interpreted
almost everywhere where the corresponding local normalizer
is positive. For the auxiliary averaged Wilson first kernel
the same comparison (7) holds conditional on B and any k
fine links with all others fixed: include the actual normalized
averaged kernel density in *both* gauge measures and use (4).
There are no hard solved links in that case, so exp(C k) suffices.
This does not identify the hard and averaged gauge laws.

For an event depending on several disjoint groups of free variables,
one may iterate conditional expectations if each event depends
on its own group and has a uniform pure-gauge conditional bound
p_i given all other variables (and the fixed B). The actual
joint probability is bounded by product_i exp(2 C k_i) p_i,
by pulling the other events outside each corresponding conditional
expectation. There is no independence assertion for the physical
gauge histories or for the conditional invoice at common B.
The required pure gauge bounds must hold under those same
coarse constraints; unconditional pure Haar probabilities do
not suffice.

## 4. An actual local excess-energy tail

For the hard disintegrations above, let E_loc be the sum of
the original fundamental Wilson deficits on exactly the
plaquettes that depend on the k free variables through their
actual fine links (including any solved last links).
There are at most 12k such plaquettes: a positive fine link
belongs to six elementary plaquettes. The remaining gauge
weight is constant in these variables and cancels from their
conditional law. Changing each free variable by fundamental
operator distance <=rho changes the sum of the actual fine
link distances by at most 2k rho, by telescoping the ordered
products and inverses. Therefore

    |E_loc(U)-E_loc(U_ref)| <= 12 k rho.                  (8)

Indeed each unitary plaquette word changes by at most the sum
of its link distances, its normalized trace difference is
bounded by that word norm, and each fine link occurs six times.
For a single plaquette the word distance is at most 8 rho:
each individual solved link changes by at most the sum of
its free-link changes, which is bounded by (b-1)rho for a
length-b path. More generally the sum of the four changes
is at most 4 b rho. We use this latter bound, including
when multiple free links on a single edge are changed.

On Wilson (scale three or nine), let U_ref be a minimizer of
E_loc over the k compact variables with all other variables
and B fixed. It exists by continuity and no collar is present.
The Haar product of balls of radius rho=1/(1+beta) around
this minimizer is at least (rho^3/24)^k by the exact SU(2)
radial estimate of quantitative_normalization.md, Section 1.
Throughout this ball the increase in beta E_loc is at most
12k. On the numerator event E_loc>=E_loc(U_ref)+s the
Wilson factor is at most exp[-beta(E_loc(U_ref)+s)].
Combine this denominator ball, the trivial numerator Haar
upper bound one, and (7). We obtain the actual conditional
estimate on the stated Wilson mass interval,

    P_lift(E_loc>=min E_loc+s | B, other free links)
       <= min(1, [24 exp(2 C+12) (1+beta)^3]^k exp(-beta s)).
                                                               (9)

Use C_W for the first lift and 25194240 for the actual
composed second lift. At fixed k, the excess energy above
its actual constrained minimum is small at large beta,
uniformly in volume and all fixed outside data. This is not
a statement that the minimum is small: the fixed outside
links and coarse constraints can force rough plaquettes.

For overlap at scale three suppose the same frozen exterior
data admit an actual reference assignment U_ref such that
every affected plaquette has chord <=1/1920, and all
unaffected factors have positive gauge weight. This reference
need not minimize the energy; it is a local replacement
certificate. Take rho=2^(-24)/(1+beta). The variation
bound 4 b rho with b=3 is less than 1/1920, so all affected
plaquettes on this ball have chord <=1/960. Their exact
collar factors are at least e^(-8/3)/(24*960^3)>=2^(-40),
as proved in quantitative_normalization.md Section 2.
The other collar factors are unchanged. They cancel between
numerator and denominator. The original collar factors are
at most one, and (8) gives the same energy cost 12k.
Therefore (7) with C_O proves

    P_lift(E_loc>=E_loc(U_ref)+s | B, other free links)
      <= min(1, [24*2^552 exp(2 C_O+12) (1+beta)^3]^k
                    exp(-beta s)).                       (10)

The 552 is 72 from the Haar radius cubed and 480 from at
most 12k affected collar factors. No proof of the reference
certificate for arbitrary exterior data is implicit in
(10); in particular a rough fixed coarse link may make it
impossible. This is a local conditional tail at the *actual*
overlap first lifted measure, not a full second complement
bound. Equations (9),(10) are volume-free, unlike the
macroscopic original-vacuum estimate in conditional_compact_tail.md,
which has a different normalization.

## 5. Keep mixed, contact, and original source coefficients on these events

For the full second hard Wilson kernel at a fixed fine history,
retain both original integrated fields lambda,chi_1, the final
retained chi_2 and every source tag. Before integrating lambda
and chi_1 the complete Dirac-form quadratic on those two
integrated fields is

    A_int = [[D_W+Q_1^dagger Q_1, -sqrt(3) Q_1^dagger],
             [-sqrt(3) Q_1, 3I+Q_2^dagger Q_2]].

The actual original charge multiplications and Gaussian signs
are those of the two normalized kernels; the displayed matrix
is in Dirac form (the charge is unitary and compatible with
both Q maps). The identity
(3I+Q_2^dagger Q_2)Q_2^dagger=4 Q_2^dagger follows from
Q_2 Q_2^dagger=I. The Schur precision on lambda is exactly L_9,
not a substituted inherited quadratic. Factorization of the
full block inverse, with inverse of the lower block bounded
by 1/3 and triangular off-diagonal factor norm <=1/sqrt(3),
gives

    ||A_int^(-1)|| <= (1+1/sqrt(3))^2 max(2A,1/3) <= 8A.

At a fixed history include arbitrary original linear odd-source
rows on both integrated fields and on chi_2, as well as every
original quadratic source contact. Write F for the complete
linear coefficient matrix on the two integrated fields,
H_s for the one on chi_2 and J_s for the source-only skew
matrix. These can depend on the fine and retained gauge links;
take uniform bounds over the histories being estimated and
include their actual physical spacing and coupling factors.
No assumption is made that these bounds remain finite on the
critical trajectory. In the combined external variables
(chi_2,eta), the skew block before integrating has norm <=
3+||H_s||+||J_s|| (the off-diagonal block with H_s and its
transpose has norm ||H_s||). Its coupling to the integrated
variables has norm <=sqrt(3)+||F||. Exact full Gaussian
integration gives the external skew form by its actual
Schur identity, retaining the sign of every source contact;
in either sign convention its norm is at most

    M_s=3+||H_s||+||J_s||+8A (sqrt(3)+||F||)^2.           (11)

The scalar is precisely q_9 by normalized composition.
For any external coordinate monomial of degree 2j its
coefficient has absolute value <=q_9 M_s^j by the full
Pfaffian-square bound for that coefficient. Odd coefficients
of this even generating Gaussian vanish. This is only
coefficient extraction, not a restriction of the field space.
Arbitrary finite polynomial spectators can also be included:
introduce separate odd rows for each of their original field
factors, apply the same generating identity, and take the
specified ordered coefficient, with the original polynomial
coefficient and contact sign. No estimate of the full
physical-radius sum of those coefficients is claimed.

Integrate the pointwise coefficient bound over the event
of (9) and divide by the same local conditional integral of
q_9. The result is M_s^j times the right side of (9).
Thus the complete fixed-degree original odd-source and
retained-field coefficients, including mixed and contact
words at both scales, obey this local excess-energy
suppression with no total-volume prefactor. Fubini gives
the same coefficient if the first Haar integration is
performed first and the entire inherited nonquadratic
density then integrated, so no interaction has been
approximated by its mean. This does not show a small
connected logarithm of that inherited integral.

On either route's first step the identical argument uses
the reviewed first inverse G in place of 8A, and the first
q in place of q_9, giving the first-step bound from
(9) or (10). On overlap the second-step version would require
an all-collar inverse or a different compensating argument;
the first-step estimate does not grant it.

## 6. Evidence, limitations, and review

Exact checker check_local_lifted_gauge_comparison.js was
executed in the JavaScript runtime: 931474 assertions passed.
It checks the alternate endpoint polar identity with full
12-coordinate noncommuting integer matrix fixtures, the full
81-site scalar coefficient inverse identity (replicated on
all spin/color coordinates), disjoint coarse ordered paths
of lengths three and nine and exact six-plaquette fine-edge
incidence over the periodic 18^4 geometry, and the rational
constant budgets. The endpoint trace-norm argument, matrix
log estimate and Haar tails are analytic derivations, not
proved by the finite tests. Checker commit
42689b37f4052b23a0072f7a9ad9c67e3b225897; reproduce with node
on that file. No actual physical Haar integration or full
checkout verification executed here.

Pinned input main e0db2ff6877dbcad0645d7fe72ad54e410580f7c:
- joint65_20261211/second_inherited_lift.md, (2)--(7),(10)--(13)
  and the source pins therein; distinct review in reviews/.
- joint65_20261211/wilson/inputs/04_exact_blocking.md,
  (3)--(10), complete signed Wilson kernels and composition.
- overlap_adjoint_20261205/uv20_exact_blocking.md,
  Sections 1--3, actual plus-sign kernels and disintegration.
- overlap_adjoint_20261205/donor334-first-lift-review.md,
  first full collar gap and orientation.
- overlap_adjoint_20261205/quantitative_normalization.md,
  Sections 1--3, original bump lower bound, Haar and symmetric
  sign-resolvent formula (here extended to trace norm at two
  arbitrary admitted endpoints). The November donor overlap
  is pinned by the reviewed first-lift packet; no donor credit
  is added.

New supplier: (7) eliminates a volume-exponential Pfaffian
price for local conditioning of the actual lifted law; (9)
gives actual second hard-Wilson local excess-energy suppression,
including (11)'s complete fixed-degree source coefficients.
(10) transfers the mechanism to the original overlap collar
under a stated local replacement certificate. Remaining:
construct those certificates in the needed common-B rough
regions with uniform energy gain; bound the conditional
multi-history invoice products under the original physical
vacuum normalization; supply all-collar second overlap
control, full quantum finite-dependency atoms and complete
connected interaction smallness. The critical trajectory
physical gluino/current ratios remain open. In particular
neither q nor q_9 is the original physical partition, and
the very large fixed local constants do not by themselves
prove reentry at the actual running beta for arbitrary
growing support.

Distinct-family review is not available in this execution.
Review must check the endpoint trace ideal estimates,
original Pfaffian orientation, fine-link dependence on the
hard disintegrations, conditional support/normalizers and
complete two-kernel Schur source identity. Keep draft
unmerged and do not award credit before review. No scoring
criteria, ledger, original field or source sector changed.
Canonical Wilson 60.08 and adjoint overlap 57.40.
