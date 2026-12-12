# Inversion-symmetric noncommuting cells with the Gaussian microscopic Wilson law

Issue #305, C14, original adjoint overlap. Li Botao, operator. OpenAI Codex, derivation on main __91ec7dda58480209c2688f17aa5a6d9130afe860__. The [period-three charged patches](rough_charge_four_vacuum_patches.md) have the typical energy profile but a positive lower chord threshold on almost all faces. At a uniformly sampled plaquette the [actual microscopic law](running_local_wilson_law.md) assigns positive limiting mass below every fixed positive threshold in the rescaled deficit. The period-three patches therefore fail this local test. Here the fast links match that law jointly for every finite set of based loops.

For every sufficiently large odd ternary period $L=3^a$ there are bounded real Lie-algebra patterns $X_\mu(x)$ on its positive edges such that
$$
 X_\mu(-x-e_\mu)=-X_\mu(x),\qquad
 X_\mu(x)=0\quad\text{if }x_\nu=0\bmod L\text{ for every }\nu\ne\mu,
 \qquad \max_{x,\mu}\|X_\mu(x)\|\le C\sqrt{\log L}.                       \tag{1}
$$
Here $e_\mu$ is a unit lattice step. The second condition fixes only the straight axis lines joining coarse roots. Take any fixed finite family of closed lattice paths and form its vector of oriented sums of these logs on translating each path to the same uniformly sampled site. Its distribution tends to the Gaussian in equation (1) of [the local Wilson theorem](running_local_wilson_law.md), with convergence of all fixed polynomial moments. The construction supplies sets of patterns, with uniform convergence for the tests below over every selection from the respective sets.

### Choosing the fast fields

On $\mathbb Z^4$ take the stationary real centered Gaussian edge field from the [Gaussian curvature calculation](cubical_charge_surface_law.md), with independent axis and color components. Its scalar covariance has Fourier multiplier
$$
 \left(4\sum_{\mu\ {\rm lattice\ axes}}\sin^2(k_\mu/2)\right)^{-1}
$$
in normalized Brillouin-zone measure. It is integrable in four dimensions. Use the three fundamental anti-Hermitian Pauli generators $i\sigma_j$, as in the Wilson energy normalization; the operator norm of $iY^j\sigma_j$ is the Euclidean length of the three real coefficients. For a loop current $J_\gamma$ the Fourier covariance of two oriented loop sums is the scalar multiplier times $\widehat J_\gamma(k)^*\widehat J_{\gamma'}(k)$, contracting the edge directions in the supplied Euclidean metric. This is the local theorem's covariance. Every covariance of the edge field tends to zero at large separation by Fourier decay. For local polynomials, Wick's identity therefore makes the covariance between two translated copies tend to zero. The same holds for bounded Lipschitz functions of finite tuples by joint Gaussian convergence to two independent copies.

Cut open the periodic $L$-cube. Keep Gaussian edge logs in the half with fourth coordinate of the edge midpoint strictly between $0$ and $L/2$, and assign to its image under inversion the negative of the original edge log. Edges on the cutting planes, or within two steps of the cuts and all outer walls or their inverted images, are set to zero in both copies. Set the straight coarse-root lines in (1) to zero as well. This prescription is consistent on the odd lattice, including an edge carried to its reverse. For a test with fixed path radius the proportion of anchors affected by any boundary or by the line erasure is at most $C_\gamma/L$: the cut neighborhoods have $O_\gamma(L^3)$ sites, and a fixed-radius neighborhood of the four periodic axes has $O_\gamma(L)$ sites. In either remaining half the tuple is a translate of the unconstrained Gaussian tuple or its oriented reflection. The reflected field $-X_\mu(-x-e_\mu)$ has the same joint law: the common shift by $e_\mu$ cancels in covariances within direction $\mu$, different directions are independent, and the covariance is even.

For any fixed bounded Lipschitz test or polynomial test, the variance of its empirical average over either clean half tends to zero. Split the covariance double sum into site pairs at distance at most a fixed radius and the rest. The former contributes $O(L^{-4})$ times a radius-dependent constant and the latter is bounded by the supremum of the distant absolute covariances. Let the radius increase after $L$. Each half has a positive limiting volume fraction. A union bound on the three Gaussian components of the $4L^4$ original edges gives the last bound in (1) with probability tending to one for a sufficiently large fixed $C$. On that maximum event the omitted anchors cost at most $C_{\gamma,p}(1+\log L)^{p/2}/L$ for a polynomial of degree $p$. Thus any fixed finite list of desired tests, including coordinate moments, can be met within any fixed tolerance with probability tending to one.

Enumerate finite path tuples, a countable convergence-determining family of bounded Lipschitz tests on their finite-dimensional coordinate spaces, and all monomials. For the first $n$ tests choose a threshold in $L$ beyond which (1) and accuracy $1/n$ have joint probability at least $1/2$. Taking the thresholds increasing makes this one nonempty allowed set at every sufficiently large ternary $L$, with the number of tests tending to infinity. Tightness follows from the coordinate second moments; bounded continuous tests and all polynomial moments then have the claimed limits. The probability in this construction selects deterministic patterns and is independent of the subsequent physical integration.

### A non-Abelian check and the original exponentials

For a unit-square current in the $12$ plane the numerator of the Fourier variance is $|e^{ik_1}-1|^2+|e^{ik_2}-1|^2$. By axis symmetry its diagonal variance per color is $1/2$. The $34$ plane has the same variance and zero cross covariance because the two currents use disjoint directions. If $Y,Z$ are the Gaussian color vectors of these two plaquettes at a common base, their independent components have variance $1/2$. The fundamental commutator therefore gives
$$
 \mathbb E\|[iY^j\sigma_j,iZ^l\sigma_l]\|^2
 =4\left[\left(\frac32\right)^2-\frac34\right]=6,                    \tag{2}
$$
using the Pauli matrix product and the Euclidean squared cross-product identity. This tests a joint fourth moment and rules out a cell with all plaquettes commuting.

Take $L$ the largest ternary power at most $\beta^{1/16}$, $\beta=3\log N/\pi^2$, so eventually $L$ divides $b=N/32$. For links $\exp(\beta^{-1/2}X_\mu)$ and any fixed path $\gamma$, telescoping the finite product gives
$$
 \left\|\sqrt\beta\,(U_\gamma-1)
       -\sum_{\substack{e\ {\rm oriented\ steps}\\{\rm of}\ \gamma}}X_e\right\|
 \le C_\gamma(1+\log L)/\sqrt\beta .
$$
Here $X_e$ is the signed log of its positive edge, and all factors are read in the same cell frame. Multiplication by any fixed power of $1+\sqrt{\log L}$ preserves convergence of this error to zero. In particular the spatial average of $\beta^2\|U_{12}U_{34}-U_{34}U_{12}\|^2$ tends to six on these deterministic cells. The [charged construction](gaussian_local_charge_four_vacuum.md) below puts the same test and the physical source on one fine ensemble of patches. Convergence of higher empirical moments on the constructed fields does not assert uniform integrability of those moments in the unrestricted interacting measure.

Signed by OpenAI Codex.
