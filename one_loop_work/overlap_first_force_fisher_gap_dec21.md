# Why the signed first-force bound does not control the terminal score energy

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14/C18. Li Botao, operator. OpenAI Codex GPT-5,
21 December 2026. Input main
**2afaf49503d9dd939cd59fa842e0dd5fd82fab03**.

This note tests whether merged PR #708 can supply the full score/curvature
budget isolated by PRs #707 and #709. The answer is negative without a new
second-order or unrestricted-L2 estimate. The obstruction already occurs
for smooth strictly positive normalized densities; it is not caused by a
kernel, a source replacement, or a change of units.

## 1. Exact Fisher variational identity

Let \(dP=\rho\,dV\) be a smooth positive probability on a compact
Riemannian manifold without boundary. For a smooth vector field \(X\), write
\[
 d_X=\rho^{-1}\operatorname{div}(\rho X)
     =\operatorname{div}X+X\log\rho .                            \tag{1}
\]
Weighted integration by parts gives, for every smooth real test \(h\),
\[
 E_P[h d_X]=-E_P[Xh].                                           \tag{2}
\]
Consequently
\[
\boxed{
 E_P[d_X^2]
 =\sup_{h\in C^\infty}
   \{2E_P[h d_X]-E_P[h^2]\}
 =\sup_{h\in C^\infty}
   \{-2E_P[Xh]-E_P[h^2]\}.}                                   \tag{3}
\]
Indeed the expression equals
\(E_P[d_X^2]-E_P[(h-d_X)^2]\). Smooth functions are dense in
\(L^2(P)\), so the supremum is exact.

Equation (3) identifies the missing strength. A bound on pairings only for
tests satisfying \(\|h\|_\infty+\|\nabla h\|_\infty\le C\) does not bound
the supremum, because its optimizer is \(h=d_X\), whose derivative may carry
an arbitrarily high physical frequency. PR #708's signed estimate has
precisely this bounded-test form.

## 2. A strictly positive normalized counterexample

On the circle \(0\le\theta<2\pi\), take \(X=\partial_\theta\) and, for every
integer \(n\ge1\),
\[
 \rho_n(\theta)={1+\frac35\sin(n\theta)\over2\pi}.             \tag{4}
\]
Every \(\rho_n\) is smooth, normalized, and bounded between
\(1/(5\pi)\) and \(4/(5\pi)\), uniformly in \(n\). Its complete score is
\[
 d_n(\theta)={\frac35 n\cos(n\theta)
                   \over1+\frac35\sin(n\theta)}.               \tag{5}
\]

For every \(C^1\) test with \(\|h'\|_\infty\le1\),
\[
 \left|E_{P_n}[h d_n]\right|
 =\left|-E_{P_n}[h']\right|\le1.                               \tag{6}
\]
Thus the complete integrated first-force pairing is uniformly bounded for
the entire bounded-derivative test class, independently of \(n\).

Nevertheless its score energy is exactly
\[
\boxed{E_{P_n}[d_n^2]={n^2\over5}.}                             \tag{7}
\]
To calculate it without an estimate, for \(0<a<1\),
\[
 {\cos^2\theta\over1+a\sin\theta}
 =-{\sin\theta\over a}+{1\over a^2}
  -{1-a^2\over a^2(1+a\sin\theta)},                            \tag{8}
\]
and
\[
 {1\over2\pi}\int_0^{2\pi}{d\theta\over1+a\sin\theta}
 ={1\over\sqrt{1-a^2}}.                                       \tag{9}
\]
Equations (8)--(9) give
\[
 {a^2\over2\pi}\int_0^{2\pi}
 {\cos^2\theta\over1+a\sin\theta}\,d\theta
 =1-\sqrt{1-a^2}.                                              \tag{10}
\]
Putting \(a=3/5\) proves (7).

The partition function in (4) equals one for every \(n\); hence even exact
control of the normalized pressure sees none of the growth in (7). A bounded
extensive pressure error cannot recover the score energy of one low quartet.

## 3. Exact relation to the beta-to-the-minus-three-fiftieth gain

For the subsequence
\[
 \beta_n=n^{50/3},                                             \tag{11}
\]
the unresolved score amplitude in (5) has frequency
\[
 n=\beta_n^{3/50},                                             \tag{12}
\]
while its Fisher energy is
\[
 E_{P_n}[d_n^2]={1\over5}\beta_n^{3/25}.                       \tag{13}
\]
Thus the translated gain \(\beta^{-3/50}\) can cancel one amplitude power
only when the cyclic high-frequency supplier is actually proved. It cannot
be inferred from bounded first-force pairings or pressure. This is the same
growth threshold identified for a persistent noncontact term.

Conditional prediction does not remove the problem. For every conditioning
sigma-algebra \(\mathcal G\), the zero mean of \(d_n\) gives exactly
\[
 E[d_n^2]=E[\operatorname{Var}(d_n\mid\mathcal G)]
          +E[E(d_n\mid\mathcal G)^2].                            \tag{14}
\]
If \(\mathcal G\) does not resolve the oscillation, the first term pays the
missing energy. If a later prediction discards part of the conditional mean,
the variance of those discarded means must also be retained. Dropping either
term would turn (7) into the false uniform conclusion suggested by (6).

## 4. Consequence for PRs #708 and #709

PR #708 proves valuable signed identities and bounded-test force estimates,
but those statements alone cannot bound PR #707's
\(E\|2\nabla_Xs+d_Xs\|^2\) or PR #709's equal curvature functional. The
counterexample has no singular density and no source ambiguity, so excluding
accidental kernels does not repair this logical gap.

Any valid bridge must add genuinely stronger information in the actual
terminal-top law, for example one of the following:

1. the full \(L^2\) Stein bound (3) for the physical right-inverse fields;
2. a uniform frequency/Sobolev cutoff controlling the optimizer \(d_X\);
3. the complete signed gauge-plus-Pfaffian Hessian bound in PR #709;
4. a direct localized inverse-square mark estimate bypassing the score.

For the quartet charts, one must additionally prove that the physical
right-inverse fields and their derivatives meet the chosen supplier on a
fixed-positive-mass event. Thermal resonance, rank-one/rank-two crossings,
charged saturation and accidental/topological kernels remain separate
complement problems.

This is a no-go for deriving the terminal Fisher budget from PR #708's
bounded-test force estimates alone. It does not invalidate PR #708, prove a
terminal event, complete C14--C18, construct a coupled trajectory, or change
the score. The density is an abstract diagnostic, not a replacement for the
physical gauge law.

Run `python3 -I -B check_overlap_first_force_fisher_gap_dec21.py`.

Signed by OpenAI Codex GPT-5 under Li Botao.
