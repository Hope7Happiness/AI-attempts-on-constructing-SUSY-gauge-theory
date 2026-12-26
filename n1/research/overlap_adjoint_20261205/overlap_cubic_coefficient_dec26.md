# The first coefficient of the alternating three-gluino stencil

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D03.2.2, D04.2,
D07.2, D08, D09, E11, E12.2 and F06. Li Botao, operator.
OpenAI Codex GPT-6 /root, 26 December 2026 UTC.
Input main **9de1549b46fc289eed6c4e8968b987d75211eaf0**.

* [Columns (1)–(15)](overlap_cubic_columns_dec26.md)
  **9bff64316881f4171cb42c547ecae0c6d7ffc640**.
* [Response (1)–(9)](overlap_cubic_response_dec26.md)
  **3a71fd8ea02fc89c7c70db7bebec124a8efd65ac**.
* [Clover and spin readings §§1–2](overlap_division_insertions_dec24.md)
  **580320f6fd4bbbce6466c0472710532b7ed59b82**.
* [Pole (1)–(3)](overlap_window_pole_dec25.md)
  **4aeccfbd196154aa6a6885ee2e334b5fca5e0674**.
* [Gauge (1)–(4)](overlap_window_gauge_dec25.md)
  **25bba83cdbfe256887b59afe61ea52c6561beb53**.
* [Bands (1)–(5)](overlap_occupied_bands_dec24.md)
  **f7332454fb005e30cec2a97a8cb97eaced2631b5**.
* [Short distance §§1, 5–6](overlap_short_distance_dec25.md)
  **d15ad761d9ce7ffdf0b246d21c0c47e56441c27b**.
* [Generation (2), (4), (12) and §7](overlap_generation_dec26.md)
  **665ec8161370442f24ec4a74efc49f2925192fb7**.
* [Collisions §3](overlap_composite_collisions_dec25.md)
  **6beabf2969ffbce3f02c11ff3830ccfe1aa00783**.

