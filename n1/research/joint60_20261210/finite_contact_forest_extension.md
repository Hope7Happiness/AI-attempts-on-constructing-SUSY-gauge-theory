# Complete finite contact forests in the original overlap compact block

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro `/root`.
Date: 10 December 2026, Asia/Shanghai. Input main:
`bd345f8212dc5bd2f684d497edde3888f98a10cb`.

This is the nonlinear-contact part of the joint first-block source
hierarchy. The overlap calculation in `overlap/` supplies the actual
stress deformation, including its scalar gauge and Haar terms. The
Wilson calculation in `wilson/` uses its own original compact theorem.
Neither measure is identified with the other.

The assertion here concerns the original conditional first block on its
strict intrinsic coarse domain. The fine Haar and fine Majorana
integrations are complete. The retained fields, original sources,
original scalar normalization and every physical kernel sector remain.
It gives no normalized physical expectation after the remaining coarse
integration and no continuum current normalization.

## 1. What was missing from the existing suppliers

The original overlap C04 theorem integrates every linear fine source,
including current rows, in one full quadratic formula. Its C11 gas
controls that formula after the original compact fiber integration.
The two-current Legendre note, Section 5, already supplies all finite
contact marks algebraically. The complete-defect note, Section 3,
bounds one insertion mark; an even mark there is only its first jet.
None of these statements alone bounds products of nonlinear insertions
on one fine support inside the connected compact gas.

An older Wilson supplier,
`stage45_october_curved_composites_20261128/conditional_composite_sources.md`,
already proves joint fixed-degree composite and square-zero even-contact
bounds in the October history, with coarse curvature bounded by a
constant times the coupling. It is not a new result of this packet and
is not an overlap theorem. The Wilson companion explicitly addresses
the actual newer displacement stress and the fixed positive November
coarse domain. The present proof uses the original overlap C04 and C11
inputs independently.

## 2. Exact finite marks, including repeated even insertions

For any requested finite list of actual insertions, give each occurrence
its own source. A source for an odd insertion is odd. A source for an
even insertion commutes with all variables and has square zero. Each
source is placed immediately before its insertion, and the original
order is fixed. The total parity of each source times its insertion is
even. Thus the exact marked integrand contains

\[
\prod_{i=1}^{n}(1+\tau_i P_i)
 =\exp\!\left(\sum_{i=1}^{n}\tau_iP_i\right).
\tag{1}
\]

Here `P_i` is the actual insertion, and `tau_i` its occurrence source;
the symbols denote the same insertion/mark convention as the existing
composite-source and two-current papers. The insertions can coincide
in every field coordinate and in their full support. In particular,
two sources for one even insertion give its square as the coefficient
of their product. No repeated physical insertion is discarded by the
square-zero bookkeeping. For `n` copies of one insertion, the square-free
occurrence coefficient already equals the ordinary `n`th derivative
at zero. It is `n!` times the coefficient of the ordinary source power
`t^n`; no additional factorial multiplies the occurrence coefficient.

Use the sum of absolute coefficients with each occurrence source
assigned a positive weight. This norm is submultiplicative. It counts
all retained and original exterior degrees as well. Taking any
subset of the sources, or adding a new occurrence of an existing
insertion, commutes with the exact integral and with its scalar-normalized
logarithm. This supplies a compatible finite hierarchy; it does not
assert a nonzero ordinary analytic radius for a bosonic source coupled
to an arbitrary polynomial of unbounded degree.

## 3. Actual overlap completion and the input coefficient budget

Use the full lifted overlap matrix `L`, its inverse `G`, the original
average `Q`, charge matrix `C`, original row family `F`, retained field
`chi`, and left sources `eta` of the pinned C04 theorem. At each true
admitted fine gauge field the original positive-exponent completion is

\[
\lambda=\xi+\sqrt3GQ^{\sharp}\chi+GC^{-1}F^T\eta,
\qquad
\mathbb E(\xi\xi^T)=-GC^{-1}.
\tag{2}
\]

The original fine scalar Pfaffian and the complete retained, mixed and
source-contact quadratic stay in the gauge integral. No inverse of the
physical fine matrix or retained physical matrix is used. The stress
companion also gives the exact version of (2) with its deformed lifted
inverse; all estimates below apply to either version on the stated
stress-source disk.

