# A comparison of the physical top word with a change of thermal holonomy

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14 and C18. Li Botao, operator. OpenAI Codex GPT-6, derivation. Use [the flat comparisons (1)–(4)](overlap_site_twist_dec19.md) at **fec3b2487b50b2ce03e25a7a839530db626e286b**, with its original thermal spin, $N=32b$, $b=3^j\ge3$ and terminal rank $r=12\cdot32^4$. The seam can be any time bond layer between consecutive terminal cells.

## 1. Fields and conclusion

Number the sites from zero just after the seam. Write the positive fundamental links based at time $j$ as $\exp X_e$ except that the temporal seam links are $\exp X_e R$. Here $X_e$ is traceless anti-Hermitian, $R\in SU(2)$ is constant, and the reference field uses exactly the same $X_e$ with $R$ replaced by identity. Denote the two physical massless operators by $D_R(X)$ and $D_1(X)$. In this comparison the subscripts give holonomies of the flat references only. Let
$$
 e_j=\max_{\substack{e\\\mathrm{based\ at}\ j}}\|X_e\|,\qquad
 h_j^2=\sum_{\substack{e\\\mathrm{based\ at}\ j}}\|X_e\|^2 .
$$
Fix $0<\eta<1/4$. Call a time near if $\min(j,N-1-j)<\eta N$ and far otherwise. For each finite $H_*$ there are $c>0$ and $C<\infty$ independent of cutoff, $R$ and the individual links such that under
$$
          \sum_{j\ {\rm times}} e_j\le c,\qquad
          \sum_{j\ {\rm near}} h_j\le H_*                              \tag{1}
$$
we have
$$
 \begin{aligned}
 p(D_1(X))&>0,\\
 T_b(R,X)&\le C\,p(D_1(X)),\\
 T_b(R,X)&\ge C^{-1}p(D_1(X))
      \quad\text{if }\|P_R(X)-P_R\|\le c .                            \tag{2}
 \end{aligned}
$$
Here $P_R(X)=Q_b^T Q_b$ is the projection from the [actual original tree](uv20_exact_blocking.md) and $P_R=P_R(0)$. We use
$$
 T_b(R,X)=c_b^{r/2}p(D_R(X)+\tau P_R(X)),\quad
         c_b=(1-b^{-1})/2,\qquad \tau=1/(bc_b).
$$
The smallness in (1) guarantees the original positive collar for all $R$, since the unperturbed plaquettes are identity. In particular there is no lower bound on the holonomy angle's distance from the thermal resonance. The upper estimate permits every fixed set of orthonormal transported rows with the same spin and charge compatibility. The lower estimate uses the specified flat row detection.

## 2. A determinant with the free low labels replaced

