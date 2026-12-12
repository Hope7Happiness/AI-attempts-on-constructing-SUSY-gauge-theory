# Wilson equation contacts on one joint continuum and volume subsequence

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
`/root/majorana_research`. Date: 7 December 2026, Asia/Shanghai.
Task `november-majorana-source-pressure-20261201`, Issue #270, coordinated
with #134. Route `wilson_majorana`; existing gates D03 and D04.
Input main: `4a44491034477a2b1404d98f186662b70334cb5a`.

The first missing statement addressed here is a cutoff- and
volume-independent distribution estimate for an actual physical source
subfamily, and convergence of that subfamily on one common sequence.
The subfamily consists of ordinary gluinos and their original Wilson
equations, with at least as many equation insertions as ordinary
insertions, together with bounded physical Wilson-loop cylinders.
The complete original gauge–Majorana measure is integrated throughout.
The source identity below also retains the complementary, uncontrolled
ordinary-gluino coefficients. No integration variable or spectral sector
is removed.

## 1. Pinned inputs and the transfer from overlap

Use the Wilson operator, field normalization and charge form of
[gap_and_locality.md](../stage30_20261124/wilson/fine/gap_and_locality.md),
equations (1)–(5), at the input main. In particular, the full canonical
Majorana field is `psi`, its action is `psi^T C D_W psi/2`, and
`C^T=-C`, `D_W^T C=C D_W`. All four spinor entries and all three
adjoint-color entries at every site remain. The covariant shifts include
the periodic spatial and antiperiodic temporal signs.
The original charge form obeys \(C^\dagger C=\mathbf1\), so every
displayed factor \(\|C^{-1}\|^k\) below is exactly one.

The negative-action Gaussian and the odd sources placed on the left are
fixed by [source_module.md](../stage30_20261124/wilson/fine/source_module.md),
equation (1). The direct full-field normalization is the earlier
[Majorana pressure theorem](majorana_bare_pressure.md), equations
(1), (4) and (14). That note pins the November QCD finite-minor and
saturation inputs and the original Majorana normalization proof; the
present argument does not infer a Majorana statement by taking a square
root of a Dirac measure.

The new cross-route input is the mechanism in the overlap notes
[physical_gluino_equation_contacts.md](../overlap_adjoint_20261205/physical_gluino_equation_contacts.md),
[balanced_gluino_gauge_equation_limit.md](../overlap_adjoint_20261205/balanced_gluino_gauge_equation_limit.md)
and [four_space_balanced_equations.md](../overlap_adjoint_20261205/four_space_balanced_equations.md),
all at the input main. Their algebraic mechanism is re-proved below for
the actual Wilson action. The overlap source-sign convention cannot be
copied: its Gaussian exponent is positive, whereas the Wilson exponent
is negative. Equations (3)–(6) below include the necessary sign change.
No chiral overlap identity, same-Weyl surplus theorem, admissibility
collar, or overlap-normalized expectation is imported.

## 2. One positive original Wilson probability

For every complete spinor, equation (5) of the Wilson input gives

\[
 \operatorname{Re}D_W
 =m\mathbf1+\frac12\sum_{\mu=1}^{4}
      (T_\mu-\mathbf1)^\dagger(T_\mu-\mathbf1)
 \ge m\mathbf1.                                                     \tag{1}
\]

For `m>0` the full Wilson operator is invertible on every compact gauge
field. To fix the Pfaffian sign, multiply all hopping terms by a real
number between zero and one. The Hermitian lower bound is then at least
`m+4-4t>0`. The original Majorana reality relation makes the oriented
Pfaffian real. Its square is the nonzero Wilson determinant, so the
oriented Pfaffian cannot change its positive onsite sign along this
interpolation. Continuity in `m` gives

\[
 \frac{\operatorname{Pf}(CD_W(m;U))}{\operatorname{Pf}(C)}>0
       \quad(m>0),\qquad
 \frac{\operatorname{Pf}(CD_W(0;U))}{\operatorname{Pf}(C)}\ge0.       \tag{2}
\]

