# Two exact obstructions to proposed shortcuts beyond the stress supplier

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
`/root/overlap_dec09`. Date: 9 December 2026, Asia/Shanghai.
Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Input main `2dfa7aa14f60c34d65ca5c51d4eab31b473c1919`, tree
`14dfa6e58fc33666ee3cf4602127aa7a3a319d9f`.

This note receives **no milestone credit**. It records why two proposed
extensions do not follow from the available proofs. The first is a theorem
about the actual original overlap gauge image. The second is an exact
counterexample to an inference from stationarity and common-profile
positivity; it is not asserted to be a counterexample for the original
overlap continuum hierarchy. The full original fields, source polynomial,
normalization and all admitted components stay unchanged.

## 1. The actual first coarse scalar still has a support boundary

Use the exact physical factor-three gauge map of
`uv20_exact_blocking.md`: each coarse edge is the ordered product of its
three fine edges, and the last edge is solved as

\[
 U_3=(U_1U_2)^{-1}U_{\mathrm{coarse}}.
\]

The remaining 320 fine Haar variables per coarse cell and all coarse
Haar variables give exactly the original Haar measure, with Jacobian one.
No factorization of the physical weighted fibers is assumed.

Every elementary fine plaquette with nonzero original density obeys
\(\|1-U_p\|<1/120\). A coarse plaquette has a three by three fine
plaquette filling. For clarity, enumerate its rows by \(j=0,1,2\) and
columns by \(i=0,1,2\), in its two oriented fine directions. Transport
each elementary plaquette to the lower left corner by the path up the
left edge to row \(j\), then across that row to column \(i\).
The ordered product of those transported plaquettes, taking rows
\(j=0,1,2\) and within each row columns \(i=2,1,0\), equals the
coarse boundary loop exactly. Within each row the reverse vertical edges
cancel the next forward vertical edges; between rows the top horizontal
path cancels the next bottom horizontal path. This calculation uses
ordered matrix multiplication and does not commute any links.

For any unitary matrices the identity

\[
 1-U_1\cdots U_9
 =\sum_{r=1}^9 U_1\cdots U_{r-1}(1-U_r)
\]

and unitary invariance of the operator norm therefore give

\[
 \|1-U_{\mathrm{coarse},\mu\nu}\|
 \le\sum_{p\text{ in its nine-face filling}}\|1-U_p\|
 <\frac9{120}=\frac3{40}.
\tag{1}
\]

The inequality applies on every original physical fiber, including all
admitted topological components. It is a necessary support condition on
the actual image, not an imposed new coarse plaquette condition.

Consider the constant coefficient in the **entire** first coarse
Grassmann density. With the original \(L_m=D_m+Q_3^\dagger Q_3\), it is
exactly

\[
 3^{-6V_c}\int_{\operatorname{fiber}(U_{\mathrm{coarse}})}
       \left(\prod_p W_\beta(U_p)\right)
                  \operatorname{Pf}(CL_m(U))\,dU_{\mathrm{free}}.
\tag{2}
\]

Here \(V_c\) is the number of coarse sites, as in the original block.
All nonconstant coefficients remain in the same density; (2) is examined
only to test a proposed bound on its logarithmic derivative.
The original first-lift bound
\(\operatorname{Re}L_m\ge1/156\), for \(0\le m\le1\), gives its
strictly positive oriented lifted Pfaffian on the original support.
The compact fiber integral in (2) is smooth in all coarse links: the
original weighted minors extend smoothly by zero through the collar,
and the solved-link map above is smooth on the full compact groups.
At identity coarse links it is positive because an open fiber
neighborhood of the identity fine field has positive weight and positive
lifted Pfaffian. The same is true in a coarse neighborhood by continuity.
By (1), it is zero whenever any coarse plaquette obeys
\(\|1-U_{\mathrm{coarse},\mu\nu}\|\ge3/40\).

The original physical coarse gauge marginal has the same support
conclusion: integrate all the retained coarse Grassmann variables in
the same complete density. Equivalently its fiber integrand is the
original nonnegative \(\operatorname{Pf}(CD_m)\) rather than the lifted
Pfaffian. At identity links the antiperiodic temporal spectrum makes
the physical massless matrix invertible, so its positive component is
also nonempty. Its zero-mode strata remain in the integral.

