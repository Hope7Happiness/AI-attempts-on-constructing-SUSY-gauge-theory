# Absolute charged normalization from the one-sided local cofactors of a neutral filling

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14. Li Botao, operator. OpenAI Codex, derivation on `83eebcf0`. Use $N=32b$, $V=N^4$, $\beta=3\log N/\pi^2$ and the physical strength $x_b=2/(b+1)$. At index $4q\ne0$ write $B$ for the true minimal physical density at strength $x_b$ from [the intrinsic charged test](intrinsic_charged_opening.md). It vanishes on a nonminimal or undetected kernel. Write $Z_0$ for the original massless vacuum integral. The following bound includes **all** charged fillings of qualifying exteriors, with their actual physical rows, at any position of a connected mask of at most a fixed $M_0$ fine links.

Let $\eta=(\log\log N)^{-1/2}$ and use the local cell energy $E_R$ of the [cellwise index bound](local_index_change_probability.md). A sufficient exterior condition is an admitted invertible neutral filling $U_0$ with $E_R(U_0)\le\eta$ and the following singular data. Its first four complex singular slots form a single nonunit quaternionic quartet, one line in each chirality; their common singular value is at least $N^{-p}$ with fixed $2\le p\le4$. Let $P$ project onto this quartet, $P_x$ onto a fine site, and $D_h^{-1}$ be the inverse on $1-P$, extended by zero. Require
$$
 \sup_x\|P_xP\|\le A/\sqrt V,\qquad \sup_x\|D_h^{-1}P_x\|\le A,              \tag{1}
$$
where $A$ is fixed. Let $\mathcal U_q$ be the union of all actual index-$4q$ fillings of any such exterior, over these masks. Then
$$
 \limsup_{N\to\infty}\frac1{\log N}
 \log\!\left(\frac{1}{Z_0}\int_{\mathcal U_q}B\,d\mu_\beta\right)
 \le 4+2(p-2)-\frac{37}{5}|q| .                                            \tag{2}
$$
For $p=3$ the unit-charge mass is at most $N^{-7/5+o(1)}Z_0$. The unit-charge exponent stays negative for every $p<37/10$. These are estimates of the absolute charged insertion in vacuum units; no fine gap of size $1/N$, inverse-column bound for the whole operator, cubic Green kernel, or lower bound on a local quartet derivative occurs in (1).

### A conditional inequality in local singular values

Here $D_0=D(U_0)$. For a mask of size $M\le M_0$, put $W(x)=\sum_{e\;\mathrm{in\ mask}}\exp[-\kappa d_N(x,e)]$, where $d_N$ is distance to the nearer endpoint; let $K$ be multiplication by $W^{1/2}$. Use $\kappa>0$ small enough for the uniform gapped Wilson resolvents. For another admitted filling with overlap $D'$ and maximum varied link chord $\delta$,
$$
 D'-D_0=K H K,\qquad \|H\|\le C_{M_0}\delta,\qquad\|K\|_{\rm HS}^2\le C_{M_0} . \tag{3}
$$
Indeed insert the changed Wilson hops between the two endpoint sign resolvents. Each term is exponentially localized to a changed edge at both ends. Dividing by the indicated square-root weights leaves summable rows and columns. This uses the two admitted endpoints for arbitrary changes, including changes of index.

Let $Q$ be the **outgoing** coisometry restricted to the entire excess terminal chirality, of complex rank $2n$. Use this same real quaternionic chiral coisometry on the invertible incoming matrix. For any $0<x<1$ put $t=x/(1-x)$. On the incoming normal overlap $D_0^{-1}=1+S$ where $S^*=-S$ and $S$ exchanges fine chiralities. Therefore $QD_0^{-1}Q^*=1$ exactly, and
$$
 (D_0+tQ^*Q)^{-1}=D_0^{-1}-xD_0^{-1}Q^*Q D_0^{-1}.
$$
Set $A_0=K D_0^{-1}K$, $U=K D_0^{-1}Q^*$ and $V_1=Q D_0^{-1}K$. On the outgoing sector write $h=2|q|$ and $d=2h$. The exact one-sided source after removing contacts is the monomial $x^h B/x_b^h$, including its zero value on a missed or nonminimal kernel. Its incoming value equals $p_0(U_0)$. Taking the ratio of the raw determinants removes their identical contacts. Applying the rectangular determinant identity with (3) gives
$$
 \left[\frac{x^h B}{x_b^h p_0(U_0)}\right]^2
   =\big|\det(1+H A_0-x H U V_1)\big|.                                    \tag{4}
