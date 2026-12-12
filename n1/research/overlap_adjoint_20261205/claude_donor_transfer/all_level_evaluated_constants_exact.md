# Evaluated uniform overlap moments and an exact coarse-field threshold

Issue #305; task overlap-adjoint-20261205; route adjoint_overlap.
Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
/root/wilson_research. The parent agent independently checked the first
strip budget and suggested evaluating the inverse strip. Independent
review of the complete estimates is required before acceptance.
No score change is requested.

The original Claude W31 proof already establishes the qualitative
existence of a common strip, finite kernel moments, and a curved-field
threshold. This note evaluates conservative constants left unevaluated
there. It uses every original alias, spinor coordinate, adjoint-color
coordinate, kernel term, and thermal sector. It does not replace a
physical field or a source polynomial.

Original sources are pinned to commit
0ae32e7b874cee486488de96dfae989af05de275 of
lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory.
Paths in the table are relative to
n1/research/overlap_adjoint_20261205/claude_donor_transfer/.

| Source | Git blob | Input |
|---|---|---|
| along_levels_uniform.md | 3d893c5f06cc0274f81a954093c9cb7c2a6fd40c | W31, full regular symbol and qualitative strip argument, complete cell transform, and curved comparison |
| blocked_art_uniform_safe.md | f674458857ff5be0d20a7c76f625d06a6b1251f0 | W26 Lemma G and exact all-alias formula; no numerical certificate |
| along_all_levels.md | 286938a502708f993d20dc648602611a379edec5 | W30 Theorem 1 and equations (3.3)--(3.7), (4.1)--(4.4) |
| blocked_involution_vs_art.md | 001cd742782f0429eda6f318cafb94013f284053 | Full product defect, initial sign comparison, and the exact initial finite kernel |
| fine_coarse_overlap.md | 1b539a40a85d8d5bb454d374f0840f19e37bf96d | Original anchored vectors and full complementary factor; Theorems F(F3), O(O1)--(O4), S(S3), L(L2) |
| all_level_free_gap_exact.md | ba69fc3013547a1284543a8664214bbc0e13a2f6 | Uniform free inverse bound \(702027/256<2^{12}\) |
| all_level_free_second_moments_exact.md | 8a68fa94734bbe1a5acb31527b472bba634982c0 | Exact Parseval constant 55 and finite-volume periodization |

## Evaluated conclusions

For every \(b\in\{1,3,9,\ldots\}\cup\{\infty\}\), the original full
free symbol \(\varepsilon_b\) extends holomorphically to
\(|\operatorname{Im}p_\mu|<2^{-210}\), continuously to the closed strip,
and

\[
\sup_{|\operatorname{Im}p_\mu|\le2^{-210}}
\|\varepsilon_b(p)\|_{\mathrm{HS}}\le2^{204},
\qquad
\sum_{z\in\mathbb Z^4}(1+|z|_1)^2\|E_b(z)\|\le2^{1280}.
\tag{1}
\]

The Hilbert--Schmidt norm is
\(\|A\|_{\mathrm{HS}}^2=\operatorname{tr}(A^\dagger A)\) on the complete
spin-and-color matrix. The vector norms are
\(|z|_1=\sum_\mu|z_\mu|\) and
\(|z|_2=(\sum_\mu|z_\mu|^2)^{1/2}\).
The kernel \(E_b\) is the original Fourier transform of
\(\varepsilon_b\).

For the original kernels \(x_K,w_b,s_b,b_b\) of W30 (2.8), each
weighted row sum and each weighted column sum obeys

\[
\begin{array}{c|c}
\text{kernel}&\text{upper bound with weight }(1+|z|_1)^2\\ \hline
x_K,\ w_b,\ s_b&2^{1536}\\
b_b&2^{3584}.
\end{array}
\tag{2}
\]

For every actual finite blocking level, every allowed thermal torus
or \(\mathbb Z^4\), and every original coarse gauge field satisfying

\[
\boxed{\quad \max_P\|1-V_P\|\le2^{-7001},\quad}
\tag{3}
\]

the complete original operator \(X_K(V)\) obeys

\[
\boxed{\quad
\|X_K(V)^{-1}\|\le2^{3585},\qquad
\delta_b(V)\le\sqrt{1-2^{-7170}}<1.
\quad}
\tag{4}
\]

