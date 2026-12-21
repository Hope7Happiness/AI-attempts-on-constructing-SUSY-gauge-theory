# Full-density curvature identity for the terminal Hardy supplier

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14/C18. Li Botao, operator. OpenAI Codex GPT-5,
21 December 2026. Input main
**035f63a16d01120ddf89b6474b41fbacd49fc285**.

This note continues PR #707 in the unrestricted contact-normalized terminal-top
law and original massless vacuum units. It does not replace the physical law by
a probe. Its purpose is exact: remove the square of the complete first-order
score from the Hardy supplier and display the gauge-plus-Pfaffian Hessian which
a one- or two-loop proof with a uniform remainder must bound.

## 1. Weighted Yano identity with the terminal image connection

Let \(M\) be a smooth positive body chart in gauge-configuration space, with
product-Haar Riemannian volume \(dV\) and probability
\[
 dP=\rho\,dV .                                                \tag{1}
\]
Let \(E\to M\) be the real terminal-image bundle with its metric Kramers-frame
connection. For a smooth real vector field \(X\), put
\[
 d_X=\rho^{-1}\operatorname{div}(\rho X)
     =\operatorname{div}X+X\log\rho .                         \tag{2}
\]
For every smooth compactly supported section \(s\) of \(E\), define its
covariant Hessian by
\[
 \nabla^{E,2}s(X,X)=\nabla^E_X\nabla^E_Xs-
                    \nabla^E_{\nabla_XX}s .                   \tag{3}
\]
Then
\[
\boxed{
 \begin{aligned}
 E_P\|2\nabla^E_Xs+d_Xs\|^2
 =E_P\big[&\|s\|^2\{\operatorname{tr}((\nabla X)^2)
                 +\operatorname{Ric}(X,X)
                 -\operatorname{Hess}\log\rho(X,X)\}\\
            &+2\|\nabla^E_Xs\|^2
             -2\langle s,\nabla^{E,2}s(X,X)\rangle\big].
 \end{aligned}}                                               \tag{4}
\]
Here
\(\operatorname{tr}((\nabla X)^2)=(\nabla_iX^j)(\nabla_jX^i)\);
it is not the Hilbert--Schmidt square.

To prove (4), first use the weighted Yano identity for the bundle-valued
one-form \(s\otimes X^\flat\):
\[
 E_P\|\operatorname{div}_P(sX)\|^2
 =E_P\left[(\nabla_i(sX)^j,\nabla_j(sX)^i)
 +\{\operatorname{Ric}-\operatorname{Hess}\log\rho\}(X,X)
   \|s\|^2\right].                                           \tag{5}
\]
The possible bundle-curvature contraction is zero: its two base indices are
contracted with the symmetric tensor \(X^iX^j\), while curvature is
antisymmetric in those indices. Expanding the first term in (5) gives
\[
 \|\nabla^E_Xs\|^2
 +2\langle s,\nabla^E_{\nabla_XX}s\rangle
 +\|s\|^2\operatorname{tr}((\nabla X)^2).                    \tag{6}
\]
Since
\[
 2\nabla^E_Xs+d_Xs=\operatorname{div}_P(sX)+\nabla^E_Xs,       \tag{7}
\]
weighted integration by parts gives
\[
 2E_P\langle\operatorname{div}_P(sX),\nabla^E_Xs\rangle
 =-2E_P\langle s,\nabla^E_X\nabla^E_Xs\rangle .             \tag{8}
\]
Equations (5)--(8) prove (4); the two connection-acceleration terms cancel.

## 2. Exact replacement of PR #707's score energy

