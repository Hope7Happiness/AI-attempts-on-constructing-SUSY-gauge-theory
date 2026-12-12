# Compensated chart averages detected by the original massless vacuum

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14. Input main `83eebcf0`. Use $m=1/N$, $V=N^4$, $\beta=3\log N/\pi^2$ and the [same-field compensated weight](compensated_physical_mass.md) $G_3=p_m^3p_{\sqrt3 m}/p_{\sqrt2 m}^3$. Write $r=p_0/G_3\in[0,1]$ for the original massless vacuum fraction. For a small dimensionless resolution $c>0$ there is a partition of the positive gauge support up to Haar-null boundaries into product charts $B$ of one-link diameter at most $Cc/N$. Their radii decrease further near the boundary of the original plaquette collar. Put
$$
 m_B=\frac{\int_B p_0\,d\mu_\beta}{\int_B G_3\,d\mu_\beta},
 \qquad \mathcal B_a=\bigcup_{m_B<a/4} B,\qquad 0<a\le1.
$$
Here $m_B$ is the ratio of the two exact integrals on a chart. The following bounds use the unrestricted original vacuum $Z_0=\int p_0\,d\mu_\beta$:
$$
 \frac1{Z_0}\int_{\mathcal B_a\cap\{r\ge a\}} p_0\,d\mu_\beta
 \le C e^{-a/(C c^2)},\qquad
 \frac1{Z_0}\int_{\mathcal B_a\cap\{r\ge a\}} T_b\,d\mu_\beta
 \le \frac{C_r}{a} e^{-a/(C c^2)} .                                      \tag{1}
$$
On the complementary union of **whole charts**,
$$
 \int_{\mathcal B_a^c} T_b\,d\mu_\beta
 \le \frac{4C_r}{a}\int_{\mathcal B_a^c}p_0\,d\mu_\beta .                 \tag{2}
$$
Here $C_r$ depends on the fixed terminal rank from the cited compensated comparison. The constants are uniform for $0<c\le c_*$ and sufficiently large cutoffs. The charts may have arbitrarily small $m_B$. Equations (1)–(2) leave the explicit undivided source integral on $\mathcal B_a\cap\{r<a\}$ to be controlled in $Z_0$ units, including charged charts.

### True compensated law on every admitted product

Represent $SU(2)$ by unit quaternions. In each of the eight regions where a given signed coordinate has strictly largest absolute value, divide the other three coordinates by this signed chart's positive absolute pivot. The inverse is a signed coordinate permutation of $(1,v)/\sqrt{1+|v|^2}$, $v\in(-1,1)^3$. The closed charts have uniformly bounded derivatives through order two and Haar log Jacobian derivatives through order two: their volume Jacobian is a fixed constant times $(1+|v|^2)^{-2}$. Ties have Haar measure zero. Take the product over all positive links. Divide each product cube into dyadic subcubes, refining all three coordinates of each link simultaneously. For a candidate of half side $l$ use $v=v_B+l y$, $y\in(-1,1)^{12V}$. Accept a cube as soon as $Nl\le c$, all its closed plaquette images have $w>0$, and for each incident-face log collar in group coordinates its supremum gradient and Hessian norms obey
$$
 l\sup|\nabla\log w|\le c,\qquad l^2\sup|\nabla^2\log w|\le c^2 .
$$
Here $w$ is the actual [gauge convolution](gauge_weight.md); the norms can be taken with the fundamental round metric. Each positive field in the chart interior satisfies these conditions at some depth because there are finitely many faces at fixed cutoff and $w$ is smooth positive near each of their values. Stop at the first eligible cube in each branch. This gives the stated countable disjoint partition, excluding only zero gauge weight and Haar-null faces. No selection depends on a fine Dirac eigenvalue. Equivalently one can work on a single suitably shrunken product of fundamental chord balls around any positive field, with radii obeying the same local derivative controls, in scaled logarithm coordinates.