Here \(\delta_b\) is exactly the original Kato-gap quantity of W30.
The next coarse field is the source's actual map \(V'=\Phi'_3(V)\);
its curvature is estimated, not assumed equal to the input curvature.
The constants are independent of \(b\), volume, and flat holonomy.

## 1. Elementary bounds on the original all-alias complex sum

Use W31's outer domain

\[
|\operatorname{Re}p_\mu|\le3\pi/2,\qquad
|\operatorname{Im}p_\mu|\le1/10.
\tag{5}
\]

For \(b\ge3\), retain its entire centered alias set and put
\(t_n=(p+2\pi n)/b\). W31 (2.2) gives

\[
|\operatorname{Re}t_{n,\mu}|\le7\pi/6,\qquad
|\operatorname{Im}t_{n,\mu}|\le1/30,\qquad
n\ne0:\quad
\frac{|\operatorname{Im}t_{n,\mu}|}
{|\operatorname{Re}t_n|_2}\le\frac1{5\pi}.
\tag{6}
\]

The last bound uses
\(|\operatorname{Re}(p+2\pi n)|_2\ge\pi/2\).
The constants in the extended Lemma G are exactly those of W31 (2.1).
In its notation

\[
u_*=\frac{36+18\sqrt3}{49\pi^2}\ge\frac18.
\tag{7}
\]

For an elementary rational verification, \(\sqrt3\ge5/3\) and
\(\pi<22/7\) give \(u_*\ge33/242>1/8\).
The bound on \(\pi\) follows from the positive integral
\[
\frac{22}{7}-\pi
=\int_0^1\frac{x^4(1-x)^4}{1+x^2}\,dx>0.
\]
Also \(3<\pi<4\); the lower bound follows by integrating the polynomial
\(4\sum_{j=0}^7(-1)^j x^{2j}\), which is below
\(4/(1+x^2)\) and has integral greater than three.

For \(0\le t<1\), termwise summation gives
\(\cosh t\le(1-t^2)^{-1}\) and
\(\sinh t\le t\cosh t\). At \(t=1/30\),

\[
\cosh t<2,\quad
\cosh t-1<1/800,\quad
\sinh t<1/15,
\]
\[
6(\cosh t-1)\cosh t+6\sinh^2t
\le\frac{12}{800}+\frac6{225}=\frac1{24}.
\tag{8}
\]

With the ratio in (6) at most \(1/15\), Lemma G therefore has

\[
\gamma\ge1-\frac1{24}-\frac{32}{225}>\frac12,\qquad
h_-\ge1-\frac8{24}=\frac23,\qquad
\kappa\le2+\frac{128}{225}<4.
\tag{9}
\]

These are the auxiliary constants of Lemma G, not changes of the
Wilson mass or the physical gauge field. The bound on \(h_-\) also
applies to the zero alias, because its derivation only uses
\(\sum_\mu(1-\cos(\operatorname{Re}t_\mu))\le8\).

The exact W31 constants bounding a nonzero-alias summand satisfy

\[
C_g=\frac{2\sqrt\kappa}{\pi\gamma\sqrt{u_*}}
\le\frac{8\sqrt8}{3}<8,\qquad
C_\beta=\frac{4\cosh(1/20)}
{\pi\,\operatorname{sinc}(7\pi/12)}<8.
\tag{10}
\]

For the second bound,
\(\operatorname{sinc}(7\pi/12)\ge1/2\) by (7),
\(\cosh(1/20)<2\), and \(\pi>3\).
Every zero coordinate of an alias contributes at most four to its
squared weight; every nonzero coordinate \(n_\mu\) contributes at most
\(64/n_\mu^2\). Thus the full nonzero-alias remainder is bounded by

\[
\begin{aligned}
\|\rho_b(p)\|_2
&=
\left\|\frac1b\sum_{n\ne0}w(t_n)g(t_n)\right\|_2\\
&\le
8\left(4+\frac{64\pi^2}{3}\right)^4
<8(2^9)^4=2^{39}.
\end{aligned}
\tag{11}
\]

The sum in (11) has every original alias; the bound comes from a
summable majorant over all of \(\mathbb Z^4\).
It includes all zero coordinate factors and the centered endpoints.
The same majorant proves normal convergence to the original
infinite-level expression as \(b\to\infty\). W31's rationalized formula
is regular in \(1/b\) for each fixed nonzero alias, including its value
zero; hence (11) also holds at \(b=\infty\), with its full infinite sum.
All square roots use the branch with positive real part, permitted by
\(\operatorname{Re}h\ge2/3\) in (9).

