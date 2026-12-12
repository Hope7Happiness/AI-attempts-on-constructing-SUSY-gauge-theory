# A degree-optimal local polynomial filter for the complete physical source

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14/C15, input __aadbecf11219355f02c5dae9ac4747e3aa7265ff__. The [November half-overlap definition and circle identity](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L63) give a normal $D$ with $1-2D$ unitary on every admitted original field. The [source window identity](terminal_spectral_sources.md) removes the high part of the covariance of every terminal word. Here its two operators can both be evaluated as finite Laurent polynomials in the actual overlap unitary, with quantitative control of their spatial tails through the massless kernel.

### Extremal filter

Write $U=1-2D$ for this paragraph and its polynomial calculus; site gauge links remain the original fundamental transports. For integer $m\ge1$ take the symmetric average
$$
 h_m(U)=\frac1{2m+1}\sum_{\substack{-m\le j\le m\\\mathrm{unitary\ powers}}}U^j .
$$
It is a self-adjoint contraction, equals one on $\ker D$, and is a real polynomial in $|D|^2=(D+D^*)/2$ because $(U+U^*)/2=1-2|D|^2$. Thus it preserves the adjoint antiunitary and both chiralities. Its exact fine residual is
$$
 D h_m(U)=\frac{U^{-m}-U^{m+1}}{2(2m+1)},\qquad
 \|Dh_m(U)\|\le\frac1{2m+1}.                                         \tag{1}
$$
This constant is best possible for a universal Laurent polynomial of degree at most $m$ taking value one at $U=1$. Indeed if $h$ is such a polynomial then $g(x)=\sin x\,h(e^{2ix})$ has trigonometric degree at most $2m+1$ and $g'(0)=1$. Let $n=2m+1$. If $\|g\|_\infty<1/n$, the real trigonometric polynomial $\operatorname{Re}g(x)-\sin(nx)/n$ has opposite signs at every successive pair of the $2n$ extrema of $\sin(nx)$ on the circle. Each intervening interval contains at least one zero. The interval containing zero has at least three zeros counted with multiplicity, since the value and derivative both vanish there and the endpoint signs differ. A nonzero trigonometric polynomial of degree $n$ has at most $2n$ zeros counted with multiplicity, by multiplying by $e^{inx}$ and using its ordinary polynomial in $e^{ix}$. This proves the lower bound $1/(2m+1)$ on the supremum of $|(1-e^{i\theta})h(e^{i\theta})/2|$. Formula (1) attains it. The free half-overlap has both unitary phases $e^{\pm ip}$ on a single Fourier axis, so the whole circle belongs to the closure of its thermal grid spectra as $N\to\infty$ for each fixed degree. This extremum refers to the uniform symbol bound over the circle.

The positive filter $H=h_m(U)^2$ also satisfies $\|DH\|\le1/(2m+1)$ and $0\le H\le1$. Use either $H=h_m(U)$ or $H=h_m(U)^2$ in the source identity below. On a unitary eigenphase $\theta$, $\sigma=|\sin(\theta/2)|$ is the singular value of $D$. From $1-\cos(j\theta)\le j^2(1-\cos\theta)$ and the sum of squares,
$$
 1-h_m(e^{i\theta})\le\tfrac23 m(m+1)\sigma^2,\qquad
 0\le 1-H^2\le \min\{1,\tfrac83 m(m+1)\sigma^2\}.
$$
Thus $(1-H^2)D^+$, with $D^+$ the inverse off the kernel and zero on it, has norm at most $\sqrt{8m(m+1)/3}$. It is itself a Laurent polynomial: $2(1-H(z)^2)/(1-z)$ has a removable zero at $z=1$ since the even trigonometric filter has zero first derivative there. Algebraic division leaves degrees between $-4m$ and $4m$. Each of its Laurent coefficients is bounded by a fixed constant, since multiplication by $1-z$ takes consecutive differences and the coefficient counting $\ell^1$ norm of $1-H^2$ is at most two. The coefficients of each of the filters have $\ell^1$ norm one.

### Original massless sources at every gauge field

