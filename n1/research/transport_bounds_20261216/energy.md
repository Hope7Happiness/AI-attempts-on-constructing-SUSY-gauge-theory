# An explicit local energy and a positive remainder for all two-point profiles

Li Botao (李博滔), operator. OpenAI Codex GPT-6 /root.
[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, C14 at D02. Input main
26b129885a391399e506eb9781f6badb5f4d6e26. 16 December 2026.

Use the two-line measure $\mu_N$ of [the directional result](directional.md).
It is positive, sums both ordered assignments and includes all singular
fields with the original undivided readings. Keep the thermal adjoint
half overlap, original link collar and positive Majorana exponent,
periodic space and gauge, $N=32b$, $b=3^i\ge3$, $x_b=2/(b+1)$,
$V=N^4$ and $\beta/\log N$ in a fixed positive compact interval.
For a scalar complex profile on the sites use its unique finite Fourier sum
$$
 f(X)=\sum_{n\in\{-N/2,\ldots,N/2-1\}^4} f_n e^{2\pi i n\cdot X},
 \qquad f_n=V^{-1}\sum_X f(X)e^{-2\pi i n\cdot X}.
$$
Use this polynomial for all continuum norms below, in particular
$\|\nabla f\|_2^2=\sum_n(2\pi|n|)^2|f_n|^2$ and
$\|\Delta f\|_2^2=\sum_n(2\pi|n|)^4|f_n|^2$.
This requires no point evaluation of a continuum Sobolev equivalence class.

## 1. Exact split and the finite part of the screened contribution

Use $u_0=\sqrt{\log\beta/\beta}$, now $m=u_0(\log\beta)^2$
for all large cutoffs, and the **skew** $K_m$ of
[critical power §1](critical_power.md). Put
$$
 \mathcal E_m(f)=\frac{x_b^2}{2}E_0\|[f,K_m]\|_{\rm HS}^2,\qquad
 \mathcal R_m(f)=\mu_N(|f(X_1)-f(X_2)|^2)-\mathcal E_m(f)
$$
where $f$ in a commutator denotes multiplication and $E_0$ is the
original vacuum expectation. Then $\mathcal R_m$ is a positive
semidefinite quadratic form. With the lattice constant $C_{\rm lat}$
specified in §3 and a numerical cutoff-independent bound $C$
depending only on the fixed regime,
$$
 \boxed{\displaystyle
 \left|\mathcal E_m(f)
 -2048\left[\frac6{\pi^2}\log(1/m)+C_{\rm lat}\right]
        \|\nabla f\|_2^2\right|
 \le \frac C{\log\beta}\|\Delta f\|_2^2 .}                          \tag{1}
$$
In particular the subtracted logarithm is
$\tfrac12\log\beta-\tfrac52\log\log\beta$ at this mass.
The split is auxiliary. The finite term in (1) refers only to the
displayed screened contribution.

For the positivity, on the support of $E_0$ diagonalize
$K=D^{-1}-1$ with eigenvalues $i\lambda_a$. The nonsingular part
of $\mathcal R_m$ is exactly
$$
 \frac{x_b^2}{2}E_0\sum_{a,c}|f_{ac}|^2
 \left[(\lambda_a-\lambda_c)^2-
   \left(\frac{\lambda_a}{1+m^2\lambda_a^2}
        -\frac{\lambda_c}{1+m^2\lambda_c^2}\right)^2\right].
$$
Indeed the two opposite assignments give half the full complex
Hilbert–Schmidt norm squared and equal chirality contributes zero
there. Each bracket is nonnegative by the absolute derivative bound
of the displayed scalar transform. The remaining part of
$\mathcal R_m$ is precisely the singular-field portion of the
original position integral, also nonnegative. This comparison holds
for quadratic forms. It does not order the two site densities pointwise.

## 2. Uniform control of each character

Gauge translation invariance and the unitary thermal seam translations
make $\mathcal E_m$ translation invariant. The translated scalar
multiplication acquires no seam sign. Averaging its polarization
over translations therefore kills unequal Fourier indices. It suffices
to prove (1) for a single character $U=e^{2\pi i n\cdot X}$.
The constant character costs zero. Otherwise put
$\delta=2\pi|n|/N$ and $e=n/|n|$.

In [critical power §2, (3)–(4)](critical_power.md) replace the
axis difference by $[U,\cdot]/\delta$. Every single bond costs
at most one and the free resolvent difference shifts a momentum
by $2\pi n/N$ with the same uniform bound. These are the only uses
of the frequency in the operator comparison. Consequently the
difference of the physical and one-copy free values of
$\|[U,K_m]\|_{\rm HS}/(\delta\sqrt V)$ is bounded on the common
event by $C(u_0/m)\sqrt{\log(2/m)}$. The free value is at most
$C\sqrt{\log(2/m)}$ uniformly even for large shifts. Indeed the
fundamental theorem of calculus on the shift segment and Jensen
bound its square by the average over the segment of the grid
mean squared directional derivative. On any translated grid this is
bounded by the integral plus $C/(Nm^5)$ by the derivative bounds
of critical power §3. The integral is bounded in §3 below.
The physical value everywhere is at most $C/m^2$ by the global
commutator bound on $D$ and two massive inverses. The complement
probability is at most $\exp[-V/(\beta\log^2\beta)]$ by
[spectral windows §1](../overlap_adjoint_20261205/overlap_spectral_windows_dec13.md).
Thus the expected **squared** normalized norm differs from the
free squared norm by at most
$$
 C (u_0/m)\log(2/m)+C m^{-4}\exp[-V/(\beta\log^2\beta)]
 \le C'/\log\beta .
$$

For the free symbol in [critical power §3](critical_power.md) write
$G_m(p)$ for the four-spin multiplier there, tensored with one
three-color identity. Its first two derivatives are bounded by
$C/m^2,C/m^3$. Thus the squared difference quotient differs from the
squared directional derivative by at most $C\delta/m^5$, regardless
of the size of $\delta$. The squared free norm differs from
$$
 I_m=\int_{[-\pi,\pi]^4}
       \|\partial_{p_1}G_m(p)\|_{\rm HS}^2\,\frac{d^4p}{(2\pi)^4}
$$
by at most $C(1+|n|)/(Nm^5)$, including cell quadrature.
Indeed the integrated derivative tensor is scalar by coordinate
permutations and reflections of the spin trace, so every unit
direction gives $I_m$. The prefactor restoring $\mathcal E_m(U)$
is $(Nx_b)^2(2\pi|n|)^2/2$, with $(Nx_b)^2/2=2048+O(1/N)$.
Since $N m^5/\log\beta$ tends to infinity and $|n|\ge1$, the
resulting error is at most $C(2\pi|n|)^4/\log\beta$ once the
estimate on $I_m$ below is used. Summing gives (1).

## 3. The lattice integral

With $r=|p|$ define the absolutely convergent constant
$$
 C_{\rm lat}
 =\int_{[-\pi,\pi]^4}
  \left[\|\partial_{p_1}G_0(p)\|_{\rm HS}^2-
        \frac{48}{r^4}\mathbf1_{\{r<1\}}\right]\frac{d^4p}{(2\pi)^4}
       -\frac6{\pi^2}\left(\log 2+\frac23\right).
$$
In the unit ball subtract the squared first derivative of
$-2i\gamma\cdot p/(r^2+4m^2)$ with the same three colors.
The derivative of the difference from $G_m$ is bounded by
[critical power §3](critical_power.md), so after subtracting the
**squares** the absolute integrand is bounded by $C/r^2$.
At mass zero the reflected unit vector gives exactly $48/r^4$.
The subtracted integral differs from its massless value by at most
$C m$. Indeed for $m\le r\le1$, each multiplier derivative has size
at most $C/r^2$ and its derivative in the squared mass costs at
most $C/r^4$ by the explicit denominator
$v+m^2(1-v)$, $v\ge c r^2$, $|\partial v|\le Cr$.
Thus the difference of squares for each multiplier costs at most
$C m^2/r^6$. Split the integral at
$r=\sqrt m$. The inner cost is $C m$, and the exterior up to one
costs $C m^2\int_{\sqrt m}^1 r^{-3}\,dr\le C m$.
Outside the ball smoothness gives $C m^2$.
This $O(m)$ estimate suffices for (1).

For the subtracted radial term use $s=r^2+4m^2$. The average
of $p_1^2$ on the sphere is $r^2/4$, giving the integral
$$
 \frac6{\pi^2}\int_0^1
 r^3(1/s^2-r^2/s^3+r^4/s^4)\,dr.
$$
With $a=4m^2$ its primitive before the external factor is
$$
 \tfrac12[\log s+2a/s-a^2/s^2+a^3/(3s^3)].
$$
The value at $s=1+a$ is $O(a)$, and at $s=a$ it is
$\log(2m)+2/3$. Hence
$I_m=(6/\pi^2)\log(1/m)+C_{\rm lat}+O(m)$.
Since $m\log\beta$ tends to zero this proves the required error.

The unresolved observable after this explicit subtraction is
$\mathcal R_m(f)$. Its positivity permits a further divergence.
There is no assertion that this removes the complete local
contact, that the remainder is confined to a sharp spectral
interval, or that a physical soft coefficient is identified.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
