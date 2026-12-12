# One compact block for the complete Wilson current, stress and local contact hierarchy

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
`/root/wilson_dec10`. Date: 10 December 2026, Asia/Shanghai.
Input main: `bd345f8212dc5bd2f684d497edde3888f98a10cb`.
Route: Wilson–Majorana. Bounded companion to the existing Li Botao-owned
Issues [16](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/16)
and [270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270).
Output directory: this directory only. Candidate supplier: E16; no grade
or score is assigned here.

## 1. New statement and the comparison that prevents duplicate credit

At the actual initial Wilson block, at bare mass zero, one exact marked
fine integral admits a connected coefficient expansion simultaneously for
all sixteen components of the original spinor current, all sixteen
components of the actual displacement stress, and every finite ordered
local supersymmetry or displacement contact of these insertions. The
complete original source polynomial is retained. The new coefficient norm
has explicit positive radii for every contact order, one common scalar
normalization, a connected-support tail and a full compact-complement
bound. All fine gauge, independent forest Haar and fine Majorana variables
are integrated before the resulting logarithm is read.

The real retained curvature domain and the coarse Taylor radius are fixed
positive constants independent of the coupling. They are exactly the
strict intrinsic domain of the original complete compact-block theorem.
This removes a specific older hypothesis for these joint marked insertions.
The historical
`stage45_october_curved_composites_20261128/conditional_composite_sources.md`,
blob `5eabe7c683623fd08993813101db19bdd6d21064`, already bounds finite
families of composite currents and even contacts in a fixed-depth history.
It requires retained curvature `delta <= A g` and coarse Taylor radius
proportional to `g`, and uses square-zero even marks. That result already
contains the full cubic defect; the availability of such an insertion or
of finite multi-current coefficients is not new here.

The present statement instead proves an explicit all-order local contact
input estimate on the coupling-independent compact domain, for the actual
new displacement stress including its Haar term, and uses ordinary
analytic even marks as well as exterior odd marks. The same radii work
for all finite restrictions of the marked hierarchy. Repeated even
contacts and coincident insertions are not discarded by making their
marks square-zero.

The conclusion remains conditional on the retained variables lying in
that domain. It is an initial-block theorem. The remaining physical
coarse integral, its complementary domain, the original signed physical
vacuum-normalized hierarchy, actual output-to-input induction, critical
mass and common continuum current normalization are not proved.
No statement below promotes a microscopic normalization to a renormalized
continuum normalization.

## 2. Exact inputs and unchanged physical definitions

The source manifest next to this file records the precise read commits
and Git blobs. The directly used inputs are:

1. `stage30_20261124/wilson/ward/current_and_ward.md`, equations
   (1)–(22): the full negative-exponent Majorana law, current, local odd
   variation, complete point-split cubic defect and every source contact.
2. `overlap_adjoint_20261205/covariant_translation_stress_dec09.md`,
   sections 2–3 and 9: the separately derived original Wilson displacement,
   its Haar divergence and Wilson stress, with its own original denominator.
3. `stage40_connected_20261124/compact/uniform_interacting_compact_component.md`,
   sections 1–9, at `060bbb817a775fdffec43e2393f6dc53f626bba1`:
   the complete small-GOOD, finite-global input class and integrated theorem.
4. Its `quartic/majorana_forest_before_compact_integration.md`, sections
   1–6, and `extraction/stabilizing_compensator_input.md`, sections 1–2:
   arbitrary fine degree, full source shifts, actual support joining and
   independent-slot composition, including roots in attached coefficients.
5. `joint60_20261209/wilson/full_defect_compact_block.md`: the already
   credited single-defect application and its exact applicability boundary.
6. `november_majorana_transfer_20261201/wilson_double_current_contacts_dec09.md`,
   sections 1–5: the already established finite nonlinear contact identities.

The historical compact inputs retain their recorded evidence availability;
reading them does not change a main-only assessment. No new November donor
positivity, continuum or reduced-field assertion is imported. This is a
bounded original-Wilson supplier to the active November construction.

