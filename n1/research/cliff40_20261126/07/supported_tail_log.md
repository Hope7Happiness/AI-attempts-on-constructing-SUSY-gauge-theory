# Supported long-range correction to the Majorana logarithm

Task `cliff40-07`, Issue #141; interface to #138 and the November complete
gauge--Majorana integration workstream. Route: `wilson_majorana`. Human
operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro `/root/rg_supplier`.
Main input: `2bc49aaff6fcbe8e9540c05a3938772989327073`. This supplement extends
the existing PR #275 workstream; it does not claim milestone C15 or change a
score. Independent AI review is recorded separately.

## 1. The gap being addressed and the immutable inputs

Theorem 1 of the existing regular-body note assumes finite propagation for
the fluctuation operator. An iterated Schur complement has long-range
terms. Exponential decay of matrix entries alone does not justify replacing
that hypothesis: a diagonal entry can still read a remote gauge link.
The present calculation uses the connected link-support atoms of #138,
including all links read by each atom, and retains the entire long-range
correction.

The notation below is inherited from these two inputs; no field,
Grassmann, action, or source normalization is changed.

| Input | Immutable revision | Exact portion used |
|---|---|---|
| `04/effective_inverse_locality_and_jets.md`, PR #273 | `3bb55e9d8bcac47b470df4d5cfb77947ad13a632` | Definition 2.1, equations (9)--(12); tube bounds (18)--(19); atom truncation (31)--(33); unskew open words (37)--(44); cover and word prices (47), (51)--(53); source exponent (60)--(61) |
| `07/regular_majorana_body_activities.md`, PR #275 | `e1e26e637a68967da5d358c9b44a571ab8e81c67` | Gaussian/cumulant factorization, the factor `1/2` in the Pfaffian logarithm, `H-02`, and the original ordered derivative convention |
| November QCD `proof/YM/QCD/Estimate/DetLog.lean` | `yang-mills-group/OpenAI-QCD-20261104@53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7`, blob `c9fb53bd455867cf1b248dd1549fa91edb920f9b` | Lines 39--47 (`jacobi`), 57--66 (`trace_cost`, `plank`, `planked`), 68--109 (`logdet`): determinant interpolation and locally summable trace powers |

The determinant interpolation is proved below directly for the unsquared
Majorana operator. The November Dirac theorem is not imported as a
Pfaffian theorem.

**Exact prerequisites.** At the specified level, the original effective
operator must have the atom representation (9)--(12) of #138 with its
actual amplitudes, atom supports, paired charge-conjugation symmetry and
atomwise quaternionic reality. The accretivity gap (17) and the common
complex tube (18) must hold. The original block contact
`c_{L_k}(V)`, its inverse, and the complete `Q_{L_k}(V)` are retained.
For the supported absolute sums, the numerical word/bridge inequalities
stated in Section 3 must hold at the **sum** of all cover exponents used.
An operator-norm Neumann bound alone is not this supported price.

These prerequisites are explicit regular-domain statements. This note
does not prove their propagation through conditional gauge integration,
rough histories, or arbitrarily many interacting RG steps.

## 2. Exact determinant interpolation and the Pfaffian branch

Use the actual paired-atom cutoff from #138:

\[
M_k=M_k^{[R_{0,k}]}+\Delta M_k^{>R_{0,k}},\qquad
\Delta M_k^{>R_{0,k}}
=\sum_{\ell(\omega)>R_{0,k}}D_{k,\omega}.
\tag{1}
\]

Both terms retain the same mass, gauge links, AP seam, and exact block
contact. The cutoff removes atoms only from the reference term on the
right; the second term restores every removed atom.
Equations (33) and (39) of #138 give on the common tube

\[
\left\|(M_k^{[R_{0,k}]})^{-1}\right\|\le\frac{8}{3\gamma_k},
\qquad
\|\Delta M_k^{>R_{0,k}}\|\le\frac{\gamma_k}{8},
\qquad
\left\|(M_k^{[R_{0,k}]})^{-1}\Delta M_k^{>R_{0,k}}\right\|
\le\frac13.
\tag{2}
\]

