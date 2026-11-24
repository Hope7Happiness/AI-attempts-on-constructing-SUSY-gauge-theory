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

## 5. The fourth-order identity on every real momentum

**Theorem.** Use the compact gauge action and the classical site Majorana action $\chi^TCD[A]\chi/2$ in the unit-coupling conventions of §§1–4. Fix the analytic linear and quadratic charges $\delta_0,\delta_1$ matched there. There is a cubic variation $\delta_2$, linear in the arbitrary four-component supersymmetry parameter, such that for every finite periodic lattice of common period $N$, every color and all off-shell fields,

$$
\boxed{\delta_0 S_4+\delta_1 S_3+\delta_2 S_2=0.}
$$

One choice has a bounded symbol on the real torus of three independent four-momenta. Its position kernel in the three relative lattice positions is bounded by $C(1+|n|)^{-12}$ in cell units, uniformly in $N$. Here $n$ is the tuple of twelve integer displacement coordinates, using shortest representatives on a finite torus. The proof applies to the sharp cell average in §1 and to the smooth sampler in the compact Majorana factorization, with the lower charges constructed for the respective sampler. In BV notation, pairing these variations with the corresponding antifields gives the term linear in a rigid supersymmetry ghost. Its bracket with the classical action at zero antifields and fourth field order is exactly the boxed expression. Supercharge commutators enter at the next ghost degree. [Gauge and fermion actions](gauge_block.md#3-gauge-invariant-action) · [Finite-cutoff Majorana factorization](fermion_refinement.md#3-exact-factorization-with-the-coarse-gluino)

**Smooth sampler.** At zero links the radial sampler $B$ of the Majorana factorization integrates against translates of Craig's real even weight $\rho_0$. Its Fourier transform $\widehat\rho_0$ equals one at zero and has vanishing linear term. The partition of unity gives $\widehat\rho_0(2\pi l)=0$ at every nonzero reciprocal vector $l$. Compact support and smoothness give rapid decay on bounded imaginary strips. Thus in the fermion image formulas of §§1–3 the physical pole is $\widehat\rho_0(k)^2[\mathrm i\gamma\cdot k]^{-1}$, the regular part takes the value $\mathbf1/2$ at zero, and each nonzero lifted image is

$$
[\mathrm i\gamma\cdot(k+2\pi l)]^{-1}\widehat\rho_0(k+2\pi l)D(k)\chi(k).
$$

These formulas follow by solving the free stationarity equation for each image with $L=\not\partial+2B^\dagger B$. Subtract the regular part times $D\chi$ from $\chi$ and divide by $\widehat\rho_0(k)$ to obtain the physical lifted image. All nonzero images have momentum degree at least two at zero. The background Schur derivative consists of the variation of $\not D$ between the lifts and one term proportional to the site equation for each varied sampler. The common three-gluino denominator therefore contains the three physical weights, with the Fierz numerator of the sharp-cell calculation. In the mixed channel the squared physical weight in $D^{-1}$ cancels the two inverse weights in the free gluino variation divided by $\widehat\rho_0$. The gauge kernels use the scalar filter of the gauge action. The radial inverse gap supplies exponential locality. [Three-gluino division](three_gluino_ward.md) · [Mixed cubic identity](mixed_ward.md) · [Radial inverse gap](flat_background_block.md#3-a-gap-for-weak-curvature)

For the dressed variable $\chi'$ of §1, the linear Taylor polynomial of the physical lift is that of $(1-D/2)(1+D/4)\chi'$, namely $\chi'-\not\partial\chi'/4$. All other images have zero linear jet. On constant links the first Schur derivative pairs constant lifts at the vacuum, since $B1=B^\dagger1=1$ there and $D(0)$ annihilates constants. It gives $[t]D(t)=d(a)$. Inversion of the fermion sampler makes its second coefficient commute with $\gamma_5$ and the Ginsparg–Wilson relation then gives $[t^2]D(t)=-d(a)^2/2$. The parity and degree arguments of §§1–4 apply with these inputs. Both quartic residuals vanish at zero and the three-gauge residual has vanishing first jet. The analytic jet lifting in §3 produces one periodic quadratic charge with these properties for the smooth sampler. [Constant gluino jet](constant_quartic.md#2-the-non-abelian-gluino-kernel) · [Craig, Appendix A.1](https://arxiv.org/html/2610.09093v1#A1.SS1)

## 6. Removing a nonzero longitudinal external momentum

Denote the quartic residual by $R_4=\delta_0 S_4+\delta_1 S_3$. For a site gauge parameter $\omega$ let $\Gamma_{-1},\Gamma_0,\Gamma_1,\ldots$ be the successive terms of its exact infinitesimal gauge transformation in link logarithms and site fermions, starting at field degrees zero, one, two. Take the sign of $\omega$ so $\Gamma_{-1}A(k)=q(k)\omega(k)$ and $\Gamma_{-1}\chi=0$, with $q_\mu(k)=e^{\mathrm ik_\mu}-1$. The commutator of this transformation with $\delta_0+\delta_1$ has no field-independent term. The free gluino variation $R(k)A(k)\xi$ obeys $R(k)q(k)=0$, and the free link variation acts on $\chi$ alone. Write $Y_0,Y_1$ for the linear and quadratic parts of the commutator. Exact gauge invariance and the two lower Ward identities give

$$
Y_0 S_2=0,\qquad
\Gamma_{-1}R_4=Y_0 S_3+Y_1 S_2 .
$$

These are the terms of field degrees two and three in $\Gamma[(\delta_0+\delta_1)S]=[\Gamma,\delta_0+\delta_1]S$. The external Grassmann parameter is included in the variation. The identities also hold coefficientwise in that parameter.

Give $\omega$ momentum $k$ and a field input momentum $r$. The output of $Y_0(k,r)$ has momentum $p=k+r$ modulo $2\pi$. Polarizing $Y_0S_2=0$ against a second input at $-p$ makes the output kinetic equation a matrix times the input kinetic equation. With the Grassmann coefficients included, the polarized kinetic pairing is

$$
\mathrm d^2 S_2\big(Y_0(k,r)u(r),v(-p)\big)
 +\mathrm d^2 S_2\big(u(r),Y_0(k,-p)v(-p)\big)=0 .
$$

The ordering uses the original Majorana bilinear. Thus $Y_0$ maps a free kinetic kernel vector to another. For a pure gauge input $q(r)\eta$, the output is a gluino. For $p\ne0$ real its kinetic matrix is invertible, so $Y_0(k,r)(q(r)\eta)=0$. This identity extends through $p=0$ by continuity and holds as a holomorphic germ there by analyticity. Continuation in $k$ uses the cubic identity on the full momentum torus before restriction to finite-volume modes. The extensions in §3 are holomorphic global sections, including their prescribed jet at zero.

Fix a nonzero real $k$. For each input $r$ the analytic division in a neighborhood of the real tuple has two cases.

1. If $p\ne0$, the polarized identity and inversion on the output give $Y_0(k,r)u$ as a multiple of the input equation plus a pure gauge output. For gauge outputs $H_g(p)$ has rank three, its kernel is the line $q(p)$, and a nonzero minor gives a holomorphic complement and inverse there. The gluino block has its full inverse.
2. If $p=0$, then $r\ne0$. The gluino input factors through its own equation. A gauge input splits into a multiple of its equation and a pure gauge input by a rank-three minor at $r$. The latter gives zero by the preceding identity.

In the polarized cubic vertex the resulting pure gauge output can be replaced by equations on its other two legs, since $\Gamma_{-1} S_3=-\Gamma_0 S_2$. This holds for each value of the gauge parameter, so substituting a parameter linear in another leg requires no differentiation of that parameter. All terms of $Y_1S_2$ already have an external equation. It follows that inserting a nonzero longitudinal gauge leg in $R_4$ gives a sum of free external equations with analytic coefficients. Its complementary gauge leg factors through $H_g(k)$ directly. If a nonzero external leg is a gluino, its own kinetic matrix suffices. This covers every real momentum tuple except the common origin, where $R_4=0$ for all colors by §3.

At a fixed finite period this proves the identity by choosing the coefficients at the finitely many momenta. In particular longitudinal input pairs whose momenta sum to zero impose no extra constant-gluino equation. Reordering the polarized legs with their Grassmann signs gives the negative equation-insertion coefficients as a cubic field variation.

## 7. A bounded division at small real momenta

Write the three independent momenta as $t\eta$, with $t>0$ their joint Euclidean length and $\eta$ on the real unit sphere in twelve dimensions. The fourth momentum is minus their sum. Work first in a small angular neighborhood of one real direction. The exact field and equation frames also apply to legs whose direction vanishes at the center of this patch. In the physical leg momentum $k$, with $z=k\cdot k$ and $T(k)=z\mathbf1-kk^T$, they read

$$
H_g(k)=J(-k)^T(\mathbf1+zE(k))T(k)J(k),\qquad
D(k)=[\widehat\rho_0(k)^2\mathbf1+\mathrm i(\gamma\cdot k)R_f(k)]^{-1}
             \mathrm i\gamma\cdot k .
$$

Here $J$ is the physical linear reconstruction, $E$ the holomorphic gauge remainder of the Hessian factorization, and $R_f$ the regular part of the free gluino propagator. For the sharp sampler use $\Pi(k)$ in place of $\widehat\rho_0(k)$. The outer factors are invertible on a small complex neighborhood of zero, including its complex null cone, by their values at zero. In the gauge formula the reconstructed Hessian between the two $J$ frames is $T+z^2E$, with $Ek=0$, so $ET=zE$. In particular at $k=(s,\mathrm i s,0,0)$, $s\ne0$ sufficiently small, the matched Maxwell and Dirac ranks are one and two. The ordinary plaquette Hessian has rank three there because $4\sin^2(s/2)-4\sinh^2(s/2)$ has fourth Taylor coefficient $-1/6$. Transforming the external tensors by the displayed frames preserves vanishing orders of the residual. [Gauge factorization](gauge_block.md#3-gauge-invariant-action) · [Gluino factorization](blocked_gluino.md#1-free-kernel-and-the-ward-contraction)

For one gauge and three gluinos, at least one gluino momentum has length at least a fixed positive multiple of $t$ in this angular neighborhood, by momentum conservation. Invert it. Its inverse costs $C/t$ and the residual vanishes at $t=0$. The resulting coefficient is bounded and analytic in $t$ and the local direction through $t=0$.

For three gauge fields and one gluino, use a leg with nonzero direction. If it is a gauge leg, apply §6. In each subdivision there, at least one of $r/t$ and $(r+k)/t$ is nonzero at the chosen direction. Choose an input or output inverse accordingly. The divisions in §6 are meromorphic in $t$ with finite pole order and holomorphic in $\eta$ on a complex neighborhood of the chosen real direction. Indeed a nonzero component of a gauge direction makes $q_\mu(t\eta)/t$ nonzero at $t=0$. A nonzero real gluino direction gives an invertible leading Dirac matrix. A nonzero real gauge direction has a nonzero three-by-three minor of its leading transverse Maxwell matrix. Dividing the selected minor by its leading power of $t$ gives a unit on a smaller neighborhood. All other factors in the polarized gauge and Ward identities are analytic. This argument allows another partial momentum to vanish identically on the central ray.

In the homogeneous equation frames absorb the factor $t^2$ from each inserted gauge equation and the factor $t$ from each gluino equation into their coefficients. The resulting right-hand side is a sum of Laurent series multiplying the insertion matrices $T(\eta_j)$ or $\mathrm i\gamma\cdot\eta_j$, independent of $t$. Its left-hand side $R_4(t\eta)$ vanishes through first order in $t$ by §4. Hence the sum of all terms at **each** Laurent degree below two is zero as an identity in $\eta$. Delete those coefficients in every series. Their tails start at $t^2$ and still give exactly $R_4(t\eta)$. Divide the coefficients back by the powers from their equations. The gauge coefficients are bounded and the gluino coefficient is bounded by $Ct$. The convergent expansions on the angular neighborhood control all angular derivatives and rescaled radial derivatives there. Undo the analytic frames.

A finite smooth partition of unity on the real sphere and on the real momentum torus away from the origin combines these solutions. It multiplies the full insertion identity on each patch. Symmetrize identical legs with their statistics and impose the original color and reality symmetries by averaging. At the common origin set the cubic coefficient to zero. Both sides of the identity vanish there. Each derivative of total order $m$ of the resulting symbol at $t>0$ is bounded by $C_m t^{-m}$ near zero. Holomorphic division at the vertex of the complex mass shells remains open.

For the position estimate split the symbol into smooth dyadic shells of radii $b$ near zero. Such a shell has volume bounded by $Cb^{12}$, and a derivative of order $m$ costs at most $C_m b^{-m}$. Integrate by parts thirteen times in the coordinate where the integer displacement $n$ is largest. The shell coefficient is bounded by $Cb^{12}(1+b|n|)^{-13}$. On the grid of period $N$, use the same bound for $b\ge c/N$ by summation by parts. An $m$-th difference costs $C_m/(Nb)^m$, its support after thirteen steps has at most $C(Nb)^{12}$ grid points, and the Fourier denominator has modulus $2|\sin(\pi n_j/N)|\ge4|n_j|/N$ for a shortest representative. The innermost ball of radius $c/N$ costs $CN^{-12}$ by its bounded number of grid points. Summing the two geometric series on either side of $b|n|=1$ proves the claimed kernel bound. Absolute summability in twelve relative dimensions does not follow from this exponent. Closure of the interacting superalgebra and the quantum Ward identities for the Haar and Majorana integral require additional identities.

## 8. A non-Abelian exchange coefficient on the complex mass shell

For four on-shell external gluino columns sufficiently close to zero momentum, the stationary Schur derivative in §5 gives the continuum color current between their physical lifts, coupled to the physical image $J(p)A(p)$ of the internal link. Each nonzero image on a gluino leg carries its zero external equation. For a pair of physical spinors $u,v$ write $j^\mu=u^TC\gamma^\mu v$ in the original orthonormal spin frame, with the color bracket supplied by the cubic vertex. The two Dirac equations give $p_\mu j^\mu=0$ for the sum $p$ of the two incoming momenta. Eliminating the internal gauge variable in the quadratic action with this linear source contributes minus the gauge inverse between two such currents. The cubic source bilinears are Grassmann-even, so the two orderings cancel the factor $1/2$ from stationary elimination.

The quadratic Taylor term in the holomorphic matrix $E(p)$ of §7 can be computed without the nonlinear gauge reconstruction. With $z=p\cdot p$, the first nonzero term of $1-b(p)$ in the gauge filter is $z/6$ because the scalar contact is $1/6$ and the nonzero cell images vanish at $p=0$. From $1-w=(1-b)^2(1+2b)$ the degree-four term of $w^2-1$ is $-z^2/6$. In the two $J$ frames the physical term of $H_g$ is $w^2T$. The plaquette term $L_s^2 H_W$ begins at degree six with $z^2T$, since $L_s$ begins with $z$, $H_W$ with $T$ and $J(0)=\mathbf1$. Squared nonzero-image filters are divisible by $z^4$ and the image sum is normally convergent. Hence

$$
[t^0]E(tp)=[t^1]E(tp)=0,\qquad [t^2]E(tp)=\tfrac56 T(p).
$$

For $z\ne0$ the solution in the physical gauge variable $J(p)A(p)$ of the sourced Maxwell equation, modulo a longitudinal vector, is $(\mathbf1+zE(p))^{-1}j/z$ up to the sign of the source. Indeed $E(p)p=0$ and $p^TE(p)=0$, the second identity following from opposite-momentum transposition of the Hessian and the first identity at $-p$. On the transverse subspace $T=z\mathbf1$.

In the spin basis of the replay, choose the incoming momenta $t(1,0,0,\mathrm i)$, $t(1,0,0,-\mathrm i)$ and their respective negatives in that order. Take colors $(T_1,T_2,T_1,T_2)$ with $T_j=-\mathrm i\sigma_j/2$, and physical lifted spinor columns

$$
(0,0,1,1)^T,\quad (1,1,0,0)^T,\quad
(-1,1,0,0)^T,\quad (0,0,-1,1)^T .
$$

Their chiralities are $(-,+,+,-)$. The color brackets vanish in pairing $13,24$, and chirality kills both spin currents in pairing $14,23$. Pairing $12,34$ gives internal color $T_3$ with a color product of $+1$. Its spin currents $j_{12}$ and $j_{34}$ are $(0,-2,-2\mathrm i,0)$ and $(0,-2,2\mathrm i,0)$, with Euclidean bilinear product $8$. At internal momentum $p=(2t,0,0,0)$ one has $z=4t^2$. The coefficient of the ordered product of the four external Grassmann parameters in the stationary tree exchange per cell satisfies

$$
\begin{aligned}
[t^{-2}]\!\left[-j_{34}^T(\mathbf1+zE(p))^{-1}j_{12}/z\right]&=-8/4=-2,\\
[t^2]\!\left[-j_{34}^T(\mathbf1+zE(p))^{-1}j_{12}/z\right]&=\tfrac56\,8\cdot4=\tfrac{80}{3}.
\end{aligned}
$$

The site inputs in these two coefficients are the samples of the stated physical lifts. If the four displayed columns are instead inserted directly at the sites, each physical lift contains one inverse sampling weight. On the chosen momenta all four weights agree, so the exchange is divided by $\widehat\rho_0(k_1)^4$. With the sharp average $[t^4]\Pi(k_1)=-1/1440$ by the product of the sine and hyperbolic sine factors, and the site coefficient of $t^2$ is $4799/180$. For Craig's smooth sampler the one-axis weight is the convolution of three unit box functions and the even bump $\beta$ of Eq. (137). Thus the four-dimensional weight at $k_1$ is $\Pi(k_1)^3\widehat\beta(t)\widehat\beta(\mathrm i t)$. Its quadratic coefficient vanishes. The original smooth-site coefficient of $t^2$ equals

$$
\frac{80}{3}
 +8\left[-\frac1{480}+
 \frac1{12}\int_{\mathbb R}x^4\beta(x)\,\mathrm dx
 -\frac14\left(\int_{\mathbb R}x^2\beta(x)\,\mathrm dx\right)^2\right]
=\frac{533}{20}
+\frac23\left[\int_{\mathbb R}x^4\beta(x)\,\mathrm dx
 -3\left(\int_{\mathbb R}x^2\beta(x)\,\mathrm dx\right)^2\right].
$$

The pole coefficient is $-2$ for all three choices of external columns. [Craig, Eqs. (137)–(140)](https://arxiv.org/html/2610.09093v1#A1.SS1) · [Gauge filter and Hessian](gauge_block.md#2-a-filter-which-preserves-the-transverse-mass-shell) · [Exact spin, color and sampling replay](quartic_ward.py)

## 9. Fifth field order on constant links and gluinos

For uniform link logarithms $a_\mu$ and uniform gluinos use the dressed variable $\chi'=(1-D/2)^{1/2}\chi$ of §1. Its kernel $D(1-D/2)^{-1}$ anticommutes with $\gamma_5$. Simultaneous coordinate inversion sends the constant field $a$ to $-a$ and conjugates the kernel by $\gamma_5$, so this kernel is odd in $a$. Its linear coefficient is $d(a)=\gamma^\mu\operatorname{ad}(a_\mu)$. Its cubic coefficient has the form

$$
d(f_3(a))+c\,d(a)^3
$$

for a homogeneous cubic adjoint-valued link field $f_3$ and a scalar $c$ fixed by the kernel. Both unshifted fermion samplers intertwine every single-axis reflection, with spin conjugation by $\gamma_5\gamma_\mu$ for reflection of axis $\mu$. To prove the formula, decompose the odd Clifford matrices into vectors and three-forms. For a vector component, $C\gamma_\mu$ is symmetric, so antisymmetry of the Majorana bilinear makes its color matrix skew. Each skew matrix on the three-dimensional Pauli color space is the adjoint action of a unique color vector.

For distinct $\mu,\nu,\rho$, $C\gamma_\mu\gamma_\nu\gamma_\rho$ is antisymmetric, so its color matrix is symmetric. Independent reflections force a cubic coefficient of this three-form to contain one copy each of $a_\mu,a_\nu,a_\rho$. Coordinate permutations make the resulting color trilinear map alternating. Its domain is the one-dimensional color volume representation, fixed by adjoint $SU(2)$. Its symmetric color-matrix value is consequently a scalar times the identity. Permuting axes relates the four triples with the Clifford orientation sign. The three-form coefficient of $d(a)^3$ spans this one-dimensional space. For $a_1=T_1,a_2=T_2,a_3=T_3$ the alternating matrix product evaluates to

$$
\operatorname{ad}T_1[\operatorname{ad}T_2,\operatorname{ad}T_3]
+\operatorname{ad}T_2[\operatorname{ad}T_3,\operatorname{ad}T_1]
+\operatorname{ad}T_3[\operatorname{ad}T_1,\operatorname{ad}T_2]
=-2\mathbf1_3 .
$$

Subtracting its unique multiple leaves only the vector components already identified with $d(f_3)$. Since $d^T C=Cd$, the continuum reduced gluino action in the variables

$$
a+f_3(a),\qquad [\mathbf1+c\,d(a)^2/2]\chi'
$$

has precisely the required cubic kernel coefficient. The reduced continuum gauge potential begins at degree four, so the cubic link change first affects it at degree six. In the original action the integrated reconstructed-curvature square is even on constant links by simultaneous inversion. The based-plaquette square starts at degree at least six since the plaquette starts quadratically and the zero-field convolution annihilates its constant quadratic coefficient. Thus the gauge action has no fifth-order term on constants. Its fourth-order term is the reduced commutator potential. This proves equality of the two constant-field actions through total field degree five after the indicated analytic changes of variables. Pull back the reduced continuum symmetry with the equation-of-motion addition in §2. The two cubic field redefinitions first change the cubic variation. In the dressed variables the reduced equation-of-motion addition is precisely the one used to prescribe the global quadratic jet in §3. Undoing that same dressing therefore gives the fifth-order constant-field Ward identity with the matched lower charges. [Constant-field action](constant_quartic.md) · [Inversion of the curvature term](plaquette_rotations.md#1-constant-links)

## 10. The fifth-order identity on a fixed periodic lattice

At each fixed $N$ there is a choice of cubic and quartic field variations $\delta_2,\delta_3$ with the prescribed $\delta_0,\delta_1$ such that the fourth-order identity and

$$
\boxed{\delta_0S_5+\delta_1S_4+\delta_2S_3+\delta_3S_2=0}
$$

hold for arbitrary fields. This choice of higher variations has a finite-volume proof.

In link logarithms choose the linear divergence-free gauge slice, with the divergence adjoint to the lattice gradient $q$. Apply a vertex gauge transformation equal to the identity at a fixed vertex to both the links and the site fermions of the slice. The gluino coordinate on the slice is the original gluino transported back by the inverse adjoint vertex transformation. This is an analytic coordinate chart near the vacuum. Its tangent map adds a based vertex gradient to a transverse link field. The gradient is an isomorphism from based vertex functions onto the longitudinal space, since subtracting the value at the base vertex makes any primitive unique. The finite-dimensional inverse function theorem gives the chart, also on Grassmann coefficients. Write $x$ for the constant modes on the slice, $y$ for the nonconstant transverse links and nonconstant gluinos, and $\omega$ for the based gauge coordinates near the identity. The action is independent of $\omega$. Translation invariance on the slice gives $\mathrm d_yS(x,0)=0$ at every constant field, since the nonconstant modes contain no translation-invariant covector. The free action is a nondegenerate quadratic form in $y$ alone.

In these coordinates the constant-mode output of the linear charge depends only on $x$. Indeed the free charge preserves momentum, kills pure-gauge input, and taking the transverse slice subtracts a gradient of zero mean. The quadratic charge's constant-mode output at $y=0$ is also independent of $\omega$. For this step take an arbitrary based infinitesimal gauge transformation. Its vector field in the chart has zero $x$ and $y$ components exactly. The linear part $Y_0$ of its commutator from §6 has zero constant-mode output on the free kernel $(x,0,\omega)$. To see this in the original field coordinates, a pure-gauge input produces zero gluino, including when the output momentum is zero. A constant input with nonzero parameter momentum produces only a longitudinal output by the polarized kinetic identity. At zero parameter momentum the commutator is zero by global color equivariance. A change of chart carries $Y_0$ by the tangent map because the commutator has zero field-independent term. In the new chart its $x$ component on the kernel is precisely the derivative of the quadratic charge's $x$ component along the constant part of the based gauge generator. The term in which that generator's linear part acts on the linear charge's $x$ output vanishes because this output depends only on $x$. The constant gauge-coordinate directions span all based variations, proving the assertion. At $\omega=0$ both projected lower jets agree with the matched jets on constants, since the original charges there are translation-invariant and preserve the constant slice.

Pull a fourth-order solution back to this chart, retaining its Taylor jets. Add to its cubic variation an $x$ component depending only on $x,\omega$, equal to the difference between the reduced cubic $x$ variation from §9 and its current cubic $x$ output evaluated at $y=0$. This preserves the fourth-order equation everywhere because $\mathrm d_x S_2=0$. At $y=0$ the action is its reduced action, all $y$ derivatives vanish, and the three relevant $x$ jets coincide with the reduced solution. The fifth residual therefore vanishes there for every $x,\omega$. Thus every monomial of the residual contains a $y$ variable. For its part of degree $j\ge1$ in $y$, Euler differentiation in $y$ reproduces it with factor $j$. Divide by $j$ and insert the inverse quadratic form on $y$ to write its negative as a variation of $S_2$. With the original Grassmann order this gives a quartic $\delta_3 y$. Pushing the jets back to the link and gluino coordinates proves the boxed identity. Averaging the higher variations over translations and global color rotations preserves both equations by linearity. Inverting the nonconstant kinetic form here introduces period-dependent constants. A volume-uniform estimate for this fifth-order extension, including its chosen cubic variation, remains open.

## 11. Norms of the cubic supersymmetry variation on the compact lattice

Take the fourth-order solution $\delta_2$ of §§5–7 and polarize its three inputs. The part of $\delta_2\chi$ with three link inputs has an absolutely summable kernel. In the twelve relative lattice coordinates $n$ its norm is bounded by $C(1+|n|)^{-13}$ independently of the period $N$. For the **entire** cubic variation one has

$$
\|\delta_2(u,v,w)\|_{\ell^2}
 \le C|\xi|\,\|u\|_{\ell^6}\|v\|_{\ell^6}\|w\|_{\ell^6},
$$

uniformly in $N$. Here $u,v,w$ are three ordered link or gluino inputs and $\xi$ is the constant supersymmetry parameter. The norms use site counting and the finite spin, color and link component norms. The estimate applies to coefficients before multiplication by formal Grassmann parameters.

**The three-link kernel.** In §7 the gluino equation in the three-gauge residual carries one factor of the radial momentum $t$, while the retained numerator starts at $t^2$. The gluino variation coefficient therefore has derivatives of total order $j$ bounded by $C_j t^{1-j}$. The angular partition, changes of equation frames, and permutations of identical legs preserve this bound. On a dyadic shell of radius $b$, fourteen summations by parts as in §7 give a kernel bound $C b^{13}(1+b|n|)^{-14}$. The innermost grid ball costs $C N^{-13}$, since the coefficient is zero at the origin. The sum over shells proves the stated decay. In twelve dimensions there are at most $C(1+r)^{11}$ displacements in a unit radial shell of radius $r$. The absolute kernel tail beyond $r$ is consequently bounded by $C/(1+r)$. The sum of the signed kernel is zero since the symbol has value zero at the common origin.

**The trilinear estimate.** Each component symbol $m$ from §7 is smooth off the common zero on the twelve-dimensional momentum torus, has assigned value zero there, and satisfies $|\partial^\alpha m(\theta)|\le C_\alpha|\theta|^{-|\alpha|}$ near zero. The three independent inputs each have four momenta. Their permutations with the output have invertible linear coordinate changes on this torus. The Euclidean Coifman–Meyer theorem with three input exponents $6$ and output exponent $2$ gives a norm bound from finitely many of these derivative constants for a multiplier on $\mathbb R^{12}$. The following restriction to finite grids keeps that bound uniform. [Euclidean multilinear multiplier theorem](https://arxiv.org/abs/1504.06916)

Use an auxiliary torus of period $2\pi$ with probability Haar measure. For real frequency $\kappa\in\mathbb R^{12}$ multiply $m(2\pi\kappa/N)$ by a smooth cutoff supported on $|\kappa|_\infty<7N/8$, equal to one through $3N/4$. Multiply also by a smooth function zero on $|\kappa|\le1/3$ and one on $|\kappa|\ge1$. The resulting smooth Euclidean symbol has Coifman–Meyer constants independent of $N$. On the outer part of its support, other copies of the common singularity have distance at least $N/8$. On the inner transition annulus $|\kappa|$ is bounded above and below. At integer frequencies through $3N/4$ it agrees exactly with the sampled symbol, including at zero.

Its restriction to integer frequencies gives the same $L^6,L^6,L^6\to L^2$ bound on the auxiliary torus. For a direct proof, take four trigonometric polynomials and multiply the first three by $\phi(\varepsilon x)$ and the dual fourth by $\phi(\varepsilon x)^3$ on $\mathbb R^4$, with $\phi$ a real nonzero Schwartz function of compact Fourier support. Apply the Euclidean bound to the resulting pairing. After multiplication by $\varepsilon^4$, nonmatching Fourier modes drop out for small $\varepsilon$. For a matching tuple, continuity of the symbol and dominated convergence in the rescaled Fourier variables give its value at the integer tuple times $\int_{\mathbb R^4}\phi^6$. The rescaled Hölder norms converge to the torus norms times the same factor in their product, by periodic averaging. Dividing gives the restriction claim.

To extend a grid input to that torus, take a smooth function supported on $(-3/4,3/4)^4$ whose integer translates sum to one. It is obtained by periodizing a nonnegative bump positive on the centered half-unit cube and dividing the original bump by that positive periodization. Multiply the periodically repeated grid Fourier coefficients by its value at the integer frequency divided by $N$. At grid points the trigonometric polynomial thus obtained agrees with the input. Its $L^6$ norm is at most a fixed multiple of the grid $L^6$ norm with probability counting. Indeed its interpolation kernel, including the inverse grid volume, is bounded by

$$
C\big(1+N\,\mathrm{dist}(x,2\pi j/N)\big)^{-6}
$$

for the sample at $j$, by Poisson summation of the smooth bump and its periodic tails. The sum over $j$ is bounded uniformly in $x$ and the integral over $x$ for a fixed $j$ is at most $C N^{-4}$. Weighted Hölder gives the claimed norm. The output on these extensions has frequencies through $9N/4$ in each coordinate. At most $6^4$ such frequencies belong to one grid residue. Parseval and Cauchy–Schwarz bound the grid $L^2$ norm of its samples by $6^2$ times its torus $L^2$ norm. At the samples the three sums over aliased input frequencies fold to the original trilinear operator by periodicity and the translate partition of unity. Combining the bounds proves the display. Returning to ordinary counting multiplies both sides by $N^2$.

**The massless gauge average.** Let $A$ be the principal link logarithms in the coordinate-ordered tree frame based at the observation site $x$, with the torus coordinate cut in each axis opposite $x$. The logarithms and $\delta_2$ use cell units. Write $\mathbb P_r$ for the original massless gauge probability weighted by $s^{-r}/\mathbb E_{g,0}s^{-r}$, where $s$ is the least singular value of the invertible reconstructed Dirac operator in cell units. At $r=0$ this is the original gauge law. For $g^2=K/\log N$, $N\in3\mathbb N$ sufficiently large, $0\le r\le2$, and $\tau>0$,

$$
\mathbb P_r\left\{\left|(\delta_2\chi)_{AAA}(x)\right|>\tau|\xi|\right\}
\le\min(1,C_Kg^2/\tau^2),\qquad
\left(\mathbb E_r\left|(\delta_2\chi)_{AAA}(x)\right|^2\right)^{1/2}
\le C_K|\xi|\,g\sqrt{1+|\log g|}.
$$

This is the three-link Taylor coefficient evaluated on the fluctuating links in the indicated frame. For a link at displacement of length at most $j<N/4$, reordering the path from $x$ after appending its last edge costs at most $C(1+j)$ transported plaquettes. This also holds for negative coordinate runs by using the inverse plaquettes and canceling backtracking. Each specified plaquette has mean squared distance to one at most $C_Kg^2$ uniformly in $r$, by translation invariance and coercivity under the normalized weight. Minkowski therefore bounds the root mean squared link distance by $C_K(1+j)g$. The principal logarithm has norm at most $\pi$ and at most $\pi/2$ times this unitary distance, since $2\sin(\theta/2)\ge2\theta/\pi$ for $0\le\theta\le\pi$. Use these two bounds on two factors by Cauchy–Schwarz and the uniform bound on the third. For $1\le L<N/4$ the expected norm of the sum over displacements through $L$ is at most

$$
C_K|\xi|\sum_{\substack{0\le j\le L\\\mathrm{integer\ displacement\ shells}}}
\frac{(1+j)^2g^2}{(1+j)^2}
\le C'_K|\xi|g^2(1+L).
$$

The complementary norm is bounded deterministically by $C|\xi|/(1+L)$, including all periodic cuts. Choose $L=\lceil 2C/\tau\rceil$. Above the uniform bound on the whole coefficient the probability vanishes. Below that bound Markov on the truncated sum gives $C'_K g^2/\tau^2$ whenever $L<N/4$. For smaller thresholds the probability bound is one since $N^{-1}/g\to0$. Integration against $2\tau\,\mathrm d\tau$ up to the uniform bound gives the second estimate. Integration against $\mathrm d\tau$ also gives $\mathbb E_r|(\delta_2\chi)_{AAA}(x)|\le C_K|\xi|g$. The root frame may be chosen separately at each observation point. This bound concerns one homogeneous part of the classical transformation. The quantum Ward insertion also contains its pairing with the action derivative and the fermion measure variation. [Plaquette mean under the inverse-gluino weight](supercurrent_link_variation.md#3-the-collar-under-the-same-gluino-integral) · [Tree path estimate](site_mass_contact.md#2-a-comparison-of-the-high-matrix-with-the-free-covariance)

**A quantum equation-of-motion insertion.** At this site let $v$ be the three-link gluino variation just estimated, in one spinor component of the parameter, extended by zero at other sites. Let $u$ be a possibly link-dependent site test of norm at most one, in the same frames, with support at physical distance at least $d$ from $x$. Use a gauge-covariant test when pairing gauge-invariant observables. For the original sampled gluino $B\lambda$ and its Majorana pairing $C$, the ordered, cell-unit correlation obeys

$$
\begin{aligned}
\big\langle v^T C D(B\lambda)\,(B\lambda)^T C u\big\rangle_{g,0}
  &=\mathbb E_{g,0}\big[v^T C(1-D/2)u\big],\\
\big|\big\langle v^T C D(B\lambda)\,(B\lambda)^T C u\big\rangle_{g,0}\big|
  &\le C_K|\xi|\,g\,e^{-\kappa d/a}
\end{aligned}
$$

for a regulator constant $\kappa>0$. Indeed the ordered sampled covariance at invertible links is $(D^{-1}-1/2)C^{-1}$. Multiplication on the left by $D$ before gauge integration gives the first line. When the massless weight vanishes, every nonempty adjoint kernel has complex dimension at least four by quaternionic pairing and index $4q$ in charge $q$. Two gluino fields cannot saturate it, so both unnormalized sides vanish there. The Fourier-independent exponential localization of $D$ in cell units bounds the row from $x$ to the test support by $C e^{-\kappa d/a}$, after summing the squared kernel tail and reducing the exponent. For $d=0$ use $(1-D/2)^\dagger(1-D/2)=1-D^\dagger D/4\le1$. The first-moment bound above completes the estimate. The factor $1/2$ is essential for two sampled fields. This identity tests the equation with the specified cubic gluino variation. Interacting supersymmetry also requires the link-action and measure variations jointly. [Original Berezin source contact](fermion_refinement.md#3-exact-factorization-with-the-coarse-gluino) · [Uniform site locality](blocked_gluino.md)

In the finite site BV formalism the corresponding antifield term is $\langle\chi^*,v\rangle$, where $\chi^*$ is dual to the site gluino. Its BV Laplacian for the Haar, gapped weight and flat site Berezin density is zero because $v$ and the base density factor are independent of $\chi$. The exact contact identity has an extension to any odd number of ordered spectators $L_i=(B\lambda)^T C u_i$ with commuting test columns. For $k\ge1$ it reads

$$
\left\langle v^T C D(B\lambda)\, L_1\cdots L_{2k-1}\right\rangle_{g,0}
=\sum_{\substack{i=1,\ldots,2k-1\\\mathrm{ordered\ spectator\ insertions}}}
(-1)^{i-1}
\left\langle v^T C(1-D/2)u_i\,
       L_1\cdots \widehat L_i\cdots L_{2k-1}\right\rangle_{g,0}.
$$

The hat omits the indicated spectator and keeps the remaining order. For any invertible antisymmetric site kinetic matrix $CD$, Wick expansion along the first row gives this formula with the sampled contact. After multiplying by the site Pfaffian, each side is a polynomial in entries of $CD$ by the finite Grassmann source formula, also when an explicit $D$ occurs in the first row. Invertible antisymmetric matrices are dense in the full even-dimensional antisymmetric matrix space. The polynomial equality therefore holds at the kinetic matrix of every sector, including when the spectators saturate its kernel. The gapped weight, the test rows, and the links may be held fixed in this algebraic identity before integration. In the rank-four test on eight site components the second spectator contracts with coefficient $4/17$ and the remaining four give $-1/68$. The ordered six-field integral is $-(4/17)(-1/68)=1/289$ directly on the kernel. For $k>1$ the bounds on the remaining physical gluino insertions enter any estimate of its size. [Exact bordered Pfaffian](fermion_refinement.py)