There cannot be a bounded logarithmic derivative on the entire positive
part of either scalar. To prove this with an actual coarse path, vary
one coarse link as \(e^{t\pi T_1}\), \(0\le t\le1\), and leave all
others at the identity. An adjacent coarse plaquette then has

\[
 \|1-e^{t\pi T_1}\|=2\sin(\pi t/4).
\]

The scalar is positive initially and is zero once
\(t\ge(4/\pi)\arcsin(3/80)\). Let \(t_*\) be the first zero along
this path, and denote either positive scalar on \([0,t_*)\) by
\(p(t)\). This notation is only the restriction of the explicitly
specified scalar, not a replacement measure. If
\(|p'(t)/p(t)|\le M\) on that interval, integration would give

\[
 p(t)\ge p(0)e^{-Mt}\ge p(0)e^{-Mt_*}>0,
\]

contradicting continuity and \(p(t_*)=0\). Thus

\[
 \sup_{0<t<t_*}\left|\frac{p'(t)}{p(t)}\right|=\infty.
\tag{3}
\]

This statement holds at each fixed finite cutoff and coupling. It does
not preclude weighted derivative estimates, local distributional norms,
or an actual renormalization theorem. It rules out the proposed shortcut
that compact gauge integration and the uniform fine gap automatically
produce a uniformly bounded conditional force.

## 2. The actual supersymmetry tangent does not fix a coarse fiber

Keep the original odd link variation \(Q_\xi U_e=v_eU_e\) from
`ward20_current_and_defect.md`, with its two original endpoint spinors,
curvatures and seam signs. Direct differentiation of an actual coarse
edge gives

\[
 Q_\xi U_{\mathrm{coarse}}
 =\left[v_1+U_1v_2U_1^{-1}
        +U_1U_2v_3(U_1U_2)^{-1}\right]U_{\mathrm{coarse}}.
\tag{4}
\]

Every link matrix in this product is even, so the displayed formula has
no omitted graded interchange sign. At identity links, choose the
original gluino supported at an internal vertex of the three-edge path
and a spinor test nonzero there. The endpoint contributions of the two
adjacent links add to
\(g\lambda^TC\gamma_\mu\xi\), with the original color generator,
and are a nonzero polynomial in the full spinor coordinates. Thus (4)
is generically nonzero. The variation moves the coarse edge and is not
a vector field within a fixed fiber.

Haar integration by parts on the original complete space remains valid.
After disintegration, it has a coarse-link response with precisely (4)
in addition to the fiber derivative and all source and averaging-map
contacts. Dropping that response is not the original Ward identity.
Dividing the resulting response by (2) does not repair the problem:
the logarithmic-boundary obstruction (3) is still present.

For E08 the remaining needed estimate is a controlled local expansion
of the **complete physical Ward defect**, with one common permitted
channel prescription, all equation-of-motion and coincident-source
contacts, and a remainder uniform in physical cutoff units after the
actual gauge integral. Bounds on the fine sign kernel, lifted Pfaffian
or a generic conditional mark do not supply that estimate.

## 3. Common temporal profiles do not imply independent-profile positivity

The accepted note `four_space_reflected_spatial_words.md` proves
positivity for any finite spatial gauge dictionary with one common
temporal profile

\[
 h_\lambda(t)=\sqrt{\frac{\lambda}{\pi t}}e^{-\lambda t},
 \qquad t>0,
\]

and for certain dictionary-dependent common smooth profiles. It
explicitly excludes different profiles on different words and arbitrary
positive-time histories. The proof uses an even positive translation
spectral measure and the common-profile multiplier
\(\lambda^2/(\lambda^2+\omega^2)\).

The following bounded stationary process has those same spectral inputs
and shows why they cannot establish the excluded conclusion. Let
\(\phi\) be uniformly distributed on \([0,2\pi]\), and set
\(A(t)=\cos(t+\phi)\). Reflection sends \(\phi\) to \(-\phi\),
preserves this probability law, and fixes its time-zero even spatial
dictionary. Direct integration gives

\[
 \mathbb E[A(t)A(s)]=\tfrac12\cos(t-s),
 \qquad
 \mathbb E[A(-t)A(s)]=\tfrac12\cos(t+s).
\tag{5}
\]

The Fourier transform of the displayed profile, obtained from the
Gaussian integral after the substitution \(t=u^2\), is

\[
 \int_0^\infty h_\lambda(t)e^{it\omega}\,dt
       =\sqrt{\frac{\lambda}{\lambda-i\omega}}.
\tag{6}
\]

The root is the analytic one positive at \(\omega=0\).
For \(\omega=1\), the two values \(\lambda=3/4\) and \(15/8\) give
exactly

\[
 \sqrt{\frac{3/4}{3/4-i}}=\frac{\sqrt3}{5}(2+i),
 \qquad
 \sqrt{\frac{15/8}{15/8-i}}=\frac{\sqrt{15}}{17}(4+i).
\tag{7}
\]

Write \(F_\lambda=\int_0^\infty h_\lambda(t)A(t)\,dt\) for these
two declared tests. By (5)--(7), their complete reflected Gram matrix is

\[
 \begin{pmatrix}
 \mathbb E[(\Theta F_{3/4})F_{3/4}]&
 \mathbb E[(\Theta F_{3/4})F_{15/8}]\\
 \mathbb E[(\Theta F_{15/8})F_{3/4}]&
 \mathbb E[(\Theta F_{15/8})F_{15/8}]
 \end{pmatrix}
 =
 \begin{pmatrix}
 9/50&21\sqrt5/170\\
 21\sqrt5/170&225/578
 \end{pmatrix},
 \qquad\det=-\frac9{1445}.
\tag{8}
\]

Both individual reflected norms are positive. Their independent-profile
combination nevertheless satisfies

\[
 \mathbb E\left[\Theta\left(F_{15/8}-\frac{35\sqrt5}{51}F_{3/4}\right)
              \left(F_{15/8}-\frac{35\sqrt5}{51}F_{3/4}\right)\right]
       =-\frac{10}{289}.
\tag{9}
\]

The example also admits strictly positive-time smooth compact tests.
Choose real \(g_{3/4},g_{15/8}\in C_c^\infty((0,\infty))\) with
\(\|g_\lambda-h_\lambda\|_1<1/1000\). Such functions exist by
cutting off the integrable endpoint and tail and then smooth
convolution inside the positive half-line. Since \(|A|\le1\) and
\(1+35\sqrt5/51<3\), replacing both profiles changes the reflected
form in (9) by less than

\[
 \frac3{1000}\left(6+\frac3{1000}\right)
       =\frac{18009}{1000000}<\frac{10}{289}.
\tag{10}
\]

Thus the smooth tests still have a negative reflected form. This is a
logical counterexample to the proposed extension, with an explicit
bounded probability process, not an assertion about the sign of the
corresponding original overlap matrix.

Already the mixed-profile two-time matrix for the **actual** limiting
gauge dictionary must be proved positive to progress toward D08 by this
route. The common-profile theorem provides only the special diagonal
profile restriction of that matrix. Products at different positive
times, all physical fermionic source sectors and the full reconstruction
regularity then require their own estimates. A nonnegative ordinary
gauge probability law does not resolve this first missing matrix.

## 4. Exact source identities and finite checks

All source files below were read at the input main above; the table
records their Git blob identities.

| Original source | Git blob |
|---|---|
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `first_lift_local_action.md` | `df0b6e1aa5025dd0c342fb6d0e286055647459f2` |
| `ward20_current_and_defect.md` | `b329e53892664337843c780a5750c964309e57af` |
| `four_space_reflected_spatial_words.md` | `e6bc5f14af2224481749680b5a6e9ccca0993ea5` |
| `four_space_balanced_equations.md` | `2360875ccd895312c3a81387a997aa24de145a33` |

The finite checker `check_quantum_supplier_obstructions_dec09.py`
verifies the noncommuting nine-face rectangle identity on its declared
exact compact-link fixture, the complete coarse product derivative,
and every algebraic constant in (7)--(10). Its receipt does not claim a
physical functional integral or a continuum positivity counterexample.
