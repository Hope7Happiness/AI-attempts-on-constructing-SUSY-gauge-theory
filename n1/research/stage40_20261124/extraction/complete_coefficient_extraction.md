# Complete marked coefficient extraction after the actual GOOD integration

**24 November 2026. Human operator: Li Botao. AI author: GPT-6 Astra Pro,
extraction agent. A bounded C13 theorem; the compact complement is still
required for a full-law statement.**

This note uses the exact output of
[`curved_operator_extension.md`](../../stage35_followup_20261124/gauge/curved_operator_extension.md),
sections 4–6, at proof commit
`724a2c5c7779f23ca1ae4438220ff155008e53eb`. Its hypotheses, including the
declared input coefficient norm and its parameter rectangle, are unchanged.
Every actual Gaussian-ball and nonroot forest-Haar integral in GOOD has
already been performed. No additional conditional expectation is assumed
to factor.

## 1. Exact full output, including its scalar coefficient

Keep all notation from that theorem: `V_c` is the number of coarse sites,
`N_f=244 V_c`, `T_*` is its complete inverse Hessian square root, `L_*` is
its complete lifted Majorana matrix, and `D_out,*` is its actual retained
quadratic kernel. Let `V_GOOD` denote its connected logarithm after the
single joint product integral. This is an even polynomial in all retained
and odd-source variables, analytic in the declared bosonic variables.

The logarithm of the complete GOOD output is exactly

\[
\begin{aligned}
 &V_c\left[
 732\log g-610\log2-122\log\pi-6\log3
 +244\log p_R+\frac{16}{g^2}-4\log Z(4/g^2)\right]\\
 &\quad+\log\det T_*
 -\frac{\mathcal S_j(u_*;\bar U)}{g^2}
 +\sum_{e\,\mathrm{nonforest}}\log J(u_{*,e})
 +\log\frac{\operatorname{Pf}(CL_*)}{\operatorname{Pf}C}\\
 &\quad-\frac12\chi^TC D_{{\rm out},*}\chi
 +V_{\rm GOOD}(\bar U,\chi,\eta).
\end{aligned}                                                     \tag{1}
\]

Here `Z`, `p_R` and `J` are exactly the normalized compact-kernel integral,
Gaussian-ball probability and Haar Jacobian of the source theorem; no
normalization is changed. In particular

\[
 p_R=\operatorname{erf}(R/\sqrt2)
       -\sqrt{2/\pi}\,R e^{-R^2/2},\quad
 R=g^{-1/8},\quad
 J(u)=\left[\frac{\sin(|u|/2)}{|u|/2}\right]^2.
                                                               \tag{2}
\]

The constants in (1) follow from the actual `244 V_c` complete fine links:
`3 N_f=732 V_c`, `3 N_f/2=366 V_c`, and
`366 log(2 pi)-244 log(16 pi^2)=-610 log 2-122 log pi`.
The logarithms use their positive real values and the same analytic
continuations as the source proof.

Consequently the scalar term cannot be inferred from a norm that ignores
the vacuum. Its explicit extensive part, both full determinants, the Haar
factor and the scalar part of `V_GOOD` all remain. The quadratic interaction
is the quadratic coefficient of `V_GOOD` together with the entire displayed
`D_out,*`; replacing that coefficient by the conditional mean Dirac matrix
would discard generated terms. Every retained degree four and higher is
contained in `V_GOOD`.

## 2. All degrees and all source marks at once

Use the exact connected supports `Y` furnished by the source theorem. A
canonical retained monomial `chi_I` is the ordered product of the distinct
retained coordinates in a finite set `I`. Write `alpha` for the complete
list of source powers and `beta` for the complete list of coarse analytic
coordinate powers. Odd-source powers are zero or one; bosonic powers are
nonnegative integers. Thus, coefficientwise,

\[
 V_{{\rm GOOD},Y}
   =\sum_{I,\alpha,\beta}
      v_{Y,I,\alpha,\beta}\,\chi_I\eta^\alpha u^\beta .
                                                               \tag{3}
\]

The notation in (3) specifies coefficients of the **entire** polynomial;
it does not replace the field by a subset of its coordinates. Every
variable appearing in a coefficient and every marked insertion lies in
its declared support. Let the positive mark radii be `rho_l`, and use the
source theorem's common positive coarse analytic radius `rho_out`. Its
retained radius is two.

For brevity only within the estimates below, `epsilon_out` denotes the
already proved explicit number

\[
 \epsilon_{\rm out}
 =2\left[
  c_Gg^{5/8}+c_Hg^{7/8}+2C_F\epsilon_F
  +100C_{\rm sub}\Lambda(Q+1)(r+r^2)
 \right].                                                       \tag{4}
\]

