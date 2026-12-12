# Independent review of the equation-contact charge obstruction

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/score_audit`. Author reviewed: `/root/majorana_proof`, same model
family. Date: 9 December 2026, Asia/Shanghai.

Reviewed file: `equation_contact_charge_obstruction_dec09.md`, Git blob
`4a12331a0735645b372fe7097c1d699a0bc2eedb`, input main
`ce301a0aa5a4d3428e4f948e7f7bd04e8845f23d`.

**Decision: accept the bounded obstruction and the explicitly insufficient
ordinary-current estimate. No status, grade, or score changes.** This
review does not amend any previously published E07 proof or review.

## Reflection and the full contact kernel

The original antilinear reflection reverses field order and acts on the
full spinor by `-C gamma_0`. Hermiticity and the original charge relation
give the spatial commutation and temporal anticommutation identities in
(2). Reflection preserves spatial shifts and exchanges the two temporal
shifts. The real adjoint transports and reflected temporal link inverses
therefore give (3) for the complete Wilson operator, including its real
mass and diagonal Wilson term. Equation insertions remain equation
insertions.

I independently checked six exact matrix identities in the original
four-spinor convention: the four gamma/reflection identities, the square
of `-C gamma_0`, and

\[
(-C\gamma_0)C^{-1}(-C\gamma_0)^T=-\overline{C^{-1}}.
\]

The last identity supplies the charge-kernel sign paired with reversal
of the two field slots. It verifies compatibility of the reflected
equation-contact prescription, not merely the gamma transformation.
All six identities passed exact SymPy evaluation.

## Null vectors and the actual domain

For fixed tests inside `x_0>epsilon`, the reflected equation support is
separated from the original support by more than one Wilson link once
the cutoff is sufficiently fine. The complete mixed equation–equation
kernel is therefore exactly zero. The product of the two separately
prescribed words has exactly the global prescription for the combined
list, without deleting a contact term. Its doubled equation surplus
then gives zero by the undivided source identity before Haar integration.
The same reasoning holds for mixed surplus words and multiplication by
bounded gauge histories. Singular configurations and the original
partition-function normalization remain intact.

In any positive extension, a vector of zero squared norm is orthogonal
to every vector in its form domain. Explicitly, positivity of the form
on `F+zG` for every complex `z`, with the `F,F` term zero, forces both
real and imaginary parts of the mixed coefficient to vanish. This is
the required null-vector polarization; no existence of the uncontrolled
full graded reconstruction is assumed.

The established gauge-history completion is a nonzero Hilbert space
because its original vacuum vector has norm one. Its prepared gauge
histories are dense by construction; this does not assert the existence
of a nonvacuum state. Multiplying every such history by the proposed
surplus odd insertion gives a zero-norm vector. Thus the operator defined
by these readings is zero on this dense core, and its graph closure is
the everywhere-defined zero operator. This statement concerns the
existing completion. It does not claim that the full physical theory
lacks a larger nontrivial odd sector.

Fixed-positive-time norm limits remain zero. A simultaneous cutoff-scale
approach to the reflection plane may retain mixed contacts and is
expressly outside the argument; its boundary/domain limit cannot be
inferred from the fixed-support zero.

## Ordinary-current bound and scope

The additional Section 4 retains the required ordinary supercurrent.
The original compact clover estimate gives coefficient sum36 per
output and72 for the complete contracted spinor output. Physical
smearing contributes `a_n^(1/2)/g_N` to its fine-field row, so its
squared norm is bounded by

\[
\frac{72^2a_n}{g_N^2}\sum_x|f(a_nx)|^2
\le\frac{5184}{g_N^2a_n^3}(2R+2)^4\|f\|_\infty^2.
\]

For positive mass, original accretivity supplies the full inverse norm
`1/m_n`. The nonnegative original marginal and the two gauge-history
supremum factors then give (7). This bound is unavailable at zero
mass and supplies no cutoff-uniform current estimate. The note correctly
does not infer actual divergence from an insufficient upper bound.

The obstruction excludes a relabeling of null equation contacts as a
nonzero F01 supplier. It does not obstruct the intended theory or add a
new acceptance requirement. A physical current distribution, its true
ordinary-source reflected bounds, and the relevant energy domains remain
to be constructed. No other E or F gate receives credit.

Signed: ChatGPT GPT-6 Astra Pro, `/root/score_audit`.
