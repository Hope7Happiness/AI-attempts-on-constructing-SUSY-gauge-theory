# Small plaquettes and low Wilson singular energy do not suppress the complete current-relative defect

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro /root/wilson_proof.
Date: 9 December 2026, Asia/Shanghai.
Research input: ce301a0aa5a4d3428e4f948e7f7bd04e8845f23d.
Task: E07-wilson, [Issue 16](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/16),
whose live owner was read as lbotao399-stack.

This is a counterexample to a gauge-uniform pointwise or full lattice
Hilbert-norm bound that would make the complete canonically normalized
Wilson breaking small from small plaquettes and low fermion singular
energy alone. It also excludes current-relative suppression from those
two inputs. It does not disprove a signed, physically smeared Ward estimate.
The spatial oscillations and original gauge weight are calculated below.

All fields, the action, the complete polynomial breaking, its spinor
indices and normalization are those of
[current_and_ward.md](../../stage30_20261124/wilson/ward/current_and_ward.md),
equations (1), (2), (4), (7)--(9), (19), (21), Git blob
05529a8a27a14f7d99d927dc5f1daac5a51e85f5.
The full compact Wilson domain and bare mass zero are retained.
The coupling is the prescribed g_N squared equal to one divided by log N.

The earlier
[neutral two-link note](../../shaoyang-verified-evidence-20261126/E07/e07-stage30-neutral-two-links.md)
proves neutral covariance invariance under commuting link variations.
That is not a new claim here. The new calculation evaluates the complete
breaking at all periods below, with exact canonical and current-relative
norms. The first-block E08 theorem in
[full_defect_compact_block.md](../../joint60_20261209/wilson/full_defect_compact_block.md)
retains its conditional scope and is not contradicted.

## 1. Every plaquette and force

Take \(12\mid N\), \(N\ge36\), on the original \(N^4\) torus, and use
\[
 U_{x,2}=
 \begin{cases}
 e^{g_NT_3},&x_1\equiv1\pmod4,\\
 \mathbf1,&x_1\equiv0,2,3\pmod4,
 \end{cases}
 \qquad U_{x,0}=U_{x,1}=U_{x,3}=\mathbf1.                 \tag{1}
\]
Here \(T_3\) is the original anti-Hermitian generator with
\(-2\operatorname{tr}(T_3^2)=1\). The antiperiodic seam acts on the
Majorana field, not the periodic gauge links.
In residue order \(x_1=0,1,2,3\pmod4\), the only nonidentity
fundamental plaquettes are
\[
 (U_{12}(x))=(e^{g_NT_3},e^{-g_NT_3},\mathbf1,\mathbf1).
                                                               \tag{2}
\]
The exact identity
\[
 e^{g_NT_3}-e^{-g_NT_3}=4\sin(g_N/2)T_3                         \tag{3}
\]
evaluates every original clover leaf. Two use the plaquette at \(x_1\)
and two use the one at \(x_1-1\). The complete result is:

| \(x_1\bmod4\) | \(F_{12}^3/\sin(g_N/2)\) | \(E_2^3/\sin(g_N/2)\) | \((\nabla_1^cF_{12})^3/\sin(g_N/2)\) | \(((\nabla_1^cF_{12})^3-E_2^3)/\sin(g_N/2)\) |
|---|---:|---:|---:|---:|
| 0 | 1 | 2 | 0 | -2 |
| 1 | 0 | -4 | -1 | 3 |
| 2 | -1 | 2 | 0 | -2 |
| 3 | 0 | 0 | 1 | 1 |

All other color entries, curvature planes and force directions vanish.
The force uses the derivative of the actual action. A plaquette of angle
\(\alpha\) contributes \(4(1-\cos(\alpha/2))\) to \(S_W\). Its positive
occurrence has derivative \(2\sin(\alpha/2)\); the negative occurrence
has the opposite sign. The two incident \(12\) plaquettes give the
derivative \(2(\sin(\alpha_{\rm previous}/2)-\sin(\alpha_{\rm next}/2))\).
The original site force has the additional minus sign and averages
two equal endpoints. This yields the table. The other color derivatives
vanish by their full fundamental traces.

The exact maximal fundamental plaquette distance is
\[
 \max_p\|\mathbf1-U_p\|=2\sin(g_N/4)\longrightarrow0.             \tag{4}
\]

## 2. Complete polynomial evaluation and all spinor norms

