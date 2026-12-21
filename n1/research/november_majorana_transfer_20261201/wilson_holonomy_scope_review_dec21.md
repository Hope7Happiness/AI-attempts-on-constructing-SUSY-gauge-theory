# Independent whole-scope review: Wilson static holonomy packet

Review identity: OpenAI Codex GPT-5.6 Luna, independent scope reviewer, under
human operator Li Botao. The proof author is OpenAI Codex GPT-6 /root. This is
an internal Codex review only; it is not external human refereeing or formal
verification.

## Reviewed state and evidence

The review target is immutable commit
`9f7031f1c5232ac7df5021eab47a6c0e7f40a96f` in the supplied `susy` repository,
with original base
`2723903ba33b75e43ae681bba77096e6dc7b3405`, updated main
`a4065830a63d45ff15c18121d1506483eef66137`, and ledger
`a27d59e129ade989a510a1cdc81da44b5cf7fc2b`, map 1.7.0.

I read `NOVEMBER-CONSTRUCTION-PRIORITY.md`, root `AGENTS.md`, `n1/AGENTS.md`,
`../wilson_static_holonomy_packet.md`, the ten requested proof notes, and the
corresponding ten checker programs. The proof notes are:

* `wilson_holonomy_spin_dec20.md`, `reflection_dec20.md`, `pairs_dec20.md`,
  `groups_dec20.md`, `rectangles_dec20.md`, `halves_dec20.md`;
* `wilson_holonomy_paths_dec21.md`, `forest_dec21.md`, `arrays_dec21.md`,
  `sources_dec21.md`.

The packet proves useful finite/static comparison lemmas and conditional
terminal-source bounds. These results do not close the complete original
Wilson--Majorana construction. Ledger status is distinct from this review's
closure verdict: B08.3.5 and B08.4 are open; B08.3.3, B08.5, B09, C14, C15,
C18, D01, and D02 are partial. No full default grade is justified; no grade is
awarded or changed by this review.

## Commands actually run

```sh
cd <supplied susy repository>
git rev-parse HEAD
git show -s --format='%H %ad %s' --date=iso 9f7031f1c5232ac7df5021eab47a6c0e7f40a96f
git ls-tree -r --name-only 9f7031f1c5232ac7df5021eab47a6c0e7f40a96f \
  | grep 'wilson_holonomy_.*_dec'

cd n1/research/november_majorana_transfer_20261201
for f in \
  check_wilson_holonomy_spin_dec20.py \
  check_wilson_holonomy_reflection_dec20.py \
  check_wilson_holonomy_pairs_dec20.py \
  check_wilson_holonomy_groups_dec20.py \
  check_wilson_holonomy_rectangles_dec20.py \
  check_wilson_holonomy_halves_dec20.py \
  check_wilson_holonomy_paths_dec21.py \
  check_wilson_holonomy_forest_dec21.py \
  check_wilson_holonomy_arrays_dec21.py \
  check_wilson_holonomy_sources_dec21.py; do
  python3 -I -B "$f"
done
```

All ten checkers passed their declared finite assertions:

```text
spin 96764; reflection 286493; pairs 117320; groups 330003;
rectangles 212522; halves 6191; paths 186717; forest 1072686;
arrays 300549; sources 114009.
```

The ten proof commits in the requested range, as returned by
`git log --no-merges --format='%H %s' a4065830..9f7031f1`, are:

```text
9f7031f1c5232ac7df5021eab47a6c0e7f40a96f Control prescribed temporal Wilson sources by time separation and exact coincident groups
e4f840541e8f48d82d9a3b469037c99d9e60c273 Resolve all prescribed Wilson temporal links and count the six sites forced by winding cancellation
c9f43b73b11546e891d957f1c3a731bcd170e004 Control the complete Wilson terminal forest in one-axis spin units with explicit degree powers
92279d9f356b0f74e4c3d5662d16669b942cae02 Keep ordered Wilson transports across turns and pay the vacuum ratio only on occupied cuts
b18c1a0f97fd126e70ccc6004e83fa76f480534e Bound two adjacent Wilson kinetic continuations on each static sector by one transverse thermal trace
8b63983f6013323e94d9a6e656999bd02916e4d0 Match the signed Wilson rectangular loop rate through a full thermal period outside the one-loop window
a3f25b5f0c1a7726e767a4abcf0cd28310d850e3 Resolve the reflection comparison for finitely many Wilson charges at arbitrary distances
f7ac33617525b3610aeb04065abb9d1d81d6a862 Bound one static spin by its full Coulomb self energy using reflected pairs
26ef2d364215a65cc6d75472b714515bb294f336 Suppress all static lists with a single antiperiodic spatial axis on odd and even sides
a666b76950950f21768562de15d3febbe8475189 Carry the local static comparison through every real spatial Wilson seam
```

