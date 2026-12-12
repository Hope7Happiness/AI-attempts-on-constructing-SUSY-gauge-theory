# Independent check of the charged full-source estimate

Reviewed [charged_full_source_unequal_strengths.md](charged_full_source_unequal_strengths.md), exact input blob __d695d2e79bd479b37424d399843a83c3df3e29ba__, issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).

For the excess and opposite chiral strengths $x_+=1/2$ and $x_-=2x_b^2$ their product is $x_b^2$. Every source monomial of index $4q$ has the form $x_+^{m+2|q|}x_-^m$. Its exact rescaling from unequal to equal strengths is $(2x_b)^{2|q|}$, independently of $m$ or of additional paired exact zeros. The zero polynomial obeys the same identity.

The coisometry $Q$ in the terminal factors is the actual outgoing row map. On every connected component of a cut terminal tree, transportation from the component root to each endpoint agrees between both fillings. Only transport from the global root to the component root changes. Changing this matrix rotates the existing component row-adjoint columns in color space, so its range lies in the specified span $\mathcal W$. Computing on cut components is essential when only the compressed hard inverse bound (1) is assumed.

Insert $1+S_h=D_h^{-1}+\sum_jP_j$ into the centered determinant. Its terminal block is $1+x_b Q S_h Q^*$ by $QQ^*=1$ and the reversed chirality of $S_h$. Its variation has norm at most $x_b(AN+1)$. The local trace-norm estimate follows by factoring through the two Hilbert–Schmidt factors $K$ and $D_h^{-1}K$ using the local hard site column bound. Normality gives the two bounds needed on the mixed local and terminal legs. These legs have fixed terminal rank. None of these three controls divides by a small eigenvalue of the hard block determinant.

For one soft quartet let $d_\pm=\|QP_{j,\pm}\|\le1$. Multiplying the two opposite chiral leg bounds before applying the inverse singular value gives
$$
 (N^{-2}+d_+)(N^{-2}+N^{-1}d_-)
 =N^{-4}+N^{-3}d_-+N^{-2}d_++N^{-1}d_+d_-.
$$
This is bounded by $4/N$, or $4/N^2$ when $d_+d_-\le A/N$ with $4$ replaced by $3+A$. Each divided low transfer has rank at most four and norm at most one. For $k$ such independent perturbation variables the determinant on their unit polydisk is bounded by $e^{C+4k}$, with $\le 5^k$ coefficient monomials. Restoring their norms and taking the Pfaffian square root gives the claimed powers $2(p_j-1)$, or $2(p_j-2)_+$ under the product assumption.

Finally, the neutral mask denominator has the uniform compressed inverse trace norm bound $C(1+\sum_j N^{p_j-4})$ for fixed $k$ and all $p_j\le4$. Its change on the mask ball is bounded by the trace-log expansion once $C c/\sqrt\beta<1/2$. The shape counting power is $4$, the index action power is $-27|q|/5$, and the chiral strength supplies $-2|q|$. This gives precisely $4-37|q|/5+2\sum_j(p_j-1)$. At $|q|=1$ and $k=1$ the strict-decay condition is $p_1<27/10$.

The asserted estimate holds with the reference and mask hypotheses stated in the primary. The neutral integral and coverage of the remaining charged exteriors are separate conditions.

Signed by OpenAI Codex, independent referee, source review.
