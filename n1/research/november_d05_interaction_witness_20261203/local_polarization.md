# A spatially local low-spin transfer estimate for the adjoint star

Use the finite Wilson SU(2) pure gauge transfer and the centered marked two-step operator of PR #302. Let $w_z\ge0,\ \sum_z w_z=1$ be the spatial test weights. Each spatial link $b=(z,z')$ has temporal-star weight $h_b=w_z+w_{z'}$. Thus $\sum h_b=6$. In the character basis of each link the ratio for inserting $\chi_1$ on its temporal square is $r_j$. The diagonal multiplier is $R=\sum_b h_b r_{j_b}$. On finite-spin vectors the transfer and its marked version satisfy
$$
 T=W^{1/2}KW^{1/2},\qquad
 B'=W^{1/2}\{K W(F-c)K+(KR)W K+KW(RK)\}W^{1/2}.
$$
Here $W$ is the spatial Wilson weight in one slice, $F$ is its weighted spatial star, and $c$ is the thermal centering constant.

Choose one spatial elementary square $P$ through a maximizer of $w$. Let $L$ be its four edges, $E$ the remaining links, and $\gamma=\sum_{b\in L}h_b=2\sum_{z\in P}w_z\ge2\|w\|_\infty$. Factor $W=W_{\rm loc}W_{\rm ext}$ by assigning all spatial plaquettes touching any of the four edges to $W_{\rm loc}$, at most 16 plaquettes. Use the normalized weight $e^{-\beta(1-\operatorname{tr}_2 U/2)}$ so $e^{-32\beta}\le W_{\rm loc}\le1$. Factor also $K=K_L K_E$ and $R=R_L+R_E$.

For $i=1,2,3$, let $e_i=\chi_{(i-1)/2}(U_P)$, $n_i=(\lambda_{(i-1)/2})^4$, $\lambda_j=2e^{-\beta}I_{2j+1}(\beta)/\beta$. On gauge-invariant functions $h$ of all exterior links define
$$
 J_i h=W_{\rm loc}^{-1/2}e_i h/n_i .
$$
These maps preserve gauge invariance and $\|J_i\|\le i e^{16\beta}/n_i$. At $\beta_N=4\log N$, fixed-spin $\lambda_j\asymp\beta^{-3/2}$ gives polynomial cost in $N$, independent of the number of bulk plaquettes. For $u=K_E W_{\rm ext}^{1/2}h$, one has $KW^{1/2}J_i h=e_i u$. The kinetic convolution smooths in all exterior links, and $R_E K_E$ is a bounded sum of marked convolutions. Thus the expansion on finite-spin data extends to all $h$ by continuity.

Set $M_{ik}=\langle J_i h,B'J_kh\rangle$. Since $e_i$ is real and has spin $(i-1)/2$ on each edge of $P$, the spatial term is $\int W (F-c)e_i e_k |u|^2$, the two inside temporal terms sum to $\gamma(r_{(i-1)/2}+r_{(k-1)/2})\int W e_i e_k |u|^2$, and the two exterior terms sum to $\int W e_i e_k\,2\operatorname{Re}(\bar u R_Eu)$. SU(2) fusion gives the pointwise identity $e_2^2=e_1^2+e_1e_3$. Hence
$$
 M_{22}-M_{11}-\operatorname{Re}M_{13}=\gamma\int W |u|^2
 \left[(8d_2-3d_3)+(d_3-2d_2)(3-\chi_1(U_P))\right].
$$
Here $d_i=r_{(i-1)/2}-r_0$. Also $\langle J_1h,T^2J_1h\rangle=\int W|u|^2$. The cancellation is exact for every $\beta>0$, all bulk volumes and every exterior wavefunction.

For a positively oriented link of $P$, condition on all the other links in the spatial integral $W |u|^2$. The Wilson action of its four spatial staples gives a density $e^{qv\cdot b}$ on the unit quaternions $v\in S^3$, where $0\le q\le4\beta$ and $|b|=1$. The multiplier $|u|^2$ is independent of the chosen link. For some unit $a$ fixed by the other links, $\chi_1(U_P)=4(v\cdot a)^2-1$. Write $q_n(z)=I_{n+1}(z)/I_n(z)$. By an angular integration by parts, the transverse eigenvalues of $E[vv^\top]$ are $q_1(q)/q$ and the longitudinal eigenvalue is $1-3q_1(q)/q$. This also follows by applying the Hessian of the spherical partition $2I_1(q)/q$. The Bessel recurrence gives $q_1(q)/q=1/(4+q q_2(q))\in[1/(4+q),1/4]$, continuously at $q=0$. The ratio $0<q_n(z)<1$ for $z>0$ follows by integrating $e^{zt}(1-t^2)^{n-1/2}$ over $[-1,1]$ and writing $q_n(z)$ as the mean of $t$. Hence uniformly in every staple and exterior wavefunction,
$$
 E[3-\chi_1(U_P)\mid\text{other links}]\ \ge\ {12\over4+q}\ \ge\ {3\over1+\beta}.
