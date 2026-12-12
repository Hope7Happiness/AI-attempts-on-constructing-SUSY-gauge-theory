# All physical source degrees on charged fillings of a neutral exterior

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14, adjoint overlap. Li Botao, operator. OpenAI Codex, derivation. Input main __83eebcf0e3a099c2c10f2854e30777ecf715c015__. Use the original single-Majorana vacuum $Z_0$ and the full contact-including terminal density $T_b$ on the thermal torus, $V=N^4$, $N=32b$, $\beta=3\log N/\pi^2$, physical strength $x_b=2/(b+1)$. The [one-sided cofactor estimate](charged_one_sided_local_minors.md) bounds the lowest required insertion. Here both terminal chiralities are inserted and every source degree is retained.

Fix the maximum size $M_0$ of a connected mask of varied fine links, and fix a nonzero outgoing index $4q$. Use the same low-energy neutral exterior test $E_R(U_0)\le(\log\log N)^{-1/2}$ at an admitted invertible reference $D_0=D(U_0)$. Single out a fixed number $k$ of nonunit singular quartets of this reference. Each four-dimensional projection $P_j$ reduces $D_0$ and chirality, with one quaternionic line per chirality, and has common singular value $\sigma_j\ge N^{-p_j}$, $1\le p_j\le4$. Assume $\sup_x\|P_xP_j\|\le A/\sqrt V$, where $P_x$ projects onto the fine site $x$. Write $D_h^{-1}$ for the inverse on their joint orthogonal complement extended by zero. Require $\sup_x\|D_h^{-1}P_x\|\le A$ and $\|D_h^{-1}\|\le AN$. In place of the latter full norm, the following physical compression suffices. On cutting the mask edges in each terminal tree, let $\mathcal W$ be the span of the restrictions of its reference row-adjoint columns to the resulting connected components. Write $P_{\mathcal W}$ for its orthogonal projection. Require only
$$
 \|P_{\mathcal W}D_h^{-1}P_{\mathcal W}\|\le AN.                        \tag{1}
$$
Every outgoing row-adjoint has range in $\mathcal W$: its transport differs from the reference by a constant root rotation on each cut component. [Proof on the original trees](directional_massless_source_moments.md)

Let $\mathcal U_q$ be the union over all mask locations of the index-$4q$ fillings of such exteriors. The estimate in original vacuum units is
$$
 \limsup_{N\to\infty}
 \frac{\log[Z_0^{-1}\int_{\mathcal U_q} T_b\,d\mu_\beta]}{\log N}
 \le 4-\frac{37}{5}|q|+2\sum_{\substack{1\le j\le k\\\mathrm{reference\ quartets}}}(p_j-1).
                                                                         \tag{2}
$$
For one quartet the bound decays for $|q|=1$ and $p_1<27/10$, and for every $p_1\le4$ at $|q|\ge2$. If the product of the two physical chiral projections of a specified quartet is at most $A/N$ as made precise below, replace its $p_j-1$ by $(p_j-2)_+$. For a single such quartet the unit-charge exponent at $p_1=3$ is $-7/5$.

### Asymmetric physical strengths at the same product

Fix any admitted outgoing filling, and let $Q$ be its actual coisometry to the two terminal chiralities. For the moment write $+$ for the excess chirality and $-$ for the other one. In the [exact contact-subtracted polynomial](terminal_chiral_strength_and_index.md) choose strengths $x_+=1/2$ and $x_-=2x_b^2$. For large $N$ both are strictly between zero and one. The product is $x_b^2$. The fieldwise formula including the projected exact kernel therefore gives
$$
 F_{U'}(x_b,x_b)=(2x_b)^{2|q|}F_{U'}(1/2,2x_b^2).
                                                                         \tag{3}
