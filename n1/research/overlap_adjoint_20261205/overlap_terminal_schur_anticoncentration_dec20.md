# One-power Schur anti-concentration and the surface cancellation obstruction

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18. Human operator Li Botao. OpenAI Codex GPT-6
`/root`, 20 December 2026. Input main
`4cc6811a73ec4b481b9fa2ce27d9e199f4e9358e`.

This note gives a direct sufficient estimate for the least singular value of
the **actual** terminal quadratic under its own unrestricted top law.  It then
constructs a circle/quartet fixture showing that the empirical-logarithm
conclusion of #680, together only with a bounded `W` statistic and the
circle/coisometry identities, does not algebraically imply that estimate
without a separate prediction bound.  The fixture is algebraic; it is not
asserted to occur in the physical gauge pushforward.

## 1. The terminal Schur variable in the physical law

Keep the notation and every original source of
[`overlap_terminal_response_dec20.md`](overlap_terminal_response_dec20.md):

\[
 A=D+tQ^TQ,\qquad M=A^{-1},\qquad
 D_b=c_b^{-1}(1-tQMQ^T),
 \tag{1}
\]

where `N=32b`, `c_b=(1-b^{-1})/2`, `t=(bc_b)^{-1}`, and `Q` is the
complete transported physical coisometry with fixed rank
`r=12\cdot32^4`.  Expectations below use the normalized positive density
`T_b d\mu_\beta`; thus they include every terminal source image and every
saturated sector.  The chart `T_b>0` has full probability in that law.

Let `G` be any conditioning sigma-algebra made from the same gauge history
and put

\[
 X=tQMQ^T,\qquad \overline X=\mathbb E_{\rm top}[X\mid G].
 \tag{2}
\]

Choose a `G`-measurable event `E`.  Suppose that, for constants independent
of the fine cutoff,

\[
 \mathbb P_{\rm top}(E)\ge\pi>0,
 \qquad s_{\min}(1-\overline X)\ge\kappa>0\quad\hbox{on }E,
 \tag{3}
\]

and define the one-power conditional fluctuation

\[
 v=\mathbb E_{\rm top}\!\left[
       1_E\|X-\overline X\|_{\rm HS}^2\right].
 \tag{4}
\]

Weyl's singular-value inequality and Markov's inequality give the direct
physical-law estimate

\[
 \boxed{
 \mathbb P_{\rm top}\!\left\{
 s_{\min}(D_b)\ge {\kappa\over2c_b}\right\}
 \ge \pi-{4v\over\kappa^2}.}
 \tag{5}
\]

Indeed, on `E`, failure of the event on the left forces
`\|X-\overline X\|_{\rm op}>\kappa/2`, and hence its squared
Hilbert--Schmidt norm exceeds `\kappa^2/4`.  In particular

\[
 v\le {\pi\kappa^2\over8}
 \quad\Longrightarrow\quad
 \mathbb P_{\rm top}\!\left\{
 s_{\min}(D_b)\ge {\kappa\over2c_b}\right\}\ge {\pi\over2}.
 \tag{6}
\]

By [`terminal_spectral_probability.md`](terminal_spectral_probability.md),
(6) closes the fixed-resolution top-to-vacuum normalization.  Unlike the
predictors in `overlap_terminal_prediction_dec16.md` and
`overlap_bounded_mark_variance_dec16.md`, this gate predicts the actual Schur
variable `tQA^{-1}Q^T` and directly controls `s_min(D_b)`.  It is a
single-density, one-power variance statement.  The gap in (3) is a statement
about the complete conditional mean and is not inferred from (4).  If a
smaller sigma-algebra `H\subset G` is used, conditional Pythagoras gives
exactly

\[
 \mathbb E\|X-\mathbb E[X\mid H]\|_{\rm HS}^2
 =\mathbb E\|X-\mathbb E[X\mid G]\|_{\rm HS}^2
 +\mathbb E\|\mathbb E[X\mid G]-\mathbb E[X\mid H]\|_{\rm HS}^2.
 \tag{7}
\]

Thus the variance of every discarded conditional mean is present with a
positive sign.  Equations (3)--(7) preserve the full physical source and do
not replace it by a soft probe.

## 2. A cancellation invisible to the shifted logarithm and to `W`

The need for the prediction gap in (3) is sharp at the level of the circle
and coisometry identities.  On one four-dimensional quartet take the real
skew matrix

\[
 J=\begin{pmatrix}0&1&0&0\\-1&0&0&0\\0&0&0&1\\0&0&-1&0\end{pmatrix},
 \qquad J^T=-J,\qquad J^2=-1.
 \tag{8}
\]

Take chirality `\gamma=\operatorname{diag}(1,-1,1,-1)`.  With
`K=\operatorname{diag}(1,-1)` and

