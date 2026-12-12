# Full-spinor magnetic-current form and its physical spatial scaling

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
internal agent `/root/majorana`. Date: 11 December 2026, Asia/Shanghai.
Input main: `caf5d4954de9e26069f46a8622224f4e525a65bb`.
Existing source task: Issue #270, with current interface Issue #16.
Route: `wilson_majorana`. This is a bounded C14/E09/F01 supplier;
it changes no criterion, status, grade or score.

The result retains the entire original four-spinor field, all colors,
the full spatial inverse and the positive physical transfer trace.
It gives a magnetic-energy form bound and an explicit two-sided
physical-spatial scaling estimate. No time smearing has been performed.
The complete electric current, its interference with the magnetic
current, and the renormalized physical Hamiltonian remain separate.

## 1. Exact inputs and retained normalization

All input-main files below were read at the displayed input commit.

| Source | Exact statement used | Git blob |
|---|---|---|
| `team_20261124/c14/canonical_source_metric_20261125/proof.md` | Equations (4)--(8): the complete original canonical source metric and its mass bounds | `91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9` |
| `wilson_signed_magnetic_contact/README.md` | Sections 1--3: positive physical slice law, pressure comparison, clover small-value estimate; Section 5: single-site magnetic source identity | `0abbd3a91a4703fc628123cb4ee857b5f7d7bd21` |
| `stage30_20261124/wilson/ward/current_and_ward.md` | Equations (1)--(5): the actual Wilson action, clover, original Majorana field and current | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` |
| `continuum_20261124/all_slab_majorana_transfer.md` | Equations (2)--(9): original full-spinor/coherent conversion and complete positive slice density | `e43f6139774cd87ca54f764fa8f9705667c8726c` |

The canonical source metric imports the original full source-map theorem
at `dca73e7869c364b5a1a712f1da1ce65a6974ef6a`, path
`n1/research/stage25_20261124/source_transfer_theorem.md`, blob
`75324f1cb1179284b54652d2eb2dc8f16e2087a5`. That historical file is
not present at the input main and is not described as input-main evidence.
Its equations (8)--(10) retain the exact coincident Berezin source map;
equations (20)--(24) use the same physical thermal denominator.

Keep the inherited notation `a`, `g`, `m`, `B_m`, `f`, `chi_B`, `M_B`,
`D`, the charge matrix and the clover Clifford matrices. In particular

\[
\chi_B(x)=\sum_j\gamma(F_B^j(x))\lambda^j(x),\qquad
M_B(x)=\sum_{i<k\;\mathrm{spatial}}|F_{ik}(x)|^2,
\]

\[
B_m=(m+4)\mathbf1-\frac12\sum_{i=1}^3(T_i+T_i^\dagger),
\qquad (m+1)\mathbf1\le B_m\le(m+7)\mathbf1.
\tag{1}
\]

The hats below mean the original exact single-insertion transfer map.
The anticommutator is a product of these actual Hilbert-space operators.
It is not the map of a coincident Grassmann product; no contact is
removed from that separate polynomial.

The magnetic contribution to the original time component `S_0` is
`gamma_0 chi_B`, since every spatial Clifford bivector commutes with
`gamma_0`. Thus all form bounds below apply to that contribution after
conjugation by the unitary matrix `gamma_0`. No electric contribution
has been identified with it.

## 2. The complete spatial anticommutator

Let `f(ax)` be any complex scalar profile on one spatial slice. The
physical field is `chi_B/(g a^(7/2))`; hence its physical spatial smear is

\[
a^3\sum_x f(ax)\frac{\chi_B(x)}{g a^{7/2}}
=\frac1{g\sqrt a}\sum_x f(ax)\chi_B(x).
\tag{2}
\]

Every insertion is gauge invariant. Its coefficients depend only on
spatial links on its own slice, so the exact source map preserves the
original physical Hilbert space even at negative bare mass.

The complete canonical metric in the original four-spinor coordinates
is the identity on spinor space tensored with `B_m^(-1)` on all spatial
sites and colors. Indeed the metric is `diag(M,M^T)` in the inherited
coherent coordinates, with `M=B_m^(-1)`. This matrix is real symmetric
and spin independent. The original unitary coherent change of the
four-spinor coordinates therefore returns precisely that full tensor
product. Its annihilation/creation cross Gram blocks vanish by the
exact source theorem, not by omitting either half of the field.

Consequently the exact four-by-four output-spinor matrix is

\[
\begin{aligned}
&\left\{
 \widehat{\frac1{g\sqrt a}\sum_x f(ax)\chi_B(x)}_\alpha,
 \left(\widehat{\frac1{g\sqrt a}\sum_y f(ay)\chi_B(y)}^\dagger\right)^\delta
 \right\}\\
&=\frac1{g^2a}\sum_{x,y,j,k}f(ax)\overline{f(ay)}
 \left[\gamma(F_B^j(x))
       (B_m^{-1})_{xj,yk}
       \gamma(F_B^k(y))^\dagger\right]_\alpha{}^\delta
       \mathbf1_{\rm Fock}.
\end{aligned}
\tag{3}
\]

Every off-diagonal spatial and color entry of the original inverse
remains in (3). For a complex profile this spinor matrix need not be
a scalar multiple of the identity. Thus replacing it by the sum of
the previously known single-site anticommutators would be incorrect.

For each color, the three spatial Clifford bivectors are anti-Hermitian,
square to minus the identity and mutually anticommute. Their real
clover coefficients give the complete identity

\[
\sum_j\gamma(F_B^j(x))\gamma(F_B^j(x))^\dagger
=M_B(x)\mathbf1_4.
\tag{4}
\]

Apply the two operator bounds on `B_m^(-1)` from (1) to the full row
matrix in (3), and then use (4). In the positive order on the entire
output-spinor space tensored with the physical Hilbert space,

\[
\boxed{\begin{aligned}
&\frac{\sum_x|f(ax)|^2M_B(x)}{g^2a(m+7)}\mathbf1_4
\ \le\
 \left\{
 \widehat{\frac1{g\sqrt a}\sum_x f(ax)\chi_B(x)},
 \widehat{\frac1{g\sqrt a}\sum_x f(ax)\chi_B(x)}^{\!\dagger}
 \right\}\\
&\hspace{43mm}\le
\frac{\sum_x|f(ax)|^2M_B(x)}{g^2a(m+1)}\mathbf1_4.
\end{aligned}}
\tag{5}
\]

Equation (5) holds for every original compact spatial field and every
`m>-1`. It includes all physical states. It does not restrict an
energy interval or a fermion occupation sector.

## 3. A magnetic-energy form with its exact geometric constant

In the inherited quaternion convention, the clover color vector is
one half of the sum of the four imaginary plaquette vectors. Cauchy--Schwarz
and the unit-quaternion relation give the pointwise inequality

\[
|F_{ik}(x)|^2
\le\sum_{p\in\operatorname{clover}_{ik}(x)}|\operatorname{Im}U_p|^2
\le2\sum_{p\in\operatorname{clover}_{ik}(x)}
       \left(1-\tfrac12\operatorname{tr}_{\mathbf2}U_p\right).
\tag{6}
\]

After multiplication by `|f(ax)|^2`, every spatial plaquette has the
four original clover base vertices as its incidences. Thus (5) proves
the sharper weighted form

\[
\begin{aligned}
\left\{
 \widehat{\frac1{g\sqrt a}\sum_x f(ax)\chi_B(x)},
 \widehat{\frac1{g\sqrt a}\sum_x f(ax)\chi_B(x)}^{\!\dagger}
 \right\}
\le{}&\frac2{g^2a(m+1)}
 \sum_{p\;\mathrm{spatial}}
 \left(1-\tfrac12\operatorname{tr}_{\mathbf2}U_p\right)
 \sum_{x:\,p\in\operatorname{clover}(x)}|f(ax)|^2\,\mathbf1_4\\
\le{}&\frac{2\|f\|_\infty^2}{m+1}
 \left[\frac4{g^2a}\sum_{p\;\mathrm{spatial}}
 \left(1-\tfrac12\operatorname{tr}_{\mathbf2}U_p\right)\right]
 \mathbf1_4.
\end{aligned}
\tag{7}
\]

The bracket is exactly the original spatial Wilson plaquette action
divided by `g^2 a`. It is a nonnegative multiplication operator on the
same physical space. It has not been identified with the Hamiltonian
defined by the logarithm of the complete transfer operator. In
particular (7) contains no vacuum-energy subtraction and gives no
inequality against a renormalized Hamiltonian.

For any full commuting spinor covector and any physical vector, (7)
is a bound for the sum of the two squared norms of the corresponding
magnetic insertion and its adjoint on that vector. This is an energy
form statement with no state restriction.

The local constant two in the second inequality of (6) cannot be
lowered uniformly. For four equal plaquette quaternions with real
part `cos(t/2)`, its exact ratio is `1+cos(t/2)`, whose limit as
`t` tends to zero is two. This checks the local inequality; no claim
of global optimality of (7) is made.

## 4. An explicit original-law magnetic lower constant

The inherited magnetic-pressure proof gives, for one spatial plane,
the conditional pure-gauge small-value bound and then the original
signed thermal estimate. Its constants can be made explicit here.
The inherited pressure cost is

\[
D=\log\!\left[9^6e^{18}(1-1/2592)^{-6}\right].
\tag{8}
\]

For the private link used in that proof, the two-dimensional disk
density after tilting is

\[
\frac{I_0(s\sqrt{1-|y|^2})}{\pi\,2I_1(s)/s},
\qquad 0\le s\le6\beta,\qquad\beta=4/g^2\ge4.
\tag{9}
\]

The `I_j` are the same modified Bessel functions as in that input.
For `0<=s<=1`, their positive series give `I_0(s)<=I_0(1)<4/3`
and `2I_1(s)/s>=1`. For `s>=1`, the ratio `I_1(s)/I_0(s)`
is increasing, while `I_1(1)>1/2` and `I_0(1)<4/3`; hence
`I_1(s)/I_0(s)>3/8`. The series bound used here is

\[
I_0(1)=\sum_{k\ge0}\frac{1}{4^k(k!)^2}
<\sum_{k\ge0}4^{-k}=\frac43.
\tag{10}
\]

Thus (9) is at most `8 beta/pi` in both ranges. The small-clover
event has a disk of radius `2t/sqrt(beta)`, so its conditional
probability is at most `32t^2`. The previously unspecified
small-value constant is therefore allowed to be exactly 32.

The packed clover centers have density at least `1/25`. Retain
every original gauge and fermion integration in the pressure comparison.
Its original convexity estimate now reads

\[
\Pr_{\rm slice}\{|F_{ik}|\le t/\sqrt\beta\}
\le\frac{25D+\log[1+(e^h-1)32t^2]}{h}.
\tag{11}
\]

Take `h=50D+2 log 2` and `t^2=e^(-50D)/128`. Then `32t^2=e^(-h)`
and the logarithm in (11) is `log(2-e^(-h))<log 2`. Thus the
probability in (11) is less than one half. Positivity of this
actual one-slice law proves the explicit lower estimate

\[
\boxed{\displaystyle
\langle|F_{ik}(x)|^2\rangle_m
\ge\frac{e^{-50D}}{1024}\,g^2.}
\tag{12}
\]

The inherited upper estimate is already explicit:

\[
\langle|F_{ik}(x)|^2\rangle_m
\le4g^2\left(D+\tfrac32\log2\right).
\tag{13}
\]

Equations (12)--(13) hold on the original common-period tori `N>=3`,
with `0<g<=1` and `|m|<=1/2592`, including negative mass. No
absolute-Pfaffian denominator has replaced the physical partition.

## 5. Physical spatial smearing retains a fourth-power divergence

Take the positive thermal expectation of (5), and use (12)--(13)
for all three spatial planes. The full output-spinor matrix satisfies

\[
\boxed{\begin{aligned}
\frac{3e^{-50D}}{1024a(m+7)}
 \sum_x|f(ax)|^2\,\mathbf1_4
\ \le{}&
\left\langle\left\{
 \widehat{\frac1{g\sqrt a}\sum_x f(ax)\chi_B(x)},
 \widehat{\frac1{g\sqrt a}\sum_x f(ax)\chi_B(x)}^{\!\dagger}
 \right\}\right\rangle_m\\
\le{}&
\frac{12(D+\tfrac32\log2)}{a(m+1)}
 \sum_x|f(ax)|^2\,\mathbf1_4.
\end{aligned}}
\tag{14}
\]

Fix a physical cubic torus of side `ell`, let `a=ell/N`, and let
`f` be a fixed nonzero smooth scalar profile. Its ordinary Riemann
sum gives, at every sufficiently small spacing,

\[
\frac12\int|f|^2\le a^3\sum_x|f(ax)|^2\le2\int|f|^2.
\tag{15}
\]

Combining (14)--(15) with the complete mass interval gives

\[
\begin{aligned}
\frac{243e^{-50D}}{1161280\,a^4}\int|f|^2\,\mathbf1_4
\ \le{}&
\left\langle\left\{
 \widehat{\frac1{g\sqrt a}\sum_x f(ax)\chi_B(x)},
 \widehat{\frac1{g\sqrt a}\sum_x f(ax)\chi_B(x)}^{\!\dagger}
 \right\}\right\rangle_m\\
\le{}&\frac{62208(D+\tfrac32\log2)}{2591\,a^4}
 \int|f|^2\,\mathbf1_4.
\end{aligned}
\tag{16}
\]

The constants are independent of the coupling, including any running
sequence within the displayed domain. Spatial cancellation among
different sites or magnetic planes cannot evade the lower form in
(16); the complete inverse and every spinor are already present.

This concerns the bare magnetic contribution at one time. F01 asks
for the full renormalized current with time smearing. Equation (16)
does not exclude that construction. It identifies the exact failure
of using the existing bare magnetic equal-time norm as a uniform
physical charge estimate. The electric contribution, their cross
terms, time smearing, current mixing and the actual energy-domain
comparison still have to be treated together. An auxiliary magnetic
energy bound or a scalar contact subtraction does not settle them.

## 6. Verification and unchanged acceptance boundary

The adjacent exact checker verifies all four spinor coordinates and
all three colors on each of two retained spatial sites. It checks
the full matrix in (3), including a nonscalar complex-profile example,
the two metric sandwiches, the complete Clifford identity, rational
quaternion clover bounds, torus incidence multiplicities and every
displayed scalar constant. Its finite algebra fixtures do not
represent samples from the interacting gauge measure. The complete
canonical metric is an imported analytic theorem; no Fock-state
or field truncation is used in the proof.

The source manifest binds the four input-main files by Git blob,
SHA-256 and byte count. The historical source-map pin is listed
separately. No physical gauge integral or Lean build is claimed.

The author executed

```sh
python3 -I -B n1/research/joint60_20261211/wilson/check_magnetic_spatial_energy_form.py
```

The final replay passed **1,657 exact assertions**, including nine
complete two-site spinor-metric fixtures, 625 four-leaf quaternion
fixtures and all four input-file hashes. Its receipt is
`magnetic_spatial_energy_checks.json`. The first development run
stopped at an unsimplified symbolic matrix equality; replacing the
structural comparison by exact symbolic simplification resolved that
checker issue without changing the mathematical statement.

This strengthens the quantitative magnetic-current analysis but does
not close C14, E09 or F01. C14 still requires its actual critical,
conditional and complete composite norms; E09 still requires the
common renormalized current and physical normalization; F01 still
requires the full time-smeared current on the actual physical dense
domain. No repeated partial award is requested.
