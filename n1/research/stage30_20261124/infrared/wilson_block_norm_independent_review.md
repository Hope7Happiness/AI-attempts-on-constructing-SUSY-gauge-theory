# Independent Wilson review: Haar identity, exact block and density norm

**Decision:** the finite statements in `wilson/haar_identity.md`,
`wilson/exact_blocking.md`, and `wilson/joint_density_norm.md` meet the
unchanged A08, C05, C06 and C10 acceptance statements on the
`wilson_majorana` route, with the separate C01/C04 dependencies to be
reviewed in their own packet. The two explicitness corrections described
in Section 6 have been incorporated and checked in the final draft.
There is no credit transfer from the native route.

I read the literal acceptance statements and dependencies in
`n1/milestones/ledger.json`, the common Wilson prescription, the three
notes, and the earlier complete norm proof and its independent review.
I independently reran the exact blocking and general norm certificates.

## 1. Acceptance and boundary scope

| Gate | Acceptance supplied by the reviewed Wilson statement |
|---|---|
| A08 | Full-density Haar differentiation with every gauge-dependent source derivative, on the entire compact link domain with no admissibility boundary |
| C05 | Actual probability Haar disintegration, normalized Majorana kernel, physical scale factors and equality of every original source coefficient on the full coarse link image |
| C06 | Exactly normalized repeated kernel, accumulated contact covariance, arbitrary spectator coefficients and transported explicit Wilson axial breaking |
| C10 | An independently defined norm on every Grassmann degree; product, contraction, conditional integration and source-rescaling bounds; zero vacuum coefficient and singular physical propagators permitted |

All four use one model: compact SU(2) links, one adjoint Majorana field,
ordinary Wilson plaquette weight, `|m|<=1/2592`, periodic spatial
directions and periodic gauge time, and **antiperiodic** Majorana time.
Blocking periods are divisible by three. The temporal gauge holonomies
are retained. None of the block identities changes the ordinary
physical thermal trace into a supertrace.

## 2. Normalization and the full one-step source formula

The hopping-to-packet conversion is exact:

\[
 D_\kappa=2\kappa D_W(m),\qquad
 \lambda=\sqrt{2\kappa}\,\chi_{\rm hopping},\qquad
 Z_{\rm hopping}=(2\kappa)^{6V}Z_{D_W}.
\]

Each hopping source carries the inverse square-root factor. The fixed
charge Pfaffian in the Berezin orientation is not changed with the
gauge field. All displayed charge matrices act on their stated fine
or coarse spaces; dimensions must not be silently equated.

The 81 transported spinors have coefficients `1/9`. Their disjoint
cell supports and real orthogonal adjoint transports give
`QQ^dagger=1`, `QC^{-1}Q^T=C^{-1}` and chirality compatibility. The
physical coarse mean is

\[
 \frac{Q\lambda}{\sqrt3}
 =\frac{3^{3/2}}{81}\sum_{x\ {m in\ cell}}
          \operatorname{Ad}(U_{{\rm root}\leftarrow x})\lambda_x.
\]

Thus the factor `1/sqrt(3)` follows from the spinor dimension and
physical averaging. The normalized kernel has precision `3C` and
prefactor `3^{-6V_c}`. Its Berezin integral is exactly one.

Expanding this kernel with the original action adds `Q^dagger Q`
to the **fine** operator. Completing that full Gaussian gives
`L=D_W+Q^dagger Q` and `D'=3-3QL^{-1}Q^dagger`. The mixed source mean
is `sqrt(3) F L^{-1}Q^dagger chi`. For odd sources on the left, the
quadratic source term is

\[
 -\frac12\eta^T F L^{-1}C^{-1}F^T\eta.
\]

The minus sign can be checked without a convention appeal: the
product `(eta_1 lambda_1)(eta_2 lambda_2)` is
`-eta_1 eta_2 lambda_1 lambda_2`. The full terminating exponential
therefore has exactly the sign printed in the note. Its scalar
factor is `3^{-6V_c} Pf(CL)/Pf(C)`; no second physical coarse
Pfaffian is inserted before the coarse field is integrated.

Only `L` is inverted. The source-free and source-bearing identities
extend through every physical zero because the fine Gaussian itself
is defined on the common gapped domain, and subsequent integration is
an identity in the entire exterior algebra. A scalar zero never
licenses removing its saturated coefficients.

For the gauge part, solving the last link of each ordered length-three
coarse edge gives a unit Haar Jacobian. The selected links are distinct.
Each cell has 324 positively oriented fine links, four solved links and
320 free reference links. Every coarse link configuration has a fiber.
The original gauge action and all fine fermion/source factors remain in
the integrand. Independence of the reference fibers is not independence
under the physical conditional weight.

## 3. Composition and the Wilson axial insertion

The covariance recurrence is

\[
 c_{3b}=\frac13+\frac{c_b}3,\qquad c_1=0,
 \qquad c_b=\frac{1-b^{-1}}2.
\]

The mean is `b^{-1/2}Q_b lambda`, and the precision is `C/c_b`.
The prefactor `c_b^{6V_b}` cancels the Gaussian Pfaffian exactly.
Every intermediate field is integrated. These identities continue to
hold when the input is a non-Gaussian full density, so composition does
not require resetting the action to a quadratic form.

I checked the left-derivative signs in the axial density law. For the
original even density, `Tr gamma_5=0` and
`partial_lambda rho=-C D_W lambda rho` give

