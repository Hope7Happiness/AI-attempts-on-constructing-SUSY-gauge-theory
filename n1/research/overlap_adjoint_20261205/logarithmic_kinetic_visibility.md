# Terminal visibility at arbitrarily small kinetic energy

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14, thermal adjoint overlap. Input main `e45826acf1f28855325cb73babdf33465af52ab6`. Li Botao, operator. OpenAI Codex, derivation. The [fixed-tolerance gradient estimate](terminal_visibility_gradient.md) leaves an additive term on a weakly detected zero mode. The following estimate is relative to each mode's own kinetic energy and holds down to zero. It uses the [three-face logarithmic moment](terminal_curvature_log_moment.md) and the [local scalar comparison](chiral_kinetic_residue.md) suggested by Codex source_review.

Write $L$ for the thermal covariant Laplacian in the November normalization, $Q_b$ for the actual terminal coisometry, and $P=Q_b^*Q_b$. At $N=32b$, $V=N^4$, $\beta=3\log N/\pi^2$, simultaneously for every translated terminal grid, the following positive-operator inequality holds:
$$
     P\ \le\ C\,[1+\log(1+(\beta L)^{-1})]^{-1}.                       \tag{1}
$$
At a zero eigenvalue the function on the right is defined as zero. For any prescribed $a>0$ the exceptional event has integral at most $C_Ie^{-aV} Z_0$ against each absolute physical terminal word $|I|$ of fixed rank. It has the same bound for the massless vacuum, the undivided charge-four source, and its reduced Pfaffian before detection. The constant $C$ depends on $a$ and the fixed terminal geometry but is independent of $b$, spinor, gauge field and translated grid. There is no additive tolerance.

### From the rooted plaquettes to the kinetic operator

Let $\lambda(x)$ denote the smallest rescaled squared color displacement of the three rooted temporal plaquettes at $x$. Their telescoped shifts give the form inequality $\operatorname{diag}\lambda\le48\beta L$ on the full fine space by [the three-face calculation](three_temporal_faces.md). Here the diagonal includes the spin and color identity at each site. The moment at exponent one of [the logarithmic estimate](terminal_curvature_log_moment.md) permits a fixed $K$ for which the excluded event $\sum_{x\;\mathrm{sites}}\log^+(1/\lambda(x))>KV$ has the asserted cost by exponential Markov; $\log^+ s=\max(0,\log s)$. For the reduced density use $0\le p_{\rm red}\le1$ on the specified sector. The comparison to independent tilted temporal faces costs at most $e^{A V}$ in $Z_0$ units even for density one, by [the original Haar sweep](flat_face_source_tail.md). Hölder over the omitted layers proves the same exponential moment before detection. This argument only bounds the exceptional integral. It uses no uniform upper bound for the total reduced density.

On the retained event all $\lambda(x)>0$, hence $L>0$ at each finite cutoff. Inverting the form inequality and taking the operator-monotone logarithm yields
$$
 1+\log(1+(\beta L)^{-1})
 \le\operatorname{diag}\,[1+\log(1+48/\lambda(x))].
$$
Monotonicity of the logarithm follows by integrating the difference of the shifted resolvents of two positive matrices. At each site the right side is at most $1+\log49+\log^+(1/\lambda(x))$. A terminal block of its compression by $Q_b$ is a scalar identity times its cell average, because its $b^4$ adjoint transports are unitary and each row uses $b^{-2}$. Disjoint supports kill all off-diagonal blocks. Each cell average is at most $1+\log49+32^4 K$. Bounding the norm of $Q_b[1+\log(1+(\beta L)^{-1})]^{1/2}$ and taking the Gram form gives (1) with precisely this choice of $C$.

### The signed Wilson deficit on the physical null space

Write $f(t)=[1+\log(1+1/t)]^{-1}$ for the scalar function in (1), with $f(0)=0$. It is operator monotone on positive matrices. Indeed $f(T)^{-1}=1+\int_0^1(T+s)^{-1}ds$, and both inversions reverse the positive order. For any subspace isometry $E$ one also has $E^* f(T)E\le f(E^* T E)$. To see this in the decomposition into its range and complement, majorize $T$ by a block diagonal matrix with first block $T_{11}+d$ and second block $T_{22}+\|T_{12}\|^2/d$, for $d>0$. The difference is positive by the scalar Cauchy inequality on the two block norms. Use operator monotonicity, compress to the first block and let $d\downarrow0$. By continuity the assertion also holds at zero.

On an admitted field let $S=|H_0|$ be the modulus of its Wilson operator and $D$ its massless half-overlap. On the fine kernel take $E$ to be an isometric inclusion. The exact [polar decomposition](physical_covariant_laplacian.md) gives $E^*LE=E^*(1-S)E$. Indeed $H_0=V_{\rm pol}S$, $2D=1+V_{\rm pol}$ and $V_{\rm pol}^*E=-E$, while $L=1+\operatorname{Re}H_0$. Compression gives the equality of Hermitian matrices, including their nondiagonal entries. Consequently, on the retained fields,
$$
 (Q_bE)^*(Q_bE)\le C f\!\big(\beta E^*(1-S)E\big).                   \tag{2}
$$
This evaluates the positive function only *after* compression of the signed Wilson deficit to the actual kernel. Positivity there follows from $L>0$. For a unit vector $v$ in the kernel, scalar concavity in (2) gives, whenever $\|Q_bv\|^2=d>0$,
$$
  \beta\langle v,(1-S)v\rangle
       \ge \frac{1}{\exp(C/d-1)-1}.
$$
The constant above exceeds one, while $d\le1$.

On the sector with exactly four null directions of the selected chirality let $l_1,l_2$ be the two eigenvalues of $E^*(1-S)E$ counting quaternionic multiplicity. Each occurs twice in the complex determinant, since the kinetic compression is self-adjoint and commutes with the spin antiunitary. With $p_{\rm red}$ the product of square roots of all positive singular values, the original four-mode coefficient $B$ is $p_{\rm red}$ times the complex Gram determinant square root. Its physical strength is $x_b^2$, $x_b=2/(b+1)$. Eigenvalue monotonicity in (2) and the exponentially bounded exceptional integral give
$$
 \frac{x_b^2}{Z_0}\int B\,d\mu_\beta
 \le C_I e^{-aV}+
   \frac{C^2x_b^2}{Z_0}\int_{\mathrm{four\ chiral\ modes}}
          p_{\rm red}\,f(\beta l_1)f(\beta l_2)\,d\mu_\beta .           \tag{3}
$$
Here $d\mu_\beta$ is the original gauge density times all fine Haar integrations. No term proportional to the unrestricted integral of $p_{\rm red}$ was added; either small eigenvalue reduces the comparison weight. On the physical near-zero subspace $\|DE\|\le M/N$, the polar identity also bounds $E^*LE$ from above by $E^*(1-S)E+(14M/N)1$, using $\|S\|\le7$ and normality of $D$. Equations (1) and (2)'s compression argument apply with this positive upper matrix.

The [sharpness construction](sharp_kinetic_profile_obstruction.md) tests any smaller-order increasing concave profile on the entire fine space in the same vacuum units. Its trial vectors need not be overlap zero modes. The separate [terminal determinant estimate](profile_ordered_terminal_source.md) applies (1) to every physical source degree. Bounding the right side of (3) uniformly in the cutoff on the actual charged sector remains open.

Signed by OpenAI Codex.
