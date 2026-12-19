# The upper Wilson kinetic bound with the additive one-loop coefficient

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and C18
at B08, D01 and E07. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior repository inputs at
**8ee87dd7b868d244ba638e31a1dd2d58d59bf86b**.

Use the [Wilson path identities](../joint65_20261211/averaged_curvature_count_dec12.md)
from [November Gap, lines 21–216](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L216).
Keep the same periodic gauge links and real spin seams as
[spatial features](wilson_spatial_features_dec19.md) and
[spatial contacts](wilson_spatial_contacts_dec19.md) at
**9aa599ad64ba1ab3cab1ba18888d46686463882b**.
The form proof allows unitary flat phases. Write $D_0=D_W(0)$,
$K=\operatorname{Re}D_0$ and $H_m=\mathrm{chir}\,D_W(m)$.
For the [original coefficient](wilson_one_loop_exclusion_dec13.md)
use the momentum functions of spatial contacts §2, so
$$
 \alpha_*=2G_0+4I_W
  =\int_{[-\pi,\pi]^4}\left(\frac2{\hat q^2}
                          +\frac4{F(q)}\right)\frac{d^4q}{(2\pi)^4}.
$$

## 1. Statement

Tile in each direction by intervals of $L_a$ through $2L_a$
bonds with $L_a$ dyadic between $16\sqrt\beta$ and $32\sqrt\beta$.
For each fixed $\epsilon>0$ there are fixed $\rho,C$ such that
on every field, for all sufficiently large $\beta$,
$$
 \boxed{\displaystyle
      K\le \rho H_0^2+(\alpha_*+\epsilon)g^2 1+C Q .}                \tag{1}
$$
Here $Q$ is a sum of orthogonal projections, not necessarily
mutually orthogonal. Each term is determined by links of one
closed cell $B$ and acts within its fixed enlargement. It is
the identity in spin tensored with a real symmetric projection
for real seams, transported by the flat phases otherwise.
There are boundedly many terms per cell, $\|Q\|\le C$. Include
coordinate projections on all vertices within any fixed radius
of elementary faces of chord greater than any fixed positive
threshold, and on the marked sites of
[plane phase §3](wilson_plane_phase_dec19.md) for the regular
tiling. These additions are allowed by enlarging constants.

Let $h_B$ be the sum of the ranks charged to $B$, including
the corresponding tests on all coordinate reflections.
There is a local integer upper bound $h_B^+$ valid at once on
all link assignments within $\beta^{-100}$ per link of the
given field. For regular gauge periods $2L_a\mid N$,
$\beta/\log N$ in a compact positive interval, any list of
cells of bounded site multiplicity, and positive integers $j_B$,
$$
 \boxed{\displaystyle
 \mathbb P_{\rm g}\{h_B^+\ge j_B\ \text{for all listed cells}\}
 \le \exp\!\left(-\frac{c\beta}{\ell^8}
                       \sum_{\substack{B\\\mathrm{listed}}}j_B\right).} \tag{2}
$$
It suffices to use any fixed reflection-invariant upper bound
constructed below with the indicated moments. The deterministic
estimate (1) needs no regular divisibility. The probability
in (2) is pure Wilson.

## 2. The two free symbols and the required contact

Choose $\lambda>1$ close to one and $\rho>\lambda$ large.
Compare the Hermitian operator
$$
          \mathcal L=\rho D_0^\dagger D_0-\lambda K
$$
to $A$ of [spatial contacts (6)](wilson_spatial_contacts_dec19.md).
They have the **same** free scalar symbol $l=\rho F-\lambda W$,
positive off zero. Choose $M$ larger than both uniform norm
bounds and fix $p(y)=(1-y/M)^n$, $f(y)=y p(y)^2$ for an
integer $n$ to be chosen. Since $f(y)\le y$ also for $y<0$,
$$
    \mathcal L\ge f(A)+B,\qquad B=f(\mathcal L)-f(A).                \tag{3}
$$
In formulas involving $B$ as an operator below we denote
a grid cell by $B_{\rm cell}$.