Keep the complete four-component adjoint field, all compact links, the
original oriented Berezin measure, temporal antiperiodicity and scalar
normalization. The canonical fine current is

\[
 S_\mu(x)=\sum_a\gamma(F^a(x))\gamma_\mu\lambda^a(x),
 \qquad S_\mu(x)/g\text{ is the original normalized current.}
 \tag{1}
\]

Here all symbols are those of the first source. In particular its odd
variation is

\[
\begin{aligned}
 Q_\xi U_{x\mu}&=\frac g2\sum_a T_a
 \left[\lambda_x^{aT}C\gamma_\mu\xi_x+
       (\operatorname{Ad}U_{x\mu})^{ab}
             \lambda_{x+\mu}^{bT}C\gamma_\mu\xi_{x+\mu}\right]U_{x\mu},\\
 Q_\xi\lambda_x^a&=-g^{-1}\gamma(F_x^a)\xi_x.
\end{aligned}
\tag{2}
\]

Use the actual even displacement from the second source, with its scalar
profile `epsilon` fixed while the fields are varied:

\[
\begin{aligned}
 \delta_{\epsilon,\nu}U_{x\mu}
 &=\tfrac12[\epsilon(x)F_{\nu\mu}(x)U_{x\mu}
             +\epsilon(x+\mu)U_{x\mu}F_{\nu\mu}(x+\mu)],\\
 \delta_{\epsilon,\nu}\lambda(x)
 &=\tfrac14[(\epsilon(x)+\epsilon(x+\nu))(T_\nu\lambda)(x)
             -(\epsilon(x)+\epsilon(x-\nu))(T_\nu^\dagger\lambda)(x)].
\end{aligned}
\tag{3}
\]

For the stress, retain the sum of the source's gauge, fermion and Haar
terms. Its gauge coefficient is exactly `1/g^2`, with no overlap collar.
Its fermion term has the Wilson positive-action sign:

\[
 \frac12\lambda^TC\left[
 \frac12\{(D_W)_{(x,\mu)}^+-(D_W)_{(x,\mu)}^-,\nabla_\nu^c\}
 -\frac14X_{(x,\mu),\,F_{\nu\mu}(x)-U_{x\mu}F_{\nu\mu}(x+\mu)U_{x\mu}^{-1}}D_W
 \right]\lambda.
\tag{4}
\]

The braces in (4) are the ordinary operator anticommutator, as in that
source. Its mandatory scalar term is

\[
 T^{\rm Haar}_{\mu\nu}(x)
 =-\delta_{\mu\nu}\frac3{16}\sum_{\rho\ne\nu}
 [\operatorname{Tr}U_{\nu\rho}(x)+
                       \operatorname{Tr}U_{\nu\rho}(x-\rho)].
\tag{5}
\]

It equals `-9/4` in a diagonal direction at identity links. It stays in
the same generating functional and is not a chosen vacuum subtraction.
The full displacement remainder and the full odd Ward defect also stay
in their original identities. In particular neither is set to zero.

## 3. A word estimate for the entire local contact tower

The estimate uses the inherited fine fermion radius `h_fine >= 1`.
Expand each finite matrix product into its scalar entries solely to
count a coefficient majorant; the insertions themselves remain (1)–(5),
with their full spinor indices and ordered matrix products. Give each
entry of a fundamental link or its inverse weight one. Coefficients are
summed in absolute value before taking any compact supremum. The real
compact value of each such entry has modulus at most one.

The complete source spinor basis has monomial unitary gamma and charge
matrices. For `T_a=-i sigma_a/2`, direct two-dimensional multiplication
gives the following scalar-word coefficient upper bounds:

| Original expression | Bound | Fundamental occurrences |
|---|---:|---:|
| one entry of `Ad U` | `2` | `2` |
| a full row or column of `Ad U` | `6` | `2` |
| `F_(rho sigma)^a` | `16` | `4` |
| one fixed-output row of `gamma(F^a)` | `96` | `4` |
| one full-spin hopping block of `D_W` | `72` | `2` |
| its two oriented fixed-generator link derivatives together | `144` | `2` |

