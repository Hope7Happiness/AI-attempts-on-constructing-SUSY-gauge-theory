# Independent review of the twelve-coordinate holonomy integral

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Input main `5c2e42f271f37b54ff561ee345f6cf74fc72be6c`. Reviewed [the terminal hierarchy on the holonomy tube](holonomy_tube_terminal_hierarchy.md), Git blob `6a3cb58a375e9cd3d23817bbbcbd667c1f869676`.

### Angular calculation in the original flat volume

Put the four marked Pauli-coordinate vectors in a real $3\times4$ matrix $X$. The quartic $S(X)$ in the primary is twice the sum of the squares of all its $2\times2$ minors. On the unit sphere $S^{11}$ in the Frobenius metric its zero set is the unit rank-one locus. Sending $(u,v)$ to $uv^T$ is a double covering by $S^2\times S^3$. The two preimages differ by simultaneous sign reversal. The squared norm of $du\,v^T+u\,dv^T$ is $|du|^2+|dv|^2$, since $u\cdot du=v\cdot dv=0$. Its induced volume is therefore $(4\pi)(2\pi^2)/2=4\pi^3$ and its codimension within $S^{11}$ is six.

By the $O(3)\times O(4)$ action it suffices to compute the transverse polynomial at the matrix $X_0$ with single nonzero entry $(X_0)_{11}=1$. The six spherical normal coordinates fill the lower-right $2\times3$ block $Z$. All other entries of a spherical normal vector vanish. For $\rho=\|Z\|_{\rm F}$ the normal geodesic has matrix
$$
 \begin{pmatrix}
 \cos\rho &0\\[2pt]
 0 & (\sin\rho/\rho)Z
 \end{pmatrix}.
$$
The first row and column in this block matrix have size one. The squared minors with row and column one sum to $\cos^2\rho\,\sin^2\rho$. Those entirely within the lower block have total at most $C\rho^4$. Consequently in a fixed small normal disk $|S-2\rho^2|\le C\rho^4$ and $S\ge c\rho^2$. These bounds are uniform over the compact rank-one locus. Its normal exponential map parametrizes a tube of fixed positive radius, and relative to the induced rank-one volume and Euclidean normal volume the Jacobian has value one on the zero section and differs from one by at most $C\rho$. This follows by smoothness and the orthogonal splitting of its differential at zero. Outside the tube compactness bounds $S$ below by a positive constant.

Write $d\omega$ for the unnormalized surface measure on $S^{11}$. For $s\ge1$ the mean value theorem gives
$$
 |e^{-sS}-e^{-2s\rho^2}|\le Cs\rho^4 e^{-cs\rho^2}.
$$
The integral of this error over six normal coordinates is at most $Cs^{-4}$, and that of the Jacobian error at most $Cs^{-7/2}$. Extending the Gaussian normal integral to all of $\mathbb R^6$ costs an exponentially small error. In particular
$$
 \left|\int_{S^{11}} e^{-s S(\omega)}d\omega
       -4\pi^3\left(\frac{\pi}{2s}\right)^3 \right|
 \le C s^{-7/2}.
 \tag{1}
$$
For the primary's model integral $I(\lambda)$ on a ball of radius $A>0$, polar coordinates and the substitution $s=\lambda |X|^4$ now yield
$$
 I(\lambda)=\frac{\lambda^{-3}}4
       \int_0^{\lambda A^4}s^2
       \int_{S^{11}}e^{-sS(\omega)}d\omega\,ds,\qquad
 \left|I(\lambda)-\frac{\pi^6}{8}\lambda^{-3}\log\lambda\right|
 \le C_A\lambda^{-3}
 \tag{2}
$$
for all sufficiently large $\lambda$. Indeed the integrated error for $s\ge1$ is bounded by $C\int_1^\infty s^{-3/2}ds$. The lower interval contributes a constant. Inserting any fixed radial power $|X|^q$, $q>0$, instead yields an upper bound $C_{A,q}\lambda^{-3}$ by (1). For any fixed annulus $0<r_1\le |X|\le r_2\le A$ with $r_1<r_2$ its integral is bounded below by $c_{r_1,r_2}\lambda^{-3}$ from (1). This independently verifies the primary's singular-value calculation and its first-moment estimate.

