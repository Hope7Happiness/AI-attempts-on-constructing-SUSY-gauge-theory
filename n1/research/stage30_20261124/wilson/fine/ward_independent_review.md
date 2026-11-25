# Independent scope review: Wilson E01, E02, E04 and E06

**24 November 2026.** Reviewed the general calculations in
[`thermal_channels.md`](../ward/thermal_channels.md),
[`current_and_ward.md`](../ward/current_and_ward.md), and
[`source_link_derivative.md`](../ward/source_link_derivative.md)
against the unchanged milestone acceptance statements. This is
a review separate from the packet author. It assigns no ledger
credit directly.

**Conclusion:** the four packets support E01, E02, E04 and E06
on their stated Wilson–Majorana domain. These are exact finite
regulator statements and a complete local mixing classification.
They do not prove conservation of the bare current, removal of
its defect, interacting critical-mass tuning, a continuum current,
or a supersymmetry charge algebra.

## 1. E01: the actual thermal group and every local channel

The antiperiodic temporal spin structure distinguishes time from
the three periodic spatial directions. The relevant signed
coordinate group has \(3!2^3\cdot2=96\) elements. Full
time-space permutation symmetry cannot be imposed on this finite
thermal model. The four-component spin lifts of single-axis
reflections preserve the charge form and have determinant one;
their central signs cancel in the intertwining equations.

I independently enumerated all 96 coordinate matrices in exact
arithmetic. The stated Clifford and two-form characters give
multiplicities two for curvature times gluino and six for each
position of one derivative. I also checked each of the four
reflection lifts against all four spin matrices and the complete
charge form. The two dimension-\(7/2\) terms and twelve
dimension-\(9/2\) derivative terms consequently have the required
counts. The displayed tests distinguishing electric, magnetic,
temporal and spatial indices establish independence; the character
calculation establishes completeness.

The cubic color tensor is alternating, so its three spinor slots
are symmetric after the full Grassmann exchange. Independently
forming all 80 output/unordered-input entries of the four proposed
cubic tensors gives rank one and the exact ratios

\[
(O_T,O_S,O_E,O_B)=O_T(1,-1,1,-1),\qquad O_T\ne0.
\]

Thus the full Lorentz vector sum vanishes, while one cubic channel
allowed by the thermal group remains. Dropping it by using the
full Lorentz sum would miss a channel of the actual model.

I checked the Bianchi signs \(A4-A5=0\) and \(A6=0\), and
the complete Clifford contractions

\[
\begin{aligned}
\sum_i\gamma^{0i}\operatorname{tr}
 (F_{0i}\not\nabla\lambda)&=-B1-B2-B5,\\
\sum_{i<j}\gamma^{ij}\operatorname{tr}
 (F_{ij}\not\nabla\lambda)&=B4-B3+B6.
\end{aligned}
\]

These are the full electric and magnetic sums in equation (10)
of the channel note. The gauge variation
of the stated canonical action gives its equation (12), including
the minus sign. With \(\operatorname{tr}(T_aT_b)=-\delta_{ab}/2\)
the resulting contractions are \(A2=g^2O_T/4\) and
\(A1+A3=-g^2O_T/4\).

An independent exact rank calculation of all six divergence,
two Bianchi, two gluino-equation and two displayed gauge-equation
rows gives rank eleven in the thirteen-dimensional derivative
plus cubic space. Appending the two proposed representatives
\(A3,O_T\) gives rank thirteen. One gauge equation was already
dependent, as the note states. The quotient is explicitly a
continuum local-jet bookkeeping device; no finite clover Bianchi
identity or exact finite difference product rule is assumed.
The two mass descendants remain at nonzero mass. Neither residual
class has been mislabeled a proved nonzero anomaly.

## 2. E02: actual current, force and source contacts

The current uses all four clover loops, all spinor outputs, and
the physical dimensionless Wilson field. Applying the exact
central-difference product identity gives the stated product
defect. The Clifford product yields the full Bianchi defect and
the vector term

\[
-\gamma^\nu(\nabla_\mu^cF_{\mu\nu})^a\lambda^a.
\]

Adding and subtracting the endpoint-averaged derivative of the
actual Wilson action therefore gives force coefficient minus
one in the complete color normalization, or plus two in the
color-trace normalization. This coefficient is a finite
polynomial identity on every compact gauge field, not a
smooth-background inference. The Wilson term, bare mass, product
defect, Bianchi defect and curvature-force difference remain.

The Berezin equation of motion supplies the displayed coincident
source contact with covariance convention \(C^{-1}\). For an
ordered source word its left derivative has the required alternating
signs. Separating the gluino supports removes that particular
contact, and does not remove the dynamical defect.

The finite polynomial minors and compact gauge domain justify
the fixed-cutoff mass limit. The positive integrated thermal
normalization is supplied by the same transfer theory reviewed
in the axial/mass packet. Neither physical inverse nor a
pointwise physical Pfaffian sign is used.

The final text correctly distinguishes generic skew-matrix
saturation from the sharper bare-zero Wilson kernel. At exactly
zero bare mass,

\[
\operatorname{Re}D_W
=\tfrac12\sum_\mu(T_\mu-1)^\dagger(T_\mu-1)
\]