Let $b_B$ be the infinite periodic Maxwell mean of the
coefficient of $g^2$ in the constant-column pairing of $B$
per site for a unit column, with links of angles $gA'$ as in
spatial contacts. We compute it before estimating the
nonconstant columns. Let $S$ be either $\mathcal L$ or $A$,
and $S_1,S_2$ its coefficients of $g,g^2$. For constant $w$
the second coefficient of the pairing with $f(S)$ is
$$
 \langle w,S_2 w\rangle-\left\langle S_1 w,
                    \frac{1-p(l)^2}{l}\,S_1 w\right\rangle .         \tag{4}
$$
The fraction acts in Fourier variables, with its continuous
extension at zero. In every power of degree at least two,
the only surviving two variations must be at its two ends.
Their multiplier is $(f(l)-l)/l^2$. The linear term in
$f$ supplies $S_2$. This proves (4), with the volume division
understood only when taking the mean.

For both maps, $S_1 w$ at nonzero momentum has multiplier
bounded by $C_\rho|\hat q|$ on the angles. For a squared
output norm only the derivative of the output on the
constant followed by the free adjoint occurs, and the latter
vanishes at zero. This also applies to the difference defining
$\mathcal L$. With covariance $\Pi(q)/\hat q^2$ per color,
$\Pi(q)=1-\hat q\hat q^T/\hat q^2$, (4) is dominated per
mode by $C_\rho/\hat q^2$. As $n\to\infty$ it gives the
stationary quadratic cost after minimizing over the first
variation of the column. This uses $l>0$ at each nonzero
mode, and zero angles at zero momentum. The Riemann and
integral limits follow by the shell bound in
[residual symbol §2](wilson_residual_symbol_dec13.md).
For $A$ this is exactly $a_A$ of spatial contacts §2.

For $\mathcal L$ let $U(q)w$ be the first variation of the
Dirac output there, with $L_j$ cross product by color vector
$j$ and $\gamma_\mu$ the Wilson spin matrices,
$$
 U(q)w=\sum_{\substack{\mu,j\\\mathrm{axes,\ colors}}}
 A_\mu^{\prime j}(q)L_j
       (\gamma_\mu\cos(q_\mu/2)-\mathrm i\sin(q_\mu/2))w .
