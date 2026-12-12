# The complete Gaussian comparator for the separated chiral pair

Issue [305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305); adjoint overlap, existing D05. Input main: `1617836c3360bdd26a4ec40f516f9c2bcb6b3332`. Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro, `/root/overlap_construction`. Date: 9 December 2026, Asia/Shanghai.

The original massless measure has a strictly positive, separated, contact-fixed four-gluino coefficient whose **complete Gaussian prediction is exactly zero**. Its Gaussian prediction is determined by the actual elementary two-source coefficients before examining the four-source coefficient. This proves a non-Gaussian finite-regulator witness for each sufficiently fine lattice. The previously proved positive chiral pair supplies its value; the new result is the complete matched-data Wick comparison and its validity through every vacuum-zero stratum and every positive gauge-source tilt.

The physical continuum limit and a nonzero limiting lower margin remain open. The result supplies a bounded part of D05; it does not complete D05.

## 1. One fixed local contact prescription and separated physical supports

Use the full original half-overlap operator `D`, charge form `C`, positive exponent `lambda^T C D lambda/2`, signed Berezin orientation, original gauge measure `d mu_beta`, and massless denominator `Z_0`. Both Weyl spinors, all three adjoint colors, every lattice site and every admitted gauge component remain integration variables. The exact assumptions and global orientation are in [measure_and_chiral.md](../../overlap_adjoint_20261205/measure_and_chiral.md). The original temporal spin structure is antiperiodic.

In the following observable, `a,b` are the two indices of either one of the original Weyl spinors, and `A` is the original adjoint color index. Thus `C_ab` is the corresponding block of the original charge form. Choose the same chirality in both bilinears. For the two physical profiles `f,g`, use any fixed nonnegative smooth functions on the unit thermal torus, each positive on a nonempty open set, with disjoint closed supports. The profiles and their supports are fixed before the cutoff and coupling. Their samples are `f(x/N),g(x/N)` on the existing family `N=32*3^j`.

The two smeared insertions are exactly

\[
\sum_x f(x/N)\left[\frac12\sum_{A=1}^3
                 \lambda_a^A(x)C_{ab}\lambda_b^A(x)-3\right],
\qquad
\sum_y g(y/N)\left[\frac12\sum_{B=1}^3
                 \lambda_c^B(y)C_{cd}\lambda_d^B(y)-3\right].
\tag{1}
\]

Repeated Weyl indices are summed in the original charge-form contraction. No contact is selected by fitting the measured four-point value. The number three is fixed by the original three color lines: at `D=1`, each charge-contracted Weyl pair has expectation one in either chirality. This is the same centered source used in [reflected_chiral_powers.md](../../overlap_adjoint_20261205/reflected_chiral_powers.md) and [chiral_bilinear_separation_law.md](../../overlap_adjoint_20261205/chiral_bilinear_separation_law.md). At disjoint supports the coefficient of `t u` in their source of strength `t f+u g` is the ordinary product (1). The same-line repeated-source convention makes no additional contribution because `f(x/N)g(x/N)=0` at every site.

All finite-cutoff statements below concern exactly this existing source normalization. Multiplication of each insertion by any prescribed nonzero finite real normalization multiplies the actual excess by their product and leaves the zero Gaussian prediction zero. No continuum multiplicative renormalization is selected here.

## 2. The complete same-Weyl two-source data are fixed before the comparator

On an invertible field the original circle and chiral Hermiticity identities give

\[
\begin{aligned}
D+D^\dagger&=2D^\dagger D,\qquad
D^\dagger=\mathrm{chir}\,D\,\mathrm{chir},\\
D^{-1}+\mathrm{chir}\,D^{-1}\mathrm{chir}&=2\,1.
\end{aligned}
\tag{2}
\]

For the two indices of the same original Weyl spinor, both grading factors in the last line have the same sign. Thus its full same-Weyl block is the identity, including every site and color entry. Positive-exponent completion of the square fixes the ordered two-field covariance as `-D^{-1} C^{-1}`. Consequently

\[
\frac{\int\lambda_a^A(x)\lambda_b^B(y)
                  e^{\lambda^TCD\lambda/2}\,d\lambda}
     {\operatorname{Pf}(CD)}
=-(C^{-1})_{ab}\,\delta^{AB}\delta_{xy}
\quad\hbox{on every invertible field}.
\tag{3}
\]

This is a pointwise background identity. It is stronger than a vanishing colored expectation obtained by averaging gauge orbits.

At a singular field, the quaternionic symmetry makes each Weyl nullity even, and the original untwisted index is divisible by four. A nonempty kernel therefore has at least four complex coordinates: nullity two would have chiral nullities `(2,0)` or `(0,2)` and violate that divisibility. Equal chiral nullities at index zero are at least `(2,2)`. These precise original-field hypotheses are established in [full_source_legendre_axial_dec07.md, section 1](../../overlap_adjoint_20261205/full_source_legendre_axial_dec07.md).

