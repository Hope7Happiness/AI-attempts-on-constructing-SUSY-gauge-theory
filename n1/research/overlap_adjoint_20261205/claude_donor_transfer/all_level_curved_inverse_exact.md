# Independent verification of the all-level curved-field threshold

Issue #305; task `overlap-adjoint-20261205`; route `adjoint_overlap`.
Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
`/root/overlap_review`. This note combines the exact free inverse theorem
with the separate analytic regularity proof by `/root/wilson_research`.
The derivative argument and the kernel estimates below require distinct
internal AI review. No numerical threshold or score change is asserted.
The qualitative conclusion was already proved in Claude W31's
`along_levels_uniform.md`, Theorems U and T. This note gives an independent
alternative derivation using real-momentum derivatives and the new
explicit free inverse bound; it does not claim a new qualitative closure.

All original physical spin, color, source, and thermal coordinates are
retained. A cell Fourier transform groups the 81 fine sites of each
ternary cell into one 324-dimensional spin-and-site matrix; it is an
invertible change of coordinates on the complete operator.

## Exact inputs and statement

The original notes are pinned to
`lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory`
at `0ae32e7b874cee486488de96dfae989af05de275`. Paths are relative to
`n1/research/overlap_adjoint_20261205/claude_donor_transfer/`.

| Source | Git blob | Input |
|---|---|---|
| `along_all_levels.md` | `286938a502708f993d20dc648602611a379edec5` | Exact kernels, product-defect formula, and Theorem 1 |
| `along_uniform_inverse.md` | `900ef23135345377b4113db0e0e2e1c3406ad1e8` | Complete cell Fourier transform and inverse kernel |
| `blocked_involution_vs_art.md` | `001cd742782f0429eda6f318cafb94013f284053` | D2.1 and L2.1–L2.6, including the full product defect |
| `along_levels_uniform.md` | `3d893c5f06cc0274f81a954093c9cb7c2a6fd40c` | Original W31 Theorems U/T and analytic proof in §§2–6; no numerical strip certificate is required there |
| `all_level_free_gap_exact.md` | New companion proof | Every free inverse has norm at most \(702027/256\) |
| `all_level_free_second_moments_exact.md` | New companion proof | The original complete free symbols \(c_b\) have uniformly bounded derivatives through order five |

The last regularity statement concerns every
\(b\in\{1,3,9,\ldots\}\cup\{\infty\}\), including the removable
zero-momentum value. It is an analytic statement, independent of the old
numerical strip certificate.

Under these proved companion inputs, there is an exact positive real
number \(\eta_{**}\), independent of the blocking level and volume, such
that the original \(X_K(V)\) is invertible whenever
\(\eta_b\le\eta_{**}\). The conclusion holds on every thermal finite
torus in `along_all_levels.md` §0 and on \(\mathbb Z^4\), with the same
constant. Moreover,

\[
\sup_{b,\,\eta_b\le\eta_{**}}\|X_K(V)^{-1}\|
\le2\sup_b\llbracket b_b\rrbracket<\infty,
\tag{1}
\]

\[
\sup_{b,\,\eta_b\le\eta_{**}}\delta_b(V)
\le\sqrt{1-\frac1{4(\sup_b\llbracket b_b\rrbracket)^2}}<1.
\tag{2}
\]

Here \(b_b\) and \(\llbracket\cdot\rrbracket\) are exactly the original
inverse kernel and Schur kernel norm; they are not new fitted constants.
This note proves that the suprema are finite. It does not identify them
with the maxima over five sampled levels in the original tables.

## 1. Regularity of the complete cell symbol

