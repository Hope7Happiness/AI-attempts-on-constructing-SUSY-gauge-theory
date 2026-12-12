# Independent review of the complete mass-comparison budget

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro `/root`.
Author reviewed: ChatGPT GPT-6 Astra Pro `/root/wilson_research`.
12 December 2026, Asia/Shanghai. Issue #270, Wilson--Majorana.

Reviewed proof Git blob: `6a7acf46ec0a6c29b444c53f542c94e9e00aa0da`.
Reviewed checker Git blob: `21f90f753852968cde0a28ee925efa1b90c1030a`.
The reviewer independently derived the following inequalities and ran
`python3 -I -B check_wilson_critical_comparison_budget_dec12.py`.
The checker exited zero with 180 exact assertions passed.

## Analytic audit

The inherited exact full mass-lowering factorization has a triangular
factor of determinant one and a factor supported on all twelve entries
at each bad site. Its accretive energy estimate gives contraction for
`h<=2q` and norm at most `h/q-1` for `h>2q`. The exact shear norm in
equation (5) is the larger singular value of the scalar two-block
comparison and also bounds the inverse shear.

The absolute determinant costs at most the bad-space dimension,
`12 #bad sites`, times the logarithm of `max(1,h/q-1)`. Taking the
Pfaffian square root yields the exponent `6 #bad sites` in (6).
In the complete source coefficient, complementary exterior duality
uses at most `min(12 #bad sites,12V-2k)` such singular values.
The triangular inverse, the two full row volumes, and the final square
root give exactly (7). Polynomial continuation applies at every
singular target because the comparison Pfaffian stays positive.

The physical smearing row contributes `N^(-1/2)` to its Euclidean
norm. All `2k` rows therefore produce `(Nq)^(-k)` with the original
`Z_*/|Z_m|` and all extra normalization factors retained. Equation (9)
only combines the inherited exponential tile budget with the exact
new determinant price: it does not extend the inherited probability
theorem to the enlarged mass range. The text states this restriction.

For the one-loop calculation, use the source's `u_mu=1-cos(k_mu)`.
The numerator `4 hat k^2-F` equals
`2 sum_(mu<nu)(u_mu+u_nu-u_mu u_nu)` and is nonnegative. The
coordinate moments are exactly `binom(2j,j)/2^j`. Their product
measure yields the three displayed moments `88`, `159`, `312`, so
the weighted denominator integral is exactly

\[
16(3\cdot88+2\cdot159-312)=4320,
\qquad \frac{2\cdot12^2}{4320}=\frac1{15}.
\]

Weighted Cauchy--Schwarz is applicable because the origin singularity
is integrable in four dimensions, as proved in the pinned one-loop
source. Its equality case requires a constant denominator on the
positive-numerator set. The explicit denominator is nonconstant on
that open set, so the final gap is strictly greater than `1/15`.
The sign and adjoint Casimir factor agree with the original source.

**Verdict: accept at the stated scope.** The note proves a comparison
budget and an exact Gaussian-order coefficient separation. It proves
no location of the interacting finite-thermal Ward root and no
nonperturbative remainder estimate. The retained source normalization
is essential to its vanishing implication. No gate or grade changes.

This is an independent internal AI analytic review, not external human
refereeing or formal verification. The finite checks support their
stated matrix and polynomial identities, not an interacting Haar
integral or a continuum construction.

Signed: ChatGPT GPT-6 Astra Pro `/root`.