The last summand is exactly the complete central-source bound in equation
(16b) of the source proof: its `r` is the full induced source radius,
including all forest dependence, and its `Q` is the source proof's
coefficient row bound. It is distinct from the forest matrix in the
companion note, where `Q` always denotes that matrix. The mark radii and
the parameter rectangle are precisely those selected in the source proof.

The complete estimate is

\[
\boxed{
 \sup_x\sum_{Y\ni x}e^{a|Y|}
 \sum_{I,\alpha,\beta}
 |v_{Y,I,\alpha,\beta}|\,
 2^{|I|}\prod_l\rho_l^{\alpha_l}\rho_{\rm out}^{|\beta|}
 \le\epsilon_{\rm out}.}
                                                               \tag{5}
\]

In particular, for every retained degree `n` and every complete specified
pair of powers `alpha,beta`,

\[
\boxed{
 \sup_x\sum_{Y\ni x}e^{a|Y|}
 \sum_{|I|=n}|v_{Y,I,\alpha,\beta}|
 \le
 2^{-n}\prod_l\rho_l^{-\alpha_l}
 \rho_{\rm out}^{-|\beta|}\epsilon_{\rm out}.}
                                                               \tag{6}
\]

This includes mixed odd retained degrees beside odd sources. Only the
source-free retained degrees are necessarily even. A bound stated just for
even retained degrees would miss such contacts.

For any positive retained radius `h_chi<=2`, keep the same complete source
and coarse analytic radii. The sum of all terms of retained degree at least
`n` obeys

\[
\boxed{
 \|\text{all retained degrees at least }n\|_{a,h_\chi,\rho}
       \le (h_\chi/2)^n\epsilon_{\rm out}.}
                                                               \tag{7}
\]

Proof: every term in that sum receives the factor
`(h_chi/2)^|I| <= (h_chi/2)^n` relative to (5). Summing the remaining
nonnegative coefficient weights proves (7) directly. There is no Wick
factorial, series truncation or assumption about a maximal retained
degree independent of the volume. In particular all fourth, sixth and
higher source-free degrees are controlled simultaneously.

Changing a positive norm radius does not change a coefficient or remove a
source. Equations (6)–(7) continue to specify every original coefficient.

## 3. Quantitative local quadratic extraction on a fixed path convention

This paragraph gives a definite scheme for the source-free quadratic
interaction at the flat coarse field, while keeping the entire residual
kernel. Resolve each complete connected-support coefficient into its
ordered pair of endpoints. Use the **complete family** of shortest paths
inside its support between them, dividing the occurrence coefficient by
the number of these paths. Reversal and translation permute this complete
family, including tied paths around a periodic direction. No individual
shortest-path choice is assumed to have both properties. Every path has
length at most `|Y|-1`, and the sum of its reciprocal multiplicities is one.

At flat coarse links, translations and constant color rotations of the
complete GOOD construction still act. The preceding path convention can be
applied relative to the first endpoint, so it is translation covariant.
The quadratic interaction can be written

\[
 \frac12\sum_{x,y}\chi_x^TC\,
       M_{\rm GOOD}(x,y)\,\chi_y .                              \tag{8}
\]

Every support occurrence remains in `M_GOOD`; parallel occurrences and
windings are not combined until after their path displacement is assigned.
Divide a fine-path displacement between coarse roots by three to express
it in coarse lattice units. For a lift `r=y-x+nL`, where `L` lists the
coarse periods, multiply its assigned matrix coefficient by
`(-1)^n_0` as well as its reciprocal path multiplicity. This compensates
the coordinate-frame temporal seam sign: at every allowed thermal momentum,
`exp(i p dot r)=(-1)^n_0 exp(i p dot (y-x))`, so their product recovers
exactly that assigned share of the original matrix coefficient. Original
winding and holonomy dependence already in that coefficient is retained.
For this paragraph `M_GOOD(p)` is the full sum of these compensated
coefficients times `exp(i p dot r)`. Its actual allowed
periodic/antiperiodic momenta therefore give exactly the original
finite-volume kernel symbol. Evaluation
and differentiation at zero define local coefficients of this extraction
scheme; they do not posit a physical zero temporal momentum or remove the
antiperiodic spin structure.

The relation to (5) has one explicit factor two: a complete ordered skew
matrix counts each canonical quadratic monomial twice. Consequently

\[
 \sum_{\text{all occurrences at a fixed first site}}
    e^{a|Y|}\|C M_{{\rm GOOD};Y}(x,y)\|_{\rm entry\ sum}
       \le\frac{\epsilon_{\rm out}}2 .                         \tag{9}
\]