## 2. Explicit lower bound for the full regular denominator

Retain the source's complete regular formula:

\[
\begin{gathered}
P_b=b\sin(p/b),\qquad \Sigma_b=P_b\cdot P_b,\qquad
a_b=w(t_0)(\omega(t_0)-\kappa(t_0)),\\
N_b=a_bP_b+\Sigma_b\rho_b,\qquad
\widetilde N_b=a_b^2+2a_bP_b\cdot\rho_b+\Sigma_b\rho_b\cdot\rho_b,\\
f_b=\Sigma_b+(b\theta_b)^2\widetilde N_b,\qquad
1\le b\theta_b=\frac{2b}{b+1}\le2,\\
\varepsilon_b
=\chi\,
\frac{\Sigma_b-(b\theta_b)^2\widetilde N_b
+2i\,b\theta_b\,\slashed N_b}{f_b}.
\end{gathered}
\tag{12}
\]

Here the function \(\kappa(t)\), the slash, and \(\chi\) have their
original meanings in the source. The scalar \(\kappa\) in Lemma G (9)
is only that lemma's bound constant.
At \(b=\infty\), use the exact values
\(P_\infty=p\),
\(a_\infty=2\prod_\mu\operatorname{sinc}(p_\mu/2)^2\), and
\(b\theta_b=2\).

On (5), each \(|p_\mu|<7\), and the integral formula for sinc gives
\(\|P_b\|_2<2^5\). The finite exponential sum for each zero-alias
weight factor, or sinc at infinity, gives \(|w(t_0)|\le2^8\).
Also \(|1-\cos(t_{0,\mu})|\le3\), so
\[
|\kappa(t_0)|<2^4,\qquad
|\omega(t_0)|^2
\le1+12\cdot9=109<2^8,\qquad
|a_b|\le2^{13}.
\]
Consequently,

\[
|\Sigma_b|\le2^{10},\qquad
|\widetilde N_b|
\le2^{26}+2^{58}+2^{88}<2^{90},\qquad
|f_b|\le2^{10}+2^{92}<2^{93}.
\tag{13}
\]

For real \(p\) in (5), \(\Sigma_b\ge0\) and
\(N_b\cdot N_b=\Sigma_b\widetilde N_b\).
When \(0<|p|_2\le2^{-50}\), every
\(\operatorname{sinc}(p_\mu/2)\ge1/2\), the zero-alias denominator
\(\operatorname{sinc}(p_\mu/(2b))\) is positive and at most one, and
\(\omega(t_0)-\kappa(t_0)\ge1\).
Therefore

\[
a_b\ge2^{-8},\qquad
\sqrt{\Sigma_b}\|\rho_b\|_2
\le|p|_2\,2^{39}\le2^{-11}.
\]

Using the complete Euclidean vector norm in the identity for \(N_b\),

\[
\widetilde N_b
=\left\|a_b\frac{P_b}{\sqrt{\Sigma_b}}
+\sqrt{\Sigma_b}\rho_b\right\|_2^2
\ge(2^{-8}-2^{-11})^2
\ge2^{-18},
\qquad f_b\ge2^{-18}.
\tag{14}
\]

At \(p=0\), \(f_b=4(b\theta_b)^2\ge4\), so (14) remains valid.
For the remaining real momenta, the component range
\(|p_\mu/b|\le\pi/2\) gives

\[
f_b\ge\Sigma_b
\ge\frac4{\pi^2}|p|_2^2
\ge\frac14|p|_2^2
\ge2^{-102}.
\tag{15}
\]

The infinity-level identity has \(P_\infty=p\), so it obeys the same
inequality. Combining (14)--(15) proves
\(f_b\ge2^{-102}\) on the whole outer real cube.

For the complex continuation use the smaller real cube
\([-5\pi/4,5\pi/4]^4\). A coordinate disc of radius \(1/40\), centered
at any point of this cube with
\(|\operatorname{Im}p_\mu|\le1/40\), stays inside (5).
Cauchy's formula and (13) give
\[
|\partial_\mu f_b|\le40\cdot2^{93}<2^{99}.
\]
Hence

