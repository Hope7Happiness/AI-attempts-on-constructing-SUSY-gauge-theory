# Independent review of the fixed-chart complete integration operator

**Reviewer:** `stage35_compact_covariance`, 24 November 2026. Reviewed:
[non_gaussian_majorana_interface.md](../gauge/non_gaussian_majorana_interface.md),
[uniform_small_field_operator.md](../gauge/uniform_small_field_operator.md),
and [lohmann_domain_audit.md](../gauge/lohmann_domain_audit.md).
This reviewer did not author these files.

**Verdict:** the fixed-chart operator and its numerical smallness domain pass
on the declared complete analytic input class, with the uniform bounds taken
over the retained compact orbit parameters. This is an arbitrary-depth
conditional operator estimate, not a theorem that the interacting output
satisfies its next input hypotheses. It remains partial C11 evidence because
the intrinsic curved-background chart and local matching problem is open.

## 1. The fermionic identity keeps all degrees and its scalar normalization

The complete fine reference is the previously proved actual free blocked
Wilson family. Its inverse after adding the full coisometry term has bound
\(4374\pi^2\) and the stated uniform decay. The Gaussian completion uses
the same matrix for the retained quadratic, the mixed source, the original
source contact and the shifted interaction. With sources to the left, the
shift is

\[
 \sqrt3G_jQ_3^\dagger\chi-G_jC^{-1}\eta,
\]

and the contact exponent is \(-\eta^TG_jC^{-1}\eta/2\). These signs agree
with the full Berezin integral. The prefactor is
\(3^{-6V_c}\operatorname{Pf}(CL_j)/\operatorname{Pf}(C)\). The full
non-Gaussian interaction remains inside its normalized fine Gaussian
expectation. Replacing it by a mean Dirac matrix would not give this identity.

The canonical exterior coefficient norm is a stronger companion to the C10
exterior decomposition norm on the same polynomial. It is not itself
invariant under arbitrary unitary changes of canonical coordinates. The
input condition is therefore imposed in the specified forest coordinates,
uniformly over the retained compact orbit parameters. The subsequent Haar
integral contracts that already uniform estimate. The bare Wilson entrywise
bounds used in the membership calculation are uniform in those unitary
parallel transports.

## 2. The complete connected Majorana estimate

