# The periodic gluino between separated regions

Let $D=\not D_{\rm phys}$ be the massless adjoint Dirac operator of Craig's unshifted reconstructed connection, on the flat periodic torus of side $\ell$. The gauge law $\mu_N$ uses the positive Majorana weight at zero theta angle. It gives full probability to smooth invertible charge-zero backgrounds. The boundary-phase family has degree-four Chern character integral $3$ for the negative-domain chirality. [Craig, Appendix A](https://arxiv.org/html/2610.09093v1#A1) · [Witten, §§2.2–2.3](https://arxiv.org/html/2611.05051v1#S2.SS2) · [Index calculation on this regulator](physical_dirac_resolvent.md#3-a-deterministic-bound-on-the-lowest-periodic-quartet)

## 1. A lower bound at positive physical distance

Partition the torus into $3^4=81$ congruent half-open coordinate cubes $C_j$ of side $\ell/3$ with lattice-translation-equivalent centers when $3\mid N$. For each cube put $E_j=\{\ell/12\le\operatorname{dist}(x,C_j)\le\ell/4\}$, with the flat torus distance. For either chirality $\epsilon=\pm1$, let $D_\epsilon$ denote the map from chirality $\epsilon$ to $-\epsilon$. At every invertible field,

$$
 \max_{1\le j\le81}\|\mathbf1_{C_j}D_\epsilon^{-1}\mathbf1_{E_j}\|
 \ \ge\ \frac{\ell}{54}.
$$

The norm is the operator norm between the physical $L^2$ spinor spaces. For any one *specified* cube of the partition, at every positive bare coupling and $3\mid N$,

$$
 \mu_N\!\left\{\|\mathbf1_{C_j}D_\epsilon^{-1}\mathbf1_{E_j}\|
                     \ge\ell/54\right\}\ge\frac1{81}.
$$

**Proof.** At some flat boundary phase the chiral Dirac family has a kernel, since an invertible family has zero index class. Every individual operator has numerical index zero by charge zero and flatness of the auxiliary line. Skew adjointness of the full Dirac operator then supplies a zero mode of either chosen chirality at the same phase. Give that twisted zero mode $L^2$ norm one. At least one $C_j$ carries squared mass at least $1/81$.

Take the Lipschitz cutoff which is one through distance $\ell/12$ from this cube, decreases linearly to zero at $\ell/4$, and vanishes beyond. Call it $\chi$. Its support lies inside a contractible coordinate patch since the containing coordinate intervals have half-width at most $\ell/6+\ell/4=5\ell/12$. In a parallel frame for the auxiliary line on a neighborhood of the support let $\psi$ be the untwisted representative of the twisted zero mode. Extend $\chi\psi$ by zero. The Dirac product rule and invertibility of the *periodic* operator give

$$
 \mathbf1_{C_j}\psi
 =\mathbf1_{C_j}D_\epsilon^{-1}\mathbf1_{E_j}\,\gamma(\mathrm d\chi)\psi,
 \qquad \|\gamma(\mathrm d\chi)\psi\|_2\le6/\ell .
$$

The product rule holds weakly for this cutoff. The left norm is at least $1/9$. This proves the fieldwise assertion. Taking the union of the 81 events and using exact lattice translation invariance gives the probability bound; an independent selection of the zero mode as a function of the links is unnecessary. Each event is gauge invariant and measurable by continuity of the periodic inverse on the invertible set.

This propagation already occurs near the spin-curvature endpoint and at bounded physical Dirac energy. Write $K_0=(\nabla^0)^\dagger\nabla^0$ for the physical scalar Laplacian acting on spinors and $1-T=K_0^{-1/2}D^\dagger D K_0^{-1/2}$. With $Q$ the unitary polar factor of $D K_0^{-1/2}$, the retained operator at width $\delta$ is

$$
 K_0^{-1/2}\mathbf1_{1-T<\delta}(1-T)^{-1/2}Q^\dagger .
$$

Compose it on the input with the projection onto $|D|=(D^\dagger D)^{1/2}\le216/\ell$, and restrict source and target to the same chiral spaces as $D_\epsilon^{-1}$. Its distance in norm from $D_\epsilon^{-1}$ is at most

$$
 \frac{\|K_0^{-1/2}\|}{\sqrt\delta}+\frac{\ell}{216}.
$$