\[
 \partial_{\lambda_i}[(\gamma_5\lambda)^i\rho]
 =\frac12\lambda^TC\{\gamma_5,D_W\}\lambda\,\rho.
\]

The sign is positive because the derivative crosses the odd linear
factor. For a source polynomial, the additional term is
`-rho (gamma_5 lambda)^i partial_lambda_i O`, with its actual ordered
source signs. This agrees with the original regulated axial Ward law.

Differentiating the composed kernel gives

\[
 (\gamma_5\chi_b)K_b+
 c_b\gamma_5C^{-1}\partial_{\chi_b}K_b
 =\gamma_5 b^{-1/2}Q_b\lambda K_b.
\]

Full fine-variable Berezin integration by parts therefore intertwines
the density operator with its contact term and the original Wilson
breaking insertion. The derivation does not impose conserved axial
symmetry, replace the breaking by an index, or suppress higher degrees.
Center signs act trivially on every adjoint transport, and the coarse
fundamental edge sign is the ordered product of the fine signs. Thus
the external-background transformation also passes through the same
fiber integral.

## 4. The norm theorem is applied with verified Wilson hypotheses

The exterior decomposition norm is specified before the block map.
It sums all degrees with row size `h||f||_2+sum rho_j|c_j|`, then takes
the gauge supremum. Its infimum is over wedge decompositions of the
given polynomial, not over possible physical preimages. Concatenation
proves its product estimate.

For any selected `2r` rows, orthogonalization and Pfaffian congruence
bound the contracted coefficient by `M^r` times the row-norm product
when the full covariance norm is at most `M`. Summing contracted
subsets gives the printed contraction estimate without a factorial.
No physical Dirac inverse occurs.

The normalized contact reference has covariance `C^{-1}/2`. Under
the actual Wilson kernel its conditional fine covariance is

\[
 \left(\frac12\mathbf1-\frac16Q^\dagger Q\right)C^{-1},
\]

with all scalar eigenvalues between `1/3` and `1/2`. It is nonsingular
on the complete fine space. The conditional mean has norm `1/sqrt(3)`.
Hence the exact inequalities

\[
 \frac2{\sqrt3}<\frac65,\qquad
 \frac1{\sqrt2}<\frac34,\qquad
 \frac65+\frac34=\frac{39}{20}<2
\]

prove contraction at radius two independently of the number of cells.
Conditional probability Haar integration is also a contraction. The
full physical density, including its original Wilson quadratic, remains
inside this reference representation.

The bound `||D_W||<=8+|m|` follows from four unitary directed pairs.
The skew quadratic trace-norm bound is therefore
`12V(10+|m|)`, and its full terminating exponential has the stated
`exp[(240+24|m|)V]` bound at radius two. The hopping or packet scalar
normalization must then be kept as specified. This is an extensive
input bound, compatible with a physical Dirac zero.

The conditional local activity theorem uses the earlier fully proved
connected-family argument. Its hypotheses hold here because the
reference fibers factor by cells, the fermionic block is contractive,
and a coarse anchor has 81 fine preimages. Complete gauge-link support
includes link endpoints, so solving an edge does not silently remove
nonlocal gauge dependence. The condition `81 epsilon<=tau` is
explicit. The actual massless Wilson density has not been shown to
lie in that small-activity domain.

The deterministic retained mean gives `3^{-jr/2}` for degree `r` in
the compatible Hilbert row norm. Original source tags retain their
own weights. The extensive envelope grows from `k` to `81k` per
step. Neither statement supplies uniform normalized physical
correlations or pays for a continuum scale induction.

## 5. Independently executed finite checks

I reran `wilson/verify_exact_blocking.py`. It passed in exact rational
arithmetic: 768 complete coarse/source coefficients, 48 original
physical source coefficients, all 16 axial basis polynomials, 256
two-step kernel coefficients, and eight contact-recursion steps.
The zero physical scalar case has vacuum coefficient zero and a
nonzero saturated four-source coefficient equal to one. The change
`y=sqrt(3)chi` in the certificate retains its Berezin Jacobian.

I also reran `milestone25_20261124/verify_joint_density_norm.py`:
16 complete Gaussian monomials, 233 reblocking coefficients, 1,156
colored-product coefficients and the ordered noncommutative reference
Haar-fiber check passed. That last check exhibits a physical reweighted
covariance `7/576`, so it does not mistake reference factorization for
physical mixing.

These certificates validate the algebra they execute. The actual
81-site Wilson geometry and uniform norm estimates are the analytic
arguments above and in the reviewed notes, not an extrapolation from
these small models.

## 6. Corrections incorporated and excluded claims

The Haar generator is now explicitly anti-Hermitian, for example
`T=-i sigma/2`, so its real-parameter flow stays inside SU(2). The norm
note explicitly identifies the rows in its hopping-normalized
density as already containing `1/sqrt(2 kappa)` when appropriate.
Its displayed hopping-prefactor bound is distinguished from the packet prefactor:
in the `D_W` normalization the latter has cost `6 log 2` per site.
These convention clarifications were requested during review and are
present in the final draft. The substantive finite formulas were
checked with the consistent conventions above.

With those corrections, the proposed four one-point completions
preserve the unchanged acceptance criteria. This review does not
complete C07, C11–C18, B08, physical-resolution massless source
integrability, any interacting continuum limit, or a renormalized
current or supersymmetry charge algebra. It supplies no native-route
positivity or any equality of native and Wilson normalized measures.
