# Source and normalization review of the curved operator assembly

**Reviewer task:** `stage35_hierarchical_sources`, 24 November 2026.
**Reviewed assembly:** `gauge/curved_operator_extension.md`, including the
actual specialization in `gauge/composed_reference_atoms.md`.

This is a review of its physical source and scalar-normalization interfaces.
The connected inverse, stationary mean, positive square root, Majorana tree
estimate, composed reference bounds and product-measure cluster theorem
have their own separate analytic proofs and reviews.

## 1. Exact physical density and Gaussian completion

The current input is the full density relative to product Haar and the
original complete Majorana measure. At depth zero its two reference terms
are exactly the original Wilson gauge and bare-zero Wilson Majorana
actions. A current mass, all later generated interactions and every scalar
coefficient remain in the full residual. The statement does not reset an
actual interacting output to a fresh quadratic model.

The forest change leaves the entire 81-site coisometry and every orbit
variable. At the actual curved mean, the lifted matrix and its inverse
are complete. Their exact Gaussian completion gives the coarse quadratic
matrix

\[
 D_{{\rm out},*}=3\mathbf1-3Q_3G_*Q_3^\dagger,
\]

the factor

\[
 3^{-6V_c}\frac{\operatorname{Pf}(CL_*)}{\operatorname{Pf}C},
\]

and the complete source terms

\[
 \sqrt3\,\eta_*^TG_*Q_3^\dagger\chi
       -\frac12\eta_*^TG_*C^{-1}\eta_*.
\]

These are the original normalized Majorana-kernel identities with the
source ordered on the stated side. The last term includes coincident
contacts. The shifted integrated field and covariance in the assembly
use the same conventions. Neither a spinor/color coefficient nor a
saturation coefficient at a possible coarse physical zero is removed.

The coarse Gaussian is kept as a full Grassmann polynomial. It is not
replaced by its vacuum coefficient or by its Pfaffian before coarse
integration. Thus the fine lifted nonvanishing theorem is not confused
with a nonvanishing theorem for the physical coarse Pfaffian.
The completion is conditional on the actual forest variables. Its
source-dependent exponential is now included inside the single joint
Gaussian-ball and forest-Haar integral described in section 6 below.
Only the retained-field-only Gaussian is a forest-independent outside
factor.

## 2. Gauge-dependent sources and their actual norms

For a gauge-dependent source row, its value at the mean is the row in the
displayed Gaussian identity. Its complete fluctuation difference is an
interaction, including all of its gauge derivatives. A source depending
on the still-integrated fluctuation or compact orbit variables remains
inside those integrals.

There are two distinct source costs. The mean row enters the external
shift and its source contact. The derivative norm controls only the
fluctuation difference. Consequently the assembly's covariance/source
constant and input radius must include the actual map
`G_* C^{-1} eta_*` at the declared source radii, as well as the covariance
itself. A constant row can have arbitrarily large value and zero derivative,
so its mean value cannot be bounded by `L_source`. The revised assembly
now defines the actual central row norm `h_eta,*` and uses

\[
 h=1+2\sqrt\Lambda+\Lambda(2\sqrt3 Q+h_{\eta,*}).
\]

Its explicit estimate `||G_* C^{-1} eta_*|| <= Lambda h_eta,*` resolves
this issue, including the compact-orbit supremum and declared mark radii.

With that interpretation, the larger input fermion radius covers the full
shift and the complete residual Gram radius. Its source-family dependence
is explicit. This does not provide a uniform bound for arbitrary rows of
unbounded induced norm, and it does not resolve C14's physical normalized
source problem on an interacting critical trajectory.

## 3. Whitening and all scalar factors

There are `N_f=244 V_c` nonforest links and `3 N_f` real coordinates. The
complete real linear change by the positive inverse square root has exact
Jacobian

\[
 g^{3N_f}\det T_*.
\]

The complex Hessian is symmetric under transpose. Its analytic inverse
square root satisfies `T_*^T H_* T_*=1`, which is the identity needed for
the complex quadratic completion. Hermitian positivity is required only
at the real center, with the separate common complex accretivity domain
used for analytic continuation.

The three-dimensional unit-covariance Gaussian ball probability is exactly

\[
 p_R=\operatorname{erf}(R/\sqrt2)
            -\sqrt{2/\pi}\,R e^{-R^2/2}.
\]

Thus converting the gauge Gaussian integral to the normalized product
probability gives `(2pi)^(3N_f/2) p_R^(N_f)`. Every relative SU(2) Haar
coordinate gives `1/(16pi^2)` and its full Jacobian. The assembly retains
all these factors, the value of the Jacobian at the mean, the exact
bosonic determinant, and the complete Pfaffian.

The conditional action was defined as the gauge reference minus
`g^2(log K-log K_0)`, with
`K_0=exp(4/g^2)/Z(4/g^2)`. Consequently multiplying its exponential by
`K_0^(4V_c)` recovers exactly the original gauge action times every
normalized compact kernel. Its central gauge-action value has not been
subtracted a second time or omitted.

