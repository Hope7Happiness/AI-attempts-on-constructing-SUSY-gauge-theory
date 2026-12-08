# The complete microscopic stress insertion from an actual covariant displacement

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
`/root/overlap_dec09`. Date: 9 December 2026, Asia/Shanghai.
Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Input main: `2dfa7aa14f60c34d65ca5c51d4eab31b473c1919`.
Candidate: E14, separately for the original adjoint-overlap and Wilson--Majorana
measures. No score is assigned in this note.

## 1. Statement and original inputs

This note constructs an explicitly normalized microscopic stress insertion
and its complete source Ward identity. The new point is an exact decomposition
of an actual change of the original integration variables into a local
stress mark and an explicitly expanded breaking insertion. An arbitrarily
chosen metric source is not identified with a change of variables.

All links, all four spin components, all three adjoint colors, all original
source coefficients, the antiperiodic fermion seam, and the original single
partition denominator are retained. No inverse of the physical massless
Dirac matrix is used. The statement includes vacuum-zero saturated backgrounds.
It does not establish a renormalized continuum stress tensor, removal of the
displayed breaking, its equality with a reconstructed momentum operator,
or the physical vacuum-energy normalization.

Use the original current conventions in
[ward20_current_and_defect.md](ward20_current_and_defect.md), equations
(1)--(4), and the complete measure in
[measure_and_chiral.md](measure_and_chiral.md).
The exact source read is
`yang-mills-group/OpenAI-chiral-20261115@986dd35e0c0c930b90b0cd5886fb066ff7126be0`,
`YM/CF/Lattice/Overlap.lean`, complete lines 1--65, in particular the literal
half-overlap definition and Ginsparg--Wilson identity at lines 52--63.
Only that full operator definition and its identity are imported; the
donor's reduced-field construction is not used. This is a source reading,
not a claim to have compiled the donor.

The original central covariant difference is
\(\nabla_\nu^c=(T_\nu-T_\nu^\dagger)/2\). It acts with the original
fermion seam on spinors and periodically on curvature. Write the full
Wilson kernel and overlap as

\[
H=\mathrm{chir}\left[3-
 \frac12\sum_{\mu=1}^4\big((1-\gamma_\mu)T_\mu+
                      (1+\gamma_\mu)T_\mu^\dagger\big)\right],
\qquad D=\frac{1+\mathrm{chir}\,\operatorname{sign}(H)}2.
\tag{1}
\]

The real mass continuation is \(D_m=m+(1-m)D\), with \(0\le m\le1\).
The overlap fermion exponent is \(+\lambda^TCD_m\lambda/2\).
As in the original current note, \(\beta>0\) and \(g^2=4/\beta\).
The four-clover curvature and generators have exactly their earlier definitions:
\(T_a=-i\sigma_a/2\),
\(\operatorname{tr}(T_aT_b)=-\delta_{ab}/2\), and
\(F_{\nu\mu}=(1/8)\sum_{p\in\mathrm{clover}_{\nu\mu}}(U_p-U_p^{-1})\).
There is no change of either trace convention or field normalization.

For an oriented positive bond \(e=(x,\mu)\), put \(y=x+\mu\).
The notation \(T_e\) means the contribution of this one bond to the
original full-space shift \(T_\mu\): it transports a spinor from \(y\)
to \(x\), with the same seam sign and adjoint transporter, and is zero
on the other input entries. Thus \(T_\mu=\sum_{e\parallel\mu}T_e\).
This decomposes the original operator; it does not restrict the field space.
Its two contributions to (1) are

\[
H_e^+=-\frac{\mathrm{chir}}2(1-\gamma_\mu)T_e,
\qquad H_e^-=-\frac{\mathrm{chir}}2(1+\gamma_\mu)T_e^\dagger,
\qquad (H_e^+)^\dagger=H_e^-.
\tag{2}
\]

For a fundamental anti-Hermitian color tangent \(V\) at the start of this
bond, \(X_{e,V}\) denotes the existing left link derivative
\(U_e\mapsto e^{tV}U_e\). Its action on the full kernel is explicitly

\[
X_{e,V}H=-\frac{\mathrm{chir}}2
 \left[(1-\gamma_\mu)\operatorname{ad}(V)T_e
       -(1+\gamma_\mu)T_e^\dagger\operatorname{ad}(V)\right].
\tag{3}
\]

Here \(\operatorname{ad}(V)\) is the original three-dimensional adjoint
infinitesimal action; the fundamental tangent is not inserted in place of
that adjoint matrix.

## 2. An actual even local change of all original variables

