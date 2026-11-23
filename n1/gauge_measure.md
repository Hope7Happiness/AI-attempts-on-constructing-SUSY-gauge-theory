# The adjoint measure and the gauge BV equation

Fix a finite four-dimensional periodic lattice, gauge group $SU(2)$ and periodic adjoint fermions. For the compact $SU(2)$ target impose $\|1-U(p)\|<\varepsilon/2$ on each fundamental plaquette $p$, with $\varepsilon>0$ below $1/30$ and below the reconstruction threshold when using the cell block. Since the adjoint occurs in $U\otimes\bar U$, this implies $\|1-\operatorname{Ad}U(p)\|<\varepsilon$ in color operator norm. The measure calculation also holds on the larger adjoint domain. Its extra flat flux sectors have positive weight. [Fundamental plaquettes](center_plaquettes.md)

In Craig's lattice units, with Wilson operator $D_W$ and Euclidean chirality matrix $\gamma_5$, the Hermitian Wilson operator is $H=\gamma_5(D_W-1)$. The Hernández–Jansen–Lüscher bound at Wilson mass one gives

$$
H^2\ge (1-30\varepsilon)\mathbf1,\qquad
D=1+\gamma_5 H(H^2)^{-1/2},\qquad
\widehat P_-=\frac{1-\gamma_5(1-D)}2=\frac{1+\operatorname{sign}H}2 .
$$

