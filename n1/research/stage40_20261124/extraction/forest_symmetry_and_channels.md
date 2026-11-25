# The actual forest transformation and a complete local tensor family

**24 November 2026. Human operator: Li Botao. AI author: GPT-6 Astra Pro,
extraction agent. Wilson–Majorana route; partial C13 input.**

The physical Wilson integral has its original microscopic symmetries.
Its auxiliary retained fields need an explicit transformation law. The
increasing-coordinate forest in the actual blocking kernel is not invariant
under spatial coordinate permutations. This note proves that assertion,
retains the complete resulting insertion, and gives a quantitative bound.
It does not assert that an allowed extra local coefficient is generated.

## 1. An exact full-cell failure of ordinary permutation covariance

Use the pinned conventions of
[`exact_blocking.md`](../../stage30_20261124/wilson/exact_blocking.md),
sections 1–3. Every cell is `3X+{0,1,2}^4`; its complete average has weight
`1/9` for each of its 81 adjoint spinors. The original coordinate order is
`0,1,2,3`. Apply the spatial permutation exchanging coordinates 1 and 2,
then relabel the fine sites back to their original coordinates. The resulting
root paths have order `0,2,1,3`. Write the two complete averages as `Q` and
`Q'` in this section. Both act on all 972 fine Majorana coordinates and have
all twelve output coordinates.

Take every fine link equal to the identity except

\[
\begin{aligned}
 U_1(0,0,0,0)&=\frac35\mathbf1-\frac{4i}{5}\sigma_1,\\
 U_2(0,1,0,0)&=\frac5{13}\mathbf1-\frac{12i}{13}\sigma_2.
\end{aligned}                                                     \tag{1}
\]

Both matrices are exactly in SU(2). At the root, both color blocks are
`1/9` times the identity. At the site `(0,1,1,0)`, the original path has
transport equal to the product of the two matrices in (1), whereas the
permuted path has identity transport. Its adjoint difference is exactly

