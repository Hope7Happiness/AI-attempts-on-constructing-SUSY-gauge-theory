# An invariant full Wilson Gaussian-mixture class under the actual fermion block

Human operator: Li Botao. Authors: ChatGPT GPT-6 Astra Pro /root and
/root/wilson_dec09. Date: 9 December 2026, Asia/Shanghai.
Task november-majorana-source-pressure-20261201; Issue #270; coordination #134.
Input main: 2dfa7aa14f60c34d65ca5c51d4eab31b473c1919.
Candidate C15 supplier; default partial only after separate full-scope review.

This proves a preserved input class for the **full unintegrated fermion
density** under the original Wilson Haar/Berezin block. It retains the
positive scalar body, every Grassmann degree, every generated
non-Gaussian interaction, and source-saturated singular components.
The complete component kinetic matrices have operator norm at most three
after every ternary step. Explicit directional density and logarithm
bounds are uniform in volume and step number.

These statements concern the complete unintegrated density divided by
its retained scalar body. They do not bound its ordinary massless
propagator, provide a local gauge-analytic interaction norm, tune the
critical mass, or close the full C15 theorem.

## 1. Actual inputs and the precise component class

Keep the original full Wilson matrix, charge form and negative exponent
from [current_and_ward.md](../stage30_20261124/wilson/ward/current_and_ward.md),
blob 05529a8a27a14f7d99d927dc5f1daac5a51e85f5.
Keep the original exact block of
[exact_blocking.md](../stage30_20261124/wilson/exact_blocking.md),
blob e002bf79664cbee709479407f7ae9a9728935fc1.
Its complete block average is \(Q_b\), with
\(Q_bQ_b^\dagger=1\), mean \(b^{-1/2}Q_b\lambda\), and
\(c_b=(1-b^{-1})/2\). The coarse gauge links are the actual products
of \(b\) consecutive links; temporal seam signs remain.

Initially \(D=D_W(0)\). After a step, \(D\) below denotes one complete
Gaussian component descended from that original matrix; it is not
assumed to have the original nearest-neighbor stencil. At its current
gauge field the input conditions are

\[
\operatorname{Re}D\ge0,\qquad \|D\|\le8,\qquad
D^TC=CD,\qquad D^\dagger=\gamma_5D\gamma_5,
\qquad
\ker D\ \subseteq\
\{\hbox{full covariantly parallel spinors with the original seam}\}.
\tag{1}
\]

The full spinor and color spaces are unchanged. The source convention has
\(C^\dagger C=1\), \(C^T=-C\) and
\(\gamma_5^TC=C\gamma_5\). The spin-diagonal real adjoint block \(Q_b\)
intertwines \(C\) and \(\gamma_5\) on the two complete lattices.

For the original massless Wilson matrix,

\[
\operatorname{Re}D_W
=\frac12\sum_{\mu=0}^3(2-T_\mu-T_\mu^\dagger),
\qquad
\langle v,\operatorname{Re}D_Wv\rangle
=\frac12\sum_\mu\|(1-T_\mu)v\|^2.
\tag{2}
\]

If \(D_Wv=0\), (2) forces every covariant difference to vanish.
Conversely a parallel full spinor is killed by the entire massless
Wilson matrix. The initial class therefore satisfies (1), including
its possible zero modes. The original matrix also obeys
\(\|D_W\|\le8\).

At a current gauge field write the actual unintegrated density as a
positive integral of complete Gaussian densities,

\[
\int w(\omega)\,
 \exp[-\lambda^TCD(\omega)\lambda/2]\,d\omega,\qquad w(\omega)>0.
\tag{3}
\]

Initially there is one component and \(w\) is the original positive
Wilson gauge weight. Later \(\omega\) consists of the original hidden
fine gauge variables and their already generated scalar weights.
It is not an auxiliary physical field or an alternative probability
law. The component matrix and weight are continuous in the actual compact
current/hidden gauge parametrization (smooth for the actual original
inputs), and the positive scalar body has a finite supremum over the
current compact gauge space at each finite regulator. These hypotheses
hold initially. Section 3 proves their preservation by the actual
blocking identities; no cutoff-independent scalar supremum is assumed.

## 2. Lift invertibility, the full Schur matrix, and the exact kernel

