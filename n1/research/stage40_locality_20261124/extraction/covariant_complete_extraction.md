# Complete covariant extraction with a fixed local support cost

**24 November 2026. Human operator: Li Botao. AI author: ChatGPT,
GPT-6 Astra Pro, operator-extraction agent.**

Research input: `87d00813a98f6242ccf32d16198f39d3de8b7e2f`.
Every linked earlier proof below refers to its version at this input.

This is a conditional extraction theorem. Its premise is a complete
background-supported logarithm in the already declared joint norm. The
fixed-background theorem in the input commit does not alone establish that
premise. The distinction is explicit in section 8 below.

The source conventions and matrix transpose identities are those of
[`forest_symmetry_and_channels.md`](../../stage40_20261124/extraction/forest_symmetry_and_channels.md)
and the physical normalization of
[`exact_blocking.md`](../../stage30_20261124/wilson/exact_blocking.md).
All spinor matrices below act on the complete four-component spinor.

## 1. Precise premise, including the scalar reference

Use the connected cell supports and notation of the complete compact
logarithm theorem. Suppose the **entire** finite-cutoff logarithm, including
its exact reference and scalar factors, is written as

\[
 V=\sum_Y V_Y(\bar U,\chi,\eta),\qquad
 \sup_x\sum_{Y\ni x}e^{b|Y|}\|V_Y\|_{2,\rho,\rho_l}
       \le\epsilon .                                      \tag{1}
\]

Here the second radius is a common positive radius for every actual coarse
link coordinate; the last radii are the existing positive original-source
radii. Every coefficient of \(V_Y\) depends only on links and fields in
\(Y\). The norm is the complete absolute coefficient norm, uniform over
the declared compact real centers and fixed root frames. Its scalar
coefficient is included. Require the displayed local representation to be
gauge covariant, with the actual translation and spin-structure identities.
The common analytic domain includes the identity connection. No coordinate
permutation symmetry of the retained forest is added.

If the known theorem controls only a correction, apply (1) after adding
the already proved connected norms of the classical reference, its
determinants, retained quadratic, Haar factors, and source contacts.
In that case \(\epsilon\) is their **sum**, not the correction bound alone.
An unproved locality statement for an external reference factor is not
absorbed into the notation in (1).

A scalar constant \(c V_c\) is represented by its on-site terms; its
contribution to (1) is \(e^b|c|\). An extensive scalar is never discarded.

## 2. Fix the actual lattice representatives

Let \(\operatorname{tr}\) in the gauge representatives below be the ordinary
two-dimensional fundamental trace. Its generators are \(\sigma_a/2\), so
\(\operatorname{tr}[(\sigma_a/2)(\sigma_b/2)]=\delta_{ab}/2\).
This specifies a local extraction convention; it changes no term of the
physical density because the exact difference is retained in section 6.

For the positively oriented plaquette based at \(x\), define its curvature
representative and the centered adjoint covariant difference by

\[
 \begin{split}
 F_{\mu\nu}(x)&=\frac{\bar U_{\mu\nu}(x)
                           -\bar U_{\mu\nu}(x)^{-1}}{2i},
       &&\mu<\nu,\\
 \nabla_\mu\chi_x&=\frac12\left[
    \operatorname{Ad}(\bar U_\mu(x))\chi_{x+\hat\mu}
   -\operatorname{Ad}(\bar U_\mu(x-\hat\mu)^{-1})
                                      \chi_{x-\hat\mu}\right].
 \end{split}                                                \tag{2}
\]

The original temporal sign multiplies each transport crossing its seam.
Neither formula changes the number of gauge or spinor variables. Both
transform at \(x\). The curvature is Hermitian and traceless on real SU(2)
links; it is defined by the displayed entire group-word expression on the
complex chart. No principal logarithm is used in (2).

The complete conservative source-free local family is exactly:

| Sector | Every retained representative | Count |
|---|---|---:|
| Vacuum | \(1\) | 1 |
| Mass | \(\tfrac12\chi^TC\chi\), \(\tfrac12\chi^TC\gamma_{\mu}\gamma_{\nu}\gamma_{\rho}\chi\) for all four ordered triples, and \(\tfrac12\chi^TC\gamma_0\gamma_1\gamma_2\gamma_3\chi\) | 6 |
| First covariant derivative | \(\tfrac12\chi^TC\gamma_\mu\nabla_\rho\chi\) for all sixteen ordered choices, and \(\tfrac12\chi^TC\gamma_\mu\gamma_\nu\nabla_\rho\chi\) for all twenty-four choices with \(\mu<\nu\) | 40 |
| Gauge curvature | \(\operatorname{tr}(F_{\mu\nu}F_{\rho\sigma})\) for every unordered pair, with repetition, of \(01,02,03,12,13,23\) | 21 |

