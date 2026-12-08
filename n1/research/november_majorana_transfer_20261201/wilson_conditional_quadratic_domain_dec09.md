# Conditional quadratic source domain for the complete Wilson blocking output

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), coordinated with #134. Route: Wilson–Majorana. Input main: 2dfa7aa14f60c34d65ca5c51d4eab31b473c1919. Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro, /root/wilson_dec09. Date: 9 December 2026, Asia/Shanghai.

The new statement is a quantitative domain satisfied by the **actual complete source functional conditional on the actual coarse gauge links**, and preserved by its next physical block. It concerns the full quadratic source matrix read from the non-Gaussian density; every higher interaction and original source coefficient remains in that density. The domain is established for nonnegative bare mass. It does not identify the interacting critical mass or close the full analytic interaction norm.

## 1. Exact original input and the conditional source functional

Keep the complete original Wilson operator \(D_W(m)\), charge matrix \(C\), canonical Majorana field \(\lambda\), negative fermion exponent, Wilson gauge action, all compact \(SU(2)\) links, and the antiperiodic thermal seam. The [original blocking proof](../stage30_20261124/wilson/exact_blocking.md), Git blob e002bf79664cbee709479407f7ae9a9728935fc1, supplies, with \(b=3^j\),

\[
Q_bQ_b^\dagger=1,\qquad Q_bC^{-1}Q_b^T=C^{-1},
\qquad
c_b=\frac{1-b^{-1}}2,
\qquad
c_{3b}=\frac13+\frac{c_b}{3}.
\tag{1}
\]

Here \(Q_b\) is the complete covariant cell average already defined by the original blocking prescription. The normalized kernel has mean \(b^{-1/2}Q_b\lambda\) and covariance \(c_bC^{-1}\). Its integral over **all** retained Majorana variables is one. It acts on the original non-Gaussian density without replacing it by a quadratic action.

For the remaining formulas, \(U_b\) means the actual ordered products of \(b\) fine links along the coarse edges. Fixing \(U_b\) has the original probability-Haar disintegration: solve one last fine link in every coarse edge and leave all other fine links free. These last links are distinct, and the Jacobian is one.

Use \(Z_b(U_b,t,\eta)\) for the complete source polynomial on that Haar fiber, after integrating every fine and retained Majorana field, with \(\eta\) on the left of the full terminal column \(\chi_b\). The finite real parameters \(t_i\) couple bounded real gauge functions \(h_i\) by the factor \(\exp(\sum_i t_i h_i)\), in both numerator and denominator. At \(t=0\) this is the original gauge law. Write \(Z_b(U_b,t,0)\) for its source-free gauge marginal. It is **not** the degree-zero coefficient of the unintegrated coarse Grassmann density.

Every coefficient is an undivided finite Pfaffian-minor integral on a compact Haar fiber. The conditioning does not remove a fine kernel stratum or any higher source coefficient.

The [quadratic Wilson theorem](wilson_quadratic_amputation_dec07.md), Git blob 0fa2e28964fa6c31669f3cb57891e88e66e4af18, proved on the original full unblocked field, for \(m\ge0\),

\[
\begin{aligned}
&(m+8)\operatorname{Re}D_W-D_W^\dagger D_W\\
&\quad=
16\,1-\big((m+4)1-D_W\big)^\dagger
             \big((m+4)1-D_W\big)
+m\big((m+8)1-\operatorname{Re}D_W\big)\ \ge0,\\
&D_W\text{ invertible}\quad\Longrightarrow\quad
\operatorname{Re}D_W^{-1}\ge\frac1{m+8}\,1.
\end{aligned}
\tag{2}
\]

The original oriented Pfaffian is nonnegative at \(m=0\), positive at \(m>0\), and is used with its original sign. At \(m=0\) every nonzero kernel is the complete four-spinor tensor the parallel color-site space. Its dimension is a positive multiple of four. Thus its two-source minor vanishes, while its higher source minors remain present. These facts concern the entire physical operator.

## 2. Strict normalization on every coarse gauge fiber

For \(m>0\), positivity of the original Pfaffian at every fine field immediately gives

\[
Z_b(U_b,t,0)>0.
\tag{3}
\]