For example, `Ad U` is `-2 tr(T_a U T_b U^-1)`; its four scalar
products each have coefficient of modulus `1/2`. A trace of a four-link
word has sixteen scalar products. In
`F^a=-(1/4) sum_clover tr[T_a(U_p-U_p^-1)]`, the generator contributes
`1/2`, and the two orientations and four clovers give the bound sixteen.
These larger coefficient bounds are deliberately distinct from bounds
for the value of a compact clover.

There are thirty-three seed types at each site: the sixteen components
of `S_mu`, the sixteen components of `g^2 T_(mu nu)`, and the canonical
local summand of `g^2 S_total`. The last seed keeps action responses in
the same hierarchy. It uses the original plaquette assignment to the
base site and the original full `lambda_x^T(CD_W lambda)_x/2`, without
dropping either hopping orientation. At `m=0`, their complete bounds are:

| Seed | Complete coefficient bound for `0 < g <= 1` |
|---|---:|
| one component of `S_mu` | `288 h_fine` |
| gauge part of `g^2 T_(mu nu)` | `6144` |
| fermion part of `g^2 T_(mu nu)` | `6480 g^2 h_fine^2` |
| Haar part of `g^2 T_(mu nu)` | `18 g^2` |
| local summand of `g^2 S_total` | `216 + 312 g^2 h_fine^2` |

The stress fermion bound follows directly from (4). The two-hop
difference has total coefficient sum at most 144. Left or right
multiplication by the complete central difference costs at most six;
their half-anticommutator therefore costs 864. For each tangent color
the difference of curvatures in (4) has bound `16+3*2*16=112`.
The three colors and the two differentiated hops cost
`3*112*144/4=12096`. The total bracket is bounded by `12960`, and
the action factor `1/2` gives `6480`. The gauge stress has the complete
two-curvature contractions and endpoint average; bounding both contracted
sums separately gives `6144`. Equation (5) gives `18`. The action seed
has six plaquettes of budget 36 and a diagonal plus eight-hop fermion
budget `24+8*36=312`.

Thus every seed is bounded by `13000 h_fine^2`, uses at most eight
fundamental occurrences and at most two fine fields, and is contained
in `x+[-2,2]^4`. The same enclosing support retains all path endpoints.

An ordered local contact of order `n` means applying `n` derivations
chosen from the four spinor components of `g Q_xi` and the four
directions of (3). Every application has an independent formal scalar
profile. For an odd variation that scalar multiplies the chosen spinor
component. Keep all position coefficients of each profile at radius one;
the profiles are not varied by later derivations. This retains the full
multilinear local contact tensor, not just a constant-profile reading.
The bound below sums its position coefficients. Therefore later setting
two positions equal, or reading any ordered nested collision, is covered.

For a monomial with `L` fundamental occurrences and `q` fine fields,
the full coefficient cost of one `gQ` is at most

\[
 (21 L h_{\rm fine}+96q/h_{\rm fine})
       \times\text{its original weighted coefficient}.
\tag{6}
\]

Indeed, an original link entry in (2) has an endpoint bilinear with
four spinor coefficients. Its untransported part costs three colors
times `g^2/4`, and the transported part costs nine color pairs times
`g^2/4` times the `Ad U` bound two. Multiplying the sum by four gives
`21 g^2 h_fine <= 21 h_fine`. Differentiating an inverse gives
`-U^-1(gQ U)U^-1`; after the exact adjacent inverse cancellation the
same bound and at most two added occurrences hold. A field replacement
is `-gamma(F) xi`, with cost `96/h_fine` and four added occurrences.
All graded Leibniz signs remain in the actual polynomial.

For one displacement the cost is at most

\[
 (24L+6q)\times\text{its original weighted coefficient}.
\tag{7}
\]

Each link entry in (3) has the two endpoint curvatures, three colors
and generator coefficient `1/2`, giving `24`. The inverse has the same
cost after exact inverse cancellation. The four endpoint-profile terms
in its field replacement give `4*6/4=6`. This adds at most four
fundamental occurrences and no fine field. Both derivations enlarge
the enclosing cube by at most two lattice steps in each coordinate.

