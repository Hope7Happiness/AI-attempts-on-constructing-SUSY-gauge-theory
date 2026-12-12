# Physical terminal normalization after averaging noncommuting holonomies

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14. Input main `5c2e42f271f37b54ff561ee345f6cf74fc72be6c`. On the original thermal lattice $N=32b$, $V=N^4$, fix four marked bonds, one per coordinate direction. Write their fundamental links as $\exp(itH_\mu/N)$ with the traceless Hermitian $H_\mu$ on a sphere of fixed radius $A>0$ in the twelve real Lie-algebra coordinates and $0\le t\le1$. The four generators may point in arbitrary color directions. In each direction $\mu$ put every other link equal to $\exp(itH_\mu/N)\exp Y_e$, with $\|Y_e\|\le M/N^2$ in the anti-Hermitian algebra for any fixed $M>0$. Set $Y_e=0$ on the marked bonds. Take $\beta/\log N$ in a fixed compact positive interval. Write $d\mu_\beta(t\mid H,Y)$ for the radial disintegration of the **original** product Haar measure times the gauge action and collar. At fixed terminal rank $r$, uniformly in the angular direction and all the transverse links, for large $N$,
$$
 2^{-r/2}\ \le\
 \frac{\int_0^1 T_b\,d\mu_\beta(t\mid H,Y)}
      {\int_0^1 p_0\,d\mu_\beta(t\mid H,Y)}
 \ \le\ C_{A,M,r}.                                                   \tag{1}
$$
Here $T_b$ is the complete physical terminal top and $p_0$ is the oriented massless Majorana Pfaffian. The same bound holds after integration over any positive-measure set of $(H,Y)$ in the specified coordinates, including the full tube. Every field in it has strictly positive collars. This is a positive-Haar-measure subdomain at each cutoff. The estimate retains the radial integration from zero, including directions with an exactly resonant temporal holonomy farther out. It gives no lower bound for the tube's share of the unrestricted gauge integral.

### The hard determinant on the original thermal momenta

Choose a fixed sufficiently large $\kappa$ depending on $A,M,r$. Split the thermal spin-color Fourier space into soft modes $|p|\le\kappa/N$ and their orthogonal complement. The number $m$ of soft coordinates is at most $C_\kappa$. For a homogeneous link field $\exp(iH_\mu/N)$ with generator norms bounded by a fixed constant, write $D_{hh}$ for the hard compression of its half-overlap and $D_{0,hh}$ for the free compression. If $K_\mu$ is the Hermitian adjoint generator of $H_\mu$, put
$$
 c(H)=-\frac1{24\pi^2}\sum_{\substack{\mu<\nu\\\mathrm{coordinate\ planes}}}
                  \operatorname{Tr}_{\rm ad}[K_\mu,K_\nu]^2\ \ge0.
$$
The [homogeneous curvature calculation](homogeneous_curvature_logarithm.md) before addition of the soft blocks gives the two-sided hard estimate
$$
 \left|\tfrac12\log\left|\det D_{hh}/\det D_{0,hh}\right|
                   +c(H)\log N\right|\le C_\kappa .                  \tag{2}
$$
In detail, in its fourth-order annulus take amplitude $a=B/N$ for a fixed $B\ge1$ bounding the generator norms and divide the generators by $B$. The high cutoff is $\kappa/N$, independent of the direction or radial coordinate. Recovery of the four subtracted flat determinants on the high grid costs a constant in both directions. The capped whole-grid shift error is bounded by $C/(Na)$ and each omitted low capped shift difference costs $C_\kappa$ on at most $C_\kappa$ slots. The entire mixed hard log is controlled on both sides by its analytic Taylor remainder. The coefficient times $Va^4$ is exactly $-c(H)$, and $\log(1/a)=\log N-\log B$. This proves (2) regardless of resonances in the soft block.

### Stability under fine inhomogeneous links

