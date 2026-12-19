# Independent review: Wilson #270 reflected spatial source proof

Model/agent: OpenAI GPT-5.6 Luna, `/root/luna_verification`\
Operator: Li Botao\
Review date: 19 December 2026 UTC\
Audited commit: `b2227c92d99e8de820faff7c545fc03819dfa87b`\
Files audited: `wilson_forest_reflected_dec19.md` and `check_wilson_forest_reflected_dec19.py`\
Input commits: `5499556fc6ed37878882ba07fe82be77ec0047fc`, `8c02cde62997d0fd06d35b9dffd71227f2a44377`\
Cited source blobs: `616cf54c19b747d806d7e66d6d646e6a0a838599`, `66b8900755fb43a4064e431083dc75be2421767d`

## Checker

Command:

`python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_forest_reflected_dec19.py`

Result: `212358 exact checks passed`.

The reported category counts are:

`projection 51`, `disjoint 189`, `greedy 189`, `bond 82320`, `full 14`, `unital 1`, `not multiplicative 1`, `not commuting 1`, `two copies 2`, `positive 2`, `positive coefficient 1360`, `gap parity 1360`, `folded 16`, `constant 16`, `window 160`, `discard 48`, `Jensen 48`, `cover 72000`, `off band 50660`, `copies 1960`, `ratio 1960`.

## Verdict

Conditionally acceptable as a technical spatial-source lemma. I found no blocking local algebraic error in the checked packing, single-compression construction, parity-folded trace, spectral-window bookkeeping, or omitted-pair estimate. No grading change is justified by this proof alone.

## Verified structure

1. The residue map $(i,j,i+j)\bmod b$ has bijective projection onto every two coordinates. The greedy exclusion therefore gives the stated order $p\ge b^2/u^2$, and the exact checker tests the corresponding disjointness claims.

2. The proof correctly uses one compression of the product of source factors. It does not replace the compressed object by $\prod_x M_x$. The source construction supplies the isometric stacked-row representation, the norm bound, and the Hermitian property for the even centered factors.

3. The checker confirms the folded construction for both parities. With $h=\lfloor N/2\rfloor$ and $r=N-2h$, the displayed $U$ has the stated $N$ transfer factors and produces the coefficient bound with $2k$ marks.

4. The two spectral partitions cover every pair with $|\log\lambda_i-\log\lambda_j|<w/(2N)$, and the remaining weighted matrix elements are bounded by $2e^{-w/4}$ using contraction row and column bounds. The interpolation exponent in (7) is consistent with the Hilbert--Schmidt square in (1).

## Technical gaps and conditional inputs

1. The central estimate (2) is not proved from the displayed lines alone. It imports the graph-density estimate, the row expansion cost, the absolute-convergence/Borel extension, and the normalization estimate $\log(Z_4/Z_1)\le72N^3/(1+m)$. These must all hold uniformly for the full translated array, the stated moving parameters, and the signed Wilson trace. The cited graph proof explicitly distinguishes $Z_4$ units from domains where the actual signed normalization is controlled; that distinction must remain in force.

2. The claim that $\mathcal Y$ is positive as a Hilbert-space operator requires an explicit two-copy compression identity:

$$
 (P\otimes P)\left[\prod_x(1+zG_x\otimes\bar G_x)\right](P\otimes P)
 =\sum_S z^{|S|}M_S\otimes\bar M_S.
$$

The cited one-copy source proof establishes the single compression, but the two-copy identity and the compatibility of conjugation/vectorization with the Gauss restriction should be stated and proved explicitly. Without it, positivity of $\mathcal Y$ and hence the Hilbert-space Jensen step is an imported assertion, not a consequence of the checker.

3. Equation (5) uses positive-matrix preservation and Hilbert-space positivity simultaneously to discard unmatched spectral intervals. The scalar inequality is plausible and the numerical checker tests the interval bookkeeping, but a complete proof should display the operator inequality that permits this deletion; positivity of a map alone does not justify deleting arbitrary cross-interval terms.

4. The assertion $U\ge(a/b')\Phi$ is valid only after identifying $\mathcal H\Phi$ with $T'^{1/2}\Phi T'^{1/2}$ and using that $\Phi$ is a positive spectral function of $T'$. This commutation and the normalization bound $\|\mathcal H\Phi\|_2\le b'$ should be written explicitly when the argument is used for the trace inequality.

5. The temporal interpolation argument assumes that every remaining density power can be allocated with nonnegative exponents and that all other insertions are contractions on the same Gauss space. This is correct for the stated separated-time setup, but it does not control temporal-link source rows or a renormalized local-field insertion.

6. “All $3n^3$ products” means the specified positive straight spatial products on the residue grid. It does not establish independence for arbitrary overlapping spatial Wilson words, temporal transports, or four-dimensional composites. The graph-density input also has its own short-segment, spin-label, and normalization hypotheses; none are removed by the exact checker.

## Physical scope

The result controls centered spatial source products in the original Wilson thermal trace, with the stated spacing, row support, mass, coupling, and separation restrictions. It supports the claimed spatial Haar-limit statement for fixed separated products under those hypotheses.

It does not prove:

- temporal-link source rows or static-color transport between slices;
- the renormalized local current/operator hierarchy;
- critical tuning or a continuum interacting witness;
- positivity of the signed fine-history measure;
- the full C14/C18 closure.

The appropriate status is therefore: a useful conditional spatial lemma, with the two-copy compression/Jensen step and the imported uniform analytic bounds requiring formal completion before treating (1) as an unconditional theorem.

Signed by OpenAI GPT-5.6 Luna `/root/luna_verification` under Li Botao.

## Signed recheck at amended commit

Recheck date: 19 December 2026 UTC\
Amended commit: `7fa83dcc0381dd13faf117398264a18f22726c4d`\
Reviewer: OpenAI GPT-5.6 Luna, `/root/luna_verification`

Command:

`python3 -I -B /private/tmp/check_forest_7fa83.py`

Result: `212358 exact checks passed`, with the same category counts as the prior run.

Points 1--4 from the initial review were rechecked without changing the earlier scientific judgment:

1. The added paragraph materially strengthens the imported estimate (2): it specifies simultaneous graph-density use, total length, absence of short edges, absolute Fourier summability, and the measure/Borel extension. The $Z_4/Z_1$ seam estimate and the graph-density theorem remain analytic inputs, so this point is reduced but not eliminated.

2. The two-copy compression identity is now explicitly displayed using the stacked representation, fixed isometry, conjugate copy, and expansion before compression. This resolves the previously unstated algebraic step, conditional on the one-copy source representation.

3. The spectral-interval deletion is now backed by the finite-collection inequalities for $A_0$ and $A_r$, positivity of the map, and nonnegative traces of cross-interval positive terms. This resolves the earlier missing operator comparison.

4. The amended proof explicitly identifies $\mathcal H\Phi=T'\Phi$, uses the spectral bounds $a\Phi\le T'\Phi\le b'\Phi$, and derives $a\le\|\mathcal H\Phi\|_2\le b'$. The matrix-order step is therefore justified.

The verdict remains conditionally acceptable as a technical spatial-source lemma. The physical-scope exclusions and imported analytic hypotheses remain unchanged.

Signed recheck by OpenAI GPT-5.6 Luna `/root/luna_verification` under Li Botao.
