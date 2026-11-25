# Independent review of the Wilson E03 and E05 packets

**24 November 2026. Reviewer: the separate quartic/source-scope work stream.**

Reviewed against the unchanged map 1.0.0 acceptance in
`n1/milestones/ledger.json`, as restored from published baseline
`5ce61df976bb7d80a6744d244f2cd1f00f0fe7d5`.
The proof files are
[`positive_mass_contact.md`](../currents/positive_mass_contact.md) and
[`local_high_energy_subtraction.md`](../currents/local_high_energy_subtraction.md).

**Conclusion: accept E03 and E05 for the Wilson route, one point each,
on their explicitly stated nonnegative bare-mass trajectory.**
This is a mathematical scope review, not a claim of formal proof
verification or independent human refereeing. The finite certificate
checks identities only; the analytic arguments below are reviewed from
the proof text.

## 1. Model and sign hypotheses

The gauge variables range over the complete compact SU(2) product.
The field is one complete adjoint Majorana spinor, with periodic
spatial and antiperiodic temporal boundary conditions. The clover,
Wilson operator, current and spectator are exactly the stage-30
definitions. Neither a native action nor a charge-zero restriction is
substituted.

The proof of pointwise Pfaffian positivity is valid for `m >= 0`:

1. The displayed charge/chirality congruence has determinant one and
   makes the oriented Pfaffian real.
2. `Re D_W(m) >= m` excludes every positive-mass zero on every compact
   field.
3. The oriented polynomial has leading coefficient one and degree
   `6 V`, so it is positive on the positive real mass axis and
   nonnegative at zero by continuity.
4. Identity links with the thermal spin sign have no zero mode.
   Continuity supplies a positive open set, hence a strictly positive
   mass-zero partition function.

Consequently the full physical gauge marginal, not merely an auxiliary
lifted fine marginal, is a probability for `0 <= m <= 1/2592`.
Taking the supremum of a bounded gauge-dependent matrix before this
normalized integration is legitimate. This is the ingredient that
allows arbitrary additional bounded gauge spectators in E05.

No pointwise sign assertion is made at negative bare mass. Since E03
and E05 ask for specified contact and high-energy subtraction
theorems, and E05 explicitly asks for a *stated* physical cutoff
trajectory, the declared nonnegative family meets these acceptance
conditions. It does not establish that this family is the interacting
critical trajectory. That separate obligation remains B08/C16 and the
later current/continuum milestones.

## 2. E03: every acceptance condition

| Unchanged requirement | Reviewed conclusion |
|---|---|
| Complete Majorana, color-trace and Clifford contact factors | Equations (1), (2), (8) and (10) fix the original odd insertion order and both fundamental traces. The finite Berezin equation is polynomial and holds at physical kernels. Clifford multiplication retains the scalar and four-form matrices before any expectation. |
| Zero-total-momentum matrix | Spatial reflection has spin lift `i gamma_5 gamma_i`, preserves the charge form and Berezin orientation, and reverses the four-form coefficient. The actual Wilson vacuum expectation therefore kills that coefficient. Translation invariance makes the remaining scalar independent of the site. The complete matrix is exactly minus the mean of `sum_(a,mu<nu) F^2` times the four-dimensional identity. |
| Quantified smooth-test vacuum subtraction | The actual compact clover satisfies `sum_(a,mu<nu) F^2 <=24`. Fourier aliasing for the periodic product of the two thermal profiles gives the displayed bound `24 N^(4-r)` times the explicit Fourier seminorm and convergent reciprocal-lattice sum. At `r=6` this is `N^(-2)`; either canonical coupling normalization is also retained. |
| Separate vacuum and operator-valued assertions | The proof explicitly leaves all other terms in the exact Ward identity, and makes no assertion about contacts with arbitrary additional fermionic insertions. |

The physical powers also check: the divergence and spectator
dimensions add to eight, canceling the two four-volume factors before
the coincident Kronecker delta leaves the single lattice sum. The
subtracted continuum coefficient is therefore `a^(-4)` times the same
Wilson measure's exact mean. No numerical value for that mean is
required or assumed.

## 3. E05: every acceptance condition

