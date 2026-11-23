# Local terms in the untwisted supercurrent Ward identity

At zero gluino mass the compact measure has an exact order-four axial symmetry in its physical fermion correlation functions. Under proper hypercubic rotations, the gauge-invariant spinor polynomials in curvature, gluinos and covariant derivatives with the axial character of the supercurrent divergence and engineering dimension at most $9/2$ are divergences modulo the gauge equation, the Bianchi identity, and algebraic identities. This is an operator classification for proper-hypercubic symmetry. The four-corner action has exactly this rotation symmetry among its symmetries. Application to Ward identities requires a local renormalized insertion expansion, control of its remainder, and the contact terms on the physical measure.

## 1. The axial symmetry on the actual gluino integrals

Write $\lambda$ for the massless continuum adjoint Majorana field coupled to Craig's reconstructed gauge connection, $B$ for its covariant site average, and $P_\pm=(1\pm\gamma_5)/2$ for the chirality projections. At any fixed admissible links in charge $q$, a monomial of $r_+$ positive and $r_-$ negative projections of $B\lambda$ can contribute only if
$$
r_- - r_+=n_- -n_+=4q .
$$
Here $n_\pm$ are the complex kernel dimensions in the two chiralities. All zero modes must be saturated, and the inverse on their orthogonal complement pairs opposite chiralities. The site source contact term reproduces exactly that physical covariance. Therefore $\lambda\mapsto\mathrm i\gamma_5\lambda$ multiplies every nonzero amplitude by $\exp(\mathrm i\pi(r_+-r_-)/2)=1$, before gauge integration. This includes insertions with the obligatory zero modes. Both gauge actions preserve this symmetry. A scalar Majorana mass term changes sign. [Craig's interpolation](https://arxiv.org/html/2610.09093v1#A1) · [Witten's zero-mode prescription](https://arxiv.org/html/2611.05051v1#S2.SS3) · [Physical source and kernel formulas](chiral_pair.md)

In an oriented orthonormal four-frame let $\sigma^{\mu\nu}=[\gamma^\mu,\gamma^\nu]/2$. A curvature times gluino spinor with matrix $\sigma^{\mu\nu}$ transforms by $+\mathrm i\gamma_5$. The two supercurrent matrices $\sigma^{\rho\sigma}\gamma_\mu$ and $\gamma^\nu$ in Suzuki's equations (4.11) and (4.16) transform their gluino spinors by $-\mathrm i\gamma_5$, since they anticommute with $\gamma_5$. Differentiating the currents preserves this character. Thus the scalar mass descendant in his (4.20) and the supercurrent divergence have different axial characters. [Suzuki, §§4.1–4.2 and Appendix A](https://arxiv.org/abs/1202.2598)

## 2. Three gluinos under the actual lattice rotation group of the four-corner action

The unique invariant trilinear color tensor for three $SU(2)$ adjoints is alternating. Indeed the adjoint is spin one and its tensor square contains spin one once, in the alternating square. Grassmann exchange then makes the three spin slots totally symmetric. Write $S$ for the four-component complex Dirac spin representation. A local three-gluino spinor of dimension $9/2$ would require a map $\operatorname{Sym}^3 S\to S$ intertwining the rotations. Under $\operatorname{Spin}(4)$, using the two chiral spin-$1/2$ representations, the symmetric cube contains only
$$
(3/2,0),\quad (1,1/2),\quad(1/2,1),\quad(0,3/2).
$$
These are pairs of the left and right spins. Under the finite rotation group, one must check the multiplicity again.

For a proper signed permutation $R$ of the four axes, its four vector eigenvalues have angles $\pm\theta_1,\pm\theta_2$. Set $x=2\cos\theta_1$ and $y=2\cos\theta_2$. For one lift of $R$ to spinors its character $\chi$ is $4\cos(\theta_1/2)\cos(\theta_2/2)$. In the character inner product below the two choices of spin lift agree. The symmetric-cube character is $(\chi^3+3\chi\,\chi(R^2)+2\chi(R^3))/6$, with powers of the **same** lift. Here $\chi^2=\det(1+R)$, $\chi(R^2)=xy$, and $\chi(R^3)=\chi(x-1)(y-1)$. Hence the summand for the spinor multiplicity is
$$
\frac{\det(1+R)}6\bigl[\det(1+R)+5xy-2\operatorname{tr}R+2\bigr],
\qquad
xy=\frac{(\operatorname{tr}R)^2-\operatorname{tr}(R^2)}2-2 .
$$
The 192 proper signed permutations give the following integer counts. The [exact enumeration](supercurrent_channels.py) constructs the matrices directly.

| Summand | $80$ | $8$ | $4$ | $0$ | $-2$ | $-4$ |
|---|---:|---:|---:|---:|---:|---:|
| Count | 1 | 12 | 12 | 87 | 48 | 32 |

Thus the multiplicity is $(80+96+48-96-128)/192=0$. This recovers Suzuki's vanishing of $\operatorname{tr}(\psi\bar\psi\psi)$ for $SU(2)$ and excludes every proper-hypercubic spinor contraction of three identical local adjoint gluinos. The calculation concerns a coincident local polynomial. Point-split products have additional spacetime data.

## 3. Curvature and one gluino

The gluino has engineering dimension $3/2$, the curvature two and a covariant derivative one. The trace of a single adjoint or any of its covariant derivatives vanishes. Up to dimension $9/2$ the other gauge-invariant spinors contain one curvature $F$, one gluino $\lambda$, and at most one derivative. We work with physical fields after elimination of the algebraic auxiliary field.

At dimension $7/2$, inversion of all four coordinates is a **proper** rotation acting trivially on $F$ and by $\gamma_5$ up to sign on $S$. Any equivariant coefficient in $F\lambda$ therefore commutes with $\gamma_5$. It has the axial character $+\mathrm i\gamma_5$, which excludes it from a divergence of character $-\mathrm i\gamma_5$. This rules out the whole lower-dimensional spinor mixing space for symmetry-preserving subtractions.

At dimension $9/2$ move the derivative from the gluino onto the curvature modulo a divergence, using the product rule in the invariant color trace. For a spinor formed from $\nabla F$ and $\lambda$, the spin matrix anticommutes with $\gamma_5$ by inversion. Its Clifford decomposition therefore consists of a vector matrix and a three-vector matrix, the latter equivalent under proper rotations to a vector times $\gamma_5$. A map from a derivative times a two-form to a vector has only two independent proper-hypercubic contractions. To see this, fix its four coordinate labels in an orthonormal lattice frame. Invariance under each pair of sign reversals forces their four occurrence counts to be all even or all odd. In the even case the antisymmetric curvature slots must be paired separately with the derivative and output slots, giving the Euclidean divergence. In the odd case the labels are all distinct. A permutation of odd sign must be accompanied by a sign reversal to be proper, yielding the alternating volume tensor. This gives the divergence of the Hodge dual $*F$. The character count for these maps is $384/192=2$. [Replay](supercurrent_channels.py)

The covariant divergence of $*F$ vanishes by the Bianchi identity. The other possibility is generated by $\gamma^\nu\operatorname{tr}(\lambda\,\nabla^\mu F_{\mu\nu})$ and its $\gamma_5$ multiple. Replacing $\nabla^\mu F_{\mu\nu}$ by the classical gauge Euler derivative leaves its adjoint quadratic gluino current with the action's coefficient. The contraction of that current with the third gluino is a gauge-invariant cubic spinor and vanishes identically by §2, independently of the coefficient. This exhausts the physical polynomial quotient by divergences and the classical equations.

For renormalized separated gauge-invariant tests, using this quotient requires proving that the cutoff Ward defect has such a local expansion and that the renormalized equations of motion give only their prescribed contact terms. The current normalization at contact and the supersymmetry algebra must also be established. Suzuki's generalized BRS argument proves a restoration theorem to all orders of perturbation theory under his renormalization hypotheses. The finite-dimensional multiplicities and the exact axial transformation above impose constraints without making the corresponding nonperturbative expansion assumption. [Suzuki, Eqs. (4.18)–(4.23)](https://arxiv.org/abs/1202.2598)