The total is \(1+6+40+21=68\). These are complex tensor coefficients;
reality and additional proved symmetries impose their actual relations.
The existing forest identity, including its quadratic fine insertion and
the normalized gauge-kernel ratio, is preserved. It does not justify
setting any of these coefficients to the microscopic six-channel values.

## 3. Scalar local jets without filling a large support

First separate supports containing a noncontractible lattice cycle.
Keep their entire coefficient in the winding remainder. On every other
support choose a lattice lift. For each anchor \(x\in Y\), each lifted
vertex can be joined to \(x\) by at most \(|Y|-1\) edges. Average the
following extraction over all anchors with weight \(1/|Y|\). The complete
set of lifts/path conventions is translated with the support; no arbitrary
thermal seam or origin enters the scalar coefficients.

On the lifted support, evaluate the original scalar activity on the
following **test connection**, only to determine its Taylor coefficients:

\[
 \bar U_\mu(z;F)=
 \exp\!\left[-\frac{i}{2}
       \sum_{\nu=0}^3 (z-x)^\nu F_{\mu\nu}\right],
 \qquad F_{\nu\mu}=-F_{\mu\nu}.                            \tag{3}
\]

Here the matrix \(F_{\mu\nu}\) is \(F_{\mu\nu}^a\sigma_a/2\).
The link-coordinate convention in the previous sections is
\(\bar U=\exp(i a^a\sigma_a/2)\); thus (3) gives
\(a_\mu^a(z)=-\tfrac12\sum_\nu(z-x)^\nu F_{\mu\nu}^a\).
The factor in (3) is therefore the source's exact Pauli normalization.
The linearized plaquette is

\[
 a_\mu(z)+a_\nu(z+\hat\mu)
      -a_\mu(z+\hat\nu)-a_\nu(z)=F_{\mu\nu}.               \tag{4}
\]

All constant and quadratic curvature coefficients are extracted from the
actual scalar function \(V_Y(\bar U(z;F),0,0)\), separately for this
local activity. Gauge covariance under a constant color rotation makes
the linear coefficient zero and makes its quadratic color contraction
the invariant inner product. There are precisely the twenty-one
unordered curvature pairs in the table.

For clarity on completeness through dimension four, radial gauge for a
smooth test connection obeys the exact identity

\[
 A_\mu(x+r)=\int_0^1 t r^\nu F_{\nu\mu}(x+tr)\,dt .       \tag{5}
\]

It follows by differentiating \(tA_\mu(x+tr)\), using
\(r^\nu A_\nu(x+tr)=0\). The parallel transport on each radial segment
is the identity in this gauge. Its Taylor coefficients consist of
curvature and its covariant derivatives. A scalar term linear in
\(F\), \(\nabla F\), or \(\nabla\nabla F\) has zero color trace.
The only nonconstant scalar coefficient of engineering dimension at most
four is therefore quadratic in \(F\). Formula (3) is the linear-curvature
part of (5). Since the scalar linear coefficient vanishes, its quadratic
coefficient is exactly the required dimension-four coefficient. Integrated
total derivatives are kept in the declared exact remainder convention.

This procedure uses the local activity before summing over periodic sites.
Consequently an orientation-odd curvature coefficient is not incorrectly
declared zero merely because the integrated perturbative topological
density has zero variation in a trivial periodic sector. Winding and
sector data remain in the full original density.

The finite-size norm bound needs no spanning surface. Write \(n=|Y|\).
At curvature component radius \(2\rho/n\), every coordinate in (3)
has complete coefficient norm at most \(\rho\). Substitution in the
complete coefficient norm is contractive at these radii. Therefore the
sum of all quadratic curvature-coordinate coefficients is at most

\[
             \frac{n^2}{4\rho^2}\|V_Y\|_{2,\rho,\rho_l}.
                                                               \tag{6}
\]

For one coefficient multiplying \(\operatorname{tr}(F_pF_q)\), the
sum of its three equal-color coordinate coefficients is \(3/2\) times
its absolute value. Here \(p,q\) denote only the six already listed
plane labels. Thus the sum of the twenty-one gauge coefficients supplied
by one activity is at most

\[
             \frac{n^2}{6\rho^2}\|V_Y\|_{2,\rho,\rho_l}.
                                                               \tag{7}
\]

Using \(n^2 e^{-bn}\le2/b^2\), the complete coefficient sum at one
anchor, after summing its actual supports, is bounded by

\[
 \boxed{\displaystyle
       \sum_{\text{21 gauge coefficients}}|\text{coefficient}|
                  \le\frac{\epsilon}{3b^2\rho^2}.}          \tag{8}
\]

