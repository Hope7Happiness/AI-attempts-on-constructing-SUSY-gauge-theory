# Equal-chirality supercurrents in the original massless measure

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap E07/E13. Li Botao, operator. Input main __f0b961524cd394b0227ac1d853ec60fed0bc9790__. Use the four-component bare clover supercurrent $S_\mu(x)=\sum_i\gamma(F^i(x))\gamma_\mu\lambda^i(x)$ of [the untwisted Ward identity (1)](ward20_current_and_defect.md). Here $i$ counts the three color generators $T_i=-i\sigma_i/2$, and $\gamma(F^i)=\sum_{\rho<\sigma}\gamma^{\rho\sigma}F_{\rho\sigma}^i$ is the sum over the six oriented coordinate planes. The two projectors $P_s=(1+s\,\mathrm{chir})/2$, $s=\pm1$, test the chirality of **each output current**. The fermion measure and current retain their full field content. We compute an ordered Berezin product of the two currents, as used in the Ward identity.

### Exact support and contact at every cutoff

In the uncentered massless fine theory the part of an ordered two-gluino product at equal input chirality is $-P_s C^{-1}P_s^T$ times the original vacuum Pfaffian and the site and color identities. Indeed multiplication by the centering exponential of [the fine axial source identity](onsite_axial_sources.md) removes the entire same-chirality quadratic coefficient because its axial charge is $\pm2$, whereas the [untwisted index](nonabelian_center_index.md) is divisible by four. Restoring the quadratic exponential gives $+C^{-1}$ in the left-tag source coefficient. Moving the second odd source past the first gluino to extract the raw ordered product gives the minus sign, as in [the original Berezin convention](ward_mass_response.md). The undivided identity holds through all kernel strata.

Put $K_{\mu\nu}^{s}(x;U)$ for the following spin matrix at links $U$:
$$
 K_{\mu\nu}^{s}
 =-P_s\sum_{\substack{i=1,2,3\\\mathrm{colors}}}
     \gamma(F^i)\gamma_\mu\gamma_\nu\gamma(F^i)\,C^{-1}P_s^T .
                                                                    \tag{1}
$$
The two output currents of chirality $s$ both use gluinos of chirality $-s$, since $\gamma(F^i)$ commutes with chirality and $\gamma_\mu$ anticommutes. The relations $\gamma_\nu^TC=-C\gamma_\nu$ and $\gamma(F^i)^TC=-C\gamma(F^i)$ give (1) by transposing the second row. For any bounded gauge spectator $h$, the true ordered expectation in the full massless theory therefore obeys at each pair of fine sites
$$
 \left\langle h\,P_s S_\mu(x)[P_s S_\nu(y)]^T\right\rangle
     =\delta_{xy}\,\left\langle h\,K_{\mu\nu}^{s}(y;U)\right\rangle_0 .
                                                                    \tag{2}
$$
The subscript on the right denotes the original gauge probability $p_0\,d\mu_\beta/Z_0$. The site identity uses representatives in one fundamental box, with the prescribed spinor continuation across its temporal boundary. All disjoint insertions in this chiral channel vanish exactly. The local matrix is nontrivial since $K_{\mu\mu}^{s}C=-P_s\sum_i\gamma(F^i)^2P_s$ is positive semidefinite. This statement is about the spin matrix after multiplication by the actual charge form $C$.

### The coincident coefficient on the interacting lattice

For momentum $k$ in the four-dimensional Brillouin zone write $d_\lambda(k)=e^{ik_\lambda}-1$ in a coordinate direction $\lambda$. Define the following integral for any fixed plane $\rho<\sigma$:
$$
 I=\int_{[-\pi,\pi]^4}
 \cos^2(k_\rho/2)\cos^2(k_\sigma/2)
 \frac{|d_\rho(k)|^2+|d_\sigma(k)|^2}
      {\sum_{\lambda\ {\rm directions}}|d_\lambda(k)|^2}
 \frac{d^4 k}{(2\pi)^4}.                                               \tag{3}
$$
The zero-momentum value does not affect the integral. Its integrand lies in $[0,1]$ and is positive on an open set. Permuting axes leaves $I$ unchanged. More explicitly write $x_j=\sin^2(k_j/2)$, $S=\sum_j x_j$ over the axes, and $F=(1-x_\rho)(1-x_\sigma)(x_\rho+x_\sigma)$. Under the product momentum law the one-coordinate moments of orders one through three are $1/2,3/8,5/16$, by integration of the cosine powers. Thus $\mathbb E F=1/8$ and $\mathbb E(FS)=7/32$. Cauchy--Schwarz and $x_\rho+x_\sigma\le S$ give
$$
 \frac1{14}=\frac{(\mathbb E F)^2}{\mathbb E(FS)}
 \le I=\mathbb E(F/S)\le\mathbb E[(1-x_\rho)(1-x_\sigma)]=\frac14.
$$

