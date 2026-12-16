# Overlap contact bounds at every fixed order and Wilson sources at the one-loop edge

16 December 2026. Li Botao (李博滔), human operator. OpenAI Codex GPT-6,
analysis, finite checks and internal AI reviews attributed in each note.
[Input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/26b129885a391399e506eb9781f6badb5f4d6e26)
includes #596. Both workstreams concern C14 and C18, with separate
implications for B08. The [assessment audit](assessment.md) gives
70.10 for Wilson–Majorana and 70.40 for adjoint overlap. No grade changes.

**Further results using #598.** The [continuation](continuation.md)
gives improved low-mode bounds, an exact local mass split, a
reconstruction of the signed Wilson ratio from earlier readings and
a vacuum criterion for averaged charges. It records the current
exponents and the remaining hypotheses.

## What a position-space bound would have to control

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Keep the thermal adjoint half overlap, smooth
collar, positive Majorana exponent, periodic space and links, antiperiodic
spin time, $N=32b$, $b=3^i\ge3$, $\beta/\log N$ in a fixed compact positive
interval and $x_b=2/(b+1)$ per centered line. All position measures use
the original massless division and ordered lists with both chiralities.

**A test that fails.** At fixed positive even order $k$, take the smallest
chord $d(X)$ among the positions. The [separated mass](min_distance.md)
of $d(X)\ge R/N$ is at least $c_k(N/R)^k$ for
$R_0\le R\le\sqrt\beta/(\log\beta)^2$. This uses a
[free annulus estimate](free_annulus.md) and two separated site
projections, so arbitrarily large low eigenvalue corrections cost only
their rank. Integration gives a lower bound $c'_k\log\beta$ on the
$k$th moment of the minimum distance off the diagonals.
Thus at order $k$ a uniform ordinary $C^k$ estimate for all separated
tests is impossible, even after arbitrary exact contact subtractions.
In particular the stronger $C^3$ hypothesis discussed in early arguments
fails for $k\ge4$. This conclusion concerns a single constant as the
support gap shrinks. It allows convergence at each fixed positive gap.

**A test still open.** Instead minimize the product of cubed clipped
chords on a spanning tree. The [mixed derivative criterion](forest.md)
uses smooth tests on the full measure with three derivatives available
per edge in specified open sets. It is equivalent to boundedness of the
separated cubic tree moment and gives an explicit subtraction using
second-order Taylor polynomials on edges. See the
[independent check](forest_review.md). The following results explain
why controlling that moment would affect the actual terminal fields.

1. [One moving overlap line](visibility.md) bounds the physical transported
   coefficient by $C_k\beta^{-1/220}$ times the full tree moment. The
   argument retains the quaternionic cofactor before taking the norm.
2. [The support argument](augment.md) removes the earlier cutoff of 228
   insertions. [Opposite-parity pairs](pairs.md) reduce the estimate
   to the same order at distinct sites, including saturation sectors.
   See [cofactor review](visibility_review.md), [support review](hall.md)
   and [pair review](terminal_review.md).
3. [The terminal test](terminal.md) gives a necessary and sufficient
   condition at fixed terminal dimension. For the actual integrated
   insertion ratio $T(r)$ with multiplier $r$ on the inserted mass,
   boundedness of $T(1)$ is equivalent to
   $\limsup 2r\partial_r\log T(r)<4$ for some fixed $0<r\le1$.
   The derivative measures the mean quadratic deficit and the variance,
   including the contracted four-gluino term and index covariance.
   [A single-probe identity](terminal_review.md) recovers $1/T(r)$
   from the determinant before averaging. Bounded cubic tree moments
   through the top fixed degree would force convergence to pure contact
   in the absolute terminal norm at rate $C\beta^{-1/440}$ and suppress
   the higher retained interactions in mean by $C\beta^{-1/220}$.
   Independent fine sources are outside that conclusion.

## The borderline quadratic weight