The vacuum coefficient at one anchor has absolute value at most
\(\epsilon\). The extracted operators have at most seven actual
coarse sites: two elementary plaquettes sharing the anchor. No filling
surface of size \(|Y|^2\) is assigned to the remainder.

## 4. The complete Majorana mass and first-derivative coefficients

Use the complete shortest-path-family and temporal-seam compensation of
section 3 of
[`complete_coefficient_extraction.md`](../../stage40_20261124/extraction/complete_coefficient_extraction.md).
Apply it to the full source-free quadratic coefficient of (1), with
its complete reference term included. On a nonwinding support this fixes
each displacement. Entire winding activities stay in the remainder.

For the full flat-background kernel, the source proof's ordered-skew-matrix
factor two and the retained radius two give

\[
 \begin{split}
 \|M(0)\|&\le\epsilon/2,\\
 \|\partial_{p_\mu}M(0)\|&\le\epsilon/(2b),\\
 \left\|M(p)-M(0)
           -\sum_\mu p_\mu\partial_{p_\mu}M(0)\right\|
          &\le \epsilon |p|_\infty^2/(2b^2),
          \qquad p\text{ real}.                            \tag{9}
 \end{split}
\]

Every matrix is spinor and adjoint-color complete. The zero-order kernel
has the Majorana transpose sign for Clifford degrees zero, three and
four. The first displacement moment has the opposite sign, giving
Clifford degrees one and two. Constant color rotations leave the unique
adjoint invariant bilinear form. The six mass coefficients and forty
derivative coefficients are fixed by the normalized full trace with the
respective complete Clifford matrix, divided by twelve; include \(1/i\)
for the first momentum derivative, exactly as in the source proof.
Each Clifford matrix is unitary, hence

\[
 \boxed{\displaystyle
 \sum_{\text{6 masses}}|\text{coefficient}|\le3\epsilon,
 \qquad
 \sum_{\text{40 derivative terms}}|\text{coefficient}|
                                      \le20\epsilon/b.}    \tag{10}
\]

The finite lattice representative is the actual difference (2), whose
flat symbol is \(i\sin p_\mu\). The exact residual symbol is consequently

\[
 \begin{split}
 &M(p)-M(0)-\sum_\mu\sin p_\mu\partial_{p_\mu}M(0)\\
 &\quad=\sum_{\text{complete path occurrences}}M_Y(x,y)
            [e^{ip\cdot(y-x)}-1-ip\cdot(y-x)]
       +\sum_\mu(p_\mu-\sin p_\mu)\partial_{p_\mu}M(0).
                                                               \tag{11}
 \end{split}
\]

Both lines remain in the action. Their norm is bounded by

\[
       \frac{\epsilon}{2b^2}|p|_\infty^2
               +\frac{\epsilon}{12b}\sum_\mu|p_\mu|^3,
                                                               \tag{12}
\]

using the integral remainder \(|p-\sin p|\le|p|^3/6\).
This is an identity and an inequality at actual allowed thermal momenta;
evaluation at zero only specifies the local coefficient convention.

Gauge covariance completes the first derivative to (2). To see why no
additional dimension-four bilinear is lost, transport both spinors to the
anchor and use radial gauge. A curvature insertion beside two spinors
has dimension five. The remaining possible terms through dimension four
are the constant transported spinor and its first covariant derivative.
Their complete Clifford families are the ones already extracted in (10).
No equation of motion or spinor restriction enters this argument.

## 5. Explicit norm of the full local expression

Use the smaller background radius \(\rho/2\) and spatial exponent
\(b/2\), keeping retained radius two and all original-source radii.
On any real compact center the full coefficient majorants of a single
fundamental link, its adjoint transport, and the curvature in (2) are
respectively

\[
       e^{3\rho/4},\qquad e^{3\rho/2},\qquad e^{3\rho}.
                                                               \tag{13}
\]

The curvature is a difference of two four-link words with factor
\(1/(2i)\). Thus one gauge representative has norm at most
\(2e^{6\rho}\), with at most seven sites in its support.
Each complete \(12\times12\) unitary spinor-color matrix has scalar
entry sum at most 144. The canonical two-form with its factor \(1/2\)
therefore has norm at most 288 at retained radius two. A derivative
representative costs at most \(288e^{3\rho/2}\), on at most three sites.
These are conservative bounds for all entries, not selected contractions.

Let \(V_{\rm local}\) mean the actual sum of all sixty-eight extracted
representatives, with the coefficients fixed above. Equations (8), (10)
and (13) give

\[
 \boxed{\displaystyle
 \|V_{\rm local}\|_{b/2,2,\rho/2,\rho_l}
 \le\left[
    865e^{b/2}
    +\frac{17280}{b}e^{3b/2+3\rho/2}
    +\frac{14}{3b^2\rho^2}e^{7b/2+6\rho}
         \right]\epsilon .}                              \tag{14}
\]

