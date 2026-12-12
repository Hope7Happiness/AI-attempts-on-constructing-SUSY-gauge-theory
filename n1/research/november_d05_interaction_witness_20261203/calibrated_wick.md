# Complete Wick subtraction with measured two-point data

Fix the path rule and the two stars before evaluating their covariance. On the finite torus take the 48 positively oriented elementary plaquettes in two stars on the same spatial line, at temporal distance $3\le p\le\beta^{1/1000}$ on the shorter arc. Our claims concern the signed angular window and the pure law in [mesoscopic.md](mesoscopic.md). For all sufficiently large cutoffs a genuine finite-dimensional Gaussian can be calibrated with the **actual** rooted two-point functions on this roster. For the adjoint star $S$, its full connected composite prediction satisfies
$$
 \left|\beta^2\operatorname{Cov}(S_0,S_p)
       -96\sum_{P\ni0,\,Q\ni pe_0}h_{PQ}^2\right|
 \le C(\log\beta)^2\left(\beta^{-1/96}+(p+1)\beta^{-1/48}\right).
$$
The fraction of the measured two-star covariance left after Wick subtraction tends uniformly to zero throughout this window. The relative claim uses the $c p^{-8}$ lower estimate specifically for the star. Other quadratic polarizations below have an absolute error bound.

## Rooted calibration

Write $U_P=q_P I-i\sigma\cdot v_P$. Transport $\sqrt\beta v_P$ to a single root at the first star according to one deterministic path per face, using the adjoint representation; denote the resulting vector by $V_P$. Use paths from the root to the second center along the straight temporal segment and short paths from the respective center to each plaquette anchor. Paths at every translated pair are their translates. Relative transports are induced by these same paths, using the reverse of the first path and the second path. Their lengths are at most $2p+C$ (common segments can be canceled). Each star's sum of squared vector norms is independent of those paths. Gauge invariance at the common root gives $\langle V_P^a\rangle=0$ and $\langle V_P^a V_Q^b\rangle=\delta_{ab}h_{PQ}$, where
$$
 h_{PQ}=\tfrac13\langle V_P\cdot V_Q\rangle .
$$
Each calibration observable is a separate color-singlet two-point insertion, including its fixed parallel transport, on the same signed denominator. The measured four-point reading is absent from this prescription.

Let $\Pi_N$ be the one-color periodic Maxwell curl projection in the same based-face convention. Define
$$
 \varepsilon_N(p)=(\log\beta)^2[\beta^{-1/96}+(p+1)\beta^{-1/48}].
$$
Then $\max_{P,Q}|h_{PQ}-\Pi_N(P,Q)|\le C\varepsilon_N(p)$, including both diagonal blocks. To prove this, use radial projection onto the ball of radius $\sqrt B$, $B=512\log\beta$, and the box/source argument of [mesoscopic.md](mesoscopic.md). The dot of two clipped vectors has magnitude at most $B$ and Lipschitz constant at most $2\sqrt B$ with the transport held fixed. On the retained tree-gauge configurations every link is within $C R$ of the identity, $R=C b_{\rm box}^4\sqrt{\log\beta/\beta}$. The adjoint transport differs from identity by at most $C(p+1)R$ by telescoping isometries. Replacing it inside the clipped dot costs at most $C B(p+1)R$. All paths fit in a single box for the retained translates. Once the transport is replaced, the linear Gaussian comparison test depends only on the two faces; hence its translate overlap stays bounded independently of $p$. Both signs of the bounded source satisfy the same pressure estimate. The tail, per-volume error, boundary, concentration, expectation replacement and signed-normalization bounds of the two-star proof apply; $B(p+1)R$ is absorbed in $C\varepsilon_N(p)$. Single-face exponential moments bound the clipping loss for dots by Cauchy–Schwarz. The unclipped real signed observable has size at most $\beta$, so conversion from absolute measure costs at most $C\beta e^{-c\beta^2}$. In the Maxwell comparison the dot expectation divided by three is precisely $\Pi_N(P,Q)$.

## Positivity of the measured covariance

In the lattice face Hilbert space write $d$ for the oriented link-to-face curl. Extend a vector $u$ on the 48 plaquettes by zero. Each elementary square incident at a center has two outer edges opposite the center. Each such edge occurs in just that square among all faces of its star. Distinct stars have disjoint link supports when both arc distances are at least three. Consequently $\|d^*u\|^2\ge2\|u\|^2$. At each momentum, $\|d(k)\|^2\le\sum_\mu|e^{ik_\mu}-1|^2\le16$, and $\Pi_N$ projects onto the range of $d$. Thus $d d^*\preceq16\Pi_N$ and the 48-face compression of $\Pi_N$ is at least $I/8$. This is a property of this separated elementary-face roster.

The actual $h$ is real and symmetric. Its operator distance from that Maxwell compression is at most $48C\varepsilon_N(p)$. Eventually $h\succeq I/16$ uniformly even for the signed sea. Take the ordinary centered 144-dimensional real Gaussian with covariance $h\otimes I_3$. Its quadratic star covariance is exactly $2\cdot3\sum h_{PQ}^2$ in squared-vector units. Returning to $\beta S$ multiplies this covariance by $16$. Boundedness of the measured two-point entries and the absolute Maxwell comparison for $\beta^2 C_N(p)$ prove the claimed subtraction. Positivity here certifies the finite roster with the measured covariance. It makes no assertion of Gaussianity for the joint gauge and link fields.

## Other local quadratic color singlets

Fix bounded complex coefficients $A_{PQ},D_{LM}$ on the leaves of the individual stars, independently of the four-point reading. Write $O_A=\sum A_{PQ} V_P\cdot V_Q$ and define $O_D$ at the other center with the same rooted variables. In the bilinear covariance convention (conjugate the second test coefficients if that is its definition), the full Gaussian connected part is
$$
 3\sum_{P,Q,L,M} A_{PQ}D_{LM}
       (h_{PL}h_{QM}+h_{PM}h_{QL}).
$$
The corresponding signed connected expectation differs by at most $C_{A,D}\varepsilon_N(p)$. In the two independent one-star readings subtract the product of the means. For the product reading clip its four vectors and repeat the boxed estimate with supremum $CB^2$ and Lipschitz constant $CB^{3/2}$. Common transport from the other center cancels identically inside its color singlet, leaving only bounded-length paths within each local dot. Replacing these paths on the retained box therefore costs $CB^2 R$, which is absorbed by the same error. The four-vector clipping tail follows from the same one-star exponential moments. The Maxwell color contractions give the displayed formula with $\Pi_N$; replacing all its entries by the calibrated $h$ costs $O_{A,D}(\varepsilon_N(p))$. Linear clover curvature polarizations squared at a site, including a bare highest-weight curvature square, are covered in these raw lattice units. The renormalized semi-chiral composite in PR #283 requires the independently specified mixing and contact prescriptions in [semichiral.md](semichiral.md). The entire growing separation window still tends to zero in physical units.
