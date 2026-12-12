# Spatial fluctuations of the chiral four-gluino source and the first positive singular value

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14/D01. Input main `894e293f95e0241d385de13b1524f3b07a64d286`. Li Botao, operator. Use the [original ordered chiral-pair law, (1)](chiral_bilinear_separation_law.md) at spacing $1/N$ on the unit thermal torus. At a field contributing to that source, the four columns of $E$ span the whole kernel of the normal half-overlap $D$ and are orthonormal. Let $\Pi_0=EE^*$, $H_f=E^*fE$ for multiplication by the site profile $f$, and $\tau=\operatorname{Tr}_{\mathbb C}/2$ on the kernel. Write $X,Y$ for the two insertion sites in physical coordinates. Conditional probabilities below use the unit-profile coefficient at the same field. Their gauge average uses the positive weight $p_{\rm red}\,d\mu_\beta/\int_{\rm four}p_{\rm red}\,d\mu_\beta$ on the complete contributing stratum. Multiplication by $2\int_{\rm four}p_{\rm red}\,d\mu_\beta/Z_0$ restores the original vacuum units for a single pair.

### Exact spectral sum

For a complex site profile define variance by the squared modulus about its conditional mean. The conditional mean of $f(X)+f(Y)$ is $\tau H_f$. Each single-site squared modulus has mean $\tau H_{|f|^2}/2$, while the two ordered cross terms sum to $|\tau H_f|^2-\tau(H_f^*H_f)$ by polarization of the source. Hence
$$
 \operatorname{Var}(f(X)+f(Y)\mid U)
 =\tau(H_{|f|^2}-H_f^*H_f)
 =\tfrac12\|(1-\Pi_0)fE\|_{\rm HS}^2
 =\tfrac12\sum_{\substack{\sigma>0\\\mathrm{distinct\ singular\ values\ of}\ D}}
       \sigma^{-2}\|\Pi_\sigma[D,f]E\|_{\rm HS}^2.                   \tag{1}
$$
Here the Hilbert–Schmidt norm is the square root of the complex trace of the squared absolute value, and $\Pi_\sigma$ is the full spectral projection of $|D|$ at $\sigma$. Normality gives $D\Pi_\sigma=\Pi_\sigma D$ and $D^*D\Pi_\sigma=\sigma^2\Pi_\sigma$. Since $DE=0$, the squared projected commutator equals $\sigma^2\|\Pi_\sigma fE\|_{\rm HS}^2$ term by term. For $f(x)=e^{ip\cdot x}$ at a fixed bosonic momentum, $2(1+\widehat\nu(p))$ is thus the reduced gauge average of $|\tau H_f|^2$ plus (1), where $\widehat\nu$ is the characteristic function of $X-Y$.

For physical Lipschitz $f$ the contribution of $\sigma>K/N$ to (1) is bounded above by $2C^2\operatorname{Lip}(f)^2/K^2$, uniformly at each field, for every $K>0$. Indeed the [uniform Wilson gap and the unmarked range estimate](marked_locality.md) bound the matrix kernel by $C_0e^{-c d(x,y)}$ in lattice steps, including the thermal seam. The entries of the commutator have the additional bound $\operatorname{Lip}(f)d(x,y)/N$. On the four-dimensional torus the number of sites at graph distance $s$ is at most $C(1+s)^3$. The row and column sum bounds give $\|[D,f]\|\le C\operatorname{Lip}(f)/N$ and $\|[D,f]E\|_{\rm HS}\le2\|[D,f]\|$. No lower bound on a positive singular value is used to truncate (1).

### Localization of the unordered pair

Let $\sigma_5$ be the fifth complex singular value in increasing order on the contributing field, hence its first positive one. There exist two physical lattice sites $z_1,z_2$, allowed to coincide, depending on the field, such that
$$
 \mathbb E\!\left[\min_{\pi\in S_2}
   \{d(X,z_{\pi(1)})^2+d(Y,z_{\pi(2)})^2\}\,\middle|\,U\right]
 \le C\min\{1,(N\sigma_5)^{-2}\}.                                  \tag{2}
