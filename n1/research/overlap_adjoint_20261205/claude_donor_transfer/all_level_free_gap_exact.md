# An exact free inverse bound uniform in every blocking level

Issue #305; task `overlap-adjoint-20261205`; route `adjoint_overlap`.
Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
`/root/overlap_review`; `/root` improved the primitive bound from twelve
to six and supplied the exact low-alias cancellation and stronger inverse
bound. The author independently checked that cancellation and every constant. A separate internal AI
review is required before acceptance. No score change is requested.

Input research: `0ae32e7b874cee486488de96dfae989af05de275` in
`lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory`.
All paths below are relative to
`n1/research/overlap_adjoint_20261205/claude_donor_transfer/`.

| Source | Git blob | Input used |
|---|---|---|
| `blocked_art_safe.md` | `f32c6afd4918e3c49d92a965203223659535f0d1` | T2: exact Fejér weights, \(\theta_b=2/(b+1)\), \(v_b\), and full free overlap symbol |
| `blocked_art_uniform_safe.md` | `f674458857ff5be0d20a7c76f625d06a6b1251f0` | §2 and §8: centered aliases, regular \(1/b\) formula, and \(v_\infty\) |
| `along_all_levels.md` | `286938a502708f993d20dc648602611a379edec5` | (2.1)–(2.6): complete ternary block identity, \(X_K\), exact determinant, and zero-momentum extension |
| `along_levels_uniform.md` | `3d893c5f06cc0274f81a954093c9cb7c2a6fd40c` | Original W31 Theorem U already proves qualitative uniform invertibility; its constant \(\sigma_*\) was not evaluated |

## Statement

Use the exact free symbols and original normalization in those sources.
For every \(b\in\{1,3,9,\ldots\}\cup\{\infty\}\) and every real
coarse momentum, including the continuous value at zero,

\[
\det\widehat X_K(k)
\ge
\frac1{37^{160}}
\left(\frac{2^{16}}{2^{16}+45\cdot3^{16}}\right)^2>0.
\tag{1}
\]

The determinant in (1) is that of the complete \(324\times324\)
spin-and-alias symbol used in the source: 81 ternary aliases and four
spin coordinates. At the free background the full adjoint-color symbol
is its tensor product with the three-dimensional color identity. All
color coordinates remain; its determinant is the cube of the
spin-and-alias determinant and therefore has the cubed lower bound in
(1). Its least singular value and operator norm equal those of the
displayed symbol.

In particular, for the complete operator on every allowed thermal finite
torus and on \(\mathbb Z^4\),

\[
\|X_K(1)^{-1}\|
\le
\frac{702027}{256},
\tag{2}
\]

\[
\delta_{\rm free}(b)
\le
\sqrt{
1-\left(\frac{256}{702027}\right)^2
}<1.
\tag{3}
\]

The constants are independent of the initial lattice cutoff, the finite
volume, and the blocking level. They are deliberately conservative exact
constants. No numerical integration, sampled momentum test, or limiting
fit enters their proof.

## 1. Normalization of the original alias weights

For finite odd \(b\), retain the source's centered alias indices
\(n\in\{-(b-1)/2,\ldots,(b-1)/2\}^4\),
\(t_n=(p+2\pi n)/b\), and

\[
w(t_n)
=\prod_\mu
\left[
\frac{\sin(p_\mu/2)}{b\sin((p_\mu+2\pi n_\mu)/(2b))}
\right]^2,
\qquad
v_b(p)=\frac2{b+1}\sum_n w(t_n)g(t_n).
\tag{4}
\]

Every removable zero in a ratio in (4) is assigned its continuous value.
For one coordinate, the finite Fourier identity gives