At identity links and `m=0`, a vector in the kernel of `D_W` would have
zero quadratic form in (1). Every covariant difference would vanish.
The antiperiodic temporal boundary then forces that vector to be zero.
Thus the Pfaffian is strictly positive on a nonempty open neighborhood
of identity links. The ordinary Wilson plaquette weight is strictly
positive there. Consequently the complete original `Z_m` is positive
for every finite box, every `m>=0` and every finite nonnegative gauge
coupling parameter. The stronger existing integrated pressure bound is
consistent with this argument but is not needed to divide any
background Pfaffian.

The measure
`exp(-S_g) Pf(CD_W) dU / [Pf(C) Z_m]` is therefore a probability.
This is the marginal obtained by the full original Majorana integral,
with its original unsquared normalization. Zero-Pfaffian configurations
are retained; their nonzero saturated source coefficients have not been
set to zero. Equation (2) is used only for the vacuum marginal and the
balanced coefficients which are proved to contain its Pfaffian factor.
The argument makes no assertion of pointwise Pfaffian positivity at
negative bare mass.

## 3. Undivided equation–ordinary identity and both signs

Let `eta` be the original odd source for the full canonical field and
let `xi` be an odd source for its original equation `D_W psi`, ordered
before `eta`. Write `Z(eta,xi;U)` for the finite Berezin polynomial at
fixed links, with exponent

\[
 -\frac12\psi^TCD_W\psi+\xi^TD_W\psi+\eta^T\psi.
\]

All source coefficients include the original oriented Berezin measure.
At an invertible Wilson operator, the same completion of the square as
in the source input gives

\[
 Z(\eta,\xi;U)=
 \exp\!\left[-\xi^TC^{-1}\eta
             -\frac12\xi^TD_WC^{-1}\xi\right]Z(\eta;U).              \tag{3}
\]

Indeed the mixed and equation–equation covariance matrices before the
minus sign in the source exponent are, respectively,

\[
 D_W(CD_W)^{-1}=C^{-1},\qquad
 D_W(CD_W)^{-1}D_W^T=D_WC^{-1}.
\]

The transpose relation `D_W^T C=C D_W` is used in the second equality.
To include every kernel, replace the action and equation together by
`D_W+epsilon` for `epsilon>0`. Both sides of (3), after multiplying out
the finite source exponentials, are finite polynomials in `epsilon`.
Their coefficientwise limit proves (3) before division at every field.
This also proves the identity with arbitrary gauge-dependent test rows
and any bounded gauge spectator inside the same Haar integral.

The fixed equation contact prescription multiplies the tagged integrand
by `exp(+xi^T D_W C^{-1} xi/2)`. It therefore subtracts all original
equation–equation contractions and gives exactly

\[
 e^{+\xi^TD_WC^{-1}\xi/2}Z(\eta,\xi;U)
       =e^{-\xi^TC^{-1}\eta}Z(\eta;U).                              \tag{4}
\]

The subtraction is a source polynomial with the complete original local
Wilson operator as coefficient. It does not alter the vacuum action or
measure. The Wilson operator has nearest-neighbor range, so the
prescription is local at every cutoff. Its full coefficient, including
Wilson and thermal-seam terms, is retained.

Choose `k` specified full equation test rows and `l` ordinary test rows.
For `k>l`, the coefficient in (4) is zero. For `k=l`, let `M` be the
`k` by `k` matrix obtained by evaluating `C^{-1}` on the two ordered
lists of rows. With all equation source tags before all ordinary tags,
the coefficient in the source polynomial is

\[
 (-1)^{k(k+1)/2}\det M\,
       \frac{\operatorname{Pf}(CD_W)}{\operatorname{Pf}(C)}.          \tag{5}
\]

There are `k` minus signs from (4) and `k(k-1)/2` permutations needed
to put all the odd equation tags first. For the actual ordered physical
word, a source monomial of degree `2k` contributes the additional
factor `(-1)^{(2k)(2k-1)/2}=(-1)^k`. Thus its contact-subtracted reading is

