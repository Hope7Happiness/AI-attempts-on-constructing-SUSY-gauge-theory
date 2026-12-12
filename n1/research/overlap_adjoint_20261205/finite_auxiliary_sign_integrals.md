# Finite auxiliary layers for source integrals in the original massless vacuum units

Issue #305, adjoint overlap, C14 and B02. Li Botao, operator. OpenAI Codex, derivation. Input main __411f3a89967ad936d23c8eccb935d4eeb234de26__. At $N=32b$, $b=3^j$, let $V=N^4$ and keep the original running $\beta=4\log N/K_0$ with fixed $K_0>0$. At fixed terminal rank the physical source integrals can be evaluated with an integer number $L=\lceil V\beta^{-1/50}\rceil$ of auxiliary layers with an absolute error tending to zero exponentially in $L$, even after division by the original massless partition function. The same absolute error holds when the auxiliary calculation uses its own partition function. Every bounded gauge spectator is allowed, including the indicator of a vacuum-null index sector. This gives a finite determinant quotient with adjacent-layer couplings and nearest-neighbor four-dimensional hops for testing the unresolved source estimate.

### Rational approximation in the November Wilson frame

The Hermitian Wilson kernel $H$ satisfies $1/\sqrt2\le |H|\le7$ on the original gauge support, with the thermal seam included. The original half overlap is $D=(1+\mathrm{chir}\,\operatorname{sign}H)/2$. Put $A=1+H/8$ and $B=1-H/8$ for the two positive nearest-neighbor matrices used in the auxiliary recurrence. For integer $L\ge2$ use
$$
 D_L=\frac12\left[1+\mathrm{chir}\,(A^L-B^L)(A^L+B^L)^{-1}\right],
 \qquad
 \|D_L-D\|\le
 \left(\frac{8-1/\sqrt2}{8+1/\sqrt2}\right)^L .                    \tag{1}
$$
Indeed on a positive Wilson eigenvalue $h$ the scalar half-sign error is $[(8-h)/(8+h)]^L/(1+[(8-h)/(8+h)]^L)$, and the sign function and the rational approximation are both odd. In particular the norm of the rational sign is strictly below one at each finite $L$. The original antiunitary commutes with $H$ and $\mathrm{chir}$. The real rational function of $H$ is Hermitian and commutes with that antiunitary. Consequently $D_L^\dagger=\mathrm{chir}\,D_L\,\mathrm{chir}$, and $CD_L$ is skew by the original charge relation. The real part of $D_L$ is strictly positive. Scaling the rational sign continuously to zero keeps these properties. Thus the Pfaffian, with the physical orientation at $D=1$, is strictly positive. A finite $L$ lifts any exact overlap zeros. The error bound below includes their raw source contributions. [November overlap definition, lines 52–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L63) · [Charge and orientation](measure_and_chiral.md)

### Sparse determinant quotient and its source derivatives

Let $P_\pm=(1\pm\mathrm{chir})/2$. For any fine matrix $Y$ form a block matrix on $L$ copies of the fine space. On a column $(u_1,\ldots,u_L)$ its first row returns
$$
 (P_++Y)A u_1+(P_-+Y)B u_L .
$$
Row $s$, $2\le s\le L$, returns $A u_s-Bu_{s-1}$. Write this matrix as $\mathcal M(Y)$. The denominator matrix $\mathcal M_{\rm den}$ has identical interior rows and first row $A u_1+B u_L$. With $Y=0$ both stencils couple only adjacent auxiliary layers on the circle and coincident or neighboring four-dimensional sites. The original physical parallel transports and source rows are applied at the boundary. Eliminating rows $2,\ldots,L$ gives $u_s=(A^{-1}B)^{s-1}u_1$ in the homogeneous recurrence and an eliminated determinant $\det(A)^{L-1}$. Right multiplication of the first Schur block by $A^{L-1}$ therefore gives
$$
 \det\mathcal M_{\rm den}=\det(A^L+B^L)>0,\qquad
 \frac{\det\mathcal M(Y)}{\det\mathcal M_{\rm den}}=\det(D_L+Y).
                                                                    \tag{2}
