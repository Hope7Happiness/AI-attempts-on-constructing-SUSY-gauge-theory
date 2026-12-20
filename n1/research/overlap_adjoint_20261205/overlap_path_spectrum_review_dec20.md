# Independent technical review: overlap path spectrum

Issue #305, `overlap_adjoint_20261205`, adjoint-overlap C14 and C18 at B08.5,
D01 and D02.

Date: 20 December 2026 UTC. Operator and proof author: Li Botao, OpenAI
Codex GPT-6 `/root`. Independent reviewer: GPT-5.6 Luna within Codex,
`/root/luna_verification`.

## Pins and replay

Input main: `3b406b13ce754b73f3da17b249a471f61a8f1258`.

Technical commit: `aa0855ff0e20a981e18d6873c7d55e39a58c3b49`.

Proof blob: `57d5f49c6b4ec5ebba4025ce433e681c31cd3d2b`.
Checker blob: `479f3d31b048b28cddc5be8ca77387bbdbe5019b`.

Repository-relative replay:

```text
python3 n1/research/overlap_adjoint_20261205/check_overlap_path_spectrum_dec20.py
```

Result: `total 7758`, with all named checks passing.

## Technical audit

The first resolvent comparison separates the fourth-power truncation
`L_>` from the small bounded perturbation. Its rank and Hilbert--Schmidt
cost follow from `||L||_4^4 <= C V rho^4`. The weighted free resolvent bound
uses `(abs(x)+t)/|x-it| <= sqrt(2)`, and the perturbation is absorbed once
`ell^2 alpha/sqrt(t)` is small on `rho<=t<=1`. The copy multiplicity does not
enter this estimate.

The second resolvent estimate keeps the low free band `E_{2t}` on the right.
Dividing the weighted extension bound by `sqrt(t)` gives the stated
`sqrt(V t^4) eta_t` term; the deleted rank term is absorbed using `rho<=t`.
The checker covers both weighted inequalities, the fourth-power split, and
the low-band compression factors.

For the physical compression `P=F^dagger Pi_t F`, the exact row isometry
gives `rank P=rank Pi_t`, and the intertwining makes its range reduce the
lifted operator. The scalar resolvent separation across the two bands is
bounded below by `c theta`, so the Hilbert--Schmidt resolvent difference
controls cross-band leakage. The free low-band trace is `C V t^4`; absorbing
the bounded perturbation and applying Young's inequality yields
`rank Pi_t <= C V(t+rho)^4`. Monotonicity covers `t<rho`, and the total
dimension covers `t>1`.

The trace-norm comparison uses the positive shell differences and chooses
`theta=sqrt(eta_t)`. The free grid trace coefficient and the normalization
`12 Phi(0)=6/pi^2` are consistent. At fixed displacement, the row-product
replacement uses at most four ordered runs, each within the row transport
range, and the site trace-norm error is bounded by the displayed `eta_t`.
The exceptional event is charged by its normalized rank cost, including the
saturated terminal strata; the statement explicitly retains the absence of a
uniform inverse moment at physical height `1/N`.

## Verdict

No defect was found in either resolvent inequality, the compressed-operator
error and coefficient, rank absorption, uniform law quantifiers, trace
leakage, or fixed-displacement row replacement. The finite checker receipt
validates the stated compression, distance, gap, trace, and scale tests. The
result remains a physical-event spectral estimate and explicitly does not
provide a uniform inverse moment at height `1/N`; it is not by itself full
source-integrability or continuum closure.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