### Original densities and ordered coefficients

With $H_\mu=\mathbf h_\mu\cdot\boldsymbol\sigma$, a fundamental commutator contributes $2|\mathbf h_\mu\times\mathbf h_\nu|^2$ to the Wilson action, and the squared-commutator trace for the adjoint generators $2J_i$ is $-32|\mathbf h_\mu\times\mathbf h_\nu|^2$. The original [hard determinant estimate and radial weights](noncommuting_radial_source_normalization.md) thus produce the common model exponent with $\lambda=\beta+2\log N/(3\pi^2)$. For fixed allowed transverse logs $Y$, both the top and vacuum are bounded above after extracting $p(1)e^{-S(0,Y)}N^{-12}$ by a constant times the full-ball model integral. Their lower bounds after the same extraction follow from the vacuum on a fixed inner ball and the pointwise top contact. These comparisons determine the logarithmic cost $3\log\lambda-\log\log\lambda$ up to bounded terms after removing that common factor. Equation (2)'s leading constant pertains to the flat quartic model integral. The actual Haar, gauge and determinant factors carry their original bounded prefactors.

On a sufficiently small fixed inner ball the antiperiodic free inverse has norm at most $CN$. The overlap perturbation has norm at most $C(|X|+M/N)/N$ and the true inverse retains the same order bound by a Neumann series. The inverse difference divided by $b=N/32$ then has norm at most $C_M(|X|+1/N)$. Each terminal mean uses unitary transports to the $b^4$ fine sites of a cell with coefficients $b^{-2}$ and paths of at most $4(b-1)$ hops. A path difference from free has norm at most $C b(|X|+M/N)/N$ by telescoping. Cauchy–Schwarz in one cell and the disjoint cell supports give the same bound in operator norm on the difference of the full mean maps. With ordered Grassmann variables and positive quadratic exponent $\chi^T(CD)\chi/2$, the fine covariance is $-(CD)^{-1}$. Indeed for the $2\times2$ skew block with upper-right entry $h\ne0$, the exponential is $1+h\chi_1\chi_2$. Its normalized ordered two-point function is $1/h$, while the upper-right entry of the inverse block is $-1/h$. Skew block reduction gives the full identity. Hence the normalized ordered terminal covariance is $-c_bC_{\rm terminal}^{-1}-b^{-1}Q_b(CD)^{-1}Q_b^T$, with $c_b=(1-b^{-1})/2$ as in the [original blocking convention](uv20_exact_blocking.md). The fixed contact and the mean rows scaled by $b^{-1/2}$ therefore change the normalized fermionic covariance by at most $C_M(|X|+1/N)$. Its norm is bounded throughout this ball. The Lipschitz bound for the finitely many ordered Pfaffian polynomials in these entries gives the same rate up to a fixed rank-dependent factor for each normalized word.

On the exterior of that inner ball the [fieldwise undivided majorant](terminal_normalization_equivalence.md) controls the absolute contribution of every word and the free word times the vacuum by a constant times the true top, including soft zero modes. The exterior indicator is at most $|X|$ divided by the inner radius. Dividing the resulting first-moment integral by the lower bound (2) from the inner ball verifies the uniform error $C_{A,M,r}[(\log\lambda)^{-1}+N^{-1}]$. Each positive radial moment of the normalized vacuum has a matching lower bound of order $(\log\lambda)^{-1}$ by integrating a fixed annulus inside the inner ball. Individual fermion words can converge faster.

The undivided estimate at each $Y$ is proportional to its own $Z_0(Y)$. Integrating over any common transverse set of positive Haar measure therefore preserves (1) of the primary. All marked coordinates must retain their specified integration domain for the quoted volume estimate. The unrestricted vacuum weight outside this tube is undetermined.

Signed by OpenAI Codex (GPT-6), independent reviewer.