Let \(\psi\) be any constant full four-spinor of norm one. Use one
original odd source mark \(\eta\) and evaluate the whole polynomial on
\[
 \lambda_x=\eta\,N^{-2}e^{i\pi x_0/N}T_3\psi.                   \tag{5}
\]
This is a directional coefficient of the original polynomial, not a
replacement of its field algebra, Gaussian integral or physical measure.
The complete cubic is evaluated too: its three factors contain \(\eta\)
and vanish because \(\eta^2=0\).
Complex directions are allowed by the original source algebra's complex
multilinearity. The phase in (5) changes sign at the original seam.

Use the original lattice Hilbert norm, with color metric
\(-2\operatorname{tr}\); \([\eta]\) reads the source coefficient.
Every adjoint link in (1) fixes \(T_3\), so all spatial covariant
differences of (5) vanish. For every full \(\psi\),
\[
\begin{aligned}
 \|[\eta]\lambda\|^2&=1,\\
 D_W[\eta]\lambda_x
 &=N^{-2}e^{i\pi x_0/N}T_3
 [1-\cos(\pi/N)+i\gamma_0\sin(\pi/N)]\psi,\\
 \|D_W[\eta]\lambda\|^2
 &=2(1-\cos(\pi/N))=4\sin^2(\pi/(2N)),\\
 \|W[\eta]\lambda\|^2&=(1-\cos(\pi/N))^2.                       \tag{6}
\end{aligned}
\]
The relation for \(D_W^\dagger D_W\) is the same scalar times the
entire four-spinor identity, not a selected matrix element.

Every original breaking term is now accounted for. In \(R_{\rm product}\),
spatial field differences and temporal curvature differences vanish.
In \(R_{\rm Bianchi}\), only the direction-one derivative of \(F_{12}\)
can survive, and its antisymmetric Clifford three-blade repeats a label.
Both remainders vanish. The mass term vanishes at \(m=0\); the cubic was
evaluated above. The force mismatch and Wilson term remain:
\[
\begin{aligned}
 [\eta]B(x)=N^{-2}e^{i\pi x_0/N}\bigl[
 &\gamma^2((\nabla_1^cF_{12})^3-E_2^3)(x)\\
 &+\gamma^{12}F_{12}^3(x)(1-\cos(\pi/N))\bigr]\psi.             \tag{7}
\end{aligned}
\]
The table gives the exact three averages
\[
 \frac{4+9+4+1}{4}=\frac92,\quad
 \frac{1+0+1+0}{4}=\frac12,\quad
 \frac{(-2)1+3(0)+(-2)(-1)+1(0)}4=0.                         \tag{8}
\]
The last equality cancels the complete spin-dependent cross term.
Consequently
\[
 \boxed{\displaystyle
 \|[\eta]B/g_N\|^2=
 \left(\frac{\sin(g_N/2)}{g_N}\right)^2
 \left[\frac92+\frac12(1-\cos(\pi/N))^2\right].}                \tag{9}
\]
For \(0<g_N\le1\), sine concavity on \([0,\pi/2]\) gives
\(\sin(g_N/2)\ge g_N/\pi\). Thus
\[
 \|[\eta]B/g_N\|^2\ge\frac9{2\pi^2},\qquad
 \lim_{N\to\infty}\|[\eta]B/g_N\|^2=\frac98,\qquad
 \lim_{N\to\infty}\|D_W[\eta]\lambda\|=0.                       \tag{10}
\]
Use the source inventory's existing
\(\chi=\sum_a\gamma(F^a)\lambda^a\). With the original current \(S_\mu/g_N\),
\[
\begin{aligned}
 \|[\eta]\chi\|^2&=\frac12\sin^2(g_N/2),\\
 \sum_{\mu=0}^3\|[\eta]S_\mu/g_N\|^2
 &=2\left(\frac{\sin(g_N/2)}{g_N}\right)^2,\\
 \frac{\|[\eta]B\|^2}{\|[\eta]\chi\|^2}
 &=9+(1-\cos(\pi/N))^2,\\
 \frac{\|[\eta]B/g_N\|^2}
      {\sum_\mu\|[\eta]S_\mu/g_N\|^2}
 &=\frac94+\frac14(1-\cos(\pi/N))^2.                          \tag{11}
\end{aligned}
\]
Equations (4), (6), (10), (11) prove the obstruction. Stronger curvature
regularity, physical source-weighted probability control or signed
cancellation have additional content and are not excluded.

