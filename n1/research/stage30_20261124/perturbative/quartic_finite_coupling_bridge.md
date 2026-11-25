# A finite-coupling fourth-kernel bound, with its remaining volume loss

This advances C07 beyond a fixed-volume leading weak-coupling
coefficient. It gives an exact finite-coupling estimate on the whole
lifted vacuum fiber. Its remainder still depends on volume, so it
does not complete C07.

## 1. A comparison event inside the actual admissible fiber

Use the full lifted probability from
`../gauge/actual_fiber_poincare.md` at identity coarse links. Fix
\(0<r\le\delta/8\), also satisfying the tilt condition of
`../gauge/joint_bad_link_tail.md`. Let the comparison event require
\(|u_e|<r\) for every one of the \(240V_c\) free links.
The product-ball event lies strictly inside the actual admissibility
domain: the logarithm norm of each plaquette is at most the sum
of the four link logarithm norms, which is at most \(4r<\delta\).
The geodesic triangle inequality on the small group ball gives
this bound without commuting the link factors.

Let \(p\) be the probability of the complement of that event,
under the actual normalized lifted law. The simultaneous tail
theorem, applied to each one-link event and then summed, gives

\[
 p\le \min\left\{1,
 1440V_c\exp\left[-\frac{c_0r^2}{48g^2}\right]\right\}.     \tag{20}
\]

The comparison law is the conditional law on the product balls.
It contains the actual nonlinear gauge action, the Haar density
and the full gapped Majorana heat weight. The physical full-fiber
law is never replaced by that conditional law; their exact
difference is kept below.

## 2. Why an exponential covariance estimate is valid on product balls

The full effective potential has a Hessian bounded below by
\(c_0/(4g^2)\), after the already stated coupling restriction.
Its off-diagonal Hessian blocks decay exponentially, with a
weighted row sum bounded by a constant times \(1/g^2\).
These statements include the nonlinear gauge action and the
actual heat factor, as proved in the boundary-controlled note.

On a product of link balls, the absolute boundary condition for
a one-form says that its component at a boundary link is
orthogonal to that link's radial normal. Multiplying all three
components at a given link by the same positive spatial weight
preserves this condition, including at corners. This is precisely
the property that fails on the full plaquette domain.

The one-form operator appearing when differentiating the scalar
weighted Laplacian is that scalar Laplacian on each component,
plus the Hessian of the effective potential. Its boundary
quadratic form is nonnegative on these product balls. It therefore
has lower bound \(c_0/(4g^2)\). Conjugate it by weights
\(\exp[\theta\operatorname{dist}(e,e_0)]\) on the link label.
The componentwise scalar Laplacian and the boundary conditions
are unchanged; only the Hessian matrix changes. For a sufficiently
small fixed \(\theta>0\), the weighted Hessian row sum bounds
the norm of this change by \(c_0/(8g^2)\), independently of
volume. The inverse resolvent identity consequently gives

