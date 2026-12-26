# Physical first variations at odd parity

Use the [same pinned input](README.md#provenance) as the other proofs.
This section assumes the charged calibration and its four-sign transfer
on the existing **untwisted** fit, including their November hypotheses.
The inequalities [C5](cuts.md) and [F1](folds.md) do not need that fit.

## 1. Three derivatives of a scalar response

Fix the physical side $d=3^i$ and one of the allowed common displaced
targets. Use depth $j$, $a=a_0 L^{-j}$ and $N=d/a$, with $a_0=1/n_0$,
$n_0=32\cdot3^{j_0}$ and $L$ the original power of three. Take
$\beta_*=\beta_j(0)-2\kappa_{\rm collar}$ from
[trajectory (8)](../../overlap_adjoint_20261205/overlap_occupied_trajectory_dec24.md)
with the four-sign character of
[AP target](../../overlap_adjoint_20261205/overlap_ap_target_dec25.md).
All numbers are evaluated at this depth and period.
For $h=1$ put
$$
 R_B(\beta,m)=\frac{Z_{B,m}(\beta)}{Z_{0,m}(\beta)},\qquad
 X_B=\frac{[m]Z_{B,m}(\beta_*)}{Z_{0,0}(\beta_*)}.
$$
Only the denominator in the untwisted sector is used. Both partition
functions are finite polynomials in bare mass with entire gauge
coefficients. At the origin $\partial_\beta R_B=0$ for **every**
real coupling since the numerator vanishes identically there.
Consequently the exact tangent along any differentiable common path is
$m'(0)X_B$, including paths with a first-order shift in the coupling.
The gauge insertion with the corrected fundamental trace has zero
vacuum factor at that order. This cancellation need not hold in a
general sourced numerator.

Use the simultaneous two-kinetic fit of
[refit (1)–(4)](../../overlap_adjoint_20261205/overlap_charged_refit_dec25.md)
and the physical comparison of
[calibration (4)–(5)](../../overlap_adjoint_20261205/overlap_charged_calibration_dec25.md)
with [AP regulator §5](../../overlap_adjoint_20261205/overlap_spin_regulator_dec25.md)
and [AP Ward review](../../overlap_adjoint_20261205/overlap_ap_ward_dec25.md).
Use the prescribed local separated weight, fixed before varying the
target, and retain the four centered differences. For the axis versions
take the indicated two lifted distances after the slope threshold of
[axis §§4–5](../../overlap_adjoint_20261205/overlap_spin_axis_dec25.md).
Each allowed reading has its own determinant and slope. No equality
of slopes is assumed.

Write $u$ for the physical parameter, $\lambda(u),z(u)$ for the
target and wave refits (even and vanishing at zero). Keep
$$
 \beta=\beta_j(\lambda(u))-2\kappa_{\rm collar},\qquad
 m=b_j(\lambda(u))u,\qquad b_j=b_j(0)=a_0 L^{-4j}c_{j,0}>0 .
$$
Here $c_{j,0}$ is the inverse transfer on the signed scalar direction
in [scalar (1)–(4)](../../overlap_adjoint_20261205/overlap_charged_scalar_dec25.md).
Write $F(u)=\mu_0(u)/a_0$ for the complete signed local coefficient
on the AP sixteen-mode average, and $H(u)=\mathfrak m(u)/a$ for the
measured Ward mass. The comparison variable $2F$ keeps the half-overlap
factor. With $P=s_2\tau_1-s_1\tau_2$, $\delta=c_1\tau_2-c_2\tau_1$
in the original local reading, put $\kappa_W=\partial_mP/\delta$
at $(\beta_*,0)$. The pins give $F'(0)\in[3/4,5/4]$ and
$H'(0)=b_j\kappa_W/a\ne0$ at the selected target. In particular the
variation of $\beta$ in the derivative of $P$ costs zero because
$P(\beta,0)=0$. The derivative $\partial_m P$ uses the full two-row
cofactors before differentiation, including the originally singular fields.

By the inverse function theorem at each cutoff we get
$$
 \boxed{\displaystyle
 R_{B,u}'=b_j X_B,\qquad
 R_{B,2F}'=\frac{b_j}{2F'(0)}X_B,\qquad
 R_{B,H}'=\frac{a}{\kappa_W}X_B.}                                  \tag{M1}
$$
Here and below primes on the response are at zero. The third identity
also holds with an arbitrary differentiable kinetic continuation having
nonzero bare mass velocity. For the first two, the actual positive
power estimate of [charged powers (3)](../../overlap_adjoint_20261205/overlap_charged_powers_dec25.md)
gives, for every $\varepsilon>0$ and sufficiently fine cutoff,
$$
  0<c_\varepsilon a^{1+\varepsilon} X_B\le R_{B,2F}'
       \le C_\varepsilon a^{1-\varepsilon} X_B
       \le C_\varepsilon a^{1-\varepsilon}e^{K N^3}.               \tag{M2}
$$
The last step is (C5) and strict positivity uses [anchors (2)](../anchors.md).
The same power bounds hold for $R_{B,u}'$. They make the loss from
confusing the physical scalar derivative with the bare coefficient
quantitative. In particular $R_{B,2F}'/X_B\to0$. A bounded bare $X_B$
would force zero scalar response. No sign or uniform inverse bound on
$\kappa_W$ follows. For the measured derivative the corresponding
unconditional product bound on this fit is
$0<\kappa_W R_{B,H}'=a X_B\le a e^{K N^3}$.

The local zero-mass numerator with $L_x=\lambda^T C\Pi_x\lambda/2$
is (18) of [sources](../sources.md). Multiplication by the bare
velocity $v$ in any of the three coordinates of (M1) gives for a
physical profile $\varphi$, without any limit,
$$
 \frac{v}{Z_{0,0}}\int d\mu_B\int d\lambda\,
  e^{\lambda^T CD\lambda/2}\sum_x\varphi(ax)L_x
       =R'_{B,\mathrm{coordinate}}\frac{a^4}{d^4}
                                  \sum_x\varphi(ax).               \tag{M3}
$$
This resolves the uniform insertion into site contributions. The
local mass derivative uses $C(1-D)$ with the site selector and has
the same two-slot vacuum contraction because $DP_0=0$. We have not
identified a nonconstant profile with a new spatially varying kinetic fit.
At fixed $d$ the multiplier of the derivative has the Riemann limit
$d^{-4}\int\varphi$. Replacing it inside (M3) with an **absolute** error
tending to zero would also require control of the derivative.

On the selected positive paths one can use (F1) for each sufficiently
small fixed positive $u$. Indeed $b_j(\lambda(u))$ has a polynomial
lower bound directly from the inverse factors. On the real shifted
massless history $L^3 M_s$ on the signed scalar direction has
eigenvalue in $[3/4,5/4]$ by scalar §1 and the common inverse
estimate of [refit §1](../../overlap_adjoint_20261205/overlap_charged_refit_dec25.md).
Thus $b_j(\lambda(u))\ge a_0 L^{-j}(4/5)^j$.
The refit stays in the common real displacement disk and trajectory
(4)–(9) gives $\beta=O(\log N)$ at fixed $d$. Compare at that same
positive-mass $\beta$ on *both* sides. A real small fixed $2F>0$
can equivalently be used via the uniform local inverse of refit (4).
For the measured mass $H$ the inverse radius can depend on the cutoff.
Taking a small fixed $H$ along all depths is not justified.

## 2. What remains in the lower bound

For $0<v\le1$ define $\mathcal L_{B,v}$ by
$$
 \mathcal L_{B,v}=\frac{[m^h] Z_{B,m}}{Z^\natural_{B,v}} .
$$
Both factors use $\beta_*$, with $v$ an auxiliary bare mass.
Under the actual probability at $v$ it is the expectation of
$$
 \mathbf 1_{\{q=2h\}}
 \prod_{r>2h}
   \left(\frac{s_r^2}{s_r^2+v^2(1-s_r^2)}\right)^{1/4} ,           \tag{M4}
$$
where $s_r$ are the increasing singular values of $D$ with complex
multiplicity and $q$ is its nullity. This follows before integration
from [anchors](../anchors.md). Hence at zero the exact coefficient
log ratio is the adjusted log ratio at $v$, plus
$\log\mathcal L_{B,v}-\log\mathcal L_{0,v}$. For example, at
$v=N^{-2}$ a lower bound $\mathcal L_{B,v}\ge e^{-K N^{10/3}(\log N)^{5/3}}$
would transfer the lower result of (F1) to the first odd coefficient.
Only the numerator needs this bound. The untwisted loss enters with
a favorable sign. This is a sufficient estimate, not a necessity
for D11. For a finite nonzero relative scalar response one would
need much more, including control of the cancellation with $\log b_j$
and the lattice-dependent $F'(0)$ in (M1).

There is a genuine obstruction to replacing this expectation by a
positive pointwise floor. Keep just the single magnetic bit $b_{12}=1$
and choose the integral curvature matrix in
[anchors §2](../anchors.md) with $M_{12}=1$, $M_{34}=2$, all other
entries zero. For an odd example use $M_{34}=3$ with the additional
bit $b_{34}=1$. For $k=M_{34}=2,3$ these smooth unit-torus reference
links have $q=2k$ for sufficiently large even $N$. Here is a proof
of the exact multiplicity, beyond a congruence.

The two charged continuum blocks have $k$ zero modes apiece by the
same curvature square and line index calculation in anchors §2.
All have one common chirality and the neutral AP line has none.
Compactness there gives $\sigma_{2k+1}\ge c/N$, since the continuum
kernel has dimension $2k$. Conversely the sampled smooth continuum
kernel has Gram matrix tending to identity, and the Taylor estimate
there gives $\|D J_N f\|\le K N^{-2}\|f\|$ uniformly on that finite
space. Project onto the first $2k$ singular slots. The norm of the
discarded component of any such sample is $O(N^{-1})$ by the gap.
Thus the projection is an isomorphism onto this spectral subspace.
It commutes with chirality by the overlap circle and
$\Gamma D\Gamma=D^\dagger$. The entire subspace therefore has one
chirality. It reduces $D$ by normality, so $D$ restricted there is
self-adjoint. Its only real possibilities are zero and one, and one
is excluded by the $O(N^{-2})$ estimate on the first $2k$ values.
Thus all $2k$ are exactly zero. The gap and common chirality persist
on an open link neighborhood by spectral continuity and integer
chiral multiplicity. The corrected faces are strictly inside the
original collar there after shrinking this neighborhood.

Both examples therefore have **positive massive probability** on
which the integrand of (M4) is exactly zero, for every $v>0$.
They also have higher saturated coefficients in the undivided
polynomial. This defeats an all-field lower comparison even after
removing the forced slots. It gives no probability estimate uniform
in the cutoff for these open sets. The unit torus here is only a
construction of links on a fixed grid. No change to the observation
period, coupling, or mass through a volume limit is involved.
