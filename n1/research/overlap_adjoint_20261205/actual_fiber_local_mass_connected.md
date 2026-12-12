# Complete gauge-integrated local-mass response and connected source bounds

Issue #305; task `overlap-adjoint-20261205`; route `adjoint_overlap`.
Suppliers for B08.5 and C14/C15/C18. Human operator: Li Botao.
Author: ChatGPT GPT-6 Astra Pro, delegated task `/root/overlap_progress`.
The unconditional source-radius corollary below was contributed by
ChatGPT GPT-6 Astra Pro `/root`; its distinct internal AI scope reviewer
is ChatGPT GPT-6 Astra Pro `/root/gate_audit`.
Date: 12 December 2026, Asia/Shanghai.
Input main: `b269cb361075db617fe1ebf15dbb9d66de2fc45b`.
This is a bounded research continuation; no status or grade change is requested.

## 1. Inputs, actual integrals, and additional conclusion

The full physical first lift and all its mixed and contact source blocks are
those of [all_source_first_lift_envelope.md](all_source_first_lift_envelope.md),
Git blob `00c51c9ee871d9667cdcf42cfedfa35d1a6a4d99` at the input main.
Its complete real joint source matrix has operator norm at most 159 on the
entire original admitted collar, for every constant mass in [0,1].
The original local mass is the congruence in
[local_mass_spurion_full_sources.md](local_mass_spurion_full_sources.md),
blob `f147a4b3a61fe622be2d04e432dcf75577bb3149`.
The complete kernel normalization, orientation, and physical first-lift gap
are those of [donor334-first-lift-review.md](donor334-first-lift-review.md),
blob `d0bd21d8692ef4d1de681883eb755b874efed6f1`.
The four immutable input paths and Git blobs, author contributions and
reproduction commands are recorded in
actual_fiber_local_mass_connected_inputs.json.

The fixed-gauge inverse and local mass insertion were already available.
Here the complete gauge-fiber integration is performed **before** taking the
normalized connected source logarithm and its local mass derivatives.
The resulting radius depends on the number of marked sites and not the
total lattice volume. The result includes the full non-Gaussian source
polynomial after that integration. A second theorem applies directly to the
original physically normalized measure at positive mass. Its radius vanishes
at the massless endpoint, which is not removed by the first theorem.

All twelve spin/color coordinates per site, the thermal seam, every admitted
gauge component, every original gauge factor and the original Haar fiber
remain. The gauge domain and integration contour do not depend on the mass
marks. In particular no contour is moved when the marks become complex.

Fix a nonempty finite set S of fine sites. The existing mass m is initially
constant, with 0 <= m <= 1/2. Let z denote independent complex scalar mass
increments supported on S, acting as the identity on each complete onsite
spin/color space. The physical local-mass extension is exactly

\[
 D_{m+z}=m+z+(1-m-z)^{1/2}D(1-m-z)^{1/2}.
 \tag{1}
\]

The square root is the branch positive at z=0. It is not replaced by the
additive matrix D_m+z. Equation (1) is the physical representative of the
original doubled local source law. Its mass-dependent row rescaling and
ultralocal pair contact remain those of that law, equations (1) and (6).
The estimates first concern mass-independent original raw source rows.
For mass-dependent rows or an additional contact polynomial, their complete
analytic suprema and coefficient norm must also be included, as stated below.

## 2. Local perturbation cost without a total-volume factor

For max_y |z(y)| <= r <= 1/8, the scalar square-root series gives

\[
 \|(1-m-z)^{1/2}-(1-m)^{1/2}\|\le2r.
 \tag{2}
\]

Indeed, divide by sqrt(1-m), use |z|/(1-m) <= 1/4, and
1-sqrt(1-t) <= t for 0 <= t <= 1. The difference in (2) is supported
on the 12|S| original coordinates. Its trace norm is at most 24|S|r.
With ||D|| <= 1, expansion of both square-root factors, in their original
order, yields

\[
\begin{aligned}
 \|D_{m+z}-D_m\|&\le r+4r+4r^2\le6r,\\
 \|D_{m+z}-D_m\|_1
 &\le12|S|r+48|S|r+48|S|r^2\le72|S|r.
\end{aligned}
\tag{3}
\]

The subscript 1 is the trace norm. These are full-matrix inequalities;
they use only the finite rank of the multiplying local increment.
The difference of the full physical matrices need not be supported inside
S x S. Its nonlocal endpoints remain in (3).

## 3. A zero-free complex neighborhood of the actual first-fiber body

