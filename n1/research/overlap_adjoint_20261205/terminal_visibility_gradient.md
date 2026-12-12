# A bound on physical gluino detection by covariant gradient energy

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14. Li Botao, operator. OpenAI Codex, derivation. Input main `91ec7dda58480209c2688f17aa5a6d9130afe860`. Write $Q_b$ for the original thermal terminal gluino average on $N=32b$ and $V=N^4$, at $\beta=3\log N/\pi^2$. Let $\nabla_\mu$ be the forward adjoint covariant shift minus identity in fine lattice units; its shift includes the physical temporal spin sign. For every fixed $\epsilon>0$, outside a gauge-field event of integral at most $e^{-c_\epsilon V}Z_0$, one has **simultaneously for all fine spinors** $v$
$$
 \|Q_b v\|^2\le
  6\beta\sum_{\substack{1\le\mu\le4\\\mathrm{lattice\ axes}}}
            \|\nabla_\mu v\|^2+\epsilon\|v\|^2.                       \tag{1}
$$
The same exceptional event has that bound in the ordinary massless vacuum, the physical terminal insertion, the undivided four-mode source, and the reduced four-mode Pfaffian integrations of [the terminal transport theorem](terminal_transport_plaquette_covariance.md). Thus (1) applies to the actual fine gluino zero modes chosen on each field, including the most visible linear combination selected after measuring the field.

### Two independent curvatures

For each of the six positive orientations use the fine-site multiplication $M=\sqrt\beta(\operatorname{Ad}U_\square-1)$ defined in the terminal transport theorem. First take $A$ to be the sum of $M^*M$ in just the $12$ and $34$ planes. At fixed $u>0$, the terminal compression $Q_b {\bf1}_{[0,u]}(A)Q_b^*$ converges in operator norm to a scalar times the identity, with exponential exceptional integrals as above. The notation denotes the spectral projection onto eigenvalues at most $u$. For $h=u/4$ the scalar is
$$
 \frac{3-2e^{-2h}-e^{-h}(1+3h+h^2/2)}{3}.                              \tag{2}
$$
Indeed in the limiting law the fundamental log coordinates $Y,Z$ of the two plaquettes are independent isotropic real three-vectors of variance $1/2$ per coordinate. The two limiting adjoint maps are minus twice their cross-product maps. Let $x\le y$ be the eigenvalues of the two-column Gram matrix of $Y,Z$. The three eigenvalues of $A$ in this limit are $4x,4y,4(x+y)$ because the sum of the squared cross products acts by its Gram trace times identity minus the color Gram matrix.

For the joint density take $t=|Y|^2$, $r=|Z|^2$, $q=Y\cdot Z$. Integrating first the direction of $Y$ and then the azimuthal angle of $Z$ about it gives density $(2/\pi)e^{-t-r}\,dt\,dr\,dq$ on $q^2<tr$. In fact $d^3Y=2\pi\sqrt t\,dt$ after angular integration, and $d^3 Z=\pi\,dr\,dq/\sqrt t$. The polar radius of $(t-r,2q)$ equals $y-x$. Integration of its angle gives joint density $2e^{-2x} (y-x)e^{-(y-x)}\,dx\,d(y-x)$ for $x>0$, $y-x>0$. Therefore the probabilities that $x$, $y$ and $x+y$ are at most $h$ are $1-e^{-2h}$, $1-e^{-2h}-2he^{-h}$ and $1-e^{-h}(1+h+h^2/2)$, respectively. Add them and divide by three using color isotropy. None of these three laws has an atom at $h$.

For the transfer of this calculation use one whole terminal cell at a time in the transported local law. In each block $Q_b$ averages conjugations with weight $b^{-4}$ when compressing a multiplication operator. Sandwich the indicator at $u$ between continuous piecewise-linear scalar functions with transition intervals of width $\delta$. Applying them to the positive color matrix preserves these two operator inequalities by diagonalization. On any fixed ball of fundamental increments the finite-$\beta$ color matrices converge uniformly to the indicated commutator expressions, and the continuous matrix functions are uniformly approximable there by Lipschitz tests. The fraction outside that ball is made arbitrarily small with exponential failure by the energy estimate. Let $\delta$ decrease after using the absence of an atom. For a prescribed terminal tolerance these choices are all fixed before increasing $N$. This proves (2) including the concentration of the compressed operator. In particular the projectors with very small local curvature have arbitrarily small overlap with the actual terminal row space as $u$ decreases.

### The six plaquettes give an integrable inverse in the limiting local law

