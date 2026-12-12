# B08.5: the adjoint-overlap local soft-mass insertion and its exact blocked image

Issue #305, route `adjoint_overlap`, milestone B08.5.
Human operator: Li Botao (李博滔).
Author: ChatGPT GPT-6 Astra Pro.
Input main: `4c5eca75db969d1e115854f00fcf1255184fb0fc`.
Date: 5 December 2026 (Asia/Shanghai).

## Scope and conclusion

This note identifies the local microscopic insertion conjugate to the original
overlap soft-mass parameter, derives its exact image under the existing
physical Gaussian blocking kernel, and gives the complete gauge-integrated
source-polynomial derivative. It does not change the donor normalization,
the Majorana field, the positive Berezin exponent, the physical Ward
prescription, or the source family.

The insertion is not the bare onsite bilinear. In the donor half-normalized
overlap convention it is the bilinear with kernel C(1-D):

\[
\frac12\lambda^T C(1-D)\lambda
=\sum_x\frac12\sum_y
 \lambda_x^T[C(1-D)]_{xy}\lambda_y .
\tag{1}
\]

The sum over y is essential. D is exponentially local, not ultralocal.
Equation (1) is the exact derivative of the microscopic exponent. The
blocked derivative contains both the fine Pfaffian derivative and the
coarse Schur-kernel derivative. After the gauge integral, the full
source-polynomial derivative retains every induced even-fermion degree.

The result closes the finite-regulator insertion identity and derives its exact one-step blocked image.
It does **not** close B08.5: uniform locality of the actual changing-resolution
blocked inverse, nonvanishing of the coarse density body where a logarithmic
effective action is used, all-degree connected source bounds, and uniform
transversality of the physical Ward mass coordinate on the interacting
critical trajectory remain open.

## 1. Fixed conventions and the microscopic insertion

Use exactly the definitions in measure_and_chiral.md:

\[
D_m=m+(1-m)D,\qquad
D=\frac{1+\mathrm{chir}\,\mathrm{polarity}(H)}2,
\qquad
(CD_m)^T=-CD_m,
\]

and the positive exponent

\[
\exp\left(\frac12\lambda^TCD_m\lambda\right).
\]

No Dirac field, second Majorana field, determinant root, or projected field
is introduced. The Euclidean action is minus the displayed exponent.

Differentiating the operator gives

\[
\partial_mD_m=1-D.
\]

Therefore

\[
\partial_m\left(\frac12\lambda^TCD_m\lambda\right)
=\frac12\lambda^TC(1-D)\lambda.
\tag{2}
\]

This fixes both the sign in the positive exponent and the Majorana factor
one half. The corresponding derivative of the Euclidean action has the
opposite sign.

For a site x, the summand in (1) is a gauge-covariant local density: under
a gauge transformation the two endpoint gluinos and the two endpoints of
the kernel C(1-D) transform in the adjoint representation, and their
color contraction is invariant. It is exponentially local because the
complete donor overlap D is exponentially local on the support of the
original gauge weight. More precisely, marked_locality.md gives a
range-(1+2k) truncation D^[k] and

\[
\|D-D^{[k]}\|\le512(1023/1024)^k.
\tag{3}
\]

Since C is onsite and has norm one, the same tail controls the non-onsite
part of C(1-D). Thus (1) is the local soft-mass insertion in the original
overlap normalization; it is not the onsite expression
\(\frac12\lambda^TC\lambda\).

For every finite ordered observable O, the positive-exponent differentiation
identity in ward_mass_response.md becomes

\[
\partial_m J_m(O)
=J_m\left(\partial_mO+
 \frac12 O\,\lambda^TC(1-D)\lambda\right),
\tag{4}
\]

and hence

\[
\begin{aligned}
\partial_m\langle O\rangle_m
={}&\langle\partial_mO\rangle_m\\
&+\frac12\left[
 \langle O\,\lambda^TC(1-D)\lambda\rangle_m
 -\langle O\rangle_m
  \langle\lambda^TC(1-D)\lambda\rangle_m
 \right].
\end{aligned}
\tag{5}
\]