## 3. Original gauge factor and exact physical-test cancellation

The full original action and its gauge factor on (1) are
\[
 S_W=2N^4(1-\cos(g_N/2)),\qquad
 e^{-S_W/g_N^2}
 =\exp\!\left[-\frac{2N^4(1-\cos(g_N/2))}{g_N^2}\right].       \tag{12}
\]
Elementary sine bounds give
\[
 \frac{g_N^2}{2\pi^2}\le1-\cos(g_N/2)\le\frac{g_N^2}{8},
 \qquad e^{-N^4/4}\le e^{-S_W/g_N^2}\le e^{-N^4/\pi^2}.       \tag{13}
\]
These are gauge factors, not normalized probabilities or neighborhood
masses. The full Pfaffian and Haar volume remain necessary.
The physical Wilson matrix here is invertible at every finite \(N\):
its real part is the covariant Laplacian and a parallel spinor cannot
satisfy the antiperiodic seam when all temporal gauge links are identity.
The oriented Pfaffian is strictly positive by the original
nonnegative-mass argument. No singular-source loophole is used.

Both coefficient sequences in (7) have zero average in the spatial
direction one. The following table gives their successive zero-mean
period-four primitives. In each row the backward difference of the
listed vector equals the previous row; the first backward difference
uses the cyclic value at residue three.

| Order | Force mismatch divided by \(\sin(g_N/2)\) | Curvature divided by \(\sin(g_N/2)\) |
|---|---|---|
| 0 | \((-2,3,-2,1)\) | \((1,0,-1,0)\) |
| 1 | \((-3/2,3/2,-1/2,1/2)\) | \((1/2,1/2,-1/2,-1/2)\) |
| 2 | \((-1,1/2,0,1/2)\) | \((0,1/2,0,-1/2)\) |
| 3 | \((-1/2,0,0,1/2)\) | \((-1/4,1/4,1/4,-1/4)\) |
| 4 | \((-1/8,-1/8,-1/8,3/8)\) | \((-1/4,0,1/4,0)\) |

For every periodic scalar or full-spinor test \(f\), summation by parts
on the entire spatial circle therefore gives the exact identity
\[
\begin{aligned}
 &\sum_{x_1=0}^{N-1}(-2,3,-2,1)_{x_1\bmod4}f(ax_1)\\
 &=\sum_{x_1=0}^{N-1}(-1/8,-1/8,-1/8,3/8)_{x_1\bmod4}
 \bigl[f(ax_1)-4f(a(x_1+1))+6f(a(x_1+2))\\
 &\hspace{48mm}-4f(a(x_1+3))+f(a(x_1+4))\bigr].              \tag{14}
\end{aligned}
\]
The curvature version replaces the two explicitly displayed residue
vectors by \((1,0,-1,0)\) and \((-1/4,0,1/4,0)\).
The fourth difference of a smooth test is its fourth derivative
integrated over four intervals of length \(a\). The sums of absolute
primitive coefficients are \(3N/16\) and \(N/8\), respectively.
Consequently the two complete one-dimensional bounds are
\[
\begin{aligned}
 \left\|\sum_{x_1}(-2,3,-2,1)_{x_1\bmod4}f(ax_1)\right\|
 &\le\frac{3Na^4}{16}\|\partial_1^4f\|_\infty,\\
 \left\|\sum_{x_1}(1,0,-1,0)_{x_1\bmod4}f(ax_1)\right\|
 &\le\frac{Na^4}{8}\|\partial_1^4f\|_\infty.                 \tag{15}
\end{aligned}
\]
All spinor positions are retained in these vector inequalities.
Smooth tests of compact support away from the spatial seam can be
extended periodically and obey the same formulas.