For each direction let $\bar Y_\mu$ be the arithmetic mean of its $V$ link logarithms including the marked zero. Interpolate the second exponential on each link by $\exp[\bar Y_\mu+s(Y_e-\bar Y_\mu)]$, $0\le s\le1$. At $s=0$ the field is homogeneous. Its generators, obtained by taking the principal log and multiplying by $N/i$, differ from $tH_\mu$ by at most $C_M/N$ throughout the radial interval. The commutator polynomial is Lipschitz on the fixed generator ball. Its change times $\log N$ is bounded by $C_{A,M}(\log N)/N$.

Throughout the interpolation the actual half-overlap differs from free in operator norm by at most $C_{A,M}/N$. This follows from the finite Wilson stencil, the free Wilson gap and the sign contour. Its first two $s$ derivatives are bounded by $C_M/N^2,C_M/N^4$, respectively, by differentiating the stencil and contour resolvent. The perturbation from the homogeneous $s=0$ field alone has norm at most $C_M/N^2$. The free singular value $q(p)$ is bounded below by $c\min(1,|p|)$ on the cube. On the hard compression the ordered singular values therefore exceed one half of the corresponding free ones for large enough $\kappa$, by the singular-value perturbation inequality. In particular the trace norm and the squared Hilbert–Schmidt norm of $(D_{hh})^{-1}$ are both at most $CV$, by the free thermal inverse moment sums of orders one and two. Its operator norm is at most $C N/\kappa$.

The first derivative of $\log|\det D_{hh}|$ in $s$ at zero vanishes. The hard projector commutes with all thermal translations, and the field at $s=0$ is homogeneous. The derivative is thus a translation-invariant linear functional of the $Y_e-\bar Y_\mu$, whose sum is zero separately in every direction. The adjoint spin translation includes the seam sign when acting on spinors, while translating the underlying periodic links in the ordinary way. For the second derivative use the trace of the inverse times $D_{hh}''$ minus the trace of the square of the inverse times $D_{hh}'$ (the latter square is of the product). Its absolute value is at most
$$
  \|(D_{hh})^{-1}\|_1\|D_{hh}''\|
  +\|(D_{hh})^{-1}\|_{\rm HS}^2\|D_{hh}'\|^2
  \le C_M V/N^4=C_M .
$$
Taylor's integral remainder and (2) now give the hard Pfaffian factor relative to its free value between fixed multiples of $\exp[-t^4c(H)\log N]$ uniformly in the original transverse tube.

### Finite physical source and the soft block

By the [physical top identity](terminal_normalization_equivalence.md), the shifted matrix is $D+(bc_b)^{-1}P$ where $c_b=(1-b^{-1})/2$, and $P=Q_b^*Q_b$ is the original field-dependent rank-$r$ orthogonal projection. The bare coefficient is at most $C/N$. Increase $\kappa$ so that the hard inverse times the compressed shift has norm at most $1/2$. By its rank at most $r$, the modulus of the hard determinant ratio is at most $(3/2)^r$. The shifted hard inverse has norm at most $2CN/\kappa$. The unshifted off-diagonal blocks of $D$ cost at most $C_M/N^2$ by comparison to the homogeneous field, and the soft block has norm at most $C_{\kappa,A,M}/N$ by comparison to free. Adding the source increases each bound by at most $C/N$. The shifted soft Schur complement therefore has norm at most $C_{\kappa,A,M}/N$, even when it has a kernel. Its determinant modulus is at most $(C_{\kappa,A,M}/N)^m$. At free links the corresponding unshifted soft determinant has modulus between $(c/N)^m$ and $(C_\kappa/N)^m$ by the antiperiodic time momentum.

For $0\le t\le t_0$ with some fixed $t_0>0$, the full unshifted $D$ differs from free by at most $C_A t/N+C_M/N^2$. Choose $t_0\le1$ to retain a full singular gap $c/(2N)$. The inverse soft Schur complement is the soft compression of the full inverse. Each of its unshifted Schur singular values therefore exceeds $c/(2N)$ on this interval. Both Pfaffian moduli take one half the corresponding determinant log, with the actual positive orientation and the fixed contact prefactor in the top. With $p(1)$ the free vacuum we have proved
$$
 \begin{aligned}
 T_b(t,H,Y)&\le C_{A,M,r}\,p(1)\exp[-c(H)t^4\log N] &&(0\le t\le1),\\
 p_0(t,H,Y)&\ge c_{A,M}\,p(1)\exp[-c(H)t^4\log N] &&(0\le t\le t_0).
 \end{aligned}                                                        \tag{3}
