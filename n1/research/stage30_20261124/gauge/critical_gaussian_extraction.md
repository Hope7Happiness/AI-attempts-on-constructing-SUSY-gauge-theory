# Exact critical Gaussian extraction and the remaining one-scale cluster estimate

**24 November 2026. Proven extraction and a precise unresolved closure step.**

This note continues the C11 attack after the actual-domain
[Poincare theorem](actual_fiber_poincare.md) and
[simultaneous bad-link estimate](joint_bad_link_tail.md).
It addresses the specific obstruction identified in C10: the native
massless Gaussian cannot be declared a small activity relative to the
contact Gaussian.

The extraction below keeps that entire non-small quadratic factor
exactly. It uses an inverse of the constrained gauge Hessian and of
the already gapped fine Dirac lift. It never uses an inverse of a
massless physical retained Dirac matrix.

## 1. A nonlinear gauge saddle for every small prescribed coarse field

Retain the free logarithms \(u\) and prescribed last-link logarithms
\(v\) from the Poincare note. At the flat field the constrained gauge
Hessian, denoted here by \(H_0\), has a positive lower bound \(c_0\)
and an exponentially summable kernel. Its inverse has an
exponentially summable kernel as well. To verify the latter assertion,
multiply edge entries by an exponential of distance from one fixed
edge. The resulting change in \(H_0\) has norm at most
\[
\sup_e\sum_f
\|H_0(e,f)\|(e^{\alpha\operatorname{dist}(e,f)}-1),
\]
which tends to zero as \(\alpha\downarrow0\) by the exponential
row bound. Choose it below \(c_0/2\) and use the resolvent identity.
This gives an inverse bound \(2/c_0\) after conjugation and hence
pointwise exponential decay. Summing the decay over the decorated
four-dimensional lattice gives a finite row-sum bound \(B\).
All constants are independent of periods.

Write the exact free-coordinate stationarity equation as

$$
H_0u+\{\nabla_uS_g(u,v)-H_0u\}=0.                         \tag{1}
$$

The map

$$
u\longmapsto
-H_0^{-1}\{\nabla_uS_g(u,v)-H_0u\}                        \tag{2}
$$

is a contraction in the supremum norm on
\[
\sup_e|u_e|\le 2BM_2 b_*
\]
if
\[
BM_3(2BM_2+1)b_*\le\frac12.
\]
Indeed its value at zero has supremum at most \(BM_2b_*\),
and its derivative has norm at most the left-hand side.
This uses the rooted Hessian and third-derivative bounds of the
preceding note, not an extensive Euclidean norm.

Thus there is a unique solution \(u_*(v)\) in that ball, with

$$
\sup_e|u_{*,e}(v)|\le2BM_2b_* .                           \tag{3}
$$

Decrease \(b_*\) once so
\[
B_vb_*+2B_3BM_2b_*<\delta/2.
\]
Every plaquette at \(u_*(v)\) then has a strict admissibility margin.
The strict convexity of the gauge action on the common chart makes
this point the unique global minimum on the entire admissible
fiber. No boundary saddle can have a smaller action.

The Hessian at this saddle,
\[
H_*(v)=\operatorname{Hess}_uS_g(u_*(v),v),
\]
has lower bound \(c_0/2\), a uniformly exponentially summable kernel,
and a uniformly exponentially summable inverse. The proof is the
same conjugation argument as above. Differentiation of (1) gives

$$
\partial_vu_*(v)
=-H_*(v)^{-1}\partial_v\nabla_uS_g(u_*(v),v).
\tag{4}
$$

Both factors have exponentially summable kernels, so the saddle
responds quasilocally to a changed coarse link. The local real
analytic reconstruction and the uniform contraction also give
analytic dependence in a fixed small complex neighborhood.
This statement concerns the common small-coarse-field chart, not
arbitrary coarse fields.

## 2. The exact transformed integral

Make the full change of variables

$$
u=u_*(v)+gz.                                               \tag{5}
$$

Every free coordinate remains integrated. Let \(\nu_*(v)\) be the
centered real Gaussian with covariance \(H_*(v)^{-1}\).
Its gap and exponential kernel bounds are uniform in the periods.

