# Original-vacuum Wilson plaquette calibration after every retained field is integrated

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
`/root/majorana65`. Date: 11 December 2026, Asia/Shanghai.
Input main: `caf5d4954de9e26069f46a8622224f4e525a65bb`.
Route: Wilson–Majorana. Existing coordination: Issues #134, #153 and #270.
Scope: `n1/research/joint65_20261211/wilson/`.
First missing estimate addressed: a prescribed gauge reading in the original
physical vacuum normalization after the retained compact and Majorana
variables have also been integrated. This is distinct from the conditional
background-response inverse in PR #429. It supplies no new default partial
award: C16 is already partial.

## 1. Complete statement and exact physical datum

Keep the original ordinary Wilson gauge weight, all four spinor and three
adjoint-color entries, the canonical negative Majorana exponent and Berezin
orientation, every original source coefficient, spatial periodicity and the
antiperiodic temporal seam. The temporal holonomy is Haar integrated. Work at
bare mass zero. This value is not asserted to be the interacting critical
mass.

Use the original pressure notation: `V` is the number of fine spacetime
sites and `E` is the sum of the six positively oriented plaquette deficits
per site. In the exact normalization used by the first-step packet,

\[
 E(U)=\sum_p\left(1-\frac12\operatorname{Tr}_{\mathbf2}U_p\right),
 \qquad S_W=4E,\qquad \beta=\frac4{g^2},\qquad 0\le E\le12V.
 \tag{1}
\]

All lattice periods are at least three and the temporal period is even.
The original first factor-three block is available on its compatible
subfamily: the fine periods are three times the admitted coarse periods.
Fix its terminal physical spacing first. Then each fine plaquette in (1)
has a fixed positive physical side, one third of that spacing.

The physical reading is the original expectation `⟨E⟩/(6V)`. Translation
invariance makes it the expectation of the average of the six oriented
plaquettes based at one fine site; it is not an expectation of a conditional
coarse action. Its scalar value is denoted below by `target` only when it is
prescribed as physical data.

Retain the exact previous single-link density constant

\[
 M(g)=\frac{e\pi^2 4^{27}49^6}{32}
             \left(1+\frac{48\sqrt3}{g^2}\right)^3.
 \tag{2}
\]

The following bounds hold for the fully integrated original mass-zero law:

\[
 \boxed{\displaystyle
 \frac{\langle E\rangle_{0,\beta}}{6V}\ge\frac1{4M(g)}
 \quad(\beta>0),}
 \tag{3}
\]
\[
 \boxed{\displaystyle
 \frac{\langle E\rangle_{0,\beta}}{6V}
 \le\frac2\beta
       \left[\log(64\beta)+\frac23\log(12\pi)+1\right]
 \quad(\beta\ge1/8).}
 \tag{4}
\]

The reading is real analytic and strictly decreasing in `β` at every finite
admitted box, and tends to zero as `β` tends to infinity, uniformly in the
box. Let `g_0` be any fixed admitted first-step coupling radius, reduced to
`g_0≤2` if necessary. For every prescribed

\[
 0<\mathrm{target}<\frac1{4M(g_0)},
 \tag{5}
\]

there is exactly one positive bare coupling in every admitted finite box
whose original physical reading equals `target`. The coupling satisfies

\[
 \boxed{\displaystyle
 \frac{\mathrm{target}}
 {\,2+\log64+\frac23\log(12\pi)\,}
 \le g<g_0.}
 \tag{6}
\]

Equivalently its unique inverse temperature lies in

\[
 \frac4{g_0^2}<\beta\le
 \frac{4\left[2+\log64+\frac23\log(12\pi)\right]^2}
      {\mathrm{target}^{\,2}}.
 \tag{7}
\]

Every constant in (3)–(7) is independent of the number of sites and of the
temporal period. The exact radius `g_0` comes from the complete first-step
input domain, including its original source budgets. Choosing a number in
that coupling interval does not prove that the other next-step hypotheses
hold. The nonperturbative estimates here do not use a perturbative
expansion or a Gaussian replacement of the physical gauge integral.

## 2. Canonical pressure lower bound: a full trace comparison

Write `P_0(U)` for the complete oriented mass-zero vacuum Pfaffian divided
by `Pf(C)`. The inherited accretivity, charge compatibility and positive
orientation give `P_0≥0`, including its zero strata. The original partition
and physical expectation are exactly

\[
 Z_0(\beta)=\int dU\,e^{-\beta E(U)}P_0(U),
 \qquad
 \langle E\rangle_{0,\beta}
 =\frac{\int dU\,E(U)e^{-\beta E(U)}P_0(U)}{Z_0(\beta)}.
 \tag{8}
\]