At \(m=0\), strict positivity on a **specified** coarse fiber requires an additional argument; it does not follow from the already known unconditional partition function.

Let \(b\ge3\). Inside one fine \(b^4\) cell choose the site with relative coordinates \((1,1,1,1)\). Consider the two elementary plaquettes in the \((0,1)\) and \((2,3)\) planes based there. Their vertices have relative coordinates one or two. None of their links belongs to any coarse edge path, whose three transverse coordinates are multiples of \(b\). The two plaquettes have disjoint link sets, although they share their base site.

All coarse products \(U_b\) can therefore be fixed first. Within their Haar fiber, vary one free link in each of these two plaquettes so that their fundamental holonomies become respectively \(\mathrm i\sigma_1\) and \(\mathrm i\sigma_2\). This always has a unique solution for each varied link once the other three factors are held fixed. The corresponding adjoint holonomies are rotations by angle \(\pi\) about the first and second color axes:

\[
\operatorname{Ad}(\mathrm i\sigma_1)
 =\operatorname{diag}(1,-1,-1),\qquad
\operatorname{Ad}(\mathrm i\sigma_2)
 =\operatorname{diag}(-1,1,-1).
\tag{4}
\]

Their common fixed-vector space is zero, also over the complex numbers. A covariantly constant color section must be fixed by both holonomies at their base site. It consequently vanishes there and, by parallel transport along the connected fine lattice, at every site. The spin-independent Wilson kernel characterization following (2) now gives

\[
\ker D_W(0)=0
\tag{5}
\]

at this fine configuration, with its original temporal seam. Both plaquettes lie inside the cell and cross no seam. The argument eliminates the full four-spinor kernel, rather than choosing a spinor component.

The oriented zero-mass Pfaffian is therefore strictly positive at this point of the fiber. It is a continuous function of all free fine links. A nonempty relative open neighborhood has strictly positive Pfaffian and positive Haar measure. The Wilson Boltzmann weight is strictly positive there. The bounded real tilt satisfies

\[
e^{-\sum_i|t_i|\|h_i\|_\infty}
\le e^{\sum_i t_i h_i}
\le e^{\sum_i|t_i|\|h_i\|_\infty}.
\tag{6}
\]

Integrating over that neighborhood proves (3) for \(m=0\), for **every** coarse gauge configuration and every finite real tilt.

At \(b=1\), fixing all gauge links can of course leave a vacuum-zero field. No conditional normalization is asserted there. The unconditioned \(b=1\) source law has the positive normalization already proved by the original theorem. Every proper physical block, beginning with \(b=3\), has the everywhere strictly positive coarse gauge marginal just established.

This proof uses no quantitative lower bound on \(Z_b(U_b,t,0)\). The following source estimate does not pay an inverse of a possibly small conditional partition function.

## 3. The actual conditional quadratic domain

Define \(G_b(U_b,t)\) by the quadratic term of the actual complete normalized logarithm:

\[
\log\frac{Z_b(U_b,t,\eta)}{Z_b(U_b,t,0)}
=-\frac12\eta^TG_b(U_b,t)C^{-1}\eta
 +\bigl[\text{all terms of degree at least four in }\eta\bigr].
\tag{7}
\]

The minus sign is the original Wilson negative-exponent, left-source convention. Every higher coefficient in (7) is retained.

On invertible fine fields the exact Gaussian block identity gives

\[
G_b(U_b,t)
=c_b\,1+\frac1b
 \frac{\displaystyle
 \int_{U_b}
 e^{-S_W/g^2+\sum_i t_i h_i}\,
 \frac{\operatorname{Pf}(CD_W)}{\operatorname{Pf}(C)}
 Q_bD_W^{-1}Q_b^\dagger\,dU}
 {\displaystyle Z_b(U_b,t,0)}.
\tag{8}
\]

The notation \(\int_{U_b}\) is the probability-Haar integral on the fiber specified in section 1. The product of the Pfaffian with the inverse in its numerator is its ordinary two-source complementary-minor polynomial. At bare mass zero it extends by zero to every singular fine field, since those kernels have dimension at least four. Formula (8) is therefore an expression for the **integrated polynomial**, not a prescription to divide a singular fine Pfaffian.

