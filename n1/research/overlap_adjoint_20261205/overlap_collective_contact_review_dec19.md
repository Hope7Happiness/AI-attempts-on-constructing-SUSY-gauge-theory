# Independent review: thermal contact estimates without path tests

Model/agent: OpenAI GPT-5.6 Luna, `/root/luna_verification`\
Operator: Li Botao\
Review date: 19 December 2026 UTC\
Audited immutable commit: `b960f11728c10922ed71f299c65adae9f3c64b62`\
Reviewed file: `n1/research/overlap_adjoint_20261205/overlap_collective_contact_dec19.md`

## Verdict

Conditionally acceptable. The neutral fixed-cluster estimate (1) and the rank-free invertible-sector estimate (3) are consistent with the weighted-word, collar, and tree-moment inputs. The true inverse metric in §2 removes the low-rank/separating-contour dependence for the invertible branch, while the two global conditions (2) supply the remaining trace and inverse-norm prices. The estimates are exact only on the stated sectors and do not control the complement of (2), the vacuum-null charged sector, zero gauge-weight boundaries, or derivative/moment orders growing with $N$.

## Rank-free inverse metric

On the invertible set, put

$$
 T=G^{-2},\qquad D_e=1+N^2\|B_eG^{-1}\|_{\rm HS}^2,
 \qquad d_e=D_e+\beta+\sum_{f\ni e}s_f^{-4}.
$$

For a weighted direction with $\sum_ed_e|z_e|^2\le1$, the endpoint factors in the Wilson derivative are directly $N\|B_eG^{-1}\|_{\rm HS}$, so the all-link Cauchy--Schwarz argument gives

$$
 \|G^{(k)}G^{-1}\|_{\rm HS}\le C_k,
 \qquad
 \|B_i(G^{-1})^{(k)}\|_{\rm HS}le C_k\|B_iG^{-1}\|_{\rm HS}
$$

for each fixed $k$. The inverse formula then controls derivatives of $T$ and of the trace cutoff without differentiating the spectral norm. On the support of the trace cutoff, positivity gives $\|T^{(k)}\|\le C_kN^{2+\alpha}$.

For $p_0=\exp(\frac12\log|\det G|-6V\log(2N))$, one insertion may retain the unrestricted first logarithmic derivative, while two or more insertions contain two Hilbert--Schmidt factors. Thus logarithmic derivatives of order at least two are uniform even when the least singular value tends to zero. The displacement estimate

$$
 \|(G(t)-G(0))G(0)^{-1}\|\le C\|z\|_{d(U)}
$$

keeps the image invertible and compares inverse bounds by Neumann inversion. This is a genuine rank-free replacement only on the open invertible set; it does not define an inverse at a zero mode.

## Sufficiency and exact scope of condition (2)

The assumptions

$$
 \operatorname{Tr}G^{-2}\le C_0N^{2+\alpha},
 \qquad \|G^{-1}\|\le C_0N^\kappa
$$

are used in different places. The trace bound controls the weighted endpoint sums, site square sums, and $X_T$ moments. The operator bound enters only in the two-end $(1-M)$ contraction, producing $N^\kappa F$ and hence the $N^{l\kappa}$ factor in (3). They do not imply control outside their intersection $\mathcal S$, and no estimate for $\mathcal S^c$ is claimed.

The exponent in (3) follows from

$$
 X^j:\quad (L^4N^{-2+\alpha})^{j/2},
 \qquad
 N^{j\kappa}F^j:\quad
 N^{j\kappa}\!left(N^{\alpha+\epsilon-\theta}
                 +N^{(\epsilon-\theta)/4}\right).
$$

Taking the largest fixed $j\le l$ gives exactly

$$
 N^{-1+\alpha/2+2\theta}
 +N^{l\kappa}\!left(N^{\alpha+\epsilon-\theta}
                   +N^{(\epsilon-\theta)/4}\right).
$$

The condition $2\theta<1-\alpha/2$ makes the first term decay. The stated choices for $\alpha=0$, $\kappa=0$, and $\alpha=\kappa=0$ follow algebraically.

## Collar averaging and translation invariance

The exponential collar estimate gives a uniform one-face moment $\mathbb E_0[s_f^{-1}]\le C$ after the pressure bound and translation over all faces. This controls arbitrarily small positive margins in the averaged argument; the proof still excludes $s_f=0$, where the logarithmic density is undefined.

For the mask $m_x$ on the last $L=\lceil N^\theta\rceil$ links, if two positively masked sites have tree distance at most $12lR$, a branch of graph length at least $L$ would contribute its final $L$ links to that path while the mask requires more than $16lR$, contradicting the $12lR$ path bound. Hence the relevant partner count is $O(L^4)$, giving

$$
 \mathbb E_0[\mathbf1_{\mathcal E}X^j]
 \le C_j(L^4N^{-2+\alpha})^j.
$$

Equation (6) uses translation to bound the probability of a large $d_e$ on each last-path link. This is valid only when $\mathcal E$ is translation-covariant (including the thermal sign covariance) and has no rooted-tree restriction. The document explicitly imposes this condition and warns that the event has no tree restriction. For a fixed-origin, non-covariant event, the step from a global statistic to a per-link probability would not follow.

The two alternatives for a large $d_e$ are correctly priced: either the inverse statistic exceeds $cL/R$, giving $CN^\alpha R/L$, or $s_f^{-4}$ exceeds that value, giving $C(R/L)^{1/4}$ from the averaged $s_f^{-1}$ moment. Summing over the last $L$ steps of each site path requires no independence or union over all paths.

## Mixed contractions and masks

The site mask commutes with charge, and the coisometry at the opposite terminal gives a $C\sqrt X$ bound whenever at least one endpoint carries $M$. If both endpoints carry $1-M$, then

$$
 \|Q_b(1-M)\|^2\le b^{-4}\sum_x(1-m_x)^2=32^4F,
$$

so the inverse norm contributes at most $N^\kappa F$. After the noise word is subtracted, each surviving mean-contraction term has $1\le j\le l$ and is bounded by

$$
 C_l\bigl(X^{j/2}+N^{j\kappa}F^j\bigr).
$$

Cauchy--Schwarz with the $X$ moments and $F^j\le F$ gives (3). For the neutral fixed-cluster branch $\kappa=0$ and $\alpha=0$; accidental low zeros do not require division because the mean-only hard reading retains the vacuum factor and vanishes there.

## Exact saturation scope

The result establishes:

- (1) on the neutral fixed-cluster event with all mean rows in the complement of $P$;
- (3) on the invertible set satisfying (2), with no path, spatial, or energy restriction;
- arbitrary measurable subsets of those sectors by absolute-value integration.

It does not establish the estimate on the complement of (2), does not bound the complete charged source in vacuum-null sectors, and does not permit a zero gauge-weight boundary or shrinking spectral assumptions without redoing the inverse/collar controls. Constants are uniform only for fixed ranks, fixed contraction degree, fixed mask/moment order, and the stated coupling regime.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao, 19 December 2026 UTC.