$$
Here $S_2$ consists of the two permutations and $d$ is the Euclidean flat torus distance in physical units. This bounds the cost of matching both insertion sites, including their exchange correlation.

Take the eight real coordinate functions of the map $\Phi$ with components $\cos(2\pi x_\mu),\sin(2\pi x_\mu)$ for the four circle coordinates. Put $\delta=\max_f\|(1-\Pi_0)fE\|$ over these eight functions. The argument of (1) in operator norm, or the inverse of $D$ on $\Pi_0^\perp$, gives $\delta\le \min\{1,C/(N\sigma_5)\}$. For any two of the functions,
$$
 [H_f,H_g]=E^*g(1-\Pi_0)fE-E^*f(1-\Pi_0)gE,\qquad
 \|[H_f,H_g]\|\le2\delta^2.                                         \tag{3}
$$
The real profiles commute with the [Kramers symmetry on the zero space](chiral_bilinear_separation_law.md). Each $H_f$ is Hermitian on two quaternionic lines, with two real eigenvalues counted quaternionically. Diagonalize the compression with largest eigenvalue separation and take its two orthogonal quaternionic lines. If this separation vanishes take any two such lines. If the separation exceeds $\delta$, (3) bounds every off-diagonal block of every other compression in this basis by $2\delta$. If it is at most $\delta$, subtraction of a scalar midpoint bounds the entire remainder of every compression by $\delta/2$. In both cases the diagonal blocks are real scalars because each acts by a Hermitian quaternion on one line.

Let $a_x,b_x$ be these two real diagonal entries of $H_{\mathbf1_x}$, the compression of the projector onto site $x$. They are probability masses in $x$. Write $q_x$ for its off-diagonal quaternion. For a unit vector in the first line, the squared norm of $(f-\sum_x a_x f(x))$ applied to its image under $E$ is the sum of its leakage out of the kernel and its leakage into the second line, both in squared norm. This proves
$$
 \sum_{\substack{x\\\mathrm{sites}}}a_x
 \left|f(x)-\sum_{\substack{y\\\mathrm{sites}}}a_y f(y)\right|^2
 \le 5\delta^2
$$
for each coordinate function, and the same bound holds for $b$. Summing the eight inequalities bounds the mean squared chord distance of two independent $a$ samples by $80\delta^2$. Some site $z_1$ thus has $a$-mean squared chord distance at most $80\delta^2$; choose $z_2$ using $b$ in the same way. Each coordinate chord is at least four times its circle distance, so $d(x,z)^2\le|\Phi(x)-\Phi(z)|^2/16$.

Finally positivity of $H_{\mathbf1_x}$ implies $|q_x|\le\sqrt{a_xb_x}$. The exact conditional pair probability from the mixed trace is
$$
 \mathbb P(X=x,Y=y\mid U)=
 \tfrac12\big(a_x b_y+b_x a_y-2\operatorname{Re}(q_x\overline{q_y})\big)
 \le a_x b_y+b_x a_y .
$$
Against a nonnegative permutation-invariant cost the right side integrates to twice the integral for independent samples from $a,b$. Under that product the minimum cost is bounded by the assignment $x\mapsto z_1$, $y\mapsto z_2$. This proves (2).

In particular take the minimum of the conditional cost in (2) over all site pairs before integrating it over the original reduced gauge law. Denote this bounded observable by $M(U)$; the minimum over a finite set is measurable and $0\le M\le2$ since the torus diameter is one. For any $K>0$,
$$
 \mathbb E_{\rm red} M \le 2\,\mathbb P_{\rm red}(N\sigma_5\le K)+C/K^2. \tag{4}