Their locality theorem gives exponential decay of the overlap kernel, with a volume-independent decay rate at fixed $\varepsilon$. Smoothness in the links follows from gapped spectral calculus. [Hernández, Jansen and Lüscher, Eqs. (2.12), (2.15)–(2.16)](https://arxiv.org/abs/hep-lat/9808010) · [Craig, Eqs. (2)–(8)](https://arxiv.org/html/2610.09093v1#S1.SS1)

## 1. Craig's finite comparison

Let $P_s$ be a smooth family of orthogonal projectors on a fixed finite-dimensional Hermitian space, where $0\le s\le1$ and the other variables are the links. The reference antifermion projector is fixed. Write $\mathrm d_{\rm tot}$ for differentiation in all variables. In a local orthonormal column frame $v$ for $\operatorname{im}P_s$, $P_s=vv^\dagger$. Kato transport solves $\dot Q=[\dot P,P]Q$, $Q(0)=1$. A transported vector $v z$ obeys $\dot z=-v^\dagger\dot v\,z$. Thus the determinant connection form is $\operatorname{tr}(v^\dagger\mathrm d_{\rm tot}v)$. Its curvature is

$$
\mathrm d_{\rm tot}\operatorname{tr}(v^\dagger\mathrm d_{\rm tot}v)
=\operatorname{Tr}(P_s\,\mathrm d_{\rm tot}P_s\wedge\mathrm d_{\rm tot}P_s)
=-\mathrm i\Omega_{\rm tot}.
$$

Here the lower-case trace is on frame labels and the upper-case trace is on the full spinor space. The first equality follows by inserting $1-P_s$ between $\mathrm d_{\rm tot}v^\dagger$ and $\mathrm d_{\rm tot}v$ inside the trace. The discarded term is a trace of a commutator. Differentiating $P_s^2=P_s$ makes $\mathrm d_{\rm tot}P_s$ off diagonal in the splitting by $P_s$. The trace of its third exterior power vanishes, so $\mathrm d_{\rm tot}\Omega_{\rm tot}=0$.

Let $\Omega_s$ be the restriction to fixed $s$, and $b=\int_0^1\iota_{\partial_s}\Omega_{\rm tot}\,\mathrm ds$ the comparison one-form. For any closed admissible curve $\gamma$, let $\mathcal T_s[\gamma]$ be the determinant of Kato return on $\operatorname{im}P_s$. Integration of the closure equation and Stokes' theorem on the oriented cylinder give

$$
\mathrm db=\Omega_1-\Omega_0,\qquad
\frac{\mathcal T_1[\gamma]}{\mathcal T_0[\gamma]}
=\exp\!\left(\mathrm i\int_{[0,1]\times\gamma}\Omega_{\rm tot}\right)
=\exp\!\left(\mathrm i\oint_\gamma b\right).
$$

The determinant line on the cylinder admits a frame since the cylinder retracts to a circle. This proves the phase identity even for a noncontractible $\gamma$. For Craig's steps $B_n$, oriented from the finer to the coarser projector, multiplication gives the original return phase divided by the final fine return phase at every finite depth. Craig's complex $SU(5)$ case additionally requires convergence with uniform locality bounds and a fine return phase tending to one. Those estimates are external to this calculation. [Craig, Lemma 5.1 and Eqs. (74)–(75)](https://arxiv.org/html/2610.09093v1#S5)

For an exact sign check take the parameter base to be the circle $0\le t\le2\pi$ and the interpolation interval $0\le s\le\pi/3$. On the cylinder choose the unit column $v=(\cos(s/2),e^{\mathrm it}\sin(s/2))^T$. Then

$$
v^\dagger\partial_t v=\mathrm i\sin^2(s/2),\qquad
\Omega_{st}=-\tfrac12\sin s,\qquad
\frac{\mathcal T_{\pi/3}}{\mathcal T_0}
=\exp(-\mathrm i\pi/2)=-\mathrm i .
$$

Pairing this family with its complex conjugate gives return eigenvalues $-\mathrm i,+\mathrm i$ and determinant one. [Exact calculation](measure_transport.py)

## 2. Every adjoint return phase

In Suzuki's Euclidean conventions the charge conjugation matrix $C$ is unitary, $C^T=-C$, and $C\gamma_\mu C^{-1}=-\gamma_\mu^T$. The antiunitary $Jv=(C\gamma_5)^{-1}\bar v$ has $J^2=-1$ and commutes with every Euclidean $\gamma_\mu$. Use a real adjoint color basis. Covariant shifts are real on position and color, hence

$$
[J,H]=[J,\widehat P_-]=[J,P_+]=0,\qquad P_+=(1+\gamma_5)/2 .
$$

Along any admissible path the Kato equation then gives $JQ_t=Q_tJ$ by uniqueness. For a closed path, a return eigenvector of eigenvalue $\lambda$ is paired by $J$ with one of eigenvalue $\bar\lambda$. At $\lambda=\pm1$ the eigenspace has even complex dimension, since $J^2=-1$. Each pair contributes $\lambda\bar\lambda=1$. This proves $\mathcal T[\gamma]=1$ on **every** closed admissible curve. A finite site gauge transformation commutes with $J$ as well. If a path ends at a gauge transform of its starting point, composition with the inverse gauge transform gives the same pairing on the return space and on the fixed reference space.

In a local frame of orthonormal pairs $(v,Jv)$, the two contributions to the connection are $(v,\mathrm dv)+(Jv,J\,\mathrm dv)=\mathrm d(v,v)=0$. Frame changes are unitary symplectic and their complex determinant is one. Consequently the measure current vanishes, the measure is local in Lüscher's sense, and the relative determinant measure glues equivariantly on each admissible component. An overall constant phase per component is available. Fermion zero modes can make the Pfaffian vanish. The measure itself is still defined there. This is Suzuki's real-representation theorem specialized to the adjoint. [Suzuki, §§2–3, 5](https://arxiv.org/abs/hep-lat/0009036) · [Craig, Eqs. (112)–(113)](https://arxiv.org/html/2610.09093v1#S9.SS4)

Witten's continuum test can also be evaluated directly. Let $Y$ be any closed Riemannian spin five-manifold with an $SU(2)$ bundle and connection. The four Euclidean Clifford matrices together with $\gamma_5$ give the five-dimensional Clifford action in an orthonormal frame. They commute with $J$, hence so do the spin transition functions and the spin connection. The adjoint color connection is real. For Witten's self-adjoint operator $\mathcal D_Y=\mathrm i\not D_Y$, antiunitarity gives

$$
J\mathcal D_Y=-\mathcal D_Y J,\qquad
\eta(\mathcal D_Y)=\dim_{\mathbb C}\ker\mathcal D_Y\in2\mathbb Z,\qquad
\exp[-\mathrm i\pi\eta(\mathcal D_Y)]=1 .
$$

Nonzero eigenvalues cancel pairwise in the regulated spectral asymmetry. Witten counts each zero mode with sign $+1$. By his gluing criterion the anomaly phase is independent of the choice of filling whenever the boundary data bound. The spectral argument evaluates the criterion on every closed $Y$. [Witten, Eq. (1) and Eqs. (17)–(20)](https://arxiv.org/html/2611.05051v1#S2.SS1)

## 3. Gauge quantum master equation at fixed cutoff

Use Suzuki's unconstrained four-component adjoint Grassmann field $\chi$ with fermion action $\chi^T CD[U]\chi/2$. The transpose pairs sites and color through the real adjoint metric and obeys $(CD[U])^T=-CD[U]$. The Berezin integral gives $\operatorname{Pf}(CD[U])$. Its gauge invariance also follows from adjoint covariance and determinant one for each finite color rotation. On a finite lattice $\|D\|\le2$, so the unnormalized Grassmann integral of any polynomial insertion with bounded link coefficients is finite with Haar link measure and the Wilson action on the admissible region. [Suzuki, Eq. (5.1)](https://arxiv.org/abs/hep-lat/0009036)

Write $c_x$ for the odd Lie-algebra-valued gauge ghost at site $x$. On a link $U_{xy}$ from the site $y$ to $x$, on the gluino and on the ghost, the gauge BRST differential $s$ acts by

$$
sU_{xy}=U_{xy}c_y-c_xU_{xy},\qquad s\chi=-\operatorname{ad}(c)\chi,\qquad sc=-c^2 .
$$

Here $c^2=[c,c]/2$ uses the graded Lie bracket. The graded product rule gives $s^2U_{xy}=U_{xy}(c_y^2+sc_y)-(sc_x+c_x^2)U_{xy}=0$, $s^2c=0$, and $s^2\chi=-[\operatorname{ad}(sc)+\operatorname{ad}(c)^2]\chi=0$. Gauge covariance gives $sS=0$ for the gauge-invariant physical action $S$.

Equip fields and ghosts with the product density $\rho$ of Haar link and Berezin measures. Haar invariance kills the link divergence. Adjoint measure invariance kills the gluino divergence. The ghost divergence vanishes by $\operatorname{tr}\operatorname{ad}(c)=0$ for $\mathfrak{su}(2)$. Admissibility is invariant under all site gauge transformations.

On the odd cotangent bundle let $\Phi$ denote the fields and ghosts, $\Phi^*$ their antifields and $(\, ,\,)$ the canonical BV bracket. The antifield-linear Hamiltonian $\langle\Phi^*,s\Phi\rangle$ generates $s$ on base functions. The BV Laplacian $\Delta_\rho$ induced by the base density sends this lift to its base divergence. With $S_{\rm BV}=S+\langle\Phi^*,s\Phi\rangle$,

$$
\tfrac12(S_{\rm BV},S_{\rm BV})=sS+\tfrac12\langle\Phi^*,[s,s]\Phi\rangle=0,
\qquad \Delta_\rho S_{\rm BV}=\operatorname{div}_\rho s=0.
$$

Thus $\tfrac12(S_{\rm BV},S_{\rm BV})-\hbar\Delta_\rho S_{\rm BV}=0$ exactly at finite cutoff, where $\hbar$ counts quantum order. The global assertion about gauge loops follows from §2. An extension to supersymmetry must already satisfy the cubic classical Ward equation. [Cubic calculation](cubic_obstruction.md) · [Schwarz, Eqs. (5)–(7)](https://arxiv.org/abs/hep-th/9205088)