\[
|\operatorname{Im}p_\mu|\le2^{-210}
\quad\Longrightarrow\quad
|f_b(p)-f_b(\operatorname{Re}p)|
\le4\cdot2^{-210}2^{99}=2^{-109},
\]
\[
\boxed{\quad |f_b(p)|\ge2^{-102}-2^{-109}>2^{-103}.\quad}
\tag{16}
\]

The smaller real cube still has open overlaps with its \(2\pi\)
translates. On their real parts the complete alias permutation gives
periodicity of the original symbol. The holomorphic identity theorem
therefore glues (12) to one periodic strip without any boundary gap.

The scalar numerator in (12) is at most \(2^{93}\).
Its vector numerator is bounded using
\(\|N_b\|_2\le2^{18}+2^{49}<2^{50}\), hence
\(\|2b\theta_b N_b\|_2<2^{52}\).
For a complex vector, the full slash obeys
\(\|\slashed N_b\|\le\sqrt2\|N_b\|_2\).
The complete spin-and-color Hilbert--Schmidt norm adds a factor
\(\sqrt{12}<4\). Equations (12), (16) thus imply, conservatively,

\[
\|\varepsilon_b(p)\|_{\mathrm{HS}}\le2^{204}
\qquad(b\ge3\text{ and }b=\infty).
\tag{17}
\]

## 3. The initial level and the evaluated Fourier moment

At \(b=1\), use the original direct formula
\[
\varepsilon_1(p)
=\chi\,\frac{\kappa(p)+i\slashed{\sin p}}{\omega(p)}.
\]
It remains regular at the doubler corners; the regular denominator
\(f_b\) is not used there. On the strip of width \(1/10\),
\(\cosh(1/10)\le100/99\) and
\(\sinh(1/10)\le10/99\). The exact real-part estimate for \(h=\omega^2\)
therefore gives

\[
\operatorname{Re}h
\ge1-8\left[
6\,\frac1{99}\frac{100}{99}
+6\left(\frac{10}{99}\right)^2
\right]
=\frac{201}{9801}>\frac1{64}.
\tag{18}
\]

Since \(|\kappa|<16\), \(\|\sin p\|_2\le4\), and
\(|\omega|\ge1/8\), its full Hilbert--Schmidt norm is less than
\(2^{12}\). It is therefore included in (17).

For a derivative index \(\alpha=(\alpha_1,\ldots,\alpha_4)\) with
nonnegative entries, let \(|\alpha|=\sum_\mu\alpha_\mu\) and
\(\alpha!=\prod_\mu\alpha_\mu!\).
Cauchy's formula on a polydisc of radius \(2^{-211}\) gives, on the
real torus and for \(|\alpha|\le5\),

\[
\|\partial^\alpha\varepsilon_b\|_{\mathrm{HS}}
\le\alpha!\,2^{211|\alpha|}\,2^{204}
\le2^{1266},
\tag{19}
\]

because \(\alpha!\le5!<2^7\).
The Parseval sum of derivative coefficients is exactly
\[
\sum_{|\alpha|\le5}
\frac{5!}{(5-|\alpha|)!\alpha!}
=(1+1+1+1+1)^5=3125<2^{12}.
\]
The exact constant 55 of the companion proof now yields

\[
\sum_z(1+|z|_1)^2\|E_b(z)\|
\le55\sqrt{3125}\,2^{1266}
<2^{1278}<2^{1280}.
\tag{20}
\]

This proves (1), with all finite-volume versions obtained by complete
thermal periodization as in the companion proof.

## 4. An evaluated inverse strip and the full cell kernels

The free inverse theorem gives
\[
\|\widehat X_K(k)^{-1}\|
\le\frac{702027}{256}<2^{12}
\quad\text{for every real }k.
\tag{21}
\]
Use the original 81-alias symbol, its exact ternary weights \(q_l\),
and the original cell change of coordinates from W31 sections 3--4.
On the strip of width \(2^{-210}\), the finite exponential sums give
\[
|q_l|\le2^5,\qquad
\|\widehat Q\|,\ \|\widehat Q^\natural\|\le9\cdot2^5<2^9.
\]
The continuation of \(\widehat Q^\dagger\) is the source's analytic
\(\widehat Q^\natural\). Equation (17) gives
\[
\|\widehat\varepsilon_W\|
\le2^{18}2^{204}+1+2^{18}<2^{223},
\qquad
\|\widehat X_K\|
\le\tfrac12(1+2^{223}2^{204})<2^{428}.
\tag{22}
\]

