# Independent technical review of static separation

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Commit: `d7d5b96a9321b217a5ca90d2ea3758e6e37fd447`
Date: 20 December 2026 UTC

Reviewed blobs:

- `wilson_static_separation_dec20.md`: `5cbd9d58630035b782e143f20cee6e19aa3cf521`
- `check_wilson_static_separation_dec20.py`: `7c82b6700f00cc63242d9bd2805c9b5e5707243a`

Exact replay:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_static_separation_dec20.py
```

Output:

```text
{'lower spin sign': 4, 'strictly above cap': 3,
 'coupled spectrum': 3, 'highest channel': 3,
 'projection kernel': 3, 'annihilation': 16,
 'exact kernel': 16, 'no common support': 9,
 'thermal powers': 784, 'strict term': 3136,
 'other terms': 3136, 'connected complement': 379,
 'clear boundary rays': 9504}
PASS 16996
```

## Exact algebra

The checker verifies the coupled-spin eigenvalues, the highest-channel projection and its kernel, the determinant divisibility kernel for multiple partners, the thermal Hölder/arithmetic estimates, and the finite graph connectivity/ray argument. In particular, lower channels satisfy the negative-sign bound used in (4), and no finite channel or graph defect was found.

## Analytic audit

The separation conclusion is conditional on the following passages:

1. The original version required an unstated combination of the local-maximality inequality with the ratio (\tau_{l^{(p+t)}}/\tau_l=e^{o(h)}). The clarification pin below writes this common-competitor inequality explicitly, so this particular gap is closed.
2. The positive lower bound (\gamma) in (2) requires compactness over the finite capped local patterns and the allowed mass/coupling range. The checker does not establish that uniform gain.
3. Equation (3) uses the transfer Hölder estimate after division by (h), with (Nh\to\infty), and then passes fixed path combinations and their channel projections through the kinetic/spatial limit. This relies on the cited transport, local-flatness, and current estimates, including the unscaled current for the antisymmetric coefficient.
4. The simultaneous-kernel argument is valid for each finite set of partners once the individual highest-channel expectations vanish, but the tree conjugation and extraction of a positive limiting density matrix are analytic compactness steps not tested by the finite script.

The final propagation uses (p\le2), so the bound of at most (p) deleted partners is sufficient for connectedness. At the contact site (x), (k=l_x=p), so the coefficient (p/k) in the flow potential equals one; the final positive sign is consistent.

## Finding

No concrete sign, spin-factor, projection-kernel, thermal, or graph defect was found. The claimed exclusion of every other fixed occupied site is supported conditionally on the local-maximality transfer, uniform gain, and current/local-flatness limits above. No repository files were modified.

## Clarification pin disposition

The follow-up commit `456fd9711536fe368fef3ec41b08e86a5aa13780`, parent `eadb55ab0e92ecc9ab1ec85e25e69b92586f5373`, adds the missing common-competitor calculation. On the subsequence with

$$
\rho_N=h^{-1}\log\left(\frac{\tau_{l^{(p+t)}}}{\tau_l}\right),
\qquad |\rho_N|\longrightarrow0,
$$

every competitor of the modified bounded list is also a competitor of the original list, and therefore

$$
\frac{\tau_{l'}}{\tau_{l^{(p+t)}}}
\le \exp\bigl((\eta_N+|\rho_N|)h\bigr),
\qquad \eta_N+|\rho_N|\longrightarrow0.
$$

This explicitly supplies the local-maximality inheritance used in the contradiction. It also clarifies that the positive \(\gamma\) is required only on the fixed-partner subsequence, which is sufficient for the contradiction. The previous caveat about this particular unstated inequality is closed by the clarification; the independent uniform-gain and current/local-flatness caveats remain.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
