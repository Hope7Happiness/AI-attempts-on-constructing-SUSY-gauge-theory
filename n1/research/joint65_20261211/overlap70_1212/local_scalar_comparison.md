# Sharper local comparison for the original lifted Wilson and overlap scalars

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro `/root`.
Date: 12 December 2026, Asia/Shanghai. Issues #134 and #305.
Input main: `c1b58a6cf1d92f5b176565be6fc568571f6b93ce`.
This extends the candidate `local_lifted_gauge_comparison.md` at
PR #435, commit `9b2faaf4835d8e80af18b9ccff9b619441ff99c7`, blob
`c7f1634952e117524da3758cd2de9275552ec710`.
All notation, full operators, source laws and mass domains are those of
that note. No field or source restriction is made. No score is claimed.

## Exact improvement

For two fine histories differing on at most `k` positive links, the
original full matrices obey

\[
\|D_W(U)-D_W(U')\|_1\le16k,\qquad
\|D(U)-D(U')\|_1\le12k,\qquad
\|Q^\dagger Q-Q'^\dagger Q'\|_1\le24k.
\tag{1}
\]

The first bound applies to the original Wilson operator and the Wilson
kernel in the overlap definition. The second uses the original
half-overlap normalization and the full collar gaps at both endpoints.
The last applies to the original hard averages at side three and side
nine. Here the subscript `1` is the trace norm, exactly as in the input.

Consequently the constants in equations (4), (6), (7), (9) and (10) of
the input can be replaced as follows:

| Original scalar and domain | Previous per-link logarithmic constant | Proved constant |
|---|---:|---:|
| First Wilson lift, original mass interval | 124416 | 51840 |
| First overlap lift, complete original collar | 7488 | 2808 |
| Composed second hard Wilson lift, `m >= -1/(2*419904)` | 25194240 | 9237888 |
| Composed second overlap lift, the stated reduced fine-curvature domain only | 352719360 | 105815808 |

The actual conditional comparison still uses twice the listed constant
per freely changed hard-fiber variable. One such variable changes at
most two actual fine links. For the averaged Wilson first kernel the
factor two is unnecessary, as in the input.

## Full-operator proof

The difference of two adjoint SU(2) transports has trace norm at most
four. To verify the constant without a gauge approximation, multiply
by one endpoint's inverse. The relative adjoint transport is an
ordinary three-dimensional rotation. For its unit quaternion `(a,v)`,

\[
(1-R)^T(1-R)=4\bigl((1-a^2)1-vv^T\bigr),\qquad
\|1-R\|_1=4\sqrt{1-a^2}\le4.
\tag{2}
\]

This calculates the norm of the complete color transport; the unchanged
gauge integral is not replaced by a rotation parameter. Each original
Wilson hopping spin factor `(1+gamma_mu)/2` or `(1-gamma_mu)/2` has
trace norm two. This follows from the Hermitian Clifford identity,
`gamma_mu^2=1` and `tr gamma_mu=0`, on all four original spin
coordinates. Trace norm is multiplicative on tensor products.
The complete forward hopping difference therefore has trace norm at
most eight, and the complete backward difference has trace norm at
most eight. Their sum gives the first bound in (1). The temporal
antiperiodic sign is unit modulus and changes no norm. Summing the
single-link differences gives the result for `k` links.

For overlap, retain the complete Hermitian Wilson kernels `H,H'`
from the input. Their squared gaps are at least `1/2`. The symmetric
resolvent identity, subtracted before integration, gives

\[
\|\operatorname{sign}(H)-\operatorname{sign}(H')\|_1
\le {\|H-H'\|_1\over\pi}
\int_{\mathbb R}{dt\over 1/2+t^2}
=\sqrt2\,\|H-H'\|_1.
\]

Multiplication by chirality is unitary, and the literal normalization
of `D` contains a factor `1/2`. Therefore

\[
\|D(U)-D(U')\|_1\le8\sqrt2\,k\le12k.
\tag{3}
\]

Only the two full endpoint gaps enter. No interpolating gauge history
is assumed admissible, and all admitted connected components remain.

For either hard average, each cell row has twelve rows and satisfies
`Q_X Q_X^dagger=1` on the full onsite spin-color space. Its squared
Hilbert-Schmidt norm is twelve. A changed fine link affects at most
one such row: every actual transport path remains in its original
disjoint cell, including the concatenated side-nine paths proved in
`second_inherited_lift.md`, Section 2. The positive matrices
`Q_X^dagger Q_X` and `Q'_X^dagger Q'_X` therefore each have trace norm
twelve. The ordinary trace-norm triangle inequality gives twenty-four
for their difference. All unaffected rows cancel exactly. For several
edited links, sum the single-link differences. Intermediate gauge
histories are allowed in this estimate because the actual average is
defined on every compact history; no overlap gap is used for this
step. This proves the last bound of (1) without deleting any vector
from the original field integration.

The actual first precision is `L=D+Q_1^dagger Q_1`. Hence its trace-norm
change is at most `40k` for Wilson and `36k` for overlap. Along the
affine segment of the two full precision matrices the real part
retains the endpoint lower bound. The original Pfaffian orientation
is unchanged, and exact determinant differentiation yields

\[
\left|\log{q(U')\over q(U)}\right|
\le\tfrac12\sup\|L^{-1}\|\,\|L'-L\|_1.
\tag{4}
\]

The reviewed first inverse bounds are `2592` and `156`. Thus (4)
gives `20*2592=51840` and `18*156=2808`. The normalized kernel
prefactors cancel in this ratio. The matrix segment is used only
to estimate a determinant, not to introduce a new gauge measure.

Exact composition of the two original normalized kernels gives
`L_9=D_W+(1/4)Q_9^dagger Q_9`. Its trace-norm change is at most
`(16+24/4)k=22k`. On the input's full hard Wilson domain its inverse
norm is at most `2*419904`. Equation (4) therefore gives
`22*419904=9237888`.

For the overlap composition on the explicitly stated reduced
fine-curvature domain, the change is at most `(12+24/4)k=18k`,
and the inverse bound is `28*419904`. The corresponding constant is
`9*28*419904=105815808`. This last estimate has no extension here to
the whole original overlap collar.

## Consequences and limits

Insert these constants into the exact conditional density ratios of
`local_lifted_gauge_comparison.md`, Sections 3--5. The conditional
Haar measure, constrained energy minimum, collar replacement
certificate and complete mixed/contact Gaussian source estimate are
unchanged. Thus the same local excess-energy tails hold with the
smaller constants. In particular the full hard Wilson second output
retains its original inherited interaction and its complete specified
source polynomial through exact composition.

This improves the quantitative local comparison. It does not prove
that the constrained energy minimum is small, provide the missing
overlap replacement certificate, identify a lifted scalar with the
physical vacuum, pay the physical current rescaling, or close the
full rooted compact complement and next-input estimates of C14--C18.

`check_local_scalar_comparison.py` supplies independent exact finite
controls for (2), the full spin-color hopping factors, the full
cell-row trace calculation and all four constants. The analytic
trace-ideal/resolvent argument and its endpoint domains are stated
above; finite checks do not replace those proofs.