Use the guarded finite-chunk expansion and the smooth real-jet version
of the original C11 proof. The covariance has globally bounded
coefficient atoms, with every actual endpoint and dependence support
retained. As in the existing Majorana forest theorem, let `Lambda`
dominate their complete scalar-entry row and column coefficient sums,
including the constant coefficient. It also dominates the path-site
anchored sum. Taking at most 48 times the sum of the original block
row/column and path-site bounds suffices for this conversion. This is
a coefficientwise support bound, not only an operator norm on admitted
fields. Pair each covariance atom with its negative transpose if
necessary; this preserves the original antisymmetric matrix and costs
at most a factor two, included in `Lambda`.

Let `h_ext` be the complete coefficient row bound for the shift in
(2), at retained radius two and the admitted original-source radii.
Choose the auxiliary fine-field weight exactly as in the universal
forest theorem:

\[
h\ge\sqrt{2\Lambda}+h_{\rm ext}+1.
\tag{3}
\]

This weight estimates the unintegrated polynomial; it changes neither
the physical field nor the measure. It is fixed before choosing the
new occurrence-source weights. The support exponent `a` below is a
fixed positive number small enough that the guarded covariance has
its complete coefficient bounds at exponent `128a`, and the existing
unmarked C11 gas retains the larger support reserves used below.

For Sections 3–6, `|Y|` and lattice distances count **fine sites**.
When an inherited overlap atom is displayed on coarse cells, replace
each of its cells in the declared support by its full 81-site fine
cell before using the forest. A coarse support of cardinality `|Y|`
then has fine cardinality `81|Y|`. Dividing its inherited positive
support exponent by 81 supplies the same weighted bound on that fine
support. Choose `a` after this conversion. Added paths and all physical
fine field endpoints are included in these filled supports. In the
opposite direction, mapping any fine support to its coarse-cell image
does not increase its cardinality; a root in one coarse cell costs
at most the sum over its 81 fine roots. We retain that conservative
factor 81 explicitly in the compact primitive budget below.

Decompose each actual raw insertion into its complete connected-support
coefficient atoms before fine integration. Sum the absolute canonical
coefficients at fine radius `h`, with all field endpoints and all
coefficient supports attached. Denote that input sum for insertion
`P_i` by `K_i`. It is a raw coefficient sum, not an assumed bound for
the desired interacting expectation. For a finite set of insertion
types, require the occurrence weights to satisfy

\[
\sup_x\sum_{i,\,Y\ni x}
 |\tau_i|\,\|(P_i)_Y\|_h e^{1024a|Y|}\le\epsilon.
\tag{4}
\]

The definitions of the supplied currents, stress and finite descendants
give finite `K_i` on the original fixed coarse domain. Section 8 below
explains this input verification, including the unbounded collar force
that must not be treated as an ordinary mark. Positive weights satisfying
(4) always exist for any fixed finite list. A bounded density of
translated copies is allowed by the same rooted sum. No total-volume
source norm is substituted for (4).

## 4. Full Majorana forests for the nonlinear insertions

Apply the existing full Majorana forest identity to the entire product
(1), after the exact completion (2). This identity is algebraic in the
full fine exterior algebra, including vertices of odd fine degree and
odd external coefficient. Its analytic bound requires only the complete
coefficient covariance and shift bounds in Section 3, not the Wilson
form of its original application.

For completeness, the interpolation bound has no replica-count loss.
For an antisymmetric coefficient matrix, use the doubled Gram vectors
with halves `Lambda^(-1/2)` times its full row and `Lambda^(1/2)` times
the coordinate vector, and the skew pairing with off-diagonal blocks
`1/2` and `-1/2`. Each half has coefficient-vector norm at most
`sqrt(Lambda)`, so each complete doubled coefficient-vector norm is
at most `2 sqrt(Lambda)`. For `k` fixed row vectors the skew Gram
inequality has the factor `2^(-k/2)`. Tensor both halves with the
same unit replica vector.
Positive forest interpolation replaces the pairing by the inner
product of those replica vectors; the norm bound is unchanged.
Multilinearity in each row, before summing coefficient atoms, gives
`2^(-k/2) (2 sqrt(Lambda))^k=(2 Lambda)^(k/2)` and therefore

\[
|\text{residual Wick coefficient of degree }k|
 \le(2\Lambda)^{k/2}.
\tag{5}
\]