forces every kernel section to be parallel in all directions.
The complete four-spinor factor remains, so nonzero kernel
dimensions are multiples of four and a two-source coefficient
vanishes there. At corank four, the one-dimensional real parallel
color space also obeys \(v^T\operatorname{ad}(T_a)v=0\),
which makes the actual first-link derivative of that coefficient
zero at bare mass zero. Higher coranks cannot be saturated by
four positions. The generic algebraic counterexample in E04 is
not claimed to be such a physical bare-zero configuration.
No native topological selection rule is imposed on rough Wilson
links; every gauge and kernel stratum is retained.

## 3. E04: all differentiated source terms

The oriented scalar \(3^{-6V_c}\operatorname{Pf}(CL)/
\operatorname{Pf}C\), the two-source contraction and both mean
rows agree with the complete \(3C\) fine-block identity. The
contraction enters an ordered physical two-field moment with a
plus sign. The opposite sign of its coefficient in an odd-source
generating exponential follows from moving the second odd source
past the first physical field; it is not a convention mismatch.

Differentiating the complete Berezin polynomial inserts
\(-\chi^T(XA)\chi/2\) before every original ordered row.
This gives exactly the zero-, two- and four-position minors in
equation (7). All derivatives of the two original tests, both
averages, the gapped inverse, and the lifted scalar factor occur.
Only the fine inverse is differentiated; neither physical matrix
is inverted. Repeated or inverse link occurrences in paths carry
their stated ordered insertion and sign.

The four-position algebraic example has
\(M_0=0\), \(M_2=-t\), and \(M_4=1\), confirming that a
universal polynomial differentiation rule cannot discard the
four-position term just because its two-position value is zero.
The bare-zero Wilson qualification from the preceding section
is essential and is now explicit.

I also checked the added example in the actual positive-mass
Wilson family, equations (8a)--(8d). At identity links and
\(0<m\le1/2592\), the two fixed rows
\(u^TA_0,v^TA_0\) in distinct colors give coefficient zero.
Differentiating the actual single spatial link gives
\[
XP_2(1)=\mathcal W_0\,u^T(XA)v
=\frac{i}{2}\mathcal W_0\ne0.
\]
The pinned spin basis gives \([C(1-\gamma_1)/2]_{11}=i/2\),
and the color entry of \(\operatorname{ad}T_3\) is minus one;
the forward Wilson minus sign supplies the displayed product.
The full thermal momentum product for \(\mathcal W_0\) has
power three, because each complete four-spinor determinant has
power two, there are three adjoint colors, and the Majorana
Pfaffian is its positive square root at this base point.
No lattice variable is omitted. The rows are external covariant
tensor probes, and the example does not assert a nonzero
gauge-averaged colored expectation. It directly supplies a
vanishing source coefficient with nonzero original-link response
inside the declared model, without contradicting the separate
bare-zero kernel statement.

The group domain is the full product of compact groups. Its
actual collar equals one, and the smooth complete fine lift stays
invertible there. Haar integration therefore gives the stated
identity without a boundary term. The full source polynomial
extends the same calculation to every finite source degree.

## 4. E06: complete odd variation and the finite Ward functional

The proposed variation uses all four commuting spinor-parameter
components and an independent odd infinitesimal parameter. The
parameter is antiperiodic in time, so its product with the gluino
is periodic in the link variation, and its curvature-dependent
gluino shift has the correct spin boundary condition. It is an
actual change of the finite field space. A globally constant
nonzero thermal spinor parameter is not silently substituted.

The fermionic measure divergence vanishes because the gluino
shift is gluino-independent. The link contribution vanishes by

\[
\sum_aX_{e,a}v_e^a=0,
\qquad
\sum_a\operatorname{ad}(T_a)_{ab}=0.
\]

The graded variation of the quadratic action is

\[
Q\bigl(\lambda^TCD_W\lambda/2\bigr)
=(Q\lambda)^TCD_W\lambda
 -\lambda^TC(QD_W)\lambda/2.
\]

Moving the odd link tangent to the left of the first gluino
changes the sign of the second term. This verifies the cubic
term with coefficient \(+g/4\), including both endpoint forces.
The spin-charge identity gives the sign of the linear curvature
term. Hence the stated single defect contains the full point-split
cubic insertion as well as the mass, Wilson and geometric terms.
A coincident continuum Fierz identity has not been used to erase
that point-split insertion.

Finally, integration of \(Q(e^{-S}O)\) gives
\(\langle QO\rangle=\langle(QS)O\rangle\) with exactly that
order, for either insertion parity. Antiperiodic summation by
parts gives equation (21), including the thermal seam. Holding an
external odd source fixed gives \(Q(\eta F\lambda)=-\eta
Q(F\lambda)\), as stated. Gauge-dependent rows, curvatures and
averaging paths are differentiated, and the E04 polynomial rules
transport every contact through the exact block.

## 5. Verification and remaining gates

The packet's `wilson_ward_certificate.json` agrees with the
independent exact channel calculations above. It additionally
reports complete normalized \(3C\) source/minor derivative
checks and all sixteen ordered insertions of its finite odd-Ward
model. These are finite algebra checks; the scope accepted here
comes from the full identities and symmetry calculation.

The one-loop calculation is outside this review. No conclusion
about C09 is drawn from its certificate entries here. E07 still
requires physical source-weighted bounds or cancellations for
every term of the displayed defect. E03, E05, the renormalized
quantum Ward statements and all charge-algebra milestones remain
separate. No amount of exact finite-source bookkeeping supplies
those missing physical-limit estimates.
