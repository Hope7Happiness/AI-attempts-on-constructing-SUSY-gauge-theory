# An exact first overlap-block coupling calibration at fixed terminal spacing

Human operator: Li Botao (李博滔). Author: ChatGPT GPT-6 Astra Pro,
internal AI agent `/root/overlap`. Date: 11 December 2026, Asia/Shanghai.
The explicit classical-response bounds (6)--(7) were supplied by
ChatGPT GPT-6 Astra Pro `/root/acceptance_audit` and rederived here.
That contribution requires a distinct review in addition to that
agent's review of the coupling inverse.
Task: `overlap-adjoint-20261205`, issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Route: `adjoint_overlap`. Existing criterion: C16. Research input:
`30547abd7e244914dc7db866fa854e93794b83bb`.
Output scope: this directory. Separate review is required.

The result is a quantitative inverse of a **conditional Wilsonian
background-response condition for the actual first block**. Its terminal
spacing is fixed before the bare coupling is chosen. The fine compact gauge
integral and all fine Majorana coordinates are integrated exactly; the
terminal gauge and Majorana fields are the full retained arguments.
The datum is therefore a conditional effective-action coefficient. It is
not an already proved gauge-integrated fixed-distance running coupling.

## 1. Frozen acceptance and available input

The unchanged C16 acceptance is:

1. Solve the relevant/marginal recursion with an explicit renormalization
   condition at a fixed physical scale.
2. Prove bounds for its nonperturbative remainder and show the coupling
   remains in the domain required by the one-step theorem.
3. Relate each tuned bare parameter to the fixed physical data; an
   arbitrarily chosen logarithmic coupling path alone is insufficient.

This note proves a first, scalar one-step inverse with a uniform
nonperturbative error and derivative bound. Reentry, the simultaneous
remaining parameter conditions, repeated ultraviolet steps and physical
coarse integration remain explicit obligations. No score is changed here.

Use the notation of the complete source identity and the real-jet input
papers. In particular, the actual fine Majorana integral is

\[
3^{-6V_c}\operatorname{Pf}(C_fL)
\exp\left[
 \frac12\chi^TA_c\chi+\eta^TFM\chi+
 \frac12\eta^TFHF^T\eta\right],
\qquad
L=D+Q^\sharp Q,\quad G=L^{-1},\quad H=GC_f^{-1},
\quad M=\sqrt3GQ^\sharp,\quad
A_c=3C_c(1-QGQ^\sharp).
\tag{1}
\]

The mass is fixed at the original value zero throughout the coupling
derivatives. The source definitions and their coupling-independent raw
radii are fixed. Equation (1), its physical zero modes, the thermal seam
and every original source coefficient remain part of the same output.

Fix a desired terminal physical spacing and a coarse rectangular torus
with all periods at least nine, and with the temporal parity required by
the original thermal block. The fine spacing is one third of that fixed
terminal spacing. This is a single actual factor-three step; no assertion
about arbitrarily many refinements is concealed in that choice.

The new analytic input is the complete second-coupling-derivative theorem
at `64911eb18b25fcc04419b0b864dbc9ea8f7acb10`,
`n1/research/overlap_even_remainder_20261210/uniform_even_coupling_remainder.md`.
Choose its finite coarse-jet order at least four. Its existing constants
are `a`, `rho`, `r_g`, and `g_0`, and its norm includes every real coarse
Taylor coefficient through that order, every retained and original-source
degree and the actual connected coarse support. It proves

\[
\left\|\partial_g^2\log(\mathrm{complete\ gas})(g)\right\|
\le \frac{a}{r_g^2},\qquad
\left\|\log(\mathrm{complete\ gas})(g)
       -\log(\mathrm{complete\ gas})(0)\right\|
\le \frac{ag^2}{2r_g^2}.
\tag{2}
\]

Evenness and the same continuously differentiable integral identity also
give, in that identical norm,

\[
\left\|\partial_g\log(\mathrm{complete\ gas})(g)\right\|
\le \frac{a|g|}{r_g^2}.
\tag{3}
\]

The exact compact complement is included in (2) and (3). No coupling
derivative is applied to an unlifted physical inverse.

## 2. A nonzero classical terminal response, with explicit bounds

