# A convergent momentum integral for the first overlap pressure correction

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C14 and C18. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **27a1f7ceeaf530c5507ea4d5674a9faf37d64b9c**.
[Original pressure comparison](overlap_quadratic_pressure_dec12.md)
**16ec45c23aa836428c0f20e2c5e948104ce7c4ae**.

## 1. Two momentum grids and both insertions

Keep the full adjoint Majorana integral of [the pressure
comparison, §1](overlap_quadratic_pressure_dec12.md), including
its original collar, $g^2=4/\beta$ and $0\le m\le1$.
We calculate the limit of the displayed free second variation
there. In what follows $p$ ranges over thermal momenta
$2\pi n/N$ with an additional $\pi/N$ in direction four,
$q$ over periodic momenta $2\pi n/N$, and all sums are
modulo $2\pi$ in each direction. The four coordinates of
$n$ run from zero to $N-1$. Write
$\lambda(q)=\sum_{\mu\ \mathrm{axes}}|e^{iq_\mu}-1|^2$.

Use the [Wilson shifts](../overlap_adjoint_20261205/plaquette_low_mode_count.md)
and the [original current generators](../overlap_adjoint_20261205/ward20_current_and_defect.md).
In the plane wave $e^{ip\cdot x}/\sqrt V$ convention the
positive shift acts with $e^{ip_\mu}$. With
$P_\mu^\pm=(1\pm\gamma_\mu)/2$ the free Hermitian Wilson
matrix and the free overlap resolvent are

$$
 \begin{aligned}
 H(p)&=\mathrm{chir}\left[3-\sum_{\mu\ \mathrm{axes}}
              (P_\mu^-e^{ip_\mu}+P_\mu^+e^{-ip_\mu})\right],\\
 A(p)&=\tfrac{1+m}{2}\mathrm{chir}
                 +\tfrac{1-m}{2}\operatorname{sign}H(p),\\
 G(p,t)&=(A(p)-it)^{-1}.
 \end{aligned}                                                       \tag{1}
$$

All three act with the color identity. For a color label
$j=1,2,3$, the link logarithm in the Gaussian of the pressure
proof acts on the adjoint by
$L_j=\operatorname{ad}(-i\sigma_j)=2\operatorname{ad}(T_j)$,
where $\operatorname{ad}(X)Y=[X,Y]$ and $T_j=-i\sigma_j/2$.
In particular $\operatorname{tr}_{\rm color} L_j^2=-8$ for
each $j$: its two nonzero eigenvalues are $2i,-2i$.
We use both vertices of $H$,