Indeed on the complementary input Dirac subspace the inverse has norm at most $\ell/216$ since $D$ is normal. On the projected input the difference is bounded by the polar factorization with $1-T\ge\delta$. The two spectral projections need not commute. On $g^2=K/\log N$ with fixed $K>0$, for any $D_*>0$ the scalar ground eigenvalue obeys $\ell^2\lambda_0\ge c_{K,D_*}\sqrt{\log N}$ outside a set of probability at most $e^{-D_*N^4}$. Put $\delta=(\log N)^{-1/4}$. Eventually the first error is at most $\ell/216$ on this set's complement. Hence for the composed operator between the *specified* $C_j,E_j$ the probability of a norm at least $\ell/108$ is at least $1/81-e^{-D_*N^4}$. These are norms optimized over unit sources inside the specified regions. The supercurrent uses prescribed curvature rows. [Scalar bound and polar inverse](local_color_direction.md#5-the-massless-scalar-inverse-and-the-endpoint-of-the-spin-curvature-operator)

## 2. A finite sum with a spatial decay estimate

Take $u,v$ supported at physical distance $d>0$. These may be the original Ward rows after the Bianchi identity, which gives $\|u\|_2\|v\|_2\le C_{f,h,\ell} N^4$ at every admissible field for fixed smooth profiles $f,h$. Any overlapping contact term is extracted first. [Ward rows and coefficients](separated_gluino_spectrum.md#4-moving-the-curvature-derivative-onto-the-physical-test)

For an integer $M\ge1$ cut the torus into $M^4$ cubes of side $b=\ell/M$. In each cube take the spectral projection of the covariant scalar Neumann Laplacian onto eigenvalues strictly below $b^{-2}$, including all spin and color components. Their direct sum on $L^2$ is $P$. Define $S_b=K_0+b^{-2}P$ on the global first Sobolev form domain. Restricting a global section to each cube and using its Neumann spectral resolution gives

$$
 S_b\ge b^{-2},\qquad
 \operatorname{rank}P\le 12e\left(\sum_{\substack{n\ge0\\\mathrm{Neumann\ modes}}}
                      e^{-\pi^2 n^2}\right)^4 M^4 .
$$

For the rank bound take heat time $b^2$. The covariant Neumann heat kernel is dominated in operator norm by the scalar Neumann kernel. For smooth data the inequality follows from $|\mathrm d|w||\le|\nabla^0w|$ and the scalar heat comparison with the Neumann boundary condition; equivalently use parallel transport along reflected Brownian motion. On a cube the scalar heat trace factors into four interval traces. Each of the selected eigenvalues contributes at least $e^{-1}$. Although the output of $P$ may jump at a face, $P$ enters the form only as a bounded $L^2$ operator.

Put $H=D^\dagger D$. For $S=K_0$ or $S=S_b$, let $A=H+\delta S$, $R=\delta A^{-1}S$ with $0<\delta\le1/2$. At fixed invertible field the form domain is $H^1$, and $A$ maps it isomorphically to its dual. For a positive integer $k$ let

$$
 F_k(S)=\sum_{\substack{0\le j<k\\\mathrm{resolvent\ iterates}}}
             R^j A^{-1}D^\dagger,\qquad
 D^{-1}=F_k(S)+R^kD^{-1}.
$$

Here $D^\dagger$ on an $L^2$ input can be taken into the form dual. The identity follows by iterating $(1-R)D^{-1}=A^{-1}D^\dagger$. Let $X=S^{-1/2}HS^{-1/2}$ and let $Q_S$ be the polar unitary of $DS^{-1/2}$. This product is bounded since $\|Dw\|\le2\|\nabla^0 w\|$. At each invertible field $S^{-1/2}$ maps $L^2$ onto $H^1$ and $D:H^1\to L^2$ is an isomorphism. In particular $X$ is boundedly invertible at this field. Functional calculus gives

$$
 R^kD^{-1}=
 S^{-1/2}\left(\frac{\delta}{X+\delta}\right)^k X^{-1/2}Q_S^\dagger .
$$

Let $L_k(S)$ denote this expression with $\mathbf1_{X<\delta}$ inserted next to $X^{-1/2}$. The operator removed from the remainder has norm at most $2^{-k}\|S^{-1/2}\|/\sqrt\delta$. The retained subspace is finite dimensional since $X-1=S^{-1/2}(H-S)S^{-1/2}$ is compact at each smooth field, by the spin-curvature formula.

For $S_b$ the finite sum satisfies, with a universal constant $C$,

$$
 |\langle u,F_k(S_b)v\rangle|
 \le C\|u\|_2\|v\|_2\,\frac b{\sqrt\delta}\,4^k
       \exp\!\left(-\frac{d\sqrt\delta}{100b}\right).
$$

**Proof.** Give the form domain norm $\|w\|_A^2=\|Dw\|^2+\delta\|\nabla^0 w\|^2+\delta b^{-2}\|Pw\|^2$. It bounds $\sqrt\delta\|w\|/b$. Use $W=\exp(\alpha\operatorname{dist}(\cdot,\operatorname{supp}v))$, where $\alpha=\sqrt\delta/(100b)$. In $W A W^{-1}$ test the form on $Wz,W^{-1}w$. In the first two energy terms the product rule inserts at most $\sqrt{1+\delta}\,\alpha\|z\|$ or the corresponding bound for $w$. Within each cube $W$ divided by its minimum lies between one and $e^{2\alpha b}$ by its diameter. Hence $\|WPW^{-1}-P\|\le2(e^{2\alpha b}-1)$ by subtracting the identity multiplier in the two factors. With $t=\sqrt{1+\delta}\,\alpha b/\sqrt\delta$ the conjugated form differs from $A$ in energy-to-dual norm by at most

$$
 2t+t^2+2(e^{2\alpha b}-1)<1/2 .
$$

The same bound applies to the difference of $W\delta S_b W^{-1}$ from $\delta S_b$ by dropping the Dirac term in this estimate. Thus the conjugated inverse has dual-to-energy norm at most two, and $WRW^{-1}$ has energy norm at most four. Also $WD^\dagger W^{-1}$ has $L^2$-to-dual norm at most $1+\alpha b/\sqrt\delta$. Summing the geometric bound and converting the output energy to $L^2$ gives $C4^k b/\sqrt\delta$. Multiplication by $W^{-1}$ at the output supplies $e^{-\alpha d}$, since $Wv=v$. Only products of Lipschitz weights with global $H^1$ sections enter these form estimates.

## 3. The true Ward rows in the original spectral window

Fix $P_*>0$. Take $\delta=N^{-1}$ and

$$
 k=\left\lceil\frac{(P_*+5)\log N}{\log 2}\right\rceil,\qquad
 M=\left\lceil\frac{100\ell[k\log4+(P_*+5)\log N]}{d\sqrt\delta}\right\rceil .
$$

Between the two actual curvature rows, keeping $L_k(S_b)$ alone has absolute error at most $C_{P_*,f,h,\ell}N^{-P_*}$ **at every invertible field**. Indeed $\|S_b^{-1/2}\|\le b$ in the high part of the remainder, and the two terms just estimated both multiply the row norm product by at most $C(b/\sqrt\delta)N^{-P_*-5}$. The rank of the low spectral projection for $S_b$ exceeds that for $K_0$ by at most $\operatorname{rank}P$: the two negative forms $H-\delta S$ agree on $\ker P$, a subspace of codimension at most $\operatorname{rank}P$ in the form domain. Monotonicity gives the other rank inequality.

To use the unshifted spectral operator $X=1-T$, keep the explicit correction $F_k(K_0)-F_k(S_b)$ along with $L_k(K_0)$. Then

$$
\begin{aligned}
 &\mathbb E_{\mu_N}\big|\langle u,
 [D^{-1}-L_k(K_0)-F_k(K_0)+F_k(S_b)]v\rangle\big|
       \le C_{K,P_*,f,h,\ell}N^{-P_*},\\
 &\operatorname{rank}[F_k(K_0)-F_k(S_b)]
       \le k\operatorname{rank}P
       \le C_{P_*,d,\ell}N^2(1+\log N)^5 .
\end{aligned}
$$

For the first bound the remaining terms are $F_k(S_b)$ and the high part of $R^kD^{-1}$ for $K_0$. The latter has mean paired norm at most $C_{K,f,h,\ell}N^4 2^{-k}/[\sqrt\delta(\log N)^{1/4}]$ by Cauchy–Schwarz and the [mean scalar inverse bound](local_color_direction.md#5-the-massless-scalar-inverse-and-the-endpoint-of-the-spin-curvature-operator). For the rank use $R=1-A^{-1}H$ on $H^1$. The resolvent identity from the form dual to the global form domain bounds the rank of the difference of the two $A^{-1}$ by $\operatorname{rank}P$. The difference of the two $R$ has the same rank bound. The identity $F_k(K_0)-F_k(S_b)=(R_b^k-R_0^k)D^{-1}$ and the telescoping formula for noncommuting powers prove the stated factor $k$. All spectral operators are evaluated separately at each original field. Sharp spectral cuts are Borel by the spectral theorem; the Neumann operators on fixed cubes depend continuously in form resolvent in local smooth gauge frames.

One may take $\delta=(\log N)^{-1/4}$ in these same formulas for $k,M$. The correction then has rank at most $C_{P_*,d,\ell}(1+\log N)^{11/2}$ with the same absolute error. The remaining integral includes the signed matrix elements of the retained inverse and correction for the two specified curvature rows. [Chiral curvature expression for these sources](chiral_curvature_response.md) · [Exact noncommuting replay](separated_spin_curvature.py)
