# Matching the quartic identity to the global cubic supercharge

**Proposition.** For the cell-blocked four-dimensional pure $SU(2)$ theory, the exponentially local quadratic variation $\delta_1$ in the [cubic Ward identity](mixed_ward.md) can be chosen to obey the quartic identity on arbitrary constant gluinos and constant, possibly noncommuting links. The same $\delta_1$ is used at all momenta. Its constant value contains a term proportional to the equations of motion. This term fixes the first momentum derivative required by the specified free charge.

## 1. The low-momentum coefficients

Use the logarithm $A_\mu(k)$ at the link base site and its midpoint Fourier amplitude $e^{-\mathrm ik_\mu/2}A_\mu(k)$. In the calculation below the continuum comparison field $a_\mu$ is evaluated on this midpoint amplitude. Both choices agree at zero momentum. Inversion maps the midpoint field to minus its value at the opposite momentum with no additional phase. Momentum degree means total Taylor degree in all independent incoming momenta at their common origin.

In this neighborhood change the lattice gluino to $\chi'=(1-D[A]/2)^{1/2}\chi$, as in the [constant-field derivation](constant_quartic.md). Only kernels up to a fixed field order enter. For sufficiently small external momenta all their partial sums are small. The free matrix $D[0](k)$ has arbitrarily small norm there. At a fixed number of link insertions the series therefore converges normally, since placing the insertions gives a polynomial in the series order times a geometric bound. The inverse field change has the same property. The resulting gluino operator is $D[A](1-D[A]/2)^{-1}$. It anticommutes with $\gamma_5$ as an identity of these kernels.

In the free term the new gluino operator is odd under momentum inversion. In its one-link term the sign from reversing the link makes it even in the two independent momenta. The values and first derivatives fixed by the Schur block and the continuum pole therefore give the following exact orders. The continuum action has kinetic operators $\mathrm i\gamma^\mu k_\mu$ and $T(k)=(k\cdot k)\mathbf1-kk^T$. Its gluino vertex is $\gamma^\mu\operatorname{ad}(a_\mu)$.

| Kernel | Lowest possible momentum degree of lattice minus continuum |
|---|---|
| Free gluino in $\chi'$ | $3$ |
| One-link gluino vertex in $\chi'$ | $2$ |
| Gauge Hessian in midpoint coordinates | $4$ |
| Three-gauge-field vertex in midpoint coordinates | $3$ |

For the third row, the physical linear reconstruction in midpoint coordinates is even by inversion and equals the identity at zero. Insert it into the factorization $J(-k)^T(\mathbf1+(k\cdot k)E)T(k)J(k)$ of the gauge Hessian. For the fourth row one needs its degree-one coefficient. In a neighborhood of zero, remove the longitudinal part of each nonzero reciprocal image of the linearized shifted connection by a continuum change of frame linear in the links. The denominator $(k+2\pi l)^2$ is nonzero for $l\ne0$, and the reconstruction coefficients are rapidly decreasing. The transverse nonzero images have the factor $w(k+2\pi l)$ of momentum degree at least four. The physical linear image has constant term $a_\mu$. The degree-one gauge vertex is consequently the continuum pairing of $\mathrm d a$ with $[a,a]$. Indeed any quadratic contribution to the connection pairs with a linear Maxwell equation of degree at least two. The reconstructed-curvature cubic vertex is odd in momenta by midpoint inversion. For the based-plaquette term its linear factor $L_s P^{(1)}$ has momentum degree at least three, from the scalar symbol of degree two and the linear curl $P^{(1)}$ of degree one. Its other factor is analytic. Thus this entire cubic contribution starts at degree at least three independently of its parity. [Corner dependence of the compact action](plaquette_rotations.md) These statements give every entry of the table. [Reconstruction and gauge Hessian](gauge_block.md) · [Image bounds](three_gluino_ward.md)

The free charge is also fixed one order beyond its leading value. In the free stationary lift, the physical image satisfies $\Pi(k)\psi_0(k)=\chi(k)-R(k)D(k)\chi(k)$ with $R(0)=\mathbf1/2$. The scalar form factor $\Pi$ has constant term one and zero linear term. Each nonzero image contains $\Pi(k+2\pi l)D(k)$, of degree at least two, with normal convergence after applying the link convolution. In midpoint coordinates the convolution multiplier on the physical image is even, with value $\mathbf1$ at zero. Substituting the inverse field change gives the continuum spinor entering the linear link variation through momentum degree one,

$$
\chi'-\tfrac{1}{4}\not\partial\chi',\qquad
\not\partial=\gamma^\mu\partial_\mu .
$$

Thus the required linear link variation differs from the ordinary continuum one already at degree one. [Free lift](blocked_gluino.md) · [Prescribed link variation](mixed_ward.md)

## 2. An action symmetry with the required first derivatives