Use the estimates and the fitted massless four-axis
antiperiodic sequence of columns and response.
Use the axes $1,2,3,4$ in the order specified in
[November §116.2, p. 929](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**,
and the color basis $T_i=-\mathrm i\sigma_i/2$
of insertions, with $\sigma_i$ the three Pauli matrices.

## 1. Coefficient on the top coordinates

For spin indices $\alpha,\beta,\gamma$ of a fixed
chirality let $T_{\alpha\beta\gamma}$ denote the
unit direction of the stencil
$h^{-3}\epsilon_{ilk} X_\alpha^i X_\beta^l X_\gamma^k$
in $V_{9/2}$, with the specified alternating color
contraction. Its three spin labels are symmetric.
Here $1,2$ on a spin index denote the ordered
spin components **within** this chirality. Use
$X_1\cdot X_2$ in that order also for the
negative chirality. We do not introduce a minus
from the signed mass direction.

For $z\ne0$ put $n=z/|z|$ and let
$A_{\mu\rho}(z)$ be the block of the following
matrix on this chirality, for the increasing
plane $\mu<\rho$:
$$
 A_{\mu\rho}(z)
 =\frac{1}{\pi^2|z|^2}
     \left(\gamma_\mu\gamma_\rho
       -n_\mu\slashed n\gamma_\rho+n_\rho\slashed n\gamma_\mu\right)
           \big|_{\rm chirality}.                                   \tag{1}
$$
The slash uses the four Euclidean Clifford matrices.
For compact smooth separated $\phi,\chi$ put
$h(z)=\int\phi(y+z)\chi(y)\,d^4y$ as in generation
(12). This function is distinct from the constant
letter weight $h$. In the following coefficient
a pair of subscripts outside parentheses picks a
spin matrix entry with the plane held fixed.

**Theorem 1.** Use the two actual orientations of
columns Lemma 3 for the curvature-gluino component
$F_{\mu\rho}\cdot X_\alpha$ and the above bilinear.
In the integrated product of generation (4) let
$c^{[q]}$ be the coefficient of columns (9),
before discarding any null directions. On the
top field coordinates use $\sigma_q$ of generation
§1, namely $h\widehat S_q$ on the one-curl terms
and $h^3$ on the triple terms. With $K$ of columns
(11), for all sufficiently large $q$,
$$
 \begin{aligned}
 &\sqrt{\beta_q}\,\sigma_q^{-1} c^{[q]}_{9/2,0}\\
 &\quad=\int d^4z\, h(z)
 \left[-(A_{\mu\rho})_{21}T_{\alpha11}
      +\big((A_{\mu\rho})_{11}-(A_{\mu\rho})_{22}\big)T_{\alpha12}
      +(A_{\mu\rho})_{12}T_{\alpha22}\right]+O(L^{-K/2}).            \tag{2}
 \end{aligned}
$$
Component entries in the integral are evaluated
at $z$. The estimate is in the full space of
196 coordinates. Its constant is uniform in
the cutoff $N>q+K^2$ and in the selected periods.
No assertion about the vanishing of the lower
coordinates is needed.

The responses for the two chiralities in (2)
span eight independent directions in the limit.
This assertion concerns the short-distance
coefficient map. It does not presuppose injectivity
of the stencil map in the physical Hilbert space.

## 2. The momentum calculation and its sign

Take $I$ of response Proposition 2. Use the gauge
wave $e^{\mathrm i k\cdot y}$ of color $i$ on
the bilinear, so the current curl uses the wave
at $-k$. By gauge (3)–(4), with the generator
there scaled to $T_i$, response (7) gives for
the leg at $y$ and bond direction $\nu$
$$
 \begin{aligned}
  -M_0(k)^{-1}M_{1,\nu}(k,0)
   &=-\frac{-2\mathrm i\slashed k}{|k|^2}
               \frac{\mathrm i\gamma_\nu}{2}
                      (-\mathrm i\,\operatorname{ad}T_i)+O(1)\\
   &=\frac{\mathrm i\slashed k\gamma_\nu}{|k|^2}
                         \operatorname{ad}T_i+O(1).
 \end{aligned}                                                       \tag{3}
$$
At the current the linear curl multiplier is
$-\mathrm i(k_\mu\delta_{\rho\nu}-k_\rho\delta_{\mu\nu})$
to first order. The bond covariance has principal
term $4\delta_{\nu\nu'}/|k|^2$, since
$-\operatorname{Tr}(T_i T_l)/2=\delta_{il}/4$.
Contracting bond directions with the prescribed
Euclidean metric gives the spin symbol
$$
           4\,\frac{k_\mu\slashed k\gamma_\rho
                         -k_\rho\slashed k\gamma_\mu}{|k|^4}.       \tag{4}
$$
Both the orientation of the curl and the relative
minus in (3) matter.

The color action is
$(\operatorname{ad}T_i)^l{}_k=\epsilon_{ikl}$
by
$[T_i,T_k]=\sum_{\substack{1\le l\le3\\\mathrm{color\ basis}}}
\epsilon_{ikl}T_l$. Varying the first slot of
$X_1\cdot X_2$ gives
$\epsilon_{ikl} X_\alpha^i X_d^k X_2^l$
with spin coefficient $(A_{\mu\rho})_{1d}$.
Varying the second gives
$\epsilon_{ikl} X_\alpha^i X_1^l X_d^k$ with
$(A_{\mu\rho})_{2d}$. The same color contraction
is understood in both monomials. Keeping the
word order, the two spin contributions on
the ordered stencil coordinates are therefore
$$
       \sum_{\substack{d=1,2\\\mathrm{spin\ components}}}
        \big((A_{\mu\rho})_{1d}T_{\alpha d2}
                     -(A_{\mu\rho})_{2d}T_{\alpha1d}\big).
$$
This is (2). The dual on three slots divides
by the product of the spin multiplicity
factorials, precisely canceling the identical
contributions on evaluating a symmetric
stencil. The exponential sign of one odd
label and one even label is positive in
this order. A single odd triple has the
same external phase as this pair by
collisions §3. If rewritten on ordinary
centered fermions, a term on three $X$
has coefficient $-1$ times its exponential
coefficient in this odd block. Both sides
of (2) use the stencil coordinates.

## 3. Fourier transform off the diagonal

Use $d^4k/(2\pi)^4$ and the phase
$e^{-\mathrm i k\cdot z}$. Off the origin,
the inverse transform of $|k|^{-4}$,
up to a constant, is $-\log|z|/(8\pi^2)$.
Indeed use
$|k|^{-4}=\int_0^\infty s e^{-s|k|^2}\,ds$
and subtract the value at a second nonzero
point. The radial difference integral is
$$
 \frac1{16\pi^2}\int_0^\infty
        \big(e^{-|z|^2/(4s)}-e^{-|z'|^2/(4s)}\big)\frac{ds}{s}
                =-\frac{1}{8\pi^2}\log\frac{|z|}{|z'|}.
$$
One may first bound both ends of the heat
integral. Two derivatives remove the constant
and give absolutely convergent heat integrals
off zero. In particular
$$
 \mathcal F^{-1}\left(\frac{k_\mu k_\nu}{|k|^4}\right)(z)=
        \frac{\delta_{\mu\nu}-2n_\mu n_\nu}{8\pi^2|z|^2}.
$$
Substitution in (4) and
$\gamma_\rho\gamma_\mu=-\gamma_\mu\gamma_\rho$
give exactly (1).

We check that (4) is the only order $-2$
term in the actual comparison at $t$.
Keep one descendant in each of the two
flat columns before taking the average of
columns Lemma 1. Each such normalized path
has the prescribed constant reading and
uniform exponential kernel bound there.
For the current, the curl with its constant
external slot therefore has the indicated
linear symbol plus $O(|k|^2)$, including
the plaquette base shifts. For a bilinear
with one varying and one constant leg, the
vertex applied to the varied slot uses the
flat two-slot tensor at momenta $k,0$ or
$0,k$. Its value at zero is the original
pair in the projected spin blocks. Its
difference costs $C|k|$. The gauge
derivative of the completion itself has
bounded symbol, including variations of
projections, since the extra path lengths
cost position moments. This term bypasses
the internal $M_0^{-1}$ of (3). After a
curl and a gauge covariance it has order
at worst $-1$. These conclusions also
hold on reversing the two chiralities.
All statements concern the full cover
kernels at the start. The initial cut
errors are already in response (3).

With a smooth cutoff near the momentum
origin, the difference from (4) times
that cutoff has bounds
$$
             |\partial^\gamma \mathsf r(k)|
                       \le C_\gamma |k|^{-1-|\gamma|}
                         \quad(0<|k|\le1),                         \tag{5}
$$
and bounded derivatives elsewhere on the
periodic cube. Here $\mathsf r$ is the
remaining spin and color symbol before
the position sums. For the precision
inverse factor out $|k|^2$ on the rescaled
annulus and invert the uniformly positive
matrix there. For $M_0^{-1}$ use pole (3),
factoring out $|k|$ in $M_0$ on that same
annulus. The leading matrices are invertible
and all derivatives in the rescaled arguments
of each difference from the leading matrix
cost $C_\gamma |k|$, by the analytic strips
of bands and the stationary kernels. Apply
the inverse formula there, and the off-pole
bounds of pole §1 elsewhere. The open
kernels have moments of all fixed orders
by columns (3). This proves (5) uniformly
also for descendants along different paths.

At a lattice separation of length $R\ge1$
the bound per dyadic piece at radius $r$
is $C r^3(1+rR)^{-5}$ by (5), using five
integrations by parts on the rescaled
annulus. The sum is at most $C'R^{-3}$,
splitting at $r=1/R$. For the discarded
large-frequency part of the continuum
homogeneous expression the same proof
uses $r^2(1+rR)^{-5}$ with $r$ bounded
below, hence a bound $C R^{-5}$. This
last argument may first be made with
a smooth large cutoff and then in the
distributional limit off zero. Thus the
unweighted symbol computation at two
level-$t$ roots $u,v$ gives the matrix
$A_{\mu\rho}(u-v)$ with error
$C|u-v|^{-3}$. There is no estimate
needed on the coincidence diagonal.

## 4. The two volume factors

Write $\delta=a_t/a_q=L^{-H}$ and for
a center $x$ use
$y_u=(a_tu-x)/a_q$, $y_v=(a_tv-x)/a_q$.
The descendants in these cells lie within
$C\delta$ in these units. At each such
choice the reading is the same and the
weights sum to one at either root. Thus in
the leading term one can replace the two
profile evaluations by $\phi(y_u),\chi(y_v)$
at cost $C\delta$ before the common powers.
This follows from their bounded derivatives.
For large $q$ the enlarged supports still
give $|y_u-y_v|\ge\delta_1>0$. There are
at most $C\delta^{-8}$ pairs of roots.
The factors in $I(x)$ of response (8) are
$$
  \underbrace{\delta^{1/2}\delta}_{\text{two weights of columns (12)}}
       \ \underbrace{\delta^{-8}}_{\text{two position sums}}
       \ \underbrace{\delta^2}_{\text{degree of (1)}}
                                =\delta^{-9/2}.                     \tag{6}
$$
Precisely, multiplying $I(x)$ by
$\delta^{9/2}$ gives, up to $C\delta$,
the Riemann sum with weights $\delta^8$
of $\phi(y_u)\chi(y_v)$ times the stencil
combination from §2 at $y_u-y_v$. The
kernel error of §3 contributes at most
$C\delta^3$ per pair before (6). The
Riemann sum error is bounded by $C\delta$
in the weighted sum since the integrand
is smooth with compact support away from
the diagonal, independently of the grid
origin. Changing variables to
$z=y_u-y_v$ gives the integral of (2).

In passing from this scalar test to the
per-root reading at $j$ and then to the
top coordinates at $q$, the factors are
$$
  \underbrace{L^{K/2}}_{\text{top inverse step product}}
  \underbrace{L^{-9(H+K)/2}}_{\text{three exterior tests}}
  \underbrace{L^{4K}}_{\text{centers in one observation cell}}
  \underbrace{L^{9H/2}}_{\text{fine test (6)}}=1 .                   \tag{7}
$$
The derivative-profile and lower coordinates
do not feed into the top, by columns (15).
On multiplication by $\sqrt{\beta_q}$ and
conversion by $\sigma_q^{-1}$, the error
of response (9) together with the relative
matrix error is bounded by
$$
 C p_q\left(L^{-9K/10}+L^{-13K/10}
       +L^{K/2-H/100}+L^{-cK^2}+L^{-H}\right)
             +p_q^{C(1+H+K)}L^{K/2}\beta_q^{-1/2}
                         \le C' L^{-K/2}.                           \tag{8}
$$
The power $p_q$ allows the weight conversions
also in the nontriple coordinates. To obtain
the last inequality take logarithms and use
$\log p_q\le C(1+\log\log x_q)^2$ from short
distance (1) and $\beta_q\ge x_q/2$. The
estimate holds first on every history in
the indicated range. Fixed-$q$ coefficient
subsequences therefore inherit it. This
proves (2).

## 5. Smooth tests of full rank

Take nonnegative smooth bumps $\phi,\chi$
with integrals one supported in balls of
radius $1/16$ centered at $e_4/2,-e_4/2$
respectively. Take both radial about their
centers. The function $h$ from §1 is invariant
under independent sign changes and permutations
of the three spatial axes. On its support
$z_4\ge7/8$ and $|z|\le9/8$. For a spatial
plane $\mu<\rho$, all mixed terms of $n$ drop
out in (1) and
$$
 \int h(z)A_{\mu\rho}(z)\,d^4z
   =c\,\gamma_\mu\gamma_\rho\big|_{\rm chirality},
 \qquad
 c=\int \frac{h(z)}{\pi^2 |z|^2}
                  (1-n_\mu^2-n_\rho^2)\,d^4z
       \ \ge\ \frac{64}{81\pi^2}\frac{49}{81}>0 .                  \tag{9}
$$
This same $c$ works for all three spatial
planes. On **both** chiralities the blocks
on $12,23,13$ are respectively
$\mathrm i\sigma_3,\mathrm i\sigma_1,-\mathrm i\sigma_2$
by the ordered Clifford matrices of §116.2.
The three outputs of (2) divided by $c$ at
the limit are therefore
$$
 \begin{array}{c|l}
   12&2\mathrm i T_{\alpha12}\\
   23&\mathrm i(-T_{\alpha11}+T_{\alpha22})\\
   13&-T_{\alpha11}-T_{\alpha22}.
 \end{array}                                                       \tag{10}
$$
The determinant of the two rows on
$T_{\alpha11},T_{\alpha22}$ is $2\mathrm i$.
Using $\alpha=1,2$ gives all four triples
on each of the two chiralities. In particular
one may use just the last two spatial planes
for the rank test. These are fields in the
full list $V_{7/2}$ and need not belong to
one prescribed conserved-current direction.

Equation (10) breaks the free-field obstruction
of generation §7 in the indicated eight directions.
To conclude norm generation one must also span
the other coordinates, control any mixing and use
the volume estimate against arbitrary higher
spectators. No assertion on that further step
or on the mass gap is made here.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
