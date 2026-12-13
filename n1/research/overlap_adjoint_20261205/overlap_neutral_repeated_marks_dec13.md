# Repeated mass marks control the neutral fourth response

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14, C15 and C18.
Input main **36ce74a7a737778b05084f694b233a6ea264ac56**.
Human operator Li Botao. Author: ChatGPT GPT-6 Astra Pro,
`/root/overlap_research`. This is internal AI research.

The exact source inputs are the [fourth-response theorem](overlap_fourth_response_dec13.md),
Git blob `4f7fa838ded65a7e19e92a4ebf1567b3e84b1313`; the
[coarse-index theorem](overlap_coarse_index_dec13.md), blob
`5403640295debda217cb7ebfa168356eec46a8d5`; the
[complete mass polynomial](spectral_mass.md), blob
`a810a09999f758d7e4cd4db668409fff03e6bf27`; and the
[original lifted reading](overlap_conditional_increments_dec13.md), blob
`a1c7d9dfc1d88bc553c9f32d2aa44aa825510781`.

## 1. An exact criterion on the original complete gauge integral

Keep the original field, positive Majorana exponent, gauge weight,
thermal seam and physical mass. Use the existing notation
`x=m^2`, `p_m`, `p_{2j}`, `z_j(y)`, `z(x)`, `P_{2j}`,
`h_j(f)`, `f_0` and `I` from the fourth-response theorem. In particular,
`y` consists of the first coarse gauge links and the original fine
frames. At `z_0>0` write `h_0=h_0(f_0)`. The reader is bounded at
the fixed cutoff. All integrals below use the original measure.

For every positive `x`, the complete quartet factorization gives

\[
 \boxed{\displaystyle
 \frac{(\partial_x p_{\sqrt x})^2}{p_{\sqrt x}}
 =\partial_x^2p_{\sqrt x}
 +\frac{p_{\sqrt x}}4\operatorname{Tr}\!
 \left[\left((1-D^\dagger D)
       [D^\dagger D+x(1-D^\dagger D)]^{-1}\right)^2\right].}
 \tag{1}
\]

Every matrix in (1) acts on the complete original field space.
There is no spectral restriction. To check the coefficient, retain the
full list of `3V` quartet values `v_i`, including zero and one, so that
`p_{sqrt x}=product_i(v_i+x(1-v_i))`. Logarithmic differentiation gives
`partial_x log p_{sqrt x}=sum_i(1-v_i)/(v_i+x(1-v_i))` and
`-partial_x^2 log p_{sqrt x}=sum_i(1-v_i)^2/(v_i+x(1-v_i))^2`.
Each quartet contributes four identical eigenvalues to the trace in
(1). These two equalities prove (1), including all exact kernels at
positive mass.

At an invertible field (1) at zero is precisely

\[
 \boxed{\displaystyle
 \frac{p_2^2}{p_0}
 =2p_4+\frac{p_0}4\operatorname{Tr}
             [( (D^\dagger D)^{-1}-1)^2].}
 \tag{2}
\]

The first term contains every pair of distinct mass marks. The trace
contains the repeated identical mark. In the complete quartet list its
value is

\[
 \sum_{i=1}^{3V}\frac{(1-v_i)^2}{v_i}
                         \prod_{j\ne i}v_j .
 \tag{3}
\]

Thus a single neutral quartet can leave an inverse pole. Two or more
vanishing quartets have a different behavior; discarding that
distinction loses the relevant source order.

The physical neutral integral satisfies the following complete bound:

\[
\begin{aligned}
 I\le{}&2\int_{\{z_0>0\}}dy\int_y
                     p_4|f_0-h_0|^2\\
 &+\frac14\liminf_{m\downarrow0}
     \int_{\{z_0>0\}}dy\int_y p_m|f_0-h_0|^2
       \operatorname{Tr}\!\left[
        \left((1-D^\dagger D)
        [D^\dagger D+m^2(1-D^\dagger D)]^{-1}\right)^2\right].
 \tag{4}
\end{aligned}
\]

Indeed, on each displayed fiber, Cauchy--Schwarz in the strictly
positive mass law gives

\[
 \frac{\left|\int_y\partial_xp_{\sqrt x}
                      (f_0-h_0)\right|^2}{z(x)}
 \le\int_y\frac{(\partial_xp_{\sqrt x})^2}
                        {p_{\sqrt x}}|f_0-h_0|^2.
 \tag{5}
\]

The left side tends to
`z_1^2 |h_1(f_0)-h_0(f_0)|^2/z_0`, with value zero if `z_1=0`.
Fatou's lemma therefore bounds `I` by the lower limit of the integrated
right side. Insert (1). The polynomial second derivative converges to
`2p_4`; at finite cutoff it is dominated by its value at `x=1` times
the bounded squared reader. This proves (4).

In particular, the first term of (4) is at most
`8 ||f_0||_infty^2 P_4`. For unit physical terminal rows the original
first-lift bound `||f_0||_infty<=156/b` makes this at most
`194688 P_4/b^2`. The second term retains the centered reader before
taking its absolute value. An upper bound on that term is the new
sufficient estimate for the existing fourth-response theorem. Its
normalization is still the original `P_0`; neither `P_4/P_0` nor this
repeated-mark integral is assigned a cutoff-independent bound here.