After `n` contacts, the maximal word length and fine degree are at most
`8+4n` and `2+n`. Equations (6)–(7), with `h_fine >= 1`, are both
bounded by `96(L+q)h_fine`. Their exact elementary induction therefore
gives the complete contact budget

\[
 \boxed{13000\,480^n(n+1)!\,h_{\rm fine}^{n+2}.}
\tag{8}
\]

Here `96(10+5n)=480(n+2)` at the induction step. All four spinor
components are retained: there are at most `8^n` ordered direction
words for each seed. Each word's full profile-position tensor is
included in (8). A contact has a connected enclosing cube of at most
`(5+4n)^4` sites; a fixed fine root belongs to at most that many
translates, also on a periodic lattice where some translates overlap.

## 4. The independent-slot and global compact bounds

Use precisely the inherited component radius `rho`, inverse support
parameter `a_Maj` and guard multiplier `C_guard` from the compact
theorem. For each of the three Pauli components, the independent
fine, absolute-mean and coarse-increment slot radii sum to at most
`rho`. One fundamental occurrence consequently has complete Taylor
majorant `exp(3 rho/2)`. All `8+4n` occurrences have majorant
`exp[(12+6n)rho]`, irrespective of their order or repeated link labels.

At raw support exponent `4 a_Maj`, combine this bound with (8),
the cube cardinality and the number of translated roots. The exact
same independent-slot substitution and anchored-to-root argument as
the stabilizing-polynomial input proof applies to each word. Each
substitution ratio is at most `1/16`; roots in the attached coefficients
are paid by `k(1/16)^(k-1) <= 1`. The inherited reserve
`64b <= min(a_Maj/607500,a_mean)` and `1024a <= 4b` is unchanged.
Thus a single seed/contact-direction word of order `n` has both GOOD
and separate global coefficient-envelope rooted bounds at most

\[
 \boxed{
 C_{\rm guard}(5+4n)^4\,13000\,480^n(n+1)!
 h_{\rm fine}^{n+2}
 \exp\{4a_{\rm Maj}(5+4n)^4+(12+6n)\rho\}.}
\tag{9}
\]

The global bound sums the supremum of each coefficient on the full
compact cycle and its actual guarded contour neighborhood. It does not
infer this sum from a small-GOOD estimate. The real guards stay fixed
in the pullback and between zero and one; on GOOD they equal one.
Every stationary, guard and source-path support remains in the union.
The profiles add no nonlocal support: their positions already belong
to the contact cube.

For brevity only in specifying a radius, denote the displayed positive
number (9) by `the order-n budget`. Give every added mark of that
order the positive radius

\[
 \boxed{
 \frac{\epsilon_{\rm P}}
 {3564\,16^n\,\text{the order-n budget}}.}
\tag{10}
\]

No original source is rescaled by this definition. These are additional
bookkeeping-source radii. The total marked input norm is bounded by

\[
 \sum_{n=0}^{\infty}
 33\,8^n\frac{\epsilon_{\rm P}}{3564\,16^n}
 =\frac{\epsilon_{\rm P}}{108}\sum_{n=0}^{\infty}2^{-n}
 =\frac{\epsilon_{\rm P}}{54}.
\tag{11}
\]

The other half of the allowed GOOD budget includes contacts on the
original observable generators themselves. Enumerate any requested finite
or countable dictionary of original finite-word gauge/gluino polynomials
by the positive integer `j`. Give its `j`th seed its actual coefficient
majorant `A_j h_fine^(q_j)`, maximal fundamental word length `L_j`,
maximal fine degree `q_j` and enclosing cube radius `d_j`. Here `A_j`,
`L_j`, `q_j` and `d_j` are input budgets computed from that specified
polynomial, not desired correlation bounds. Use `A_j >= 1` and
`d_j >= 1` to cover a constant or zero polynomial with a positive budget.
For a gauge-dependent original source row `F(U) lambda`, this counts
every link in `F`; its derivative of `F` is consequently included.
Finite Wilson-path generators and the original local field coordinates
with their full covariant external source slots are covered. A longer
actual path pays its actual larger word and support budget.