\[
 (-1)^{k(k-1)/2}\det M\,
       \frac{\operatorname{Pf}(CD_W)}{\operatorname{Pf}(C)}.          \tag{6}
\]

In particular, the ordered physical equation–ordinary two-point contact
is `+C^{-1}`. The corresponding ordered odd-source coefficient is
`-C^{-1}`. For `k<l`, (4) retains the complete original coefficient of
the remaining `l-k` ordinary rows, with its exact permutation sign and
all its possible zero-mode saturation. This latter sector is not given
a continuum bound in this note. No same-chirality simplification is
asserted for Wilson fermions.

## 4. Physical spacetime variables and uniform distributions

Fix the physical length unit. For integers `n>=0`, use

\[
 a_n=\frac1{36\,3^n},\qquad L_n=3^n,\qquad
 N_n=\frac{L_n}{a_n}=36\,3^{2n},\qquad
 m_n=0,\qquad \beta_{N_n}=4\log N_n.                               \tag{7}
\]

The centered four-torus has physical side `L_n`, periodic gauge and
spatial fermion boundaries, and antiperiodic temporal fermions. All
periods are divisible by three, the temporal extent is even, and
`N_n>=36`. This preserves the original logarithmic bare-coupling
prescription at the original topological angle `theta=0`. No claim for
a nonzero topological angle is made. No fixed-physical-scale mass or coupling calibration is
inferred from (7). The theorem below also holds for any prescribed
`m_n` in `[0,1/2592]` on the same boxes and gauge-coupling sequence.

The canonical field obeys `psi(x)=a_n^{3/2} psi_physical(a_n x)`.
Consequently its smeared ordinary row is `a_n^{5/2}` times the fine
lattice test sum. Varying the physical field by a smooth test varies
the canonical coordinate by `a_n^{3/2}` times that test. Differentiating
the original action therefore gives the smeared equation row
`a_n^{3/2}D_W psi`. Each mixed pair in (6) supplies exactly `a_n^4`,
the physical volume of one fine cell. The original spinor charge form
and full color contraction remain in that pair.

Take `h` bounded physical gauge cylinders `L_1,...,L_h`, evaluated at
their independent spacetime base points. Each is a bounded continuous
function of finitely many normalized fundamental closed-loop traces.
Use axis-parallel polygon shapes with vertices in
`union_s (36*3^s)^{-1} Z^4`, so each fixed shape is represented exactly
at all sufficiently fine cutoffs. A product prescribed at a common
base point is included as its own cylinder label. This fixes the
coincident product before taking a weak limit. Ordinary products of
separate limiting `L^infinity` representatives are not used to invent
coincident products.

Let `Phi` be a smooth compact scalar joint test of the `k` equation
positions, `k` ordinary positions and `h` gauge base points. Fix full
spinor-color covectors of norm at most one on each equation and
ordinary leg; the spinor indices remain in the charge pairings.
For each permutation `pi` of the ordinary legs, `Phi_pi` means the
restriction identifying each ordinary position with its paired
equation position. At finite cutoff equation (6) is the finite sum
of these determinant terms. Each term is the discrete integral of
`Phi_pi` times the corresponding charge pairings and the original
normalized `h`-cylinder moment. All `k+h` independent site sums carry
one factor `a_n^4` each.

For a test supported in `[-R,R]^{4(2k+h)}`, with `R>0` and `a_n<=1`,
each determinant term obeys the explicit bound

\[
 \|C^{-1}\|^k
 \left(\prod_{j=1}^{h}\|L_j\|_\infty\right)
 (2R+2)^{4(k+h)}\|\Phi\|_\infty.                                  \tag{8}
\]

Indeed each remaining coordinate has at most `2R/a_n+2` possible fine
cells, and the expectation of the bounded gauge product costs exactly
the displayed product of suprema by (2). The full coefficient costs at
most `k!` times (8). For arbitrary full fiber rows, also multiply by
their norms. Finite multilinear combinations extend the statement to
the full spinor-color tensor test space; no preferred spinor components
are discarded.

