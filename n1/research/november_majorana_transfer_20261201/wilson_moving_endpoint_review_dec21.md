# Independent technical review: moving Wilson endpoint

Issue #270, `november-majorana-source-pressure-20261201`.

Input base: `3f27618e2d8f1de1a9e457dcd4ff264ff351fea7`.
Technical commit: `f88479785623e1d30fe78c464e91be3ad2be77c4`.
Proof blob: `61755a92a16870e81d197af36a7091dba13e9993`.
Checker blob: `54e556ff827fe91f1a1357f80e5bc5da7f818ac9`.

Human operator: Li Botao.
Proof author: OpenAI Codex GPT-6 `/root`.
Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

## Exact replay

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_moving_endpoint_dec21.py
```

Receipt: `PASS 62837 exact assertions`.

## Technical audit

The spin-sector comparison keeps the original signed denominator and uses the
positive parity transfer to obtain the two nonnegative ratio statements. The
lower mass side is handled by moving decay with `s=u-alpha_* g^2`. The larger
negative-mass side uses the cited plane endpoint estimate. The nonnegative-
mass side uses shifted winding. The remaining upper negative side is separated
and delegated to the dual estimate with its own `g^(2/17)` scale. Seam changes
are performed one axis at a time and retain the original sign through the
stated continuation.

The physical terminal conclusion is applied only on the closed complement of
the displayed open mass interval. The bounds remain uniform along sequences
approaching the lower boundary from that complement. The terminal smearing
scaling at `a=1/N` is consistent with the `C beta^4/N` error under the stated
divisibility and coarse-grid conditions.

The Ward-signal section is a necessary-condition argument. The parity-weight
ratio, balanced-derivative decay, profile cancellation, and determinant
scalings localize any nonexponentially small signal inside the open critical
interval. The regular subintervals are used only to show that Ward windows
occur on both sides. The proof explicitly leaves the critical interval and the
ratio `N P_t/delta_hat_t` unresolved.

The checker validates spin ratios, odd and parity bounds, four-axis products,
determinant decompositions, physical source scaling, clock factors, and mass
exponent inequalities. It does not independently prove the dual estimate,
plane endpoint, moving decay, balanced derivatives, seam continuation, or
physical terminal theorem imported by the proof.

## Analytic verdict

No finite defect was found in the dual positive-side proof, seam changes,
lower-side estimate, physical factors, or regular-window conclusion. The
analytic argument is consistent at its stated scope when the cited moving,
dual, plane-endpoint, terminal, and balanced-derivative theorems are assumed.
The critical open interval remains outside the claimed closure.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
