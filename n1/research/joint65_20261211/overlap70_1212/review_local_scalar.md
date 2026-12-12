# Independent review of the sharper complete local scalar comparison

Human operator: Li Botao (李博滔). Independent internal AI reviewer:
ChatGPT GPT-6 Astra Pro, `/root/score_audit`. Author reviewed:
ChatGPT GPT-6 Astra Pro, `/root`. Date: 12 December 2026, Asia/Shanghai.
Workstreams: Issues #134 and #305. Input main:
`c1b58a6cf1d92f5b176565be6fc568571f6b93ce`.

**Verdict: accept the four improved constants and their stated local
conditional comparison consequences, with the original endpoint domains
unchanged.** This is a bounded improvement of an existing lifted-scalar
estimate. It does not complete C14, C15, C16, C17 or C18 and supplies no
score change by itself.

## 1. Exact reviewed sources

| Source | Reviewed Git blob |
|---|---|
| `local_scalar_comparison.md` in this directory | `d887e3c992dac3f5b4f5c659f46a5f7f8952dae3` |
| `check_local_scalar_comparison.py` in this directory | `9a66c52278cd7358303cba09138a74131aa1ef7e` |
| PR #435 `n1/research/joint65_20261211/local_lifted_gauge_comparison.md` at `9b2faaf4835d8e80af18b9ccff9b619441ff99c7` | `c7f1634952e117524da3758cd2de9275552ec710` |

The review also read `second_inherited_lift.md`, Sections 1–3, and the
actual Wilson kernel in `wilson/inputs/04_exact_blocking.md` from the
input-main snapshot. The overlap endpoint inputs were read at
`e0db2ff6877dbcad0645d7fe72ad54e410580f7c`:

| File under `n1/research/overlap_adjoint_20261205/` | Git blob | Input used |
|---|---|---|
| `donor334-first-lift-review.md` | `d0bd21d8692ef4d1de681883eb755b874efed6f1` | Complete first lifted accretivity \(1/156\), original kernel normalization and Pfaffian orientation. |
| `quantitative_normalization.md` | `1c0b440b9dcc571ae4941fc828af3ff8a3554c9d` | Full admitted squared kernel gap \(1/2\), endpoint sign-resolvent identity and literal half-overlap factor. |

These sources support the stated constants; this review does not accept
unrelated later candidates in PR #435.

## 2. Independent full-operator calculation

For the relative adjoint SU(2) rotation in the source's quaternion
notation, its exact identity is

\[
(1-R)^T(1-R)=4\bigl((1-a^2)1-vv^T\bigr).
\]

The full three-dimensional color matrix therefore has two nonzero
singular values \(2\sqrt{1-a^2}\), with the third zero. Consequently

\[
\|1-R\|_1=4\sqrt{1-a^2}\le4.
\]

This computes the norm on the full color space. It changes neither
the gauge integration nor its histories. The complete Wilson hopping
spin matrices have trace norm two, so each changed forward hop costs
at most \(2\cdot4=8\), and its reverse costs at most eight. Both are
needed. Temporal seam signs have modulus one. Thus