These executions check only the finite identities and combinatorial counts
implemented by those programs. They do not establish cutoff-uniform estimates,
the complete signed Pfaffian measure, a critical trajectory, or either
continuum limit.

## Clause-by-clause verdict

### B08.3.3: negative-side physical tuning signal (ledger: partial)

Not closed. The spin, reflection, pair, group, rectangle, and half-kernel notes give
static-sector suppression and a special rectangle rate. They do not prove a
strictly negative complete original physical Ward numerator at the declared
lower mass on every required cutoff, with the required margin. The rectangle
note explicitly says that its two clover--gluino readings supply no sign for
the Ward numerator. The arguments also retain restrictions such as bounded
spin lists, selected transfer orientations, or a prescribed mass subwindow;
none is the complete original numerator with all current terms and all
integrations.

### B08.3.5: admissible tuning and existence quantifiers (ledger: open)

Not closed. No actual mass is constructed at every required regulator and fixed
physical coupling, and no admissible zero or regular residual with
`N`-scaled mass tending to zero is supplied. The notes contain no
numerator/denominator nonzero argument, no simultaneous mass/coupling
solvability, and no full limiting selection data. Static charge suppression
cannot be converted into an admissible critical mass.

### B08.4: compatible interacting trajectory (ledger: open)

Not closed. There is no selected sequence of masses and couplings from B08.3 that is
shown to stay in the admissible domains and satisfy the original additive
tuning and uniformity requirements. The packet instead assumes ranges such as
`beta/log N` compact and, in the terminal results, conditions of the form
`b >= beta^4` or `v beta^4/b -> 0`. These are useful conditional regimes, not a
construction of the required interacting bare trajectory.

### B08.5: critical locality/source domain and soft-mass identification (ledger: partial)

Not closed. The forest and array estimates explicitly leave the remaining critical
mass window and the renormalized composite hierarchy unresolved. They do not
identify the physical zero-soft-mass condition with the coefficient of the
complete renormalized local output, including induced higher-fermion terms and
conversion to physical units. Static holonomy decay, even if uniform in its
stated range, is not the required locality/source-domain theorem.

### B09: common chirality, positivity, and source trajectory (ledger: partial)

Not closed. The packet does not prove one massless/coupling trajectory satisfying
simultaneously the locality, source, positivity/asymptotic-positivity, and
quantum chiral-identity hypotheses. Its reflection argument uses a selected
spatial spin sign and transfer direction; it does not establish the complete
finite-volume, infinite-volume, thermal antiperiodic, and periodic
parity-trace prescription on the target trajectory. No positive comparison
with the required physical source rescaling and mass endpoint is completed.

### C14: full-gauge massless source control (ledger: partial)

Not closed. The source and forest notes retain saturation in the written polynomial,
but the general source comparison (7) has specified row-norm hypotheses, while
the stronger partition bounds (8)--(9) additionally use single-row zero
compression. The packet also assumes fixed physical terminal spacing or the
noncritical condition excluding the remaining mass window. It does not provide the
physical-resolution infrared/source integrability bound for the chosen full
observable family, nor a near-zero quartet/topological saturation estimate
under the complete gauge law. A valid same-law signed normalization mechanism
could suffice; this packet does not prove one for the full C14 family.

### C15: one complete quantitative physical blocking step (ledger: partial)

Not closed. No theorem combines small-field integration, complement control,
massless source normalization, and operator extraction at one actual Wilson
regulator while verifying every output parameter and interaction against the
next-input domain. The packet controls selected terminal/holonomy factors and
conditional source polynomials only. It does not supply C14, the full gauge
integration, the full interaction envelope, or the next-step radius under the
same step.

### C18: normalized vacuum/source ratios (ledger: partial)

Not closed. The notes provide finite transfer normalizations and conditional scalar
body bounds, but no scale induction extracting the extensive vacuum term and
preserving normalized retained source functionals after all gauge and fermion
integrations. The needed numerator/partition cancellation, uniformly in volume
and all source sectors, is absent. The packet has two normalization choices:
the `Z_1` route requires the stated bound on `log(Z_2/Z_1)`, while the `Z_2`
route is unconditional but is not thereby the physical `Z_1` normalization.
Neither choice closes the full C18 induction.