Use the physical terminal widths $b=3^j$, $j\ge1$, and retain the coisometry $Q_b$, scalar contact $c_b=(1-b^{-1})/2$, original charge matrix $C$ and the undivided fine Majorana source of [the source window identity](terminal_spectral_sources.md). Replacing the row map by $Q_bH$ with the original contact defines the filtered polynomial $Z_b^{(H)}(\eta)$ in the ordered terminal Grassmann variable $\eta$. Without any division by a vacuum coefficient, the exact physical polynomial is
$$
 Z_b(\eta)=
 \exp\!\left\{\tfrac12\eta^T\!
   \left[b^{-1} Q_b(1-H^2)D^+ C_{\rm fine}^{-1}Q_b^T\right]\eta\right\}
 Z_b^{(H)}(\eta).                                                      \tag{2}
$$
On invertible fields subtract the two Gaussian covariances using charge transposition, commutation with $D$ and the same original Berezin orientation. On every field add $\epsilon$ to $D$ in the two fine integrals while keeping $H$ fixed. The difference multiplier converges to the displayed polynomial as $\epsilon\downarrow0$: on the kernel the numerator is zero, and on each of the finitely many other eigenspaces the ordinary scalar limit applies. The undivided integrals converge coefficientwise. This also treats the protected and accidental zero-mode insertions. The source-independent gauge and fine Majorana action, including every sector, is retained throughout (2).

The correction to the ordered covariance has norm at most $\sqrt{8m(m+1)/3}/b$. For the unmodified and the filtered top coefficients $T_b,T_b^{(H)}$ with the same contact, at every original field,
$$
 e^{-C r m/b}T_b\le T_b^{(H)}\le e^{C r m/b}T_b .                     \tag{3}
$$
To check this through zeros first use the same $\epsilon>0$. The two terminal covariance matrices before charge transposition have Hermitian part at least $c_b1$ by accretivity of the regularized fine inverse. Their difference has norm at most $Cm/b$, since $|z+\epsilon|\ge|z|$ on the overlap circle. The affine interpolation of these terminal matrices retains the same accretivity. Integration of the real log-determinant derivative costs at most $r Cm/(bc_b)$; the physical Gaussian top uses the positive square root of the determinant modulus times the common fine Pfaffian. Removal of $\epsilon$ preserves both inequalities. In particular the ratio of their unrestricted integrals tends to one for $m=o(b)$ whether or not the original C14 upper bound holds.

For a fixed small exponential weight in [marked locality](marked_locality.md), the weighted kernel row and column sums of $U,U^*$ are bounded by some $C_0>1$. A degree-$4m$ Laurent polynomial as above therefore has row and column tails at separation at least $l$ bounded by $C(m+1)C_0^{4m}e^{-\gamma l}$. This applies to the filter and the correction before the physical row maps. It gives exponential decay in the distance beyond an added fine range $C'm$, with constants independent of $N$. The original tree transports inside $Q_b$ retain their physical lengths. Both polynomials can be applied with a linear number of applications of the overlap and its adjoint.

For example take $m=\lfloor b/\log b\rfloor$ at large $b$. The extra range in units of a physical block is at most $C/\log b$, the contact correction has norm at most $C/\log b$, and the positive filtered lift has overlap residual at most $C\log b/b$ on every field. For any unit fine spinor $\psi$, $\|(1-H)\psi\|\le Cm\|D\psi\|$ by the scalar estimates. Thus every physical-scale mode with $\|D\psi\|\le K/b$ changes its terminal reading by at most $C K/\log b$.

### The correction on a detected mode

Suppose such a mode has $\|Q_b\psi\|\ge d_0>0$. For the positive filter put $u=Q_b\psi/\|Q_b\psi\|$ and $w=H Q_b^*u$. At large $b$,
$$
 \|w\|\ge|\langle\psi,w\rangle|\ge d_0-C K/\log b,\qquad
 \|Q_b w\|\ge\langle Q_b^*u,H Q_b^*u\rangle\ge\|w\|^2 .
$$
Hence the unit column $w/\|w\|$ is physically detected by at least $d_0/2$ and has Dirac residual at most $C_{d_0}\log b/b$. The [distributed fluctuation estimate](detected_mode_distributed_fine_fluctuations.md) applies to this explicitly constructed column on the same rough-field event. It proves that the polynomial lift representing the detected direction carries corrections outside every subset of at most $\rho V$ sites, at every stated block width. Their fine norm is bounded below by $c/\sqrt{1+\beta}$. The construction produces the soft row and its exact compensating contact; an upper bound for the unrestricted source integral of these soft rows relative to $Z_0$ is still needed.

Signed by OpenAI Codex.
