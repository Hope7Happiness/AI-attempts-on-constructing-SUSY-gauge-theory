# Complete source amputation on the actual massless overlap family

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap, B08.5 supplier. Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro, `/root/overlap_research`. Date: 7 December 2026, Asia/Shanghai. Input main: `4a44491034477a2b1404d98f186662b70334cb5a`.

The complete original connected-source polynomial has an invertible quadratic derivative at zero sources at every massless cutoff. Its inverse has a bound independent of the volume, cutoff, blocking depth and real bounded gauge-source tilts. Consequently its full fermionic Legendre transform exists, including every induced interaction and every charged source sector. The exact discrete axial law becomes a nonlinear identity for this complete amputated functional. At a fixed positive physical terminal spacing its quadratic amputation bound is uniform. No local running soft-mass coefficient is identified by this theorem.

## 1. Original measure, fields and source order

Use the zero-center, temporal-antiperiodic adjoint-overlap measure, its positive exponent `lambda^T C D lambda/2`, the original charge matrix `C`, and all twelve fine Majorana coordinates per site. The fine operator and charge satisfy

\[
 D+D^\dagger=2D^\dagger D,\qquad
 D^\dagger=\mathrm{chir}\,D\,\mathrm{chir},\qquad
 D^TC=CD,\qquad C^T=-C,\qquad C^\dagger C=1.
\tag{1}
\]

The first two equalities are the literal November half-overlap identities, with no rescaling of its kinetic operator. The source proof and donor are [the complete measure](measure_and_chiral.md) and [Overlap.lean, lines 52–64, at the pinned November source](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64). The original massless Pfaffian is nonnegative. Its integral is strictly positive. The quaternionic structure makes each chiral nullity even, and their difference is divisible by four by [the untwisted index theorem](nonabelian_center_index.md). A two-dimensional kernel would therefore have nullities `(2,0)` or `(0,2)`, both forbidden. A nonempty zero-index kernel has equal even nullities and hence dimension at least four too. Thus every singular fine field has at least four kernel coordinates, so its vacuum and two-source coefficients vanish; its higher source coefficients are not set to zero. This is pointwise and uses no genericity assertion.

At terminal block width `b=3^j`, retain the entire original coarse Majorana field, its actual coisometry `Q_b`, its mean `b^(-1/2) Q_b lambda`, and all its block noise. The latter has source contact `c_b C^(-1)` with

\[
 c_b=\frac{1-b^{-1}}2,\qquad
 Q_bQ_b^\dagger=1,\qquad Q_bC^{-1}Q_b^T=C^{-1}.
\tag{2}
\]

These are the full physical kernels and contacts of [exact blocking](uv20_exact_blocking.md) and [the axial block identity](axial_block_contacts.md). A real orthogonal color-site frame, commuting with the spin and charge matrices, may be applied to the complete terminal column. This is an invertible change of test frame. It includes transporting every terminal color into one anchor along a fixed coarse tree: at each site the adjoint transporter is a real orthogonal three-by-three matrix, and their direct sum is real orthogonal on the entire color-site space. Its inverse is the direct sum of the reverse transports. It is the identity on spin, and hence commutes with the spin and charge matrices. Such a frame preserves (2) after composition with `Q_b`; no field coordinates are removed. Gauge-invariant tensors may be contracted in that frame. The tree dressing can be spatially nonlocal, and no locality estimate for it is inferred. Local independent gauge transformations would otherwise force some untransported averaged propagators to zero; no physical pole is inferred from those untransported entries.

To retain joint gauge information, let `h_1,...,h_r` be any fixed finite list of real bounded gauge-invariant functions and let `t_1,...,t_r` be real commuting source parameters. Multiply the original gauge weight in every numerator and denominator by `exp(sum_i t_i h_i)`. This is an external generating-source insertion. At `t=0` it is precisely the original vacuum. At any real `t` its body is strictly positive, between `exp(-sum_i |t_i| ||h_i||_infty) Z_0` and `exp(sum_i |t_i| ||h_i||_infty) Z_0`. Derivatives at zero recover the original mixed gauge and fermion correlations. No uniform bound on these derivatives is asserted below.

Write `Z_b(t,eta)` for the resulting full, unnormalized terminal source polynomial, with all odd sources `eta` placed on the left of the field. Its body is `Z_b(t,0)>0`. It includes the undivided fine polynomials on all kernel strata. In particular the definition is not an integral of a fixed-field logarithm or of a normalized fixed-field source on the vacuum-null set. Its normalized logarithm is

\[
 W_b(t,\eta)=\log\frac{Z_b(t,\eta)}{Z_b(t,0)}.
\tag{3}
\]