For `0 <= t <= 1`, the interpolation
`M_k^[R0] + t Delta M_k^>R0` has real part at least
`3 gamma_k/8 - gamma_k/8 = gamma_k/4`. The skew and Pfaffian identities
are taken on the complex-orthogonal, ordered-Lie-increment portion of
the common tube, where each reverse link obeys
`V_reverse=V^(-1)=V^T`, with ordinary transpose, not adjoint. The larger
invertible-link tube of #138 (16) supplies the norm estimates, but need
not itself preserve this skew relation. On the stated portion, the
Majorana matrix is skew because the cutoff includes both members of
every paired atom. For real links, real mass, and real `t`, atomwise
quaternionic reality is retained as well. No atomwise
`Gamma_5` assumption is inferred from a symmetry of the untruncated sum.
For those real parameters, the Pfaffian ratio along this interpolation
starts at one and cannot cross zero; its real branch is therefore
positive. For the allowed complex parameters, invertibility and the
initial ratio one define the analytic branch; no real-positivity claim
is made there.

Indeed the inherited identities `B_k^T C_k B_k=C_k` and `det B_k=1`
give, for every real interpolation parameter, real mass, and real link field,

\[
\overline{\operatorname{Pf}(C_kM_k(t))}
=\operatorname{Pf}(B_k^{-\mathsf T}C_kM_k(t)B_k^{-1})
=\det(B_k^{-1})\operatorname{Pf}(C_kM_k(t))
=\operatorname{Pf}(C_kM_k(t)).
\]

Here `M_k(t)` denotes the interpolation just displayed, not a new
operator class. Invertibility of the interpolation excludes a zero
Pfaffian, and its ratio to the value at `t=0` has initial value one.

Differentiate the determinant, expand the inverse, and integrate:

\[
\begin{aligned}
\frac{d}{dt}\log\det\!\left[
 I+t(M_k^{[R_{0,k}]})^{-1}\Delta M_k^{>R_{0,k}}\right]
&=\operatorname{Tr}\left[
 \left(I+t(M_k^{[R_{0,k}]})^{-1}\Delta M_k^{>R_{0,k}}\right)^{-1}
 (M_k^{[R_{0,k}]})^{-1}\Delta M_k^{>R_{0,k}}\right]\\
&=\sum_{u=1}^{\infty}(-1)^{u+1}t^{u-1}
 \operatorname{Tr}\left[((M_k^{[R_{0,k}]})^{-1}
                  \Delta M_k^{>R_{0,k}})^u\right],\\
\log\frac{\operatorname{Pf}(C_kM_k)}
              {\operatorname{Pf}(C_kM_k^{[R_{0,k}]})}
&=\frac12\sum_{u=1}^{\infty}\frac{(-1)^{u+1}}{u}
 \operatorname{Tr}\left[((M_k^{[R_{0,k}]})^{-1}
                  \Delta M_k^{>R_{0,k}})^u\right].
\end{aligned}
\tag{3}
\]

Equation (2) justifies the series and the integral on every finite torus.
The next section proves local summability without a lattice-volume
factor. A flat-normalized logarithm uses the difference of (3) at `U` and
at `U=1`; this costs a factor two in the absolute local bound.

## 3. Supported closed words, all torus sizes, and the exact local price

Retain #138's `R_{0,k}`, `s_k`, `w_k`, `B_{eff,k}`, `tau_k`, `rho_{0,k}`,
and `d_{box,k}=12(2w_k)^4`. Use

\[
s_k=\left\lfloor\frac{B_{\mathrm{eff},k}}{4R_{0,k}}\right\rfloor\ge1,
\qquad w_k=s_kR_{0,k}.
\tag{4}
\]

The following partition also covers anisotropic tori. On each coordinate
circle independently, use one interval if its period is at most `2w_k`;
otherwise partition it into intervals of integer lengths between `w_k`
and `2w_k`. Such a partition exists: for period `N > 2w_k`, take
`ceil(N/(2w_k))` intervals of the two adjacent integer lengths whose sum
is `N`. Their products are the boxes. Every box has at most `(2w_k)^4`
sites, so every fiber projection has rank at most `d_{box,k}`.

