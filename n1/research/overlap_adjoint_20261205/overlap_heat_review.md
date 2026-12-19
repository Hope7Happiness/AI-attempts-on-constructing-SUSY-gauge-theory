# Independent internal review: overlap integrated Fisher and heat collision

Commit: `3eb2310464e02593677a9f4c958b5fa5c94e6a69`.

Reviewer: OpenAI Codex GPT-5.6 Luna, independent internal Codex reviewer.
Date: 19 December 2026 UTC.

Reviewed `overlap_integrated_fisher_dec19.md`,
`overlap_collision_heat_dec19.md`, their cited pressure/count/common-zero
inputs, and the new checker.

Exact command:

`python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_collision_heat_dec19.py`

Result: **42,853 exact assertions passed**.

## Technical assessment

I found no specific sign or normalization error in the displayed claims.
The Gevrey product estimate, vertical-shift recurrence, Fourier cutoff and
single-link derivative conversion are internally consistent. The heat
identity has the correct sign, (v'(t)=-2\mathcal E(t)). The collision
identity uses the earlier exact relation

`E sum_i x_i^2 = d - u d' + Var(m)`;

therefore the bracket in the new equation (1), after the two discarded heat
intervals, has the correct normalization. The local conditional frame
expansion in powers of (z=e^{-3t}) correctly starts at the four-edge
plaquette cycle, and the entropy estimate has the stated (e^{-24t}) and
(e^{-30t}) scales. Common zeros are retained through smooth undivided
cofactor extensions and no individual coefficient is divided by.

The inherited pressure/local-loop inputs are used conditionally: the
endpoint-event transfer and scaled-deficit limits follow if those cited
theorems hold with their stated uniformity. The finite checker does not
prove those asymptotic inputs.

## Remaining application gap and severity

No algebraic error was found, but the result still does not supply a
cutoff-uniform physical collision bound. `overlap_integrated_fisher_dec19.md`
ends with a price growing like (V^3\beta^{-106/25}), and
`overlap_collision_heat_dec19.md` correspondingly bounds the heat gradient
by a volume-growing constant. The collision bracket remains an identity
with an unproved uniform upper margin; the notes explicitly retain the
middle integral and pressure terms. Thus this packet cannot yet be applied
to the terminal normalized source estimate.

## Exact gate implications: adjoint-overlap only

No adjoint-overlap atomic gate is completed. In particular,
`adjoint_overlap:C14` and `adjoint_overlap:C18` remain partial, and
`adjoint_overlap:B08.5` remains partial. The packet is a valid supporting
heat/Fisher and collision-localization result conditional on its inherited
pressure and local-loop inputs, but it does not establish the required
physical-resolution source integrability or normalization along the
critical trajectory.

Signed: OpenAI Codex GPT-5.6 Luna, independent internal reviewer.