$$

The SU(2) fusion formula for three low spins and $I_{n-1}-I_{n+1}=2n I_n/\beta$ give, with $n=2j+1=1,2,3$,
$$
 r_j=3-12q_n(\beta)/\beta+4(n-2)(n-1)/\beta^2 .
$$
The $n=1$ extension includes a canceling $I_{-1}=I_1$ term. The standard fixed-index Laplace expansion of the modified Bessel function (or two terms of Watson's lemma in $I_n=e^\beta\pi^{-1}\int_0^2e^{-\beta z}T_n(1-z)/\sqrt{z(2-z)}\,dz$) gives
$$
 q_n=1-(n+\tfrac12)/\beta+(4n^2-1)/(8\beta^2)+O(\beta^{-3}).
$$
Here $n=1,2,3$ are fixed so the error constant is volume-independent. Taylor expansion of the analytic amplitude near zero and an exponentially small remainder on $z\ge1$ justify the displayed order. Thus $d_3-2d_2=8\beta^{-2}+O(\beta^{-3})>0$ and $8d_2-3d_3=O(\beta^{-4})$. There exists a fixed $\beta_0$ such that for all $\beta\ge\beta_0$
$$
 J_2^\dagger B'J_2-J_1^\dagger B'J_1-\operatorname{Re}(J_1^\dagger B'J_3)
 \ \succeq\ {4\gamma\over\beta^3}\,J_1^\dagger T^2J_1 .
$$
The real part of an operator denotes its Hermitian part. This supplies a localized Wilson transfer comparison with only spins $0,1/2,1$ and a polynomial coefficient at $\beta_N=4\log N$. It does not control the additional powers of the *full* transfer separating two macroscopic time slabs, or provide the fixed-mass Wilson-Majorana defect.

## Optimal cost of the earlier scalar domination test

Take the complete joint spin subspace $s=\sum_b h_b r_{j_b}\ge54$ in the one-slice kinetic transfer. This is the route that individually dominates $\|F\|_\infty+|c|\le108$. Let $m=\max_z w_z$, $y_b=(2j_b+1)/\beta$, and $\beta\ge16$. SU(2) fusion and the Bessel recurrence bound $r_j\le3+2y_b+4y_b^2$, with the $j=0,1/2$ endpoints also bounded by 3. (The preceding exact recurrence with $q_n\ge0$ even gives $r_j\le3+4y_b^2$ for $n\ge2$.) For $y_b\le 3/4$ use $r_j\le27/4$, and otherwise $r_j\le27/4+(20/3)y_b^2$. Thus $\sum_{y_b>3/4} y_b^2\ge81/(80m)$. Write $H$ for the square root of this sum.

The product of link vacuum eigenvalues normalizes $K$ to have norm one. Its eigenvalue on the chosen spin assignment is $\prod_b I_{2j_b+1}/I_1$. If $n=\beta y_b>3\beta/4$, the last at least $n/8$ factors in $I_1/I_n=\prod_{k=2}^n I_{k-1}/I_k$ are at least $2k/\beta\ge7y_b/4\ge(1+y_b)^{1/3}$; all earlier factors exceed one. The elementary monotonicity of $\log(1+y)/y$ gives
$$
 -\log(K/K_{\rm vac})\ \ge\ \tfrac{\beta}{24}\sum_{y_b>3/4}y_b\log(1+y_b)
 \ \ge\ \tfrac{\beta}{24} H\log(1+H),\qquad H\ge9/\sqrt{80m}.
$$
This is an operator norm bound on the entire specified joint sector, also on its Gauss-invariant part. Conversely choose a square through a maximizing site with the smallest integer spin dimension $n\ge3+3\beta/\sqrt m$. The four occupied edges have total weight $\ge2m$; the recurrence lower bound $r_j\ge4(n-2)(n-1)/\beta^2$ gives $s\ge72$. Since $I_n\ge(\beta/2)^n/n!$, $I_1\le e^\beta$, its negative log cost is at most $4\beta+4n\log(2n/\beta)$. For a fixed smooth physical profile with $m\asymp N^{-3}$ at $\beta_N=4\log N$, the optimal log loss of the old scalar-domination strategy is therefore $\Theta(N^{3/2}(\log N)^2)$ already on one kinetic step. Polarization bypasses that strategy without inferring an upper bound on actual gauge correlations.