This replaces the single-box fallback triggered by one short axis in
#138 **for this proof**. That fallback cannot retain a volume-independent
rank bound when other axes are arbitrarily long. Here a short axis is
combined with independently partitioned long axes. A range-`w_k` word
starting in one box reaches at most three intervals in each axis, hence
at most `81` boxes. The cell-complete collars `Z_a` of #138 (41) remain
inside the `B_{eff,k}` ball about their box centers, including when that
ball wraps around a short axis.

Expand each inverse in (3) by the **unskew** words of #138 (42):

\[
(M_k^{[R_{0,k}]})^{-1}
=\sum_{n\ge0}\sum_{0\le\ell<s_k}\sum_{\boldsymbol a}
W_{n,\ell,\boldsymbol a},\qquad
\|W_{n,\ell,\boldsymbol a}\|
\le\tau_k\rho_{0,k}^{ns_k+\ell}.
\tag{5}
\]

The order-`u` term in (3) is the sum over the closed products

\[
\frac{(-1)^{u+1}}{2u}
\operatorname{Tr}\left[
W_{n_1,\ell_1,\boldsymbol a^{(1)}}D_{k,\omega_1}
W_{n_2,\ell_2,\boldsymbol a^{(2)}}D_{k,\omega_2}
\cdots
W_{n_u,\ell_u,\boldsymbol a^{(u)}}D_{k,\omega_u}
\right],
\qquad \ell(\omega_j)>R_{0,k}.
\tag{6}
\]

Each adjacent endpoint must match; the last atom must return to the
first word's starting box. All matrix factors retain their displayed
order. Closing the word imposes a restriction and does not increase the
positive majorant. Its support `X_Gamma` is the union of every word
collar `Z_a` and every long-atom vertex set `V(E_omega)`. Nonzero matrix
products make this union connected. In particular the support contains
remote read links in an atom even if its two endpoints are close.
The inherited cover estimate is

\[
\operatorname{cov}_{B_{\mathrm{eff},k}}(X_\Gamma)
\le\sum_{j=1}^u(n_j+2)
 +\sum_{j=1}^u\left(\frac{2\ell(\omega_j)}{B_{\mathrm{eff},k}}+1\right).
\tag{7}
\]

Fix a starting box. For each inverse word the number of continuations
is at most `81^(n+1)`, and there are `s_k` possible residues. For a long
atom leaving the terminal box, sum first over its at most `(2w_k)^4`
starting sites, then apply the original atom budget (12). For
`2 kappa/B_{eff,k} <= alpha_k/2`, this gives exactly the two #138 prices

\[
\begin{aligned}
a_{\mathrm{word},k}(\kappa)&=81e^\kappa\rho_{0,k}^{s_k}<1,\\
q_{\mathrm{bridge},k}(\kappa)
&=\frac{81\tau_ks_ke^{2\kappa}}
           {1-a_{\mathrm{word},k}(\kappa)}
    (2w_k)^4e^\kappa M_{D,k}e^{-\alpha_kR_{0,k}/4}<1.
\end{aligned}
\tag{8}
\]

The factor `1/gamma_k` implicit in the inverse-word price has not been
discarded. An unweighted norm bound `1/3` in (2) does not imply (8).
For clarity, the atom sum used in (8) is

\[
\begin{aligned}
&\sum_{\substack{\omega:x_\omega^-=x\\\ell(\omega)>R_{0,k}}}
 e^{\kappa(2\ell(\omega)/B_{\mathrm{eff},k}+1)}
 w_\omega e^{\alpha_k\ell(\omega)/4}\\
&\le e^\kappa
 \sum_{\substack{\omega:x_\omega^-=x\\\ell(\omega)>R_{0,k}}}
 e^{3\alpha_k\ell(\omega)/4}w_\omega
\le e^\kappa M_{D,k}e^{-\alpha_kR_{0,k}/4}.
\end{aligned}
\tag{9}
\]

The trace of a closed product is at most its starting-fiber rank times
its operator norm. Therefore its weighted absolute sum at order `u`
and at one fixed root box is at most