Fix a direction \(\nu\). Let \(\epsilon(x)\) be any real periodic scalar
test on the finite lattice, also denoting its multiplication operator.
The following even derivation is an actual tangent to the full link group
and a linear change of all the original Grassmann coordinates:

\[
\begin{aligned}
\delta_{\epsilon,\nu}U_{x\mu}
 &=\frac12\left[\epsilon(x)F_{\nu\mu}(x)
       +\epsilon(y)U_{x\mu}F_{\nu\mu}(y)U_{x\mu}^{-1}\right]U_{x\mu},\\
\delta_{\epsilon,\nu}\lambda
 &=\frac12\{\epsilon,\nabla_\nu^c\}\lambda,\\
(\delta_{\epsilon,\nu}\lambda)(x)
 &=\frac14\left[(\epsilon(x)+\epsilon(x+\nu))(T_\nu\lambda)(x)
       -(\epsilon(x)+\epsilon(x-\nu))(T_\nu^\dagger\lambda)(x)\right].
\end{aligned}
\tag{4}
\]

Braces mean the anticommutator of the displayed ordinary operators.
The curvature link tangent is traceless anti-Hermitian, so (4) preserves
the link group infinitesimally. The link tangent is periodic; the spinor
variation has precisely its original antiperiodicity. Both are gauge
covariant. In particular the constant test gives
\(\delta_{1,\nu}\lambda=\nabla_\nu^c\lambda\), with coefficient exactly
one. The two endpoint coefficients and the additional local-test contact
in (4) are part of the prescription, not omitted improvement terms.

The fermion generator \(\{\epsilon,\nabla_\nu^c\}/2\) is real and
antisymmetric in the site/color variables, commutes with \(C\) and
\(\mathrm{chir}\), and has zero trace. The last claim follows from its
absence of on-site hops; every extent is at least two. Thus its Berezin
divergence is zero. It has not been set to zero by using an equation of motion.

For every ordered original source word, the displacement contact is fully
specified by

\[
\begin{aligned}
\delta_{\epsilon,\nu}
 \left[h(U)(f_1(U)\lambda)\cdots(f_r(U)\lambda)\right]
={}&(\delta_{\epsilon,\nu}h)
                    (f_1\lambda)\cdots(f_r\lambda)\\
 &+h\sum_{s=1}^r(f_1\lambda)\cdots
  \left[(\delta_{\epsilon,\nu}f_s)\lambda+
                f_s\frac12\{\epsilon,\nabla_\nu^c\}\lambda\right]
                       \cdots(f_r\lambda),\\
\delta_{\epsilon,\nu}h
={}&\frac12\sum_{x,\mu,a}
 \left[\epsilon(x)F_{\nu\mu}^a(x)+
       \epsilon(y)(\operatorname{Ad}U_{x\mu})^{ab}F_{\nu\mu}^b(y)\right]
 X_{(x,\mu),a}h .
\end{aligned}
\tag{5}
\]

The same last line applies to every coefficient in every \(f_s\).
There is no alternating sign in the slot sum, because this derivation is
even. The source order is otherwise retained. Link holonomies, clovers,
gauge-dependent rows, coincident slots and arbitrary fermion parity are
all covered by this formula.

## 3. The complete Haar Jacobian is an explicitly known stress term

Let \(U_{\nu\mu}(x)\) denote the elementary loop with steps
\((+\nu,+\mu,-\nu,-\mu)\) based at \(x\), for \(\mu\ne\nu\).
Its fundamental trace is independent of the chosen base on that loop.
For each original link one obtains

\[
\sum_a X_{(x,\mu),a}F_{\nu\mu}^a(x)
 =\frac38\left[\operatorname{Tr}U_{\nu\mu}(x-\nu)
                  -\operatorname{Tr}U_{\nu\mu}(x)\right].
\tag{6}
\]

To calculate it, use \(F^a=-2\operatorname{tr}(T_aF)\).
Only the first two of the four clovers at \(x\) contain the outgoing
bond. For the first loop the derivative of \(U_p-U_p^{-1}\) is
\(-U_pT_a-T_aU_p^{-1}\); for the second it is
\(T_aU_p+U_p^{-1}T_a\). Inserting
\(\sum_aT_a^2=-3/4\) gives respectively
\(-3\operatorname{Tr}U_p/8\) and
\(+3\operatorname{Tr}U_p/8\). This is (6).
At the endpoint \(y\), the incoming bond occurs instead in the third
and fourth clovers. The right derivative gives the same two trace terms.
The derivative of the explicit \(\operatorname{Ad}U\) in (4) contributes
zero by \(\sum_a(\operatorname{ad}T_a)_{ab}=0\).
Consequently the entire Haar divergence of (4) is

