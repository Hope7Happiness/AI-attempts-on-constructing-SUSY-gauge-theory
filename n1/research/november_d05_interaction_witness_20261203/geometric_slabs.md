# Fixed smooth physical slabs and a transfer comparison

Fix a unit spatial three-torus and physical time circle. In the signed angular window and pure law of [the point-star estimate](mesoscopic.md), choose two nonnegative smooth time profiles of integral one whose supports have a fixed gap on both arcs. Normalize their samples separately at every cutoff. There exists a single nonnegative smooth spatial profile supported in a ball of any prescribed radius about the spatial sampling origin, fixed before examining a covariance, for which the original smeared adjoint stars satisfy
$$
 c q^{-8}\exp[-C N/q-C(1+\log N)^2]
 \ \le\ \beta^2 C_{w,N}(f,g)\ \le\ C,
 \qquad q=\lfloor(\beta^{1/1000}-2)/2\rfloor .
$$
Consequently $N^{-1}\log(\beta^2 C_{w,N}(f,g))\to0$ on both ensembles. Physical units are obtained by rescaling the box to fixed side length. The constants may depend on the fixed data. The estimate is uniform in the signed mass for $3\mid N$, $\beta=4\log N$, $|m|\le1/2592$ and $m\ge-b/\beta$ at fixed $0<b<77/100$. The limit concerns the exponential rate in $N$. The explicit lower bound tends to zero faster than every inverse power.

## Construction of the common spatial test

Choose an even, nonnegative smooth bump $\phi$ of unit integral on $\mathbb R^3$, supported in half the chosen ball about the origin. Write $\phi_j(x)=2^{3j}\phi(2^j x)$, periodize, and reflect by $\widetilde\phi_j(x)=\phi_j(-x)$. Define
$$
 w=\frac1{A}\sum_{j\ge0}e^{-j^2}\phi_j*\widetilde\phi_j,
 \qquad A=\sum_{j\ge0}e^{-j^2}.
$$
Every derivative converges uniformly since its $j$th unweighted norm is bounded by $C_k 2^{(3+k)j}$. The profile is smooth, supported in the chosen ball, nonnegative and of integral one. For $k\in\mathbb Z^3$, its Fourier coefficient is $A^{-1}\sum_j e^{-j^2}|\widehat\phi(2^{-j} k)|^2$. Since $\widehat\phi(0)=1$, choosing the first $j$ with $2^{-j}|k|$ in a fixed ball about zero yields
$$
 \widehat w(k)\ge c e^{-C(1+\log(2+|k|))^2}.
$$
The Fourier convention uses $e^{-2\pi i kx}$. The ball is centered at the sampling origin. A preassigned off-grid translation can introduce phases in the alias sum below, so its lower bound is asserted for this centered choice.

Let $w_N(z)=w(z/N)/\sum_yw(y/N)$, and take the discrete transform without a prefactor. Absolute Fourier convergence gives
$$
 \widehat w_N(k)=\frac{\sum_{a\in\mathbb Z^3}\widehat w(k+Na)}
                       {\sum_{a\in\mathbb Z^3}\widehat w(Na)}.
$$
The denominator belongs to $[1,w(0)]$. With a representative $|k|\le\sqrt3 N/2$, the numerator dominates its $a=0$ term. The minimum of $|\widehat w_N|^2$ is at least $c e^{-C(1+\log N)^2}$ on the whole spatial dual lattice. The tests are fixed smooth physical functions. Sampling changes their finite normalizations only.

## Transfer with two spatial centers

For $2<p<N-2$ let $K_p(x,y)$ be the real connected two-star kernel. Spatial translation invariance makes it a convolution matrix. For arbitrary complex $u_x$ the form $\sum\bar u_x K_p(x,y)u_y$ is the squared Hilbert–Schmidt norm from the positive two-cut transfer divided by the thermal trace: insert $B'_u=\sum_x u_xB'_x$ at one mark and its adjoint at the other. This holds on the full canonical signed sea as well as pure Wilson theory. Thus the finite Fourier eigenvalues $\kappa_p(k)$ are nonnegative, with
$$
 C_{N}(p)=N^{-3}\sum_k\kappa_p(k),\qquad
 C_{w,N}(p)=N^{-3}\sum_k |\widehat w_N(k)|^2\kappa_p(k).
