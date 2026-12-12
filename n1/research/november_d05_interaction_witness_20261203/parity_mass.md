# Checkerboard symmetry and a common mass parameter

Use the signed normalization and the separated star and local mass score
of [the finite-torus calculation](star.md). Fix a torus with all extents
even and satisfying its separation hypotheses. Write $t=4+m$,
$V=|\Lambda|$, $n=6V$, and $C_\beta=\operatorname{Cov}_\beta(S_x,S_y)>0$
in the pure Wilson gauge law. The star calculation gives the leading
coefficient $-C_\beta/2$ of the signed numerator $L$ in degree
$2n-5$. The physical mixed covariance is $L/Z^2$.

## An exact signed degree reduction

Let $G_z=(-1)^{\sum_\mu z_\mu}I_{12}$. Even extents make this
checkerboard periodic, including across a seam carrying the fermionic
boundary sign. Every nearest-neighbor hop reverses site parity, so
$GHG=-H$; $G$ commutes with the charge matrix and the on-site
projector $\Pi_y$. With $D(t,s)=tI-H/2+s\Pi_y$,
$CD(-t,-s)=-G^tCD(t,s)G$. Here $\det G=1$ and $(-1)^n=1$.
Pfaffian congruence therefore gives the exact identity
$$
 P(-t,-s;U)=P(t,s;U)
$$
for the normalized oriented Pfaffian at every gauge history, including
singular ones. In particular $P(t,0)$ is even and
$P'_y(t)=\partial_s P(t,s)|_{s=0}$ is odd. Both terms of
$L=Z\,\mathbb E_\beta[S_xP'_y]-\mathbb E_\beta[S_xP]\,\mathbb E_\beta[P'_y]$
are odd. Consequently
$$
 L(t)=tQ(t^2),\qquad k:=\deg Q=n-3=6V-3,\qquad
 [v^k]Q(v)=-C_\beta/2 .
$$
At most $k$ positive values of $t$ can be zeros of the normalized
covariance wherever $Z\ne0$. An odd periodic extent invalidates the
periodic checkerboard argument.

## Small values along externally specified mass scans

For each cutoff $N$, prescribe $\beta_N>0$ and an affine mass scan
$m_N(s)=u_N+w_Ns$, $s\in[0,1]$, $w_N>0$, within a window
$|m_N|\le\epsilon$ of nonzero original normalization. This includes
a prescribed logarithmic coupling sequence. Write $t_*=4+u_N>0$,
$Z_*=(8+\epsilon)^n$; the Wilson norm bound gives $|Z|\le Z_*$.
For $0<\eta_N\le1$ put
$$
 d_N=\frac{C_{\beta_N}t_*}{Z_*^2}
         \left(\frac{t_* w_N\eta_N}{2}\right)^k .
$$
The set of parameters $s$ at which $|L/Z^2|\le d_N$ has Lebesgue
measure at most $\eta_N$.

To prove it, let $p$ be any real monic polynomial of degree $k\ge1$.
The compact real sublevel $E=\{|p|\le e\}$, $e>0$, satisfies
$$
 |E|\le4(e/2)^{1/k}.
$$
If $\ell=|E|>0$, use the increasing Chebyshev extrema
$r_j=\ell(1-\cos(j\pi/k))/2$ on $[0,\ell]$.
Choose $x_j\in E$ with cumulative sublevel length
$|E\cap(-\infty,x_j]|=r_j$, taking the extreme endpoints at
$j=0,k$. The cumulative length is continuous and 1-Lipschitz, so
$x_j-x_i\ge r_j-r_i$ for $j>i$. Leading-coefficient Lagrange
interpolation now gives
$$
 1\le e\sum_{j=0}^k\prod_{i\ne j}|x_j-x_i|^{-1}
   \le e\sum_{j=0}^k\prod_{i\ne j}|r_j-r_i|^{-1}
   = e\,2^{2k-1}/\ell^k .
$$
For the last identity interpolate $T_k(2r/\ell-1)$, whose values
$(-1)^{k-j}$ agree with the signs of the Lagrange denominators;
its leading coefficient is $2^{2k-1}/\ell^k$. This also proves
sharpness for the scaled Chebyshev polynomial.