The ordered source convention and all coincident Berezin contacts are
unchanged. Equation (5) is not permission to discard the explicit
mass-derivative of a current, source row, Ward defect, or reference factor.

## 2. Exact blocked insertion for the actual physical kernel

Use the physical Q and chi of uv20_exact_blocking.md. The normalized
kernel is

\[
K(\chi,\lambda;U)=3^{-6V_c}
\exp\left[
 \frac32\left(\chi-\frac{Q\lambda}{\sqrt3}\right)^T
 C\left(\chi-\frac{Q\lambda}{\sqrt3}\right)
\right].
\tag{6}
\]

Its normalization, \(QQ^\dagger=1\), and \(QC^{-1}Q^T=C^{-1}\)
are those already proved in uv20_exact_blocking.md. Expanding its exponent
gives, term by term,

\[
\begin{aligned}
&\frac32\left(\chi-\frac{Q\lambda}{\sqrt3}\right)^T
 C\left(\chi-\frac{Q\lambda}{\sqrt3}\right)\\
&\qquad=\frac32\chi^TC\chi
 -\sqrt3\,\chi^TCQ\lambda
 +\frac12\lambda^TQ^TCQ\lambda.
\end{aligned}
\tag{7}
\]

Thus the fine quadratic operator in the fiber integral is

\[
CL_m,\qquad L_m=D_m+Q^\dagger Q.
\tag{8}
\]

For invertible L_m put \(G_m=L_m^{-1}\) and

\[
D'_m=1-QG_mQ^\dagger,\qquad C'=3C.
\tag{9}
\]

Completing the finite Grassmann square gives the exact fixed-U density

\[
\rho_c^U(\chi;m)
=3^{-6V_c}\operatorname{Pf}(CL_m)
 \exp\left(\frac12\chi^TC'D'_m\chi\right).
\tag{10}
\]

This is the Schur form of the actual physical kernel (6): its factor 3
is fixed by the original Gaussian kernel and is not a new normalization.
The scalar factor \(3^{-6V_c}\) is the normalization of that same kernel
and must remain in the unnormalized density. It is independent of m,
so it does not add a term to the logarithmic mass derivative below.

