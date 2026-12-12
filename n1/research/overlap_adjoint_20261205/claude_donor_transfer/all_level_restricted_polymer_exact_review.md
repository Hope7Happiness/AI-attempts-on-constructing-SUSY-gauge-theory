# Independent review of the full restricted polymer supplier

Issue #305; task overlap-adjoint-20261205; regulator route adjoint_overlap.
Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/gate_audit`, distinct from author `/root/wilson_research`.
This is AI review by a separate agent of the same model family, not
external human refereeing or formal verification. No scientific score
change or nondefault grade is approved.

## Verdict and final proof pin

**Accept the stated deterministic, quantitative result on the specified
restricted complex-link tube.** The complete original operator has
gauge-covariant connected-support pieces with

\[
\|1-X_K\|_{2^{-1127},\rho}\le2^{4700},
\qquad \rho=2^{-8500}.
\]

The same full operators have

\[
\|X_K^{-1}\|_{2^{-62416},\rho}\le2^{70000},
\qquad
\left\|\tfrac12\operatorname{Log}X_K\right\|_{2^{-62416},\rho}
\le2^{69999}.
\]

The complete traced local potential has weighted bound
\(2^{319684}\) at rate \(2^{-62417}\). Its field-chart derivative
bound is multiplied by exactly the original \(C'_N\), under the
explicit chart-domain requirement in the final proof.

Reviewed file: `all_level_restricted_polymer_exact.md`.

- Git blob: `d864c50b17513bffbb069c867f52168bb0f0a515`.
- SHA256: `8ad24571da53feab5767a678cf0c3fa115a1d07c65a2f681018a277956dc23a3`.

The reviewer independently checked the operator, support, covariance,
and constant calculations. During review, the original cell-center
convention was restored and the field-chart images were explicitly
restricted to the proved real guard. Both corrections are present in
this final version. The previously accepted complex-tube proof and
all its review files remain unchanged.

## 1. Exact inputs and domain

| Input | Git blob | Audited use |
|---|---|---|
| shop_inputs.md | 702c4a357e063353c57ee7f4bc1b8eb57e514b17 | Definition E, full R1 majorants, Lemma A products, both applications of Lemma B, R3 and derivative Lemma C |
| fine_coarse_overlap.md | 1b539a40a85d8d5bb454d374f0840f19e37bf96d | H1--H3 and Theorem P(1),(2), complete local logarithm |
| centre_anchored_block.md | 598dca75ef51013c556072d94912ce19cb919814 | Original 81-site cells, center anchors, shortest paths and coarse triples |
| blocked_art_centre_block.md | a3712087c7557a6b353ded95e2d135195222bd24 | Lemma 5.2 full plain-transpose holomorphic normalization |
| all_level_evaluated_constants_exact.md | 816210cdf16e5e9bb1e5354a81910ccc835db410 | Analytic strip and complete symbol bound; real input and coarse art safety |
| all_level_complex_link_tube_exact.md | 39b8b77a3fb4b2320bfddb5720c1f2ca22af16e1 | Full independent-matrix tube, original branches, strict H2 estimate |

The first four route sources are pinned at
`0ae32e7b874cee486488de96dfae989af05de275`; the last two are the
exact reviewed continuations named in the proof. Their contents and
relevant source formulas were read directly. The author checker also
verifies every listed Git blob.

The base consists of all real fields satisfying
\(\max_P\|1-V_P\|\le2^{-7001}\). All entries in both independent
\(3\times3\) oriented complex link matrices vary in the tube.
The bounds are uniform over actual finite blocking levels, all
allowed finite thermal tori, and \(\mathbb Z^4\).

The full coarse sign expansion is separately constructed on an
\(8\rho\) neighborhood of its art-safe real base. The actual coarse
field has this safety from the already evaluated \(e'\le9e\)
comparison. Its membership in the same stronger input guard is not
assumed. This distinction is sufficient for the coarse polarity
expansion and is stated correctly.

## 2. Full entry majorants and first regrouping

At \(a=2^{-212}\), the complete strip estimate yields

\[
a+\log(1+8\rho)\le2^{-211},
\qquad
\sum_z\|E_b(z)\|e^{(a+\log(1+8\rho))|z|_1}
\le2^{204+4\cdot213}=2^{1056}.
\]

Here \(E_b\) is the original four-spinor coefficient. Its free
three-color identity is replaced by the full transporter, retaining
exactly twelve coordinates per site. Both ice-symmetrized path
terms and all axis orderings remain. The spinor row and column
factor two and color factor three are the original R1 majorants.
Hence the full art norm is below \(2^{1100}\).

At the initial level, all eight hops and the complete on-site term
are included:

\[
6e^a+48(1+8\rho)e^{2a}
\le12+192=204<2^{1100}.
\]

The proof explicitly justifies \(e^a,e^{2a}\le2\). The common
slack polymer bound is

\[
e^a+2^{2200}/256\le2+2^{2192}\le2^{2200},
\]

while its operator norm is at most \(1-2^{-10}\). These are
different norms, and their separate uses in Lemma B are valid.

For the first application,

\[
w=2^{25},\quad L=2^{252},\quad d=2^{-1120},\quad
|B|\le2^{1116},\quad d|B|\le1/16.
\]

The near and far terms retain the whole operator:

\[
\kappa e^{-a(L+1)}\le2^{2200-2^{40}}\le2^{-12},
\qquad u\le1-2^{-11},
\]
\[
12|B|e^{d|B|}u^w\le2^{1121-2^{14}}\le1/8,
\]
\[
w\kappa^w e^{-(a-d)(L+1)}
\le2^{25+2200\cdot2^{25}-2^{39}}\le1/8.
\]

Thus \(q\le1/4\), \(Q\le2^{1122}\), and the complete power sum
is bounded by \(\Sigma\le2^{1151}\). The polarity coefficients
\(0\le c_n\le1\) then give

\[
\|\varepsilon_b\|_{d,\sigma}\le2^{1100+1151-4}=2^{2247},
\qquad
\|P_f\|_{d,\sigma},\|1-P_f\|_{d,\sigma}\le2^{2247}.
\]

The relaxed bound \(2^{2300}\) is therefore valid on both required
fine and coarse domains. None of these estimates assumes that
distinct path matrices commute.

## 3. Original periodic cells, complete block and covariance

The final proof uses the source's exact cells and anchors:

\[
\Lambda_X=3X+\{0,1,2\}^4,
\qquad c_X=3X+(1,1,1,1).
\]

All 81 sites are retained. Inflating a coarse support means taking
the union of these complete cells. On the original periodic quotient
the cells remain disjoint, so the cardinality is \(81|S'|\).
The upper bound used in the proof follows. A coarse adjacency in
the infinity-distance graph yields neighboring fine corner or face
sites. Since each cell is connected, every connected coarse support
has a connected inflated support.

The original three-link path from \(c_X\) to the adjacent coarse
center lies in the union of its endpoint cells. This remains true
for a wrapped edge. When a spatial coarse direction has length one,
the two cells coincide and its whole wrapped triple lies in that
same complete cell. Each fixed thermal sign is retained; the product
of the fine signs along the triple equals the original coarse sign.
All shortest center paths and the Gram normalization depend only on
internal cell links. No exterior link is left outside the charged
support.

At the new fine rate \(a=2^{-1127}\),
\(81a\le2^{-1120}\), so this inflation preserves the coarse
polymer bound \(2^{2300}\). Coarse coordinates are assigned their
original center endpoints for the rectangular products; the fine
space and every one of its twelve coordinates per site remain.

The normalized block has 972 fine columns per complete cell row and
12 coarse coordinates. Its operator norm bounds every entry by two.
The full row and column entry-majorant sums are therefore at most
1944 and 24. The cell weight gives

\[
\|Q\|_{a,\rho},\|Q^T\|_{a,\rho}
\le1944e^{81a}\le3888<2^{12}.
\]

These are legitimate majorants of the rectangular maps. The product
proof of Lemma A uses only a common intermediate endpoint, positive
entry majorants and weighted connected unions, so it applies to
these maps without a dimension or volume correction.

For physical gauge transformations the adjoint matrices are real
orthogonal. At the original center,

\[
A_X(x^g)=g_{c_X}A_X(x)g_{c_X}^T.
\]

The full binomial inverse-half series transforms by the same
conjugation. Thus each normalized cell piece has exactly the required
endpoint covariance. The coarse triple pullback has the same
anchors. The tube is invariant under this physical gauge action.

Lemma B preserves piecewise covariance: the support cutoff selects
complete covariant pieces, and the near-term grouping takes all
twelve rows at each site. Sitewise gauge transformations commute with
that row grouping. Every far term is kept in the full telescoping
identity. The regrouping is an exact decomposition of the original
operator.

On a finite torus, equal balls are combined by disjoint whole-site
rows. For a fixed row there is no extra multiplicity from the other
centers. For a fixed column the number of contributing row origins
is at most \((2R+1)^4\). This establishes the same original
\(12|B|\) bound even when a ball covers the whole torus.

## 4. H1 and the second complete regrouping

Both terms in the lifted involution remain:

\[
\varepsilon_W=Q^T\varepsilon_cQ+\chi(1-Q^TQ).
\]

The on-site chirality multiplier can be charged by its spinor row
and column factor two on the existing support. It adds no new site
weight. Consequently

\[
\|\varepsilon_W\|_{a,\rho}
\le2^{2324}+2e^a+2^{25}\le2^{2325},
\]
\[
\|1-X_K\|_{a,\rho}
\le\tfrac12(2+2^{2325+2300})\le2^{4625}\le2^{4700}.
\]

This proves the connected-support and covariance parts of H1 on
the stated tube. Combining it with the accepted H2 is legitimate.
For the second Lemma B application,

\[
w=2^{7200},\quad L=2^{8400},\quad d=2^{-62416},
\quad |B|\le2^{62408},\quad d|B|\le2^{-8}.
\]

The complete support tail and the near-term contraction satisfy

\[
\kappa e^{-a(L+1)}\le2^{4700-2^{7273}}\le2^{-7173},
\qquad u\le1-2^{-7173},
\]
\[
12|B|e^{d|B|}u^w\le2^{62413-2^{27}}\le1/8,
\]
\[
w\kappa^w e^{-(a-d)(L+1)}
\le2^{7200+4700\cdot2^{7200}-2^{7272}}\le1/8.
\]

They imply \(q\le1/4\), \(Q\le2^{62414}\), and
\(\Sigma\le2^{70000}\). The full Neumann series therefore has
that polymer norm bound. Keeping every coefficient \(1/n\) in the
original logarithm series gives its bound \(2^{69999}\).
The same global branch was already fixed by the strict operator
bound on the tube; no background-dependent logarithm is chosen.

On \(\mathbb Z^4\), the spatial polymer decomposition is understood
entrywise with uniformly summable row and column majorants. It defines
the original bounded operator. The additional series over powers
converges in operator norm because its polymer norms are summable.
The proof does not incorrectly require operator-norm convergence of
finite spatial exhaustions of the identity operator.

## 5. Full local trace and field charts

Each finite-support matrix piece has its complete spinor-color trace.
Connected support and the original shell sum give

\[
\sup_z\sum_{S\ni z}e^{(d/2)|S|}\sup_{N_\rho}|T_S|
\le12e^{-d/2}h(d/2)\,2^{69999}.
\]

The factor twelve is the whole site dimension. With
\(c=d/2=2^{-62417}\),

\[
h(c)\le384(c-c^2/2)^{-4}
\le6144c^{-4}<2^{13}c^{-4}=2^{249681},
\]
\[
6\cdot2^{249681}\cdot2^{70000}
\le2^{319684}.
\]

The identical ball-count argument gives this bound on every finite
thermal torus. On real finite-volume fields, summing the pieces
recovers the full original \(\tfrac12\operatorname{Tr}\operatorname{Log}X_K\).
On the infinite lattice it defines the local potential family; no
global infinite-volume determinant or Fock vector is inferred.

The derivative statement correctly requires the original field
charts to take their values in the evaluated real guard. A derivative
bound \(Z\) and membership only in the older larger domain would not
justify this Cauchy estimate. On the stated charts, the source
composition argument gives exactly

\[
C'_N=N!\,(1+2^{N+8500})^N(1+2^N Z^2)^N.
\]

Thus the stated unsourced local scalar bound and Screen follow,
with all chart dependence shown.

## 6. Checks actually run

The author checker was read and independently run on the final proof:

```sh
python -I -B check_all_level_restricted_polymer_exact.py
```

It passes **70 exact assertions**. These use integer-exponent
comparisons and rational arithmetic, including every source pin;
no double-exponential integer or floating-point enclosure is needed.
The output is `all_level_restricted_polymer_exact_checks.json`.

A separate geometry checker was written and run:

```sh
python -I -B check_all_level_restricted_polymer_geometry.py
```

It passes **23,861 exact assertions**, pins this final proof, and
writes `all_level_restricted_polymer_geometry_checks.json`.
Its four-dimensional fixtures use coarse extents
\((2,1,1,1)\), \((2,2,2,2)\), \((2,2,3,1)\), and
\((2,3,3,3)\), with the original even temporal coordinate first.
Their fine extents are exactly three times these values.

The checker retains every one of the 81 sites per cell and all
twelve indices in its row/column capacities. It checks 672 complete
directed triples, including 36 triples with coincident coarse
endpoints, and 3,236 ordered neighboring coarse-cell pairs. It checks
the exact anchors, all charged path vertices, thermal seam signs,
support cardinalities and connectedness, periodic balls, and the
full column count when equal balls cover a whole torus.

These are finite checks of the displayed algebra and geometry.
Arbitrary-volume and all-level validity rests on the complete
analytic arguments reviewed above, not on extrapolation from the
fixtures.

## Remaining scope

The result supplies H1, the full inverse, and the unsourced local
logarithm on the restricted tube. It does not establish the physical
source family's H3 norm or normalization, nor H1 on the older larger
real domain. It does not estimate an integrated quantum measure,
an accumulated vacuum scalar under that measure, or source-integrated
C15 propagation. The current-level radius is not a common radius
in the original finest links after arbitrarily many composed blocks.

All scientific scores remain unchanged by this review.
