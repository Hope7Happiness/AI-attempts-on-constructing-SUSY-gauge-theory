# The complete Wilson Ward numerator: a uniform signed tail estimate

This is a bounded exposition of an existing theorem from PR #298, not a new
research claim. Original proof: Li Botao, human operator; OpenAI Codex,
[ward_center_thermal_floor.md][original], at
`5b280a7522d09b9f39f7d65ea749d594f52a1c53`, Git blob
`27e3cebade3350c1ed2adcc3332fa256d20f313c`. The original file does not specify
a model version. Its earlier [separate Codex review][earlier-review] accepts
the signed tail argument in its final section. The complete-row constant
comes from the same author's [negative_mass_bulk.md][rows].

Scoped exposition and exact replay: OpenAI ChatGPT, GPT-6 Astra Pro,
`/root/wilson_mass_response`, under Li Botao, 12 December 2026, Asia/Shanghai.
Scientific/scoring input main: `19e99ef91ceb4c2da27f43aa6b0e724a0cf89a09`.
Task `B08-wilson`, Issue #15; unchanged atomic criterion B08.3.3. Fields,
sources and normalization are retained. Scores require a separate assessment.

## 1. Exact physical statement and units

Keep the [original Ward condition][condition], the complete compact SU(2)
Wilson gauge law and one adjoint Wilson–Majorana field. Gauge links and
spatial gluinos are periodic; temporal gluinos are antiperiodic. The
[accepted common-family manifest][family] fixes

\[
3\mid N,\quad N\ge36,\quad t=N/3,\quad
g_N^2=1/\log N,\quad\beta=4\log N,\quad |m|\le1/2592.
\tag{1}
\]

Write `V=N^4`. Hats denote original unnormalized complete row integrals,
`hat s_i=Z_m s_i`, and likewise for the mixing and mass rows. Retain

\[
P=\widehat s_2\widehat\tau_1-\widehat s_1\widehat\tau_2,
\qquad
\widehat\delta=\widehat c_1\widehat\tau_2-\widehat c_2\widehat\tau_1.
\tag{2}
\]

Every product uses two independent complete integrations. All four clover
leaves, both original readouts, every current term, the spatial sum and
clocks `t-1,t,t+1` remain. The fitted mass is `P/hat delta` where defined;
the required physical residual is `N P/hat delta`. No extra `N` or `g`
factor occurs between (2) divided by `Z_m^2` and the signed thermal units.

Let `E` be the sum of all original deficits `1-tr(U_p)/2`. Use the source
multiplier `Phi(E/V)` in `[0,1]`, equal to one for `E/V<=3/2` and zero
for `E/V>=31/20`. Insert it separately into each one-history row. Call the
resulting raw determinants `P_Phi` and `hat delta_Phi`. Their denominator
remains the original `Z_m`.

**Existing theorem.** Uniformly on (1),

\[
\boxed{\frac{|P-P_\Phi|}{Z_m^2}<2^{-3N^4/2},\qquad
\frac{|\widehat\delta-\widehat\delta_\Phi|}{Z_m^2}<2^{-3N^4/2}.}
\tag{3}
\]

At `N=36` the right side is exactly `2^(-2519424)`. The identities

\[
P=P_\Phi+(P-P_\Phi),\qquad
\widehat\delta=\widehat\delta_\Phi+
(\widehat\delta-\widehat\delta_\Phi)
\tag{4}
\]

retain the complete quantities. The complementary contributions are
estimated, not deleted. No restricted vacuum denominator, deleted field,
source or kernel stratum is used. Equation (3) gives no numerator sign,
nonzero Ward denominator at a chosen mass, or small mass quotient.

## 2. Full signed vacuum floor

Use the source constants `a=1/2592`, `b=4-a`. The spatial one-particle
matrix is `B_m=(4+m)I-H`, where `H` is half the sum of the six directed
covariant spatial shifts on all `6N^3` one-particle modes. It is Hermitian
with norm at most three. The [original full Fock density][normalization]
is a mass-independent congruence of `det B_m Gamma(B_m^(-1))`, where
`Gamma` is the full Fock action. All occupation sectors remain.

