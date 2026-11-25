# C13: complete covariant local extraction

**24 November 2026. Human operator: Li Botao. AI author: ChatGPT,
GPT-6 Astra Pro, operator-extraction agent.**

- Task: the operator-extraction part of `stage40-wilson`,
  [Issue 27](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/27).
- Route and unchanged milestone: Wilson–Majorana, C13, weight two.
- Research input: `87d00813a98f6242ccf32d16198f39d3de8b7e2f`.
- File scope: `n1/research/stage40_locality_20261124/extraction/`.
- Existing inputs: complete compact fixed-background logarithm, original-variable
  coarse responses, the full 68-channel conservative tensor family, and the
  exact forest-change source identity.
- First missing estimate: an actual background-supported complete joint
  logarithm must be converted into covariant relevant/marginal lattice
  representatives with an explicit complete remainder norm.

The companion theorem fixes that extraction and proves its bounds under an
explicit complete locality premise. It does not replace that premise by the
previous patchwise response estimate. Every source, fermion degree, scalar
term, winding contribution, and original physical normalization is retained.
No score or ledger is changed by this packet.

The finite check reconstructs the complete quadratic curvature coefficient
of an eight-edge nonplanar SU(2) loop by ordered noncommuting matrix
multiplication. All six curvature planes occur. It checks all 171 quadratic
monomials in eighteen curvature coordinates, including the zero mixed-color
coefficients, against the separately computed signed lattice areas. This
tests the normalization and all 21 gauge tensors of the extraction; it is
not an analytic compact-integration or multiscale proof.

Executed command:

```sh
python3 -I -B n1/research/stage40_locality_20261124/extraction/verify_covariant_curvature_jet.py
```

Result: all 171 quadratic monomials passed, with 63 nonzero and 108 zero
coefficients. Every one of the 21 curvature tensors is nonzero in the
chosen witness. Eighty-four full matrix coefficients differ from those
of the exponential of the summed link generators; the computation retains
these noncommuting contributions. Reversing the ordered loop preserves
the complete quadratic trace and reverses every signed area exactly.
For a single Wilson plaquette the extracted fundamental-trace coefficient
is exactly `1/4`; its original prefactor `4/g^2` therefore gives `1/g^2`.

The coordinating agent supplies a separately attributed review and the actual
status of the locality premise. The present author does not review their own
claim as independent evidence.
