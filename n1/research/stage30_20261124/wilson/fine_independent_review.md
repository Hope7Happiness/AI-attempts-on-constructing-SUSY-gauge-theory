# Independent review of the Wilson fine-operator packet

24 November 2026. Review by the coordinating agent, independently of
the author of `fine/`. This review uses the fixed milestone map
version 1.0.0. It changes no acceptance criterion or weight.

## C01: the actual physical fine gap

The 81-site transported variance splits exactly into the squared
coisometric average and deviations. Comparing each site with its
root costs at most eight edges and at most 81 occurrences per
edge. Consequently the coefficient 648 in equation (4) of
`fine/gap_and_locality.md` is sufficient on every compact gauge
configuration, including temporal antiperiodic transport.

The Hermitian part of the full Wilson matrix is the bare mass plus
one half the covariant difference energy. The normalized physical
kernel has precision `3C` and mean `Q lambda/sqrt(3)`, so it adds
exactly `Q^dagger Q`. The coercivity constant is at least
`1/1296 - 1/2592 = 1/2592`. The adjoint has the same Hermitian
part. This proves the claimed bounds for both inverse operators,
including negative bare masses in the declared interval. No inverse
of the physical Wilson matrix enters this argument.

I checked the canonical and oriented coarse measures explicitly:
`d chi/Pf(3C) = 3^(-6 Vc) d_C chi`. The conditional mean,
covariance and retained quadratic matrix agree with the separate
exact-blocking packet. C01 is accepted on the complete compact
integration domain.

## C02: common complex neighborhood and local trace ideals

Algebraic continuation of the inverse path, rather than complex
conjugation of a continued link, is necessary. The packet uses
that continuation. The real gap and the displayed perturbation
bound give the analytic inverse bound on the stated chart.
Finite hopping range one and averaging-product range eight imply
the weighted conjugation estimate. Its product with the complex
inverse bound is at most one quarter.

The separated Hilbert--Schmidt estimate has the full twelve-entry
site dimension and the smaller endpoint cardinality. A link
derivative has support in its cell and at most one adjacent site,
so rank 984 is sufficient. All derivatives of the actual forest
paths occur. Localizing matrices for these estimates does not
alter the fields being integrated. C02 is accepted.

## C03: full fine determinant, not a truncated response

Accretivity, charge conjugation and gamma-five Hermiticity show
that the lifted Pfaffian is positive with its fixed orientation.
The straight path to the identity has no zero, and fixes the
logarithm. This does not establish positivity of the unlifted
physical Pfaffian.

The connected-network coefficient norm is submultiplicative by
joining networks at the contracted endpoint. Its exponential
series bounds include all nonlinear path coefficients. The
chosen common radius makes the inverse series ratio at most
one eighth. In the rooted logarithmic derivative, summing the
finite differentiated support costs `82 * 12 / 2 = 492`, rather
than total lattice volume. Equations (13)--(14) therefore bound
every derivative order and specify the first four complete
degrees. The remainder follows from the same convergent series.

The finite-matrix prescription retains its entire scalar factor;
it has no heat subtraction. Canonical and oriented measure
conventions are explicitly reconciled. C03 is accepted in this
scheme, without a claim about normalized physical source ratios.

## C04: complete sources and their common radius

The source exponential has the required minus sign for odd
sources placed on the left. Gram orthogonalization bounds the
full Pfaffian without counting Wick pairings. The full conditional
mean and covariance give the retained-field norm, including all
source degrees. On the determinant's complex chart, the packet
correctly replaces every real inverse constant by its complex
bound. Its coefficient-kernel estimates use the same radius.

The row sums of the actual average and its reverse are nine and
one ninth. Their product gives the displayed quadratic and mixed
kernel constants. I also checked the full skew border: charge
conjugation makes its off-diagonal blocks negative transposes,
and eliminating either complete Gaussian block recovers the
physical identity. No coarse inverse is required. C04 is accepted.

## Scope and verification

These are four fine-integration milestones on the existing
Wilson--Majorana route. They do not close a critical mass
trajectory, physical source integrability, gauge-field cluster
expansion, continuum limit or restored supersymmetry.

The accompanying exact finite certificates check the algebraic
normalizations and saturated examples. The analytic conclusions
above rest on the written inequalities and their stated domains,
not on those finite examples.
