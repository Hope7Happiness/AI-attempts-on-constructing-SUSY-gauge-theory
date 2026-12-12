# Complete Wilson defect after the original compact block

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
`/root/wilson_construction`. Date: 9 December 2026, Asia/Shanghai.
Input: `1617836c3360bdd26a4ec40f516f9c2bcb6b3332`.
Live ownership read: [Issue 16](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/16),
assigned to `lbotao399-stack`. Workstream: Wilson E08 supplier within
the full-current programme. Output scope: this directory only.

## Claim and unchanged missing condition

At the original bare endpoint `m=0`, the complete Wilson breaking
insertion has a volume-uniform connected support expansion **after
every fine gauge, forest Haar and fine Majorana integration**, on the
strict intrinsic coarse domain and original source radii of the
existing complete compact-block theorem. The entire linear and
point-split cubic breaking enters a single odd-source deformation.
Its scalar normalization, all generated Majorana degrees, all source
contacts and the complete compact complement remain.

The additional calculation is the explicit admissibility and output
bound for that particular full insertion. It is a proposed **partial
E08** supplier, subject to a separate review; it does not complete E08.
The physical retained-source integral, the complementary coarse
domain, irrelevant scaling, iteration of the source radii and the
common renormalized current normalization are still uncontrolled.
No finite equation is promoted to a continuum identity.

This theorem concerns the **initial physical Wilson block only**.
The inherited constants are uniform for their admitted component
classes, but this does not justify reusing the original nearest-neighbor
expression (1) after a subsequent block. Its exactly transported later
insertion would need its own input-norm estimate, with the complete
generated interactions and transported source radii.

The argument uses the inherited complete connected expansion without
extracting a finite-dimensional channel space. Every connected support
and every field degree remains in the expansion and in its tail.

## 1. Original input, with its exact signs

Use equations (1)–(22) of
[`current_and_ward.md`](../../stage30_20261124/wilson/ward/current_and_ward.md).
In its notation the gauge weight is `exp(-S_W/g^2)`, the fermionic
weight is `exp(-lambda^T C D_W lambda/2)`, and the temporal Majorana
continuation is antiperiodic. The current is `S_mu/g`. The complete
breaking, with its original output spinor index retained, is

\[
\begin{aligned}
B(x)={}&-R_{\rm product}(x)-R_{\rm Bianchi}(x)-R_{\rm force}(x)
 +m\sum_a\gamma(F^a(x))\lambda^a(x)\\
&+\sum_a\gamma(F^a(x))(W\lambda)^a(x)\\
&+\frac{g^2}{4}\sum_{\mu,a}\gamma_\mu\lambda_x^a
 \left[\lambda^TC\left(X_{(x,\mu),a}D_W
 +\sum_b(\operatorname{Ad}U_{x-\mu,\mu}^{-1})^{ab}
 X_{(x-\mu,\mu),b}D_W\right)\lambda\right].
\end{aligned}
\tag{1}
\]

All three `R` expressions are the literal finite-link expressions
of the source's equation (8), including the finite Bianchi and
product remainders. The force is the derivative of the actual Wilson
plaquette action. No continuum Bianchi relation, coincident Fierz
identity or physical inverse is substituted.

The exact undivided Ward identity remains

\[
-\sum_{x,\mu}(\partial_\mu^c\xi_x)^TC\,
  \rho[S_\mu(x)O]
=g\rho[Q_\xi O]-\sum_x\xi_x^TC\,\rho[B(x)O],
\tag{2}
\]

where `rho` denotes the full original unnormalized integral. It holds
for every ordered polynomial `O`, including odd source polynomials
and source-saturated null-Pfaffian sectors. Coefficientwise exact
blocking transports (2). The source does not depend on a chosen
spectator, so the new expansion below does not change this identity.

For the quantitative theorem take `m=0` and the actual initial
interaction `V_0=0`; it is exactly the input of the inherited Wilson
theorem. Restrict its coupling interval further by `g<=1`. This is
a positive fixed restriction and does not select a different physical
trajectory. The raw estimates below also display the harmless mass
coefficient, without asserting a new nonzero-mass block theorem.

## 2. Explicit complete raw coefficient bound

Use the source's transfer gamma basis. Each gamma matrix, charge
matrix and nonzero ordered Clifford blade is a signed permutation
matrix with phases of modulus one. Their scalar row coefficient sums
are one. This basis property is checked on the complete four-spinor
space by the accompanying exact script.