For one original block define the lifted matrix and output component by
the complete Gaussian completion,

\[
\begin{aligned}
A&=D+\frac1{bc_b}Q_b^\dagger Q_b,\\
M&=\frac1{c_b}1-\frac1{bc_b^2}Q_b A^{-1}Q_b^\dagger .
\end{aligned}
\tag{4}
\]

First \(A\) is invertible. If \(A\phi=0\), accretivity gives

\[
0=\operatorname{Re}\langle\phi,A\phi\rangle
=\operatorname{Re}\langle\phi,D\phi\rangle
 +\frac1{bc_b}\|Q_b\phi\|^2 .
\tag{5}
\]

Thus \(Q_b\phi=0\) and then \(D\phi=0\). By (1), \(\phi\) is
covariantly parallel. In each \(b^4\)-site cell, the actual normalized
average of a parallel spinor is \(b^2\) times its transported anchor
value. It cannot vanish unless that parallel spinor vanishes.
Hence \(\phi=0\). No inverse of a singular \(D\) was used.

Both \(A\) and \(M\) retain the charge identity and gamma-five
Hermiticity in (1). This follows by transposing or taking the adjoint
in (4), using the actual intertwiners for the complete \(Q_b\).
The original normalized Pfaffian of \(A\) is strictly positive.
Indeed gamma-five Hermiticity makes its characteristic polynomial real.
Accretivity places every eigenvalue in the closed right half-plane;
invertibility excludes zero. Every real eigenvalue is positive and
every nonreal eigenvalue is paired with its conjugate, with algebraic
multiplicity. Thus \(\det A>0\). Since

\[
\left(\frac{\operatorname{Pf}(CA)}{\operatorname{Pf}(C)}\right)^2
=\det A,
\tag{6}
\]

that Pfaffian is real and nonzero. Along \(A+t1\), \(t\ge0\), it cannot
change sign; the positive large-\(t\) onsite orientation fixes its sign
to be positive. The normalized negative-exponent integral has the
same sign, since its half dimension is \(6V\), which is even.
The gamma-five sign argument was suggested in adversarial review by
/root/scope_audit_dec09; the final analytic review is by a separate agent.

For a full coarse spinor \(\chi\), solve

\[
\phi=A^{-1}b^{-1/2}c_b^{-1}Q_b^\dagger\chi .
\tag{7}
\]

Equation (4) gives
\(M\chi=c_b^{-1}(\chi-b^{-1/2}Q_b\phi)\) and
\(D\phi=b^{-1/2}Q_b^\dagger M\chi\). Therefore the exact energy identity is

\[
\boxed{\displaystyle
\operatorname{Re}\langle\chi,M\chi\rangle
=c_b\|M\chi\|^2+\operatorname{Re}\langle\phi,D\phi\rangle
\ge c_b\|M\chi\|^2.}
\tag{8}
\]

Cauchy–Schwarz now proves, on the full coarse space,

\[
\operatorname{Re}M\ge0,\qquad \|M\|\le c_b^{-1}.
\tag{9}
\]

This proof is valid at exactly zero original mass and never uses
\(D^{-1}\). At the actual ternary step, \(b=3\), \(c_b=1/3\), so
the complete output matrix has \(\|M\|\le3\).

The exact output kernel is

\[
\ker M=b^{-1/2}Q_b\ker D .
\tag{10}
\]

If \(M\chi=0\), (7) gives \(D\phi=0\) and
\(\chi=b^{-1/2}Q_b\phi\). Conversely any such image solves (7) and
is killed by \(M\). The image of a fine parallel spinor is parallel
for the **actual coarse gauge links**, because their transport is
the ordered product along the same original links. Thus (10) is a
subset of the coarse parallel spinors. It need not equal all coarse
parallel spinors: a coarse connection may admit more parallel sections
than its hidden fine connection.

Equations (1), (9) and (10) are precisely the same component input
conditions for the next original block. The bound three is restored
at every ternary step, without dependence on the preceding cutoff,
volume or number of steps. Only finite admitted steps with the original
divisibility and even temporal/coarse-period conditions are used.

## 3. Exact positive scalar weights and every retained Grassmann degree

The original normalized block kernel is