The factor 865 is the vacuum cost one plus \(288\cdot3=864\).
For a derivative there are at most three possible translated anchors
whose three-site support contains a fixed site, giving
\(3\cdot288\cdot20=17280\). For a curvature pair there are at most
seven possible anchors; \(7\cdot2/3=14/3\). These bounds are uniform
in the total volume. Repeated sites on a finite periodic quotient only
decrease the counts.

## 6. Exact remainder, all degrees, all marks, all sectors

Define the remainder by the exact subtraction

\[
                V=V_{\rm local}+(V-V_{\rm local}).          \tag{15}
\]

The parentheses retain their literal full function, not a truncated
series. The complete joint norm obeys

\[
 \boxed{\displaystyle
 \|V-V_{\rm local}\|_{b/2,2,\rho/2,\rho_l}
 \le\left[
 1+865e^{b/2}
 +\frac{17280}{b}e^{3b/2+3\rho/2}
 +\frac{14}{3b^2\rho^2}e^{7b/2+6\rho}
         \right]\epsilon .}                              \tag{16}
\]

The subtraction introduces only on-site, three-site, and seven-site
terms. The original activity retains its original support. It is
unnecessary to declare the entire filling surface of a long loop as
one new support. The exact remainder includes every source-marked term,
all local contacts, and every original higher fermion term. At retained
radius \(0<h_\chi\le2\), its full source-free degrees at least four
still obey the sharper unchanged bound

\[
 \|\text{source-free retained degrees at least four}\|
                  \le(h_\chi/2)^4\epsilon,                \tag{17}
\]

because (15) changes only source-free degrees zero and two. Every marked
coefficient, including mixed odd retained degrees, is also unchanged.
Formula (1) gives its complete coefficient bound with its original
source radii. There is no dependence on the maximum Grassmann degree.

If the shortest coarse period is \(L\), a support containing a
noncontractible cycle has at least \(L\) sites. Its entire contribution
therefore has the explicit remainder bound

\[
 \|\text{all winding activities}\|_{b/2,2,\rho,\rho_l}
                           \le e^{-bL/2}\epsilon.           \tag{18}
\]

The activities themselves remain exactly present at every finite volume.
Arbitrary coarse holonomies and every physical topological sector are
still arguments of the original coefficients. No inference of a
global topological coefficient from only an integrated flat two-point
kernel is used.

## 7. Physical normalization and the precise strength of this result

At current spacing \(a\), the dimensionless retained Majorana variable
is \(a^{3/2}\) times the physical field. The local coefficients in this
scheme therefore have the following physical factors:

| Coefficient | Factor converting the dimensionless local coefficient |
|---|---:|
| Vacuum density | \(a^{-4}\) |
| Each Majorana mass tensor | \(a^{-1}\) |
| Each first-derivative tensor | \(1\) |
| Each curvature-quadratic tensor | \(1\) |

They are actual finite-step extracted coefficients, not tuned physical
couplings. Equation (16) is a bounded exact remainder, with explicit
radius losses. It does not assert that this larger norm is a contracting
next-step input. Proving the required repeated rescaling and critical
trajectory is a later obligation. No divergent scalar factor is divided
out, and the physical retained-Majorana integration is unchanged.

## 8. Application boundary for the current repository

The proof above establishes the missing **operator-extraction mechanism**
for a complete covariant background-supported input (1). It improves the
previous partial argument by fixing the gauge twenty-one-tensor extraction,
its trace normalization, the actual finite lattice representatives, all
three radius/support losses, and the exact complete remainder.

The input packet's compact theorem, by itself, controls activities only
at a fixed real coarse background. Its moving center and whitening
matrix can depend on distant links. Neither its uniform numerical bound
nor its local coarse Taylor responses prove (1). This note does not
silently make that identification.

To obtain a new C13 completion, a separately reviewed actual construction
must provide (1), including every external scalar/reference factor, on
the declared physical family. A narrower coupled curvature/coupling
domain must be stated explicitly and compared with the frozen acceptance;
it cannot be called the old C11 rectangle. Until that application is
proved, this is a conditional theorem and C13 remains partial.

The accompanying exact finite certificate checks the curvature
normalization and every gauge tensor coefficient of a nonplanar loop.
The single-plaquette check gives coefficient \(1/4\) multiplying
\(\operatorname{tr}(F_{01}F_{01})\) in \(1-\operatorname{tr}U_{01}/2\);
the physical Wilson factor \(4/g^2\) therefore gives exactly \(1/g^2\).
It does not establish the missing analytic locality premise or award
milestone points.
