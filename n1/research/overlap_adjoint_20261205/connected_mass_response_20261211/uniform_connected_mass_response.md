# Uniform connected mass response of the complete first overlap block

Issue [305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Human operator: Li Botao (李博滔). Author: ChatGPT GPT-6 Astra Pro,
internal task agent /root/overlap. Date: 11 December 2026, Asia/Shanghai.
Route: adjoint overlap. Criteria addressed: the first-fiber supplier in
B08.5 and C15. Input main: 30547abd7e244914dc7db866fa854e93794b83bb.
Integration continuation: d7953d64058acec31b4937c3bfa89d5de879fc0b.
Scope: analytic first-fiber supplier; separately signed reviews determine
acceptance. The immutable supplier manifest is [sources.json](sources.json).

The new assertion is a restricted-domain version of the absolute connected
sum in equation (15) of
[the complete mass-response calculation](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/30547abd7e244914dc7db866fa854e93794b83bb/n1/research/overlap_adjoint_20261205/local_mass_full_output_identification.md),
on the intrinsic coarse domain of the proved first compact block. The
estimate includes its higher-source counterparts and retains the scalar
Pfaffian response. The source's supremum over all positive-weight fibers
on a critical trajectory, with its physical row factors, is not proved.
The corresponding estimate after the original coarse integration and
division by the original physical vacuum is likewise not proved.

## 1. Original integral and exact insertion

Use the original notation and normalization of C04 and the pinned
even-coupling theorem:

\[
L=D+Q^\sharp Q,\qquad G=L^{-1},\qquad H=GC_f^{-1},\qquad
M=\sqrt3GQ^\sharp,\qquad A_c=3C_c(1-QGQ^\sharp).
\tag{1}
\]

The full density on a hard gauge fiber is the original Haar integral of

\[
\prod_pW_\beta(U_p)\,3^{-6V_c}\operatorname{Pf}(C_fL)
\exp\left[
\frac12\chi^TA_c\chi+\eta^TFM\chi+
\frac12\eta^TFHF^T\eta\right].
\tag{2}
\]

It has all 240 independent compact links and all 80 orbit variables per
coarse cell, the original temporal antiperiodic seam and every original
Majorana and source coordinate. Orbit-dependent rows remain inside the
orbit Haar integral. The notation
\(\langle\cdot\rangle_{0,\mathrm{fiber}}\) is exactly the normalized
positive lifted gauge law in Section 3 of the mass-response source:
its density is \(\prod_pW_\beta\operatorname{Pf}(C_fL)\), divided by its
own fiber integral. It is not the physical vacuum law after integrating
the retained Majorana field.

The existing local mass source is exactly equations (1)--(4) of
[local_mass_spurion_full_sources.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/30547abd7e244914dc7db866fa854e93794b83bb/n1/research/overlap_adjoint_20261205/local_mass_spurion_full_sources.md),
Git blob f147a4b3a61fe622be2d04e432dcf75577bb3149:
\[
D_m=m+(1-m)^{1/2}D(1-m)^{1/2}.
\tag{3}
\]
Here \(m\) is multiplication by the original scalar \(m(x)\), and the
square root is the branch equal to one at zero. At constant mass this
is the original \(D_m=m+(1-m)D\). For an arbitrary variation of that
multiplication operator,
\[
\left.dD_m[\dot m]\right|_{m=0}
 =\dot m-\frac12(\dot mD+D\dot m).
\tag{4}
\]
The charge transpose identities and the fact that \(C_f\) commutes with
the scalar multiplication operator give
\[
\begin{aligned}
\left.d\log\operatorname{Pf}(C_fL_m)[\dot m]\right|_{m=0}
&=\frac12\operatorname{Tr}
 G\left[\dot m-\frac12(\dot mD+D\dot m)\right]\\
&=\frac12\operatorname{Tr}\dot m\,G(1-D)\\
&=\sum_x\dot m(x)\,
 \frac12\operatorname{tr}_x[G(1-D)]_{xx}.
\end{aligned}
\tag{5}
\]
For the middle equality, the two terms containing \(D\) have the same
trace: transpose the complete ordered product, use
\(D^TC_f=C_fD\), \(G^TC_f=C_fG\), and then cyclicity of the complete
trace. This works with every multiplication operator \(\dot m\); it
therefore proves the stated local density, without assuming commutation
of \(D\) and \(G\). The trace at \(x\) contains all twelve spinor and
adjoint-colour coordinates.

The first lifted inverse is bounded on the whole physical collar.
No inverse of the physical \(D\), and no division by its Pfaffian, occurs
in (1)--(5). Fine zero-mode saturation in (2) is unchanged.

To isolate the score term that was open in (15), differentiate only the
lifted Pfaffian with respect to (3), holding the displayed Schur/source
exponent fixed. This is a calculation of one specified insertion in the
original law, not a definition of a different physical mass trajectory.
For every \(x\), the exact connected response is
\[
\begin{aligned}
&\left.\frac{\partial}{\partial m(x)}
\log
\frac{
\left\langle
 \exp\!\left[\sum_y m(y)\frac12
                    \operatorname{tr}_y[G(1-D)]_{yy}\right]
 \exp\!\left[\frac12\chi^TA_c\chi+\eta^TFM\chi+
                     \frac12\eta^TFHF^T\eta\right]
\right\rangle_{0,\mathrm{fiber}}
}{
\left\langle
 \exp\!\left[\sum_y m(y)\frac12
                    \operatorname{tr}_y[G(1-D)]_{yy}\right]
\right\rangle_{0,\mathrm{fiber}}
}
\right|_{m=0}\\
&\quad=
\sum_{j\ge1}\frac1{j!}
\left\langle
\frac12\operatorname{tr}_x[G(1-D)]_{xx};
\underbrace{
\frac12\chi^TA_c\chi+\eta^TFM\chi+\frac12\eta^TFHF^T\eta;
\ldots;
\frac12\chi^TA_c\chi+\eta^TFM\chi+\frac12\eta^TFHF^T\eta
}_{j\ \mathrm{arguments}}
\right\rangle^{\mathrm{conn}}_{0,\mathrm{fiber}}.
\end{aligned}
\tag{6}
\]
The connected bracket has precisely the partition definition in the
mass-response source. The series terminates in the complete finite
Grassmann algebra. The auxiliary scalar exponential in (6) is used only
to take its first local mass derivative. Higher derivatives of that
exponential are not asserted to be higher derivatives of the physical
mass family (3).

At zero original sources, the degree-two coefficient of (6) is exactly
\[
\operatorname{Cov}_{0,\mathrm{fiber}}
\left([3C_c(1-QGQ^\sharp)]_{Xa,Yb},
       \frac12\operatorname{tr}_x[G(1-D)]_{xx}\right).
\tag{7}
\]
The original full spinor and colour indices \(a,b\) are retained. Every
higher even retained degree gives the corresponding term in the second
line of (14) of the mass-response source.

## 2. An actual rooted bound for the inserted local density

The guarded finite-chunk source supplies the exact complete networks for
\(G\) and \(1-D\). Use its weighted row/column norm and its both-endpoint
rooted norm \(B_s\). Joining an endpoint of the two actual networks and
taking the full trace gives the fine-site rooted bound
\[
6\left[
 B_s(G)\,\|1-D\|_s+\|G\|_s B_s(1-D)
\right].
\tag{8}
\]
This is an absolute bound on the sum of the local score densities, rooted
at a fixed site before summing all possible marked \(x\). It is not a
sum of volume many unrelated operator-norm estimates. The factor six
is the trace bound twelve times the coefficient \(1/2\) in (5).
Each closed network contains its marked \(x\), so that label has a
physical attachment to the same connected support.

To form coarse-cell roots, sum each imported fine-site bound over the
81 fine sites of the cell. Thus the same displayed expression with
coefficient 486 is a coarse-root bound before the fixed whitening
enlargements. The latter enlargements, their actual incidences and the
coarse-response attachment paths are counted exactly as in Sections
4--5 of the even-coupling source. No fine root is reused as a coarse
root without this incidence sum.

All terms in (8) are known input network bounds. They are not bounds
assumed for a differentiated gauge integral. For clarity, the actual
construction is as follows.

1. Concatenate the guarded \(G\) networks with the complete \(1-D\)
   networks, retaining their full ordered matrix products. Close their
   endpoints at \(x\) and take the full trace. The product rule for
   \(B_s\) proves (8).
2. Retain every finite network support and the marked site \(x\).
   Subtract its value at the actual stationary field \(v^*\), using
   precisely the same label for the two terms. This doubles its
   supremum bound at most. No physical source is discarded.
3. Smooth guarded finite entries are those of Section 1 of the real
   coarse-jet source. They agree with the original entries throughout
   a neighborhood of every physical tuple, including rough tuples
   weighted by the original collar. All fixed-order derivatives have
   finite global extension bounds.
4. A derivative through a word replaces finitely many factors by their
   actual differentiated finite entries. For \(k\) coarse derivatives
   and at most two coupling derivatives, the number of position choices
   is bounded by a polynomial of degree \(k+2\) in the word length.
   Products in (8) introduce one further finite convolution, already
   bounded by the row/column norms. The remaining chunk factors retain
   their geometric ratios. For each ratio \(0<q_N<1\), the required
   sums are bounded by the actual finite prefactors times
   \[
   [(q_N\,d/dq_N)+1]^{k+3}(1-q_N)^{-1}.
   \tag{9}
   \]
   This is a finite explicit derivative of a geometric series.
5. The differentiated stationary values and \(T_J\) use the existing
   inverse/local-vertex trees. Root at the marked \(x\), any original
   source root, or a path site before summing the other tree labels.
   The path-site anchored estimates in the real-jet source give a
   finite bound at each fixed \(k\). These paths add weight and
   rooted incidence; they do not add Gaussian coordinates or alter
   primitive compatibility.

The first-lift locality estimate alone would not suffice for this
argument: ball supports can grow faster than their length decay.
Equation (8) uses the separately proved absolute finite-chunk networks
with their positive volume-of-support reserve.

## 3. One mass occurrence in the full compact gas

Fix \(k\ge4\), tori with every coarse period at least nine, and the intrinsic domain
\(\theta(B)\le\theta_0/2\), retained radius \(h_\chi=2\), original-source
radii, and physical bare mass zero as the even-coupling source. The raw
original rows have the same declared gauge-derivative budgets through
order \(k+2\); no unbounded row response is silently admitted. All
guards, network lengths and Gaussian cutoffs are fixed before varying
\(g\). Choose a smaller common positive support reserve where needed.

Give a first local mass occurrence the same bookkeeping weight \(\rho\)
as the existing real coarse jets, decreasing \(\rho>0\) once if needed.
The norm sums over all positions \(x\) of this occurrence inside each
connected network, then takes the supremum over one fixed root. It
does not first take a supremum separately for every \(x\) and then
sum those suprema. Only the first Taylor jet in the local masses is
used. The physical Grassmann/source algebra remains complete.

Insert, as exact globally expanded factors, the first mass jet of
\[
\exp\left[
\sum_x m(x)\left\{
\frac12\operatorname{tr}_x[G(1-D)]_{xx}(U)
-
\frac12\operatorname{tr}_x[G(1-D)]_{xx}(v^*)
\right\}
\right].
\tag{10}
\]
Its connected finite-network labels are those just constructed.
At first mass degree each exponential factor contributes its exact
linear occurrence. Equation (8), the doubled bound for subtraction,
the finite whitening incidences and the fixed real-jet trees give a
finite primitive sum. Choose \(\rho\) so that this additional sum is at
most \(a/32\). This is a constructive choice from input word bounds.
It does not require computing a covariance or differentiating an
already integrated density.

The subtraction in (10) is a constant on the gauge fiber for every
marked \(x\). Its exponential cancels exactly between the numerator
and denominator in (6). The same subtraction makes every inserted
factor zero at \(g=0\) after \(u=gT_J\phi\). At arbitrary original
sources this remains true before the orbit integration.

The new factors are expanded globally and joined according to their
actual supports, exactly as the additional \(I_X\) factors in Section 3
of the input-stability source. Their supports may meet rough components;
their bounded matrix networks and all original rough integrals remain.
They do not remove a positive action factor, change a good/bad event,
divide by a vanishing collar, or introduce a new physical cutoff.

Two \(g\) derivatives of a finite score entry give at most two factors
of \(T_J\phi\). Coarse marks add the same stationary and whitening
responses as before. Thus the full term, including the old differentiated
scalar action, still has Gaussian degree at most \(3(k+2)\).
Two derivative occurrences on the same entry are kept together.
The one shared rough-precision estimate (10)--(12a) of the even-coupling
source applies unchanged to the complete marked term. Every rough
primitive, marked or unmarked, uses its weakened tail, since the added
score network can place Gaussian coordinates inside an otherwise
unmarked rough union.

Let \(N_1,N_2\) have the existing meaning of the primitive first and
second coupling derivative budgets, now computed in this extended
first-mass-jet norm. Their construction is the same exact word,
Gaussian-moment, animal and anchored-path sum as Section 5 of that
source, with the score labels (8)--(10) included. In particular their
finiteness follows from (9) and the unchanged finite rough animal sums.
Choose the existing \(r_g\) by the same prescription
\[
r_g=\min\left\{1,\frac{a}{128(1+N_1+N_2)}\right\}.
\tag{11}
\]
The unmarked/coarse-marked old budget can be chosen at most \(3a/16\).
The complete budget with the one local mass occurrence and two coupling
occurrences is therefore at most
\[
\frac{3a}{16}+\frac{a}{32}
 +2r_gN_1+r_g^2N_2
\le\frac{15a}{64}<\frac a4.
\tag{12}
\]
The unchanged connected-tree estimate gives a complete logarithm with
norm at most \(a\). Extracting the two coupling occurrences gives
\(\|\partial_g^2\log(\mathrm{complete\ gas})\|\le a/r_g^2\)
in this extended mass/coarse/source norm.

The exact mass insertion has no explicit \(g\) dependence in the original
compact variables. The transformation \(g\mapsto-g,\phi\mapsto-\phi\)
therefore preserves it, including every source and orbit variable.
The complete gas is even in \(g\). The same uniform dominated derivative
argument as the source proves that it is \(C^2\) at zero. At first mass
degree its value at \(g=0\) vanishes by (10). Consequently
\[
\left\|
\sum_x m(x)\,
\left.\partial_{m(x)}
 \log(\mathrm{complete\ gas})(g)\right|_{m=0}
\right\|_{\le k,\rho}
\le\frac{a g^2}{2r_g^2}.
\tag{13}
\]
Here the displayed mass jet refers to the score insertion (10).
The factor \(1/2\) is the integral
\(\int_0^1(1-t)\,dt\); it is not inferred from evenness alone.
The norm bound includes its scalar coefficient. Keeping only the
positive retained/source coefficients for the purpose of the inequality
does not enlarge that bound.

## 4. The previously missing connected sum

Equation (6) is exactly the positive-field-degree part of the mass jet
in (13). Its scalar part cancels when normalizing by the same lifted
fiber integral. The external exact scalar factors of the physical
compact block and the retained reference quadratic have zero mass
derivative for the isolated score insertion (10). The source-bearing
stationary orbit integral also has zero such derivative. Thus there is
no omitted scalar or orbit term in this identification.

For each fixed pair of original full retained indices \(Xa,Yb\),
coefficient extraction at \(h_\chi=2\) and at mass weight \(\rho\) gives
\[
\boxed{\displaystyle
\sum_x
\left|
\operatorname{Cov}_{0,\mathrm{fiber}}
\left([3C_c(1-QGQ^\sharp)]_{Xa,Yb},
       \frac12\operatorname{tr}_x[G(1-D)]_{xx}\right)
\right|
\le \frac{a g^2}{8\rho r_g^2}.}
\tag{14}
\]
The factor eight is \(2\cdot 2^2\): the Taylor factor two in (13) and
the two retained-coordinate weights. Identical Grassmann indices give
zero. For a distinct ordered pair the coefficient of
\(\chi_{Xa}\chi_{Yb}\) in \(\chi^TA_c\chi/2\) is exactly the corresponding
skew entry of \(A_c\), with its original ordering sign. No extra factor
two is introduced.

The absolute mass-site sum is justified before summing connected
coefficients by the first-mass-jet norm in Section 3. The same reasoning
retains the proved positive connected-support weight and all real
coarse jets through \(k\). Uniformity is in the box, the intrinsic
coarse field and \(0<g\le g_0\), after the fixed choices above.
It is a finite constant for the small-background first-fiber subdomain
of source equation (15), with an additional \(g^2\) bound. It is not the
full critical-domain supremum written in that source equation.

For arbitrary original sources, (13) bounds the entire right side of
(6), at every retained/source degree in the same radius. In particular
all higher even score-cumulant sums in the second line of source (14)
have this absolute rooted bound. Gauge-dependent, coincident and
saturated source coefficients are included through the complete C04
polynomial.

## 5. The full mass derivative also differentiates the source blocks

The score response is only one part of a physical mass derivative.
For the original constant mass, at zero and at fixed raw row definition,
the complete ordered derivatives are
\[
\begin{aligned}
\partial_mG&=-G(1-D)G,\\
\partial_mA_c&=3C_cQG(1-D)GQ^\sharp,\\
\partial_mM&=-\sqrt3G(1-D)GQ^\sharp,\\
\partial_mH&=-G(1-D)GC_f^{-1}.
\end{aligned}
\tag{15}
\]
For local mass marks replace the middle \(1-D\) by the complete
variation (4), with its order unchanged. Explicit mass derivatives
of an original row or current are added by the ordinary graded
product rule before coefficient extraction.
Equation (17) below is asserted for the original mass-independent raw
rows. Extending it to a mass-dependent row or current additionally
requires a finite rooted norm for its first mass derivative and its
coarse/gauge derivatives through the same order. Those bounds do not
follow merely from the unmarked row's gauge-derivative budget.

Differentiating the full normalized logarithm of (2) gives the sum of
(6) and the connected series with one differentiated argument
\[
\frac12\chi^T(\partial_mA_c)\chi
 +\eta^TF(\partial_mM)\chi
 +\frac12\eta^TF(\partial_mH)F^T\eta ,
\tag{16}
\]
with coefficient \(1/(j-1)!\) when the other \(j-1\) arguments are the
complete undifferentiated exponent in (2). This is the full-source
version of both lines of the original mass-response equation (14).
In particular the two source terms in (16) are present.

Their absolute networks are obtained by one further concatenation
of the same \(G\) and \(1-D\) networks, the exact finite \(Q^\sharp\),
and the original rows. A local mark is placed on the multiplication
operator in (4); its endpoints and connected support are retained.
The weighted product rule used in (8) bounds all these networks,
including marked sites between the two inverse factors. The finite
word-position increase is at most another fixed polynomial in length,
so the same geometric derivative in (9), enlarged to degree \(k+5\),
remains finite.
Its real coarse derivatives and two coupling derivatives have exactly
the Gaussian-moment bounds of Section 3.

Therefore the same construction, choosing \(\rho\) and \(r_g\) once for
both the scalar insertion and (16), proves the complete first local
mass jet of the physical endpoint comparison:
\[
\left\|
\sum_xm(x)\left.\partial_{m(x)}
\left[
\log(\mathrm{full\ compact\ density})(g,m)
-
\log(\mathrm{full\ stationary\ density})(g,m)
\right]\right|_{m=0}
\right\|_{\le k,\rho}
\le\frac{a g^2}{2r_g^2}.
\tag{17}
\]
The stationary density is exactly equation (5) of the even-coupling
source, with (3) in every \(L,G,H,M,A_c\) occurrence and with its full
orbit integral. Its Wilson, Haar, Hessian, \(g^{720V_c}\), thermal and
\(3^{-6V_c}\) factors are retained. The mass extension is needed here
only at first jet. Equations (8)--(9) of the pinned local-spurion source
give the already proved simultaneous tube
\(\sup_x|m(x)|\le1/1248\), \(\|L_m^{-1}\|\le312\), justifies the
differentiated ordered inverse and Pfaffian formulas on every original
physical field. The positive scalar branch at mass zero fixes the
first-jet logarithm.

To obtain (17), construct the inserted derivative of every retained,
mixed and contact network before gauge integration. Retain its
stationary value in the same reference position as the unmarked source
term. For arbitrary rows, stationary source terms and their mass
derivatives remain inside the orbit integral in the gas. They need
not vanish at zero coupling. The mass derivative of that complete
stationary orbit integral remains in the second logarithm of (17);
it is not replaced by one orbit representative.

The proof of (11)--(12) with the additional, finitely budgeted derivative
labels gives the same bound for the complete mixed second coupling
derivative of the first mass jet. Evenness and the \(C^2\) integral
Taylor identity are then applied to the difference of that mass jet
at \(g\) and at zero, retaining its generally nonzero zero-coupling
value. This is precisely the derivative of
\(\log(\mathrm{complete\ gas})(g,m)-
\log(\mathrm{complete\ gas})(0,m)\). The endpoint identity in Section 2
of the even-coupling source therefore gives (17), without any
individual vanishing assertion for these source-bearing mass marks.
The scalar and Schur/source insertions are alternatives at first mass
degree, so one joint sum of their primitive envelopes suffices.

Thus the connected sums in the first line of source (14) also have
uniform local first-fiber bounds, after their explicit stationary
derivative is restored. Equation (17) does not assign an \(O(g^2)\)
bound to that nonzero stationary derivative.

## 6. Physical boundary of the result

The estimates use the exact original compact first block and the same
complete source algebra on \(\theta(B)\le\theta_0/2\). They close the
displayed conditional mass-score sum and its complete-source insertion
version on this domain. They do not include coarse outputs outside
that domain, replace the lifted fiber scalar by the original physical
partition, or establish that a preceding actual output enters a later
input domain.

For the physical Ward mass the unchanged derivative at fixed output
coupling is
\(\partial_m-(\partial_m\beta_0/\partial_\beta\beta_0)\partial_\beta\).
The conversion still requires the actual nonzero uniform response
\(\partial_m\mathfrak m|_{\beta_0}\). Neither that denominator nor a
critical physical source bound follows from (14) or (17). No
renormalized continuum soft-mass coefficient, supersymmetric current,
continuum limit or further milestone credit is claimed.

The required next estimate remains the full physical coarse integral
of these connected insertions with the original unsquared vacuum
denominator and the prescribed physical row factors, on one admitted
coupled trajectory. The first-fiber bound alone does not imply it.
