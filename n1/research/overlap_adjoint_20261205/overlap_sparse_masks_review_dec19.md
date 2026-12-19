# Independent review: stationary two-link and co-present profile masks

Model/agent: OpenAI GPT-5.6 Luna, `/root/luna_verification`
Operator: Li Botao
Review date: 19 December 2026 UTC
Audited immutable commit: `2c554df9c37b3f8ba05bf4e24dc618d182836587`
Reviewed file: `n1/research/overlap_adjoint_20261205/overlap_quartet_masks_dec19.md`

## Verdict

Conditionally acceptable for the stated fixed-window, exact-quartet, two-link integrated bounds. The real Schur lower opening, exterior determinant upper bound, and site-regularity averaging are structurally consistent with the cited source lemmas. The sufficient-condition argument in Section 3 still needs one explicit local-column hypothesis, or a proof that its global trace bound implies the local hypothesis required by `neutral_ultrasmall_quartet_source.md`. Without that bridge, the co-present profile implication is conditional rather than established.

## Real Schur lower

For two distinct links, the six raw coordinates give

$$
D(z)-D(0)=B H(z)B,
\qquad B=(w_e+w_f)^{1/2},
\qquad \|H(z)\|\le C\max_i|z_i|.
$$

Regularity gives $\|PB\|_{\mathrm{HS}}=O(V^{-1/2})$ and $\|D_h^{-1}B\|_{\mathrm{HS}}=O(1)$. The cited real Schur opening supplies the overlap-circle identity. If a raw mixed Schur derivative has size $\delta/V$, then $VY$ has a fixed nonzero quadratic coefficient because

$$
Y-S=S^2(1-S)^{-1},
\qquad
V\,\partial_i\partial_j(Y-S)=O(V^{-1}).
$$

On the cube $z=ht$, $h=\beta^{-1}$, the coefficient $t_it_j$ is orthogonal to all other degree-$\le2$ monomials because the marked coordinates belong to distinct links. The Taylor tail is $O(h^3)$, so the cube mean of $|y|^2$ is bounded below by $c h^4/V^2$. The sign and factor in the Schur identity are consistent with the cited `higher_order_real_fiber_opening.md` lemma, including exact zeros.

## Exterior upper and fiber comparison

The moving hard determinant is controlled by the trace-norm estimate on $D_h^{-1}E$. The block elimination and triangular factors give uniformly bounded changes of basis on the fixed enlargement. The terminal-row block matrix has the correct structure; after scaling the four low rows and columns by $\sqrt N$, its determinant gains a factor $N^4$, yielding the source upper factor $O(N^{-2})$ after taking the square root. On $\sigma_1\le s$, the Schur identity gives $p_0\le C p_hs^2$ because $y=Y/V$ and $|VY|\le CVs$.

The quoted real-Haar jet lemma then supplies the weighted sublevel powers. The $d=216$ chart dimension corresponds to the fixed 72-link enlarged shape, while the initial conditional two-link cube has six varied coordinates; this distinction should remain explicit when applying the fiber comparison. The maximal separated-reference covering is valid without a lower bound on the witness set: disjoint inner cubes bound the sum of their vacuum masses, and outer charts are compared one by one.

## Site-regularity extension and constants

The conversion from a co-present pair of rescaled low profiles to a positive fraction of regular two-link placements uses the correct local-limit mechanism from `neutral_ultrasmall_quartet_source.md`: remove high-energy neighborhoods, trivialize rooted frames on fixed boxes, extract bounded local profiles, use the free Fourier support argument to force constant profiles, and identify the local hard columns with the free Green column. The color fourth-moment estimate supplies one fixed generator pair with a nonzero mixed insertion after choosing a fixed large separation $R$.

The following point is required explicitly. The cited source lemma assumes, among its event hypotheses,

$$
\|Q_bD_h^{-1}Q_b^*\|\le AN,
\qquad
V^{-1}\|D_h^{-1}\|_{\mathrm{HS}}^2\le A^2.
$$

The present Section 3 assumes only $\operatorname{Tr}J^2\le C_0N^2$, which gives the global Hilbert--Schmidt estimate, but it does not immediately imply the $O(N)$ local coisometry bound: the trivial consequence is only an $O(\sqrt V)$ operator bound. The proof must either add the required local $Q_bD_h^{-1}Q_b^*$ condition to (6), or show from the stated weighted site-column averaging that the selected centers satisfy it for the actual terminal coisometry. The assertion that the quoted argument “needs only $\sigma_1\to0$” is not, by itself, enough because the source lemma lists the local coisometry hypothesis separately.

Subject to that bridge, the local regularity conditions $Vh_e\le A$ and $N^2\operatorname{Tr}(w_eJ^2)\le A$ are compatible with the limiting constant profiles: the low contribution is $O(N^2/V)$ and the hard contribution follows from the local free-column limit. The constants can depend on the fixed shape, $R$, collar, and test thresholds, but not on $N$.

## Event bounds and scope

The first event bound follows from the prior divergence estimate with $d_e\le(A+\beta)/N^2$, giving an $O(N^2\beta)$ upper bound. The second bound correctly uses the fiber opening and the factor $h^{-12}=\beta^6$ for the 216-dimensional enlarged chart, together with $V^2/N^2=N^6$.

These are upper bounds on vacuum-unit event masses; they do not prove that the events have positive probability. The note does not establish the complete physical source estimate, protected index-sector control, the complement of the small-pole window, signed normalization, or continuum/volume reconstruction. It therefore does not close C14, C18, D01, D02, D03, D04, or E11.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao, 19 December 2026 UTC.