Extend every gauge cylinder constantly on fine cells. Replacing the
remaining lattice sample of `Phi_pi` by its exact cell integral costs
at most

\[
 \|C^{-1}\|^k
 \left(\prod_{j=1}^{h}\|L_j\|_\infty\right)
 (8k+4h)a_n(2R+2)^{4(k+h)}
 \|\nabla\Phi\|_\infty                                             \tag{9}
\]

per permutation, once the compact support and its nearest-neighbor
equation collar are away from the thermal seam. Here the gradient
norm is the largest absolute first partial derivative of the scalar
test. Along a paired coordinate the diagonal test varies in two of
the original arguments; along a gauge coordinate it varies in one.
There are four coordinates per argument, giving `8k+4h`. All sampled
or integrated nonzero cells lie in `[-R-1,R+1]^{4(k+h)}`. This proves
(9) by the elementary integral form of the mean-value estimate, with
constants independent of the fields, cutoff and physical box.

Thus (8) is a uniform distribution bound at every fixed source degree,
including all collision diagonals of this source subfamily, and (9)
controls its physical Riemann approximation. The scheme is the original
operator-valued contact subtraction (4). The case `k>l` is identically
zero at every cutoff. Odd total degree is zero by the original Majorana
parity. No bound for unrestricted ordinary surplus follows from these
statements.

## 5. One common subsequence and its exact limiting contacts

First choose a countable uniformly dense dictionary of continuous
functions of every finite list of trace arguments, with rational-grid
polygon labels as above, normalized to supremum at most one. Include
complex conjugates, reflected shapes and every prescribed finite
coincident product in this countable dictionary. Extend each cylinder
field periodically from the centered torus to `R^4`, constantly across
each fine cell. A shape which is not yet representable may be assigned
zero at the finitely many cutoffs before it becomes representable.

The unit ball of `L^infinity(R^4)` is compact in its weak-star topology
because it is the dual unit ball of `L^1(R^4)`. This topology is
metrizable on the ball since `L^1(R^4)` is separable. The countable
product of these balls is consequently compact and metrizable. Each
finite-cutoff normalized Wilson marginal from Section 2 pushes
forward to a Borel probability on this one product. There is one
subsequence on which these probabilities converge weakly.

A finite product of smeared cylinder evaluations is a bounded
continuous function on that product space. Its expectations therefore
converge on this single subsequence, for every finite list of cylinder
labels and `L^1` tests. For a general joint `L^1` spacetime test, finite
sums of products of one-point `L^1` tests are dense in the product-space
`L^1` norm. The error is bounded by that norm times the product of
cylinder suprema. This proves convergence for every joint test.
Uniform approximation on the compact trace-argument range extends the
result from the dictionary to every continuous cylinder of the stated
class. No choice of subsequence depends on the number of equation
insertions or the particular smooth test.

Apply (9) and this joint moment convergence to each finite permutation
term. The limiting ordered physical coefficient for `k=l` is

\[
 (-1)^{k(k-1)/2}\sum_{\pi\in S_k}\operatorname{sgn}(\pi)
 \int_{(\mathbb R^4)^{k+h}}
       \Phi_\pi\,
       \left(\prod_{i=1}^k M_{i,\pi(i)}\right)
       \left\langle\prod_{j=1}^{h}L_j\right\rangle\,
       \mathrm d^{4(k+h)}x.                                         \tag{10}
\]

In (10), `M_{i,pi(i)}` is only the fixed spinor-color pairing of the
two corresponding full fiber covectors by `C^{-1}`; the position
Kronecker delta has already been integrated into `Phi_pi`. `S_k` is
the finite set of permutations of `k` ordered objects, and the angle
brackets in (10) are the cylinder moment of the limiting probability
just constructed. The same notation `M` and the same determinant
ordering as in (5)–(6) are retained. The source-polynomial version has
the sign in (5) instead.

The absolute value of each term in (10) is at most