Every residual covariance support remains an attachment to one of its
field endpoints. The path-site anchored bound and spare support
exponent pay a root in that attachment; a row sum alone is not used
as a standalone scalar rooted bound. The shift adds its actual support
and replaces the right side by
`(sqrt(2 Lambda)+h_ext)^k`. This proves the required hypothesis of the
universal forest theorem, with the overlap sign in (2) unchanged.

A fine support of `|Y|` sites carries at most `12|Y|` distinct Majorana
coordinates. A vertex of tree incidence `d` therefore has the bound

\[
 (k)_d(\sqrt{2\Lambda}+h_{\rm ext})^{k-d}
 \le h^k(12|Y|/h)^d,
\qquad
 (12|Y|/h)^d e^{-32a|Y|}
 \le d!\left(\frac3{8ah}\right)^d.
\tag{6}
\]

The degree bound applies after multiplying all factors sharing a fine
coordinate; the exterior product has not created a second copy of that
coordinate. Equal-support products and all their Wick contractions
are consequently included. The exact incidence sum is

\[
\sum_{T\text{ on }p\text{ labelled vertices}}\prod_i d_i!
 =(p-2)!\binom{3p-3}{p-2}
 \le(p-2)!8^{p-1},\qquad p\ge2.
\tag{7}
\]

With the constants of the pinned forest theorem,

\[
S_a=\left(\frac{1+e^{-a}}{1-e^{-a}}\right)^4,
\quad B_f=\frac{18\Lambda}{(8a)^2h^2},
\quad A_f=2^{24}(1+a^{-1})^3e^{32a}S_a^4,
\tag{8}
\]

the resulting fine-fermion forest components have rooted coefficient
budget at exponent `8a` at most

\[
 F(\epsilon)=\frac{A_f\epsilon}{1-8B_f\epsilon}.
\tag{9}
\]

The derivation keeps the complete fine Pfaffian, original source
quadratic, and every scalar contraction of the inserted polynomials.
There is no division by a physical background Pfaffian. The nonzero
auxiliary lifted scalar in the Gaussian completion is retained in the
full gauge integrand. Equation (9) is a
bound on activities before the remaining compact integrations, not
the logarithm of an independently normalized fermion sector.

## 5. Join the original gauge supports before compact integration

Combine these forest components with the original unmarked C11
primitives, preserving their full functional supports. A covariance
network can join two original rough components. Integrate such
components only after that joining. The rough charge still belongs
to the original bad core and its original positive-cut matrices;
neither its matrix rank nor its Gaussian dimension is replaced by
the size of the added covariance support.

In particular, newly attached good sites have normalized good measure.
They incur no new inverse good probability and no extra Gaussian
normalization. The original exact Haar/collar factors remain present
on every artificial tuple, where they still enforce the original
physical support. All forest and gauge signs remain in the activities.

The second full-support overlap sum of the universal theorem is

\[
G(u)=\frac{u}{1-2u/a}.
\tag{10}
\]

This regrouping leaves support exponent `2a`. Select the final C11
spatial exponent `s` and tree parameter `a_gas` so
`s+2a_gas<=2a`, for example with `s<=a` and `a_gas<=a/2`.
The added components are primitives for the C11 joining with the
original unmarked primitives, so its extra tree reserve is included
here. The original unmarked primitives are also estimated at that exponent. Their older
larger support reserve remains available; no lost forest exponent is
reused in the final compact criterion.

Choose the original unmarked C11 parameters once with a factor-four
reserve in its primitive criterion and with its positive support and
Gaussian precision reserves. This only selects a smaller fixed positive
coupling interval and a smaller fixed positive intrinsic coarse collar;
it imposes no relation of the form `coarse curvature <= constant * g`.
Let `epsilon_0` denote the unused positive primitive budget of that
fixed C11 construction. The explicit sufficient restrictions

\[
\epsilon\le\min\left\{
 \frac1{16B_f},\frac a{16A_f},\frac{\epsilon_0}{648A_f}\right\}
\tag{11}
\]

give `F(epsilon)<=2 A_f epsilon`,
`G(F(epsilon))<=4 A_f epsilon`. The coarse-rooted additional budget
is at most `81 G(F(epsilon))<=324 A_f epsilon<=epsilon_0/2`.
The original compact-gas tree majorant therefore still converges in
the enlarged coefficient algebra. It gives one connected logarithm
of the actual original first-block density, at its fixed positive
support exponent, with a bound independent of fine volume and of the
number of labelled occurrences admitted by (4).

