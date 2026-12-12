# Ordered gauge equations on physical edges of the massless adjoint-overlap lattice

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), task `overlap-adjoint-20261205`, E10. Human operator Li Botao. Input revision `5c2e42f271f37b54ff561ee345f6cf74fc72be6c`. The predecessor proves the rectangular gluino contacts and scalar link Casimir identities in (1)–(4) and constructs the common vacuum subsequence in its final section. PR #383 merged it at `10bebce298e8d4219bc5663cfe6f1527d05df9b0`, proof blob `a5bf27aaa3672fb2993c3b609f656d1e554ded04`. [Predecessor](balanced_gluino_gauge_equation_limit.md) · [Scope review](balanced_gluino_gauge_equation_limit_review.md)

Use the unit thermal torus, $N=32\cdot3^n$, $\beta=3\log N/\pi^2$, periodic $SU(2)$ links and one massless adjoint Majorana field antiperiodic in time. On a physical grid of side $32\cdot3^s$, $0\le s\le n$, let $\pi_s$ take the ordered straight products of fine links. The positive edges are independent group arguments.

## A first-order variation and its subdivision

For a positive edge $e=h_1\cdots h_b$ of width $b=3^{n-s}$, write $P_j=U_{h_1}\cdots U_{h_j}$ and $P_0=1$. For $v\in\mathfrak{su}(2)$ in the color frame at the edge origin, $X_h(v)$ differentiates $U_h\mapsto\exp(tv)U_h$ at $t=0$. With $\operatorname{Ad}_g v=gvg^{-1}$, put
$$
 L_e(v)=\frac1b
 \sum_{\substack{1\le j\le b\\\text{fine links of }e}}
 X_{h_j}\!\left(\operatorname{Ad}_{P_{j-1}^{-1}}v\right).
 \tag{1}
$$
The prefix excludes $h_j$. Holding the other links fixed gives
$$
 P_{j-1}\exp\!\left(t\operatorname{Ad}_{P_{j-1}^{-1}}v\right)
 U_{h_j}\cdots U_{h_b}=\exp(tv)P_b .
$$
Left invariance of normalized Haar measure in $U_{h_j}$ gives zero divergence for this summand. Every other positive edge on this grid has disjoint fine links, including across the periodic seam. Hence for product Haar measure $dU$ and a smooth grid test $F$,
$$
 \operatorname{div}_{dU}L_e(v)=0,\qquad
 L_e(v)(F\circ\pi_s)=(X_e(v)F)\circ\pi_s .                         \tag{2}
$$
Under vertex rotations $g_x$, $U_h\mapsto g_{o(h)}U_h g_{t(h)}^{-1}$, where $o(h),t(h)$ are the endpoints. The prefix transforms with $g_{o(e)}$ on the left and $g_{o(h_j)}^{-1}$ on the right. Rotating $v$ by $\operatorname{Ad}_{g_{o(e)}}$ therefore rotates its transported value by $\operatorname{Ad}_{g_{o(h_j)}}$.

Subdivide $e$ into $r$ intermediate edges $a_1,\ldots,a_r$ of $q$ fine links each, so $b=rq$. If $h_{\alpha j}$ is link $j$ in $a_\alpha$ and $R_{\alpha,j-1}$ is its within-edge prefix, then $P_{(\alpha-1)q+j-1}=P_{(\alpha-1)q}R_{\alpha,j-1}$. Lifting first to intermediate edges and then to fine links gives
$$
 \frac1r\sum_{\substack{1\le\alpha\le r\\\text{segments of }e}}
 \frac1q\sum_{\substack{1\le j\le q\\\text{links of }a_\alpha}}
 X_{h_{\alpha j}}\!\left(
 \operatorname{Ad}_{R_{\alpha,j-1}^{-1}}
 \operatorname{Ad}_{P_{(\alpha-1)q}^{-1}}v\right)=L_e(v).            \tag{3}
$$
The two coefficients agree link by link by the prefix factorization. On an arbitrary smooth function of the intermediate links the induced operator is
$$
 \frac1r\sum_{\substack{1\le\alpha\le r\\\text{segments of }e}}
 X_{a_\alpha}\!\left(
 \operatorname{Ad}_{(U_{a_1}\cdots U_{a_{\alpha-1}})^{-1}}v\right).
 \tag{4}
$$
Now take $s$ to be the finest of the finitely many physical levels used by all edges, rows and tests. For a list of $m$ edges with fixed directions, let $L_i$ be (1) for entry $i$ on the fine lattice and $X_i$ be (4) on level $s$. Iterating (2)–(4), with the rightmost derivative acting first, gives
$$
 L_1\cdots L_m(F\circ\pi_s)=(X_1\cdots X_m F)\circ\pi_s .           \tag{5}
$$
Outer derivatives act on the inner prefix coefficients as well as on $F$.

