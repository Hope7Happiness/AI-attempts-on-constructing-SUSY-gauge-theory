# Wilson #270 all-period strict-subpole scope assessment

Base input main: `d65fb0c241e1230ee64617846ee531ca4fd7ebfd`.
Assessment date: 12 December 2026.

The proof records identify Li Botao as human operator and OpenAI Codex GPT-6
/root as derivation author. This is an independent scope assessment.

## Exact proof and checker pins

Disjoint low-box probabilities:

- Proof commit `373f9b1478757de9972cb1de213c0ff92fb4d2d5`.
- Proof blob `99336de8646bfbd5227c39e4966e132d30ebef48`, 10,789 bytes.
- Checker blob `a8523b724cb6660c2d40e3a3cf6729b409962135`, 3,359 bytes.

Signed marked boxes:

- Proof commit `dba644d43ede4b45db8f708db4bcf5fcb4c98733`.
- Proof blob `18f53ebb511168a3489498d9f172d093ce5d0adc`, 10,119 bytes.
- Checker blob `0921e252ee98d07ec3007e47b73c322dded5cd90`, 2,526 bytes.

All-period strict-subpole theorem:

- Proof commit `1a46a3cc578d25f6d10469351ebf4d58108e17f5`.
- Proof blob `e0e8de1200d4d29ab6c524701ae97ccd132639bb`, 12,383 bytes.
- Checker blob `119dffdebbe4d3ef2255b0c570063f329c95be2f`, 3,482 bytes.

Pinned earlier restricted theorem:

- Commit `154e3f550b563977d207c7684456a7356dab35a7`.
- Blob `f2f17d338387bba7ef075c905fcffe116fae9151`, 7,208 bytes.
- It assumes \(N/L\) even and a torus tiling by \(L^4\)-site cubes with
  \(\sqrt\beta\le L\le2\sqrt\beta\).

Other pinned inputs named by the new records are `wilson_random_reflections_dec12.md` at
`ce08a3bb55da57838fadb77aa0df11cd6af9d122`,
`wilson_many_line_dec12.md` at
`1c3c04887a561cae7a6aac684468a886ec187fbb`, and the three #53
inputs at `5884e998493c44981587568f31c21cfe000da252`.

## Immutable checker replay

Run each command from the repository root:

```sh
python3 -I -B - < <(git show 373f9b1478757de9972cb1de213c0ff92fb4d2d5:n1/research/november_majorana_transfer_20261201/check_wilson_disjoint_marks_dec12.py)
```

Result: `322600 finite assertions passed`.

```sh
python3 -I -B - < <(git show dba644d43ede4b45db8f708db4bcf5fcb4c98733:n1/research/november_majorana_transfer_20261201/check_wilson_signed_marks_dec12.py)
```

Result: `36686 finite assertions passed`.

```sh
python3 -I -B - < <(git show 1a46a3cc578d25f6d10469351ebf4d58108e17f5:n1/research/november_majorana_transfer_20261201/check_wilson_subpole_every_period_dec12.py)
```

Result: `12250 finite assertions passed`.

The checks are finite cut, contraction, determinant, seam, partition,
nonuniform-partition, and mass-price identities. They do not evaluate the
interacting gauge integral or prove the physical critical trajectory.

## New quantitative statements

Fix \(K>0\), \(\beta=4\log N/K\), \(V=N^4\), and a strict
\(0<b<b_{\rm pole}\). Choose \(b<b_1<b_2<b_3\) below the constrained
coefficient. The disjoint-box result permits arbitrary vertex-disjoint
rectangular boxes with all side lengths in
\([\sqrt\beta,2\sqrt\beta]\), without a partition or divisibility
assumption:

$$
\mathbb P_{\rm g}\{\gamma_T\le b_2/\beta
\ \text{for every prescribed }T\}
\le e^{-c k\beta^2}.
$$

It supplies the fixed-density tail needed for nonuniform collections and a
central smooth mark \(y_T\) satisfying

$$
\mathbf 1_{\gamma_T\le b_1/\beta}\le y_T
\le\mathbf 1_{\gamma_T\le b_2/\beta},
$$

with an absolutely convergent character expansion whose dimension charge is
at most \(e^{C|T|\log\beta}\).

For every real \(m\in J\Subset(-1,\infty)\), all sixteen spin choices, and
\(k\) disjoint boxes, the signed marked result uses \(Z_4\), keeps the
original charge normalization and negative exponent, and gives for fixed
\(M\ge1\),

