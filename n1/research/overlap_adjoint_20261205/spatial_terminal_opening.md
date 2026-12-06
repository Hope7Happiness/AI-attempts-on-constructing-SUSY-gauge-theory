# Spatial moments of physical inverse columns at a neutral opening

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap, C14. Input main __83eebcf0e3a099c2c10f2854e30777ecf715c015__. Li Botao, operator. OpenAI Codex, derivation. Write $D$ for the thermal massless half-overlap, $Q=Q_b$ for its physical coisometry of fixed rank $r$, $N=32b$, $V=N^4$. Use $p_0=|\det D|^{1/2}$ and the full physical terminal density $T_b=c_b^{r/2}|\det(D+tQ^*Q)|^{1/2}$ with $t=2/(b-1)$, $c_b=(1-b^{-1})/2$. The denominator is the actual massless partition $Z_0=\int p_0\,d\mu_\beta$ at $\beta=3\log N/\pi^2$.

Use the finite link patterns $P_i$, exterior weights $\omega_i$, fixed collar, maximum move $L/N$ and site weight $W_i$ in [the neutral directional theorem](neutral_directional_opening_source.md). Each link belongs to patterns of total weight at most one. Each pattern has at most $K$ links. Put $K_i=W_i^{1/2}$ and let $P_x$ project onto the twelve fine coordinates at site $x$. The norm $\|\cdot\|_{\rm HS}$ is the complex Hilbert–Schmidt norm. Fix a constant $A$ for the local test $\|D^{-1}K_i\|_{\rm HS}\le AN$. There is $\epsilon>0$, fixed by $A,K,L$ and the Wilson contour, for which the old global test on the terminal columns can be replaced by the following two bounds at an admitted invertible neutral witness, for any fixed $B$:
$$
 \|QD^{-1}Q^*\|\le BN,\qquad
 \sum_{\substack{x\\\mathrm{fine\ sites}}}
 \left(\frac{\|P_xD^{-1}Q^*\|_{\rm HS}}{N}\right)^{2+2\epsilon}
 \le B^{2+2\epsilon}.                                                   \tag{1}
$$
For a marked bond $e$ on a terminal tree retain the previous cut test $\|D^{-1}\Pi_e Q^*\|_{\rm HS}\le BN^2$, with $\Pi_e$ the projection onto its descendant sites. There is no cut test off the forest. A pattern succeeds at a neutral input if its incident faces are in the stated compact collar and such a witness is reached by changing only its links by at most $L/N$. Write $w$ for the smaller of one and the total successful weight, and set $w=0$ outside index zero. Then
$$
 \int_{p_0>0} w p_0(T_b/p_0)^{1+\epsilon}\,d\mu_\beta\le C Z_0,\qquad
 \int_{p_0=0}wT_b\,d\mu_\beta=0,\qquad
 \int_{T_b>R p_0}wT_b\,d\mu_\beta\le C R^{-\epsilon}Z_0\quad(R\ge1).
                                                                         \tag{2}
$$
The fixed constant can depend on $A,B,K,L,r$ and the collar. The list and its positions may vary with cutoff. Even one successful pattern suffices when its weight is one.

### Stability of the witness test

At a real reference the localized Wilson contour gives $\Delta D=K_i H_i K_i/N$ with $\|H_i\|\le C_K s$ for chord moves of size $s/N$; $\operatorname{Tr}K_i^2\le C_K$. This includes the bounded complex radial continuations used for the Pfaffian. [Contour factorization, equation (3)](neutral_directional_opening_source.md)

