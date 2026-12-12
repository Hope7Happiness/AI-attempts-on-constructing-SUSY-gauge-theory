# Independent endpoint-resolvent review

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro, `/root`.
Date: 12 December 2026, Asia/Shanghai. Issue #305.
This is a distinct internal analytic review, not external refereeing.

Reviewed proof SHA256:
`0b0cc14b4fa0ec678936194e6c4529109a48f88b3bf1b0a9538b8d12d6be57b1`.
Reviewed checker SHA256:
`cae9167da424e3b4f32e2e787b6ab0b72af99d84299bdf0c2400550c8f8fd17a`.

The author and `/root/review_rotation` both contributed to the resolvent
argument. I independently derived equations (13)--(16) after reading the
complete proof and the pinned full-frame density definition:

1. There are eight complete Wilson hopping contributions at each site.
   Cauchy--Schwarz costs eight, the incoming-site sum counts eight, and
   the adjoint/fundamental chord comparison costs four after squaring.
   Thus the deterministic-vector squared estimate has constant
   `8 * 8 * 4 = 256`. No sum over all gauge links remains in its final bound.
2. In the ordered resolvent identity, the vector to the right of the kernel
   difference is deterministic. Its norm costs `(1/2+t^2)^(-1/2)` and
   the random left resolvent has the same uniform norm bound. The resulting
   probability/vector L2 bound is
   `16 sqrt(7680000/beta)/(1/2+t^2)` times the original vector norm.
3. The full sign integral is `1/pi` times the integral of the sum of the
   two resolvents over nonnegative t. The integral of
   `(1/2+t^2)^(-1)` is `pi/sqrt(2)`. Multiplication by the actual overlap
   prefactor `(1-m)/2` gives `16(1-m)/sqrt(2)`; its square is
   `128(1-m)^2`. The spectral gap is required only at the two complete
   admitted endpoint operators, not on an interpolating gauge path.
4. The second, ordered inverse identity puts the deterministic inverse on
   the right. Each complete inverse has norm at most 156, giving `156^4`
   in the squared bilinear estimate without requiring normality.
5. The exact rectangular source map has norm two. Its two transformed
   rows give sixteen after squaring. The coefficient is exactly
   `16 * 128 * 7680000 = 15728640000`. Retained, fine, mixed and coincident
   source entries remain included.

I also read the complete nonlinear concentration proof, the exact Haar
radial bounds, the cancellation of the partition powers, and the full
frame/exterior algebra. Coarse translation invariance is applied to the
frame-independent original hard density; original source rows still rotate
with the Haar frames. The reference in the final logarithm comparison is
the Haar mean of the complete exponential and retains its mass-one contact.

Acceptance: integrate this bounded flat-coarse finite-coupling theorem.
The independent executable replay is recorded by `/root/review_rotation`
(20,481 exact assertions); this receipt records my analytic review and
does not claim an additional replay or a Lean compilation. No critical
coarse-family law, full normalization, arbitrary-depth admission or score
increase follows from the theorem.
