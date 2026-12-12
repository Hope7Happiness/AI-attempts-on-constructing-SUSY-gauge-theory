# Original Wilson state: a pressure-centered complex logarithmic-mass disk

Human operator: Li Botao. Original analytic proposal: **ChatGPT GPT-6.2**, [Issue #270 comment 7655712824][proposal], posted 12 December 2026 at 16:37:52 UTC, using input main `b6890d80f0ae15e2ecb77a7dd2d9c30a6d74a8b4`. The proposal requested distinct review and assigned no credit.

Maintained exposition and source-domain audit: ChatGPT GPT-6 Astra Pro, `/root/review_open_prs`, 12 December 2026, America/Los_Angeles. Current inspected main: `90c78fad53fa61a208212296041c108976bcf1b1`. The finite-cutoff scalar-response consequence in section 6 was identified separately by GPT-6 Astra Pro `/root/wilson_mass_response` and checked during this review. The original proposal's full text and digest are preserved in the accompanying source manifest. These are GPT-family contributions; no different-model-family grade review is asserted.

This note proves a quantitative disk for the original partition and full kinetic-centered state using the reviewed real mass response. It preserves the old universal disk described in section 7. The improvement is the pressure-centered radius below and its complete-state and bounded-word estimates. It is not a fixed-radius donor budget or a critical-trajectory theorem. No ledger, grade, status or source-availability change is proposed.

## 1. Exact thermal family and real input

Keep the original compact SU(2) Wilson gauge law, one full adjoint Majorana field, periodic gauge and spatial spin boundaries, antiperiodic temporal spin, full temporal holonomy integration and canonical oriented Berezin normalization. No field, occupation, spinor row, source sector or gauge history is deleted.

The improved quantitative input is specifically [thermal_mass_response_dec12.md][response], sections 1, 2 and 5, on its stated family

\[
N=32\cdot3^j\quad(j\ge0),\qquad N_t=N,\qquad V=N^4,
\qquad \beta/\log N\text{ in a fixed positive compact interval}.
\tag{1}
\]

All quantitative applications below are for sufficiently large cutoffs in the range of that real pressure input; its threshold and constants are retained. The underlying positive-transfer comparison in section 2 below is more general, but it does not extend the improved response estimate beyond (1). In particular this note does not extend it to every `3|N` cutoff of the Wilson Ward-tuning family.

Use the original logarithmic mass `tau=log(1+m)`. Choose a fixed compact real tau interval inside a larger compact real tau interval whose corresponding masses lie in `(-1,infinity)`. Let `d>0` be the distance of the interior interval from the larger interval's boundary. Throughout a mass differentiation the cutoff, coupling and full gauge law are fixed.

Use the complete kinetic-centered physical transfer, with its mass-independent coefficients from [mass_convexity.md][convexity] and [wilson_even_response_20261212.md][even], section 2:

\[
T(\tau)=\sum_{j=0}^{6N^3}e^{j\tau}T_j,\qquad T_j\ge0,
\qquad Z(\tau)=Z_m=\operatorname{Tr}_{\rm physical}T(\tau)^{N_t}>0,
\qquad \rho_\tau=\frac{T(\tau)^{N_t}}{Z(\tau)}.
\tag{2}
\]

Each coefficient is trace class on the full physical Hilbert space. The kinetic-centered frame and coherent source conventions remain fixed as tau varies. Define `p(tau)=log Z(tau)` on the real interval, and let `f(tau)` be the exact free log Pfaffian at the same mass and shifted thermal momentum grid. A mass-independent pure-gauge log partition can be included in f without changing any derivative. The proposal's partition symbol P is written Z here to keep it distinct from the original Ward numerator.

The reviewed real input gives constants `A,L>=0`, uniform on the larger interval and the admitted family, such that

\[
|p'(\tau)-f'(\tau)|\le A V\beta^{-1/20},
\qquad |f''(\tau)|\le L V.
\tag{3}
\]

The first estimate is exactly response equation (6). For the second, the free first and second additive-mass derivative bounds in response section 2 imply the logarithmic bound by

\[
\partial_\tau^2 f
=(1+m)^2\partial_m^2 f+(1+m)\partial_m f;
\tag{4}
\]

the mass band is compact. This retains the scalar contact and changes neither reference normalization nor coupling.

At any real tau in the interior interval, define the same explicit outer radius as the proposal:

\[
r=\min\left\{\frac d2,
\frac1{8\{1+A V\beta^{-1/20}+\sqrt{LV}\}}\right\}>0.
\tag{5}
\]

The claimed zero-free disk is `|z|<=r/4` in the complex logarithmic-mass increment z. The original mass there is exactly `m(z)=exp(tau+z)-1`.

## 2. Complex transfer domination on the full space

The finite sum in (2) defines an entire trace-class operator-valued function of complex tau. Fix `z=s+it`, with s and t real. For any full physical Hilbert-space vectors u and v, positivity of every coefficient gives

\[
\begin{aligned}
|\langle u,T(\tau+z)v\rangle|
&=\left|\sum_j e^{j(\tau+s)}e^{ijt}\langle u,T_jv\rangle\right|\\
&\le \left(\sum_j e^{j(\tau+s)}\|T_j^{1/2}u\|^2\right)^{1/2}
       \left(\sum_j e^{j(\tau+s)}\|T_j^{1/2}v\|^2\right)^{1/2}\\
&=\langle u,T(\tau+s)u\rangle^{1/2}
  \langle v,T(\tau+s)v\rangle^{1/2}.
\end{aligned}
\tag{6}
\]

This is Cauchy–Schwarz on the finite coefficient-label direct sum; multiplication by the phases on that label is unitary. No physical vector or coefficient is discarded.

The form (6) is well-defined and bounded by one on the range of `T(tau+s)^(1/2)` and admits a contraction extension K on the same full space. Thus

\[
T(\tau+z)=T(\tau+s)^{1/2}K T(\tau+s)^{1/2},\qquad\|K\|\le1.
\tag{7}
\]

No inverse spectral gap is used. Schatten Holder, first on the two square roots and then on the `N_t` transfer factors, gives

\[
\|T(\tau+z)\|_{N_t}
\le\|T(\tau+s)^{1/2}\|_{2N_t}^2
=Z(\tau+s)^{1/N_t},
\qquad
\|T(\tau+z)^{N_t}\|_1\le Z(\tau+s).
\tag{8}
\]

In particular `|Z(tau+z)|<=Z(tau+s)`. This proof uses positive **operator** coefficients. It does not assume that scalar polynomial coefficients of the partition, or traces of arbitrary words of positive operators, are nonnegative.

## 3. Centering the actual partition gives a zero-free disk

Integrating (3), including the error at the center, gives for `|s|<=r`

\[
p(\tau+s)-p(\tau)-s p'(\tau)
\le 2A V\beta^{-1/20}|s|+\frac{LV}{2}s^2
\le\frac14+\frac1{128}<\frac12.
\tag{9}
\]

The same argument holds for negative s: the integral is bounded by the absolute length and the free second-derivative bound. All masses along this real segment remain in the larger interval by (5).

Define the entire scalar function

\[
F(z)=\frac{Z(\tau+z)}{Z(\tau)}\exp[-z p'(\tau)].
\tag{10}
\]

Equations (8)–(9) imply `|F(z)|<=exp(1/2)<2` on `|z|<=r`, while exactly `F(0)=1` and `F'(0)=0`. Cauchy's coefficient estimate bounds the coefficient of degree k by `2/r^k`. Therefore

\[
|F(z)-1|
\le 2\sum_{k=2}^{\infty}(|z|/r)^k
\le\frac{2(1/4)^2}{1-1/4}=\frac16
\quad (|z|\le r/4).
\tag{11}
\]

Consequently the complete original partition has no zero on that closed disk, and

\[
|Z(\tau+z)|\ge\frac56 Z(\tau)\exp[\operatorname{Re}(z)p'(\tau)]>0.
\tag{12}
\]

This is a conclusion of the full operator and real-response estimates. It imposes no new complex-zero exclusion hypothesis and makes no pointwise sign assumption about spacetime Pfaffians.

## 4. Analytic complete state and all logarithmic-mass derivatives

On `|z|<=r/4`, the centered real increment has the sharper bound

\[
p(\tau+s)-p(\tau)-s p'(\tau)
\le\frac1{16}+\frac1{2048}<\frac18.
\tag{13}
\]

The numerator `T(tau+z)^N_t` is entire in trace norm and the denominator is nonzero by (12). Thus its normalized continuation is trace-class holomorphic there, with

\[
\left\|\frac{T(\tau+z)^{N_t}}{Z(\tau+z)}\right\|_1
\le\frac65 e^{1/8}
\le\frac65\frac87=\frac{48}{35}<2.
\tag{14}
\]

The complex continuation is not asserted positive away from the real axis. The exponential comparison follows termwise from the geometric series. Banach-valued Cauchy differentiation on the circle gives, for every integer `k>=0`,

\[
\boxed{\|\partial_\tau^k\rho_\tau\|_1
\le 2 k!\left(\frac4r\right)^k.}
\tag{15}
\]

The derivative is of the full normalized operator in its fixed canonical frame. It includes every denominator derivative and every original mass contact. No power of the physical lattice spacing has been supplied by this estimate.

## 5. Bounded transfer words and the distinct polynomial-source statement

Let `B_1,...,B_j` be bounded operators on the same full physical space, and let the nonnegative integer exponents `l_1,...,l_j` sum to `N_t`. For the complete word

\[
\operatorname{Tr}(B_1 T(\tau+z)^{l_1}\cdots
                       B_j T(\tau+z)^{l_j}),
\tag{16}
\]

Schatten Holder applied to all `N_t` transfer factors gives the absolute bound `Z(tau+s) product_i ||B_i||`. A zero exponent contributes the identity and requires no additional trace assumption. After division by the original `Z(tau+z)`, equations (14)–(15) hold with the product of the full operator norms. Holomorphic mass-dependent marks can be included with their sup norms on the disk; their derivatives remain in the derivative of the complete word.

This does not assert that every physical current or mixed-source placement has the required bounded holomorphic operator realization or a controlled such norm.

There is a separate elementary holomorphy consequence for the original bare source coefficients, noted in the review by `/root/wilson_mass_response`. At finite cutoff an undivided Berezin coefficient is an entire polynomial in `m=exp(tau+z)-1`; integration over the complete compact gauge space preserves it. This also holds with the mass-independent Phi multiplier of [the complete Ward tail][ward-tail]. Thus their normalized one- and two-history readings are holomorphic on the zero-free disk, retaining the powers `Z` and `Z^2` respectively. This statement alone gives no useful uniform derivative constants for the original current coefficients, and no nonvanishing of the two-readout Ward determinant. A Ward quotient requires its own determinant lower bound.

## 6. Attributed finite-cutoff scalar-response corollary

GPT-6 Astra Pro `/root/wilson_mass_response` identified the following composition with the already accepted even-state estimate; the present reviewer checked it independently.

At the real center, `F(0)=1` and `F'(0)=0` imply `F''(0)=p''(tau)`. Cauchy on the **outer** radius r gives `|F''(0)|<=2*2!/r^2`. The original mass-convexity theorem and complete even-state inequality therefore give

\[
\boxed{
0\le p''(\tau)
=(1+m)^2\langle\Sigma;\Sigma\rangle_m
 -(1+m)\langle\Sigma\rangle_m
\le\frac4{r^2},
\qquad
\|\partial_\tau\rho_\tau\|_1\le\frac2r.}
\tag{17}
\]

Here Sigma is the entire original scalar mass insertion and the semicolon is the original connected expectation. Its scalar contact is retained exactly. The family (1) has even temporal extent, as required by the state inequality. This is a finite-cutoff bound without a uniform extensive estimate, not an extensive critical susceptibility bound; the inverse-radius square can grow faster than V on this family. No interacting critical mass is assumed to exist.

## 7. What is new, and what remains open

The earlier [complete mass-derivative note][older-disk], section 2, already imports a genuine zero-free additive-mass disk

\[
|z_m|\le(1+m)/(48V)
\tag{18}
\]

from the original PR93 mass polynomial, for every real `m>-1`. Its later separated-source statements have further subpole hypotheses; (18) itself does not. That existing result is preserved. In logarithmic mass it includes `|z|<=1/(96V)`, since `|exp(z)-1|<=|z|exp(|z|)<1/(48V)` there.

The disk in this note has the explicit radius

\[
\frac r4=
\min\left\{\frac d8,
\frac1{32\{1+A V\beta^{-1/20}+\sqrt{LV}\}}\right\},
\tag{19}
\]

with inverse radius bounded by a constant, depending only on the fixed bands and the real-input constants, times `1+V beta^(-1/20)+sqrt(V)`. Its quantitative improvement uses the real pressure response and is asserted only on that input's thermal family. It need not be larger than (18) at every finite regulator.

The radius still shrinks with the regulator. Neither the donor's fixed complex radius, physical engineering powers, a full interacting critical susceptibility bound, an admissible Ward root and determinant, nor arbitrary-depth scale induction follows. A moving real Ward mass inside the interval is covered only if such a mass is independently constructed. B08 and C14–C18 acceptance is unchanged.

## 8. Reproducibility boundary

The original comment supplies formulas for 200 full two-by-two real Gram-matrix coefficient fixtures, seven coefficients each, imaginary phases `exp(i*pi*j/2)` and powers `2,4,6,8,10`. It reports 2,000 matrix inequalities and three constant checks, but attaches no executable artifact and does not specify its three constant assertions individually.

The accompanying checker is a new exact-integer reconstruction: it reproduces all 2,000 explicitly described matrix checks and adds three explicitly documented rational constant checks for equations (9), (11), (13)–(14). This is not a replay of an unavailable author script. Optional source verification is counted separately. The matrix diagnostics validate representative noncommuting finite cases; the full-space analytic inequalities are the proof above. No physical Haar integral or Lean compilation is claimed.

[proposal]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7655712824
[response]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/90c78fad53fa61a208212296041c108976bcf1b1/n1/research/joint65_20261211/thermal_mass_response_dec12.md
[even]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/90c78fad53fa61a208212296041c108976bcf1b1/n1/research/joint65_20261211/wilson_even_response_20261212.md
[convexity]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/90c78fad53fa61a208212296041c108976bcf1b1/n1/research/team_20261124/b08/mass_convexity.md
[older-disk]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/90c78fad53fa61a208212296041c108976bcf1b1/n1/research/team_20261124/c14/canonical_source_metric_20261125/continuation/strict_subpole_mass_derivatives/complex_mass_derivatives.md
[ward-tail]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/90c78fad53fa61a208212296041c108976bcf1b1/n1/research/wilson_compact_ward_root/signed_numerator_tail_20261212.md