The Pfaffian branch and the bosonic determinant constant are the complete
ones established by the inverse/logarithm theorem. The scalar part of the
remaining interaction logarithm is also retained. The normalized product
Gaussian is an integration device; it does not replace the physical
partition denominator by one.

## 4. Domain, orbit variables and physical normalization

The Euclidean product balls in the fully whitened variables define the
actual GOOD partial integral. Their image under the complete invertible
matrix is retained as that domain. No equality with an earlier product
cutoff in unwhitened link coordinates is asserted. The exact block also
retains the compact complement.

All eighty nonroot forest variables per cell retain their normalized Haar
integration in the same product as the Gaussian balls. Root gauge frames
are arbitrary fixed norm parameters; no additional root averaging identity
is inserted. The compact supremum is an input coefficient bound, not a
substitute for the connected logarithm after Haar integration. Every
source dependence on these variables is included in the joint interaction.
The full SU(2) holonomies and original thermal spin structure are present.

The local density estimate is relative to product Haar. It does not divide
by the new coarse Haar marginal or by a physical partition function.
The separate exact reference-density transport remains the structural
bridge to the global C10 norm. Integrating the retained coarse Majorana
variables, including their complete Gaussian and interaction, is still
necessary to obtain the physical partition function. No normalized
lifted law is equated to that physical law.

## 5. Actual composed reference hypotheses

The composed-reference note fixes a single support graph in fine lattice
units. Coarse edges retain their fine root embedding and every forest
connector. The augmentation has length at most `17L+16` for a word of
original length `L`; it is included before applying the atomic theorem.

The order of its choices is valid. It first constructs the inverse of the
staircase Hessian, before solving the nonlinear mean. Its explicit atomic
input now uses

\[
 c=\frac1{4M_g},\qquad
 H=12(2A_2+11000000).
\]

The factor twelve safely converts the earlier scalar-coordinate row
estimates to the block-operator row hypothesis of the inverse theorem.
The complex gap follows from the actual mixed coarse coefficient bound
and the common radius, rather than from positivity at real fields alone.
The normalized-kernel Hessian is included as a full finite-support atom.

Only after this construction are the mean's constants enlarged. The final
choice `a_0 <= a_pre/4` leaves the promised support and endpoint-distance
reserve. The fixed positive curvature bound and the half-sized common
coarse radius include flat centers with the same nonzero analytic radius.
The mean's actual anchored connected norm is then at most `r_*/2`.

For the Hessian at that mean, the exact integral identity is

\[
 H_*=H_0+\int_0^1\mathcal S_j^{(3)}(tu_*;\bar U)[u_*],dt.
\]

Each substituted mean coefficient attaches at a derivative endpoint of
the original word. Its full new support is included in the union. The
common analytic margin permits substitution of the entire third-derivative
series. The stated sufficient block bound is consequently

\[
 H_{\rm g,composed}
       =12(2A_2+11000000+2B_3r_*).
\]

The actual real gap is `1/(4M_g)`. Assigning each complete connected union
the length `2|Y|` and shrinking the radius by
`min(1/2,1/(8M_g H_g,composed))` verifies the atomic theorem with complex
gap `1/(8M_g)`. Thus the inverse square root is applied to the composed
Hessian with its actual supports, not with obsolete original-loop supports.

For the fermion matrix at the mean, each original path retains all 24
orders and windings. Its three explicit losses satisfy

\[
 17a_0+3\rho_0+\tfrac32r_*
 \le\frac{29\sigma_f}{1024}<\frac{\sigma_f}{2}.
\]

This proves the complete coefficient bound

\[
 H_{\rm f,composed}
 =48e^{16a_0}
       \left(\frac{1+e^{-\sigma_f/2}}
                  {1-e^{-\sigma_f/2}}\right)^4
       +12e^{17a_0}+1.
\]

The factors twelve are conservative complete-block/scalar conversion
factors; the constant forest term retains its full two-root-path support.
The mean pieces carry their own connected supports and are bounded by
their actual anchored coefficient norm. The same connected-union
conversion and radius reduction give the full complex gap `1/(8M_f)`.

The final minimum of the resulting exponents and radii places the declared
input, covariance and square-root weights inside the actual proved
domains. Every choice is independent of total volume and step number.
The twelve-coordinate block bounds and the later factor 144 are explicit;
no field component is reduced to obtain them.

**This verifies the full connected reference hypotheses used by the
source and normalization assembly**, including the actual scalar
logarithms and positive square root. It does not verify the nonlinear
cluster theorem by restating these reference bounds; that theorem has its
own separate proof and acceptance review.

## 6. Joint forest-Haar integration and the complete central source

The final compact review identified a necessary correction: taking a
connected logarithm at fixed forest variables, and afterward applying a
Haar contraction to a source-dependent prefactor, does not by itself prove
a connected logarithm of the final output. The revised assembly resolves
this by a single product integration.