I independently opened Salmhofer and Wieczerkowski,
[*Positivity and convergence in fermionic quantum field theory*](https://arxiv.org/pdf/math-ph/9909002),
Theorem 3 and Sections 3.5–3.6. The imported algebra is a tree interpolation
whose label matrices are positive with diagonal one; its residual Gram
constant is unchanged. The paper's scalar-free seminorm is not treated as
controlling the vacuum term. The candidate separately anchors that term on
an input support.

Polar factorization of the complete skew covariance supplies a Gram bound.
For a residual coefficient with \(n\) variables, the Pfaffian square is a
Gram-bounded determinant, giving the stated \(M_f^{n/2}\) bound. This avoids
an absolute sum over all residual pairings. The tree derivatives act only
on original fine fields, of which there are at most \(12|Y|\) on a support,
even when additional source tags are present.

The vertex estimate follows from the ordinary exponential series:

\[
 \frac{(12|Y|/h)^d}{e^{4a|Y|}}
 \le d!\left(\frac3{ah}\right)^d.
\]

The displayed tree incidence sum is correct. Writing \(d_v-1\) for each
nonnegative incidence excess, the coefficient of \(z^{p-2}\) in
\((1-z)^{-2p}\) is \(\binom{3p-3}{p-2}\). The factor \((p-2)!\) is
the labeled-tree count. Bounding this binomial by \(2^{3p-3}\) gives the
claimed geometric majorant after the logarithm factorial and root choice.
The complete spatial covariance sum, finite internal row count and spare
support exponents supply the stated rooting and source-substitution factors.

The same proof retains the scalar logarithm. Purely bosonic terms factor
out exactly. Original gauge-dependent marks stay inside their declared
analytic coefficient norm. Factoring a Gaussian source outside the gauge
integral is justified for the universal gauge-independent source used in
the completion; a later gauge-dependent source substitution must remain
inside that integral, or be included in its marked interaction.

The input Majorana radius is explicitly larger than the output radius two:

\[
 h\ge K_G(\sqrt3K_Q\cdot2+h_\eta)+\sqrt{4374\pi^2}.
\]

There is no claim of iterating this radius loss. Its propagation belongs to
the later output-to-input theorem.

## 3. The actual GOOD integral and nonlinear terms

The free gauge reference, conditional gap and reconstruction have been
checked in the companion
[reference and free-family review](reference_and_free_family_independent_review.md).
The new kernel leaves 244 nonforest links per cell. Its fluctuation variable
has covariance equal to the full inverse of the forest kinetic matrix plus
\(B_3^\dagger B_3\).

The stated GOOD region is exactly a product of three-dimensional balls in
these independent fluctuation coordinates. Its enlarged coefficient domain
maps into the fine-link radius because

\[
 2gR+\frac{gR}{4}=\frac94gR<3gR=s.
\]

Thus the complex analytic domain and the actual real integration domain
are distinguished correctly. Every Haar factor, the Gaussian determinant,
the normalized-kernel scalar and the complete Majorana factor remain in
the integral. The complement has been separated, not assigned zero weight.

The nonlinear compact kernel remainder is an entire coefficient bound on
the same radius. Its support lies in two adjacent side-three cells, giving
the displayed 162-site support and eight-edge overlap bounds. The Haar
logarithm is analytic on the chosen radius. After the bosonic mean
substitution, the spare ratio is \(3/4\); the rooted degree loss is bounded
by

\[
 \sum_{n\ge1}n(3/4)^n=12.
\]

Consequently the nonlinear estimates concern every Taylor and exterior
degree, rather than a fixed finite expansion.

## 4. The external gauge theorem's domain was checked independently

I independently opened Lohmann,
[*Single Scale Cluster Expansions with Applications to Many Boson and Unbounded Spin Systems*](https://arxiv.org/pdf/1411.1107),
equations (11)–(12), Theorem 1 and Section 6.1. Its analytic assumption
bounds the potential at every radius \(r'+v_1^{-1}\), with \(r\le r'\le R\).
It does not require the interaction norm to equal \(v_1\). Here all these
radii are at most \(2R\). Factoring the full value at zero fluctuation
permits the constant majorant one. The product-ball assumption is met
exactly; its boundary terms are retained. The even coefficient algebra
extension uses submultiplicativity and coefficientwise scalar integration,
without an order relation on Grassmann elements.

For the link-midpoint metric, the zero-distance enlargement has cardinality
exactly that of the original set. The stability condition consequently is

\[
 \frac{g^{-1/8}}{2723675232}\ge16.
\]

The constants in the supplementary domain audit also agree exactly:

\[
 8\cdot324000\cdot27=69984000,
 \qquad 8\cdot5400\cdot9=388800,
 \qquad 8\cdot9=72.
\]

The declared upper bound on \(\epsilon\) makes the fermionic denominator
at least \(1/2\) and its contribution to the gauge interaction at most
\(1/4\). The two powers of \(g\) contribute at most \(1/8\) each.
Therefore the full doubled majorant is at most one on the displayed
rectangle. Fixing both external-theorem decay parameters to \(a/16\) is
consistent with the available covariance decay and reserved support
exponents. The remaining primary-source inequalities require only a larger
fixed \(r\) and a smaller fixed \(v_1\); no lattice volume, step count,
unknown physical inverse or running trajectory enters those thresholds.

The zero interaction lies in the input class. More substantially, the
actual bare Wilson remainder has the stated local estimate. In particular

\[
 6912\,s^3/g^2=186624\,g^{5/8},\qquad s=3g^{7/8}.
\]

The complete hopping perturbation and small mass term are included in
their entrywise coefficient bounds. This proves nonempty physical input
at the initial scale for sufficiently small coupling, while retaining
every component and degree. It does not identify the interacting critical
mass.

## 5. The exact normalization interface and the unclosed criterion

The local norm is on the complete Haar density after the declared free
reference is extracted. Its relation to the density in the globally
contractive reference norm is exact:

\[
 f_j=\pi_j2^{-6V}e^{-\lambda^TC\lambda}\rho_j.
\]

The output estimate does not divide by the generally nonfactorizing
\(\pi_{j+1}\). It therefore avoids the invalid transfer of the old
cell-factorizing conditional theorem. Dominance of coefficient norms on
the same polynomial should not be restated as a local bound on
\(\rho_j\) after that unestimated division.

The full determinant/source and nonlinear estimates are uniform in depth
for the fixed flat reference charts and the explicit interaction class.
The frozen C11 record nevertheless expressly excludes completion from a
restricted chart. Its remaining physical issue is not merely the size of
an input parameter: an intrinsic local construction must cover nonflat
coarse GOOD backgrounds and match overlapping coordinate descriptions
without nonlocal dependence on a globally chosen flat center. That theorem
is not proved here. C11 therefore remains partial, with zero new points.