The calculation (6)–(7) gives its order-`n` raw bound

\[
 A_j\,96^n h_{\rm fine}^{q_j+n}
       \prod_{k=0}^{n-1}(L_j+q_j+1+5k).
\tag{11a}
\]

The extra one gives a positive bound also for constant seeds; it is
not needed for nonconstant words. Multiply (11a) by

\[
 C_{\rm guard}[2(d_j+2n)+1]^4
 \exp\{4a_{\rm Maj}[2(d_j+2n)+1]^4
                         +(3\rho/2)(L_j+4n)\}
\tag{11b}
\]

to obtain its actual order-`(j,n)` GOOD and global rooted budget.
Each of its at most `8^n` direction words receives radius

\[
 \frac{\epsilon_{\rm P}}
 {108\,2^j16^n\,\text{the order-}(j,n)\text{ budget}}.
\tag{11c}
\]

Their entire added cost is bounded by
`(epsilon_P/108) sum_(j>=1) 2^(-j) sum_(n>=0) 2^(-n)
=epsilon_P/54`. Together with (11), the complete marked input is at
most `epsilon_P/27`. Contacts on every specified generator, products of
those generators, and the current/stress contacts therefore live in the
same gas. The original universal source polynomial is present throughout,
including any coefficients for which no uniform physical-radius bound
has yet been established. No arbitrary spacetime gauge coefficient is
assigned a nonexistent finite word budget or a new supremum bound.

Choose the compact theorem's global cap `B_V=1` before choosing its
thresholds and coupling interval. Choose (10) and (11c) only afterwards.
Since `epsilon_P <= 1`, the total is below the fixed global cap and
within the allowed GOOD input budget. The choices do not depend on the
number of contact orders or generator labels retained. Every finite
restriction is an admitted input with exactly the same constants.

For odd insertions the marks are odd and stand to the left. For even
insertions use ordinary commuting analytic marks, with their full
exponentials at radii (10). Each marked interaction is even in the
combined fine/external algebra. These are scalar coefficient-algebra
extensions of the existing theorem. The canonical coefficient norm
is submultiplicative; the full even exponentials and their global
envelopes are exactly the input exponential estimated there. No fine
field degree, source degree or even mark multiplicity is truncated.
Equivalently, first work with finitely many marks; restrictions commute
with every coefficientwise operation and (11) supplies a uniform bound.

## 5. One integrated connected hierarchy

Apply sections 3 and 8 of the complete compact theorem to this single
deformation of the actual initial interaction `V_0=0`, at `m=0`.
The exact Majorana shift remains

\[
 \lambda=\xi+\sqrt3GQ^\dagger\chi-GC^{-1}F^T\eta,
 \qquad \mathbb E(\xi\xi^T)=GC^{-1}.
\tag{12}
\]

The letters in (12) are the original block variables, source map and
covariance of that input, not a new physical field. Its fine scalar
Pfaffian, complete retained Gaussian and every original source term
stay inside their actual joint gauge/forest integral. Arbitrary fine
degrees from (8) meet `h_fine >= sqrt(2 Lambda)+h_ext`, precisely
the hypothesis of the full Majorana forest. Its residual Wick bound
is a full skew Gram coefficient bound. It is not a sum of individual
Wick-pairing absolute estimates. Newly joined gauge supports are grouped
again before compact or independent Haar variables are integrated.

The resulting common connected logarithm has complete rooted norm at
most `sigma/2` at support exponent `sigma/2`, simultaneously in all
original retained, original source, coarse Taylor and added mark slots.
The exact external reference is independent of the added marks and
retains the mean action, frozen real Gaussian determinant, central
fine Pfaffian, retained Gaussian and original block scalar.

For any specified finite ordered collection of added insertions, let
`r_1,...,r_s` be their respective radii from (10), repeated according
to multiplicity. Let `alpha` record the multiplicities of identical
commuting marks, so `alpha!` is the product of their ordinary factorials.
The full mixed derivative at zero added marks then obeys

