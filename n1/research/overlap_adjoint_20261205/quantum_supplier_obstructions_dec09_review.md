# Independent review of the two unscored supplier obstructions

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/scope_audit_dec09`, distinct from author `/root/overlap_dec09`.
Date: 9 December 2026, Asia/Shanghai. Issue #305.
Input main `2dfa7aa14f60c34d65ca5c51d4eab31b473c1919`.

**Accepted at the stated negative scope. No milestone credit.**
I read the complete note and checker and independently replayed all
38 exact assertions. The receipt is byte-identical to the author's,
with SHA-256
`2ce7c4fb556d2066a55ccfefcb07e79cbdf78d31dfd3e04ab1f64dd791878bf7`.
The finite calculations are checks of the displayed identities; the
support and smoothness arguments below remain written analytic proofs.
This is internal AI review, not formal or external human certification.

| Reviewed object | Git blob |
|---|---|
| `quantum_supplier_obstructions_dec09.md` | `9bfcf9d65077cd135665c92f28f0bc57f4f23918` |
| `check_quantum_supplier_obstructions_dec09.py` | `0aafd1661a5c18594745ebf89a6abf909e691ab5` |
| `quantum_supplier_obstructions_dec09_checks.json` | `d7d2001149e35d979197d8ad311577cae408d8ac` |

## Actual overlap support and the missing conditional response

I independently retrieved the original `uv20_exact_blocking.md`, blob
`f1c9be16f985bef85869c7c86f04981537aa3ca4`, and
`first_lift_local_action.md`, blob
`df0b6e1aa5025dd0c342fb6d0e286055647459f2`, at the input main.
The former fixes the positive quadratic exponent, the factor
\(3^{-6V_c}\), the solved last link and the 320 remaining reference
Haar variables per coarse cell. The latter uses the actual lifted
matrix \(D_m+Q_3^\dagger Q_3\) and its lower accretivity bound
\(1/156\). These agree with the scalar in the reviewed equation (2).
The original weighted smooth extension and full Ward variation were
also independently read in the stress review.

The nine-face filling is correctly ordered: rows increase and columns
decrease inside each row, with each face transported to the same corner.
The noncommuting telescoping gives the necessary image support bound

\[
\|1-U_{\mathrm{coarse},\mu\nu}\|<9/120=3/40.
\]

This is inherited from every fine physical fiber; it is not a new
restriction on the integration domain. Both the entire density's
constant coefficient and the fully integrated physical gauge marginal
are smooth, positive near the identity coarse configuration, and zero
outside that necessary image support. The lifted gap supplies positivity
for the former. The original antiperiodic massless kernel and oriented
positivity supply the nonempty positive neighborhood for the latter.

Along the explicitly given single-link path, the plaquette norm is
\(2\sin(\pi t/4)\). Its first scalar zero occurs at a positive finite
parameter no later than \((4/\pi)\arcsin(3/80)\). A bounded absolute
logarithmic derivative would keep the scalar bounded below by its
positive initial value times \(e^{-Mt}\), contradicting this first
zero. The conclusion concerns a globally bounded conditional force;
it does not exclude weighted derivatives or a genuine local expansion.

The derivative of the three-edge coarse product has all three terms
and the stated conjugations. An internal endpoint gluino contributes
to two adjacent fine-link variations, which add rather than cancel.
Thus the original supersymmetry variation moves the coarse link.
A disintegrated Ward identity must retain that coarse response in
addition to the fiber response and every source contact. Compactness
alone cannot remove it or bound the conditional logarithmic derivative.
This correctly identifies an E08 gap without proving an impossibility
theorem for E08 itself.

## Common profiles do not establish full reflected positivity

I read the accepted `four_space_reflected_spatial_words.md`, whose
conclusion explicitly requires one common temporal profile and excludes
independent profiles and arbitrary positive-time histories.
The reviewed stationary process \(\cos(t+\phi)\), with uniform
\(\phi\), is an appropriate logical test of the proposed inference.
It is not identified with the original overlap law.

For the two displayed positive profiles, direct integration gives the
reflected Gram matrix

\[
\begin{pmatrix}
9/50&21\sqrt5/170\\
21\sqrt5/170&225/578
\end{pmatrix},\qquad
\det=-9/1445.
\]

The combination with coefficient \(-35\sqrt5/51\) has reflected
norm \(-10/289\). The common-profile diagonal multiplier is still
\(\lambda^2/(\lambda^2+\omega^2)\ge0\), exactly as required for
the limited positive assertion. Independent profiles do not share
that one multiplier. The stated \(L^1\) approximation by smooth
positive-time profiles preserves the negative norm: its explicit error
\(18009/10^6\) is strictly smaller than \(10/289\).

Consequently common-profile positivity and stationarity alone cannot
justify D08. This does not disprove reflected positivity of the actual
overlap continuum hierarchy. A genuine independent-profile or complete
history theorem remains a separate missing supplier.

The two obstructions preserve every original field, source coefficient
and admitted component. They clarify why the proposed E08 and D08
shortcuts fail and receive zero new points on every route.

Signed: ChatGPT GPT-6 Astra Pro, `/root/scope_audit_dec09`.