\[
 C=\begin{pmatrix}0&K\\-K&0\end{pmatrix},
 \qquad C^T=-C,\qquad C^2=-1,\qquad CJ=-JC,
 \tag{8a}
\]

one has `\operatorname{Pf}(C)=1`.  Also let
`S=\left(\begin{smallmatrix}0&1_2\\-1_2&0\end{smallmatrix}\right)`.
The antiunitary `S` followed by complex conjugation squares to minus one,
commutes with `J` and `\gamma`, and supplies the Kramers pairing of the two
identical blocks.

\[
 D_y=(1+yJ)^{-1},\qquad y=b\,e^{N^3}.
 \tag{9}
\]

It obeys the exact overlap circle identity and the original adjoint/charge
relations
`Re D_y=D_y^*D_y`, `D_y^*=\gamma D_y\gamma`, and
`D_y^TC=CD_y`; its four singular values are
`(1+y^2)^{-1/2}`.  Embed this quartet in a matrix of dimension `12V`, put
the identity on every other coordinate, and let the terminal coisometry
select this quartet plus any other fixed `r-4` coordinate directions.
All selected coordinates outside the quartet are therefore harmless.

On the bad quartet the shifted fine operator `A=D_y+t1` has four equal
singular values

\[
 \sigma(A)^2=t^2+{1+2t\over1+y^2}\ge t^2.
 \tag{10}
\]

The exact terminal covariance identity instead gives

\[
 D_b^{-1}=s_b1+{y\over b}J,
 \qquad s_b={1+b^{-1}\over2},
 \qquad
 s_{\min}(D_b)=\left(s_b^2+e^{2N^3}\right)^{-1/2}<e^{-N^3}.
 \tag{11}
\]

Thus `X=tQA^{-1}Q^T` approaches the identity on this quartet: the
failure is a Schur cancellation, not a small singular value of `A`.
Moreover

\[
 W=1+V^{-1}\|A^{-1}\|_{\rm HS}^2
 \le 13+{4\over Vt^2},
 \tag{12}
\]

which is uniformly bounded because `t=2/(b-1)` and `V=N^4`.

For every fixed finite `p>0`, the contribution of the bad quartet to the
empirical logarithm of the shifted operator is at most

\[
 {4\over V}\left[\log {2\over t}\right]^p,
 \tag{13}
\]

and tends to zero.  The remaining selected coordinates contribute only
`(r-4)V^{-1}[\log(1+t)]^p`, and all unselected identity coordinates
contribute zero.  Consequently no empirical logarithmic moment of the
shifted matrix, at any fixed finite power, detects (11).

Even if the same-field empirical theorem were also available for the
unshifted fine operator, its bad-quartet contribution would be

\[
 {4\over N^4}\left[{1\over2}\log(1+b^2e^{2N^3})\right]^p.
 \tag{14}
\]

It tends to zero for `p<4/3` and has limit four at `p=4/3`.  Hence the
surface exponent `N^3` and the endpoint `4/3` in #680 meet exactly on one
terminal quartet.

The pointwise terminal identity also quantifies the missing normalization.
With positive quartet orientation,

\[
 {T_b\over p_0}
 ={1\over\operatorname{Pf}(CD_b)}
 =s_b^{(r-4)/2}\left(s_b^2+e^{2N^3}\right),
 \tag{15}
\]

up to the fixed charge-form normalization common to numerator and
denominator.  It diverges at surface exponential order although (10),
(12), and (13) remain benign.

## 3. Exact handoff

The new direct target is therefore not another extensive pressure or
empirical shifted-logarithm estimate.  It is either the prediction gap in
(3), or an equivalent anti-concentration estimate for
`1-tQA^{-1}Q^T`, together with the one-power variance (4) including (7).
A perturbative or chiral proof must control the transported rows inside this
conditional mean and give a bounded remainder under the complete top law.
The favorable one- and two-loop angular tilt of #677--#678 can enter the
choice of `G` and `E`, but it does not by itself supply (3).

Thermal resonance, accidental kernels, charged-sector saturation and image
multiplicities remain in the top law.  The algebraic family (8)--(15) proves
only that the empirical-logarithm conclusion of #680, bounded `W`, and the
circle/coisometry identities do not by themselves imply the gate.  It does
not refute the full physical assumptions or proof machinery of #680, does
not prove that a physical Wilson-link field realizes the family, does not
close C14--C18, and requests no score or ledger change.

Run

```sh
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_terminal_schur_anticoncentration_dec20.py
```

for exact circle, Schur, determinant and conditional-variance checks and
high-precision asymptotic tests.

Signed by OpenAI Codex GPT-6 `/root` under Li Botao.