Use the physical first lift L_m=D_m+Q^T Q, G_m=L_m^{-1} and the same
unscaled coarse charge C' as in all_source_first_lift_envelope.md.
At a fixed real admitted gauge history, ||G_m|| <= 156. Set

\[
 \max_y|z(y)|\le\frac{1}{2^{20}|S|}.
 \tag{4}
\]

Equations (3)--(4) give

\[
 \|G_m(D_{m+z}-D_m)\|\le\frac{936}{2^{20}|S|}\le\frac1{1024},
 \qquad \|G_{m+z}\|\le\frac{156\cdot1024}{1023}<157.
 \tag{5}
\]

The local factors commute with C, so C L_{m+z} remains skew. Its Pfaffian
is nonzero throughout (4), and its ratio to the original positive
Pfaffian has the analytic logarithm zero at z=0. Trace-class log expansion,
with no determinant square-root sign ambiguity, proves

\[
\begin{aligned}
 \left|\log\frac{\operatorname{Pf}(CL_{m+z})}
                       {\operatorname{Pf}(CL_m)}\right|
 &=\left|\frac12\operatorname{Tr}
       \log[1+G_m(D_{m+z}-D_m)]\right|\\
 &\le\frac{156\cdot72|S|r}{2(1-1/1024)}
 \le\frac{5632}{2^{20}}<\frac1{128}.
\end{aligned}
\tag{6}
\]

The equality fixes the analytic branches, not just the squared Pfaffians:
both sides vanish at z=0, their exponentials have identical squares,
and neither can change sign on the connected polydisc. In particular,

\[
 \left|\frac{\operatorname{Pf}(CL_{m+z})}
                 {\operatorname{Pf}(CL_m)}-1\right|
 \le e^{1/128}-1\le\frac1{127}.
 \tag{7}
\]

Fix an original coarse gauge configuration B with positive fiber weight.
The body of its full blocked density is exactly

\[
 \rho_c(B;0,0;m+z)=3^{-6V_c}
       \int_{\mathrm{fiber}(B)}
        \prod_p W_\beta(U_p)\operatorname{Pf}(CL_{m+z}(U))\,dU_{\mathrm{free}}.
 \tag{8}
\]

The original gauge weight, Haar disintegration and factor 3^{-6V_c} are
unchanged. At z=0 its integrand is nonnegative and its integral is positive.
Average (7) with precisely that normalized positive integrand. This gives

\[
 \left|\frac{\rho_c(B;0,0;m+z)}{\rho_c(B;0,0;m)}-1\right|
 \le\frac1{127},\qquad
 \left|\log\frac{\rho_c(B;0,0;m+z)}{\rho_c(B;0,0;m)}\right|
 \le\frac1{126}.
 \tag{9}
\]

Thus the **actual gauge-integrated** body has a zero-free neighborhood,
uniform in B, total volume, spacing and beta, on (4). The normalized
kernel constant cancels only in this explicit ratio; it remains in (8).
The result holds almost everywhere on the original positive-weight coarse
fibers, and does not assert positivity on a zero-weight fiber.

## 4. Complete joint coefficients and the connected logarithm after gauge integration

The unchanged joint matrix on all retained coordinates chi and all original
fine-source tags eta is

\[
 \begin{pmatrix}
  3C'(1-QG_{m+z}Q^T)&-\sqrt3\,(G_{m+z}Q^T)^T\\
  \sqrt3\,G_{m+z}Q^T&G_{m+z}C^{-1}
 \end{pmatrix}.
 \tag{10}
\]

This includes the original mixed mean and the full fine-source contact.
It is the Schur expression for the entire physical Gaussian kernel;
no original vacuum Pfaffian is divided out. By (3) and (5),

\[
 \|G_{m+z}-G_m\|\le157\cdot6r\cdot156=146952r.
 \tag{11}
\]

The difference of the full matrices (10) has norm at most four times
(11): the nonnegative two-by-two norm majorant is
[[3,sqrt(3)],[sqrt(3),1]], with largest eigenvalue four. Hence on (4)

\[
 \|(10)\|\le159+587808r<160.
 \tag{12}
\]

Let F_i be the existing complete test rows on the joint (chi,eta) space.
They may be measurable in the gauge history; any dependence on the mass
marks is required to be holomorphic on the displayed mass polydisc.
Bound their full Euclidean norms by f_i throughout that fiber and polydisc.
These bounds retain their physical spacing, coupling,
wavefunction and current factors. They impose no field restriction.
At fixed U the coefficient of any 2k-row word is bounded by
160^k sqrt(det(FF^dagger)), and therefore by 160^k product_i f_i,
by the full Pfaffian exterior bound already proved in the input.

