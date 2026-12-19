# A negative mixed variation of the original massless vacuum

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14, C18. Li Botao, operator. OpenAI Codex GPT-6, derivation and checks. Input main **d2096f3822bf942bbb0654e51d04a78d1d9066fe**. Use the [November Wilson height and thermal half overlap](overlap_site_flux_dec19.md), the [single oriented adjoint Pfaffian](measure_and_chiral.md) and the [site cuts](conditioned_index_sewing.md) at $0,M=N/2$ with $N=32\cdot3^j$. There is no source in the calculation below.

On the identity field change only spatial direction one on the two time slices $1,-1$. For spatial site $x$, take the fundamental links
$$
 U_1(x,1)=\exp[\mathrm i s(-1)^{x_1}\sigma_3/2],\qquad
 U_1(x,-1)=\exp[\mathrm i t(-1)^{x_1}\sigma_3/2] ,
$$
with Pauli matrix $\sigma_3$. Let $p(s,t)$ be the massless vacuum on this joined history. For sufficiently small $|s|+|t|$ all [gauge factors](gauge_weight.md) are strictly positive. We prove
$$
 \lim_{j\to\infty}\frac{1}{N^3}
       \partial_s\partial_t\log p(0,0)<-\frac{3}{10000}.             \tag{1}
$$
The mixed variation of the gauge action itself is zero. The sign in (1) obstructs the Cauchy–Schwarz comparison of the **quotient** in [the site transfer (4)](overlap_site_quotient_dec19.md).

## 1. Spin trace

The neutral color is unchanged. The two charged colors have phases $\pm s(-1)^{x_1},\pm t(-1)^{x_1}$ in the exponent with the imaginary unit. Their determinants agree by conjugate spin reality and chirality Hermiticity. The factor $1/2$ of $\log\det$ for one Majorana cancels their multiplicity two. At zero pulse the thermal gap is nonzero. Thus it suffices to differentiate one charged determinant using the phase with positive sign.

Use momenta
$$
 k=(k_1,k_2,k_3,u),\qquad k'=(k_1+\pi,k_2,k_3,v).
$$
The spatial coordinates run over $2\pi l/N$, and $u,v$ independently over $(2l+1)\pi/N$, with $0\le l<N$. Momenta are modulo $2\pi$. Write $\kappa=3-\sum_{\mu\ {\rm axes}}\cos k_\mu$, $\omega^2=\kappa^2+\sum_{\mu\ {\rm axes}}\sin^2 k_\mu$ with $\omega>0$. Primes use $k'$. Let $e$ be the first unit vector in the five coordinates of the Clifford symbol. For any five-vector $z$, write $\slashed z$ for its linear combination of $\mathrm{chir},\mathrm i\,\mathrm{chir}\,\gamma_\mu$ in this order. They are Hermitian and satisfy the Euclidean Clifford relation. Dots in these five coordinates use the Euclidean metric extended bilinearly. Put
$$
 n=(\kappa,\sin k_1,\sin k_2,\sin k_3,\sin u)/\omega,\qquad
 \varepsilon=\slashed n,\qquad
 G=(\slashed e+\varepsilon)^{-1}
     =\frac{\slashed e+\varepsilon}{2(1+e\cdot n)} .
$$
This is the inverse used in $\log\det D$ since $2\,\mathrm{chir}\,D=\mathrm{chir}+\operatorname{sgn}H$ and $H(k)=\omega\varepsilon$.

Set $b=(\cos k_1,-\sin k_1,0,0,0)$ and $B=\slashed b$. At slice $j=1$ or $-1$, the derivative of the charged Wilson matrix on the hop $k\to k'$ is
$$
 \frac{\mathrm i e^{\mathrm i(u-v)j}}{N}
 \left[-\frac{1-\gamma_1}{2} e^{\mathrm ik_1}
       +\frac{1+\gamma_1}{2} e^{-\mathrm i(k_1+\pi)}\right].
$$
Left multiplication by chirality gives $-\mathrm i e^{\mathrm i(u-v)j} B/N$. The reverse derivative gives $+\mathrm i e^{\mathrm i(v-u)j} B/N$. The second mixed stencil derivative is zero since the slices are distinct.

