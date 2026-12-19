# Uniform comparison through the cancelling thermal holonomy

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14, C18. Li Botao, operator. OpenAI Codex GPT-6, calculation. Input main **d2096f3822bf942bbb0654e51d04a78d1d9066fe**. Keep the [November operator](overlap_site_flux_dec19.md), [original orientation](measure_and_chiral.md), $N=32b$, $b=3^j\ge3$, and all temporal seam signs. The gauge links and spatial spin are periodic.

Take an arbitrary common fundamental temporal transport $R$ on the bond layer from time $N-1$ to zero with all other links identity. In this note the origin of integer time can be translated with that layer. Let $D_R$ be the free thermal half overlap for these links. The subscript denotes the gauge holonomy in this calculation. In particular $D_1$ here is the **massless** operator with identity links. The effective temporal twist in each color is an eigenvalue $e^{\mathrm i\theta}$ of $-\operatorname{Ad}R$, with $-\pi<\theta\le\pi$, using $\pi$ for the entire eigenspace of $-1$. Use phases $p=(2\pi l+\theta)/N$ and spatial grid momenta $k$.

Only in a comparison determinant, replace $D_R$ on the four spin components at $k=0,l=0$ of each color by $N^{-1}$ times identity, and call the resulting matrix $D_R^\#$. This handles every exact thermal zero and has rank of change at most twelve. Its determinant below is used in modulus. No orientation is assigned to a modified physical measure.

## 1. Flat normalization

