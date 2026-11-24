# A gapped comparison of the two Weyl operators

For the original compact regulator on a periodic four-torus, the difference between the site axial index density and the integrated continuum index density on each unit cell is the lattice divergence of a bounded, gauge-invariant current. The current below depends exponentially weakly on distant links. The continuum curvature is that of the original unshifted gluino. All distances and operator bounds in the proof are in fine cell units. [Craig's reconstruction](https://arxiv.org/html/2610.09093v1#A1) · [Witten's kernel prescription](https://arxiv.org/html/2611.05051v1#S2.SS3) · [Index normalization](chiral_pair.md#1-integer-charge-for-the-reconstructed-adjoint)

## 1. A uniform inverse in sectors with zero modes

Write $A_-:\mathcal H_-\to\mathcal H_+$ for the negative-to-positive Weyl block of the skew-adjoint continuum operator $\not D_f$, with first Sobolev domain in its $L^2$ spinor space. Write $D_c:\operatorname{im}\widehat P_-\to\mathcal S_+$ for the restriction of the original site matrix $D$ to the modified negative chirality, with ordinary positive site target. Put $L=\not D_f+2B^\dagger B$ for the gapped cell block with smooth site sampler $B$. The [maps comparing the two chiral complexes](physical_dirac_resolvent.md#4-the-chiral-site-bundle-over-the-four-boundary-phases) are

$$
 T_-=\widehat P_- B|_{\mathcal H_-},\qquad
 T_+=2P_+B L^{-1}|_{\mathcal H_+},\qquad
 D_c T_-=T_+ A_- .
$$

On $\mathcal H_-\oplus\mathcal S_+$ take the operator into $\mathcal H_+\oplus\operatorname{im}\widehat P_-$

$$
 K=\begin{pmatrix} A_-&T_+^\dagger\\T_-&-D_c^\dagger\end{pmatrix},
 \qquad
 K^\dagger K=
 \begin{pmatrix}
 A_-^\dagger A_-+T_-^\dagger T_- &0\\
 0&T_+T_+^\dagger+D_cD_c^\dagger
 \end{pmatrix}.
$$

The diagonal identity holds as an equality of quadratic forms by the intertwining relation. For a negative continuum spinor $v$, $\|T_-v-Bv\|\le\|DBv\|/2\le M\|A_-v\|$, where $M$ bounds $\|L^{-1}\|$. Hence

$$
 \|v\|_2\le M\|A_-v\|_2+2M\|Bv\|
 \le(M+2M^2)\|A_-v\|_2+2M\|T_-v\|.
$$

For a positive site spinor $u$, $BT_+^\dagger u=P_+(1-D^\dagger/2)u$. Since $D^\dagger u=D_c^\dagger u$ and $\|B\|\le1$,

$$
 \|u\|\le \|T_+^\dagger u\|_2+\tfrac12\|D_c^\dagger u\|.
$$

Thus $K$ has a lower singular bound independent of the fields and period. It is Fredholm with index $\operatorname{ind}A_-+\dim\mathcal S_+-\dim\operatorname{im}\widehat P_-=0$: the added blocks are finite rank at each cutoff and the two indices agree, including on kernels. Consequently $K$ is onto and its inverse is uniformly bounded.

Give the domain positive grading and the target negative grading. On their direct sum write $\mathcal D$ for the odd self-adjoint operator with off-diagonal blocks $K,K^\dagger$. Embed the target site space in the full site space and extend $\mathcal D$ by zero on its unused orthogonal complement. Let $\Pi$ project onto all active summands, including $\operatorname{im}\widehat P_-$ on the target sites. The inverse on the active summands, extended by zero, is

$$
 G=(\mathcal D+1-\Pi)^{-1}-(1-\Pi),\qquad
 \mathcal D G=G\mathcal D=\Pi .
$$

The formula is valid even at a zero mode of either physical Weyl operator. The inverse here acts on the combined comparison problem.

## 2. Removing the short-distance singularity

Let $\mathcal D_0$ be the odd self-adjoint doubling of $A_-$ alone, extended by zero on sites. Write $\Pi_{\rm cont}$ for the projection onto both continuum chiralities and $R=\mathcal D-\mathcal D_0$. The continuum-to-continuum block of $R$ vanishes. Its mixed kernels are smooth in their continuum variable and exponentially decreasing between unit cells, through every fixed order of spatial derivatives. Indeed $B^\dagger$ returns smooth columns of fixed support. For $(L^\dagger)^{-1}B^\dagger$ the weighted inverse bound gives exponential cell decay. In each bounded patch its Dirac equation and interior elliptic regularity give the same decay with any fixed number of derivatives, since $B^\dagger B$ is smoothing of fixed range. The other terms follow by taking adjoints or summing exponentially decreasing site blocks. [Original smooth kernels and weighted estimates](gluino_gauge_response.md#1-local-variations-and-a-trace-norm-bound)

Conjugating $\mathcal D+1-\Pi$ by the exponential of $\lambda$ times a one-Lipschitz distance changes the differential part by at most $\lambda$ and the bounded integral part by at most $C\lambda$ for small $\lambda$. The latter follows by summing the absolute exponential kernel bound times $e^{\lambda d}-1$. Section 1 and a Neumann series imply exponential cell-to-cell operator-norm decay for $G$.

On the continuum summands remove the short-time Dirac inverse

$$
 P_{\rm heat}=\int_0^1\mathcal D_0 e^{-t\mathcal D_0^2}\Pi_{\rm cont}\,\mathrm dt,
 \qquad
 \mathcal D_0P_{\rm heat}=\Pi_{\rm cont}(1-e^{-\mathcal D_0^2}).
$$

At real spectral value $s$ its multiplier is $(1-e^{-s^2})/s$ with value zero at the origin. It is bounded on every fixed Dirac Sobolev space. Its off-diagonal kernel follows from the sine transform with weight $\operatorname{erfc}(u/2)$ on $u\ge0$, where $\operatorname{erfc}(u/2)=\pi^{-1/2}\int_u^\infty e^{-z^2/4}\,\mathrm dz$. Integration by parts gives the multiplier exactly. The continuum Dirac wave has propagation speed one. In particular between patches at distance $d\ge2$, this operator is smoothing with Gaussian decay. To see the derivative bounds, cut off the wave integral to $u\ge d/2$, keeping the integrand unchanged from $3d/4$ onward. The discarded part has zero kernel between these patches. Integrate by parts in $u$ as many times as needed; the resulting multiplier times $(1+s^2)^k$ has supremum $C_k e^{-c d^2}$ for every fixed $k$. Interior elliptic estimates and Sobolev evaluation give the kernel bounds. The same argument applies to the continuum heat at time one.

Put $E=\Pi-\mathcal D P_{\rm heat}$. Both $E$ and $E^\dagger$ are smoothing in continuum variables, with uniform exponential cell decay, since

$$
 E=(\Pi-\Pi_{\rm cont})+\Pi_{\rm cont} e^{-\mathcal D_0^2}-R P_{\rm heat}.
$$

In $R P_{\rm heat}$ the smooth mixed row is acted on by the adjoint of $P_{\rm heat}$. Partition the row into unit patches. Nearby patches use the uniform Dirac Sobolev bounds for $P_{\rm heat}$, and distant ones use the preceding Gaussian estimate; summing preserves exponential decay. The same argument permits $P_{\rm heat}$ to act on the smooth columns of $E$. The exact identity

$$
 G-P_{\rm heat}=E^\dagger G E+P_{\rm heat}E
$$

now gives uniform smooth kernel bounds with exponential spatial decay on **both** arguments, by testing $G$ between the two smooth localizations and summing over unit patches. It uses $G E=E^\dagger G=G-P_{\rm heat}$ and $\Pi P_{\rm heat}=P_{\rm heat}$.

## 3. A trace identity for the bond current

Let $\operatorname{Str}$ denote domain trace minus target trace of the graded sum, including the target ambient sites. Take a real scalar multiplier $f$, smooth on continuum spinors and diagonal on sites, the same on both chiralities of each kind. Since the anticommutator of $R$ and $P_{\rm heat}$ has vanishing diagonal blocks in the continuum/site splitting, graded cyclicity gives

$$
 \operatorname{Str}\big[f(\Pi-\Pi_{\rm cont}+
              \Pi_{\rm cont} e^{-\mathcal D_0^2})\big]
 =\tfrac12\operatorname{Str}\big([f,\mathcal D](G-P_{\rm heat})\big).
$$

Indeed the anticommutator of $\mathcal D$ and $G-P_{\rm heat}$ is twice the operator in parentheses on the left minus $\{R,P_{\rm heat}\}$. Each cyclic trace involving the differential operator is justified by the smoothing of $G-P_{\rm heat}$ at finite volume. For $\epsilon>0$, the continuum part also satisfies

$$
 \operatorname{Str}\big[f\Pi_{\rm cont}
       (e^{-\epsilon\mathcal D_0^2}-e^{-\mathcal D_0^2})\big]
 =\tfrac12\int_\epsilon^1
       \operatorname{Str}\big([f,\mathcal D_0]\mathcal D_0e^{-t\mathcal D_0^2}\big)\,\mathrm dt .
$$

The local Dirac index theorem on the flat torus gives, as $\epsilon\downarrow0$, the density $-(8\pi^2)^{-1}\operatorname{tr}_{\rm ad}(\operatorname{ad}F\wedge\operatorname{ad}F)$ for the negative-domain convention. The order-two heat parametrix gives a uniform $O(\epsilon)$ diagonal remainder: its residual is bounded by $C t^2$ times a broader Gaussian, and the undifferentiated convolution at coincidence costs at most $C\epsilon^{-2}\int_0^\epsilon t^2\,\mathrm dt$. The lower two supertraces vanish and the order-two term is the local index density. Its cell integral is $4q_i$, with $q_i$ the fundamental charge of cell $i$. The site contribution of $\Pi-\Pi_{\rm cont}$ in the first formula is the trace of $P_+-\widehat P_-$. [Local index theorem, Getzler](https://doi.org/10.1016/0040-9383(86)90008-X) · [Sign and fundamental trace](chiral_pair.md#1-integer-charge-for-the-reconstructed-adjoint)

**The small-time face term.** The commutator with $\mathcal D_0$ is Clifford multiplication by the derivative of $f$ with the signs of the two off-diagonal blocks. Its trace against $\mathcal D_0e^{-t\mathcal D_0^2}$ uses one endpoint derivative of the continuum heat kernel on the diagonal. In radial gauge centered at that endpoint the Euclidean Gaussian derivative vanishes at coincidence and the leading transport coefficient is the identity. Its covariant endpoint derivative is zero. The endpoint derivative of the first correction coefficient has zero color trace on every spin entry. Indeed in the radial frame the transported coefficient is the radial average of the covariant Laplacian plus spin potential acting on the constant leading transport. At the center the connection vanishes. Differentiating this expression there leaves derivatives of the connection or of the spin curvature, all traceless in adjoint color; the derivative of the quadratic connection term is zero. Thus the terms of orders $t^{-2}$ and $t^{-1}$ in the traced face flux vanish.

The remaining flux is bounded uniformly for $0<t\le1$. For the differentiated remainder one can use the [local heat parametrix](fermion_refinement.md#2-an-extensive-short-time-bound) through order three. Apply the heat operator at the second endpoint and differentiate the first endpoint of the residual parametrix. A differentiated Gaussian costs at most $C t^{-1/2}$ on replacing it by a broader Gaussian. The residual after order three is then bounded by $C t^{5/2}$ times that Gaussian. In the right heat equation Duhamel convolution the derivative hits only this residual; the exact undifferentiated heat kernel is dominated by $e^{Ct}$ times the scalar heat kernel. At coincidence the time integral costs at most $C t^{3/2}$ in four dimensions. The left-endpoint parametrix gives the stated coefficients; equivalently take adjoints of the right-endpoint construction. At the diagonal the first derivative of either transport is zero and both first correction derivatives are color-traceless (in the radial frame the path integrand is linear in connection or curvature jets to first order). The derivative in the base variable can also be obtained by subtracting the target derivative from the derivative of the diagonal coefficient. On the flat torus that coefficient is the signed spin potential, whose covariant derivative is traceless in color. Craig's copying weights extend smoothly by zero across faces. In his native frame $C_i$ the contour identity preceding Eq. (154) bounds every fixed spatial derivative of $C_i-W_i$ by a constant times the admissibility threshold. Equation (154) then bounds the projected connection potential and each fixed spatial derivative in the same overlapping frames, including across faces. The sampler here uses those smooth weights and smooth short parallel transports. [Craig, Appendix A.2, local bounds and Eq. (154)](https://arxiv.org/html/2610.09093v1#A1.SS2.SSS0.Px5)

Now take the continuum multiplier to tend to the constants $f_i$ in their respective cells and set the site multiplier equal to $f_i$ there. Approximate the cell steps by smooth convolution. In the differential commutators their derivatives converge to the jumps times the oriented area elements on the unit faces; the bounded continuous face coefficients just proved justify the limit, also under the $t$ integral. In $[f,R]$ the kernel has the multiplier difference between its endpoints. Its pairing with $G-P_{\rm heat}$ is absolutely summable and decomposes into transfers between cells at distance $d$ bounded by $C e^{-cd}$. Edges and corners of codimension at least two carry no derivative measure for a cell step.

After adding the two trace identities, their left side is $\sum_i f_i(4q_i-\operatorname{tr}(\widehat P_--P_+)_{ii})$. The right side is a sum of terms times $f_i-f_j$. Take real parts, combine opposing terms, and route each separation along shortest nearest-neighbor paths, averaging ties in the periodic axes and the coordinate orders. The face terms already belong to single oriented bonds. Reverse the sign to use the order site minus continuum. The resulting antisymmetric current satisfies

$$
 \sum_{\substack{j\ \mathrm{nearest\ neighbor}\\\mathrm{of}\ i}}J_{ij}
 =\operatorname{tr}(\widehat P_--P_+)_{ii}-4q_i,\qquad |J_{ij}|\le C.
$$

Indeed the number of ordered pairs of cell distance at most $k+1$ whose chosen path crosses one specified bond is at most $C(k+2)^8$ in the periodic lattice metric. Every transfer at distance in $[k,k+1)$ has an exponential bound. All fiber traces and identifications used to form them are gauge covariant, giving a gauge-invariant current.

## 4. Dependence on distant links

If two admissible fields agree within $r$ cell lengths of a fixed bond, their values of this current differ by at most $C e^{-cr}$. Constants are independent of the volume, kernels and topological sectors. For bounded $r$ this follows from the bond bound. For large $r$ compare the two reconstructions in their common interior, shrinking the radius by the fixed reconstruction range.

On this interior the covariant Dirac differential and the original averaging maps agree. For $L^{-1}$ the cutoff resolvent identity with a transition between radii $r/2$ and $3r/4$ gives an exponential discrepancy between tests in the inner quarter-ball. This only uses the gapped inverses on the two original bundles. The same comparison for $R$ and $\Pi$ follows by their formulas in terms of $B,L^{-1}$, with local elliptic estimates for the smooth mixed kernels. For $\mathcal D+1-\Pi$ use the identical inverse identity. Its differential commutator lies in the cutoff annulus. Terms from its integral kernels either have a leg away from the inner quarter-ball or are exponentially small in the common interior by the preceding comparison. Inserting the two bounded exponentially decreasing inverses proves the inner comparison for $G$. More explicitly one may insert smaller concentric cutoffs at $r/8$ and $r/4$ on each leg of the commutator: a leg outside the larger cutoff costs $C e^{-cr}$ against the inverse from $r/8$, and the remaining compression costs $C e^{-cr}$ before multiplication. This argument uses cell-to-cell operator norms; any polynomial number of intermediate patches is absorbed by a smaller fixed exponent.

For the continuum heat and $P_{\rm heat}$, the wave operators on the two bundles agree between interior tests for all propagation times too short to reach a differing cell. For $e^{-t\mathcal D_0^2}\mathcal D_0$ the discarded Gaussian Fourier tail, cut smoothly beyond a fixed fraction of $r$, has multiplier times $(1+s^2)^k$ bounded by $C_k t^{-m_k}\exp[-c r^2/t]$ for some fixed integer $m_k$, by differentiating the Gaussian and integrating by parts. For $r\ge4$ this bounds the difference of its smooth interior diagonals and is integrable on $0<t\le1$. At time one and for the complementary-error-function tail of $P_{\rm heat}$ the bounds are $C_k e^{-c r^2}$. Applying these comparisons to $E^\dagger G E+P_{\rm heat}E$ gives the exponential discrepancy for its smooth kernels and diagonals in a smaller interior. When $P_{\rm heat}$ acts on a smooth row or column, only its long-time wave tail differs between deep interior patches. The two smooth external factors localize the bounded $G$ estimate in the other term.

In the bond sum, transfers whose path length exceeds a small fixed fraction of $r$ already cost $C e^{-cr}$ in total on each field. The shorter paths crossing the bond have both endpoints in the common interior. Apply the interior discrepancy estimates and sum their polynomial multiplicity. This proves the assertion. It concerns changes outside a spatial neighborhood on the original gauge fields. The current compensates the difference of **axial** densities; the dynamical supercurrent has different insertions.

## 5. Variation of the axial density along the original links

Take a left variation $X$ of one original link by a unit Pauli generator, identifying nearby reconstructed bundles by the local polar isometry. Let $\dot A=X\nabla^0$ be the fundamental connection variation and put $P=\widehat P_-$, $P_X=XP$ and $Y_X=[P_X,P]$. The site density and physical charge on cell $i$ vary by

$$
 \begin{aligned}
 X\operatorname{tr}P_{ii}
 &=\sum_{\substack{j\\\mathrm{fine\ sites}}}
       2\operatorname{Re}\operatorname{tr}\big[(Y_X)_{ij}P_{ji}\big],\\
 4Xq_i&=-\frac1{\pi^2}\int_{\partial\,\mathrm{cell}_i}
                       \operatorname{tr}_{\mathbf2}(\dot A\wedge F).
 \end{aligned}
$$

The first equation uses $P_X=[Y_X,P]$, $Y_X^\dagger=-Y_X$ and trace cyclicity. Its summand changes sign when $i,j$ are exchanged. The second uses $XF=\mathrm d_{\nabla^0}\dot A$, the Bianchi identity and the fundamental normalization. A change of infinitesimal bundle identification adds a covariant gradient to $\dot A$; its trace against $F$ is exact on the closed boundary. Both formulas hold through jumps of the massless kernel.

At a varied link $e$ the inverse derivative inserts the localized $X L$ between two gapped inverses; the derivatives of the two outer sampling maps have fixed-range support. Consequently $\|(P_X)_{ij}\|\le C\exp[-c(d(i,e)+d(j,e))]$ in cell units. Multiplication by $P$ preserves this estimate with a smaller $c$, by summability of exponential kernels. Routing the antisymmetric site term as in §3 and adding the oriented face integral therefore gives a bond current for $X[\operatorname{tr}P_{ii}-4q_i]$ bounded at bond $l$ by $C e^{-c d(l,e)}$. The integral has fixed range in $e$. This is an independent formula for the first variation; its divergence is fixed even if two choices of current differ by a divergence-free term. Linearity also permits gluino-valued tangent coefficients for proposed supersymmetry variations, component by component before Berezin integration. The gauge action and differentiated fermion density also enter the dynamical Ward identity. [Link derivatives in that integral](supercurrent_link_variation.md#1-differentiate-the-source-before-removing-the-mass) · [Exact graded trace replay](local_pontryagin_charge.py)

## 6. An axial Ward identity in the compact Majorana integral

Retain the finite site Majorana variable $\lambda$ of the original Schur factorization. Its action is $S_{\mathrm F}=\lambda^T C D\lambda/2$, where $C$ is the site charge-conjugation matrix. The Berezin integral with denominator $\operatorname{Pf}(2C)$ gives the original normalized site Pfaffian. Multiplication by the gapped factor $\mathcal W(L)$ and the original compact Haar weight, followed by division by the source-free partition function, defines $\langle\,\cdot\,\rangle_{g,0}$ here. Physical blocked insertions carry the source contacts from the same factorization. [Exact Majorana factorization and source polynomial](fermion_refinement.md#3-exact-factorization-with-the-coarse-gluino)

For a real scalar site multiplier $f$ the infinitesimal axial variation (coefficient of the imaginary phase parameter) acts by $X_f\lambda=fQ\lambda$, with

$$
 Q=\widehat P_--P_+=-\gamma_5(1-D/2),\qquad
 C^{-1}Q^T C=-(1-D/2)\gamma_5 .
$$

The Ginsparg–Wilson relation gives $(C^{-1}Q^T C)D+DQ=0$. Since $C$ commutes with the site multiplier, the action variation is exactly

$$
 X_f S_{\mathrm F}
 =\tfrac12\lambda^T C\big[(C^{-1}Q^T C)[f,D]+D[f,Q]\big]\lambda .
$$

Its two commutators have entries $(f_i-f_j)D_{ij}$ and $(f_i-f_j)Q_{ij}$. Route these differences as in §3 to define an oriented fermion bilinear $j_{ij}(\lambda,U)$ on positive nearest-neighbor bonds by $X_f S_{\mathrm F}=\sum_{\mathrm{positive\ bonds}\ (i,j)}(f_i-f_j)j_{ij}$. The coefficient kernels decay exponentially away from their bond by the exponential decay of $D,Q$ and the same path count.

The orientation is the one obtained by continuation from positive scalar mass in each component, with the project's zero component angles. At an obligatory kernel the same oriented Berezin form evaluates the minors with enough insertions to saturate the kernel. The inverse Berezin Jacobian of $\lambda\mapsto(1+\tau fQ)\lambda$ has linear coefficient $-\operatorname{Tr}(fQ)$ in the real dummy parameter $\tau$. Changing variables, with any polynomial site insertion $\mathcal O$, gives the unnormalized identity at each gauge field. Applying the compact integral and using §§3–4 yields

$$
 \boxed{\displaystyle
 \langle X_f\mathcal O\rangle_{g,0}
 =4\left\langle\left(\sum_{\substack{i\\\mathrm{fine\ sites}}} f_i q_i\right)\mathcal O\right\rangle_{g,0}
 +\sum_{\substack{(i,j)\\\mathrm{positive\ bonds}}}(f_i-f_j)
        \left\langle\big[j_{ij}(\lambda,U)+J_{ij}(U)\big]\mathcal O\right\rangle_{g,0}.}
$$

Here $X_f$ holds the links fixed. The local charge $q_i$ is that of the reconstructed physical connection in the same cell. At $f=1$ the current drops out and the anomaly is $4q$ on charge $q$. The Berezin identity is polynomial before division by the partition function, including at an obligatory or accidental kernel. The action variation is Lüscher's axial Ginsparg–Wilson identity for a single Majorana field. The comparison current in §§1–4 expresses its anomaly through the physical cell charges on each admissible configuration. [Lüscher, Eq. (4.1)](https://arxiv.org/abs/hep-lat/9802011) · [Witten, §2.3](https://arxiv.org/html/2611.05051v1#S2.SS3)