Apply the inequality to $p=-2Q/C_{\beta_N}$, with variable
$v=t^2$. On the bad set,
$|p(v)|\le 2d_NZ_*^2/(C_{\beta_N}t_*)$.
The map $s\mapsto v$ has derivative $2tw_N\ge 2t_* w_N$.
Dividing the sublevel length bound by this derivative lower bound
gives exactly $\eta_N$. For a sequence indexed by $N=1,2,\ldots$,
$\eta_N=1/[2N(N+1)]$ leaves a set of measure at least one half
on which the same $s$ works at *every* cutoff. Almost every $s$
works eventually, since the tail sums tend to zero. No probabilistic
independence across cutoffs is used. These bounds do not select a
specified Ward mass or provide a positive cutoff-independent margin.

## A prescribed root for a local Majorana mass score

Here is a finite control for the inference from these data to one chosen
mass. The model has a two-valued label shared by the sites, local dimer
hopping in place of the Wilson spin projectors, and no Yang–Mills action.
It allows the exact local mass derivative, a geometric checkerboard,
bounded nearest-neighbor hopping, positive normalization, and the same
leading coefficient relation as the star calculation to be checked at
once.

Fix $t_0\in[4-\epsilon,4+\epsilon]$ with this interval contained in
$(2,5)$. Choose $a=1/100$ and $b=2at_0^2/3$, so $a+b<1$.
Give labels $e=0,1$ equal *bare* probability. Put
$$
 h_e(z)=z^3+eaz-eb,\qquad p_e(t)=h_e(t^2).
$$
Use $M_0=0$ and $M_1=\operatorname{diag}(B,B)$, where
$$
 B=\begin{pmatrix}0&0&b\\1&0&-a\\0&1&0\end{pmatrix}.
$$
Then $\det(zI_6-M_e)=h_e(z)^2$ and
$\|M_1\|\le\|B\|_{\rm F}=\sqrt{2+a^2+b^2}<2$. All roots of
$h_e$ lie in $|z|<1$, since $|z|^3\le a|z|+b$ is impossible
for $|z|\ge1$.

Tile the torus by nearest-neighbor dimers joining opposite parities.
On a dimer with sites $i,j$, take the six-component-per-site hopping
$K_e=\left(\begin{smallmatrix}0&I_6\\M_e&0\end{smallmatrix}\right)$
and site mass matrix $T=\operatorname{diag}(t_i I_6,t_j I_6)$.
The full real Majorana fiber has twelve components per site. In an
ordering which groups a first and second copy of the six components,
take $D=\operatorname{diag}(T-K_e,T-K_e^t)$ and the on-site
antisymmetric $C=\left(\begin{smallmatrix}0&I\\-I&0\end{smallmatrix}\right)$.
Then $CD$ is antisymmetric. Its Pfaffian divided by
$\operatorname{Pf}C$ equals
$$
  \det(T-K_e)=\det(t_i t_j I_6-M_e)=h_e(t_i t_j)^2 .
$$
The block determinant identity follows by eliminating the first six
coordinates for $t_i\ne0$ and extends by polynomiality. The
hopping norm of both copies is less than two. Multiplying opposite
parities by opposite signs reverses every hopping term.

At homogeneous $t$ the whole normalized Pfaffian is $p_e(t)^V$.
Differentiating at just one site $y$ differentiates one dimer and
yields the conditional insertion
$$
 H_{y,e}(t)=\partial_{t_y}\log P_e\big|_{t_i=t}
          =2t h_e'(t^2)/h_e(t^2)=p_e'(t)/p_e(t).
$$
This is the on-site score of $-\lambda_y^tC\lambda_y/2$. The label
weights after the fermion integral are
$\pi_e=p_e(t)^V/(p_0(t)^V+p_1(t)^V)$; they are positive for $t>2$.
Assign the observable $S_z=8ae$ at each site. At distinct sites the
raw gauge-label covariance equals $C_*=16a^2$. The coupled connected
correlation is exactly
$$
 \pi_0\pi_1(8a)(H_{y,1}-H_{y,0}),\qquad
 H_{y,1}-H_{y,0}=\frac{-4at^2+6b}{t p_1(t)} .
$$
Equivalently the unnormalized covariance numerator with respect to the bare two-history law is
$$
  2a(p_0p_1)^{V-1}t^5(-4at^2+6b).
$$
Its degree is $12V-5$ and its leading coefficient is $-8a^2=-C_*/2$.
The normalized correlation vanishes at $t=t_0$, while its heavy-mass expansion begins
$-C_*/(2t^5)+O_V(t^{-7})$ because $\pi_0\pi_1\to1/4$ with
error $O_V(t^{-4})$. The bare connected coefficient stays positive
even if a different preassigned $t_{0,N}$ is used at every cutoff.
This demonstrates precisely which polynomial, spectral and local-source
information can coexist with a blind spot. It does not determine the sign
of the Wilson observable at any independently prescribed mass.