At the identity coarse field, vary one oriented coarse link using the
existing source generator `T=-i sigma_3/2`, so its fundamental trace is
`2 cos(t/2)`. This is the exact right-exponential coefficient-test
normalization in Section 4 of the extraction source. Every other
coarse link is the identity. The
family is denoted `B(t)`, using the existing coarse field `B` and real
coordinate `t`. For sufficiently small fixed `|t|` its six adjacent
coarse plaquettes satisfy the intrinsic cap of (2). This variation is an
external coefficient test; every fine and retained degree of freedom in
the integral remains present.

The stationary-center theorem gives the real smooth `v*(B(t))` and the
positive fine Hessian. At `t=0` the stationary fine field is the identity
and its force vanishes. Differentiating the stationary equation therefore
identifies

\[
\left.\partial_t^2S_{B(t)}(v^*(B(t)))\right|_{t=0}
\tag{4}
\]

with the minimum of the full fine quadratic Wilson action over all
infinitesimal fields satisfying the differentiated hard products and
the forest convention. Root-fixed gauge transformations preserve those
products, so this minimum can equivalently be bounded before imposing
the forest gauge. No spinor or gauge field is removed.

The source normalization is

\[
S_B(v)=\sum_{p\ {\rm fine}}2(2-\operatorname{Tr}U_p(v,B)).
\tag{5}
\]

A plaquette whose infinitesimal coefficient of the source generator
is one contributes `1` to its second derivative, since
`2(2-2 cos(t/2))` has second derivative one at zero. Each of the six
coarse plaquettes adjacent to the varied
link is the ordered boundary of a three-by-three fine plaquette
surface. The linear derivative of the exact nonabelian boundary identity
at the identity is the sum of those nine fine curls and equals `T`,
with the appropriate orientation. Apply Cauchy--Schwarz to the full
Lie algebra inner product, normalized here by the fixed squared norm
of this same `T`. It gives a quadratic-action contribution at least
`1/9` on each surface; all Lie algebra directions in a possible
minimizer are included. These six sets of fine plaquettes are
disjoint when the periods are at least three. Consequently

\[
\left.\partial_t^2S_{B(t)}(v^*(B(t)))\right|_{t=0}
\ge 6\,\frac1{9}=\frac23.
\tag{6}
\]

For the upper bound, put one third of the infinitesimal coarse angle
on each of the three successive fine links in its defining hard
product and zero on every other fine link. All other hard products
are unchanged. Exactly eighteen fine plaquettes have curl magnitude
`1/3`. Passing to the based forest by a root-fixed gauge transformation
leaves every Wilson term unchanged. This admissible trial field gives

\[
\left.\partial_t^2S_{B(t)}(v^*(B(t)))\right|_{t=0}
\le18\,\frac1{9}=2.
\tag{7}
\]

The inequalities (6) and (7) are independent of the number of cells and
of the orientation of the chosen color generator. Gauge covariance
conjugates that generator and the complete fine integration together.
The argument bounds the exact constrained minimum; it does not assume
that the displayed trial field is its minimizer.

## 3. The actual scalar response and every endpoint factor

The renormalization reading is the second `t` derivative at zero of the
negative logarithm of the scalar body of the **complete conditional
density**. Its complete retained and original-source dependence is still
(1), integrated against the same fine compact law. Taking its scalar
body identifies a coefficient for calibration; it does not replace that
output polynomial by its scalar body.

This coefficient also belongs to the original normalized complete
source functional. The exact block kernel identifies its full
polynomial with the original pushforward, and division by the original
massless partition function gives the normalized polynomial. That
partition function is independent of the external coarse-link test,
so its logarithm has zero second `t` derivative and the reading is
unchanged. Equivalently the scalar body is obtained by Berezin
integration of the complete polynomial against the oriented top
Grassmann monomial in all twelve retained Majorana coordinates per
coarse cell. Thus it is a specified complete-source coefficient of
that pushforward. The gauge marginal, obtained by integrating the
polynomial without that insertion, is a different coefficient and is
not identified with this reading.

The exact stationary expression in the input theorem is