For small fixed $s$ the norm of $D^{-1}\Delta D$ is less than $1/2$ by the local test. Thus the local and cut columns at the new field with the old rows are bounded by twice their original Hilbert–Schmidt bounds. The site sum in (1) requires a different argument because the full terminal column need not have Hilbert–Schmidt norm $O(N)$. The change
$$
 (D'^{-1}-D^{-1})Q^*
 =-D^{-1}K_i(1+H_i K_iD^{-1}K_i/N)^{-1}
                   H_i K_iD^{-1}Q^*/N
$$
has Hilbert–Schmidt norm at most $C_A sN$. Indeed $\|K_iD^{-1}Q^*\|\le\|D^{-*}K_i\|_{\rm HS}=\|D^{-1}K_i\|_{\rm HS}$ by normality and coisometry. The same estimate after left multiplication by $Q$ bounds the change of the two-sided terminal compression. A Hilbert–Schmidt error $CN$ costs at most $C$ in the spatial norm in (1), since the unnormalized site $\ell^{2+2\epsilon}$ norm is bounded by the site $\ell^2$ norm.

For real output rows $Q'$ the [tree telescoping identity, equation (7)](neutral_directional_opening_source.md) gives $Q'-Q=\sum_{e\in P_i\ {\rm on\ forest}} C_e Q\Pi_e$, with $\|C_e\|\le C s/N$. The cut tests give $\|D^{-1}(Q'-Q)^*\|_{\rm HS}\le C_{K,B}sN$. This also holds for $D^{-*}$ since $D$ is normal. It controls both the column change and the change from $QD^{-1}Q^*$ to $Q'D^{-1}Q'^*$ by expanding on its two sides. The same computation works with $D'$ after its inverse change: the new inverse multiplies old cut columns by $(1+D^{-1}\Delta D)^{-1}$. Intersecting two descendant sets gives one of the sets or the empty set, so the new cut columns with the new rows also satisfy the weaker bound $CN^2$. These arguments show that every successful pattern has a product ball of radius $\rho/N$ of weaker references about its witness, with $\rho>0$ fixed. Its fraction of the normalized radius-$(L+1)/N$ Haar move is bounded below uniformly.

### Summing the physical response before integrating the vacuum

For a weaker reference eligible for pattern $i$, let $f_i=p_0(U')/p_0(U)$ on its reverse move. The local determinant estimate
$$
 N^{-1}\|D^{-1}K_i H_i K_i\|_1\le C(A,K,L)
$$
on the complex disk follows from the two Hilbert–Schmidt factors. For fixed $A,K,L$ first take the weaker local threshold $2A$, then choose $0<\epsilon\le1/4$ small enough for the [radial Pfaffian inverse moment](local_opening_source_moments.md) to give $\mathbb E f_i^{-\epsilon}\le C$. This choice is independent of $B$ and of the spatial sum in (1).

For a real reverse output, its frozen reference source satisfies $|\det(1+tQ'D^{-1}Q'^*)|^{1/2}\le C$ by the compression bound and the cut estimate throughout the reverse ball. Its inner inverse is a contraction by $\operatorname{Re}D^{-1}=1$. Write $a_i$ for $t/N$ times the supremum over these outputs of the sum of squared Hilbert–Schmidt norms of $K_i D^{-1}Q'^*$ and $Q'D^{-1}K_i$. The [vacuum-subtracted Pfaffian interpolation, equations (4)–(5)](neutral_directional_opening_source.md) uses only the local trace bound, that frozen reference comparison and this $a_i$. It gives $(T_b(U')-C p_0(U'))_+\le C p_0(U)a_i$. Define $a_i=0$ on ineligible references. Individual $a_i$ are bounded by the local test.

It suffices to sum $a_i^{1+\epsilon}$ instead of $a_i$. For a common eligible reference put $u(x)=\|P_xD^{-1}Q^*\|_{\rm HS}/N$. Chirality conjugates $D^{-1}$ to $D^{-*}$ and intertwines the spin-independent site weights and physical rows. Hence the two mixed factors for input rows have equal Hilbert–Schmidt norms, whose squares divided by $N^2$ equal $\sum_x W_i(x)u(x)^2$. By Jensen on the normalized weights $W_i(x)/\sum_y W_i(y)$,
$$
 \sum_i\omega_i\left(\sum_{\substack{x\\\mathrm{sites}}}W_i(x)u(x)^2\right)^{1+\epsilon}
 \le C_K^\epsilon\sum_{\substack{x\\\mathrm{sites}}}u(x)^{2+2\epsilon}
                        \sum_i\omega_i W_i(x)\le C .
                                                                         \tag{3}
$$
Here $\sum_x W_i(x)\le C_K$ by exponential decay and $\sum_i\omega_i W_i(x)\le C$ by link incidence. The first sum in (3) may be restricted to eligible patterns; if the set is nonempty the spatial bound holds at that one common reference. The equality for the two mixed terms uses the local chirality relation; normality alone would not justify the sitewise equality for terminal columns.

Changing $Q$ to $Q'$ in either mixed factor divided by $N$ costs at most $C_A\|Q'-Q\|_{\rm HS}$ by the local test, including its adjoint. The sum of the $\omega_i$ times the squared suprema of these row changes is at most $C_{K,r}b/N^2$: each changed path has squared coefficient $C b^{-4}/N^2$ per incidence and length at most $4b$. The individual changes are bounded, so the same sum with powers $2+2\epsilon$ is also bounded. As $Nt\le96$, (3) proves $\sum_i\omega_i a_i^{1+\epsilon}\le C$.

Reverse the finite Haar moves, retaining the exterior weights. Applying the interpolation bound to the positive excess to power $1+\epsilon$, divided by $p_0(U')^\epsilon$, costs at most $C p_0(U)a_i^{1+\epsilon}f_i^{-\epsilon}$. The gauge weight ratio is bounded on the compact collar because only finitely many faces move by $O(1/N)$. Integrate, sum (3), then restore the base term directly using $w\le1$. The finite reverse inverse moment also gives zero probability of zero-vacuum outputs there. This proves (2).

### Two explicit spatial tests

If the decreasing rearrangement of the site numbers $u(x)$ satisfies $u_{(j)}\le B/\sqrt j$ for $1\le j\le V$, (1)'s sum is bounded by $B^{2+2\epsilon}(1+1/\epsilon)$. The terminal compression follows as well: a row on a physical cell has coefficient norm $b^{-2}$ at each of its $b^4$ sites, and $\sum_{j=1}^{b^4}j^{-1/2}\le2b^2$. Summing the fixed terminal row blocks costs a constant depending only on $r$. This weak $\ell^2$ test admits rearranged site profiles whose squared sum grows as $\sum_{j=1}^V j^{-1}$.

For a polynomial window suppose an invertible witness has at most a fixed number of soft singular coordinates, spanning a projection $P$ commuting with $D$, with $\sup_x\|P_xP\|\le B/\sqrt V$. On $1-P$ suppose the inverse norm is at most $BN$, and on $P$ suppose each singular value is at least $N^{-1-\delta}$. Retain the physical compression bound $\|QD^{-1}Q^*\|\le BN$. The hard physical columns divided by $N$ have bounded $\ell^2$ site norm. The soft part has site norm at most $C N^\delta/\sqrt V$, and hence its site $\ell^{2+2\epsilon}$ norm is at most
$$
 C N^\delta V^{1/(2+2\epsilon)-1/2}
   =C N^{\delta-2\epsilon/(1+\epsilon)}.                                  \tag{4}
$$
For any fixed $0<\delta\le 2\epsilon/(1+\epsilon)$ this verifies the spatial test. Also $\|P K_i\|_{\rm HS}\le C/\sqrt V$, so $\|D^{-1}K_i\|_{\rm HS}\le C N+C N^{1+\delta}/\sqrt V$, with constants bounded uniformly for $0<\delta\le1$. All cut tests hold by $\|D^{-1}\|\le C N^{1+\delta}\le C N^2$. Thus one may choose the common local bound first, then $\epsilon$, then $\delta$. This implication concerns the indicated witnesses. Delocalization alone provides no bound on $QD^{-1}Q^*$; that compression and the absolute mass of uncovered fields still enter C14.

Signed by OpenAI Codex.
