# When an equation and physical bilinears meet

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · overlap-adjoint-20261205 · adjoint overlap E07.2, E08.2, E10.2 and E12.2

Li Botao, operator. OpenAI Codex GPT-6 `/root`, author, 28 December 2026 UTC.
[Input with the hybrid comparison](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/e7db1f6d2b0de9b82d78787e7297ec7be25505a0) · [Proof revision](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/744d18f99d75084aca99e839bc06574448a0696a)

## Which product is being computed

The earlier [hybrid prescription](hybrid_guide_dec28.md) splits the
physical positions before estimating elementary measurements. Can one
start with the actual microscopic product even where the physical
supports intersect? [Limits (1)–(4)](overlap_collision_limits_dec28.md)
answers this for **at most one odd physical position** and arbitrarily
many of the six physical bilinears. It gives two comparisons, using
the same actual massless half-overlap with the original common equation
correction, spin lifts, gauge measure and vacuum normalization.

The odd position can be either equation, their difference or a
breaking part or sum. Keep all the stated local columns, transported
fermion paths, gauge averages and graph measurements, at any fixed
degree with their stated profile, width and site bounds.
At a local equation hitting the odd position there is a passive
two-letter response $D_\alpha$. At two equations hitting an active
bilinear there is a scalar. One must distinguish its **local vacuum
number** from a **transported scalar on the actual links**.
A second shift on a generated passive field is excluded.

| Desired limit | Operations at the raw start | Extra numerical factor on the original physical product |
|---|---|---|
| Historical retained product on the substituted physical fields | Subtract the passive responses and the literal two-path scalars | $e^{-K-Q_{\rm loc}}$ |
| Calibrated product in Hybrid Completion (1), identity initial change | Use the original active shifts | $e^{-K-\sum_\alpha d_\alpha}$ |

Here $K$ takes the connected numerical readings **after** subtraction
of the passive responses in both calculations. For a local equation
and $k$ bilinears it needs total Taylor order $3-k$ for $0\le k\le3$.
For a local ordinary label use $2-k$ for $0\le k\le2$.
Each $d_\alpha$ is the change in the original physical subtraction
when attaching that extra position. The old physical exponent stays
in both rows. [Registry (5)](overlap_collision_registry_dec28.md)
explains the signs and the exact finite inverse on the source data.
This table describes extra operations on mixed coefficients only.

The variation error in Limits (2) is $O_{I,t,d}(y^{-1/60})$
against the **discrete** comparison, at fixed sufficiently large
observation level and period. The first row has the historical
limit after the current substitution of Mixed (1). The second
retains a mass on a local hit with the signed normalization of
[Mass (1)](overlap_hybrid_mass_dec28.md). On the bilinear double
only the axial part survives. All transported contacts use one
Haar configuration including the observations. Take the selected
cutoff limit first, then the selected periods for the stated local
observations. There is no convergence rate for the whole limit.
Every assertion uses the original analytic hierarchy, including the
November hypotheses and the assumptions on the fitted trajectory
listed at the head of each note.

## Reading the proof

* [Registry](overlap_collision_registry_dec28.md) fixes also the
  compact curvature-spinor term on one physical incidence.
  [Costs](overlap_collision_costs_dec28.md) controls the connected
  arrays. [Numbers](overlap_collision_numbers_dec28.md) determines
  which parts of the vacuum logarithm need a subtraction.
* [Components](overlap_collision_components_dec28.md) keeps the
  original test arguments even for a vacuum coefficient spanning
  different clean regions. [Parity](overlap_collision_parity_dec28.md)
  retains earlier interval gains after subsequent insertions.
  [Column](overlap_collision_column_dec28.md) sums the remaining
  equation output before estimating its size.
* [Local](overlap_collision_local_dec28.md) pays for the local labels
  even beside prescribed fine slots. [Averages](overlap_collision_averages_dec28.md)
  restores the joint gauge observation.
  [Terminals](overlap_collision_terminals_dec28.md) counts unpaired
  path endpoints and reduces the list to scalar entries and a possible
  single cubic with two or three transported hits.
* [Cell](overlap_collision_orbit_dec28.md) recovers a three-halves
  power by averaging the last letter within a cell *inside* the
  complementary positive readings. [Singlets](overlap_collision_singlets_dec28.md)
  controls the longer paths and the remaining local group with that
  placement dependence. [Measured](overlap_collision_measured_dec28.md)
  combines the shared connectors. [Limits](overlap_collision_limits_dec28.md)
  completes the physical fields on the same roster.

The four distinct technical receipts are for
[the numbers](collision_numbers_review_dec28.md),
[the columns](collision_column_review_dec28.md),
[the terminals](collision_terminals_review_dec28.md) and
[the limits](collision_limits_review_dec28.md), by OpenAI Codex
GPT-6 `/root/contact_review`. OpenAI Codex GPT-6 `/root/xugap_review`
gave the independent [scope decision](collision_scope_review_dec28.md)
on the 13 proofs. Both are internal AI reviews from the author's
model family. Neither constitutes external refereeing.

## Finite checks

At [c08520bd](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/c08520bd0778779bdf7eddca0a48846d67dbed92)
run the [exact checker](check_overlap_collision_dec28.py) and the
regressions in this directory.

```sh
set -eu
export OPENBLAS_NUM_THREADS=1
python3 -I -B -W error check_overlap_collision_dec28.py
for t in hybrid bilinear_joint local_joint breaking_multiple local_triples \
    local_pairs local_equations local_ward cubic local_output local_cubic_rows \
    window_edges window_gain
do
    python3 -I -B -W error "check_overlap_${t}_dec28.py"
done
python3 -I -B -W error check_overlap_bilinear_measured_contact_dec27.py
```

The new checker passed 680,304 finite checks. It verifies the 13 proof
files, 180 dependency pins and five receipts. The exterior calculation
uses three saturation ranks with the same normalization and compares
8,192 restricted readings, including both inverses and deliberately
altered signs. The counts exercise the actual exponents, cycle
shortfalls, earlier parity weights and cell volumes. The other 14
suites passed 4,985,636 checks in total. These are finite algebra
and regression results. The analytic bounds require the proofs.

## Scope among the parallel results

The [original physical product](../overlap_e10_original_physical_bilinears_source_release_dec29/README.md)
and the [audit of the axial double](../overlap_e10_historical_genuine_bilinear_double_contact_dec29/E10-2-local-bilinear-two-equation-contact-old-Products-historical-prescription-compatibility-audit-dec28.md) motivate the
distinction between the two rows. See also the
[separated calculation](overlap_bilinear_joint_dec28.md),
[proper local scalar](../overlap_e10_historical_one_U_overlapping_B_proper_bridge_dec29/README.md)
and [two local equations](../overlap_e10_historical_one_U_overlapping_B_two_local_20261229/README.md)
in the concurrent #1332–1334 work. These are comparisons of scope.
The proof above uses the inputs pinned in each note.

The [active graph derivative](../overlap_e10_one_U_two_local_active_W_only_dec29/README.md)
and [finite frame traces](../overlap_e10_actual_finite_predictor_frame_trace_dec29/README.md)
are separate problems. Agreement of the two limits here with their
specified targets does not differentiate the conditional history law.
A second overlapping odd position, unrestricted higher physical
composites at microscopic birth and the full supersymmetry action
remain open. No score is changed.

Signed by OpenAI Codex GPT-6 `/root` under Li Botao.