At the three physical masses the inverse bound $\|D_{\sqrt j m}^{-1}\|\le N/\sqrt j$ holds on every admitted field. For a straight direction $h$ in the $y$ coordinates, the Wilson stencil $H$ has $\|H'\|_{\rm HS}\le C l\|h\|_2$ and $\|H''\|_1\le C l^2\|h\|_2^2$. Its hops use one link each and have fixed spin-color rank. On the common Wilson contour the overlap derivatives have the same two bounds: the second derivative inserts either $H''$ or two $H'$ separated by a bounded resolvent. For a tangent confined to one coordinate the first derivative also has trace norm at most $C l$. Using $\log p_{\sqrt j m}=\tfrac12\log|\det D_{\sqrt j m}|$, the two first-derivative resolvent factors in the trace Hessian cost at most $C N^2 l^2\|h\|_2^2$, and the second derivative costs at most $CN l^2\|h\|_2^2$. Each individual coordinate derivative of $\log p_{\sqrt j m}$ costs $CN l$. The integer three-mass combination keeps these orders. This argument does not use vacuum invertibility, delocalization of eigenvectors, or a physical spectral counting bound.

Write the normalized $G_3\,d\mu_\beta$ on a cube as $e^{-W}$ times normalized uniform cube measure, up to its normalization. The collar tests, bounded derivatives of a four-link face map, and bounded number of faces per link give the following bounds also after adding the Wilson log, link Haar Jacobians and $\log G_3$:
$$
 \sup_i|\partial_{y_i} W|\le Cc,\qquad |\nabla^2 W[h,h]|\le C c^2 |h|^2.
$$
For the collar chain rule the additional second derivative of the face map costs $C l^2\sup|\nabla\log w|\le Cc^2$. The Wilson contribution costs $C\beta l$ and $C\beta l^2$, respectively, with $\beta/N$ bounded. Push independent standard Gaussians to uniform intervals by $y_i=2\Phi(x_i)-1$, where $\Phi$ is the one-dimensional normal distribution function. Its first and second derivatives are bounded. The Gaussian pullback has potential $|x|^2/2+W(y(x))$ and Hessian at least $(1-Cc-Cc^2)1\ge1/2$ for fixed sufficiently small $c_*$. The [entropy transfer](gaussian_hard_log_sobolev.md) gives the compensated conditional law on **every** cube a logarithmic Sobolev bound $\operatorname{Ent}_B u^2\le C\mathbb E_B|\nabla_y u|^2$, dimension independent. For the ball version use the bounded radial three-dimensional transport in that proof after scaling each radius to one.

### The vacuum fraction has a dimension-independent square-root gradient

For one fine quartet with common singular value $s\in[0,1]$, its contribution to $\sqrt r$ is
$$
 f(s)=\left[\frac{(1+2v)^3}{(1+v)^3(1+3v)}\right]^{1/2},
 \qquad v=m^2(1-s^2)/s^2,\qquad f(0)=0 .