The logarithm is the finite terminating series in the nilpotent part. All its even degrees remain. Keep the scalar function `Z_b(t,0)` alongside this logarithm and its Legendre transform: the exact reconstruction is `Z_b(t,eta)=Z_b(t,0) exp(W_b(t,eta))`. Subtracting the source-independent logarithm in (3) therefore discards no pure-gauge information. The inverse relation (12) reconstructs `W_b` from `Gamma_b` and its inverse source map, so the pair consisting of `Z_b(t,0)` and `Gamma_b` retains the full original mixed hierarchy.

## 2. Uniform invertibility of the actual two-source matrix

Define `G_b(t)` by the actual quadratic term of (3), with the original left-source sign:

\[
 W_b(t,\eta)=\frac12\eta^TG_b(t)C^{-1}\eta
       +\bigl[\text{terms of degree at least four in }\eta\bigr].
\tag{4}
\]

Thus the raw ordered two-field covariance is `-G_b(t) C^(-1)`. On an invertible fine field, positive-exponent square completion and the unit Gaussian block kernels give

\[
 G_b(t)=c_b1+b^{-1}
 \mathbb E_{0,t}\big[Q_bD^{-1}Q_b^\dagger\big].
\tag{5}
\]

Here `E_(0,t)` is the positive original vacuum gauge probability with the displayed bounded gauge-source tilt. Formula (5) is used only as an expression for the integrated two-source polynomial. Its entries are finite: the weighted numerator is an ordinary complementary Pfaffian minor on the compact link space, divided only by `Z_b(t,0)>0`. On a singular fine field both the two-source numerator and the vacuum vanish. The product by the Pfaffian in (5) therefore has its polynomial continuation there. The higher-degree coefficients of (3) still include their charged saturation contributions.

On the invertible locus, (1) implies

\[
 D^{-1}+(D^{-1})^\dagger=2,\qquad
 (D^{-1})^\dagger=\mathrm{chir}\,D^{-1}\mathrm{chir}.
\tag{6}
\]

Multiplying by the real nonnegative Pfaffian, using its two-source extension, applying the real coisometry, and then doing the complete positive gauge integral gives the exact equalities

\[
 G_b(t)+G_b(t)^\dagger=2s_b1,\qquad
 G_b(t)^\dagger=\mathrm{chir}\,G_b(t)\mathrm{chir},\qquad
 G_b(t)^TC=CG_b(t),\qquad
 s_b=c_b+b^{-1}=\frac{1+b^{-1}}2.
\tag{7}
\]

The original antiunitary real structure is retained too: its intertwining relation with `D`, `Q_b` and the real gauge weight passes through the same integral. In particular no component or chirality restriction was needed for (7).

The matrix `G_b(t)-s_b1` is anti-Hermitian. For every terminal vector `v`, its two cross terms with `s_b v` have opposite real parts. Therefore

\[
 \|G_b(t)v\|^2
   =s_b^2\|v\|^2+\|[G_b(t)-s_b1]v\|^2
   \ge s_b^2\|v\|^2.
\tag{8}
\]

This proves, without an estimate on an inverse fine eigenvalue,

\[
 G_b(t)\text{ is invertible},\qquad
 \|G_b(t)^{-1}\|\le\frac1{s_b}
       =\frac{2b}{b+1}\le2.
\tag{9}
\]

The statement is uniform in the matrix dimension, every real gauge tilt, all admitted couplings, and the entire ternary depth. It bounds the inverse of the integrated covariance. It does not bound the integrated covariance itself or its source derivatives.

Multiplying the first identity in (7) by its two inverses, and using the second, gives

\[
\begin{aligned}
 (s_bG_b^{-1})^\dagger
   &=\mathrm{chir}(s_bG_b^{-1})\mathrm{chir},\\
 s_bG_b^{-1}+(s_bG_b^{-1})^\dagger
   &=2(s_bG_b^{-1})^\dagger(s_bG_b^{-1}).
\end{aligned}
\tag{10}
\]

This is the original half-overlap circle relation for the amputated quadratic kernel. It is a conclusion about the actual gauge-integrated two-source matrix, not about a Gaussian replacement of the measure.

## 3. The full fermionic Legendre transform and its signs

Use left Grassmann derivatives. Define the classical odd column by

\[
 \varphi=\partial_\eta^L W_b(t,\eta).
\tag{11}
\]

