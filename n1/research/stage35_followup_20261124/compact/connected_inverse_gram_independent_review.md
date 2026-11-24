# Independent review: connected inverse, logarithm, square root and Majorana coefficient bound

**24 November 2026. Scope review of the complete finite-volume identities and
uniform connected coefficient estimates. These lemmas do not by themselves
complete C11.**

Reviewed sources:

- [finite_support_inverse_logarithm.md](../sources/finite_support_inverse_logarithm.md),
  including the gauge-Hessian application and inverse-square-root corollary;
- [analytic_majorana_gram.md](../gauge/analytic_majorana_gram.md), including
  its clarified attachment norm and positive interpolation replicas;
- the complete atom and complex-gap inputs in
  [curved_fermion_reference.md](../gauge/curved_fermion_reference.md) and
  [curved_gauge_hessian.md](../gauge/curved_gauge_hessian.md).

## 1. Inverse construction: the cancellation and support arguments pass

The hypothesis is a bound on the complete analytic atoms with their entire
background word lengths. It is stronger than decay in two matrix endpoints.
That distinction is necessary: a differentiated closed loop can pass far
from both differentiated edges.

With the notation of the reviewed proof, retaining atoms of length at most
`ell` gives

\[
 \operatorname{Re}A_\ell\ge c/2,\qquad
 \|A_\ell\|\le H,
 \qquad \lambda=2H^2/c.
\]

The full-space contraction calculation is exactly

\[
 \|(1-A_\ell/\lambda)v\|^2
 \le\left(1-c/\lambda+H^2/\lambda^2\right)\|v\|^2
 =\left(1-c^2/(4H^2)\right)\|v\|^2.
\]

For at most twelve internal coordinates, the Hilbert--Schmidt estimate on
one complete block row gives the factor `sqrt(12)`. There are at most
`(2 n ell+1)^4` nonzero endpoint blocks. Cauchy--Schwarz therefore gives

\[
 \sum_y\|S^n(x,y)\|
 \le\sqrt{12}(2n\ell+1)^2q^n,
\]

and the same column bound. The calculation uses the operator cancellation
before expanding in background Taylor coefficients; an absolute path
expansion at that stage would lose the contraction.

Every entry through power `N` depends on a fixed finite box. The common
column box can be larger than one row box, but the declared
`V_N=(4N ell+3)^4` includes it, and `D_N=12 V_N` includes the link
coordinates. For each Taylor multi-index, all entries in one row or column
can be bounded in a **common** Cauchy integral. Summing their norms inside
that integral gives the row estimate before the multi-index sum. Hence

\[
 \sum_\alpha(s/\rho)^{|\alpha|}
 =(1-s/\rho)^{-D_N}<2
\]

really is a common row/column conversion cost. There is no independent
entry supremum followed by a number-of-sites loss.

The order of choices is valid. The polynomial row bound

\[
 B_\ell=\frac{\sqrt{12}(2\ell+1)^2}{\lambda}
              \frac{1+q}{(1-q)^3}
\]

does not depend on `N`. First choose `ell` to suppress the full-word tail
times this polynomial, and only then choose `N` to suppress `q^N` times
its range count. The subsequent smaller analytic radius and support
exponent are positive constants independent of the total volume and step.

The exact identity and the resulting bounds are

\[
 AT=1+E,\qquad
 \operatorname{row}E\le\frac1{12}+\frac1{12}=\frac16,
 \qquad A^{-1}=T\sum_{n\ge0}(-E)^n.
\]

Matrix products join the support families at the summed endpoint.
For a fixed interior root, the union inequality

\[
 \operatorname{root}(BC)
 \le\operatorname{root}(B)\operatorname{row}(C)
       +\operatorname{row}(B)\operatorname{root}(C)
\]

counts both possible root placements. Its iteration gives the factor
`n` in `root(E^n)`, paid by
`sum n(1/6)^(n-1)=36/25`. For long original atoms, counting possible
initial endpoints by `(2w+1)^4` and retaining an exponential length
reserve proves the stated finite rooted tail bound. This remains valid
for nonconstant backgrounds and all periodic identifications.

**Verdict:** the displayed decomposition is a complete connected
background-support representation of the actual inverse. The finite
polynomial is an intermediate identity; the infinite remainder is retained.

## 2. Scalar logarithm and Pfaffian: the absolute normalization passes

The grouping `m=nN+r`, `1<=r<=N`, enumerates every positive power of
`S` exactly once. The logarithm is expanded in chains of fixed boxes,
not in a sequence of growing filled boxes. Its scalar singleton term is
retained. During this review the bound for that singleton was corrected to

\[
 12e^a|\log\lambda|,
\]

as required by the stated `exp(a |support|)` norm.

The remainder `F=A_ell^{-1} R_ell` satisfies

\[
 \operatorname{row}F\le\frac1{11}.
\]

In the logarithm series, the number of possible root positions in a
chain cancels its `1/n`; the remaining series is `11/10`. The finite
trace costs at most twelve. These are exactly the factors in the proof.

Along `A_ell+t R_ell`, accretivity persists by convexity, and
`||tF||<1`. Differentiating the two stated trace-log expressions and
using finite-dimensional trace cyclicity proves equality with the
principal logarithm, including its constant. No branch integer is lost.

For the full charge-compatible matrix, interpolation from the identity
is nonsingular and preserves `(CA)^T=-CA`. Thus

\[
 \left[\frac{\operatorname{Pf}(CA)}{\operatorname{Pf}C}\right]^2
 =\det A
 =\exp[\operatorname{Tr}\Log A]
\]

and continuity from `A=1` fixes the sign. The proof concerns the complete
lifted reference matrix, including every spinor and color coordinate. It
does not assert that the massless physical Pfaffian is nonzero.

