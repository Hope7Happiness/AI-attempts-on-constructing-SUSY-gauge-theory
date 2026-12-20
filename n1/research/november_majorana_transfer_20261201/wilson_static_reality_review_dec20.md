# Independent technical review of static reality

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Commit: `4d1815c464c3e24a554197099e35768af29ea6b7`
Parent: `2b84b9443101f5c9ec5a533d18d3429cc1fe61d7`
Date: 20 December 2026 UTC

Reviewed blobs:

- `wilson_static_reality_dec20.md`: `ab7dc320b0c43e88457c3a0989e714dc474bd68a`
- `check_wilson_static_reality_dec20.py`: `6076b4857177e4c6eb90c75a4b67aa67d050ec39`

Exact replay:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_static_reality_dec20.py
```

Output:

```text
{'subtracted transfer': 36, 'commutator ordering': 36,
 'Hessian scale': 16, 'force sign': 16,
 'static skew product': 17, 'root': 6328, 'recurrence': 6328,
 'unit endpoint': 6328, 'kernel removed': 8,
 'no spurious kernel': 1}
PASS 19114
```

## Algebra checked

The finite checker verifies both subtracted transfer identities on the stated noncommuting matrices, including the order of the inverse square roots. It verifies the factor and sign in

$$
b_i=hD_i\log v,
\qquad H_{ij}=-2(D_jb_i+D_ib_j),
$$

and checks the complex positive spectator matrix in the static skew-product calculation. The scalar recurrence, reciprocal root, endpoint, and removal of the spurious kernel are tested on the displayed finite diagonal models. Replay gives no finite algebraic counterexample.

## Analytic audit

The four possible issues have the following status. The transfer-to-reality argument is conditional on the inherited local-maxima, transport, flatness, and moment estimates; the checker does not independently reprove them:

1. **Transfer errors:** the proof invokes the cited derivative-word and high-ratio estimates and states the needed fixed-​j uniformity. This is verified only conditionally from those written hypotheses, not independently settled by the checker.
2. **High-ratio tail:** the proof explicitly applies the local-maxima tail to both columns and polynomial adjoint factors. No separate finite defect is visible, but the conclusion remains conditional on that cited tail estimate.
3. **Kernel and domain:** projecting (4) onto the kernel, dividing on (R\ge\epsilon), and sending ε to zero is a valid written spectral argument provided the finite-norm/no-kernel assertion is accepted. The checker tests only the diagonal model.
4. **Spectral support:** the coefficient-column bounds imply a single geometric bound

   $$
   \|X(H^jq)\|\le AB_0^j
   $$

   for every (j), with constants independent of the cutoff. This is what excludes spectral mass of (L=(1-R)^2/R) above (B_0).
5. **Functional calculus:** the subsequence Gram-form construction passes from polynomial functions of L to every continuous function of R on the original sequence if the stated uniform boundedness and kernel/domain assertions hold. That passage is written but not independently established by the finite checker.

The placement of (C^{1/2}) is internally consistent only under the stated hypothesis that (C) acts on fixed spectator slots, commutes with (K,B,T) before Gauss restriction, and is inserted after the singlet input is mapped into the pre-projection space. A general positive matrix not satisfying this commutation condition would invalidate the skew-product reduction; the proof does not claim that larger generality.

## Finding

No local sign, factor, matrix-order, or finite recurrence defect was found. The claimed vanishing of the imaginary part is therefore supported conditionally by the written transfer and spectral estimates; the checker establishes only the finite algebra and not the required uniform analytic estimates.

No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