\[
 \boxed{
 \|\text{joint connected conditional insertion}\|_{\sigma/2}
 \le \frac{\sigma}{2}\,\alpha!\prod_{j=1}^s r_j^{-1}.}
\tag{13}
\]

For exterior marks use their original ordered left derivatives;
they add only the actual graded sign and no factorial. Equation (13)
is coefficient extraction from one complete bounded logarithm. It
allows overlapping supports and identical positions. It includes the
nonlinear connected subtractions; it is not a product of previously
bounded one-current expectations. The same bound with the factor
`exp(-sigma R/2)` controls its unweighted connected-support tail
of fine graph diameter at least the integer `R`. Reindexing roots
into ternary cells costs at most 81, without identifying the 81 offsets.

At first order (13) reads the actual marked fine integral divided by
the unmarked conditional density as a complete Grassmann-series quotient
on its nonzero scalar body. At higher order it reads its exact connected
derivatives. No physical background Pfaffian is divided out. Kernel
saturation remains in the original polynomial before the integration;
all degrees stay in (12) and its full forest.

The full-to-GOOD theorem applies to the same deformation and has
complete norm at most `(4 sigma/9) exp[-h r^2/(4 pi^2 g^2)]`.
Here `h` and `r` are its original simultaneous positive-cut gap and
fixed GOOD angle. Extracting the same mixed derivative gives

\[
 \boxed{
 \|\text{full joint insertion}-\text{GOOD joint insertion}\|
 \le\frac{4\sigma}{9}\,\alpha!\prod_{j=1}^s r_j^{-1}
        \exp\!\left[-\frac{h r^2}{4\pi^2g^2}\right].}
\tag{14}
\]

Each side uses its own actual conditional density, as required by
differentiating their logarithms. No rare probability is divided out.
The scalar coefficients and original signed reference are retained.

## 6. Why the retained collar no longer shrinks with the coupling

The compact theorem first fixes its support reserves, covariance core,
`B_V=1`, `epsilon_P`, fixed GOOD angle, and absolute stationary domain.
Its actual retained domain is

\[
 \delta_{\rm phys}=\frac{\theta}{C_A}\delta_{\rm pre}>0,
 \qquad
 \rho_{\rm phys}=\frac{\theta}{C_A}\rho_{\rm pre}>0,
\tag{15}
\]

with the source's positive constants and its explicit noncircular
choices. They precede the eventual coupling in its equation (45).
The marked input in (11) uses the global word budget and never an
estimate of the form `F/g <= constant` on this retained domain.
Consequently (10) imposes no extra condition `delta_phys <= A g`
and no coarse coefficient radius proportional to `g`. Equation (15)
is the same for every finite contact restriction.

This gain does not supply the old theorem's curvature power `g` for
each insertion on the enlarged domain. The current and stress retain
their original physical factors, accounted for next. Nor does (15)
cover the remaining unrestricted coarse configurations in the original
physical integral.

## 7. Physical factors and exact contact compatibility

Let `a_n` be the actual fine physical spacing, as in the original
physical-source convention; it is distinct from the compact theorem's
support parameter `a`. Keep the original field rescaling
`lambda_cell=a_n^(3/2) lambda_phys`. The seed current density is
`a_n^(-7/2) S_mu/g`. The seed stress density is `a_n^(-4) T_(mu nu)`.
For the action seed the density conversion is likewise `a_n^(-4)/g^2`
times the chosen local summand of `g^2 S_total`.

The local physical odd parameter satisfies
`xi_cell=a_n^(-1/2) xi_phys`; a physical displacement profile satisfies
`epsilon_cell=a_n^(-1) epsilon_phys`. Since the contact table uses
`gQ`, each odd contact therefore restores the exact factor
`a_n^(-1/2)/g`; each displacement restores `a_n^(-1)`. For a contact
with `n_Q` odd and `n_delta` even variations, the exact density factors are

