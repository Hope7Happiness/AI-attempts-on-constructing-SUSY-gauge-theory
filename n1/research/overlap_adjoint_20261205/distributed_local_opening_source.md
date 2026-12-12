# Full-source moments for disconnected openings selected by spectator links

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14. Li Botao, operator. OpenAI Codex, derivation. Use the original terminal density $T_b$, sector index $\nu$, minimal sector lift $M_S=D+tQ_S^*Q_S$, minimal physical density $B$ and its integral $I=\int_\nu B\,d\mu_\beta$ from [the local opening theorem](local_opening_source_moments.md), exact blob `b5cc67643604c5a62eec1f90f27f318f524ec9ee`. Here $S$ ranges over subsets of $|\nu|/2$ quaternionic terminal rows of the excess chirality and $t=2/(b-1)$ at $N=32b$. At index zero the lift is $D$ and $I=Z_0$.

Fix $g,L>0$, a positive integer $K$, and a compact subset of the positive plaquette collar. At each cutoff take any finite list of nonempty sets of positive fine links $P_i$ with $|P_i|\le K$. Their diameters, positions and number may depend on $N$. Attach a nonnegative measurable weight $\omega_i(U)$ depending only on links outside $P_i$. Require at each field the incidence bound
$$
 \max_{e\;\mathrm{fine\ links}}\ \sum_{i:\ e\in P_i}\omega_i(U)\le1 .          \tag{1}
