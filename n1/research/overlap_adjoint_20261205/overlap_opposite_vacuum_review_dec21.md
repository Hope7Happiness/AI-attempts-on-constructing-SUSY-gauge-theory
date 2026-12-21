# Independent review of the opposite-mark vacuum comparison

Issue #305, `adjoint overlap C14 and C18`.

Reviewed commit: `17761424ea45106147b5a5bc55bdc73d843fdeaa`.

Proof blob: `6836a39657776177cb00f0e0d6433bfcf3221e59`.

Vacuum checker blob: `fdf189b704e71b727ef0e24c95e761b463132663`.

Required opposite-marks checker blob: `f4f7c35473066636039c05f94a246664574aa53f`.

The pinned files were extracted with `git archive` and replayed from the
archive. The vacuum checker returned:

```text
PASS 37196 exact assertions
```

The required opposite-marks checker returned:

```text
PASS 15845 exact assertions
```

Finite checks

The finite replay checks determinant-one shears with large entries,
nonorthogonal columns, exact row and column cancellations, the quadratic
Schur error, reverse chiral intertwining, singular `R_0` limits, asymmetric
normalization, opposite-sign products, charge neutralization, kernel-column
counts, complementary low factors, and all reciprocal exponent identities.
No finite placement, subspace, Schur, shear, sign, or power defect was found.

The admissible placement count is consistent. The hard-transition sum uses
the Hilbert-Schmidt square bound and the summable site weights. Removing
nearby pairs at threshold `A/sqrt(V)` costs `O(V^2/A^2)` and leaves a positive
fraction after the fixed finite-net union bound. The active-space dimensions,
mark count `m=j-d+k`, and cancellation of the original index are exact.

Analytic scope

The two Schur regimes are internally coherent. In regime (3), the stated
gap gives a bounded inverse on the complementary low block and the selected
couplings are uniformly invertible. In regime (2), determinant-one row and
column shears remove the noncommuting residual couplings. The normalization
`R=(1+T^*T)^(-1/2)` controls arbitrarily large residual skew blocks without
requiring a bounded `T`. The real-analytic opening argument then supplies an
open invertibility set and Fatou gives a positive mean determinant.

The conclusion remains conditional on the cited analytic inputs: uniform
image-counting and trace-norm convergence, clean-box and rooted-frame limits,
free local convergence, the charged-comparison response, the hard-transition
bound, and the measurable positive-probability subspace tests. The checker
does not prove those limits or the uniformity in the spectral/profile tests.
The proof explicitly remains silent on the complement of the stated tests.

No substantive defect was found beyond these imported analytic hypotheses.

Human operator: Li Botao.

Proof author: OpenAI Codex GPT-6 `/root`.

Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

Signed by GPT-5.6 Luna within Codex, 21 December 2026 UTC.
