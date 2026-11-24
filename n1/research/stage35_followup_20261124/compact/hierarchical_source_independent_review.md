# Independent scope review of the complete hierarchical-source bound

**24 November 2026. Reviewer: compact covariance work stream.**

Reviewed artifact:
[`conditional_density_and_full_sources.md`](../sources/conditional_density_and_full_sources.md).
This reviewer did not write the source proof. The review concerns its stated
nonnegative-bare-mass theorem, including the normalized physical Pfaffian,
and its explicit vanishing conclusion. It does not close C14 on the tuned
interacting mass trajectory.

## 1. Single-link polynomial and conditional normalization: passes

One physical Wilson link changes only entries whose two endpoints lie in
the 24 spinor-color rows of its endpoint sites. A Pfaffian matching uses
at most 12 such changed entries. Since an adjoint transport is quadratic
in the four fundamental unit-quaternion coordinates, the resulting
single-link Pfaffian polynomial has degree at most 24. No bound involving
the total number of lattice rows is needed.

For nonnegative bare mass the complete oriented physical Pfaffian is
nonnegative. The previously established strict positivity at positive
mass and positive thermal partition function at zero mass are the
necessary inherited inputs. They are used explicitly, rather than
replaced by positivity of a lifted fine Pfaffian.

The stereographic Haar density is exactly
`4 pi^(-2)(1+|z|^2)^(-3)`. Multiplication by `(1+|z|^2)^24` turns the
Pfaffian into a nonnegative polynomial of degree at most 48. The
one-variable Legendre reproducing kernel has absolute bound
`49^2/(2r)` because `sum_(j=0)^48 (2j+1)=49^2`. The product of the
three bounds gives `49^6/(8r^3)`. This verifies the lower integral
bound in the source proof, including its factor eight.

Six plaquettes, each costing at most `4||U-U_0||` in the Wilson
action difference, give the complete action bound `24||U-U_0||`.
The chart bound `||U(z)-U_0||<=2|z|` and the chosen radius
`r=(1+48 sqrt(3)/g^2)^(-1)` then keep the Boltzmann variation
below a factor `e`. The powers of four in the denominator are
`24+3=27`. The resulting conditional density bound

\[
 \frac{e\pi^2 4^{27}49^6}{32}
        \left(1+\frac{48\sqrt3}{g^2}\right)^3
 \tag{1}
\]

has all constants accounted for. Mixing conditionals proves the
same bound when fewer other variables are conditioned on;
the product rule therefore gives its `s`-th power for any
specified `s`-link conditional density. At mass zero, the
zero-normalizer exteriors have zero marginal probability, so the
almost-everywhere and integrated statements are legitimate.

## 2. Full-color Haar small-eigenvalue tail: passes

The internal cube has `L^4` vertices and `4(L-1)L^3` edges. An
internal spanning tree removes exactly `L^4-1` edge variables
from the Haar computation, leaving

\[
 4(L-1)L^3-L^4+1=L^3(3L-4)+1
 \tag{2}
\]

independent Haar chords. This is only an exact gauge-coordinate
change for the auxiliary Haar probability. The physical
fermion matrix and its source polynomial remain complete.

The path estimate from the normalized eigenvector uses at most
`4(L-1)` tree edges. The lower bound on its root norm and the
chord residual bound follow from the stated threshold
`epsilon<=1/(1024 L^6)`. The unit sphere of real adjoint color
directions requires at most `16/delta^2` net points. A fixed
direction is sent uniformly to that sphere by an independent
Haar adjoint rotation, so its allowed cap has probability
exactly `9 delta^2/4`.

The net cost removes precisely one power of `delta^2` from the
chord count. Thus the probability exponent is
`p_L=L^3(3L-4)`, rather than the raw chord count. The threshold
constant is bounded by
`64(9/16)^(p_L+1)<=1` for all `L>=2`, since `p_L+1>=17`.
The inverse-moment tail integral gives exactly

\[
 \frac{p_L}{p_L-k}(1024L^6)^k,
 \qquad 0<k<p_L.
 \tag{3}
\]

For `L=3`, the three relevant integers are `p_L=135`,
`4(L-1)L^3=216`, and `1024L^6=746496`. They are correct.

