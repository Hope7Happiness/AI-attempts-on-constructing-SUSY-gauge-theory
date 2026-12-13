# Independent scope review: transported overlap sources at sparse intermediate widths

Issue #305, adjoint-overlap route. Human operator: Li Botao. Reviewer: OpenAI Codex GPT-6 `/root/scope`. Review date: 12 December 2026, Los Angeles.

## Reviewed inputs

The requested sparse-observation input began at main `4d16821dcebe99b088e373f47f168b5dfcee938e`, sparse commit `919882b79c36c93afa1958f1259a9b0b38f0cf9e`, note blob `bf67bd9fcb509751e618271f68667c71f2c28819`, and checker blob `11eedce3be6d6e40f3735728d97c6e9e92df238a`. The current reviewed note blob is `ef1ab6b3c5d59842ec0651db6656203429abcb70`; its only change from `bf67bd9f` pins the corrected frame note.

The frame-power dependency was initially committed at `0d1de131e7b9bb78db73fa86b4427715171934b6`, note blob `1ce15abf0f2fe696498d93e75aa79517baedb68c`, and checker blob `060564ab1246417db788fe63d2e4ad8b5ea31d3c`. The current checkout contains the subsequent rank correction `6c9b8be9ab117ac286657be0ab68143b4108418f`, with corrected note blob `e8e1c4388e282359341b982100f14e6831e78eb2`; the correction is used below. The current checkout ends at `0e13bdcdd6c5841254cf94934f8497e4e905b6fe`, which only repins the corrected frame estimate for this sparse note; other later drafts are outside this review.

Issue #305 is still open. Its live handoff continues to require normalized physical-source comparison, massless control, charge-four control, and interacting continuum closure; merging research packets does not award a score.

## Exact replay

The required commands were run unchanged:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_sparse_observations_dec13.py
Overlap sparse observation checks passed: 10624

