# Independent technical and scope review: Wilson forest graph

- Model: OpenAI GPT-5.6 Luna
- Agent: `/root/luna_verification`
- Operator: Li Botao
- Date: 19 December 2026 UTC
- Issue: #270, `november-majorana-source-pressure-20261201`
- Reviewed proof commit: `02b1bd9b71a12aade84bdeedd0ce704d6fb3ffd2`
- Declared main input: `5499556fc6ed37878882ba07fe82be77ec0047fc`
- Reviewed paths:
  - `n1/research/november_majorana_transfer_20261201/wilson_forest_graph_dec19.md`
  - `n1/research/november_majorana_transfer_20261201/check_wilson_forest_graph_dec19.py`

## Command and result

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_forest_graph_dec19.py
```

Result: `277415 exact checks passed`.

Category counts captured: `end 6642`, `prefix 111942`, `arm pieces 5000`, `short length 40000`, `dimension 728`, `triangle 728`, `large label 403`, `single charge 216`, `triplet product 1`, `positions 99602`, `terminal anchor 726`, `free cluster 11366`, `anchor attained 1`, `tail ratio 30`, `geometric bound 30`.

## Technical audit

### Path composition and arms

The base-three highest-place-first construction has the required prefix property: a partial digit move remains on one axis, while lower digits are not yet changed. Thus paths meeting at vertices have identical prefixes. The four terminal root paths are retained as separate leaves, and the selected-path union is a tree. The leaf/branch count gives at most (2(p_X+4)) arms, and (3) correctly bounds short digit-piece length by (14D), independent of forest depth. The checker verifies endpoint/prefix and arm-piece assertions.

The proof is conditional on the cited block/coisometry path convention matching this coordinate realization, including all seam signs. That source identification is stated but not independently reconstructed by the checker.

### Multi-arm representation expansion

The expansion keeps invariant contractions at internal marks until labels are selected. The triplet product rule gives (l-2q\le l'\le l+2q), and an internal mark with one nontrivial incident representation is forbidden by absence of an invariant vector. This correctly preserves the singlet-selection gain that would be lost by taking absolute values too early. The distinction between trivial outputs (no ((l'+1)^{k-1}) cost) and active outputs is consistent.

For (l>4p), every arm on the terminal edge has (l'>l/2), so the long-piece exponential pays the large terminal label. The finite checker confirms the stated dimension and triangle inequalities. Uniformity still relies on the imported graph-density/reflection bound for the complete Wilson Majorana integral.

### Absolute Fourier summation

For bounded labels, the at-most-(10p) active arms and (3) give a finite polynomial/length cost absorbed by (e^{-cL/\beta}). For unbounded labels, the long terminal piece gives (e^{-c b l/\beta}); Fourier inversion adds only polynomial ((l+1)^3) factors, so the label sum is geometrically convergent when (b\ge A_p\beta). The statement that the resulting series represents the continuous Haar density is valid on the finite compact edge-product space once the cited coefficient bounds are uniform.

### Anchored volume gain

The component count in (7) is sound: a component without a root or terminal leaf has at least two site leaves, hence $u\le(p-o)/2$. If a touched-cell terminal label is nonzero and total active length is below $b$, the component is anchored, yielding $u\le p/2-1$. Summing positions with total length in $q\beta\le\Lambda<(q+1)\beta$ gives a convergent polynomial-times-geometric series. Combining $b^{-5p/2}$ with $b^{2(p-o)}$ yields $b^{-p/2-2o}$, and the anchored case supplies the extra $b^{-4}$ in the uniform density error.

No combinatorial contradiction was found. The checker verifies the anchored counts and Fourier-tail fixtures, not the full graph-density estimate.

## Signed normalization and scope

The result is stated in $Z_4$ units and retains the numerator spin $\eta$, including the physical thermal choice; conversion to $Z_1$ requires the separate $Z_4/Z_1$ factor. It explicitly retains the original negative fermion exponent, Pfaffian divisor, seam signs, and saturation at fine Dirac zeroes. It does not bound variation of the signed integrand before fine-link integration, and it does not by itself prove the mass trajectory, unrestricted physical source normalization, continuum/volume limits, or supersymmetry-current/supercharge/vacuum clauses.

The density continuity assertion at singular fermion matrices and the graph-density input are imported premises. Therefore this is a conditional C14/C18 forest/source lemma, not full milestone closure or a basis for an independent score change.

## Verdict

**Conditionally acceptable as a Wilson forest/source technical lemma; no blocking local path, representation, Fourier-summation, or anchored-volume error found.** The checker passes 277,415 exact checks. The full signed-normalization and physical-source acceptance remains open beyond the stated integrated (Z_4)-unit result.

Signed: OpenAI GPT-5.6 Luna, `/root/luna_verification`, under operator Li Botao, 19 December 2026 UTC.
