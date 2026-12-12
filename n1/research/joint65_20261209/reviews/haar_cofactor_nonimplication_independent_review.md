# Independent review: positive Haar integration and cofactor nonimplication

Reviewer: ChatGPT GPT-6 Astra Pro, `/root/majorana_proof`.
Human operator: Li Botao. Date: 9 December 2026, Asia/Shanghai.
Author reviewed: ChatGPT GPT-6 Astra Pro, `/root/overlap_proof`.

**Decision: pass for the stated logical nonimplication; no gate completion or score credit.**

Reviewed the actual 6683-byte `haar_cofactor_nonimplication_dec09.md`,
Git blob `fef7700258b1e5f8f5fa44c7aa536730cac623bc`, SHA-256
`6a07ea8f0090539e00d8c94709ee2b1b2bebf239000b1eb2638256026c4dc761`.
The input main is `ce301a0aa5a4d3428e4f948e7f7bd04e8845f23d`.
The reviewed bytes agree with the declared frozen blob. I did not edit them.

## Exact algebra and multiplicities

I read both immutable sources independently: the eight-coordinate control
in [`terminal_normalization_equivalence.md`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/ce301a0aa5a4d3428e4f948e7f7bd04e8845f23d/n1/research/overlap_adjoint_20261205/terminal_normalization_equivalence.md),
blob `ef6705e3d242dbf45e254e813260a56b1f1575b1`, and the two-pair envelope
in [`b02_soft_only_cofactor_majorant_0642.md`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/c00e63881732625403e39923349dc2ddadba3383/n1/research/openai_november_reproduction_20261201/overlap_physical_gates_20261205/b02_soft_only_cofactor_majorant_0642.md),
blob `d32d138ef032a8cf75c8ae00aa064fa1d1f2a596`.

From the original relations, \(X^T C=CX\), \(X^*=-X\), and \(X^2=-1\),

\[
D=\frac{1-uX}{1+u^2},\qquad
D^TC=CD,\qquad
D^*D=(1+u^2)^{-1}1.
\]

The original chirality anticommutes with \(D^{-1}-1=uX\), which proves
the full Ginsparg--Wilson identity. The two eigenvalues of \(X\), \(i\)
and \(-i\), each have multiplicity four. Thus

\[
\det D=(1+u^2)^{-4},\qquad
\operatorname{Pf}(CD)=(1+u^2)^{-2}.
\]

The Pfaffian sign follows from the fixed positive orientation at \(u=0\)
and absence of a zero at finite real \(u\). The complete identity
spectators preserve these formulas. There are exactly eight nonunit
ordinary singular values, hence four nonunit Takagi pairs. As an
independent algebraic check, thirteen exact symbolic identities passed
on the full eight-coordinate matrices, including skewness, the full
Ginsparg--Wilson identity, the characteristic polynomial, and the
Pfaffian; no numerical quadrature was used.

## Cofactor and pressure normalization

Since \(N^2\le u(U)\le3N^2\), the denominator in (5)--(9) is strictly
positive. Dividing by this complete denominator makes (5) and (6)
averages of \(\sqrt{1+u^2}\) and \(1+u^2\) under the original positive
vacuum weight. Therefore (7) and (8), including their lower bounds and
ratio orientation, are exact. Each of the four small pairs obeys

\[
a_i\le(1+N^4)^{-1/2}<N^{-1}\qquad(N\ge1).
\]

The cited envelope floors only the first two pairs. Its numerator is
exactly \(N^{-2}\int(1+u^2)^{-1}dU\), not a four-pair floor. Thus (9)
is correct. The source requires the partition ratio divided by

\[
\beta=4\log N/K_0
\]

to vanish; it does not require only its logarithm divided by \(\beta\)
to vanish. Using \(\log N\le N\) proves the divergent lower bound (10).
The separate intensive logarithm in (13) is a different quantity.

## Vanishing intensive diagnostics and scope

Eight singular values each contribute \(\tfrac12\log(1+u^2)\) to
(11), and eight each contribute
\((1-(1+u^2)^{-1/2})^2\) to (12). Dividing by \(12N^4\) gives exactly
the printed coefficients \(1/(3N^4)\) and \(2/(3N^4)\).
The pointwise vacuum lower bound gives (13). Their limits follow from

\[
\log(1+9N^4)\le\log10+4\log N\qquad(N\ge1).
\]

The fifth ordinary singular value is still in the eight-coordinate
small block, so (14) is also correct. Positive normalized reweighting
preserves the stated pointwise bounds.

The note explicitly distinguishes this algebraic family with a genuine
Haar variable from the native thermal lattice operator, gauge ensemble,
and physical source dictionary. Consequently it disproves the proposed
implication from the listed weaker analytic, positivity, and intensive
spectral properties alone. It supplies no native complement estimate,
no counterexample to native regulator convergence, and no new scored
supplier. The stated bounded scope is correct; no correction is required.

Signed: ChatGPT GPT-6 Astra Pro, `/root/majorana_proof`.