Cauchy's formula in a coordinate disc of radius \(2^{-211}\) bounds
each first derivative of \(\widehat X_K\), at imaginary distance at
most \(2^{-211}\), by \(2^{639}\).
For
\[
|\operatorname{Im}k_\mu|\le2^{-700},
\]
its distance from the real symbol is therefore at most
\[
4\cdot2^{-700}\,2^{639}=2^{-59}<2^{-13}.
\]
Combining this with (21) by the full matrix Neumann identity proves
\[
\boxed{\quad
\widehat X_K^{-1}\text{ is holomorphic on this strip,}\qquad
\|\widehat X_K^{-1}\|\le2^{13}.
\quad}
\tag{23}
\]

The analytic cell transform and its inverse each have norm at most
\(\exp(8\eta/3)<2\) for both strips used here, by W31 (4.1).
The full cell dimension is \(81\cdot4\cdot3=972\), so its
Hilbert--Schmidt norm is at most \(2^5\) times its operator norm.
Consequently:

\[
\begin{array}{c|c|c}
\text{periodic full cell symbol}&\text{strip width}
&\text{Hilbert--Schmidt bound}\\ \hline
x_K,\ w_b,\ s_b&2^{-210}&2^{435}\\
b_b&2^{-700}&2^{20}.
\end{array}
\tag{24}
\]

Cauchy's formula through order five, the factor
\(55\sqrt{3125}<2^{12}\), and the exact offset conversion
\[
z=3Y+o'-o,\qquad
(1+|z|_1)^2\le81(1+|Y|_1)^2
\]
give the following completely evaluated budgets. There are 81 offsets
in a row or column, so that the total conversion factor is
\(81^2=6561<2^{13}\):

\[
\begin{array}{c|c|c}
\text{kernel}&
\text{derivative bound through order five}&
\text{weighted original row and column bound}\\ \hline
x_K,w_b,s_b&
2^{435+5\cdot211+7}=2^{1497}&
2^{1497+12+13}=2^{1522}<2^{1536}\\
b_b&
2^{20+5\cdot701+7}=2^{3532}&
2^{3532+12+13}=2^{3557}<2^{3584}.
\end{array}
\tag{25}
\]

Every cell coordinate and every color and spin coordinate is retained.
The transform is invertible, and the displacement in (25) is the
original fine-lattice displacement. This proves (2).

## 5. Evaluated initial sign constant and complete product defects

The original initial free kernel \(h\) has
\(\sum_z\|h(z)\|=11\),
\(\sum_z|z|_1\|h(z)\|=8\), and nonzero displacements of length one.
For a complex momentum of imaginary distance at most \(1/64\),

\[
\|h(p)-h(\operatorname{Re}p)\|
\le8(e^{1/64}-1)
\le\frac8{63}<\frac12.
\]

Here \(e^t\le(1-t)^{-1}\) for \(0\le t<1\), by its series.
For every real spectral parameter \(y\), the real-momentum resolvent
\((h-iy)^{-1}\) has norm at most one, because \(h^2\ge1\).
Its complete complex continuation therefore has norm at most two on
this strip. Contour displacement gives
\[
\|r_y(z)\|\le2e^{-|z|_1/64}.
\]

At \(\eta=1/64\), the exact one-dimensional sums obey
\[
\sum_{n\in\mathbb Z}e^{-\eta|n|}
=\coth(\eta/2)\le256=2^8,\qquad
\sum_{n\in\mathbb Z}|n|e^{-\eta|n|}
=\frac1{2\sinh^2(\eta/2)}\le8192=2^{13}.
\]
Thus
\[
\sum_z|z|_1\|r_y(z)\|
\le8\cdot2^{13}(2^8)^3=2^{40},
\qquad
\sigma_y\le3\sum_z|z|_1\|r_y(z)\|\le2^{42}.
\tag{26}
\]

For \(|y|\ge22\), the original complete-kernel Neumann series improves
this to \(\sigma_y\le96/y^2\). The original sign constant satisfies
\[
\begin{aligned}
\Sigma_s
&=\frac1\pi\int_{\mathbb R}
\frac{\sigma_y}{\sqrt{1+y^2}}\,dy\\
&\le \frac{44}{\pi}\,2^{42}
+\frac{24}{121\pi}
<2^{46}+1<2^{47}.
\end{aligned}
\tag{27}
\]