## 3. Verified atom inputs and square root

The fermion application retains all 24 path orders and every integer
winding displacement. With the reference's complex radius,
`3 rho <= sigma/4`, its declared

\[
 \beta=\sigma/4,\qquad
 H=4\left(\frac{1+e^{-\sigma/2}}{1-e^{-\sigma/2}}\right)^4
       +e^{48\rho+4\sigma}
\]

pays respectively the complete Dirac path sum and the length-sixteen
forest words of `Q_3^dagger Q_3`. The complex accretivity constant
`1/(8 M_f)` follows from the proved real gap and complex perturbation
bound. There is no change of field space or source convention.

For the loop-Hessian atom bound, the rooted four-word count contributes
`12 M_K` times the word length. Two derivatives contribute
`(9/4)` times its square. The elementary length-moment estimate therefore
gives exactly

\[
 12\cdot\frac94\cdot3072=82944.
\]

The local correction contributes

\[
 \frac94\,24\,[4\cdot16\,e^{6\rho+4\beta}
                   +64\,e^{12\rho+8\beta}]
 =3456[e^{6\rho+4\beta}+e^{12\rho+8\beta}].
\]

The normalized coarse-kernel Hessian remains an additional required
finite-support atom. The proof explicitly does not infer its positive
complex gap from the Wilson action alone.

For the inverse square root, the real spectral identity and its
holomorphic continuation give

\[
 A^{-1/2}=\frac1\pi\int_0^\infty
                    t^{-1/2}(A+t)^{-1}\,dt.
\]

One common finite-support construction with `H+T_0` covers
`0<=t<=T_0`, where `T_0=2eH`. On the remaining interval, the atom-chain
union bound is stronger than generic norm submultiplicativity:

\[
 |\cup Y_k|\le1+\sum w_k,
 \qquad \operatorname{row}(A^n)\le e^aH^n.
\]

This includes the identity singleton at `n=0` and yields the stated
`2/t` row bound. The rooted bound is
`e^a/t+4J_A/t^2`. Integrating these bounds gives the precise factors
`4/sqrt(T_0)`, `2e^a/sqrt(T_0)` and `8J_A/(3 T_0^(3/2))` in the
reviewed theorem. Each integration parameter multiplies coefficients
assigned to fixed finite supports, so coefficientwise integration is
justified by the displayed absolute bounds.

**Verdict:** the square root and its full determinant are controlled in
the connected coefficient norm, under the theorem's actual atomic and
complex-gap hypotheses.

## 4. Background-dependent Majorana Gram estimate passes

The skew representation is an identity on the complete covariance:

\[
 v_i=(C_i/\sqrt\Lambda,\sqrt\Lambda e_i),\qquad
 J=\frac12\begin{pmatrix}0&1\\-1&0\end{pmatrix},
 \qquad v_i^T Jv_j=C_{ij}.
\]

The identity uses the bilinear transpose, not complex conjugation of
background variables. For ordinary fixed coefficient vectors,
`Pf(A)^2=det A` and the scalar Gram inequality give

\[
 |\operatorname{Pf}(v_i^TJv_j)|
 \le2^{-n/2}\prod_i\|v_i\|.
\]

The Pfaffian is multilinear in the complete row vectors. Expanding those
vectors in their actual background coefficients **before** applying this
scalar inequality proves

\[
 \|\operatorname{Wick}_n(C)\|\le(2\Lambda)^{n/2}.
\]

This does not make an invalid square-root inference in a coefficient
Banach algebra. The constant vector on a field endpoint costs no new
support only when that endpoint already belongs to a charged original
interaction support. The reviewed statement now explicitly uses that
attachment norm; a standalone norm also counting those endpoints pays
`exp(b n)`.

A positive interpolation matrix of vertex labels is represented by real
unit Gram vectors. Tensoring each of the two row-vector halves with the
appropriate label vector preserves every coefficient norm. Hence the
bound is independent of the number of interaction vertices. An absolute
replica row sum, which could grow with that number, is not used.

Each residual covariance-row support contains its own field endpoint.
After tree supports have connected the original vertices, every such
piece attaches to the existing connected union. The extra root-placement
count must be paid by the stated spare support exponents and finite
endpoint-distance sum. The revised note states a separate input/support
budget instead of silently reusing the already rescaled fixed-reference
theorem. Its conservative constants leave room for these losses.

## 5. Remaining interface before a full C11 decision

These reviews pass the lemmas just stated. The curved integration theorem
must still verify their hypotheses after every actual substitution.
In particular, evaluating a gauge-Hessian word at the stationary mean
changes its background support: the mean has its own connected expansion.
It is not valid to keep the original word as the entire support.

A sufficient explicit conversion is available. After proving a row norm
with positive connected-support exponent, assign each composed coefficient
its full connected union `Y`. A spanning walk permits a length label
`w=2 |Y|`; this controls both the support cardinality and its distance
from each endpoint. Reducing the word-length exponent correspondingly
then supplies the hypothesis of the finite-support theorem. The composed
row constant and analytic radius still have to be stated in the assembly.

For bosonic whitening, the real map must be the complete matrix
`A^(-1/2)` and its determinant must remain the full scalar factor proved
above. A product of fluctuation balls defines its exact image as the
GOOD domain. It cannot be identified without proof with a different
product cutoff in the unwhitened links. Its compact complement remains
part of the original physical integral.

The final C11 review must also inspect the entire even interaction,
background-dependent source shifts and contacts, all scalar factors,
uniformity over intrinsic curved coarse backgrounds and every step,
and the initial Wilson membership estimate. Output membership in the
next step, the full compact complement and critical physical
normalization remain the separate frozen milestones.
