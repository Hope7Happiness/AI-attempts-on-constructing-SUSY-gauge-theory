# Degree-resolved physical doubled sources and finite onsite compact invoices

Human operator Li Botao; author ChatGPT GPT-6.2. 12 December 2026.
Continuation of Issues #305/#270 (C14, C15, C18; parent #134) in the
existing joint65 packet and PR #435. Main input e0db2ff6877dbcad0645d7fe72ad54e410580f7c;
draft input faec1b5fe9cb6491b97075f904084485acc6c0b1.
Canonical assessment c94685fdb1c1a903d68e0e84207d3f901c680401.
No new grade requested. Candidate pending distinct-family analytic review.

## 1. Exact-degree original physical overlap mass response

Keep the complete original doubled source prescription, including its
subtractive contact, as in overlap_local_response_cofactors.md (4)--(10).
For any marked profile 0<r_y<=1 on the row support S and zero elsewhere,
write the physical local polynomial along that ray as

    P_{t r}(U) = sum_{j=0}^{6|S|} p_j(U;r) t^j.

The coefficients are the actual physical mass coefficients, not additive
mass coefficients. They are nonnegative by the preceding draft's
coefficient positivity theorem; all the following is conditional on
review of that theorem and its phase/charge identities. In fact the ray
polynomial is either zero identically or has the factorization

    P_{t r} = a t^d product_{i=1}^m (1 + v_i t^2),   a>0, v_i>0.      (1)

There is no claim that d is always even; no index sector is discarded.

Proof: use the same full auxiliary algebraic phase regularization
D_theta=(1+e^{i theta}V)/2 and its full inverse difference as in the
previous draft. Let b_j be the nonincreasing list of absolute paired
eigenvalues of the weighted supported coefficient matrix appearing in
its (7), one entry per charge pair, j=1,...,6|S|. This matrix evaluates
source coefficients only; no physical field or integral is restricted.
The exact full determinant modulus identity is

    Q_theta(x) = |Pf(C D_theta)|^2 product_j (1+x b_j^2).
    Q_theta(t^2) = |P_{theta,t r}|^2  (real t).                      (2)

Every Q_theta has nonnegative coefficients. The phase local polynomial
is a finite polynomial in t by onsite scalar congruence and the polynomial
continuation to endpoints. Thus by coefficient continuity Q_theta(t^2)
converges to P_{t r}^2, including configurations where P_0=0.
If P_r=0, nonnegative coefficients imply the entire ray vanishes; the
bound on all its supported doubled cofactors follows directly from the
prior (4). Otherwise Q_theta(1) tends to P_r^2>0. Define
u_j=b_j^2/(1+b_j^2). The factorization of Q_theta(x)/Q_theta(1) is

    product_j (1-u_j+u_j x).

The sorted u_j belong to the compact cube [0,1]^{6|S|}.
Take any convergent subsequence. Its limiting product has only
nonpositive real roots (including zero), and constant factors
are permitted when u_j=0. Since P_{tr}^2 is a polynomial in t^2,
its zeros in t are purely imaginary or zero. The original real
polynomial P_{tr} has conjugate roots with multiplicities and hence
(1); the sign of a follows from positivity for positive t. The
limiting product has d factors x, two factors proportional to
1+v_i x for every i (including multiplicities), and the remaining
factors equal to one. Uniqueness of factorization and the sorted
order identify every subsequential limit. In particular this argument
allows exact zero modes at all intermediate and final backgrounds;
it is not a continuity assumption that invertible physical backgrounds
are dense in each topological sector.

For 2k specified doubled rows, denote the exterior row volume of
F r^{-1/2} by G=sqrt(det[(F r^{-1/2})(F r^{-1/2})^dagger]),
with exactly the same row weights as in the previous (4).
The full Pfaffian exterior norm estimate in its (8) bounds the
squared absolute unnormalized coefficient by

    G^2 |Pf(C D_theta)|^2 product_{j<=k} b_j^2
      = G^2 Q_theta(1) product_{j<=k} u_j product_{j>k}(1-u_j).       (3)

The normalized-factor expression has a continuous limit without
dividing by a vanishing vacuum. Sort the v_i decreasingly. If k<d
or k>d+2m, the limit vanishes (one of the displayed factors vanishes).
If k=d+2l, the limit divided by G^2 is a^2 product_{i<=l} v_i^2.
If k=d+2l+1, it is a^2 (product_{i<=l} v_i^2) v_{l+1}.
Indeed the d unit u factors must all be selected; each duplicated
finite factor contributes a v when selected, and the overall
normalization at x=1 cancels the denominators. By (1),
p_{d+2l}=a times the l-th elementary symmetric polynomial in the v_i.
The product of the largest l factors is one of its nonnegative
summands. Therefore the following stronger degree-resolved bound
holds for every original history, setting coefficients outside
the polynomial's range to zero:

    |[eta_I] P^psi_0(U;eta)| <= G p_k                  if k=d mod 2,
    |[eta_I] P^psi_0(U;eta)| <= G sqrt(p_{k-1}p_{k+1}) otherwise.   (4)