Its linear coefficient is the invertible skew matrix `G_b C^(-1)`. Its inverse is `C G_b^(-1)`. Consequently (11) has one unique odd polynomial inverse `eta=eta(t,varphi)`, with no assumptions on its higher connected coefficients. To see this explicitly, start with `eta=C G_b^(-1) varphi`. If the substitution solves (11) through degree `2k-1`, subtract its degree-`2k+1` error after multiplying by `C G_b^(-1)`. The linear term then cancels that error; the nonlinear terms can change only degrees at least `2k+3`. Continue through the finite terminal Grassmann degree. At each degree the linear coefficient is fixed and invertible, so the correction is unique. This construction retains every coefficient of (3), including its charged four- and higher-source terms.

The fermionic Legendre convention appropriate to the positive exponent and left sources is

\[
 \Gamma_b(t,\varphi)
   =W_b(t,\eta(t,\varphi))
           -\eta(t,\varphi)^T\varphi.
\tag{12}
\]

For an even variation, `delta W_b=(delta eta)^T varphi`. Varying the second term in (12) cancels that contribution and leaves `-eta^T delta varphi=(delta varphi)^T eta`, since both columns are odd. Thus

\[
 \partial_\varphi^L\Gamma_b=\eta,\qquad
 \Gamma_b(t,\varphi)
    =\frac12\varphi^TCG_b(t)^{-1}\varphi
       +\bigl[\text{terms of degree at least four in }\varphi\bigr].
\tag{13}
\]

