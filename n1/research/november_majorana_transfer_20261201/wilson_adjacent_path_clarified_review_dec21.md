# Clarified independent review of the Wilson adjacent-path proof

Issue #270, `november-majorana-source-pressure-20261201`.

Reviewed commit: `f546769d9d5ecb7589122fd53d845cd98e22abf1`.

Proof blob: `95ccba62131f21d8fc488e60198ab5cb2e06c15d`.

Checker blob: `5bb50a38abc0411e5b7a62b00e56e23e02ecef7e`.

The pinned files were extracted with `git archive` and replayed from the
archive with:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_adjacent_path_dec21.py
PASS 90756 exact assertions
```

This is the actual source used by the joint proof. The replay checks the
explicit fundamental generator convention, doubled-spin symmetric weights,
zero-weight cancellation before averaging, full adjoint recovery, ordered
derivative bounds, thermal mixtures, noncommuting splits, logarithmic
connection, and Neumann truncation.

The previous receipt based on commit `e73c70ebd03c2271a1f8ddf3df4575ac0ec52471`
and blobs `b88d9780b63b21536f4b55f13bf16791ac67b1c5` and
`6ca50fb4755445cf2d7c177b99ea74b64c302cc7` was not the source used here and
is superseded by this receipt.

The zero-weight issue is resolved in the actual proof. The prefix generator
has fundamental operator norm one and eigenvalues `+i` and `-i`. The
integer-frequency generator therefore has fundamental weights `+1` and `-1`,
and doubled-spin weights `k-2j`. For `H-H(h)`, the zero weight is multiplied
by `1-e^0` before circle averaging. Every remaining shift has magnitude at
least the segment length. Full-group Haar averaging supplies the original
operator after the fixed-direction estimate. No finite or frequency
convention defect was found.

The result remains conditional on the cited thermal spectral path law,
one-step transfer estimate, critical products, and coherent-conjugation
bounds. The proof concerns the stated fixed local insertion next to the
selected time slice. It does not establish arbitrary inverse-spacing powers,
unbounded time iteration, or a continuum current.

Human operator: Li Botao.

Proof author: OpenAI Codex GPT-6 `/root`.

Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

Signed by GPT-5.6 Luna within Codex, 21 December 2026 UTC.
