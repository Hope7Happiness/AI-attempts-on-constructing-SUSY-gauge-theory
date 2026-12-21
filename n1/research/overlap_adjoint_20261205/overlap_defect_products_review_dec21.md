# Independent review of the overlap defect-products proof

Issue #305, `overlap-adjoint-20261205`.

Reviewed commit: `e0e161f38a770265ed91faa5ddb705a0b3b2a3c3`.

Base commit claimed by the report: `dfc756a0486892f97da2446a001cd213e541db0a`.

Proof blob: `65b96937d30778cb3f4bffd407e45f13c3cf1554`.

Checker blob: `be24adf3d20b68880cdce6240ca8fc6e9836650d`.

The checker was replayed from the pinned clean checkout:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_defect_products_dec21.py
PASS 46919 exact assertions
```

The finite replay checks the ordered Berezin contact sign, the equation
subtraction exponential, the determinant formula, lower-degree and excess
degree zeros, coincident rows, joint-noise Pfaffian conversion, nonzero
detector, marked-walk distance bound, thermal seam sign, the Cauchy constant,
the site-power identity, coupling powers, and the physical equation and row
powers. It does not independently prove the imported overlap locality,
physical blocking contact, collar smoothness, or gauge-integral estimates.

The degree and parity claims are consistent. Each defect has degree one or
three, so after subtracting all equation contacts, `k>l+3r` cannot be matched.
At `k=l+3r`, every defect must contribute its cubic term and the ordered field
coefficient is the stated determinant with sign
`(-1)^(3 r k+k(k+1)/2)`. The checker tests this sign for multiple values of
`r` and `l`, including the one-defect three-equation case. The positive
Majorana exponent and the retained cubic factor `-g^2(1-m)/4` are used with
the correct direction.

The marked-overlap estimate is also internally consistent. The source's
termwise bound gives the displayed `3072(1023/1024)^n` first derivative
constant. A differentiated path of length at most `2n+1` must contain the
marked link, which yields the endpoint distance constraint. The resulting
series is convergent, and the physical powers reduce exactly to
`g^r a^(4(r+l+h))`, cancelling the `V^(r+l+h)` site sums. The checker covers
the corresponding arithmetic over broad finite ranges and the seam walks.

The repeated-collar argument correctly keeps the weighted derivative rather
than dividing by a vanishing collar. Its conclusion is conditional on the
pinned bump derivative and overlap-gap estimates. The mixed-resolution
paragraph is likewise conditional on the cited physical contact identity and
joint-noise construction. The report explicitly leaves general residual
ordinary minors for `k<l+3r` uncontrolled, which is the correct scope.

No finite sign, degree, locality, thermal-support, coupling, or physical-power
defect was found. The result should be read as a fixed-list saturated-product
vanishing statement under its cited locality, collar, and blocking hypotheses.
It does not establish a continuum gluino equation, a renormalized supercurrent,
or control of the unsaturated residual source sectors.

Human operator: Li Botao.

Proof author: OpenAI Codex GPT-6 `/root`.

Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

Signed by GPT-5.6 Luna within Codex, 21 December 2026 UTC.