For the following norm calculation, `h_fine` is the existing full
fine-fermion coefficient radius. The source's canonical exterior
coefficient norm gives every fine field that radius. At real compact
links every adjoint row and column has absolute sum at most
`sqrt(3)<=2`. A clover component has absolute value at most two:

\[
\left|F_{\rho\sigma}^a(x)\right|\le2,
\qquad
\left|(T_\mu F_{\rho\sigma})^a(x)\right|\le4,
\qquad
\left|(\nabla_\mu^cF_{\rho\sigma})^a(x)\right|\le4.
\tag{3}
\]

Indeed each `U_p-U_p^{-1}` has operator norm at most two,
the four clovers carry coefficient `1/8`, and
`F^a=-2 tr(T_a F)` with `||T_a||=1/2`. These statements are
for each separately bounded coefficient before summation or integration.

For a fixed generator the differentiated Wilson hopping matrix has
complete coefficient sum at most 48. Each of its two oriented
hopping blocks contributes at most

\[
\left(\sum_{\alpha,\beta}
  |[(1\mp\gamma_\mu)/2]_{\alpha\beta}|\right)
\left(\sum_{a,b}|[\operatorname{ad}(T_c)
                   \operatorname{Ad}U]_{ab}|\right)
\le4\cdot6=24.
\tag{4}
\]

The inverse-link block has the same bound. Both temporal signs
have modulus one. The transported backward derivative in (1) costs
at most `2*48=96`, so the bracket there costs `144 h_fine^2`.
This counts both physical field slots and all spin and color values.

The actual plaquette force satisfies

\[
|X_{e,a}S_W|\le 2\cdot6=12,
\qquad |E_\nu^a(x)|\le(12+2\cdot12)/2=18.
\tag{5}
\]

For each of the four output spinor positions separately, direct
triangle inequalities in the literal expression (1) give the
following coefficient sums. Here `h_fine` and its powers count the
full degree, and no field coordinate is removed.

| Term | Full coefficient bound | Count |
|---|---:|---|
| `R_product` | `1296 h_fine` | `4*6*3*6*3`; both signs cancel their common factor `1/2` |
| `R_Bianchi` | `144 h_fine` | `(1/2)*24*3*4` |
| `R_force` | `360 h_fine` | `4*3*(3*4+18)` |
| mass term | `36 |m| h_fine` | `6*3*2*|m|` |
| Wilson term | `432 h_fine` | `(6*3*2)*4*(1+2)` |
| point-split cubic | `432 g^2 h_fine^3` | `(g^2/4)*4*3*(48+96)` |

For the first row, a transported curvature difference costs at most
six in each color component and a transported field difference has
row norm at most `3 h_fine`. There are six curvature planes.
For the second row there are 24 ordered, mutually distinct triples
of Clifford labels. Repeated labels give a zero three-blade.
For the third row the covariant divergence has three nonzero
curvature derivatives per direction. These account for every term
of the source's expressions rather than assuming a small smooth field.

Consequently, when `|m|<=1`, `g<=1` and `h_fine>=1`,

\[
\begin{aligned}
\|B(x)_{\text{one output spinor}}\|
&\le (2232+36|m|)h_{\rm fine}
                       +432g^2h_{\rm fine}^3\\
&\le2700h_{\rm fine}^3.
\end{aligned}
\tag{6}
\]

Every summand lies in the fine cube `x+[-2,2]^4`. Its cardinality
is 625. It is legitimate to keep this larger connected support for
each summand, including the marked ghost position. A specified fine
root belongs to at most 625 translates. The four output positions
and multiplication by the original charge matrix therefore cost
`4*625*2700=6750000`.

The largest product contains at most eight fundamental link factors.
Here `rho` is exactly the component radius in section 4 of
[`global_stabilized_majorana_reference.md`](../../stage40_connected_20261124/extraction/global_stabilized_majorana_reference.md).
For **each** of the three generator coordinates of a link, the sum
of its independent mean, coarse-increment and fine-increment slot
radii is at most `rho`. The three coordinates together therefore
cost at most `3 rho`. This is the source's allocation of at most
three slot families, each with at most one third of the original
component radius, in section 2 of the guarded-source note.
The absolute mean and coarse-increment series subsequently enter
their independent slots with ratios at most `1/16`; the fine slot
retains its original analytic radius. Each fundamental factor then
has complete coefficient majorant at most `exp(3 rho/2)`. Ordered
products, even with noncommuting generators and repeated occurrences,
have majorant at most `exp(12 rho)`. No supremum over a larger
undeclared neighborhood is used.