Let \(Q(u;\chi,\eta)\) denote the exact even quadratic exponent in
the retained Majorana variables \(\chi\) and the specified external
fine-source variables \(\eta\): it includes \(\chi^TCD(u)\chi/2\),
the gapped fine source covariance, and all retained/fine mixed
terms, with the signs and normalizations of
[physical_gluino_block.md, Section 1](../../../physical_gluino_block.md).
Set \(Q_*=Q(u_*(v);\chi,\eta)\).
This notation collects an already specified full quadratic form;
it introduces no new physical field or Gaussian approximation.

Define the exact scalar remainders

$$
\begin{aligned}
R_g(z)&=
\frac{S_g(u_*+gz,v)-S_g(u_*,v)}{g^2}
-\frac12(z,H_*z),\\
R_f(z)&=\log\mathcal W(L_f(u_*+gz,v))
        -\log\mathcal W(L_f(u_*,v)),\\
R_H(z)&=\sum_e[\log J(u_{*,e}+gz_e)-\log J(u_{*,e})].
\end{aligned}                                               \tag{6}
$$

Let \(\mathbf1_{\mathrm{ad}}\) mean the complete original admissibility
indicator evaluated at (5). The exact lifted coarse source density,
divided only by its scalar value at \(\chi=\eta=0\), is

$$
\boxed{
\frac{Z(v,\chi,\eta)}{Z(v,0,0)}
=
e^{-Q_*}
\frac{
\displaystyle\int\mathrm d\nu_*(v)(z)\,
\mathbf1_{\mathrm{ad}}\,
e^{-R_g+R_f+R_H}\,
e^{-[Q(u_*+gz;\chi,\eta)-Q_*]}
}{
\displaystyle\int\mathrm d\nu_*(v)(z)\,
\mathbf1_{\mathrm{ad}}\,
e^{-R_g+R_f+R_H}
}.
}
\tag{7}
$$

The classical action, the value of the gapped heat factor and Haar
Jacobian at the saddle, the real Jacobian \(g^{720V_c}\), and the
Gaussian determinant cancel between the numerator and denominator.
Before cancellation their product is exactly
\[
\frac{(16\pi^2)^{-240V_c}}{\operatorname{Pf}(2C)}
e^{-S_g(u_*,v)/g^2}\mathcal W(L_f(u_*,v))
\left(\prod_eJ(u_{*,e})\right)
g^{720V_c}(2\pi)^{360V_c}\det(H_*)^{-1/2},
\]
The normalized Haar density at a logarithm is
\((16\pi^2)^{-1}J(u_e)\), and there are \(240V_c\) free
group coordinates. Thus this expression includes the original
Haar and Berezin normalizations.

Equation (7) is an identity in the complete exterior algebra.
In particular \(e^{-Q_*}\) has scalar term one and an exact
finite polynomial inverse even if the physical Dirac matrix in
its retained block has a kernel. No physical Pfaffian denominator
occurs. The original zero-mode saturation is recovered when the
retained variables are finally integrated.

## 3. Explicit small-field estimates before integration

For \(0<g\le1\), use the good region
\[
\sup_e|z_e|\le g^{-1/8}.
\]
Choose \(g\) small enough that \(g^{7/8}\) fits inside the
strict saddle admissibility margin. This region is then wholly
contained in the actual integration domain.

Taylor's formula for the gauge action gives the exact rooted
remainder decomposition

$$
R_g(z)=
\sum_e
\frac g2\int_0^1(1-t)^2
\sum_{f,h}
\partial_e\partial_f\partial_h
S_g(u_*+tgz,v)[z_e,z_f,z_h]\,\mathrm dt .
\tag{8}
$$

The rooted third-derivative bound therefore gives, for each
displayed root \(e\),

$$
|\text{the rooted term in (8)}|
\le\frac{M_3}{6}g^{5/8}.                                  \tag{9}
$$

The heat logarithm and Haar differences have corresponding
rooted bounds

$$
|\text{rooted heat difference}|\le A_1g^{7/8},
\qquad
|\text{rooted Haar difference}|
\le H_1(K\delta+g^{7/8})g^{7/8}.
\tag{10}
$$

All link degrees are retained in the integral remainders.

For the retained Dirac matrix, the exact fundamental theorem of
calculus and the two-ended derivative bound give