\[
\begin{aligned}
\operatorname{div}_{\mathrm{Haar}}\delta_{\epsilon,\nu}
 &=\frac3{16}\sum_{x,\mu\ne\nu}
  (\epsilon(x)+\epsilon(x+\mu))
       [\operatorname{Tr}U_{\nu\mu}(x-\nu)
                    -\operatorname{Tr}U_{\nu\mu}(x)]\\
 &=+\frac3{16}\sum_{x,\mu\ne\nu}
   (\epsilon(x+\nu)-\epsilon(x))
       [\operatorname{Tr}U_{\nu\mu}(x)
                    +\operatorname{Tr}U_{\nu\mu}(x-\mu)].
\end{aligned}
\tag{7}
\]

This proves that its negative contributes the diagonal bond stress

\[
T^{\mathrm{Haar}}_{\mu\nu}(x)
 =-\delta_{\mu\nu}\frac3{16}\sum_{\rho\ne\nu}
  [\operatorname{Tr}U_{\nu\rho}(x)
                  +\operatorname{Tr}U_{\nu\rho}(x-\rho)].
\tag{8}
\]

It is not an optional vacuum subtraction. At the identity links it equals
\(-\delta_{\mu\nu}9/4\). The global displacement has zero Haar divergence
by the exact telescoping in (7), while a local displacement has precisely
the nonzero term displayed there.

## 4. Exact stress mark of the full overlap matrix

The expression \(\delta D[\delta H]\) in this section is the derivative
of the original half-overlap when its full Wilson kernel changes by the
displayed matrix \(\delta H\). It is linear in that matrix and equals

\[
\delta D[\delta H]
 =-\frac{\mathrm{chir}}{2\pi}\int_{-\infty}^{\infty}
   (H-it)^{-1}\delta H(H-it)^{-1}\,dt.
\tag{9}
\]

The derivative is absolutely convergent because \(H^2\ge1/2\) on the
complete original gauge support. The physical matrix \(D\) can have a
kernel. Formula (9) never inverts it. Differentiating the actual functional
calculus also gives, for every matrix commuting with \(\mathrm{chir}\),

\[
[K,D]=\delta D[[K,H]].
\tag{10}
\]

Indeed \([K,(H-it)^{-1}]=-(H-it)^{-1}[K,H](H-it)^{-1}\).
This proves the identity before any background specialization.

Write \(\delta_{1,\nu}H\) for the actual uniform link displacement in (4).
It has the explicit full expression

\[
\delta_{1,\nu}H
 =\frac12\sum_{x,\mu}
   X_{(x,\mu),\,F_{\nu\mu}(x)+U_{x\mu}F_{\nu\mu}(y)U_{x\mu}^{-1}}H,
\tag{11}
\]

where each derivative is the two-hop formula (3). Directly expanding
the two endpoint test values in (4) gives

\[
\begin{aligned}
\delta_{\epsilon,\nu}H
={}&\frac12\{\epsilon,\delta_{1,\nu}H\}\\
 &-\frac14\sum_{e=(x,\mu)}(\epsilon(y)-\epsilon(x))
 X_{e,\,F_{\nu\mu}(x)-U_eF_{\nu\mu}(y)U_e^{-1}}H .
\end{aligned}
\tag{12}
\]

The kernel has no variable diagonal term, so its first anticommutator
is exactly the average of the two endpoint values, not an approximation.
The operator product identity

\[
\left[\frac12\{\epsilon,\nabla_\nu^c\},H\right]
 =\frac12\{\epsilon,[\nabla_\nu^c,H]\}
       +\frac12\{[\epsilon,H],\nabla_\nu^c\},
\qquad
[\epsilon,H]=-
  \sum_{e=(x,\mu)}(\epsilon(y)-\epsilon(x))(H_e^+-H_e^-)
\tag{13}
\]

now gives the required comparison, with every term fixed by the original
displacement:

\[
\begin{aligned}
\delta_{\epsilon,\nu}H-
 \left[\frac12\{\epsilon,\nabla_\nu^c\},H\right]
={}&\frac12\{\epsilon,\delta_{1,\nu}H-[\nabla_\nu^c,H]\}\\
 &+\sum_{e=(x,\mu)}(\epsilon(y)-\epsilon(x))
 \left[\frac12\{H_e^+-H_e^-,\nabla_\nu^c\}
 -\frac14X_{e,\,F_{\nu\mu}(x)-U_eF_{\nu\mu}(y)U_e^{-1}}H\right].
\end{aligned}
\tag{14}
\]