$$
There is a cutoff-independent $\delta>0$, depending on $g$ and the original uniform Wilson and terminal path constants, with the following property. Say that $i$ succeeds at a field $U$ of index $\nu$ if every plaquette touching $P_i$ is in the fixed compact subset and there is an admitted field $V'$ and an allowed $S$ with
$$
 \sigma_{\min}(M_S(V'))\ge 3g/N,\qquad
 \max_{e\in P_i}\|V'_e-U_e\|\le L/N,\qquad
 \max_{e\notin P_i}\|V'_e-U_e\|\le\delta/N .                              \tag{2}
$$
All chords are fundamental matrix operator norms and the rows in (2) are the true rows at $V'$. The outer links in (2) can all change simultaneously. Let $w(U)$ be the smaller of one and $\sum_{i\;\mathrm{successful}}\omega_i(U)$. For some $C,\epsilon>0$ independent of the list, weights and cutoff, with $\sigma_j(D)$ the increasingly ordered complex singular values and $h=|\nu|/2$,
$$
 \begin{aligned}
 &\int_{\nu\cap\{B>0\}} w B (T_b/B)^{1+\epsilon}\,d\mu_\beta\le C I,
 \qquad \int_{\nu\cap\{B=0\}}wT_b\,d\mu_\beta=0,\\
 &\int_{\nu\cap\{N\sigma_{2h+1}(D)\le s\}}w(T_b-CB)_+\,d\mu_\beta
       \le C s^{2\epsilon} I,\qquad 0<s\le1.                              \tag{3}
 \end{aligned}
$$
Constants may depend on $K,L,g$, the fixed collar and terminal rank. On any event with successful total weight at least $\theta$, $0<\theta\le1$, omitting $w$ from these estimates costs at most $1/\theta$.

### Truncating an opening before resampling

Given $V'$ in (2), take its links on $P_i$ and the original links elsewhere, obtaining $V''$. Faces touching $P_i$ differ from the corresponding original faces by at most $4L/N$. Thus $V''$ and its compact-core interpolation are admitted at sufficiently large $N$ and stay in the same sector as $U$. For admitted fields $A_1,A_2$, write $d=\max_e\|(A_1)_e-(A_2)_e\|$. The Wilson stencil difference costs $Cd$ and the sign-contour identity at the two endpoints gives $\|D(A_1)-D(A_2)\|\le Cd$. Every terminal path has length at most $4b$. Telescoping its unitary factors, then applying Cauchy–Schwarz to the normalized weights in each disjoint cell, gives $\|Q_b(A_1)-Q_b(A_2)\|\le C b d$. The two terminal coisometries have unit norm. Since $tb\le3$ eventually, uniformly in $S$,
$$
 \|M_S(A_1)-M_S(A_2)\|\le C_0 d .                                          \tag{4}
$$
Choose $C_0\delta\le g$. Equation (4) at $V',V''$ gives the gap $2g/N$ at $V''$. This uses only the two endpoint Wilson gaps; the omitted outer links need no resampling and their plaquettes need no compact-subcollar test. A product ball on $P_i$ of radius $\rho/N$ about the retained links of $V''$ preserves the weaker gap $g/N$ by (4), where $0<\rho<1$ is fixed sufficiently small. It lies in the radius-$(L+1)/N$ product move from $U$. With at most $K$ variable links the normalized Haar probability of this ball has a fixed positive lower bound, even for links separated by half the lattice period. At most $6K$ plaquettes change and their original gauge-density ratios are bounded on these forward and reverse moves.

### Summing the reverse physical response

At a reference of gap $g/N$ for a fixed $S$, resample only $P_i$. All holomorphic contour and Pfaffian estimates leading to equation (3) of the local opening theorem are uniform: the Wilson change has trace norm $C_K/N$, each composed terminal path meets at most $K$ modified bonds, and the radial dimension is at most $3K$. Hence for the output-to-reference minimal-probe ratio $f_i=p_S(U')/p_S(U)$ the reverse expectation satisfies $\mathbb E f_i^{-\epsilon}\le C$ with a common exponent, including at all the different pattern sizes.

For the local trace factorization use the diagonal site weight $W_i(x)=\sum_{e\in P_i}\exp[-c d_N(x,e)]$, where $d_N$ is distance to the nearer endpoint. The two-resolvent kernel bound has one exponentially localized term per changed link. Dividing by $W_i(x)^{1/2}W_i(y)^{1/2}$ leaves uniformly summable rows and columns, since there are at most $K$ terms. Thus $D(U')-D(U)=N^{-1}W_i^{1/2}H_i W_i^{1/2}$ with $\|H_i\|+\operatorname{Tr}W_i\le C_K$. At each reference (1) gives
$$
 \sum_i\omega_i(U) W_i(x)
 \le \sum_{e\;\mathrm{fine\ links}} e^{-c d_N(x,e)}\le C .                  \tag{5}
$$
The other summability needed for the moving physical rows is
$$
 \sum_i\omega_i(U)\sup_{U'}\|Q_b(U')-Q_b(U)\|_{\rm HS}^2\le C_{K,r} b/N^2 . \tag{6}
$$
Indeed each fine endpoint path has coefficient $b^{-2}$. Squaring its changed transport costs at most $C_K N^{-2}$ times its number of bonds in $P_i$. After weighting and summing in $i$, (1) bounds that number by the path length, at most $4b$. Summing the squared coefficients in each disjoint row and then over the fixed terminal rank proves (6). A fixed quaternionic unitary row-basis change preserves the Hilbert–Schmidt norm.

Use the quantities $a_i$ in equation (5) of the local opening theorem with these $W_i$ and their output row maps. Equations (5)–(6) here in place of the translate counts there prove $\sum_i\omega_i(U)a_i\le C$. Also $a_i\le C_K$ separately, since the frozen inverse costs $2N/g$, $\operatorname{Tr}W_i\le C_K$ and its two squared norms are multiplied by $t/N$. The Pfaffian interpolation therefore still gives $(T_b(U')-CB(U'))_+\le C p_S(U)a_i$.

Multiply the forward witness comparison by $\omega_i$. Its value is identical at each forward and reverse endpoint because only $P_i$ is resampled. In bounding the weighted excess integral by the sum of reverse integrals one can thus use the *same reference field* in (1), (5) and (6) for every $i$. The reverse $(1+\epsilon)$ excess moment divided by $B(U')^\epsilon$ costs at most $C p_S(U)a_i^{1+\epsilon}\mathbb E f_i^{-\epsilon}$. Summing with $\omega_i(U)$ and integrating the sector costs at most $CI$ by the exact sum of the $p_S$. The base contribution is integrated directly with $w\le1$. On the small-pole event the four-dimensional intersection from the local opening theorem gives $f_i\le C_g s^2$, hence reverse probability at most $C s^{2\epsilon}$. Summing the weighted first excess proves the second line of (3). The same inverse-moment bound gives zero reverse probability to $B=0$.

### Libraries allowed by the estimate

* Pair each positive link of a chosen orientation with its translate through $N/2$ along the time axis, retaining each pair once. These disjoint patterns have weight one. A single successful pair qualifies even when its two modified regions have unbounded separation.
* Fix $1\le k\le K$. For each $k$-subset of the $4V$ positive links use weight $1/\binom{4V-1}{k-1}$, where $V=N^4$. Each link has weighted incidence one. A field at which at least $\theta\binom{4V-1}{k-1}$ such subsets succeed has the direct $1/\theta$ comparison. Alternatively, reserve a predetermined set of spectator links and use their observed values to choose any bounded-incidence family on the remaining links, including a single dispersed $k$-set at a field-dependent location.
* For exponentially localized changes satisfying $N\|V'_e-U_e\|\le L\exp[-\kappa d_N(e,e_0)]$ about some freely chosen link $e_0$, with $\kappa>0$ fixed, keep the ball of link distance at most $\max(0,\lceil\log(L/\delta)/\kappa\rceil)$. Its size and the overlap of all such balls are bounded uniformly, so equal positive weights satisfying (1) give a fixed $\theta$ for one successful center. The compact collar is needed only on the plaquettes of this retained ball. More generally $N\sum_e\|V'_e-U_e\|\le L$ leaves at most $L/\delta$ links above the threshold $\delta/N$. Equation (3) applies when these links lie in a qualifying $P_i$ of sufficient weight with its incident plaquettes in the declared collar. A bare bound on the sum alone supplies no lower bound on the successful weight in (1).

The right side of (3) still contains the sector integral of its true minimal physical insertion. The estimates control the specified weighted part of the original gauge integral.

Signed by OpenAI Codex, source_review.
