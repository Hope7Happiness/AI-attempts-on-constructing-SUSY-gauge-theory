# Terminal correlations after integrating the twelve marked link coordinates

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14, input main `5c2e42f271f37b54ff561ee345f6cf74fc72be6c`. Use the [radial theorem and its explicit Haar disintegration](noncommuting_radial_source_normalization.md), with $N=32b$, the terminal rank $r$ fixed, and $\beta/\log N$ in a compact positive interval. Keep all original fermions and contacts. Integrate **all twelve** marked coordinates over their ball of fixed positive radius $A$. Fix all remaining logarithms $Y$ arbitrarily in the tube $\|Y_e\|\le M/N^2$, $M>0$. Denote by $Z_0(Y)$ the resulting vacuum integral, by $I_J(Y)$ the corresponding undivided integral for any terminal ordered coordinate word $J$, and by $I_J(1)/p(1)$ the free normalized coefficient at the *same* cutoff, with the argument $1$ denoting identity links in this expression. Then for sufficiently large $N$,
$$
 \sup_{Y,J}\left|\frac{I_J(Y)}{Z_0(Y)}-\frac{I_J(1)}{p(1)}\right|
 \le \frac{C_{A,M,r}}{\log\log N}.                                       \tag{1}
$$
It also holds with both integrals taken over any common positive-measure transverse set in the tube. The marks range over the entire ball for each retained $Y$. An angular subset avoiding almost commuting directions need not give the same rate.

### The quartic integral at the critical dimension

In the inherited Pauli basis let $\mathbf h_\mu\in\mathbb R^3$ be the coefficients of the marked logarithm $iH_\mu/N$. Combine them as columns in a real $3$ by $4$ matrix. Put $S(H)=2\sum_{\mu<\nu\ {\rm coordinate\ planes}}|\mathbf h_\mu\times\mathbf h_\nu|^2$, and use the Euclidean norm $|H|^2=\sum_{\mu\ {\rm coordinate\ directions}}|\mathbf h_\mu|^2$. With the fundamental generators $\sigma_i$ and adjoint generators $2J_i$, the coefficient $c(H)$ of the [hard Majorana determinant](noncommuting_radial_source_normalization.md) equals $2 S(H)/(3\pi^2)$. Thus the combined quartic exponent is $-\lambda S(H)$ for
$$
 \lambda=\beta+\frac{2}{3\pi^2}\log N .
$$
In Lebesgue measure on this fixed parameter ball define
$$
 I(\lambda)=\int_{|H|\le A}e^{-\lambda S(H)}\,d^{12}H,\qquad
 J(\lambda)=\int_{|H|\le A}|H|e^{-\lambda S(H)}\,d^{12}H.
$$
For large $\lambda$,
$$
 c_A\lambda^{-3}\log\lambda\le I(\lambda)\le C_A\lambda^{-3}\log\lambda,
 \qquad J(\lambda)\le C_A\lambda^{-3}.                                \tag{2}
$$

Here is a derivation of the required integration density. For the real matrix of columns take a singular value decomposition with singular values $s_1>s_2>s_3>0$. The excluded matrices satisfy a nonzero polynomial equation and have Lebesgue measure zero. The left and right orthogonal group actions preserve the flat volume element. At a rectangular diagonal representative, varying its two group frames in each $ij$-rotation plane, $i<j\le3$, gives a real two-coordinate Jacobian $|s_i^2-s_j^2|$ on the $ij,ji$ entries. Varying the three right-frame rotations into the last column gives $s_1s_2s_3$. The three diagonal entries have differentials $ds_i$. Local singular frames cover the regular set with a fixed finite sign multiplicity, so integration over compact angular frames only introduces a constant independent of the singular values. Setting $(x,y,z)=(s_1^2,s_2^2,s_3^2)$ cancels the $s_1 s_2 s_3$ factor. The remaining density is a positive constant times
$$
 (x-y)(x-z)(y-z)\,dx\,dy\,dz,\qquad
 x\ge y\ge z\ge0,\quad x+y+z\le A^2 .
$$
The sum of squared cross products equals the second elementary symmetric polynomial of the color Gram matrix by the squared-minors identity. Thus $S=2(xy+xz+yz)$.

