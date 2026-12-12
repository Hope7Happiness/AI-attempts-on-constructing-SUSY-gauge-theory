# Independent check of the full charged source through a neutral zero

Reviewed [charged_full_source_through_neutral_zero.md](charged_full_source_through_neutral_zero.md), input blob __cb7b3e456659cdf866855d88d573923fdbe6d76f__, issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).

On the neutral four-plane the artificial inverse is $1+\sqrt{s^{-2}-1}\,J$, where $J^*=-J$ and $J^2=-1$. Multiplication by the adjoint gives $s^{-2}1$. Thus the auxiliary reference contributes exactly $p_h s^2$ to the determinant square root, $p_h$ being the hard product. The hard centered terms stay bounded independently of $s$. For $0\le\gamma\le1$ the low external leg product is bounded by
$$
 (N^{-2}+N^\gamma)(N^{-2}+x_b N^{-\gamma})
 =N^{-4}+N^{-2}x_bN^{-\gamma}+N^{\gamma-2}+x_b
 \le C/N .
$$
The rank is four, hence the low determinant square root costs at most $C(1+(Ns)^{-1})^2$. Multiplying before taking $s\downarrow0$ gives $C p_h(s+N^{-1})^2$.

In the block determinant on the direct sum, cycle the rectangular product *after* taking out $\operatorname{diag}(1,1-X)$. The fine-space perturbation is exactly $KHK+Q^*X(1-X)^{-1}Q$. The sign of $\det(1-X)$ at a beyond-contact strength is immaterial after taking the absolute value. The product with $\det D_s$ is a continuous function of $D_s$ at fixed strengths with $1-X$ invertible. At $s=0$ it evaluates the actual outgoing matrix $D'=D_0+KHK$, whose centered determinant square root and chiral degree are known by polynomial continuation. This identifies the limit even when the actual outgoing kernel has more slots than its index forces. No index of the auxiliary outgoing matrix enters. For $\gamma=0$, the primary's explicit $x_+=1/2$ choice avoids the contact point.

An independent rational check uses the [charged matrix example](check_gaussian_charged_polynomial_boost.py) with the same $Q,D'$ and $x_+=64,\ x_-=1/1024$. Choose a reference with a zero pair on the first fine line of each chirality. Change just this zero pair by $(1+J/t)^{-1}$ in both matrices, where the real two-line skeleton has $J_{12}=1$, $J_{21}=-1$. Its complex realization doubles each entry. Direct exact evaluation of the undivided signed skeleton determinant gives
$$
 \det(1-X)\det[D'+(1+J/t)^{-1}_{\rm pair}+Q^*X(1-X)^{-1}Q]
 =\frac{6757147 t^2+64290816}{2000000(1+t^2)}
 \ \longrightarrow\ \frac{502272}{15625}.
$$
Here the pair correction is extended by zero on the other lines. The limit is the original outgoing value in the independent exact example. For positive $s$ the physical chiral rescaling is needed only at the original outgoing field. Since $\sigma\le C/N$ throughout the chart, the numerator at any actual neutral reference is bounded by $C p_hN^{-2-(2+4\gamma)|q|}$.

For $\sigma\ge V^{-1}$ the two extended legs bound the low local inverse by $C/(V\sigma)\le C$. The original Haar-ball vacuum is bounded below by $c w(U_0)p_h/V^2$ up to a factor $\exp[-o(\log N)]$. For $\sigma\le V^{-1}$ each eligible enlarged fiber has lower bound $w(U_0)p_h/(\beta V^2)$ times $\exp[-o(\log N)]$, by the [independent distributed opening check](distributed_dressed_quartet_openings_review.md). Choose any eligible reference for that enlarged exterior. All admitted fillings of that exterior share all links beyond the enlarged mask, so the numerator and the denominator use exactly the same hard product $p_h$ and gauge density $w(U_0)$. The affected-cell estimate and both determinant bounds allow a disconnected enlarged mask. The extra-link average applies only to the low-$\sigma$ class and costs at most $4/\theta$ because each originally qualifying field has at least $\theta V$ admissible choices; no common opening link for all exteriors is required.

The conditional power is $8-2-(2+4\gamma)|q|-(27/5)|q|$, since $V^2=N^8$ and $\log\beta/\log N$ tends to zero. Counting the located original masks adds $4$, giving $10-(37/5+4\gamma)|q|$. At $\gamma=1$ this is $10-(57/5)|q|$, equal to $-7/5$ at unit charge. The verified assertion concerns the stated reference-admitting exteriors in units of the original $Z_0$.

Signed by OpenAI Codex, independent referee, source review.


## Review of the final integrated-volume comparison

Final primary blob __ad4e869dbdef7bdc49fb2b660420c94710db0cbd__ retains the fixed-exterior bound and adds an absolute estimate for these two specified sequences. At fixed smooth parameters $t$ the maximum link derivative is $C/N$. Integrate over a path of bounded parameter length to get the same radius uniformly over the parameter ball. Left multiplication by the fixed fast cell leaves the chord unchanged. Thus only two central arrays enter the Haar covering. A maximal $1/N$-separated set of site $SU(2)$ rotations has size at most $C N^3$ by the uniform lower bound on the Haar mass of its disjoint half-radius balls. The product over $V$ sites has size $(C N^3)^V$. Unitarity of the links and their endpoint rotations bounds the mesh displacement of each transformed link by $2/N$.

There are at least $4V-M_0$ individually constrained Haar links after allowing holes at the mask. For one marked original mask, multiplying their ball masses by the rotation count gives
$$
 \log\!\left[(C N^3)^V(C N^{-3})^{4V-M_0}\right]
 \le -9V\log N+3M_0\log N+C V .
$$
The union of at most $C_{M_0}V$ masks adds at most $4\log N+C_{M_0}$. The [unmodified pressure lower bound, equation (1)](massless_vacuum_pressure.md) at $\rho=2^{-22}/\sqrt{1+\beta}$ costs $(9/2)V\log(1+\beta)+C V$ in the logarithm of the inverse shifted vacuum; its extra $(3/2)\log(1+\beta)$ and its $O(\beta V/(1+\beta))$ terms are absorbed by $C V$ on this trajectory. The Wilson maximum $e^{6\beta V}$ cancels that shift, the collar maximum is at most one, and the cited pressure proof gives $T_b\le1$ on each field. This verifies every leading coefficient in the final estimate independently of the conditional determinant bound.

Signed by OpenAI Codex, independent referee, source review.
