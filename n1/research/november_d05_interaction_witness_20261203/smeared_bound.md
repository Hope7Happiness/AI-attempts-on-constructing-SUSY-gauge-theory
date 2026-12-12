# An explicit finite bound for fixed physical test functions

Use the normalization and the mass score of [the hopping computation](star.md).
Let both tests have the same nonnegative smooth compact spatial profile.
Choose two nonnegative smooth time profiles in disjoint open arcs of the physical time circle with a positive circular gap. On each sufficiently fine lattice normalize their sampled weights separately to sum to one, writing them as $w_z,f_i,g_i$. These are mass-independent Riemann sums of fixed physical tests. The two lattice stencils have a gap of at least three center slices on both arcs. Write
$$
 S(f,w)=\sum_{i,z} f_iw_z S_{i,z},\qquad J(g,w)=\sum_{j,z}g_jw_z J_{j,z}.
$$
Here the insertions are dimensionless bare operators. Adding prescribed multiples of the identity to either changes no covariance. Any independently specified multiplicative conversions to physical operator units multiply the bound by their absolute product. Mixing with other operators requires their full correlations and comparator. There is no continuum matching assertion for the plaquette adjoint star.

## Computable pure gauge coefficient

Fix $N_t$, a cubic spatial lattice with $V_s$ sites, and $\beta>0$. Use the equivalent normalized plaquette weight $e^{-\beta(1-\operatorname{tr}_2 U/2)}$, so the true pure partition satisfies $0<Z_g\le1$. Let $W$ be the product of the spatial plaquette weights in one slice. Define
$$
 b=6\beta V_s,\quad v=e^{-b}\le W\le1,\quad s=v^{-1/2},\qquad A=144.
$$
The positive transfer $T=W^{1/2}KW^{1/2}$ has norm at most one. Replace $F,R,B$ of the point proof by their $w$-averages. The norms of $F_w,T_{R_w}$ are bounded by 36 and 18, respectively. For the second bound, each of the six marked kernels is dominated in absolute value by three times the unmarked positive kernel, which is a contraction by the Haar integral bound. With $c=E_\beta S(i,w)$, independent of $i$, put $B'=B_w-cT^2$. Then $|c|\le72$ and $\|B'\|\le A$.

Choose a site of maximal spatial weight $w_*>0$ and a spatial elementary square through it. Take the smallest integer $n_0\ge3$ such that
$$
 16 w_*(n_0-2)(n_0-1)/\beta^2\ge109 .
$$
Let $j_0=(n_0-1)/2$, let $e$ be the spin-$j_0$ character around that square, and set
$$
 \lambda_j=2e^{-\beta}I_{2j+1}(\beta)/\beta,\qquad
 k=\lambda_{j_0}^4\lambda_0^{3V_s-4},\qquad \eta=k^2v .
$$
Haar orthogonality gives $\|e\|=1$ by integrating one of the four links. The two edges incident at the maximizing site alone contribute at least $2w_* r_{j_0}$ to the $R_w$ eigenvalue of $e$. All other contributions are nonnegative. Thus $2R_w(e)-c+F_w\ge 1$ pointwise here, where $R_w(e)$ denotes that eigenvalue. The diagonal calculation in the point proof yields
$$
 \langle W^{-1/2}e,B' W^{-1/2}e\rangle\ge\eta.
$$

The lower bound must survive the positive transfer powers between the two tests. The following finite approximation makes that loss explicit. Choose the first integer $d\ge0$ with
$$
 e^b b^{d+1}/(d+1)! \le \eta/(8As).