$$
Here strengths are ordered excess, opposite even for $q<0$. Undetected kernels give zero on both sides. For the physical top, $T_b=[(1+b^{-1})/2]^{r/2}F_{U'}(x_b,x_b)$ with fixed terminal rank $r$.

Let $X$ on terminal space have these two strengths and put $T=X(1-X)^{-1}$. In the [localized Wilson factorization](charged_one_sided_local_minors.md) write $D'-D_0=K H K$ where $K=W^{1/2}$ is the exponential endpoint weight, $\|K\|_{\rm HS}+\|H\|\le C_{M_0}$ on every admitted filling. The fine sign is evaluated separately at the two admitted endpoints. Define the row and column of maps on the fine plus terminal direct sum by
$$
 L=\begin{pmatrix} HK\\ X^{1/2}Q\end{pmatrix},\qquad
 R=\begin{pmatrix}K& Q^*X^{1/2}\end{pmatrix}.
$$
By the rectangular determinant identity the squared ratio of the boosted Pfaffian to $p_0(U_0)=|\det D_0|^{1/2}$ is
$$
 \left|\det\left[
 \begin{pmatrix}1&0\\0&1-X\end{pmatrix}
      +L D_0^{-1} R\right]\right|.                                      \tag{4}
$$
Indeed first represent $KHK+Q^*TQ$ as a rectangular product and cycle the determinant. Multiplication on both sides by $\operatorname{diag}(1,(1+T)^{-1/2})$ inserts exactly the squared contact prefactor $\det(1+T)^{-1}$. In particular the terminal rows used in (4) can depend on every link of the outgoing filling.

By the overlap circle $D_0^{-1}=1+S$ where $S^*=-S$ and $S$ reverses chirality. Split $S$ into its restrictions $S_h$ and $S_j$ on the indicated orthogonal reducing spaces, extended by zero elsewhere. Replacing $D_0^{-1}$ in (4) by $1+S_h$ leaves the identity plus a matrix of trace norm at most $C_{A,r,M_0,k}$. For the fine block use $\|K(1+S_h)K\|_1\le C$ from the hard site columns, $\|K\|_{\rm HS}\le C$ and $1+S_h=D_h^{-1}+\sum_jP_j$. The two rectangular off-diagonal blocks have bounded operator norm by the same local column estimates and have rank at most $r$. Normality supplies the adjoint site bounds. In the terminal block the identity cancels $-X$. Only the off-diagonal chiral entries of $QS_hQ^*$ survive, both with coefficient $\sqrt{x_+x_-}=x_b$. Their norms are at most $x_b(AN+1)$ by (1) and the inclusion of the outgoing rows in $\mathcal W$.

Let $P_{j,\pm}$ be the chiral parts of $P_j$ and put $d_{j,\pm}=\|Q P_{j,\pm}\|$. Each $\|KP_{j,\pm}\|$ is at most $C N^{-2}$ by the site and trace bounds. The operator $S_j$ has norm $\sqrt{\sigma_j^{-2}-1}$, interchanges the two chiralities and has rank at most four. Both the left and the adjoint right external maps restricted to $P_{j,\pm}$ have norm bounded by $C(N^{-2}+\sqrt{x_\pm}\,d_{j,\pm})$. Consequently
$$
 \|LS_jR\|\le C\sigma_j^{-1}
     (N^{-2}+d_{j,+})(N^{-2}+N^{-1}d_{j,-}),\qquad
 \operatorname{rank}(LS_jR)\le4 .                                      \tag{5}
$$
This bound uses the chirality of each low transfer before the norm. Treating it as an unrestricted rank-four matrix loses the factor from the opposite terminal chirality.

For each quartet divide its matrix in (5) by $1+$ the right-hand bound, so the scaled matrices have norm at most one and rank at most four. Add them to the hard matrix with independent complex scalar coefficients. On the unit polydisk the full matrix differs from identity in trace norm by at most $C+4k$, hence its determinant has modulus at most $e^{C+4k}$. It is polynomial of degree at most four separately in each coefficient by the rank bound. Cauchy's coefficient estimate, evaluation at the original scalar sizes, and the Pfaffian square root give
$$
 \frac{F_{U'}(1/2,2x_b^2)}{p_0(U_0)}
 \le C\prod_{\substack{1\le j\le k\\\mathrm{reference\ quartets}}}
 \left[1+\sigma_j^{-1}(N^{-2}+d_{j,+})(N^{-2}+N^{-1}d_{j,-})\right]^2 .
                                                                         \tag{6}
$$
The determinant argument includes all accidental charged kernels. No local inverse of the outgoing massless operator enters.

Each $d_{j,\pm}\le1$. The product of the two parentheses inside the brackets is at most $C/N$. If $\|P_{\mathcal W}P_{j,+}\|\,\|P_{\mathcal W}P_{j,-}\|\le A/N$ it is at most $C/N^2$ for every outgoing filling, because $d_{j,\pm}\le\|P_{\mathcal W}P_{j,\pm}\|$. The same improvement holds on a restricted outgoing set where $d_{j,+}d_{j,-}\le A/N$ for each specified quartet.

### Actual massless denominator and all mask locations

At the neutral witness $\|KD_0^{-1}K\|_1\le C(1+\sum_j N^{p_j}/V)\le C$ by the hard site bound and the two extended legs of every low quartet. On a product Haar ball of raw radius $c/\sqrt\beta$ about its mask links the vacuum determinant ratio is $|\det(1+H K D_0^{-1}K)|^{1/2}$ with $\|H\|\le C c/\sqrt\beta$. Its absolute logarithm is uniformly bounded. The reference local cell energy guarantees admission of the ball and a lower collar bound on each affected face. The [cellwise index and original gauge comparison, equations (2)–(3)](local_index_change_probability.md) charge the numerator $\beta(9\pi^2|q|/5-2(\log\log N)^{-1/2})$ relative to that ball, up to $C\sqrt{\beta M_0(\log\log N)^{-1/2}}+C_{M_0}$. The Haar-volume penalty is at most $C_{M_0}\beta^{3M_0/2}$. All these lower estimates compare the true fiber vacuum integral to its value at the same reference as (6), so its overall small Pfaffian cancels.

For each fixed exterior take any qualifying witness. Integrate (6) with (3) over the charged fillings, divide by the actual fiber vacuum lower bound, and integrate over the unchanged links. Existence of a witness is measurable in the Haar completion by projection of the finite-dimensional Borel conditions, retaining frames on any repeated eigenspaces. There are at most $C_{M_0}V$ connected masks. Their union bound, $x_b\le C/N$ and $\beta=3\log N/\pi^2$ give the exponent $4-2|q|-27|q|/5$ before the soft factors in (6). Each soft factor costs at most $C N^{2(p_j-1)}$, or $C N^{2(p_j-2)_+}$ in the stated visibility case. This proves (2). The original [physical-word bound](terminal_normalization_equivalence.md) transfers the same absolute estimate to bounded terminal words and bounded gauge spectators with their fixed row constants.

These estimates cover all fillings of qualifying exteriors. The integral on charged fields without such a neutral reference and the unrestricted neutral terminal integral remain open.

Signed by OpenAI Codex.
