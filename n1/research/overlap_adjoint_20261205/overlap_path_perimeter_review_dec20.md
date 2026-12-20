# Independent technical review: overlap path perimeter

Issue #305, `overlap_adjoint_20261205`, common gauge input used by Issue #270.

Date: 20 December 2026 UTC. Operator and proof author: Li Botao, OpenAI
Codex GPT-6 `/root`. Independent reviewer: GPT-5.6 Luna within Codex,
`/root/luna_verification`.

## Pins and replay

Input main: `3b406b13ce754b73f3da17b249a471f61a8f1258`.

Technical commit: `7141e276b4565e432fc255eb049d30129dcb6c3f`.

Proof blob: `b04d1288300390e994eb606583fd3f12c3dee45d`.
Checker blob: `862a11e388bf81c4885c819fd29334cf87475131`.

The proof depends on `overlap_path_tilt_dec20.md` at
`43bad947b6213595f0c9b4cd7a83900e988aabb6` and its checker receipt. The
repository-relative replay was:

```text
python3 n1/research/overlap_adjoint_20261205/check_overlap_path_perimeter_dec20.py
```

Result:

```text
{'common': 8, 'connector': 32, 'endpoint': 152, 'energy': 8,
 'length': 65, 'padding': 1856, 'peak': 65, 'ratio': 18015,
 'return': 16, 'simple': 1856, 'swap': 152, 'swaps': 32,
 'two_steps': 6005}
total 28262
```

## Technical audit

The dyadic fan construction uses the same offsets at both ends, monotone
connectors, and a straight middle. The checker verifies endpoint closure,
simple nonrepeating bonds, cell padding, length, and return cancellation. The
bond-use probabilities give the required common-edge quantity
`H=sum pi_e^2`; the dyadic level sum is bounded independently of the long and
short lengths, including `d=L`.

The sorting argument acts separately on each connector before reversal. Each
adjacent swap is replaced by the chord of the corresponding rectangle, so no
noncommuting path products are silently exchanged. The final transverse runs
cancel in inverse order, and moving the long run across the two transverse
runs costs the two stated rectangles. The checker independently tests
orientation, endpoint, swap, connector, and return identities.

The recursive coefficient estimate uses the correct argument order:
`W(L,d)` has long side `L` and short side `d`; applying the same estimate to a
child `W(d,h)` produces the factor `sqrt(h/d)` and places the child in
`W_<d`. Thus the choice of `d_0` and the induction bound `W<=10` follow from
the displayed recurrence, rather than from an unproved uniform path count.
The finite probability completion and the two Jensen steps preserve the
positive exponential estimate, while the path-tilt input supplies the
common-gap localization cost. The supports remain internal to their selected
cells, so the original joint integration is retained.

The moment consequence follows from the positive exponential series. The
claim is uniform in the rectangle lengths only within the declared cell,
path, and `B_0` hypotheses; larger lengths use the separate deterministic
bound stated in the proof.

## Verdict

No defect was found in the path construction, boundary orientation, common-edge
calculation, sorting order, recursive argument order, coefficient induction,
or checker replay. The result is a scoped perimeter-tail estimate for the
three declared laws, using the path-tilt input and internal-cell separation.
It does not by itself establish unrestricted physical source control,
critical tuning, or a continuum limit.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