Use the original cell offsets \(o,o'\in\{-1,0,1\}^4\), momentum
\(k\in[-\pi,\pi]^4\), aliases \(p_l=(k+2\pi l)/3\), and all
\(l\in\{0,1,2\}^4\). The original cell symbol of the inverse has blocks

\[
\frac1{81}\sum_{l,l'}
e^{ip_l\cdot(\mathbb1+o)}
(\widehat X_K(k)^{-1})_{ll'}
e^{-ip_{l'}\cdot(\mathbb1+o')}.
\tag{3}
\]

The same unitary transform acts on \(\widehat X_K\). Its matrix entries
are \(9^{-1}e^{ip_l\cdot(\mathbb1+o)}\); Fourier orthogonality gives
unitarity on the real momentum torus. All its derivatives of any fixed
order have a finite bound independent of \(b\). The apparently shifted
alias labels at opposite faces of the momentum cube are permuted in the
complete sum (3), so the cell symbol is periodic.

The original identities are

\[
s_b=E_b,\qquad
w_b=B^\dagger\mathfrak E_{3b}B
+\chi(\delta_0-B^\dagger B),\qquad
x_K=\tfrac12(\delta_0+w_b s_b).
\tag{4}
\]

Here the products have exactly the offset-dependent convolution in
D2.1, and \(B\) is the original finite-range ternary kernel.
The analytic companion theorem gives uniform derivatives through order
five for \(c_b\) and \(c_{3b}\). Finite alias sums, (4), and the finite
matrix Fourier transform therefore give uniform derivatives through
order five for the complete periodic cell symbol of \(x_K\).

The free-gap theorem gives the pointwise inverse bound \(702027/256\)
for this symbol, since (3) uses a unitary transform. This includes the
continuous values at all poles of the auxiliary variables in the
unregularized formula.

## 2. All derivatives of the inverse through order five

In the following derivative identity, \(\alpha\) denotes four
nonnegative integers specifying momentum derivatives;
\(|\alpha|\) is their sum, and \(\alpha!\) is their factorial product.
The symbol and its inverse are in the periodic cell coordinates of (3).
For \(1\le|\alpha|\le5\), differentiating
\(\widehat X_K\widehat b_b=1\) gives the complete identity

\[
\partial^\alpha\widehat b_b
=\sum_{m=1}^{|\alpha|}(-1)^m
\sum_{\substack{\alpha_1+\cdots+\alpha_m=\alpha\\|\alpha_j|\ge1}}
\frac{\alpha!}{\alpha_1!\cdots\alpha_m!}
\widehat b_b(\partial^{\alpha_1}\widehat X_K)\widehat b_b
\cdots(\partial^{\alpha_m}\widehat X_K)\widehat b_b.
\tag{5}
\]

The order of the matrix factors is fixed as written; no commutativity is
used. The case \(|\alpha|=1\) follows by differentiating the inverse
identity once. Differentiating that identity and collecting the ordered
compositions of the derivative index proves (5) by induction.
Consequently,

\[
\sup_{b,k}\|\partial^\alpha\widehat b_b(k)\|
\le
\sum_{m=1}^{|\alpha|}
\left(\frac{702027}{256}\right)^{m+1}
\sum_{\substack{\alpha_1+\cdots+\alpha_m=\alpha\\|\alpha_j|\ge1}}
\frac{\alpha!}{\alpha_1!\cdots\alpha_m!}
\prod_{j=1}^m
\sup_{b,k}\|\partial^{\alpha_j}\widehat X_K(k)\|<\infty.
\tag{6}
\]

Every sum is finite and every factor is bounded by section 1. For
\(|\alpha|=0\), the companion free-gap bound applies directly. This
argument supplies the inverse regularity without an abstract inverse
theorem or a numerical complex strip.

## 3. Weighted kernel moments, with the original lattice distances

For a periodic matrix symbol, Parseval and Cauchy–Schwarz give the exact
weighted estimate below. The subscript \(\mathrm F\) denotes the
Frobenius matrix norm, the square root of the trace of the matrix times
its adjoint. If \(k(o,o';Y)\) denotes its complete cell Fourier
coefficient, the whole cell matrix has blocks indexed by \(o,o'\).

First,

\[
\sum_{Y\in\mathbb Z^4}(1+|Y|^2)^{-3}\le121,
\qquad (1+|Y|_1)^2\le5(1+|Y|^2).
\tag{7}
\]

For completeness, for integer \(n\ge1\), the shell \(|Y|_\infty=n\)
contains \((2n+1)^4-(2n-1)^4=64n^3+16n\) points. Thus the first sum
is at most

\[
1+\sum_{n=1}^\infty\frac{64n^3+16n}{(1+n^2)^3}
\le1+80\sum_{n=1}^\infty n^{-3}
\le1+80\left(1+\int_1^\infty t^{-3}\,dt\right)=121.
\]

The second inequality in (7) follows from \(|Y|_1\le2|Y|\) and
\((1+2|Y|)^2\le5(1+|Y|^2)\). Accordingly,

\[
\begin{aligned}
&\sum_Y(1+|Y|_1)^2\|k(Y)\|_{\mathrm F}\\
&\quad\le55\left[
\sum_{|\alpha|\le5}
\frac{5!}{(5-|\alpha|)!\,\alpha!}
\int_{[-\pi,\pi]^4}
\|\partial^\alpha\widehat k(k)\|_{\mathrm F}^2
\frac{d^4k}{(2\pi)^4}
\right]^{1/2}.
\end{aligned}
\tag{8}
\]

Indeed, the squared Cauchy–Schwarz factor is the first sum in (7),
and the other factor is
\(\sum_Y(1+|Y|^2)^5\|k(Y)\|_{\mathrm F}^2\).
Expanding this polynomial and applying Parseval yields exactly (8).
All matrices here have the fixed dimension 324, so
\(\|\cdot\|_{\mathrm F}\le18\|\cdot\|\). Equation (6) thus proves a
uniform bound on (8) for \(b_b\). The same argument applies to
\(x_K,w_b,s_b\).

To return to the original fine displacement, use

\[
z=3Y+o'-o,\qquad
(1+|z|_1)^2
\le(9+3|Y|_1)^2\le81(1+|Y|_1)^2.
\tag{9}
\]

For each fixed row offset there are 81 column offsets, and each block
norm is at most the Frobenius norm of its complete cell matrix.
Therefore each original weighted row sum and each original weighted
column sum is at most 6561 times the left side of (8). In particular,

\[
\sup_b\sup_x\sum_z(1+|z|_1)^2\|(b_b)_x(z)\|<\infty,
\qquad
\sup_b\sup_y\sum_{x+z=y}(1+|z|_1)^2\|(b_b)_x(z)\|<\infty.
\tag{10}
\]

The same two conclusions hold for \(x_K,w_b,s_b\), and for the
finite-range \(B\). The coarse embedding
\(\mathfrak E_{3b}\) also satisfies them, since its nonzero displacement
is \(3Z\), with
\((1+|3Z|_1)^2\le9(1+|Z|_1)^2\).

## 4. Every product-defect constant is uniformly finite

The exact defect factor of `blocked_involution_vs_art.md` L2.3 is

\[
X(z_1,z_2)=\tfrac12\min(\sigma_2(z_1),\sigma_2(z_2))
+\tfrac12\sum_{\mu\ne\nu}|z_{1\mu}|\,|z_{2\nu}|,
\qquad
\sigma_2(z)=\sum_{\mu<\nu}|z_\mu|\,|z_\nu|.
\]

Since \(\sigma_2(z)\le|z|_1^2/2\) and
\(\min(|z_1|_1^2,|z_2|_1^2)\le|z_1|_1|z_2|_1\), its complete
value satisfies the stronger first-moment estimate

\[
0\le X(z_1,z_2)
\le\frac34|z_1|_1|z_2|_1
\le\frac34(1+|z_1|_1)^2(1+|z_2|_1)^2.
\tag{11}
\]

No term of the product defect is omitted in this bound. Substitution in
the definition of \(\Pi(k,l)\) gives

\[
\begin{aligned}
\Pi(k,l)\le\frac34\bigg[&
\left(\sup_x\sum_z(1+|z|_1)^2\|k_x(z)\|\right)
\left(\sup_x\sum_z(1+|z|_1)^2\|l_x(z)\|\right)\\
&\left(\sup_y\sum_{x+z=y}(1+|z|_1)^2\|k_x(z)\|\right)
\left(\sup_y\sum_{x+z=y}(1+|z|_1)^2\|l_x(z)\|\right)
\bigg]^{1/2}.
\end{aligned}
\tag{12}
\]

The weighted convolution estimate follows directly from

\[
(1+|z_1+z_2|_1)^2
\le(1+|z_1|_1)^2(1+|z_2|_1)^2.
\tag{13}
\]

The weighted row bound for a product is at most the product of its two
weighted row bounds; the column version is identical. Adjoint kernels
exchange the row and column bounds. Thus (10)–(13) give uniform finite
values for every required original constant:

\[
\begin{gathered}
\llbracket b_b\rrbracket,\quad
\llbracket b_b^\dagger b_b\rrbracket,\quad
\llbracket(b_b^\dagger b_b)^2\rrbracket,\quad
\Pi(x_K,b_b),\quad\Pi(w_b,s_b),\\
\Pi(b_b^\dagger,b_b),\quad
\Pi(b_b^\dagger b_b,b_b^\dagger b_b),\quad
\Pi(B^\dagger,\mathfrak E_{3b}),\quad
\Pi(B^\dagger\mathfrak E_{3b},B).
\end{gathered}
\tag{14}
\]

These are finiteness and uniformity statements for the full infinite
lattice kernels. They do not certify any decimal entry in the previous
finite Fourier tables.

## 5. The special initial-level sign estimate has a finite constant

The initial level retains the original \(\varepsilon_1=\operatorname{sgn}H\).
The exact free symbol \(h\) in D2.1 satisfies \(h^2\ge1\).
For the original resolvent \(r_y=(h-iy)^{-1}\), real \(|y|\le22\),
the pointwise resolvent norm is at most one. Its momentum derivatives
through order five are uniformly bounded on this compact interval by
the same derivative identity as (5), since \(h\) is a finite Fourier
polynomial. Equation (8) therefore gives a uniform finite first kernel
moment on \(|y|\le22\).

For \(|y|\ge22\), the original finite kernel has
\(\sum_z\|h(z)\|=11\) and
\(\sum_z|z|_1\|h(z)\|=8\). Its absolutely convergent Neumann series
gives

\[
\sum_z|z|_1\|r_y(z)\|
\le\frac8{y^2(1-11/|y|)^2},\qquad
\sigma_y\le3\sum_z|z|_1\|r_y(z)\|
\le\frac{96}{y^2}.
\tag{15}
\]

Consequently the original constant in L2.6 is finite:

\[
\Sigma_s=\frac1\pi\int_{\mathbb R}
\frac{\sigma_y}{\sqrt{1+y^2}}\,dy<\infty,
\qquad
\frac1\pi\int_{|y|\ge22}\frac{\sigma_y}{\sqrt{1+y^2}}\,dy
\le\frac{24}{121\pi}.
\tag{16}
\]

Thus the initial-level estimate
\(\Phi_{\varepsilon,1}(e)=\Sigma_s e/\sqrt{1-30e}\) tends to zero
as \(e\) decreases to zero. No sampled value of \(\Sigma_s\) is used.

## 6. The same positive threshold works at every level

For every level, \(s_b*s_b=\delta_0\) by the exact free involution
identity. The complete product-defect estimate therefore also gives

\[
\|\mathrm{art}_b(V)^2-1\|\le e\,\Pi(s_b,s_b),\qquad
\sup_b\Pi(s_b,s_b)<\infty.
\]

This supplies a direct uniform small-field condition using only the
first-moment part of (11); when the right side is at most one half, the
sign correction is bounded by
\(\varphi(e\Pi(s_b,s_b))\). To apply the source's Theorem 1 with its
notation literally unchanged, its original polynomial condition also
follows: the analytic companion theorem gives uniform second moments of the
original \(E_b\), so \(K_1(b)\) and \(M_2(b)\) in
\(\rho_b(e)=K_1(b)e+M_2(b)^2e^2/4\) have finite suprema. Hence

\[
\sup_b\rho_b(e)\longrightarrow0,\qquad
\sup_b\rho_{3b}(9e)\longrightarrow0
\quad\text{as }e\downarrow0.
\tag{17}
\]

Use the exact coarse curvature inequality \(e'\le9e\) from
`along_all_levels.md` (3.4). Its (3.3)–(3.7), together with (12), (14),
and (16), imply

\[
\sup_b\Phi_{\varepsilon,b}(e)\longrightarrow0,
\quad
\sup_b\Phi_{W,b}(e,9e)\longrightarrow0,
\quad
\sup_b\Phi_{X,b}(e,9e)\longrightarrow0.
\tag{18}
\]

All limits are uniform in \(b\), because those expressions contain
only finitely many sums, products, and square roots of the nonnegative
constants just bounded uniformly. Their square roots have strictly
positive limiting arguments. In the source's inverse construction take
the already permitted choice \(B_b(e)=B_1=\llbracket b_b\rrbracket\).
Then

\[
\sup_b y_b(e,9e)
\le e\sup_b\Pi(x_K,b_b)
+\sup_b\Phi_{X,b}(e,9e)\sup_b\llbracket b_b\rrbracket
\longrightarrow0.
\tag{19}
\]

There is therefore a common \(e_{**}>0\) such that

\[
\begin{gathered}
e_{**}\le g(1/120),\qquad
\sup_{b\ge3}\rho_b(e_{**})\le\tfrac12,\qquad
\sup_b\rho_{3b}(9e_{**})\le\tfrac12,\\
\sup_b y_b(e_{**},9e_{**})\le\tfrac12.
\end{gathered}
\tag{20}
\]

Define the original field threshold by the exact inverse of
\(g(\eta)=\eta\sqrt{4-\eta^2}\):

\[
\eta_{**}=g^{-1}(e_{**})
=\sqrt{2-\sqrt{4-e_{**}^2}}>0.
\tag{21}
\]

Equations (20) are precisely the hypotheses of the original Theorem 1
at every level. Its full Neumann inverse and normality argument give
(1)–(2) and the original `Along` identities. The Schur estimates sum
over every lift on finite tori; thermal transport factors have norm one.
The bounds therefore have no volume dependence, and flat backgrounds
with arbitrary holonomy remain included.

## Scope

This independently verifies a positive common curved-field neighborhood
and uniformly finite free inverse kernel budgets. Those conclusions were
already established by `along_levels_uniform.md`, which supplied the
qualitative continuation left open in the earlier `along_all_levels.md`.
It does not evaluate the new common threshold numerically, certify the
old decimal tables, prove a uniform complex strip, prove the polymer
hypotheses H1–H3, or complete the physical source-integrated C15 step.
The complete original Majorana field and all source components remain.