$$
On transverse angles the sine term and the mixed edge term
against a gradient vanish. Denote the free Dirac multiplier
by $D_0(q)$, $D_0(q)D_0(q)^\dagger=F(q)1$. The mode objective
for a column variation $\phi$ is
$$
 \rho\|D_0(q)\phi+U(q)w\|^2
      -\lambda W(q)\|\phi\|^2
      -\tfrac{\lambda}2\|(A'(q)\times)w\|^2 .
$$
Its minimizer is $-\rho D_0(q)^\dagger U(q)w/l(q)$,
so the value is
$$
 -\lambda\left(\tfrac12\|(A'(q)\times)w\|^2
          +\frac{\rho W(q)}{\rho F(q)-\lambda W(q)}\|U(q)w\|^2\right).
$$
Hence the limiting mean of this value is
$$
 -\lambda\int_{[-\pi,\pi]^4}\left(
 \frac3{\hat q^2}+
 \frac{2\rho W(q)}
      {\hat q^2(\rho F(q)-\lambda W(q))}
     \sum_{\substack{\mu\\\mathrm{axes}}}
        \cos^2(q_\mu/2)\Pi_{\mu\mu}(q)\right)\frac{d^4q}{(2\pi)^4}.
                                                                    \tag{5}
$$
Indeed $\sum_{j\ \mathrm{colors}}L_j^\dagger L_j=2\,1$ and the
symmetric covariance cancels the mixed Clifford products.
The spin and color result is a scalar also at finite $n$ in
the mean of (4), by the same calculation. For $A$ this follows
by spin independence. As $\rho\to\infty$ the second integrand
term tends to $4/F(q)-1/\hat q^2$ by residual symbol (4),
with denominator now approached from below. It is dominated
by $C/\hat q^2$ for $\rho>\lambda$ since $F\ge2W$.
Consequently
$$
     \lim_{\rho\to\infty}\lim_{n\to\infty}(a_A+b_B)
                              =-\lambda\alpha_* .                   \tag{6}
$$
This calculation alone is a Gaussian identity. The following
steps give the form inequality in the compact gauge theory.

## 3. Localizing the linear curvature

Here all stencil lengths are finite and fixed **before**
taking $\beta$ large. Constants for error bounds may depend
on them. For each positive axis pair use $y$ for the lower
face corner, $F_y=\operatorname{Im}U_f$ starting with the
first axis, and include an implicit separate copy of the
construction for each of the six pairs. Write $P_{yx}$ for
a chosen shortest coordinate-order adjoint transport from $x$
to $y$ with the flat phase. It acts trivially on spin apart
from that phase. Distinct paths with the same ends differ
in norm by at most a constant times the largest face chord
in their fixed box, by adjacent interchanges.

Put $V_0=\mathcal L-A$. A fixed translation-invariant path
expansion of $V_0$ is a sum of elementary path differences
with fixed spin coefficients. Indeed sort each signed word
by axes, exchanging adjacent distinct directions, then
cancel inverse steps. The coefficients at each final
displacement sum to zero by the free symbol identity.
Each exchange inserts a single based face or inverse, with
common prefixes and suffixes. Rebase at its lower corner
as in [line sign §2](wilson_line_sign_dec19.md). Thus a
pairing is between two columns transported to $y$, with
matrix a fixed spin coefficient times
$\operatorname{Ad}U_f^{\pm1}-1$. In the adjoint three-space
with $U_f=r+F_y$ this last difference is
$$
       \pm 2r(F_y\times)+2(F_y\times)^2 .
$$
Replacing $r$ by one leaves an error in the linear term
bounded by $2 E_f |F_y|$. Choose the symmetrized expansion
of $V_0$ by averaging it with its adjoint. Then expand
each difference of powers in $B$ by
$$
 \mathcal L^k-A^k=
   \sum_{\substack{p'+q'=k-1\\\mathrm{nonnegative\ powers}}}
               \mathcal L^{p'} V_0 A^{q'}
$$
and again average with the adjoint. The words on the two
sides merely lengthen the transports to the face.
This construction specifies a first variation in a **formal
independent** face variable before imposing any curl relation.

For each displacement $t$ let $C_t(F_y)$ be the free row at
$y+t$ applied to a constant column, in the terms linear in
this face. Thus these matrices have the cross product as
their only color factor. Their Fourier transform in $t$ is
$$
        \widehat C(q)=p(l(q))^2\,\widehat C^{\,0}(q),                \tag{7}
$$
where $C^0$ uses $V_0$ alone. In the displayed power sum a
constant input kills every nonzero right power and the left
power multiplies the output by $l(q)^{k-1}$. On the adjoint
list only zero left power survives before taking adjoints.
Both give (7), since the formal face expansion of $V_0$
was itself symmetrized. In particular
$H(F)=\sum_{t\ \mathrm{displacements}} C_t(F)$ is Hermitian
and independent of $n$. It is the matrix on two constant
columns for that face.

Subtract from $\langle v,Bv\rangle$ the sum over cells and
axis pairs of the midpoint pairing $\mathcal S'_{B_{\rm cell}}$
of spatial features §3, using precisely $H$ in place of its
matrix function. Each face is used once, with time the
first axis and the spatial box of the lower corner. If
$I_y$ is the smallest spatial box of this corner on its
slice, write $|I_y|$ for its number of sites. Uniform
averaging over the anchor gives the new first row
$$
           C_{y,t}=C_t-\frac{\mathbf1_{\{y+t\in I_y\}}}{|I_y|}H,
       \qquad \sum_{\substack{t\\\mathrm{displacements}}} C_{y,t}=0 .
                                                                    \tag{8}
$$
Both parities were included, so no extra factor multiplies
the uniform term. Call the subtracted form $\mathcal S$.

### A finite primitive of arbitrarily small squared norm

For each $y$ choose matrices $J_{y,t,\mu}$, linear functions
of a face vector with the same color structure, such that
$$
 C_{y,t}=\sum_{\substack{\mu\\\mathrm{axes}}}
             (J_{y,t,\mu}-J_{y,t-\hat\mu,\mu}),\qquad
 \sum_{\substack{t,\mu\\\mathrm{displacements,\ axes}}}
                       \|J_{y,t,\mu}\|_{\rm HS}^2\le \delta^2 .       \tag{9}
$$
Here $\hat\mu$ denotes a positive unit step and the squared
norm sums the entry squares on an orthonormal basis of face
vectors. Given $\delta>0$ take $n,L$ sufficiently large at
fixed $\rho,\lambda,M$. The primitive is supported in a fixed
radius and chosen from a fixed finite list.

In fact the minimum squared norm in square-summable sequences
is the integral of $\|\widehat C_y(q)\|_{\rm HS}^2/\hat q^2$
against $d^4q/(2\pi)^4$. Divide by the squared length of the
Fourier divergence row and multiply by its adjoint. The
part (7) tends to zero in this norm by dominated convergence,
since $\widehat C^{\,0}$ is bounded and $l>0$ off zero.
The uniform box transform in (8) has modulus at most one
and at most $2/(L|1-e^{\mathrm i q_\mu}|)$ in each spatial
axis with nonzero denominator. This gives convergence to
zero almost everywhere uniformly over box sizes and positions
relative to $y$, with integrable majorant $C/\hat q^2$.
For finite support first take any finite primitive by moving
each coefficient to the origin on a coordinate path, using
(8). Its difference from the minimizer is divergence-free.
For a divergence row $d(q)$ the trigonometric polynomial matrix
$\hat q^2 1-d(q)^\dagger d(q)$ maps into its kernel.
Cut a divergence-free square-integrable field off a small
ball about zero, divide by $\hat q^2$, approximate in
$L^2$ by trigonometric polynomials and apply that matrix.
This approximates the difference by finite divergence-free
sequences. All steps can use real spatial coefficients on
the original matrix components, by conjugate symmetrization.
For fixed $L,n$ only finitely many arrays (8) occur. This
proves (9) without using inverse powers of the physical box
size.

## 4. Exact redistribution and quadratic errors

We detail how the formal calculation gives an inequality
on actual links. Write $e_y$ for the maximum fundamental
face chord on a sufficiently large fixed box about $y$.
Write $d_y(v)$ for the square root of the sum of squared
covariant first differences there. Enlarge these boxes once
to cover all paths in (9) and their comparisons. We will use
matrix functions $R_y$ satisfying (1) of spatial contacts,
and a remainder bounded per face by
$$
             C\big(e_y d_y(v)^2+e_y^2|v(y)| d_y(v)\big).            \tag{10}
$$
The exact quadratic part of the $R_y$ will be accounted
for below. In particular an error of order $e_y^2|v(y)|^2$
cannot be dropped.

In each face term of $B$ the left and right columns at $x$
are of the form $P'_{yx}v(x)$ for actual paths. In a
midpoint term both paths are the inverse anchor path, using
the normalized midpoints with spin phases. They are unitary
and differ from $P_{yx}$ by at most $C e_y$, since a normalized
midpoint differs from the starting link by at most the chord
between the two slice links up to a fixed factor, including
the convention at a zero midpoint. In either case use exactly
$$
 P'_{yx}v(x)=v(y)+(P_{yx}v(x)-v(y))+
 (P'_{yx}P_{yx}^{-1}-1)v(y)
 +(P'_{yx}P_{yx}^{-1}-1)(P_{yx}v(x)-v(y)).
$$
The last three terms have norms at most
$C d_y(v), C e_y|v(y)|, C e_y d_y(v)$ respectively.
All original matrices vanish to first order or higher in
the face chord. Keep every term containing no difference
of columns as an onsite pairing, and keep single differences
with only the first variation in $F_y$ as coefficient.
Every omitted term satisfies (10). By (8) the onsite linear
parts cancel. The remaining onsite matrices are bounded by
$C e_y^2$, are covariant and smooth near identity, hence
are allowed $R_y$. Symmetrization combines the single
differences exactly into
$$
   2\operatorname{Re}\sum_{\substack{t\\\mathrm{displacements}}}
      \langle P_{y,y+t}v(y+t)-v(y),C_{y,t}(F_y)v(y)\rangle .
$$

Use (9). For $x=y+t$, $x'=x+\hat\mu$, the difference of
the two first arguments is
$$
 P_{yx}v(x)-P_{yx'}v(x')
 =-P_{yx}(\nabla_\mu v)(x)+
               (P_{yx}T_{xx'}-P_{yx'})v(x') .
$$
Here $T_{xx'}$ carries $x'$ to $x$. The last matrix has
norm at most $C e_y$. Replace $v(x')$ there by
$P_{yx'}^{-1} v(y)$, retaining the resulting quadratic
onsite contact in $R_y$ with its sign, and charging the
error to (10). In the first term replace the second slot
$v(y)$ by $P_{yx}v(x)$ at cost $C e_y d_y(v)^2$.
Thus with $R_y$ now including these exact contacts we have
$$
 \begin{aligned}
 \langle v,Bv\rangle-\mathcal S(v)
 &=\sum_{\substack{y\\\mathrm{face\ starts}}}
          \langle v(y),R_y v(y)\rangle
    -2\operatorname{Re}\sum_{\substack{x,\mu\\\mathrm{edges}}}
           \langle\nabla_\mu v(x),G_\mu(x)v(x)\rangle+\mathcal E,\\
 G_\mu(x)&=\sum_{\substack{y,t:\,y+t=x\\
                          \mathrm{faces,\ displacements}}}
              P_{yx}^{-1}J_{y,t,\mu}(F_y)P_{yx},
 \qquad |\mathcal E|\le C\sum_{\substack{y\\\mathrm{face\ starts}}}
             (e_y d_y(v)^2+e_y^2|v(y)| d_y(v)).
 \end{aligned}                                                       \tag{11}
$$
Take Hermitian parts of onsite terms in this real identity.
Flat phases cancel in the onsite matrices and in $G_\mu$.
All functions arise from finite lists. The local sizes and
offsets at the finitely many neighboring sites take finitely
many values. This need not be a translation-invariant tiling.

## 5. Computing the accumulated contacts

For fixed $\rho,\lambda,M$, the constant in the next
Maxwell bound is independent of $n,L$ and of the radius of
the chosen primitives. Use a tile $R$ from spatial contacts,
and $G_{\mu,1}$ for the coefficient of $g$ in $G_\mu$.
As $\beta\to\infty$ after fixing the finite stencils,
$$
 \frac1{|R|}\sum_{\substack{x\in R,\mu\\\mathrm{edges}}}
       \mathbb E_{\rm Maxwell}\|G_{\mu,1}(x)\|_{\rm HS}^2
                  \le C\delta^2+o(1).                              \tag{12}
$$
At this order the transports in $G_\mu$ are identities and
$F_y$ contributes one half the oriented curl in the Pauli
angle convention. The covariance on the **whole** list of
curls is a contraction. Apply it separately at each output
entry. Sum the squared coefficient norms first over $x,\mu$
for each input face using (9). Only faces within a fixed
radius of $R$ occur, numbering at most $6|R|+O_{n,L,J}(r^3)$.
Here $J$ denotes the fixed choice in (9). This is the reason
a small squared norm per **input** suffices. It would not
give a common pointwise bound at every output.

Evaluate (11) on a unit constant column in the periodic
transverse Maxwell calculation, taking the coefficient of
$g^2$. All terms of (10) have zero coefficient because the
column differences are $O(g)$ at fixed angles. This statement
also holds term by term in the derivation of (11), whose
remainders are smooth near identity. Every midpoint contribution
has mean zero since it is linear in a transported color vector
and the expectation of that vector is invariant under all
color rotations. The term with one gradient has mean in
absolute value at most $C\delta+o(1)$ per site on $R$ by
(12), Cauchy–Schwarz and the finite one-link variance
$\int 3/\hat q^2\,d^4q/(2\pi)^4$ per color. Moving from
the original starting sites of the constant-column expansion
to the sites used in (11) changes the mean on $R$ by
$o(|R|)$ in total. Indeed each move has fixed range, each
coefficient has finite Gaussian expectation in absolute
value by the bounded one-link variance, and only a fixed
thickness of the tile boundary is affected. One may make
this calculation on any auxiliary periodic cube containing
the enlarged tile, extending the finite pattern arbitrarily
outside. The calculation concerns local Taylor coefficients
with their actual path order.

It follows for every unit column, uniformly over tiles, that
the averaged quadratic mean of the onsite terms in (11)
is bounded below by $(b_B-C\delta-o(1))1$. For any fixed
$\kappa>0$ the one-gradient term itself is bounded in
absolute value by
$$
 2\kappa\langle v,Kv\rangle+
  \kappa^{-1}\sum_{\substack{x,\mu\\\mathrm{edges}}}
                   \|G_\mu(x)v(x)\|^2 .
$$
Thus use spatial contacts (3) on the sum of $R_y$ at each
site minus $\kappa^{-1}\sum_{\mu\ \mathrm{axes}}G_\mu^\dagger G_\mu$
there. Its average in (2) of that note is at least
$$
               b_B-C\delta-C\kappa^{-1}\delta^2-o(1).               \tag{13}
$$
This calculation fixes the total mean of the noncommuting
path corrections in (11). There is no assumption that their
sum vanishes.

### Walls and large faces

For (10) choose a sufficiently small fixed $b_0>0$. At
$e_y\le b_0$ its sum costs at most
$\kappa\langle v,Kv\rangle+
 C_\kappa\sum_{y\ \mathrm{face\ starts}}e_y^4 |v(y)|^2$,
including bounded stencil multiplicity. On the rest charge
coordinate projections at all sites of the affected stencil
with fixed coefficients. Each such charge can be assigned
to a cell containing a witness face and uses only that
face. Its rank is bounded by a fixed multiple of
$\sum_{f\subset B_{\rm cell}\ \mathrm{faces}} E_f
\mathbf1_{\{2E_f>b_0^2\}}$ per cell. The same argument
applies to all additional fixed-threshold marks in §1.
For the fourth powers, faces with $\beta E_f\le\ell^4$
cost $O(\ell^8/\beta^2)=o(g^2)$ pointwise. Otherwise
bound by a constant times the high-face energy as in
spatial contacts §1.

For terms in (13) whose fixed boxes leave their assigned
cell, set those terms to zero in applying (3) of spatial
contacts. This changes the mean per tile by $o(1)$ since
only $O(r^3)$ sites of the tile are involved and all
stencils are fixed. By (1) of that note charge their
absolute values by a fixed sum of nearby $E_f$ at distance
at most a fixed constant from cell walls. At
$\beta E_f\le\ell^4$ the new density divided by $g^2$ has
tile average at most $C\ell^4/r=o(1)$ and supremum
$C\ell^4$. Apply the scalar estimate (9) of spatial features.
This costs $o(1)K+o(g^2)1$.

To assign any remaining weight $C E_f$ to the cell containing
$f$ while its site is outside, use the transfer in spatial
contacts §3. For $E_f$ below a small fixed threshold telescope
along a bounded path paying at most another $\kappa K$ in
total and charging $2C E_f$ at the face start in its cell.
For larger $E_f$ charge the indicated coordinate projection
on the enlargement. All high-face energy sums used here
have the squared budget of spatial features (4) by the
subset estimate of that note. The same applies to the
integer counts of fixed-threshold faces, using the sum of
their energies as budget, including the perturbation majorant
with half thresholds. This wall argument applies to quadratic
or higher errors only. The linear part in (8) used **every**
face of the tiling.

### Selection of constants

Fix $\lambda>1$ with $\lambda\alpha_*<\alpha_*+\epsilon/4$.
By (5) choose $\rho$ large and then $n$ sufficiently large
so $a_A+b_B>-\alpha_*-\epsilon/2$ for all subsequent $n$.
Choose $\kappa$ small enough for all explicit kinetic losses
to sum to less than $(\lambda-1)K/4$, and $\delta$ small
enough for the two losses in (13) to be below $\epsilon/8$.
Increase $n$ and $L$ as required by (9) and spatial features
(3) for the fixed six matrices $H$. The latter do not depend
on $n$. Choose the tolerances of spatial features (3) and
spatial contacts (3),(9) sufficiently small, including their
bounded overlaps. Now select the smaller fixed face cutoffs,
then take $\beta$ sufficiently large.

By (3), (11)–(13) and spatial contacts (9), on every field
$$
 \mathcal L\ge -(\alpha_*+3\epsilon/4)g^2 1
       -\tfrac12(\lambda-1)K
       -\sum_{\substack{B_{\rm cell}\\\mathrm{cells}}}W_{B_{\rm cell}}
       -C Q_{\rm coord}.                                           \tag{14}
$$
Here $Q_{\rm coord}$ sums the charged coordinate projections
and $W_{B_{\rm cell}}$ combines a fixed number of bounded
scalar weights on the closed cell. The leftover margins
are positive by choosing the tolerances before the large
$\beta$ limit. All squared budgets and coordinate ranks have
the joint exponential bound of spatial features (4) with
a possibly smaller constant, and their perturbation bounds
with right side $C j\beta^{-49}$ for $j$ cells. In particular
the sign of the term $-\lambda K$ in $\mathcal L$ leaves
room for the kinetic losses.

## 6. Finite ranks

Return to $B$ for a cell. On its closed sites put
$D=K_B+\beta^{-1}1$. By [plane form (8)](wilson_plane_form_dec19.md)
with internal edges and the scalar reflecting walk on each
interval of $L_a+1$ through $2L_a+1$ sites,
$$
 \operatorname{tr}(D^{-2})_{xx}\le C\ell,\qquad
 \operatorname{Tr}(D^{-1/2}W_B D^{-1/2})^2
                  \le C\ell\sum_{\substack{x\in B\\\mathrm{sites}}}W_B(x)^2 .
$$
The zero-mode cost is bounded since $L_a^{-4}\beta^2\le1$.
Take the spectral part above a small fixed threshold $\tau$
in this last positive operator. After congruence by $D^{1/2}$
it is bounded by $W_B$. Its range projection $P_B$ therefore
gives
$$
 W_B\le\tau D+C P_B,\qquad
 \operatorname{rank}P_B\le C\tau^{-2}\ell
                           \sum_{\substack{x\in B\\\mathrm{sites}}} W_B(x)^2 .
$$
All operations can be performed on the real site and adjoint
color factors, tensoring with spin identity after removing
flat phases inside $B$. Restore the phases on both slots.
The projections are Borel, with no continuity requirement on
their eigenvectors. Choose $\tau$ small enough for the sum
of $\tau D$ over cells to fit the remaining margins in (14),
using the at most sixteen incident cells. Rearranging (14)
proves (1).

Sum the rank bounds and the coordinate counts over all
reflections of the cell. Use the perturbation budget described
above and take the **floor** of the resulting nonnegative
upper bound, which still dominates each integer sum of ranks.
For the coordinate counts one may likewise use a constant
times the sum of energies over the corresponding high faces.
Sum all reflected tests even on nonsymmetric data. Ordinary
Hölder over their fixed number preserves the exponential
bound. With $j$ listed cells it gives
$$
 \log\mathbb E_{\rm g}\exp\!\left(\frac{c\beta}{\ell^4}
        \sum_{\substack{B\\\mathrm{listed}}}h_B^+\right)
                         \le C j\beta^{-49} .
$$
Markov proves (2) with room to spare. Reflection of a site
list changes its starting convention along reversed axes,
so the whole test on reflected links is included, not just
the reflection of its number of forward faces.

The [exact calculations](check_wilson_spatial_symbol_dec19.py)
check the two perturbative coefficients of the polynomial,
the stationary value and its direction of convergence, and
finite divergence identities. Analytic bounds (1) and (2)
use the proofs above.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