All mark-dependent constant terms remain inside this gas. The exterior
reference can be chosen to be the original unmarked reference. Its
scalar action, Gaussian determinant, fine Pfaffian and exact block
normalization are retained. The final scalar division is by the same
complete unmarked conditional scalar body. The logarithm is taken on
the branch fixed by the original connected expansion. Consequently a
coefficient with every requested occurrence is its connected
conditional correlation in that one functional.

## 6. Real coarse jets without a hidden global covariance bound

Fix a finite real coarse-jet order `k`. The smooth guard and stationary
response construction of the original C11 real-jet theorem is used
without complex continuation of the physical collar. At fixed
whitened Gaussian coordinates, a differentiated finite atom contains
the exact stationary-response networks and explicit polynomial factors
in those Gaussian coordinates.

Strip those explicit polynomial factors before applying the global
guarded covariance coefficient bound in Sections 3–4. They are not
part of a claimed finite global `Lambda`. Products and forest
interpolation use the remaining guarded coefficient atoms; the
polynomial factors are paid in the original compact moment estimate.

Here is a uniform reserve for every finite order. Keep one quarter of
the original strict Gaussian precision `lambda` for all marked
polynomials. If their total even degree is `2q` and `t^2` is the sum
of squares of the actually occurring Gaussian coordinates, then

\[
t^{2q}\le q!\left(\frac4\lambda\right)^q
             e^{\lambda t^2/4}.
\tag{12}
\]

For an odd degree use `t^(2q+1)<=1+t^(2q+2)`.
A factor `(1+sum_{i=1}^D |phi_i|)^r` is bounded by
`2^(r-1)(1+D^(r/2)t^r)` for `r>=1`. This supplies an explicit finite
factorial constant for every finite derivative list. The same quarter
of precision is used for the whole product, even if all marked
supports coincide; it is not spent separately for each occurrence.
Other shares of the fixed positive precision pay Gaussian integration
and the original bad-core tail.

A rooted rough-component counting factor of degree `q` is paid from
one fixed spare support exponent, using

\[
 |Y|^q e^{-a|Y|}\le q!a^{-q}.
\tag{13}
\]

The constants grow with the specified derivative order, but the
physical coarse domain, Gaussian precision and unmarked coupling
interval do not change with it. No factor `exp(c|Y|)` with an
uncontrolled coefficient is inserted into the small C11 support
exponent.

Use divided Taylor coefficients, as in the original real-jet theorem.
They obey the ordinary Leibniz convolution in the finite coefficient
algebra. Choose the positive bookkeeping weight for these finitely
many coarse marks after the finite constants in (12)–(13) have been
computed. This makes their complete decorated primitive sum lie in
the still unused reserve of the same fixed C11 criterion. The exact
connected tree series, with roots on the full stationary-response
attachments, then bounds all requested mixed real jets. The source
weights and derivative constants may depend on the finite jet order;
this is not an analytic all-orders coarse-gauge assertion.

## 7. Extraction, same-support collisions and support tails

Consider a coefficient containing at least one new occurrence mark.
The unmarked external reference has zero derivative in that mark.
Let the fixed connected-log bound supplied by the preceding construction
be the original C11 bound `a_gas`. At occurrence weights `r_i` and
coarse-jet weight `rho`, coefficient extraction gives

\[
\left\|
 [\tau_1\cdots\tau_n z^{\alpha}]\log Z
\right\|_{\rm connected,s}
 \le a_{\rm gas}\,\rho^{-|\alpha|}\prod_{i=1}^n r_i^{-1}.
\tag{14}
\]

The scalar normalization in Section 5 is understood in `log Z`.
The exponent `s>0` is its fixed final **coarse-cell** connected-support
exponent, after the fine-to-coarse conversion in Sections 3 and 5.
For unnormalized real derivatives multiply by the actual multiindex
factorial. Ordered odd derivatives have their original sign and no
extra factorial. Every repeated even insertion is first represented
by distinct occurrences as in (1).

