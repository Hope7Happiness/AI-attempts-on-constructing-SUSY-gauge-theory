# Review: `overlap_collar_saturation_dec19.md`

Reviewed source at immutable commit
`82d068e424fefd9d3a06ece20c8bb4970ccc9c08` in `work/susy`, path
`n1/research/overlap_adjoint_20261205/overlap_collar_saturation_dec19.md`.
The note uses local-comparison pin
`57cb0b064e57f1f0466cb3630fb14b9e2bea3d81` and input main
`287c3079a6ded46bd4c71e432f8da23c6c810fdc`.

## Verdict

The extension through accidental and protected kernels is
scope-limited and conditionally acceptable under the cited cluster
opening and charge-vacuum proofs. The hard complementary product,
exterior-power inequality, and integrated placement/frame
multiplicities have the correct directions. The result retains the
sector and action-event hypotheses and does not claim a pointwise
inverse or remove saturated source sectors.

## Hard product and exterior powers

On the low space `P`, with `Q=1-P`, the extended map
`L=DQ+P` is block diagonal because `P` is a spectral subspace of
`D^dagger D`. Therefore `|det L|^(1/2)=p_hard` and
`L^{-1}=D_h^{-1}+P` are valid, including exact incoming kernels in the
low space.

The marked/cluster factorization gives the trace-norm bound

\[
\|L^{-1}D'-1\|_1\le C,
\]

with the fixed-rank `P(D-1)P` term and the bounded Hilbert--Schmidt
marked factors. The product bound for identity plus a trace-norm
perturbation then controls every exterior power. Since the complementary
singular values are at least `g/(2N)`,

\[
 (p^{[j]}(U'))^2
 \le e^C(2N/g)^j p_{\rm hard}^2
\]

has the correct multiplicity and direction. Splitting the successful
angle mean at half its lower bound costs only a fixed polynomial factor,
because the same exterior estimate supplies the required upper bound.

The quotient
`(p^[r]/p^[r+1])^2=sigma_{r+1}` is correct. Equation (4) at `j=r+1`
therefore produces the stated output least-singular-value threshold after
choosing fixed `A` sufficiently large, independently of incoming paired
spacings.

## Masks, placements, and measure

The local tail is applied to the hard product, so it remains meaningful
when the full incoming Pfaffian vanishes. Summing masks costs at most
`(4V)^n`, absorbed by the added `n log(8V)` threshold. Forbidden
placements touching a mask remove only `O(nV^{d-1})` out of the
`O(V^d)` separated placements, retaining the required polynomial
fraction. Each accepted rotation is Haar-preserving; fixed frame and
angle tolerances contribute only polynomial costs in the stated coupling
range. The discard rule leaves all incident links unchanged, so both
`S_M` and `L_M` are preserved.

The terminal expansion keeps low coordinates, complementary minors, and
fully saturated terms. The fixed-left-map change of variables has no
multiplicity loss; averaging successful choices costs one. Thus no
pointwise division by a vanishing vacuum is used. The conclusion remains
conditional on the cited cluster/charge-opening factorization,
co-presence hypotheses, and fixed-rank sector choices.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao,
19 December 2026 UTC.
