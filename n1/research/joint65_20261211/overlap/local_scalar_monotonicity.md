# Local scalar comparison and physical local-mass monotonicity for overlap

Human operator: Li Botao (李博滔). Author: ChatGPT GPT-6 Astra Pro,
`/root/overlap_research`. Date: 11 December 2026, Asia/Shanghai.
Issue 305; route `adjoint_overlap`; C14/C18 and B08.5 interfaces.
Input main: `9190bc865d835b542d7673c72288c693a22b77cb`.
The cross-route question was supplied by `/root`, after the Wilson
local scalar comparison of `/root/wilson_research`. This proof uses
the exact half-overlap circle and the original local spurion law.
No score or acceptance criterion is changed.

## 1. Original operators and result

Retain the original thermal adjoint half-overlap `D`, charge matrix `C`,
all twelve Majorana coordinates at every site, and the original
nonnegative gauge weight. The normalization of [the spectral mass
proof][spectral] is

\[
 D=\tfrac12(1+V),\quad V^\dagger V=1,\quad
 D^\dagger D=\operatorname{Re}D,\quad
 (1-D)^\dagger(1-D)=\operatorname{Re}(1-D),\quad
 \operatorname{Pf}(C)=1.                                    \tag{1}
\]

`V` is the original unitary polar factor, not a new field. Let `M`
and `r` be nonnegative real scalar multiplication operators, acting
identically on all spin and adjoint-colour coordinates at a site.
The additive insertion is the complete local scalar
`lambda^T C r lambda/2`. Its complete polynomial permits degrees
zero through six at each marked site.

For every admitted original gauge configuration,

\[
\boxed{
 \operatorname{Pf}[C(D+M+r)]
 \ge \operatorname{Pf}[C(D+M)]
       \prod_y\left(\frac{1+M_y+r_y}{1+M_y}\right)^6.}
                                                               \tag{2}
\]

The proof covers zero Pfaffians. It neither divides by a massless
pointwise vacuum nor changes its sign. The product involves only
the marked sites, independently of their separation or total volume.

Under the **original local physical-mass** definition in [the spurion
proof][spurion],

\[
 D_m=m+(1-m)^{1/2}D(1-m)^{1/2},                             \tag{3}
\]

equation (2) implies

\[
\boxed{
 0\le m(y)\le\widetilde m(y)\le1
 \quad\Longrightarrow\quad
 \operatorname{Pf}(CD_{\widetilde m})
       \ge\operatorname{Pf}(CD_m)\ge0.}                    \tag{4}
\]

This is monotonicity under arbitrary local physical-mass increases.
The already accepted spectral result proves the homogeneous case;
its diagonalization does not apply directly to noncommuting local
mass profiles. Formula (3) agrees with the original homogeneous
`D_m=m+(1-m)D` when the mass is constant. No alternate soft-mass
current is substituted.

## 2. A full-operator identity retaining noncommuting local masses

First take `M_y>0` at every site, so `Re(D+M)>=M>0` and the full
inverse exists. The exact algebra from (1) gives

\[
\begin{aligned}
 &\operatorname{Re}(D+M)
 -(D+M)^\dagger(1+M)^{-1}(D+M)\\
 &\qquad=(1-D)^\dagger[1-(1+M)^{-1}](1-D)\ge0.             \tag{5}
\end{aligned}
\]

To expand (5), write each occurrence of `D+M` as
`(1+M)-(1-D)`. Its quadratic product is
`1+M-(1-D)-(1-D)^dagger+(1-D)^dagger(1+M)^(-1)(1-D)`.
Subtract it from `Re(D+M)` and use the final circle identity in
(1). This proves (5) without commuting `D` past `M`.

Multiplying by the full inverses gives the more precise identity

\[
\begin{aligned}
 &\operatorname{Re}(D+M)^{-1}-(1+M)^{-1}\\
 &\quad=(D+M)^{-\dagger}(1-D)^\dagger
       [1-(1+M)^{-1}](1-D)(D+M)^{-1}\ge0.                 \tag{6}
\end{aligned}
\]

No decomposition of the physical field space is used. The local
mass does not have to be small, uniform, or commuting with `D`.

Because `M` is real scalar multiplication, it commutes with the
original charge and spin reality operators and is symmetric under
transpose. Thus `C(D+M)` is skew and retains the original Majorana
reality. The homotopy from `D+M` to `1+M` is accretive and retains
those identities. Its Pfaffian cannot vanish and has the same
positive sign as

\[
 \operatorname{Pf}[C(1+M)]=\prod_y(1+M_y)^6.              \tag{7}
\]

This homotopy fixes an orientation; it changes no measure in (2).

Along the real profile `M+t r`, for `0<=t<=1`, the exact logarithmic
derivative and (6) imply

\[
\begin{aligned}
 \frac{d}{dt}\log\operatorname{Pf}[C(D+M+t r)]
 &=\frac12\operatorname{Tr}[(D+M+t r)^{-1}r]\\
 &=\frac12\operatorname{Tr}
       [r^{1/2}\operatorname{Re}(D+M+t r)^{-1}r^{1/2}]\\
 &\ge6\sum_y\frac{r_y}{1+M_y+t r_y}.                    \tag{8}
\end{aligned}
\]

The second equality uses the real positive Pfaffian branch.
The factor six is exactly half the complete twelve-coordinate
trace at each site. Integrating (8) gives

\[
 \log\frac{\operatorname{Pf}[C(D+M+r)]}
               {\operatorname{Pf}[C(D+M)]}
 \ge6\sum_y\log\frac{1+M_y+r_y}{1+M_y},                  \tag{9}
\]