For the sign expansion suppress these scalar factors. Use $E_{12}$ for the first variation in the block from $k'$ to $k$ and $T_{121}$ for the ordered second coefficient returning to $k$ via $k'$. Define $d=2(b\cdot n')b-n'$, $\xi=n\cdot d$ and $h=\omega+\omega'$. Then
$$
 E_{12}=\frac{B-\varepsilon B\varepsilon'}h,\qquad
 T_{121}=-\frac{1-\xi}{h^2}\varepsilon
               -\frac{\slashed d-\xi\varepsilon}{\omega h}.          \tag{2}
$$
Here $E_{21},T_{212}$ exchange $k,k'$, keeping the same $B$. Indeed the divided differences of the sign are those of [the original free polarization, Lemma 2.1](claude_donor_transfer/coupling_flow_exact_sign.md), blob **b9bec0daa52efa8a73a5f6807c00c7ef7f9e1259**. For completeness, expand the two separated sign contours using the resolvent series. A product of two scalar resolvents at eigenvalues of opposite signs integrates to $2/h$, and to zero at equal signs by the residues. For three factors with both outer signs equal to $q=\pm1$, only middle sign $-q$ contributes, with value $-2q/h^2$ by differentiation of the two-factor residue. With opposite outer signs, subtraction and division by $2\omega$ gives $-q'/(\omega h)$ for middle sign $q'$. Insert the respective projections $(1+q\varepsilon)/2$ and $(1+q'\varepsilon')/2$. Since $B\varepsilon' B=\slashed d$, its diagonal part relative to $\varepsilon$ is $\xi\varepsilon$ and the remainder is off diagonal. This proves (2).

The mixed derivative of $\log\det$ uses the trace of the mixed sign variation and subtracts the trace with two first variations, each preceded by its inverse $G$ or $G'$. The two orders of the mixed second coefficient have phases $e^{\pm2\mathrm i(v-u)}$. The change $(k_1,u,v)\mapsto(k_1+\pi,v,u)$ exchanges the ends with $B$ changing sign twice. Consequently the left side before taking the limit in (1) is the uniform five-angle grid mean of
$$
 \cos(2(v-u))\,\operatorname{tr}
      [G T_{121}+G'T_{212}-G E_{12}G'E_{21}].                        \tag{3}
$$
The trace is over four spin components. Each pulse supplied $1/N$ and the three spatial angles and two temporal angles have $N^5$ choices. In particular the mixed term of the log has no extra factor two.

## 2. Scalar calculation of the trace

Let $\tilde e=2(b\cdot e)b-e$, and let $g=(e+n)/[2(1+e\cdot n)]$, $\tilde g=(\tilde e+d)/[2(1+e\cdot n')]$ be the vectors of $G$ and $BG'B$. In the scalar calculation put $A=g\cdot d$, $B_1=\tilde g\cdot n$, $C_1=g\cdot\tilde g$. We have $g\cdot n=\tilde g\cdot d=1/2$ and
$$
 \begin{aligned}
 \tfrac14 h^2\operatorname{tr}(GE_{12}G'E_{21})
 &=\tfrac14\operatorname{tr}
   [\slashed g(1-\varepsilon\slashed d)\slashed{\tilde g}
                                      (1-\slashed d\varepsilon)]\\
 &=2(1-\xi)C_1+\xi-1/2-A-B_1+2AB_1 .
 \end{aligned}
$$
To expand use $\slashed d\slashed{\tilde g}\slashed d=\slashed d-\slashed{\tilde g}$ and $\varepsilon\slashed z\varepsilon=2(n\cdot z)\varepsilon-\slashed z$. Combining the two diagonal terms of (2) gives the trace in (3),
$$
 -\frac{8}{h^2}\left[(1-\xi)C_1+(A-1/2)(B_1-1/2)\right]
 -\frac4h\left[\frac{A-\xi/2}{\omega}
                  +\frac{B_1-\xi/2}{\omega'}\right].                 \tag{4}
$$
For evaluation,
$$
 A=\frac{e\cdot d+\xi}{2(1+e\cdot n)},\quad
 B_1=\frac{\tilde e\cdot n+\xi}{2(1+e\cdot n')},\quad
 C_1=\frac{e\cdot\tilde e+e\cdot d+\tilde e\cdot n+\xi}
              {4(1+e\cdot n)(1+e\cdot n')}.
$$

## 3. Passage to the integral

The real $\omega,\omega'$ lie in $[1,7]$ since
$$
 \omega^2=1+2\sum_{\substack{\mu<\nu\\\mathrm{axis\ pairs}}}
                         (1-\cos k_\mu)(1-\cos k_\nu).
$$
The lower bound $\omega+\kappa\ge\sum_{\mu\ {\rm axes}}(1-\cos k_\mu)$ gives $\|G\|\le C/|k|$ using principal angles and $G^2=1/[2(1+e\cdot n)]$. The shifted first coordinate makes at least one of $G,G'$ bounded by an absolute constant. Thus (3) is bounded by $C(1+1/|k|+1/|k'|)$ by (2). In a ball of radius $\rho$ around either singularity the grid mean of the singular term is bounded by $C\rho^3$ uniformly. On dyadic shells of outer radius $l\ge\pi/N$ there are at most $C(Nl)^4$ choices in the four relevant coordinates and $N$ in the remaining coordinate, and the smaller ball contains no grid point by the seam. The same bound holds for the integral. Continuous truncation away from the two singularities proves convergence to the mean with measure $d^3k\,du\,dv/(2\pi)^5$ on the five-torus.

The [certified negative integral](overlap_site_cubature_dec19.md) puts this mean below $-3/10000$, proving (1). Each momentum and phase in (1) is dimensionless in the given lattice normalization.

Signed by OpenAI Codex GPT-6.
