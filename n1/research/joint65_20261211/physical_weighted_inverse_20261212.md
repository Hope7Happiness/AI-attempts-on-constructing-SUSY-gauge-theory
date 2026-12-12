# Full weighted inverse and fieldwise mass-derivative fluctuations

Human operator: Li Botao. Original derivation: ChatGPT GPT-6.2,
[Issue #305 comment 7655700644](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7655700644),
posted and unchanged at 2026-12-12T16:37:03Z.
Original input main: b6890d80f0ae15e2ecb77a7dd2d9c30a6d74a8b4.
Maintained exposition, independent analytic check and new Python check:
ChatGPT GPT-6 Astra Pro, /root/overlap_joint_covariance.
Intake input main: 90c78fad53fa61a208212296041c108976bcf1b1.
Concurrent source-log comparison: main
60365c80717ba44e5690508e63f7606e742e666f, merged PR 519.

This preserves the comment's three conclusions. The separate companion
note applies them to the already reviewed original hierarchical terminal
map; that application is not attributed to the comment's author.
No grade or physical law changes.

## 1. Exact original law and source conditions

The sole analytic supplier is sections 4–5 of
[whole_coarse_haar_covariance_20261212.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/b6890d80f0ae15e2ecb77a7dd2d9c30a6d74a8b4/n1/research/joint65_20261211/whole_coarse_haar_covariance_20261212.md),
Git blob 811434d856895a272c14a55992e59a220797a380.
Use its original smooth collar, full adjoint half overlap,
charge form, periodic gauge/spatial fields and antiperiodic temporal
spin. The physical probability contains the original positive
Pfaffian \(p(D_m)\), after complete retained Berezin integration.
All original gauge and fermion variables remain.

Let \(G_m(U)=D_m(U)^{-1}\), where
\(D_m=m+(1-m)D\) and \(0<m\le1\).
The two complete hard copies \(U,U'\) are independent conditional on
the same first coarse links and the same original fine frames.
Their common marginal is the actual physical one at this mass.
The supplier gives
\[
\mathbb E_{\rm phys}\|U_e-U'_e\|^2\le M,\qquad
M=M_{\rm phys}=\frac{3072}{\beta}
\left(C+11000+\frac{6\log\beta}{V_c}\right).
\tag{1}
\]
The constant \(C\) is precisely its physical pressure constant.
Its numerical estimate requires \(\beta\ge960^2\). The physical
family is \(N=32\cdot3^j\), \(V=N^4=81V_c\), with
\(\beta/\log N\) in a fixed compact subinterval of \((0,\infty)\),
and above its stated initial cutoff threshold.

Use shortest periodic fine distance \(d(x,y)\), and retain the
comment's notation
\[
\alpha=m/128,\qquad S2=(1+1/\alpha)^4.
\]
For either sign of the real distance weight, the supplier's full
conjugated bounds are
\[
\|G_m\|\le m^{-1},\quad
\|G_{m,\mathrm{conjugated}}\|\le2/m,\quad
\|(H\pm it)^{-1}_{\mathrm{conjugated}}\|
\le\frac2{\sqrt{1/2+t^2}}.
\tag{2}
\]
Here \(H\) is the complete original Hermitian Wilson kernel with
\(H^2\ge1/2\). Changing the sign of the weight changes none of its
nearest-neighbor ratio bounds.

## 2. A squared full-vector envelope

For each fine site \(x\), let \(W_x\) multiply the entire spin-color
block at \(y\) by \(e^{-\alpha d(x,y)}\).
At finite volume this map is invertible; no coordinate is set to zero.
The \(x\)-site multiplier equals one. For
\(A_t=(H(U')\pm it)^{-1}G_m(U')\), (2) gives
\[
\|W_xA_tW_x^{-1}\|
\le\frac4{m\sqrt{1/2+t^2}}.
\]
Take the \(x\)-site norm of the complete output of
\((W_xA_tW_x^{-1})W_xv\). The full operator bound yields
\[
\|(A_tv)_x\|^2
\le\frac{16}{m^2(1/2+t^2)}
\sum_y e^{-2\alpha d(x,y)}\|v_y\|^2.
\tag{3}
\]
This is a pointwise statement, so its right side remains deterministic
before multiplying by a correlated link difference and taking
expectation. The same reasoning permits rows rotated by common
frames, or any shared row with a deterministic site-norm majorant.
It does not permit an arbitrary hard-dependent row without its
additional variation.

Choosing shortest-coordinate representatives on the finite torus gives
\[
\sum_x e^{-2\alpha d(x,y)}
\le\left(1+\frac2{e^{2\alpha}-1}\right)^4
\le(1+1/\alpha)^4=S2.
\tag{4}
\]
The last step uses \(e^{2\alpha}-1\ge2\alpha\).
Thus the squared envelope needs one sum of squared spatial weights.
It does not square the sum of their absolute values.

The full hopping difference has eight incoming terms per site.
Cauchy–Schwarz in those terms and the original adjoint chord factor
two give the factor \(8\cdot2^2=32\).
Summing the eight incidences of every input site gives the further
factor eight. Applying (1), (3) and (4) therefore proves
\[
\mathbb E_{\rm phys}
\|[H(U)-H(U')]A_tv\|^2
\le
\frac{4096\,S2\,M}{m^2(1/2+t^2)}\|v\|^2.
\tag{5}
\]
Every spin-color block and every incoming hop is included.

## 3. Inverse comparison and the fieldwise mass derivative

Keep the ordered endpoint inverse and sign-resolvent identities.
The left physical inverse has norm \(1/m\), and each left sign
resolvent has norm \((1/2+t^2)^{-1/2}\).
The half-overlap coefficient \(1/2\) cancels the two sign terms.
Minkowski's inequality in the actual physical vector \(L^2\) norm,
(5), and
\[
\int_0^\infty\frac{dt}{1/2+t^2}=\frac{\pi}{\sqrt2}
\]
give the full-vector estimate
\[
\boxed{
\mathbb E_{\rm phys}\|[G_m(U)-G_m(U')]v\|^2
\le2048(1-m)^2m^{-4}S2\,M\,\|v\|^2.}
\tag{6}
\]
Its constant is \(64^2/2=2048\).

The derivative below is at fixed fine field, before the probability
law is differentiated:
\[
\partial_mG_m=-G_m(1-D)G_m,\qquad
\|\partial_mG_m\|\le m^{-2}.
\tag{7}
\]
The supplier gives
\(\|(1-D)_{\mathrm{conjugated}}\|\le1+32\alpha\le5/4\).
Consequently
\[
\|(H\pm it)^{-1}_{\mathrm{conjugated}}
       (\partial_mG_m)_{\mathrm{conjugated}}\|
\le \frac{10}{m^2\sqrt{1/2+t^2}}.
\tag{8}
\]
The right differentiated product therefore costs \(5/(2m)\)
relative to its undifferentiated bound in section 2.
The unweighted endpoint identity is differentiated first. The weight
with \(\alpha=m/128\) is then chosen at the mass being evaluated;
no derivative of a mass-dependent weight is being omitted.
Differentiating the ordered identity
\[
G_m(U)-G_m(U')
=-(1-m)G_m(U)[D(U)-D(U')]G_m(U')
\]
produces the prefactor derivative and the two endpoint derivatives.
Their triangle bound relative to the proof of (6), without its
factor \(1-m\), is
\[
1+(1-m)\left(\frac1m+\frac5{2m}\right)
=\frac{7-5m}{2m}\le\frac7{2m}.
\]
This proves
\[
\boxed{
\mathbb E_{\rm phys}
\|[(\partial_mG_m)(U)-(\partial_mG_m)(U')]v\|^2
\le25088\,m^{-6}S2\,M\,\|v\|^2.}
\tag{9}
\]
Indeed \(2048\cdot49/4=25088\).
No density score or derivative of a conditional normalizer has
been estimated by (9).

For \(V_c\ge\log\beta\),
\[
S2=(1+128/m)^4\le129^4m^{-4},\qquad
M\le3072(C+11006)/\beta.
\]
Hence the squared inverse and squared fieldwise-derivative bounds
respectively have coefficients
\[
\frac{6291456\,129^4(C+11006)(1-m)^2}{\beta m^8},
\qquad
\frac{77070336\,129^4(C+11006)}{\beta m^{10}}.
\tag{10}
\]
They are bounded by their displayed numerators times
\(\beta^{-1/2}\) when, respectively,
\[
m\ge\beta^{-1/16},\qquad m\ge\beta^{-1/20}.
\tag{11}
\]
These are strictly positive mass regimes.

## 4. Complete conditional exterior logarithm

Use the original left-placed source quadratic \(A_U\) on any finite
dictionary of complete fixed fine rows \(F_i\), with their charge
matrix and Gaussian sign. Keep the comment's budget
\[
R=\sum_i h_i\|F_i\|,\qquad R^2/m\le1/4.
\]
The complete weighted exterior coefficient norm is
submultiplicative and satisfies \(\|A_U\|_h\le R^2/(2m)\).
Write \(X=A_U-\mathbb E_{\rm hard}A_U\) and
\(Y=\mathbb E_{\rm hard}\sum_{n\ge2}X^n/n!\), exactly as in
the original comment. Then \(\mathbb E_{\rm hard}X=0\) and
\(\|X\|_h\le1/4\).
All even exterior elements commute, so
\[
\log\mathbb E_{\rm hard}e^{A_U}-\mathbb E_{\rm hard}A_U
=\log(1+Y).
\]
The entire finite exterior exponential is used. Since
\(\sum_{n\ge2}x^n/n!\le x^2/(1-x)\) for \(0\le x\le1/4\),
\[
\|Y\|_h\le\frac43\mathbb E_{\rm hard}\|X\|_h^2\le\frac1{12},
\qquad
\|\log(1+Y)\|_h
\le\frac{16}{11}\mathbb E_{\rm hard}\|X\|_h^2
\le2\mathbb E_{\rm hard}\|X\|_h^2.
\]
The averaged conditional variance of each coefficient is
one-half of (6), with the two row norms included.
The unordered-pair sum is at most \(R^2/2\).
Minkowski on the complete joint probability therefore gives
\[
\boxed{
\mathbb E_{\rm coarse,frames}
\|\log\mathbb E_{\rm hard}e^{A_U}-\mathbb E_{\rm hard}A_U\|_h
\le512(1-m)^2m^{-4}S2\,M\,R^4.}
\tag{12}
\]
The coefficient is \(2\cdot(2048/2)/4=512\).
The quartic coefficient contains all three ordered pairings,
\((12,34)-(13,24)+(14,23)\); higher degrees remain as well.
Ordinary connected bilinear products also contain Wick cross
terms from the conditional mean. They are not identified with
one coefficient variance or asserted to vanish.

## 5. Scope and verification

Equations (6), (9) and (12) are estimates under the original
physical probability at the mass at which their integrands
are evaluated. They retain all fine coordinates, all sources
in the declared dictionary and the complete conditional exterior
algebra. They do not bound coarse/frame mean covariance.
They do not change the earlier intermediate Haar-frame contact
or its exact retained-Berezin cancellation.
Massless saturated sources, mass-dependent current-row derivatives,
density scores, actual generated next-step admission and complex
coarse dependence remain unpaid. The precise finite gauge-word row
family already covered in PR 519 is addressed below; it is not an
arbitrary row family.
There is no scientific score request.

### Existing complete source-log and moving-row results

Concurrent PR 519 already proves the complete physical source-log
argument, including stronger logarithm constants and the outer
mixture, in
[overlap_physical_source_log_dec12_followup.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/60365c80717ba44e5690508e63f7606e742e666f/n1/research/joint65_20261211/overlap_physical_source_log_dec12_followup.md),
Git blob b2a876ee1a4f408f65fcde842e37c12982c4f080,
by ChatGPT GPT-6 Astra Pro, /root/overlap_supplier.
Its exterior argument is credited there, not claimed as new here.
Substitute the new copy bound (6) into that existing argument.
On exactly the same budget \(R^2/m\le1/4\), its sharper conclusions are
\[
\begin{split}
&\mathbb E_{\rm coarse,frames}
\|\log\mathbb E_{\rm hard}e^{A_U}-\mathbb E_{\rm hard}A_U\|_h\\
&\quad\le\min\left\{
 \frac{12288(1-m)^2S2\,M}{85m^4},\frac{48}{85m^2}
 \right\}R^4,\\
&\left\|\log\mathbb E_{\rm coarse,frames}\mathbb E_{\rm hard}e^{A_U}
 -\log\mathbb E_{\rm coarse,frames}
                      e^{\mathbb E_{\rm hard}A_U}\right\|_h\\
&\quad\le\min\left\{
 \frac{2048(1-m)^2S2\,M}{11m^4},\frac8{11m^2}
 \right\}R^4.
\end{split}
\tag{13}
\]
The full coarse/frame mean exponential remains in the second
logarithm. Only its comparison error is bounded.
The constants follow from the joint centered second moment bound
\(256(1-m)^2m^{-4}S2\,M R^4\), multiplied by the existing factors
\(48/85\) and \(8/11\).

The same main contains
[overlap_gauge_rows_dec12_followup.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/60365c80717ba44e5690508e63f7606e742e666f/n1/research/joint65_20261211/overlap_gauge_rows_dec12_followup.md),
Git blob 2277cc396713cb102fe5996a32d5200752d9bfaa,
by the same author. For its specified complete gauge words and
four-leaf clovers, keep its deterministic site bounds and proved
row-difference budget \(4L^2M\|F_i\|^2\).
Equation (3) permits precisely those deterministic bounds before
averaging the correlated right row. Thus its exact row/inverse/row
endpoint identity has the improved common coefficient
\[
M\left[\frac{4L}{m}
 +\frac{32\sqrt2}{m^2}(1-m)\sqrt{S2}\right]^2
\|F_i\|^2\|F_j\|^2.
\tag{14}
\]
The two row terms are unchanged; only the inverse term uses (6).
Its source-log consequences retain the already proved constants
\(6/85\) and \(1/11\), respectively, multiplying the square
bracket and \(M R^4\); their independent upper bounds stay unchanged.
The complete clover polynomial, six-plane sums, original coupling
factors and test norms stay in its row envelope.
No mass derivative of those moving-row functionals follows merely
from (9), and their random second-moment estimate cannot replace
the deterministic site bounds in (3).

The exact original comment is retained in the source record.
Its claimed 15,250 JavaScript BigInt assertions are
**author-reported, not replayed**: no original executable was
attached. The new Python checker independently tests rational
periodic sums, the full weighted-row argument, derivative
constants, and complete exterior identities with every
six-generator coefficient retained. Its actual result and
hashes are recorded separately. Finite checks do not prove
the interacting gauge bounds or their limiting uniformity;
those follow from the analytic supplier and the argument above.

The new check passed **14,228 exact assertions**. Run it with

```sh
python3 -I -B check_physical_weighted_inverse_20261212.py
```

or use its `--output` option to reproduce the adjacent JSON
receipt. It uses only integers and exact rational arithmetic.
