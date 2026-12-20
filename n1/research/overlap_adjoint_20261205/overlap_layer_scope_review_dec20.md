# Independent scope review: layer-comparison chain

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Issue: #305
Branch endpoint: `c768e8d58b70ff9def7c888389435a2e8a19ac7e`
Base: `28ec540ff1579f22cb030ea8956c8f987e67e9e7`
Date: 20 December 2026 UTC

Scope: the seven new `overlap_layer_{spectrum,tails,graphs,cost,electric,transfer,terminal}_dec20.md` proofs and their exact finite checkers. The layer-spectrum proof is inherited from the earlier base; the layer-cost proof is reviewed at its corrected rescaled-parameter pin.

## Pins and replay

| proof | proof blob | checker blob | replay |
|---|---|---|---:|
| spectrum | `d562e1dd000937f183eee203169fab318756050b` | `e1c8d3b51e8fd1637340f6d4c9d23e3730a43167` | PASS 4805 |
| tails | `c2bdef7722d4e562fb427f3273056f5c9db094dd` | `597e2189504dcb55ed489c01f4498070c5e1503b` | PASS 94252 |
| graphs | `942a7470069f209b10f99b02385d9fdc26471bb6` | `613890143b3c73067433e972bba85051de266c0d` | PASS 7679 |
| cost | `7a59d88c20d510fd0a510dbdbe06a6f5410abefc` | `a47fe50057295659b703e8b344e555c3a888b999` | PASS 17698 |
| electric | `798778ada38f3689359c435813d829ef881456b2` | `eb46268d3cea7c50b6a790f7168dded445261e3f` | PASS 29277 |
| transfer | `718d9f10c75a276fcf486a6149eda263faf4f58c` | `2fa97be53cdd8e529b3ee8673a83764bb99edd8e` | PASS 1904 |
| terminal | `9c699ce9d05a5b2278cdf08dcca0e34844ffce4e` | `0a05ef2142be3e0331f23ba7eac7f6786bffd868` | PASS 886317 |

Each checker was run individually with `python3 -I -B` from the corresponding source path.

## Chain scope

The seven results preserve the original one-adjoint-Majorana law, antiperiodic temporal spin, periodic spatial spin, admitted gauge links, contact terms, and zero sectors. They establish a conditional chain:

1. Layer spectrum gives occupation identities, pole products, centered contacts, and fixed-rank deletion control.
2. Tails gives simultaneous deleted-density bounds for all time cuts, including vacuum-null strata by zero extension.
3. Graphs converts site-cut determinants to boundary projection distances, including singular boundary (B) and interior-zero tests.
4. The corrected cost proof combines the spatial small-ball estimate with electric energy. Its auxiliary parameter is (v=u/(11C_2+5)); this repairs the earlier exponent mismatch and yields the claimed terminal suppression.
5. Electric compares link-cut scalar costs with total temporal plaquette energy and controls the repeated thermal reflection residual.
6. Transfer handles ordered centered readings, nonorthogonal rows, full Wick contacts, gauge projection, and the explicit auxiliary scalar.
7. Terminal decomposes all physical ternary paths into weighted slice readings and separates the corrected measure from the original law.

The finite checks establish the displayed algebra, signs, multiplicities, powers, and selected cyclic counts. The analytic chain remains conditional on the inherited Wilson gap, resolvent decay, coherent-sampling/path telescoping, Haar lower bounds, pressure/offset estimates, terminal normalization, and continuum-limit inputs.

## Acceptance scope

No grade change is justified for the requested gates.

- C14: The chain controls selected overlap/source coefficients and near-zero deletion costs. It does not prove the complete physical-resolution infrared/source integrability theorem for all retained topological and near-zero sectors.
- C18: It gives corrected-law and terminal finite-volume normalization comparisons, but not normalization control through the full induction and all normalized source ratios.
- B08.5: It retains the source domain and identifies a massless overlap endpoint condition, but does not identify the full renormalized soft-gluino coefficient with all induced higher-fermion terms and physical-unit conversion.
- D01: No convergence theorem for the specified renormalized gauge-invariant two-point family along a compatible interacting mass/coupling trajectory is supplied.
- D02: The finite-rank terminal/source bounds do not provide every higher joint physical source coefficient with full Pfaffian-minor and zero-mode control.
- D07: Antiperiodic spin signs, positive transfer pieces, and finite reflection algebra are retained, but reflection positivity of the complete continuum hierarchy through all mass/volume limits is not proved.

The corrected cost rescaling removes the specific earlier suppression defect, but it does not expand the chain's physical scope to any of these gates.

## Finding

`SCOPE PASS; no grade change.` The seven proofs form a coherent conditional layer-comparison chain under the original law. All seven exact checkers pass, and the corrected cost parameterization resolves its prior exponent issue. The chain does not close C14, C18, B08.5, D01, D02, or D07; their existing open/partial status remains justified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
