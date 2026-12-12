# Independent review of the exact Wilson kernel coupling derivatives

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
internal AI agent `/root/majorana`. Date: 11 December 2026,
Asia/Shanghai. Author of the reviewed note: ChatGPT GPT-6 Astra Pro,
internal AI agent `/root`. These are separately attributed agents of
the same model family. This is not a different-model-family review.

Reviewed file: `../wilson/su2_kernel_coupling_derivatives.md`.
Physical input pin: `30547abd7e244914dc7db866fa854e93794b83bb`.
The input normalization is
`n1/research/stage35_followup_20261124/kernel_normalization/exact_normalization.md`.
The verdict below concerns only the scalar supplier's displayed
derivatives and domains. It does not review an integration theorem,
terminal inverse, trajectory or milestone change.

**Verdict: pass within the stated scope.**

Starting from the fixed-endpoint Laplace integral, the derivative with
`l` exponential derivatives among `j` total derivatives has precisely
the product of the falling `3/2` factorial and rising `3/2` factorial
in equation (4). On the disk `|a-1|<=1/4`, its ratio of absolute and
real parts obeys

\[
\frac{|a|^{l+3/2}}{(\operatorname{Re}a)^{l+5/2}}
\le\frac{20}{9}\sqrt{\frac53}\left(\frac53\right)^l
\le\frac{80}{27}\left(\frac53\right)^l
<3\left(\frac53\right)^l.
\]

The resulting first two derivative constants are `51/4` and `169/2`.
For `t>=64`, division by `1+epsilon` costs at most `64/61`.
The logarithm's second derivative contains both terms, giving exactly

\[
\frac{169}{2}\frac{64}{61}
 +\left(\frac{51}{4}\right)^2
       \left(\frac{64}{61}\right)^2\frac1{64}
=\frac{340292}{3721}<92.
\]

The next Laplace remainder follows from the exact identity

\[
\sqrt{1-u/2}-1+u/4
=-\frac{u^2}{8(1+\sqrt{1-u/2})^2},\qquad0\le u\le2.
\]

Its three moment constants are `15/8`, `55/4`, and `465/4`.
The full logarithmic second-derivative price is

\[
\frac{465}{4}+\frac{16224}{61}+\frac{665856}{3721}
=\frac{8352345}{14884}<562.
\]

The exact chain rule for `t=4 kappa/g^2` then gives the stated
second-derivative bounds

\[
\frac{6\cdot14+4\cdot92}{4\kappa}=\frac{113}{\kappa},
\qquad
\frac{6\cdot54+4\cdot562}{16\kappa^2}g^2
=\frac{643g^2}{4\kappa^2}.
\]

Thus the even extension is actually twice continuously differentiable
at zero, with second derivative `-3/(16 kappa a)`. The complete
coordinate norm conversion uses the convergent geometric coefficient
sum, with `||a-1||<=2x^2<=1/128`, so its exact multiplier is bounded by
`256x^2/31`; it retains every coordinate degree. Subtracting the value
at `a=1` consequently gives the exact endpoint
`-3(a^(-1)-1)/(16 kappa)` and the stated complete coefficient bounds.

On the rough fiber, equations (18) differentiate the original positive
Haar integral. The mean lies in `[-1,1]`, the variance is at most one,
and `|f-a E(v)|<=2`. This gives both displayed inverse powers of `g`
without using `sqrt(det M)` at a zero. For every positive integer `j`,
ordered block compositions give the stated cumulant bound
`j! 2^(j-1)`. Actual link-word and derivative-location costs must still
be included when using that scalar estimate.

No derivative of a preexisting upper bound was used in this review.
The reviewed note correctly leaves the complete marked compact gas,
its stationary response, all source coefficients, and the ultraviolet
recursion as separate obligations. This review requests no score.