Use precisely PR #707's neutral isolated-quartet cover \(H\), square
partition \(\sum_\alpha\chi_\alpha^2=1_H\), rank
\(r_\alpha\in\{3,4\}\) physical opening fields
\(X_{\alpha a}u_\alpha=e_a\), and true terminal image section
\[
 s_\alpha=\chi_\alpha F_\alpha .                             \tag{9}
\]
For every \(X=X_{\alpha a}\), let
\[
 \mathcal K_X=\operatorname{tr}((\nabla X)^2)+\operatorname{Ric}(X,X)
                -\operatorname{Hess}\log\rho(X,X).           \tag{10}
\]
Define
\[
 \begin{aligned}
 \mathcal B_H=\sum_\alpha{1\over(r_\alpha-2)^2}
 \sum_{a=1}^{r_\alpha}E_P\big[&\|s_\alpha\|^2\mathcal K_{X_{\alpha a}}
 +2\|\nabla^E_{X_{\alpha a}}s_\alpha\|^2\\
 &-2\langle s_\alpha,
 \nabla^{E,2}s_\alpha(X_{\alpha a},X_{\alpha a})\rangle\big].
                                                               \tag{11}
 \end{aligned}
\]
Equation (4), component by component in the same Kramers bundle used in
PR #707, proves the exact equality
\[
 \boxed{\mathcal S_H=\mathcal B_H}.                           \tag{12}
\]
Therefore, if the fifth singular value obeys the same fixed gap
\(\sigma_5(D)\ge\delta x_c\), PR #707 becomes
\[
 \boxed{
 E_P[1_H\mathcal J_K]\le
 \mathcal B_H+{12\cdot32^4\over\delta^2}.}                   \tag{13}
\]
This is not a new assumption disguised as notation: (11) is exactly the
old squared full-score energy, with no inequality and no discarded boundary
term. In particular the signed terms in (11) cannot be bounded separately
by absolute values without usually losing the supersymmetric cancellation.

## 3. The complete physical Hessian to be controlled before blocking

On the positive body stratum PR #707 has
\[
 \log\rho=\log w_\beta+{1\over2}\operatorname{Re}\log\det L_c,
 \qquad L_c=D+\alpha_cQ_c^*Q_c.                              \tag{14}
\]
Along a configuration-space geodesic with initial velocity \(X\), (14)
gives exactly
\[
\boxed{
 \begin{aligned}
 \operatorname{Hess}\log\rho(X,X)
 =&\operatorname{Hess}\log w_\beta(X,X)\\
 &+{1\over2}\operatorname{Re}\operatorname{Tr}
 \left[L_c^{-1}\nabla_X^2L_c
 -L_c^{-1}(\nabla_XL_c)L_c^{-1}(\nabla_XL_c)\right].
 \end{aligned}}                                               \tag{15}
\]
Thus (11) retains the collar Hessian, the complete terminal Pfaffian force
response, the projected-source deformation and the transported terminal
rows. The second trace in (15) is the fermion bubble which must be combined
with the gauge Hessian before estimating a remainder. Chiral and Kramers
identities act on this paired trace and on the covariant derivatives of
\(F_\alpha\); using them only after an absolute-value bound would destroy the
available cancellation.

A valid perturbative supplier for (13) is now a concrete statement: on a
fixed-positive-mass family of the charts in (9), evaluate the one- and
two-loop part of the entire signed integrand (11), including (15), and prove
a cutoff-uniform bound on the unexpanded remainder in the same physical
law. A classical dimension count, a pure-gauge Hessian, or an extensive
clipped-pressure error does not imply such a bound for one low quartet.

If \(P(H)\ge p>0\) and \(\mathcal B_H\le B<\infty\) uniformly, then PR #702
gives the same fixed positive least-singular-value threshold as PR #707 with
\(S\) replaced by \(B\). This implication remains conditional on the event
mass, rank-three right inverse and fixed fifth gap.

Thermal resonance without three quantitative openings, rank-one/rank-two
crossings, extended low modes, charged-sector saturation and accidental or
topological kernels remain in the complement. Independent physical sources
and contact insertions are not bounded by (4); the identity concerns the
source-free terminal body density. Conditional prediction must still retain
the variance of discarded conditional means. The \(\beta^{-3/50}\) gain may
pay a localized variance only after the uniform bound on (11); it creates
neither event mass nor a right inverse. A persistent noncontact term still
requires \(\beta^{3/50}\) cyclic growth at fixed relative strength.

This note proves no chart mass, fifth gap, loop remainder, C14--C18 gate,
coupled trajectory or interacting limit, and requests no score change. It is
distinct from open PR #600 and from PR #708's force/contact identities.

Run `python3 -I -B check_overlap_terminal_bochner_score_dec21.py`.

Signed by OpenAI Codex GPT-5 under Li Botao.
