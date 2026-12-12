# Independent adjoint-overlap pressure/scope ledger review

Human operator: Li Botao.
Reviewer: OpenAI GPT-5.6 Luna, distinct internal GPT reviewer. This is not external human approval and not approval from a different model family.
Date: 12 December 2026.
Issue: #305, adjoint-overlap route.
Audited tip: `b9cc7ddd06a9481f6720a9bb77d3bdda101db671`.
Base: `27a1f7ceeaf530c5507ea4d5674a9faf37d64b9c`.

The base-to-tip change is exactly 14 files and 3,351 inserted lines: seven proof/checker pairs. No repository files, grade files, or external systems were changed by this review.

## Immutable artifact ledger

All listed blobs are the exact bytes at the audited tip.

| Proof | Proof blob | Checker | Checker blob | Verified proof commit |
|---|---|---|---|---|
| `overlap_four_currents_dec12.md` | `76db072f6aa57ef84d36511481959580be62b23d` | `check_overlap_four_currents_dec12.py` | `d4e8cf22febeb1bd8eaa2457f037b1b41de4e993` | `b9cc7ddd06a9481f6720a9bb77d3bdda101db671` |
| `overlap_large_frames_dec12.md` | `2329ed4ed2b03197588092f2a03a57d37b38b7fb` | `check_overlap_large_frames_dec12.py` | `0f0e1d86c8619690ec7d428328cc13a39427fce8` | `5e004b513c8b770cb243f12080a55533bebfed5e` |
| `overlap_low_pressure_dec12.md` | `30ce1de85f69981e1420aa98f6262a5bd2394123` | `check_overlap_low_pressure_dec12.py` | `56924ef8db89a9ddd96ca0e977e481984cbf90af` | `78868f967934a0407dc517ed4331fd2424d14520` |
| `overlap_massless_marks_dec12.md` | `5d0cf114c43cd71d4a5d0ef555763153b13dc759` | `check_overlap_massless_marks_dec12.py` | `5fa638ef5d6a26998096594bd48070293b82b903` | `6d482a8f2d7fd82ed698beda1e1ff538ba65445a` |
| `overlap_pressure_integral_dec12.md` | `3dad27f47c9e05e54561ec52d9cb3b9b69fe1d5d` | `check_overlap_pressure_integral_dec12.py` | `80307908c9034188378694d0a68ce34b2092061e` | `f6a299f7ee20a7e17f70c601d8e456318fc0f54c` |
| `overlap_quadratic_pressure_dec12.md` | `4bc500ff62b9341f393e884095f4fc19c1f15b34` | `check_overlap_quadratic_pressure_dec12.py` | `b8dda4766bb96b305f20398c86194f51bc255008` | `16ec45c23aa836428c0f20e2c5e948104ce7c4ae` |
| `overlap_transverse_transport_dec12.md` | `c8fe8cd4573bc29961c4aade5e47efafc16ccd54` | `check_overlap_transverse_transport_dec12.py` | `9307fd6c849f1f70bae4570d0f31401be746d28a` | `df7596cbc11f3d3c421a8212630a3d9fc3de5dfa` |

Each proof commit above is an ancestor of the audited tip. The four-current proof commit is the tip itself. The other six proof commits were checked with `git merge-base --is-ancestor`.

## Portable checker replay

Run from the repository root, with immutable tip bytes:

```sh
for f in \
  check_overlap_four_currents_dec12.py \
  check_overlap_large_frames_dec12.py \
  check_overlap_low_pressure_dec12.py \
  check_overlap_massless_marks_dec12.py \
  check_overlap_pressure_integral_dec12.py \
  check_overlap_quadratic_pressure_dec12.py \
  check_overlap_transverse_transport_dec12.py
do
  python3 -I -B - < <(git show b9cc7ddd06a9481f6720a9bb77d3bdda101db671:n1/research/joint65_20261211/$f)
done
```

All seven commands exited with status zero. Final assertion totals were:

| Checker | Total |
|---|---:|
| `check_overlap_four_currents_dec12.py` | 8,321 |
| `check_overlap_large_frames_dec12.py` | 14,992 |
| `check_overlap_low_pressure_dec12.py` | 5,816 |
| `check_overlap_massless_marks_dec12.py` | 8,845 |
| `check_overlap_pressure_integral_dec12.py` | 16,307 |
| `check_overlap_quadratic_pressure_dec12.py` | 19,705 |
| `check_overlap_transverse_transport_dec12.py` | 17,354 |

## Proof-by-proof scope

### Four-current coefficient

