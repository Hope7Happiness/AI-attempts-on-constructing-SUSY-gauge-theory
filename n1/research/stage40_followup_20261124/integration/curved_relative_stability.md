# Global relative stability at the actual curved lifted stationary field

**24 November 2026. Author: ChatGPT, GPT-6 Astra Pro, coordinating agent.**
**Human operator: Li Botao. Task: Issue 27; Wilson–Majorana, C12 interface.**

This is a theorem for the **first actual Wilson block**, on intrinsically
small-curvature coarse fields with arbitrary holonomies. It includes the
normalized 81-path kernel and the complete positive fine Pfaffian. It does
not assume that a later interacting output is a Wilson action, and does not
establish a connected compact expansion or complete C12.

## 1. Exact domain, coordinates and inherited constants

Use the staircase `E` and the increasing-coordinate forest of the published
[staircase theorem](../../stage35_followup_20261124/compact/staircase_reconstruction.md).
Every cell has 80 forest links, retained as normalized orbit Haar variables,
and 244 nonforest links. Write their complete fundamental relative matrices
as `U_e=E_e exp(i u_e·sigma/2)`, with the principal real vector satisfying
`|u_e|<=2 pi`. All three real coordinates occur. Gauge links are periodic;
the complete Majorana operator has the original antiperiodic temporal sign.

Let `delta` bound every fundamental coarse plaquette distance from identity.
The full fine matrix, its positive oriented factor, and the mass range are
the published ones:

\[
 L(U)=D_W(U,m)+Q^\dagger Q,\qquad
 \mathcal W_f(U)=\frac{\operatorname{Pf}(CL(U))}{\operatorname{Pf}C}>0,
 \qquad |m|\le\frac1{2592}.
 \tag{1}
\]

In forest coordinates `Q` is constant. Its all-compact inverse bound is 2592.
This remains true for the four integrated last links and for curved coarse
fields: the cell inequality in the
[fine gap proof](../../stage30_20261124/wilson/fine/gap_and_locality.md)
uses only unitary transports, not identity coarse links.

For one averaged edge keep the complete path matrix `M`, and the real
scalars `t=sqrt(det M)` and `q=Tr(bar U^{-1}M)/2`, as in the concurrent
averaged-kernel calculation. The exact relative kernel energy is

\[
 V_g=4(1-q)+g^2\left[\log Z(4t/g^2)-\log Z(4/g^2)\right],
 \qquad Z(h)=\int_{SU(2)}e^{h\operatorname{Tr}V/2}\,dH(V).
 \tag{2}
\]

The elementary bound `0<=(log Z)'<=1` gives, everywhere on the compact
domain, including `M=0`,

\[
 0\le4(t-q)\le V_g\le4(1-q),\qquad V_g(0)=0,
 \qquad \nabla V_g(0)=0.
 \tag{3}
\]

Set `mathcal S(u)=S_W(U)+sum V_g`; this is the published dimensionless
conditional gauge action, with `S_W=2 sum_p ||1-U_p||^2`. Retain the
published constants `B,F,B_3,r_*` and `delta_*` from the
[stationary-mean proof](../../stage35_followup_20261124/kernel_normalization/curved_stationary_mean.md),
at depth zero. They give

\[
 \|\mathcal S''(0)^{-1}\|_{\infty\to\infty}\le B,
 \quad \|\mathcal S'(0)\|_\infty\le F\delta,
 \quad BB_3r_*\le\frac18.
 \tag{4}
\]

Below `A_2` means **the Pfaffian Hessian constant**, equation (7) of
[all_compact_pfaffian_hessian.md](../../stage35_followup_20261124/compact/all_compact_pfaffian_hessian.md),
not the differently named gauge word constant. Explicitly, with
`lambda=1/(512·2592)`,

\[
 A_2=48\cdot2592+
 12288\cdot2592^2 e^{4\lambda}
 \left(\frac{1+e^{-2\lambda}}{1-e^{-2\lambda}}\right)^4.
 \tag{5}
\]

## 2. Positive relative plaquettes remove the extensive coarse action

For each fine plaquette use its actual staircase matrix `E_p` and the
complete relative product `U_p E_p^{-1}`. Introduce the comparison energy
only for this proof:

\[
 \mathcal S_{\rm rel}(u)
 =2\sum_p\|1-U_pE_p^{-1}\|^2+\sum_{X,\mu}V_g(\bar U,U).
 \tag{6}
\]