Retain all connected supports contributing to (14). Restricting their
sum to diameter at least `R` gives the additional factor `exp(-s R)`
if diameter is measured in the same lattice-cell metric. In physical
units after one ternary block, diameter at least `R` requires at least
`R` divided by three times the original fine lattice spacing cell edges,
with the fixed raw insertion collar included
explicitly. Thus the exponential factor is exactly the one obtained
from the existing connected-support norm and the actual insertion
collar, rather than a bound for only the kernel's two endpoints.

Current, stress and descendant physical prefactors are restored by
multiplying each inverse occurrence weight by that insertion's original
spacing and coupling factor. In particular a source coupled to `S/g`
loses a factor `g`, and one coupled to the unscaled stress loses the
explicit `g^2` used to bound its scalar gauge part. These factors have
not been absorbed into the physical normalization. Equation (14)
does not assert a cutoff-independent physical source radius.

## 8. Actual current, stress and contact inputs

The microscopic current has degree one in the original Majorana field.
The full displacement stress consists of a scalar gauge term, its
specified Haar term, and the complete quadratic fermion kernel. The
overlap companion evaluates their exact joint deformation. Every
current component is present, with its unrestricted four-component
spinor, and every displacement component is present in the same
original integral.

For a finite ordered contact list, apply the original local `g Q_xi`
and the actual covariant displacement to these complete insertions
and to the original observable rows. The exact rules are

\[
gQ_\xi\lambda=2\gamma(F)\xi,
\qquad
gQ_\xi U_e=\frac{g^2}{2}
 \sum_{c=1}^{3}\left[(\lambda_x^c)^TC\gamma_\mu\xi_x
 +(\operatorname{Ad}U_e)^{cd}
   (\lambda_y^d)^TC\gamma_\mu\xi_y\right]T_cU_e.
\tag{15}
\]

The color contraction and the endpoint ordering are exactly the original
Ward convention; all its indices are retained. The original antiperiodic
spinor continuation gives the periodic link variation. A contact of
order `n` has fine Grassmann degree at most `n+2` when it starts from
the stress, and at most `n+1` when it starts from a current. There is
no omitted higher-degree remainder: each link variation adds one
field, and each field variation removes one. The scalar stress
coefficient is kept with its actual inverse coupling power, or is
weighted by `g^2` with that factor restored in (14).

Each fixed derivative of a finite gauge word is its complete ordered
Leibniz sum. Each fixed derivative of an overlap kernel is obtained by
differentiating the exact guarded chunk product. The number of ways
to place `n` ordered derivatives in a chunk word of length `ell` is
at most `ell^n`. With any unused geometric tail `0<q<1`,

\[
 \sum_{\ell=0}^{\infty}\ell^n q^\ell
 \le \frac{n!}{(1-q)^{n+1}},\qquad n\ge1.
\tag{16}
\]

For `n=0` the sum equals `1/(1-q)`.
Use the actual finite smooth-chunk derivative suprema and full
stationary-response tree constants of the C11 real-jet theorem.
Equation (16), the finite word sum, and the exact field-degree bound
produce a finite raw rooted budget `K_i` in (4) for every specified
ordered descendant, including roots inside a differentiated kernel.
A fixed smaller support exponent absorbs derivative-placement powers
for every finite order; its value need not be halved at every
iteration. This establishes the input from original local functions
before integration. It does not postulate bounded interacting contact
correlations.

The logarithmic force of the smooth physical collar requires a different
treatment. Arbitrary powers of that force are not insertion atoms in
(4). For a Ward identity, keep its full derivative of the original
weighted measure, and use the exact integration-by-parts representation
of the complete-defect theorem. With extra occurrence sources this
same identity contains the complete ordered variation of each marked
insertion, plus the same coarse response and source-contact terms.
The new terms are precisely the descendants already included above.
For each finite descendant source list, apply that exact full
one-residual identity to its one original marked integrand. No estimate
for unrestricted products of bare residuals or for repeated normalized
collar-force insertions is asserted. In particular, smoothness of the
collar alone would not justify bounding powers of `X log w`.

Consequently this theorem controls the complete current/stress/contact
hierarchy and its original Ward identities with their full residual.
It does not claim an independent analytic source for arbitrary powers
of the bare breaking insertion.

### A mixed nonquadratic contact coefficient

Here is a concrete member of the hierarchy. Use one current, one full
displacement stress, and the twice-varied current
`(gQ_zeta)(gQ_xi)S_nu`, with arbitrary full local spinors `xi,zeta`.
The exact graded derivative is