| Seed family | Factor multiplying its raw contact tensor |
|---|---:|
| current | `a_n^(-7/2-n_Q/2-n_delta) g^(-1-n_Q)` |
| stress | `a_n^(-4-n_Q/2-n_delta) g^(-2-n_Q)` |
| local action density | `a_n^(-4-n_Q/2-n_delta) g^(-2-n_Q)` |

A physical spacetime smear multiplies each row by the original
`a_n^4` and its physical test value, followed by the full fine-site sum.
Its anchored mark radius must be divided by the resulting coefficient
factor and by the supremum of the test and parameter profiles.
For example a smeared current with no contacts pays `a_n^(1/2)/g`,
and a smeared stress pays `1/g^2`. Unweighted physical mixed derivatives
of (13)–(14) pay every such factor and every original inverse source
radius. No fixed physical-radius or vanishing physical remainder is
deduced from shrinking bookkeeping radii.

The stress-shaped term in the original `gQ S` contact and the actual
displacement stress (4)–(5) are separate insertions in this hierarchy.
Their microscopic expressions are not equated. Identifying their
renormalized limiting stress tensor requires the remaining physical
consistency theorem.

All contact coefficients are specified by (2)–(3) on the original
fine polynomials before integration and before choosing a spectator.
Every ordered derivative obeys its complete graded Leibniz rule,
including moving clovers, transport rows, both hopping orientations,
the thermal seam and the full scalar normalization. Restricting to
fewer marks is setting their original marks to zero. Complex conjugation,
the original Majorana reflection and graded source permutation act on
these same polynomials; the norm bounds their full coefficient sums.
Their coefficientwise identities therefore survive the common exact
block. Coincident and nested contacts have no separately chosen
subtraction prescription. The actual supersymmetry and displacement
commutators, including their regulator remainders, are retained; they
are not asserted to close to the continuum algebra.

In particular, inserting the same deformed source polynomial into the
original undivided Ward identity transports its complete breaking and
the complete displacement identity. A blocked variation includes the
actual moving blocking rows and pin factors; it is not obtained by
pretending that an unblocked local derivation commutes with a blocking
map whose gauge arguments are moving. The added action seed and its
descendants read those fine action-response coefficients in the same
bounded marked hierarchy. The already proved nonlinear Legendre
identities can be read from the same finite functional where their
source inverse is defined, but (13) is a bound on connected insertions;
it does not invent a bound on nonlinear inverse-map coefficients.

## 8. Executed checks, precise acceptance boundary and next supplier

The companion exact checker verifies the raw word budgets, all four
spinor positions, the stress/action arithmetic, the contact recursion,
the summable mark allocation, ordinary repeated even marks, ordered
odd contacts, nonlinear connected mixed coefficients and source-saturated
zero-vacuum data. It audits every directly used source blob. Finite
fixtures check only their displayed finite statements. Uniformity in
(13)–(15) follows from the analytic hypotheses and proof above, not from
the number of assertions in the receipt.

Executed command:

```sh
python3 -I -B n1/research/joint60_20261210/wilson/check_joint_current_stress_compact_block.py
```

It passed 239 exact assertions and all ten source-blob audits. The
non-Gaussian finite fixture has connected four-current coefficient
`1/25` and connected third even-mark coefficient `36/125`; its separately
retained vacuum-zero summand has top ordinary
source coefficient one. The full fixture retains four original ordinary
source coordinates, four odd current marks and both ordinary even marks
through their declared orders three and two. The receipt records those
finite scopes explicitly.

The new supplier is the complete simultaneous conditional hierarchy on
the nonshrinking compact coarse collar, with its new actual stress and
all-order contact budget. Prior finite-contact compatibility, conditional
composite existence and the single-defect bound receive no duplicate
credit. E16 still requires the common renormalized physical hierarchy,
fixed physical normalization and all four real supersymmetries after
the remaining physical integrations and limits. E09 and E11 are not
proved by this result. A separately attributed complete-criterion
review must decide whether the new estimate earns any default partial
credit. No nondefault grade is requested.

The next missing estimate is to transport these exact marked densities
through the remaining physical coarse integral and the actual later
inputs at their physical source radii, including its complementary
coarse domain and signed vacuum scalar, on one calibrated trajectory.
