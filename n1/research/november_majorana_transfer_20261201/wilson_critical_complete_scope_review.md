# Independent cumulative scope review: Wilson critical-breaking continuation

Human operator: Li Botao.  Proof author: OpenAI Codex GPT-6, `/root`.
Independent reviewer: GPT-5.6 Luna within Codex, `/root/row_scope`.
The review is Codex-only; no external service, repository mutation, checkout,
branch switch, or reference update was used.

## Pins and replay

Earlier Wilson package and scope receipt:

`e1dc7adcd7354f623292858a175ddbafae19699e`,
`64917a51f5b26d19bb1e499e35c89e2d8212cbaf`,
`f3dcb1a3fd6c13e8cd2a1cff0c0583275dbb2a17`,
`36242b78c3725d2ec12b3c8c3c99ff5b175afa76`,
`c0886f9763e53703acc9172174269e22ec085c09`.

Continuation reviewed:

`b8f14dc898c73b9f4e04be77892b9c2a38876fa3`,
`f546769d9d5ecb7589122fd53d845cd98e22abf1`,
`29b4f587dbe5aa7ec6fb12fdb00820344aadc66b`,
`794dee2156f4a2c220caa983d6afc6982dd79403`,
`3fe259d0c4f9acf3950139fe6b8241724065842d`,
`10f2fd86329323aadeb673d03d81936e966a5838`.

Supporting independent review pins inspected: `281c1a21` (adjacent-path
frequency review and diagonal-power review), `1a408bb2` (first plane-count
audit), and `86a1b1fa` (preserved two-block review).

The exact archive replays were:

```text
e1dc7adc  check_wilson_critical_products_dec21.py  PASS 86254 exact assertions
64917a51  check_wilson_root_breaking_dec21.py      PASS 122919 exact assertions
f3dcb1a3  check_wilson_tree_ward_dec21.py          PASS 1016637 exact assertions
36242b78  check_wilson_edge_contact_dec21.py       PASS 335514 exact assertions
b8f14dc8  check_wilson_adjacent_polynomial_dec21.py PASS 42382 exact assertions
f546769d  check_wilson_adjacent_path_dec21.py      PASS 90756 exact assertions
29b4f587  check_wilson_diagonal_power_dec21.py     PASS 917544 exact assertions
794dee21  check_wilson_diagonal_joint_dec21.py     PASS 2439044 exact assertions
10f2fd86  check_wilson_diagonal_planes_dec21.py    PASS 3802458 exact assertions
```

The two inherited checkers requiring
`n1/research/joint65_20261209/wilson/check_equation_surplus_defect_dec09.py`
were archived with that dependency from their respective pins.  The tree
output separately contains `common prefix: 776466`.

The new checker blobs were:

`f7354f631082961f748b8fbbb24b4d920a3d34c8`,
`5bb50a38abc0411e5b7a62b00e56e23e02ecef7e`,
`79061c76acb79698a5ea88d60071fcf92e2f7ed6`,
`59cff8caa6e115aa73082aad00c2e722c3d9db6b`,
`4fb56cd2864e65c3b2578b27e8b1be08253b9959`.

The supporting adjacent-path review records checker blob
`6ca50fb4755445cf2d7c177b99ea74b64c302cc7` and its independent replay
`PASS 90598 exact assertions`; the pinned `f546769d` archive replay above
passes `90756` assertions after the subsequent checker additions.

The finite replays pass.  They verify the displayed algebra, geometry,
incidence, power, sign, and interval fixtures.  They do not independently
prove the imported thermal transfer, local-sheets, compression, concentration,
or physical-normalization estimates.

## Cumulative mathematical scope

The earlier package remains valid at its stated scope: exact ordered Berezin
contacts, singular and collision terms, saturated bounds for $k=l+3r$,
Taylor contact expansion for $k\le l+3r$, spatial-root bounds away from
macroscopic-root loss, and the tree-Ward estimate for the
$\mathcal B_0$ spatial-transport sector.  Edge contact reduces the
$l=k+1$ breaking to one undifferentiated diagonal contact.

The continuation adds the following restricted suppliers:

- `b8f14dc8` gives a one-time-step angular-derivative approximation for
  bounded-degree spatial words in the original signed thermal norm.
- `f546769d` gives the adjacent-path exponential estimate after full-group
  averaging and adjoint zero-weight removal, with the checker extended to
  symmetric powers through doubled spin eleven.
- `29b4f587` gives a power gain for the diagonal contact on spatial trees in
  the stated $q=1,p=2$ one-breaking sector, with no additional spectators.