### Vacuum-null fields are included in (4)

There is no assertion that the fine `p_2` measure is absolutely
continuous with respect to the fine `p_0` measure inside a
`z_0>0` fiber. Equation (5) uses positive mass on every field and only
then takes a limit. The full trace term in (1), including its factor
`p_{sqrt x}/4`, has the following fieldwise limits:

| Fine kernel | Limit of the repeated-mark term |
|---|---|
| Dimension zero | The full expression (3). |
| Dimension four | `+infinity`; its leading coefficient is `p_2/x`. |
| Dimension eight | `2p_4`. |
| Dimension at least twelve | Zero. |

These statements follow directly by keeping every zero quartet factor
`x` in the same product. The fieldwise list is not an exchange of the
limit and gauge integration. The lower limit in (4) is required. The
separate charged and vacuum-null coarse fibers remain in the
polynomial coefficients `D_n` of the source fourth-response theorem.

## 2. A sharp complete-matrix test of the proposed cancellation

The following auxiliary matrix probability is a negative control for
an algebraic inference. It is not an SU(2) gauge realization or a
replacement for the original physical blocking map. It retains all
eight of its Grassmann coordinates and every source coefficient.

Use the literal November `gamma_4`, `chir`, `spinJ` and `C` on each
four-spin block. Their source is
[`Cliff.lean` at `986dd35e0c0c930b90b0cd5886fb066ff7126be0`](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Cliff.lean),
blob `aaea3fc5d8732937cb78b2bf3ab4575ca3fae30d`, declarations
`gammaOp`, `grading` and `spinJ`. The charge form is exactly
`C=-spinJ chir`, as in [the original measure](measure_and_chiral.md),
blob `1fd51842e3580d4434ec28a75565c891257b1d13`.

Let the shared coordinate have Lebesgue measure `0<y<1`. At each
`y` there are two hard endpoints with probability `1/2` each. The
complete eight-coordinate matrices at the two endpoints are

\[
 \begin{aligned}
 D\text{ at endpoint zero}
   &=\frac{y^2 1+y\gamma_4\,\mathrm{chir}}{1+y^2}\ \oplus\ 1,\\
 D\text{ at endpoint one}
   &=\frac{4y^2 1+2y\gamma_4\,\mathrm{chir}}{1+4y^2}
                  \ \oplus\ \frac{1+\gamma_4\,\mathrm{chir}}2.
 \end{aligned}
 \tag{6}
\]

Here the direct sums define the full field, not a subspace taken out
of another model. The donor Clifford relations give
`(gamma_4 chir)^dagger=-gamma_4 chir` and
`(gamma_4 chir)^2=-1`. Both complete matrices therefore satisfy

\[
 \begin{gathered}
 D+D^\dagger=2D^\dagger D,\qquad
 D^\dagger=\mathrm{chir}\,D\,\mathrm{chir},\qquad
 D\,\mathrm{spinJ}=\mathrm{spinJ}\,\overline D,\\
 D^TC=CD,\qquad
 \operatorname{Tr}[\mathrm{chir}(1-D)]=0,\qquad
 [\mathrm{chir}(2D-1)]^2=1.
 \end{gathered}
 \tag{7}
\]

Thus the complete Hermitian kernel `H=chir(2D-1)` has gap one, and
`D=(1+chir sign H)/2`. The two spin charge blocks have full Pfaffian
`Pf(C)=1`. At zero shared coordinate the kernel has dimension four,
with two modes of each chirality. At every `y>0` it is invertible.

The original positive-mass convention gives the exact full
Pfaffians at the endpoints:

\[
 \frac{y^2+m^2}{1+y^2},\qquad
 \frac{(4y^2+m^2)(1+m^2)}{2(1+4y^2)}.
 \tag{8}
\]

All coefficients are nonnegative and their sum is one at each
endpoint. Their full integrated values are

\[
 P_0=\frac{6-\pi-\arctan2}{8}>0,\qquad
 P_2=\frac{2+\pi}{8},\qquad P_4=\frac{\arctan2}{8},\qquad
 P_0+P_2+P_4=1.
 \tag{9}
\]

Take the complete lift `D_m+1`. For every real `m>=0` its inverse
has norm at most one. For complex `|m|<=1/2` it has norm at most two,
by `||(D+1)^(-1)||<=1` and `||1-D||<=1`. Thus this is a common
analytic disk, including the limiting neutral kernel.

Take the prescribed two-source reading of this full inverse with
the two fixed upper-spin rows in the second block and the original
`C^{-1}`. These rows define the observable; all eight integration
coordinates remain. The readings at the two endpoints are exactly

\[
 f_m=\frac12,\qquad f_m=\frac{3+m}{5+2m+m^2},
 \qquad f_0=\frac12,\ \frac35.
 \tag{10}
\]

