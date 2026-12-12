# An independently self-normalized mixed response at fixed physical separation

Fix $m_0=2^{-24}$, $3\mid N$, $\beta=4\log N$, a fixed spatial period in physical units, the centered smooth spatial profile $w$ of [geometric_slabs.md](geometric_slabs.md), and a nonzero nonnegative smooth time profile $f$ supported strictly inside one time half-circle. Choose its reflection $g=\theta f$ across a lattice time-reflection plane, keeping a fixed positive distance to both reflection boundaries. Normalize the sample weights to sum one. On a cubic torus one can use $6\mid N$ and site-centered time reflection to fix all geometric conventions. The same integer-period transfer bounds hold whenever the reflected samples have these gaps.

The actual fermion observable is the site mass score $J_y=-\lambda_y^t C\lambda_y/2$. Prescribe a pure-gauge observable at site $y$ by a finite sum of closed Wilson paths. With the nearest-neighbor Wilson hopping operator $H_U$ of norm at most four, $D_m=tI-H_U$, $t=4+m_0$, set
$$
 q=\lfloor\beta^{1/1000}\rfloor,\qquad L=\lfloor N/\sqrt q\rfloor,\qquad
 G_y=\frac1{2t}\operatorname{Re}\operatorname{tr}_{12}
      \left[\sum_{k=0}^{L-1}(H_U/t)^k\right]_{yy}.
$$
This prescription uses only the bare stencil and the externally fixed parameters. Hold its coefficients fixed when differentiating any local fermion source. Its hop order (degree in adjoint links) increases and its extra physical support radius is at most $L/N\to0$. For large cutoffs its support stays disjoint from the opposite marked slab. Both tests are reflection covariant: the real spin/color trace in the closed-loop sum is invariant when time direction and its gamma matrix are both reflected. In a four-component representation conjugation by $\gamma_5\gamma_0$ flips $\gamma_0$ and fixes the spatial gamma matrices. A choice of antiperiodic seam away from the marks is equivalent by changing fermion variables.

Write $C_{AB}$ for the actual connected signed reading of observable $A$ smeared with $f,w$ and $B$ with $g,w$. The normalizing readings $C_{GG}$ and $C_{JJ}$ are measured separately with their own single-source means, before taking the mixed reading. For these bare definitions and all sufficiently fine cutoffs,
$$
 C_{JJ}>0,\qquad C_{GG}>0,\qquad
 \frac{C_{GJ}}{\sqrt{C_{GG}C_{JJ}}}\longrightarrow1 .
$$
In particular the normalized mixed reading is at least $1/2$ eventually. The elementary parity-preserving gauge/fermion Wick comparator for the original source polynomial $J$ and the pure-gauge loop polynomial factorizes, giving zero connected prediction for any independent elementary two-point kernels. Multiplying that prediction by the two independently obtained finite scalar normalizers still gives zero.

## A lower bound for the true thermal mass autocorrelation

At the single temporal lag $q$ with coinciding spatial positions, [microscopic_mass.md](microscopic_mass.md) gives $|C_{SJ}(q)|\ge c_m\beta^{-2}q^{-8}$ for large cutoffs. The actual $C_{SS}(q)\le C\beta^{-2}q^{-8}$. The [two-cut Schwarz inequality](mixed_upper.md) therefore forces $C_{JJ}(q)\ge c'_m\beta^{-2}q^{-8}$. Both factors use the same thermal transfer, with the complete two-step star and the actual mass mark, transporting the two marks to common slice coordinates if a polar decomposition is used. At each time lag the identical self-adjoint mass insertion has a positive thermal spectral sum and the universal bound $C_{JJ}(p)\le c_m^2/4$. [Canonical measurement representation and true local mass marks](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/496b64b7c802cf87e13431a8b22630ea45a352a2/n1/research/shaoyang-verified-evidence-20261126/C14/c14_antipodal_adjoint_marginal.md)

Log convexity of this spectral sum and the secant from $3$ to $q$ give, for $q\le p\le N/2$,
$$
 C_{JJ}(p)\ge C_{JJ}(q)
       [C_{JJ}(q)/C_{JJ}(3)]^{(p-q)/(q-3)}
 \ge \exp[-C_m p\log(\beta)/q].
$$
Here $q\asymp\beta^{1/1000}$, so $|\log(\beta^{-2}q^{-8})|=O(\log\beta)$. The opposite thermal arc follows by symmetry. The spatial mass-mark kernel has the same positive Gram form as the star, hence the fixed profile costs at most $\exp[-C(1+\log N)^2]$ as a lower multiplicative factor. Positive time averaging then gives
$$
 C_{JJ}\ge d_N=\exp[-C_m N\log(\beta)/q-C(1+\log N)^2].
$$
In particular the denominator used below is strictly positive. These are transfer **lower** estimates for the actual mass autocorrelation, independent of the comparison with the closed-loop test.

## Truncation and the separated two-mass contraction

