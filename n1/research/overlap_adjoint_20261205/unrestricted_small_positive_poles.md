# An unrestricted bound for strictly positive poles below an explicit scale

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14. Input `95e7903f2900b9fd404f2c638c55fe5337f049c9`. Li Botao, operator. OpenAI Codex, derivation. For the original massless half-overlap $D$ on $V=N^4$ thermal sites, let $E_N(\eta)$ be the event that $D^*D$ has **any strictly positive** eigenvalue at most $\eta$. Other eigenvalues may be zero. Let $T_b$ denote the full terminal physical source with its contact and $Z_0$ the ordinary massless vacuum partition. For every fixed $\delta>0$, at all sufficiently large cutoffs on $N=32b$, $\beta=3\log N/\pi^2$,
$$
 \frac{1}{Z_0}\int_{E_N(\exp[-2^{(6+\delta)V}])}
                 (p_0+T_b)\,d\mu_\beta
 \le \exp[-2^{\delta V/2}] .                                          \tag{1}
$$
This includes charged and neutral fields, arbitrary multiplicities, and arbitrary rough fields in the support. The scale in (1) is for a squared singular value. It leaves the interval from this scale up to the physical squared-pole scale of order $N^{-2}$, and the contribution from exact kernels with no positive pole in the event.

### A polynomial for every positive squared singular value

For each of the $4V$ independent links represent its unit quaternion, up to a central sign, by $((1-|v|^2),2v)/(1+|v|^2)$, $v\in\mathbb R^3$, $|v|\le1$. Adjoint transport is unchanged by the sign. Relative to Lebesgue measure on this ball, Haar measure folded across its equator has bounded density by stereographic projection. For the spectral event alone we may therefore bound its product Haar mass by $C^V$ times its relative Lebesgue volume in the enclosing cube $[-1,1]^{12V}$. The positive gauge weight will be bounded separately. On the whole real cube these coordinates still give unit quaternions.

Write $H=\mathrm{chir}\,H_0$ for the [Hermitian Wilson kernel](plaquette_low_mode_count.md); on the admitted fields $2D=1+\mathrm{chir}\,\operatorname{sign}H$. Multiply $H$ by the positive scalar $2\prod_e(1+|v_e|^2)^2$, with the product over fine positive links. The resulting matrix $A$ has Gaussian integer polynomial entries of degree at most $16V$, since the adjoint rotation is quadratic in the four real quaternion coordinates and the stencil has only its factor $1/2$. On the cube $\|A\|\le C 4^{8V}$; forward and backward represented shifts are unitary. The [original spin matrices](verify_overlap.py) have Gaussian integer entries, and the thermal seam takes values $\pm1$.

There are $n=6V$ quaternionic lines. Resolve coincidences between quaternionic lines by adding $\tau B$ to $A$ with $B$ diagonal, equal to $1,\ldots,n$ on the respective quaternionic coordinate pairs (each value repeated on its two complex coordinates). This perturbation separates different lines while preserving the double degeneracy. Let $J$ be the real spin matrix for which the adjoint antiunitary acts by $v\mapsto J\overline v$ in the original basis. It is skew, orthogonal, and $(A+\tau B)^T J=J(A+\tau B)$, first for real coordinates and then as a polynomial identity. The monic polynomial
$$
 \frac{\operatorname{Pf}(J[\lambda 1-A-\tau B])}{\operatorname{Pf}(J)}
$$
has degree $n$ and Gaussian integer polynomial coefficients; $\operatorname{Pf}(J)=\pm1$. Its square is the full characteristic polynomial. For each fixed real field, all sufficiently large positive real $\tau$ give distinct roots of the reduced polynomial by the gaps of $\tau B$ and Hermitian eigenvalue perturbation. Thus at that field the discriminant vanishes only at finitely many $\tau$.

Call the roots $\lambda_1,\ldots,\lambda_n$, and write $\Delta=\prod_{i<j}(\lambda_i-\lambda_j)^2$. When the roots are distinct let
$$
 P_i=\frac{\prod_{j\ne i}(A+\tau B-\lambda_j1)}
               {\prod_{j\ne i}(\lambda_i-\lambda_j)},\qquad
 S_\epsilon=\sum_{i\;\mathrm{root\ labels}}\epsilon_i P_i,
 \quad \epsilon_i\in\{-1,1\}.
$$
For real $\tau$ these are the spectral projections and all possible signed sums of them. Form the polynomial expression
$$
 \prod_{\epsilon\;\mathrm{sign\ assignments}}
 \det_{\mathbb C}\!\left[
    (4y-2)\Delta 1-\mathrm{chir}\,(\Delta S_\epsilon)
                         -(\Delta S_\epsilon)\,\mathrm{chir}\right].    \tag{2}