\[
\begin{aligned}
\sum_{n=-(b-1)/2}^{(b-1)/2}
\left|
\frac1b\sum_{j=-(b-1)/2}^{(b-1)/2}
e^{i(p+2\pi n)j/b}
\right|^2
&=
\frac1{b^2}
\sum_{j,j'}e^{ip(j-j')/b}
\sum_n e^{2\pi i n(j-j')/b}\\
&=\frac1{b^2}\sum_j b=1.
\end{aligned}
\tag{5}
\]

The difference \(j-j'\) has absolute value less than \(b\), so the inner
sum vanishes unless \(j=j'\). Taking the product over all four
coordinates yields

\[
w(t_n)\ge0,\qquad\sum_n w(t_n)=1.
\tag{6}
\]

## 2. A uniform bound away from the sole pole

Use the source definitions
\(\kappa(t)=\sum_\mu(1-\cos t_\mu)-1\),
\(\omega(t)^2=\kappa(t)^2+\sum_\mu\sin^2t_\mu\), and
\(g(t)=\sin t/(\omega(t)+\kappa(t))\).
For \(t\in[-\pi,\pi]^4\) with \(\kappa(t)\ge0\),

\[
\|g(t)\|^2
=\frac{\omega(t)-\kappa(t)}{\omega(t)+\kappa(t)}\le1,
\qquad
\frac2{b+1}\|g(t)\|\le1.
\tag{7}
\]

The zero numerator at a doubler has its literal value zero. The case
\(\kappa(t)=0\) cannot have all \(\sin t_\mu=0\).

If \(\kappa(t)<0\), then each \(\cos t_\mu>0\), hence
\(|t_\mu|<\pi/2\). Also

\[
\begin{aligned}
\omega(t)^2
&=1+\left[\sum_\mu(1-\cos t_\mu)\right]^2
-\sum_\mu(1-\cos t_\mu)^2\\
&\le
\left[1+\sum_\mu(1-\cos t_\mu)\right]^2,
\end{aligned}
\]

so \(\omega(t)-\kappa(t)\le2\). Concavity of sine on
\([0,\pi/2]\) gives
\(\|\sin t\|\ge2\|t\|/\pi\). Consequently, away from \(t=0\),

\[
\|g(t)\|
=\frac{\omega(t)-\kappa(t)}{\|\sin t\|}
\le\frac\pi{\|t\|}.
\tag{8}
\]

Take \(p\in[-\pi,\pi]^4\). For every centered alias,
\(t_n\in[-\pi,\pi]^4\) and
\(\|p+2\pi n\|\ge\|p\|\), component by component. Equations (7)–(8)
therefore show that, whenever \(\|p\|\ge\pi/3\), every summand obeys

\[
\frac2{b+1}\|g(t_n)\|
\le
\max\left(1,\frac{2b\pi}{(b+1)\|p+2\pi n\|}\right)
\le6.
\]

The actual normalized weights (6) now give

\[
\boxed{\ \|v_b(p)\|\le6
\quad\text{for every finite }b\text{ and }\|p\|\ge\pi/3.\ }
\tag{9}
\]

## 3. The infinite blocking level and the pole

The same assertion holds at \(b=\infty\). Here is the convergence
argument, so that this extension does not rely on a numerical large-level
comparison.

For fixed \(p\in[-\pi,\pi]^4\setminus\{0\}\), each factor of the
weight in (4) is at most one when its alias coordinate is zero. For a
nonzero alias coordinate, \(|p_\mu+2\pi n_\mu|\le b\pi\) and sine
concavity imply

\[
\left|
\frac{\sin(p_\mu/2)}{b\sin((p_\mu+2\pi n_\mu)/(2b))}
\right|^2
\le\frac{\pi^2}{|p_\mu+2\pi n_\mu|^2}
\le\frac1{(2|n_\mu|-1)^2}.
\tag{10}
\]

The product of these four bounds is summable over \(\mathbb Z^4\).
Equations (7)–(8) bound the remaining vector factor uniformly by
\(\max(1,2\pi/\|p\|)\). Extend the finite summands by zero outside
their alias set. Dominated convergence applies to their complete sum.
The limits of the weights and of the rationalized vector factor are

\[
\lim_{b\to\infty}w(t_n)
=\prod_\mu
\left[\frac{2\sin(p_\mu/2)}{p_\mu+2\pi n_\mu}\right]^2,
\qquad
\lim_{b\to\infty}\frac2{b+1}g((p+2\pi n)/b)
=4\frac{p+2\pi n}{\|p+2\pi n\|^2}.
\tag{11}
\]

For the second limit, multiply numerator and denominator by
\(\omega-\kappa\), divide the sine-square denominator by \(b^{-2}\),
and use \(b\sin(q/b)\to q\), \(\omega(q/b)-\kappa(q/b)\to2\),
and \(2b/(b+1)\to2\). This is the literal infinite-level symbol in the
source. Equation (9) passes to the limit.

The weights in (11) also sum to one by the same dominated-convergence
argument applied to (6). As \(p\to0\), the zero-alias weight tends to
one and its contribution to \(v_\infty(p)\) is
\(4w(t_0)p/\|p\|^2\). The norm of the sum of all other contributions
is at most \(4/\pi\), because their denominators have
\(\|p+2\pi n\|\ge\pi\). Hence \(\|v_\infty(p)\|\to\infty\).
It follows directly from the original full symbol that

\[
D_\infty(p)=\frac{1+i\slashed v_\infty(p)}{1+\|v_\infty(p)\|^2}
\longrightarrow0,
\qquad
\varepsilon_\infty(p)\longrightarrow-\chi.
\tag{12}
\]

For finite \(b\), the same limits follow from its zero alias in (4);
the other aliases remain bounded. Thus the sole pole in the auxiliary
vector \(v_b\) is removable in the full overlap symbol at every level.

The ternary identity in the source,

\[
v_c=t\sum_l|q_l|^2v_b(p_l),\qquad
t=\frac{b+1}{3b+1},\qquad
p_l=\frac{k+2\pi l}{3},
\tag{13}
\]

passes to the limit for nonzero \(k\), yielding the same identity at
\(b=\infty\) with \(t=1/3\). In every case
\(1/3\le t\le1/2\).

## 4. The determinant lower bound

Reduce coarse momentum to \(k\in[-\pi,\pi]^4\), retaining all
81 aliases. For \(l\ne0\), at least one coordinate of \(p_l\), reduced
to its principal interval, has absolute value at least \(\pi/3\).
Periodicity and (9) therefore give

\[
\|v_l\|\le6\qquad(l\ne0).
\tag{14}
\]

The unchanged ternary weight is
\(q_l=e^{ip_l\cdot\mathbb 1}\prod_\mu(1+2\cos p_{l\mu})/3\).
Since \(|p_{0\mu}|\le\pi/3\),

\[
s=|q_0|^2\ge\left(\frac23\right)^8
=\frac{2^8}{3^8},
\qquad
\sum_l|q_l|^2=1.
\tag{15}
\]

Use the source's \(r=\sum_{l\ne0}|q_l|^2v_l\). Then
\(\|r\|\le6(1-s)\le6\), and (13) gives

\[
s\|v_0\|\le\frac{\|v_c\|}{t}+\|r\|
\le3\|v_c\|+6.
\]

Cauchy–Schwarz in two real coordinates yields the exact scalar bound

\[
(3\|v_c\|+6)^2\le(3^2+6^2)(1+\|v_c\|^2)
=45(1+\|v_c\|^2).
\]

Consequently,

\[
\frac{1+\|v_c\|^2}{1+\|v_0\|^2}
\ge\frac{s^2}{s^2+45}
\ge\frac{2^{16}}{2^{16}+45\cdot3^{16}}.
\tag{16}
\]

For nonzero \(k\), the exact determinant in source (2.5) is

\[
\det\widehat X_K
=\prod_{l\ne0}(1+\|v_l\|^2)^{-2}
\frac{(1+\|v_c\|^2/t)^4}
{(1+\|v_0\|^2)^2(1+\|v_c\|^2)^2}.
\tag{17}
\]

There are eighty factors in the product. Since \(t\le1\), equations
(14), (16), and (17) give

\[
\begin{aligned}
\det\widehat X_K
&\ge37^{-160}
\left(\frac{1+\|v_c\|^2}{1+\|v_0\|^2}\right)^2\\
&\ge37^{-160}
\left(\frac{2^{16}}{2^{16}+45\cdot3^{16}}\right)^2.
\end{aligned}
\]

At \(k=0\), equation (12) gives \(D_0=D_c=0\), while
\(q_0=1\) and \(q_l=0\) for \(l\ne0\). The exact formula
\(\widehat X_K=\widehat D+\widehat Q^*\chi(D_c-1)\widehat Q\widehat\varepsilon\)
therefore has the identity in its zero-alias diagonal block and
\(D_b(2\pi l/3)\) in the other eighty diagonal blocks, with zero
off-diagonal blocks. Its determinant is

\[
\prod_{l\ne0}\bigl(1+\|v_b(2\pi l/3)\|^2\bigr)^{-2}
\ge37^{-160},
\]

which also proves (1) at the pole.

## 5. From determinant to the complete operator

The source's involutions are self-adjoint unitaries, so

\[
\widehat X_K=\frac{1+\widehat\varepsilon_W\widehat\varepsilon_b}{2},
\qquad\|\widehat X_K\|\le1.
\]

Every singular value is at most one. Their product is the positive
determinant in (1), and their product is at most the least singular value.
Thus the right side of (1) bounds the least singular value from below
and first proves invertibility at every level and momentum. The next
section obtains the much stronger explicit bound (2). The three original
adjoint color coordinates repeat the complete singular spectrum. Neither
invertibility nor the operator-norm bound discards any color coordinate.

## 6. Exact cancellation gives the stronger inverse bound

Use the complete source identity (2.3), now justified at every nonzero
momentum by the preceding invertibility proof:

\[
\widehat X_K^{-1}=1+iH_b,\qquad
H_b=-\bigoplus_l\slashed v_l+\kappa_t Z\slashed v_c Z^*,
\qquad
\kappa_t=\frac{t}{t+\|v_c\|^2},\quad
Z_l=\overline q_l(1-i\slashed v_l).
\tag{18}
\]

All slash operators retain the original four spin coordinates. Their
Clifford identities give
\((\slashed v_l)^2=\|v_l\|^2\) and
\(\slashed v_0\slashed r\slashed v_0
=2(v_0\cdot r)\slashed v_0-\|v_0\|^2\slashed r\).
The zero-alias diagonal block of (18) therefore simplifies exactly to

\[
(H_b)_{00}=
\frac{
(s^2-t^{-1}-\|r\|^2)\slashed v_0
+s(1-\|v_0\|^2)\slashed r
+i s[\slashed r,\slashed v_0]
}{t^{-1}+\|s v_0+r\|^2}.
\tag{19}
\]

Indeed, substitute \(v_c=t(sv_0+r)\) in
\(-\slashed v_0+\kappa_t s(1-i\slashed v_0)\slashed v_c(1+i\slashed v_0)\).
The coefficient of \(\slashed v_0\) before subtraction is
\(s^2(1+\|v_0\|^2)+2s(v_0\cdot r)\).
Subtracting the complete denominator cancels both the quadratic
\(s^2\|v_0\|^2\) term and the mixed scalar term, giving (19).

For \(\|v_0\|\ge12/s\), the denominator is at least
\(s^2\|v_0\|^2/4\). Since \(\|r\|\le6\), \(t^{-1}\le3\), and
\(0<s\le1\), the numerator norm is at most

\[
39\|v_0\|+6s(1+\|v_0\|^2)+12s\|v_0\|.
\]

Dividing term by term gives

\[
\begin{aligned}
\|(H_b)_{00}\|
&\le\frac{13}{s}
+\frac{24}{s}\left(1+\frac{s^2}{144}\right)+4\\
&=\frac{37}{s}+\frac{s}{6}+4
\le\frac{247}{6s}<\frac{42}{s}.
\end{aligned}
\tag{20}
\]

For \(\|v_0\|\le12/s\), the unsimplified expression in (18) is more
useful. The elementary bound
\(\kappa_t\|v_c\|\le\sqrt t/2\le1/2\) gives

\[
\begin{aligned}
\|(H_b)_{00}\|
&\le\|v_0\|+\frac{s}{2}(1+\|v_0\|^2)\\
&\le\frac{12}{s}+\frac{s}{2}+\frac{72}{s}
\le\frac{169}{2s}<\frac{85}{s}.
\end{aligned}
\tag{21}
\]

Thus \(\|(H_b)_{00}\|\le85/s\) throughout the domain.

The other eighty aliases remain together, with every coupling between
them. Equation (14) and the exact identity
\(Z_l^*Z_l=|q_l|^2(1+\|v_l\|^2)1_4\) give

\[
\left\|\bigl(Z_l\bigr)_{l\ne0}\right\|^2
=\sum_{l\ne0}|q_l|^2(1+\|v_l\|^2)
\le37(1-s)\le37.
\]

Consequently their complete diagonal block obeys

\[
\left\|(H_b)_{\{l\ne0\},\{l\ne0\}}\right\|
\le6+\frac{37}{2}=\frac{49}{2}.
\tag{22}
\]

For the complete off-diagonal block, equation (16) and (18) give

\[
\left\|(H_b)_{0,\{l\ne0\}}\right\|
\le
\sqrt{\frac{37(s^2+45)}s}\,
\frac{t\|v_c\|\sqrt{1+\|v_c\|^2}}{t+\|v_c\|^2}.
\]

The final scalar factor is at most one half. This follows from the exact
nonnegative polynomial

\[
\begin{aligned}
&(t+\|v_c\|^2)^2
-4t^2\|v_c\|^2(1+\|v_c\|^2)\\
&\qquad=t^2+2t(1-2t)\|v_c\|^2
+(1-4t^2)\|v_c\|^4\ge0,
\end{aligned}
\]

because \(1/3\le t\le1/2\). Also
\(37s(s^2+45)\le37\cdot46=1702<1764=4\cdot21^2\). Hence

\[
\left\|(H_b)_{0,\{l\ne0\}}\right\|\le\frac{21}{s}.
\tag{23}
\]

The Hermitian matrix consisting of the two off-diagonal blocks has norm
exactly equal to the norm of either block. Combining (21)–(23), with all
original matrix entries still present, yields

\[
\|H_b\|\le
\max\left(\frac{85}{s},\frac{49}{2}\right)+\frac{21}{s}
=\frac{106}{s}.
\]

Since \(H_b\) is Hermitian, equation (18) now gives

\[
\begin{aligned}
\|\widehat X_K^{-1}\|
&=\sqrt{1+\|H_b\|^2}
\le\frac{\sqrt{s^2+106^2}}s\\
&\le\frac{107}{s}
\le\frac{107\cdot3^8}{2^8}
=\frac{702027}{256}.
\end{aligned}
\tag{24}
\]

The zero-momentum extension is continuous and invertible by sections 3–5,
so (24) also holds there. This proves (2). Finally,
\(X_K^*X_K=1-(P_f-W)^2\) proves (3), with exactly the same full operator
and all its spin and color coordinates.

## Scope and the next missing estimate

The new result is the explicit constant \(702027/256\), replacing the
unevaluated free inverse constant in `along_levels_uniform.md` §8 (O1).
That original W31 note already proves qualitative all-level invertibility,
uniform kernel moments, and a positive common curved-field neighborhood.
The present argument independently verifies its free invertibility
conclusion and supplies an exact numerical bound. It does not evaluate
the spatial kernel moments, the complex strip, the curved-field
perturbation constants, physical near-zero source integrability, or the
complete C15 next-input theorem.
The original Majorana field, spin and color coordinates, source family,
and thermal boundary condition are preserved. No interacting or
continuum theorem is inferred from a free-symbol calculation.
