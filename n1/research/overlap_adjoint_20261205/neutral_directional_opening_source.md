# Neutral source moments from physical and local inverse columns

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14. Li Botao, operator. OpenAI Codex, derivation. At $N=32b$ let $D$ be the thermal half-overlap, $Q=Q_b$ the original physical row coisometry of fixed complex rank $r$, $t=2/(b-1)$, $p_0=|\det D|^{1/2}$ and $T_b=c_b^{r/2}|\det(D+tQ^*Q)|^{1/2}$, with $c_b=(1-b^{-1})/2$. Write $Z_0=\int p_0\,d\mu_\beta$ for the original vacuum partition. All masses below use the original gauge density at $\beta=3\log N/\pi^2$.

Use the [weighted list of link sets](distributed_local_opening_source.md), blob `13ae70fb654e35ac4323e2c56a2f36185c859694`. At each cutoff let $P_i$ be nonempty sets of at most $K$ positive fine links. Each nonnegative weight $\omega_i$ depends only on the exterior of $P_i$, and $\sum_{i:e\in P_i}\omega_i\le1$ for each link and field. Use the diagonal site weight $W_i(x)=\sum_{e\in P_i}e^{-\kappa d_N(x,e)}$, with $d_N$ the distance to the nearer endpoint. Choose the small fixed exponent $\kappa$ as in the local Wilson contour estimate below. Fix $A,L>0$ and a compact subset of the positive plaquette collar.

First take $P_i$ consisting of bonds absent from every physical row path, so resampling those bonds leaves $Q$ fixed. Say $i$ succeeds at a neutral field if its incident faces lie in the declared compact subset and one can change the links of $P_i$ by chords at most $L/N$, leaving all other links unchanged, to an invertible admitted witness with
$$
 \|D^{-1}Q^*\|_{\rm HS}\le AN,\qquad
 \|D^{-1}W_i^{1/2}\|_{\rm HS}\le AN.                                      \tag{1}
$$
Allow bonds on the physical forest as well under the additional witness test (6) below. Put $w=\min(1,\sum_{i\;\mathrm{successful}}\omega_i)$. For some $\epsilon>0$ and $C<\infty$ independent of the fine cutoff and the list,
$$
 \begin{aligned}
 &\int_{p_0>0}w p_0(T_b/p_0)^{1+\epsilon}\,d\mu_\beta\le C Z_0,
 \qquad \int_{p_0=0}wT_b\,d\mu_\beta=0,\\
 &\int_{T_b>R p_0} w T_b\,d\mu_\beta\le C R^{-\epsilon} Z_0,
 \qquad \int_{T_b>R p_0} w p_0\,d\mu_\beta\le C R^{-1-\epsilon} Z_0
 \quad(R\ge1).                                                           \tag{2}
 \end{aligned}
$$
Set $w=0$ off the neutral sector. On an event with successful total weight at least $\theta\in(0,1]$, the corresponding unweighted integrals obey (2) with right-hand constant $C/\theta$. The constants can depend on the fixed collar, $A,K,L$ and $r$. The theorem assumes no cutoff-uniform lower bound on $N\sigma_{\min}(D)$ at the witness.

### Retaining an open set of witnesses

On changing $P_i$ by chords $s/N$ the gapped Wilson sign contour gives
$$
 D'-D=N^{-1} W_i^{1/2} H_i W_i^{1/2},\qquad
 \|H_i\|\le C_K s,\quad \operatorname{Tr}W_i\le C_K .                    \tag{3}
$$
This holds at a real reference also for complex radial parameters $|z|\le4$ in the normalized resampling disk, with $s$ replaced by $4C(L+1)$. In fact the only changed hopping blocks are at the marked endpoints. The Wilson resolvents at the two ends of the change have exponential site kernels on a fixed contour. For the complex path continue inverse links by their analytic inverses. The stencil is within $C_Ks/N$ of its real reference, so the contour persists and its weighted resolvent bounds follow by small perturbation after exponential conjugation. Dividing the two endpoint exponential factors in each term by $W_i(x)^{1/2}W_i(y)^{1/2}$ still leaves bounded row and column sums when $\kappa$ is small enough. This proves (3) independently of the pattern diameter.