Every term is nonnegative, with value and first derivative zero at `u=0`.
This is an inequality device; the original action in the integral is still
`mathcal S`, not (6).

The imported exact word program
[verify_averaged_compact_fillings.py](verify_averaged_compact_fillings.py)
checks every residual and averaged path. It gives the weighted column counts
192 and 1134, 27 boundary links per coarse edge, and

\[
 \frac{1134}{81}=14,\qquad
 2\cdot192+2\cdot27\cdot4\cdot14=3408,
 \qquad 2\cdot27=54.
 \tag{7}
\]

For completeness the scalar inequalities behind these counts are as follows.
If `T` is the straight root path, quaternion pairing and the squared triangle
inequality give

\[
 \|T-\bar U\|^2
 \le \frac4{81}\sum_r\|T-P_r\|^2+V_g.
 \tag{8}
\]

Telescoping each **noncommuting** plaquette filling and applying
Cauchy–Schwarz gives the coefficient 192 for all residual link words and
14 for the averaged path differences. An internal link has residual
`U_e`; a boundary link has residual `U_e T^{-1}`. Applying the squared
triangle inequality to the latter gives (7), hence

\[
 \sum_{e\ {
m nonforest}}\|1-e^{iu_e\cdot\sigma/2}\|^2
 \le3408\sum_{p\ {
m used}}\|1-U_p\|^2+54\sum V_g.
 \tag{9}
\]

**Every used plaquette has `E_p=1`**, also on curved coarse fields. The
program checks this for every factor, not merely for its linearization.
The relative plaquettes added in (6) are nonnegative. Equations (3) and
(9) therefore give

\[
 \mathcal S_{\rm rel}(u)
 \ge\frac1{1704}\sum_e\|1-e^{iu_e\cdot\sigma/2}\|^2.
 \tag{10}
\]

The word proof works for arbitrary real exponential coordinates. For
`|w_e|<=3 pi`, the exact chord is `2 sin(|w_e|/4)` and it is at least
`|w_e|/(3 pi)`. On `[0,3 pi/4]`, this follows from concavity of sine and
the endpoint value `sin(3 pi/4)=1/sqrt(2)`. The four-link triangle bound
and the three-link averaged-path count give the upper bound as well:

\[
 \boxed{
 \frac1{15336\pi^2}\sum_e|w_e|^2
 \le\mathcal S_{\rm rel}(w)
 \le\left(12+\frac1{18}\right)\sum_e|w_e|^2
 =\frac{217}{18}\sum_e|w_e|^2.}
 \tag{11}
\]

For the upper kernel bound, each straight path has three links and every
fine link occurs three times in the complete collection of paths. Thus
`sum V_g <= (2/9)sum||1-exp(iw/2)||^2 <= sum|w|^2/18`.
All constant staircase transport factors are unitary; their sizes never
enter these inequalities.

The exact difference between the actual and relative plaquette energies is

\[
 \mathcal S(u)-\mathcal S(0)-\mathcal S_{\rm rel}(u)
 =-2\sum_p\operatorname{ReTr}
       [(U_pE_p^{-1}-1)(E_p-1)].
 \tag{12}
\]

Only the corner plaquettes can contribute. The right side generally has a
linear term; it is retained. Differentiating a fundamental exponential in
one unit Pauli direction costs at most `1/2`, including repeated real
derivatives. A four-link word in a direction of component supremum one
therefore costs at most 6 per derivative. The trace in (12) costs at most
`4 delta`. Its second derivative costs at most `144 delta` per plaquette.
Each link occurs in six plaquettes. Consequently the quadratic remainder
of (12), expanded about **any** real coordinate vector, is bounded by

\[
 432\delta\sum_e|w_e|^2.
 \tag{13}
\]

There is no factor `9 S_W(bar U)` or lattice volume in (13).

## 3. A shift estimate without global kernel third derivatives

For a scalar local term `psi`, compare its exact second-order difference
at a real vector `v` with its value at zero:

\[
 \psi(v+w)-\psi(v)-\psi'(v)w-\psi(w).
 \tag{14}
\]

This expression is only a Taylor identity with its full remainder; no
physical source or field is restricted by forming it.

For a relative Wilson plaquette, the complete third directional derivative
is bounded by `4·6^3=864` on all real coordinates. Integrating it in the
shift direction and twice in `w` bounds (14) by
`432 ||v||_infinity sum_{e in p}|w_e|^2`. After summing plaquettes its
cost is at most `2592 ||v||_infinity sum_e|w_e|^2`.

