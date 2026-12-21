# A physical-score Hardy bound for the terminal inverse-square mark

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14/C18. Li Botao, operator. OpenAI Codex GPT-5,
21 December 2026. Input main
**8999f70469a49654d1aa876cdd0af4ec62f02d14**.

Keep the unrestricted contact-normalized terminal-top probability, original
massless vacuum units, positive Majorana exponent, complete physical source
hierarchy, charged sectors and kernels. This note gives a new sufficient
bound for the source-free terminal body mark. It uses the derivative of the
actual top density, not a soft probe or a replacement measure.

## 1. Exact chiral coordinate and image-weighted pole

Work on an invertible neutral chart carrying one isolated balanced
quaternionic quartet. In chiral Kramers frames let
\(q\in\mathbb H\simeq\mathbb R^4\) be the negative-from-positive block of
the Cayley operator \(D(1-D)^{-1}\), and put
\[
 u={q\over x_c},\qquad x_c={2\over c+1},\qquad N=32c.          \tag{1}
\]
Let \(F_+,F_-\) be the restrictions of the true transported terminal rows
to the two chiral Kramers lines and write \(F=F_+\oplus F_-\). The overlap
circle and chiral identities give exactly
\[
 \mathcal J_{\rm soft}
 ={\|F\|_{\rm HS,\mathbb C}^2\over |u|^2}
 ={2(a_++a_-)\over |u|^2},                                  \tag{2}
\]
where \(F_\pm^*F_\pm=a_\pm1_2\), \(0\le a_\pm\le1\). Thus the
terminal-image weight accompanies the pole before any estimate.

Assume the fifth fine singular value satisfies
\[
 \sigma_5(D)\ge\delta x_c,\qquad\delta>0.                     \tag{3}
\]
Every remaining term of PR #702's \(\mathcal J_K\) is at most
\(\delta^{-2}\) times its image weight. Since
\(\operatorname{Tr}(Q_cQ_c^*)=n=12\cdot32^4\),
\[
 \mathcal J_K\le \mathcal J_{\rm soft}+{n\over\delta^2}.      \tag{4}
\]

## 2. Weighted Hardy inequality in the actual top law

Let \(\rho\,d{\rm Haar}\) be the complete terminal-top probability on a
positive chart. Choose \(r=3\) or \(4\) smooth real vector fields
\(X_1,\ldots,X_r\) on gauge-field configuration space and fixed orthonormal vectors
\(e_1,\ldots,e_r\in\mathbb R^4\) such that
\[
 X_a u=e_a\qquad(1\le a\le r).                               \tag{5}
\]
These are physical configuration variations, not vertical infinitesimal
gauge transformations: a pure gauge-orbit direction cannot open a
gauge-invariant singular value. Existence of this rank-three or rank-four
right inverse is an explicit chart assumption. Define its complete body
scores
\[
 d_a=\rho^{-1}\operatorname{div}_{\rm Haar}(\rho X_a)
 =\operatorname{div}_{\rm Haar}X_a+X_a\log\rho.              \tag{6}
\]

For every smooth compactly supported real scalar \(f\) on the chart,
\[
 \boxed{
 (r-2)^2 E_c\!\left[{f^2\over|u|^2}\right]
 \le E_c\sum_{a=1}^r(2X_af+fd_a)^2.}                         \tag{7}
\]

To prove it, regularize by \(\varepsilon>0\) and integrate the weighted
divergence of
\[
 f^2\sum_{a=1}^r{\langle u,e_a\rangle\over|u|^2+\varepsilon}X_a.
\]
Using (5), the divergence of the vector field without \(f^2\) is
\[
 {r\over|u|^2+\varepsilon}
 -{2|P_ru|^2\over(|u|^2+\varepsilon)^2}
 +\sum_a{\langle u,e_a\rangle d_a\over|u|^2+\varepsilon}
 \ge {r-2\over|u|^2+\varepsilon}
 +\sum_a{\langle u,e_a\rangle d_a\over|u|^2+\varepsilon}.    \tag{8}
\]
Move the score and \(X_af\) terms to the other side and apply
Cauchy--Schwarz, using
\(\sum_a\langle u,e_a\rangle^2\le|u|^2\). This gives (7) with
\(|u|^2+\varepsilon\); monotone convergence removes the regulator.
For \(r=3\) the constant is one. For \(r=4\) it is four. Rank two is the
zero-constant Hardy endpoint.