The exact forest change supplies `80 V_c` independent normalized SU(2)
variables with the root frames fixed. The gauge reference, mean, actual
Hessian, whitening matrix, lifted Majorana reference and retained-field-only
Gaussian are independent of those variables. The original central source
row can depend on them. Its entire two-term polynomial

\[
 \sqrt3\eta_*^TG_*Q_3^\dagger\chi
             -\frac12\eta_*^TG_*C^{-1}\eta_*
\]

is consequently included in the interaction of the joint product of all
Gaussian balls and all actual nonroot forest Haar measures. Every forest
variable used by a coefficient is included in that coefficient's support.
Disjoint supports therefore depend on disjoint integrated variables.
Several independent variables at one fine graph site do not affect this
factorization. The full compact supremum controls the norm before this
one integration.

The revised positive source-radius choice is sufficient. Let `r` bound
the source map's row, column and rooted norms at the selected mark radii.
The corresponding bounds for the inverse/contact forms are `Lambda`.
The averaging map has row bound `Q` and rooted bound at most `12Q`,
because its complete scalar count is `108 exp(1152a)` while
`Q=9 exp(1152a)`. Applying the rooted product inequality to each of its
three factors and using retained radius two gives

\[
 \begin{aligned}
 \|\sqrt3\eta_*^TG_*Q_3^\dagger\chi\|_{\rm root}
   &\le 2\sqrt3(1+1+12)\Lambda Qr
      =28\sqrt3\Lambda Qr,\\
 \|\tfrac12\eta_*^TG_*C^{-1}\eta_*\|_{\rm root}
   &\le\tfrac32\Lambda r^2.
 \end{aligned}
\]

The existing endpoint and support conversion factor is at least one, so
these fit the displayed sufficient bound

\[
 100 C_{\rm sub}\Lambda(Q+1)(r+r^2).
\]

For

\[
 r\le\min\left\{1,
 \frac{\epsilon_{\rm P}}
      {800 C_{\rm sub}\Lambda(Q+1)}\right\},
\]

the inequality `r+r^2 <= 2r` proves a source contribution at most
`epsilon_P/4`. The same positive multiplier
`zeta=min(1,r_eta,0/(N_eta+1))` on every original mark gives
`r=zeta N_eta <= r_eta,0`, including the case `N_eta=0`.
The universal original site source has the stated uniform bound
`N_eta=144 exp(128a)`. A different declared source family must supply its
own row, column and rooted bound. A claim of uniform positive mark radii
uses a bound uniform over the stated volume and step family; a growing
physical-resolution source norm is not silently declared uniform.

This choice changes the coefficient norm radius only. The source polynomial,
its coefficients and every exterior degree remain identical. A coefficient
of degree `k` is still controlled with its actual inverse radius factor
`zeta^(-k)`. This is not a uniform physical-source estimate at an undeclared
fixed normalization and supplies no C14 credit.

The four previous interaction contributions now cost at most
`epsilon_P/8` each. Adding the complete central source gives

\[
 4\frac{\epsilon_{\rm P}}8+\frac{\epsilon_{\rm P}}4
             =\frac{3\epsilon_{\rm P}}4<\epsilon_{\rm P}.
\]

The product-measure theorem therefore applies once to the full even
interaction. I checked its section 4 against this actual variable list and
its product factorization. I also opened the cited primary paper,
Fernandez--Procacci, [arXiv:math-ph/0605041](https://arxiv.org/pdf/math-ph/0605041),
and checked the hard-core tree identity and rooted-tree convergence input
in Propositions 5, 7 and 8. The proof uses the scalar bounds after taking
the complete even coefficient norm; it does not require positivity of
Grassmann coefficients.

In the final normalization formula the source cross and contact terms are
now inside this joint connected logarithm. The outside fermionic factor
contains only the full fine Pfaffian and the retained-field-only Gaussian.
The bosonic determinant, Haar factors, ball probability and compact-kernel
normalization remain exactly as reviewed in section 3. Thus the estimate
holds after the required forest integration, with no missing source factor
and no unproved passage of a logarithm through Haar averaging.

## Final verdict and scope

**Pass:** the Gaussian source identities, scalar factors, physical-measure
interfaces, actual composed reference hypotheses, and the joint
source/forest-Haar integration described above. The mean-source norm
condition is explicit, the normalization product's rendering is repaired,
and the earlier separate-Haar logarithm issue has been resolved.

This review assigns no C11 credit by itself. The full assembly still needs
its analytic input, source-class and uniform smallness hypotheses checked
in the separate final acceptance review. In particular, C14's physical
normalized source estimates on the critical trajectory are not implied by
the conditional Gaussian reference estimates. C15's propagation of the
complete interacting input class through arbitrarily many steps is also
not proved by this one-step operator. The compact complement, critical
mass tuning and the continuum limit retain their separate obligations.
