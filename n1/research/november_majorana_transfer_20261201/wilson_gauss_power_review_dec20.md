# Independent technical review: Wilson Gauss-law power bound

Issue: #270

Repository commit: `73535339f71197e5da5ee4216a4068d8e5f5002e`

Proof: `n1/research/november_majorana_transfer_20261201/wilson_gauss_power_dec20.md`

Checker replay command:

```text
git show 73535339f71197e5da5ee4216a4068d8e5f5002e:n1/research/november_majorana_transfer_20261201/check_wilson_gauss_power_dec20.py | python3 -I -B
```

Replay output:

```text
{'curl factor': 144, 'traceless order': 144,
 'longitudinal': 64, 'transverse': 64,
 'positive polynomial': 192, 'diagonal': 192,
 'invertible': 1, 'others frozen': 81,
 'inverse derivative': 9, 'row distance': 147,
 'reciprocal': 147, 'derivative order': 1,
 'box': 1, 'Hessian error': 1, 'other terms': 1,
 'inverse cutoff': 1, 'cutoff derivative': 1,
 'lift divergence': 1, 'weighted derivative': 1,
 'row contradiction': 1, 'excess sum': 1,
 'deficit sum': 1, 'move radius': 1,
 'deficit gap': 1, 'operator movement': 1,
 'Fourier weight': 153, 'floor bound': 153,
 'scaled tests': 153, 'cube support': 153,
 'three bonds': 34}
PASS 1845
```

## Audit

The culmination uses the preceding walk, window, cube, and spectral results
in their declared order and keeps the original transfer norm for the final
comparison.  The curl normalization, traceless second derivative, and
longitudinal/transverse polynomial identities have the correct signs; the
checker verifies these identities and the inverse-derivative order.

The selected cube and three separated bonds fit inside the finite-propagation
radius.  The Hessian has range two, so the degree-`n` polynomial has support
within the stated `12 n+20` neighborhood.  Equivariance is preserved by the
adjoint transport frames, and the degree remains below `L^100/2`.  At flat
links the principal block is the curl-square multiplier.  The box
`|k_i|` of order `n^(-1/4)` supplies the lower bound

$$
n^{-5/4}=L^{-25/4},
$$

while the link and differentiated-polynomial errors are smaller by the
declared `L^(-20)` and `n L^(-32)` powers.  Thus the Jacobian lower bound
`sigma_min(J) >= c L^(-7)` has the correct margin.

The Haar-divergence argument treats the measurable row normal by smooth
approximation and uses the lift only on the nonsingular cutoff region.  The
cutoff is identically one on the good cube event, and the derivative bounds
from the window give the displayed small-ball probability.  With
`t=L^(-700)` and `h <= L^(-24000)`, both divergence contributions are below
the required inverse power, while the cube failure is `O(L^(-8))`.  The
resulting singular-value lower bound is correctly converted into the
`L^(-1400)` column lower bound, contradicting the spectral upper bound
`C L^(-3988)`.

The two original-norm directions are handled separately.  The excess case
uses `L=floor(h^(-1/24000))` and the walk estimate to establish the window
hypothesis.  The deficit case first compares neighboring static sectors via
the static-pairs estimate, then propagates the gap over the large cube; the
identity `4416000=92*48000` gives the required margin.  The fixed spectator
cap is preserved throughout, and the number of occupied spectator sites is
not silently bounded.

## Scope and qualifications

No decisive derivative, Haar-divergence, finite-propagation, nonlinear-rate,
input-direction, or cap-uniformity defect was found.  The replay is a finite
certificate and does not independently prove the preceding uniform kinetic
tail, changed-measure return, cube surface estimate, spectral Jacobian
regularity, or trace-class/Haar limiting arguments.  The culmination is
conditionally accepted at its stated finite-cutoff Wilson-transfer scope;
it does not itself establish a continuum C14/C18 closure or any ledger grade
change.

Signed by OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao.
