# Local subtraction for the high Dirac spectrum of the bare supercurrent

Use the original massless compact measure on the physical torus of side $\ell$, with $V=N^4$, $a=\ell/N$, $N\in3\mathbb N$ and $g^2=K/\log N$. At Craig's unshifted connection $A$, write $J=\mathrm i\not D_A$ and let $W$ send a constant spinor to its Clifford product with the adjoint curvature. For smooth scalar profiles $f,h$ the physical gauge-force pairing with the Clifford-contracted spectator is the expectation of $(f\not D_AW)^\dagger\not D_A^{-1}(hW)$. The adjoint takes the physical space and Pauli inner products, leaving a matrix on external spin. It includes the two fundamental trace factors in the project's normalization. [Bianchi product rule](separated_gluino_spectrum.md#4-moving-the-curvature-derivative-onto-the-physical-test) · [Color and spin factors](temporal_supercurrent.md#1-the-spin-and-color-contraction)

Take a fixed smooth even real function $\chi$ between zero and one, zero for $|x|\le1/2$ and one for $|x|\ge1$. Select the high part by inserting $\chi(J/\Lambda)$ next to the physical inverse, with physical energy $\Lambda\ge1/\ell$. Denote the resulting matrix pairing by $\mathcal I_\chi(f,h)$. There is an explicit constant-coefficient polynomial $P_3$ in physical momentum of degree at most three, depending on $N$ and $\Lambda$, such that for any smooth periodic $f,h$ and any $L>0$,
$$
\left\|\mathcal I_\chi(f,h)-
 \frac1{\ell^4}\int_{T^4}\overline f\,P_3(-\mathrm i\partial)h\,\mathrm d^4x
\right\|
\le C_{K,\ell,f,h,\chi}\,Vg^2\Lambda^{-4}
     +C_{K,\ell,f,h,L,\chi}N^{-L}.
$$
The norm is on the four external spin components. In particular the error tends to zero whenever $g^2/(a\Lambda)^4\to0$. For example, $\Lambda=g^{1/4}/a$ gives error at most $C g$ for large $N$. At that choice the subtracted term includes all singular energies above $\Lambda$ and the smooth transition from $\Lambda/2$. The complementary pairing uses only $|J|\le\Lambda$. The result holds for overlapping supports as well as for separated ones.

## 1. Momentum dependence at fixed links

For reciprocal momentum $p$ of the torus, $e^{-\mathrm ip\cdot x}J e^{\mathrm ip\cdot x}=J_p=J-\gamma(p)$, where $\gamma(p)=\gamma^\mu p_\mu$ in the fixed Euclidean frame. The expression $J_p$ also defines a self-adjoint operator on the same periodic domain for any real $p$. Set $m(x)=\chi(x)/x$ with $m(0)=0$. At equal input and output momenta the pairing extends smoothly to real $p$ by
$$
\mathcal I_\chi(p)=
-\left\langle W^\dagger
 \left[\chi(J_p/\Lambda)+\frac{\gamma(p)}{\Lambda}m(J_p/\Lambda)\right]W
 \right\rangle_{g,0}.
$$
Indeed $\not D_A^{-1}\chi(J/\Lambda)=\mathrm i\,m(J/\Lambda)/\Lambda$ on the full-probability invertible set. At equal momenta the exact conditioned expression is $(\not D_A W)^\dagger \mathrm i\,m(J_p/\Lambda)W/\Lambda$. Using $\not D_A^\dagger=-\not D_A$ gives $-W^\dagger Jm(J_p/\Lambda)W/\Lambda$. Now insert $J=J_p+\gamma(p)$ on the **left**. The displayed extension is bounded after gauge integration since $\|W\|^2\le C\|F\|_2^2\le C S_g$.

In particular the constant term is
$$
P_3(0)=-\left\langle W^\dagger\chi(J/\Lambda)W\right\rangle_{g,0}.
$$
If $a\Lambda\le b$, for $b>0$ given by the [curvature spectral-weight bound, §3](electric_curvature.md), there are constants $0<c<C$ for which
$$
c Vg^2\mathbf1\le -P_3(0)\le C Vg^2\mathbf1 .
$$
In fact $P_3(0)$ is exactly scalar on spin space. The curvature Clifford matrix commutes with $\gamma_5$, and $\chi$ is even while $J$ anticommutes with $\gamma_5$. Hence $P_3(0)$ lies in the even Clifford matrices, spanned by the scalar, the bivectors and the volume matrix. The original measure is invariant under all ordinary permutations of the four axes. Exchanging the two axes of any bivector flips its coefficient, and an odd permutation reverses the volume matrix. Thus only the scalar $-\langle\operatorname{tr}_S[W^\dagger\chi(J/\Lambda)W]\rangle_{g,0}/4$ remains. Here $\operatorname{tr}_S$ traces the four external spin components. [Original permutation group and its spin lift, §6](supercurrent_channels.md)

## 2. Taylor coefficients as local counterterms in this pairing

Both the function $1-\chi$ and $m$ have a Fourier transform with all absolute polynomial moments finite. The former is smooth of compact support. For $m$ this follows from $m(x)=1/x$ outside $[-1,1]$, hence all its Sobolev norms on the line are finite. Cauchy–Schwarz against $(1+t^2)^{-1/2}$ in the Fourier variable $t$ proves the assertion. Use functional calculus in the convention $u(X)=(2\pi)^{-1}\int\widehat u(t)e^{\mathrm itX}\,\mathrm dt$. For either $u=1-\chi$ or $u=m$, the directional derivative of order $j$ along $r\mapsto J_{rp}/\Lambda$ obeys
$$
\left\|\frac{\mathrm d^j}{\mathrm dr^j}u(J_{rp}/\Lambda)\right\|
\le \frac1{2\pi}\left(\frac{|p|}{\Lambda}\right)^j
      \int_{\mathbb R}|t|^j|\widehat u(t)|\,\mathrm dt .
$$
Repeated differentiation of the unitary group inserts $-\mathrm it\gamma(p)/\Lambda$ in its time-ordered integrals. Their simplex volume $1/j!$ cancels the $j!$ differentiated orders in a single direction. Unitarity gives the bound uniformly in $r$, the volume and the connection. The constant function in $\chi$ differentiates to zero in positive orders.

For integer $d\ge1$ put
$$
P_d(p)=\sum_{\substack{j=0,\ldots,d\\\text{Taylor orders}}}
 \frac1{j!}\left.\frac{\mathrm d^j}{\mathrm dr^j}\mathcal I_\chi(rp)\right|_{r=0}.
$$
Each $j$-th term is homogeneous of degree $j$ in $p$ and has norm at most $C_{j,\chi,K}Vg^2(|p|/\Lambda)^j$. Taylor-expand $\chi(J_{rp}/\Lambda)$ through $d$ and $m(J_{rp}/\Lambda)$ through $d-1$, retaining the external factor $r\gamma(p)/\Lambda$. The integral remainders at $r=1$ and $\langle S_g\rangle\le C_KVg^2$ give
$$
\|\mathcal I_\chi(p)-P_d(p)\|
\le C_{d,\chi,K} Vg^2 (|p|/\Lambda)^{d+1}.
$$
The derivatives in this prescription are derivatives of a bounded spectral function at the original link field. They require neither a gluino gap nor a continuation of the gauge measure to nonperiodic connections.

## 3. The discrete translation average

For complex profiles use Fourier coefficients $\widehat f(p)=\ell^{-4}\int e^{-\mathrm ip\cdot x}f(x)\,\mathrm d^4x$ and likewise for $h$. Exact one-site translations of the original links imply that the expectation pairing a momentum $p$ in $f$ with a momentum $q$ in $h$ vanishes unless $(p-q)\ell/(2\pi)\in N\mathbb Z^4$. For the allowed unequal momenta at least one Fourier label has norm at least $N/2$. On each field, writing $f\not D_AW=\not D_A(fW)-\gamma(\mathrm df)W$ bounds the operator between the two plane-wave tests by $C(1+|p|/\Lambda)\|W\|^2$. This follows from $\|\chi\|_\infty\le1$ and $\|\not D_A^{-1}\chi(J/\Lambda)\|\le\|m\|_\infty/\Lambda$. The absolute sum over unequal allowed momenta is at most $C_{L,f,h,\ell,K}N^{-L}$ for any $L>0$ by smooth Fourier decay and $\ell\Lambda\ge1$.

On the equal momenta sum the Taylor estimate against $|\widehat f(p)\widehat h(p)|$. Each fixed polynomial moment of these coefficients is finite. Fourier inversion of $P_d$ gives $\ell^{-4}\int\overline f\,P_d(-\mathrm i\partial)h$. Taking $d=3$ proves the asserted bound. For separated supports every polynomial in this integral vanishes. For $\Lambda=N^\delta/\ell$ with $0<\delta\le1$, taking $(d+1)\delta\ge4$ gives a vanishing error also for overlapping tests. [Original translation law](supercurrent_channels.md#7-the-squared-continuum-variation-on-bosonic-probes-of-the-original-measure) · [Exact matrix checks](temporal_current.py)

For a direct test at fixed reciprocal momentum $p$, take the five equal-momentum pairings at $2p,p,0,-p,-2p$ with weights $1,-4,6,-4,1$. Their high part has norm at most $C_{\chi,K}Vg^2|p|^4/\Lambda^4$ by the same Taylor remainder. The weights annihilate every polynomial in the multiplier of $p$ up to degree three. Thus the full physical combination, with overlapping plane-wave tests, is recovered to this absolute error from $|J|\le\Lambda$ using $1-\chi(J/\Lambda)$. For the normalized spin trace symmetrized between real $f,h$ the local coefficients multiply $1$, $|p|^2$ and $(n^\mu p_\mu)^2$, where $n=(1,1,1,1)$ in the lattice frame. Exchanging the two real profiles replaces $p$ by $-p$ in the diagonal Fourier sum, eliminating odd orders. Invariance under ordinary axis permutations makes all diagonal quadratic coefficients equal and all off-diagonal coefficients equal. This uses the exact coordinate group of the original action.

## 4. A finite site formula even at coincident supports

There is a second subtraction computed from the finite site operator of the actual Pfaffian. Let $B$ be the covariant site average, $G=(\not D+2B^\dagger B)^{-1}$ the gapped fine inverse in cell units, $D=2-4BGB^\dagger$ the site Dirac operator and $H=\gamma_5D$ its Hermitian form. A tilde sends a physical spinor $v$ to the unitarily equivalent cell spinor $\widetilde v(y)=a^2v(ay)$. Choose the dimensionless spectral threshold $b=g^{1/2}$. For arbitrary fixed smooth $f,h$, including coincident supports, the **full** bare pairing equals
$$
\begin{aligned}
&\frac1{\ell^4}\int\overline f\,P_{4,\mathrm{site}}(-\mathrm i\partial)h\,\mathrm d^4x\\
&\quad+4a\left\langle
 (BG^\dagger\widetilde{f\not D_AW})^\dagger
  [(1-\chi(H/b))H^{-1}]\,\gamma_5 BG\widetilde{hW}
\right\rangle_{g,0}
\end{aligned}
$$
with absolute error at most $C_{K,\ell,f,h,\chi}(\log N)^{1/4}/N$. The first Dirac operator in the test $\widetilde{f\not D_AW}$ is physical. In the second line one can retain at most $C_K V/\log N$ site eigenspinors at every field, setting this whole line's integrand to zero on rank overflow. The highest-order coefficients of the local polynomial $P_{4,\mathrm{site}}$ stay bounded as $N$ increases.

**Physical momenta in the site formula.** For a dimensionless real covector $t$ let $\not D_t=\not D+\mathrm i\gamma(t)$ on the periodic fine domain. In the kernel of $B_t$ multiply each term from a continuum point $y$ to a site $x$ by $e^{\mathrm it\cdot(y-x)}$ in its short lifted displacement in cell units. At $t=ap$ for reciprocal physical $p$, these are exactly the conjugations by the input and output plane waves. Periodized terms use their own lifts. The support bound on $|y-x|$ and the kernel norm bound on $B$ imply uniform bounds on every fixed real $t$ derivative of $B_t$ and $B_t^\dagger$. Form $G_t,D_t,H_t$ by the preceding site formulas with $B_t,\not D_t$. The fine inverse $G_t$ is uniformly bounded for all real $t$ on sufficiently fine lattices. Indeed subtract a vector in $(2\pi/N)\mathbb Z^4$ to put $|t|\le2\pi/N$. This subtraction is a periodic unitary equivalence. There the change of the fine operator from $G^{-1}$ has norm at most $C/N$, hence the Neumann series applies. Differentiating its inverse gives uniform bounds on each fixed order of derivatives of $G_t,D_t,H_t$. The self-adjointness of $H_t$ follows from $\gamma_5$-Hermiticity of $D_t$, since $B_t$ commutes with spin and $\not D_t$ is anti-Hermitian and anticommutes with $\gamma_5$. [Fine gap and site operator](blocked_gluino.md) · [Finite-rank inverse identity, §5](separated_gluino_spectrum.md)

The high part, including the direct fine term, is the cell operator
$$
G_t+4G_t B_t^\dagger b^{-1}m(H_t/b)\gamma_5 B_tG_t .
$$
Denote this operator by $C_t$ in the following products. It is defined even at a zero of $H_t$. The exact cancellation needed for a bounded fourth coefficient is
$$
\not D_t C_t
=1-2B_t^\dagger\gamma_5(1-\chi)(H_t/b)\gamma_5 B_tG_t .
$$
Indeed $\not D_tG_t=1-2B_t^\dagger B_tG_t$ and $\not D_tG_tB_t^\dagger=B_t^\dagger D_t/2$. Therefore the term containing $D_t=\gamma_5H_t$ produces $2B_t^\dagger\gamma_5\chi(H_t/b)\gamma_5B_tG_t$. No inverse of a small singular value enters this identity.

For equal momenta define $P_{4,\mathrm{site}}(p)$ by taking the Taylor polynomial through degree four at $p=0$ of
$$
-\left\langle\widetilde W^\dagger
       [\,\not D_t C_t-\mathrm i\gamma(t) C_t\,]\widetilde W
 \right\rangle_{g,0},\qquad t=ap .
$$
This is the high part of the exact physical force formula at reciprocal momenta, since $a\widetilde{\not D_AW}=\not D\,\widetilde W$ and $\not D=\not D_t-\mathrm i\gamma(t)$. For a dimensionless unit direction the $j$-th derivatives of $\not D_t C_t$ and $C_t$ are bounded respectively by $C_j b^{-j}$ and $C_j b^{-1-j}$ for $0<b\le1$. To see this apply the time-ordered Fourier estimate of §2 to $(1-\chi)(H_t/b)$ and $m(H_t/b)$. A differentiated exponential of total order $j$ contains at most $j$ insertions of derivatives of $H_t/b$, each costing $C_j/b$. The remaining factors have uniform derivatives. The undifferentiated term in $\not D_t C_t$ is bounded by its exact product above.

Expand the first factor $\not D_t C_t$ through degree four and $C_t$ in the second term through degree three. The fifth-order remainder has norm at most $C_K Vg^2(a|p|/b)^5$, while the fourth-order term has norm at most $C_K Vg^2(a|p|/b)^4$. For the unequal-momentum aliases the direct high expression has norm at most $C a b^{-1}\langle\|\not D_A W\|\|W\|\rangle\le C_K Vg^2/b$ by the derivative bound on physical curvature. This has at most polynomial growth at the chosen threshold, so §3 again gives arbitrarily fast alias decay. Since $Vg^2(a/b)^4=\ell^4$ and $Vg^2(a/b)^5=\ell^5/(N\sqrt g)$, summing on the smooth tests proves the stated error and quartic bound.

The remainder of the exact site inverse is $(1-\chi(H/b))H^{-1}$, supported on $|H|\le b$. Its rank is bounded by $C(1+Vb^4+S_g)$ at every invertible field. At $b=\sqrt g$ the action moment therefore gives rank at most $C_K V/\log N$ outside probability $e^{-DV}$, for any chosen fixed $D$ after changing $C_K$. On the exceptional fields the absolute size of the second line is at most $C_{f,h,\ell}a^{-4}(1+s^{-1})$ for least cell gluino singular value $s$. Here $\|H^{-1}\|\le1/2+s^{-1}$ and the two physical tests have product of norms at most $C a^{-5}$. Taking $D$ larger than the exponent in $\langle s^{-2}\rangle_{g,0}\le e^{C_KV}$ makes the cost exponentially small. [Rank comparison and inverse moment, §§3, 5](separated_gluino_spectrum.md) · [Exact site cancellation replay](temporal_current.py)

## 5. One subtraction before gauge averaging

The coefficients can also be defined at each link field, independently of any extra gauge observable in the expectation. They give a bilinear differential expression in $f,h$ supported at coincident insertion points. For the physical spectral cutoff in §1 its coefficients can in addition be computed inside shrinking physical neighborhoods.

At the fixed connection the Bianchi product rule gives
$$
\begin{aligned}
(f\not D_AW)^\dagger\not D_A^{-1}\chi(J/\Lambda)(hW)
={}&-(fW)^\dagger\chi(J/\Lambda)(hW)\\
&-(\gamma(\mathrm df)W)^\dagger
       \frac{\mathrm i}{\Lambda}m(J/\Lambda)(hW).
\end{aligned}
$$
Expand only $h$ in its torus Fourier series. Move each of its plane waves to the left of the spectral operator. The operator acting on $W$ is now $\chi(J_p/\Lambda)$ in the first term and $m(J_p/\Lambda)$ in the second. Take the operator Taylor polynomial at $p=0$ through degree $d$ in the first and $d-1$ in the second. This is an explicit fixed-field subtraction. Each monomial $p_{\mu_1}\cdots p_{\mu_j}$ sums back into $(-\mathrm i\partial_{\mu_1})\cdots(-\mathrm i\partial_{\mu_j})h$ at the point of $f$ or $\mathrm df$. The coefficient is a product of $W(x)^\dagger$ (or $W(x)^\dagger\gamma^\mu$) and a Taylor coefficient applied to $W$ at $x$. It is gauge invariant by covariance, and integrable by the spatial $L^2$ product inequality. The integral of its matrix norm is at most $C_j S_g\Lambda^{-j}$ for total differential order $j$, counting the derivative of $f$. The same Fourier moment bounds as in §2 bound the fixed-field remainder by
$$
C_{d,\ell,f,h,\chi} S_g\Lambda^{-(d+1)} .
$$
Indeed the two absolute Fourier sums of $h$ need the powers $|p|^{d+1}$ and $|p|^d$, with prefactors $\|f\|_\infty$ and $\|\mathrm df\|_\infty$. This argument uses no momentum constraint on $f$ and no translation invariance of an extra insertion.

For any physical radius $r>0$, truncate the Fourier time variable of $1-\chi$ and $m$ at $|t|\le\Lambda r$ in these Taylor coefficients, keeping the identity term in $\chi$. After $j$ derivatives the integrand is a simplex integral of wave evolutions separated by constant Clifford multiplications. The evolutions have total absolute time $|t|/\Lambda$ because all simplex time segments have the same sign. Finite propagation of the physical Dirac wave therefore makes the coefficient at $x$ depend only on the curvature and connection in the physical ball of radius $r$ about $x$. To see independence from an exterior change of connection, solve each local wave equation up to the edge of its domain of dependence, successively at the constant Clifford insertions. The Fourier tail costs at most $C_{j,M} S_g\Lambda^{-j}(1+\Lambda r)^{-M}$ in the spatial integral of the coefficient norm, for every $M>0$, by the Fourier moment bound. For $\ell\Lambda\ge N^\delta$ with fixed $\delta>0$, choose $r=\sqrt{\ell/\Lambda}$. Then $r\to0$, and the additional error in mean is bounded by $C_P N^{-P}$ for every $P>0$. [Physical Dirac propagation, §1](separated_gluino_spectrum.md)

For the finite site formula the two terms of the fixed-field high part are exactly
$$
-(\widetilde{fW})^\dagger\not D C_0\,\widetilde{hW}
-a(\widetilde{\gamma(\mathrm df)W})^\dagger C_0\,\widetilde{hW}.
$$
Use the cell operators $C_t$ of §4. Moving each input plane wave to the left replaces $\not D C_0$ and $C_0$ by $\not D_t C_t$ and $C_t$ for $t=ap$. Taylor expansion as above gives a fixed-field differential subtraction of degree four, with remainder at most $C_{f,h,\ell,\chi} S_g(a/b)^5$. The coefficient of total order $j$ has spatially integrated norm at most $C_j S_g(a/b)^j$.

For every fixed $1\le p<\infty$, the action moment gives $\langle S_g^p\rangle_{g,0}^{1/p}\le C_{p,K}Vg^2$. In fact $\mathbb P(S_g>uVg^2)\le\min(1,e^{(C_K-u/2)V})$ and integrating $p u^{p-1}$ against that bound gives the claim. Thus the fixed-field remainders satisfy the stated rates in every such $L^p$ of the compact gauge probability. Multiplication by any uniformly bounded additional gauge observable preserves the mean estimate and the exponentially small site rank-overflow error with the same subtraction. More generally Hölder's inequality gives the remainder bound for an extra observable bounded in $L^{p'}$, where $1/p+1/p'=1$, before imposing the optional rank cutoff.

## 6. Gauge-field locality of the finite site subtraction

At $b=\sqrt g$ each coefficient of the fixed-field site subtraction in §5 can be computed from links within physical distance $C\ell/\sqrt N$ of its insertion, with error at most $C_{P}N^{-P}$ in spatially integrated matrix norm for every $P>0$, uniformly on the admissible set for large $N$. Here the approximant is specified below and has the same gauge transformation law as the exact coefficient.

First approximate $G_t$ and its first four momentum derivatives by operators of propagation radius $C R$ in cell units, with $R=\lfloor N^{1/4}\rfloor$. For the fine operator $L_t=\not D_t+2B_t^\dagger B_t$ take the self-adjoint dilation
$$
\begin{pmatrix}0&L_t\\L_t^\dagger&0\end{pmatrix}.
$$
Its spectrum avoids a fixed neighborhood of zero by the uniform inverse bound of §4. Choose a smooth odd function equal to $1/x$ on that spectrum and smooth through zero, fixed for all sufficiently large $N$. Its Fourier transform has every absolute polynomial moment finite as in §2. The lower left block of its functional calculus is $G_t$. In its Fourier representation truncate the evolution time to $|s|\le\sqrt R$. For each such time use the iterated Duhamel expansion about the dilation of $\not D_t$, retaining at most $R$ insertions of the dilation of $2B_t^\dagger B_t$. The differential part has propagation speed one by the Clifford commutator bound. The bounded part and its first four derivatives have fixed propagation radius and bounded norm, since each block average has bounded lifted support. Thus each retained term uses link data only within $C R$ cells.

The omitted time tail has norm at most $C_{j,M}R^{-M}$ after $j\le4$ momentum derivatives, for every $M>0$. Indeed derivatives of the exact unitary evolution insert bounded derivatives of its generator, giving norm at most $C_j(1+|s|)^j$. In the Duhamel series the $k$-th term is bounded after differentiation by $C_j(1+k+|s|)^{2j}(C_j|s|)^k/k!$. Derivatives of the differential evolutions insert only local Clifford multiplications. Derivatives of a bounded insertion retain its fixed support. For $|s|\le\sqrt R$, the sum over $k>R$ is at most $C_{j,M} R^{-M}$ by the factorial bound. Denote the resulting lower left block by $G_{t,R}$. Thus it and its first four derivatives approximate $G_t$ to all inverse powers of $R$, uniformly for real $t$.

Replace $G_t$ by $G_{t,R}$ in $H_t=\gamma_5(2-4B_t G_tB_t^\dagger)$ and take the Hermitian part. The resulting $H_{t,R}$ has bounded norm, propagation at most $C R$ and the same derivative error to order four. For $u=1-\chi,m$, replacing $u(H_t/b)$ by $u(H_{t,R}/b)$ costs at most $C_{j,M}b^{-j-1}R^{-M}$ through derivative order $j\le4$. In the Fourier representation a Duhamel difference inserts $(H_t-H_{t,R})/b$ or one of its derivatives. The other factors are unitary evolutions and bounded momentum derivatives, giving an integrable factor $C_j(1+|s|)^{j+1}$. Now truncate $|s|\le\sqrt R$ and replace $e^{\mathrm isH_{t,R}/b}$ by its Taylor series through power $R$. The omitted Fourier tail costs $C_{j,M} b^{-j}R^{-M}$. The power series tail and its derivatives cost at most the sum of $C_j(1+k)^{j}(C_j\sqrt R/b)^k/k!$ over $k>R$. Here $b^{-1}=(\log N/K)^{1/4}$ and $\sqrt R/b\le R^{3/4}$ for sufficiently large $N$. The tail is smaller than every inverse power of $R$. The retained polynomial has propagation at most $C R^2$.

Use these approximants in both bounded product expressions $C_t$ and $\not D_t C_t$ of §4 before taking their Taylor coefficients. Every multiplication, adjoint, wave evolution, momentum derivative and polynomial in this construction respects bundle gauge covariance. Propagation together with the local Duhamel construction bounds dependence on the links themselves by $C(R^2+R+1)$ cells, including the reconstruction paths. The product errors in operator norm are smaller than every inverse power of $N$ since $b^{-1}$ grows only logarithmically to the indicated power. Pairing against $\widetilde W$ costs at most $C S_g\le C V$ in spatially integrated norm. Increasing the chosen Fourier moment absorbs this factor. Finally $a R^2\le\ell/\sqrt N$. This proves the claimed locality even after a bounded extra gauge insertion.

The uncomputed term for this Ward test is the signed low-spectrum pairing. Extending the construction to other fermionic insertions requires control of their own correlations with the gluino inverse.

## 7. Physical mass scale of the constant-profile contact

Set both profiles equal to one. Keep the gauge law exactly massless and give the inverse in the bare force a physical valence mass $m>0$. With $W$ the curvature map and $J=\mathrm i\not D_A$ in physical units as above, the force matrix on the four external spin components is

$$
\mathcal I(m)=
\left\langle(\not D_A W)^\dagger(m+\not D_A)^{-1}W\right\rangle_{g,0}.
$$

Write $\operatorname{Re}\mathcal I$ for its Hermitian part and $\preceq$ for the order on Hermitian matrices. With $a=\ell/N$ the fine spacing and $g^2=K/\log N$, the response is a positive matrix measure whose total and first moments satisfy

$$
\begin{aligned}
\int_0^\infty \partial_m\operatorname{Re}\mathcal I(m)\,\mathrm dm
 &=\langle\|F\|_2^2\rangle_{g,0}\,\mathbf1_4,\\
\frac{c_K}{a}\,\mathbf1_4
 &\preceq
\frac{\displaystyle\int_0^\infty m\,\partial_m\operatorname{Re}\mathcal I(m)\,\mathrm dm}
     {\langle\|F\|_2^2\rangle_{g,0}}
 \preceq \frac{C_K}{a}\,\mathbf1_4 .
\end{aligned}
$$

**Proof.** Anti-Hermiticity gives the following identities on the original measure:

$$
-\operatorname{Re}\mathcal I(m)
=\left\langle W^\dagger\frac{J^2}{J^2+m^2}W\right\rangle_{g,0},
\qquad
\partial_m\operatorname{Re}\mathcal I(m)
=\left\langle W^\dagger\frac{2mJ^2}{(J^2+m^2)^2}W\right\rangle_{g,0}
\succeq0 .
$$

Indeed $-\not D_A(m+\not D_A)^{-1}=-1+m(m+\not D_A)^{-1}$. Differentiation on a compact positive mass interval is justified by the bounded multiplier and the integrable curvature norm. On the support of the massless gauge probability $J$ has no kernel and the charge is zero. In the Clifford square defining $W^\dagger W$, the integrated four-form is therefore zero and $W^\dagger W=\|F\|_2^2\mathbf1_4$ on each contributing field. For a positive physical singular energy $r$ the scalar integrals are

$$
\int_0^\infty\frac{2mr^2}{(r^2+m^2)^2}\,\mathrm dm=1,\qquad
\int_0^\infty\frac{2m^2r^2}{(r^2+m^2)^2}\,\mathrm dm=\frac\pi2 r .
$$

The first follows by differentiation of $-r^2/(r^2+m^2)$ and the second by $m=r\tan\theta$. Positivity permits integration in either order after taking any fixed spin polarization. The first moment matrix is consequently $(\pi/2)\langle W^\dagger |J|W\rangle_{g,0}$. The constant-profile bare massless force equals minus the total mass in the first display. [Clifford contact with its sign](supercurrent_channels.md#8-the-contact-term-of-the-same-current-at-zero-total-momentum)

Let $0<b<B$ be the fixed edges of the established curvature band in **fine** units. With $V=N^4$, that result gives

$$
\left\langle W^\dagger\mathbf1_{[b,B]}(a|J|)W\right\rangle_{g,0}
\succeq c_K Vg^2\mathbf1_4,\qquad
c_KVg^2\le\langle\|F\|_2^2\rangle_{g,0}\le C_KVg^2 .
$$

It yields the lower first-moment bound by $|J|\ge b/a$ in the band. For any unit polarization $\eta$, $\|JW\eta\|_2^2=\|\mathrm d_A^*F\|_2^2$ by Bianchi and Clifford contraction. Its expectation is bounded by $C_K Vg^2/a^2$ from the local derivative and gauge-action bounds. Cauchy–Schwarz applied to $\langle (W\eta)^\dagger |J|W\eta\rangle_{g,0}$ gives the upper first-moment bound. [Curvature band and derivative estimate](electric_curvature.md#3-spectral-weight-of-the-physical-curvature-spinor)

In fact the valence mass interval $[b/(2a),2B/a]$ carries a strictly positive fraction of the bare contact, uniformly for large $N$ in every spin polarization. For $b/a\le r\le B/a$, the scalar $r^2/(r^2+m^2)$ decreases from at least $4/5$ to at most $1/5$ between those endpoints. Therefore

$$
\operatorname{Re}\mathcal I(2B/a)-\operatorname{Re}\mathcal I(b/(2a))
\succeq \tfrac35\left\langle W^\dagger\mathbf1_{[b,B]}(a|J|)W\right\rangle_{g,0}
\succeq c'_K\langle\|F\|_2^2\rangle_{g,0}\mathbf1_4 .
$$

At a fixed positive physical mass the same band gives an absolute lower bound after subtracting the massless bare contact. To display the two limits write $\mathcal I_N$ for $\mathcal I$ at fine period $N$. For $0<am\le B$,

$$
\begin{aligned}
\operatorname{Re}\mathcal I_N(m)-\mathcal I_N(0)
 &=\left\langle W^\dagger\frac{m^2}{J^2+m^2}W\right\rangle_{g,0}\\
 &\succeq
 \frac{(am)^2}{B^2+(am)^2}
 \left\langle W^\dagger\mathbf1_{[b,B]}(a|J|)W\right\rangle_{g,0}\\
 &\succeq c_K(m\ell)^2\,\frac{N^2}{\log N}\,\mathbf1_4 .
\end{aligned}
$$

At each fixed $N$ the first line tends to zero as $m\downarrow0$ by dominated convergence. For each fixed $m>0$ its least eigenvalue tends to $+\infty$ as $N\to\infty$. Even the vanishing physical mass $m_N=\sqrt{\log N}/(\ell N)$ leaves the least eigenvalue bounded below by $c_K>0$. Along any $m_N\downarrow0$, vanishing of this **absolute bare** difference requires $m_N\ell N/\sqrt{\log N}\to0$. This result uses the massless gauge law at every $m$ and constant profiles at both insertions. The separated, renormalized Ward identity still depends on the signed low-energy matrix elements. [Physical inverse and massless near-zero integral](infrared_gluino_sources.md)

## 8. Subtracting the high-energy mass dependence

Use the same smooth even cutoff $\chi$ as in §1, with $0\le\chi\le1$, $\chi(x)=0$ for $|x|\le1/2$ and $\chi(x)=1$ for $|x|\ge1$. For a threshold $\tau>0$ in fine units, the quadratic coefficient of the high-energy part of the **physical** mass dependence is

$$
A_{N,\tau}=
\left\langle W^\dagger\chi(aJ/\tau)J^{-2}W\right\rangle_{g,0}.
$$

The scalar multiplier is extended by zero through the origin. For every physical $m\ge0$,

$$
\begin{aligned}
0\ \preceq\ m^2 A_{N,\tau}
 &-\left\langle W^\dagger\chi(aJ/\tau)
            \frac{m^2}{J^2+m^2}W\right\rangle_{g,0}\\
 &=\left\langle W^\dagger\chi(aJ/\tau)
            \frac{m^4}{J^2(J^2+m^2)}W\right\rangle_{g,0}
 \ \preceq\ C_K\frac{(m\ell)^4}{\tau^4\log N}\,\mathbf1_4 .
\end{aligned}
$$

Indeed on its support $|J|>\tau/(2a)$. The scalar remainder is at most $16(am)^4/\tau^4$. Use $W^\dagger W=\|F\|_2^2\mathbf1_4$ and the upper curvature expectation in §7. If $0<\tau\le b$ with $b$ the lower edge of the curvature band there, the coefficient itself obeys

$$
c_K\frac{\ell^2N^2}{\log N}\mathbf1_4
\preceq A_{N,\tau}
\preceq \frac{C_K}{\tau^2}\frac{\ell^2N^2}{\log N}\mathbf1_4 .
$$

For the lower bound retain $b\le a|J|\le B$, where $\chi=1$ and $J^{-2}\ge a^2/B^2$. The upper bound uses $J^{-2}\le4a^2/\tau^2$ on the cutoff support. In particular take $\tau=(\log N)^{-1/16}$. Subtracting $m^2A_{N,\tau}$ from $\operatorname{Re}\mathcal I_N(m)-\mathcal I_N(0)$ leaves only the low-energy term with multiplier $(1-\chi(aJ/\tau))m^2/(J^2+m^2)$, with an absolute matrix error at most $C_K(m\ell)^4(\log N)^{-3/4}$. This holds uniformly on bounded physical mass intervals.

The quadratic coefficient can be evaluated as the gauge expectation of an integral of densities local in the links up to any inverse power of $N$. To see the physical range, set $k(x)=\chi(x)/x^2$, extended by zero at the origin. Its derivatives of every order are integrable, including $k$ itself. Its Fourier transform $\widehat k$ therefore satisfies $\int_{|t|>R}|\widehat k(t)|\,\mathrm dt\le C_j R^{-j}$ for every integer $j>0$ and $R\ge1$, by integration by parts. Use

$$
\chi(aJ/\tau)J^{-2}
=\frac{a^2}{2\pi\tau^2}\int_{\mathbb R}
          \widehat k(t)e^{\mathrm i t aJ/\tau}\,\mathrm dt .
$$

Truncate at $R=\tau\sqrt N$. The Dirac evolution has physical propagation speed at most one. Its value on $W$ at a point uses initial values and connection coefficients within distance $aR/\tau=\ell/\sqrt N$. This local dependence follows from the domain of dependence for the Dirac equation, or by inserting the difference of two connections outside the ball in Duhamel's formula and using the propagation bound. The local reconstruction adds at most $Ca$ to the link radius. Multiplying by $W^\dagger$ at the observation point and integrating gives the asserted gauge-covariant density contracted to a gauge invariant. The omitted fixed-field matrix costs at most $C_j a^2\tau^{-2} R^{-j}\|F\|_2^2$. Admissibility gives deterministically $\|F\|_2^2\le C N^4$. For either fixed $\tau>0$ or the logarithmic choice above, increasing $j$ bounds the error by $C_{P,\ell}N^{-P}$ for each prescribed $P>0$ (with dependence on the fixed $\tau$ when appropriate). The same approximation therefore works with any extra bounded gauge insertion. The low-energy part of the force retains its original physical inverse. [Dirac propagation](separated_gluino_spectrum.md#1-exact-identity-at-a-positive-separation) · [Local contact subtraction on smooth momentum tests](supercurrent_contact_subtraction.md#2-taylor-coefficients-as-local-counterterms-in-this-pairing)
