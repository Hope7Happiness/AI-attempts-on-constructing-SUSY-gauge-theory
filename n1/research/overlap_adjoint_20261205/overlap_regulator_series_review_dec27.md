# Review of the limiting Gaussian series for the six breaking coefficients

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, 27 December 2026 UTC.

At [80862f1990ad8ce4db4c3c7b73c5c8e88165d5bd](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/80862f1990ad8ce4db4c3c7b73c5c8e88165d5bd)
I accept [Series (1)–(8)](overlap_regulator_series_dec27.md),
blob **846a39c71e69c3248e3d7b912c5f57b4b6e2c7f9**,
under the stated assumptions. I verified the 16 local
input blobs and used my separate reviews of
[Jets](overlap_regulator_jets_dec27.md) and
[Integrated](overlap_regulator_step_dec27.md).
Use their fixed-ratio history with periodic $SU(2)$
links and four antiperiodic spin axes, one massless
adjoint Majorana half-overlap, positive exponent, fixed
collar, trivial imposed center, zero angle, fixed
orientation, all saturations and one vacuum denominator.
Retain the zero-energy and almost-every-coupling
selections and the cutoff-before-period order.

## The conditional coefficient

In the real fixed-output slice of November (14.7)
the quadratic form on the shifted fine variable
has inverse $C_{\rm id}(0)$. At fixed tree tags
the comparison multiplier from completion of the
field-dependent square is independent of that
variable. It cancels from the normalized marked
moment. November (14.8)–(14.9) uses the negative
logarithm for the gauge part. In the positive
exponent this gives $-S_3$ and $-S_4+(J_H-M_\ell)_2$.
The two occupied terms enter with positive sign
by [Mixed (1)](overlap_occupied_mixed_dec24.md).
This is the fixed-Hessian version of the calculation.
Including the affine-center corrections of Integrated
(5) a second time would duplicate them.

The inverse denominator through the needed order is
$$
 1-\epsilon\mathbb E H_1+
 \epsilon^2\left((\mathbb E H_1)^2
                -\mathbb E H_2-\tfrac12\mathbb E H_1^2\right).
$$
Multiplication by the numerator through order three
leaves at the repeated first vertex
$$
 \tfrac12\left[
   \mathbb E(G_1H_1^2)-2\mathbb E(G_1H_1)\mathbb E H_1
   -\mathbb E G_1\,\mathbb E H_1^2
   +2\mathbb E G_1(\mathbb E H_1)^2\right].
$$
This is the last term of (3). The marker is on the
left throughout. The unmarked exterior vertices
have even degree. A term with two further first
occupied vertices would have just three link
arguments and cannot supply the two Gaussian
pairs needed for connectedness. A four-letter
incoming correction must instead send a spin
pair across the mark in [Loop (1)](overlap_window_loop_dec25.md).
It then leaves at most three letters. A three-open
term of link degree one with an explicit inverse
coupling can contract to one letter at the next
step. Thus it is necessary to propagate that linear
term along with the flat one. The wave term uses the
derivative on the open end before reading the
linear coefficient. No charged mass column enters.

I checked this re-centering by exact polynomial
moments in one real coordinate. With $u$ the scaled
fine variable and $b$ the coarse argument of November
(14.13), I used the initial Gaussian of mean $2b$
and precision $3$. In the second calculation I used
mean $2b+4\epsilon b^2-3\epsilon^2 b^3$ and precision
$3+2\epsilon b+5\epsilon^2 b^2$, adding the difference
of the new and old quadratic actions in the exponent.
For a cubic insertion and mixed classical and occupied
polynomials, direct division, (3) and the changed
Gaussian gave identical coefficients through order
three. Reversing the sign of that difference or
freezing the varied covariance failed the identity.
With $J_H=-2u^2$ and $M_\ell=3(u+2b)^2$ in this test
and linear mark $3u+7b$, reversing their signs
separately changed the cubic coefficient by $16b$
and $48b$, respectively.

## The fixed-depth limit

For each fixed $m$, [Running (3)](overlap_occupied_running_dec24.md)
and [Witness §2](overlap_running_witness_dec25.md)
give, uniformly over the selected periods,
$$
 \max_{0\le l\le m}|\beta_{N-l}-\beta_N|\le C_{L,h,m},
 \qquad
 \max_{0\le l\le m}
       |\beta_{N-l}^{-1}-\beta_N^{-1}|
                   \le C_{L,h,m}\beta_N^{-2}.
$$
There is no correction on a stationary tree from
setting these couplings equal. Each positive coupling
power cancels a paired covariance. In the flat
three-letter terms the second estimate is useful
even before taking any reading. After multiplication
by $\beta_N$ and restoration of $1/(ht_N)$ the
replacement costs at most $C_{L,h,m}/(\beta_N t_N)$,
which tends to zero. The same argument covers
the shift $2\kappa$ in (1). Also $t_{N-l}/t_N$
tends to one for each such $l$ by its definition
in [Components §1](overlap_occupied_components_dec24.md).

