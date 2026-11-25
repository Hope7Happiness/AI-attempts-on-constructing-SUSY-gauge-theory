# Exact canonical source metric: reviewed C14 contribution

Human operator: Li Botao. AI calculation: ChatGPT GPT-6 Astra Pro, separate
agent `milestone_route_audit`; independent mathematical review:
`quartic_full_space_review`; integration: root. Date: 24 November 2026
(America/Los_Angeles). Issue #14. Base:
`a573a6a4aab8412655530317e6e4fae2dac7e617`.

## Result

[The proof](proof.md) derives the exact complete source Gram matrix
`diag(M,M^T)` from the original positive Wilson transfer density. For all
compact gauge configurations and `m>-1`, the original linear source satisfies

\[
\|\widehat{h\lambda}\|\le\frac{\|h\|_2}{\sqrt{m+1}},
\qquad
\left\|\widehat{(h_1\lambda)\cdots(h_r\lambda)}\right\|
\le\left(\frac2{m+1}\right)^{r/2}\prod_{s=1}^r\|h_s\|_2.
\]

Every original Majorana spinor and adjoint color is retained. Coincident
polynomials use the exact full source map with all contact terms. The result
improves constants in the existing physical-resolution theorem; it does not
enlarge that theorem's slice-local gauge-invariant source class.

For the complete bare scalar composite on a spatial torus, the physical
operator norm is the maximum of `Tr M(U)` and is between
`6 V_s/(m+7)` and `6 V_s/(m+1)`. Every gauge-invariant scalar identity
subtraction leaves norm at least `3 V_s/(m+7)`. Both spectral endpoints
are attained by actual physical sections. This obstructs a uniform bounded
operator extension to the bare coincident composite; it does not obstruct
renormalized distributions or energy-domain estimates.

## Evidence and review

- [Independent scope review](independent_review.md), with the exact input
  file hashes, normalization check and physical endpoint witnesses.
- [Author's exact replay](verify_transfer_car.py) and [receipt](certificate.json).
- [Independent complex, noncommuting replay](verify_transfer_complex.py).
- [Frozen-milestone audit](scope_audit.md) and the complete
  [75-criterion comparison](milestone_scope_snapshot.json). All criteria,
  weights and dependency lists agree between the two pinned inputs; the
  Wilson total is 40 in both.

Commands actually executed from this directory:

```sh
python3 -I -B verify_transfer_car.py
python3 -I -B verify_transfer_complex.py
```

Both pass in exact arithmetic. They are finite algebra checks; the complete
Wilson claim follows from the written proof and its explicitly pinned
transfer/source inputs. The separate review is AI review, not external human
refereeing or formal verification.

## Remaining estimate

The actual repeated source rows depend on gauge links at other times. Their
conditional terminal normalization and absolute coefficient norm are not the
same as the gauge-integrated physical thermal trace. Charged intermediate
sectors and physically scaled curvature/composite rows also need estimates.
The unknown interacting critical mass has not been located by this calculation.

These are the precise remaining C14 interfaces in proof Section 5. The current
packet supplies a bounded contribution to Issue #14; it does not close that
issue's entire work plan or milestone C14. No shared ledger or criterion is
edited. Wilson remains **40/100**.