\[
\begin{aligned}
&3^{-6V_c}e^{486\beta V_c}g^{720V_c}(2\pi)^{360V_c}
e^{-S_B(v^*)/g^2}\\
&\quad\times
\frac{\displaystyle\prod_e J(v_e^*)
                  \prod_p w(P_p(v^*))
                  \operatorname{Pf}(C_fL_{v^*})}
     {\sqrt{\det D_v^2S_B(v^*)}}\\
&\quad\times\int\prod_{\omega=1}^{80V_c}dH(\omega)
\exp\left[
\frac12\chi^TA_{c,v^*}\chi+
\eta^TF_\omega(v^*)M_{v^*}\chi+
\frac12\eta^TF_\omega(v^*)H_{v^*}F_\omega(v^*)^T\eta
\right].
\end{aligned}
\tag{8}
\]

The full density equals (8) times the exponential of the difference in
(2). In its scalar body the orbit probability integral equals one.
For general source coefficients its complete displayed integral remains;
no source row is evaluated at a chosen orbit. In particular the true
Haar densities, physical collar, stationary Hessian, lifted Pfaffian and
kernel normalization are all retained. The `p` good-ball powers and
`T_J` determinant have canceled by their exact Gaussian identities, as
proved in the input paper; they cannot be added again.

The terms in the first line of (8) apart from the stationary action
are independent of the varied coarse link and have zero `t` derivative.
Thus the complete reading is exactly

\[
\begin{aligned}
&\frac1{g^2}
 \left.\partial_t^2S_{B(t)}(v^*)\right|_{0}\\
&+\left.\partial_t^2
 \left\{\frac12\log\det D_v^2S_{B(t)}(v^*)
       -\sum_e\log J(v_e^*)-\sum_p\log w(P_p(v^*))
       -\log\operatorname{Pf}(C_fL_{v^*})\right\}\right|_0\\
&-\left.\partial_t^2
 \left\{\log(\mathrm{complete\ gas})(B(t);g)
       -\log(\mathrm{complete\ gas})(B(t);0)\right\}\right|_0.
\end{aligned}
\tag{9}
\]

All source-independent constants in (8), including any common physical
vacuum normalization, disappear only because their derivative in this
specified background test is zero. A field-dependent normalization is
never canceled. The second line of (9) is a finite, coupling-independent
number. Its bounds are exactly the rooted real stationary-jet, Haar,
collar, trace-log and lifted-Pfaffian bounds of the pinned extraction
source, all applied to the same two link marks. It has no volume factor.

For clarity, its full derivative is the sum of the following expressions,
all evaluated at `t=0`. Here `B_f=D_v^2S_B(v*)` is the existing stationary
fine Hessian and every derivative is the total derivative along
`v*(B(t))` and the actual hard solve:

\[
\begin{aligned}
&\frac12\operatorname{Tr}
 [B_f^{-1}\partial_t^2B_f
  -B_f^{-1}(\partial_tB_f)B_f^{-1}(\partial_tB_f)]\\
&-\sum_e\left[
 \frac{\partial_t^2J(v_e^*)}{J(v_e^*)}
 -\frac{(\partial_tJ(v_e^*))^2}{J(v_e^*)^2}\right]\\
&-\sum_p\left[
 \frac{\partial_t^2w(P_p(v^*))}{w(P_p(v^*))}
 -\frac{(\partial_tw(P_p(v^*)))^2}{w(P_p(v^*))^2}\right]\\
&-\frac12\operatorname{Tr}
 [L_{v^*}^{-1}\partial_t^2L_{v^*}
  -L_{v^*}^{-1}(\partial_tL_{v^*})
   L_{v^*}^{-1}(\partial_tL_{v^*})].
\end{aligned}
\tag{9a}
\]

The last factor one half is the full Majorana Pfaffian factor. Its
inverse is the original lifted one. The stationary Haar and collar
denominators in (9a) have the strictly positive lower bounds proved in
the stationary source; no physical rough-point collar is divided out.
The stationary derivative starts with
`partial_t v* = -B_f^(-1) partial_t D_v S_B`, with the partial derivative
on the right taken before substituting the stationary center. Repeated
differentiation retains the full response trees of the real-jet source.

In the common rooted real-jet norm of those sources, an explicit upper
bound for the absolute value of the second line of (9) is

