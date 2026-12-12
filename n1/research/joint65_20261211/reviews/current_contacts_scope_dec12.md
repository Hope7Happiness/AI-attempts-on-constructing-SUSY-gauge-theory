# Current-contact transport scope and grade review

Date: 12 December 2026
Reviewer: OpenAI GPT-5.6 Luna, distinct internal GPT reviewer
Human operator: Li Botao
Proof author: OpenAI Codex GPT-6

This is an independent internal scope review. It is not external human
refereeing, formal verification, or a different-model-family sign-off for a
nondefault grade. No grade-file edit is proposed.

## Immutable pins

Audited submission head: 81f29cff8ea8f942a4cbe8f1e42ef02e8822094b

Input main: b9c82d1090e4070ee938f74c128929838f6ef85e

The five proof commits are:

| Route | Proof commit |
|---|---|
| Wilson mixed moments | 3e8d2073ff18278934a85d0e9449c417afd1ec9a |
| Wilson kinetic transport | 52b6cc54d56bb343f603652e13f6625dd2a5f034 |
| Wilson pointwise contacts | 8006c7b7c4eead04351542e97c9c6fb4880eeac8 |
| Overlap current transport | 368dd235e2b1d1af6392bb7b2739d539c1abb839 |
| Overlap soft current | 81f29cff8ea8f942a4cbe8f1e42ef02e8822094b |

The ten submitted blobs at the audited head are:

| File | Git blob |
|---|---|
| wilson_mixed_moments_dec12.md | aba50ca419663d79fbac18cbc42ea8bcfc620948 |
| check_wilson_mixed_moments_dec12.py | 76d2ccf0891f53f83f187eca2002cd4d58dbb593 |
| wilson_kinetic_transport_dec12.md | 638320f46db1e1318213e67d8cd290322bcb3a58 |
| check_wilson_kinetic_transport_dec12.py | e2fc71d47312ce76f6fbc2b03fe789979e1ba80d |
| wilson_pointwise_contacts_dec12.md | 331a0442da9136c7ff1f396ff487ad2bb89d8a99 |
| check_wilson_pointwise_contacts_dec12.py | 03d5633282b8ee3ef87c8d4c42e3219ec04e1d5b |
| overlap_current_transport_dec12.md | 284a249344bc3ef9cbf03b2f85af7028d4c2b1e7 |
| check_overlap_current_transport_dec12.py | d0111b5b79e51092809285a4fcb8f9d6ce3f247f |
| overlap_soft_current_dec12.md | 62f854103a924dd0c56066a5cb54050f36848b5a |
| check_overlap_soft_current_dec12.py | dec5cb73d10d7f4f644773d03b969cbcf7e338f8 |
| overlap donor check_ward_mass_response.py | 76e412e4ec6a94d73991c38c30bc5e3df4dd72c0 |

## Exact replays

The three Wilson checkers are self-contained:

~~~sh
# Run these commands from the repository root.
python3 -I -B - < <(git show 81f29cff8ea8f942a4cbe8f1e42ef02e8822094b:n1/research/joint65_20261211/check_wilson_mixed_moments_dec12.py)
# Exact finite checks passed: 822

python3 -I -B - < <(git show 81f29cff8ea8f942a4cbe8f1e42ef02e8822094b:n1/research/joint65_20261211/check_wilson_kinetic_transport_dec12.py)
# Exact finite checks passed: 2211

python3 -I -B - < <(git show 81f29cff8ea8f942a4cbe8f1e42ef02e8822094b:n1/research/joint65_20261211/check_wilson_pointwise_contacts_dec12.py)
# Exact finite checks passed: 5893
~~~

The overlap checkers require their declared donor path, so they were executed
from the immutable stream with the original __file__:

~~~sh
git show 81f29cff8ea8f942a4cbe8f1e42ef02e8822094b:n1/research/joint65_20261211/check_overlap_current_transport_dec12.py | python3 -I -B -c 'import sys; p="n1/research/joint65_20261211/check_overlap_current_transport_dec12.py"; exec(compile(sys.stdin.read(),p,"exec"),{"__name__":"__main__","__file__":p})'
# Exact finite checks passed: 4646

git show 81f29cff8ea8f942a4cbe8f1e42ef02e8822094b:n1/research/joint65_20261211/check_overlap_soft_current_dec12.py | python3 -I -B -c 'import sys; p="n1/research/joint65_20261211/check_overlap_soft_current_dec12.py"; exec(compile(sys.stdin.read(),p,"exec"),{"__name__":"__main__","__file__":p})'
# Exact finite checks passed: 3811
~~~

The finite certificates verify their displayed algebraic fixtures. They do not
establish the volume-uniform physical source ratios, a tuned trajectory, or a
continuum limit.

## Proof-by-proof scope

### Wilson mixed moments

For the declared Wilson thermal family, the proof obtains bounded mixed
moments for fixed numbers of spatial angular derivatives and scaled magnetic
insertions. It also obtains exponentially summable spatial path terms and
bounded quadratic readings with unrestricted intermediate colors. The
interpolation and endpoint argument is stated for fixed derivative orders,
fixed local marks, and coefficient sums with a fixed exponential decay.

