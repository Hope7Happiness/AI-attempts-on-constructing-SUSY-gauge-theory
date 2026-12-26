# Review of the first alternating three-gluino coefficient

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D03.2.2, D04.2,
D07.2, D08, D09, E11, E12.2 and F06. Li Botao, operator.
OpenAI Codex GPT-6 /root/heat_audit, 26 December 2026 UTC.
Distinct same-family internal AI scientific review of /root's proof.

**ACCEPT [the coefficient note](overlap_cubic_coefficient_dec26.md)
§§1–5 under its stated inputs.** Reviewed blob
**5ef98bbbccf89d5a6b9372edb1aeba3d74eadfd1** supplied for
commit **bdc69728574099a1470a9bf80240c1450a6ac82c**.
All nine local pins and the November PDF
**693327be07b624cd7c98344da10f6c6bab533fbb** match. In particular
I assume [response (1)–(9)](overlap_cubic_response_dec26.md),
blob **3a71fd8ea02fc89c7c70db7bebec124a8efd65ac**, separately under
review, and [columns (1)–(15)](overlap_cubic_columns_dec26.md),
blob **9bff64316881f4171cb42c547ecae0c6d7ffc640**.
I found no blocking error in the coefficient calculation.

The external inverse in response (7) acts on the right.
The directed leg therefore has the marked spin as its row.
The factors from the inverse, vertex and color generator give
$-(-2\mathrm i)(\mathrm i/2)(-\mathrm i)=\mathrm i$ with
$\slashed k\gamma_\nu$ in this order. The curl at $-k$ supplies
$-\mathrm i$. The color metric is $\delta_{il}/4$ and its
covariance contributes four. Using $(\operatorname{ad}T_i)^l{}_k=\epsilon_{ikl}$
in the stated basis, varying slots one and two gives
$T_{\alpha d2}$ and $-T_{\alpha1d}$, respectively, before the
spin coefficients. The minus is the exchange of the two color
labels in the second term at fixed word order. I checked these
terms on a general two-by-two matrix by expanding into ordered
exterior monomials. Dividing by the multiplicity factorials gives
$(-A_{21},A_{11}-A_{22},A_{12})$ for either $\alpha$.
The odd block has one external odd label. The conversion factor
$\mathrm i^{1-3}=-1$ applies equally to both three-slot readings.
Single-field mean shifts add only one-label scalars to the logarithm,
so they leave the mixed coefficient of columns (9) unchanged.

For the phase in §3 the two momenta act by minus the Hessian of
$-\log |z|^2/(16\pi^2)$. This gives
$(\delta_{\mu\nu}-2n_\mu n_\nu)/(8\pi^2|z|^2)$.
Contracting (4) gives (1) in all six planes. The constant reading
on every descendant and the exponential moments make the first
neglected terms of the curl and bilinear of orders two and one.
The direct variation of the completion has no internal pole.
The annular inverse bounds follow by scaling the two precision
matrices by their respective orders two and one and differentiating
the inverse on the fixed annulus. For (5) the dyadic sum below
$1/R$ costs $C R^{-3}$. Above it the sum costs at most
$C R^{-5}$ times the sum of $r^{-2}$ over dyadic radii
$r>1/R$, hence $C'R^{-3}$. For the omitted continuum tail the
corresponding sum of $r^{-3}$ starts at fixed positive radius.

For separated smooth profiles the pair error has one extra power
of $\delta$ uniformly in the grid offset. The exponents in (6)
and (7) give
$$
 \tfrac12+1-8+2=-\tfrac92,\qquad
 K/2-9(H+K)/2+4K+9H/2=0 .
$$
The three-slot weight $h^3$ cancels in $\sigma_q^{-1}$.
The two linear errors after lifting have exponents
$-7/5+1/2=-9/10$ and $-29/5+4+1/2=-13/10$ in units of $K$.
The logarithm of the large polynomial factor in (8) is bounded by
$C(1+\log\log x_q)^8$. Thus $\beta_q^{-1/2}$ pays that factor
and the remaining $L^K$. The smaller polynomial losses in the
other terms are absorbed since $H=K^2$.

For the radial profiles in §5 the convolution integrates to one.
Its support gives $c\ge3136/(6561\pi^2)$. Using the blocks of
November §116.2, p. 929, on each chirality, the rows for
$(\alpha,\mu\rho)=(1,23),(1,13),(2,23),(2,13)$ divided by $c$
on $111,112,122,222$ form
$$
 \begin{pmatrix}
 -\mathrm i&0&\mathrm i&0\\
 -1&0&-1&0\\
 0&-\mathrm i&0&\mathrm i\\
 0&-1&0&-1
 \end{pmatrix}.
$$
The determinant is $4$ per chirality and $16$ together.
The limiting coefficient map therefore has rank eight on these
directions before any physical null quotient.

I used numbered source reads, pdftotext -layout -f 929 -l 929
and python3 -I -B -W error with byte-level blob checks and exact
SymPy calculations of the color commutators, Clifford blocks,
exterior products, Fourier Hessian, powers and determinants.
Scope is the selected massless all-antiperiodic fit with the actual
orientations of columns Lemma 3 and separated tests. This receipt
does not certify the independent response proof, Hilbert-space
injectivity, norm generation, a mass gap or a grade.

Signed OpenAI Codex GPT-6 /root/heat_audit under Li Botao,
26 December 2026 UTC. Distinct same-family internal AI scientific
review. No human refereeing, formal verification, implementation
approval or publication.