The first-line breaking is also fully explicit. Equation (11), (3), and

\[
\begin{aligned}
[\nabla_\nu^c,H]= -\frac{\mathrm{chir}}4\sum_\rho\big[&
 (1-\gamma_\rho)([T_\nu,T_\rho]-[T_\nu^\dagger,T_\rho])\\
 &+(1+\gamma_\rho)([T_\nu,T_\rho^\dagger]
                         -[T_\nu^\dagger,T_\rho^\dagger])\big]
\end{aligned}
\tag{15}
\]

expand it entirely into the original clovers and four ordered two-step
transport commutators. It has not been defined merely as a difference of
two unspecified action variations. For example
\([T_\nu,T_\rho]\lambda(x)\) is exactly the difference between
\(\operatorname{Ad}(U_{x\nu}U_{x+\nu,\rho})\lambda(x+\nu+\rho)\)
and
\(\operatorname{Ad}(U_{x\rho}U_{x+\rho,\nu})\lambda(x+\nu+\rho)\),
with the original seam in both paths. The other three brackets retain
their stated forward/backward order.

The negative sign of the overlap action is essential. Since its fermion
generator has \(K^TC=-CK\), its action variation is

\[
\delta_{\epsilon,\nu}\left(-\frac12\lambda^TCD_m\lambda\right)
 =-\frac{1-m}{2}\lambda^TC
   \delta D\!\left[\delta_{\epsilon,\nu}H-
          \left[\frac12\{\epsilon,\nabla_\nu^c\},H\right]\right]\lambda.
\tag{16}
\]

The scalar mass contributes no omitted term: the antisymmetric full
spinor change preserves \(\lambda^TC\lambda\). Thus the fermionic bond
stress is the following complete quadratic insertion:

\[
\begin{aligned}
T^{\mathrm f}_{\mu\nu}(x)=
-\frac{1-m}{2}\lambda^TC\,\delta D\!\left[
 \frac12\{H_{(x,\mu)}^+-H_{(x,\mu)}^-,\nabla_\nu^c\}
 -\frac14 X_{(x,\mu),\,F_{\nu\mu}(x)-U_{x\mu}F_{\nu\mu}(x+\mu)U_{x\mu}^{-1}}H
 \right]\lambda .
\end{aligned}
\tag{17}
\]

The remaining fermionic insertion, smeared by the original \(\epsilon\),
is exactly

\[
-\frac{1-m}{4}\lambda^TC\,
 \delta D[\{\epsilon,\delta_{1,\nu}H-[\nabla_\nu^c,H]\}]\lambda.
\tag{18}
\]

Neither (17) nor (18) discards a generated contraction. The coefficient
of every Grassmann word is read from the original finite Pfaffian-minor
polynomial after insertion, including the scalar coefficient.

## 5. Gauge stress and the fully displayed force, product and Bianchi terms

The gauge field part uses the full classical kinetic coefficient of the
actual plaquette weight, including its smooth convolution. Here \(f,w\)
are exactly the original functions in `gauge_weight.md`, and \(X_1\) is
the left derivative of their single group argument along \(T_1\).
Haar integration by parts and centrality give

\[
 \left.\frac{d^2}{dt^2}w(e^{tT_1})\right|_{t=0}
 =-\int_{SU(2)}(X_1f)^2\,dU,
 \qquad w(1)=\int_{SU(2)}f^2\,dU>0,
 \qquad \int_{SU(2)}(X_1f)^2\,dU>0.
\]

The last inequality follows because the original central \(f\) is
nonconstant; if its derivative along one generator vanished, conjugation
would force all three derivatives to vanish. This is the actual collar
coefficient calculated in equations (3)--(7) of
`continuation40/current_basis/actual_overlap_EOM_jet_addendum.md`.
No smallness of this positive number is assumed. Set the stress to

\[
T^{\mathrm g,site}_{\mu\nu}(x)
 =\left[\frac1{g^2}+
        \frac{\int_{SU(2)}(X_1f)^2\,dU}{w(1)}\right]\left[
 \sum_{\rho,a}F_{\mu\rho}^a(x)F_{\nu\rho}^a(x)
 -\frac{\delta_{\mu\nu}}4\sum_{\rho,\sigma,a}F_{\rho\sigma}^a(x)^2\right],
\qquad
T^{\mathrm g}_{\mu\nu}(x)
 =\frac{T^{\mathrm g,site}_{\mu\nu}(x)
              +T^{\mathrm g,site}_{\mu\nu}(x+\mu)}2.
\tag{19}
\]