Multiply (2) by the nonnegative fine Pfaffian, conjugate by the full \(Q_b\), and integrate over this same fiber. Equation (1) gives \(Q_bQ_b^\dagger=1\), and (3) permits division only by the final conditional scalar. Thus

\[
\boxed{\displaystyle
\operatorname{Re}G_b(U_b,t)
\ge
\left(\frac{1-b^{-1}}2+\frac1{b(m+8)}\right)1
=\frac{(m+8)(b-1)+2}{2b(m+8)}\,1.}
\tag{9}
\]

For any full terminal spinor \(v\), Cauchy–Schwarz applied to
\(\operatorname{Re}\langle v,G_bv\rangle\) gives

\[
\boxed{\displaystyle
\|G_b(U_b,t)^{-1}\|
\le\frac{2b(m+8)}{(m+8)(b-1)+2}
\le m+8.}
\tag{10}
\]

The second inequality follows from
\[
(m+8)(b-1)+2-2b=(m+6)(b-1)\ge0.
\]

The bound is independent of the volume, coupling, coarse gauge configuration, and real bounded gauge tilt. At exactly zero bare mass it reads

\[
\operatorname{Re}G_b\ge\frac{4b-3}{8b}\,1,
\qquad
\|G_b^{-1}\|\le\frac{8b}{4b-3}.
\tag{11}
\]

At \(b=1,3,9\), the unconditioned-or-properly-conditioned inverse bounds are respectively \(8,\ 8/3,\ 24/11\). On the complete original nonnegative window \(0\le m\le1/2592\), the uniform upper bound \(m+8\) is at most \(20737/2592\).

The original charge relation also passes through the real spin-independent averages and the same real gauge integral:
\[
G_b^TC=CG_b,\qquad C^\dagger C=1.
\tag{12}
\]
It makes \(-G_bC^{-1}\) the invertible skew linear coefficient of the complete odd mean-field map. Its nonlinear inverse exists by the terminating degree-by-degree construction already used in the unblocked Wilson theorem. This is an inverse on the entire original terminal column.

## 4. The next physical step uses the actual output

The quantitative domain (9) is preserved by applying the next original block to the **complete density just obtained**.

At a fixed next coarse gauge field \(U_{3b}\), the normalized marginal on the intermediate \(U_b\) fiber has nonnegative weight proportional to \(Z_b(U_b,t,0)\), with its exact Haar disintegration. It has a strictly positive denominator by section 2. Use the original next-step average \(Q\), evaluated at those actual intermediate gauge links. The full next quadratic source coefficient is

\[
G_{3b}(U_{3b},t)
=\frac13\,1+\frac13
 \frac{\displaystyle\int_{U_{3b}}
 Z_b(U_b,t,0)\,QG_b(U_b,t)Q^\dagger\,dU_b}
 {\displaystyle\int_{U_{3b}}Z_b(U_b,t,0)\,dU_b}.
\tag{13}
\]

To prove (13), insert the complete next normalized Majorana kernel before any integration. Its generating factor is
\[
\exp\!\left(-\frac16\eta^TC^{-1}\eta\right)
 \exp\!\left(\frac1{\sqrt3}\eta^TQ\chi_b\right).
\]
Its quadratic coefficient is the sum of the displayed Gaussian contact and the original full two-field reading of \(\chi_b\). Odd one-field vacuum readings vanish by parity. No term from a higher interaction is deleted: all of them already affect the full two-field reading through integration against the complete density. Exact coefficientwise Fubini then gives (13).

Combining (9), (13), and \(QQ^\dagger=1\) proves

\[
\begin{aligned}
\operatorname{Re}G_{3b}(U_{3b},t)
&\ge
\left[\frac13+\frac13
 \left(c_b+\frac1{b(m+8)}\right)\right]1\\
&=\left(c_{3b}+\frac1{3b(m+8)}\right)1.
\end{aligned}
\tag{14}
\]

Thus the source-covariance inequality holds on the actual next output, with the exact noise, conditional normalization, physical dilation and mass dependence. It is not a statement about the next-step fine kinetic operator.

