# Pointwise massless spectral density at the local curvature scale

Issue #305, C14/E07. Li Botao, operator. OpenAI Codex, calculation. Input main `0144c427bcbb9628a85694cc5dbf70716f791fd1`. Use the original thermal torus of side $N$, the [November Wilson shifts](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L37-L48) and [half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64). For an admitted field let $E$ be the spectral projection of $|D|$ onto $[0,t]$, $0\le t\le1$, and $P_x$ the projection onto the twelve spin-color coordinates at a site $x$. For an integer $1\le R\le N/8$ let $B$ be the coordinate cube of radius $R$ about $x$ on the torus. Then
$$
 R^2\max_{p\subset B}\|1-\operatorname{Ad}U_p\|\le1
 \quad\Longrightarrow\quad
 \operatorname{Tr}(P_x E P_x)\le C(t+R^{-1})^4 .                              \tag{1}
$$
The maximum is over elementary faces. One may choose a different qualifying radius at each observed site and sum (1) over an arbitrary field-dependent set. This bounds the weight of the whole band there, including its exact zeros. No spectral count or regularity assumption on any extension of the physical field enters the hypothesis.

### Free thermal inverse

Write $H=\mathrm{chir}\,D$, so $H=H^*$ and $H^2=D^*D$. Write $H_{\rm free}$ for the same Hermitian half overlap with identity links. For $1/N\le m\le1$, its inverse at imaginary spectral parameter obeys, in counting norms on the fine sites with Euclidean fiber norms,
$$
 \|(H_{\rm free}-im)^{-1} f\|_q\le C m^{-1/3}\|f\|_p,
 \qquad (p,q)=(2,3),(3,6),(6,\infty).                                      \tag{2}
$$
Here $i^2=-1$. In the [free symbol](ward_mass_compact_residue.md), $D=(1+(b-1+i\gamma\cdot\sin p)/\sqrt{(b-1)^2+|\sin p|^2})/2$ with $b$ the sum of $1-\cos p_\mu$ over the four axes. The denominator is at least one. The only zero of $|D|$ on the momentum torus is the origin, its singular value bounded above and below there by constant multiples of $|p|$ by the linear Clifford term. The symbol is smooth with bounded derivatives of all fixed orders. On a smooth dyadic annulus $|p|$ of order $h\ge m$ the inverse symbol $(H_{\rm free}+im)/(|D|^2+m^2)$ and its derivatives of order $k$ are bounded by $C_k h^{-1-k}$. On the innermost ball of radius of order $m$ use $h=m$. Indeed the numerator on that ball or shell is bounded by $Ch$, with higher derivatives bounded; the scalar denominator is at least $c h^2$, has first derivative bounded by $Ch$ and higher derivatives bounded. The remaining momenta away from zero form a smooth piece at $h=1$.

Multiply by a smooth partition subordinate to these sets, with derivatives bounded by $C_k h^{-k}$. Integration on the continuous Fourier torus, followed by integration by parts up to a fixed order $l\ge8$ in a coordinate of largest separation, bounds each inverse Fourier coefficient at displacement $z\in\mathbb Z^4$ by $C_l h^3(1+h|z|)^{-l}$. The thermal sampled kernel is the periodization with the temporal signs, by absolute convergence. On representatives in $[-N/2,N/2]^4$, the terms with translation vectors of maximum norm at most one (in period units) have the same bound in terms of the shortest displacement. The farther period images contribute at most $C_l h^3(hN)^{-l}$. Thus the counting $\ell^{6/5}$ norm on the torus is at most $C h^{3-4/(6/5)}=C h^{-1/3}$ on each piece; for the farther images use $hN\ge1$. Summing this geometric progression from $h=m$ to one and applying convolution Young's inequality gives (2).

### Three local steps