Let $S_{\rm cont}$ be the continuum gauge and Majorana action in $(a,\chi')$ with the project's kinetic coefficients. Write $\not\nabla=\gamma^\mu(\partial_\mu+\operatorname{ad}(a_\mu))$, and use the Euclidean and adjoint metrics to evaluate the gauge Euler derivative $\delta S_{\rm cont}/\delta a_\mu$. To the continuum supersymmetry transformation add

$$
\delta a_\mu=\tfrac{1}{4}(\not\nabla\chi')^TC\gamma_\mu\xi,\qquad
\delta\chi'=-\tfrac{1}{4}\gamma_\mu\frac{\delta S_{\rm cont}}{\delta a_\mu}\xi .
$$

The gauge Euler derivative is even. Its pairing with the first variation cancels $(\not\nabla\chi')^TC\,\delta\chi'$ pointwise. This addition is an exact classical symmetry proportional to the equations of motion. Its free link part supplies precisely the coefficient in §1.

The actual dressed free gluino transformation and this comparison transformation agree through momentum degree two. To see this, subtract their free Ward identities $DR=BH_g$, where $R$ maps a gauge fluctuation to a gluino and $B$ contains the link variation. The difference of the two $B$'s starts at degree two, the gauge Hessian starts at degree two, the difference of the two gluino kinetic operators starts at three, and $R$ starts at one. It follows that $\mathrm i\gamma^\mu k_\mu$ times the difference of the two $R$'s has no terms of degree below four. This Dirac matrix is invertible on an open set of real momenta. Comparing homogeneous polynomials proves the assertion even at the origin.

Take the quadratic part of the modified continuum symmetry in the dressed fields as a local trial variation. Subtract its cubic Ward equation from the lattice equation using the actual dressed linear charge. In the three-gluino channel the residual has momentum degree **at least two**. In the two-gauge-field/one-gluino channel it has degree **at least three**. For example, the difference of the one-link gluino vertices has degree at least two. It multiplies a link variation of degree zero in the first channel and a gluino variation of degree one in the second. The two remaining gauge contributions have degrees at least three by the last two rows of the table. These bounds include the terms in which the quadratic trial variation acts on the quadratic kinetic action.

## 3. Local division and interpolation of the constant value

Each residual belongs locally to the analytic image of the free equation-insertion map because the complete cubic Ward equation already has a local analytic solution. Changing fields is invertible and transports this solution by the chain rule, including the derivative of the field-dependent gluino change. In a trilinear expression, inserting one external equation means multiplying its leg by the free kinetic matrix. The gauge equation is equivalent, by analytic changes of input and output frames, to $T(k)a$. The gluino equation is equivalent to $\mathrm i\gamma^\mu k_\mu\chi'$ by the separated physical-image formula. These changes are independent on the three legs and invertible at the origin. They preserve the stated lower bounds on total momentum degree. [Gluino factorization](blocked_gluino.md) · [Gauge factorization](gauge_block.md)

In these frames the insertion matrices are **homogeneous**. A gluino insertion has degree one and a gauge insertion degree two. Take any analytic decomposition of the three-gluino residual and discard the constant parts of its three coefficient functions. The discarded contribution is precisely the degree-one Taylor polynomial of the residual, hence zero. In the mixed channel discard the constant and linear coefficients of the gluino insertion and the constants of the gauge insertions. Their sum consists of the degree-one and degree-two Taylor polynomials, both zero. In either channel the remaining coefficients vanish at the common origin. Undoing the invertible frame changes gives a genuine local solution with the prescribed value of the trial variation there. Symmetrizing identical legs preserves it.

For the global extension, let $\mathcal K$ be the coherent kernel sheaf of the cubic equation-insertion map in the original periodic link and gluino variables. Its base is the product of eight thin momentum annuli from the cubic proof. Subtract an existing global solution from the local solution just constructed. Their difference is a germ in $\mathcal K$ at the common origin. Let $\mathfrak m$ be the ideal sheaf of that point. The quotient $\mathcal K/\mathfrak m^2\mathcal K$ is supported at the point, and $\mathfrak m^2\mathcal K$ is coherent. Cartan's theorem B on the product of annuli gives a surjection

$$
\Gamma(\mathcal K)\longrightarrow
\mathcal K_0/\mathfrak m_0^2\mathcal K_0 .
$$

Here $\Gamma$ denotes global holomorphic sections and the subscript $0$ denotes germs at zero momentum. Lift the class and add it to the existing global solution. Elements of $\mathfrak m_0^2\mathcal K_0$ have zero value and zero first derivatives at the point. The two representatives thus agree through first momentum degree. The trial and the data are color equivariant and have the exchange symmetries of the legs. One can average the local correction before this lifting and average the lift afterward. Cauchy bounds on smaller annuli give exponential spatial locality. [Proof of the periodic cubic lifting](mixed_ward.md)

In the original constant fields the resulting quadratic variations can be read without the midpoint or Fourier coordinates. Let $S_3=\chi^TCd(a)\chi/2$ be the constant cubic action. Write $\delta_0a_\mu=-\chi^TC\gamma_\mu\xi$ and $\delta_0\chi=0$. The result of the inverse gluino change and the additional symmetry in §2 is

$$
\begin{aligned}
\delta_1 a_\mu
 &=\tfrac{1}{2}(d(a)\chi)^TC\gamma_\mu\xi,\\
\delta_1\chi
 &=-\tfrac{1}{4}[\gamma^\mu,\gamma^\nu][a_\mu,a_\nu]\xi
 +\tfrac{1}{4} d(\delta_0a)\chi
 -\tfrac{1}{4}\gamma_\mu\frac{\partial S_3}{\partial a_\mu}\xi .
\end{aligned}
$$

The derivative of $S_3$ is the adjoint-valued gluino current. The coefficient $1/2$ in the link variation receives $1/4$ from the inverse gluino change and $1/4$ from the equation-of-motion symmetry. The latter contributes zero to $\delta_1 S_3$ in the reduced theory. Hence the global representative obeys

$$
\left.(\delta_0S_4+\delta_1S_3)\right|_{\text{all fields constant}}=0 .
$$

On this subspace $\delta_2 S_2$ vanishes for every translation-invariant cubic variation $\delta_2$. The leading interacting commutator on the reduced equations follows from the transported reduced algebra. The exact replay differentiates $S_4$ with the signs shown here and keeps every coefficient of the Grassmann variables. [Constant action and commutator](constant_quartic.md) · [Exact replay](quartic_ward.py)

## 4. A non-Abelian constraint at nonzero momentum

For three gauge and one gluino leg, the **first momentum Taylor polynomial** of $\delta_0 S_4+\delta_1 S_3$ vanishes in the original link and gluino coordinates. This holds for all colors and independent momentum directions. To compute it, first use the dressed midpoint variables of §1. The reconstructed-curvature four-gauge vertex is even under momentum inversion and its constant value was computed directly from Craig's weights. In the plaquette term the linear factor again has degree at least three. Its quadratic factor vanishes at zero momenta because the free $L_s(0)=0$ and the linear plaquette curl then vanishes. The quartic norm consists of the linear-cubic pairing and the square of that quadratic factor, so the plaquette contribution starts at momentum degree at least two. The full four-gauge vertex consequently differs from the continuum quartic starting at degree two. The dressed two-link gluino vertex is odd under momentum inversion, because it anticommutes with $\gamma_5$ and both links change sign. It starts at degree one. In this Ward channel the latter is multiplied by a linear gluino variation of degree one.

In $\delta_1 S_3$ the difference from the trial two-link gluino variation starts at degree two by the homogeneous division in §3. The difference from the trial link variation starts at one and multiplies the three-gauge vertex of degree one. The cubic gluino vertex itself differs from the continuum one starting at degree two. Thus in these variables the ordinary continuum Ward identity, including the additional symmetry of §2, gives the quartic lattice identity through momentum degree one. Its only required cubic field variation at zero momentum in this channel is the pure three-link part of the gluino variation.

Pull this trial cubic variation back to the original fields using the already corrected quadratic variation. The correction to the dressed two-link gluino variation vanishes at zero. At $\chi=0$ the link variation also vanishes, so the inverse gluino change gives the following exact coefficient:

$$
\left.\delta_2\chi\right|_{a^3,\,k=0}=
-\tfrac{1}{4}\gamma^\mu[a^\nu,[a_\mu,a_\nu]]\xi
+\tfrac{1}{4} d(a)\left(-\tfrac{1}{4}[\gamma^\rho,\gamma^\sigma]
      [a_\rho,a_\sigma]\xi\right)=0 .
$$

This is the Clifford and Jacobi identity in §3 of the constant calculation. The switch back to the original coordinates preserves the order of the quartic residual, since the lower two Ward equations vanish identically for the corrected variation. A cubic link variation multiplies a gauge Hessian of momentum degree two. A cubic gluino variation with the displayed zero multiplies a Dirac equation of degree one. Therefore $\delta_2 S_2$ contributes no constant or linear Taylor term in the original coordinates. In particular, for arbitrary four-momenta $k_j$ of sum zero, and a scalar $\tau$ scaling them all, the result is

$$
[\tau^0](\delta_0S_4+\delta_1S_3)_{AAA\chi}(\tau k_j)
=[\tau^1](\delta_0S_4+\delta_1S_3)_{AAA\chi}(\tau k_j)=0 .
$$

The subscript selects three gauge fields and one gluino. For general noncommuting colors the momentum-degree-two coefficient in this channel and the degree-one coefficient in the one-gauge/three-gluino channel require further division. [Exact Clifford calculation](quartic_ward.py) · [All momenta in one Cartan direction](cartan_quartic.md)