$$
With $X=-\log W$ put $p_d=\sum_{l=0}^d X^l/l!$, $h=W^{1/2}p_de$. Taylor's theorem gives $\|h-W^{-1/2}e\|\le\eta/(8As)$. Both vectors have norm at most $s$, since $0\le p_d\le W^{-1}$. Every link in $p_de$ has spin at most $(2j_0+d)/2$: multiplication by a fundamental plaquette trace adds at most one fundamental factor on each of its four links. Hence, with the minimum over half-integer spins,
$$
 k_{\min}=\big(\min_{0\le j\le(2j_0+d)/2}\lambda_j\big)^{3V_s},
 \qquad H=v^{-2}/k_{\min},
 \qquad \tau=\min\{1/2,(\eta/(8As))^2/H\}.
$$
One has $\|T^{-1/2}h\|^2\le H$. Indeed $h=T(W^{-1/2}K^{-1}p_de)$, since the inverse of $K$ acts on finite spin support; hence the squared form equals $\langle p_de,K^{-1}p_de\rangle\le H$.
For the spectral projection $P=1_{[\tau,1]}(T)$, this gives $\|(1-P)h\|^2\le\tau H$. Each of the two vector replacements costs at most $2As\cdot\eta/(8As)$ in the diagonal matrix element. In particular $\langle Ph,B'Ph\rangle\ge\eta/2$.

If the two center slices are $p$ steps apart, set $u=p-2$, $l=N_t-p-2$. Bounding the same matrix element using $T^{-u/2}Ph,T^{-l/2}Ph$ gives
$$
 \|T^{u/2}B'T^{l/2}\|_{\rm HS}
 \ \ge\ \frac{\eta}{2s^2}\tau^{(N_t-4)/2}.
$$
All temporal pairs have the same exponent. Average the squared Hilbert-Schmidt identity for each pair with its nonnegative weight $f_i g_j$ and use $Z_g\le1$. This proves the explicit lower bound
$$
 C_N:=\operatorname{Cov}_\beta(S(f,w),S(g,w))\ge
 c_N:=\frac{\eta^2}{4s^4}\tau^{N_t-4}>0.                       \tag{1}
$$
Every constant is determined by the tests, geometry and bare coupling. The bound deteriorates with volume and separation in lattice units. No signed-measure positivity was used: (1) concerns the pure gauge coefficient in the large-bare-mass expansion of the original signed law.

## What survives on sequences of finite signed lattices

By linearity the cleared signed numerator for $S(f,w),J(g,w)$ has leading coefficient $-C_N/2$ and degree $D=12V-5$. Consequently the grid bound of [the point calculation](star.md) holds with $c_N$ in place of its pure gauge coefficient. All positive intervals in the original cap are allowed. The same assertion holds on negative-mass intervals wherever the thermal partition is known to be nonzero, in particular in the equal-period Wilson cap $|m|\le1/2592,\ \beta=4/g^2,\ 0<g\le1$ by the signed thermal partition comparison. [Wilson thermal comparison, §1, Eq. (3)](../wilson_signed_magnetic_contact/README.md)

Fix any countably infinite sequence of these geometries, couplings and test discretizations. Let their closed bare-mass intervals be $[u_i-h_i,u_i+h_i]\subset[-\epsilon,\epsilon]$, with $h_i>0$ and index $i\ge1$. Set $n_i=6V_i$, $D_i=2n_i-5$, and $\rho_i=2^{-i-2}/D_i$. A set of offsets $t\in[-1,1]$ of length at least $3/2$ obeys **simultaneously for every cutoff**
$$
 \big|\operatorname{Cov}_{u_i+h_i t}(S(f,w),J(g,w))\big|
 \ge \frac{c_i}{2(8+\epsilon)^{2n_i}}(h_i\rho_i)^{D_i}.       \tag{2}
$$
Factor the numerator as a polynomial in the real offset, with leading coefficient of modulus $C_i h_i^{D_i}/2$. Delete intervals of radius $\rho_i$ around the real parts of its complex roots. Their total length across the sequence is at most $\sum_{i\ge1}2D_i\rho_i=1/2$. Delete also the countable set of partition roots. Each partition is a nonzero polynomial because its mass leading coefficient is one. Every remaining offset has distance at least $\rho_i$ from each complex root. Divide the resulting lower bound by $|Z|^2\le(8+\epsilon)^{2n_i}$. This argument works for the original signed integral even on mass windows of either sign. It does not use an absolute Pfaffian comparison.