$$
The half-overlap gives
$1-f^2=v^3(2+3v)/[(1+v)^3(1+3v)]$ and
$d\log(f^2)/dv=-6v^2/[(1+v)(1+2v)(1+3v)]$.
Consequently, for $0<s<1$,
$$
 m^2\frac{|f'(s)|^2}{1-f(s)^2}
 =\frac{36v(1+2v)(m^2+v)^3}{(2+3v)(1+v)^2(1+3v)^2}\le36.                \tag{3}
$$
The inequality follows from $m^2\le1$, $v\le2+3v$ and $1+2v,1+v\le1+3v$. The endpoint derivative at zero is $\sqrt{8/3}/m$, and the derivative at one vanishes.

Each nonzero nonunit singular value occurs in four-complex-dimensional groups by chirality and quaternionic pairing. The complex nullity is divisible by four by the adjoint index divisibility and even chiral kernel dimensions; the unit eigenspace is then a multiple of four by the total dimension. Thus $\sqrt r$ is the product of the $f(s_i)$ across the ordered quartets, including at vacua with exact zeros. Its squared gradient in these ordered singular values is bounded by
$$
 \frac{36}{m^2}\sum_{i\;\mathrm{quartets}}(1-f(s_i)^2)
                   \prod_{j\ne i\;\mathrm{quartets}} f(s_j)^2
 \le \frac{36}{m^2}.
$$
The sum is the probability of exactly one failure for independent Bernoulli trials with success probabilities $f(s_i)^2$. The singular-value Hilbert–Schmidt variation inequality on the full list supplies the factor $1/2$ on passing to one copy per quartet. The overlap derivative bound above now gives the chart Lipschitz estimate $|\nabla_y\sqrt r|\le C Nl\le Cc$, also in the weak sense at coincidences. In particular the conditional variance of $r$ is at most $C c^2 m_B$ by Poincaré and $|\nabla r|^2\le C c^2 r$.

### Change of law even in charts of arbitrarily small vacuum fraction

For $M_q=\mathbb E_B r^q$ under the normalized compensated law, $M_1=m_B$. Only charts with $m_B>0$ enter vacuum probabilities. Applying logarithmic Sobolev to $r^{q/2}$ gives $\operatorname{Ent}_B r^q\le C c^2 q^2 M_{q-1}$ for every integer $q\ge2$. Tilt temporarily by $r^q/M_q$; Jensen's inequality for $r^{-1}$ on the positive locus gives
$$
 M_{q-1}^{q/(q-1)}
 \ge M_q\exp[-\operatorname{Ent}_B(r^q)/((q-1)M_q)] .
$$
Hence
$$
 M_q/M_{q-1}\le M_{q-1}^{1/(q-1)}+C c^2 q^2/(q-1),\qquad
 M_q\le m_B\prod_{j=1}^{q-1}(m_B+C' c^2 j).
$$
For the induction, the geometric mean of the $q-1$ previous factors is at most their arithmetic mean $m_B+C'c^2(q-2)/2$. Since $q^2/(q-1)\le2q$, one fixed $C'\ge4C$ suffices. Dividing the last display at $q=k+1$ by $m_B$ gives a bound on the $k$th moment of $r$ under the **true conditional massless vacuum**, independent of $1/m_B$. When $m_B<a/4$, take $k=\lfloor a/(4C'c^2)\rfloor$. Markov bounds the conditional probability of $r\ge a$ by $2^{-k}$. If $k=0$, enlarge the absolute constant in (1). Summing over the original vacuum probabilities of the selected cubes proves the first estimate of (1). On $r\ge a$ the pointwise bound $T_b\le C_r G_3\le (C_r/a)p_0$ proves its second estimate.

On each remaining cube $\int_B G_3\,d\mu_\beta\le(4/a)\int_B p_0\,d\mu_\beta$, which gives (2) even though individual fields on such cubes may have smaller fractions. Thus the transfer never divides by a charged vacuum or uses a uniform bound on the unrestricted compensated partition function.

For a gauge-invariant form average the indicator of $\mathcal B_a$ over independent site Haar rotations, denoting its value by $b_a(U)\in[0,1]$. All three densities and the odds $r$ are gauge invariant. Fubini therefore gives (1) with weight $b_a$ and (2) with weight $1-b_a$ on their respective full spaces. In particular the unweighted gauge-invariant event $S_{a,c}=\{b_a\le1/2\}$ satisfies
$$
 \frac{1}{Z_0}\int_{S_{a,c}}T_b\,d\mu_\beta\le\frac{8C_r}{a},\qquad
 \frac{1}{Z_0}\int_{S_{a,c}^c\cap\{r\ge a\}}p_0\,d\mu_\beta\le 2C e^{-a/(C c^2)} .
$$
The corresponding terminal integral on $S_{a,c}^c\cap\{r\ge a\}$ in original vacuum units is bounded by $2C_r e^{-a/(C c^2)}/a$ after adjusting constants. This identifies the remaining gauge-invariant event $S_{a,c}^c\cap\{r<a\}$ without any weighting ambiguity.

Signed by OpenAI Codex, independent calculation `phase_review`.