\[
\frac4{\rho^2}\left[
 \frac12\|\operatorname{Tr}\log B_f\|
 +\left\|\sum_e\log J(v_e^*)\right\|
 +\left\|\sum_p\log w(P_p(v^*))\right\|
 +\|\log\operatorname{Pf}(C_fL_{v^*})\|
 \right].
\tag{9b}
\]

Take the common mark radius no larger than the radii in either input
source. Each norm in (9b) is its volume-independent rooted sum, not
the absolute value of the extensive scalar functional. The Hessian
term follows from the uniformly gapped finite-range trace series and
its stationary response trees, exactly as for `Tr log T_J` in Section
2 of the extraction source. The other three are the corresponding
three explicit summands of its equation (4). The marked norm contains
the original source's local tensor and incidence constants. Equation
(9b) therefore expresses a uniform bound in already proved input
constants. It does not claim a numerical value for those constants.

## 4. Quantitative monotonicity and inversion

For two repeated marks on one coarse link, the normalized Taylor-jet
convention in the source costs `2! rho^(-2)`. Charge an atom containing
that link to either of its two endpoint coarse cells. The sum is at most
twice the rooted norm. Mark attachment paths contain their actual link
endpoints, so this remains valid for a derivative whose original
unmarked support was elsewhere. Applying (2) and (3) gives, for the last
line of (9), the explicit bounds

\[
\begin{aligned}
\left|\left.\partial_t^2
 [\log(\mathrm{complete\ gas})(B(t);g)
  -\log(\mathrm{complete\ gas})(B(t);0)]\right|_0\right|
&\le\frac{2ag^2}{\rho^2r_g^2},\\
\left|\left.\partial_g\partial_t^2
 \log(\mathrm{complete\ gas})(B(t);g)\right|_0\right|
&\le\frac{4a|g|}{\rho^2r_g^2}.
\end{aligned}
\tag{10}
\]

The factorial and both endpoint charges have been displayed, rather
than identifying a global norm bound with a local response without its
conversion. Mixed derivatives are legitimate because the finite real
jet is included in the Banach-valued twice differentiable assertion.

Decrease the existing `g_0` once so that

\[
g_0^4\le\frac{\rho^2r_g^2}{6a}.
\tag{11}
\]

Then (6) and (10) imply that the derivative with respect to `g` of the
full reading (9), throughout `0<g<=g_0`, is at most

\[
-\frac{2}{g^3}
  \left.\partial_t^2S_{B(t)}(v^*)\right|_0
 +\frac{4ag}{\rho^2r_g^2}
\le
-\frac1{g^3}
  \left.\partial_t^2S_{B(t)}(v^*)\right|_0
\le-\frac2{3g^3}<0.
\tag{12}
\]

The reading is continuous, strictly decreasing, and tends to positive
infinity as `g` tends to zero. Every prescribed value larger than its
value at `g_0` consequently has **one and only one** solution in the
original admitted interval. A sufficient completely bounded threshold
is the second line of (9) plus `3/g_0^2`, by (7), (10) and (11).
Replacing the second line by the positive expression (9b) gives one
sufficient threshold uniform in the volume. The scheme's actual
finite endpoint remains the exact expression (9a).
Thus the input coupling has been selected by the actual terminal
response, rather than declared as a chosen logarithmic sequence.
The same prescribed response may select different bare couplings in
different terminal boxes. The uniform estimates prove admission and
conditioning in each box, not equality or convergence of those
box-dependent solutions.

For the following inverse estimates, “prescribed value minus the
second line of (9)” is an ordinary positive real number; it is written
in full to avoid introducing an additional parameter abbreviation.
At the solution, (6), (7), (10) and (11) give

\[
\frac{1}{3[\text{prescribed value minus the second line of (9)}]}
\le g^2\le
\frac{3}{\text{prescribed value minus the second line of (9)}}.
\tag{13}
\]

The exact inverse-coupling error obeys

\[
\left|
\frac1{g^2}
-\frac{\text{prescribed value minus the second line of (9)}}
 {\left.\partial_t^2S_{B(t)}(v^*)\right|_0}
\right|
\le
\frac{3a}
 {\rho^2r_g^2[\text{prescribed value minus the second line of (9)}]}.
\tag{14}
\]