For `M>m>-1`, the density ratio on an occupation vector is the product of
`(b_i+m)/(b_i+M)` over its unoccupied modes; `b_i` are the eigenvalues of
`B_0`. These factors lie in `(0,1]`, so the minimum uses every mode and
equals `det B_m/det B_M`. Since `det B_M<=(M+7)^(6N^3)`, the original
transfer congruence, eigenvalue comparison and full thermal trace give

\[
Z_m\ge
\left[\frac{\min_U\det B_m(U)}{(M+7)^{6N^3}}\right]^N Z_M.
\]

The full normalized Pfaffian has leading mass coefficient one before
gauge integration. Hence

\[
\lim_{M\to\infty}\frac{Z_M}{(M+7)^{6V}}=Z_{\rm g},\qquad
Z_m\ge(\min_U\det B_m(U))^N Z_{\rm g}.
\tag{5}
\]

`Z_g` is the same pure-gauge partition and Haar normalization. This uses
eigenvalues of positive transfers, not an order assertion for noncommuting
powers or a positive negative-mass Pfaffian at each field.

Expand `log det B_m` about `(4+m)I`; it converges because `4+m>3`. Every
closed walk in `Tr H^j` has positive hopping weight. Its real unitary-
holonomy trace is no larger than its value at identity links. Every
nonconstant logarithm coefficient is negative. Thus

\[
\min_U\det B_m(U)=\det B_m(I),\qquad
Z_m\ge[\det B_m(I)]^N Z_{\rm g}>0.
\tag{6}
\]

At identity links the symbol of `H` is the sum of three spatial cosines.
Its first and third normalized moments vanish. The second and fourth are

\[
3\frac12=\frac32,\qquad
3\frac38+6\cdot3\left(\frac12\right)^2=\frac{45}{8}.
\tag{7}
\]

No path of these lengths winds at an admitted period. Bounding the
remaining convergent terms with `||H||<=3` gives

\[
\frac{\log\det B_m(I)}{6N^3}
\ge\log b-\frac3{4b^2}-\frac{45}{32b^4(1-3/b)}.
\tag{8}
\]

At positive mass `a`, let `p_a(U)` be the original positive oriented
Pfaffian. The complete Wilson matrix satisfies

\[
\frac{\operatorname{Tr}(D_a^*D_a)}{12V}=(4+a)^2+4,
\qquad p_a(U)\le[(4+a)^2+4]^{3V}.
\tag{9}
\]

The diagonal and eight directed neighboring-site blocks are disjoint;
each directed spin factor has half the spin rank. The second inequality
is the arithmetic-geometric mean of all squared singular values. Therefore

\[
\frac{p_a(U)Z_{\rm g}}{Z_m}
\le\left\{
\left[\frac{(4+a)^2+4}{b^2}\right]^3
\exp\!\left[6\left(\frac3{4b^2}
+\frac{45}{32b^4(1-3/b)}\right)\right]
\right\}^{V}.
\tag{10}
\]

## 3. Pure-gauge temporal tilt with its constant

This is the needed case of [the original temporal-convolution bound][tilt],
equations (3)–(4). For a chosen time axis the Wilson convolution on one
spatial link has kernel `exp[-beta(1-tr(U)/2)]`. On a representation of
dimension `d>=1` its eigenvalue is

\[
2e^{-\beta}\frac{I_d(\beta)}{\beta},
\]

where `I_d` is the modified Bessel function in that source. This follows
by integrating the normalized SU(2) character against Haar and using
`I_(d-1)-I_(d+1)=2d I_d/beta`.

The ratio `I_(d+1)(beta)/I_d(beta)` is nondecreasing in beta. Indeed
`I_d(beta)/beta^d` is a positive constant times