The raw two-source coefficient is a complementary Pfaffian deleting two coordinates. Its skew matrix has rank at most `12*N^4-4`; a complementary matrix of size `12*N^4-2` is therefore singular, so that Pfaffian vanishes. The vacuum Pfaffian also vanishes. Multiplying (3) by the vacuum gives the following identity on **every** admitted field, with no fixed-field division:

\[
\int\lambda_a^A(x)\lambda_b^B(y)
                  e^{\lambda^TCD\lambda/2}\,d\lambda
=-(C^{-1})_{ab}\,\delta^{AB}\delta_{xy}\,
                 \operatorname{Pf}(CD).
\tag{4}
\]

Integrate (4) against the full original gauge measure and divide once by its actual `Z_0>0`. The complete same-Weyl two-source data are

\[
\left\langle\lambda_a^A(x)\lambda_b^B(y)\right\rangle_0
=-(C^{-1})_{ab}\,\delta^{AB}\delta_{xy}.
\tag{5}
\]

The same proof holds with every bounded gauge-source insertion before integration. In particular, any positive real bounded exponential gauge tilt in the original complete source functional leaves (5) unchanged after its own actual scalar normalization. A parallel transport inserted between the two color indices multiplies both sides of (4) by that transport; every separated entry remains zero before gauge averaging. At coincident endpoints the transported contact retains the transport matrix. The local prescription (1) uses the identity color contraction.

For a single color the fixed contact evaluates to

\[
\frac12 C_{ab}\left[-(C^{-1})_{ab}\right]
=-\frac12\operatorname{Tr}(C^T C^{-1})
=\frac12\operatorname{Tr}(1_2)=1.
\tag{6}
\]

Summing the three colors gives exactly three in (1), in either chirality. The one-point expectation of each centered insertion in (1) is zero.

## 3. Every Gaussian with the matched two-point data gives zero

A normalized even fermionic Gaussian, also called a quasifree functional, has every ordered four-field coefficient equal to the signed sum of the three pairings of its two-field coefficients. Its opposite-Weyl and bosonic covariance may be arbitrary here. They do not enter a four-field coefficient containing only the chosen Weyl spinor.

For distinct sites in the two separated supports, the full Wick expression is

\[
\begin{aligned}
&\left\langle\lambda_a^A(x)\lambda_b^A(x)
             \lambda_c^B(y)\lambda_d^B(y)\right\rangle_{\rm Wick}\\
={}&\left\langle\lambda_a^A(x)\lambda_b^A(x)\right\rangle_0
    \left\langle\lambda_c^B(y)\lambda_d^B(y)\right\rangle_0\\
&-\left\langle\lambda_a^A(x)\lambda_c^B(y)\right\rangle_0
    \left\langle\lambda_b^A(x)\lambda_d^B(y)\right\rangle_0\\
&+\left\langle\lambda_a^A(x)\lambda_d^B(y)\right\rangle_0
    \left\langle\lambda_b^A(x)\lambda_c^B(y)\right\rangle_0.
\end{aligned}
\tag{7}
\]

Both cross-site pairings are zero by (5). Contracting the first pairing with the two original charge forms and color traces gives `3*3=9` by (6). Including the already fixed local subtractions gives at every distinct site pair

\[
\begin{aligned}
&\left\langle
 \left[\frac12\lambda_a^A(x)C_{ab}\lambda_b^A(x)-3\right]
 \left[\frac12\lambda_c^B(y)C_{cd}\lambda_d^B(y)-3\right]
 \right\rangle_{\rm Wick}\\
&\hspace{30mm}=9-3\cdot3-3\cdot3+9=0.
\end{aligned}
\tag{8}
\]

The color indices in (8) are summed as in (1). After multiplication by the fixed profiles and the complete site sums, (8) remains exactly zero. This calculation excludes every quasifree hierarchy with the independently fixed data (5), including one with arbitrary mixed-chirality two-point coefficients. It uses all three Wick pairings. A nonzero connected correlator of arbitrary composites would not suffice; equation (8) is the complete comparator for this particular composite prescription.

## 4. The original full integral gives a strictly positive excess

The centered-source law in [chiral_bilinear_separation_law.md, equation (1)](../../overlap_adjoint_20261205/chiral_bilinear_separation_law.md) evaluates the actual product (1). It retains the undivided source polynomial on all link fields. Only fields with exactly four zero modes, all of the selected chirality, contribute. Invertible fields give the centered coefficient zero; a kernel with the other chirality cannot be saturated by these insertions; more than four zero coordinates require more than four fields.

The actual value, and hence the exact Wick excess, is the full original integral

\[
\boxed{
\begin{aligned}
\frac1{Z_0}\int d\mu_\beta\int d\lambda\,
 e^{\lambda^TCD\lambda/2}
 \sum_{x,y}f(x/N)g(y/N)
 &\left[\frac12\lambda_a^A(x)C_{ab}\lambda_b^A(x)-3\right]\\
 {}\times&\left[\frac12\lambda_c^B(y)C_{cd}\lambda_d^B(y)-3\right]
 >0 .
\end{aligned}}
\tag{9}
\]

