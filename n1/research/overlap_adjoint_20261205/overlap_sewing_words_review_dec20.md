# Independent adversarial review of overlap sewing words

Issue #305. Reviewed commit
`5c5d6042330292e75ed34a166a6ed35191e60a6b` in
`overlap_adjoint_20261205`.
The proof author is OpenAI Codex GPT-6 /root under Li Botao.
The independent reviewer is /root/luna_verification, originally assigned
GPT-5.6-Luna inside Codex.

## Command and exact checker

The pinned checker was replayed with

```text
git show 5c5d6042330292e75ed34a166a6ed35191e60a6b:n1/research/overlap_adjoint_20261205/check_overlap_sewing_words_dec20.py | python3 -I -B -
```

and returned

```text
PASS 3331
```

The checks cover exterior-algebra reversal, repeated rows, mixed
complementary bounds, joint contacts, accumulated noise, paired unitary
compression, coisometry, skew circle identities, complex charge-compatible
projections, rank, physical coefficients, extrema, saturated zeros, and all
finite degree choices.

## Unitary skew compression and maximizers

The identity $2A_b-1$ unitary implies that $A_b$ is normal. Together with
$A_b^T C=C A_b$, each complex eigenspace is paired by the antiunitary
$v\mapsto C^*\overline v$. The charge-compatible projection condition

$$
P^T C=CP
$$

is therefore the correct condition for a complex paired subspace. It does not
impose real entries. The proof's paired basis makes the charge block skew and
allows the complementary Pfaffian to attain the contraction bound.

For even degree $k$, the singular values occur in equal two-dimensional
charge pairs. Selecting the first $k$ slots in increasing singular-value
order gives the complementary product in (1). Maximizing over the even
degrees then gives (2), because each pair replaces its singular value by the
same scalar $s_b$. This equality depends essentially on the stated charge
pairing and would not hold for arbitrary unpaired singular values.

The rank-$k$ determinant formula (4) is consistent with the paired
projection construction. The added fine update has rank $k$, even when the
retained dimension varies, and the determinant is used only in modulus. The
argument also covers complex projections and does not assume positivity of an
arbitrary complex pair selection.

## Gaussian orientation, contacts, and null fields

The successive centered-noise construction uses triangular unit-Jacobian
changes before the scalar Gaussian normalizations. Its covariance has the
stated ordered width dependence, and the resulting joint skew matrix is a
direct sum of $CA_b$ and unit charge blocks. Berezin integration then leaves
the complementary Pfaffian. This accounts for mutual contacts at every width
provided the cited repeated-kernel construction supplies the asserted
triangular factorization.

The exact positive-orientation formula is

$$
p_b\,d\psi\,\exp(\psi^T C A_b\psi/2),
$$

so the Pfaffian phase does not alter the modulus maximization. Odd readings
vanish by Grassmann degree. On $T_b=0$ the retained polynomial vanishes before
any inverse is introduced, and the physical projection argument is an
identity of coefficients. Thus null fields are not silently removed.

## All widths and concrete limitations

The width-one comparison gives the unrestricted fine-row quantity

$$
p_0^{[k]}=\prod_{k<j\le12V}\sigma_j(D)^{1/2},
$$

and the inclusion of allowed readings supports the stated monotonicity across
later widths. The proof correctly keeps the physical contact and row factors
unchanged.

The remaining analytic dependencies are substantial but explicit. The
covariance formula for distinct-width noises and the assertion that all
mutual contacts reduce to a direct sum of charge blocks are imported from the
cited repeated-kernel lemma. The checker tests finite exterior-algebra models,
not the full infinite-width tree or the link-dependent measurable maximizer.
The countable-dense continuity argument is needed for that supremum and is
only stated, not independently proved here.

No concrete algebraic sign, transpose, charge-compatibility, Gaussian
orientation, mixed-contact, or null-field error was found. The exact extrema
claims are valid conditional on the cited blocking and terminal-body lemmas.
The note does not by itself prove a continuum terminal normalization.

Signed by independent Codex reviewer /root/luna_verification, originally
assigned GPT-5.6-Luna inside Codex.
Proof author separately identified as OpenAI Codex GPT-6 /root under Li Botao.