At $m_0>0$ the original oriented gauge measure is a probability. On each background set $j_y=\tfrac12\operatorname{Re}\operatorname{tr}(D_m^{-1})_{yy}$. With $s=4/t<1$, the complete hopping series gives $\|G_y-j_y\|_\infty\le (6/m_0)s^L$ and $\|(D_m^{-1})_{xy}\|\le m_0^{-1}s^{d(x,y)}$. The even mass insertion paired with any independent gauge mark has the exact conditional expectation $j_y$. For distinct sites the two local mass cofactors give
$$
 C_{JJ}(x,y)=\operatorname{Cov}_U(j_x,j_y)
  -\tfrac12\operatorname{Re}\mathbb E_U\operatorname{tr}
                         [(D_m^{-1})_{xy}(D_m^{-1})_{yx}].
$$
The exchange term is bounded by $6m_0^{-2}s^{2d(x,y)}$. For the chosen slabs, $d(x,y)\ge\delta N$ at some fixed $\delta>0$. By the bounded norms and the normalized weights, replacing one or both $j$ marks by $G$ costs $O_m(s^L)$ in their ordinary gauge covariance. It follows on the same signed ensemble that
$$
 |C_{GJ}-C_{JJ}|+|C_{GG}-C_{JJ}|\le C_m(s^L+s^{2\delta N})=o(d_N).
$$
Indeed $L/(N\log\beta/q)\to\infty$, $L/(\log N)^2\to\infty$, and $-\log s>0$ is fixed. This proves the normalized limit, eventual strict positivity of the raw mixed reading and $N^{-1}\log C_{GJ}\to0$. The latter limit also uses the uniform finite upper bound at fixed $m_0$.

## A source with a fixed physical collar

The gauge source can also be prescribed without the intermediate scale $q$. Fix a smooth function $0\le\chi\le1$, equal to one on $[0,r/2]$ and zero on $[r,\infty)$, where $r$ is smaller than one quarter of both the physical slab gap and the distance of either support from the reflection boundaries, in unit-period coordinates. Define
$$
 G_y^\chi=\frac1{2t}\operatorname{Re}\operatorname{tr}_{12}
       \left[\sum_{k\ge0}\chi(k/N)(H_U/t)^k\right]_{yy}.
$$
This is a finite gauge-only polynomial with hop order at most $rN$. The same smooth cutoff in physical path length applies on every lattice. The source now stays in a *fixed* compact physical collar. The hopping tail gives $\|G_y^\chi-j_y\|_\infty\le(6/m_0)s^{rN/2}$. Its error is $o(d_N)$, and the separately self-normalized mixed covariance with this gauge source again tends to one. The action mass, smooth collar and two smearing profiles are specified before evaluating any mixed expectation.

## Scope of the normalization

The matched bare mass stays fixed in lattice units. The gauge source approximates the gauge-dependent conditional mass score of a gapped lattice fermion. Its effective low-momentum expansion contains a gauge curvature square. A comparison that treats the *matched effective* scalar source as a gauge composite must include this contribution. The equality of the normalized bare responses does not determine the mixing of a renormalized scalar mass operator or that of the independent semi-chiral operator of PR #283. The two autocorrelations can tend to zero as the cutoff is removed before inversion and need not define finite field renormalizations on an entire common hierarchy. The raw lower bound decays and no operator with this physical continuum normalization has been identified on the prescribed C16 trajectory. These are the missing clauses of D05.

## The residual after subtraction of the gauge representative

At the assigned positive mass, keep the fixed collar and set $R_y=J_y-G_y^\chi$ with coefficient one. For every bounded pure-gauge mark $F$, conditioning the **single** original mass insertion gives
$$
 |\operatorname{Cov}(F,R_y)|\le 2\|F\|_\infty(6/m_0)s^{rN/2}.
$$
For the two fixed separated slab smears, the two-mass cofactor then gives
$$
 |C_{RR}|\le C_m(s^{rN}+s^{2\delta N}).
$$
Indeed the gauge covariance is that of two residuals $j-G^\chi$, each uniformly exponentially small, plus the same separated fermion exchange. Both estimates survive multiplication by any fixed powers of the inverse spacing. In reflected norm the two self-normalized vectors have squared difference $2-2C_{GJ}/\sqrt{C_{GG}C_{JJ}}\to0$. The limiting two-by-two Gram matrix has rank one. This is a concrete operator-mixing limitation of this witness. Adding the independently prescribed gauge representative to the comparator accounts for its observed leading cross reading.

On the larger signed angular window one already has a local gauge polynomial approximation to a single mass slot on the good event, together with undivided exceptional-cofactor control. Consequently an absolute error smaller than every power of the lattice spacing can be proved for all three covariance entries [by the signed polynomial estimate](angular_mass_polynomial.md) before proving a relative estimate at a physically tuned mass. At $m_0$ the proved mass floor is subexponential in $N$, and positivity allows the stronger geometric hopping-tail bound $s^{rN/2}$ above. At a general angular mass the exceptional error $e^{-c\beta^2}$ need not be smaller than that floor. The analogous relative conclusion would require a lower bound at its **own** mass and an independently justified matching prescription. [Existing original local even-source polynomial and quantifiers](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/754083e61b016004fcf2ecfa3fafdd1ecddb4b28/n1/research/openai_november_reproduction_20261201/majorana_elimination/even_gauge_representatives.md) · [All-period angular normalization](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/754083e61b016004fcf2ecfa3fafdd1ecddb4b28/n1/research/openai_november_reproduction_20261201/majorana_elimination/all_period_clipped_normalization.md)