For one actual normalized kernel, first note a **global first-derivative**
bound. In forest coordinates a path has three variable link factors.
Its complete derivative in a component-supremum-one direction has norm at
most `9/2`. Both the numerator and the exact logarithmic normalizer in
(2) cost at most four times that norm. Therefore

\[
 |V_g(u+v)-V_g(u)|\le36\|v\|_\infty
 \quad\text{on all real coordinates, for every }g>0.
 \tag{15}
\]

The normalizer derivative is an expectation of the derivative of the
original exponent. This proves (15) even when `M=0`; no derivative of a
chosen normalized group mean is taken.

In the fixed small chart the published complete normalization estimate,
with the quadratic coefficient bounded by `100 s^2`, gives at radius
`s=1/480`, for `g<=1/4`,

\[
 \|V_g\|_{1/480}
 \le \frac{100+5400/16}{480^2}+\frac{324000}{480^3}
 =\frac{89}{18432}<1.
 \tag{16}
\]

For the quadratic coefficient, each of the three output color rows has
absolute row sum at most `3 sqrt(3)`; its quadratic scalar majorant is
at most `81 s^2/2<100s^2`. This establishes the stated conservative bound
without assuming that an arbitrary adjoint rotation preserves entrywise
absolute norms.

Put `rho=1/1920` only as this section's numerical chart radius. Cauchy's
coefficient estimate on radius `4 rho` bounds the complete second and
third derivative norms on radius `2 rho` by

\[
 \frac1{2\rho^2},\qquad \frac3{4\rho^3}.
 \tag{17}
\]

Assume `||v||_infinity<=rho` and `|w_e|<=3 pi`. If the largest scalar
coordinate of `w` in the kernel support is at most `rho`, integrating
the third derivative bounds (14) by
`3 ||v||_infinity sum|w_e|^2/(8 rho^3)`.
Otherwise its support square sum is at least `rho^2`. Use (15),
`|V_g(v)|<=||v||_infinity^2/(4 rho^2)`, and
`||V_g'(v)||_1<=||v||_infinity/(2 rho^2)` instead. This gives the bound

\[
 \|v\|_\infty
 \left(\frac{36}{\rho^2}+\frac1{4\rho^3}
                   +\frac{3\pi}{2\rho^4}\right)
 \sum_{e\ {
m in\ the\ kernel\ support}}|w_e|^2.
 \tag{18}
\]

A fine coordinate occurs in at most eight averaged-kernel supports; this
is conservative even in forest gauge. Combining the two cases with the
plaquette estimate proves

\[
\begin{split}
 &\left|\mathcal S_{\rm rel}(v+w)-\mathcal S_{\rm rel}(v)
       -\mathcal S_{\rm rel}'(v)w-\mathcal S_{\rm rel}(w)\right|\\
 &\qquad\le C_{\rm shift}\|v\|_\infty\sum_e|w_e|^2,\\
 &C_{\rm shift}
 =2592+8\left(36\cdot1920^2+1920^3+3\pi\cdot1920^4\right).
\end{split}
 \tag{19}
\]

This constant is independent of volume, coupling and coarse field. The
only use of third derivatives of the normalized kernel was inside the
fixed chart. In particular (19) makes no false global Hessian assertion
near a canceled arithmetic path matrix.

## 4. Recenter the full positive lifted action, including the fine Pfaffian

The first-derivative trace identity and its 24-dimensional endpoint support
give, in every unit Pauli direction,

\[
 |\partial_e\log\mathcal W_f|
 \le\tfrac12\cdot24\cdot2592\cdot4=124416.
 \tag{20}
\]

The all-compact Hessian proof giving (5) applies unchanged at curved
staircase links: its two inverse bounds and all differentiated hopping
matrices are unitary-background estimates. Its Euclidean operator bound
is `A_2`; a sufficient scalar component row bound is `3 A_2`.
The color-scalar vacuum cancellation from that proof is **not** used.

Define the real scalar action whose exponential is the actual positive
lifted weight, up to the common constant from (2):

\[
 \mathcal H(u)=\mathcal S(u)-g^2\log\mathcal W_f(U(u)).
 \tag{21}
\]

There is a unique real stationary vector `v` in the declared small ball
solving the complete equation `mathcal H'(v)=0`. To see this, invert the
actual `mathcal S''(0)` as in (4), subtract its linear term, and retain
the full fine-Pfaffian force. If

\[
 g^2\le\frac1{24BA_2},\qquad
 2B(F\delta+124416g^2)\le r_*/2,
 \tag{22}
\]