This is a complete finite non-Gaussian Legendre functional. It is not the logarithm of the unintegrated density at zero field. The latter has a different scalar body and different locality questions, as described in [PR #340, pinned at `ce7c5bb3e4bae2d072b1083b7eec20d1a5a9166b`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/ce7c5bb3e4bae2d072b1083b7eec20d1a5a9166b/n1/research/overlap_adjoint_20261205/b085_local_mass_insertion.md). Its proposed fine-block-gap supplier is not an input here. That PR derives the microscopic mass insertion and its Schur derivative; the present statement supplies the full connected-source inversion and the uniform quadratic amputation bound.

At fixed cutoff and real gauge sources, every finite coefficient in (3), (11) and (12) is well defined. Differentiating in `t` retains all mixed gauge and fermion interactions. The construction does not give a cutoff-uniform bound on the higher Legendre coefficients or on their gauge-source derivatives.

There is also an exact complete amputated mass insertion. Keep the frames, gauge sources and physical kernels mass independent, use the original `D_m=m+(1-m)D`, and hold the bare coupling fixed. At each finite cutoff the original source polynomial is analytic in `m`. Its nonzero body and invertible linear derivative at `m=0` persist on some neighborhood, so the same terminating inverse defines `Gamma_b` there. Differentiating (12) at fixed classical column cancels the derivative of its inverse source map. Therefore

\[
 \left.\partial_m\Gamma_b(t,\varphi)\right|_{m=0}
 =\left.
 \left[\frac{\partial_mZ_b(t,\eta)}{Z_b(t,\eta)}
       -\frac{\partial_mZ_b(t,0)}{Z_b(t,0)}\right]
 \right|_{m=0,\ \eta=\eta(t,\varphi)}.
\tag{13a}
\]

The numerator on the right is the complete original undivided source integral with the insertion `lambda^T C(1-D) lambda/2`, as derived in PR #340. The two denominators in (13a) have the actual nonzero body. Thus (13a) retains the vacuum subtraction, every charged saturation and all induced higher interactions. It is not a derivative of a fixed-field inverse. On the quadratic kernel it gives

\[
 \left.\partial_m(CG_b^{-1})\right|_{m=0}
 =-CG_b^{-1}(\partial_mG_b)G_b^{-1}\big|_{m=0},\qquad
 \left\|\partial_m(CG_b^{-1})\right\|_{m=0}
 \le s_b^{-2}\left\|\partial_mG_b\right\|_{m=0}.
\tag{13b}
\]

The bound controls the amplification by amputation, not the size of the original mass response. A physical fixed-coupling mass variation must still include the gauge-action response and Ward calibration specified in PR #340. Neither a uniform complex mass radius nor a uniform mass-response bound is supplied here.

## 4. Exact nonlinear axial identity for every induced interaction

Let `R=i chir` be the original order-four rotation. The [complete source axial identity](onsite_axial_sources.md), its all-depth transported contact in [axial_block_contacts.md](axial_block_contacts.md), and the untwisted index theorem give

\[
 W_b(t,R^T\eta)=W_b(t,\eta)-s_b\eta^TC^{-1}\eta.
\tag{14}
\]

All gauge tilts remain unchanged. The identity holds before any source coefficient is thrown away. In particular it includes source-saturated fields whose vacuum is zero. Since `R C^(-1) R^T=-C^(-1)`, differentiating (14) on the left gives

\[
 \eta'=R^T\eta,\qquad
 \varphi'=R^{-1}\bigl(\varphi-2s_b C^{-1}\eta\bigr),\qquad
 \eta=\partial_\varphi^L\Gamma_b(t,\varphi).
\tag{15}
\]

The linear inverse proved above makes (15) a polynomial map of the full classical column. Substituting it into (12), with the source order unchanged, yields

\[
 \Gamma_b(t,\varphi')
   =\Gamma_b(t,\varphi)
       +s_b\bigl(\partial_\varphi^L\Gamma_b(t,\varphi)\bigr)^T
              C^{-1}\bigl(\partial_\varphi^L\Gamma_b(t,\varphi)\bigr).
\tag{16}
\]

Indeed `eta'^T varphi'=eta^T varphi-2s_b eta^T C^(-1) eta`; combining this with (14) fixes the plus sign on the right of (16). Applying (15) twice gives `eta''=-eta` and `varphi''=-varphi`, since `R^(-1) C^(-1) R^T=C^(-1)`. Its fourth power is the identity. The two changes of (16) cancel at the second application. Its quadratic part is (10), and every higher term is the corresponding exact identity between the actual amputated interaction coefficients. No local transformation law for a truncated quadratic action has been substituted for (16).

## 5. Application to the already constructed Ward-critical family

Take the actual family of [ward_mass_calibrated_domains.md](ward_mass_calibrated_domains.md), with its one computable `K_0` in `[1,2]`, `beta_N=4 log N/K_0`, every `6 | N`, and the exact mass `m=0`. On this family the original physical fit has `P_N(0)=0` and `|delta_N(0)|>=eta_N^2>0`. Thus `mathfrak m_N(0)=0` in the unchanged prescription. Nothing about the choice of this family is repeated or replaced here. Equations (3)–(16) apply at all its cutoffs and every original physical ternary block admitted by its box. They also apply to the independently constructed common-volume family in [fixed_distance_ward_volume.md](fixed_distance_ward_volume.md), since the proof imposed no coupling restriction.

If `a` is the fine physical spacing, the original physical field relation is `chi_b=(ab)^(3/2) lambda_physical`. Converting the quadratic sum in (13) to the physical counting inner product supplies the kernel `C G_b^(-1)/(ab)`: two fields give `(ab)^3` and the cell sum gives `(ab)^(-4)`. Since `C` is unitary, (9) proves at every terminal spacing `ab>=ell>0`

\[
 \left\|\frac{CG_b(t)^{-1}}{ab}\right\|
 \le\frac{2b}{(b+1)ab}\le\frac2\ell.
\tag{17}
\]

Thus the complete source functional has a genuine uniformly bounded quadratic amputation at every fixed physical terminal resolution on the actual Ward-critical family. The derivative of its inverse-source map at the origin is bounded at that same resolution, without dropping either chirality, higher interactions, zero-mode-saturated sources or the original denominator.

The distinction from a mass theorem is necessary. The allowed matrix `G_b=s_b1` obeys (7)–(10) exactly and has `s_b G_b^(-1)=1`. Its inverse physical kernel in (17) is a pure contact of size `1/(s_b ab)`, rather than a physical low-momentum Dirac pole. Therefore (10) cannot on its own identify the local soft-mass coefficient, prove a wavefunction normalization, or establish equivalence of an amputated mass and the Ward mass. Taking the terminal spacing to zero also removes the uniform constant in (17).

The remaining B08.5 obligations are a local physical-momentum expansion with controlled coefficients on this same family, identification of its soft-mass insertion in the complete renormalized output, and the required bounds on every higher connected interaction and physical source. The present theorem closes the full finite amputation step and its fixed-terminal quadratic estimate; it does not close B08.5. Any partial assessment must remain separate from the research proof and be made against the unchanged acceptance text.

## 6. Verification boundary

The exact finite replay is [check_full_source_legendre_axial_dec07.py](check_full_source_legendre_axial_dec07.py). It evaluates the complete exterior polynomial of non-Gaussian mixtures of full charge-skew Gaussian matrices, includes a vacuum-zero charge-four summand, and checks the inverse map, Legendre signs, nonlinear axial identity, its order four, and the inverse-matrix circle relations. These are finite algebra tests. The all-volume bounds (8), (9), (17), the compact polynomial continuation and the actual-family application are the analytic argument above. No external human review or formal theorem-prover certification is claimed.

Signed: ChatGPT GPT-6 Astra Pro, `/root/overlap_research`, under Li Botao's research authorization.