\[
c_b^{6V_c}
\exp\left[-\frac1{2c_b}
(\chi-b^{-1/2}Q_b\lambda)^TC
(\chi-b^{-1/2}Q_b\lambda)\right],
\tag{11}
\]

where \(V_c\) is the number of coarse sites. Its integral over every
coarse Majorana coordinate is exactly one. Completing the entire
fine Gaussian gives

\[
\begin{aligned}
&\int d_C\lambda\,e^{-\lambda^TCD\lambda/2}\,
c_b^{6V_c}
e^{-(\chi-b^{-1/2}Q_b\lambda)^TC
      (\chi-b^{-1/2}Q_b\lambda)/(2c_b)}\\
&\qquad=
c_b^{6V_c}\frac{\operatorname{Pf}(CA)}{\operatorname{Pf}(C)}
\,e^{-\chi^TCM\chi/2}.
\end{aligned}
\tag{12}
\]

The charge forms in the two terms of (11)–(12) act on their respective
full fine/coarse spaces, as in the original block source notation.

Now integrate over the actual coarse-gauge fiber. Exact Haar
disintegration of the original links has Jacobian one. Multiplying
each input component in (3) by the positive scalar in (12), and
retaining every original hidden gauge variable in that fiber, gives
another density of the form (3). Every new component satisfies (1)
and (9)–(10). Its weights are strictly positive because the Wilson
gauge weight is strictly positive and the lifted Pfaffian is positive.
The scalar body is the integral of these weights and remains part of
the **unnormalized original density**. Its finiteness at every coarse
gauge field, rather than just almost every field, follows quantitatively.
At a ternary step, (1) gives \(\|A\|\le9\), so the positive lifted
Pfaffian is at most \(9^{6V_f}\), with \(V_f\) the number of current
fine sites. Normalized Haar fiber mass is one, and consequently

\[
\sup(\text{output scalar body})
\le 3^{-6V_c}9^{6V_f}\,\sup(\text{input scalar body})<\infty .
\tag{12a}
\]

After the first step, nine can be replaced by four because the input
component norm is then at most three. The output scalar is strictly
positive at every coarse gauge field. The actual compact fiber
parametrization, the proved invertibility of every lift, and continuity
of matrix inversion preserve continuity of the component matrices and
weights on each finite compact parameter space. This establishes the
same finite input conditions for the next fiber integral. The scalar
bound (12a) depends on the regulator and is not a uniform pressure or
physical normalization estimate.

This is the unintegrated scalar body at \(\chi=0\); it is not the
physical vacuum marginal obtained after integrating every retained
fermion. Both scalars retain their separate original meanings.
Further integration over \(\chi\) in (12) recovers the entire input
vacuum integral exactly because (11) has unit integral.

If the original \(\operatorname{Pf}(CD)\) is zero, the scalar on
the right of (12) is nevertheless positive; (10) makes \(M\)
singular. Its complete Gaussian polynomial contains the retained
zero-mode-saturating source coefficients. Adding arbitrary ordered
external marks before the complete Gaussian integration gives the
same exact coefficient identity, with all induced lower-degree
contacts and all higher degrees. No such marked coefficient is
discarded by dividing by \(\operatorname{Pf}(CD)\), since no division
by that Pfaffian occurs.

The logarithm of a positive mixture of these Gaussian polynomials
generally has nonzero quartic and higher terms. Equation (12) retains
them through the full mixture. It does not assert that the blocked
action is quadratic.

## 4. Uniform directional density and full logarithm bounds

Divide the full output density only by its retained positive scalar
body, retaining that scalar separately. The resulting Grassmann
polynomial has constant coefficient one. For any finite list of
full coarse spinors \(v_i\), insert
\(\chi=\sum_i\theta_i v_i\), where the independent odd parameters
\(\theta_i\) keep their fixed original order. For a set of \(2k\)
distinct labels the coefficient of a single component Gaussian is
the complete Pfaffian of the charge-paired matrix
\(-v_i^TCMv_j\). From (9) at a ternary step,

\[
|v_i^TCMv_j|\le3\|v_i\|\|v_j\|.
\tag{13}
\]

Every perfect matching remains. Convexity of the positive normalized
scalar weights therefore gives, at every depth after at least one ternary step,