The original color sums and Weyl-index contractions are those of (1). This expression keeps every original integration coordinate and every admitted gauge component, including the components where the vacuum Pfaffian vanishes.

The existing source theorem used here has a precise statement: for these nonnegative profiles, the **full inner Berezin integral in (9)** is nonnegative at every admitted link field, is zero unless the selected chirality has precisely four zero modes and the other chirality has none, and is strictly positive on an open link neighborhood of one fixed smooth thermal charge-one seed at every sufficiently fine cutoff. These are the pointwise sign, exact saturation and fixed-profile strict-positivity statements in [chiral_bilinear_separation_law.md, equation (1) and the lower-bound proof after equation (3)](../../overlap_adjoint_20261205/chiral_bilinear_separation_law.md). They are imported at their original scope and with their original contact prescription.

The fixed-profile part is substantive: the seed in [thermal_charge_one.md](../../overlap_adjoint_20261205/thermal_charge_one.md) is chosen once, and each nonnegative profile is positive on an open physical region. The already proved unique-continuation and [smooth lattice spectral comparison](../../overlap_adjoint_20261205/smooth_thermal_singular_values.md) show that the same complete four-source coefficient is strictly positive at all sufficiently fine samples of that seed. Its positive gauge collar, exact four-mode nullity and gap above those modes persist on a link neighborhood. This proves strict positivity for the fixed separated profiles, rather than profiles adapted to each cutoff or to a sampled gauge field.

Take a sufficiently small closed link-coordinate ball inside that strict neighborhood. The full inner Berezin integral in (9) is continuous on that ball and has a positive minimum, and the original gauge measure of the ball is positive. Thus a direct lower bound, using only the complete source polynomial, is

\[
\begin{aligned}
\text{the value in (9)}\ \ge{}
\frac{\mu_\beta(\text{ball})}{Z_0}
\inf_{U\in\text{ball}}\Bigg\{
 \int d\lambda\,e^{\lambda^TCD(U)\lambda/2}
 \sum_{x,y}f(x/N)g(y/N)
 &\left[\frac12\lambda_a^A(x)C_{ab}\lambda_b^A(x)-3\right]\\
 {}\times&\left[\frac12\lambda_c^B(y)C_{cd}\lambda_d^B(y)-3\right]
 \Bigg\}>0.
\end{aligned}
\tag{10}
\]

All other fields contribute nonnegatively by the cited pointwise theorem. A positive bounded exponential gauge tilt preserves the positivity of this ball and the pointwise signs. Its two-source data remain (5), so the same comparator theorem holds with that tilt and its actual scalar denominator. Reflection of one spatial coordinate yields the other chirality.

The new comparison cannot be represented as an ordinary covariance average over the massless vacuum gauge probability: the contributing charged fields have identically zero vacuum Pfaffian. Their full four-source coefficient in (9) remains nonzero. Removing those source-saturated terms would make the result vanish and would change the original hierarchy.

## 5. Exact verification and the unresolved continuum estimate

[check_separated_wick_excess.py](check_separated_wick_excess.py) evaluates complementary Pfaffians in the fixed full orientation of two complete four-spin, three-color site blocks. Its rational complete matrices satisfy the half-overlap circle, chiral Hermiticity, quaternionic symmetry and Majorana skewness. It checks the full two-source kernel on invertible, pure positive quartet, pure negative quartet, paired index-zero and eight-zero-mode strata. It computes both chirality contacts, every cross contraction of the two color-singlet bilinears and the complete Gaussian prediction in three strictly positive mixtures. The singular source coefficients are included before scalar normalization. These are exact finite algebra fixtures, rather than samples from the actual gauge ensemble.

A separate Gaussian negative control has nonzero connected composite coefficient `-2/15`, while its complete Wick excess is zero. It rejects the invalid inference from a connected composite alone. The source manifest pins the existing analytic inputs separately from this finite verification.

The original bulk-pressure bound in [chiral_bilinear_separation_law.md, equation (3)](../../overlap_adjoint_20261205/chiral_bilinear_separation_law.md) allows a logarithmic error bounded by its stated fixed profile constant times `N^4*beta^(-1/40)` on its declared running family. That permitted error grows without bound there. It supplies no positive cutoff-independent lower margin in the multiplicatively renormalized physical units. Equations (9)--(10) therefore establish only the finite-regulator non-Gaussian witness and its complete fixed comparator. A common continuum limit, an independently fixed interacting coupling and composite renormalization, and a strictly positive limiting excess remain required by the unchanged D05 acceptance. No canonical score is changed by this proof file.

Signed: ChatGPT GPT-6 Astra Pro, `/root/overlap_construction`; human operator Li Botao. The separately attributed review is internal AI review, not external human refereeing or formal verification.