$$
The boundary factors $P_\pm+Y$ multiply on the left throughout. Neither they nor $\mathrm{chir}$ need commute with $H$. The gauge-dependent denominator in (2) is part of the evaluation.

For a skew perturbation $CY$ the square of the oriented Pfaffian relative to its value at $Y=0$ equals $\det\mathcal M(Y)/\det\mathcal M(0)$. Its Taylor square root with constant term one is unique. The unperturbed positive orientation and multiplication by that relative root recover each Pfaffian coefficient. Equivalently one solves the same block recurrence for $D_L^{-1}$ and uses the original ordered Gaussian Wick coefficients with their full terminal noise contact. For ordered fine rows $r_1,\ldots,r_{2j}$, choose independent commuting parameters multiplying the perturbations $CY_i=r_{2i-1}^T r_{2i}-r_{2i}^T r_{2i-1}$. Their mixed first derivatives give the product of the $2j$ inserted rows in the stated order. Moving the left Grassmann tags of that product to the front contributes $(-1)^j$ in the source generating coefficient, before multiplying the original noise exponential. The direct Berezin definition also applies. These recipes use a single Majorana Pfaffian at every gauge field. The determinant quotient alone would square its vacuum weight.

### Integrated error for every physical word

Write $I_J[D]$ for the original unnormalized coefficient of the fixed terminal word $J$ and $I_J[D_L]$ for the same expression with the quadratic fine matrix replaced. The block coisometry, dilation $b^{-1/2}$, and contact $c_b=(1-b^{-1})/2$ are kept. The existing [quadratic remainder estimate, equation (5)](full_source_remainder_stability.md) uses the positive spectral comparison density $G_\infty$ and its squared singular-value floor $x=3/(8N^2)$. With $r=12\cdot32^4$, $\kappa=\log[(8+1/\sqrt2)/(8-1/\sqrt2)]$ and $c_r=(1+32\sqrt{8/3})^{r/2}$ it gives on **every** field
$$
 |I_J[D_L]-I_J[D]|
 \le c_rG_\infty
 \left[\exp\!\left(6\sqrt{8/3}\,N V e^{-\kappa L}\right)-1\right],
 \qquad |I_J[D]|\le c_rG_\infty .                                  \tag{3}
$$
Indeed $\|D_L-D\|_1\le12V e^{-\kappa L}$. This argument uses no inverse of $D$. The [fixed-floor spectral inequality, equation (2)](fixed_floor_compensation_hierarchy.md) gives $G_\infty\le p_{1/N}$ pointwise, where $p_m$ is the *original* homogeneous-mass Pfaffian. For the original gauge measure $d\mu_\beta$, let $Z_m=\int p_m\,d\mu_\beta$. The [unrestricted massless pressure estimate, equation (1)](massless_relative_pressure.md) yields $\log(Z_{1/N}/Z_0)\le C V\beta^{-1/40}$. If $L=\lceil V\beta^{-1/50}\rceil$, then
$$
 \frac{V\beta^{-1/40}}{L}\le\beta^{-1/200},\qquad
 \frac{\log(NV)}{L}\longrightarrow0 .
$$
Thus for all sufficiently large $N$ the integral of the absolute difference in (3), divided by $Z_0$, is at most $e^{-\kappa L/2}$. This includes the empty coefficient and implies $|Z_L^{\rm aux}/Z_0-1|\le e^{-\kappa L/2}$, where $Z_L^{\rm aux}=\int I_\varnothing[D_L]\,d\mu_\beta$. For each word the original absolute integral in units of $Z_0$ is at most $c_r\exp(CV\beta^{-1/40})$ by (3). Subtract the two normalized densities, use $Z_L^{\rm aux}/Z_0\ge1-e^{-\kappa L/2}$, and obtain, simultaneously for all words at this fixed rank,
$$
 \int \left|\,\frac{I_J[D_L]}{Z_L^{\rm aux}}
              -\frac{I_J[D]}{Z_0}\,\right|\,d\mu_\beta
 \le e^{-\kappa L/3} .                                                \tag{4}