For **squared** chords the [fourth harmonic](critical_power.md) and
[growing harmonic](critical_power_review.md) calculations give
$\liminf A_2^{\rm sep}/\log\beta\ge98304$ with the normalization above.
The [radial review](power_review.md) checks the spin and angular factors.
[Repeated pairs](pair_growth.md) force at least $c_j(\log\beta)^j$
at $2j$ insertions. The [local version](localized.md) gives the
sum over all pair diagonals on nonnegative tests, with one factor
98304 per pair and a tree weight between the pair centers.
See [pair review](pair_growth_review.md) and [local review](localized_review.md).

The [directional result](directional.md) requires a second normal
derivative in every direction for a bounded additive subtraction
supported on the diagonal. Its [review](directional_review.md) checks
the precise midpoint convention. For arbitrary scalar profiles the
[energy identity](energy.md) separates an explicit screened gradient
term including its lattice finite part from a positive semidefinite
remainder. See [energy review](energy_review.md). These are statements
about particular position measures. They neither prove divergence of
a transported word nor identify the physical soft mass.

Independently, the [positive comparison of #596](overlap/README.md)
diverges for every fixed nonzero strength on the unrestricted integral.
The [local profile expansion](overlap/local.md) controls every degree
of its smooth quotient. The [sharp trace](overlap/hard_trace.md)
and [Poisson estimate](overlap/poisson.md) give a high-to-low factor
tending to $\exp(3c/\pi^2)$ at squared strength $c/\log\beta$.
The low integral through $\sqrt{\log\beta/\beta}$, including the physical
$1/N$ window, remains uncontrolled. See [review](overlap/review.md).

The [minimum-distance review](min_distance_review.md) verifies the
rectangular projections and the free estimate. A [refinement](refinement.md)
extends the separation range through $c\sqrt{\beta/\log\beta}$ and yields
$A_2^{\rm sep}\ge98304(\log\beta-\log\log\beta)-C$. It also checks the
two-band improvement of the energy error. See its [review](refinement_review.md).

## Wilson–Majorana sources and the Ward signal

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. The
[signed integral estimate](wilson/README.md) uses the original
Wilson action with $\beta=4/g^2$ in the same logarithmic regime,
negative Majorana exponent, all sixteen spin signs and
$$
 -\alpha_*g^2+(C_*+1)g^{2+2/17}\le m\le0 .
$$
[Point sources](wilson/point.md) cost a fixed factor per pair with
exponential suppression by the minimum total Euclidean pairing distance,
including the lower endpoint. The local composite partition is zero
free at total budget $\log(5/4)$. At the physical benchmark $t=N/3$,
$\beta=4\log N$, both indicated normalized Ward signals tend to zero
on this entire interval. The critical signed numerator, determinant
margin and admissible common trajectory remain open.
See the [source review](wilson/review.md) and [point review](wilson/point_review.md).

## Reproduction and next estimates

Run the following here with the input assessment files unchanged.
Python 3.14.3 passed all 26 programs including the continuation. The [score checker](check_scores.py)
also accepts the path to a checkout containing the pinned files.

```sh
for f in check*.py overlap/check*.py wilson/check*.py
do
  python3 -I -B "$f" || exit 1
done
```

The checks include 52,248 harmonic and spin comparisons, 15,891
tree-change matrices, 4,907,522 ordered geometric pairs, 96 doubled
Pfaffian fixtures and 31,161 Wilson checks. They are finite diagnostics.
The uniform statements use the analytic arguments and cited inputs.
The separate reviews are internal AI checks, without external human
refereeing or formal verification.

For the transported overlap norm one direct next estimate is the strict
fixed-probe bound in [terminal §2](terminal.md). The mixed test of
[forest §4](forest.md) is a stronger alternative that would suppress
noncontact terms. For Wilson the next estimate must reach a mass
supporting the prescribed Ward readings, or control the normalized
quotient as both readings become small. The [audit](assessment.md)
specifies the remaining requirements on both routes.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