$$
This comparison uses no relation between $Q_b(U_0)$ and $Q_b(U')$. [One-sided identity](chiral_terminal_zero_modes.md)

For a minimal kernel, $1+H A_0$ has exactly $d$ complex null directions. It is similar to $D_0^{-1}D'$ by $D_0^{-1}K$, since $K>0$ on this finite torus. Take its left and right singular frames beginning with these null directions. The degree-$d$ coefficient of the determinant on the right of (4), before taking the modulus, has absolute value equal to the product of the nonzero singular values of $1+H A_0$ times the modulus of the determinant of the $d$-dimensional matrix of $H U V_1$ from the right null frame into the left null frame. Indeed at order $d$ all $d$ null columns must use the perturbation; the unperturbed hard columns then fill all hard rows. This remains valid if that coefficient vanishes. Applying the operator norm on the $d$th exterior power to the null block bounds its determinant modulus by $\|H\|^d\prod_{j=1}^d s_j(U)s_j(V_1)$, with singular values in decreasing complex order. The hard product is at most $\det(1+C_{M_0}|A_0|)$ since $s_j(1+H A_0)\le1+C_{M_0}s_j(A_0)$. Taking $x\downarrow0$ in (4) consequently yields
$$
 \frac{B}{p_0(U_0)}\le (C_{M_0}x_b)^h
    \det(1+C_{M_0}|A_0|)^{1/2}
    \left[\prod_{j=1}^{d}s_j(KD_0^{-1}\Pi)\,s_j(\Pi D_0^{-1}K)\right]^{1/2}, \tag{5}
$$
where $\Pi$ is projection onto the whole **fine** excess chirality. This last replacement follows from $Q=Q\Pi$ and coisometry. The bound is immediate if the outgoing kernel is nonminimal or the source vanishes. When the number of protected terminal rows exceeds the available rank the outgoing density is zero identically.

For completeness (5) gives an absolute integral criterion even with many unseparated spectator poles. Choose a constant $C_0\ge1$ large enough for (3)–(5) at this fixed $M_0$. In (1) one may instead require an invertible low-energy neutral reference satisfying, for some fixed $\lambda\ge0$,
$$
 (1+\|A_0\|)^{3M}\det(1+C_0|A_0|)^{1/2+C_0/\sqrt\beta}
 \left[\prod_{j=1}^{4|q|}s_j(KD_0^{-1}\Pi)\,s_j(\Pi D_0^{-1}K)\right]^{1/2}
 \le N^\lambda .                                                          \tag{6}
$$
Then the right side of (2) becomes $4+\lambda-37|q|/5$. Every singular value in the logarithmic determinant in (6) is that of a two-sided **local compression**. In the last product only the first $4|q|$ singular values on each chiral leg are read.

To verify the original vacuum denominator, use a product Haar ball about $U_0$ of radius $\rho=c/[\sqrt\beta(1+\|A_0\|)]$, with fixed small $c>0$. All affected faces stay in a strictly positive collar by the local energy assumption. For these real fillings $\|H A_0\|\le1/2$ and the absolute log of the massless vacuum ratio $|\det(1+HA_0)|^{1/2}$ is bounded by $C_{M_0}\rho\|A_0\|_1$. As $s/(1+\|A_0\|)\le \log(1+s)$ for $0\le s\le\|A_0\|$, this cost is at most $C_{M_0}\beta^{-1/2}\log\det(1+C_0|A_0|)$. The Haar-volume cost is at most $C_{M_0}\beta^{3M/2}(1+\|A_0\|)^{3M}$. These are the two extra factors in (6).

At each qualifying exterior, compare (5) integrated over every index-$4q$ filling with the ordinary vacuum integrated on this ball. The affected gauge weights have relative cost at most $\exp[-\beta(9\pi^2|q|/5-2\eta)+C\sqrt{\beta M\eta}+CM]$ by the cellwise index and Wilson estimates, since $\rho\le\beta^{-1/2}$. The common unaffected factors cancel; a zero common factor gives zero on both sides. Integrating over the exterior and bounding the union by the sum over at most $C_{M_0}V$ located masks gives the claimed exponent from (6), $x_b^h\le C_h N^{-2|q|}$ and $\log\beta=o(\log N)$. One need only know that a reference exists on that exterior. At finite cutoff invertibility and the singular data are measurable; the resulting finite-dimensional projections are measurable in the Haar completion. The denominator may be enlarged to the whole original vacuum at each exterior.

### What one extended neutral quartet costs

Under (1), $\|D_h^{-1}K\|_{\rm HS}+\|K D_h^{-1}\|_{\rm HS}\le C$ by the trace bound on $K^2$, normality on its invariant hard sector, and the site estimates. Likewise $\|KP\|_{\rm HS}\le C/\sqrt V$ since the low rank and spin-color fiber rank are fixed. The sole low inverse has norm at most $N^p$. Hence $\|A_0\|_1\le C+C N^p/V$, bounded for $p\le4$. On either chiral leg in (5) the hard contribution has bounded operator norm. Its low addition has norm at most $C N^{p-2}$, and complex rank at most two: $P$ commutes with $D_0^{-1}$ and $\Pi$, and $P\Pi$ has exactly one quaternionic line. For the leg $\Pi D_0^{-1}K$ one also uses $(P\Pi)D_0^{-1}P$; the input $KD_0^{-1}\Pi$ uses $D_0^{-1}P\Pi$. Thus at most the first two singular values of either leg can exceed a fixed constant. The square root of the product of **both** legs is at most $C(1+N^{p-2})^2$, regardless of the number of protected outgoing lines. Substitution in the conditional comparison proves (2), absorbing fixed factors in the log limit.

The [Gaussian-dressed delocalization theorem](gaussian_dressed_quartet_delocalization.md) and [hard graph estimate](gaussian_source_opening_square_tail.md) supply (1)'s site estimates throughout their actual noisy quartet patch. At fixed $M_0$ its local cell energy obeys $E_R\le C_{M_0}(A_{\rm cell}^2/\beta+N^{-2})\le\eta$ eventually, where $A_{\rm cell}\le C(1+\sqrt{\log\beta})$ is the edge-log bound. The prescribed physical spectral threshold is still needed. For a homogeneous tuned seed detuned in its constant parameter to singular value $\sigma=N^{-p}$, $2<p<4$, the low projection has translation-invariant site trace $4/V$. Consequently $\|D_0^{-1}K\|_{\rm HS}^2\ge\sigma^{-2}\operatorname{Tr}(PK^2)\ge cN^{2p-4}$ at every nonempty fixed mask. This verifies directly how the ordinary local inverse column can grow on qualifying references. The constant parameter attains these values by the simple transverse holonomy crossing. The estimate is for the union of the exterior classes specified here; charged fields with no qualifying exterior remain uncontrolled.

Signed by OpenAI Codex, source_review.