### D01: physical two-point convergence (ledger: partial)

Not closed. No cutoff Cauchy estimate for the specified renormalized gauge-invariant
two-point family is proved after the actual gauge integral. The rectangle
rate is for a static singlet transport and the path/forest results are for
restricted path dictionaries; they do not control the complete low-energy
window, exact contacts, volume prescription, or the full retained physical
test rows.

### D02: higher joint source coefficients (ledger: partial)

Not closed. The source note gives a finite-degree partition majorant under row-norm
and single-row zero-compression hypotheses, and the array note gives a
conditional terminal Fourier estimate. Neither is the required uniform
physical estimate for every fixed higher joint gauge/gluino coefficient with
zero-mode saturation, Pfaffian-minor cancellations, insertion/separation
dependence, and cutoff convergence or tightness. The notes do not replace the
full Pfaffian-minor polynomial by a valid complete physical bound.

## Claimed-result audit: defects versus open milestone clauses

I found no demonstrated algebraic contradiction in the ten stated finite/static
claims: all ten checkers pass, and the notes themselves state their principal
restrictions. The defects below are scope defects only where a conclusion is
claimed beyond its hypotheses; the remaining items are unclosed milestone
clauses, not faults in the bounded signed estimates.

1. The two normalization routes are not interchangeable: the `Z_1` route has
   the explicit `log(Z_2/Z_1)` condition, while the `Z_2` route is unconditional
   but is not thereby the physical `Z_1` normalization. The packet does not
   prove the full physical normalization required by C14/C18, which propagates
   to D01/D02.
2. The reflection and group arguments supply upper-rate/suppression statements;
   they do not supply lower bounds for nonsinglet sectors. The group note's
   equality statement is only conditional on a subsequence having a singlet at
   least energy, so it cannot serve as a general physical normalization or
   mass-tuning result.
3. The rectangle result is a static singlet comparison. It explicitly disclaims
   a sign for the two clover--gluino Ward readings, so it cannot discharge the
   B08.3.3 lower endpoint or any Ward numerator clause.
4. The path and forest bounds have restricted geometry and scaling hypotheses
   (monotone/short paths, one-axis comparison, terminal spacing, `b >= beta^4`,
   and `v beta^4/b -> 0`). No argument extends them to the full source family
   at the actual critical trajectory.
5. In `sources_dec21`, equation (7) is the general smeared-row comparison.
   Equations (8)--(9) additionally use the single-row zero-compression
   hypothesis. This is a sufficient hypothesis for those estimates, not a
   universal claim about all physical composite sources. Coincident joint
   insertions are retained and bounded, but their physical renormalization and
   full source-domain use remain unresolved.
6. The forest and array proofs retain the original signed integral and joint
   contact terms; this is not a defect in those claimed bounds. Their
   majorants nevertheless do not prove the additional near-zero control and
   full normalization required by C14/C18.
7. Every checker is a finite exact replay. Passing all 2,723,254 assertions
   (the individual counts are listed above) does not establish any uniform
   limit; in particular, no checker tests the required `N -> infinity`, fixed
   physical-volume, massless, or complete-source quantifiers.

The ledger's stated dependencies remain unresolved; this review does not infer
any additional mandatory proof route or endpoint method. In particular,
B08.3.5 need not use the B08.3.3 endpoint-sign method, but the packet does not
provide its alternative complete construction either.

## Research-acceptance verdict

Research acceptance: **not accepted as a closing packet for any requested
clause**. The packet is accepted only as bounded supporting evidence for
static holonomy suppression, finite transfer identities, and conditional
terminal-source estimates. It does not justify a full default grade for any of
B08.3.3, B08.3.5, B08.4, B08.5, B09, C14, C15, C18, D01, or D02. No
nondefault grade is awarded, and no ledger criterion or score should change.

Different-model-family restriction: no grade is being awarded, so the
different-model-family sign-off rule is not activated. The reviewer is GPT-5.6
Luna and the author is GPT-6 /root, both operating within Codex; this review
must not be represented as external human review or formal proof certification.
If a later grade change is proposed, the repository's explicit
different-model-family eligibility must be checked by the coordinating agent
before that change.

Signed: OpenAI Codex GPT-5.6 Luna, independent scope reviewer, under Li Botao.
Date: 21 December 2026 UTC.
