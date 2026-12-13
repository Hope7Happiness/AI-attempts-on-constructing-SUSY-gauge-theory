# Scope review of the Wilson equal-time source supplier

Human operator: Li Botao.
Reviewer: OpenAI Codex, /root/scope, internal AI reviewer.
Date: 12 December 2026.
Issue: #270, November Wilson--Majorana source-pressure route.
Input main: 75505b985dff51c164909d695e35051282bc64b1.
No repository files were edited.

## Verdict

The source proof is a valid extension of the signed spatial-slice Haar argument within its stated domain. It constructs a filled-mode CAR dilation for an arbitrary orthonormal source-row system H, including measurable gauge dependence, and proves positivity of the induced equal-time source functional:

$$
0\le\omega_H(X)\le1
\qquad (0\le X\le1).
$$

It then combines this state property with the signed many-line estimate to obtain, for a finite source space and retained unselected links,

$$
\left|\omega_H\left(X-\int X\,dW\right)\right|
\le C_J\sqrt{d+a r_0+|S-S|/b}\,\beta^{-1/440}
 +C_J\sqrt{a(C_J\beta)^q}\,e^{-c_Jb/\beta}.
$$

The source-space growth restriction and the selected-link packing are explicit. The finite checker passes 3281 assertions. This is a one-slice source supplier, not the complete four-dimensional physical source hierarchy or a source-normalized all-depth blocking theorem.

## Immutable pin, blobs and replay

| Artifact | Pin | Git blob |
|---|---|---|
| wilson_slice_sources_dec12.md | 60faf7be7295ed7c6f9c889267bf18cf53028e27 | 616cf54c19b747d806d7e66d6d646e6a0a838599 |
| check_wilson_slice_sources_dec12.py | 60faf7be7295ed7c6f9c889267bf18cf53028e27 | 16eec914a19f574b062f483a3d8d766a50930343 |
| wilson_many_line_dec12.md | 1c3c04887a561cae7a6aac684468a886ec187fbb | 0b9c9b70c2525f261b7132c1d999b318567fa96a |
| wilson_slice_haar_dec12.md | 9df83433e2d2bb3a38b698cbcd038feb8aaa7f9d | 55875b3c12b6c6b2f09e6388fb85511b5d180906 |

Replay command from the repository root:

    python3 -I -B - < <(git show 60faf7be7295ed7c6f9c889267bf18cf53028e27:n1/research/november_majorana_transfer_20261201/check_wilson_slice_sources_dec12.py)

Observed output:

    3281 finite assertions passed

The checker certifies finite CAR dilation, matrix-unit expansion, contact ordering, disjoint-support packing and source-product compression. It does not evaluate the signed interacting integral or certify the analytic many-line and transfer inputs.

## Source-state construction

On a spatial slice, let q source modes be selected by an orthonormal row matrix H, with H H^\dagger=1. Put L=(1+m)^{-1/2}. The source reading replaces ordered annihilator and creator monomials by the corresponding coherent Grassmann rows, restoring L powers after ordering.

At fixed spatial gauge links the canonical transfer has one-particle matrix B_m with B_m at least (1+m) times the identity. The transformed physical annihilators have CAR matrix

$$
R=L^{-2}H B_m^{-1}H^\dagger,
\qquad 0\le R\le1.
$$

Adding independent modes d, the column

$$
A+(1-R)^{1/2}d
$$

has canonical CAR. It therefore gives a star representation of the q-mode matrix algebra. Compression to the fully occupied added-mode vector reproduces the ordered source reading, including the contractions between different ordered monomials. Positivity of a matrix interval is preserved by this compression. Combined with the positive transfer trace, this proves the state inequality above, even when H is a measurable function of spatial gauge links. No physical partition function is enlarged; the added modes are only a dilation for the inequality.

## Joint Haar/source estimate

Let a be the number of distinct tested spatial edges in one direction, let n=N/b, and let d=min(a^2,n^3). Retain all transverse links and r_0 additional unselected links. If H depends measurably on these retained links, has deterministic spatial support S, and X is a matrix-valued interval test with 0<=X<=1, the source proof uses translated disjoint row systems and one stacked CAR dilation. It does not multiply separately compressed matrices; it compresses the entire product at once, which is necessary because the CAR matrix R can have off-diagonal blocks.

The coefficient expansion costs the finite matrix-unit factor (C_J beta)^q for q source modes in each selected copy. The selected straight links satisfy the many-line hypotheses because packing excludes source-support intersections, retained-link intersections and shared plaquettes. The transfer polynomial interpolation then gives the displayed estimate in the verdict.

The example regime with fixed n, bounded r_0, |S-S| at most Cb, and q at most c b/(beta log beta) is a valid regime in which the second term tends to zero after choosing c sufficiently small. A full line and fixed normalized smeared rows are included. For gauge-independent H, the three spatial directions can be replaced successively by independent Haar variables.

The original coherent source is recovered with its L powers and its ordering signs. For example the diagonal bilinear is read with the required ordered complement relation; no inverse of a singular Wilson matrix is introduced.

## Assumptions and limitations

The theorem requires an antiperiodic transfer direction, real m in a compact subset of (-1,infinity), b at least C_J beta and dividing N, n at least 2, finite source support, and the selected-link distinctness/no-shared-plaquette conditions. The many-line pressure and imaginary-shift estimates are imported inputs, not reproved by this checker.

The source result controls a bounded equal-time matrix test and the specified ordered coherent source rows. It does not prove:

- the complete ordinary-gluino, supercurrent, composite or higher-contact hierarchy;
- a uniform source radius for all four-dimensional sources on the critical Ward trajectory;
- the complete generated local interaction and its next-input norm;
- the scalar vacuum-body cancellation through repeated blocking;
- a physical mass selector or critical Ward-root theorem;
- an arbitrary-depth source rescaling or summable remainder sequence.

The growing source space is a controlled finite-slice construction. It must not be promoted to a full source theorem merely because q may grow with b under the displayed restriction.

## C14 and C18 disposition

C14 remains partial. The source-state positivity and joint Haar estimate add a valid bounded equal-time supplier, but they do not control the complete physical source hierarchy, near-zero/saturation sectors and all required composite/current sources on the actual critical trajectory.

C18 remains partial. The source numerator is controlled only in this one-slice Haar comparison. The proof does not carry the extensive scalar contribution and its normalized source cancellation through arbitrary Wilson blocking depth.

## Ledger

| Item | Disposition |
|---|---|
| Filled-mode CAR dilation and positivity of omega_H | Accepted within the stated finite-slice domain. |
| Gauge-dependent source rows | Accepted within the measurable orthonormal-row hypotheses. |
| Increasing source-space Haar estimate | Accepted within the displayed q, support and packing bounds. |
| Complete physical source normalization | Open. |
| C14 closure | No closure; remains partial. |
| C18 closure | No closure; remains partial. |
| Exact blocked interaction and all-depth source induction | Open. |

Signed scope assessment: OpenAI Codex, /root/scope, internal AI reviewer.