\[
 \|({\cal L}_1^{-1})_{ee'}\|_{L^2\to L^2}
 \le\frac{8g^2}{c_0}
               e^{-\theta\operatorname{dist}(e,e')}.        \tag{21}
\]

Here \({\cal L}_1\) denotes this one-form operator only within
this subsection. The inverse identity for a scalar covariance
follows by solving the mean-zero scalar Poisson equation and
differentiating it. Thus for arbitrary smooth complex functions
the conditional covariance is bounded by

\[
\begin{aligned}
 |\operatorname{Cov}_{\rm balls}(f,h)|
 \le\frac{8g^2}{c_0}
 \sum_{e,e'}e^{-\theta\operatorname{dist}(e,e')}
 \|\partial_e f\|_{L^2}\|\partial_{e'}h\|_{L^2}.           \tag{22}
\end{aligned}
\]

The derivatives include all three Lie-algebra directions. Complex
bilinear covariance is handled by the same Hilbert-space
Cauchy–Schwarz bound; no conjugation is inserted into the
Grassmann coefficient itself.

## 3. The complete four-field coefficient in the comparison law

The fine inverse and the complete averaging derivatives give

\[
 |\partial_e(CD)_{ij}|
 \le C_D
 e^{-\lambda[\operatorname{dist}(i,e)+\operatorname{dist}(j,e)]}
                                                               \tag{23}
\]

with all spin and color entries retained. Inserting two such
entries into (22) connects their four positions by an explicit
exponentially weighted two-edge sum. The complete logarithmic
fourth coefficient has the three antisymmetric pairings

\[
 -\operatorname{Cov}((CD)_{ij},(CD)_{kl})
 +\operatorname{Cov}((CD)_{ik},(CD)_{jl})
 -\operatorname{Cov}((CD)_{il},(CD)_{jk}).                    \tag{24}
\]

For \(0<\tau<\min(\lambda,\theta)\), multiply by the
exponential of \(\tau\) times the shortest tree joining the four
sites and sum the three free external labels. Use fine-lattice
graph distance and choose each edge's base site as its anchor.
For a positive number \(t\), the lattice exponential sum is
\(((1+e^{-t})/(1-e^{-t}))^4\). The rooted norm of (24) is at most

\[
 \frac{3\cdot8\cdot12^3\cdot4^2 C_D^2}{c_0},g^2
 \left(\frac{1+e^{-(\lambda-\tau)}}
            {1-e^{-(\lambda-\tau)}}\right)^{16}
 \left(\frac{1+e^{-(\theta-\tau)}}
            {1-e^{-(\theta-\tau)}}\right)^4.              \tag{25}
\]

The factors count the three pairings, the three complete
spin-color sums of size twelve, and the two link-direction sums
of size four. The Lie-algebra derivative norm is already in
(23). Summing on the periodic lattice is bounded by summing on
its covering lattice. This is a complete kernel estimate, not
the axial contraction of the quartic.

## 4. Exact transfer back to the whole physical fiber

For bounded complex functions, decompose the full law into its
conditional laws on the comparison event and its complement.
The exact covariance formula for this two-part mixture gives

\[
 |\operatorname{Cov}_{\rm lift}(f,h)
    -\operatorname{Cov}_{\rm balls}(f,h)|
 \le6p\,\|f\|_\infty\|h\|_\infty .                    \tag{26}
\]

Indeed the two within-part covariance differences cost at most
\(2p\|f\|_\infty\|h\|_\infty\); the product of the two mean
differences costs at most
\(4p(1-p)\|f\|_\infty\|h\|_\infty\). This proves (26)
without a change of measure approximation.

At every admissible field the full Dirac kernel has an exponential
pointwise bound, say

\[
 |(CD)_{ij}|\le C_D^{(0)}
             e^{-\lambda_0\operatorname{dist}(i,j)}.
\]

Consequently (22)–(24) remain valid for the actual full-fiber
quartic after adding the following explicit error for each
pairing:

\[
 6p\,(C_D^{(0)})^2
 e^{-\lambda_0[\operatorname{dist}(i,j)
                         +\operatorname{dist}(k,l)]},
                                                               \tag{27}
\]

with (20) substituted for \(p\). The other two pairings have
the correspondingly permuted indices. Formula (27) is a genuine
finite-coupling estimate under the actual gauge integral; its
volume dependence is explicit.

For example, without an exponential four-site tree weight the
rooted sum of the complete error is bounded by

\[
 18\,12^3\,(C_D^{(0)})^2
 \left(\frac{1+e^{-\lambda_0}}
            {1-e^{-\lambda_0}}\right)^8
 pV_c .                                                   \tag{28}
\]

Combining (20) and (28) gives a factor
\(V_c^2\exp[-c_0r^2/(48g^2)]\). With a tree weight the bound
also pays an exponential of the finite torus diameter. These
losses do not disappear by naming the error nonperturbatively
small. They prevent (25) from being a volume-uniform theorem
for the full fiber.

## 5. The precise remaining boundary-cluster problem

A successful completion must localize the comparison error to
connected sets of bad plaquettes or bad link coordinates, with
source derivatives and connected normalized cumulants controlled
on the same sets. The simultaneous bad-link estimate supplies a
small factor for a specified set, but the required factorization
and connected expansion do not follow from that probability bound
alone.

There is a useful external scope check. Lohmann's general
single-scale expansion,
[arXiv:1411.1107](https://arxiv.org/abs/1411.1107), Remark 2,
requires the hard characteristic function to be a product of
single-site factors. The remark explicitly excludes general
multi-site characteristic functions from its theorem and leaves
nearest-neighbor extensions for further work. The actual
plaquette admissibility indicator here is a multi-link factor.
Thus citing that theorem without an additional boundary expansion
would leave exactly the gap exhibited in (27)–(28).

No C07 completion credit is requested for this note. The current
positive result is the complete finite-coupling kernel with an
explicit, independently identifiable volume-dependent error.
