# Independent technical and scope review: Wilson forest density

- Model: OpenAI GPT-5.6 Luna
- Agent: `/root/luna_verification`
- Operator: Li Botao
- Date: 19 December 2026 UTC
- Issue: #270, `november-majorana-source-pressure-20261201`
- Reviewed commit: `0ba66701471f66b9cff9017b3a1c36733e412ac6`
- Declared main input: `5499556fc6ed37878882ba07fe82be77ec0047fc`
- Exact-blocking input: `stage30_20261124/wilson/exact_blocking.md`, blob `e002bf79664cbee709479407f7ae9a9728935fc1`
- Reviewed paths:
  - `n1/research/november_majorana_transfer_20261201/wilson_forest_density_dec19.md`
  - `n1/research/november_majorana_transfer_20261201/check_wilson_forest_density_dec19.py`

## Command and result

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_forest_density_dec19.py
```

Result: `42988 exact checks passed`.

Captured categories include `ordered products 6642`, `thermal seam 6642`, `squared weight 6642`, `four distinct 353`, `four origins 353`, `partner 19768`, `clusters 12`, `anchored 12`, `tag exponent 1212`, `Fourier exponent 1212`, and all contact checks.

## Technical audit

### All-degree cell constants

The cell majorants in (1) correctly combine the forest-graph factor $(b^{-5p/2})$, at most $(\lfloor p/2\rfloor)$ freely moving clusters, and the anchored gain when a nonzero outgoing list has $(\Lambda_X<b)$. The displayed exponents are exact for $(1\le p\le12)$, including odd $p$. Large-label sums are geometrically convergent for $(b\ge A\beta)$, and constants can be chosen uniformly over the finite degree range. The checker confirms these exponent inequalities.

The proof remains conditional on the graph-density estimate for the full signed Wilson integral and its all-label Fourier dimensions; the finite checker does not reproduce that analytic input.

### Degenerate neighbors and root constraints

The exact blocking input retains all fine variables and states that its conditional Haar fibers need not factor. Its Grassmann identity is polynomial through zero modes and arbitrary ordered source insertions. This supports the density’s use of full kernels, contacts, and saturated sectors. The forest-density argument correctly handles repeated endpoints, shared incoming bonds, and the $n\ge2$ fact that the four targets from one cell are distinct. The nontrivial-representation-at-a-single-vertex cancellation is applied before absolute values, so degenerate neighbor configurations are not incorrectly counted as independent.

### Full original kernels and seam signs

The cited exact-blocking equations preserve the negative exponent, charge divisor, complete (D_W(m)), all original source rows, and temporal antiperiodic signs. The density proof keeps the numerator spin η and uses (S=Z_4/Z_\eta), with the physical conversion (Z_4/Z_1) explicitly separate. The exact contact expansion (3)--(5) has the correct cross-term sign and no extra fine Pfaffian division; the checker verifies the toy unintegrated, left-source, and unit-integral identities. No seam-sign or normalization contradiction was found.

### Scope of (6)--(8)

Equation (6) gives conditional fixed-radius exterior-algebra control when $\Delta<1$; its logarithm and division by the scalar $P(W,0)$ are valid because the stated real pointwise bound keeps $P$ away from zero. Equation (7) correctly replaces the fixed smallness condition by a growing-resolution weighted norm and retains the explicit contact Gaussian. Equation (8) gives only subextensive log norm per terminal site in the physical-spin window $N^\delta\le b\le N^{1/4-\delta}$; it does not imply $\Delta<1$ at fixed $n$ or a positive fixed-degree physical limit.

The claimed full C14/C18 implications remain open: no critical trajectory, arbitrary fine-history spectator control, physical operator renormalization, or continuum/volume theorem follows. The signed density is controlled only after the specified fine-link integration and in the stated thermal units.

## Verdict

**Conditionally acceptable as a Wilson forest-density/source lemma; no blocking local error found.** The checker passes 42,988 exact checks, and the exact-blocking source supports the complete kernels, seam signs, contacts, and zero-mode polynomial scope. The analytic graph-density input and the physical C14/C18 closure remain conditional/open; no score change follows.

Signed: OpenAI GPT-5.6 Luna, `/root/luna_verification`, under operator Li Botao, 19 December 2026 UTC.
