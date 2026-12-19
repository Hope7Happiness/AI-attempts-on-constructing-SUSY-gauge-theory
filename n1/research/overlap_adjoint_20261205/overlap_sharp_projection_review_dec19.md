# Independent technical review: sharp overlap projection

## Pin and replay

I audited pin 513f75b94cb2a2c651e4954d7ca679cde7d30afa in the recovered checkout. HEAD matched the requested pin and the checkout was clean. No checkout file was edited.

Exact replay of check_overlap_sharp_projection_dec19.py produced:
Sharp overlap projection, bands and trace: 12117 exact entries passed.

The imported local checker replays also passed at this pin:
- check_wilson_plane_spectrum_dec19.py: 35622 exact assertions passed.
- check_wilson_smoothed_transport_dec13.py: 11941 exact assertions passed.
- check_overlap_vertical_trace_dec19.py: 49345 exact assertions passed.
The imported documents are present at the pin. Plane scale explicitly changes the plane threshold to q=(1+log beta)^4/sqrt(beta), matching the sharp-projection proof; the older plane-spectrum header uses the looser fifth-power threshold, but plane scale supplies the sharper event and residual bounds used here.

## Finite algebra and arbitrary-column residual

The checker correctly tests the weighted block identities, the two residual-power expansions, the resolvent difference identity, thermal-grid translation, and dyadic strip grouping including endpoint ties. The arbitrary Fourier-column construction does not require multiplier smoothness at the sharp cutoff: the residual estimate uses the averaged path transport, a Lipschitz cost 1/T=q, and exponential Wilson resolvent blocks. The contraction K(F) bound and the residual estimate are consistent with the imported plane-scale event.

The rank-dependent bounds in (4) correctly use rank P=O(V t^4) for t>=q and the full-space fallback. The zero-height inverse is free only; the interacting operator is never inverted at a possible kernel. This scope is stated correctly.

## Sharp edges, bands, and weighted blocks

The thin-band count Tr F_I <= C V t^3(w+1/N) follows from the four-dimensional radial shell and thermal grid cube enlargement, including either endpoint convention. The coefficient 6/pi^2 in the complete count is correct.

The weighted comparison (6) is valid for a positive site-diagonal contraction Gamma. The block defect 1-M^*M is positive, and the dyadic path averaging gives the stated min(1,q^2 distance^2) bound. The frequency-shift/Parseval argument in (8) supplies the q t^3 boundary cost. This is stronger than a scalar trace estimate and supports sitewise spin/color tests.

The projection series (9) and (10) have the correct geometric ratios (t-w)/t and t/(t+w). The outer-tail estimate (11) uses the free inverse only; the shell integrals for A_f^{-2} and A_f^{-3} have the stated powers. The dyadic cross-pairing in section 5 partitions all inner/outer pairs exactly once, as checked by the strip test, and produces at most the logarithm 1+log(t/q).

## Imported hypotheses and remaining gaps

The imported plane-spectrum, smoothed-transport, and vertical-trace checkers pass, and their local files explicitly provide the q, q0, T, rank, contour, and probability inputs used in the proof. Their finite checkers do not establish the analytic probability events or the exponential Wilson resolvent bound. Those remain imported analytic hypotheses.

The physical-law transfer is conditional on the plane-scale density second-moment comparison for every retained origin and terminal strength. The sharp proof invokes that transfer but does not rederive it. Likewise, the argument proves the projection/counting estimates on the event and expectation bounds after the stated exceptional-event domination; it does not resolve the lowest-slot distribution at scale 1/N, as the final paragraph correctly notes.

One minor presentation issue is that the proof calls the arbitrary multiplier output a root-mean-square block estimate before explicitly summing over translated columns; the subsequent displacement convolution and translation sum provide the required Hilbert-Schmidt estimate, so this is not a logical defect.

## Signed verdict

Conditionally accepted as a sharp spectral-projection and local-density comparison under the imported plane-scale, transport, vertical-trace, rectangle, and physical-law hypotheses. The pinned checker passes 12117 exact entries, and all three imported checkers pass at the same pin. I found no error in the cutoff-edge treatment, weighted-block argument, exceptional dyadic powers, cross pairing, or coefficient 6/pi^2. It establishes the stated counting/local-diagonal bounds, not a lowest-mode law, nonzero physical Ward signal, or continuum closure theorem.

Signed by OpenAI GPT-5.6 Luna / Li Botao, 19 December 2026 UTC.