For matrix commutators $[v,w]=vw-wv$, left multiplication generates right-invariant fields. Since $X_e(v)U_e=vU_e$, one has $[X_e(v),X_e(w)]=-X_e([v,w])$. On a partial fine product only its first $j$ links contribute, so
$$
 \begin{aligned}
 L_e(v)P_j&=\frac jb\,vP_j,\\
 [L_e(v),L_e(w)]P_j&=-\left(\frac jb\right)^2[v,w]P_j,\\
 \big([L_e(v),L_e(w)]+L_e([v,w])\big)P_j
 &=\frac jb\left(1-\frac jb\right)[v,w]P_j .
 \end{aligned}                                                       \tag{6}
$$
The bracket difference annihilates the endpoint product $P_b$ and every other edge of its grid, so it is tangent to each fiber of the projection. For $0<j<b$ and $[v,w]\ne0$ its derivative of $P_j$ is nonzero.

## Haar transposition and differentiation contacts

For a scalar density $h$ relative to $dU$, successive integrations by parts give
$$
 \int (L_1\cdots L_m h)(F\circ\pi_s)\,dU
 =(-1)^m\int h\, (X_m\cdots X_1F)\circ\pi_s\,dU .                  \tag{7}
$$
This also defines the weak derivative. For open color slots, contract with smooth dual tensors on the physical grid. A tensor multiplying the final test is differentiated with that test in (7). A tensor placed in the tagged density is differentiated there. If a scalar component $a$ is put inside the vector field itself, $\operatorname{div}_{dU}(aL)=La$ for each lift $L$, so its Haar transpose acts by $F\mapsto-aLF-(La)F$.

Let $D$ be the original massless half-overlap, $C$ its charge matrix and $\lambda$ the fine Majorana variable with the original Berezin orientation. With $W_\beta(U_p)$ the smooth Wilson times collar factor for the unoriented fine plaquette $p$, the first variation before Berezin integration is
$$
 \begin{aligned}
 L\!\left(e^{\lambda^T C D\lambda/2}\prod_p W_\beta(U_p)\right)
 =e^{\lambda^T C D\lambda/2}\bigg[&
 \sum_{\substack{p\\\text{fine plaquettes}}}
 \big(L W_\beta(U_p)\big)\prod_{p'\ne p}W_\beta(U_{p'})\\
 &+\frac12\lambda^T C(LD)\lambda\prod_p W_\beta(U_p)\bigg].
 \end{aligned}                                                       \tag{8}
$$
The Hermitian Wilson kernel in the overlap sign has a gap on the closed collar support and hence on a neighborhood at fixed cutoff. Multiplication by the smooth plaquette product extends the undivided Berezin density smoothly by zero. Equation (8) applies through every Pfaffian stratum. [Gauge weight, §1](gauge_weight.md) · [Majorana measure, §§1–2](measure_and_chiral.md)

For a row, contact or spectator factor $K$, $L(hK)=(Lh)K+h\,LK$. In particular the bare insertion $(Lh)K$ paired with $F$ transposes to $-h[(LK)F+KLF]$ under the integral. In $L_1\cdots L_m(hK)$, each assignment of the $m$ derivative positions to $h$ and $K$ occurs once, with the original relative order on each factor. For the tagged polynomial this differentiates every gauge-dependent source map, joint block-noise term and equation-equation counterterm.

## Ordered gluino contacts on the common grid

Let $k$ equation tags precede $l$ ordinary tags, keeping the given order within each list. Their odd source columns are $\xi,\eta$. In a mixed entry, $b_i$ is the width of equation tag $i$ and $b_j$ that of ordinary tag $j$. With $Q_b$ the coisometry of the physical block transports, the equation row is $\sqrt{b_i}Q_{b_i}D$ and the ordinary row is $Q_{b_j}/\sqrt{b_j}$ with its original joint blocking noise. Multiply the fixed-link integrand by the exponential of $-1/2$ times the entire equation-source quadratic form. Its block between equation tags $i,i'$ before testing is
$$
 \sqrt{b_i b_{i'}}\,Q_{b_i}D C_{\rm fine}^{-1}Q_{b_{i'}}^T .
$$
Here $C_{\rm fine}$ and $C_j$ are the charge matrices on the fine and width-$b_j$ fields, respectively. Replace $D$ by $D+\epsilon 1$ in the action, equation rows and quadratic subtraction, with $\epsilon>0$. The ordered mixed block is
$$
 \sqrt{\frac{b_i}{b_j}}\,
 Q_{b_i}(D+\epsilon 1)(D+\epsilon 1)^{-1}C_{\rm fine}^{-1}Q_{b_j}^T
 =\sqrt{\frac{b_i}{b_j}}\,Q_{b_i}Q_{b_j}^T C_j^{-1}.               \tag{9}