At a witness of (1), $\|D^{-1}(D'-D)\|\le C_K A s$. Choose a fixed $0<\rho<1$ so this is at most $1/2$ for $s\le\rho$. The exact identity $D'^{-1}=(1+D^{-1}(D'-D))^{-1}D^{-1}$ then bounds the new inverse on the same columns by twice their witness bounds. In particular a $\rho/N$ ball of changed links is invertible and obeys (1) with enlarged constants. For moving rows the corresponding stability is verified below. The compact incident faces ensure admission all along these small moves for large $N$. In the product move of radius $(L+1)/N$ from the original field, this ball has normalized Haar probability bounded below by a positive constant depending on $K,\rho,L$ only. Gauge weights across the move have bounded ratio by the finite number of touched faces and $\beta/N\to0$.

At a reference in this weaker witness set let $f=p_0(U')/p_0(U)$ for the reverse resampling outputs. On its complex disk, (3) gives
$$
 \|D^{-1}[D(z)-D]\|_1\le N^{-1}\|D^{-1}W_i^{1/2}\|_{\rm HS}
    \|H_i(z)\|\,\|W_i^{1/2}\|_{\rm HS}\le C .                            \tag{4}
$$
The holomorphic charge Pfaffian ratio equals one at zero and has uniformly bounded modulus by (4). The radial Jensen, Blaschke, and Harnack estimate of [the local source moment proof](local_opening_source_moments.md), blob `b5cc67643604c5a62eec1f90f27f318f524ec9ee`, applies in at most $3K$ Haar coordinates. Hence $\mathbb E f^{-\epsilon}\le C$ for some fixed $\epsilon>0$, and zero-vacuum outputs have zero reverse probability.

### Subtracting the original physical response and summing the marks

In this paragraph $D,Q$ are at the reference and $Q'$ denotes the actual output rows. We have $\|D^{-1}Q'^*\|_{\rm HS}\le C N$, trivially for fixed rows and by the cut calculation below otherwise. The determinant lemma bounds the frozen reference factor $|\det(1+tQ'D^{-1}Q'^*)|^{1/2}$ by $(1+C tN)^{r/2}$. Also $\operatorname{Re}D^{-1}=1$ by the overlap circle, so $1+tQ'D^{-1}Q'^*$ has inverse norm at most one. Define $a_i$ at each eligible reference to be $t/N$ times the supremum over its outputs of
$$
 \|Q'D^{-1}W_i^{1/2}\|_{\rm HS}^2+\|W_i^{1/2}D^{-1}Q'^*\|_{\rm HS}^2.
$$
The determinant interpolation of the local proof now uses the two reference inverses $D^{-1}$ and $(D+tQ'^*Q')^{-1}$. Its constant coefficient **inside the trace-norm bound** costs at most $C$ by (4) or by $N^{-1}\|W_i^{1/2}\|_{\rm HS}\|D^{-1}W_i^{1/2}\|_{\rm HS}$. By Woodbury its linear coefficient costs at most $Ca_i$ with the preceding contraction in the middle. The skew block Pfaffian polynomial is bounded at radius $2+1/a_i$ and Cauchy's estimate between its values at zero and one gives
$$
 (T_b(U')-C p_0(U'))_+\le C p_0(U)a_i.                                  \tag{5}
$$
When $a_i=0$ the polynomial is constant. The coisometry and charge symmetry use the real output rows here. No inverse or sign estimate on global spectator modes outside (1) occurs in this comparison.

At fixed reference set $a_i=0$ for patterns for which its witness bounds or collar fail. For input rows, (1) and $\sum_i\omega_i W_i\le C1$ bound the weighted sum of both squared factors times $t/N$ by $C(t/N)(AN)^2\le C'$. Here normality gives identical norms on every column for $D^{-1}$ and $D^{-*}$. If no pattern qualifies there is nothing to sum; otherwise (1) on the physical rows holds at the common reference. For a moving $Q'$ each factor changes by at most $C N\|Q'-Q\|_{\rm HS}$, using the local inverse bound on $W_i^{1/2}$ and normality also for the adjoint. The weighted sum of the squared row changes is at most $C_{K,r} b/N^2$: each fine endpoint has coefficient $b^{-2}$; the squared transport change is bounded by $C_K/N^2$ times the number of marked bonds on its path; after (weighted) incidence summation this costs at most the path length $4b$. Thus $\sum_i\omega_i a_i\le C$, and also $a_i\le C$ for each eligible pattern by (1) locally and coisometry.

Use the positive witness-ball fraction for each successful pattern. At reverse resampling its exterior weight $\omega_i$ is unchanged. By (5), the positive excess to power $1+\epsilon$ divided by $p_0(U')^\epsilon$ costs at most $C p_0(U)a_i^{1+\epsilon} f^{-\epsilon}$. Integrating (4)'s inverse moment and summing $\omega_i a_i^{1+\epsilon}$ bounds the excess integral by $C Z_0$. Reintroduce the base term directly in the forward measure using $w\le1$. The null-set assertion follows by the same reverse comparison. On $T_b>R p_0$ one has $T_b\le R^{-\epsilon}p_0(T_b/p_0)^{1+\epsilon}$ whenever $p_0>0$. This gives both source-ratio tails in (2).

### Physical rows through marked tree bonds

The composed [physical row paths](uv20_exact_blocking.md) form a rooted forest. At a ternary subdivision, each coarse increasing-tree link expands into the straight path of three fine links. Its first two links lie on the axis in the source cell's increasing tree, and its last enters the target-cell root. Keeping these intercell links and all fine cell trees is again a rooted tree, with its paths precisely the prescribed concatenations. Induction gives this statement over all blocking steps at width $b=3^j$. For each marked forest edge $e$ let $\Pi_e$ be the fine coordinate projection on the descendant sites whose physical path traverses $e$. Their spin and color fibers are retained in full. For any $P_i$ meeting the forest impose, in addition to (1),
$$
 \|D^{-1}\Pi_e Q^*\|_{\rm HS}\le A N^2
 \quad\text{for every marked forest edge }e\in P_i.                        \tag{6}
$$
A bond off the forest has no cut condition.

While changing a fixed pattern, each path product telescopes at the changed tree edges. In the term at $e$ take changed factors on its root side and original factors thereafter. Relative to the original transport this term is left multiplication at the terminal root by a matrix depending only on the path prefix to $e$, identical for every descendant of $e$. It has norm at most $Cs/N$ for chords $s/N$ since all endpoint transports are unitary and the marked hop changes by that amount. Consequently there are terminal matrices $C_e$, zero on the other root blocks, such that
$$
 Q'-Q=\sum_{e\in P_i\;\mathrm{forest\ bonds}} C_e Q\Pi_e,
 \qquad \|C_e\|\le C s/N .                                               \tag{7}
$$
Every pair of descendant sets is disjoint or nested. Restricting (7) on the right by any marked $\Pi_j$ therefore gives a sum of the same row pieces $Q\Pi_e$ or $Q\Pi_j$, with the same coefficient bounds. Equations (1), (6), and (7) prove $\|D^{-1}Q'^*\|_{\rm HS}\le C_{A,K,s}N$ on the whole reverse ball and $\|D^{-1}\Pi_j Q'^*\|_{\rm HS}\le C_{A,K,s}N^2$ for each marked cut. With $s=\rho$, left multiplication by the bounded inverse in the witness stability argument preserves these estimates, now for $D'^{-1}$ and the moved rows. The weak-reference constants in (3)–(5) can be chosen accordingly.

On a normalized singular vector $v$ of the normal overlap with positive singular value $\sigma$, (1) implies $\|Qv\|+\|W_i^{1/2}v\|\le 2AN\sigma$: each squared projection divided by $\sigma^2$ is one term in its respective Hilbert–Schmidt square. Thus small poles with sufficiently small projections need not violate the column estimates. At a fixed finite cutoff $W_i$ is strictly positive even far from its marked endpoints, so (1) still implies $\sigma\ge\sqrt{\min_xW_i(x)}/(AN)$. This lower scale can deteriorate exponentially with $N$. Formula (2) controls the tail of the actual source ratio on the tested fields. The absolute weight of fields outside that class remains open.

Signed by OpenAI Codex, source_review.
