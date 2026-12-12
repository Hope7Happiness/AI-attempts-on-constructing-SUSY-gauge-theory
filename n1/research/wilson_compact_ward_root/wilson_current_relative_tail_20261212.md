# The complete Wilson Ward complement in the original current units

Human operator: Li Botao. Derivation: GPT-6 Astra Pro,
`/root/wilson_mass_response`, 12 December 2026, America/Los_Angeles.
Task `B08-wilson`, Issue #15, with the physical-source interface of Issue #270.
Scientific input main: `b6890d80f0ae15e2ecb77a7dd2d9c30a6d74a8b4`.

This composes the already accepted complete-current normalization with the
sharp complement estimate maintained in PR #512. The new conclusion measures
the complement in the actual positive current units used by B08.3.6. It does
not establish the sign of the retained Ward mean or an admissible mass.

## 1. Original family, sources and claim

Keep the original compact SU(2) Wilson gauge law, one adjoint Majorana field,
periodic gauge and spatial spin variables, antiperiodic temporal spin and the
complete oriented Haar/Berezin normalization. The common family is

\[
3\mid N,\qquad N\ge36,\qquad t=N/3,\qquad
|m|\le1/2592,\qquad g_N^2=1/\log N,\qquad\beta=4\log N.
\tag{1}
\]

Use the existing `V=N^4`, partition `Z_N`, raw original rows
`hat s_i=Z_N s_i`, and the corresponding mixing and mass rows. As in the
[original Ward condition][condition],

\[
P=\widehat s_2\widehat\tau_1-\widehat s_1\widehat\tau_2,
\qquad
\widehat\delta=\widehat c_1\widehat\tau_2-
                 \widehat c_2\widehat\tau_1.
\tag{2}
\]

Each product contains two independent complete integrations. All original
current terms, four clover leaves, spinor readouts, spatial sums and centered
clocks remain. The physical mass is `P/hat delta` where defined; its required
physical residual is `N P/hat delta`.
`Z_N` is the partition denoted `Z_m` in PR #512 at these same parameters,
with the same canonical and oriented Berezin normalization.

