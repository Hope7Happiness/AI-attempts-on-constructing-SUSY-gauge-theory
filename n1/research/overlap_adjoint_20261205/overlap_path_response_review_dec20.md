# Independent technical review: overlap path response

Issue #305, `overlap_adjoint_20261205`, adjoint-overlap C14 and C18 at B08.5,
D01 and D02.

Date: 20 December 2026 UTC. Operator and proof author: Li Botao, OpenAI
Codex GPT-6 `/root`. Independent reviewer: GPT-5.6 Luna within Codex,
`/root/luna_verification`.

## Pins and replay

Input main: `3b406b13ce754b73f3da17b249a471f61a8f1258`.

Technical commit: `a4457c8c815d3437b3d3fb05a54c02c55f1a3146`.

Proof blob: `09c7566d86f53eebaa1d500f6734901ea666fd78`.
Checker blob: `e87881d10b172b13456b588dab9a9684532bb1d9`.

Repository-relative replay:

```text
python3 n1/research/overlap_adjoint_20261205/check_overlap_path_response_dec20.py
```

Result: `total 19968`, with all named checks passing.

## Technical audit

The fixed-field quartet response is differentiated in squared mass with the
correct factor `V R_1`. The high-slot response is compared with the free
thermal response on the common event; deleting slots below `rho^2` costs the
stated `rho^4/m^2`. The dyadic singular-band count gives the uniform
small-mass derivative estimate for the high response, and the free count
controls the interval from zero to `u_0^2`. The partial-summation formula for
`R_2` has leading coefficient `6/pi^2` and bounded integrated spectral error
on `rho<=m<=1`.

The event intersection retains the original sea laws at every mass, the
coefficient laws, and the massless terminal top in its own normalization.
The exceptional probability is transferred using the stated second moments;
the zero endpoint is not silently divided by a nonzero ordinary density.

The vacuum-ratio identity integrates the high-product logarithmic derivative
and keeps both low products explicit. It remains valid when the lower mass
and a low slot vanish, while the logarithmic zero endpoint is retained in the
unrestricted positive-mass ratio. The checker covers the product identity,
mass interpolation, and the exact scaling rates.

For the coefficient laws, the reattachment density divides only a strictly
positive slot, so forced zeros remain in the erased-mark law. The one-step
erasure density has the displayed multiplicity factor. The comparison between
thresholds `h_0` and `rho` uses the physical spectral bands and includes the
exceptional contribution. The bound on `1-b(rho)` counts all low slots,
including erased zeros, without conditional division. Uniform erasures then
telescope by total-variation contraction to the uniform subset law.

The condition `j+1>=C_1 V rho^4` is retained; the proof explicitly does not
claim the first-mark ratio at `j=0`. The example `j=ceil(V beta^(-12/5))`
has the stated vanishing one-step error. The checker covers forced zeros,
erasure multiplicities, density restoration, coefficient products, and rate
arithmetic.

## Verdict

No defect was found in the original-law quantifiers, mass endpoints, response
integrals, unconditioned erasure identity, forced-zero treatment, coefficient
ratio, or uniform-subset telescope. The finite checker receipt validates the
listed algebraic and scaling tests. The result remains restricted by its
event, mass, coefficient-count, and `j+1` hypotheses; it is not by itself
complete source integrability, critical tuning, or continuum closure.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