$$
Each denominator divides $\Delta$. The product is symmetric in the roots by permutation of the assignments. Express it in elementary symmetric polynomials and substitute the coefficients of the monic reduced polynomial. This gives a Gaussian integer polynomial in the link coordinates, $\tau,y$. Its leading coefficient in $y$ is $(4\Delta)^{2n2^n}$, which is not identically zero. To bound its spatial degree, assign weight one to matrix entries of $A+\tau B$ and the roots. Both $\Delta$ and each matrix $\Delta P_i$ have weight $n(n-1)$. The elementary symmetric polynomial of order $k$ is replaced by a homogeneous degree-$k$ Pfaffian coefficient in the entries. The resulting degree in those entries is at most $2n^2(n-1)2^n$, hence each spatial coefficient has total degree at most $C V^4 2^{6V}$.

Divide (2) by its largest common power of $\tau$, specialize to $\tau=0$, then divide by its largest common power of $y$. Denote the resulting nonzero polynomial by $P(v,y)$ and its nonzero constant coefficient in $y$ by $P_0(v)$. If $y>0$ is any eigenvalue of $D^*D$ at an admitted field, one can approach zero through real $\tau$ with simple reduced roots. Choose the signs of the eigenvalues of $A+\tau B$. Its sign converges in norm to that of $A$ by the Wilson gap. The corresponding squared singular values approach those of $D$ since $4D^*D=2+\mathrm{chir}\,\operatorname{sign}H+(\operatorname{sign}H)\,\mathrm{chir}$. Equation (2) vanishes at each approaching eigenvalue. Polynomial continuity gives $P(v,y)=0$ after the two divisions. This also works when other poles at the same field are identically zero or cross zero.

Uniformly in the real cube, the absolute value of (2) on $|\tau|=|y|=1$ is at most $\exp(C V^4 2^{6V})$. Indeed every root has modulus at most $\|A+\tau B\|$, since the reduced polynomial squares to the characteristic polynomial. In $\Delta P_i$ the remaining $n(n-1)-(n-1)$ differences and the $n-1$ matrix factors each have norm at most $2(1+\|A+\tau B\|)$. The determinant bound in complex dimension $2n$, followed by the product over $2^n$ assignments, now gives the stated logarithm using $\log(2+\|A+\tau B\|)\le CV$. The polynomial form proves the same bound at repeated roots. Cauchy's coefficient formula on the two circles bounds every $y$ coefficient of $P(v,y)$ by this same number; the divisions only select coefficients. On $E_N(\eta)$ with $0<\eta\le1/2$ this implies
$$
 |P_0(v)|\le 2\eta\exp(C V^4 2^{6V}).                                \tag{3}
$$

### Absolute Haar sublevel bound

Take a nonzero real or imaginary part $p$ of $P_0$. It has integer coefficients. If its total degree is $d$, then $\sup_{[-1,1]^{12V}}|p|\ge2^{-d}$. Indeed select a nonzero monomial of total degree $d$ and expand in products of Chebyshev polynomials in the separate coordinates. Only the matching multi-index can supply this top monomial. Each nonconstant Chebyshev factor of degree $k$ has leading coefficient $2^{k-1}$. The corresponding product coefficient is bounded by $2^a\sup|p|$ by cosine orthogonality, with $a$ the number of its nonconstant factors. The integer coefficient of the chosen monomial therefore has absolute value at most $2^d\sup|p|$.

For completeness a real polynomial of degree $d\ge1$ on a cube of dimension $m$ satisfies
$$
 \frac{|\{|p|\le t\}|}{|\mathrm{cube}|}
 \le C m\left(t/\sup|p|\right)^{1/d}.
$$
Start each ray at a point of maximum modulus and normalize its length to one. If the sublevel set on the ray has length $l>0$, choose $d+1$ of its closed quantiles separated by at least $l/(d+1)$ (use the midpoints in cumulative length of the equal-mass subintervals). Lagrange evaluation at the start gives $\sup|p|\le t[(d+1)/l]^d 2^d/d!\le t(C/l)^d$. In radial coordinates the mass fraction of any subset of a ray of length fraction $l$ is at most $ml$, since the normalized radial density is $m r^{m-1}$. Integrate over directions, including when the maximum lies on the boundary. If $d=0$ the sublevel set is empty once $t<1$.

Take $t$ from (3), $m=12V$ and $d\le CV^4 2^{6V}$. At $\eta=\exp[-2^{(6+\delta)V}]$ the log Haar probability is at most
$$
 CV+\log(CV)-\frac{2^{\delta V}}{C V^4}
$$
for sufficiently large $V$, enlarging $C$ if necessary. Finally $p_0,T_b\le1$ for the original [oriented terminal density](massless_vacuum_pressure.md), and the plaquette weight is at most its value at identity on each face. The reciprocal shifted vacuum integral costs at most $\exp(C V[1+\log(1+\beta)])$ by equation (1) of the same pressure proof. These factors fit inside the exponent in (1) for every fixed $\delta>0$ eventually. Positive centered source coefficients times their physical powers are bounded by a fixed terminal factor times $T_b$, so the same exclusion applies degree by degree after an immaterial fixed constant. Exact zero modes continue to enter through their undivided projected residues.

Signed by OpenAI Codex.