For the product defect use its complete original factor, bounded in
W31 Lemma \(\Pi\) by
\[
\frac34|z_1|_1|z_2|_1.
\]
Weighted row and column estimates (25) therefore give
\[
\Pi(x_K,b_b)\le2^{1536+3584}=2^{5120},\qquad
\Pi(w_b,s_b)\le2^{1536+1536}=2^{3072},\qquad
\llbracket b_b\rrbracket\le2^{3584}.
\tag{28}
\]
All terms of the defect are included in this inequality.

## 6. Verification of the original curved-field hypotheses

Use exactly W30's parameters
\(\eta_b=\max_P\|1-V_P\|\),
\(e=\eta_b\sqrt{4-\eta_b^2}\), and its actual coarse link map.
Condition (3) gives
\[
0\le e\le2\eta_b\le2^{-7000},\qquad
e'\le9e,\qquad
\eta_b<1/120.
\tag{29}
\]

From (20), each of the original \(m_0,S_1,m_1,M_2\) is at most
\(2^{1280}\). In detail,
\[
m_1\le\sum_z|z|_1\|E_b(z)\|,\qquad
S_1=4m_1\le\sum_z(1+|z|_1)^2\|E_b(z)\|,\qquad
M_2\le\sum_z|z|_1^2\|E_b(z)\|,
\]
where \(4|z|_1\le(1+|z|_1)^2\) retains the full factor four in
\(S_1\); \(m_0\) is bounded by the unweighted part.
In particular the source's
\(K_1\le6m_1^2\) and
\(\rho_b(e)=K_1(b)e+M_2(b)^2e^2/4\) obey, for \(0\le e\le1\),

\[
\rho_b(e)\le2^{2563}e,\qquad
\rho_{3b}(9e)\le2^{2567}e.
\tag{30}
\]

These bounds are less than one half on (29).
The initial sign estimate (27) and \(e\le1/60\) give
\[
\Phi_{\varepsilon,1}(e)
=\frac{\Sigma_s e}{\sqrt{1-30e}}
\le2^{48}e.
\]
For all other levels \(\Phi_{\varepsilon,b}\le\rho_b(e)\).
Therefore the complete uniform bound is
\[
\Phi_{\varepsilon,b}(e)\le2^{2563}e.
\tag{31}
\]

The source's
\(\gamma=1-8e/3+222e^2/81\) is between one half and one on (29),
with \(1-\gamma\le3e\) and
\(1-\sqrt\gamma\le3e\).
The four quantities in W30 (3.6) obey, with their unaltered definitions,
\[
R_1\le2^{1280},\qquad C_1\le64\cdot2^{1280},\qquad
R_2\le16\cdot2^{1280},\qquad C_2\le16\cdot2^{1280}.
\]
Consequently
\[
\sqrt{R_1C_1}+\sqrt{R_2C_2}
\le24\cdot2^{1280}<2^{1285}.
\]
Since \(\Pi_{pp}=16/3<6\) and
\(\varphi(r)=r/(1+\sqrt{1-r})\le r\),
the complete W30 (3.5) expression satisfies
\[
\Phi_{W,b}(e,9e)
\le15e+2^{2567}e+2^{1285}e
\le2^{2568}e<1.
\tag{32}
\]

Using every term in W30 (3.7) and (28),
\[
\begin{aligned}
\Phi_{X,b}
&=\frac12\left[
\Phi_{W,b}+(1+\Phi_{W,b})\Phi_{\varepsilon,b}
+\Pi(w_b,s_b)e
\right]\\
&\le\frac12
\left(2^{2568}+2^{2564}+2^{3072}\right)e
\le2^{3072}e.
\end{aligned}
\tag{33}
\]