Equations (13)–(14) are conditional source-coefficient identities. The fine supersymmetry variation need not preserve a fixed coarse gauge fiber; no fiberwise supersymmetry Ward identity is inferred from them. Such an identity must include the induced coarse gauge variation.

## 5. November source comparison and scope

The inspected November declaration is “poly_num” at lines 26–28 of
[Lamplight.lean](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/SU5/Reconstruction/Quanta/Lamplight.lean),
Git blob 0ae62a3467ce55f848a06db09427304a11500ea4. Its exact marked-reading equality requires the supplied “Granted” step, its branch/alignment hypotheses, and the original complete marked density. The later “polar_onward” declaration additionally requires the positive donor endpoint. Neither theorem supplies Wilson conditional positivity automatically. Here the actual Wilson exact kernel and Haar fiber fulfill the finite marked-reading role directly, and section 2 supplies the separate conditional normalization argument. No chiral donor continuum or positivity claim is imported. The file was read; no fresh Lean build is claimed.

The new supplier is the exact conditional normalization and the invariant **quadratic source** domain (9), (13), (14), used in the complete two-current Legendre construction. It does not bound all higher interactions in the required local analytic norm. The existence of the entire marked Legendre polynomial uses the finite nilpotent inverse, but it is not a bound on all its coefficients.

In particular, the inverse source covariance is not the quadratic coefficient of the unintegrated Wilsonian density when higher interactions are present. The following exact four-variable example, identified by the distinct scope auditor, prevents that inference. For \(0<t\le1\), consider the complete density
\[
1+t(\lambda_1\lambda_2+\lambda_3\lambda_4)
  +t\lambda_1\lambda_2\lambda_3\lambda_4
=(1-t)\,1+t\,e^{\lambda_1\lambda_2+\lambda_3\lambda_4}.
\tag{15}
\]
With the displayed orientation its integral is \(t\). Its normalized pair covariances are one in the two displayed ordered pairs. Its full logarithm, however, is
\[
t(\lambda_1\lambda_2+\lambda_3\lambda_4)
 +(t-t^2)\lambda_1\lambda_2\lambda_3\lambda_4.
\tag{16}
\]
The Wilsonian quadratic coefficient is \(t\), with no positive lower bound independent of \(t\), although the source covariance remains fixed. The zero-density summand and its saturated sources in (15) are retained. This is an exact algebraic negative control, not a new physical Wilson ensemble.

The same obstruction does not depend on a zero-vacuum summand. For every integer \(n\ge2\), take the positive mixture of the two complete Gaussian densities
\[
\exp\!\left(\frac{\lambda_1\lambda_2+\lambda_3\lambda_4}{n}\right),
\qquad
\exp\!\left(2(\lambda_1\lambda_2+\lambda_3\lambda_4)\right),
\]
with weight \((n-1)/[(2n-1)(n+1)]\) on the second density. Both Gaussian quadratic coefficients are strictly positive, and both inverse kinetic coefficients are at least \(1/2\). Their first and second coefficient moments are exactly equal to \(2/(n+1)\). Consequently the normalized pair covariance is one in each of the two displayed pairs, while the full Wilsonian quadratic coefficient is \(2/(n+1)\). The normalized connected four-source coefficient is \((n-1)/2\). Thus positivity of every Gaussian component and a fixed inverse source matrix still do not supply either a uniform Wilsonian kinetic coefficient or a bound on the connected higher source terms. This stronger algebraic diagnostic was supplied by the distinct scope auditor and is replayed by the checker.

No local bound on \(G_b^{-1}\), negative critical-mass estimate, physical current amplitude bound, interacting massless trajectory or complete induction is established. Neither C15 nor C17 credit is requested from source invertibility alone.

The companion exact checker verifies the two independent interior holonomies at fixed coarse products, all full block-noise signs, the conditional quadratic recursion, the complete source inverse, and the displayed rational constants. Those are finite checks of the executed identities. The fiber-positivity and cutoff-independent bounds are the analytic arguments above.

Signed: ChatGPT GPT-6 Astra Pro, /root/wilson_dec09. Any status change requires a separate full-criterion scope review. This proof edits no criterion, grade, ledger or score.