the resulting map of the radius-`r_*/2` ball has Lipschitz constant at
most `1/16+1/8<1/4`. Its constant term has norm at most `r_*/4`;
the map stays inside that ball. The contraction theorem therefore gives

\[
 \boxed{\|v\|_\infty\le2B(F\delta+124416g^2).}
 \tag{23}
\]

This vector is not silently identified with the earlier gauge-only
stationary mean. The determinant force in (20) can be nonzero at a flat
holonomy, and is explicitly included in (23).

The following positive rectangle suffices for every estimate. Retain the
published C11 coupling restrictions at depth zero, and in addition take

\[
\begin{split}
 \delta\le\min\left\{
  \delta_*,\frac{r_*}{8BF},\frac1{7680BF},
  \frac1{61344\pi^2(2BFC_{\rm shift}+432)}\right\},\\
 g^2\le\min\left\{
  \frac1{24BA_2},\frac{r_*}{8B\cdot124416},
  \frac1{7680B\cdot124416},
  \frac1{61344\pi^2(2B\cdot124416C_{\rm shift}+A_2/2)}
  \right\}.
\end{split}
 \tag{24}
\]

All constants are inherited or displayed explicitly, strictly positive,
and independent of volume. These inequalities imply (22),
`||v||_infinity<=1/1920`, and

\[
 C_{\rm shift}\|v\|_\infty+432\delta+\frac12g^2A_2
 \le\frac1{30672\pi^2}.
 \tag{25}
\]

For every original principal coordinate vector `u`, set `w=u-v` in this
proof. Its link Euclidean norms are at most `2 pi+sqrt(3)/1920<3 pi`,
so (11) applies. Write (21) minus its value at `v` as the sum of the
exact second-order differences of its three terms. Their linear terms
sum to zero by the **actual** stationary equation. Use (11), (13), (19)
and the Pfaffian Hessian remainder. This proves the principal result:

\[
 \boxed{
 \frac1{30672\pi^2}\sum_e|u_e-v_e|^2
 \le\mathcal H(u)-\mathcal H(v)
 \le\left(\frac{217}{18}+\frac1{30672\pi^2}\right)
             \sum_e|u_e-v_e|^2.}
 \tag{26}
\]

The same inequalities hold if any chosen subset of coordinates differs
from `v` and the rest is held at `v`, on the same complete torus. Hence
`v` is also the unique global minimum in the original compact coordinate
domain, up to the measure-zero identifications of a principal logarithm.
No complete physical spinor, color, winding path or topological field was
removed to obtain (26).

## 5. Exact normalization and what this theorem leaves open

Let `N_f=244 V_c` and rescale all coordinates by `u=v+g phi`. The actual
lifted scalar normalization equals exactly

\[
\begin{split}
 &K_0^{4V_c}e^{-\mathcal S(v)/g^2}\mathcal W_f(U(v))g^{3N_f}\
 &\quad\times\int_{|v_e+g\phi_e|\le2\pi\ \forall e}
 \exp\left[-\frac{\mathcal H(v+g\phi)-\mathcal H(v)}{g^2}\right]
 \prod_e\frac1{16\pi^2}
 \left[\frac{\sin(|v_e+g\phi_e|/2)}{|v_e+g\phi_e|/2}\right]^2
 d^3\phi_e,\\
 &K_0=e^{4/g^2}/Z(4/g^2).
\end{split}
 \tag{27}
\]

The exponent in this unchanged integral lies between the two quadratic
forms in (26) divided by `g^2`. Its product Haar measure is explicit and
no scalar factor has been discarded. The forest orbit Haar variables
still have their original unit normalizations. Source-dependent factors
remain inside their joint integration, as required in the published C11
source correction.

This is the **lifted** normalization before the retained Majorana
integration. The physical partition also contains the complete retained
polynomial; it is not renamed as the positive scalar integral in (27).
The full source completion still uses `G=L^{-1}` and
`D_out=3-3QGQ^dagger`, with its exact mixed and coincident-source contacts.
Neither is replaced by an inverse of a physical massless operator.

The new result removes the extensive curved-staircase action and also
avoids a global volume loss from a linear fine-Pfaffian force. It supplies
a global relative stability input on the actual curved compact fiber.
It does **not** establish a connected representation of the mixed
GOOD/rough integral, a uniform physical retained-Pfaffian ratio, propagation
to the later references, the interacting critical trajectory, or C12
completion. Those remain separately identified proof obligations.
