# Independent review of the exact reference and averaged free gauge family

**Reviewer:** `stage35_compact_covariance`, 24 November 2026. This reviewer
did not author the three proofs assessed here. No milestone status is changed
by this note.

The following statements pass at their stated scope:

- [exact_reference_transport.md](../kernel_normalization/exact_reference_transport.md):
  exact transport of the complete density relative to the actual successive
  reference marginals, with a volume- and step-independent global exterior
  norm contraction;
- [averaged_compact_block.md](../gauge/averaged_compact_block.md): the normalized
  compact gauge kernel, its full Majorana source identity, and the actual
  repeated free covariance bounds;
- [averaged_free_locality.md](../gauge/averaged_free_locality.md): a uniform
  holomorphic free kinetic family and its complete next-step conditional gap
  and exponential locality.

These are substantive inputs beyond the old first-step calculation. They do
not establish the curved-background connected integration or the quantitative
physical induction. In particular, this review does not close C11.

## 1. The new reference marginal is retained exactly

The new gauge kernel is normalized in its output argument at every original
compact field. Its positive denominator is a continuous integral on SU(2),
also when the arithmetic matrix average of the paths vanishes. Thus each
finite-depth reference density satisfies

\[
 \pi_{j+1}(\bar U)=\int \pi_j(U)K_j(\bar U\mid U)\,dU>0,
 \qquad \int\pi_{j+1}\,d\bar U=1.
\]

The corresponding backward law really is
\(\pi_jK_j\,dU/\pi_{j+1}\). Its dependence on all gauge histories is
retained. It is not assumed to be product Haar or to factor over cells.

The reference Majorana covariance is \(C^{-1}/2\). The block has mean
\(Q\lambda/\sqrt3\) and independent covariance \(C^{-1}/3\), so its marginal
covariance is exactly

\[
 \frac16QC^{-1}Q^T+\frac13C^{-1}=\frac12C^{-1}.
\]

Full Gaussian conditioning gives mean \(Q^\dagger\chi/\sqrt3\) and covariance
\((\mathbf1/2-Q^\dagger Q/6)C^{-1}\). The latter has complete eigenvalue
moduli bounded by \(1/2\); its coefficient on the image of \(Q^\dagger\) is
\(1/3\), so no original fermion direction is absent. The reference marginal
is independent of the particular compact coisometry. This proves the claimed
factorization of gauge and reference fermion variables, without a claim of
gauge-cell factorization.

The initial factor \(2^{6V}\) cancels the \(2^{-6V}\) in the reference
Berezin measure. The added reference quadratic term cancels as well. The
resulting integral is the canonical physical Wilson integral with its
original source polynomial. The conditional norm estimate uses exactly

\[
 \frac2{\sqrt3}+\frac1{\sqrt2}<\frac{39}{20}<2.
\]

This is a contraction of the full exterior decomposition norm, including
the scalar coefficient and every source subset, followed by contraction
under a probability measure. It does not require a nonzero scalar coefficient
of the physical coarse density.

Integrating the output against \(\pi_{j+1}d\bar U\,d\gamma_0\) recovers the
input against \(\pi_jdU\,d\gamma_0\). The empty coefficient is the original
physical partition function. At fixed gauge history, the repeated forward
contact is exactly \((1-3^{-j})C^{-1}/2\), and the conditional original
contact has coefficient \(\mathbf1/2-3^{-j}Q_j^\dagger Q_j/2\). The product
of actual successive coisometries is retained; it is not replaced by a
direct original-link forest average.

The proof correctly transports a whole reflected or Ward polynomial.
Conditional expectation is not multiplicative. Parameter derivatives of a
normalized kernel vanish only after its complete auxiliary integral; they
remain present inside an unfinished partial integral.

## 2. The compact auxiliary kernel and its derivative

All 81 paths at a side-three coarse edge have the same endpoints. Endpoint
gauge covariance and normalized Haar invariance therefore prove covariance
of the kernel and of its denominator. There is no selected mean group
element, choice of polar part, or deleted compact field.

The linear path average is the translated straight-path average plus the
difference of two averaged root-path line integrals. Closed currents cancel
that difference exactly. Zero directional periods exclude only a flat
contribution to the chosen observable; the complete integration still
retains gauge and flat directions, with their normalized full-field regulator
prescription. Every color and edge orientation is included.

The exact SU(2) trace expansion has coefficient
\(-g^2|\bar A-\text{path }A|^2/8\). With the factor \(4\kappa/g^2\), the
normalized Gaussian kernel consequently has covariance \(\kappa^{-1}\).
The denominator cancels the variance of the different path means. Omitting
that denominator would give a different reference.

