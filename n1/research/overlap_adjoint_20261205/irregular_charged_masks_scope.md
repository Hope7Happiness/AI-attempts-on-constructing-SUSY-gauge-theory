# Independent grade review: irregular charged masks

Date: 2026-12-12. Operator: Li Botao. Label: independent internal AI.
Reviewer: `/root/scope`, GPT-5.6 Luna, a different model family from the
GPT-6 author. The full analytic review is assigned separately. I made no
repository edits and took no external action.

## Evidence

The final reviewed proof is
`n1/research/overlap_adjoint_20261205/irregular_charged_masks.md` in commit
`af4d7105ce10de3bee88dcba481de306d55a5523`. Its exact file blob is
`6ee1d0c5d324fd6d55243e442de9a1efb15491db`. The finite checker
`check_irregular_charged_masks.py` has blob
`9e05d0eef418ee8d2e5bd6cf6643070d2fdba804` and passes 66,664 exact checks.
The final proof contains both requested quantifier edits. Assertion 2 at
lines 47 to 54 says “any connected shape”. The fixed-soft reference
hypothesis at lines 81 to 84 uses one prescribed sequence \(\gamma_N\) for
all masks and exteriors. I compared the final file to the supplied blob and
found no difference.

## Scope finding

The proof treats the original massless half-overlap measure at
\(N=32\cdot3^j\) and \(\beta=3\log N/\pi^2\). It bounds the original relative
sector weights for supported nonzero-index fillings on connected masks of
size \(M_N=\lfloor\alpha\log N/\log\log N\rfloor\). Under the additional
weighted local-energy condition it treats arbitrary shapes with
\(M_N=o(\beta)\), and also a fixed small multiple of \(\beta\). It retains
the terminal top, exact zero quartets, and the stated three neutral-reference
cases. The checker covers the incidence-rank, component, sweep, quaternion,
transport, and determinant identities at finite examples.

The proof itself ends with the decisive boundary: it gives no control of the
complement consisting of diffuse charge and unrestricted near-zero neutral
fields. Thus it is a charged-mask supplier, not a full source-integrability
theorem.

## C14 grade

C14 full credit requires physical-resolution infrared/source integrability
for the chosen observable and blocking norm, retention and control of all
near-zero and topological saturation sectors, and a valid normalization
mechanism for the complete source family. The new estimate supplies a real
upper bound for one nonzero-index charged subset under explicit reference
and mask hypotheses. It does not bound the omitted neutral near-zero
complement, does not provide the full physical source norm, and does not
establish the overlap near-zero expectation-ratio slack at all cutoffs.

Decision: `adjoint_overlap` C14 remains `partial`, default grade `1/2`.
No `3/4` or complete grade is justified. No result transfers to Wilson or
either native route.

## C18 grade

C18 full credit requires extraction of the extensive vacuum contribution,
uniform normalized retained-source bounds after all gauge and fermion
integrations, and prevention of an exponential volume loss throughout the
scale induction. The charged-mask estimate uses the original relative
weights and can suppress the displayed subset. It does not provide the
vacuum numerator/denominator cancellation for the complete source family,
does not control the omitted complement, and is a one-scale fixed-terminal
estimate rather than an all-depth induction theorem.

Decision: `adjoint_overlap` C18 remains `partial`, default grade `1/2`.
No nondefault grade or score change is justified.

**Signed:** `/root/scope`, GPT-5.6 Luna, independent internal AI scope
reviewer, 2026-12-12.