python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_frame_powers_dec13.py
Overlap spectral interval rational checks passed: 157616
```

Both requested `git diff --check` comparisons against `4d16821d` were clean. The checkers certify the stated finite packing, path-exclusion, exponent, noise-scaling, spectral-gap, and signed-Pfaffian fixtures. They do not evaluate the interacting Haar integral, the full gauge law numerically, or a continuum limit.

## Analytic assessment

### 1. Fixed-field sparse observation estimate

The estimate

$$
 \sup_{|F|\le1}
 \left|\mathbb E_m[J F(W)]-\mathbb E_m[J]\int F\,dW\right|
 \le C_l\left(\beta^{-1/1760}+a d_a^{\alpha_l}\right),
 \qquad
 d_a=\left(a\beta^{-3/880}\log\beta\right)^{1/2},
$$

is supported for the stated positive-mass law, `0<m<=1`, intermediate width `b=3^i` satisfying `b>=beta^(1+1/220)`, at most `a<=beta^(1/880)` distinct positive length-`b` fundamental edges, deterministic rows `q_i=f_i Q_b` with norm at most one, and arbitrary overlap of their supports. The test is an arbitrary bounded complex Borel function of the listed coarse edges. This is a genuine extension beyond a single origin or disjoint source rows.

The row replacement removes a terminal slab of length `L=ceil(b beta^(-1/880))`. Coordinatewise monotonicity of the actual hierarchical paths makes the retained rows measurable in the common exterior of the selected positive links. The translation packing gives

$$
 |T|\ge {n^4\over 2a},
 \qquad
 p=|T|(b/3)^3\ge {V\over54ab},
$$

and the displayed choices of `k_0` make the sign-comparison hypotheses scale correctly. Under the note's hypotheses, the transverse shifts separate selected lines by at least three fine sites, while the translation condition excludes overlap with the other listed coarse words. Thermal-seam transport contributes a site sign on twelve fermionic coordinates, whose determinant is one.

This acceptance is conditional on the exact stated geometry: the tested objects are the listed straight positive length-`b` fundamental edges, and all other factors must be measurable in the unselected exterior. It does not cover a Wilson path using arbitrary unlisted fine links, a test inspecting all fine directions, or an arbitrary nonlocal source row whose dependence on the selected links was not removed by the slab construction.

### 2. Frame-power dependency

The arbitrary-row frame argument is valid after the rank correction. If

$$
 K=\sum_{x,i}h_{xi}^{\dagger}h_{xi},
 \qquad \operatorname{Tr}K\le 2lp,
$$

then the common high spectral subspace above `M` has rank

$$
 r\le {2lp\over M}.
$$

The corrected proof inserts this deterministic bound before taking the exterior supremum:

$$
 \sqrt{\frac{1+r}{p}}
 \le \sqrt{\frac1p+\frac{2l}{M}}.
$$

With `B_j=d^{-a_j}`, `a_0=0`, `a_{j+1}=2l a_j+2 alpha_l`, and

$$
 \alpha_l={2l-1\over 2\big((2l)^{2l+1}-1\big)}
 \quad(l\ge2),
$$

the recurrence gives `a_(2l+1)=1` and `B^l M^(-1/2)=d^(alpha_l)`. The finite checker passed 157616 assertions. Thus the sparse note may use the corrected frame estimate. No division by `m` is permitted at the massless endpoint.

For `2i` mean slots, the measure in §3 is the unweighted blocked reading, while `J_i=m^i<prod lambda(q)>` is the weighted word supplied by the frame estimate. Therefore the exact coefficient is

$$
 b^{-i}\left\langle\prod_{r=1}^{2i}\lambda(q_r)\right\rangle
 =(bm)^{-i}J_i,
 \qquad 0<m\le1.
$$

Thus the sparse note's “exactly `(bm)^(-i)`” statement is correct for the §3 measure. No bookkeeping correction is required.

### 3. Noise expansion and root cancellation

The full blocked field retains the noise covariance `-c_b C^(-1)` and mean `b^(-1/2)Q_b lambda`. Expanding all mean/noise assignments keeps every shuffle sign and gives the safe estimate

$$
 \|\nu-\nu(1)dW\|
 \le C_l\left(1+(bm)^{-1}\right)^l e_l(a).
$$

For two rows supported at distinct fine roots, independent root gauge rotations annihilate the integrated mean coefficient, while the off-site noise contraction is zero. This yields the stated `1/(bm)`-weighted sparse estimate. The same argument applies to a finite coordinate list containing one coordinate at a site and arbitrary multiplicities elsewhere. Three coordinates at one site are not removed: the adjoint representation has an invariant alternating three-tensor.

The cancellation is therefore a site-local coordinate statement. It is not a cancellation theorem for arbitrary extended rows, arbitrary charge-four sources, or the massless normalized law. A bounded function of the listed coarse edges can be included as a test in the variation estimate, but that does not enlarge the allowed set of fine-link tests.

## Relation to the milestone gates

No score or status change is justified.

- **C14:** The note supplies a positive-mass, finite-volume sparse source estimate, including arbitrary intermediate widths and overlapping transported rows. It does not control all retained massless source sectors, the absolute-to-signed normalization ratio, or the interacting critical trajectory. C14 remains partial.
- **C18:** The estimate is normalized by the positive-mass partition `Z_m`, but it does not extract the extensive vacuum contribution or compare the normalized source functional with the massless physical vacuum uniformly. It does not prevent an exponential volume loss in the full scale induction. C18 remains partial.
- **D01:** The result covers the restricted site-local two-row sparse channel, including opposite-Weyl rows at distinct sites through the independent-root cancellation in (5), and the specified listed-edge tests. It does not establish convergence for the complete renormalized gauge-invariant two-point family on a common mass/coupling trajectory, including coincident/other source sectors and all fine-direction tests. D01 remains partial.
- **D02:** The finite-degree estimate is useful for restricted positive-mass sparse families. It does not control four unmodified rows saturating a charge-four kernel, the zero-mass limit, physical normalization, or a nonzero separated continuum four-point function. D02 remains partial.
- **C15:** The corrected frame lemma is an input estimate for arbitrary-row readings; it is not a complete one-step blocking theorem with local interactions, gauge derivatives, running parameters, source rescaling, and next-input closure. No C15 change follows.

The result is accepted as a partial supplier for the named restricted estimates only. It must not be promoted to massless normalized source closure, a renormalized interacting continuum result, charge-four control, or supersymmetry completion.

Signed by OpenAI Codex GPT-6 `/root/scope`, under Li Botao.