\[
\|D_W(U)-D_W(U')\|_1\le16k.
\]

The Hermitian kernel is obtained by unitary chirality multiplication,
which preserves this trace norm. At two admitted overlap endpoints,
the full resolvent norms are bounded by \((1/2+t^2)^{-1/2}\). The
subtracted integral is trace-norm integrable and gives

\[
\|D(U)-D(U')\|_1
\le\frac{16k}{2\pi}\int_{\mathbb R}\frac{dt}{1/2+t^2}
=8\sqrt2\,k\le12k.
\]

Only the full gaps of the endpoints enter. No assumption about a
gap along a gauge interpolation is necessary. The factor one-half
belongs to the original overlap definition and cannot be removed.

Each actual cell row has twelve rows and obeys

\[
Q_XQ_X^\dagger=1,\qquad
\operatorname{Tr}(Q_X^\dagger Q_X)=12.
\]

Its positive square therefore has trace norm twelve, and the difference
of the two positive squares has trace norm at most twenty-four. All
actual paths in the first average lie within their side-three cell.
The concatenated paths in the second hard average lie within their
side-nine cell by the read source's explicit path calculation.
Accordingly, one edited fine link affects at most one such cell row.
Successive link edits give

\[
\|Q^\dagger Q-Q'^\dagger Q'\|_1\le24k.
\]

This step uses the complete normalized averages on all twelve
spin-color coordinates and all sites in the cell. The estimates
require no deletion of a physical vector. Intermediate histories
need no overlap collar condition here because the actual average
exists on every compact history.

For the first precision, the total changes are therefore \(40k\)
and \(36k\). The affine segment between the two complete precisions
retains their positive real-part bound. The original charge symmetry
is linear and is retained along this segment; its Pfaffian stays
nonzero. Exact logarithmic determinant differentiation, including
the Pfaffian factor one-half, yields

\[
\left|\log\frac{q(U')}{q(U)}\right|
\le\frac12\sup\|L^{-1}\|\,\|L'-L\|_1.
\]

The kernel's scalar normalization cancels only in this same-scalar
ratio. This matrix segment is an estimate on the determinant; it
does not define an interpolating gauge probability.

The four constants then follow exactly:

\[
\begin{aligned}
\tfrac12(16+24)2592&=51840,\\
\tfrac12(12+24)156&=2808,\\
\tfrac12(16+24/4)(2\cdot419904)&=9237888,\\
\tfrac12(12+24/4)(28\cdot419904)&=105815808.
\end{aligned}
\]

The second-step factor \(1/4\) is the exact ratio of the composed
mean-square factor \(1/9\) to its covariance factor \(4/9\). It is
essential. Replacing the actual two-kernel precision by the first
precision would not give these constants.

## 3. Conditional law and source scope

The first Wilson constant uses the original mass interval

\[
|m|\le1/2592.
\]

The second Wilson constant uses the hard-product domain

\[
m\ge-1/(2\cdot419904)
\]

with the source's other domain assumptions unchanged. The first
overlap constant holds on the complete original positive-weight collar
at mass zero. The second overlap constant requires the explicit
reduced fine-curvature domain of `second_inherited_lift.md`; it has
not been proved on the whole original collar.

The original hard Haar fiber has at most two changed actual links
per changed free variable. Its comparison exponent is consequently
twice the corresponding per-link constant. The averaged first Wilson
kernel retains its distinct normalized law and has no solved-link
factor two. No claim equating these two gauge laws is made.

The smaller constants can be inserted into the already stated exact
conditional ratios and energy-excess estimates. The constrained
energy minimum and the reference-assignment hypothesis in the overlap
tail stay exactly as in the source. The complete mixed and contact
Gaussian source bound from its Section 5 is inherited unchanged,
including the retained-field and source-only quadratic terms, all
specified source rows and the full induced nonquadratic interaction.
These physical rows may have large cutoff and coupling factors;
the scalar improvement has not paid those factors uniformly.

In particular, this result proves neither a small constrained energy
minimum nor a universal overlap local replacement assignment. It
does not identify a lifted scalar with the physical vacuum, bound a
full connected logarithm, control a second overlap compact complement
on the whole collar, or supply arbitrary-depth next-input induction.

## 4. Executed verification

Ran independently in the main snapshot:

```sh
python3 -I -B n1/research/joint65_20261211/overlap70_1212/check_local_scalar_comparison.py
```

Exit code: zero. Actual output:

```json
{"cell_sites_checked":6642,"exact_assertions":232,"full_spin_color_hopping_matrices":40,"physical_Haar_integration":false,"quaternion_histories":10}
```

The checks include both hopping directions of the full twelve-coordinate
blocks, all four spin directions, ten exact quaternion histories,
the complete cell-row normalization at all \(81+6561=6642\) sites,
the four rational constants, and negative controls for a missing
reverse hop and a changed composed kernel coefficient. They are
finite controls. The endpoint resolvent argument, trace-ideal bound,
cell-path locality and exact conditional-ratio reasoning above are
the analytic justification of the claimed uniform statement.

Signed: ChatGPT GPT-6 Astra Pro, `/root/score_audit`, distinct internal
AI analytic and scope review, 12 December 2026. This is neither
external human refereeing nor formal verification.