The transfer from Haar to the physical law uses the bound in
section 1 on all 216 internal links, so its normalization cost
is local. It assumes no independence of cubes in the physical
measure.

## 3. Complete Wilson inverse and arbitrary gauge-dependent sources: passes

At nonnegative bare mass, the Hermitian part of `D_W` dominates
the full positive covariant difference form. Conjugating by
its inverse square root gives an operator whose real part is
at least identity; its inverse has norm at most one. Sandwiching
that inverse between the complete source rows gives the claimed
matrix-norm bound, not merely a real-part bound.

The sum of the internal cube forms is smaller than the full
covariant form by the nonnegative inter-cube edge squares.
The antiperiodic temporal seam stays in the full form and is
placed on cube boundaries. Inverse monotonicity then justifies
the auxiliary cube comparison. All cube eigenvalues are positive
almost surely by the Haar tail, and the physical law is
absolutely continuous with respect to Haar.

The weighted convexity estimate for the sum of cube inverse
eigenvalues does not use independence. It leads to the moment
bound with the displayed fixed cube exponent and the exact
factor `p_L/(p_L-k)`.

The actual hierarchical path transport is orthogonal on color
at every fine site. Multiplication of the complete restricted
row by its adjoint therefore gives exactly the scalar identity
matrix stated in the source proof. Summing the deterministic
row budgets gives

\[
 a^5R^{-8}(R/a)^4=\frac{a}{R^4}.
 \tag{4}
\]

This calculation has no dependence on when the paths branch
in Euclidean time. It therefore addresses the actual
hierarchical source which the preceding time-local majorant
argument did not cover.

## 4. Every source degree and exact kernels: passes

The complete compatible source list permits use of the stated
unitary charge matrix in relating the source covariance to its
Hermitian row norm. At invertible physical matrices, each
coefficient is the full vacuum Pfaffian times the corresponding
source-covariance Pfaffian. Its determinant bound uses every row
of that coefficient. For any fixed finite list, one can choose
a fixed cube side `L=3^q` with `p_L` strictly greater than every
required moment degree. This keeps all coefficients on a
cofinal family of the same periodic lattices.

The 12-output norm bound has exponent three because the six
skew singular-value pairs enter the square root of the
coefficient-square sum. Expanding `(1+t^2 ||covariance||^2)^3`
requires only moments two, four, and six, all below 135. The
four terms in the resulting bound therefore retain all 4096
source subsets, including the zero odd coefficients.

Passing from positive to zero bare mass is performed on the
original complementary-Pfaffian-minor polynomials and their
finite compact integrals. The denominator has a positive
zero-mass limit. This retains the exact kernel-saturating
coefficients; no inverse is used to define them on a kernel
stratum.

## 5. Refinement and milestone scope: passes with the stated exclusion

With `a=ell/N` and `g_N^2=K/log N`, the source bound is a fixed
constant times `N^(-k)(1+c log N)^(3 E_L)`. Expanding the
finite polynomial and maximizing `x^s exp(-k x/2)` gives
exactly the source proof's finite sum and the factor
`N^(-k/2)`. Thus every positive fermion degree vanishes in the
absolute gauge integral for this source normalization, uniformly
over gauge spectators in a fixed supremum-norm ball. Fixed
powers of logarithmic row normalization do not change that
conclusion; a noninteger power can be bounded by a larger
integer power on `N>=e`.

This is a substantial new bound on the actual hierarchical
sources under the full physical law. Its physical conclusion
is decoupling on the stated nonnegative bare-mass sequence.
It supplies neither a nonzero limiting fermion theory nor a
comparison to the interacting Wilson critical trajectory.
Negative bare mass loses both nonnegative Pfaffian conditioning
and the positive-form inverse comparison. The source proof
states these losses explicitly and does not import the result
to that mass domain.

**Review decision:** the normalized nonnegative-bare-mass source
theorem and its vanishing conclusion pass this independent
scope review. C14 remains partial under its unchanged
construction-wide criterion. A pointwise supremum of
conditional coarse source ratios, inverse-spacing composite
rows, and the interacting tuned mass domain remain excluded.
