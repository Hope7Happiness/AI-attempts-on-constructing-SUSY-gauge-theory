# A separated mixed coefficient on every finite Wilson torus

Fix the ordinary Wilson plaquette kernel $w_\beta(u)=\exp(\beta\operatorname{tr}_2(u)/2)$ at $\beta>0$. The constant per plaquette in the action cancels in expectations. Use normalized Haar measure, periodic links, one adjoint Majorana, periodic spatial and antiperiodic temporal fermions. Assume every extent exceeds four. Use two sites $x,y$ at the same spatial coordinate, with cyclic time gaps $p,N_t-p\ge3$. The two incident plaquette stars have disjoint stencils. The temporal separation is Euclidean. Write $V$ for the number of spacetime sites, $n=6V$, and $S_z=\sum_{P\ni z}\chi_1(U_P)$, counting each of the 24 unoriented elementary squares through $z$ once. Adjoint trace $\chi_1$ takes values in $[-1,3]$. Its expansion about the identity has a nonzero curvature-squared term. Take the *negative* local scalar density $J_y=-\lambda_y^TC\lambda_y/2$, the score of increasing the dimensionless bare mass at $y$ in the convention $e^{-S_f}$.

## Hopping and the signed numerator

Let $t=m+4$, $\kappa=1/(2t)$, $H=\sum_\mu[(1-\gamma_\mu)T_\mu+(1+\gamma_\mu)T_\mu^\dagger]$ and $D_W=tI-H/2$. A single directional summand has norm 2 by the complementary spin projectors and unitarity of the shifts. Thus $\|H\|\le8$, with AP boundary signs included. Uniformly for $|\kappa|<1/8$ the hopping-normalized conditional score is
$$
 h_y(U)=\tfrac12\mathrm{tr}(I-\kappa H)^{-1}_{yy}
       =6-8\kappa^4 S_y+R_y,qquad
 |R_y|\le 6(8|\kappa|)^5/(1-8|\kappa|).
$$
There are no noncontractible paths of length at most four. Every backtracking word contributes zero to the cyclic spin trace, including a backtrack across the end and beginning of the word. The remaining length-four returns are the two rooted circuits around each of the 24 incident squares. Each has spin trace $\mathrm{tr}[(1-A)(1-B)(1+A)(1+B)]=-8$ for anticommuting Clifford involutions $A,B$. Both orientations have the same real adjoint character. For the additive bare-mass source the conditional score includes a factor $1/t$.

Normalize the original oriented Pfaffian $P_m(U)=\mathrm{Pf}(CD_W)/\mathrm{Pf}(C)$ with the charge matrix on all fibers, and let $Z(m)=E_\beta P_m$ where $E_\beta$ is the normalized pure Wilson gauge integral. This normalization makes $Z$ monic of degree $n$. The local derivative $P'_y$ means differentiating $D_W+s\Pi_y$ at zero. The undivided insertion is a polynomial cofactor at every gauge field, including singular ones. The inverse representation is used only in the nonsingular heavy-mass domain. The normalized signed mixed covariance has numerator
$$
 L(m)=Z(m) E_\beta[S_x P'_y]-E_\beta[S_x P_m] E_\beta[P'_y].
$$
At large $t>0$, $P_m/t^n=1+O_V(t^{-1})$ uniformly on the compact gauge configurations by its finite polynomial expansion. Then
$$
 \frac{L(m)}{Z(m)^2}=-\frac{1}{2t^5} C_\beta + O_{\Lambda,\beta}(t^{-6}),\qquad
 C_\beta=\operatorname{Cov}_\beta(S_x,S_y).
$$
Indeed, the constant $6/t$ in the conditional score cancels identically in its covariance under every normalized law, and $-8\kappa^4/t=-1/(2t^5)$. In hopping-normalized score variables the fourth Taylor coefficient is $-8 C_\beta$. Restoring the positive scalar density reverses both signs. The gauge observable is pure gauge and the scalar is pure fermion, so every connected contraction in their parity-preserving independent elementary Wick comparator vanishes for any matched two-point kernels. The signed calculation uses the original Pfaffian throughout.

## Strict positivity of the gauge coefficient

On the physical slice space of gauge-invariant square-integrable spatial link functions, let $W$ multiply by the product of the spatial plaquette weights in one slice. It is bounded, strictly positive and bounded away from zero on this finite lattice. Let $K$ convolve on each spatial link with $w_\beta$. The pure gauge transfer is $T=W^{1/2}K W^{1/2}$. Indeed temporal gauge fixing leaves a final Haar integral over the residual local gauge transformation at the temporal seam, the orthogonal projection onto the physical slice space. Both convolution and spatial weight preserve that space. Thus the periodic gauge integral uses its ordinary trace $Z_g=\mathrm{Tr}\,T^{N_t}$.

Writing $n_j=2j+1$, the coefficients of $w_\beta=\sum_j a_j\chi_j$ are
$$
 a_j=I_{n_j-1}(\beta)-I_{n_j+1}(\beta)=2n_j I_{n_j}(\beta)/\beta>0.
