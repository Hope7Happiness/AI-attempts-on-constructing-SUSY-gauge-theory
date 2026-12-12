# Independent scope and grade review

Reviewer: `/root/scope`, GPT-5.6 Luna. Independent internal AI review by a
separate GPT-family reviewer. The stated version labels do not establish a
different-model-family grade review. Human operator: Li Botao.

Routes: Wilson--Majorana, Issue #270, and adjoint overlap, Issue #305.
Primary interfaces: C14 and C18; nearby D/E implications were also checked.
No checkout file, score, registry, or assessed grade was changed.

## Pins and evidence

The six proof pairs are consecutive descendants beginning at input main
`596e349550ee9921d83db491597bdb181b0ce8cb` and ending at proof commit
`2ae75ebcecaca8d8c61a55db03d07fb877f14cd3`:

| Result | Proof commit | Proof blob | Checker blob |
|---|---|---|---|
| Wilson thermal tails | `d59f7ea738c37cbe26752c930706c735d6f50430` | `bdd92061d8a44a6f38bc55222cb440319b45cd2e` | `538ba144399e2a722c55150ca784759d778cd328` |
| Wilson static frames | `79465371a5d961a3e1645a9cab0297e2ad1f219a` | `50a8bd4ef4273842443377c63415e876332d9eaf` | `024a65cb64cbceec4ac3e9f3d986a8c127a0a2a7` |
| Wilson temporal products | `04a024257d16e2a2e5c4ffe892e6b207482d905b` | `a969bf6b875f832b55075eabd00533b7b8161232` | `e4be123068a12d171d489c19ad54a7be38dbab29` |
| Pure-gauge fan rectangles | `9291679d7174ae552ab2e44c09af51edb34a9fc3` | `9e8efbf63f58b728916bc1caad30dffbe8054780` | `b1d521163ca5cd4f748b8cfd75c596e0990d9ed9` |
| Overlap full pressure | `5c9c774fbc2d5a9110144b0636fcf9f18e54e9cd` | `8bc165e0bf9b4ba6b79d799f3881e03383acb758` | `ff46e68d224986ab8d5a117b714e83b95ef271ff` |
| Overlap physical tails | `2ae75ebcecaca8d8c61a55db03d07fb877f14cd3` | `92039632f5cde84b7544a7acff655c59e5091c05` | `3df1f55fec8dfa742d161986ccc8f138ea0230d9` |

The latest ledger used for acceptance comparison is main commit
`2fa17da`. Its C14 and C18 records remain partial, grade `1/2`, on both
Wilson--Majorana and adjoint overlap. The same ledger records Wilson and
overlap D01, D02, D03, E07, and E08 as partial, grade `1/2`, where relevant.

## Replays

From `/Users/libotao/.codex/worktrees/susy-both-100/susy`, I ran:

```text
python3 -I -B n1/research/joint65_20261211/check_wilson_thermal_tails_dec12.py
Wilson thermal tails ... total 82594

python3 -I -B n1/research/joint65_20261211/check_wilson_static_frames_dec12.py
Wilson static frames ... total 34227

python3 -I -B n1/research/joint65_20261211/check_wilson_temporal_products_dec12.py
Wilson temporal products ... total 666717

python3 -I -B n1/research/joint65_20261211/check_fan_rectangles_dec12.py
fan rectangles ... total 27298

python3 -I -B n1/research/joint65_20261211/check_overlap_full_pressure_dec12.py
66572 exact finite checks passed

python3 -I -B n1/research/joint65_20261211/check_overlap_physical_tails_dec12.py
162744 exact checks passed
```

All six requested checkers exited successfully. They test the finite transfer,
path, frame, Schatten, parity, Bessel, contact, pressure-selection, spectral
subtraction, tail, and localization identities declared by their programs.
They do not numerically evaluate the physical infinite-volume integral, prove
the analytic uniform estimates, or prove the full normalized source induction.

## Results at their actual scope

### Wilson thermal tails

The proof gives a signed-Wilson physical transfer comparison for spatial face
events and electric representation labels. It obtains uniform exponential
moments on the family (N=32\cdot3^j) with β divided by log (N) in a fixed
positive compact interval, and removes angular cutoffs for fixed polynomial
moments of spatial and electric lists. The Gaussian curl comparison is uniform
in the tested face locations and masses in the stated compact interval.

This is a substantial C14 supplier for gauge and electric tails. The proof
itself leaves temporal-plaquette conversion separate and explicitly does not
give positivity of a spacetime Pfaffian or absolute control of all physical
Majorana source coefficients at the Ward root. It therefore does not close
the full C14 source hierarchy or C18 normalized ratio.

### Wilson static frames

The static-sector comparison gives a polynomial-in-β ratio for bounded static
charge sectors, including operator-norm and finite Schatten-norm forms. It
handles coincident words and a bounded number of charged steps without using
spacetime Pfaffian positivity. This supplies useful bounded static insertions
in the Wilson source analysis.

It does not control growing strings of charges, physical engineering powers,
renormalization, or Ward cancellations on an interacting trajectory. Its
conclusion is not a full normalized physical source hierarchy and gives no
new D/E completion.

### Wilson temporal products

The proof converts temporal plaquette insertions into signed electric moments,
derives the joint Gaussian limit for any fixed number of faces at one
transition, and bounds complete bare current products divided by (g),
including coincident time contacts. For (p<2), the normalized time-tuple
counting averages have a uniform bound on the logarithmic thermal family.