For this fixed `f_0`, direct integration over the two hard endpoints
gives

\[
\begin{aligned}
 z_0&=\frac{3y^2(2y^2+1)}{2(y^2+1)(4y^2+1)},&
 z_1&=\frac{y^2+3}{4(y^2+1)},\\
 h_0&=\frac{32y^2+17}{30(2y^2+1)},&
 h_1&=\frac{3y^2+8}{5(y^2+3)}.
\end{aligned}
 \tag{11}
\]

Consequently the exact neutral integrand is

\[
 \boxed{\displaystyle
 \frac{z_1^2}{z_0}|h_1-h_0|^2
 =\frac{(y^2+1)(4y^2-3)^2(4y^2+1)}
              {21600y^2(2y^2+1)^3}.}
 \tag{12}
\]

Its product with `y^2` tends to `1/2400`. More directly, for
`0<y<=1/2`, (12) is at least `1/(18225 y^2)`, since
`(3-4y^2)^2>=4` and `(1+2y^2)^3<=27/8`. Hence `I=+infinity`.
This holds although the complete lifted inverse and all its mass
derivatives have the common analytic disk just proved.

The unnormalized conditional variance has an exact nonanalytic
response. With the fixed reading `f_0`, and `d_1` from the existing
variance completion,

\[
 \boxed{\displaystyle
 \lim_{m\to0}
 \frac{V(m^2;f_0)-V(0;f_0)-m^2\int d_1\,dy}{|m|^3}
       =-\frac{\pi}{2400\sqrt2}.}
 \tag{13}
\]

To verify the limiting coefficient, the completion loss is
`x^2 integral (a_1-z_1 h_0+x(a_2-z_2 h_0))^2/z(x) dy`.
At `y=0`, `a_1-z_1 h_0=-1/40`, while
`z_0/y^2` tends to `3/2` and `z_1` tends to `3/4`.
Set `y=sqrt(x) t` only in this ordinary scalar integration.
After division by `x^(3/2)`, the limiting integrand is
`1/[1200(2t^2+1)]`, whose integral over `0<t<infinity`
is `pi/(2400 sqrt(2))`. The bound
`z(x)>= (y^2+x)/4` and the bounded coefficients provide an
integrable multiple of `1/(1+t^2)`, justifying dominated convergence.
The remaining polynomial term is of degree two in `x` and its
second coefficient divided by `x^(3/2)` tends to zero. This proves
(13). For the moving reading in (10), the second endpoint obeys

\[
 f_m-f_0=-\frac{m(1+3m)}{5(5+2m+m^2)},\qquad
 \|f_m-f_0\|_\infty\le |m|/8\quad(|m|\le1/2,\ m\text{ real}).
\]

Use the original `D_0,D_1,D_2,D_3` from the fourth-response theorem
for this same moving reading. Its common analytic disk bounds the
remainder of the first term in the variance completion after those
four coefficients by a constant times `|m|^4`. The displayed uniform
reader difference leaves the rescaled loss limit and its integrable
majorant unchanged. Therefore the precise moving statement is

\[
 \lim_{m\to0}
 \frac{V(m^2;f_m)-D_0-mD_1-m^2D_2-m^3D_3}{|m|^3}
       =-\frac{\pi}{2400\sqrt2}.
\]

## 3. Complete fractional source bounds do not remove this pole

Let `I_J` denote every undivided ordered source coefficient of the
eight-coordinate Majorana polynomial in this auxiliary law, including
the empty and saturated coefficients. Since `||CD||<=1`, the
determinant identity for each skew principal minor gives `|I_J|<=1`.
There are `128` even coordinate subsets. On both endpoints
`p_0>=2y^2/5`. Thus the entire exterior coefficient sum satisfies

\[
 \int p_0\left(\frac{\sum_{J\ {\rm even}}|I_J|}{p_0}\right)^{6/5}
 \le 128^{6/5}\left(\frac52\right)^{1/5}
                    \int_0^1 y^{-2/5}\,dy
 =\frac53\,128^{6/5}\left(\frac52\right)^{1/5}<\infty .
 \tag{14}
\]

This tests the complete source vector, not one selected minor. The
undivided coefficients also keep their values at `y=0`. Dividing by
the same positive `P_0` gives the corresponding normalized bound.
Equations (12)--(14) show that a complete fractional source moment,
the overlap circle, zero index, a gapped Hermitian kernel and a
uniform full-lift inverse do not by themselves imply the missing
fourth-response estimate.

The actual gauge problem is still (4), with its genuine shared
coordinates and gauge measure. Additional gauge averaging or a
quantitative opening estimate may bound its repeated-mark term.
The auxiliary one-dimensional singularity above does not assert a
divergence in that physical measure. No score or gate changes.

The [exact checker](check_overlap_neutral_repeated_marks_dec13.py)
tests (1), every kernel multiplicity in the displayed range, the
literal spin identities, full Pfaffians, the actual lifted reading,
and independent rational-series identities for (11)--(13).

Signed: ChatGPT GPT-6 Astra Pro, `/root/overlap_research`, under Li Botao.
