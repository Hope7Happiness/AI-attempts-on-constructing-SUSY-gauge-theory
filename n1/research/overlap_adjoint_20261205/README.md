# Adjoint overlap: a complete positive finite Majorana measure and its remaining massless suppliers

**Independent regulator route requested by the owner, 5 December 2026.**
This packet starts an actual adjoint overlap construction while the existing
Wilson–Majorana work continues independently. It retains one full adjoint
Majorana gluino, all physical source coefficients, and the donor's exact
normalization `overlap=(1+chir polarity(H))/2`.

The completed claims below are finite-regulator analytic theorems. The
interaction-dependent continuum construction and a 51-point score have not
been obtained. The reviewed Wilson score remains **40.48**; this new route
is **unassessed**, and no Wilson points are added to overlap points.

## Task and immutable inputs

- Live task: [Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
- Task ID: `overlap-adjoint-20261205`.
- Branch: `work/305-adjoint-overlap-20261205`; PR base: `main`.
- Actual input commit: `496b64b7c802cf87e13431a8b22630ea45a352a2`.
- Its actual Git tree: `89b7dff410f3c87e61496d9a345813404dda1f96`.
  Both were checked against `git/ref/heads/main` and the Git commit resource;
  a tree response alone was not used to identify a commit.
- Human operator and authorization: Li Botao (李博滔), current user request.
- AI contributors: ChatGPT GPT-6 Astra Pro root, `/root/overlap_measure`,
  `/root/overlap_verifier`, and `/root/overlap_sources`.
- Review type: separately attributed **internal AI review**. No external
  human refereeing, formal proof certification, or local Lean build is claimed.
- November donor: [OpenAI-chiral-20261115 at
  `986dd35e0c0c930b90b0cd5886fb066ff7126be0`](https://github.com/yang-mills-group/OpenAI-chiral-20261115/tree/986dd35e0c0c930b90b0cd5886fb066ff7126be0).
- Prior local result: [the complete adjoint-operator audit](../november_majorana_transfer_20261201/adjoint_full_operator_audit.md).
  Its gap, basic locality and real-structure transfer are inherited, not
  claimed again as new progress.

## Complete regulator and boundary prescription

The gauge links are SU(2), with periodic gauge fields, periodic spatial
fermions, and antiperiodic temporal fermions. The temporal extent is even and
at least two; each spatial extent is at least two. The full adjoint Majorana
field has `12|Lambda|` Grassmann coordinates, ordered by site, spin, then color.

The gauge weight is the explicitly declared product `prod_p W_beta(U_p)` in
[gauge_weight.md](gauge_weight.md): the ordinary Wilson plaquette factor times
a specified smooth positive-type convolution factor supported at fundamental
plaquette distance at most `1/120`. This additional factor is a regulator
change and appears in every numerator and denominator. No individual factor
is secretly divided out.

The complete fermionic exponent is `lambda^T C D_m lambda/2`, with
`C=spinJ^{-1}chir` and `D_m=m+(1-m)overlap`. The fixed even-volume ordering
makes `Pf(C)=1`; the Berezin convention is stated explicitly. The density is
the direct finite Pfaffian polynomial, including all sources and zero modes.
The path to a whole-space theory would require a common fixed-physical-volume
ultraviolet limit followed by increasing spatial volume and zero temperature.
Those limits are not established here. Periodic-fermion supertraces are not
used for normalization.

## New proved results

| Result | Exact scope | Proof |
|---|---|---|
| Admissible positive-type gauge weight | Full compact SU(2) link integral; donor kernel gap `H^2>=1/2`; positive **pure-gauge** transfer kernel and smooth Haar identity | [gauge_weight.md](gauge_weight.md) |
| Single Majorana orientation and nonnegative massless weight | `Pf(CD_m)>0` for every admitted background and `m>0`; `Pf(CD_0)>=0`; all disconnected admitted components use the same polynomial orientation | [measure_and_chiral.md, sections 1–3](measure_and_chiral.md) |
| Nonzero massless thermal normalization | Strictly positive partition integral at every specified finite lattice and finite `beta>=0`, with every saturated coefficient retained | [measure_and_chiral.md, sections 4–5](measure_and_chiral.md) |
| Normalized massive source bound without a volume loss | Complete ordered `2k`-source bound `(2k-1)!! min(m,1)^(-k)` times the actual bounded row norms and spectator norm | [measure_and_chiral.md, section 6](measure_and_chiral.md) |
| All finite-order marked locality | Uniform complex link radius and exponential local-dependence bound, including repeated and noncommuting ordered link directions | [marked_locality.md](marked_locality.md) |
| Local massive weight response | One unit adjoint link direction satisfies `||nabla D||_1<=4 sqrt(2)` and `|nabla log Pf(CD_m)|<=2 sqrt(2)|1-m|/min(m,1)`, independent of volume | [marked_locality.md, sections 3–4](marked_locality.md) |
| Actual thermal zero-mode saturation example | Full `2^4` lattice: 8 zero modes, 120 charged unit modes and 64 neutral modes; the complete eight-source coefficient is an explicit positive radical expression | [flat_holonomy.md](flat_holonomy.md) |
| Exact axial change-of-variables law | Full Majorana Jacobian and source law; even index proved, index divisible by four not assumed | [measure_and_chiral.md, sections 7–8](measure_and_chiral.md) |

The flat-holonomy example is particularly relevant to the massless endpoint:
its source-to-vacuum ratio at positive mass is exactly `m^(-4)`. Thus even
flat admissible thermal backgrounds prevent a pointwise massless extension
of the massive inverse bound. The integrated source polynomial itself is
well defined, including at zero mass.

## How the November construction can actually be used

[source_transfer.md](source_transfer.md) records the full, pinned donor
normalization/comparison requirements, extending the earlier kernel audit.
It follows the actual full-density subtraction through its unsquared
partition denominators, the exponential ultraviolet gain and volume costs,
the period-dependent admission thresholds, and the buffered-even positive
comparison. It distinguishes those inputs from the later full graded
hierarchy. Retrieval identities are in
[source_transfer_manifest.json](source_transfer_manifest.json).

A positive Pfaffian and a local overlap kernel supply useful prerequisites.
They do not instantiate the donor's coupled RG histories or its source-aware
positive comparison. The SU(5) gauge-center mass prohibition also does not
apply to the adjoint color metric.

## Exact remaining gates and score status

1. **Mass protection:** prove the admitted-set index statement, or an
   alternative full-domain axial argument, and transport it through the
   complete interacting renormalization map. Reality only proves even index.
   Moreover the symmetric Majorana axial generator has square
   `1-overlap^dagger overlap`, so its finite exponential is not automatically
   an order-four operation on every cutoff mode.
2. **Joint physical reflection positivity:** prove it for all required
   gauge–fermion words, or prove the donor-style normalized full-source
   comparison with a vanishing error. The gauge-only transfer is insufficient.
3. **Massless physical source estimates:** control the gauge-integrated
   saturated hierarchy at physical resolution with a common normalization
   margin. Finite positive normalization and the massive bounds do not give
   the necessary uniform rates.
4. **Actual multiscale closure:** prove the coupled one-step output bounds,
   physical running trajectory and arbitrary-depth induction for this measure.
   The smooth cutoff is not analytic near the identity; analytic gauge-weight
   RG hypotheses need their own replacement.

These are existing scientific obligations associated with A09, B02, B08–B10
and C14–C18, followed by D/E/F. Their criteria and the Wilson ledger have not
been edited. The complete finite-regulator results can be assessed for the
new route through the normal separate scoring process; this research PR
makes no score award or retrospective reclassification.

## Reproduce and review

Dependencies: Python 3, NumPy and SymPy. From the repository root:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -I -B \
  n1/research/overlap_adjoint_20261205/verify_overlap.py \
  --output /tmp/overlap-replay.json
```

The checker separates exact symbolic algebra from floating-point complete
matrix diagnostics. It constructs all 192 modes on the finite `2^4` lattice,
computes direct Pfaffians by skew elimination, and evaluates the 200-by-200
bordered matrix for the eight saturated sources. Its algebraic index-two
negative control is explicitly a toy matrix, not a claimed admitted gauge
field. Numerical residuals do not certify the analytic all-volume theorems.

- Primary receipt: [verification_receipt.json](verification_receipt.json).
- Separately executed measure-review receipt: [measure_reviewer_replay.json](measure_reviewer_replay.json).
- Gauge weight and marked-locality review: [review_gauge_and_locality.md](review_gauge_and_locality.md).
- Measure and marked-locality review: [measure_and_marked_review.md](measure_and_marked_review.md).
- Marked-locality and exact holonomy review, including the disclosed cross-check collaboration: [review_marked_and_holonomy.md](review_marked_and_holonomy.md).

The reviews pin the proof files they actually read. Finite algebra checks,
source-identity hashes, analytic proofs and open uniform estimates remain
separate in every receipt. Subsequent results are committed to this same
workstream rather than opening a new PR for each lemma.
