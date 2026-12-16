# A screened factor of the physical local mass Pfaffian

16 December 2026. Li Botao (李博滔), human operator.
OpenAI Codex GPT-6 /root/response_review.
[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, B08.5 and C14/C18. Input main
26b129885a391399e506eb9781f6badb5f4d6e26 and
[PR #597](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/597)
8f2aedb329ce6c829ef812f7db3e3de8fb8064ac.

Keep the thermal adjoint half overlap $D$, positive Majorana exponent,
smooth gauge collar $d\mu_\beta$, periodic links and space, antiperiodic
spin time, $N=32b$, $b=3^i\ge3$, $V=N^4$, $d=1/N$ and $\beta/\log N$
in a fixed compact positive interval. Use the physical
[local scalar mass](../overlap_adjoint_20261205/local_mass_spurion_full_sources.md)
$M=d f$ with a real site profile $f$. Equivalently its multiplier in
$x_b=2/(b+1)$ units is $d f/x_b$. For uniform estimates take the
[finite Fourier polynomial](energy.md) with
$\sum_n (1+|n|)^2|f_n|\le R$ for fixed $R$. Write
$\|\nabla f\|_2^2=\sum_n (2\pi|n|)^2 |f_n|^2$ and
$\overline{f^4}=V^{-1}\sum_x f(x)^4$.

## 1. An exact split with the original contact terms

Use $u_0=\sqrt{\log\beta/\beta}$, $m=u_0(\log\beta)^2$ and the
[skew operator of critical power §1](critical_power.md)
$$
 K_m=\frac{D_m^{-1}-(D_m^{-1})^*}{2(1-m)},\qquad D_m=D+m(1-D).
$$
Only large cutoffs are used, so $0<m<1/2$. The overlap relations
$D+D^*=2D^*D$, $D^*=\mathrm{chir}\,D\,\mathrm{chir}$ and $D^TC=CD$
give $K_m^TC=CK_m$, $K_m^*=-K_m$ and
$\mathrm{chir}\,K_m\,\mathrm{chir}=-K_m$. On $\ker D$ it vanishes.
On the orthogonal complement it equals $K(1-m^2K^2)^{-1}$ with
$K=D^{-1}-1$ skew-adjoint. Thus $\|K_m\|\le 1/(2m)$ everywhere.

Write $p(M)$ for the undivided
[scalar insertion](../overlap_adjoint_20261205/overlap_exterior_marks_dec13.md)
in the doubled integral. The auxiliary field $\chi$ has exponent
$-\chi^TC\chi/2$ and divisor $\operatorname{Pf}(-C)$.
Define
$$
 H(M)=\exp\left[\tfrac12\operatorname{Tr}\log(1+M K_m)\right],\qquad
 G=(1+K_m)^{-1},\qquad M_\sharp=(1+M K_m)^{-1}M .
$$
The logarithm is expanded at the identity. The norm
$\|M K_m\|\le dR/(2m)$ tends to zero, $G$ is a contraction and
$M_\sharp=M(1+K_m M)^{-1}$, so $G^TC=CG$ and
$M_\sharp^TC=CM_\sharp$. For every gauge field,
$$
 \boxed{\begin{aligned}
 p(M)&=H(M)\,p_{\rm res}(M_\sharp),\\
 p_{\rm res}(M_\sharp)
 &=\frac{\int d\lambda\,d\chi'\,
  \exp[\lambda^TCD\lambda/2-(\chi')^TCG\chi'/2
         +(\lambda+\chi')^TCM_\sharp(\lambda+\chi')/2]}
   {\operatorname{Pf}(-CG)} .
 \end{aligned}}                                                     \tag{1}
$$
In particular the original $\lambda$ quadratic form still contains
all forced kernels. On invertible fields the remaining contraction of
$\lambda+\chi'$ at $M=0$ is $(K-K_m)C^{-1}$ in the source exponential.
The change in the mass matrix costs
$\|M_\sharp-M\|\le (dR)^2/[2m(1-dR/(2m))]$.

To prove (1), introduce an independent Grassmann Gaussian $\xi$ by its
normalized source exponential $\exp(\zeta^TK_m C^{-1}\zeta/2)$ for an
odd column $\zeta$. This defines the polynomial expectation even for
degenerate $K_m$. The normalized source exponent of $\chi'$ is
$-\zeta^T(1+K_m)C^{-1}\zeta/2$. Hence $\chi'+\xi$ has exactly the
original $\chi$ functional by multiplication. Keep independent odd
sources $\eta^T\lambda+\zeta^T\chi$ and put $u=\lambda+\chi'$.
Integrating $\xi$ gives $H(M)$ and leaves, in addition to the two
unperturbed quadratic terms, the exponent
$$
 \eta^T\lambda+\zeta^T\chi'+\tfrac12 u^T C M u+
 \tfrac12(u^TCM+\zeta^T)(1+K_m M)^{-1}K_m C^{-1}(\zeta-C M u).
                                                                    \tag{2}
$$
Indeed for invertible $K_m$ the shifted quadratic matrix is
$C(K_m^{-1}+M)$. Its Pfaffian ratio squares to $\det(1+K_m M)$
and equals one at $M=0$, giving the displayed branch. Its inverse is
$(1+K_m M)^{-1}K_m C^{-1}$. Replacing $K_m$ by $K_m+\epsilon 1$
in this Gaussian calculation and sending real $\epsilon$ to zero
proves (2) by continuity of the Wick polynomial. The quadratic matrix
in $u$ uses
$M-M(1+K_m M)^{-1}K_m M=M_\sharp$.
This proves (1) and retains the full source transformation.
In particular set $\eta=\zeta=(1-M)^{1/2}\eta_{\rm phys}$ and
multiply by $\exp(\eta_{\rm phys}^TC^{-1}\eta_{\rm phys}/2)$
to recover the physical source for $M+(1-M)^{1/2}D(1-M)^{1/2}$
by the local scalar mass identity (4).

The auxiliary kernels are local on a vanishing physical scale.
For fixed site $y$ conjugate by the weight
$\exp(\alpha\,{\rm dist}(x,y))$ in lattice bonds. Each Wilson shift
changes by at most $e^\alpha-1$ in norm. The fixed-gap contour
resolvents in [critical power §2](critical_power.md) therefore change
by at most $C\alpha$ for small positive $\alpha$, by the inverse
identity and a Neumann series. This gives the same estimate for $D$
and $D^*$. Since $\|D_m^{-1}\|\le1/m$, their massive inverses change
by at most $C\alpha/m^2$ for $\alpha\le c m$.
Consequently $K_m$ obeys this last difference bound. With
$\alpha=c' m^2$ and $c'$ sufficiently small the conjugated $G$ and
$M_\sharp$ have norm at most $2$ and $2dR$ respectively by another
Neumann series. Their $(x,y)$ blocks inherit those bounds times
$\exp(-c' m^2\,{\rm dist}(x,y))$, with $d/m^2\to0$.

## 2. Two finite parts and one field-dependent density

Use $C_{\rm lat}$ of [energy §3](energy.md), $B(0)$ of the
[finite part (1)](../overlap_adjoint_20261205/overlap_logarithmic_finite_part_dec13.md)
and Euler's constant $\gamma$. Keep the quadratic density **inside**
the gauge integral. Define
$$
 \begin{aligned}
 Q_m(f)&=\tfrac{d^2}4\operatorname{Tr}(f^2 K_m^* K_m),\\
 L_m(f)&=\tfrac18\left[\tfrac6{\pi^2}\log(1/m)+C_{\rm lat}\right]
                  \|\nabla f\|_2^2\\
       &\quad+\tfrac12\left[\tfrac6{\pi^2}\log(1/m)+3B(0)
                     -\tfrac3{\pi^2}(\gamma+5/6)\right]\overline{f^4}.
 \end{aligned}
$$
On the [common event](../overlap_adjoint_20261205/overlap_spectral_windows_dec13.md)
simultaneously for these profiles,
$$
 \boxed{\displaystyle
  |\log H(d f)-Q_m(f)+L_m(f)|\le C_R/\log\beta .}                    \tag{3}
$$

Odd traces in the logarithm vanish by chirality. The even traces are
real by adjunction and cyclicity, so $H>0$. The commutator identity
$\|[f,K_m]\|_{\rm HS}^2=2\operatorname{Tr}(f^2K_m^*K_m)
+2\operatorname{Tr}(fK_m fK_m)$ gives
$$
 \log H(d f)=Q_m(f)-\tfrac{d^2}8\|[f,K_m]\|_{\rm HS}^2
          -\tfrac{d^4}8\operatorname{Tr}(fK_m)^4
          +O_R(V(d/m)^6).
$$
The last estimate follows by summing the geometric bound on the trace
in dimension $12V$. From the bond commutator bound of
[energy §2](energy.md), $\|[f,K_m]\|\le C_R d/m^2$ by summing the
Fourier coefficients times $2\pi |n|$. Moving the four $f$'s left
uses six adjacent interchanges, each error containing one commutator,
three $K_m$'s and three profiles. Therefore
$$
 d^4|\operatorname{Tr}[(fK_m)^4-f^4 K_m^4]|\le C_R d/m^5 .
$$

For the quadratic term we need the fieldwise bound before gauge
averaging. The site coisometry $F$ of [critical power (4)](critical_power.md)
gives, for $U_n=e^{2\pi i n\cdot X}$,
$$
 \|[U_n,K_m]F-F[U_n,K_{m,\mathrm f}]\|_{\rm HS}
 \le C (2\pi |n| d)\sqrt V (u_0/m)\sqrt{\log(2/m)} .
$$
Here the free operator acts on copies. As in energy §2 the jump per
bond is at most $2\pi|n|d$, and every differentiated free resolvent
shifts momentum by $2\pi n/N$. Sum by the triangle inequality with
$|f_n|$. The norm of $[f,K_m]F$ equals that of $[f,K_m]$.
The norm of $F[f,K_{m,\mathrm f}]$ equals the one-copy free norm even
for the full sum. Indeed each free block from $y$ to $x$ is the same
spin matrix times the identity on colors and copies. Applying $F(x)$
leaves its squared spin norm times three by $F(x)F(x)^*=1$.
The free norm times $d$ is at most $C_R\sqrt{\log(2/m)}$ by energy
§2. Thus the difference of squared norms times $d^2$ is at most
$C_R(u_0/m)\log(2/m)$ since $d^2\sqrt V=1$. On one free copy
translation invariance makes distinct Fourier terms orthogonal.
The directional integral and cell estimate of energy §§2–3 give
$$
 \left|d^2\|[f,K_m]\|_{\rm HS}^2-
 \left[\tfrac6{\pi^2}\log(1/m)+C_{\rm lat}\right]\|\nabla f\|_2^2\right|
 \le C_R\left[(u_0/m)\log(2/m)+m+d/m^5\right].
$$
The cell error uses $\sum_n |n|^2(1+|n|)|f_n|^2\le R^2$.

For the quartic term put $B=D^*D$ and
$T=(1-B)[B+m^2(1-B)]^{-1}$. On each spectral value $v$ of $B$,
$K_m^*K_m$ has value $v(1-v)/[v+m^2(1-v)]^2$.
Hence $K_m^4=(T-m^2T^2)^2=T^2-2m^2T^3+m^4T^4$ also at $v=0$.
Apply [sharp response (1)](../overlap_adjoint_20261205/overlap_sharp_response_dec13.md)
at displacement zero for $r=2,3,4$. The diagonal block trace norm
estimate and the free constant diagonal give
$$
 \left|\frac{m^{2r-4}}{4V}\operatorname{Tr}(f^4T^r)
       -\overline{f^4}\frac{m^{2r-4}}{4V}
                         \operatorname{Tr}T_{\mathrm f}^r\right|
 \le C_R u_0/m .
$$
The one-copy free value $m^{2r-4}\operatorname{Tr}T_{\mathrm f}^r/(4V)$
for $r=2$ is
$\frac6{\pi^2}\log(1/m)+3B(0)-3\gamma/\pi^2$
up to $O(m^2\log(2/m)+d/m)$ by the finite part §§2–4.
For $r=3,4$ it is
$$
 \frac3{\pi^2}\int_0^\infty \frac{t\,dt}{(1+t)^r}
 + O(m^2\log(2/m)+d/m^5)
 =\frac3{\pi^2}\left[\frac1{r-2}-\frac1{r-1}\right]
 + O(m^2\log(2/m)+d/m^5).
$$
Indeed near zero use $q=|p|^2/4$ with radial measure $q\,dq/\pi^2$
and $v/(1-v)=q+O(q^2)$. Replacing that ratio by $q$ costs at most
$C m^{2r-4}\int_0^c q^3(q+m^2)^{-r-1}\,dq\le C m^2\log(2/m)$.
The smooth exterior and extended radial tail cost $O(m^2)$, the
rescaled integrand has derivative bounded by $C/m^5$, and $t=q/m^2$.
The factor three is $12/4$. Combining the last two powers adds
$(3/\pi^2)(-2\cdot 1/2+1/6)=-5/(2\pi^2)$.
With $d^4=1/V$ and $u_0/m=(\log\beta)^{-2}$ these estimates prove (3).

## 3. Relative error after gauge integration

For $f\ge0$ on the sites and $0\le\theta\le1$, uniformly,
$$
 \boxed{\displaystyle
 \left|\log\frac{\int e^{-\theta Q_m(f)}p(d f)\,d\mu_\beta}
 {\int e^{(1-\theta)Q_m(f)}p_{\rm res}(M_\sharp)\,d\mu_\beta}
       + L_m(f)\right|\le C_R/\log\beta .}                           \tag{4}
$$
The two normalized gauge laws differ in total variation by at most
$C_R/\log\beta$, so this comparison also controls all bounded gauge
spectators. At $\theta=0$ the numerator is the original partition.

By the nonnegative site coefficients of the scalar insertion,
$p(0)\le p(d f)\le p(dR\,1)$ and (1) gives $p_{\rm res}\ge0$.
Everywhere $|\log H|+Q_m(f)\le C_R V(d/m)^2$ by the trace series.
Write $\sigma=1/[\beta(\log\beta)^2]$, $Z_a=\int p(a1)d\mu_\beta$.
The [exceptional estimate §§2–3](../overlap_adjoint_20261205/overlap_weighted_tail_dec16.md)
bounds the complement integral of $p(dR\,1)$ by $e^{-V\sigma}Z_{dR}$
and gives
$$
 \log(Z_{dR}/Z_0)\le C V[(dR)^2+dR/\beta+\beta^{-221/220}]
                 =o(V\sigma).
$$
Both full integrals in (4) are at least
$e^{-C_R V(d/m)^2}Z_0$ by (1). Since $(d/m)^2=o(\sigma)$,
each normalized complement mass is at most $e^{-V\sigma/2}$ eventually.
On the event, the first density is the second times
$\exp[-L_m(f)+O_R(1/\log\beta)]$ pointwise, including common zeros.
Integration and normalization prove (4) and the variation bound.

## 4. A lower bound in the original vacuum units

Suppose in addition $f(x)\ge c>0$ uniformly. On the common event,
$$
 \boxed{\displaystyle p(d f)\ \ge\
 p(0) H(d f)\exp[-C_{R,c}m\sqrt{\log(2/m)}].}                       \tag{5}
$$
In particular for $0\le\theta\le1$ the ratio
$$
 \frac{\int e^{-\theta Q_m(f)}p(d f)\,d\mu_\beta}
      {\int e^{(1-\theta)Q_m(f)}p(0)\,d\mu_\beta}
 \ \ge\ \exp[-L_m(f)-C_{R,c}/\log\beta]                             \tag{6}
$$
uses just the original massless integral in the denominator at $\theta=1$.
Indeed (3) and (5) suffice on the event. The denominator loses at most
a relative $e^{-V\sigma/2}$ on its complement by §3.

Here is a proof of (5). Singular fields satisfy it by positivity.
On invertible fields set
$$
 B_m=B+m^2(1-B),\qquad S=\sqrt B\,B_m^{-1/2},\qquad
 X=m(1-D)[\sqrt{B_m}(\sqrt{B_m}+\sqrt B)]^{-1/2}.
$$
Then $0\le S\le1$, $X$ is a normal contraction,
$X^*X=1-S$ since $(1-D)^*(1-D)=1-B$, and $S K S=K_m$.
Thus with $F=f^{-1}$ denoting scalar multiplication in this section,
$$
 A=\sqrt M K\sqrt M,\qquad A_m=\sqrt M K_m\sqrt M=J^* A J,
 \qquad J=f^{-1/2}S f^{1/2}.
$$
The physical insertion satisfies $p(M)/p(0)=\det(1+A)^{1/2}$
by the scalar identity (1) of
[exterior marks](../overlap_adjoint_20261205/overlap_exterior_marks_dec13.md)
and positivity. Also $H(M)=\det(1+A_m)^{1/2}$. Both $A$ and $A_m$
are skew-adjoint. We estimate how much $J$ can exceed a contraction.

Let $P=\mathbf1_{\{B\ge1/2\}}$, $Y=[X,F]P$. Constants below may
depend on $R,c$. We claim
$$
 \|[X,F]\|=o(m),\qquad \|Y\|\le C d,\qquad
 \|Y\|_{\rm HS}\le C m d\sqrt V .                                    \tag{7}
$$
The last bound uses the common event. For the first, the Fourier
bond bound and $[D,F]=-F[D,f]F$ give
$\|[D,F]\|+\|[B,F]\|\le C d$.
For $T=B,B_m$ use
$\sqrt T=\pi^{-1}\int_0^\infty t^{-1/2}T(T+t)^{-1}dt$.
The commutator inside has norm at most $C\min(1,d/t)$ by the
resolvent identity, so the square root commutators cost at most
$C\sqrt d$. The product $U=\sqrt{B_m}(\sqrt{B_m}+\sqrt B)$
therefore has commutator norm at most $C\sqrt d$. Since $U\ge m^2$,
the inverse square root integral bounds
$\|[U^{-1/2},F]\|\le C\sqrt d\int_0^\infty t^{-1/2}(t+m^2)^{-2}dt
\le C\sqrt d/m^3$. Hence $\|[X,F]\|\le C(d+\sqrt d/m^2)=o(m)$.

For the second bound take a smooth cutoff $\chi$ equal to zero
through $1/8$ and one from $1/4$ on. The multiplier
$\chi(B)U^{-1/2}$ is a smooth function of $B$ with uniformly
bounded derivatives through order three on $[0,1]$. Its commutator
with $F$ costs at most $C d$. Indeed extend the scalar function
smoothly to a fixed larger circle with bounded derivatives, for
example by a smooth cutoff just past one in the same formula.
Its Fourier coefficients decay as $C(1+|j|)^{-3}$ and
$[e^{itB},F]$ costs at most $|t|\|[B,F]\|$ by differentiating
$e^{isB}F e^{i(t-s)B}$ and integrating. Thus
$[X\chi(B),F]$ costs at most $C m d$. The remaining term in $Y$
is $X(1-\chi(B))F P$. Insert a smooth $\rho$ vanishing through
$1/4$ and one from $1/2$ on. This term equals
$X(1-\chi(B))[F,\rho(B)]P$, of norm at most $C d$.

For the third bound take the normal eigenbasis of $D$ and write
$X(z)$ for its multiplier at eigenvalue $z$. For $|z'|\ge1/\sqrt2$,
$$
 |X(z)-X(z')|\le \frac{C m}{m+|z|}\,|z-z'|.
$$
Indeed when $|z|\ge1/2$ the scalar function of $|z|$ multiplying
$1-z$ and its first derivative are bounded by $C m$ there.
Otherwise the two eigenvalues have distance at least $1/\sqrt2-1/2$
and $|X(z)|\le C m/(m+|z|)$. Consequently the squared row norm of
$Y$ at $z$ is bounded by $C m^2 d^2/(m+|z|)^2$ by the row bound on
$[D,F]$. The event count through $t\ge m$ is at most $CVt^4$ by
[all ranks §4](../overlap_adjoint_20261205/overlap_all_rank_inverse_dec13.md).
The first interval through $m$ and doubling intervals thereafter give
$\sum_z (m+|z|)^{-2}\le C V$, counting multiplicities. This proves (7).

Put $W=X^*X$. For any vector $v$,
$$
 \langle v,(F-SFS)v\rangle
 =2\langle Xv,F Xv\rangle+
 2\operatorname{Re}\langle Xv,[X,F]v\rangle
 -\langle Xv,X F X^* Xv\rangle .
$$
Here $X F X^*\le F+o(1)1$ since
$\|[X,\sqrt F]\|=o(1)$ by the same integral with $F\ge1/R$ and
$\sqrt F\, X X^*\sqrt F\le F$.
On $1-P$, $W=1-S\ge m^2/4$ by the formula for $X$. Therefore
$\|[X,F]\,(1-P)v\|\le o(1)\|Xv\|$ by (7). The expression above is
at least $\|Xv\|^2/(2R)-2\|Xv\|\|Yv\|\ge-2R\|Yv\|^2$.
We have proved
$$
 J^*J\le1+E,\qquad E=2R f^{1/2} Y^*Y f^{1/2},\qquad
 \|E\|_{\rm HS}\le C\|Y\|\,\|Y\|_{\rm HS}\le C m d^2\sqrt V .
$$

For $0\le t\le1$ let $R_t=(1+tE)^{-1/2}$,
$A_t'=R_t A_m R_t$ and $E_t=E(1+tE)^{-1}$.
Since $J R_1$ is a contraction each singular value of $A_1'$
is bounded by the corresponding one of $A$. For skew-adjoint
matrices $\log|\det(1+A)|=\frac12\sum_j\log(1+s_j(A)^2)$
with singular values $s_j(A)$. Also
$\partial_t A_t'=-(E_t A_t'+A_t'E_t)/2$, so
$$
 -\partial_t\left[\tfrac12\log|\det(1+A_t')|\right]
 =\tfrac12\operatorname{Tr}\left[
 E_t(A_t')^* A_t'(1+(A_t')^*A_t')^{-1}\right]
 \le \tfrac12\|E\|_{\rm HS}\left(\sum_j s_j(A_m)^4\right)^{1/2}.
$$
The equality uses the Hermitian part of $A_t'(1+A_t')^{-1}$.
Each singular value of $A_m$ is at most $dR$ times the corresponding
one of $K_m$. The latter have fourth powers summing to
$C V\log(2/m)$ or less by the same doubling count with
$|K_m(z)|\le C/(m+|z|)$. The last display is thus bounded by
$C m d^4 V\sqrt{\log(2/m)}=C m\sqrt{\log(2/m)}$.
Integrating proves (5).

The factor (1) is a particular auxiliary split. The remaining integral
and its mass derivatives can still diverge. In particular (3) does not
identify the full physical soft coefficient or bound a transported
cofactor after kernel saturation.

I ran [check_soft.py](check_soft.py) with Python 3.14.3 using
the flags -I -B. The 20 rational Pfaffian tests include 12
noncommuting profiles and two singular undivided readings. All
18 invertible doubled forms passed the full inverse comparison
of the source pairs. Three further rational fixtures check the
weighted contraction and determinant order. These are algebraic
tests independent of the large-cutoff estimates.
Signed by OpenAI Codex GPT-6 /root/response_review under Li Botao.