$$
The profile estimate gives the lower bound times $C_N(p)$; positivity and $|\widehat w_N|\le1$ give the upper bound $C_{w,N}(p)\le C_N(p)$. The spectral formula is symmetric in $p$ and $N-p$. The common-time profiles give a convex combination of these estimates over lags whose distances on both arcs exceed a fixed multiple of $N$. The moment bound in the point-star calculation gives the stated uniform upper estimate. Multiplication by any fixed power of $N$ or $\log N$ preserves the zero exponential rate. It cannot turn the displayed lower estimate into a positive cutoff-uniform constant.

## How much follows from local data

The following auxiliary positive transfer keeps the entire fixed-window local law asymptotically and suppresses the star autocorrelation at physical separations. It tests the inference from short-distance data. The marked object in the preceding bound is always the unmodified signed Wilson–Majorana star.

Take $M=\lceil e^{\sqrt N/4}\rceil$ mutually independent copies of the *pure* Wilson lattice on the same periodic torus. Independently introduce a cyclic chain of time-slice labels $i\in\{1,\ldots,M\}$ with stochastic, positive self-adjoint transfer $P=\Pi+s(I-\Pi)$, $\Pi_{ij}=1/M$ and $s=e^{-1/\sqrt N}$. The circle probability of a label path is its product of transition weights divided by $\operatorname{Tr}P^N$. At marked time $t$, read the complete star of copy $i_t$ at that center. This is a bounded observable supported on the two neighboring temporal slabs and its central label. The underlying positive thermal transfer is the tensor product of the independent pure transfers and $P$; the mark can equivalently be sliced with projectors onto the central label. All copies have identical one-star expectations.

Condition on the labels. Distinct selected copies yield the product of the two means; equal labels yield the original two-star expectation. Since $P^n=\Pi+s^n(I-\Pi)$, at any pair of spatial positions the exact multiplier of the original connected kernel is
$$
 D_N(p)=\Pr(i_0=i_p)=
 \frac{[1+(M-1)s^p][1+(M-1)s^{N-p}]}
      {M[1+(M-1)s^N]} .
$$
This identity applies after spatial smearing as well. Direct multiplication gives
$$
 \Pr(i_t\ne i_{t+1})=
 \frac{(M-1)(1-s)(1-s^{N-1})}{M[1+(M-1)s^N]}\le 1-s .
$$
The joint law of any number of selected marks with mark times in an interval of $L$ steps differs from that of one pure copy in total variation by at most $L(1-s)$. Couple the selected data to the copy selected at the first time. On the no-switch event the marks agree exactly, including their joint spatial law. In particular the growing window of the point-star estimate preserves the normalized local limit and the same $p^{-8}$ upper and lower bounds. For unbounded rescaled polynomials of any fixed degree, the same conclusion at fixed lag follows by Hölder and the uniform local moment bounds for each copy, since the label path is independent of the copies. The all-orders local statement here refers to gauge marks.

For $\delta N\le p\le(1-\delta)N$, expansion of the numerator yields $D_N(p)\le M^{-1}+2e^{-\delta\sqrt N}+M e^{-\sqrt N}$. This bound holds uniformly for every pair of times in two physically separated supports. The original normalized projections have bounded two-star second moments. Hence every fixed polynomial or logarithmic normalization of the resulting separated star covariance tends to zero. The auxiliary construction exhibits the loss of physical-scale information even with a positive thermal transfer and all the local Wilson gauge distributions on bounded time windows. It establishes no upper bound on the actual physical Wilson covariance. Determining whether the signed ensemble carries adequate normalized weight at temporal transition energies of order $N^{-1}$, at spatial momenta surviving a fixed physical smear, still requires a dynamical argument. The mixed star–gluino test additionally needs a matrix element with the mass insertion and the independent operator matching.
