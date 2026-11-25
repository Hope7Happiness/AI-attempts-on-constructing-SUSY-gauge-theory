# Independent review: Wilson A09 and C08

**24 November 2026.** This review is separate from the author of
the [axial law](../axial_mass/center_axial_law.md) and
[thermal mass endpoint](../axial_mass/thermal_mass_endpoint.md).
It checks their general proofs against the fixed milestone
acceptance statements. It does not assign ledger credit.

**Conclusion:** both statements meet the declared A09 and C08
acceptance on the Wilson–Majorana route, subject to the already
recorded positive-transfer input and the common fine gap C01.
Their domain is exactly the full compact gauge integral with one
adjoint Majorana field, periodic spatial boundary conditions,
antiperiodic temporal fermions, and \(|m|\le1/2592\).
No assumption of pointwise positivity of the physical Pfaffian
enters either proof.

## 1. Thermal denominator: the same physical Hilbert space

The pinned all-slab theorem gives a nonzero invariant boundary
vector \(b\), a nonnegative transfer operator \(T\), and

\[
Z_{1,\kappa}=\|b\|^2,
\quad Z_{2,\kappa}=\langle b,Tb\rangle,
\quad Z_{2,\kappa}\ge a_0^{3V_s}Z_{1,\kappa}^2.
\]

The pinned source-transfer theorem makes the same operator
trace class and identifies the antiperiodic, holonomy-integrated
partition function with its ordinary trace on the invariant
physical Hilbert space. Since \(b\) belongs to that space,

\[
\operatorname{Tr}_{\mathrm{physical}}T^{N_t}
\ge\lambda_{\max}^{N_t}
\ge\left(\frac{\langle b,Tb\rangle}{\|b\|^2}\right)^{N_t}
\ge[a_0^{3V_s}Z_{1,\kappa}]^{N_t}.
\]

This uses an ordinary eigenvalue and Rayleigh-quotient inequality
for a positive compact operator. It does not compare a full-space
trace with a physical-space trace. The temporal gauge holonomies
remain Haar integrated; replacing the ordinary trace by a parity
trace would invalidate this positive lower-bound argument.

For the stated Wilson plaquette weight,

\[
a_0\ge e^{-2\beta},\qquad
Z_{g,1}\ge e^{-6\beta V_s},\qquad
Z_{1,\kappa}\ge Z_{g,1}(1-6\kappa)^{6V_s}.
\]

The first gauge factor in the Rayleigh bound supplies
\(e^{-6\beta V_s}\), and the spatial partition supplies another
\(e^{-6\beta V_s}\). Both are required. The exact field rescaling
is

\[
\chi_{\mathrm{transfer}}=\sqrt{m+4}\,\lambda,
\qquad Z_m=(m+4)^{6V}Z_\kappa,
\qquad (m+4)(1-6\kappa)=m+1.
\]

The Grassmann Jacobian has the displayed positive power, rather
than the reciprocal bosonic power. Hence the reviewed lower bound
is exactly

\[
Z_m\ge e^{-12\beta V}(m+1)^{6V}
\ge e^{-12\beta V}(1-1/2592)^{6V}>0.
\]

The result concerns the trivial external center background. The
axial note correctly states its other background identities
before normalization, and does not extend this positivity claim
to every external twist.

## 2. Complete source minors and the normalized mass difference

For complex \(|m|\le1\), each of the four paired Wilson shifts
has norm one: the two orthogonal spinor factors select unitary
forward and backward site-color shifts. Therefore
\(\|D_W(m)\|\le9\). A complementary Majorana minor of order
\(12V-2k\) has Pfaffian modulus at most \(9^{6V-k}\).

For an ordered \(2k\)-row source matrix \(F\), Cauchy–Binet
gives the sum of squared source minors as \(\det(FF^\dagger)\).
Cauchy–Schwarz and the Hermitian Gram bound give

\[
|P_{m,F}(U)|\le
\binom{12V}{2k}^{1/2}9^{6V-k}
\prod_{j=1}^{2k}\|F_j(U)\|_2.
\]

This is a bound on the complete polynomial coefficient. No
background vacuum coefficient has been canceled. It therefore
includes exact physical kernels and their saturated insertions.
Rows may depend on all gauge links. Their declared uniform norms
are the only row hypothesis used here; the rows remain fixed
while differentiating the mass.

The radius-\(1/2\) Cauchy circle about any mass in
\([-1/2592,1/2592]\) stays inside the complex unit disk. Its
first-derivative bound is twice the displayed coefficient bound.
Integrating against any measurable gauge test of modulus at most
one costs no extra factor, because probability Haar has mass one
and the Wilson weight is at most one.