Inside the cube take axial tree frames formed by coordinate-ordered paths from one corner. Closing a nearest-neighbor edge against its two tree paths commutes this edge past at most $8R$ transverse steps. Each interchange inserts one conjugated plaquette or its inverse in the cube. Telescoping unitary factors therefore bounds every framed link chord by $8/R$ under the hypothesis of (1). The thermal sign can be trivialized inside this contractible cube and the seam placed outside it. Extend the site frames arbitrarily outside the cube. Extend its framed links by identity on the remaining bonds, giving a reference stencil differing from the free Wilson stencil by $C/R$ in absolute row and column sums. For large $R$ this implies a common sign contour with fixed positive gap by the free Wilson gap; the original field already has that gap by admissibility. Bounded $R$ is covered in (1) by the twelve-dimensional site bound.

For clarity let $H_{\rm ext}$ denote the Hermitian half overlap of this extension. Its kernel difference from $H_{\rm free}$ has row and column sums at most $C/R$, also with a fixed small exponential weight in fine distance. Indeed the Wilson stencil difference has this bound with the weight, and the sign resolvent identity multiplies it on both sides by contour resolvents. These have uniformly bounded weighted row and column sums by conjugation with a small exponential distance weight followed by summation of the resulting pointwise exponential with a smaller exponent. The original and extended overlap kernels agree to error $Ce^{-cR}$ in row and column sums after left restriction to the inner three quarters of the cube. For the row bound and the column bound alike, insert the Wilson stencil difference in the contour identity. The path from the observed side to that stencil spans at least a fixed fraction of $R$. Keep half of the exponential for the distance and sum the remaining two exponential kernels. Both conclusions hold on each $\ell^p$ by interpolation.

Take nested real cutoffs with values in $[0,1]$ about $x$, each supported where the preceding cutoff equals one with a collar of width $cR$, all inside the inner three quarters. Use three transitions of slopes at most $C/R$ and an outer cutoff bounded by one. The innermost cutoff equals one at $x$. For any successive inner and outer cutoffs $\chi,\chi'$, the operator
$$
 H_{\rm free}\chi-\chi H
 =[H_{\rm free},\chi]+\chi(H_{\rm free}-H)
$$
has norm at most $C/R$ on each $\ell^p$, by the weighted kernel bounds, the Lipschitz bound, the local extension and the preceding comparison. Multiplication on the right by $1-\chi'$ leaves norm at most $Ce^{-cR}$. For the commutator this follows because a contributing kernel entry then has separation at least $cR$ if the left or right factor of $\chi$ is nonzero. For the second term it follows from the separation of the two cutoffs and the uniform exponential kernels.

Set $m=t+1/R$. If $m>1$ the site bound suffices. Otherwise $m\ge1/N$. On the full band $E$ the operator $H$ has norm at most $t$ and commutes with $E$. For the three pairs in (2), applying the free inverse to $(H_{\rm free}-im)\chi E$ gives
$$
 \|\chi E\|_{2\to q}
 \le C m^{-1/3}\big[(R^{-1}+t+m)\|\chi'E\|_{2\to p}+e^{-cR}\big].         \tag{3}
$$
In fact the term $\chi(H-im)E$ factors through $\chi E$ on the band with right norm at most $t+m$, and $\chi=\chi\chi'$. For the other term use $\chi'+(1-\chi')$ on the right and $\|E\|_{2\to p}\le1$ for $p\ge2$ in counting norms. Starting with norm at most one in $\ell^2$, three applications yield $\|P_x E\|_{2\to2}\le C m^2$; the exponentially small errors are absorbed since $m\ge1/R$. The last site norm is bounded by the full $\ell^\infty$ norm with the specified Euclidean fibers. Finally $P_x E P_x=(P_x E)(P_x E)^*$ has at most twelve eigenvalues. This proves (1).

For example, on a region buffered at radius $\lfloor\rho N\rfloor$ with $0<\rho<1/8$ and the stated curvature bound, any subset of $v$ sites carries at most $C_\rho v(1+K)^4/N^4$ of the entire band at $t=K/N$. This holds also for a subset selected after observing the field and its eigenvectors. The gauge average on regions with small curvature radius and the inverse powers at strictly positive poles remain open.