$$
 \begin{aligned}
 V_{\mu j}(p',p)&=\mathrm{chir}
                (-P_\mu^-e^{ip_\mu}+P_\mu^+e^{-ip'_\mu}) L_j,\\
 W_{\mu j}(p)&=\mathrm{chir}
                (-P_\mu^-e^{ip_\mu}-P_\mu^+e^{-ip_\mu}) L_j^2 .
 \end{aligned}                                                       \tag{2}
$$

Here $p'=p+q$ and the second line is the same-link
second derivative at opposite input momenta. To check the
phases, the first derivative of the forward transport
at $x$ multiplies the wave at $x+\hat\mu$ by the color
generator times $e^{iq\cdot x}$. The backward derivative
instead gives the negative generator times
$e^{iq\cdot(x-\hat\mu)}$ on the wave at $x-\hat\mu$.
The second derivatives of both exponentials have the
same sign. This proves (2) after the shift coefficients
in (1) have been included. The two insertions in $W$
have the same generator because of the color covariance.

Use $R_p(\zeta)=(\zeta-H(p))^{-1}$. Integrate on a fixed
counterclockwise contour enclosing $[1,7]$ and excluding
$[-7,-1]$, separated from both, which is possible by
[the free Wilson square](../overlap_adjoint_20261205/free_anchor.md).
For one axis and color keep their labels implicit in the
following two matrices, writing $V$ with arguments for
(2) and $V$ without arguments for the volume:

$$
 \begin{aligned}
 B(p',p)&=(1-m)\oint R_{p'} V(p',p) R_p\,\frac{d\zeta}{2\pi i},\\
 M(p,q)&=(1-m)\oint\big[
     R_p W(p)R_p+
     2 R_p V(p,p')R_{p'} V(p',p)R_p
                        \big]\,\frac{d\zeta}{2\pi i}.
 \end{aligned}                                                       \tag{3}
$$

At $t>0$, or at zero on the thermal grid, put

$$
 J_m(p,q,t)=\operatorname{Re}
 \sum_{\substack{\mu\ \mathrm{axes}\\j\ \mathrm{colors}}}
 \operatorname{tr}_{\rm spin,color}\left[
       G(p,t) M(p,q)
      -G(p,t) B(p,p') G(p',t) B(p',p)\right].
$$

Then exactly

$$
 \boxed{a_N(m,t)=\frac1{4V^2}
  \sum_{p\ \mathrm{thermal}}
  \sum_{\substack{q\ \mathrm{periodic}\\q\ne0}}
                  \frac{J_m(p,q,t)}{\lambda(q)}.}                    \tag{4}
$$

Indeed for the Gaussian link field of the pressure proof,
write its inverse Fourier expansion with $1/\sqrt V$ and
Fourier coefficients $\widehat X_{\mu j}(q)$.
The expectation of two coefficients vanishes unless
the second momentum is $-q$ and both labels match.
In that case it is $\lambda(q)^{-1}$ for $q\ne0$ and
zero for $q=0$. The nonzero-mode rule also applies when
$q=-q$ modulo $2\pi$. The sign of $H$ is twice
the Riesz projection minus identity, canceling the $1/2$
of the variable part of (1). Differentiate
$R'=R H'R$ and
$R''=R H''R+2R H'R H'R$ on the single real ray.
Consequently the linear matrix element of $A'$ has
$B(p',p)$ multiplying $\widehat X_{\mu j}(q)/\sqrt V$
summed over labels, and the mean diagonal block of $A''$
is the sum of $M(p,q)/(V\lambda(q))$ over labels and
nonzero $q$. In particular the second summand of $M$
has both orders with the same coefficient after summation
over $q$. For the trace use

$$
 F(t)=\tfrac12\log|\det(A-it)|,\qquad
 \tfrac12 F''(t;\exp(zX))\big|_{z=0}
    =\tfrac14\operatorname{Re}\operatorname{Tr}
                (G A''-G A' G A') .
$$

Here primes in the last identity refer to $z$ throughout.
Taking the expectation and dividing by $V$ gives (4).
Both terms in (3) and the second trace in $J_m$ are
essential. The logarithm is that of one Majorana field.

## 2. Joint integrability at the three possible poles

On the periodic Brillouin cube $[-\pi,\pi]^4$, write $|p|$
for distance from zero with the torus metric. Define the
coefficient

$$
 a(m)=\frac14\int_{[-\pi,\pi]^4}\frac{d^4q}{(2\pi)^4}
             \int_{[-\pi,\pi]^4}\frac{d^4p}{(2\pi)^4}
                     \frac{J_m(p,q,0)}{\lambda(q)} .                \tag{5}
$$

The planes where $p,q$ or $p+q$ vanish have zero measure.
Uniformly for $0\le m,t\le1$,

$$
 \boxed{|a_N(m,t)-a(m)|\le C(t+N^{-1/20}),\qquad
         |a(m)-a(m')|\le C|m-m'|\quad(0\le m'\le1).}                 \tag{6}
$$

In fact all matrices in (2)–(3), their first momentum
derivatives and their mass derivatives are bounded by constants
from the fixed contour. The same holds for $A$.
By [the free thermal bound (2) and its overlap
consequence](thermal_mass_response_dec12.md),

$$
 \|G(p,t)\|\le C/|p|,\qquad
 \|\partial G(p,t)\|\le C/|p|^2
$$

where the derivative can be in $m,t$ or any momentum.
The function $1/\lambda(q)$ and its first derivatives
are bounded by $C/|q|^2$ and $C/|q|^3$, respectively.
The normalized mean of $|p|^{-j}$ for $j=1,2,3$ is bounded
uniformly both on the thermal grid and in the integral,
by summing dyadic shells of measure at most $C s^4$
through radius $s$. This count uses the positive thermal
distance $\pi/N$ below the last shell. The same holds
for $q$ with zero excluded. For each $q$ in (4) the shift
$p\mapsto p+q$ permutes the thermal grid, and for every
$q$ in (5) it preserves the continuum measure. Thus, for
example, Hölder bounds the mean in $p$ of
$|p|^{-2}|p+q|^{-1}$ by the product of the two third
inverse moments to powers $2/3,1/3$. The reversed exponents
have the same bound. This proves absolute convergence and
the uniform integrability needed to integrate first
derivatives in $m$ or $t$ on either domain. In particular
the replacement $t\to0$ costs at most $Ct$, including
at zero mass.

For the grid error put $\delta=N^{-1/20}$. Removing
$|q|\le2\delta$ costs $C\delta^2$ by the preceding uniform
$p$ mean and the dyadic $q$ bound. Removing $|p|\le2\delta$
costs at most $C\delta$ after the $q$ average. Indeed for
the mixed singularity apply Cauchy–Schwarz in $p$ with
$\mathbf1_{\{|p|\le2\delta\}}/|p|$ on one side and
$1/|p+q|$ on the other. The first squared mean is bounded
by $C\delta^2$. For $|p+q|\le2\delta$ exchange the roles
of the two factors, using the same argument for terms
with only one pole by boundedness of the torus diameter.
These bounds hold for both the sums and integrals.

Use linear cutoffs between $\delta$ and $2\delta$ at all
three poles. The cut integrand is Lipschitz with constant
at most $C\delta^{-5}$ by the derivative bounds, including
the cutoff contributions. Comparing each product cell with
its sample, respecting both grids, costs at most
$C N^{-1}\delta^{-5}$. The zero periodic cell can use
sample value zero. Together these estimates prove (6).

## 3. The original pressure at zero and positive mass

Using [the pressure comparison (1)](overlap_quadratic_pressure_dec12.md)
with $t=\beta^{-1/1000}$, we have uniformly on the original
interval of $\beta/\log N$ and for $0\le m\le1$,

$$
 \boxed{\left|\frac{\beta}{V}
      \log\frac{Z_m}{Z_{\rm g} p_{m,\mathrm f}}-a(m)\right|
                   \le C\beta^{-1/100000}.}                          \tag{7}
$$

In particular the pure logarithm in the numerator of this
comparison is that of the **same** unmodified collar.
At $m=1$ both matrices in (3) vanish, exactly as the actual
fermion density is then constant. For $m\to0$, (6) gives
the coefficient $a(0)$ with the additional error $C m$.
No uniform mass derivative of the error in (7) is implied.
Dividing a finite-difference error by an arbitrarily small
mass squared would not control the physical susceptibility.

[Finite checks](check_overlap_pressure_integral_dec12.py)
verify the shifts, signs, Majorana prefactor, both Riesz
variations, Fourier pairing and pole estimates.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
