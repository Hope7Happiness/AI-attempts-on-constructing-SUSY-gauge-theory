# Independent technical review: overlap path form

Issue #305, `overlap_adjoint_20261205`, adjoint-overlap C14 and C18 at B08.5,
D01 and D02.

Date: 20 December 2026 UTC. Operator and proof author: Li Botao, OpenAI
Codex GPT-6 `/root`. Independent reviewer: GPT-5.6 Luna within Codex,
`/root/luna_verification`.

## Pins and replay

Input main: `3b406b13ce754b73f3da17b249a471f61a8f1258`.

Technical commit: `35c83f9c7807d7d5b55741dfa2251f92cb0e851b`.

Proof blob: `14709116e59efe03680d5fddabf4e762c69ec956`.
Checker blob: `4751ed24138430ed035aada23cee848dda7ada42`.

Repository-relative replay:

```text
python3 n1/research/overlap_adjoint_20261205/check_overlap_path_form_dec20.py
```

Result:

```text
{'adjoint': 52, 'base': 52, 'blocks': 142, 'constant': 1362,
 'gap': 1900, 'high': 4112, 'last': 1362, 'low': 352,
 'means': 94, 'reciprocal': 142, 'root': 1362, 'square': 100,
 'triangle': 142, 'unitary': 94}
total 11268
```

## Technical audit

The forward-mean identity uses the free shift with the original spin seam;
conjugation cancels the seam sign. The dyadic sliding telescope is stopped at
the first scale `h>=1/u`, so the constant term is not summed beyond its
validity range. The reciprocal band weights and the two triangle exchanges
give the displayed relative form bound. The checker covers both adjoint hop
orders, means, dyadic bands, reciprocal arithmetic, and the unitary factors.

The logarithm of a local frame on a cube is supported on one segment or no
segment when tested by a straight path, so the segment estimate applies with
the shorter intersection length. The support and zero-extension do not add a
hidden path length. The block-norm Cauchy--Schwarz sum includes the bounded
number of nonempty bands and the reciprocal-scale sum, yielding the stated
`ell sqrt(R/beta)+ell^2 R/beta` bound. The same argument with a free shift on
either side preserves the ordering.

The sign contour uses inverse reverse hops and the adjoint linear variation
`[X_e, .]` with the opposite reverse-link sign. The eight-hop linearization
and quadratic exponential remainder have the stated orders. On the fixed
positive contour the free resolvent commutes with `Lambda`; the small-
perturbation Neumann series is uniform once `R<=delta beta/ell^2` and delta
is reduced. The contour statement is therefore a uniform open-neighborhood
statement, not merely pointwise at `z=1`.

The low/high compression is consistent: the free high singular value is at
least `1/2`, the perturbation leaves `15/32`, and enlarging the low projector
through height `max(1/R,4t)` gives the `(t+1/R)^4` count by min--max. The
weighted inequality correctly treats the low component separately and uses
the inverse weight only on the high compression.

The Wilson paragraph is explicitly restricted to the thermal-grid event and
to the stated real mass interval. The sign conclusion uses the positive free
mass sign and the no-zero interpolation on that event; it does not claim a
sign result for the complement or for the complete signed Wilson integral.

## Verdict

No defect was found in the sliding-means telescope, weighted block estimate,
support/compression argument, complex adjoint-hop linearization, contour
uniformity, or Wilson sign restriction. The finite checker receipt validates
the listed algebraic and block estimates. The result is a scoped relative
form and low-spectrum estimate on the declared frame event, with the Wilson
sign conclusion only on that event; it is not by itself a complete signed
measure, critical-trajectory, or continuum theorem.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