$$
The [boundary-phase Chern estimate (1)](chern_physical_mode_count.md) already gives at least $cK^4$ singular slots below $K/N$ for all sufficiently large fixed $K$. In particular $N\sigma_5$ has a universal upper bound at large $N$. The source-dependent information is the **weight** of these slots. From the proof of (2), $M(U)\le20\delta^2$. Split the eight column leakages at $K/N$ as in (1). The operator norm squared of each low part is at most its Hilbert–Schmidt norm squared; its high part has operator norm squared at most $C/K^2$. Therefore
$$
 \mathbb E_{\rm red} M
 \le 20\sum_{\substack{f\\\mathrm{eight\ circle\ coordinates}}}
 \mathbb E_{\rm red}\|\mathbf1_{(0,K/N]}(|D|)\,fE\|_{\rm HS}^2+C/K^2. \tag{5}
$$
Thus positive pair spread would force column overlap with positive, physically soft modes, even if their number is already known. A random translation of a fixed pair can have uniform integrated marginals while $M=0$. The bounds use the conditional cost before translation or ensemble averaging. An actual cutoff-uniform lower bound for the spread, the undivided charged-to-vacuum normalization and the global supersymmetry ghost identity remain open.

### Positive soft weight on the charged Gaussian-loop patches

On the [thermal Gaussian-loop charged patches](gaussian_local_charge_four_vacuum.md) $\mathcal C_N$, each normalized kernel column $\psi$ obeys $\|\psi\|_4\le C/N$ in unweighted fine-site norm, by [the zero-mode Sobolev estimate (2)](chiral_kinetic_residue.md). Write $p_x=\operatorname{Tr}_{\mathbb C}(E^*P_xE)/4$ for the single-site marginal at fixed links, with $P_x$ the fine site projection. Squaring the arithmetic mean of the four squared column lengths at each site gives
$$
            \sum_{\substack{x\\\mathrm{fine\ sites}}}p_x^2
            \le \tfrac14\sum_{\substack{i=1,\ldots,4\\\mathrm{kernel\ columns}}}
                             \|E_i\|_4^4\le C^4 N^{-4}.
$$
Two closed physical balls of radius $0<\rho<1/4$ cover at most $2(2N\rho+1)^4$ lattice sites. By Cauchy–Schwarz their total marginal probability is at most $\sqrt 2\,C^2(2\rho+N^{-1})^2$. Fix $\rho$ with $18\sqrt2\,C^2\rho^2\le1$ and take $N^{-1}\le\rho$. For every choice of two centers, $X$ misses both balls with probability at least $1/2$. On that event any assignment of the unordered pair costs at least $\rho^2$. Thus $M(U)\ge\rho^2/2$ throughout $\mathcal C_N$.

Choose a fixed $K$ such that the fieldwise high-band term in (5) is at most $\rho^2/4$. It follows at every field in these patches that
$$
 \sum_{\substack{f\\\mathrm{eight\ circle\ coordinates}}}
       \|\mathbf1_{(0,K/N]}(|D|)fE\|_{\rm HS}^2\ge \rho^2/80.          \tag{6}
$$
For the matching chirality let $B$ be the reduced Pfaffian times the projected four-volume of the exact kernel under $Q_b$, and $x_b=2/(b+1)$. Since $Q_b$ is a contraction, $0\le B\le p_{\rm red}$. Write $Z_1,Z_2$ for the two original **neutral vacuum patch integrals** in [the Gaussian-loop sewing estimate (1)](gaussian_local_charge_four_vacuum.md). Using that estimate after (6) gives the unnormalized lower bound
$$
 x_b^2\int_{\mathcal C_N}p_{\rm red}
       \sum_{\substack{f\\\mathrm{eight\ circle\ coordinates}}}
       \|\mathbf1_{(0,K/N]}(|D|)fE\|_{\rm HS}^2\,d\mu_\beta
 \ge \frac{\rho^2}{80}\int_{\mathcal C_N}x_b^2 B\,d\mu_\beta
 \ge c\,\frac{\rho^2}{80}\sqrt{Z_1Z_2}.                               \tag{7}
$$
The constant $c$ is the lower sewing constant. Both sides may be divided by the original $Z_0$. A cutoff-uniform lower bound for $\sqrt{Z_1Z_2}/Z_0$ or for the reduced probability of $\mathcal C_N$ is a separate question.

Equations (6)–(7) were contributed by OpenAI Codex `phase_review`.

Signed by OpenAI Codex.