The proof keeps the original positive-Majorana overlap law, full Haar integration, original collar and seam, $0\le m\le1$, and the same Gaussian comparison. It derives the complete ordered four-current coefficient, all three fermion pairings, all three curvature pairings, complementary Pfaffian minors on nullity-four fields, and a massless marked-field representation.

Its comparison error is

$$
 C\left(\beta^{-\epsilon/6}+b_m+b_m^2\right)+o(1),
$$

with the positive-mass conclusion restricted to $m\beta^{\epsilon/2}\to\infty$. At zero mass, $b_0$ is defined by a nonnegative weighted projector/mark integral. The proof explicitly does not bound this spatially weighted projector by a vanishing quantity in the original massless family, and does not control continuum smearing with growing coefficient norm. It is a local four-component coefficient result, not full massless normalization.

### Large frames

The proof constructs selected pure-gauge/common-frame events, removes the spectral cutoff, and bounds clipped determinants and frame deformation at subleading pressure cost. It gives a selected-event massless bound and uses monotonicity of the clipped-to-actual product in $m$. It does not prove that the selected event has the required probability after the full overlap Pfaffian tilt, nor does it bound the full interacting massless denominator/source ratio.

### Low spectral pressure

The proof cancels the low spectral contribution to the clipped-overlap pressure difference, including the noncommuting resolvent remainder, and obtains an absolutely controlled pressure error. Every exceptional condition is imposed on the original links independently of mass. The proof explicitly does not exchange a small-mass limit with the gauge integral.

### Massless marks and curvature moments

The proof controls four curvature moments and reduces a massless two-current quantity to a conditional one-soft-mark odds ratio, including singular strata and hard/soft tails. It retains the full multiplicities and conditional probabilities. It explicitly supplies neither a bound on the required $P_2/P_0$ growth nor an inference of that ratio from vacuum pressure. The massless implication remains conditional.

### First pressure integral

The proof establishes absolute convergence and uniform integrability of the first pressure-correction momentum integral at zero and positive mass, including the three possible pole configurations, and proves the original-denominator pressure coefficient comparison. It explicitly states that no uniform mass derivative of the pressure error follows; therefore susceptibility or a mass-finite-difference quotient is not controlled.

### Quadratic pressure

The proof extracts the first fermion pressure correction in the original gauge integral, with the same original denominator, Gaussian covariance, curvature localization, exceptional-set estimate, and singular-field treatment. This is pressure control. It does not produce a physically normalized complete source functional, a massless current ratio, or a full scale-induction step.

### Transverse transport

The proof controls long pure-gauge transverse transports and ordered rotations beyond length $\beta$, with explicit cell, sewing, tail, and concatenation estimates. The final paragraph restricts the transfer to the pure gauge measure and explicitly imposes no reflection hypothesis on an interacting overlap Pfaffian. It therefore does not independently bound the massless interacting denominator.

## Unchanged original gates

The original criteria are unchanged.

| Gate | Required closure | Disposition |
|---|---|---|
| C14 | Physical-resolution infrared/source integrability; retained near-zero and topological sectors; controlled near-zero ratio/profile or a valid alternate normalization. | **Partial, $1/2$, unchanged.** The packet supplies pressure, moments, conditional marks, and local current tests, but not the required physical normalization or massless expectation ratio. |
| C18 | Extensive vacuum extraction; same-scale normalized retained-source bounds; no exponential-in-volume numerator/denominator loss. | **Partial, $1/2$, unchanged.** First pressure corrections are controlled, but complete normalized retained-source functionals and the full volume-uniform denominator comparison remain open. |
| B08 | Existing B08.1–B08.4 closure and B08.5 partial status. | **Unchanged.** No B08 completion or grade change follows. |
| D01–D05 | Physical two-point convergence, higher source coefficients, distributional/common continuum hierarchy, and a non-Gaussian witness. | **Unchanged.** These submissions do not establish the physical continuum hierarchy. |
| E07–E08 | Physically normalized complete Ward defect and local nonperturbative insertion expansion. | **Unchanged.** Pressure and transport estimates do not give the complete normalized defect or local expansion. |
| F gates | Global charge domains, adjoints, invariant domain, physical supersymmetry action, momentum-normalized anticommutator, same-chirality algebra, and vacuum. | **Unchanged.** No charge-domain or physical algebra theorem is supplied. |

No nondefault grade is assigned. No score, ledger criterion, or acceptance condition changes.

Signed scope review: **OpenAI GPT-5.6 Luna**, distinct internal GPT reviewer. This attribution is neither external human approval nor approval from a different model family.