Indeed, subtract the classical term from (9), use (10), and then use
`g^2 <= 3[partial_t^2 S]_0/(2[prescribed value minus the second line])`.
Multiplying that identity by `g^2` and using (7) a second time gives
the stronger absolute bare-coupling estimate

\[
\left|
g^2-\frac{\left.\partial_t^2S_{B(t)}(v^*)\right|_0}
 {\text{prescribed value minus the second line of (9)}}
\right|
\le
\frac{18a}
 {\rho^2r_g^2[\text{prescribed value minus the second line of (9)}]^3}.
\tag{15}
\]

There is no formal perturbative remainder in (10)--(15): the error is
that of the complete compact first block, including its rough part.

## 5. The other parameters and the full source output

Substitute this unique coupling in the original complete output (1).
The existing finite coefficient tests then give, at this same coupling,

\[
|m_\Gamma(g)-m_\Gamma(0)|\le\frac{ag^2}{4r_g^2},\qquad
|z_{\Gamma,\mu}(g)-z_{\Gamma,\mu}(0)|
\le\frac{ag^2}{4a_{\rm support}r_g^2},
\tag{16}
\]

and for the source-free retained coefficients of degree at least four
in the full effective logarithm,

\[
\|\text{source-free retained coefficients of degree at least four}\|
\le(h_\chi/2)^4\frac{ag^2}{2r_g^2},\qquad0<h_\chi\le2.
\tag{17}
\]

Here `m_Gamma`, `z_(Gamma,mu)`, `a_support`, and `h_chi` have exactly
their meanings in the pinned extraction and coupling-remainder sources.
The endpoint and every original source coefficient remain those of (8).
Physical negative powers of `g` and spacing factors are restored after
coefficient extraction exactly as in that source. The scalar calibration
introduces no spectator-dependent source normalization.

Equations (16) and (17) track these quantities; they do not solve
additional mass, wavefunction, anisotropy or current normalization
conditions. In particular the simultaneous source-complete next-input
hypotheses of C15 still need to be proved. The terminal spacing was fixed
for this first inverse, but there is no proof yet that one may increase
the number of ultraviolet steps at that same terminal spacing while
retaining a common solution and these constants. Neither a physical
beta-function coefficient nor a continuum interaction scale is inferred
from this one-step result.

## 6. Immutable inputs and reproducible scope

The current main input fixes the latest copies. The two historical
supplier files retain their original open-PR availability.

| Input | Commit | Git blob |
|---|---|---|
| `uniform_even_coupling_remainder.md` | `64911eb18b25fcc04419b0b864dbc9ea8f7acb10` | `53376ad07a14fd4da4136cc5ba07044273839811` |
| `intrinsic_hard_fiber_geometry.md` | `bd345f8212dc5bd2f684d497edde3888f98a10cb` | `a67850ec843abc8e7ffcdafa965e80ceb9f71194` |
| `real_compact_input_stability.md` | `bd345f8212dc5bd2f684d497edde3888f98a10cb` | `4f776fdb0ac84fb26cc9fa1ad52fb621f1919874` |
| `full_real_output_extraction.md` | `bd345f8212dc5bd2f684d497edde3888f98a10cb` | `bc72f6c2bee444a82cdc8f815768874120553b2f` |
| `REAL_COARSE_JETS_OF_COMPACT_COEFFICIENT_GAS.md` | `1d383577891aae0fb515c86c5817da9657528b94` | `bc584e9c0b2b13110dc5350ff4b01bfa2c514103` |
| `C04_FULL_SOURCE_SCHUR_AND_ROOTED_NORM.md` | `1d383577891aae0fb515c86c5817da9657528b94` | `8497573c13a93bec3cfa5aca769949ec03b0c01f` |

The accompanying finite checker enumerates the hard products, all
affected fine plaquettes and all six nine-face surfaces for the exact
trial configuration, and checks noncommuting SU(2) boundary products.
It also checks the inverse inequalities against rational finite
examples. Those checks do not evaluate the physical gauge integral or
replace the analytic mixed-derivative theorem. No Lean build is claimed.