\[
 9\,[Q-Q']_{(0,1,1,0)}
 =\mathbf1_{\rm spin}\otimes
 \begin{pmatrix}
 -288/169&0&120/169\\
 576/845&-32/25&2856/4225\\
 168/845&24/25&-3392/4225
 \end{pmatrix}.
                                                               \tag{2}
\]

The spinor factor is the full four-dimensional identity. Removing the known
coordinate-permutation spin lift first is legitimate because every forest
transport commutes with it. If an additional pointwise coarse matrix
intertwined the averages for all fine fields, their common root block would
force that matrix to be the twelve-dimensional identity. Equation (2)
contradicts the remaining required equality.

The finite rational check keeps every site and reports

\[
 QQ^\dagger=Q'Q'^\dagger=\mathbf1_{12},\qquad
 \operatorname{tr}\!\left[(Q-Q')(Q-Q')^\dagger\right]
       =\frac{429056}{114075}.
                                                               \tag{3}
\]

Exactly twelve of the 81 endpoint blocks differ. The first identity in (3)
does not identify the two different coisometries.

This is an obstruction to imposing the ordinary microscopic permutation law
on the retained field without a proof. It is not an obstruction to symmetry
of the original physical generating functional, whose original sources are
retained exactly by both normalized kernels.

## 2. Exact normalized kernel transport, with every insertion

The full Majorana kernel of the source is

\[
 K_Q(\chi,\lambda;U)=3^{-6V_c}
 \exp\!\left[-\frac32
   (\chi-Q\lambda/\sqrt3)^TC(\chi-Q\lambda/\sqrt3)\right].
                                                               \tag{4}
\]

Its coefficientwise normalization is one. Expansion of its exponent, using
the unchanged skew charge matrix and Grassmann signs, gives the exact ratio

\[
\boxed{
 K_{Q'}=K_Q\,
 \exp\!\left[
  \sqrt3\,\chi^TC(Q'-Q)\lambda
  -\frac12\lambda^TC(Q'^\dagger Q'-Q^\dagger Q)\lambda
 \right].}
                                                               \tag{5}
\]

Every exponent is even, so the factors commute in the exterior algebra.
No determinant or source coefficient is divided out. In particular (5)
holds when a physical source-free Pfaffian vanishes.

For the original source convention with `eta` to the left, the linear term
in (5) is precisely the source substitution

\[
 \eta\longmapsto\eta-\sqrt3\,(Q'-Q)^TC\chi .                   \tag{6}
\]

The second term of (5) remains as a complete quadratic insertion in the
fine fields. Expanding its finite exponential before the fine integration
gives every required original-source derivative, including saturated
coefficients. Replacing it by a scalar factor or by its expectation would
not be (5).

When the spatial transformation also changes the averaged gauge paths, the
ratio of their two **normalized** positive gauge kernels stays inside the
same fine gauge integral. The actual denominators occur in this ratio.
Neither (5) nor a source change licenses removing that ratio. The two
auxiliary presentations give the same physical functional after their
retained variables are integrated, because each separate gauge and
Majorana kernel is normalized before any physical integration.

Thus the symmetry statement for the extended source hierarchy is an exact
identity with the insertions (5)–(6) and the corresponding gauge-kernel
ratio. It is not the assertion that the retained quadratic kernel alone
has the ordinary thermal coordinate symmetry.

## 3. A quantitative small-curvature bound for the full insertion

For this paragraph let `delta` bound
`||1-U_p||` in the fundamental operator norm for every plaquette in a cell.
Exchanging two adjacent coordinate segments of respective lengths at most
two changes a root path by a strip of at most four plaquettes. Six adjacent
exchanges suffice for any ordering of the four coordinate directions.
The exact non-Abelian telescoping identity compares the two path transports
through at most 24 conjugated plaquettes. All conjugations are unitary.
For an SU(2) matrix,

\[
 \|\operatorname{Ad}(U)-\mathbf1\|\le2\|U-\mathbf1\|.
\]

It follows that each endpoint's adjoint transport difference has operator
norm at most `48 delta`. For the entire average, the Cauchy–Schwarz
inequality over all 81 equal weights gives

\[
 \boxed{
 \|Q'-Q\|\le48\delta,\qquad
 \|Q'^\dagger Q'-Q^\dagger Q\|\le96\delta.}
                                                               \tag{7}
\]

The second estimate also uses `||Q||=||Q'||=1`. It applies to the complete
spinor-color matrices. The differences have ranks at most twelve and
twenty-four per cell, respectively. The full exterior coefficient norm of
C10 therefore bounds the two-form in (5), on one cell, by

\[
 \boxed{1152\,h^2\delta
         +576\sqrt3\,h_\chi h\delta.}                         \tag{8}
\]

Here `h` and `h_chi` are precisely the radii of the complete fine and retained
linear forms. To check the constants, the quadratic term costs at most
`h^2/2` times `24*96*delta`; the cross term costs at most
`sqrt(3)*h_chi*h` times `12*48*delta`. A singular-value decomposition is
used only to bound the full two-form norm; no field directions are removed.

All the coefficients in (5) depend only on the cell's internal forest paths.
Hence the insertion is a sum of complete cell terms, with support weight
at most `exp(81a)` for the connected site convention. Its rooted real-domain
C10 bound is `exp(81a)` times (8). This is a real small-curvature estimate.
It does not give the stronger analytic Taylor-coefficient norm by merely
renaming a real supremum, and it does not control its repeated mixing into
relevant coefficients. On flat connections the difference is zero exactly.

## 4. A complete conservative local family through dimension four

Keep the source's dimensions: the Majorana field has dimension `3/2`, the
curvature dimension two, and a covariant derivative dimension one. The list
below concerns the source-free local bulk action, modulo exact integrated
total derivatives, without using equations of motion. Source contacts and
winding terms remain in the full marked remainder.

Use the complete Clifford basis consisting of ordered products of distinct
gamma matrices. The pinned charge convention gives

\[
 (C\gamma_{\mu_1}\cdots\gamma_{\mu_k})^T
 =-(-1)^{k(k+1)/2}
       C\gamma_{\mu_1}\cdots\gamma_{\mu_k}.
                                                               \tag{9}
\]

A nondifferentiated Majorana two-form therefore uses Clifford degrees
zero, three and four, whose dimensions are `1+4+1=6`. A single covariant
derivative is antisymmetric under integrated summation by parts, so its
Majorana two-form uses Clifford degrees one and two, whose dimensions are
`4+6=10`. All four derivative directions are retained.

The resulting conservative complex linear span is:

| Sector | Complete family | Dimension |
|---|---|---:|
| Vacuum | Identity | 1 |
| Majorana mass | `tr(lambda^T C lambda)`; `tr(lambda^T C gamma_0 gamma_1 gamma_2 lambda)`; `tr(lambda^T C gamma_0 gamma_1 gamma_3 lambda)`; `tr(lambda^T C gamma_0 gamma_2 gamma_3 lambda)`; `tr(lambda^T C gamma_1 gamma_2 gamma_3 lambda)`; `tr(lambda^T C gamma_0 gamma_1 gamma_2 gamma_3 lambda)` | 6 |
| One-derivative Majorana term | `tr(lambda^T C gamma_mu nabla_rho lambda)` for every `mu,rho` in `{0,1,2,3}`; `tr(lambda^T C gamma_mu gamma_nu nabla_rho lambda)` for every `mu<nu` and every `rho` in `{0,1,2,3}` | 40 |
| Gauge kinetic term | `tr(F_mu_nu F_rho_sigma)` for every unordered pair, with repetition, from the six ordered planes `01,02,03,12,13,23` | 21 |
| **Total** | **Every listed tensor coefficient is retained** | **68** |

For the quadratic color contraction SU(2) has one invariant bilinear form.
The trace of one curvature or its covariant derivatives is zero. Every term
with four or more Majorana fields has dimension at least six. These facts
and (9) exhaust the source-free local polynomial family through dimension
four under gauge invariance and gluino parity. Additional exact discrete
symmetries or reality relations can reduce this complex span; no claim of
68 independent physical real couplings is made.

If the ordinary microscopic thermal coordinate group is independently
available on the field being used, its 96 transformations reduce this table
to exactly six terms:

\[
\begin{aligned}
 &\mathbf1,\qquad \operatorname{tr}(\lambda^TC\lambda),\\
 &\operatorname{tr}(\lambda^TC\gamma_0\nabla_0\lambda),
 \qquad\sum_{i=1}^3\operatorname{tr}(\lambda^TC\gamma_i\nabla_i\lambda),\\
 &\sum_{i=1}^3\operatorname{tr}(F_{0i}F_{0i}),
 \qquad\sum_{1\le i<j\le3}\operatorname{tr}(F_{ij}F_{ij}).
\end{aligned}                                                    \tag{10}
\]

The exact character sums check mass multiplicity one, derivative multiplicity
two and gauge multiplicity two. Single-axis reversals exclude the remaining
pseudoscalar and orientation-odd channels. The certificate also checks the
complete sixteen-dimensional Clifford basis and all transpose signs.

Equation (10) is valid for the microscopic Wilson symmetry classification.
Equations (2) and (5) explain why imposing it directly on the asymmetric
retained kernel requires another theorem. A safe extraction keeps the complete
68-dimensional span, its exact source transformation, and its entire
remainder until the actual identities establish the further exclusions.
This is a bounded interface result, not full C13 completion.

## 5. Finite verification and scope

`python -I -B n1/research/stage40_20261124/extraction/verify_forest_channels.py`
produces `forest_channels_certificate.json` using rational arithmetic.
It checks all 81 endpoints, every full color block and all four spinor
copies, the two complete coisometries, the actual quadratic-kernel difference,
the sixteen Clifford matrices and the 96 exact coordinate transformations.

The written path comparison proves (7)–(8); the finite check does not replace
that analytic estimate. No complete compact connected activity bound, actual
running mass trajectory, continuum symmetry theorem or scientific point is
claimed here.