Combine that bound, (7), and the lower bound in (9), before any absolute
value of the fiber integral is estimated. In the complete density divided
by its **own actual body** (8), every such coefficient satisfies

\[
 \left|[\text{ordered }2k\text{-row word}]
       \frac{\rho_c(B;\chi,\eta;m+z)}{\rho_c(B;0,0;m+z)}\right|
 \le\frac{64}{63}\,160^k\prod_{i=1}^{2k}f_i.
 \tag{13}
\]

The factor is exactly (128/127)/(126/127)=64/63. For k=0 the normalized
body is exactly one. Every odd total coefficient is zero. Arbitrary even
mixed parity between fine sources and retained fields is included.

Give every tested tag its nonnegative coefficient weight h_i. The full
coefficient norm is the sum of absolute coefficients times product_i h_i
over all subsets, including the empty subset. It is submultiplicative
because Grassmann signs have modulus one. Assume only the explicit budget

\[
 \sqrt{160}\sum_i h_i f_i\le\frac12.
 \tag{14}
\]

The elementary symmetric coefficient bound and parity give

\[
 \left\|\frac{\rho_c}{\rho_c(B;0,0;m+z)}-1\right\|_h
 \le\frac{64}{63}
    \left[\cosh\!\left(\sqrt{160}\sum_i h_i f_i\right)-1\right]
 \le\frac{64}{441}.
 \tag{15}
\]

For the last rational estimate, (2n)! >= 2^n implies
cosh(1/2) <= sum_{n>=0}(1/8)^n=8/7. All tag subsets occur in
(15); there is no cutoff in source degree.

The exact finite nilpotent logarithm is consequently bounded in this
same complete coefficient norm by its absolutely convergent series:

\[
\boxed{\quad
 \left\|\log\frac{\rho_c(B;\chi,\eta;m+z)}
                       {\rho_c(B;0,0;m+z)}\right\|_h
 \le\frac{64}{377},\qquad
 \left\|\left(\frac{\rho_c}{\rho_c(B;0,0;m+z)}\right)^{-1}\right\|_h
 \le\frac{441}{377}.
\quad}
\tag{16}
\]

These are bounds for the actual non-Gaussian output after the entire first
gauge-fiber integration. The logarithm contains every induced even degree.
For independent site mass derivatives, write alpha(y) for the number of
derivatives at the marked site y, |alpha| for their sum and alpha! for the
product of their factorials. Cauchy on the polydisc (4) gives

\[
\boxed{\quad
 \left\|\partial_z^\alpha
    \log\frac{\rho_c(B;\chi,\eta;m+z)}{\rho_c(B;0,0;m+z)}
       \bigg|_{z=0}\right\|_h
 \le\alpha!(2^{20}|S|)^{|\alpha|}\frac{64}{377}.
\quad}
\tag{17}
\]

The scalar logarithm in (9) has the corresponding bound with 1/126.
All functions are holomorphic on a neighborhood of the closed polydisc,
since the strict estimates in (5)--(7) have spare margin. Alternatively,
apply Cauchy on smaller polydiscs and take the radius upward to (4).

Every original polynomial spectator is still recovered by its ordered
source derivatives. A mass-dependent source row must use its analytic
supremum f_i in (14), so (17) includes its derivatives. The doubled source
prescription multiplies by its exact contact exponential and replaces its
rows by (1-m-z)^{-1/2}F. Its full coefficient norm and row supremum enter
(15) by ordinary exterior multiplication; its derivatives are not omitted.
One cannot apply the raw-row constant unchanged after this replacement.

For the next complete Gaussian mean translation, substitute the full
linear shift chi=xi+T(chi_2,eta) before taking coefficients. The same proof
applies to the resulting full row maps, with their actual norm suprema in
(14). Both xi and every output/source coordinate remain. This is an exact
linear substitution in the whole exterior algebra, not a Gaussian
approximation to the connected logarithm. A later Berezin or gauge
integration requires its own norm estimate and is not implicit in (17).

## 5. An exact fluctuation estimate for the complete generated interaction

At real z=0 use the actual positive probability in (8), including its
lifted Pfaffian. Average the **entire** quadratic exponent (10) with that
probability. Call its value A_bar and the fixed-history exponent A_U;
these are even quadratic elements on the same full joint exterior space.
This notation only labels the displayed exact exponents, and introduces
no new reference measure. Since even elements commute,

