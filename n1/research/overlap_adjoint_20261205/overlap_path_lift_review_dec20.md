# Independent technical review: overlap path lift

Issue #305, `overlap_adjoint_20261205`, adjoint-overlap C14 and C18 at B08.5,
D01 and D02.

Date: 20 December 2026 UTC. Operator and proof author: Li Botao, OpenAI
Codex GPT-6 `/root`. Independent reviewer: GPT-5.6 Luna within Codex,
`/root/luna_verification`.

## Pins and replay

Input main: `3b406b13ce754b73f3da17b249a471f61a8f1258`.

Technical commit: `0a229df254d698163e2ac2b1491fffff452436c2`.

Proof blob: `cf0d2738ff5584a48f4a20b7095d2351c0fc3cd8`.
Checker blob: `f8fab55ef69d087fca3ac1a425fcf11473db3af3`.

Repository-relative replay:

```text
python3 n1/research/overlap_adjoint_20261205/check_overlap_path_lift_dec20.py
```

Result: `total 497`, with all named checks passing.

## Technical audit

The complementary-copy construction is well typed. The two terms in `K_I`
have orthogonal initial and final supports, so `K_I` is a contraction and
maps the terminal color rows with the stated reversal property. The identities
for `W_I` and the projection difference follow by comparing the two row
isometries; the `3 ||D_I||` Hilbert--Schmidt bound is valid. Splitting a path
at an intermediate vertex preserves the ordered transport, and the defect
identity contains only the two stated products. No multiplicativity of the
complement is used.

The sliding means inherit the row bounds at every scale. The clipped part
uses the uniform operator bound, while a fourth-mean remainder is paired with
an absolutely bounded factor. Parent lengths sum to the parent length at each
binary depth, so the logarithmic depth count gives the displayed `ell` powers.
The single-bond eighth-moment estimate follows from the bounded full array and
`|L|_8^2 <= |L|_infty |L|_4`.

The lifted kernel is Hermitian and intertwines the color rows with the
physical kernel. The free sign function is smooth on the stated spectral
interval, and the auxiliary complement is used only through that smooth
extension. The weighted estimates retain the volume factor in the Schatten
norms: site `L^4` bounds are converted by `(V ell)^(1/4)`, and no dependence
on copy multiplicity is introduced.

The hopping perturbation keeps the two hop orders and the free spin seam.
The sliding-mean telescope is applied at every scale. The displacement factor
`(1-S^h)` has the stated weighted and low-band bounds, and the unpaired top
scale is covered by `Rt>=1`. The resulting scale sum is consistent with
`ell^(4+1/4) epsilon <= rho` after the common `V^(1/4)` factor is retained.

The Duhamel expansion has the correct oriented signs for both positive and
negative Fourier parameters. Nearest-neighbor propagation gives the factorial
displacement majorant; its sum is polynomial in `1+|b|`. Fourier inversion is
legitimate for the fixed smooth compactly supported function because repeated
integration by parts makes the majorants integrable. Taking Hermitian parts
only after the total difference preserves the stated self-adjoint estimate.

## Verdict

No defect was found in copy multiplicity, the ordered defect identity,
weighted Schatten comparison, displacement decay, free-band error, spin-seam
ordering, or smoothing of the complementary Wilson kernel. The finite checker
receipt validates the listed projection, trace, shift, Duhamel, and dimension
checks. The result remains a scoped physical-event operator estimate; it does
not itself establish full source integrability, critical tuning, or continuum
closure.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