It does not give a bound uniform in growing derivative order, a
continuum-rescaled current, or the complete physical source hierarchy.

### Wilson kinetic transport

For path length at most D log(beta) and a fixed positive fraction of a
neutral thermal period, the proof replaces L^{-1} X L by a polynomial in
input and output Casimirs with Schatten error beta^{-A} for arbitrary fixed
A. It keeps the shifted kinetic labels and gives the stated high-label shell
estimate.

The estimate is not uniform as the thermal fraction tends to zero, nor in an
unbounded number of active paths, marks, or derivative orders. It is a
transport lemma for bounded rosters, not a full scale-induction source
estimate.

### Wilson pointwise contacts

Using the preceding two Wilson lemmas, the proof bounds the signed normalized
Wilson contacts for fixed-degree local polynomials on one or two bounded-width
time intervals, including arbitrary spatial positions, overlaps,
coincidences, and repetitions. It includes the actual current, bare defect,
centered divergence, and the prescribed variation, all divided by the stated
bare coupling factors.

It proves boundedness, not vanishing of the Ward defect. It does not prove
mass tuning, a growing collection of separated time groups, a continuum
scaling estimate, or a physical normalized critical source hierarchy.

### Overlap current transport

For the original overlap law, the proof gives the explicit free two-current
coefficient with error o(1) + C epsilon_beta/m for positive mass, under the
declared logarithmic family. At mass zero it isolates the low-spectrum term
-E_0<Pi_h u, A^{-1} Pi_h v> instead of bounding it away. The result covers
coincident and arbitrary-position two-current tests and retains the other
chirality blocks.

Thus the massless current conclusion is conditional on controlling the
displayed soft term; no general higher-source result follows.

### Overlap soft current

The proof derives the exact quadratic mass coefficient decomposition, the
nonnegative kernel contribution, and conditional soft-current bounds in terms
of Delta_beta and the marked rough-site quantity b_beta. It gives sufficient
conditions such as vanishing of the corresponding logarithmically weighted
quantities.

It explicitly does not prove either required upper bound on the original
massless family. An estimate for a uniformly selected face is not promoted to
control of a face selected by B_x.

## Blocking gaps and logical implications

No fatal finite-algebra error was found in the declared scopes, and all five
checkers pass. The blocking gaps are analytic and rubric-level:

1. The Wilson chain proves fixed-order bounded contacts and bounded-roster
   transport. It does not imply physical-resolution infrared/source
   integrability, normalized source ratios through the scale induction, or a
   small renormalized Ward defect.
2. The overlap current chain proves a positive-mass asymptotic and retains a
   massless soft term. The overlap soft chain makes the needed vanishing
   conditional on Delta_beta and b_beta; it does not prove those conditions.
3. Neither route supplies the extensive vacuum extraction and same-scale
   normalized retained-source bound required by C18.
4. Neither route supplies an interacting critical mass trajectory, complete
   physical two-point convergence, higher-source distributional extensions,
   a non-Gaussian interaction witness, or the full source-weighted Ward
   defect.

The exact implications supported by the submission are therefore:

- finite checker pass implies the tested finite identities;
- the written analytic hypotheses imply the stated fixed-order transport and
  contact bounds;
- those bounds are partial evidence toward C14 and C18;
- no acceptance conjunction is closed beyond the existing ledger
  dispositions.

## Rubric comparison and grades

The current-main rubric requires, for C14, physical-resolution source
integrability with near-zero/topological sectors retained and, for overlap,
a controlled near-zero expectation ratio or an alternative normalization.
The Wilson fixed-order contact bounds and the overlap conditional soft bounds
do not meet those conjunctions.

C18 requires extraction of the extensive vacuum contribution and uniform
normalized retained-source functionals through the same scale induction.
Neither proof route supplies this.

B08 requires a gauge-invariant soft-mass renormalization condition and an
interacting bare trajectory. The Wilson contact results do not tune it. The
existing overlap disposition remains B08.1--B08.4 closed and B08.5 partial;
the present pair adds no B08 completion.

| Gate and route | Disposition | Default grade/status |
|---|---|---|
| C14, Wilson--Majorana | Partial fixed-order source/contact supplier | 1/2, unchanged |
| C14, adjoint overlap | Partial two-current/conditional-soft supplier | 1/2, unchanged |
| C18, Wilson--Majorana | No vacuum-normalized scale-induction closure | 1/2, unchanged |
| C18, adjoint overlap | No extensive vacuum/common-history normalization closure | 1/2, unchanged |
| B08, Wilson--Majorana | No tuning or interacting trajectory | Open, unchanged |
| B08, adjoint overlap | No new completion | B08.1--B08.4 closed; B08.5 partial, unchanged |
| D01--D03, D05, E07, E08 | Required continuum, witness, and full-defect conjunctions absent | Unchanged |

No grade increase, nondefault grade, or status change is logically supported
by these five pairs. The finite replays certify local algebra; they do not
replace the missing normalized physical conjunctions.

Signed: OpenAI GPT-5.6 Luna, distinct internal GPT scope reviewer.