Use the first line of Loop (3) with its frequency
$\pi/n_0$ on the four-axis diagonal. This choice
and the extension of [Match §§1–4](overlap_window_match_dec25.md)
are given explicitly in Witness §2. The frequency
is fixed with the reference lattice. The recursion
is linear with a fixed finite number of substitutions
at fixed $m$. Its denominators stay bounded away
from zero. [Tree §4](overlap_window_tree_dec25.md)
and [Stationary §5](overlap_occupied_stationary_dec24.md)
give the common cover kernels, with exponential
side errors at these depths. Thus neither a different
wave condition on each physical period nor a
finite-volume vacuum coefficient enters the limit.

The three normalized errors listed after (5), after
multiplication by $\beta_N$, have respective bounds
$$
 C_{L,h,m}\left(
       \frac{p g^{3/4}}{S_y},\quad
       \frac{p g}{S_y},\quad
       \frac{(1+b_{\rm cut})^C}{S_y}\right)
       \longrightarrow (0,0,0).
$$
In particular the full scalar input has no surviving
term. The tag products through third order involve
only the first two conditional marked coefficients
besides the average of the conditional moment.
These lower coefficients are tag independent up
to the cut and side errors by Integrated §3. For the
retained inverse-coupling list, covariant completion
of its flat term precedes subtraction of the linear
target jet. The remaining linear discrepancy kills
gradients. The next lost link degree costs
$pg^4/t_N$ after normalization. For a fixed number
of transfers the full linear bound propagates each
such error with a finite constant. These estimates
justify retaining the entire $r=-1,n=1$ contribution
and discarding the controlled remainder. Leading
one-slot readings vanish by Jets (1). At $m=0$
one reads the bare row with the same raw convention
as Integrated §6, prior to the first integration.

A separate point is the matrix limit in (5).
The uniform inverse estimate by itself would
leave a fixed error at fixed $L$. Instead test
all five bare columns of [Supercurrent (7)](overlap_supercurrent_separated_dec25.md).
The constant lower moment vanishes on each root
by its signed symmetries. The child displacement,
the derivative of the band and the shifts of the
linear curl test therefore add no lower contribution.
The two derivative placements on spin or curvature,
and the affine profile, each give
$$
 L^4 L^{-2} L^{-3/2} L^{-1}=L^{-1/2}.
$$
This gives $L^{-l/2}1$ for the limit of the product
through $l$ steps. Division on the right by the
previous product gives the asserted single-step
limit. The prescribed placements in Integrated §6
are held fixed on each label throughout.

## Absolute convergence and the gauge direction

At fixed depth, (6) is the result of cancellation
of successive ordered products in Supercurrent (13).
For $l\ge2$ the difference of two successive
approximants is the inverse lift of the single
regenerated reading at $N-l$. The first approximant
already contains the bare reading. For $m'>m\ge1$
it follows from Integrated (8) and (5) that
$$
 \sum_{\substack{m<l\le m'\\\mathrm{steps\ from\ startup}}}
       \left| L^{l/2}c_l^i-L^{(l-1)/2}c_{l-1}^i\right|
 \le C_{L,h}
       \sum_{\substack{m<l\le m'\\\mathrm{steps\ from\ startup}}}
                         (2/\sqrt L)^l .
$$
Only finitely many limits were taken here. Sending
$m'$ to infinity proves absolute convergence.
For the original coefficient the part below the
upper interval is bounded after scaling by
$C_{L,h}\beta_N x_N^{-2}$ from Integrated (9).
It tends to zero uniformly in the selected periods.
This gives (4) with the stated tail, enlarging the
constant for the bare term. The period independence
concerns this limiting vector at the specified fit.

For the central $O_3$, subtracting the force row
leaves the Wilson force. Subtracting the collar
and overlap rows adds the other two parts of
$\mathcal E_2^{(-)}$ with their original signs.
Hence (7) holds with the same linear realization.
The last coordinate of the gauge equation tends
to one, and its two current coefficients are bounded
by $C_{L,h}/\beta_N$. The multiplier needed to
remove the last coordinate of any breaking row
has the same bound, giving the claimed quadratic
suppression. The collar contributes
$-2\kappa(0,0;0,0,1)$ before the lift at depth zero.
Each further linear transfer contributes precisely
$L^{-1/2}$ to that reading, giving (8).

The series specifies limits of the five-coordinate
vectors in the original integration. It does not
evaluate the other five trace weights or prove the
unrestricted regulator statement.

Signed by **OpenAI Codex GPT-6**, independent internal
reviewer **/root/curl_review** under Li Botao.
Same-family AI review with no cross-family, human
referee, formal verification or grade authority.