For any two covariant adjoint fields at a common site, the exact central
product rule is

\[
\begin{aligned}
\partial_\mu^c(A^a B^a)
={}&(\nabla_\mu^c A)^a B^a+A^a(\nabla_\mu^cB)^a\\
 &+\frac12\left[((T_\mu A)^a-A^a)((T_\mu B)^a-B^a)
       -((T_\mu^\dagger A)^a-A^a)((T_\mu^\dagger B)^a-B^a)\right].
\end{aligned}
\tag{20}
\]

Repeated color indices in this section are fully summed. Apply (20) to
each product in (19), and use antisymmetry of \(F\). The exact difference
between \(g^2\sum_\mu\partial_\mu^cT^{\mathrm g,site}_{\mu\nu}\)
and \(\sum_{\rho,a}F_{\nu\rho}^a E_\rho^a\) is

\[
\begin{aligned}
&\sum_{\rho,a}F_{\nu\rho}^a
       \left(\left[1+g^2\frac{\int_{SU(2)}(X_1f)^2\,dU}{w(1)}\right]
                   \sum_\mu\nabla_\mu^cF_{\mu\rho}-E_\rho\right)^a\\
&\quad+\left[1+g^2\frac{\int_{SU(2)}(X_1f)^2\,dU}{w(1)}\right]
 \Bigg\{\frac12\sum_{\mu,\rho,a}F_{\mu\rho}^a
  \left(\nabla_\mu^cF_{\nu\rho}+
        \nabla_\nu^cF_{\rho\mu}+\nabla_\rho^cF_{\mu\nu}\right)^a\\
&\qquad+\frac12\sum_{\mu,\rho,a}\big[
 ((T_\mu F_{\mu\rho})^a-F_{\mu\rho}^a)
 ((T_\mu F_{\nu\rho})^a-F_{\nu\rho}^a)\\
&\hspace{42mm}-
 ((T_\mu^\dagger F_{\mu\rho})^a-F_{\mu\rho}^a)
 ((T_\mu^\dagger F_{\nu\rho})^a-F_{\nu\rho}^a)\big]\\
&\qquad-\frac18\sum_{\rho,\sigma,a}\big[
 ((T_\nu F_{\rho\sigma})^a-F_{\rho\sigma}^a)^2
 -((T_\nu^\dagger F_{\rho\sigma})^a-F_{\rho\sigma}^a)^2\big]\Bigg\}.
\end{aligned}
\tag{21}
\]

Here \(E_\rho\) is the complete weighted force in (2)--(4) of
`ward20_current_and_defect.md`, including all derivatives of the smooth
plaquette factor. In particular it is not replaced by the Wilson force.
The identity for the middle line is

\[
\begin{aligned}
\sum_{\mu,\rho}F_{\mu\rho}^a\nabla_\mu^cF_{\nu\rho}^a
-\frac12\sum_{\mu,\rho}F_{\mu\rho}^a\nabla_\nu^cF_{\mu\rho}^a
=\frac12\sum_{\mu,\rho}F_{\mu\rho}^a
 (\nabla_\mu^cF_{\nu\rho}+\nabla_\nu^cF_{\rho\mu}
                        +\nabla_\rho^cF_{\mu\nu})^a;
\end{aligned}
\tag{22}
\]

it uses an index interchange and antisymmetry, not an assumed lattice
Bianchi identity. The expression in its final parentheses need not vanish.

The actual gauge-action variation in (4) is
\(-g^{-2}\sum_{x,\rho,a}\epsilon(x)F_{\nu\rho}^a(x)E_\rho^a(x)\).
Therefore it equals the forward-difference smearing of (19) plus
\(g^{-2}\sum_x\epsilon(x)\) times the full expression (21).
The factor \(1/g^2\), including its collar contribution, follows directly
from the original definition of \(E\); no new normalization is introduced.

## 6. Complete original-measure Ward identity

Define the total bond insertion by the three already displayed expressions
\(T_{\mu\nu}=T^{\mathrm g}_{\mu\nu}+T^{\mathrm f}_{\mu\nu}
 +T^{\mathrm{Haar}}_{\mu\nu}\).
For every original ordered physical source polynomial \(O\),

