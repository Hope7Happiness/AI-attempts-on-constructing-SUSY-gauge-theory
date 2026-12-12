# Complete local scalar-mass coefficients with arbitrary gauge histories

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
`/root/wilson_construction`. Date: 9 December 2026, Asia/Shanghai.
Input main: `fc5e916a1e54ce8b706c9bd33968612c6573233f`.
Existing task: `november-majorana-source-pressure-20261201`,
[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
with the [Issue 16](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/16)
current interface. Both live ownership records were read. Their owner and
full physical source prescriptions are unchanged.

## 1. The new estimate and the exact distinction from prior work

At every gauge history, the complete Wilson Pfaffian polynomial in the
**independent scalar masses at all spacetime sites** has nonnegative real
coefficients when expanded about bare mass zero. All twelve Majorana
coordinates at each site remain; the site degree is six. This gives a
pointwise coefficient majorant, including at singular original matrices.

Combining it with the existing exact local-mass transfer theorem proves
an absolute gauge-integrated bound with the **original signed denominator**:

\[
\boxed{\displaystyle
\frac1{Z_m}\int dU\,e^{-\beta E(U)}
 \sum_{0\le k_y\le6}\left(\prod_y r_y^{k_y}\right)
 \left|\left[\prod_y\delta_y^{k_y}\right]P_{m+\delta}(U)\right|
\le
\left(\frac{1+|m|}{1+m}\right)^{6V}
\prod_y\left(1+\frac{r_y}{1+|m|}\right)^6,
\qquad m>-1 .}
\tag{1}
\]

Here `P`, `Z`, the independent scalar mass shifts `delta_y`, their
coefficient degrees `k_y`, and the nonnegative radii `r_y` retain the
meanings in the source notes listed below. `V` is the number of spacetime
sites. `E` is the original Wilson plaquette energy, so that
`exp(-beta E)` is the original gauge weight. Only finitely many `r_y`
need be nonzero. Equation (1) includes every degree allowed by that
source polynomial, including complete saturation.

Any bounded measurable function of the **entire** original gauge history
can multiply the integrand, at the additional cost of its supremum norm.
No time-slice factorization of this gauge spectator is required. This is
the extension: the prior local-mass transfer theorem bounds absolute
values of already gauge-integrated source coefficients, and expressly
leaves arbitrary whole-history gauge spectators outside its proof.

At nonnegative bare mass the prefactor in (1) is exactly one. Throughout
the original negative tube it is less than three:

\[
-\frac1{12V}\le m\le0
\quad\Longrightarrow\quad
\frac{Z_{\rm abs}(m)}{Z_m}
\le\left(\frac{1-m}{1+m}\right)^{6V}<3,
\tag{2}
\]

where `Z_abs` is the original gauge integral of the absolute Pfaffian,
as already defined in the signed-mass boundary source. No absolute
Pfaffian measure is substituted for the physical theory.

This is a new estimate for the complete **scalar-mass** source family.
It does not bound every ordinary gluino cofactor, the physical
supercurrent, a conditional coarse-gauge denominator, or the full
renormalized hierarchy. C14 is already partial; no new grade or score
is requested from (1).

## 2. Exact inputs

Every repository file below is read at the input main commit. Its
immutable Git blob and SHA-256 are recorded in the adjacent source
manifest.

1. `n1/research/november_majorana_transfer_20261201/wilson_gaussian_mixture_step_dec09.md`,
   equations (1), (2), (6): the complete original charge relation,
   gamma-five Hermiticity, accretivity and normalized Pfaffian orientation.
2. `n1/research/team_20261124/c14/canonical_source_metric_20261125/continuation/bilocal_sources/input/pr93_local_mass_sources.md`,
   equations (1), (2), (8), (9), (13), (14): the canonical scalar-mass
   normalization, complete local coefficients, same-measure thermal
   trace and all-degree local-mass budget.
3. `n1/research/team_20261124/b08/mass_convexity.md`, equations (4.1),
   (4.2): the already proved comparison
   `0 <= partial_m log Z_m <= 6 V/(1+m)` on every `m>-1`.
   This input is attributed to Claude Code, `claude-fable-5-2`, under
   Li Botao; it is not new work of the present author.
4. `n1/research/stage35_followup_20261124/sources/signed_mass_transfer_boundary.md`,
   equations (7), (9): the old sharper charged-trace comparison and the
   separate absolute-Pfaffian normalization requirement.
5. `n1/research/stage35_followup_20261124/sources/static_charge_partition_bound.md`:
   the prior nonnegative-mass character and mixed-word theorems.
6. `n1/research/team_20261124/c14/canonical_source_metric_20261125/interfaces/source_metric_interface.md`,
   equations (12), (13): the charged-sector and whole-history interfaces.

The analytic polynomial input is Steve Fisk,
[Aspects of Stable Polynomials, arXiv:0803.0286v1](https://arxiv.org/pdf/0803.0286v1),
Fact 1(5) and Fact 4, pages 2–3: differentiation preserves nonvanishing
on a product of right half-planes, unless the derivative is identically
zero; a real polynomial with that nonvanishing property has coefficients
of one sign. The required elementary argument is included in Section 4.

The November donor interface remains the full-density norm condition in
`OpenAI-QCD-20261104` at `53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7`,
`proof/YM/Massive/Reservoir/Norm.lean`, `Bank.planetary`, as audited in
`november_majorana_transfer_20261201/donor_pressure_source_audit.md`.
Equation (1) supplies an absolute local scalar-source budget in the
original theory. It does not supply that donor's whole Grassmann norm,
all-direction reflection condition, accumulated scalar budget or
physical Ward-root hypothesis.

## 3. Pointwise mass polynomial on the complete field space

Keep the full Wilson matrix, all four spinor entries, all three adjoint
colors, spatial periodicity, temporal antiperiodicity and the integrated
temporal gauge holonomy. A scalar mass profile acts by multiplication on
the original field. Thus the notation
`D_W(0)+delta` below means the full original matrix plus that scalar
multiplication, not a new field or a restricted matrix.

The inherited identities are

\[
D_W(0)^T C=CD_W(0),\qquad
D_W(0)^\dagger=\gamma_5D_W(0)\gamma_5,
\qquad
\operatorname{Re}D_W(0)
=\frac12\sum_{\mu=0}^3(2-T_\mu-T_\mu^\dagger)\ge0.
\tag{3}
\]

For a complex profile whose every site value has positive real part,

\[
\operatorname{Re}\langle v,(D_W(0)+\delta)v\rangle
\ge\min_y\operatorname{Re}\delta_y\,\|v\|^2>0
\qquad(v\ne0).
\tag{4}
\]

The original matrix is therefore invertible. Its undivided normalized
Pfaffian is nonzero:

\[
P_\delta(U)
=\frac{\operatorname{Pf}(C(D_W(0)+\delta))}{\operatorname{Pf}(C)},
\qquad
P_\delta(U)^2=\det(D_W(0)+\delta)\ne0.
\tag{5}
\]

The original negative fermionic exponent has the same normalized sign:
its half dimension is `6V`, an even integer. No inverse of `D_W(0)`
occurs in (5). Its possible zero modes are retained.

For real profiles, gamma-five Hermiticity makes the determinant real.
Consequently the square of the polynomial in (5) equals the square of
its coefficientwise complex conjugate. The polynomial ring has no zero
divisors, so those two polynomials are equal or opposite. The coefficient
of the complete onsite monomial is

\[
\left[\prod_y\delta_y^6\right]P_\delta(U)=1.
\tag{6}
\]

It fixes the plus sign. Thus the entire polynomial has real coefficients.
It is nonzero on the connected positive real orthant by (4), so its sign
there is constant. On a uniform profile of positive value tending to
infinity, division by that value to power `6V` tends to one by (6).
Consequently the sign is positive throughout the positive real orthant.
The original twelve fields at one site bound its degree in that site's
scalar mass by six. Equations (4)–(6), together with Section 4, prove

\[
\boxed{\displaystyle
\left[\prod_y\delta_y^{k_y}\right]P_\delta(U)\ge0
\quad\text{for every }0\le k_y\le6,
\quad\text{at every original gauge field}.}
\tag{7}
\]

This statement is about expansion in the original bare masses around
zero. It is not a claim about coefficients in `1+m`; the earlier
mass-convexity fixtures have negative fieldwise coefficients in that
different variable, consistently with (7).

As an independent check of the uniform-mass special case, charge
compatibility makes the characteristic polynomial the square of (5),
so every eigenvalue occurs with even algebraic multiplicity. Accretivity
places it in the closed right half-plane. Gamma-five Hermiticity pairs
nonreal eigenvalues with their conjugates. The monic Pfaffian polynomial
is therefore a product of factors `m+lambda` with real `lambda>=0` and
`m^2+2 Re(lambda)m+|lambda|^2` for conjugate pairs, with the inherited
halved multiplicities. Every factor has nonnegative coefficients.
Diagonalizability is not required.

## 4. Why right-half-plane nonvanishing fixes every coefficient sign

For completeness, take a real polynomial nonvanishing whenever every
argument lies in the open right half-plane, and positive when every
argument is real and positive. These are exactly the properties proved
for (5). Its derivative in any argument is again nonvanishing on this
domain, or is the zero polynomial.

Here is a justification of the derivative statement. Treat the selected
argument as one complex variable. Its leading coefficient, as a function
of the other arguments, is the limit obtained by sending that argument
to positive infinity and dividing by its highest power. The limit is
uniform on compact subsets. Hurwitz's zero-free limit theorem implies
that this nonzero leading coefficient does not vanish on the product
of right half-planes. Thus the one-variable degree cannot drop there.
All its roots have nonpositive real parts; Gauss–Lucas puts all derivative
roots in the same closed half-plane. If the degree is zero, the derivative
vanishes identically. The zero-free limit assertion on several variables
follows by restriction to complex lines and the one-variable Hurwitz
theorem; the domain is connected.

Now fix the other arguments to positive real values. The resulting real
one-variable polynomial has roots in the closed left half-plane. Its
real linear factors and its conjugate quadratic factors have nonnegative
coefficients. Its leading sign is positive because its value is positive
for positive arguments. Hence its derivative is nonnegative there.

Repeat this argument for each successive derivative. The derivative
closure just proved preserves the needed nonvanishing property, and the
preceding step preserves the positive sign unless the derivative is
identically zero. Thus every mixed derivative is nonnegative on the
positive orthant. Taking every argument down to zero proves that every
coefficient is nonnegative, with its original factorial. This proves
the precise special case of Fisk's Fact 4 used in (7).

## 5. Coefficientwise domination through negative mass

Expand the polynomial (7) after replacing every mass by `m+delta_y`.
For every original coefficient degree, the triangle inequality and the
nonnegativity in (7) give the **pointwise** estimate

\[
\left|\left[\prod_y\delta_y^{k_y}\right]
                 P_{m+\delta}(U)\right|
\le
\left[\prod_y\delta_y^{k_y}\right]
                 P_{|m|+\delta}(U).
\tag{8}
\]

The right side is nonnegative. Multiply by the nonnegative source radii
and sum every degree. The result is the actual positive-mass polynomial:

\[
\sum_{0\le k_y\le6}\left(\prod_y r_y^{k_y}\right)
\left|\left[\prod_y\delta_y^{k_y}\right]
                 P_{m+\delta}(U)\right|
\le P_{|m|+r}(U).
\tag{9}
\]

No derivative of an inverse matrix or division by a zero Pfaffian is
used. In particular, a vanishing vacuum coefficient can coexist with
the coefficient one in (6), and all such saturated terms occur in (9).

The established local-mass transfer bound at the positive uniform mass
`|m|` gives

\[
\frac{Z_{|m|+r}}{Z_{|m|}}
\le\prod_y\left(1+\frac{r_y}{1+|m|}\right)^6.
\tag{10}
\]

This is its complete scalar-source statement, at arbitrary marked
times. The original canonical normalization is essential: no
mass-dependent hopping Jacobian is added. The already proved uniform
mass comparison gives

\[
\frac{Z_{|m|}}{Z_m}
\le\left(\frac{1+|m|}{1+m}\right)^{6V},
\qquad m>-1.
\tag{11}
\]

Integrating (9) with the original Wilson weight and combining (10) and
(11) proves (1). If a bounded measurable whole-history gauge function
multiplies any coefficient, put its modulus inside (9) and use its
supremum norm. This is legitimate before the complete gauge integration,
so the function need not be a sum of time-slice-local words.

In particular, at zero bare mass each local-mass coefficient defines a
nonnegative gauge measure before normalization. This statement does not
say that arbitrary fermionic source coefficients are nonnegative.

## 6. Exact uniform sign budget on the original negative tube

Set every source radius to zero in (1). For `m<=0`, this gives

\[
1\le\frac{Z_{\rm abs}(m)}{Z_m}
\le\left(\frac{1-m}{1+m}\right)^{6V}.
\tag{12}
\]

The first inequality is the triangle inequality and the already proved
strict positivity of the original thermal partition. At the lowest
allowed mass, the logarithm of the upper bound satisfies

\[
\begin{aligned}
6V\log\frac{12V+1}{12V-1}
&=6V\log\left(1+\frac2{12V-1}\right)\\
&\le\frac{12V}{12V-1}\le\frac{12}{11}
<\frac{263}{240}\\
&=1+\frac1{12}+\frac1{80}
<2\sum_{j=0}^{\infty}\frac{(1/2)^{2j+1}}{2j+1}
=\log3.
\end{aligned}
\tag{13}
\]

This proves (2) for every finite `V>=1`; the physically admitted even
temporal boxes are a subset. The original four-dimensional sequence
uses `V=N^4`, so its specified lower endpoint `-1/(12N^4)` is covered
without an asymptotic qualifier or a separate finite prefix.

For any bounded whole-history gauge function, its normalized signed
expectation is therefore bounded by three times its supremum norm on
this tube. Equation (1) simultaneously extends this to every original
local scalar-mass coefficient with the explicit local support/radius
cost; it does not require taking absolute values only after gauge
integration.

The previous subpole chessboard theorem gives a stronger asymptotic
average-sign estimate on its separately stated mesobox families and
negative-mass interval. The present proof makes no claim to replace it.
The contribution here is the exact finite-regulator pointwise polynomial
majorant and its complete local-scalar-source consequence.

## 7. A prior sharper charged theorem must not be counted again

The older signed-mass transfer boundary theorem already proves

\[
0\le\frac{Z_{\rm static}(m)}{Z_m}
\le d(1+m)^{-6V},\qquad -1<m\le0,
\tag{14}
\]

for an external finite representation of dimension `d`. In the
specified negative tube its loss is less than two, since

\[
-6V\log\left(1-\frac1{12V}\right)
\le\frac{6V}{12V-1}\le\frac6{11}
<\frac23<\log2.
\tag{15}
\]

Thus (14) is sharper for charged traces than the bound obtained by
putting a character into (12). It already gives the corresponding
mixed-time-word comparison with representation dimensions and the
original insertion norms. This is prior work, not a new static-charge
theorem or an additional score supplier. Its coherent temporal-routing
norm limitation remains as stated in that source.

Equation (12) addresses the different empty-coefficient requirement
`Z_abs/Z` in that source's equation (9). Equation (1) then controls the
absolute gauge norm of every complete local scalar-mass coefficient,
with arbitrary bounded gauge-history spectators.

## 8. Physical scope, checks and next estimate

All source coefficients of the original theory remain present. Only the
stated scalar-mass family is bounded here. The proof does not provide
the full ordinary-gluino cofactor norm, a lower bound for the physical
Ward denominator, a negative Ward numerator, or a tuned critical family.
The absolute bound in (12) has no sign information about such a numerator.

Physical scalar-composite normalization still has its actual cost. For
the usual scalar mass profile `delta_y=a mu(a y)`, the right side of
(1) contains `product_y(1+a |mu(a y)|/(1+|m|))^6`. At fixed physical
support the number of sites grows as the inverse fourth power of the
spacing. No uniform physical composite bound or subtraction is inferred
from that expression. Ordinary current factors and the complete source
norm required by the donor theorem remain separate missing estimates.

The adjacent checker builds the complete four-spinor, three-color Wilson
matrices on noncommuting rational-link fixtures; it extracts each
independent-site scalar-mass polynomial by exact Pfaffian interpolation,
checks it against independent determinants, retains a vacuum-zero
thermal fixture and its nonzero saturated coefficients, and checks
every translated coefficient inequality. Rational sign-budget checks
and source-byte verification are separate. Its finite assertions do
not evaluate an interacting Haar integral or establish the analytic
uniformities, which are proved above and require a separately attributed
review.

Run from the repository root:

```sh
python3 -I -B n1/research/joint60_followup_20261209/wilson/check_local_mass_history.py
```

The next missing source estimate is the original ordinary-gluino and
current cofactor family, including all physical rescalings and the
actual negative critical trajectory. No acceptance criterion or score
is modified by this packet.