The k=0 coefficient is the original P_0. A zero ray gives zero
for every supported coefficient, as above. All preceding expressions
are at fixed original gauge U and full finite volume. Equation (4)
does not discard the auxiliary contact; its cancellation is exactly
why the original inverse difference is anti-Hermitian in (2).
No assertion about the raw source without that contact follows by
dropping the contact. The previous raw and mixed inequalities still
apply unchanged.

As a weaker degree-exact bound not requiring root factorization,
the right side squared of (3) is at most
G^2 [t^{2k}] P_{tr}^2 = G^2 sum_{j=0}^{2k} p_j p_{2k-j},
since the selected product is one nonnegative coefficient summand
of Q_theta. This gives a separate check on (4).

### Integrated original-law consequence

Write Z_j(r)=integral w(U) p_j(U;r) dU, with the original
nonnegative gauge weight w and all physical histories, so Z_0(r)=Z_0.
Split the integration of (4) according to whether the ray's lowest
degree has the parity of k. This is a decomposition of a nonnegative
scalar bound, not of the physical field space. Cauchy--Schwarz on
the second part gives

    integral w |[eta_I]P^psi_0| / Z_0
      <= sup_U G * (Z_k(r)+sqrt(Z_{k-1}(r) Z_{k+1}(r)))/Z_0.        (5)

One may keep the respective parity-restricted integrals for a sharper
estimate, but the displayed version includes all histories.
For a single pair of source rows this is
sup G * [Z_1/Z_0+sqrt(Z_2/Z_0)]. In particular the complete two-row
bound uses only the first two original local physical mass coefficients,
not an upper bound on the entire finite mass-one saturation or every
higher derivative. For an invertible history the ray begins at d=0
and the odd-degree estimate uses only the adjacent even coefficients.
Near-zero and exactly saturated histories are covered by (4).
For fixed k the required mass-response order is at most k+1,
irrespective of support cardinality. This differs from the preceding
square-root total-mass-excess bound, which controls the sum of all
nonzero degrees together. It does not assert that these finitely
many coefficients are uniformly controlled on the coupled trajectory,
or pay the physical row rescaling for growing smearing support.

## 2. Both regulators: degree-six onsite compact compensation

Use the actual stabilized second Gaussian, all its mixed and contact
terms, and the small interacting reference of pair_cofactor_and_compact_reweighting.md,
Section 2, with the moment bound (8). In particular H=e^c/t there is
fixed by its independent odd probe radius and connected estimate.
Its assumptions and unreviewed status are retained. Let sigma_X
be the actual conditional overlap invoice of (19) in
local_saturation_and_compact_defect.md or tau_X the averaged Wilson
invoice of (21) there (zero for hard Wilson). In this section
sigma denotes the respective scalar mass invoice. The actual
counterterm is the original onsite charge quadratic
-s sigma_X chi_X^T C_1 chi_X/2, not a replacement interaction.

For the full unitary skew 12-by-12 onsite C_1, the squared sum of all
Pfaffian coefficients of order 2j is binom(6,j).
To verify this invariant coefficient norm: the complex unitary skew
congruence normal form is six unitary two-by-two alternating blocks.
Its exterior degree 2j action is unitary, and the corresponding
coefficient vector has precisely binom(6,j) entries of modulus one.
Equivalently it is the norm of the j-th exterior power of the
alternating two-form divided by j!. This is only an exterior norm
calculation on the full twelve coordinates; no basis restriction,
projection or change in the original source prescription is used.
Cauchy--Schwarz gives

    sum_{|J|=2j}|Pf((C_1)_{JJ})|
        <= sqrt(binom(12,2j) binom(6,j))
        <= (10/3)^j binom(6,j).

The last bound follows from
binom(12,2j)/binom(6,j)
= product_{i=0}^{j-1}(11-2i)/(2i+1) <= 11^j <= (100/9)^j.
The exact exponential of the onsite compensator is a degree-six
polynomial in sigma_X, because there are twelve original coordinates.
At the integrated coordinate weight H its full absolute coefficient
norm is bounded by

    f_X=(1+(10/3) H^2 sigma_X)^6.                                 (6)

The exponential minus one has norm at most f_X-1, with no other
term removed. Compared to the previous global e^{20 H^2 sum sigma},
the product of (6) is no larger, and strictly smaller for any positive
invoice. Its dependence on the probe weight and invoice amplitude is
polynomial at each site, including large defects.

The normalized moment bound (8) of the preceding draft is a
coefficientwise bound for the entire polynomial, so apply it directly
to the product of the exact onsite compensator exponentials and
exp(I_bad). With the original external norm it gives

    || actual compensated relative polynomial ||
      <= exp(||I_bad||_{H,ext,1}) product_X f_X.                    (7)