Writing the common denominator lower bound as \(L\), and the
coefficient upper bound as \(M_F\), differentiation of a ratio
produces the two separate terms

\[
2|m-m'|M_F/L,
\qquad
2|m-m'|M_F9^{6V}/L^2.
\]

Their sum is bounded by
\(4|m-m'|M_F9^{6V}/L^2\), exactly the coefficient in equation
(10) of the mass note. The supremum over all bounded measurable
gauge tests is the total-variation norm of the corresponding
signed or complex source measure. Thus gauge-dependent tests and
restrictions to any chosen gauge event remain included.

## 3. One trajectory and its quantifiers

With \(V=N^4\), \(\beta_N=4\log N/K\), fixed degree bound
\(2k\), and the stated polynomial row, prefactor, and term-count
bounds, equation (13) of the mass note is a valid explicit
constant. Its potentially largest term is
\(96N^4\log N/K\), from the two denominator factors. The
remaining volume exponential and every fixed polynomial factor
are all covered for \(N\ge3\).

For the single sequence \(m_N=N^{-N^5}\), independent of the
source family, the exponent calculation is

\[
-N^5\log N+C_{K,F}N^4\log N
\le-\tfrac12N^5\log N
\quad\text{when }N\ge2C_{K,F}.
\]

This yields precisely the claimed \(N^{-N^5/2}\) bound. The
source family affects only the threshold, and the sequence stays
within the common mass interval for every allowed \(N\ge3\).
It compares masses at the same cutoff. Neither an interacting
critical bare mass nor convergence between two cutoffs is proved
or used. The physical auxiliary mass tends to zero because it is
\(\ell^{-1}N^{1-N^5}\).

## 4. Center and axial laws, including every source contact

For the external closed plaquette signs, a link-sign change
multiplies each plaquette by its boundary sign. Changing its
background sign by the same factor leaves the action unchanged.
The adjoint Wilson operator is unchanged, every cube contains
each boundary link twice, and probability Haar is invariant.
These facts prove the stated unnormalized center change of
variables for every full source polynomial, including nontrivial
torus flux. Ordinary vertex gauge transformations commute with
these central signs.

For \(D_W=m+R+K\), the identities
\(\gamma_5^TC=C\gamma_5\), \([R,\gamma_5]=0\), and
\(\{K,\gamma_5\}=0\) give the complete global breaking term

\[
S_f(e^{i\alpha\gamma_5}\lambda)-S_f(\lambda)
=\tfrac12\lambda^TC(m+R)
       (e^{2i\alpha\gamma_5}-1)\lambda.
\]

The Berezin Jacobian is one because the trace of chirality on
every complete four-spinor fiber is zero. For a local periodic
parameter, direct multiplication gives

\[
\alpha\gamma_5D_W+D_W\alpha\gamma_5
=([K,\alpha]+\{R,\alpha\}+2m\alpha)\gamma_5.
\]

This confirms the sign and order in equation (9). The variation
is even, so differentiating an ordered source word uses its full
ordinary product rule. All its contact terms are retained. The
periodicity of the axial parameter preserves the antiperiodic
fermion seam. Center transformations leave \(R\), \(K\), and
the full breaking polynomial unchanged, proving the combined law.

No exact chiral symmetry is asserted at zero bare Wilson mass.
At angle \(\pi/2\) the Wilson term changes; at angle \(\pi\)
the change is fermion parity. The raw Wilson Jacobian does not
provide an imported native index or a quantized mixed anomaly.
Those omitted claims are precisely the later chirality and quantum
Ward tasks, not hidden hypotheses of A09.

## 5. Evidence and limits of review

The transfer inputs inspected are the pinned all-slab theorem at
`11cdc3207decc85fb4fb053057bf122dde6e9be2`, Sections 3–5, and the
pinned source-transfer theorem at
`dca73e7869c364b5a1a712f1da1ce65a6974ef6a`, Section 5. Their
available evidence copies agree with the equations invoked above.
The companion certificate reports 461 finite matrix residual
checks and three exact symbolic normalization identities. Its
finite tolerance is explicitly recorded. These tests do not prove
the all-volume bounds; the inequalities reviewed here do.

The accepted scope retains every compact gauge configuration,
every Majorana source coefficient and every physical kernel.
It excludes a pointwise physical Pfaffian sign law, positivity in
arbitrary external twists, a zero-temperature mass endpoint,
critical-mass tuning, cutoff-uniform physical source bounds,
continuum anomaly restoration, and supersymmetry charge closure.
