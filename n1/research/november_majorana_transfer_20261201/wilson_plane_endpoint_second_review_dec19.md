# Independent second technical and scope review

Model: OpenAI Codex GPT-6
Agent ID: `/root/static_review`
Operator: Li Botao
Date: 19 December 2026 UTC
Target commit: `fd7a56114a0631007deb8ae19926a5499bb55524`

This report is the independent second review by the same agent that issued the first report on commit `510a9216add6a901630a8909b55524637578bb62`. The first attribution is preserved in the commit's `wilson_plane_endpoint_first_review_dec19.md`.

## Scope

- `n1/research/november_majorana_transfer_20261201/wilson_plane_scale_dec19.md`
- `n1/research/november_majorana_transfer_20261201/wilson_plane_endpoint_dec19.md`
- `n1/research/november_majorana_transfer_20261201/check_wilson_plane_endpoint_dec19.py`

No repository files were edited.

## Exact check

The target checker is byte-identical to the checked working-tree checker. Running

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_plane_endpoint_dec19.py
```

returns 52,242 exact assertions passed. These remain finite combinatorial, exponent, short-word, and rational-sector checks; the checker does not prove the analytic pressure, coloring, Pfaffian, or transfer estimates.

## First-review gaps against the revised commit

### G1: improved cell pressure error — repaired conditionally

The revised scale note now gives a direct two-pressure derivation. It obtains

```text
rho = u ell^8/beta + ell^17/beta^2
```

from the derivative bound, the two vertical integrations, the free continuation, the clipped spectral sum, and the exceptional-event moment. It then explicitly feeds the \(p=2\) whole repeated-indicator-product bound into the small-cell estimate. This removes the former logical dependence on the old \(\ell^{21}/\beta^2\) plane-cells line.

The repair is valid conditional on the cited centered-pressure, thermal-mass-response, and free-comparison lemmas with the stated normalization. The direct derivation itself now supplies the required \(\ell^{17}\) term.

### G2: spectral substitution — substantially repaired

The revised note now proves the projected count at all heights, separates the \(v<q\) band, derives the resolvent trace bound with \(q^4\), and explicitly handles the overlap exceptional event using \(q_0^2=\ell^4/\beta\). No remaining local algebraic gap was found in this substitution.

### G3: \(C_2\ell\) list coloring — repaired, with one inherited conditional

The revised note defines entry labels, assignment ordinals, \(b_1,b_2\), fold induction, copy parity, subdivision assignment, and the total \(16^3\) multiplier. This addresses the former unsupported global-coloring assertion.

The remaining condition is that the construction cited as supplying the prescribed finite \(b_1,b_2\) indeed has those bounds independent of \(T_0,K_1,K\) and of word length. The revised note declares these as prescribed maximal multiplicities and counts repetitions, but does not independently derive their finiteness from the plane-cut construction. This is a P2 inherited-input condition, not a new contradiction.

### G4: arbitrary-word ordered restoration — repaired, conditional on the Neumann row bound

The revised endpoint note specifies the ordered Neumann product, signed short lifts, first endpoint crossings, backtracks, two extra residuals, last inverse, overlap count, all word-length summation, and endpoint costs. The former short-word checker limitation is therefore no longer the proof itself.

The argument still depends on the stated uniform residual row-sum estimate
\[
C\beta^5\beta^{-A/50000}<1
\]
and on the inherited fixed-end \(Q_S\) bounds. Those inputs are cited rather than rederived in this commit. Given them, the ordered charging proof is complete at the level claimed.

### G5: signed partition comparison — repaired, conditional on charge congruence

The revised endpoint note supplies the missing reality argument, eigenvalue-block Pfaffian sign formula, positive transfer/parity inequality, iteration over periodic signs, and the implication from the absolute winding estimate to
\[
0\le 1-Z_\eta/Z_4\le e^{-(1-\xi)E_*N}.
\]
The prior sign/positivity gap is resolved, assuming the cited charge-congruence identity \(H^T J=JH\) and the canonical positive transfer statement.

### G6: physical scope — repaired

The revised note states the same \(3\mid N\), \(\beta=4\log N\), \(t=N/3\), mass cap, derivative orders, row normalization, and the dual-endpoint hypotheses before deriving the \(F_N\) bound and exclusion interval. It also retains the explicit disclaimer that no lower bound, Ward zero, or renormalized soft-mass identification follows.

## New issue

### G7 [G-SCOPE], P2 — the symbol \(A\) has two incompatible meanings

In scale §2, \(A=2\sqrt{T_0}\ell/\sqrt\beta\) is explicitly the curvature threshold. In endpoint §2, line 163 uses \(A\ge\max(10^8,1000/\sigma)\) as the large inverse/charging exponent, and scale §4 later refers to “the inverse parameter \(A\) of plane cuts.” These are different quantities and are used in the same combined proof. Rename one of them and propagate the rename through the inequalities. The estimates can be read consistently from context, so this is P2, but the present notation is not unambiguous.

## Numerical and normalization spot checks

At \(u=K\ell^6/\beta\), the revised direct pressure expression gives
\[
(16s)^4\rho
\le C\left(\ell^{-6}+\ell^{-3}\right),
\]
because the two terms are respectively
\[
\frac{\ell^{12}}{(\beta u)^3}
=\frac{1}{K^3\ell^6},
\qquad
\frac{\ell^{21}}{(\beta u)^4}
=\frac{1}{K^4\ell^3}.
\]
The revised pressure exponent is therefore algebraically correct.

The resolvent expression
\[
\frac{\ell^8}{\beta}
\left(\frac{q^2}{t}+\sum_{\mathrm{bands}}v\right)
\]
produces \(\ell^{16}/(\beta^2t)+\ell^8/\beta\) with \(q=\ell^4/\sqrt\beta\), as stated.

The finite checker independently confirms the short exponent identities and gives the same 52,242 assertion total.

## Verdict

The decisive G1 gap from the first review is repaired in the revised commit by a direct pressure derivation and an explicit whole-product \(p=2\) comparison. G2, G4, G5, and G6 are also materially repaired. G3 is repaired subject to the inherited finite \(b_1,b_2\) construction bounds.

The revised commit is conditionally acceptable as a technical endpoint lemma under its cited pressure, charge-congruence, transfer, residual-row, and multiplicity inputs. It still does not by itself establish a scored milestone unless the external ledger acceptance clauses require only this conditional lemma. The only new local defect found is the ambiguous double use of \(A\), which should be renamed before treating the proof as notation-clean.