\[
 \log\frac{\rho_c(B;\chi,\eta;m)}{\rho_c(B;0,0;m)}
 = A_{\mathrm{bar}}+
      \log\mathbb E_{\mathrm{fiber},m}
                  \exp(A_U-A_{\mathrm{bar}}).
 \tag{18}
\]

For each actual history let epsilon(U) be the full weighted coefficient
norm of A_U-A_bar. Its actual expectation is not substituted for the
random exponent. Because E(A_U-A_bar)=0 coefficient by coefficient,

\[
 \left\|\mathbb E e^{A_U-A_{\mathrm{bar}}}-1\right\|_h
 \le\mathbb E\left[e^{\epsilon(U)}-1-\epsilon(U)\right]
 \le\frac12\mathbb E[\epsilon(U)^2 e^{\epsilon(U)}].
 \tag{19}
\]

If the last expectation divided by two is less than one, the full
nonquadratic remainder in (18) is bounded by that number divided by one
minus that number. This conclusion uses the same complete conditional
histories and includes arbitrary induced interaction degree.

In particular, if the actual support obeys epsilon(U)<=delta<=1/2, then
n!>=2*3^{n-2} for n>=2 gives

\[
 e^\delta-1-\delta\le\frac{\delta^2}{2(1-\delta/3)}
                    \le\frac35\delta^2,\qquad
 \left\|\log\mathbb E e^{A_U-A_{\mathrm{bar}}}\right\|_h
       \le\frac{12}{17}\delta^2.
 \tag{20}
\]

This is an all-degree quadratic improvement, not a fourth-degree truncation.
The exact mean quadratic is essential; subtracting an arbitrary reference
would leave its generally nonzero first moment. Equations (19)--(20) do
not assert that the actual physical source norm has small epsilon. Fine
gauge orbits and the full conditional measure must be treated in proving
that input. A small plaquette collar alone is not assigned that conclusion.

There is nevertheless an unconditional result in the explicitly smaller
total source-radius norm (14). At real z=0 the original 159 bound implies

\[
 \|A_U\|_h\le159\sum_{i<j}h_if_i h_jf_j
       \le\frac{159}{2}\left(\sum_i h_if_i\right)^2
       \le\frac{159}{1280}<\frac18.
\]

The exact mean obeys the same bound, so every actual history satisfies
epsilon(U) <= 159(sum_i h_i f_i)^2 <= 159/640 < 1/4. Applying (20) now
requires no unproved gauge fluctuation estimate. It proves

\[
\boxed{\quad
 \left\|\log\frac{\rho_c(B;\chi,\eta;m)}{\rho_c(B;0,0;m)}
                      -A_{\mathrm{bar}}\right\|_h
 \le\frac{12\cdot159^2}{17}\left(\sum_i h_if_i\right)^4
 \le\frac3{68}.
\quad}
\tag{20a}
\]

Thus the complete actual generated interaction beyond its exact quadratic
has fourth-order smallness in this declared total source radius on the full
original collar, uniformly in the first-fiber data. This is not smallness
in the coupling, or in a local activity norm at fixed radius per site.

## 6. Direct theorem for the original physical measure at positive mass

There is also a result with the original physical denominator, without
the lifted scalar. Let 0<m<=1/2 and use the complete original physical
source polynomial with precision C D_m. Its pointwise Pfaffian is positive
and ||D_m^{-1}||<=1/m on the unchanged gauge collar. For the same physical
local mass congruence (1), take

\[
 \max_y|z(y)|\le\frac{m}{2^{10}|S|}.
 \tag{21}
\]

The same full trace-norm calculation (3) now proves

\[
 \|D_m^{-1}(D_{m+z}-D_m)\|\le\frac1{128},\quad
 \|D_{m+z}^{-1}\|\le\frac2m,\quad
 \left|\log\frac{\operatorname{Pf}(CD_{m+z})}
                       {\operatorname{Pf}(CD_m)}\right|
 \le\frac{36\cdot128}{127\cdot1024}<\frac1{16}.
 \tag{22}
\]

Integrate against the **entire original gauge law**, with no altered
Pfaffian ensemble. The physical partition functions obey

\[
 \left|\frac{Z_{m+z}}{Z_m}-1\right|\le\frac1{15},\qquad
 \left|\log\frac{Z_{m+z}}{Z_m}\right|\le\frac1{14}.
 \tag{23}
\]