Before the stationary and guard composition, at support exponent
`4 a_Maj` the full raw rooted budget is thus

\[
6750000\,
 e^{2500a_{\rm Maj}+12\rho}h_{\rm fine}^3.
\tag{7}
\]

The local-polynomial composition argument in
[`stabilizing_compensator_input.md`, section 2](../../stage40_connected_20261124/extraction/stabilizing_compensator_input.md)
applies term by term to these finite words. The raw norm is taken
at the required exponent `4 a_Maj`, and each absolute mean and
coarse slot uses its own independent analytic slot with substitution
ratio at most `1/16`. A root in any attached coefficient is paid by
`n*(1/16)^(n-1)<=1`. The same finite guard enlargement and the
complete anchored-to-root conversion give the inherited multiplier

\[
C_{\rm guard}=607500e^{64b}
 \left[33^4+12\left(\frac{1+e^{-4b}}{1-e^{-4b}}\right)^4\right].
\tag{8}
\]

Thus the joint GOOD norm and the separate global sum of compact
coefficient envelopes, both at the C12 input exponent `1024a`,
are bounded by the same explicit quantity

\[
6750000C_{\rm guard}
 e^{2500a_{\rm Maj}+12\rho}h_{\rm fine}^3.
\tag{9}
\]

The inequalities `1024a<=4b` and
`64b<=min(a_Maj/607500,a_mean)` are precisely the inherited
selections. All actual guard, staircase, orbit and stationary
supports remain in the corresponding connected union. No row
operator bound is relabelled as a rooted bound.

## 3. One even deformation containing every odd breaking mark

Adjoin an independent odd bookkeeping mark for each fine site and
each of the four output spinor positions, placed to the left of
`C B(x)`. This is a source extension of the existing Grassmann
algebra, not an additional physical fermion. Keep the full exponential
of the sum of those marked insertions. It is even in the combined
fine and external Grassmann algebra, as required in section 3 of
the complete compact theorem. That theorem explicitly permits odd
fine degree paired with odd external degree.

Choose every added mark's radius to be

\[
\frac{\epsilon_{\rm P}}
 {364500000C_{\rm guard}
     e^{2500a_{\rm Maj}+12\rho}h_{\rm fine}^3}.
\tag{10}
\]

The entire deformation then has GOOD norm at most
`epsilon_P/54`, and its separate global norm is at most one.
The full input class allows `epsilon_V<=epsilon_P/27`.
Choose the original finite cap `B_V=1` before selecting its positive
thresholds and coupling. Equation (10) is chosen only afterwards;
there is no cyclic use of a coupling-dependent cap. The physical
input at zero added marks is exactly unchanged.

The original universal Majorana sources retain their own positive
radii from equations (25)–(27) of the complete compact theorem.
Their full gauge-dependent source rows, moving averaging paths and
contact polynomials remain inside the gauge and forest Haar
integral. No source-dependent Gaussian is moved through Haar
averaging. The complete mean at fixed fine gauge field is

\[
\sqrt3GQ^\dagger\chi-GC^{-1}F^T\eta,
\qquad\text{centered covariance }GC^{-1}.
\tag{11}
\]

In particular, a cubic term is integrated into its product of three
complete means plus **all three** single-contraction terms with
signs `+,-,+` in their original slot order. A term linear in the
field supplies its complete mean. The fine Pfaffian and the full
retained exponential remain. Further vertices from every generated
interaction are summed by the same original signed Majorana forest;
there is no truncation at degree three in the output.

## 4. The genuine integrated bound

Apply sections 3 and 8 of
[`uniform_interacting_compact_component.md`](../../stage40_connected_20261124/compact/uniform_interacting_compact_component.md)
with the deformation (10). Its exact overlap grouping, full
Majorana forest, second overlap grouping, compact integrals and
final Gaussian logarithm give the full connected remainder bound
`sigma/2` at the original exponent `sigma/2`. The external reference
is independent of the added odd marks: it retains the complete
mean action, frozen real Gaussian determinant, central fine
Pfaffian, retained Gaussian and scalar block normalization.

Read the coefficient of a single added mark, leaving **all**
original sources and retained fields unrestricted in their declared
coefficient algebra. Dividing out that mark's radius in the
complete norm gives