Equation (2) allows arbitrarily small neighborhoods and simultaneous nonvanishing at every cutoff, even on one preassigned sequence of gauge couplings. It selects offsets using the polynomial zero sets. The Ward and C16 renormalization conditions prescribe the mass independently. The required point may be one of the excluded roots. Even known leading coefficient and degree are compatible with a root exactly at that point, as the polynomials $-C_i(m-m_i^*)^{D_i}/2$ illustrate. These polynomials are a counterexample to an inference from degree alone. They are not claimed as Wilson numerators. The explicit right hand side of (2) tends to zero on the frozen shrinking-spacing cap. An estimate in independently renormalized physical units at the specified mass remains necessary.

## Why a true local mass score can still miss an assigned root

A local positive model illustrates the missing sign information, retaining stronger properties than polynomial degree alone. Fix any $t_*=4+m_*$ in the Wilson cap. At each site put two independent Ising spins $s_z,r_z$. Couple each species ferromagnetically around its time circle using the positive matrix with diagonal entries 2 and off-diagonal entries 1. Use independent copies on spatial lines. At local $t_z=4+m_z$ multiply the weight by
$$
 t_z^6(1+s_z F(t_z))(1+r_z G(t_z)),\quad
 F(t)=\frac{1}{8t^4}-\frac{t_*}{10t^5},\qquad G(t)=\frac{1}{10t}.
$$
These factors are monic real degree-six polynomials and strictly positive for $t\ge3$. Divide the partition by its constant leading coefficient. Its degree in homogeneous bare mass is $6V$. On each chain the reference transfer has eigenvalues 3 and 1; the positive local weighted transfer is the congruence of the product transfer by a positive diagonal matrix. It remains strictly positive definite and positivity improving.

Take $Q_x=s_x$ and let $M_y$ be the actual derivative of the logarithm of the local weight with respect to $m_y$. At homogeneous $t$,
$$
 \operatorname{Cov}(Q_x,M_y)
 =\frac{F'(t)}{1-F(t)^2}\operatorname{Cov}_t(s_x,s_y),\qquad
 F'(t)=-\frac{t-t_*}{2t^6}.
$$
Indeed the deterministic $6/t$ and the independent $r_y$ score give zero covariance, while $s/(1+sF)=(s-F)/(1-F^2)$. At distinct times on the same spatial line the zero-field coefficient is
$C_0=(3^{N_t-p}+3^p)/(3^{N_t}+1)>0$, by diagonalizing the reference transfer. The heavy expansion begins with $-C_0/(2t^5)$, just as for the star. Nevertheless the mixed observable is identically zero at the preassigned $m_*$. Both marks have nonzero variance there since $G'\ne0$ and both signs of $r$ have positive probability. This holds also with the positive smears above, with a positive zero-field coefficient from overlapping spatial support. Thus transfer injectivity, a strictly positive reflected gauge coefficient at separation, monicity and even a true local mass-score interpretation permit an exact zero at a prescribed mass. This model tests the logical implication; the Wilson numerator could still have a definite sign at its own critical root.

The comparison can itself be written with an affine mass and a quadratic Majorana action. For each local pair $(s,r)$, let $A_{sr}$ be a real companion matrix of the monic sextic $p_{sr}(t)=t^6(1+sF(t))(1+rG(t))$. The twelve-component skew kernel with upper-right block $tI-A_{sr}$, lower-left block $-(tI-A_{sr})^t$ and zero diagonal blocks has Pfaffian, in the unit-mass orientation, $\det(tI-A_{sr})=p_{sr}(t)$. Differentiating the local mass now inserts the ordinary Majorana bilinear. The spin background and absence of Wilson hopping specify exactly which dynamics this counterexample leaves out.