For 2k raw original rows the full physically normalized coefficient is
bounded by (8/7)(2/m)^k times the product of their full row norms.
The factor is (16/15)/(14/15)=8/7. All coincident coefficients and all
source grades are included. If their weighted norm budget satisfies

\[
 \sqrt{2/m}\sum_i h_i f_i\le\frac12,
 \tag{24}
\]

the original physically normalized source logarithm obeys

\[
\boxed{\quad
 \left\|\partial_z^\alpha
        \log\frac{Z_{m+z}(\eta)}{Z_{m+z}(0)}
               \bigg|_{z=0}\right\|_h
 \le\alpha!\left(\frac{2^{10}|S|}{m}\right)^{|\alpha|}
                     \frac8{41}.
\quad}
\tag{25}
\]

Indeed the nonconstant coefficient norm is at most (8/7)/7=8/49,
so the log series costs at most 8/41. The scalar physical log in (23)
has the analogous derivative bound with 1/14. A bounded real gauge tilt
can be inserted in both numerator and denominator throughout; its positive
weight cancels in the same expectation argument. Thus the result covers
the unchanged tilted physical hierarchy too.

At real mass, the identical exact-mean argument also bounds the complete
nonquadratic physically normalized source logarithm. Its covariance norm
is at most 1/m, and (24) gives sum_i h_i f_i <= sqrt(m/8). Hence its
quadratic fluctuation norm is at most (sum_i h_i f_i)^2/m <= 1/8,
and (20) bounds the whole nonquadratic part by 3/272. The mass dependence
of this admissible source radius remains explicit.

The radius in (21) tends to zero with m. Neither (25) nor the lifted
theorem (17) establishes a massless bound with the physical Z_0 denominator.
The original finite-volume Z_0 is positive after integration, but its
individual vacuum-null histories prevent this positive-mass argument from
using a pointwise inverse at m=0.

## 7. Exact reach and next estimate

The additional proved suppliers are (9), (16)--(17), and (23)--(25):
zero-free **gauge-integrated** local-mass neighborhoods and complete
connected source/mass bounds with explicit constants and no total-volume
factor for fixed marked support and stated row budgets. Equation (19)
identifies a sufficient full conditional fluctuation moment for small
nonquadratic output; (20) evaluates its bounded-fluctuation specialization.

The coefficient norm uses the total weighted row sum in (14) or (24).
It is not the donor's connected-support activity norm at a fixed radius
per site. It supplies no spatial clustering of the fiber cumulants.
The support size |S|, the physical source-row normalizations, and the
positive-mass inverse powers are displayed and cannot be dropped when
the physical smearing support grows or terminal spacing is removed.
The source radius may need to shrink with a growing full coordinate list.

C14--C18 and B08.5 remain partial: physical massless normalization,
conditional spatial cumulant bounds, actual next-input admission and
the calibrated running trajectory remain unproved by this packet.
The next specific estimate is the actual conditional fluctuation moment
in (19), in the required connected-support norm with the physical row
factors, together with a massless physical-normalization comparison.

The adjacent checker was run with Python's isolated mode. It tests exact
noncommuting local-mass congruence; all 64 external coefficients in each
of twelve complete Gaussian fixtures; 36 kernel/contact/mixed-sign negative
controls; all 64 retained coefficients of a common-history mixture on six
complete charge pairs; connected degrees 2,4,6,8,10,12; eighteen full-onsite
local Pfaffian ratios; the mean subtraction in (19); and the rational
constant budgets. Six equal charge-pair factors retain twelve spin/color
coordinates at each fine or retained site. The mixture weights include
the sixth power of each full normalized scalar body, so the common history
is integrated once rather than independently for each charge pair.

The first checker run used two massless two-site fixtures whose retained
quadratic happened to coincide; the assertion requiring a nonzero connected
quartic correctly failed. The final fixture uses their original physical
constant mass 7/16, where that exact quadratic varies. No theorem or
inequality was changed. The vacuum-null massless fixture is still included
in the complete source and local-ratio checks.

Run after installation beside the input checker:

~~~sh
python3 -I -B n1/research/overlap_adjoint_20261205/check_actual_fiber_local_mass_connected.py
~~~

For the review staging directory, the executed command supplied
`--input-root /workspace/scratch/807300edf870/susy-lattice/n1/research/overlap_adjoint_20261205`.
The checker verifies all four exact input Git blobs before replay. Its
receipt is actual_fiber_local_mass_connected_checks.json. These algebraic
fixtures do not evaluate physical Haar integrals or prove their continuum
limits. Separate analytic review is required before acceptance of the
bounded statements in this note.