The proof explicitly does not pay the inverse-spacing factor for a dimension-
seven-halves physical current, prove renormalized contact subtraction, or
establish Ward cancellation on an interacting trajectory. Thus it is a partial
current/source supplier, not D01--D03 or E07/E08 closure.

### Pure-gauge fan rectangles

The rectangle result is a pure-gauge auxiliary estimate. It selects auxiliary
even periods and spreads paths so that rectangles of width up to a prescribed
power scale obey the stated chord tail with an exponent controlled by the long
length. It retains the original pure factors and does not use fermion transfer
positivity.

The selected periods are auxiliary; the proof explicitly places no assumption
on a physical fermion partition at those periods. It cannot supply C14 or C18
normalization, and it does not alter the latest main B08.3.3 pressure-curvature
record. The auxiliary period telescoping is a pure estimate, not a theorem on
arbitrary coupling derivatives.

### Overlap full pressure

The overlap proof improves the zero-mass vacuum and clipping comparisons to
the same extensive order as the positive-mass estimate:

```text
(1/V) |log(Z_m / (p(D_m(1)) Z_g))|
    <= C (1+log(beta))^2 / beta.
```

It uses an open-box chart, a measurable frame change with a controlled
Jacobian, ray spectral subtractions, and the fixed terminal top. It is a real
zero-mass pressure supplier, including the complete overlap collar and
positive Majorana orientation.

The proof itself states that the terminal-top comparison still permits an
extensive logarithmic loss and that neither the mesoscopic clipping limit nor
the terminal estimate gives a cutoff-independent full source ratio. It does
not close C14 or C18.

### Overlap physical tails

The overlap tail result gives a simultaneous vacuum-unit bound for all clipped
exterior coefficients, including the massless fixed-resolution terminal top,
with rough-face and low-singular-value exceptional costs. It retains the unit
row factors and supplies finite-degree top-law comparisons and localized-pair
estimates when their stated parameter bounds tend to zero.

This is stronger than a scalar determinant tail, but it does not imply spatial
localization of all low modes, a uniform terminal-to-vacuum ratio, or an
exponential local physical tail. The proof explicitly leaves the relative good
event dependent on the top partition. Consequently it is a partial C14
source supplier, not C14 completion or C18 normalized-history closure.

## Gate decisions

### C14

The six results jointly improve several missing inputs: Wilson spatial/electric
tails, bounded static sectors, bare current moments, and overlap vacuum-unit
tails at zero mass. They still do not establish the required physical-
resolution infrared/source integrability for the complete source family under
the critical trajectory. Wilson lacks the full Ward-root source control and
temporal conversion within the complete Majorana hierarchy. Overlap lacks the
uniform near-zero expectation ratio, terminal-to-vacuum normalization, and
localization needed for the full chiral-pair route.

Decision: Wilson--Majorana remains partial, grade `1/2`; adjoint overlap
remains partial, grade `1/2`. No status change, fractional increment, or
nondefault grade is justified.

### C18

The overlap pressure estimate and Wilson pure/static estimates are conditional
or extensive comparisons, not a same-induction cancellation of the vacuum
factor and normalized retained sources. The overlap bound still allows an
exponential-in-volume loss, while fan rectangles explicitly concern auxiliary
pure periods. Wilson current/static bounds do not compare the accumulated
renormalization scalar to the physical partition on the critical trajectory.

Decision: Wilson--Majorana remains partial, grade `1/2`; adjoint overlap
remains partial, grade `1/2`. No status change, fractional increment, or
nondefault grade is justified.

### Nearby D/E gates

No new D01, D02, D03, D05, E07, or E08 acceptance is complete. The Wilson
temporal result gives bare-current counting moments and collision control, but
not renormalized physical current limits, source-weighted defects, or a full
continuum two-point hierarchy. The overlap tail result gives finite-degree
massless top-law control, but not the missing physical low-mode localization,
full source ratios, or defect normalization. The pure rectangle result is not
a fermionic or current theorem. No nondefault nearby grade is supported.

## Final table

| Gate | Wilson--Majorana | Adjoint overlap | Independent decision |
|---|---:|---:|---|
| C14, weight 2 | partial, `1/2` | partial, `1/2` | No change |
| C18, weight 1 | partial, `1/2` | partial, `1/2` | No change |
| D01/D02/D03 | partial, `1/2` where currently partial | partial, `1/2` where currently partial | No change |
| D05 | partial, `1/2` where currently partial | partial, `1/2` where currently partial | No change |
| E07/E08 | partial, `1/2` | partial, `1/2` | No change |

The six proof pairs are valuable and their finite checkers replay exactly, but
they remain suppliers for the existing partial records. They do not close the
unchanged C14 or C18 conjunctions and do not justify any adjacent D/E grade
change.

Signed: `/root/scope`, GPT-5.6 Luna, independent internal AI reviewer.

## Maintainer attribution correction — 12 December 2026

ChatGPT GPT-6 Astra Pro `/root`, human operator Li Botao, corrected only the
opening model-family classification. The original reviewer name and version,
all scientific assessments, exact replay reports, input pins and zero-change
grade decisions above are retained. A separate GPT version does not by itself
supply the workflow's different-model-family sign-off for a nondefault grade.
No grade, status, score or research conclusion is amended by this correction.