$$
The Weyl integration formula gives the first equality, and the power series $I_k(\beta)=\sum_{s\ge0}(\beta/2)^{2s+k}/[s!(s+k)!]$ gives the second by subtraction. On a link of spin $j$ convolution has eigenvalue $a_j/n_j$. Hence $K$ and $T$ are positive injective with dense range, including after restriction to gauge-invariant functions. The continuous kernels on a compact finite-link space are Hilbert-Schmidt.

Insertion of one adjoint character on a temporal plaquette replaces the temporal link-convolution kernel by $w_\beta\chi_1$ on the associated spatial link. Its ratio to the old convolution eigenvalue is
$$
 r_j=\frac{\sum_{k:\ j\subset k\otimes1} a_k}{a_j}.
$$
Here $r_0=a_1/a_0$ and $r_{1/2}=(a_{1/2}+a_{3/2})/a_{1/2}$. For $j\ge1$ the sum runs over $j-1,j,j+1$. Termwise comparison in the positive power series gives $I_{l-1}\ge(2l/\beta)I_l$. Thus
$$
 r_j\ge a_{j-1}/a_j\ge 4(n_j-2)(n_j-1)/\beta^2\quad(j\ge1).
$$
Denote by $R$ the sum of these link eigenvalue ratios over the six spatial links incident to the spatial position of the insertion. Use $KR$ only as the bounded sum of marked convolution operators. All computations with $R$ separately take place on individual finite-spin vectors, so no domain assertion about the unbounded multiplier is required. Write $T_R=W^{1/2}(KR)W^{1/2}$, and let $F$ multiply by the 12 spatial plaquette characters incident to the central site. The operator inserting the full star into a two-step history is
$$
 B=TFT+T_R T+T T_R.
$$
The first term inserts the spatial half in its middle slice. The other terms insert the six future and six past temporal squares. The character is real and orientation-even. Consequently $B$ is bounded and self-adjoint.

For any real $c$, $B\ne cT^2$. To see this, choose $e_j=\chi_j$ of the oriented holonomy around one elementary spatial square incident to the center. This nonzero gauge-invariant slice vector has spin $j$ on the four square edges and spin zero elsewhere. It is an eigenvector of $K$ with eigenvalue $k_j^*>0$ and has $R$-eigenvalue $s_j=2r_j+4r_0$. The diagonal matrix element of $W^{-1/2}(B-cT^2)W^{-1/2}$ in $e_j$ is
$$
 (k_j^*)^2\int W(F+2s_j-c)|e_j|^2\,dU.
$$
This is strictly positive for large enough $j$, because $\|F\|_\infty\le36$ and $s_j\to\infty$. This step proves strictness in the Gauss-invariant sector while accounting for the temporal parts of the star.

Take $c=E_\beta S_x=E_\beta S_y$ and $B'=B-cT^2$. Contraction of the two marked histories gives
$$
 Z_g C_\beta=\mathrm{Tr}[B'T^{p-2}B'T^{N_t-p-2}]
   =\|T^{(p-2)/2}B'T^{(N_t-p-2)/2}\|_{\rm HS}^2>0.
$$
The positive outer powers have dense range and are injective. If the product vanished, these properties and boundedness would imply $B'=0$. Finiteness follows, for example, because every term of $B'$ contains two Hilbert-Schmidt transfer kernels. This establishes a strictly signed heavy-mass coefficient for the original separated mixed covariance for every finite lattice and every $\beta>0$.

## Transfer to a finite mass interval

The normalized moment may have poles only at zeros of $Z$, while $L$ is a real polynomial everywhere. The heavy-mass coefficient proves that $L$ has degree exactly $d=2n-5=12V-5$ and leading coefficient $-C_\beta/2$. At every fixed cutoff and coupling there are at most $d$ exceptional real masses where the mixed covariance is zero with nonzero denominator. This puts nonzero mixed covariances inside the original bare mass window even though the derivation used heavy-mass asymptotics. For $m>0$, $D_W=m+D_W(0)$ is accretive with real part at least $m$. Along any path to large positive mass the real Pfaffian cannot cross zero and has the monic orientation, so $Z>0$. On $|m|\le\epsilon$, $|Z|\le(8+\epsilon)^n$ by the operator norm and the Pfaffian square identity. On every closed subinterval $[u-h,u+h]\subset(0,\epsilon]$, one of the $d+1$ Chebyshev extrema $u+h\cos(k\pi/d)$ obeys
$$
 |\operatorname{Cov}_{m}(S_x,J_y)|\ge
 \frac{C_\beta h^d}{2^d(8+\epsilon)^{2n}}.
$$
Indeed a polynomial of degree $d$ and leading coefficient $b$ cannot be smaller than $|b|h^d2^{1-d}$ at all these nodes: subtracting the Chebyshev polynomial with the same leading term produces a polynomial of degree at most $d-1$ with alternating signs at $d+1$ nodes. One can equivalently use equally spaced rational nodes and the elementary leading finite difference, replacing $2^{1-d}$ by $d!/d^d$.

For a fixed physical separation the number of intervening transfer steps grows. Injectivity supplies no uniform lower spectral bound there. Even the interval estimate has $d=12V-5$ and chooses its mass after comparing nodes. The selected mass need not equal the independently tuned mass. The [smeared bound](smeared_bound.md) extends these bare observables to fixed physical smooth profiles. Renormalization of their operators and convergence on a common signed hierarchy remain open.