\[
\frac{d_{\mathrm{box},k}}{2u}
q_{\mathrm{bridge},k}(\kappa)^u.
\tag{10}
\]

This proves the local, volume-independent logarithm price

\[
\boxed{
\frac{d_{\mathrm{box},k}}2
\sum_{u=1}^{\infty}\frac{q_{\mathrm{bridge},k}(\kappa)^u}{u}
=\frac{d_{\mathrm{box},k}}2
 \log\frac1{1-q_{\mathrm{bridge},k}(\kappa)}
\le\frac{d_{\mathrm{box},k}q_{\mathrm{bridge},k}(\kappa)}
          {2[1-q_{\mathrm{bridge},k}(\kappa)]}.}
\tag{11}
\]

The root sum retains the starting-box label. Grouping coefficients with
both identical support and identical root can only reduce this absolute
price. Grouping equal supports across different roots and assigning one
canonical root need not preserve (11). If one coefficient per support is
required, first use the hit bound of Section 4; after that bound has been
paid, group and assign any root lying in the common support.
The remainder after the first `K` long-atom orders is bounded by

\[
\frac{d_{\mathrm{box},k}}{2(K+1)}
\frac{q_{\mathrm{bridge},k}(\kappa)^{K+1}}
     {1-q_{\mathrm{bridge},k}(\kappa)}.
\tag{12}
\]

For the flat-subtracted logarithm, multiply (10)--(12) by two, using the
same support labels and a common upper price at the two backgrounds.
There is no global assumption that the extensive Pfaffian ratio is close
to one. The total logarithm is extensive; its rooted local sums are
uniform in volume.

Atomwise quaternionic reality and its preservation by the inverse words
make every trace in (6) real for real links and real mass. The AP seam signs remain
inside the ordered signed links; no absolute-Pfaffian measure has been
introduced. Gauge covariance of the actual atom family gives gauge
invariance of every closed trace. If only the sum of atoms is known to
be gauge covariant, termwise gauge invariance is an additional supplier;
it must not be inferred from endpoint decay.

## 4. Root-to-hit and ordered jets: separate expenses

Equation (11) is a **rooted** bound. To obtain a hit bound, allocate a
positive reserve `epsilon'` in (8). The original geometric implication

\[
x\in X_\Gamma,\quad
\operatorname{sep}(x,o_\Gamma)=d
\quad\Longrightarrow\quad
\operatorname{cov}_{B_{\mathrm{eff},k}}(X_\Gamma)
\ge\frac{d+1}{2B_{\mathrm{eff},k}+1}
\tag{13}
\]

gives the same explicit multiplier as #138 (57):