There are absolute $c,C>0$ such that, for the original Pfaffian $p(D_1)$,
$$
 c\,p(D_1)\le |\det D_R^\#|^{1/2}\le C\,p(D_1),\qquad
                       \|(D_R^\#)^{-1}\|\le CN .                    \tag{1}
$$
Indeed for four-momentum $q=(k,p)$ use $\kappa=3-\sum_{\mu\ {\rm axes}}\cos q_\mu$,
$\omega^2=\kappa^2+\sum_{\mu\ {\rm axes}}\sin^2 q_\mu$ with $\omega>0$. The squared singular value is
$$
 A(q)=\frac{\omega+\kappa}{2\omega},\qquad
           \omega+\kappa\ge\sum_{\mu\ {\rm axes}}(1-\cos q_\mu).
$$
The modulus of the four-spin determinant to power $1/2$ is $A(q)$. The [flat scalar comparison and overlap correction (1)–(2)](thermal_flat_determinants.md), blob **66e82c6e734ad47f53eb0d8c0e66c2bbf4b2ea8f**, bound the ratio of the products excluding the $l=0,k=0$ label at any two temporal twists by absolute constants. In detail the omitted twisted factor is $\sin^2(\theta/(2N))$, bounded above and below by constant multiples of $\theta^2/N^2$. Cancel it against the scalar comparison for $\theta\ne0$ and take the continuous limit for the remaining factors at $\theta=0$. Its replacement is $N^{-2}$, including at the resonance. The lower bound on $A$ on all other labels gives the inverse bound.

## 2. Green matrices from one full slice to another

Write $J_R=(D_R^\#)^{-1}$ and $J_{\rm th}=D_1^{-1}$. Subscripts $i,j$ on operators denote time blocks including the whole spatial spin-color Hilbert space. For either of these matrices $J$ we have
$$
 \sup_{i,j}\|J_{ij}\|\le C.                                           \tag{2}
$$
Also, for each fixed $0<\eta<1/2$, with ordinary differences of representatives in $0,\ldots,N-1$ and trace norm $\|\cdot\|_1$,
$$
 \begin{aligned}
 \|(J_R-J_{\rm th})_{ij}\|_1&\le C_\eta
                                      &&(|i-j|\le(1-\eta)N),\\
 \|J_{ij}\|_1&\le C_\eta
                            &&(\eta N\le |i-j|\le(1-\eta)N).        \tag{3}
 \end{aligned}
$$
These estimates also hold with $J$ replaced by a free Wilson resolvent on a fixed contour separating the bands $1\le |H|\le7$, or by the product of two such resolvents with $J$ between them and fixed spin matrices of norm at most one adjacent to $J$. All choices use the same twist on their own side of the comparison.

For (2), at $k\ne0$ put $a=\sum_{\nu\ {\rm spatial}}(1-\cos k_\nu)$, $B=a+1-\cos p$. The inverse symbol is
$$
 D(q)^{-1}=1-\frac{\mathrm i\sum_{\mu\ {\rm axes}}\gamma_\mu\sin q_\mu}
                               {B+\omega-1}.
$$
Replacing the scalar reciprocal by $1/B$ costs at most one, since $0\le\omega-1\le B^2$ by the axis-pair formula. The spatial sine column costs at most $\sqrt{2a}$. For small $a>0$ the grid average of $1/B$ is bounded by $C[1/(Na)+1/\sqrt a]$ by splitting off the nearest phases and summing $C/(a+l^2/N^2)$ by integration. Since $\sqrt a\ge c/N$ this bounds the spatial terms. For the time sine put $\cosh\alpha=1+a$. Then
$$
 \frac{\sin p}{\cosh\alpha-\cos p}
             =2\sum_{\substack{l\ge1\\\mathrm{Fourier\ series}}}
                         e^{-l\alpha}\sin(lp).
$$
At any time difference only two residue classes of frequencies modulo $N$ occur. Their geometric series cost at most $2/(1-e^{-N\alpha})\le C$. For $k=0$ remove the $l=0$ label. The remaining temporal cotangent sum divided by $N$ differs from the analogous periodic sum with the zero label omitted, up to the common phase $e^{\mathrm i(i-j)\theta/N}$, by at most $C\sum_{l\ge1,\ {\rm series}}l^{-2}$. This follows by differentiating $\cot(p/2)$ on each nonzero-label segment with distance at least $\pi\min(l,N-l)/N$ from zero modulo $2\pi$. The periodic sum is bounded, since the mean of $\cot(p/2)$ with zero omitted is zero and successive Fourier coefficients differ by those of $\mathrm i(e^{\mathrm ip}+1)$ with the zero node omitted, by multiplication by $e^{\mathrm ip}-1$. Over a period this costs at most four. The replacement and the original thermal lowest label each contribute a bounded time block. This proves (2). The Wilson resolvent has exponentially summable time blocks by the gapped contour estimate in [thermal layers](thermal_layer_source_control.md), so (2) remains true for the stated products.

For (3) the zero spatial mode already costs a constant in trace norm by its fixed dimension and (2). At $k\ne0$ the fourth temporal derivative of any of the stated symbols has integral norm at most $C|k|^{-4}$ over the circle. Indeed the singular inverse above has derivatives of order $m\le4$ bounded by $C_m(|k|+|p|)^{-1-m}$ in principal angles near zero. Use $B+\omega-1\ge c(|k|^2+p^2)$, its first derivative bounded by $C(|k|+|p|)$, and bounded higher derivatives. Away from zero all derivatives are bounded, as are the resolvent derivatives everywhere by the free gap. Integrating by parts four times bounds a nonzero Fourier coefficient of index $l$ by $C(|l||k|)^{-4}$. In the sampled time block the surviving indices are $i-j+nN$ up to an overall sign, and the twist factors on the aliases have modulus one. The $n=0$ term cancels in the difference, while in the second line it is also at a distance at least $\eta N$ from zero. The total trace cost is bounded by
$$
 C_\eta\sum_{\substack{k\ne0\\\mathrm{spatial\ grid}}}(N|k|)^{-4}
 \le C'_\eta ,
$$
since the nonzero three-dimensional inverse fourth powers are summable. The identity-holonomy symbol is scalar in color, so the diagonalizing color frame can be chosen the same on both sides.

### Products needed in the contour expansion

Here are details of the uniformity in (2)–(3). Let $L_z(k,p)=(z-H(k,p))^{-1}$ on either of the two free contours at fixed distance $d>0$ from the bands. For example use rectangular boundaries of distance $1/4$ around each real interval $[1,7]$ and $[-7,-1]$. The only products needed between local hops are $L_z$ itself and
$$
                   L_z\,S\,J\,S'\,L_{z'}
$$
in the temporal Fourier representation. The spin matrices $S,S'$ here are constant in position and frequency, color scalar and of norm at most one. The overlap insertion uses chirality and identity, with scalar constants outside. Site-dependent color and hop matrices are kept at the ends in physical space. A further constant spin factor at either end leaves all bounds intact by $\|A Y B\|_1\le\|A\|\|Y\|_1\|B\|$ and the same inequality in operator norm.

For $l\ge1$ differentiate $(z-H)L_z=1$. Since $\|\partial_p^l H\|\le2$ from the temporal hops, take $M_0=1/d$ and
$$
 M_l=(2/d)\sum_{\substack{1\le j\le l\\\mathrm{Leibniz\ terms}}}
                  {l\choose j}M_{l-j},\qquad
             \|\partial_p^l L_z\|\le M_l .
$$
At $k\ne0$ take $A_j$ such that $\|\partial_p^j J\|\le A_j(|k|+|p|)^{-1-j}$ for $0\le j\le4$ as above, extending across the compact regular region by increasing $A_j$. The integral of the fourth derivative norm of the product is bounded by
$$
 \sum_{\substack{i+j+l=4\\\mathrm{Leibniz\ terms}}}
 \frac{4!}{i!j!l!} M_i A_j M_l
 \int_{-\pi}^{\pi} (|k|+|p|)^{-1-j}\,dp
 \le C |k|^{-4}.
$$
Indeed the integral is at most $2\log(1+\pi/|k|)$ for $j=0$ and $2|k|^{-j}/j$ otherwise. For $L_z$ alone use $2\pi M_4$. In the sampled product the coefficient at time difference $i-j$ carries twist factor one and each alias of shift $sN$ carries $e^{\pm\mathrm i s\theta}$. For $|i-j|\le(1-\eta)N$, $|i-j+sN|\ge\eta N|s|$ at $s\ne0$. Hence the surviving nonzero aliases after subtraction cost at most
$4C(\eta N|k|)^{-4}\sum_{s\ge1,\ {\rm series}}s^{-4}$.
At macroscopic cyclic distance the central coefficient costs another $C(\eta N|k|)^{-4}$. Each fixed spatial frequency contributes at most twelve times the operator norm to trace norm.

For the remaining $k=0$ block, and for (2) at any $k$, use the time convolution instead. Conjugating the free Wilson matrix by the exponential of $\alpha$ times cyclic distance to a fixed slice changes norm by at most $2(e^\alpha-1)$. Choose $\alpha>0$ with this bound below $d/2$. Then the absolute operator norm sum of any block row or column of $L_z$ is at most $2(1+2/(e^\alpha-1))/d$. Multiplying the uniform block bound for $J$ by the two such sums proves (2) for the product. At $k=0$ multiplication by twelve gives the trace-norm assertion, with a further factor two for a difference. These arguments include different contour parameters at the two ends.

## 3. The original terminal lift

For the flat links let $P_R=Q_b^TQ_b$ for [the actual transported rows](uv20_exact_blocking.md) with seam at a cell boundary. Put $\tau=1/(bc_b)$, $c_b=(1-b^{-1})/2$ and $r=12\cdot32^4$. We have
$$
 \|(D_R+\tau P_R)^{-1}\|\le C N,\qquad
        \sup_{i,j}\|[(D_R+\tau P_R)^{-1}]_{ij}\|\le C.              \tag{4}
$$
Let $\Pi$ be the projection on the twelve labels changed in (1). The retained norm of each such unit mode is
$$
        \frac{|\sin(b\theta/(2N))|}{b|\sin(\theta/(2N))|}
                      \ge 2/\pi ,
$$
with value one at zero. This is the time-cell geometric sum. Colors and spin remain orthogonal. For a unit column $v$ with $\|(D_R+\tau P_R)v\|\le\epsilon/N$, accretivity gives $\|P_Rv\|\le C\sqrt\epsilon$. Thus $\|D_R v\|\le C\sqrt\epsilon/N$, and $\|(1-\Pi)v\|\le C\sqrt\epsilon$ by the complementary free gap. These inequalities contradict the retained norm on $\Pi$ for sufficiently small fixed $\epsilon$.

For the second bound let $Y=D_R+\tau P_R-D_R^\#$ and $L=(D_R+\tau P_R)^{-1}$. Then $\|Y\|\le C/N$ and
$$
                 L=J_R-J_R Y J_R+J_R Y L Y J_R .
$$
A whole block row or column of $J_R$ has norm at most $C\sqrt N$ by (2). This proves (4), including exact thermal zeros of $D_R$.

Signed by OpenAI Codex GPT-6.