On $N=32\cdot 3^n$ with $\beta=3\log N/\pi^2$, the coefficient of (2) satisfies
$$
 \lim_{n\to\infty}\beta\langle K_{\mu\nu}^{s}(y;U)\rangle_0
 =96 I\, P_s\big[\delta_{\mu\nu}1-\gamma_\mu\gamma_\nu/4\big]
                C^{-1}P_s^T .                                         \tag{4}
$$
In particular the diagonal coefficient after multiplication by $C$ is $72 I P_s$. The current has its original normalization throughout.

To compute it, apply the [interacting local Wilson-loop law (1)–(2)](running_local_wilson_law.md) to the four based leaves of each clover. In its norm-one Pauli color coordinates the oriented curl of one plaquette has Fourier edge components of squared lengths $|d_\rho|^2+|d_\sigma|^2$. The four leaves are rebasings of positively oriented faces at offsets $0,-\hat\rho,-\hat\sigma,-\hat\rho-\hat\sigma$. To linear order the stem and its reverse cancel in the edge current. The factor $1/8$ in the clover times the antisymmetrization $U_p-U_p^{-1}$ gives the mean of the four curls, hence the multiplier $(1+e^{ik_\rho})(1+e^{ik_\sigma})/4$ up to overall phase. This gives (3). Distinct planes have zero covariance: reflection in a direction belonging to exactly one plane reverses that component of the centered, based clover and preserves the Gaussian curl law. Reflection interchanges leaves about their common site. Independent Pauli colors have covariance $\delta_{ij} I$ on a single plane in norm-one coordinates. Conversion to the specified $T_i$ multiplies the covariance by four. The color sum in (1) therefore gives $12 I$ per plane. The needed second moments converge since each squared clover is bounded by a fixed sum of elementary squared chords, whose scaled values are uniformly integrable in the local Wilson-loop law. This also justifies products of two different planes.

For each plane $\gamma^{\rho\sigma}=\gamma_\rho\gamma_\sigma$ and $(\gamma^{\rho\sigma})^2=-1$. When $\mu=\nu$,
$\sum_{\rho<\sigma}\gamma^{\rho\sigma}\gamma_\mu\gamma_\nu\gamma^{\rho\sigma}=-6\,1$. When $\mu\ne\nu$ two of the plane products commute with $\gamma_\mu\gamma_\nu$ and four anticommute, giving $2\gamma_\mu\gamma_\nu$. Thus in both cases the sum is $2\gamma_\mu\gamma_\nu-8\delta_{\mu\nu}1$, proving (4) with the raw product sign. The matrix in brackets in (4) is the orthogonal projector on vector-spinors with zero gamma trace: contraction with $\gamma_\mu$ on the left vanishes after summing $\mu$, and its square equals itself. This agrees with $\sum_{\mu}\gamma_\mu S_\mu=0$ at the original cutoff.

### Smearing and bounded gauge insertions

The site average of $\beta K_{\mu\nu}^s$ has the same limit in mean absolute error under the massless vacuum, also with deterministic position weights $a_x$ satisfying $|a_x|\le1$. Precisely, subtract the right side of (4) from the local matrix before taking $V^{-1}\sum_{x\,{\rm sites}}a_x(\cdot)$. The expectation of any fixed matrix norm of that difference tends to zero uniformly in the choice of these deterministic weights.

To see this first truncate the conjugation-invariant clover color products at large fixed rescaled loop norm, using a bounded Lipschitz cutoff on the matrix tuple. For a bounded Lipschitz real component $f$ the concentration proof of the local law applies to $\sum_x a_x f_x$. Interior box comparisons use only the sup norm and Lipschitz constant; the Gaussian Lipschitz bound is $C_f\sqrt V$ since multiplication by the position weights is a contraction. The open and periodic curl projections can be coupled by applying both to the same standard Gaussian. The mean difference of the weighted site sums divided by $V$ is at most $C_f/\sqrt L$ by their squared Hilbert–Schmidt difference $O(V/L)$ for open-box side $L$, the bounded finite filling map, and Cauchy–Schwarz in the site average. The periodic Gaussian expectation is independent of site. Exponential Markov with either sign, then the massless pressure comparison in that proof, proves convergence in probability of the centered, weighted average uniformly for these deterministic choices. Boundedness gives convergence in mean. Complex coefficients follow by real and imaginary parts. For the removed tails the mean absolute error is bounded by the expected unweighted site average of a fixed sum of scaled squared chords restricted to a large value of the tuple norm. All its entries are finitely many elementary faces; uniform integrability and translation invariance let this error tend to zero. This proves the assertion for (1).

Consequently (4) can be used under a site sum in (2) with **any one common** cutoff-dependent gauge spectator $|h|\le1$: the subtracted remainder is bounded by the same mean absolute error after multiplication by $h$. At a fixed individual site (4) was proved for spectator one. The opposite-output-chirality two-point function still contains the propagating gluino correlation. The contact (4) is an ultraviolet coefficient for the bare currents; constructing a renormalized supercurrent requires control of that other channel and its Ward identities.

Signed by OpenAI Codex.