\[
 \|C^{-1}\|^k
 \left(\prod_{j=1}^{h}\|L_j\|_\infty\right)
 \int_{(\mathbb R^4)^{k+h}}|\Phi_\pi|.                              \tag{11}
\]

The limit for `k>l` is zero. For one equation and one ordinary field,
with full smooth covector tests `f,g` and no spectator, the ordered
physical reading is exactly the nonzero mixed distribution

\[
 \int_{\mathbb R^4} f(x)C^{-1}g(x)^T\,d^4x.                        \tag{12}
\]

The coefficient `+1` follows from the original Wilson action; it is not
chosen by rescaling a current. A gauge-invariant full spinor-color trace
with the original charge form divided by twelve gives the scalar
delta contact with coefficient one. This nonzero contact is not an
interaction witness at separated points.

Normalization, multilinearity, restriction of source lists, odd
permutation signs and the original conjugation identities are finite
identities of (4) and the common gauge-cylinder dictionary. The one
quadratic equation-contact subtraction is applied to the entire source
list before extracting any coefficient. Setting tags to zero commutes
with it. For two source lists, the quadratic form on their sum contains
the two individual forms and their full mixed equation–equation term;
that mixed term is the prescribed additional collision counterterm.
Thus a combined renormalized word is defined by the global subtraction,
not by ordinary multiplication of two separately subtracted words.
The latter operation can expose uncontrolled ordinary surplus terms.

All the stated identities pass simultaneously to (10) using (8)–(11)
where every compared renormalized coefficient belongs to the balanced
family. The coincident gauge products use the prescribed product
cylinder labels. No compatibility with an unconstructed unrestricted
ordinary-gluino limit is asserted. In particular the involution may be
imposed on the dictionary before extracting the subsequence, and
equality with the finite conjugate is preserved term by term.

The limiting gauge law is continuously translation invariant. At
finite cutoff the original law is invariant under lattice translations.
For a fixed physical translation choose fine-lattice translations
converging to it. Their action on each `L^1` test converges in `L^1`;
the cylinder fields have uniform `L^infinity` bound. Passing the exact
finite invariance through the common subsequence proves invariance
of all products of smeared evaluations, which determine the Borel law.
The contact formula (10) then has the same common translation law.
Compact spinor tests are eventually away from the temporal seam, and
the finite seam is moved with the translated spin frame. No periodic
supertrace replaces the original thermal trace.

## 6. Novelty and remaining gates

The old Wilson source-transfer theorem gives fixed-positive-spacing
operator bounds. Its source norm alone permits powers of the inverse
physical spacing and does not supply (8)–(12). The new estimate uses
the original equation identity to cancel the full inverse before
normalization, and then the reciprocal physical equation/ordinary
dilations to obtain precisely one physical cell volume per pair.
The common subsequence has both `a_n -> 0` and `L_n -> infinity`.
It is consequently distinct from the existing Wilson fixed-spacing
thermodynamic compactness result and from the unmerged equal-time
associative CAR-symbol work mentioned in Issue #270.

This is a partial supplier for D03: an explicit physical spacetime
test topology, uniform bounds and a fixed compatible coincident
prescription for a stated physical subfamily. It is a partial supplier
for D04: one common sequence and exact source identities for that
subfamily, together with the bounded physical gauge dictionary.
Neither gate is completed. No conclusion is proved for unrestricted
ordinary surplus, an interacting massless Wilson trajectory, fixed
renormalized coupling, nontrivial separated interaction, arbitrary
rotations, or the full renormalized gluino/supercurrent hierarchy.
The zero-bare-mass sequence in (7) is not claimed to solve B08.

No score or acceptance criterion is changed by this proof file.
Distinct internal AI scope review must compare the new supplier with
the unchanged D03 and D04 criteria before any separate assessment.

The adjacent exact checker evaluates source signs, equation-contact
subtraction and zero-stratum polynomial identities on complete finite
Wilson spin-color matrices and independent small exterior algebras.
Those finite calculations do not replace the analytic compactness and
distribution argument in Sections 4–5. They evaluate no interacting
Haar integral and claim no external human review or formal verification.
