# Nonexact center flux in the four-sign adjoint overlap measure

[Issue 907](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/907)
under [Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task `overlap-d11-nonexact-center-flux-20261226`, route `adjoint_overlap`,
branch `work/907-overlap-bounded-supplier`. Human operator Renko6626.
Research and finite checks by OpenAI Codex, 26 December 2026 UTC.
The requested configuration was GPT-6.3-Astra xhigh. The exact runtime
variant is not independently observable in the calculation environment.
This is a local research handoff awaiting a distinct mathematical and
scope review. The parent workstream remains with Li Botao.

## Result and scope

The [existing D11 record](../../milestones/catalog.md#d11) on Map 1.19.0
covers exact compact surfaces. Its
[proof](../overlap_adjoint_20261205/four_space_center_surfaces.md)
explicitly excludes winding periods. We compare the **actual integrated
Majorana normalizations** of all 64 external labels, with the known A09
index congruence as an input. The untwisted $SU(2)$ theory at $\theta=0$
remains the vacuum. All links, the entire smooth convolution times Wilson
factor, the four AP cuts, the original half overlap and all saturation
sectors are retained.

Let $h$ be the Pontryagin-square parity and $Z_{B,m}$ the original
unsquared partition integral. Put $Z^\natural_{B,m}=Z_{B,m}/m^h$ for
$m>0$ and $Z^\natural_{B,0}=[m^h]Z_{B,m}$. Thus the 36 parity-zero
labels use the massless vacuum itself. Each of the 28 parity-one labels
has a zero massless vacuum. Its first coefficient is positive on all
sufficiently fine lattices. There is no division by $Z_{B,0}$ there.

For $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a fixed compact positive
interval, and $0\le m\le1$, the main bound is
$$
       \frac1V\left|\log\frac{Z^\natural_{B,m}}{Z_{0,m}}\right|
            \le C(1+\log\beta)^{33}\beta^{-3/2}=o(\beta^{-1}).
$$
The proof depends on the untwisted estimates specified in
[pressure §1](pressure.md#1-inputs-on-the-untwisted-ensemble).
The same parameters occur on the two sides of each comparison. The
new lower bound uses a smooth reference in each class, replacement of
the wrapping links on a pure-gauge event, and a fixed minor of a Schur
complement which survives the two forced zero slots. A comparison of
full inverse Pfaffians across the two supports would be invalid.

| File | Statement for independent review |
|---|---|
| [anchors.md](anchors.md) | A projectively flat single period, explicit positive bound (1) at every even $N$, flat counterexample to an even-parity shortcut, and minimal-kernel reference (2) for every class. |
| [pressure.md](pressure.md) | Bounds (3) and (12) for the full integral and relative entropy, including the first odd mass coefficient. The gauge factors in (7) are real throughout. |
| [sources.md](sources.md) | Local clover and polar-column estimates (13)–(17), odd saturated profile (18)–(19), relative full-list estimate (20), independent positive-mass result (22), and fundamental transport limits in §5. |

In particular the six physical clover planes have the same nondegenerate
two-type matrix $G$ for their **separately normalized** balanced local
readings. The fixed-side cutoff limit followed by the volume limit
allows every fixed balanced degree. The growing-side family of the prior
D11 record allows one and two mixed pairs and every fixed polar-only
balanced degree. The odd-sector statement uses a specified mass
coefficient for the balanced words and the actual saturated constant
term for the two-row insertion. The parameters and additional delay
for the stronger diagonal are stated at the start of [sources.md](sources.md).

## Remaining estimate

The upper bound on the total log ratio still grows as
$N^4(1+\log\beta)^{33}\beta^{-3/2}$. It does not even control a cost of
order $N^2$. To infer a finite positive relative continuum sector weight
one would need, for example, a Cauchy bound on the unscaled log ratios
first at each physical side and then along increasing sides, with any
normalization of the odd mass insertion in physical units justified.
No equality of twisted and untwisted states is claimed. A separate
open estimate is an absolute bound on the full low-list norm in (20)
uniform at fixed physical support. Neither the clover contacts nor the
saturated profile prove an interaction witness. The full D10.2 hierarchy,
survival of D05 and the renormalization conditions, D06–D07 positivity
and covariance, unrestricted contact extensions and reconstruction,
and a general angle are outside this result. There is no request to
change scores, criteria, obstructions or ownership.

## Sources and replay

The immutable repository input is
[`2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250).
All relative citations outside this packet mean the files at that commit.
[The pin list](pins.json) records their Git blobs. Acceptance is fixed at
[catalog lines 10081–10155](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250/n1/milestones/catalog.md#L10081-L10155)
and [D10.2 lines 9955–9973](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250/n1/milestones/catalog.md#L9955-L9973).

The November donor is `yang-mills-group/OpenAI-chiral-20261115` at
`986dd35e0c0c930b90b0cd5886fb066ff7126be0`. We read the following
declarations at their pinned blobs.

* [Cliff.lean 13–73](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Cliff.lean#L13-L73)
  fixes the four gamma matrices, grading, spinJ, reality and Clifford algebra.
* [Gap.lean 21–48](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L48)
  fixes the unitary commuting-with-spin hops and mass-one Wilson polynomial.
  [Lines 199–235](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L199-L235)
  sum the six pair bounds and give $1-30e$ and norm 13.
* [Frame.lean 26–46](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Frame.lean#L26-L46)
  gives the signed shift. The [band hypothesis 120–124](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Frame.lean#L120-L124)
  holds since $\operatorname{Ad}(-U)=\operatorname{Ad}(U)$, and each
  corrected fundamental chord is $\le1/120$, giving $e\le1/60$.
* [Overlap.lean 14–64](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L64)
  gives `Safe.polar_square`, `Safe.polar_star`, `polarity_scalar` and
  `WilsonFrame.overlap`. Spectral signs on the gapped Hermitian kernel
  are involutive and self-adjoint, and the spin grading is a self-adjoint
  involution. Thus $2D-1$ is unitary. No Weyl projection is used.

From the packet directory in a checkout containing the input and this
packet, with Lean 4.19.0 (`6caaee842e94`) on PATH, run

```sh
python3 -I -B replay.py
```

The replay checks local pins, builds [Flux.lean](Flux.lean) to a temporary
`.olean`, compares [axioms.txt](axioms.txt), runs the exact
[SymPy checks](check_flux.py) against [exact.json](exact.json), and
replays the three upstream finite tests from a temporary extraction of
the original pinned Python blobs. The checked run is in [replay.txt](replay.txt). Python 3.12.14 and SymPy
1.14.0 were used. The donor blobs were read separately through GitHub.
No network, Mathlib or donor build is required to replay the finite package.

* `integralLift` uses no axioms. `massOrder` uses `propext` and `Quot.sound`.
  `spinSheets`, `clipOne` and `clipProduct` use `propext`.
  The last theorem is the low-slot product inequality for arbitrary lists
  of nonnegative integers, hence rational data after clearing one common
  denominator. Its real analogue follows by continuity (approximate
  $u,b$ from below and $M,a$ from above). It takes ordered slot
  inequalities as hypotheses. The Lean build does not formalize the
  analytic estimates, continuum index or identification of the measure.
* The symbolic checks construct the three invariant color blocks of two
  full 192-dimensional signed Wilson matrices at $N=2$ and verify the
  exact Fourier change of basis and half-overlap spin blocks. The Pfaffian
  value uses the proved orientation and block determinants. They also
  check the integral lift for all labels, 202,752 face curls on the
  specified complete or sampled coordinate sets, a moving-kernel minor
  and synthetic skew fixtures for $q=2,6$. These are finite algebra checks.
  The smooth-reference onset and pressure bounds are analytic.
* Initial checks needed exact expansion of the Gaussian-integer matrix
  differences before equality tests and the `Nat` namespace on two Lean
  lemmas. All recorded outputs are from the corrected runs.
  No self-check here constitutes independent review.

The next reviewer should verify the bundle boundary phases and nullity,
the pushforward inequality (7), the use of the nonmoving minor in (9)–(10),
the untwisted input (4), and the division by tile count in (13). Integration
of shared coordination files, index generation and any scientific status
decision are reserved for the parent workflow.
