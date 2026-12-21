# Independent review of the Wilson breaking-polygon proof

Issue #270, `november-majorana-source-pressure-20261201`.

Reviewed commit: `fd2a0c34530de29b48600c1cf78567073e18dfb1`.

Proof blob: `980ec4c7ab345365398c3fbcb58577254c62e033`.

Checker blob: `55fd4d759237806cd47e24a1e5d76e626a826282`.

The pinned files were extracted with `git archive` and replayed from the
archive with:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_breaking_polygons_dec21.py
PASS 373812 exact assertions
```

The finite replay checks time ties and orderings, extreme-gap cases, Haar
product-rule signs, current and clover weights, exterior overlap exclusions,
root-slot counts, reciprocal Holder powers, and the missing-site restoration.

The bounded Borel spectator reduction is mathematically well scoped. The
finite subdivision gives finitely many edge variables. Conditional Haar
averages preserve vertex gauge invariance and the product expansion separates
the fully Haar-averaged term from centered terms. Smooth central approximate
identities preserve gauge invariance and Haar means and converge in product
Haar `L1`, so the fixed-cutoff signed integral passes to the original bounded
Borel cylinders without a spin cutoff. Overlapping edges at different anchors
are handled by telescoping bounded cylinder factors.

All time orders include ties. A centered-factor-free term is assigned to the
cited fixed-volume and joint theorem. For a centered term, the listed
exterior arc has at least `N-(2R+2)/a-O(1)` steps. This gives the required
`N/3` gap at fixed `L` eventually and `N-C sqrt(N)` at `s=j`. The endpoint
interpolation can therefore be applied at either extreme, including two
distinct extreme intervals. The one-gap and two-slice or three-slice tie
cases retain the bounded local interval before applying the exterior estimate.

The signed contact and current calculations preserve the original ordered
product. Haar integration by parts leaves the derivative on the full action
and ordinary rows, with no derivative on the spectator after the stated
product-rule identity. The exceptional displaced bonds are removed and then
restored as independent spatial sums. Their normalized mass is `O(a^2)`.
The clover replacement, ordinary transport, current variation, and spectator
variation have the reciprocal powers displayed in the checker and in the
proof. The `p=3` current case uses the two-sided gap interpolation with
reciprocal sum `3/(2N)+1/4`, and the remaining Holder exponents close to one.

No finite time-order, tie, gap, signed-contact, current-weight, Borel-limit,
or reciprocal-power defect was found. The result remains conditional on the
cited tree-Ward identities, critical products, endpoint interval estimate,
polygon norm, local-sheet bounds, and finite-cutoff Berezin convergence. It
controls bounded spatially transported gauge spectators with fixed geometry
and fixed numbers of fields. It does not supply temporal field transports or
physical powers for renormalized local curvature products.

Human operator: Li Botao.

Proof author: OpenAI Codex GPT-6 `/root`.

Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

Signed by GPT-5.6 Luna within Codex, 21 December 2026 UTC.