For a deterministic physical smearing, now use exactly the source's
physical dilations, rather than the unit Hilbert norm in (5):
\[
 \lambda_x=\eta a^{3/2}e^{i\pi x_0/N}T_3\psi,\qquad
 \xi_x=a^{-1/2}\xi(ax),\qquad Na=\ell.                       \tag{16}
\]
The temporal phase is independent of \(x_1\). Apply (15) separately
at every other coordinate, retaining the original charge matrix
and all Clifford matrices. Their operator norms equal one. Equations
(7), (15), (16) give the full canonical bound
\[
\begin{aligned}
 \left|\sum_x\xi_x^TC\,[\eta]B(x)/g_N\right|
 &\le N^4a^5\frac{\sin(g_N/2)}{g_N}
 \left[\frac3{16}+\frac{1-\cos(\pi/N)}8\right]
 \|\partial_1^4\xi\|_\infty\\
 &\le\frac{\ell^4a}{8}\|\partial_1^4\xi\|_\infty.             \tag{17}
\end{aligned}
\]
The last inequality uses \(\sin(g_N/2)/g_N\le1/2\) and
\(1-\cos(\pi/N)\le1/2\), valid on the stated sequence.
Thus this entire source-direction family has a vanishing canonically
smeared breaking although its current-relative norm never vanishes.
Equation (17) concerns the deterministic family (1), (16). It is
not a source-correlation bound after the full Haar/Berezin integral
and does not supply physical vacuum normalization or an interacting
critical trajectory.

## 4. Full source Haar cancellation before a signed estimate

For any original ordered polynomial \(O(U,\lambda)\) with smooth gauge
coefficients, integrating the entire Haar derivative in the original
negative-exponent Majorana theory gives
\[
\begin{aligned}
&\left\langle\left[
 -\sum_{\nu,a}\gamma^\nu E_\nu^a(x)\lambda_x^a
 +\frac{g^2}{4}\sum_{\nu,a}\gamma_\nu\lambda_x^a
 \left\{\lambda^TC\left(
 X_{(x,\nu),a}D_W+
 \sum_b(\operatorname{Ad}U_{x-\nu,\nu}^{-1})^{ab}
 X_{(x-\nu,\nu),b}D_W\right)\lambda\right\}
 \right]O\right\rangle\\
&\quad=\frac{g^2}{2}\sum_{\nu,a}
 \left\langle\gamma_\nu\lambda_x^a\left[
 X_{(x,\nu),a}O+
 \sum_b(\operatorname{Ad}U_{x-\nu,\nu}^{-1})^{ab}
 X_{(x-\nu,\nu),b}O\right]\right\rangle.                      \tag{18}
\end{aligned}
\]
In fact the forward identity, fixing every sign, is
\[
 \langle(X_{e,a}S_W)\lambda_x^aO\rangle
 =g^2\langle\lambda_x^aX_{e,a}O\rangle
 -\frac{g^2}{2}
 \langle\lambda_x^a[\lambda^TC(X_{e,a}D_W)\lambda]O\rangle.    \tag{19}
\]
For the backward link differentiate its entire transported coefficient.
The extra divergence vanishes by the exact adjoint-generator identity
\[
 \sum_bX_{(x-\nu,\nu),b}
   (\operatorname{Ad}U_{x-\nu,\nu}^{-1})^{ab}
 =-\sum_{b,c}(\operatorname{Ad}U^{-1})^{ac}
                       (\operatorname{ad}T_b)^{cb}=0.         \tag{20}
\]
Inserting the source's minus one half in \(E\) proves (18).
No individual Pfaffian is divided out; saturated zero strata and moving
source rows remain. The right side differentiates the entire spectator,
including curvatures, averaging paths and link-dependent source factors.
It vanishes for spectators independent of both incident links; actual
link support, rather than only fermion-site separation, is required.
The identity first holds for the undivided polynomial integral.
Normalization by the original thermal partition is legitimate on its
declared positive-transfer mass interval.

Equation (18) is an evaluated consequence of the original Haar identity,
not a new symmetry law or a second E06 award. It identifies the necessary
grouping after (10). It does not bound the remaining product, Bianchi,
Wilson or critical-mass terms, or justify dropping differentiated
source minors after blocking.

## 5. Verification and the remaining estimate

Run the adjacent check_low_energy_full_defect.py with Python's isolated
mode. It evaluates all four clover paths and both force-derivative signs
with exact fundamental matrices; checks every spin/color direction of
the Clifford and force identities; verifies the thermal Laurent
singular relation, breaking norm and period-four primitives; and checks
undivided negative-exponent derivatives through complete twelve-coordinate
singular source fixtures. Imported Git blobs are verified.
No full Haar integral or uniform probability estimate is evaluated.

The first remaining estimate is the original physical, vacuum-normalized,
source-weighted signed residual after (18), on the same tuned family
with every source response retained. The example excludes replacing it
by small plaquettes plus low fermion singular energy alone. The explicit
deterministic cancellation (17) supplies a precise positive control in
the same family without making that replacement.
No score, acceptance criterion, route status or regulator is changed.
