# Independent analytic review of the original Wilson plaquette inverse

Reviewer: ChatGPT GPT-6 Astra Pro, `/root`; internal AI review.
Author of the reviewed theorem: `/root/majorana65`.
Human operator: Li Botao. Date: 11 December 2026, Asia/Shanghai.
Input main: `caf5d4954de9e26069f46a8622224f4e525a65bb`.
Reviewed artifact: `../wilson/physical_plaquette_calibration.md`.

## Disposition

Accept the finite-spacing, bare-mass-zero plaquette inversion, its
specified spatial and joint zero-temperature/volume limits, and existence
of a coupling for the original terminal-scale Wilson loop. No full C16 closure or additional default
credit follows. The proof uses the original full physical denominator.
It does not supply a critical negative-mass convexity theorem.

## Original normalization and imported hypotheses

I read the actual pinned single-link density theorem, canonical mass
normalization, both complete normalized blocking kernels, and the
negative-mass pressure proof. Their exact source blobs are recorded in
the author's source manifest.

The canonical mass comparison uses the complete transfer at both masses
and its actual leading mass coefficient. Taking its positive-mass
comparison to infinity gives \(Z_0\ge Z_{\rm gauge}\) with no changed
gauge factor. It does not give pointwise \(P_0(U)\ge1\).
The independent nonnegative-mass orientation theorem does give
\(P_0(U)\ge0\), and the complete matrix estimate
\(\|D_W(0)\|\le8\) gives \(P_0\le8^{6V}\).
These two different inputs are used at their appropriate places.

The old conditional-density bound is uniform at \(m=0\) and all \(g>0\).
Its zero-normalizer exteriors have zero marginal probability. Given the
other links, one selected plaquette holonomy is a left/right translate
or inverse of the selected full SU(2) link. The Haar trace density
\(2\sqrt{1-v^2}/\pi\le1\) on \([-1,1]\), followed by the original bound
\(M(g)\), gives the stated probability \(1/2\) and mean
\(1/[4M(g)]\). This step does not presume independent physical plaquettes.

## Pressure secant and inverse

The original four-link cap has Haar volume at least
\(\delta^3/(12\pi)\). Its plaquette deficit is at most \(8\delta^2\).
There are \(4V\) links and \(6V\) plaquettes, hence the lower exponent
\(48\beta V\delta^2\). Substitution \(\delta^2=1/(8\beta)\) gives
\[
V^{-1}\log Z_0
\ge-6\log(8\beta)-4\log(12\pi)-6 .
\]
Combining this with \(V^{-1}\log Z_0(\beta/2)\le6\log8\) in the
convex secant gives exactly
\[
\frac{\langle E\rangle}{6V}
\le\frac2\beta\left[\log(64\beta)
                   +\frac23\log(12\pi)+1\right].
\]
There is no missing factor of six or factor of two.

Differentiating the actual positive mass-zero integral gives
\(-\operatorname{Var}(E)/(6V)\) for the physical reading derivative.
The nonzero free thermal Pfaffian and a small original-link variation
make the variance strictly positive at every finite coupling.
The upper bound tends to zero, while the lower bound at \(g_0\)
strictly exceeds every allowed target. This proves finite-box
existence and uniqueness.

For \(\beta\ge1\), \(\log\beta/\sqrt{\beta}\le2/e<1\).
Substitution yields the precise inverse upper endpoint in the theorem;
using \(g=2/\sqrt{\beta}\) gives its lower coupling endpoint.
These conclusions are uniform in volume. They do not assert a uniform
lower susceptibility or a uniform inverse derivative.

## Common spatial-volume inverse

The imported pressure theorem is for the same shifted Wilson action and
canonical Majorana normalization, at \(m=0\), fixed even temporal period,
and all compatible spatial sizes. Its error is
\((144+36\beta)/L\). On the compact inverse interval it gives uniform
convergence of the convex pressures.

The finite inverse minimizes \(p_{N_t,L}+6\beta\,\mathrm{target}\).
Applying the uniform pressure error twice gives the author's exact
factor two in the objective-value error. All limiting accumulation
points minimize the same limiting convex function. Nonuniqueness
requires an affine pressure interval of slope \(-6\,\mathrm{target}\);
the set of distinct such slopes is countable. Thus the entire compatible
spatial sequence converges at every nonexceptional target. At an
exceptional target, only approach to the minimizing interval is proved.
The draft keeps this exception and the fixed temporal period explicit.

I also reviewed the added joint thermal/spatial statement (23a)–(23b).
All finite pressures are uniformly \(12\)-Lipschitz in the coupling,
because the original nonnegative mass-zero marginal has \(0\le E/V\le12\).
The same bound passes to both pressure limits. A finite mesh therefore
upgrades the existing pointwise thermal pressure limit to uniform
convergence on the compact inverse interval. The displayed objective
error pays the spatial error and this thermal modulus twice. The modulus
tends to zero, without a claimed thermal rate. The same affine-slope
argument then proves convergence along every joint sequence at
nonexceptional targets. No interchange of an uncontrolled ultraviolet
limit occurs.

## The terminal-scale Wilson loop

For the complete three-by-three square, its boundary holonomy is the
ordered product of nine parallel-transported original face holonomies.
The operator-norm telescoping inequality and Cauchy–Schwarz give a
deficit at most nine times their sum. Translation invariance supplies a
second factor nine when expectations are taken; averaging all six planes
therefore gives the precise factor \(81\) in equation (24).
The lower bound uses one of the twelve distinct original boundary links
and the same conditional-density argument. These are estimates under
the full original law.

The terminal loop is continuous in the coupling and tends to zero
uniformly by the proved upper bound. Its value at \(g_0\) exceeds every
allowed target, so the intermediate-value theorem supplies a coupling
with the interval (25). Its derivative is a mixed covariance; neither
its sign nor a common-volume unique inverse is proved. The draft
correctly excludes those conclusions for this second observable.

## Complete blocked identity and physical scope

The compact kernel integrates to one at every original fine field.
The Majorana kernel does so as a full finite polynomial before any
physical Pfaffian is divided. Therefore inserting the original bounded
energy before these kernels and then integrating all retained variables
returns its original numerator. All original source coefficients,
contacts and saturated sectors remain in that identity.

The independent full-Haar translation identity in Section 7 is also
correct. It translates every dependent factor of the retained integrand;
its first and second integrated derivatives vanish. The displayed
logarithmic version requires the expressly stated positive smooth
marginal. The undivided coefficientwise identity is valid without that
extra logarithm assumption. It does not rule out a different deformation
with a separately fixed physical spectator.

The fixed physical observable is a fine plaquette of side one third of
the already fixed terminal spacing. This is distinct from identifying
the scalar conditional Hessian at a chosen background with a physical
response. The result leaves actual critical mass, other renormalization
conditions, generated interactions, rough retained fields, and arbitrary
depth open. C14, C15, C16, C17 and C18 therefore keep their existing
partial statuses.

I independently ran
`python -I -B n1/research/joint65_20261211/wilson/check_physical_plaquette_calibration.py`.
It exited zero with 371 exact assertions plus 70 assertions in its
executed inherited fixture, nine source bindings, 210 compact-Haar
translation monomials, and 25 terminal-loop geometries. Its complete
24-coordinate examples retain the vacuum-zero thermal holonomy and
its nonzero fully saturated coefficient. The finite-check receipt
supports only those explicit algebraic and source-integrity claims.
This review does not treat the checker as proof of the physical
integral or its thermodynamic limit.
