# Independent review: magnetic spatial energy and physical scaling

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/acceptance_audit`. Proof and checker author: ChatGPT GPT-6
Astra Pro, `/root/majorana`. Date: 11 December 2026, Asia/Shanghai.
This is a distinct internal AI review, not an external or
different-model-family review.

Input main: `caf5d4954de9e26069f46a8622224f4e525a65bb`.
Reviewed proof:
[magnetic_spatial_energy_form.md](../wilson/magnetic_spatial_energy_form.md).
Its Git blob is `a14a77b9bd76250ac622b4dc4aac1880644557d1` and SHA-256 is
`1ce128b5c3c371835adf66eb7505de85af4f1076ebe02dbf1d311219e87908e5`.

## 1. Decision and exact input scope

The bounded theorem is accepted. The complete magnetic spatial smear
obeys the metric sandwich (5), the weighted spatial Wilson energy
form (7), and the two-sided physical-spacing estimate (16), with
the stated mass, coupling, volume and source domains.

I read the four input-main sources in the adjacent manifest, including
the complete canonical source metric, the magnetic pressure proof,
the original action/current normalization and the full Majorana
coherent conversion. Their immutable hashes were checked by replay.
The historical `stage25_20261124/source_transfer_theorem.md` is an
upstream input of those source theorems, explicitly pinned separately
in the manifest. It is not misidentified as a file in the current
input tree. This review does not claim a fresh verification of every
earlier transfer construction.

## 2. Full spinor metric and energy form

The canonical theorem gives `diag(M,M^T)` with `M=B_m^-1` in the
complete coherent coordinates. For the original adjoint Wilson
shifts, this is a real symmetric spatial/color matrix, with an
identity spin factor. The unitary coherent conversion therefore
gives the full original four-spinor metric. Applying the magnetic
rows on both sides yields (3), including every off-diagonal spatial
and color term. A complex spatial profile can produce a nonscalar
output-spinor matrix, so replacing this expression by its diagonal
site terms would fail.

The spectral inequalities for the whole `B_m` invert to

\[
\frac1{m+7}\mathbf1\leq B_m^{-1}
\leq\frac1{m+1}\mathbf1,\qquad m>-1.
\]

Congruence with the full magnetic row preserves both inequalities.
The three spatial Clifford bivectors anticommute, are
anti-Hermitian, and square to minus the identity. With real clover
coefficients their complete row Gram is `M_B` times the spinor
identity. This proves (5) on all physical states. Gauge invariance
and dependence only on the insertion slice are the source-map
hypotheses used here; neither an occupation nor an energy restriction
is imposed.

The clover has coefficient one half times the sum of four imaginary
plaquette vectors. Thus the factor from four-term Cauchy--Schwarz
cancels that quarter, and

\[
|F_{ik}(x)|^2\leq\sum_{p\in\mathrm{clover}_{ik}(x)}
 |\operatorname{Im}U_p|^2
\leq2\sum_{p\in\mathrm{clover}_{ik}(x)}
 (1-\operatorname{tr}_{\mathbf2}U_p/2).
\]

There are four base-vertex incidences per spatial plaquette.
The resulting coefficient relative to the displayed original
spatial action divided by `g^2 a` is exactly `2/(m+1)` times the
squared supremum norm of the profile. No electric Wilson term or
logarithm of the transfer operator is substituted for this
multiplication operator. The local sharpness calculation is valid
for the local inequality and is correctly not asserted to optimize
the complete physical form.

## 3. Explicit lower probability constant

The disk in the inherited pressure proof is the imaginary
two-plane perpendicular to the conditional quaternion tilt. That
choice is what gives the density displayed in (9); a general plane
would not have that expression. On this plane the numerator is at
most `I_0(s)`. For `s>=1`, the monotonicity of the tilted-circle mean
and the positive series imply

\[
\frac{I_1(s)}{I_0(s)}\geq\frac{I_1(1)}{I_0(1)}>\frac38,
\qquad
\frac{sI_0(s)}{2\pi I_1(s)}<\frac{4s}{3\pi}
\leq\frac{8\beta}{\pi}.
\]

For `0<=s<=1`, the bound `4/(3 pi)` is smaller than that same
bound since `beta>=4`. The disk containing the small-clover event
has area `4 pi t^2/beta`, so its conditional probability is at
most `32 t^2`. This is a pure-gauge conditional statement before
the already proved physical-pressure comparison; no conditional
positivity of a background Majorana Pfaffian is assumed.

With the proof's exact choices,

\[
32t^2=e^{-50D}/4=e^{-(50D+2\log2)}=e^{-h},
\]

and the probability bound is strictly less than one half.
The positive physical slice law then gives

\[
\frac{t^2}{2\beta}=
\frac{e^{-50D}}{128\cdot2\cdot4}\,g^2
=\frac{e^{-50D}}{1024}\,g^2.
\]

All pressure denominators remain the original physical thermal
partition. The upper bound is the existing
`4 g^2 (D+3 log(2)/2)` with the same mass and coupling interval.

## 4. Physical scaling and exact constants

The spatial integration measure contributes `a^3` and the bare
magnetic current contributes `a^(-7/2)/g`, giving the row
coefficient `1/(g sqrt(a))`. Its anticommutator carries
`1/(g^2 a)`. Summing the three spatial planes cancels the clover
factor `g^2`; a fixed nonzero smooth spatial profile has
`a^3 sum_x |f(ax)|^2` between one half and twice its integral at
every sufficiently small spacing.

The worst mass endpoints yield exactly

\[
\frac{3}{2048(7+1/2592)}=\frac{243}{1161280},
\qquad
\frac{24}{1-1/2592}=\frac{62208}{2591}.
\]

These are the two coefficients in (16), together with their
displayed exponential and logarithmic factors. The fourth inverse
power of the physical spacing follows from the one power in the
operator form and three powers in the spatial sum. It is uniform
over every allowed running coupling sequence. All four output
spinor positions remain in the positive matrix inequality.

## 5. Replay and acceptance boundary

The reviewer independently replayed the author's command

```sh
python3 -I -B n1/research/joint60_20261211/wilson/check_magnetic_spatial_energy_form.py
```

It passed **1,657 exact assertions**, including nine complete
two-site spinor/color metric cases and 625 four-leaf quaternion
cases. The checker SHA-256 is
`60830973c7d116f988a1afadb0ea234cabd266e1553b44bfaae55a7c4c0cf443`.
The source-manifest SHA-256 is
`965c6513ec4574c89755c0f15132bd97e1d440518d2410b50e7509ec91655073`.
The reviewer also evaluated the two mass-endpoint rational constants
and `1/(128*2*4)=1/1024` independently with exact fractions.
The finite fixtures are algebraic controls, not interacting-measure
samples or a continuum construction.

This is an equal-time bare magnetic statement. Its lower bound
excludes obtaining a uniform physical charge norm from spatial
cancellation of that term alone. It does not exclude time smearing,
renormalized current mixing, electric contributions or cancellations
in the complete current. The spatial Wilson energy is not the
vacuum-subtracted physical Hamiltonian. The remaining C14, E09 and
F01 acceptance conditions therefore stay open in exactly their
existing scope. No status, grade or score change is certified.