All twelve internal rows and columns occur. Since `C` is unitary, its
operator norm costs no additional factor. The elementary inequality
`t^k exp(-a t)<=k! a^{-k}` gives the full displacement moments

\[
 \sum_{\text{all occurrences at a fixed first site}}
  |\text{displacement}|_1^k
  \|M_{{\rm GOOD};Y}(x,y)\|
       \le\frac{k!}{2a^k}\epsilon_{\rm out},\qquad k\ge0.
                                                               \tag{10}
\]

Keep the full spinor matrices in the identity

\[
\begin{aligned}
 M_{\rm GOOD}(p)
 ={}&M_{\rm GOOD}(0)
     +\sum_{\mu=0}^3p_\mu\partial_{p_\mu}M_{\rm GOOD}(0)\\
 &+\sum_{\text{all path occurrences}}
 M_{{\rm GOOD};Y}(x,y)
 \left(e^{ip\cdot\text{displacement}}
             -1-ip\cdot\text{displacement}\right).
\end{aligned}                                                    \tag{11}
\]

The last line is retained exactly. For real `p`, the integral Taylor
identity gives

\[
\begin{aligned}
 &\|M_{\rm GOOD}(0)\|\le\epsilon_{\rm out}/2,\\
 &\|\partial_{p_\mu}M_{\rm GOOD}(0)\|
       \le\epsilon_{\rm out}/(2a),\\
 &\left\|M_{\rm GOOD}(p)-M_{\rm GOOD}(0)
             -\sum_{\mu=0}^3p_\mu\partial_{p_\mu}M_{\rm GOOD}(0)
       \right\|
       \le\frac{\epsilon_{\rm out}}{2a^2}|p|_\infty^2.
\end{aligned}                                                    \tag{12}
\]

The complete reversed path family gives the exact Majorana transpose symmetry at
zero and the opposite symmetry at first derivative. Constant SU(2) color
rotations leave only the invariant color quadratic form. Accordingly the
six mass matrices and the forty derivative matrices in
[`forest_symmetry_and_channels.md`](forest_symmetry_and_channels.md),
section 4, give the complete local quadratic coefficients of this scheme.
Their coefficients are fixed by the ordinary normalized Clifford traces:
divide the full spinor-color trace by twelve and contract with the adjoint
of the specified Clifford matrix. For a derivative coefficient include
the factor `1/i` because the symbol uses `exp(i p dot displacement)`.
Each such Clifford matrix is unitary, so (12) bounds every mass coefficient
by `epsilon_out/2` and every first-derivative coefficient by
`epsilon_out/(2a)`. These are actual GOOD correction bounds; the full
reference quadratic in (1) must still be added with its exact sign.

The coefficients depend on this declared path/extraction convention.
Another convention changes the displayed local coefficients and the exact
remainder together. Neither convention asserts restored coordinate
symmetry, a tuned critical mass, or a nonperturbative many-step recursion.

## 4. What is needed to use these estimates on the complete compact output

The exact density is the sum of its GOOD and complementary integrals.
A small marginal probability for one bad link does not bound the logarithm
of that sum in (5). On a volume growing to infinity, the event that at least
one link is bad need not have small probability even when each local
probability is small.

The missing usable input is a **connected representation** of the complete
relative compact contribution, with the same scalar normalization, full
retained Gaussian and every original source coefficient, whose logarithm
has a finite rooted norm on the same positive radii. If that norm is
`epsilon_compact`, adding its exact connected logarithm to `V_GOOD` changes
the right sides of (5)–(12) to the corresponding expressions with
`epsilon_out+epsilon_compact`. This is an elementary conditional implication,
not a proof that `epsilon_compact` exists or is small. A global ratio bound
growing exponentially with volume cannot fill this premise.

The new compact coercivity calculation elsewhere in this stage40 packet can
supply input to that missing estimate. It does not by itself provide the
connected representation or its gauge-background and scale uniformity.

For the gauge part, (6) gives every complete local chart coefficient and
its source derivatives. Reducing those coefficients to the 21 curvature
tensors while controlling the complete gauge-covariant remainder still
requires the full operator-extraction argument; it is not supplied by a
field-dimension count. In particular a global topological-angle coefficient
cannot be determined just by differentiating a perturbative flat-connection
two-point symbol. Its sector information must stay in the full density.

Therefore this packet proves complete coefficient retention and explicit
GOOD-sector quadratic/higher-degree bounds, corrects the symmetry interface,
and identifies the remaining full-law hypothesis. **C13 remains partial and
earns zero points.** No density is replaced by a conditional mean operator,
and no constant, source contact, winding or higher fermion coefficient is
discarded.