### Complete low source contribution

The Hermitian matrix is the actual `gamma_5 D_W`. The smooth high
multiplier is bounded on every gauge field. Its transition function
is not an idempotent. The charge identity makes its source covariance
skew. Multiplication of the full finite Grassmann polynomial by the
inverse high Gaussian factor therefore defines an exact residual
polynomial, at physical kernels as well as on the invertible set.
Every source degree and every saturation coefficient is retained.

### Differential subtraction before gauge integration

The thermal momentum conjugation is correct. A half-integer temporal
plane wave cancels the original antiperiodic seam, giving the auxiliary
periodic array matrix with the indicated momentum phases. The physical
measure and Pfaffian remain thermal. Differentiating this auxiliary
Hermitian finite-range family is a matrix identity, not a change of
physical sector.

The absolute Fourier moments of the smooth multiplier follow from
the stated one-dimensional Plancherel/Cauchy--Schwarz bound. Repeated
Duhamel differentiation gives the displayed set-partition constants
and the power `b^(-j-1)` for order `j`. Taylor expansion through degree
five becomes a local differential expression in the overlapping
profiles at the same physical point.

The ordinary coefficient-density construction in Section 5a removes
any ambiguity concerning a lattice delta measure. The explicit
one-dimensional polynomial has the seven stated exact moments;
taking its four-fold product preserves moments through total degree
six. Its absolute integral bound is finite. The Taylor remainder is
`2^7/7!` times the seventh test derivative and the coefficient norm.
All spinor matrix entries are retained in this construction.

### Constants and normalized remainder

There was a potential distinction between a matrix pairing bound and
a coefficient total-variation bound. The final proof resolves it:
the full right curvature column has squared Hilbert--Schmidt norm

`4 sum_(a,mu<nu) F_mu,nu^a F_mu,nu^a <=96 <144`.

Together with the force row norm at most 48, spatial
Cauchy--Schwarz gives the asserted total-variation coefficient bound
`576 V`; the current has `144 a V`. The use of the spin trace to bound
this norm does not replace the external spinor matrix by a trace.
The `4^j` ordered vector-index strings are included explicitly in the
coefficient bound.

On `a=ell/N`, `b=N^(-1/8)`, the exponents are exactly

\[
V a^6 b^{-7}=\ell^6N^{-9/8},\qquad
V a^5 b^{-6}=\ell^5N^{-1/4},
\]

and the ordinary-density error at derivative order `j` is

\[
V a^{j+7}b^{-j-1}=\ell^{j+7}N^{-(23+7j)/8}.
\]

The pointwise bounds pass through the same normalized full physical
probability, including multiplication by every bounded gauge
spectator. For `g_N^2=K/log N`, both `1/g_N` and `1/g_N^2` leave these
remainders vanishing. The highest derivative coefficient tends to
zero in total variation; lower coefficients are allowed to diverge.

### Actual gauge locality

Fourier time truncation at `N^(1/8)` and the matrix exponential
polynomial through `ceil(N^(1/2))` use the original range-one Wilson
hopping. The Fourier tail is bounded by the displayed higher absolute
moment. The exponential tail follows from `k! >= (k/e)^k`; the
polynomial derivative factors are included. After multiplying by the
full volume and coefficient powers, increasing the Fourier moment
order gives an error smaller than any prescribed inverse power of
`N`.

Each final coefficient depends on links only within physical radius

\[
\ell\bigl(N^{-1/2}+4N^{-1}\bigr).
\]

This tends to zero. The construction is gauge covariant before
averaging and retains the temporal seam. Thus it meets the specified
link-locality and discarded-part requirements, rather than merely
declaring a finite spectral split.

## 4. Claims not earned by these two milestones

The reviewed arguments do not prove an interacting critical mass,
cutoff-uniform infrared bounds on the complete residual source
polynomial, convergence of that residual current pairing, restored
supersymmetry, an operator-valued contact hierarchy, or a continuum
supercharge algebra. In particular they do not close C14, E07, E09,
E12 or the reconstruction milestones.

They do prove exactly the E03 vacuum contact subtraction and the E05
local high-energy subtraction on their declared Wilson family.