\[
\begin{aligned}
\langle\delta_{\epsilon,\nu}O\rangle_m
={}&\sum_{x,\mu}(\epsilon(x+\mu)-\epsilon(x))
                   \langle T_{\mu\nu}(x)O\rangle_m\\
 &+\frac1{g^2}\sum_x\epsilon(x)
                 \langle\text{the complete expression (21) at }x\;O\rangle_m\\
 &-\frac{1-m}{4}\left\langle
 \lambda^TC\,\delta D[\{\epsilon,
                  \delta_{1,\nu}H-[\nabla_\nu^c,H]\}]\lambda\;O
                         \right\rangle_m .
\end{aligned}
\tag{23}
\]

The source contact on the left is exactly (5). The last line is explicitly
expanded by (3), (11), (15), and the convergent integral (9). In particular
it is not omitted by a continuum equation of motion.

To prove (23), integrate the total even derivative of the full weighted
source polynomial. Haar integration gives its divergence (7); Berezin
integration gives zero fermion divergence and the action variation (16).
The gauge variation is the calculation following (22). Combining these
three identities proves (23). On the collar, differentiate the original
smooth product before extending by zero. All occurrences of a logarithmic
force in (21) mean that smooth weighted derivative, just as in the existing
Ward construction. No boundary distribution or divided zero Pfaffian appears.
At fixed cutoff, the coefficientwise massless limit follows from compactness
of these smooth weighted minors and the actual \(Z_0>0\).

The scalar term (8), the vacuum expectation of (17), and every mixed source
term in (23) are retained. A connected derivative of the logarithm would
subtract the scalar expectation; recovering an absolute insertion must add
it back. Neither operation fixes the physical vacuum-energy counterterm.

## 7. Actual stress-kernel locality with explicit constants

The original support has \(\|1-U_p\|\le1/120\), hence
\(\|F_{\nu\mu}\|\le1/120\) and
\(\|\operatorname{ad}F_{\nu\mu}\|\le1/60\).
The bracket in (17) has operator norm at most

\[
1+\frac14\cdot\frac1{30}=\frac{121}{120}.
\tag{24}
\]

For the first term, \(\|H_e^+-H_e^-\|\le1\) and
\(\|\nabla_\nu^c\|\le1\). For the second, the difference of the
two fundamental curvatures has norm at most \(1/60\), its adjoint tangent
has norm at most \(1/30\), and the two-block link derivative (3) has that
same operator-norm bound. Its matrix support is contained in the bond
endpoints and their two \(\nu\)-neighbors, at most six sites. Its rank
is therefore at most 72, with all 12 coordinates per site retained.

For graph distance on the original periodic lattice, multiplication by
\(\exp[\log(1+1/(16\sqrt2))\operatorname{dist}(z,S)]\) changes the
range-one \(H\) by operator norm at most

\[
8\left(1+\frac1{16\sqrt2}-1\right)=\frac1{2\sqrt2}.
\tag{25}
\]

This is the sum of the eight original hop bounds; its diagonal term commutes
with the multiplier. Since
\(\|(H-it)^{-1}\|\le(1/2+t^2)^{-1/2}\), the resolvent identity and
geometric series give the conjugated resolvent norm at most
\(2(1/2+t^2)^{-1/2}\). Apply this once to each leg of (9), with \(S\)
the at-most-six-site support of its stress mark. At every admitted field,
the full stress response kernel consequently obeys