\[
\boxed{
\|\text{complete conditional Wilson defect insertion}\|_{\sigma/2}
\le
\frac{182250000\,\sigma C_{\rm guard}}{\epsilon_{\rm P}}
 e^{2500a_{\rm Maj}+12\rho}h_{\rm fine}^3 .}
\tag{12}
\]

This coefficient is the literal marked fine integral divided by
the unmarked **conditional density**, as a Grassmann-series quotient
on its nonzero scalar body. It is not a quotient by the physical
background Pfaffian. Both sides include every original source
coefficient at its stated radius; at a vanishing physical Pfaffian
the original undivided identity (2) still applies. The conditional
body is nonzero on the strict domain by the same convergent
logarithm. The full original physical vacuum normalization is not
bounded by (12).

There are separate coefficient families for all 81 fine positions
inside each ternary cell. The fine-site rooted bound already sums
them. Reindexing into coarse cells without identification costs at
most 81 in (12), if a coarse-cell root norm is desired. No equality
of different offsets is assumed.

The coefficients obtained by this one common generating deformation
are fixed before any spectator is chosen. Source differentiation
recovers the exact coincident contacts and every ordered spectator
coefficient. Its canonical exterior basis is the full original
coordinate algebra; it does not discard a physical component or
define a finite channel replacement.

For an exact local remainder, retain the original expansion's
connected supports of arbitrary size. The total norm of terms
whose support has fine graph diameter at least an integer `R` is
bounded by the right side of (12) times

\[
e^{-\sigma R/2}.
\tag{13}
\]

Indeed every such connected support has at least `R+1` sites and
the weight is `exp(sigma |X|/2)`. The discarded tail is retained
as an exact remainder, and (13) bounds it in the unweighted rooted
norm. All lower field degrees, equation contributions and contacts
remain within those same supports. No claim of irrelevant scaling
is made from spatial locality alone.

## 5. Complete rough contribution with the mark retained

Apply the source's full-to-GOOD difference theorem to the same
deformed density. Its bound retains the scalar and every added
mark. Reading its single-mark coefficient gives the new explicit
full-source breaking comparison

\[
\boxed{
\|\text{full defect insertion}-\text{GOOD defect insertion}\|
\le
\frac{162000000\,\sigma C_{\rm guard}}{\epsilon_{\rm P}}
 e^{2500a_{\rm Maj}+12\rho}h_{\rm fine}^3
 \exp\!\left[-\frac{h r^2}{4\pi^2g^2}\right].}
\tag{14}
\]

Here `h` is the original simultaneous positive-cut gap, and `r`
is the original fixed GOOD angle; neither is `h_fine`. The full and
GOOD insertions use their respective complete conditional densities,
as required by differentiation of their exact logarithmic ratio.
There is no division by a rare probability or a pointwise gauge
Pfaffian. Every marked source support is joined before the actual
compact and Haar integrations.

Equation (14) is a conditional block estimate in the inherited
source norm. On the prescribed logarithmic coupling, a physical
rescaling also introduces inverse powers of the lattice spacing
and the source radii. The exponent in (14) has not been shown to
pay those factors. Consequently (14) does not close E07 or assert
that the physical Ward defect vanishes.

## 6. Reproducibility and acceptance scope

Run:

```sh
python3 -I -B n1/research/joint60_20261209/wilson/check_full_defect_compact_block.py
```

The exact checks cover all four spinor and three color positions,
the complete hopping derivative's bound, the raw enumeration and
positive radius arithmetic, full linear/cubic Gaussian contractions,
odd-source logarithmic differentiation, and nonzero source
saturation at a zero physical scalar body. The analytic uniformity
in (12)–(14) follows from the stated theorem and its checked input
hypotheses; finite checks are not a numerical evaluation of the
full lattice Haar integral.

| E08 clause | Supplied here | Still missing |
|---|---|---|
| Complete local quantum expansion and controlled remainder | Complete single-block connected expansion and (12)–(14), after every fine integration on the actual declared coarse domain | Remaining coarse integration, physical vacuum normalization and all-scale/irrelevant remainder control |
| Common relevant, marginal, equation and coincident terms | Full exact source algebra with common coefficients; none of these terms is removed | One physical local renormalization prescription on the eventual continuum hierarchy |
| Nonperturbative control | Original compact integration with all degrees and rough configurations; no perturbative truncation | Completion of the physical-measure and continuum clauses |

The proposed grade remains the existing default partial grade,
subject to separate review of the full unchanged gate. This packet
does not edit the ledger, change a criterion or award itself points.