Retain the multiplier `Phi(E/V)` of [PR #512][tail], where `E` is the total
original Wilson face deficit, `0<=Phi<=1`, `Phi=1` on `E/V<=3/2` and `Phi=0`
on `E/V>=31/20`. It is inserted separately into each history's row, with the
same original denominator `Z_N`. Retain both exact decompositions

\[
P=P_\Phi+(P-P_\Phi),\qquad
\widehat\delta=\widehat\delta_\Phi+
                  (\widehat\delta-\widehat\delta_\Phi).
\tag{3}
\]

The original current coefficient `c_2(t)` has the full positive source identity
from [the accepted normalization theorem][current], equation (16):

\[
N^3Z_Nc_2(t)
=\sum_a\left\|
 T^{(t-2)/2}T_{\chi_a}T^{(N-t-2)/2}
 \right\|_2^2.
\tag{4}
\]

Here `T` is that theorem's complete canonical potential-centered transfer,
`T_chi_a` its complete original two-step current, and `||.||_2` its physical
Hilbert–Schmidt norm. The original spinor index `a` is summed over all four
rows. This is the coefficient of the original `chi` source; no factor of
`g` is introduced into (4).

**Claim.** On (1), uniformly throughout the full mass cap, both quantities

\[
\frac{|P-P_\Phi|}{Z_N^2c_2(N/3)^2},\qquad
\frac{|\widehat\delta-\widehat\delta_\Phi|}
     {Z_N^2c_2(N/3)^2}
\tag{5}
\]

are strictly bounded above by

\[
2^{48}N^{12}
\exp\!\left\{N^4\left[
11\log2-2\log N+
2^{45}\{1+\log(1+4\log N)\}\right]\right\}.
\tag{6}
\]

In particular, at every admitted cutoff with `log N>=2^52`, each quantity
in (5) is strictly smaller than

\[
\boxed{N^{-N^4/2}.}
\tag{7}
\]

The estimate is also uniform for arbitrary mass sequences in the original
cap. It retains the actual decay of the original current in its denominator.

## 2. An explicit lower bound for that complete current

This part applies on the larger domain `3|N`, `N>=36`, `t=N/3`,
`|m|<=1/2592`, `beta>=4`. Equations (11), (15), (17) of [the accepted
normalization theorem][current], with its [distinct whole-chain review][current-review],
give the complete-source lower bound

\[
\begin{aligned}
N^3Z_Nc_2(t)\ge{}&
\left[\lambda_0(\beta)^{3N^3}e^{18N^3}
                         (m+7)^{6N^3}\right]^{N-4}\\
&\times\exp\!\left[-2^{31}N^3\{1+\log(1+\beta)\}\right]\\
&\times\exp\!\left[-2^{43}(N-4)N^3
                                      \{1+\log(1+\beta)\}\right].
\end{aligned}
\tag{8}
\]

The first exponential squares the full norm bound with coefficient `2^30`.
The second uses exactly `2048*2^32=2^43` from the propagated negative
fractional moment. The propagation exponent is the original `N-4` of the
unmodified two-step source. It is not changed to a different clock or a
shorter current.

The same normalization uses the original one-link Wilson eigenvalue;
`I_1` is the modified Bessel function of order one in that kernel:

\[
\begin{aligned}
\lambda_0(\beta)
&=\frac{2e^{-\beta}I_1(\beta)}{\beta}
 =\frac2\pi\int_0^2e^{-\beta y}\sqrt{y(2-y)}\,dy\\
&\ge\frac{2}{\pi e}\int_0^{1/\beta}\sqrt y\,dy
 =\frac4{3\pi e}\beta^{-3/2}
 >\frac1{9\beta^{3/2}}
 \ge\frac1{9\beta^2}.
\end{aligned}
\tag{9}
\]

Here `beta>=4` gives `2-y>=1` on the restricted interval used only for this
lower estimate. The strict numerical inequality uses `pi<4` and `e<3`.
The original full Haar integral and transfer remain unchanged.

For the vacuum upper bound retain the tail proof's scalar constant
`a=1/2592`; the spinor index in (4) retains its original summed role.
Write `p_m` for the original charge-normalized oriented Pfaffian on one
gauge field, as in the tail proof. Its full singular-value comparison,
equations (9) and (14), gives pointwise
`|p_m|<=p_a<=[(4+a)^2+4]^(3V)`. Since `[(4+a)^2+4]<21`, the full gauge
weight is at most one and product Haar is normalized,

\[
0<Z_N\le[(4+a)^2+4]^{3V}<21^{3V}<e^{18V}.
\tag{10}
\]

The last inequality follows from `e^6>1+6+6^2/2=25>21`. Positivity of
`Z_N` is the original thermal transfer theorem. No pointwise positivity of
the negative-mass spacetime Pfaffian is assumed.

In (8), `m+7>1`. Use (9)–(10), `N-4<=N` and `N^3<=V`. This gives

\[
\begin{aligned}
c_2(t)\ge\frac1{N^3}\exp\!\Big(&-18V-3V\log9-6V\log\beta\\
&-\{2^{31}N^3+2^{43}(N-4)N^3\}
                                  \{1+\log(1+\beta)\}\Big)\\
\ge\frac1{N^3}\exp\!\Big(&-2^{44}V\{1+\log(1+\beta)\}\Big)>0.
\end{aligned}
\tag{11}
\]

For the second line, `log9<3`, `log beta<1+log(1+beta)`, and

\[
18+3\cdot3+6=33,
\qquad 2^{43}+2^{31}+33<2^{44}.
\tag{12}
\]

Thus the lower bound is for exactly the coefficient in (4), with the full
original physical normalization and both original propagation arcs.

## 3. Keep the cutoff dependence of the complete complement

Retain `a=1/2592` and `b=4-a` from the tail proof. Equations (17)–(19) of
[PR #512][tail] give, separately for both raw differences in (3),

\[
\begin{aligned}
\frac{|P-P_\Phi|}{Z_N^2}\le{}&
4\left(\frac{2304N^3}{a}\right)^2\\
&\times\left\{
\left[\frac{(4+a)^2+4}{b^2}\right]^3
\exp\!\left[6\left(\frac3{4b^2}
+\frac{45}{32b^4(1-3/b)}\right)\right]
\frac{3^{9/2}}{N^2}
\left(\frac{1+a}{1-a}\right)^6
\right\}^{V}.
\end{aligned}
\tag{13}
\]

The same inequality holds with `|hat delta-hat delta_Phi|` on the left.
Its four telescoping terms keep the two histories independent.

The exact rational inequality (18) of that proof bounds the expression in
braces at `N=36` strictly below `2^(-8/5)`. Consequently the entire
`N`-independent factor in those braces is strictly below

\[
36^2\,2^{-8/5}<36^2<2^{11}.
\tag{14}
\]

Its prefactor satisfies `(2*2304/a)^2<2^48`. Therefore, for every required
cutoff in (1),

\[
\boxed{
\frac{|P-P_\Phi|}{Z_N^2}<2^{48}N^6
            \left(\frac{2^{11}}{N^2}\right)^{N^4},\qquad
\frac{|\widehat\delta-\widehat\delta_\Phi|}{Z_N^2}
 <2^{48}N^6\left(\frac{2^{11}}{N^2}\right)^{N^4}.}
\tag{15}
\]

The factor `N^(-2N^4)` is retained. The published simpler bound
`2^(-3N^4/2)` alone does not give the current-relative conclusion through
the lower bound (11).

## 4. Comparison on the same logarithmic clock

Divide (15) by the square of (11) and substitute the exact coupling
`beta=4 log N`. This proves (6), including its prefactor `N^12` and the
coefficient `2^45` from squaring the reciprocal current bound.

For `log N>=2^52`, the bracket

\[
\log N-2^{45}\{1+\log(1+4\log N)\}-11\log2
\tag{16}
\]

is positive. At `log N=2^52`, use `1+4*2^52<2^55` and `log2<1` to bound
it below by `2^52-56*2^45-11>0`. Throughout the required range its
derivative with respect to `N` is

\[
\frac1N\left(1-\frac{2^{47}}{1+4\log N}\right)
>\frac{127}{128N}>0.
\tag{17}
\]

Thus the exponential in (6) is at most `N^(-N^4)`. Since `N>=36>16` and
`N^4>=48`, each error in (5) is strictly smaller than

\[
2^{48}N^{12}N^{-N^4}
<N^{24-N^4}\le N^{-N^4/2}.
\tag{18}
\]

This proves (7). Every inequality is uniform in the entire original signed
mass cap. No mass has been selected or presumed to satisfy a Ward equation.

## 5. Retained-mean reduction and remaining obligations

Equations (3) hold after division by the same positive
`Z_N^2 c_2(N/3)^2`. The complete normalized numerator and determinant
therefore differ from their retained readings by less than (7) in these
actual current units. For example, a separately established estimate

\[
\frac{P_\Phi}{Z_N^2c_2(N/3)^2}\le-2N^{-N^4/2}
\tag{19}
\]

would imply a strict complete numerator bound below `-N^(-N^4/2)` at the
same mass and cutoff. Equation (19) is not proved here. The finite prefix
below the sufficient threshold also remains subject to the unchanged
endpoint-sign acceptance.

A nonzero `c_2` does not prove a nonzero two-readout determinant
`hat delta`. Its retained relative lower bound, the sign of the retained
complete Ward numerator, an admissible mass and the original `N P/hat delta`
limit remain open. In particular this theorem does not replace a denominator
bound by a reference amplitude.

The newly merged PR #516 supplies polynomial static-sector comparisons and
bare-current time integrability. Those are distinct bounds for original
source coefficients. The present complement reduction already follows from
the two earlier inputs above; it does not require extending PR #516's stated
`N=32*3^j` temporal-moment family to every cutoff in (1).

No score or grade change is proposed. B08.3.3 remains default partial;
B08.3.5 and B08.4 remain open; B08.5 and C14–C18 retain their stated missing
physical trajectory, source and normalization requirements. The direct
current-normalization input remains reviewed open-PR #166 evidence, and the
common-family manifest remains reviewed open-PR #239 evidence. This intake
does not relabel either historical source as merged.

## 6. Scope of the finite checks

`check_wilson_current_relative_tail_20261212.py` rechecks the rational
constant behind (13)–(15), the propagation coefficients, the vacuum and
current coarsenings, and the sufficient logarithmic threshold. With
`--input-root` it also verifies the recorded immutable input blobs. The
checker does not evaluate a physical Haar integral, its signed retained mean,
or an admissible root. The uniform comparison is the analytic proof above.

[current]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/7e9f165bab5eae628409d158ba6c9ec9f38cc2ce/n1/research/cliff40_20261126/15/b08_complete_current_20261128/normalization/actual_current_logarithmic_normalization.md
[current-review]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/7e9f165bab5eae628409d158ba6c9ec9f38cc2ce/n1/research/cliff40_20261126/15/b08_complete_current_20261128/reviews/normalization/distinct_actual_current_normalization_review.md
[tail]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/b6890d80f0ae15e2ecb77a7dd2d9c30a6d74a8b4/n1/research/wilson_compact_ward_root/signed_numerator_tail_20261212.md
[condition]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/b6890d80f0ae15e2ecb77a7dd2d9c30a6d74a8b4/n1/research/team_20261124/b08/README.md