$$

### Compare the true radial weights

Relative to normalized factors at identity write $S(t,Y)$ for the negative log gauge weight on these coordinates, including the smooth collar on every plaquette. At $Y=0$ the only deficits are group commutators. If $h_\mu=\|H_\mu\|$ and the axes of two nonzero generators make angle $\theta_{\mu\nu}$, the fundamental deficit in their plane is $2\sin^2(t h_\mu/N)\sin^2(t h_\nu/N)\sin^2\theta_{\mu\nu}$, zero if either generator vanishes. Thus, uniformly for $0\le t\le1$,
$$
 \left|S(t,0)-\beta t^4
 \left(-\tfrac14\sum_{\substack{\mu<\nu\\\mathrm{coordinate\ planes}}}
       \operatorname{Tr}_{\rm fund}[H_\mu,H_\nu]^2\right)\right|
 \le C_A(1+\beta/N^2).                                               \tag{4}
$$
The collar's negative log normalized at the identity is bounded by a constant times the fundamental deficit there. Indeed its differential vanishes at the identity by centrality and its second derivatives are bounded on a fixed positive chart. The total collar cost in (4) is bounded.

In addition $|S(t,Y)-S(t,0)-S(0,Y)|\le C_{A,M}(1+\beta)/N$. To verify this compare the first and second derivatives in $s$ on the rays $sY$ about the two homogeneous fields $t$ and zero. The first derivative at $s=0$ depends only on the direction means $\bar Y_\mu$ by translations. Per site its magnitude is at most $C_A(1+\beta)N^{-3}\max_e\|Y_e\|$. For the Wilson term this follows by differentiating the exact commutator deficit, equivalently the smooth polynomial $2|\mathbf u_\mu\times\mathbf u_\nu|^2$ in the imaginary parts $\mathbf u_\mu$ of the unit link quaternions. At identity its derivative vanishes. For the smooth central collar the same bound follows by differentiation in the scalar deficit with bounded derivative there (a smooth even class angle has this property). For second derivatives, each face contribution is a smooth function of its four links on a fixed chart with derivatives through third order bounded by $C(1+\beta)$. The two base links in each chart differ by $C_A/N$. Hence the difference of the second radial derivatives on the two paths at any fixed $s\in[0,1]$ costs at most $C_A(1+\beta)N^{-1}\max_e\|Y_e\|^2$ per face, by differentiation of the product-exponential charts. Summing and using $V=N^4$ proves the claimed comparison. In particular the entire transverse weight at $t=0$ is retained on each radial fiber.

The radial Haar density from the four marked links is $t^{11}$ times factors uniformly bounded above and below by positive constants, apart from an overall factor independent of $t$. This follows from the exponential chart Haar density $(\sin z/z)^2$ at fundamental angle $z$. The remaining link coordinates are left translates of independent Haar, so their factors are also independent of $t$. Combine (3) and (4). After taking out common factors, the numerator is bounded above by a constant times the integral of $t^{11}e^{-Lt^4}$ on $[0,1]$, and the denominator is bounded below using its integral on $[0,t_0]$. Here $L$ is $c(H)\log N$ plus $\beta$ times the nonnegative parenthesis in (4). By rescaling $t=t_0v$ and using $L\ge0$, the latter integral is at least $t_0^{12}$ times the former, uniformly even when the four generators commute. This proves the upper bound in (1). The lower bound follows from the original pointwise contact $T_b\ge2^{-r/2}p_0$. The unrestricted measure also contains gauge fields outside this tube, whose source-to-vacuum comparison remains open.

Signed by OpenAI Codex.