\[
\begin{aligned}
(gQ_\zeta)(gQ_\xi)S_\nu
={}&\sum_c (gQ_\zeta)(gQ_\xi)\gamma(F^c)
                      \gamma_\nu\lambda^c
 -2\sum_c(gQ_\xi\gamma(F^c))\gamma_\nu\gamma(F^c)\zeta\\
&+2\sum_c\left[
 (gQ_\zeta\gamma(F^c))\gamma_\nu\gamma(F^c)
 +\gamma(F^c)\gamma_\nu(gQ_\zeta\gamma(F^c))
 \right]\xi .
\end{aligned}
\tag{17}
\]

Every derivative in (17) is evaluated by the original finite clover
Leibniz rule and (15), with the actual local parameter values at every
endpoint. In the first line, the gauge part of the double variation
has degree two and therefore yields a cubic term after the last
Majorana field. The second term has its minus sign from varying an
odd coefficient. No cubic term is omitted when the contact is used
as a source.

For these three occurrence sources, with their raw budgets and weights
as in (4), the actual complete connected compact coefficient obeys

\[
\left\|[\tau_1\tau_2\tau_3]
 \log\rho_b\!\left[
 e^{\eta^TF\lambda+
       \tau_1 S_\mu+\tau_2 T_{\rho\sigma}
       +\tau_3(gQ_\zeta)(gQ_\xi)S_\nu}
 \right]\right\|_{\rm connected,s}
 \le\frac{a_{\rm gas}}{r_1r_2r_3}.
\tag{18}
\]

This is a mixed current, stress and nonlinear-contact bound.
All three supports may coincide. The full scalar and quadratic stress
parts contribute to the same coefficient. All retained-field and
spectator-source degrees stay in its norm. Restoring a physical current
or stress multiplies (18) by the exact prefactors discussed after
(14). The same statement with two stress occurrences includes the
full same-support square and its scalar contractions.

The stress-shaped part of `gQ_xi S_nu` and the independently
displacement-normalized full `T_(mu nu)` are distinct insertions here.
Their full finite difference, with its fermion, Haar and collar-kinetic
pieces, is another allowed contact atom by linearity of (4). This
does not identify that difference with zero or with a renormalized
improvement in the physical limit. That stress matching remains a
separate continuum requirement.

## 9. One hierarchy and its exact compatibility

All marks enter the same original fine integrand, before any integration.
All connected coefficients use the same complete conditional scalar
body and the same original field/source conventions. Setting marks to
zero gives exactly the smaller family. Reordering odd marks gives the
original fermion permutation sign. The original conjugation of fields,
ordered words and sources commutes with the real compact integral and
with coefficient extraction; the absolute majorants change no
conjugation rule. No spectator selects a subtraction or a normalization.

Apply the original change-of-variables Ward identity for an arbitrary
full four-component local spinor parameter to (1). Its graded Leibniz
rule produces every current contact and every marked spectator
variation in the same order. The four real supersymmetry components
therefore act on this one controlled conditional hierarchy. Their
original breaking insertions and displacement residuals remain.
No exact lattice supersymmetry algebra or vanishing regulator defect
is inferred from the compatibility statement.

The construction is a connected physical-source hierarchy. It does
not assert a norm bound for the nonlinear inverse source map at fixed
Legendre field. That map's exact finite identities remain valid where
their existing hypotheses hold; a cutoff-uniform bound for its inverse
would be an additional theorem.

## 10. Verification and scoring scope

The companion exact checker tests the full finite exterior algebra,
both covariance sign conventions, nonzero retained/source shifts,
odd marks, repeated even marks and scalar contacts. It checks that
the complete Gaussian expectation, its connected logarithm and
restriction to smaller mark families agree with independent coefficient
calculations. It also checks the tree incidence identity (7), the
factorial bounds and the explicit reserve arithmetic. These finite
identities support the signs and combinatorics; the volume-uniform
connected estimate is the written forest/compact argument above.

Only a separate criterion review may decide whether the complete packet
supplies default partial E16 on either route. The original physical
coarse complement, retained integration, critical trajectory, common
continuum current normalization, collision counterterms and removal
of the full supersymmetry/translation residuals remain outside this
theorem. Neither E09 nor E11 nor complete E16 is claimed here.
