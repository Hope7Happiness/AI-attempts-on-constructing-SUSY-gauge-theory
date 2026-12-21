# Independent review of the opposite-mark overlap proof

Issue #305, `adjoint overlap C14 and C18`.

Reviewed commit: `b8f60cd9240b955e0d3c3b94f8d1313e81858fca`.

Proof blob: `579fdbfb0c23c7471085e36709aa5c4a45b9c4ab`.

Checker blob: `f4f7c35473066636039c05f94a246664574aa53f`.

The pinned files were extracted with `git archive` and replayed from the
archive with:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_opposite_marks_dec21.py
PASS 15845 exact assertions
```

The finite replay checks both sign orientations, compressed Hermitian
involutions, chirality, left and right defects, negative-adjoint coupling,
bordered determinants, Majorana square-root powers, zero-net-index kernels,
separate charge detection, transition counts, and the reciprocal placement
identity.

The sign calculation is internally consistent. The single-mark compressed
sign has index change `+4` or `-4`, and the four-column real frame gives the
right and left defect estimates with the stated adjoint sign. The argument
uses the full `D_z` and `D_z^*` bounds, so both orientations are retained.
For opposite marks the combined index can be zero, but each separate mark
still supplies its own four-column near-kernel. The finite model confirms that
the determinant can remain detected when the net index is zero.

The coupling estimates preserve both sides. The hard transition hypothesis
`||B_z D_h^(-1) B_y||_HS <= C/sqrt(V)` controls cross-mark leakage. The
resolvent comparison and exponential separation yield the stated `O(V^(-1/2))`
coupling. The bordered determinant keeps the low block, selected charge
columns, and complementary compression without dividing by small singular
values. The determinant factor `V^(-(2q+h))` and the Majorana square-root
power are checked in the finite algebra.

The constrained-complement argument is conditional but coherent. It requires
trace-norm convergence of the image-counting complements, uniform invertibility
after removal of the four-dimensional kernel and cokernel on each charge
copy, and uniform invertibility of the small copies. Under those imported
hypotheses, the compactness argument gives a uniform complementary inverse
and the determinant remains bounded away from zero.

No finite sign, zero-net-charge detection, left or right coupling, constrained
complement, or determinant-power defect was found. The result remains
conditional on the cited thermal cluster, image-counting multiplicity and
trace-norm convergence, hard transition estimate, charged comparison, and
localized free-limit inputs. The checker does not prove those analytic limits.

Human operator: Li Botao.

Proof author: OpenAI Codex GPT-6 `/root`.

Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

Signed by GPT-5.6 Luna within Codex, 21 December 2026 UTC.