Put $E_R=D_R(X)-D_R$ with $D_R=D_R(0)$. In each of the two calculations start from the inverse $J_R=(D_R^\#)^{-1}$ for the changed holonomy and $J_{\rm th}=D_1^{-1}$ for the reference. The replacement of the twelve labels in $D_R^\#$ stays fixed while changing the links. For a block matrix $E$ write its time block norm sum explicitly as $\sum_{i,j\ {\rm times}}\|E_{ij}\|$. Both changes satisfy
$$
 \sum_{i,j\ {\rm times}}\|(E_R)_{ij}\|\le C\sum_{j\ {\rm times}}e_j.    \tag{3}
$$
Indeed integrate the resolvent identity on fixed contours around the two Wilson bands. On the flat field and after a sufficiently small perturbation the resolvents between two slices decay as $C e^{-c_1 d_N(i,j)}$ with cyclic time distance $d_N$. Conjugation by the exponential of $c_1$ times the distance to the initial slice changes the Wilson matrix by $O(c_1)$ by the two temporal hops, uniformly in the twist. Choose $c_1$ within the fixed contour margin. The change in the Wilson matrix from links based at $j$ costs $C e_j$ and touches only $j,j+1$ modulo $N$. Summing the two geometric tails proves (3).

By the flat bound (2), $J_R E_R$ has norm at most $C c$ on the time supremum of spatial Hilbert norms. The same holds on the reference. Choose $c$ so these are less than $1/2$. The perturbed inverses have uniformly bounded blocks by the Neumann series acting on a source at one time. This gives norm at most $CN$ on the whole lattice. In particular the reference vacuum is strictly positive.

We now show
$$
 \left|\log|\det(1+J_R E_R)|-
              \log|\det(1+J_{\rm th} E_1)|\right|\le C_\eta(1+H_*^2).
                                                                         \tag{4}
$$
A separate use of the operator norm on the two determinants would cost the spatial volume.

Expand the real part of the log determinant in powers of $JE$. Inside each $E$, expand the contour resolvent in the local Wilson changes at its successive visits. Thus a term with $k$ visits is a trace of a cyclic product of $k$ local matrices and $k$ free propagators, integrated over contours. A local matrix uses one time of origin, and its two time ends belong to that slice or the next. Sum over these ends and over the choices of positive or reverse hops within the matrix. Its norm is at most $C e_j$, its Hilbert–Schmidt norm at most $C h_j$, by bounded incidence of the stencil. Between successive visits within one resolvent the propagator is the free resolvent. At the end of an $E$ it is the last free resolvent times $J$ with the chirality and scalar factors from the overlap definition, times the next first resolvent. These are exactly the products covered by the flat bounds (2)–(3). All contours have bounded length and the ordered positive compositions of $k$ have count $2^{k-1}$. Thus all choices and constants cost at most $C^k$. The series is absolutely convergent even with a full $12N^3$ per trace by (1) for small $c$.

For clarity, let $V_{j_i}$ be the $i$-th sliced Wilson change at origin time $j_i$ in this expansion, and $G_i$ its following free block as in [the product calculation](overlap_site_twist_dec19.md). Write $\|\cdot\|_2$ for Hilbert–Schmidt norm. By the link exponential and bounded stencil choose $K$ dominating $\|V_j\|/e_j,\|V_j\|_2/h_j$ whenever the denominators are nonzero, and $\|G_i\|$ uniformly. The zero-denominator matrices vanish. Summing over the time origins of a fixed pattern,
$$
 \sum_{\substack{j_1,\ldots,j_k\\\mathrm{times}}}
 \left|\operatorname{Tr}(V_{j_1}G_1\cdots V_{j_k}G_k)\right|
 \le 12N^3 K^{2k}\left(\sum_{j\ {\rm times}} e_j\right)^k .
$$
There are at most $8^k$ oriented hop choices and $2^{k-1}$ compositions. If the number of log factors is $l\le k$, their scalar contour cost is at most $\max(1,L/(4\pi))^k$, where $L$ is the sum of the two boundary lengths, by the overlap factor $1/2$ and the logarithm coefficient $1/l$. Thus the expansion is absolutely summable at each $N$ for small $c$.

For two specified near positions $i\ne l$ write the cyclic trace as $\operatorname{Tr}(V_{j_i} A V_{j_l}B)$ in cyclic order. Cauchy–Schwarz on the matrix entries gives
$$
 |\operatorname{Tr}(V_{j_i} A V_{j_l}B)|
 \le \|V_{j_i}A\|_2\|V_{j_l}B\|_2
 \le K^{2k}h_{j_i}h_{j_l}
       \prod_{\substack{u\ne i,l\\\mathrm{visits}}}e_{j_u}.
$$
The sum of the last factors including the two $h$'s over the origins with $j_i,j_l$ near is exactly
$(\sum_{j\ {\rm near}}h_j)^2(\sum_{j\ {\rm times}}e_j)^{k-2}$,
allowing equal origins. Alternatively if one propagator or its difference has trace norm at most $C_\eta$, then $|\operatorname{Tr}(Y A)|\le\|Y\|_1\|A\|$ with that propagator $Y$ gives total at most $C_\eta K^{2k-1}(\sum_{j\ {\rm times}} e_j)^k$ on any set of time tuples satisfying this bound. Neither estimate carries a spatial volume factor.

For $k\ge2$ separate the terms as follows.

* With at least two near visits put any two such local matrices in Hilbert–Schmidt norm and every other factor in operator norm, independently in each determinant. The total bound at degree $k$ is $C^k k^2 H_*^2 c^{k-2}$.
* With at most one near visit and no change in a local matrix between the two calculations, telescope the propagators. Every adjacent pair has one far end, so the ordinary time difference is at most $(1-\eta/2)N$ for large $N$. A single propagator difference costs $C_\eta$ in trace norm by flat (3), and the total bound is $C_\eta k C^k c^k$. For bounded smaller $N$ increase the constant.
* A local matrix can differ only at a temporal seam hop. With just one near visit of this type, either adjacent propagator goes from the seam to a far slice. Its ordinary difference lies between $\eta N/2$ and $(1-\eta/2)N$, so the individual trace norm is bounded by flat (3). This gives the same estimate by bounding both traces separately.

## 3. The degree-one term

At every time except for a temporal seam change the propagator difference argument also covers $k=1$. For seam links expand $\operatorname{Ad}(\exp X_e)-1$ and its inverse through the linear term. The remainder in trace norm is at most $C h_{N-1}^2$ by summing the individual color blocks. It remains to bound the differential
$$
                   \operatorname{Tr} J_R\,\delta D_R
$$
and its reference analogue for the linear seam change. Translation invariance in space replaces the fundamental generator by its spatial mean. Work in the eigenframe of the flat temporal twist. Only diagonal color entries contribute by the free resolvent expansion, so the variation in each contributing entry is a phase variation of bounded speed. More explicitly, if the twist is $U=-\operatorname{Ad}R$ and the averaged infinitesimal change is $Z U$ with $Z^*=-Z$, let $\Pi_\theta$ denote the color eigenspace projection for $e^{\mathrm i\theta}$. The reversed hop has differential $-U^*Z$. All unvaried factors, including $J_R$, are the identity on each such color eigenspace tensored with its own spin-space-time factor. In fact the entire eigenspace uses the same representative $\theta$ and changed label. Cyclically tracing the single variation therefore replaces $Z$ by its diagonal blocks, and each block enters only via $\operatorname{tr}_{\rm color}(\Pi_\theta Z\Pi_\theta)$. Its coefficient is the one-color phase differential divided by $\mathrm i$. This is invariant under any unitary basis change in a degenerate eigenspace. There is no need to differentiate the spectral frame of a split color eigenvalue. For a scalar phase change, use a local real lift through the chosen representative and differentiate the temporal Fourier diagonalization of $D_R$ alone, holding the comparison inverse fixed. The derivative of the frame gives a commutator, whose trace after multiplication by $J_R$ is zero since $J_R$ commutes with $D_R$.

At nonzero spatial momentum $k$ the remaining contribution per unit phase speed is
$$
 \frac1N\sum_{\substack{0\le l<N\\\mathrm{time\ frequencies}}}
        \partial_p\log\det D(k,p),\qquad p=(2\pi l+\theta)/N .
$$
Its continuous angular mean vanishes by periodicity and positivity of the free determinant. Its absolute value is at most $C(N|k|)^{-4}$ by four integrations by parts as in flat §2. Indeed $\partial_p\log\det D=\operatorname{tr}(D^{-1}\partial_p D)$ and the derivatives of $D$ are uniformly bounded. The spatial sum costs a constant. At $k=0$ the derivative off the omitted label is $2\cot(p/2)$ since the four-spin determinant is $\sin^4(p/2)$. Its sum divided by $N$ is bounded by the paired periodic cotangent comparison in flat §2. The changed label contributes at most $C$ by $J_R=N$ there and the derivative factor $1/N$, and the reference lowest mode also costs at most $C$. This proves (4).

## 4. Return to all physical rows

By (4) and flat (1),
$$
 C^{-1}\le
     \frac{|\det(D_R^\#+E_R)|^{1/2}}{p(D_1(X))}\le C .
$$
Replacing $D_R^\#+E_R$ by $D_R(X)+\tau P_R(X)$ changes rank by at most $12+r$ and norm by at most $C/N$. Indeed the changed flat labels have $\|D_R\|=|\sin(\theta/(2N))|\le\pi/(2N)$ there and the replacement is $1/N$. Also $\tau=32/(Nc_b)\le96/N$ since $c_b\ge1/3$, and the projection has norm one. The inverse of the former has norm at most $CN$ by §2. The determinant lemma bounds the new ratio above by $(1+C)^{(12+r)/2}$, also if the physical determinant vanishes. For the reverse bound start with (4) of the flat calculation for $D_R+\tau P_R$. Its inverse has uniformly bounded time blocks. Add $E_R$ by (3) to retain this property. The remaining perturbation $\tau(P_R(X)-P_R)$ has norm at most $96c/N$ under the additional condition of (2), so the physical lifted inverse has norm at most $CN$ after decreasing $c$. Interchange the two matrices in the rank comparison. Restoring the bounded fixed-rank factor $c_b^{r/2}$ proves (2). No inverse of $D_R(X)$ was assumed.

Signed by OpenAI Codex GPT-6.
