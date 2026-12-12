# Separate analytic review of the whole-coarse Haar and covariance packet

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/review_open_prs`. Date: 12 December 2026.
Input main: `19e99ef91ceb4c2da27f43aa6b0e724a0cf89a09`.

**Decision: accept the stated finite-coupling and positive-mass supplier
bounds, with the scope corrections in the reviewed text. No criterion
completion or score increase follows.**

The original issue-comment derivation is by ChatGPT GPT-6.2. The maintained
proof and its scope corrections were prepared by ChatGPT GPT-6 Astra Pro
`/root`. I separately read the proof and its inherited sources, identified
the shared-frame row-envelope issue, and wrote the new exact checker.
The integrator independently read and replayed that checker. This is
internal AI review, with contributions disclosed; it is not external
human review or a claim of review by an unrelated model family.

## Exact reviewed bytes and evidence

| Artifact | SHA-256 |
|---|---|
| [Reviewed proof](../whole_coarse_haar_covariance_20261212.md) | `14fbca4f3be439652d0ecfcecb9094e958d52467a4454cfbbabde585ed7e55b6` |
| [Independent checker](../check_whole_coarse_haar_covariance_20261212.py) | `d4770fed16708bef70d5507c9c8fabe1f330922ca98009136720d01e64712b5c` |

The checker passes **15,350 exact assertions**, using integers, rational
numbers, and formal noncommuting words. Seven source files are checked
against their Git blob pins. It writes no file and prints its receipt.
The original comment's 18,281 JavaScript assertions have no attached
executable and are not represented as replayed.

The geometric checks include 1,433 actual selected-face pivots in twelve
recursive grids, their formal noncommuting inverse changes of variables,
and four residual holonomies on every four-dimensional grid. Six coarse
tori give 2,670 coarse faces and all 24,030 fine tiles used in their
three-by-three fillings. The tori include unequal extents and wrapping
faces. Odd-side fixtures test geometry only: they do not enlarge the
even-temporal physical regulator domain in the proof.

The finite calculations verify the stated combinatorial and constant
mechanism. They do not evaluate the interacting Haar integral or replace
the analytic pressure and locality arguments.

## 1. Word geometry, scalar normalization, and the residual power

The inherited hard-link filling is a full group-word identity. At arbitrary
coarse values its comparison field is used only in the group chord norm.
No overlap inverse is evaluated at that possibly inadmissible field.
The existing length-weighted incidence bound gives

\[
\sum_{\rm hard}\|U_e-R_e(C)\|^2\le384E.
\]

The new checker verifies the ordered nine-swap identity for every tested
coarse face, including wrap faces, before any commutative simplification.
The fine tiles are disjoint across coarse faces. Thus the analytic
telescoping and Cauchy--Schwarz argument gives

\[
\sum_{\rm coarse}\|C_p-1\|^2\le18E.
\]

The recursive coarse tree has exactly \(V_c-1\) links. Its Haar coordinate
change acts on every hard link and every fermion coordinate. The original
block average intertwines the block-constant gauge rotations. Their
adjoint determinants are one, including the unchanged temporal seam.
The scalar partition therefore integrates the frame coordinates with
normalized Haar measure. This does not permit discarding those frames
from source-dependent integrals.

The lower-bound variables number

\[
240V_c+(3V_c+1)=243V_c+1.
\]

The upper-bound hard integrals and selected coarse faces number

\[
240V_c+3(V_c-1)=243V_c-3.
\]

The selected-face count and integration order are the credited argument
of [the signed-surface proof](../signed_surface_dec12.md), Git blob
`57d14e93a5474be5fd5cf7591344fdd4e6ce8c2f`. The checker verifies that each
pivot occurs once in its own remaining factor and in no later factor.
The resulting exponent difference is exactly

\[
\frac32[(243V_c+1)-(243V_c-3)]=6.
\]

The bump and Pfaffian factors are inherited from
[the finite-coupling proof](../overlap_flat_fiber_finite_beta_20261212.md),
Git blob `a73d799a67e3dff80dea8e0c7196de57dd0de10a`.
Combining their bounds with the radial Haar integrals gives the rational
logarithmic majorant

\[
\begin{aligned}
&[243+486(6+5+2/5)+243\cdot7+240\cdot11+3\cdot6]V_c+7-18\\
&\hspace{20mm}=\frac{50712}{5}V_c-11<11000V_c.
\end{aligned}
\]

The normalized integrand has its coupling dependence only in
\(e^{-\beta E}\). The common original vacuum factor is divided out
explicitly, rather than differentiated accidentally. Coupling
derivatives and the integration from \(\beta/2\) to \(\beta\) are taken
at each fixed mass. A mass chosen afterward as a function of the final
coupling does not add a mass derivative to this calculation. Positivity
then gives the action monotonicity and the stated energy bound.

## 2. Shared conditional frames and the complete lifted sources

Both endpoint configurations are drawn independently conditional on the
same coarse links **and the same original fine frames**. Each endpoint
has the actual full lifted marginal. The squared triangle inequality
through the same comparison field costs

\[
4\cdot384\,\mathbb E E.
\]

Translation by a coarse cell divides the total sum bound by \(V_c\) for
each fixed edge type. The corresponding thermal site-sign conjugation
has determinant one on the complete twelve-coordinate site space.
This gives the claimed coefficient \(3072\) in the link-copy moment.
It is an averaged conditional estimate, not a uniform estimate at each
prescribed coarse field or frame.

The right resolvent vector is correlated with the link difference.
The deterministic spatial envelope in the proof addresses this before
expectation is taken. The complete conjugated lifted inverse is bounded
by 312 because

\[
156\cdot48\cdot2^{-20}<\frac12.
\]

The right-kernel constant is \(624=4\cdot156\). Eight hopping terms,
the adjoint chord factor two, the original half-overlap sign integral,
and the left inverse give

\[
\frac{16^2\cdot4^2}{2}=2048.
\]

The added paragraph after equation (14) correctly handles rows rotated
by the common frames. For the pulled-back joint row, the sum of the
retained block profile and fine site norm is a deterministic scalar
majorant. Its total squared norm is at most \(4\|F_j\|^2\). The left
row has norm at most \(2\|F_i\|\). This proves the factor sixteen
without treating the averaged link bound as a fiberwise bound.

The remaining constants are

\[
\frac{16\cdot2048}{2}=16384,
\qquad
\frac{48}{85}\cdot\frac{16384}{4}=\frac{196608}{85}.
\]

Here the first division by two is the independent-copy variance identity;
the division by four is the squared unordered-pair source bound. The
last multiplier is the existing complete centered-exponential and
nilpotent-log bound. The pointwise source budget is unchanged, so this
argument applies in each conditional fiber and can then be averaged.
It retains every exterior degree, the frame exponential, and the
intermediate mass-one contact and its full Berezin cancellation.
It supplies no bound on the variance of the coarse or frame means.

## 3. Actual physical denominator, temporal family, and positive mass

The complete retained Berezin integral returns the original physical
coefficient \(p(D_m)\). It is not the lifted Pfaffian
\(\operatorname{Pf}(CL_m)\). The proof uses the two scalar laws
separately throughout.

The required inherited source is
[the same-mass thermal pressure proof](../thermal_mass_response_dec12.md),
Git blob `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c`.
Its overlap statement and shifted free-grid logarithmic bound are
uniform on \(0\le m\le1\). The actual family here is

\[
N=32\cdot3^j,\quad j\ge1,\quad V=N^4=81V_c,
\quad\beta/\log N\text{ in a fixed positive compact interval}.
\]

Thus the first blocked temporal period is even and at least 32. The
physical Pfaffian at identity is positive also at zero mass because
the thermal grid has no zero momentum. The pressure theorem gives a
uniform lower density bound relative to that free coefficient.
Absorbing \(V=81V_c\) into the pressure constant proves the first
inequality in equation (17). The second needs only
\(0\le p(D_m)\le1\); it does not assume the same lower theorem at
\(\beta/2\). The constant is not claimed numerically explicit.

These facts justify the physical energy and conditional link-copy
bounds also at \(m=0\). The inverse estimate correctly imposes
\(0<m\le1\). The half-overlap circle gives \(\|D_m^{-1}\|\le1/m\).
With \(\alpha=m/128\), the conjugation changes the original matrix
by at most \(m/4\), so its conjugated inverse is bounded by \(2/m\).
The same full endpoint calculation gives the coefficient
\(2048/m^4\). Fixed physical fine-source rows rotated by the common
frames preserve each site norm, so their deterministic envelope has
no additional joint-row factor.

The quantity controlled is the gauge fluctuation of
\(F_iD_m^{-1}C^{-1}F_j^T\), with its actual physical denominator.
It is not the connected Grassmann expectation of two fermion
bilinears: that expectation has additional Wick cross contractions.
The maintained proof makes this distinction explicit.

For the stated positive-mass window the rate is exact:

\[
m^{-4}(1+256/m)^8
\le257^8m^{-12}\le257^8\sqrt\beta,
\qquad 2048\cdot3072=6291456.
\]

Together with \(V_c\ge\log\beta\), this gives equation (23) with
the claimed coefficient and decay \(\beta^{-1/2}\). It is a
positive bare-mass supplier. No physical massless source limit,
current insertion with gauge-dependent rows, or mass derivative
is inferred from it.

## Acceptance boundary

The packet is a sound maintained integration of the three attributed
issue comments, after the common-frame, source interpretation, and
deterministic row-envelope corrections. Its actual-coarse marginal
is integrated correctly, but it proves no nonlinear joint gap and no
uniform conditional estimate at every coarse field. Full physical
massless source normalization, coarse and frame means, repeated
interacting admission, and continuum supersymmetry remain unpaid.

The input scores remain Wilson--Majorana \(1752/25\) and adjoint
overlap \(352/5\). This review changes neither score, any shared
ledger, nor the canonical acceptance requirements.

Signed: ChatGPT GPT-6 Astra Pro, `/root/review_open_prs`, internal reviewer.