For the difference from one the bound is the right side minus one:
expand exp(I_bad) and every onsite factor into constant one and
nonconstant terms; every nonempty product is bounded by its product
of absolute norms. More specifically, for any prescribed finite set A
of marked coarse sites, insert the entire onsite exponential minus one
at those sites and the entire exponential at every other site.
The same full moment estimate yields

    exp(||I_bad||_{H,ext,1}) product_{X in A}(f_X-1)
                               product_{X not in A} f_X.         (8)

For the exact subset expansion of the unmarked compensation, use the
exponential minus one at the selected sites and the constant one at the
unselected sites. Equation (8), in contrast, bounds a specified marked
insertion in the presence of all other compensators; do not sum (8) as
an identity of the unmarked polynomial. They keep the original
quadratic through exact compensation; all inherited mixed, contact,
and generated interaction terms remain. Equation (8) is an estimate
for the entire external polynomial, not its connected logarithm.

### Same-coarse-history conditional supplier

Let the deterministic cap be M=6R_1 C_1 L^2 for overlap
(from (17) in the defect note) and M=48/A for averaged Wilson
(from (21)). Hard Wilson needs no invoice. At fixed B, the actual
invoice is the expectation of a nonnegative history invoice bounded by
M. By convexity of f(s)=(1+(10/3)H^2 s)^6 on [0,M],

    f_X-1 <= (f(M)-1) sigma_X(B)/M.

Thus a sufficient local input for summing (8) is a bound on products
of the actual conditional expectations of these bounded history
invoices, with arbitrary prescribed site sets. For example the
polynomial majorant (7) can be bounded by

    exp(||I_bad||_{H,ext,1})
       sum_{A subset sites} ((f(M)-1)/M)^{|A|}
                                    product_{X in A} sigma_X(B).  (9)

The product of conditional means is exactly a product-history
integral with independent fine histories drawn from the *same*
actual conditional law at the common B, one copy per marked site.
It is not the product of unconditional fine-history probabilities,
nor an assumption of independent rough plaquettes. Each copy
retains the full lifted Pfaffian, compact collar and gauge constraint.
For overlap the insertion in each copy is precisely the weighted
rough-neighborhood sum (15) of the defect note; for averaged Wilson
it is the conditional transport mismatch of (21). These are distinct
regulator laws. The chord bound exhibits a finite-degree local
alternative to the single-history exponential moment of the earlier
draft. It is useful only if the actual common-B joint expectations
can be controlled with sufficiently small rooted activities;
no such estimate is inferred from a one-site probability alone.
An extensive I_bad, a vanishing compensated body, or the absence
of a small-reference domain remains an obstruction.

## 3. Evidence and review boundaries

Exact checker check_degree_resolved_source_and_compact.js was
executed in the JavaScript runtime with 45,561 passing assertions.
The first run reached the final print but lacked a console object;
the second supplied the print adapter and executed all checks.
Reproduce with node on the adjacent file.
It tests complete 12- and 24-coordinate charge-pair fixtures with
both exact zero modes and nonzero complex conjugate pairs, every
subset of charge pairs, all ray coefficient parities and both the
degree-specific bound and the weaker convolution bound. Its profiles
have rational heights. Ten dense rational orthogonal conjugates of
the full 12-coordinate charge test every even coordinate Pfaffian
coefficient, their exact squared exterior norm, and the coefficient
sum estimate (the checker verifies the weaker factor 4^j directly;
the stronger 10/3 factor follows from the exact tested combinatorial
inequality). It also checks exact integer chord inequalities.
The tests are not physical Haar integrations, do not prove the
analytic phase continuation or probe theorem, and do not verify
functional dependency or arbitrary-depth RG induction.

Source pins: reviewed main e0db2ff6877dbcad0645d7fe72ad54e410580f7c,
joint65_20261211/overlap/local_scalar_monotonicity.md and
second_inherited_lift.md; unreviewed prior draft faec1b5fe9cb6491b97075f904084485acc6c0b1,
overlap_local_response_cofactors.md,
pair_cofactor_and_compact_reweighting.md,
local_saturation_and_compact_defect.md, and
second_connected_and_local_dependencies.md.
Checker commit 794b9ed644fcfa1e0bea44be6e476bb5163aab4a.

Distinct analytic review (different model family) remains unavailable.
Review must cover the phase determinant polynomial and compactness
argument, singular parity cases, supported-row volume and original
normalization, full exterior norm, and the conditional multi-history
interpretation. Do not merge or award credit before review.
The unresolved first estimates are the original normalized physical
mass coefficients on the coupled trajectory, negative Wilson critical
mass outside its established tube, physical source rescaling, actual
small-interaction and quantum finite-dependency bounds, and normalized
compact suppression on the common coarse law. No score, grade,
criteria, field content, or source sectors have been changed.