$$
The integrals include every gauge history. The triangle inequality gives (4) also as an upper bound on the discrepancy against any spectator of supremum norm one. This remains true for spectators and coordinate words chosen afresh at each cutoff. Linear combinations with bounded sum of absolute coefficients multiply the right side by that bound.

In particular the unrestricted fixed-resolution bound for the original terminal top is equivalent to boundedness of the normalized top computed from (2) along these finite layers. The cost $L/V\to0$ refers to auxiliary thickness. The four-dimensional gauge integral of this quotient and the interacting reflection inequality for its numerator *and* denominator remain open. Equation (4) supplies the approximation in the physical normalization required to use a proof of either corresponding auxiliary estimate at the stated source resolution. [Original normalization criterion](terminal_normalization_equivalence.md) · [Reflection scope of the five-dimensional comparison](review20_primary_source_scope.md)

### A finite-range gauge action for the auxiliary denominator

There is also an equivalent fixed-resolution boundedness test with the denominator determinant absorbed into a gauge action of range $O(\log N)$ in four-dimensional lattice units. Indeed its exact square root obeys
$$
 \frac12\log\det\mathcal M_{\rm den}
 =\frac L2\operatorname{Tr}\log(1+|H|/8)
 +\frac12\operatorname{Tr}\log\!\left[1+
       \left(\frac{8-|H|}{8+|H|}\right)^L\right].                    \tag{5}
$$
The second term lies in $[0,6V e^{-\kappa L}]$. To evaluate the first, take the degree-$k$ Taylor polynomial at zero of $f(z)=\log(1+7\sqrt{1-z}/8)$ on the branches positive on the real interval, and call it $f_k$. The spectrum of $1-H^2/49$ lies in $[0,194/196]$. The function is analytic and bounded on $|z|\le195/196$ since $\operatorname{Re}\sqrt{1-z}>0$ there. Cauchy's coefficient bound and the geometric series give
$$
 \|f(1-H^2/49)-f_k(1-H^2/49)\|
 \le C(194/195)^{k+1}.
$$
The trace of the polynomial is a sum of real gauge-invariant site traces of Wilson walks of length at most $2k$, including paths crossing the thermal seam. To compute the auxiliary **vacuum** use $\sqrt{\det\mathcal M(0)}$ with the original positive orientation, multiplied by
$$
 \exp\!\left[-(L/2)\operatorname{Tr} f_k(1-H^2/49)\right].
$$
To compute source coefficients, multiply this vacuum by the same source-to-vacuum coefficients as for $D_L$ at that field. Thus all words acquire the same positive multiplier relative to their exact auxiliary readings, whose absolute log is at most
$$
 6V e^{-\kappa L}+6CLV(194/195)^{k+1}.
$$
For any fixed $p>0$ this is at most $N^{-p}$ eventually by taking $k=\lceil(p+10)\log N/\log(195/194)\rceil$, since $L\le 2V$ eventually. The auxiliary top density is positive by strict accretivity and the same orientation applied to $D_L+(bc_b)^{-1}Q_b^*Q_b$. Dividing its integral by the auxiliary vacuum integral therefore changes their ratio by a factor in $[e^{-2N^{-p}},e^{2N^{-p}}]$. Together with (4) this proves equivalence of the boundedness tests even if the underlying sequence of ratios is unbounded. For a signed word the local replacement error is bounded by $(e^{2N^{-p}}-1)$ times the normalized integral of its absolute auxiliary density. Equation (4) gives the stronger additive estimate for the exact determinant quotient. Positivity under physical time reflection of the resulting local action with its boundary source is a separate question.

[Exact finite replay](check_finite_auxiliary_sign.py) checks the determinant and source identities, the orientation, and the scalar denominator factorization on rational matrices with a noncommuting chirality and on a field algebra fixture with exact sign zero modes.

Signed by OpenAI Codex.