The canonical transfer theorem proves, at every positive comparison mass,

\[
 Z_0(\beta)\ge(1+m')^{-6V}Z_{m'}(\beta),
 \qquad
 \lim_{m'\to\infty}\frac{Z_{m'}(\beta)}{(1+m')^{6V}}
 =Z_{\rm gauge}(\beta).
 \tag{9}
\]

Consequently

\[
 \boxed{Z_0(\beta)\ge Z_{\rm gauge}(\beta).}
 \tag{10}
\]

These are equations (5)–(7) of the pinned
`wilson_mass_normalization.md`. The exponent `6V`, the leading mass
coefficient and the pure-gauge factor are all in the original canonical
normalization. The comparison takes the entire positive physical transfer
trace before the mass limit. It does not assert `P_0(U)≥1`: that assertion
fails on retained thermal resonances. No physical fermion variable is
removed in (9).

The full original matrix has norm at most eight at mass zero, by equation
(10) of that source. Its dimension is `12V`. The determinant–Pfaffian
identity therefore gives `0≤P_0≤8^(6V)`, and normalized Haar measure gives

\[
 \frac1V\log Z_0(\beta)\le6\log8\qquad(\beta\ge0).
 \tag{11}
\]

## 3. Uniform small-link lower estimate and the physical upper reading

For `0<δ≤1`, retain in each original link integral the upper quaternion
hemisphere with three-vector radius at most `δ/2`. This is only a lower
estimate of the positive pure-gauge integral in (10). All physical fields
and all other gauge configurations remain in (8).

In that chart the Haar density is
`(2π²)^(-1)(1−|q|²)^(-1/2)`. The cap has normalized Haar measure at least

\[
 \frac1{2\pi^2}\frac{4\pi}{3}\left(\frac\delta2\right)^3
 =\frac{\delta^3}{12\pi}.
 \tag{12}
\]

Each such full link obeys
`||U−1||²=2(1−sqrt(1−|q|²))≤2|q|²≤δ²`.
There are four links in every plaquette and each factor is unitary, so
`||U_p−1||≤4δ`. For a full fundamental SU(2) matrix the plaquette deficit
is one half of this operator norm squared. Thus every plaquette contributes
at most `8δ²`, and the complete energy is at most `48Vδ²`. There are `4V`
original positive links. Equations (10) and (12) give

\[
 Z_0(\beta)\ge
 \left(\frac{\delta^3}{12\pi}\right)^{4V}
                  e^{-48\beta V\delta^2}.
 \tag{13}
\]

For `β≥1/8`, choose `δ²=1/(8β)`, which remains in the stated cap domain.
The exact exponents in (13) become

\[
 \frac1V\log Z_0(\beta)
 \ge-6\log(8\beta)-4\log(12\pi)-6.
 \tag{14}
\]

The nonnegative original Pfaffian makes `log Z_0` convex in `β`:

\[
 \partial_\beta\log Z_0=-\langle E\rangle_{0,\beta},
 \qquad
 \partial_\beta^2\log Z_0
 =\langle E^2\rangle_{0,\beta}-\langle E\rangle_{0,\beta}^2\ge0.
 \tag{15}
\]

The supporting-line inequality between `β/2` and `β`, followed by (11)
and (14), gives the complete calculation

\[
 \begin{aligned}
 \frac{\langle E\rangle_{0,\beta}}{6V}
 &\le\frac{\log Z_0(\beta/2)-\log Z_0(\beta)}{3\beta V}\\
 &\le\frac{6\log8+6\log(8\beta)+4\log(12\pi)+6}{3\beta}\\
 &=\frac2\beta
       \left[\log(64\beta)+\frac23\log(12\pi)+1\right].
 \end{aligned}
 \tag{16}
\]

The right side tends to zero independently of the box, proving (4).

## 4. Uniform lower reading and strict finite-box inversion

The pinned `conditional_density_and_full_sources.md`, equation (4), proves
that the single-link conditional density of (8), given every other link,
is at most `M(g)` relative to normalized Haar measure. This is the complete
physical Pfaffian law at mass zero. A vanishing conditional normalizer has
zero exterior marginal probability and is not divided by.

Fix any plaquette and one of its four distinct links. Given the other
links, its holonomy is Haar distributed when that selected link is Haar
distributed, including either orientation of that link. For Haar SU(2),
`tr(U_p)/2` has density `2sqrt(1−v²)/π≤1` on `[-1,1]`. Therefore

\[
 \Pr_{0,\beta}\!\left(
 1-\tfrac12\operatorname{Tr}_{\mathbf2}U_p
       \le\frac1{2M(g)}\ \middle|\ \hbox{all other links}\right)
 \le\frac12.
 \tag{17}
\]

Here `M(g)≥1`, so the indicated threshold lies inside `[0,2]`. The
nonnegative plaquette deficit consequently has conditional expectation
at least `1/(4M(g))`. Integrating the exterior and summing all `6V`
plaquettes proves (3).

All finite-volume derivatives in (15) are justified by compactness. At the
identity gauge configuration the original antiperiodic free Wilson matrix
is invertible; no temporal momentum is zero. Hence `P_0>0` on an open
neighborhood. Varying one full link inside that neighborhood changes `E`.
The original measure therefore assigns positive measure to two open sets
with different energies. Its variance in (15) is strictly positive at
every finite `β`. In particular,

\[
 \frac{d}{d\beta}\frac{\langle E\rangle_{0,\beta}}{6V}
 =-\frac{\operatorname{Var}_{0,\beta}(E)}{6V}<0.
 \tag{18}
\]

At `β=4/g_0²`, (3) is strictly above every target in (5), whereas (4)
tends to zero. Continuity and (18) give one and only one inverse.

For `β≥1`, the elementary maximization of `logβ/sqrtβ` gives its largest
value `2/e<1`. Using (16),

\[
 \frac{\langle E\rangle_{0,\beta}}{6V}
 \le\frac{2}{\sqrt\beta}
       \left[2+\log64+\frac23\log(12\pi)\right].
 \tag{19}
\]

Substituting the right endpoint of (7) into (19) gives at most `target`.
This proves (7), and `g=2/sqrtβ` proves (6). The radius may, for example,
use the concrete prescribed target `1/(8M(g_0))`.

The exact derivative of the inverse is

\[
 \frac{d\beta}{d\mathrm{target}}
 =-\frac{6V}{\operatorname{Var}_{0,\beta}(E)}.
 \tag{20}
\]

No volume-independent lower bound on this variance is inferred from (17).
In particular, a collection of single-link conditional lower bounds does
not justify adding conditional variances of correlated plaquettes.

## 5. Common spatial-volume and zero-temperature inverses

Fix one admitted even temporal period `N_t`, and let the spatial side `L`
tend to infinity through the compatible factor-three boxes. The earlier
original signed pressure theorem proves existence of `p_{N_t}(β,0)` and

\[
 \left|p_{N_t,L}(\beta,0)-p_{N_t}(\beta,0)\right|
 \le\frac{144+36\beta}{L},
 \qquad p_{N_t,L}=\frac{\log Z_{N_t,L}}{N_tL^3}.
 \tag{21}
\]

This is the already proved, unsharpened constant in
`joint65_20261209/wilson/negative_mass_pressure.md`, equation (1). Its
original signed normalization is unchanged. Only its mass-zero restriction
is used here.

Denote the explicit upper endpoint of (7) by `β_+(target)`. On the compact
interval in (7), (21) is a uniform bound with numerator
`144+36β_+(target)`. The limiting pressure is convex, as a pointwise limit
of the convex functions in (15). The finite-box calibrated inverse is
exactly the minimizer of

\[
 \beta\longmapsto p_{N_t,L}(\beta,0)
                          +6\beta\,\mathrm{target}.
 \tag{22}
\]

For every minimizer `β_*` of the same expression with the limiting
pressure, and the actual calibrated finite-box `β`, uniform convergence
gives

\[
 \boxed{\displaystyle
 0\le p_{N_t}(\beta,0)+6\beta\,\mathrm{target}
       -p_{N_t}(\beta_*,0)-6\beta_*\,\mathrm{target}
 \le\frac{2[144+36\beta_+(\mathrm{target})]}{L}.}
 \tag{23}
\]

Both functions minimize on the stated compact interval. Their endpoints
cannot create an omitted minimizer: the lower endpoint has the strict
one-sided decrease supplied by (3) and (5), while (4) and (19) prevent a
later decrease past the upper endpoint. Equivalently one can pass the
finite-box integrated slope inequalities to the limit. This also proves
that the limiting minimizing set is nonempty.

A convex function has more than one minimizer precisely when it is
constant on a nondegenerate interval between two minimizers. Thus the
limiting inverse is unique unless `p_{N_t}(β,0)` has an affine interval
with slope exactly `−6 target`. Distinct maximal affine intervals with
different slopes have disjoint interiors and each contains a rational
number. There are at most countably many exceptional target values.

For every prescribed target in (5) outside that stated set, (23) and
compactness prove convergence of the **entire** spatial-volume sequence
of calibrated couplings to one common value. If a subsequence stayed
away from the unique minimizer, it would have a compact convergent
subsequence with a strictly positive limiting left side in (23), a
contradiction. For every target, including exceptional ones, the distance
of the calibrated inverse to the compact limiting minimizing interval
tends to zero.

The fixed-temperature result is not a uniform inverse-derivative theorem
or a prescribed-target guarantee at an unknown exceptional slope.
Equation (23), rather than an unproved susceptibility bound, is its
quantitative conclusion.

### The joint original thermal and spatial limit

The same pinned pressure theorem, Section 6, proves a finite common pressure
limit along every joint sequence of even `N_t→∞` and `L→∞`, at each fixed
positive `β` and mass zero. Denote this existing zero-temperature pressure
by `p_∞(β,0)`. Its original source proof also shows that `p_{N_t}` decreases
to `p_∞`. The convergence is uniform on the compact interval (7):

\[
 \left|\partial_\beta p_{N_t,L}(\beta,0)\right|
 =\frac{\langle E\rangle_{0,\beta}}{V}\le12.
 \tag{23a}
\]

The same Lipschitz constant passes to both pressure limits. For any desired
positive error, take a finite mesh of the compact interval whose spacing
is less than one forty-eighth of that error. Pointwise convergence of
`p_{N_t}` to `p_∞` holds at every mesh point. Once their finitely many errors
are each less than half the desired error, the two Lipschitz estimates
control the remaining error between mesh points by less than its other
half. This proves uniform convergence without assuming a thermal rate.

For an actual calibrated finite-box `β`, let `β_*` now minimize
`p_∞(β,0)+6β target` on (7). The same two-sided comparison used for (23)
gives the explicit combined objective bound

\[
\begin{aligned}
0\le{}&p_\infty(\beta,0)+6\beta\,\mathrm{target}
       -p_\infty(\beta_*,0)-6\beta_*\,\mathrm{target}\\
\le{}&2\left\{
 \frac{144+36\beta_+(\mathrm{target})}{L}
 +\sup_{\beta'\in[4/g_0^2,\,\beta_+(\mathrm{target})]}
       |p_{N_t}(\beta',0)-p_\infty(\beta',0)|\right\}.
\end{aligned}
 \tag{23b}
\]

The second term tends to zero; no rate is claimed for it. The limiting
minimizer is unique unless `p_∞` has an affine interval with slope exactly
`−6 target`. The countability and compactness argument following (23)
therefore proves convergence of the entire jointly calibrated sequence
to one common coupling for every target outside this at most countable
exceptional set. For every target, distance to its compact minimizing
interval still tends to zero. A target outside the countable union of
this set and the corresponding sets for all admitted even fixed temporal
periods has both conclusions at once.

Thus the same physical scalar condition is compatible with the joint
infinite-space and zero-temperature limit, at fixed positive physical
spacing and bare mass zero. There is no ultraviolet limit here. Nothing
in this argument supplies an inverse susceptibility bound, convergence
of the ordinary/current source hierarchy, a critical mass, or a vacuum
sector with supersymmetry charges.

## 6. A full Wilson loop at the terminal physical spacing

There is also a direct gauge reading whose side is the fixed terminal
spacing itself. At each original fine root and for each of the six planes,
take the ordered original fundamental holonomy around the three-by-three
fine square. Its twelve boundary links all remain distinct on the admitted
first-step boxes. The average of its six normalized deficit expectations
will be called the terminal loop reading in this paragraph. It uses
original fine links; no auxiliary coarse link is substituted for that
physical Wilson loop.

The complete noncommutative product identity for a tiled square writes its
boundary holonomy as a product of all nine elementary plaquette holonomies
transported to one root. Telescoping the difference of that full product
from the identity, using unitarity of every factor and Cauchy–Schwarz,
gives its deficit at most nine times the sum of the nine elementary
deficits. Translation invariance and the average of all six planes give

\[
 \boxed{\displaystyle
 \frac1{4M(g)}
 \le\mathrm{terminal\ loop\ reading}
 \le81\,\frac{\langle E\rangle_{0,\beta}}{6V}.}
 \tag{24}
\]

For the lower bound, condition on all fine links except one boundary
link. The boundary holonomy is a left and right Haar translate of that
link or its inverse. The same exact calculation (17) applies. The upper
bound keeps every interior plaquette, including its noncommuting parallel
transports; it does not replace their holonomies by a sum.

Continuity and (3)–(4) now prove that every target in (5) is attained by at
least one original bare coupling with

\[
 \boxed{\displaystyle
 \frac{\mathrm{target}}
 {81\left[2+\log64+\frac23\log(12\pi)\right]}
 \le g<g_0.}
 \tag{25}
\]

This existence statement uses a positive physical Wilson loop at exactly
the fixed terminal scale after every field is integrated. The derivative
of this reading is a mixed covariance with the complete gauge action;
no sign is proved for that covariance. Hence neither uniqueness nor the
common volume inverse of Section 5 is transferred to this different
reading. The exactly monotone calibration (5)–(23) remains available at
the fixed physical side equal to one third of the terminal spacing.

## 7. Why the conditions are physical after the complete block

Insert the actual normalized 81-path compact kernel and the full normalized
Majorana kernel from the pinned `averaged_compact_block.md` and
`exact_blocking.md`. Integrating every retained compact link and every
retained Majorana variable gives one at each original field configuration.
This identity holds coefficient by coefficient in all original sources.
The fermionic identity is the full polynomial equation (4) of
`exact_blocking.md`; it uses neither an inverse of the mass-zero physical
matrix nor division by its vacuum Pfaffian.

Insert the original bounded gauge observable `E`, or the complete Wilson
loop of Section 6, before this identity.
The numerator in (8) is then exactly the integral of its transported
complete coefficient, and the denominator remains the original `Z_0`.
Consequently (3)–(23) also calibrate the exact blocked description after
all its retained fields are integrated. Gauge-kernel derivatives caused
by `β=4/g²` integrate to zero because that kernel is exactly normalized.
Every rough field, source-saturated coefficient and non-Gaussian retained
interaction remains in the identity. The field-space theorem used here
does not claim that arbitrary marked source norms are controlled by the
single scalar reading.

There is a separate exact reason why the previous conditional response
cannot simply be called this physical response. If one translates a
retained link by `bar U→bar U exp(tT)` in the **entire** blocked density,
Haar invariance gives, coefficient by coefficient in the original sources,

\[
 \int d\bar U\,d_C\chi\,
     \mathcal W_g(\bar U\exp(tT),\chi;\eta)
 =\int d\bar U\,d_C\chi\,
     \mathcal W_g(\bar U,\chi;\eta).
 \tag{26}
\]

Here `mathcal W_g` denotes only the existing complete blocked integrand,
and `χ,η,T` are the original retained field, original source list and link
generator. Both the first and second derivatives of (26) vanish. When a
positive integrated gauge marginal is written as `exp(−Γ)`, the same
identity reads

\[
 \left\langle\partial_t^2\Gamma\right\rangle
 =\left\langle(\partial_t\Gamma)^2\right\rangle,
 \qquad \left\langle\partial_t\Gamma\right\rangle=0.
 \tag{27}
\]

The undivided identity (26) is the primary statement and does not require
that logarithm. A conditional curvature at one fixed coarse field can be
nonzero while (26) holds. A physical response requires a specified physical
observable or deformation, such as (1) and (8); a change of integration
coordinates alone supplies none. A deformation that changes only some
factors while keeping a separately specified source fixed is a different
question and is not ruled out by (26).

## 8. Frozen scope and remaining estimate

This proves an original-vacuum-normalized scalar calibration after complete
compact and Majorana integration, volume-independent finite-box inverse
bounds, and the stated common spatial and joint zero-temperature/volume
inverses away from countably many possible affine-pressure slopes.
It also supplies existence, with its
explicit interval, for a full original Wilson-loop calibration at the
terminal physical scale. It improves the research interface
beyond a fixed-coarse-field calibration.

It does not identify zero bare mass with the physical Ward root. At negative
bare mass, pointwise Pfaffian positivity and therefore (15) are unavailable;
the positive thermal trace by itself does not repair that step. The theorem
does not bound the complete original physical current/source norm on a
critical trajectory, solve the other renormalization conditions, control
the complete next-input local interaction norms, or iterate the quantum
blocking theorem. No continuum interaction or supersymmetry witness is
claimed, and the auxiliary pressure minimization is not an ultraviolet
trajectory.

The November donor pressure and complete-density source audit remains
applicable: its normalized Grassmann norm, all-direction reflection,
accumulated scalar and physical Ward-root obligations are separate inputs.
No positive massive donor theorem is used as a massless construction here.

Frozen C16 therefore remains partial. C14, C15, C17, C18 and every other
gate are unchanged. The proposed additional score is exactly zero.

The adjacent exact checker verifies the imported source bytes, the energy
and cap constants, complete spinor/color finite Pfaffian examples including
a vacuum-zero saturated sector, the finite thermal covariance identity,
and compact Haar translation moments. Those finite identities do not
replace the analytic SU(2) and thermodynamic arguments above. A separately
attributed analytic and scope review is required before publication.