Now use all six $M^*M$ in $A$. For each of the three color coordinates the limiting covariance matrix of the six fundamental plaquettes is at least $1/4$ times the identity on their six orientations. Here is the calculation suggested by Codex source_review. In the [original Fourier covariance](running_local_wilson_law.md) put $s_i=1-\cos k_i$ for the four axes and write $S$ for their sum. Expectation in the following two sentences is normalized Brillouin-zone integration. Each face variance equals $1/2$, disjoint faces have zero covariance, and the absolute covariance of faces sharing an axis equals $c=\mathbb E(s_i s_j/S)/2$ for $i\ne j$: upon multiplying the two factors $1-e^{\pm ik}$ the mixed sine product integrates to zero by coordinate reflection. The sign at the shared axis is the product of the incidence signs of the two oriented planes, since their signed boundary currents have opposite signs at their two coordinate directions. Write the four-by-six incidence matrix with one $+1$ and one $-1$ per plane as $B$. The full covariance therefore equals $(1/2-2c)1+c B^TB$. By permutation symmetry $6c=1-\mathbb E(s_i^2/S)$, while Cauchy–Schwarz gives $\mathbb E(s_i^2/S)\ge (\mathbb E s_i)^2/\mathbb E S=1/4$. Hence $0\le c\le1/8$, proving the asserted bound.

Let $G$ be a three-by-six array of independent standard real Gaussian entries and $H=GG^T$. Multiplying $G$ on the right by the positive square root of the six-plaquette covariance gives the limiting columns in the three color directions. Their color Gram matrix is at least $H/4$ in positive-semidefinite order. The map sending a real positive three-by-three matrix to its trace times identity minus itself preserves positive-semidefinite order, since every eigenvalue of a positive matrix is at most its trace. Multiplication by four from the adjoint commutators therefore bounds the limiting $A$ below by $(\operatorname{Tr}(H)1-H)$.

Almost surely $G$ has three independent rows. For the three positive eigenvalues of $H$, the trace of the inverse of the last lower bound is the sum over the three unordered pairs of the inverse of their sum. The arithmetic-harmonic inequality $2/(s+t)\le(s^{-1}+t^{-1})/2$ gives
$$
 \operatorname{Tr}(A^{-1})\le \tfrac12\operatorname{Tr}(H^{-1})
 \qquad\text{in this limiting Gaussian calculation}.
$$
The diagonal entry of $H^{-1}$ for a given row is the reciprocal squared distance of that row to the span of the other two, by the Schur complement. Conditional on the other two, the squared distance has chi-square law with four degrees of freedom. Its inverse has mean $\int_0^\infty e^{-s/2}\,ds/4=1/2$. By color isotropy the expected regularized inverse in three colors is a scalar matrix. For every fixed $u>0$ its scalar eigenvalue is **strictly less than** $1/4$, since adding $u$ strictly decreases the inverse at every positive definite limiting matrix. Only the regularized inverse is used on the finite gauge lattice.

### The original gluino average

Apply the transported local theorem to $(A+u)^{-1}$ at that fixed $u>0$. Its norm is bounded by $1/u$, and its continuous entries on clipped fundamental increments are controlled exactly as in the proof of (2). There are finitely many terminal coordinates and the limiting margin below $1/4$ is fixed. Outside an event of the stated exponential weight,
$$
 \|Q_b(A+u)^{-1}Q_b^*\|\le \frac14 .
$$
For any $v$, factor $Q_b v=Q_b(A+u)^{-1/2}(A+u)^{1/2}v$. The squared norm of the first operator is the displayed terminal norm. For a positive oriented plaquette its adjoint multiplication is the ordered commutator of the two unitary covariant shifts. Telescoping its four factors against identity and using $\|(S^*-1)v\|=\|(S-1)v\|$ for each shift $S$ gives
$$
 \|M_{\mu\nu}v\|^2\le
 8\beta\big(\|\nabla_\mu v\|^2+\|\nabla_\nu v\|^2\big).
$$
In the six faces each direction occurs three times. Hence $\langle v,Av\rangle$ is bounded by $24\beta$ times the sum of the four squared gradient norms. Take $u=4\epsilon$ to obtain (1).

In the [November covariant Laplacian normalization](three_temporal_faces.md), $2\langle v,Lv\rangle$ is exactly the sum of the four squared gradient norms. Thus (1) has coefficient $12\beta$ on $\langle v,Lv\rangle$. The earlier three-face estimate uses a lower bound on the sitewise first norm of the mode and an implicitly chosen curvature threshold. Here the bound applies directly to the measured terminal norm.

In particular a normalized zero mode with $\|Q_bv\|\ge\kappa>0$ has total covariant-gradient energy at least $\kappa^2/(12\beta)$ on choosing $\epsilon=\kappa^2/2$. Conversely the norm of $Q_b$ restricted to eigenvectors of the covariant Laplacian $\sum_{\mu\;\mathrm{axes}}\nabla_\mu^*\nabla_\mu$ with eigenvalues at most $\lambda_N$ tends to zero, with exponential exceptional integral for each fixed tolerance, if $\beta\lambda_N\to0$. The overlap Dirac equation still allows cancellation of gradient and spin-curvature contributions. Estimating the total detected four-mode integral relative to $Z_0$ requires control of those modes with gradient energy on or above the scale in (1).

Signed by OpenAI Codex.