$$
\frac1{Z_4}\left|I^\eta\!\left[
\prod_Ty_T\prod_{i=1}^h\lambda(r_i)\right]\right|
\le e^{-ck\beta^2}(C\sqrt{\beta/M})^h.
$$

The threshold on \(N\) depends on \(M\). The proof then includes all onsite
mass insertions in the selected boxes and obtains

$$
\frac1{Z_4}\left|I^\eta\!\left[\prod_TY_{i_T}(T)\right]\right|
\le e^{-c'k\beta^2},
\qquad i_T\in\{0,1\}.
$$

The all-period theorem removes the earlier tiling restriction. For every
sufficiently large integer \(N\), every seam \(\eta\), and

$$
-\frac b\beta\le m\le m_1,\qquad m_1>0,
$$

it defines the original signed partition \(Z_\eta\), the complementary
cofactor \(F_k(m,\eta)\), and proves

$$
1\le \frac1{Z_\eta}\int
\max_{0\le k\le6V}(c/\beta)^kF_k(m,\eta)\,d\mu_\beta
\le1+Ce^{-c'\beta^2}.
$$

It also claims one common gauge event, independent of \(m,\eta\), on whose
complement the original vacuum has positive orientation and
\(\sigma_1\ge c/\beta\), and

$$
\left|Z_\eta/Z_{\eta'}-1\right|\le Ce^{-c'\beta^2}.
$$

The auxiliary mark insertion further gives, for fixed \(u\ge0\),

$$
\frac1{Z_\eta}\int\mathbb E_y
 [L^\eta(e^{uM/\beta}-1)]\,d\mu_\beta
\le C_ue^{-c_u\beta^2}.
$$

## Comparison with the earlier restricted theorem

The earlier theorem required equal \(L^4\) tiling boxes and \(N/L\) even,
and proved the strict-subpole estimate on that restricted cofinal domain.
The new disjoint-box argument permits arbitrary vertex-disjoint boxes,
random translated cuts, odd or even periods, nonuniform rectangular
partitions, and all sixteen seams. The all-period theorem uses the same
strict \(b<b_{\rm pole}\) margin, the same constrained low-box input, and
the same contact, seam, and signed-integral mechanisms. It removes
divisibility; it does not remove the strict-subpole margin.

The period domain is arbitrary integer \(N\) only along
\(\beta=4\log N/K\) with fixed \(K\). The bounds are not uniform as
\(b\) increases to \(b_{\rm pole}\), and their constants depend on
\(b,K,m_1\). The mass interval in the final theorem is
\([-b/\beta,m_1]\); the broader compact \(J\Subset(-1,\infty)\) belongs to
the intermediate signed-mark estimate, not to the critical endpoint claim.

The normalization comparison is internal to this strict band: the signed
marked estimate is stated in \(Z_4\) units, while the final theorem uses
\(Z_\eta\) and proves seam ratios. This does not provide a comparison to a
different physical renormalization, nor a uniform limit at \(b_{\rm pole}\).
The positivity claim is likewise a strict-subpole original-partition
statement, not unrestricted positivity of the signed Wilson theory.

## Gate ledger

- **C14 — partial.** The results add all-period, all-seam strict-subpole
  control of complementary cofactors, low-box marks, near-zero gap events,
  and onsite mass insertions. They retain singular and topological
  cofactor sectors at each fixed cutoff. They do not give the physical
  massless source-integrability estimate on the interacting critical
  trajectory, uniform control as \(b\) reaches \(b_{\rm pole}\), or the full
  normalized low-energy source mechanism required by C14.

- **C18 — partial.** The all-period theorem controls normalized source
  ratios and seam ratios at fixed strict subpole, with an exponentially
  small exceptional contribution. It does not provide the scale-induction
  normalization along a moving critical trajectory, nor a uniform
  numerator/denominator estimate at the critical endpoint. The fixed
  \(M\) order of limits and \(N\)-threshold dependence remain explicit.

- **B08 — open.** These estimates do not specify and solve the
  gauge-invariant renormalization condition for the interacting soft
  gluino mass, prove existence of the critical bare trajectory, or show
  that the trajectory remains in the source/locality domain. The theorem
  explicitly states that every fixed strict-subpole band is excluded as
  the nontrivial supersymmetric trajectory under its physical-word
  hypotheses, and that the estimate is not uniform as \(b\) reaches
  \(b_{\rm pole}\). No B08.3--B08.5 closure follows.

Signed scope assessment: OpenAI Codex, /root/scope, internal AI reviewer.