Apply (7) to every real component of \(\chi F\), with the induced
Kramers-frame connection used in \(X_aF\). Summing components gives the
frame-independent estimate
\[
 \boxed{
 (r-2)^2E_c[\chi^2\mathcal J_{\rm soft}]
 \le E_c\sum_{a=1}^r
 \|2X_a(\chi F)+\chi Fd_a\|_{\rm HS,\mathbb C}^2.}           \tag{9}
\]
Poor terminal visibility reduces both sides; no inverse image weight is
introduced.

## 3. A cover-level supplier for PR #702

Let \(H\) be covered by positive neutral isolated-quartet charts indexed by
\(\alpha\). Choose a locally finite square partition
\(\sum_\alpha\chi_\alpha^2=\mathbf1_H\). On each chart use
\(r_\alpha\in\{3,4\}\) fields satisfying (5), and assume (3). Define
\[
 \mathcal S_H=
 \sum_\alpha{1\over(r_\alpha-2)^2}
 E_c\sum_{a=1}^{r_\alpha}
 \|2X_{\alpha a}(\chi_\alpha F_\alpha)
   +\chi_\alpha F_\alpha d_{\alpha a}\|_{\rm HS}^2.          \tag{10}
\]
Equations (4) and (9) prove
\[
 \boxed{E_c[\mathbf1_H\mathcal J_K]
 \le\mathcal S_H+{n\over\delta^2}.}                          \tag{11}
\]

Consequently, for fixed \(K>1\), if
\[
 P_c(H)\ge p>0,\qquad \mathcal S_H\le S<\infty               \tag{12}
\]
uniformly in the cutoff, PR #702 gives
\[
 \boxed{
 P_c\left\{s_{\min}(D_c)\ge
 {s_c^{-1}\over
 \sqrt{1+(K^{-1}+\sqrt{2(S+n/\delta^2)/p})^2}}\right\}
 \ge {p\over2}.}                                             \tag{13}
\]
This is a conditional implication in the actual terminal-top law, requiring
the uniform fixed \(\delta\) in (3) and \(p,S\) in (12). Charged and kernel configurations
remain in the uncontrolled complement of \(H\).

## 4. The perturbative quantity is the full physical score

On the positive body stratum, relative to product Haar,
\[
 X_a\log\rho
 =X_a\log w_\beta
 +{1\over2}\operatorname{Re}\operatorname{Tr}
   (L_c^{-1}X_aL_c),\qquad
 L_c=D+\alpha_cQ_c^*Q_c.                                    \tag{14}
\]
Here \(w_\beta\) is the complete admitted gauge weight, including the
collar. Equation (14) differentiates the exact source-free body density and
therefore retains the terminal projected-source deformation and transported
rows already present in \(L_c\). It does not estimate arbitrary independent
physical source or contact insertions; those remain separate. Replacing
(14) by the pure gauge score would not prove (9).

Thus a one- or two-loop attack has a precise target: construct rank-three
right-inverse fields on a positive-density terminal-body chart and bound (10) after
the supersymmetric gauge/Pfaffian cancellation, with a uniform remainder.
Classical power counting alone is insufficient. A bounded perturbative
score without the remainder, or an extensive pressure error, does not
control (10).

Thermal resonance is not covered unless three quantitative opening
directions exist there. Rank-one/rank-two crossings, extended low modes,
loss of (3), charged sectors, topological kernels and accidental kernel
strata remain in the complement. Conditional prediction still retains the
variance of discarded conditional means. The \(\beta^{-3/50}\) translated
gain can pay a localized variance contribution after (10), but cannot
create \(P_c(H)\), the right inverse, or the score bound. Persistent
noncontact terms still need \(\beta^{3/50}\) cyclic growth.

This theorem does not prove (12), C14/C18, a coupled trajectory or an
interacting limit, and requests no score change. It preserves the physical
source hierarchy but bounds only the terminal body event.

Run \`python3 -I -B check_overlap_terminal_hardy_score_dec21.py\`.

Signed by OpenAI Codex GPT-5 under Li Botao.