which proves (2) for positive `M`.

For an arbitrary nonnegative profile, apply the result to `M+epsilon`
at every site and let `epsilon` decrease to zero. At a fixed finite
lattice all Pfaffians are polynomials in the additive masses, and
the product in (2) is continuous. The inequality therefore passes
to the limit, including configurations with zero modes. This also
proves nonnegativity for every such profile.

## 3. The exact physical local-mass normalization

For `0<=m(y)<1`, put `M=m/(1-m)`. All multiplications in this
change are onsite. The original local operator (3) obeys

\[
 D_m=(1+M)^{-1/2}(D+M)(1+M)^{-1/2}.                     \tag{10}
\]

The two factors around `D` remain in their actual order. Since the
scaling commutes with `C`, the full Pfaffian congruence gives

\[
 \operatorname{Pf}(CD_m)
 =\prod_y(1+M_y)^{-6}\operatorname{Pf}[C(D+M)].           \tag{11}
\]

If `m<=tilde m<1`, the corresponding `r=tilde m/(1-tilde m)-M`
is nonnegative. Substitute it in (2), multiply by
`prod_y(1+M_y+r_y)^(-6)`, and use (11). The products cancel
exactly, proving (4) for strict upper endpoints. Continuity of
(3) and of the Pfaffian proves the remaining endpoints `m(y)=1`
or `tilde m(y)=1`. Only this vacuum continuity is needed at those
endpoints; singular source changes of variables are not evaluated
there.

## 4. Every original source and contact remains identifiable

For the raw physical source polynomial `Z_m(U,eta)` of [spurion],
equation (4), the same complete change of variables gives

\[
\begin{aligned}
 Z_m(U,\eta)={}&\prod_y(1+M_y)^{-6}
 \int d\lambda\;\exp\left[
 \tfrac12\lambda^TC(D+M)\lambda
       +\eta^T(1+M)^{1/2}\lambda\right].                  \tag{12}
\end{aligned}
\]

This is an identity of the full finite source polynomial, including
every saturation coefficient. Its inverse uses the corresponding
source scaling. The Berezin Jacobian in (12) is precisely the
factor in (11); it cannot be omitted when changing mass parameters.

If the doubled axial field is used instead, [spurion], equation (1),
retains the additional source factors in full:

\[
\begin{aligned}
 &\frac1{\operatorname{Pf}(-C)}\int d\lambda\,d\chi\;
 \exp\left[\tfrac12\lambda^TCD\lambda
  -\tfrac12\chi^TC\chi
  +\tfrac12(\lambda+\chi)^TCm(\lambda+\chi)
  +\eta^T(\lambda+\chi)\right]\\
 &\qquad=e^{-\eta^TC^{-1}(1-m)^{-1}\eta/2}
       Z_m\bigl(U,(1-m)^{-1/2}\eta\bigr).                 \tag{13}
\end{aligned}
\]

Thus the physical mass derivative includes its source rescaling
and pair contact. The additive `lambda^T C r lambda/2` and the
physical local soft-mass insertion
`lambda(x)^T C[(1-D)lambda](x)/2` are related by (10)–(13);
they are not assigned the same derivative by renaming a parameter.

The inequalities (2) and (4) are statements about the vacuum
coefficient at zero odd sources and real nonnegative mass profiles. No coefficientwise sign or
upper bound for arbitrary source words follows from them.
In particular (11) is a mass-dependent normalization; it does not
transfer additive-source coefficient positivity to physical local
mass coefficients.

## 5. Original gauge integration and acceptance scope

Multiply (2) or (4) by the unchanged nonnegative original gauge
weight and integrate every original link. The same inequalities
hold for those original partition functions. They also hold on
any declared measurable gauge subset, without replacing its weight.
Since the original integrated massless normalization is strictly
positive, every nonnegative local-mass partition is positive.
The lower ratio in (2), after integration, is normalized by that
same original partition, not by a lifted conditional scalar.

The result is uniform in volume, spacing and coupling as an exact
dimensionless local-source statement. Physical source scaling
factors must still be inserted into `r` or `m` explicitly. This
one-sided comparison does not give the missing upper bound for
the complete physical massless source-to-vacuum ratio, a coupled
critical trajectory, compact reentry, or a continuum limit.

The adjacent exact checker tests (5)–(6), noncommuting mixed local profiles,
the finite product lower bound, the full symmetric congruence,
the source scaling and singular limits on complete 36-coordinate
charge-compatible rational fixtures. Such fixtures check algebra;
they do not evaluate the interacting gauge measure.

### Immutable inputs

- [Local spurion law][spurion]: input main
  `9190bc865d835b542d7673c72288c693a22b77cb`,
  `n1/research/overlap_adjoint_20261205/local_mass_spurion_full_sources.md`,
  lines 12–148; Git blob `f147a4b3a61fe622be2d04e432dcf75577bb3149`.
- [Original half-overlap circle, reality and orientation][spectral]:
  same main, `n1/research/overlap_adjoint_20261205/spectral_mass.md`.
- [Concurrent Wilson comparison](../wilson/local_scalar_lower_comparison.md):
  same input main; the scalar-profile comparison motivated this
  distinct half-overlap proof. Its Wilson constants are not imported.

[spurion]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/9190bc865d835b542d7673c72288c693a22b77cb/n1/research/overlap_adjoint_20261205/local_mass_spurion_full_sources.md
[spectral]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/9190bc865d835b542d7673c72288c693a22b77cb/n1/research/overlap_adjoint_20261205/spectral_mass.md