\[
\boxed{\displaystyle
\left|[\theta_{i_1}\cdots\theta_{i_{2k}}]\,
\frac{\text{full unintegrated density}}
     {\text{its scalar body}}\right|
\le(2k-1)!!\,3^k\prod_{r=1}^{2k}\|v_{i_r}\|.}
\tag{14}
\]

Odd coefficients vanish. With nonnegative label weights \(w_i\),
the weighted exterior coefficient norm is submultiplicative.
Writing \(S=\sum_iw_i\|v_i\|\), the complete coefficient sum obeys

\[
\|\rho-1\|_w\le \exp(3S^2/2)-1,\qquad
S^2<\frac23\log2
\ \Longrightarrow\
\|\log\rho\|_w
\le-\log\left(2-\exp(3S^2/2)\right),
\tag{15}
\]

where \(\rho\) denotes only the displayed normalized full density.
The scalar body has not been removed from any blocking identity.

For completeness, at every fixed degree the logarithm has the explicit
finite bound

\[
\begin{aligned}
\left|[\theta_{i_1}\cdots\theta_{i_{2k}}]\log\rho\right|
&\le (2k)!\left(\frac32\right)^k
 \sum_{r=1}^k\frac1r
 \sum_{\substack{k_1+\cdots+k_r=k\\ k_j\ge1}}
 \frac1{k_1!\cdots k_r!}
 \prod_{\ell=1}^{2k}\|v_{i_\ell}\|\\
&\le
\frac{(2k)!}{k}\left(\frac32\right)^k(2^k-1)
\prod_{\ell=1}^{2k}\|v_{i_\ell}\|.
\end{aligned}
\tag{16}
\]

To obtain the first line, expand the terminating logarithm and count
every ordered partition of the \(2k\) labels into nonempty even
blocks. The identity
\((2k_j-1)!!/(2k_j)!=1/(2^{k_j}k_j!)\)
gives its coefficient. For the second line use
\(1/(k_1!\cdots k_r!)\le1\) and
\(\sum_{r=1}^k r^{-1}\binom{k-1}{r-1}=(2^k-1)/k\).

These are volume-independent bounds for specified full directions and
weighted sums of their norms. They do **not** assert that summing
over all coordinate labels has volume-independent norm. They are
dimensionless unintegrated-field estimates; physical ordinary-source
rescalings and current bounds require their own analysis.

## 5. Complete fields, gauge covariance, and the acceptance boundary

Every gauge transformation acts on the actual \(Q_b,D,A,M\) by their
original full adjoint intertwiners, so (12) preserves exact gauge
covariance. Every original ordered source or Ward identity is
transported by the same finite Haar/Berezin identity, with the
derivatives of both the scalar and the component matrix retained.
Their derivatives need not obey the bound three. No regulator
defect is declared zero.

This gives an actual invariant **unintegrated fermionic** input
class, with complete scalar and directional coefficient control,
at every original ternary step. The earlier
[conditional source-covariance theorem](wilson_conditional_quadratic_domain_dec09.md)
and its positive Gaussian-mixture counterexample remain valid:
bounded component precision and bounded density coefficients do
not imply a lower bound on the mixture's effective kinetic
coefficient, an inverse bound for that coefficient, or uniform
ordinary massless source cumulants. The latter use the further
retained-fermion vacuum normalization, which is a different scalar.

The November normalized-reading mechanism in
yang-mills-group/OpenAI-QCD-20261104 at
53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7,
proof/YM/Massive/Reservoir/Pixels.lean,
blob a936323955675217d8411c3479c583acbffd609d,
was inspected with its actual-run and normalization premises.
Here the original complete block kernel proves the full density
identity directly. No donor massive trajectory, local interaction
bound or continuum theorem is imported.

C15 still requires local gauge/interaction extraction, the
quantitative small-field/complement analysis in the needed local
norm, full physical massless source control, derivative losses,
running parameters and actual critical calibration. Those are not
supplied by (14)–(16). They prevent completion, while the preserved
full fermionic next-input class is a distinct proposed partial
supplier. Existing C17 physical-valence and C18 pressure theorems
retain their separate scopes and receive no second award here.

This kernel argument is specific to the original Wilson zero modes.
Overlap zero modes need not be covariantly parallel; its first-lift
gap alone does not prove next-block injectivity on the inherited
kernel. No overlap C15 completion or additional overlap score follows.