Choose the original permitted inverse budget
\(B_b(e)=B_1=\llbracket b_b\rrbracket\).
The full product defect and the full comparison error then yield
\[
\begin{aligned}
y_b(e,e')
&\le\Pi(x_K,b_b)e+\Phi_{X,b}B_b\\
&\le(2^{5120}+2^{3072+3584})e
\le2^{6657}e
\le2^{-343}<\frac12.
\end{aligned}
\tag{34}
\]

Equations (29)--(34) verify every hypothesis of W30 Theorem 1 on the
specified original field domain. Its full Neumann inverse and normality
argument give
\[
\|X_K^{-1}\|
\le\frac{B_b}{1-y_b}\le2^{3585},
\qquad
\delta_b
\le\sqrt{1-\frac{(1-y_b)^2}{B_b^2}}
\le\sqrt{1-2^{-7170}}.
\]
This is (4). The proof sums every thermal lift with unit-modulus
transport factors, so it has no finite-volume dependence.

## 7. Evaluated finite-volume interface factors

This section concerns a finite thermal lattice \(\Lambda\).
Use the original anchored vectors of fine_coarse_overlap.md,
\(J_f=J(P_f)\), \(J_c\), and \(J(R)\). Its Majorana antiunitary
relations, the reality and coisometry of the original \(Q\), and the
chirality intertwining relations are exactly the unchanged inputs in
that source's (2.2)--(2.3). The full inverse and \(\delta_b<1\) are now
supplied by (3)--(4). Thus its algebraic Theorems F, O, S, and L apply
directly on the actual coarse-field domain (3). No old decimal value
of \(B_b\), no sampled-level maximum, and no additional condition
\(\eta'\le\eta_b\) is used.

Theorem O(O1) retains the entire complementary Fock factor:
\[
J_W=\Gamma_{Q^*}(J_c)\wedge J(R).
\]
Theorem F(F3) fixes the phase of the actual anchored overlap; it is
positive, not merely bounded in modulus. Theorems O(O2)--(O4) give
\[
\begin{aligned}
0<&\ 2^{-21510|\Lambda|}\\
\le&\
\left\langle
\Gamma_{Q^*}(J_c)\wedge J(R),\,J(P_f)
\right\rangle
=\langle J_W,J_f\rangle
=(\det X_K)^{1/2}
\le1,\\
-21510|\Lambda|\log2
\le&\ \log\langle J_W,J_f\rangle\le0.
\end{aligned}
\tag{35}
\]
Indeed, the one-particle dimension is exactly \(12|\Lambda|\),
and the least singular value in (4) is at least \(2^{-3585}\).
The full determinant and its positive square root therefore give
\[
(2^{-3585})^{12|\Lambda|/2}
=2^{-21510|\Lambda|},
\qquad 3585\cdot6=21510.
\tag{36}
\]

For the source's local logarithmic density, let
\(\operatorname{Log}X_K\) mean the principal matrix logarithm and
\(\operatorname{tr}_x\) the full twelve-dimensional spin-and-color
trace at site \(x\). Theorem L(L2) gives
\[
a_x
=\operatorname{Re}\operatorname{tr}_x
\left[\tfrac12\operatorname{Log}X_K\right](x,x),
\qquad
\sum_{x\in\Lambda}a_x=\log\langle J_W,J_f\rangle,
\]
\[
\boxed{\qquad -21510\log2\le a_x\le0.\qquad}
\tag{37}
\]
The lower bound is
\(-6\log\|X_K^{-1}\|\ge-6\cdot3585\log2\).

Finally retain the complete original source operator \(A\) and the two
original sourced operators of Theorem S(S3). Their estimates become
\[
\|\mathrm{coatG}_b\|,\ \|\mathrm{leftN}_b\|
\le2^{3585}\|A\|,
\qquad
\boxed{\quad \|A\|<2^{-3585}
\ \Longrightarrow\
\|\mathrm{coatG}_b\|<1,\quad\|\mathrm{leftN}_b\|<1.\quad}
\tag{38}
\]
The source's original cloth factor is the identity and hence a unit;
(38) supplies its original Hops condition. Both full determinant
factors in Theorem S(S1)--(S2),
\(\det(1+\mathrm{coatG}_b)\) and
\(\det(1+\mathrm{leftN}_b)\), remain. This is an evaluated norm domain
for those identities, not an integration over the physical sources.
The polymer hypotheses H1--H3 of Theorem P remain to be established.
No infinite-volume determinant or nonzero infinite-volume global Fock
overlap is asserted in (35).

## Scope

The new evaluated bounds are (1)--(4) and (35)--(38), including an explicit
numerical coarse-field threshold where W31 left its constants unevaluated.
They are conservative exact powers of two, not fits to Fourier samples.
They do not certify any old decimal table.

Condition (3) is imposed on the actual coarse field at the level being
used. A fine plaquette bound alone can grow under repeated blocking;
this proof does not claim that every configuration admitted by a fixed
fine cutoff meets (3) at every level. It also does not prove the
source-integrated polymer hypotheses, construct the critical Ward root,
or complete the interacting continuum hierarchy. No source-integrated
induction is asserted.