\[
\int_{-1}^{1}e^{\beta x}(1-x^2)^{d-1/2}\,dx.
\]

Its logarithmic derivative is the mean of `x`, whose derivative is its
variance in this positive normalized integral. The Bessel derivative
identity identifies that logarithmic derivative with `I_(d+1)/I_d`.
Consequently, on reducing beta to beta', with `0<beta'<beta`, the ratio
of relative convolution eigenvalues in dimensions `d+1` and `d` is at
most one. The maximal relative eigenvalue is at `d=1`.

Put `s=beta-beta'`. The maximal multiplier is the source constant

\[
c_\beta(s)=e^s\frac{I_1(\beta-s)/(\beta-s)}{I_1(\beta)/\beta}
=\frac{\int_0^2e^{-(\beta-s)y}\sqrt{y(2-y)}\,dy}
       {\int_0^2e^{-\beta y}\sqrt{y(2-y)}\,dy}
\le\left(\frac{\beta}{\beta-s}\right)^{3/2}.
\tag{11}
\]

Substitute `z=(beta-s)y/beta` in the numerator. Its interval is shortened
and its remaining square-root factor is no larger than the denominator's;
the prefactor is exactly the power `3/2` in (11).

There are `3N^3` temporal link kernels per slab. Tensoring these positive
relative multipliers, applying the same spatial-weight congruence and
comparing eigenvalues in the full physical pure-gauge thermal trace gives
the partition-ratio bound `c_beta(s)^(3V)`. Thus, if `E_i` is the sum of
all deficits in the three face orientations containing axis `i`,

\[
\mathbb E_{\rm g}e^{2\beta E_i/3}\le3^{9V/2}.
\tag{12}
\]

The same argument applies in each axis of the pure-gauge law. No fermionic
seam is rotated. Since `sum_i E_i=2E`, Hölder and Markov give

\[
\mathbb E_{\rm g}e^{\beta E/3}
\le\prod_i(\mathbb E_{\rm g}e^{2\beta E_i/3})^{1/4}
\le3^{9V/2},\qquad
\Pr_{\rm g}(E\ge3V/2)\le3^{9V/2}N^{-2V}.
\tag{13}
\]

## 4. Complete rows and two independent histories

Let `W` be the original nonnegative Hermitian Wilson part. On the cap,

\[
D_a^*D_a-D_m^*D_m=(a-m)(2W+a+m)\ge0.
\tag{14}
\]

Every singular value of `D_a` is at least `a`. The inverse-free
complementary-Pfaffian bound and paired singular-value comparison bound
every complete unit `2j`-row coefficient at mass `m` by `a^(-j)p_a`.
This is an estimate of the original Berezin insertion on every background,
including kernels, not an inverse formula with zero modes excluded.

The full clover has operator norm at most one and color-row norm at most
two in the original `-i sigma_i/2` convention. Six original planes and
unitary Clifford factors give row norm at most twelve. The two original
spinor readouts have at most sixteen unit-bounded contraction coefficients;
the centered difference has total absolute weight one. After the full
spatial sum the [original complete-row bound][rows] is

\[
16\cdot12^2N^3=2304N^3
\tag{15}
\]

times the unit single-pair cofactor bound. This applies to the original
supercurrent, mixing-current and mass rows in (2). No cubic Ward defect
is dropped: the numerator is estimated directly in its original current-
row form, without replacing its equivalent defect representation.

An unrestricted or `Phi`-weighted row has absolute integral at most

\[
\frac{2304N^3}{a}\frac{Z_a}{Z_m}
\le\frac{2304N^3}{a}
\left(\frac{1+a}{1-a}\right)^{6V}
\tag{16}
\]

in original signed units. The last inequality is the complete Fock mass
comparison. Its complementary row is bounded using (10) and (13), since
`1-Phi` is at most the indicator of `E>=3V/2`. Telescoping each of the
two products in (2) gives four terms. Each has one tail row and one
unrestricted or retained row, integrated independently. Therefore