\[
M_{\mathrm{hit}}(B_{\mathrm{eff},k},\varepsilon')
=\sum_{d=0}^{\infty}(2d+1)^4
 e^{-\varepsilon'(d+1)/(2B_{\mathrm{eff},k}+1)}.
\tag{14}
\]

Thus the hit price at exponent `kappa_out` is (11) evaluated at
`kappa_out+epsilon'`, multiplied by (14). There is at most one root box
center at a site, so no hidden box-density or lattice-volume factor is
used.

For the original order-`n` polynomial-growing directions based at the
hit `x`, apply Cauchy's formula directly to each supported coefficient.
First set every direction to zero outside that coefficient's read links
in `X_Gamma`. Locality makes its ordered derivatives unchanged, and this
restriction ensures that the global complex perturbation remains inside
the common tube; a polynomial-growing direction on the entire torus
would not have that guarantee.
Every read link begins inside `X_Gamma`; its direction norm is at most
`t_k(1+diam X_Gamma)^q_k`. The `n` distinct complex variables have equal
radii `s_{0,k}/[2n t_k(1+diam X_Gamma)^q_k]`. Consequently

\[
\frac{\rho_{\mathrm{jet}}^n}{n!}
 |\mathrm{leftDerivs}_n\text{(coefficient)}|
\le \sup_{\mathcal T_k}|\text{coefficient}|
 \frac{(2n\rho_{\mathrm{jet}}t_k/s_{0,k})^n}{n!}
 (2B_{\mathrm{eff},k}+1)^{q_kn}
 \operatorname{cov}_{B_{\mathrm{eff},k}}(X_\Gamma)^{q_kn}.
\tag{15}
\]

Pay this last power with a **different** positive reserve
`epsilon_cov`, using

\[
N^{q_kn}\le\frac{(q_kn)!}{\varepsilon_{\mathrm{cov}}^{q_kn}}
 e^{\varepsilon_{\mathrm{cov}}N}.
\tag{16}
\]

The resulting hit jet bound is (11), evaluated at
`kappa_out+epsilon'+epsilon_cov`, multiplied by (14) and the sum over
the required derivative orders of the explicit factor in (15)--(16).
For the flat-normalized logarithm also multiply by two. The `n=0` factor
is one. This is precisely the factorial-weighted convention of #138
(64). The `max_{0<=n<=N_jet}` convention written in the existing #275
note has **no** `rho_jet^n/n!`; when using that convention, use the maximum
of the same factors with `rho_jet=1` and without `1/n!`.

There is no additional anchor-movement payment in this argument because
Cauchy was applied at the hit origin itself. The hit reserve and the
polynomial reserve cannot be reused for one another or for an extra
spatial decay claim.

## 5. Complete Gaussian source factor and the original Schur complement

This determinant correction comes with the entire inverse correction:

\[
\begin{aligned}
M_k^{-1}-(M_k^{[R_{0,k}]})^{-1}
&=\sum_{u=1}^{\infty}(-1)^u
 (M_k^{[R_{0,k}]})^{-1}
 \left[\Delta M_k^{>R_{0,k}}(M_k^{[R_{0,k}]})^{-1}\right]^u,\\
(C_kM_k)^{-1}-(C_kM_k^{[R_{0,k}]})^{-1}
&=\left[M_k^{-1}-(M_k^{[R_{0,k}]})^{-1}\right]C_k^{-1}.
\end{aligned}
\tag{17}
\]

The unskew rooted open-word price for (17) is bounded by

\[
\frac{81\tau_ks_ke^{2\kappa}}
     {1-a_{\mathrm{word},k}(\kappa)}
\frac{q_{\mathrm{bridge},k}(\kappa)}
     {1-q_{\mathrm{bridge},k}(\kappa)}.
\tag{18}
\]

To obtain termwise skew covariance coefficients, average each open word
with minus its transpose. One may conservatively use twice (18) for the
union of left- and right-rooted families. This avoids relying on an
unproved cancellation in an endpoint-union norm. The same real/complex
atom symmetry keeps all terms holomorphic and retains the original
12-component spin-color fibers.

With `R_k=C_k Q_{L_k}^T c_{L_k}^{-1}` as in #138, the exact difference
of complete Gaussian exponents is

\[
\begin{aligned}
&-\frac1{2L_k}\chi^{\mathsf T}R_k^{\mathsf T}
 \left[(C_kM_k)^{-1}-(C_kM_k^{[R_{0,k}]})^{-1}\right]R_k\chi\\
&\quad+L_k^{-1/2}\eta^{\mathsf T}
 \left[(C_kM_k)^{-1}-(C_kM_k^{[R_{0,k}]})^{-1}\right]R_k\chi\\
&\quad-\frac12\eta^{\mathsf T}
 \left[(C_kM_k)^{-1}-(C_kM_k^{[R_{0,k}]})^{-1}\right]\eta.
\end{aligned}
\tag{19}
\]

These are the retained coarse quadratic term, mixed source term, and
pure-fast source contact, with their original signs. In particular the
last line is negative in the exponent; the named contact `F_k` in #138
is inserted as `-F_k`. Multiplication by `R_k` introduces only read links
inside the endpoint cells already included in `Z_a`. The original
contact `c_{L_k}^{-1}` is unchanged. Bound (18), with the conservative
orientation factor just stated, times the original coefficient price

\[
d_{\mathrm{box},k}^{2}
\left(\frac{72}{L_k}h_k^2
      +\frac{12}{\sqrt{L_k}}h_k\rho_{\max}
      +\frac12\rho_{\max}^{2}\right)
\tag{20}
\]

controls all three lines together. To verify its coordinate price, the
two endpoint boxes contain at most `2 d_box,k` fast coordinates; the
coarse cells intersecting those boxes also have at most that many
retained coordinates. For each of the three supported coefficient
matrices, Cauchy--Schwarz on entries followed by the Frobenius/operator
norm inequality bounds the entry sum by `(2 d_box,k)^(3/2)` times its
operator norm. This is at most `d_box,k^2` times that norm because
`d_box,k>=8`. Use `||R_k||<=12` at each occurrence and retain the
prefactors `1/(2L_k)`, `L_k^(-1/2)`, and `1/2` from (19); these give
exactly (20), including for the skew-symmetrized two-endpoint matrices.
Applying Sections 3--4 with additional
reserves gives the corresponding hit and ordered-jet prices. Exponentiate
the **complete** Grassmann quadratic (19); this retains every resulting
source degree and repeated-insertion contact. Taking only the determinant
or only the mixed source would not be an exact replacement of the
physical block.

For the original non-Gaussian interaction, the same identity is retained
coefficientwise by Gaussian differential evaluation of the complete
`exp(-W_k)`, retaining the full covariance `(C_k M_k)^(-1)` and the full
conditional source shift, including their tails, inside that evaluation.
There is no replacement of this covariance or shift by the truncated
reference when acting on `W_k`. It does not bound that interaction's
connected logarithm.
Every generated vertex and the conditional gauge law still have to be
controlled by their actual activity estimates.

## 6. Why the supported smallness regime is nonempty

This is a one-level existence calculation for the decomposition
parameters, not an all-depth RG assertion. All constants in (8) are
those of the given level. Increase the allowed paired cutoff and choose
an integer `r` with

\[
R_{0,k}=r,\qquad B_{\mathrm{eff},k}=4r^2,
\qquad s_k=r,\qquad w_k=r^2.
\tag{21}
\]

Keep the original `tau_k` and `rho_{0,k}` bounds, which do not grow with
this cutoff. Require the original accretivity cutoff condition (32),
`r>=4L_k`, `r^2>=kappa/alpha_k`, and

\[
\begin{aligned}
r&\ge\frac{\log 324+\kappa}{-\log\rho_{0,k}},\\
r^9&\ge
6912\,\tau_kM_{D,k}e^{3\kappa}\,18!
       \left(\frac8{\alpha_k}\right)^{18}.
\end{aligned}
\tag{22}
\]

The first inequality gives `a_word<=1/4`. Substituting (21) into (8)
and using `1/(1-a_word)<=4/3` gives

\[
q_{\mathrm{bridge},k}(\kappa)
\le1728\,\tau_kM_{D,k}e^{3\kappa}
      r^9e^{-\alpha_kr/4}.
\tag{23}
\]

The positive 18th term of the exponential series gives

\[
e^{\alpha_kr/8}\ge\frac{(\alpha_kr/8)^{18}}{18!},
\qquad
r^9e^{-\alpha_kr/4}
\le18!\left(\frac8{\alpha_k}\right)^{18}r^{-9}.
\tag{24}
\]

Thus (22)--(24) give `q_bridge<=1/4`. All thresholds are finite and
independent of the torus periods. If there is no long-range atom, the
tail is identically zero and the bridge condition is unnecessary.

The constants can be large. More importantly, keeping `R0` fixed while
letting `B_eff` grow without bound is not justified by this construction:
the bridge price contains `(2w_k)^4 s_k`. Equation (21) supplies one
simultaneous choice. To use a prescribed RG cover radius, its available
size and reserve must accommodate the chosen grouping, or (8) must be
verified directly on that prescribed radius.
If a lifted coarse cover is required, choose `r` to be a sufficiently
large multiple of the original odd `L_k`; then `B_{eff,k}/L_k` is an
integer. The preceding thresholds and proof are unchanged.

## 7. Precisely what this supplies to the regular-body theorem

The exact Gaussian logarithm is the finite-range reference logarithm plus
(3). Its flat-normalized version is the difference at `U` and `1` of
that identity. The source factor is exactly (19), not a projection onto
the Gaussian body. These calculations supply a supported long-range
correction in the original operator class with actual gauge-read
supports and no lattice-volume loss.

Applying the companion finite-range regular-body theorem to the
reference also requires that `M_k^[R0]` satisfy every invoked `H-02`
hypothesis. This is a separate admission check: #138's paired skew and
atomwise quaternionic reality do not by themselves imply that a cutoff
retains `Gamma_5`-Hermiticity or endpoint gauge covariance from the full
sum. Those cutoff-stable symmetries must be supplied before making that
application. The supported tail calculation above does not assume this
additional reference admission.

This does **not** assign the tail an automatic `g_k^3` price. To use the
existing regular `EBound` allowance, one must do one of the following
on the prescribed same-level domain:

1. Verify that (11), multiplied by the flat-normalization factor, the
   hit multiplier, and the required jet factors, is below the allocated
   part of `g_k^{11/5}`; also pay (18)--(20) for complete sources.
2. Apply the source's local vacuum/curvature extraction to these actual
   supported coefficients, prove the requisite full-box or affine
   Hessian remainder bounds, and route **all** extracted terms to the
   same coupling and vacuum coordinates.

Neither a global Neumann ratio nor the operator gap proves either
alternative. The required interacting conditional gauge chart,
non-Gaussian cumulant budget, rough-field restoration, common Ward mass,
and next-input closure remain open. There is no new C15/C17 or physical
continuum claim and no score change from this supplement alone.

## 8. Three algebra corrections in the finite-range note

The companion note is corrected without changing its conditional
finite-range scope.

First, for its `c_k=2 M_max,k^2/gamma_k`, the exact computation is

\[
1-\frac{2\gamma_k}{c_k}+\frac{M_{\max,k}^2}{c_k^2}
=1-\frac{\gamma_k^2}{M_{\max,k}^2}
 +\frac{\gamma_k^2}{4M_{\max,k}^2}
=1-\frac{3\gamma_k^2}{4M_{\max,k}^2}
\le1-\frac{\gamma_k^2}{4M_{\max,k}^2}.
\tag{25}
\]

Its stated weaker contraction constant remains valid. Second, the
unnecessary intermediate upper bound `C_body g_k log^q` cannot be
smaller than `g_k^{11/5}/4` at arbitrarily small `g_k`. The valid
comparison is the one already used by its proof:

\[
\frac{C_{\mathrm{body}}g_k^3(1+|\log g_k|)^q}
     {g_k^{11/5}}
=C_{\mathrm{body}}g_k^{4/5}(1+|\log g_k|)^q.
\tag{26}
\]

Third, `exp((log log beta)^2)` exceeds every fixed power of `log beta`
eventually. The alternative monitor is nonetheless compatible with the
cubic allowance by retaining it explicitly. Write `t=|log g_k|` for
this scalar calculation only, so `log log hat_beta_k=log(2t)` under the
companion note's `g_k=hat_beta_k^{-1/2}`. For `t>=28800`, the elementary
maximum of `(log x)/x^{1/4}` gives

\[
3[\log(2t)]^2\le48\sqrt{2t}\le\frac25t,
\qquad
g_k^{4/5}\exp\{3[\log\log\hat\beta_k]^2\}
\le e^{-2t/5}.
\tag{27}
\]

Thus `t>=max{28800,(5/2)max{log(4 C_body),0}}` is an explicit sufficient
monitor threshold for `C_body g_k^{4/5} M_k^3<=1/4`, in addition to the
other small-field and activity thresholds. It proves no fixed-polylog
bound and changes no physical Wilson coupling normalization.

## 9. Verification and handoff

The analytic identities, the rooted/hit distinction, and every reserve
are explicit above. The finite replay accompanying this supplement
checks noncommuting determinant/Pfaffian identities, the retained
quadratic/mixed/pure-fast source coefficients, and the revised algebra.
It is a finite check, not verification of the actual all-depth physical
atom budgets. No new Lean theorem is claimed. The next computation is
the actual supported tail invoice on the prescribed interacting
operator, followed by the same-law marked gauge integration.