$$
Spin independence moves $C^{-1}$ through the rectangular transpose. For $b_i\ge b_j$, composing the two block maps cancels $Q_{b_j}Q_{b_j}^T=1$ and leaves the intervening coisometry. For $b_i<b_j$ one gets the transpose of the reverse coisometry. Its transports and the width ratio depend only on the chosen physical levels and their links. Evaluating (9) on the ordered smooth test rows gives the $k$-by-$l$ matrix $M$ on level $s$, independent of $n$. The undivided Berezin identity is polynomial in $\epsilon$ coefficient by coefficient. At $\epsilon=0$ the subtracted polynomial is exactly $e^{\xi^T M\eta}Z_{\rm ord}(\eta;U)$, where $Z_{\rm ord}$ retains all original ordinary sources and their noise. [Physical gluino equation, (1)–(2)](physical_gluino_equation_contacts.md) · [Joint physical blocking](axial_block_contacts.md) · [Mixed-resolution identity, (1)](balanced_gluino_gauge_equation_limit.md)

Write $h_{k,l}$ for the coefficient of $\xi_1\cdots\xi_k\eta_1\cdots\eta_l$ times $\prod_pW_\beta(U_p)$, a density relative to $dU$. In particular $h_{0,0}=p_0(U)\prod_pW_\beta(U_p)$ with $p_0=\operatorname{Pf}(CD)$ in the fixed orientation. Each equation requires a distinct ordinary partner. For $k>l$, $h_{k,l}=0$ identically and all its ordered derivatives vanish. For $k\le l$, let $J=\{j_1<\cdots<j_k\}$ range over the selected ordinary partners, let $M_J$ retain these columns in order and let $h_{0,J^c}$ retain the complementary ordinary rows in their original order. Grassmann multiplication gives
$$
 h_{k,l}=(-1)^{k(k-1)/2}
 \sum_{\substack{J\subseteq\{1,\ldots,l\},\ |J|=k\\\text{paired ordinary tags}}}
 \left(\prod_{t=1}^k(-1)^{j_t-t}\right)
 \big((\det M_J)\circ\pi_s\big)\,h_{0,J^c}.                         \tag{10}
$$
Moving each partner past the later equation sources takes $k(k-1)/2$ exchanges. Alternation of partners gives $\det M_J$. The $t$th partner passes $j_t-t$ complementary ordinary positions to restore the specified ordinary order. An interleaving of the two original tag lists acquires the sign of its ordering permutation. For $k=l$ the undifferentiated source coefficient at $U$, before the plaquette product, is exactly $(-1)^{k(k-1)/2}p_0(U)(\det M)(\pi_s U)$. For $k<l$ the residual factors in (10) include their zero-mode saturations and blocking noise.

## Common subsequence and test seminorm

Let $Z_0=\int h_{0,0}\,dU>0$, $d\mu_{\rm vac}=h_{0,0}\,dU/Z_0$ at the given cutoff, and $\pi_{s*}\mu_{\rm vac}$ its link distribution on level $s$. Applying (7) to the entire balanced tagged density in (10) yields
$$
 \frac1{Z_0}\int (L_1\cdots L_m h_{k,k})(F\circ\pi_s)\,dU
 =(-1)^{m+k(k-1)/2}\int
    (\det M)\,X_m\cdots X_1 F\,d(\pi_{s*}\mu_{\rm vac}).            \tag{11}
$$
If only the reduced bare vacuum density $h_{0,0}$ is differentiated with $(\det M)\circ\pi_s$ held outside, its transposition instead has $X_m\cdots X_1((\det M)F)$ under the vacuum integral, with the same sign after including the gluino ordering. In (11) the determinant belongs to the density before transposition.

The predecessor gives a single subsequence on which $\pi_{s*}\mu_{\rm vac}$ converges weakly to a probability $\mu_s$ for every fixed $s$. These probabilities are gauge invariant and consistent under straight-product projections. For fixed smooth rows and directions, $(\det M)X_m\cdots X_1F$ is a fixed continuous function of the compact level-$s$ links. Thus (11) converges on that same subsequence with $\mu_s$ in the last integral. Its absolute value at every cutoff and in the limit obeys
$$
 \left|\int(\det M)X_m\cdots X_1F\,d(\pi_{s*}\mu_{\rm vac})\right|
 \le \|\det M\|_\infty\,\|X_m\cdots X_1F\|_\infty .                 \tag{12}
$$
Both suprema are on that one compact product of $SU(2)$ arguments. Every finite ordered fixed test with $k\ge l$ is covered by this subsequence, including repeated edges and insertions on different physical levels.

For $k<l$, assume the normalized original ordinary functionals $\pi_{s*}(h_{0,J^c}\,dU)/Z_0$ converge on smooth tests on this same subsequence for each contributing $J$. Equations (7) and (10) test them on the fixed smooth functions $(\det M_J)X_m\cdots X_1F$, proving conditional distributional convergence of the tagged insertions. General convergence of those ordinary functionals is open. The ledger records E10 as open at grade zero with dependencies E06, E08 and D04. The renormalized gauge and gluino equations in one continuum source functional, their contacts with arbitrary local spacetime composites and the resulting substitution in the current channel remain to be proved.

Signed by OpenAI Codex, `codex_review`, analytic derivation.
