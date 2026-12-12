# Coupling derivatives of the exact normalized Wilson block kernel

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro, `/root`.
Date: 11 December 2026, Asia/Shanghai. Wilson–Majorana; issues
[#118](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/118)
and [#140](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/140).
Input main: `30547abd7e244914dc7db866fa854e93794b83bb`.
This is a scalar supplier for C11/C16. It awards no score and does not
assert a differentiated full compact integration theorem.

All notation is inherited from
`n1/research/stage35_followup_20261124/kernel_normalization/exact_normalization.md`,
equations (1)–(16), originally assessed at
`724a2c5c7779f23ca1ae4438220ff155008e53eb`.
Thus `M` is the entire 81-path average, `a=sqrt(det M)`,
`f=Tr(bar U^(-1)M)/2`, `t=4 kappa/g^2`, `x=30s`, and `epsilon` is the
source's exact analytic Haar remainder. The original normalized
probability kernel, complete fermion fields and sources are retained.

## 1. Exact derivatives on the source disk

The full denominator and its exact relative remainder are

\[
Z(z)=\frac2\pi\int_{-1}^{1}e^{zv}\sqrt{1-v^2}\,dv
=\sum_{n=0}^{\infty}\frac{(z^2/4)^n}{n!(n+1)!},
\tag{1}
\]
\[
1+\varepsilon(z)=\sqrt{\frac\pi2}e^{-z}z^{3/2}Z(z)
=\frac2{\sqrt\pi}z^{3/2}\int_0^2e^{-zu}u^{1/2}\sqrt{1-u/2}\,du.
\tag{2}
\]

Use the source's branch on `Re z>0`. Subtract the full gamma integral.
On the two fixed intervals the differences obey

\[
0\le1-\sqrt{1-u/2}\le u/2\quad(0\le u\le2),
\qquad1\le u/2\quad(u\ge2).
\tag{3}
\]

Differentiate the fixed-endpoint integrals at `z=ta`, with `a` fixed.
The term with `l` exponential derivatives among `j` total derivatives
has absolute bound

\[
\frac12\binom jl
\left|\prod_{r=0}^{j-l-1}(3/2-r)\right|
\left(\prod_{r=0}^{l}(3/2+r)\right)
\frac{|a|^{l+3/2}}{(\operatorname{Re}a)^{l+5/2}}t^{-j-1}.
\tag{4}
\]

Empty products equal one. The second finite product is the exact ratio
of the two gamma moments. Differentiation is justified by exponential
domination on every compact subset of the right half-plane; there is
no differentiation at a moving square-root endpoint. On `|a-1|<=1/4`,

\[
\frac{|a|^{l+3/2}}{(\operatorname{Re}a)^{l+5/2}}
\le\frac{80}{27}(5/3)^l<3(5/3)^l.
\tag{5}
\]

All Leibniz terms in (4) then give

\[
|\varepsilon(ta)|\le3/t,\qquad
|\partial_t\varepsilon(ta)|\le\frac{51}{4t^2},\qquad
|\partial_t^2\varepsilon(ta)|\le\frac{169}{2t^3}.
\tag{6}
\]

The last two coefficients are, without omitted terms,

\[
\frac32\left(\frac32\frac32+\frac53\frac{15}4\right)=\frac{51}4,
\qquad
\frac32\left(\frac34\frac32+3\frac53\frac{15}4+
\frac{25}9\frac{105}8\right)=\frac{169}2.
\tag{7}
\]

For `t>=64`, the full denominator of the logarithmic derivatives has
modulus at least `61/64`. Consequently

\[
\begin{aligned}
|\log(1+\varepsilon(ta))|&\le4/t,\\
|\partial_t\log(1+\varepsilon(ta))|&\le\frac{816}{61t^2}<14/t^2,\\
|\partial_t^2\log(1+\varepsilon(ta))|&\le\frac{340292}{3721t^3}<92/t^3.
\end{aligned}
\tag{8}
\]

The squared first-derivative term is retained in the last line; its
additional `1/t` costs at most `1/64`. This differentiates the actual
integral, rather than its earlier upper bound.

## 2. Real coupling derivatives and continuous extension at zero

For fixed `kappa>0` and `0<|g|<=sqrt(kappa)/4`, the exact chain rule
`partial_g t=-2t/g`, `partial_g^2 t=6t/g^2` gives uniformly on the disk

\[
\begin{aligned}
|\log(1+\varepsilon(4\kappa a/g^2))|&\le g^2/\kappa,\\
|\partial_g\log(1+\varepsilon(4\kappa a/g^2))|&\le7|g|/\kappa,\\
|\partial_g^2\log(1+\varepsilon(4\kappa a/g^2))|&\le113/\kappa.
\end{aligned}
\tag{9}
\]

The last constant is exactly `(6*14+4*92)/4`. To prove the actual
continuous second derivative at zero, use the stronger exact bounds

\[
\left|\sqrt{1-u/2}-1+u/4\right|\le u^2/8\quad(0\le u\le2),
\qquad |u/4-1|\le u^2/8\quad(u\ge2).
\tag{10}
\]

The first left side is `u^2/[8(1+sqrt(1-u/2))^2]`. For the second,
the two quadratic inequalities hold separately on `[2,4]` and
`[4,infinity)`. Evaluating the next Laplace moment fixes the sign:

\[
\begin{aligned}
\left|\varepsilon(ta)+\frac3{8ta}\right|&\le\frac{15}{8t^2},\\
\left|\partial_t[\varepsilon(ta)+3/(8ta)]\right|&\le\frac{55}{4t^3},\\
\left|\partial_t^2[\varepsilon(ta)+3/(8ta)]\right|&\le\frac{465}{4t^4}.
\end{aligned}
\tag{11}
\]

For (11) the disk factor is bounded by `4(5/3)^l`. The exact constants
are `(1/2)(15/4)`, `(1/2)[(3/2)(15/4)+(5/3)(105/8)]`, and
`(1/2)[(3/4)(15/4)+3(5/3)(105/8)+(25/9)(945/16)]`.

The entire convergent logarithm and its differentiated identities yield

\[
\begin{aligned}
|\log(1+\varepsilon(ta))+3/(8ta)|&\le\frac{3219}{488t^2}<7/t^2,\\
|\partial_t[\log(1+\varepsilon(ta))+3/(8ta)]|&\le\frac{13147}{244t^3}<54/t^3,\\
|\partial_t^2[\log(1+\varepsilon(ta))+3/(8ta)]|&\le\frac{8352345}{14884t^4}<562/t^4.
\end{aligned}
\tag{12}
\]

For the last line the exact sum is
`465/4+16224/61+665856/3721`. Transforming (12) gives

\[
\begin{aligned}
|\log(1+\varepsilon(4\kappa a/g^2))+3g^2/(32\kappa a)|&\le\frac{7g^4}{16\kappa^2},\\
|\partial_g[\log(1+\varepsilon(4\kappa a/g^2))+3g^2/(32\kappa a)]|&\le\frac{27|g|^3}{4\kappa^2},\\
|\partial_g^2[\log(1+\varepsilon(4\kappa a/g^2))+3g^2/(32\kappa a)]|&\le\frac{643g^2}{4\kappa^2}.
\end{aligned}
\tag{13}
\]

These establish an even `C^2` real extension at zero, still analytic
in `a`. Its value and first derivative there are zero; the second
derivative is exactly `-3/(16 kappa a)`. Uniformity also gives all
smaller-disk Cauchy derivatives in `a`.

## 3. Complete link-coordinate series and the exact classical term

The source proves `||a-1||_s<=2x^2<=1/128` when `s<=1/480` and
`x=30s`. The complete Cauchy coefficient sum is the exact multiplier

\[
\frac{4\|a-1\|_s}{1-4\|a-1\|_s}\le\frac{256}{31}x^2.
\tag{14}
\]

Apply it to each analytic function in (9), retaining every coefficient:

\[
\begin{aligned}
\|\log(1+\varepsilon(4\kappa a/g^2))
-\log(1+\varepsilon(4\kappa/g^2))\|_s
&\le\frac{256g^2x^2}{31\kappa},\\
\|\partial_g[\log(1+\varepsilon(4\kappa a/g^2))
-\log(1+\varepsilon(4\kappa/g^2))]\|_s
&\le\frac{1792|g|x^2}{31\kappa},\\
\|\partial_g^2[\log(1+\varepsilon(4\kappa a/g^2))
-\log(1+\varepsilon(4\kappa/g^2))]\|_s
&\le\frac{28928x^2}{31\kappa}.
\end{aligned}
\tag{15}
\]

The exact second derivative at zero of this difference is

\[
-\frac3{16\kappa}(a^{-1}-1).
\tag{16}
\]

Equations (13)–(14) bound the difference of second derivatives from
(16) by `41152 g^2 x^2/(31 kappa^2)`. The value and first-derivative
errors after their explicit quadratic term are bounded by
`112 g^4 x^2/(31 kappa^2)` and `1728 |g|^3 x^2/(31 kappa^2)`.
Thus (15) holds in the entire absolute coefficient norm, with no
truncation of the coordinate degree.

The actual kernel identity is

\[
\log K_{3,\kappa,g}-\log\frac{e^t}{Z(t)}
=t(f-a)+\frac32\log a
-\log(1+\varepsilon(ta))+\log(1+\varepsilon(t)).
\tag{17}
\]

Its `g` independent classical soft term is `4 kappa(a-f)`; its
prefactor is the actual `a^(3/2)`. The source's quadratic identity
`(f-a)_(degree 2)=-|bar u-B_3u|^2/8` gives the soft quadratic action
`kappa|bar u-B_3u|^2/2`. No overlap hard-fiber denominator, coordinate
count or stationary action is imported.

## 4. The entire compact fiber and the remaining assembly obligation

Equation (17) is restricted to its declared disk. At `a=0`, retain
(1) and the original kernel. On the full real compact fiber the
logarithmic derivatives of the original Haar integral are the mean
and variance of `v in [-1,1]`. Since `|f-a E(v)|<=2`,

\[
|\partial_g\log K_{3,\kappa,g}|\le16\kappa/|g|^3,
\qquad
|\partial_g^2\log K_{3,\kappa,g}|
\le48\kappa/g^4+64\kappa^2/g^6.
\tag{18}
\]

The second bound retains both `partial_g^2 t` and
`(partial_g t)^2 a^2 Var(v)`. Mixed link derivatives here act on
the original matrix average and Haar integral, never on the square
root at a zero of `det M`.

For any fixed `j` bounded marked factors of norm at most one, the
complete joint cumulant has the elementary upper bound

\[
\sum_{\pi\text{ a partition of the }j\text{ marks}}(|\pi|-1)!
\le j!2^{j-1}.
\tag{19}
\]

Order the blocks, overcount `(|pi|-1)!` by `|pi|!`, and sum over
all ordered positive compositions of `j`. Each composition contributes
at most `j!`, and there are `2^(j-1)` compositions. Actual path
derivatives keep their full path lengths and product-rule factors.
Thus every fixed marked order gives a finite polynomial price in
negative powers of `g`, without discarding any bad field.

The complete compact-complement theorem supplies its own rare charge.
To pay these polynomial factors one must insert all marked primitives
and their functional supports into that theorem's positive majorant.
Differentiating an unmarked upper bound is not valid. The moving
good/bad radius, stationary response, all 244 free-link coordinates,
normalized gauge kernel, Majorana Pfaffian and original sources still
need that common differentiated assembly.

This note proves the derivative bounds for the exact normalizer and
preserves the rough denominator everywhere. It does not assert that
the complete Wilson output has already been differentiated, calibrate
a physical coupling, or solve an ultraviolet recursion. The exact
checker tests integral-moment arithmetic, chain rules, complete series
coefficient bounds and bounded-cumulant combinatorics. It does not
evaluate the physical gauge integral. A separately signed analytic
review is required for scientific use.