- `794dee21` extends that diagonal estimate to the original simultaneous
  sequence $s=j$ for the stated compact smooth tree tests and to the stated
  fixed-volume order of limits.
- `3fe259d0` gives a fixed-volume plane-count route, and `10f2fd86` makes the
  inverse interval factor explicit for the sample-2 side and tests every
  normalized interval assignment.

These results address a selected one-surplus contact sector.  They do not
establish the full ordinary sector: the proofs retain fixed bounded numbers
of rows, special spatial-tree transport geometry, fixed local templates, and
in the diagonal continuation explicitly no additional spectators or temporal
averaging paths.  The adjacent-path proof itself says that iteration through
an unbounded number of time slices requires further estimates.

## Material unresolved mathematical issue

The independent second review of the adjacent-path proof remains decisive.
The proof uses the projector
$$
P_0=\mathbf 1_{|D_X|<L/2}
$$
and states that every remaining nonzero frequency shift has size at least
$L$.  In a fundamental representation the circle weights of the generator
$-i\sigma/2$ are $m=\pm1/2$, so the shift is $|m|L=L/2$.  A low input near
the lower edge of the stated window can therefore be shifted back into the
low window.  The finite checker tests integer frequencies and does not cover
this half-integer boundary band.

Consequently the exponential adjacent-path estimate, and the diagonal and
fixed-volume conclusions that use it, remain conditional until one of the
following is supplied: an integral-weight restriction, a smaller projector
cutoff with a corresponding tail estimate, or an explicit half-integer
boundary-band estimate.

The earlier objection to table (10) of `3fe259d0` is substantially addressed
in `10f2fd86`: the proof explicitly assigns the inverse interval factor
$\rho^{-1}$ to the side carrying sample 2, and the new checker tests the
normalized interval probabilities for every tested plane assignment.  This
repairs the stated table convention at the finite incidence level.  It does
not remove the half-integer frequency issue or prove the analytic thermal
probability bounds used by the plane argument.

## Map 1.7.0 eligibility

No grade or status increase is eligible.  The default partial grades remain:

- `B08.5`: partial $1/2$, weight $0.2$, earned $0.1$.  No critical root,
  compatible tuned trajectory, or renormalized local soft-mass identification
  is constructed.
- `C14`: partial $1/2$, weight 2, earned 1.  The selected contacts retain
  saturation and singular sectors, but full physical-resolution infrared/source
  integrability and the required near-zero criterion are not proved.
- `C18`: partial $1/2$, weight 1, earned 0.5.  No induction-wide vacuum
  extraction or uniform normalized source-to-partition ratio is established.
- `D02`: partial $1/2$, weight 2, earned 1.  The new coefficients are fixed
  restricted source estimates, not every fixed higher-order gauge/gluino
  coefficient with full Pfaffian-minor polynomial and cutoff tightness.
- `D03`: partial $1/2$, weight 2, earned 1.  The explicit smooth seminorms and
  contact bounds are useful, but no dense full local-field family and common
  coincident renormalization scheme are constructed.
- `E07`: partial $1/2$, weight 2, earned 1.  For the ordinary Wilson gauge
  action there is no separate admissibility-collar or alternative-regulator
  defect.  The actual Wilson plaquette force is explicit in the pinned Ward
  action, but its complete physically normalized comparison with the continuum
  curvature force, reconstruction variation against source-weighted low modes,
  and differentiated-minor backreaction remain open on the full physical
  source class and one trajectory.
- `E08`: partial $1/2$, weight 2, earned 1.  Restricted finite contact and
  diagonal estimates do not give a local insertion expansion with uniformly
  controlled remainder on the full fluctuating measure.
- `E10`: partial $1/2$, weight 1, earned 0.5.  Equation contacts are reduced
  in selected sectors, but arbitrary renormalized composites and the unresolved
  path-dependent diagonal supplier are not closed.
- `E11`: partial $1/2$, weight 1, earned 0.5.  The result does not cover every
  finite collection of separated gauge-invariant observables, both chiralities,
  all saturated sectors, and the required limit exchanges.
- `E12`: partial $1/2$, weight 2, earned 1.  One-breaking/equation contacts do
  not determine the complete single-supercurrent transformation with mixing,
  scheme control, and all physical composites.

The fixed-volume claim is not promoted because of the unresolved frequency-gap
problem.  Even if that gap is repaired, the package remains a restricted
source supplier and does not close the actual one-surplus/ordinary-sector gap,
full physical tests, normalized critical trajectory, or any of the listed
full-credit clauses.

This is an independent AI review, not human refereeing and not formal
verification.  Signed: GPT-5.6 Luna within Codex, `/root/row_scope`,
21 December 2026 UTC.