## 3. Uniformity of the actual repeated covariance

The alias formula has the Parseval factor \(b^{-2}\), four averaging factors
and one extra longitudinal averaging factor. For each coordinate,
\(\sum_l|t_b((k+2\pi l)/b)|^2=1\). Together with
\(\widehat\Delta(k)\le b^2\widehat\Delta(q)\), this proves the upper bound.
The physical alias gives five squared factors bounded below by
\((2/\pi)^2\), and the remaining denominator comparison contributes
\(4/\pi^2\). The lower coefficient is therefore exactly
\((2/\pi)^{12}\).

The finite-sum identity \(t_{ab}(q)=t_a(bq)t_b(q)\) is sufficient for the
actually repeated *linear* maps. It does not assert a corresponding nonlinear
identity for compact path averages. Each newly added noise is retained;
after subsequent blocking its covariance is bounded by \(3^{-2s}\).
Thus the total noise is at most \(9/(8\kappa)\), and
\(\widehat\Delta(k)\le16\) gives the complete upper coefficient
\(1+18/\kappa\). No running-coupling comparison is implicit in this argument.

The full gauge kinetic form follows by Gaussian integration over the gauge
parameter. It vanishes in gauge directions and obeys the complete quadratic
form comparison with \(\operatorname{curl}^\dagger\operatorname{curl}\).
This is a quadratic form on the original full variables; it does not define
a smaller physical field integral.

## 4. Locality and the complete conditional gap

The near-zero cancellation in the locality proof is essential. Writing
\(F_\mu=P_\mu/A_b+E_\mu\), the exact identity

\[
 \sum_\mu\frac{d_{-,\mu}d_{+,\mu}}{w_b(k_\mu/b)}=A_b
\]

factors the apparent denominator as \(A_b^2T\). The stated bounds give
\(|T-1|<1/24\). The resulting kinetic expression is holomorphic even on
the complex zero set of \(A_b\). Merely bounding real eigenvalues would not
supply this conclusion.

The nonzero-alias estimate, the finite Fourier bound for the absolute alias
weights and the noise sum are uniform in \(b\). Away from zero, the specified
polydisc is smaller than \(\sqrt{\delta_0}/32\) in total coordinate
displacement. Cauchy's derivative estimates then give the displayed common
nonvanishing strip. Its overlap with the near-zero domain covers the whole
real momentum torus. Cauchy shifting and periodization therefore give the
claimed uniform weighted kernel sums, also on shifted grids from flat
commuting holonomies.

The next-step soft kernel leaves **244** nonforest links per cell. It does
not fix the four old last links. The comparison with the old straight-path
sum is used only as an auxiliary estimate on these same complete variables.
The coefficient calculation is

\[
 768+12290\cdot11664=143351328,
 \qquad 2\cdot12290=24580,
 \qquad 19\cdot143351328=2723675232.
\]

The filling bound uses at most 18 plaquettes for a translated length-three
path and at most 324 overlapping coarse-edge boxes per plaquette, giving
\(18\cdot324=5832\). These bounds include every nonforest link and color.
The exact compact forest orbit coordinates remain as normalized Haar
variables.

The stated row and column bounds for the derivative map are 3 and \(1/27\).
Their product bounds \(B_3^\dagger B_3\) by \(1/9\), including its finite
range. Exponential conjugation with the displayed \(\tau\) changes the
conditional kinetic matrix by at most half its gap. The Neumann estimate
then gives exactly twice the inverse bound, namely 5447350464, with the
claimed exponential decay. The same estimates control the linear mean.

## 5. The two norm statements must stay distinct

The new local operator draft correctly uses the complete density relative
to product Haar, denoted there by \(f_j\). Its exact relation to the reference
density is

\[
 f_j=\pi_j\,2^{-6V}e^{-\lambda^TC\lambda}\rho_j.
\]

A local connected norm on the free-reference factor of \(f_j\) is a valid
companion. It includes the new marginal. The canonical coefficient norm
dominates the exterior decomposition norm on the *same polynomial*. This
does not prove a local norm bound for \(\rho_j\), because division by the
generally nonfactorizing \(\pi_j\) has no proved local estimate. Section 8
of the operator draft expressly avoids that division. The separate global
contraction of \(\rho_j\) and local estimate of \(f_j\) may coexist without
identifying their norms.

The flat-family calculations repair the old growing thin-path free
covariance. They leave the intrinsic nonflat coarse-background charts,
connected locality of chart selection and gluing, and actual interacting
membership and iteration to be proved. The fixed C11 record explicitly
excludes closure from a restricted chart. The results reviewed here do not
remove that exclusion.