$$
D(u_*+gz)-D(u_*)
=g\int_0^1\sum_e z_e\,\partial_eD(u_*+tgz)\,\mathrm dt.
\tag{11}
$$

Consequently, for any exponent \(0<\beta'<\beta\),

$$
\sup_x\sum_y e^{\beta'\operatorname{dist}(x,y)}
\|[D(u_*+gz)-D(u_*)]_{xy}\|
\le C_{\beta'}g^{7/8}.                                   \tag{12}
$$

The proof sums the two decays in (25) of the Poincare note and
uses
\(\operatorname{dist}(x,y)\le
\operatorname{dist}(x,e)+\operatorname{dist}(e,y)\).
The same resolvent differentiation controls the mixed fine-source
mean and the gapped fine-source covariance. Every fixed family
of localized fine test rows carries its stated row-norm cost.

Equation (12) is a local two-row coefficient estimate. The exponential
of this difference retains every Grassmann degree. It does not,
by itself, give the required support-sensitive activity estimate
after gauge integration. In particular a bound on the full
exterior norm by \(\exp[Cg^{7/8}V_c]\) would still be an
extensive bound, not the C11 theorem.

## 4. The exact missing estimate

To close C11 by this route, the quotient in (7), after extracting
its extensive scalar part, must have a connected activity
representation satisfying

$$
\sup_x\sum_{X\ni x}e^{a|X|}
\|K_X\|_{2,\rho}
\le C g^\sigma
\quad\text{with }a>0,\ \sigma>0,
\tag{13}
$$

uniformly in volume and in the scale index of the actual blocking
trajectory. Each \(K_X\) must contain the complete dependence on its
gauge arguments, retained fermions, and external sources.
The full non-small quadratic \(e^{-Q_*}\) remains outside (13).

Three concrete missing steps prevent declaring (13) proved:

1. **Connected Gaussian integration.** The covariance of \(\nu_*\)
   is exponentially local, but it is not a product measure.
   Multiplying the small rooted estimates (9)--(12) does not
   factor disconnected regions. A convergent forest/cluster
   expansion with all-degree exterior coefficients must control
   the actual correlated integral and its scalar denominator.

2. **Support and hard boundaries.** The gapped Dirac resolvent
   depends on distant gauge arguments. A ball-by-ball telescoping
   of its exponential spatial decay controls diameter, whereas
   (13) weights the number of sites. In four dimensions a ball
   of radius \(R\) has order \(R^4\) sites, so those estimates
   are not interchangeable. A genuinely connected all-order
   path representation, with its complete gauge support, is
   needed. A smooth field cutoff also produces derivative
   terms in the forest formula; the exact hard admissibility
   indicators require controlled restoration on every
   interpolated covariance, not only under the final law.
   The simultaneous bad-link estimate is a useful input,
   but it is not that restoration theorem.

3. **Actual scale dependence.** The saddle and covariance above
   concern the original native one-step action. Replacing the
   exact action after a block by that original action would
   drop generated interactions. The actual thin-edge blocking
   also produces a [growing transverse free covariance](../perturbative/thin_edge_covariance.md)
   under repeated composition. Thus scale-independent initial
   Gaussian hypotheses cannot be inferred by relabeling the
   lattice spacing. A stable running gauge reference is
   a separate condition that must be proved.

## 5. Why the available general results do not automatically close the gap

[Brydges and Slade, arXiv:1403.7244](https://arxiv.org/abs/1403.7244)
develop Gaussian integration estimates in normed boson/fermion
algebras. Their covariance and regulator-norm hypotheses are useful
for formulating (13); the theorem is not a compact gauge-fiber
integration result with this hard plaquette domain.

[Abdesselam and Rivasseau, hep-th/9605094](https://arxiv.org/abs/hep-th/9605094)
give an explicit large/small-field multiscale cluster construction.
It identifies the necessary interpolation and polymer estimates.
Its proved model is different, and its large-field bounds cannot
be imported without verifying the actual gauge/heat/source inputs.

These references supply methods, not the missing application.
The precise achievement here is the nonlinear, volume-uniform
saddle and the exact complete critical-Gaussian extraction (7),
with the preintegration bounds (9)--(12).
The full C11 acceptance statement remains open.