There is an exact normalization check at m=1 for the complete original
block, at every admitted gauge field. Here \(D_1=1\),
\((1+Q^\dagger Q)^{-1}=1-Q^\dagger Q/2\), and
\(D'_1=1/2\), using \(QQ^\dagger=1\). Charge compatibility and the
positive-mass orientation give

\[
\operatorname{Pf}\!\left(C(1+Q^\dagger Q)\right)=2^{6V_c},
\qquad
\int d\chi\,\rho_c^U(\chi;1)
=3^{-6V_c}2^{6V_c}(3/2)^{6V_c}=1.
\tag{10a}
\]

The last value is the original fine \(\operatorname{Pf}(C)=1\).
Omitting the scalar in (10) would instead give \(3^{6V_c}\).

The inverse derivative is

\[
\begin{aligned}
\partial_mL_m&=1-D,\\
\partial_mG_m&=-G_m(1-D)G_m.
\end{aligned}
\tag{11}
\]

Consequently,

\[
\begin{aligned}
\partial_mD'_m
&=-Q(\partial_mG_m)Q^\dagger\\
&=QG_m(1-D)G_mQ^\dagger.
\end{aligned}
\tag{12}
\]

For invertible L_m, the Pfaffian derivative is

\[
\begin{aligned}
\partial_m\operatorname{Pf}(CL_m)
&=\frac12\operatorname{Pf}(CL_m)
 \operatorname{Tr}\left[(CL_m)^{-1}C(1-D)\right]\\
&=\frac12\operatorname{Pf}(CL_m)
 \operatorname{Tr}[G_m(1-D)].
\end{aligned}
\tag{13}
\]

Combining (10), (12), and (13) gives the exact fixed-U blocked insertion:

\[
\begin{aligned}
\partial_m\rho_c^U(\chi;m)
={}&\rho_c^U(\chi;m)\Bigg\{
 \frac12\operatorname{Tr}[G_m(1-D)]\\
&\qquad+\frac12\chi^TC'
 QG_m(1-D)G_mQ^\dagger\chi
 \Bigg\}.
\end{aligned}
\tag{14}
\]

Both terms are mandatory.

- The trace term is the derivative of the fine Pfaffian. Dropping it changes
  the vacuum normalization and every normalized source coefficient.
- The quadratic term is the derivative of the retained Schur operator.
  It is the blocked image of the original bilinear, not a new independently
  normalized mass term.

### Singular L_0 and physical zero modes

Equation (14) is first derived for m>0 (or whenever L_m is invertible).
If L_0 is singular, do not define the massless insertion by dividing by
the massless Pfaffian or by substituting a nonexistent inverse G_0.
Instead differentiate the undivided polynomial in (10) at m>0 and take
m down to zero only after multiplication by the Pfaffian.

This order is essential. On N_0=ker D intersect ker Q, L_m has eigenvalue
m, so the trace in (14) can contain a term proportional to 1/m. The
Pfaffian in front carries the corresponding zero-mode power. Their product
has a finite polynomial limit, including the source-saturated coefficients.
The same procedure retains all physical zero modes in the original
Berezin integral. No vacuum-null field or saturated source sector is
discarded.

## 3. Gauge integration and all induced source degrees

Keep the original positive gauge factor and integrate the full fixed-U
polynomial:

\[
\rho_c(\chi;m)=
\int dU\,\prod_pW_\beta(U_p)\,\rho_c^U(\chi;m).
\tag{15}
\]

Equation (15), and especially its undivided derivative, is defined without
dividing by any fixed-U Pfaffian. It is an exact finite Grassmann polynomial
in the complete retained field. Integrating over chi with the normalized
kernel recovers the original partition function.

For every original ordered observable O, including its original source tags,
use the full source density of uv20_exact_blocking.md before integrating:

\[
\begin{aligned}
\rho_c[O](\chi;m)
&=\int dU\,\prod_pW_\beta(U_p)\int d\lambda\,
 K(\chi,\lambda;U)e^{\lambda^TCD_m\lambda/2}O,\\
\partial_m\rho_c[O](\chi;m)
&=\int dU\,\prod_pW_\beta(U_p)\int d\lambda\,
 K(\chi,\lambda;U)e^{\lambda^TCD_m\lambda/2}
 \left(\partial_mO+\frac12O\lambda^TC(1-D)\lambda\right),\\
\int d\chi\,\rho_c[O](\chi;m)&=J_m(O),\\
\int d\chi\,\partial_m\rho_c[O](\chi;m)
&=J_m\left(\partial_mO+\frac12O\lambda^TC(1-D)\lambda\right).
\end{aligned}
\tag{15a}
\]

These identities hold coefficientwise in every original tag, including odd
words and zero-mode saturation. At fixed coarse gauge links the same formulas
use the actual Haar fiber of uv20_exact_blocking.md in place of the full dU
integral; integration of the retained coarse links then gives (15a).
Every source is inserted before the fine integration. The source-free density
(15) alone is not used to reconstruct arbitrary fine source coefficients.

The scalar body of rho_c at chi=0 is the separate gauge integral of
\(3^{-6V_c}\operatorname{Pf}(CL_0)\); at fixed coarse links it is the
corresponding Haar fiber integral. It is **not** the original partition
function. A logarithmic coarse effective action is defined only when this
scalar body is nonzero. A uniform lower bound for that body is not proved here.

Whenever this scalar body is nonzero, rho_c is invertible in the finite
Grassmann algebra, and the complete effective insertion in the
positive-density convention is

\[
\left.\partial_m\log\rho_c(\chi;m)\right|_{m=0}
=
\left.
\frac{\partial_m\rho_c(\chi;m)}{\rho_c(\chi;m)}
\right|_{m=0}.
\tag{16}
\]

At singular fixed-U configurations, the numerator in (16) means the
integral of the undivided polynomial derivative described after (14);
it is not a pointwise logarithmic derivative of a vanishing Pfaffian.

Equation (16), when defined, is a finite Grassmann polynomial with all
even source degrees. At fixed U, (14) has only a scalar and a quadratic
term. The gauge integral is a sum of such Gaussian polynomials, and the
logarithm of that sum contains connected products of arbitrarily many
bilinears. These are the induced four-gluino, six-gluino, and higher
insertions required by B08.5.

A two-pair algebra check makes the first induced term explicit. Put
x=chi_1 chi_2 and y=chi_3 chi_4, so x^2=y^2=0. If two gauge sectors
contribute

\[
\rho^U_1=p_1(1+u_1x+v_1y+u_1v_1xy),\qquad
\rho^U_2=p_2(1+u_2x+v_2y+u_2v_2xy),
\]

then their sum has the form

\[
\rho_c=Z(1+Ax+By+Cxy),
\]

and direct Grassmann multiplication gives

\[
\log\rho_c=\log Z+Ax+By+(C-AB)xy.
\tag{17}
\]

The coefficient C-AB is the connected covariance of the two quadratic
coefficients under the Pfaffian-weighted gauge average. It is not zero
in general. An exact rational two-sector check in
check_b085_local_mass_insertion.py gives 108/28561 for one explicit
algebraic choice. This finite algebra example illustrates the mechanism;
it is not an estimate for the actual SU(2) gauge law. The all-degree
identity is the undivided derivative of (15), not the two-pair example.

## 4. Original physical mass and its conversion factor

The physical prescription is not the bare parameter m. The already
declared Ward mass is

\[
\mathfrak m=\frac{P}{\delta},\qquad
a=\frac{\ell}{N},\qquad
m_{\rm phys}=\frac{\mathfrak m}{a}
             =\frac{N\mathfrak m}{\ell}.
\tag{18}
\]

The zero-soft-mass condition is the original one:
\(N\mathfrak m_N\longrightarrow0\) at fixed physical side \(\ell\).
No new mass normalization is introduced.

On a regular differentiable family, at fixed physical output coupling
\(\beta_0\), ward_mass_response.md gives

\[
\left.\partial_m\mathfrak m\right|_{\beta_0}
=\partial_m\mathfrak m
-\frac{\partial_m\beta_0}{\partial_\beta\beta_0}
 \partial_\beta\mathfrak m,
\tag{19}
\]

where

\[
\partial_m\mathfrak m
=\frac{\delta\,\partial_mP-P\,\partial_m\delta}{\delta^2},
\qquad
P=s_2\tau_1-s_1\tau_2,\qquad
\delta=c_1\tau_2-c_2\tau_1.
\tag{20}
\]

At m=0, P=0 and therefore
\(\partial_m\mathfrak m=(\partial_mP)/\delta\), provided
\(\delta\ne0\).

If the map from the bare parameter m to the declared Ward mass is
transverse, the derivative with respect to the physical mass is

\[
\left.\partial_{m_{\rm phys}}\right|_{\beta_0}
=
\frac{a}{\left.\partial_m\mathfrak m\right|_{\beta_0}}
\left.\partial_m\right|_{\beta_0}.
\tag{21}
\]

Thus the integrated physical insertion is a times the original
dimensionless mass insertion divided by the Ward-mass response. In local
density form, the corresponding conversion before further RG
renormalization is a^{-3} divided by the same response. This follows from

\[
\frac{a}{\left.\partial_m\mathfrak m\right|_{\beta_0}}
 \sum_x f_x
=
\sum_x a^4
 \frac{a^{-3}}{\left.\partial_m\mathfrak m\right|_{\beta_0}}f_x.
\tag{22}
\]

If \(\beta_0\) changes along the bare-mass variation, (19) also requires
the original gauge-action insertion
\(\frac12\sum_p\operatorname{Tr}U_p\) with its coefficient
\(-(\partial_m\beta_0)/(\partial_\beta\beta_0)\). It must not be silently
dropped. The explicit variations of current rows, Ward defects, reference
factors, and their coincident contacts remain those in
ward_mass_response.md.

Equations (18)–(22) identify the exact normalization needed to compare the
blocked local insertion with the declared physical zero-soft-mass
condition. They do not by themselves prove a uniform nonzero lower bound
for \(\left.\partial_m\mathfrak m\right|_{\beta_0}\) along the interacting
critical trajectory.

The original Ward calculation also gives the exact defect decomposition

\[
\mathfrak m
=2m+\frac{b_1\tau_2-b_2\tau_1}{\delta},
\tag{23}
\]

where b_i is the original reading of B-2m chi with the same probe, and
the factor 2 is fixed by the half-normalized overlap. Since the exact
massless Ward numerator vanishes, \(b_1\tau_2-b_2\tau_1=0\) at m=0.
Differentiating (23) therefore gives

\[
\left.\partial_m\mathfrak m\right|_{m=0}
=
2+
\left.
\frac{
 \tau_2\partial_m b_1+b_1\partial_m\tau_2
-\tau_1\partial_m b_2-b_2\partial_m\tau_1
}{\delta}
\right|_{m=0}.
\tag{24}
\]

Every derivative of b_i in (24) is itself an insertion formula, not a
bare derivative of a current coefficient. In the notation of
ward_mass_response.md, for the complete ordered probe O_i,

\[
\partial_m b_i
=
\langle\partial_m O_i+O_i L\rangle
-\langle O_i\rangle\langle L\rangle,
\qquad
L=\frac12\lambda^TC(1-D)\lambda
\tag{25}
\]

at fixed beta, with \(O_i\) including the full product of the current
probe and \(B-2m\chi\). Thus \(\partial_mO_i\) contains the explicit
\(\partial_mB-2\chi\), all row variations, and all coincident contacts.
Along fixed \(\beta_0\), add the original gauge-action insertion with
coefficient \(-(\partial_m\beta_0)/(\partial_\beta\beta_0)\).
The local formula for \(\partial_mB\) is the full expression (17) of
ward_mass_response.md, including its cubic overlap-link derivative and
collar-force term.

Equations (24)–(25) give the finite-regulator Ward calibration of the
microscopic insertion. The factor multiplying the physical insertion is
therefore the actual response of the complete two-spin Ward fit, not an
assumed wavefunction factor. The remaining problem is to prove a
trajectory-uniform lower bound for this response and to show that the
same normalized insertion belongs to the complete local RG output.

## 5. Microscopic axial selection and its blocked limitation

The exact fine source law is proved in onsite_axial_sources.md. For the
contact-subtracted source polynomial, the finite Berezin change of variables
gives

\[
e^{-\frac12(R^T\eta)^TC^{-1}(R^T\eta)}
 Z_0(R^T\eta;U)
=e^{i\alpha\nu(U)}
 e^{-\frac12\eta^TC^{-1}\eta}Z_0(\eta;U),
\qquad R=e^{i\alpha\,\mathrm{chir}}.
\tag{26}
\]

A coefficient with k_+ positive- and k_- negative-chirality source
coordinates vanishes unless k_+-k_-=\nu(U). On the untwisted admitted
support A09 gives \(\nu(U)\in4\mathbb Z\), subject to the external
hypotheses stated in nonabelian_center_index.md. This is an exact
microscopic selection rule, including sectors with zero vacuum
coefficient. The contact multiplier is even and does not change the
half-turn source parity.

Do not silently promote (26) to a site-diagonal order-four symmetry of
the blocked density. Section 4 of uv20_exact_blocking.md transports the
complete axial Ward identity, its determinant Jacobian, and every
source contact through the physical kernel. It explicitly does not infer
a local coarse order-four symmetry. The separate PR #334 file
blocked_mass_law_and_index.md proposes such a one-step all-degree
selection rule and the quadratic identity massTest(m)=m checkZ(m), but
that supplier is still awaiting independent non-Claude review and is
not used as an accepted premise here.

Thus the microscopic insertion (2) and the blocked derivative (14) are
identified without claiming an unreviewed coarse \(\mathbb Z_4\) law.
Proving the corresponding no-additive-term statement for the complete
renormalized coarse output remains part of the B08.5 scope.

## 6. What is proved, conditional, and still open

### Proved at finite regulator

1. The microscopic insertion is exactly the local overlap bilinear
   (1), with the original Majorana factor and positive-exponent sign.
2. The complete fixed-U blocked derivative is (14), for the actual
   physical Gaussian kernel with s=1 and C'=3C.
3. The undivided derivative extends through singular L_0 after
   multiplication by the Pfaffian; zero-mode saturation is retained.
4. Gauge integration gives the exact all-degree source-polynomial
   derivative (15), including induced higher-fermion terms.
5. The physical conversion is fixed by the existing Ward quotient and
   \(m_{\rm phys}=\mathfrak m/a\), not by a free-pole mass.

### Conditional locality statement

If the actual physical blocking family has a volume- and scale-uniform
accretivity bound for L_m, together with the stated locality bounds for
Q and D, then the resolvent G_m is exponentially local by the
Combes–Thomas argument. Equation (12) is then an exponentially local
coarse mass kernel. To make the logarithmic effective insertion (16) a
local renormalized output, one also needs a nonzero scalar body and
uniform spatial summability of the connected gauge cumulants of all
source degrees.

### Remaining B08.5 obligations

1. **Actual trajectory/domain membership.** The current fine_block_gap.md
   supplier proves the free bound \(4/19\) and a very small-field
   perturbative bound, but its stated thresholds are far below the
   required per-step admission scale. Its large-field block and
   repeated-history closure are explicitly open. It does not yet prove
   that the actual critical trajectory stays in the domain where the
   physical G_m and complete source family are uniformly local.
2. **Uniform all-degree locality.** The full gauge-integrated density
   derivative (15) contains connected coefficients at every even degree.
   A finite-volume identity does not give the required uniform spatial
   summability or physical-scale bounds for these coefficients. The merged
   PRs #335 and #336 improve the pressure control: the vacuum and detected
   four-row anomalous source have log ratios bounded by C V beta^(-1/40)
   on the stated running family. This fixes the bulk pressure but still
   allows subextensive growth of the source/vacuum ratio; it is not the
   cutoff-uniform terminal normalization or local-insertion bound required
   here. The exact criterion in running_two_source_ratio.md remains open.
3. **Physical transversality and normalization.** The Ward quotient fixes
   the conversion factor in (21), but a uniform nonzero response
   \(\left.\partial_m\mathfrak m\right|_{\beta_0}\) on the same
   interacting trajectory has not been established here.
4. **Coarse density body.** The scalar body of the coarse density is the
   normalized fiber integral of \(3^{-6V_c}\operatorname{Pf}(CL_0)\),
   not the original partition function.
   A uniform nonzero lower bound for this body is required wherever the
   logarithmic effective action is used. The #335/#336 pressure results
   concern the original vacuum and the specified terminal source; they do
   not establish this coarse-body bound for every changing-resolution step.

Accordingly this note identifies the correct local insertion and proves
its exact finite blocked image. It does not claim B08.5 complete and
does not change the score.

## Inputs and validation

- measure_and_chiral.md: literal overlap mass deformation, C, positive
  Majorana exponent, and complete massless normalization.
- marked_locality.md: full overlap locality and fixed-order marked tails.
- ward_mass_response.md: original physical Ward quotient, physical spacing,
  complete finite source derivatives and contacts.
- uv20_exact_blocking.md: exact physical Gaussian block and full source
  polynomial.
- onsite_axial_sources.md and nonabelian_center_index.md: complete axial
  source transformation and A09 index input.
- PR #334 branch work/305-claude-b02-buffered: proposed fine-block gap
  supplier; not used as an accepted score input.

The exact rational replay is check_b085_local_mass_insertion.py.
Run with:

    python3 -I -B n1/research/overlap_adjoint_20261205/check_b085_local_mass_insertion.py

This replay checks exact two-pair Schur/Pfaffian identities, the normalized
plus-Gaussian kernel by direct exterior multiplication, the full m=1
normalization (10a), and a small Grassmann polynomial example. It does not prove the analytic locality,
transversality, coarse-body lower bound, or trajectory statements above.

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro.
No external human refereeing, Lean elaboration, or formal verification
is claimed.