Rescale $(x,y,z)$ by multiplying each by $\sqrt\lambda$. The density acquires the factor $\lambda^{-3}$ and its domain becomes $x+y+z\le A^2\sqrt\lambda$ in the rescaled variables. For $x\le2$ the remaining integral is bounded. For $x>2$ set $v=xy$, $w=xz$. Including the two differentials, the inner factor equals
$$
 x^{-1}(1-v/x^2)(1-w/x^2)(v-w)e^{-2(v+w+vw/x^2)}\,dv\,dw .
$$
Its integral is at most $C/x$ by extending to $0\le w\le v<\infty$. For $2\le x\le A^2\sqrt\lambda/3$ restrict to $1\le v\le2$, $0\le w\le1/2$. This rectangle stays inside the domain and gives a lower bound $c/x$. Integrating $dx$ proves the logarithm in (2). In $J$ the additional factor is at most $\lambda^{-1/4}\sqrt{3x}$. Its integral for $x>2$ is bounded by $C\lambda^{-1/4}\int_2^{A^2\sqrt\lambda}x^{-1/2}dx\le C_A$, proving the second estimate. These estimates hold for every smaller fixed positive ball radius as well.

### Vacuum, top and all coordinate words on the same domain

For fixed $Y$ let $S(0,Y)$ denote the negative log of its shifted gauge weight at zero marked coordinates as in the radial theorem. Relative to product Haar on the unmarked variables, the common factor in both integrals is $p(1)e^{-S(0,Y)}N^{-12}$ up to a fixed positive constant. The power of $N$ is the Jacobian on the twelve marked coordinates. The exponential chart Haar factors there are bounded above and below uniformly. The gauge comparison (4) and the top estimate (3) of the radial theorem bound the *undivided* top above by this factor times $C e^{-\lambda S(H)}d^{12}H$. They bound the vacuum below by this factor times $c e^{-\lambda S(H)}d^{12}H$ throughout a fixed ball $|H|\le\delta$ of positive radius. The vacuum is at most $2^{r/2}$ times the top everywhere. By (2), both total integrals lie between fixed positive multiples of
$$
 p(1)e^{-S(0,Y)}N^{-12}\lambda^{-3}\log\lambda .                      \tag{3}
$$
This is a relative volume formula on the prescribed tube. Integrating the unmarked variables additionally requires their full original Haar volume.

On $|H|\le\delta$ take $\delta$ small enough to give the full unshifted gap $c/N$. The thermal free matrix $D_0$ and the true $D$ satisfy $\|D-D_0\|\le C(|H|+M/N)/N$. The resolvent identity and $\|D^{-1}\|,\|D_0^{-1}\|\le C N$ imply
$$
 b^{-1}\|D^{-1}-D_0^{-1}\|\le C_M(|H|+1/N).
$$
Each ordered path in the physical hierarchical average $Q_b$ contains at most $4(b-1)$ unitary hops. Telescoping each path, then using its coefficient $b^{-2}$, the $b^4$ sites in each cell and disjoint row supports between cells, gives $\|Q_b(U)-Q_b(1)\|\le C_M(|H|+1/N)$. In the normalized finite Gaussian, the ordered fine covariance in the [plus Berezin convention](uv20_exact_blocking.md) is $-(CD)^{-1}$. The physical mean rows are $b^{-1/2}Q_b$, and the terminal noise adds the same fixed contact at both fields. The resulting terminal covariances are uniformly bounded in operator norm and their difference is at most $C_M(|H|+1/N)$ in this ball. Wick's formula is a finite Pfaffian polynomial in these entries for each even word, and odd words vanish. Its derivative on this bounded set costs at most a constant depending on $r$. This proves the pointwise difference from the free normalized word is at most $C_{M,r}(|H|+1/N)$ in the inner ball.

Outside this ball, the [undivided source bound](terminal_normalization_equivalence.md) controls every ordered coefficient by $C_r T_b$ even at a vacuum zero. The free normalized word is bounded by $C_r$. Also $\mathbf 1_{\{|H|>\delta\}}\le |H|/\delta$. Integrate the inner difference against the vacuum and the outer undivided difference using the common upper bound. After division by (3), the result is bounded by $C_{A,M,r}[J(\lambda)/I(\lambda)+1/N]$, enlarging the constant to replace the inner-ball denominator by the full-ball integral via (2). This proves (1). The same pointwise-in-$Y$ inequality for the undivided difference integrates over any common transverse set against its original Haar.

The convergence describes this tube's complete terminal fermionic hierarchy. To transfer it to the original unrestricted interacting ensemble one would have to control the complementary gauge integral with the massless vacuum denominator.

Signed by OpenAI Codex.