\[
\begin{aligned}
\frac{|P-P_\Phi|}{Z_m^2}\le{}&4\left(\frac{2304N^3}{a}\right)^2\\
&\times\left\{
\left[\frac{(4+a)^2+4}{b^2}\right]^3
\exp\!\left[6\left(\frac3{4b^2}
+\frac{45}{32b^4(1-3/b)}\right)\right]
\frac{3^{9/2}}{N^2}
\left(\frac{1+a}{1-a}\right)^6
\right\}^{V}.
\end{aligned}
\tag{17}
\]

The same bound holds for `hat delta-hat delta_Phi`. No one-background
product mean replaces a product of independent integrals.

## 5. Exact margin at every required cutoff

For the rational check write `x` for the positive exponent displayed in
the braces of (17). It satisfies `0<x<128`, and

\[
e^x\le(1-x/128)^{-128},
\]

because `-log(1-u)>=u` for `0<=u<1`. At `N=36` exact rational arithmetic
gives

\[
\left\{
\left[\frac{(4+a)^2+4}{b^2}\right]^3
(1-x/128)^{-128}
\left(\frac{1+a}{1-a}\right)^6\frac1{36^2}
\right\}^{10}3^{45}<2^{-16}.
\tag{18}
\]

The factor decreases at larger `N`. The prefactor in (17) obeys

\[
\left(\frac{2\cdot2304}{a}\right)^2<2^{48},\qquad
N^6\le2^{6N},\qquad48+6N<N^4/10\quad(N\ge36).
\tag{19}
\]

For the last inequality, `N^4-60N-480` equals `1676976` at 36 and its
integer increment is `4N^3+6N^2+4N-59>0`. Combining (17)–(19) gives

\[
\frac{|P-P_\Phi|}{Z_m^2}
<2^{V/10}2^{-8V/5}=2^{-3V/2},
\]

and the identical denominator estimate. This proves (3), including its
first cutoff, without an unspecified finite prefix.

## 6. Remaining sign and reproducibility

The complete original lower-side numerator has an unconditional precision
bound for its large-action contribution. A negative retained equilibrium
value with magnitude greater than (3) would transfer to the full numerator
at the same mass, coupling and clock. That value has not been proved.
Equation (3) neither selects an admissible tuned mass nor establishes a
nonzero Ward determinant or the limit `N P/hat delta -> 0`.

This is distinct from B08.3.6's credited positive-current normalization
and local transport moments. It concerns the original signed two-history
determinant and its complementary integral. The separate scope reviews
propose only B08.3.3 default partial. B08.3.5, B08.4, B08.5 and the full
interacting construction retain their missing hypotheses.

The [focused checker](check_signed_numerator_tail_20261212.py) verifies
(18)–(19), the exact spatial walk moments, source coefficient and full
determinant telescoping. Its [receipt](signed_numerator_tail_20261212_checks.json)
records the proof and checker hashes. These finite checks do not evaluate
the interacting Haar integral or determine its sign.

[original]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5b280a7522d09b9f39f7d65ea749d594f52a1c53/n1/research/wilson_compact_ward_root/ward_center_thermal_floor.md
[earlier-review]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5b280a7522d09b9f39f7d65ea749d594f52a1c53/n1/research/wilson_compact_ward_root/ward_sampling_moment_review.md
[rows]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5b280a7522d09b9f39f7d65ea749d594f52a1c53/n1/research/wilson_compact_ward_root/negative_mass_bulk.md
[condition]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/437bce05fdfb2d49052d14d78b1ffa0555028145/n1/research/team_20261124/b08/README.md
[family]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/9942eea8a4cdf52620a997b54ae41ccb4e47ddd1/n1/research/cliff40_20261126/15/b08_bv_current_defect_20261201/construction_manifest.json
[normalization]: ../stage45_curved_20261124/mass/wilson_mass_normalization.md
[tilt]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/temporal_plaquette_transfer.md
