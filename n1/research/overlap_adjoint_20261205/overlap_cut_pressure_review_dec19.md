# Review: `overlap_cut_pressure_dec19.md`

Reviewed source at immutable commit
`73466a3d855dbe01fa62ad522d883d4b9f851ddd` in `work/susy`, path
`n1/research/overlap_adjoint_20261205/overlap_cut_pressure_dec19.md`.
Source input main: `859831affc8a35d4a4a461713a7fb379eba04ca4`.

## Verdict

The positive-mass pressure argument is conditionally consistent. The
finite-rank permutation estimate, singular-value tail integration,
mirror-tiling signs, and preservation of the unsquared Haar gauge measure
have the stated directions and volume powers. The thermodynamic limit
still depends on the imported Wilson gap/locality and smooth positive
gauge-collar estimates; no massless conclusion follows from this note.

## Rank and logarithm

Exchanging the two cube copies changes only boundary-neighbor Wilson
stencils, giving rank `R=O(L^3)`. Polynomial approximation of the Wilson
sign on `[1/2,49]` and telescoping of powers gives exponentially decaying
singular values for the induced `D_m^dagger D_m` difference:

\[
\sigma_j(X-Y)\le C\exp[-c(j-1)/R].
\]

The resolvent bound

\[
\sigma_j((X+u)^{-1}-(Y+u)^{-1})
\le\min\left(\frac2{m^2+u},
 \frac{C e^{-c(j-1)/R}}{(m^2+u)^2}\right)
\]

then gives trace norm `C R(1+|log(m^2+u)|)/(m^2+u)` below one and
`CR/(m^2+u)^2` above one. Integrating in `u` yields
`||log X-log Y||_1 <= C R(1+log(1/m))^2`, hence the `L^3(1+t)^2`
local comparison after cube compression. The subtraction of
`(1+u)^{-1}` is necessary at infinity and is explicitly included.

## Mirror tiling and signs

The reflection by `chir gamma_mu` sends the Wilson matrix to minus its
reflected matrix and flips chirality, so `D_m=m+(1-m)D` is unitarily
conjugate. Therefore the mirrored cube functional `F_m` is invariant
under coordinate reflections. Moving the antiperiodic spin signs to cube
boundaries changes only the seam placement, not the positive determinant
or gauge-face weights. For even `k`, the closing planes pair with the
same orientation/sign convention.

The lower tiling uses one boundary chord bin in every cube, with odd-cell
reflections. This preserves internal Haar measure and internal weights.
The crossing links are independently restricted to a fixed identity ball;
their Haar-volume loss is exponential in the number `O(k^4L^3)` of
crossing links. Matched tangential links make every crossing plaquette
have chord at most `4 delta`; choosing `delta` inside the positive smooth
collar gives a strictly positive crossing weight. No gauge factor is
squared or replaced by a reflected measure.

## Pressure scope

Equation (2) has boundary cost `O(k^4L^3)` divided by volume
`(kL)^4`, namely `O(1/L)`. Comparing widths through common even multiples
therefore gives a Cauchy pressure construction, and taking `L=N/2,k=2`
gives the stated `O([1+beta+(1+t)^2]/N)` finite-size bound. The proof is
for `m>0`; its constants and the claimed uniformity remain dependent on
the cited gap and collar hypotheses. It does not establish the massless
pressure or physical-source closure.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao,
19 December 2026 UTC.