\[
\begin{aligned}
\|\delta D[\text{bracket of (17)}](z,z')\|
\le{}&\frac{121\sqrt2}{60}
 \exp\left[-\log\left(1+\frac1{16\sqrt2}\right)
  \big(\operatorname{dist}(z,S)+\operatorname{dist}(z',S)\big)\right],\\
\|\delta D[\text{bracket of (17)}]\|
\le{}&\frac{121\sqrt2}{240},\\
\|\delta D[\text{bracket of (17)}]\|_1
\le{}&\frac{363\sqrt2}{10}.
\end{aligned}
\tag{26}
\]

The last two bounds follow directly from (9),
\(\int_{\mathbb R}(1/2+t^2)^{-1}dt=\pi\sqrt2\), and the rank/norm
bound before insertion into the resolvents. The trace norm is bounded
through the trace norm of the local mark, not by assigning finite rank to
its full response. Every bound is independent of the lattice volume.

Locality in the gauge arguments is also retained. When a differentiated
link lies outside the finite dependence neighborhood of the clovers and
local mark in (17), its derivative of that mark is zero. Differentiating
(9) then gives exactly the two three-resolvent words, with the original
link derivative of \(H\) in each of the two possible orders. Applying
(25) on their consecutive legs gives a factor from the stress support
to that link and the two outer endpoints. The unweighted constant for
each ordered three-resolvent word is

\[
\frac1{2\pi}\,8\int_{\mathbb R}(1/2+t^2)^{-3/2}dt
 =\frac{16}{\pi}.
\tag{27}
\]

More explicitly, let \(S\) be the matrix support of the bracket in (17),
and let \(e\) also denote the two endpoints of the differentiated link.
If that link belongs to none of the clover paths, original hops and
endpoint transport in the bracket, then

\[
\begin{aligned}
\|X_e\delta D[\text{bracket of (17)}](z,z')\|
\le{}&\frac{16}{\pi}\|X_eH\|\,
                   \|\text{bracket of (17)}\|\\
&\quad\times\Bigg\{
\exp\left[-\log\left(1+\frac1{16\sqrt2}\right)
 \big(\operatorname{dist}(z,e)+\operatorname{dist}(e,S)
                              +\operatorname{dist}(S,z')\big)\right]\\
&\qquad+\exp\left[-\log\left(1+\frac1{16\sqrt2}\right)
 \big(\operatorname{dist}(z,S)+\operatorname{dist}(S,e)
                              +\operatorname{dist}(e,z')\big)\right]
\Bigg\}.
\end{aligned}
\tag{27a}
\]

Every link in that dependence neighborhood has an endpoint within graph
distance two of \(S\). The two terms are the two actual orders of the
noncommuting marks. For a link in this neighborhood, add the direct
derivative of the complete bracket in (9), including its clovers and
adjoint endpoint transport.
This proves a genuine local-dependence estimate for this displacement
stress, including its curvature transport term. It is not a locality
theorem for a normalized quantum correlation or a massless propagator.

These bounds use standard resolvent reasoning also present in the previous
marked-locality work. The new result is the actual displacement-selected
stress kernel (14), (17), its normalization and its Ward contacts, not
a second award for the pre-existing general link-derivative theorem.

## 8. Exact translation normalization and what remains

At identity links the curvature term in (17) vanishes. Summing a constant
bond mark in direction \(\mu\), its kernel is

\[
\frac12\{\sum_x(H_{(x,\mu)}^+-H_{(x,\mu)}^-),\nabla_\nu^c\}.
\]

On a full thermal Fourier mode the first factor is
\(-i\partial_{p_\mu}H(p)\) and the difference is
\(i\sin p_\nu\). Hence the exact stress response, at every momentum, is

\[
\delta D[\text{uniform stress mark}](p)
  =\sin p_\nu\,\partial_{p_\mu}D(p),
\qquad
\left.\partial_{p_\rho}
 [\sin p_\nu\,\partial_{p_\mu}D(p)]\right|_{p=0}
  =\frac{i}{2}\delta_{\rho\nu}\gamma_\mu.
\tag{28}
\]

The second equality uses the original exact free symbol from (12) of
`ward20_current_and_defect.md`, whose derivative at zero is
\(i\gamma_\mu/2\). This is a derivative of the continuous free symbol;
it does not select a zero temporal mode from the antiperiodic spectrum.
It keeps the half-overlap factor. Together with the
coefficient-one displacement on every original generator in (4)--(5),
this fixes the microscopic translation normalization. There is no current
normalization chosen by subtracting a vacuum value or by selecting a spectator.

The Wilson part of the gauge normalization in (19) is fixed by
\(S_W=2\sum_p(2-\operatorname{Tr}U_p)\) and the original trace. For a
smooth link family, the exact fourth derivative of its elementary loop
trace at zero spacing is \(12\operatorname{tr}(F_{\mu\nu}^2)\).
The convolution response calculated above supplies its additional
coefficient. Thus the degree-four coefficient of the complete original
gauge action is exactly

\[
-\left[\frac1{g^2}+\frac{\int_{SU(2)}(X_1f)^2\,dU}{w(1)}\right]
 \sum_{\mu<\nu}\operatorname{tr}(F_{\mu\nu}^2).
\]

Its covariant displacement fixes precisely (19). All higher plaquette
and collar responses remain in (21). This identifies the classical
coefficient of the actual weight; it is not a quantum continuum convergence
theorem or a claim that the collar correction is small.

E14 remains incomplete. In particular, (21) and (18) have not been shown
to vanish or be absorbed into one local renormalized prescription in the
physical limit. Renormalized improvement mixing, uniform normalized
stress correlations, its identification with the same reconstructed
translation generators, and the physical vacuum-energy condition remain
open. The microscopic insertion and Ward law are substantive suppliers
for those questions, not their replacement.

## 9. Separate original Wilson--Majorana application

The Wilson application is stated only after checking its original action
convention. It uses the same original clover, generators, thermal shifts
and displacement (4), but its own Wilson weight and negative fermion
exponent. No result is transferred by identifying the two normalized measures.
The source is `../stage30_20261124/wilson/ward/current_and_ward.md`,
equations (1)--(7), together with
`../stage30_20261124/wilson/fine/source_module.md`, equation (1), at the
input main above. The directions \(0,1,2,3\) in that source are relabeled
\(1,2,3,4\) here, preserving the designated temporal direction and seam.
The original normalized statement uses \(|m|\le1/2592\), where its
partition function is strictly positive. Its constant oriented factor
\(\mathrm d\lambda/\operatorname{Pf}C\), hopping-field conversion and
source-row conversion remain exactly those of the source. The displacement
does not change those constants. The unnormalized polynomial identity
itself holds at every mass.

For
\[
D_W=(m+4)-\frac12\sum_\mu
       [(1-\gamma_\mu)T_\mu+(1+\gamma_\mu)T_\mu^\dagger],
\qquad \exp(-\lambda^TCD_W\lambda/2),
\tag{29}
\]
repeat (12)--(15) with the explicit Wilson hops in place of the \(H\)
hops and with no external \(\mathrm{chir}\). The sign-function response
is replaced by the identity map on the actual variation of \(D_W\).
The original fermion action is now positive. Accordingly the Wilson
stress insertion is

\[
\frac12\lambda^TC\left[
 \frac12\{(D_W)_{(x,\mu)}^+-(D_W)_{(x,\mu)}^-,\nabla_\nu^c\}
 -\frac14X_{(x,\mu),\,F_{\nu\mu}(x)-U_{x\mu}F_{\nu\mu}(x+\mu)U_{x\mu}^{-1}}D_W
 \right]\lambda,
\tag{30}
\]

and its remaining fermion insertion is
\(+\lambda^TC\{\epsilon,\delta_{1,\nu}D_W-[\nabla_\nu^c,D_W]\}\lambda/4\).
The mass commutes with the displacement, so no mass term has been dropped.
The gauge formula (21) uses the actual Wilson force without a smooth collar,
because that factor is absent in this original measure. Accordingly the
coefficient in (19) is exactly \(1/g^2\), and every multiplier
\(1+g^2\int(X_1f)^2/w(1)\) in (21) is replaced by one.
The Haar term (8)
is unchanged. The normalized Ward identity is (23) with precisely these
two fermion replacements and its actual original denominator.

For all Wilson link fields, \(\|F_{\nu\mu}\|\le1\); the mark in (30)
therefore has norm at most \(1+(1/4)4=2\) and strictly finite support in
the same at-most-six-site set. No admissibility condition or sign-kernel
gap is added to the Wilson measure. The free vertex is exactly

\[
\sin p_\nu\,\partial_{p_\mu}D_W(p),
\qquad
\left.\partial_{p_\rho}
 [\sin p_\nu\,\partial_{p_\mu}D_W(p)]\right|_{p=0}
 =i\delta_{\rho\nu}\gamma_\mu.
\tag{31}
\]

This is coefficient-one translation in the full Wilson kinetic convention,
not the overlap coefficient copied with its factor of two. The physical
continuum and vacuum-energy gaps stated in Section 8 remain open separately
on this route as well.

The exact executable checks and source identities accompany this note.
Their finite scope does not certify the analytic uniform estimates or
any omitted continuum statement.

## 10. Exact checks and the corrected failed sign

`check_covariant_translation_stress_dec09.py` checks the full 192 by 192
site-spin-color matrices on the declared thermal \(2^4\) lattice, all
compact links of its noncommuting rational fixture, all directions and
three real displacement profiles. It separately differentiates actual
clover loop products for the Haar divergence, checks the complete gauge
product and Bianchi expression, differentiates the literal free overlap
symbol at zero momentum, and tests both fermion exponents against every
source word of its declared finite exterior-algebra fixtures, including
zero-vacuum saturated coefficients. It does not substitute those finite
fixtures for the original physical integral or the analytic proof above.

The first exact replay rejected the sign of the last line of (7).
The failed candidate assigned a negative forward-difference Haar
divergence and a positive \(9/4\) identity-link stress. Direct loop
derivatives and the complete periodic sum instead gave the positive
divergence in (7), so the stress is the negative value in (8).
The final checker records this corrected telescoping sign explicitly.
That failed sign is not an accepted alternative convention.

The stress supplier is offered only for E14. No additional E04, E08 or
E16 credit is asserted for the resolvent estimate, the generic integration
identity, or the availability of all source coefficients.
