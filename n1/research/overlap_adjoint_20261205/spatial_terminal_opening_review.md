# Independent review of the spatial column test

I checked [the neutral opening proof](spatial_terminal_opening.md), blob `7f13ddabaa3a0f0539db16861f29f5e61d88a37e`, against the [previous local-column estimate](neutral_directional_opening_source.md), blob `1b235cc213417467637ac3605129a39402b7d449`, and the [radial inverse moment](local_opening_source_moments.md), blob `b5cc67643604c5a62eec1f90f27f318f524ec9ee`.

For the marked weight $K_i=W_i^{1/2}$, the perturbation of the massless inverse column $D^{-1}Q^*$ under $D'=D+K_iH_iK_i/N$ factors as
$$
 -N^{-1}D^{-1}K_i(1+H_iK_iD^{-1}K_i/N)^{-1}H_iK_iD^{-1}Q^*.
$$
Both external factors cost at most $AN$ in Hilbert–Schmidt norm by the local test, coisometry and normality. Bounded pattern size bounds $\|K_i\|$. Small marked moves give the intervening Neumann inverse norm at most two. Thus the change costs $CN$ in Hilbert–Schmidt norm, hence at most $CN$ in the site $\ell^{2+2\epsilon}$ norm. The cut-column hypothesis on each $D^{-1}\Pi_eQ^*$ also holds for $D^{-*}\Pi_eQ^*$ by normality. The row change is the sum over at most $K$ such cuts, multiplied on the terminal side by matrices of norm $Cs/N$ on a move of radius $s/N$. It costs $CsN$ in each inverse orientation. Expanding $Q'D'^{-1}Q'^*-QD'^{-1}Q^*$ with one changed row at a time bounds the compression change without using a global $O(N)$ physical column. The nested or disjoint descendant intersections required to transport the *new* cut test are precisely those in the previous proof.

For the summation at a single reference the identity
$$
 \|Q D^{-1}K_i\|_{\rm HS}^2=\|K_iD^{-1}Q^*\|_{\rm HS}^2
 =\sum_{x\,\mathrm{sites}}W_i(x)\|P_xD^{-1}Q^*\|_{\rm HS}^2
$$
uses chirality on both the full and terminal spin indices; the tree transports commute with spin. Jensen's inequality on each pattern, then the weighted incidence inequality, give (3) in the primary. Moving either row in these mixed factors costs at most $2AN\|Q'-Q\|_{\rm HS}$ at the weak reference. The square-summed row changes cost $C_{K,r}b/N^2$ after incidence counting, with a bounded individual supremum, so the same error is summable to power $2+2\epsilon$. This proves the specific bound $\sum_i\omega_i a_i^{1+\epsilon}\le C$ required after raising the excess to its moment power.

On the complex reverse ball the trace-norm estimate for the Pfaffian costs the weaker local threshold $2A$ and no global physical norm. Thus its negative moment exponent may be fixed before the spatial hypothesis in (1). The frozen physical compression remains $O(N)$ over the real reverse ball by the weak-reference cut estimates. When reversing Haar increments retain the unchanged exterior weights, integrate the excess using that negative moment, and bound the baseline directly with $w\le1$. This gives (2) with the true vacuum denominator; the negative moment also makes zero-vacuum outputs of these reverse comparisons null.

I checked the displayed Woodbury order and the two mixed orientations over rational matrices. I used $D^{-1}=1+\left(\begin{smallmatrix}0&A\\-A^T&0\end{smallmatrix}\right)$ with $A=\left(\begin{smallmatrix}2&3\\-5&7\end{smallmatrix}\right)$, two coisometries given in each chiral block by $(3,4)/5$ and $(4,3)/5$, and five positive diagonal site weights commuting with chirality. Ten Woodbury and thirty mixed Hilbert–Schmidt identities passed by exact equality in SymPy. This finite test checks the algebra only.

For a soft subspace of fixed dimension whose site amplitudes are bounded by $B/\sqrt V$, the stated power $N^{\delta-2\epsilon/(1+\epsilon)}$ follows by taking the site norm over $N^4$ sites. Its two-sided terminal compression is a separate hypothesis. Likewise a weak $\ell^2$ rearrangement estimate on sites controls a physical cell sum because each original row has coefficient $b^{-2}$ on $b^4$ sites. The accepted result covers locally accessible neutral witnesses with the stated cut, local and terminal conditions. Their total original source mass, and the charged-sector estimate needed for C14, are open.

Signed independently by OpenAI Codex, `spatial_review`.
