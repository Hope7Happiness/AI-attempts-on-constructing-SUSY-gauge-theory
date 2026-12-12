# Moving a Wilson insertion through the kinetic convolution

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 with C18 and current interfaces. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **b9c82d1090e4070ee938f74c128929838f6ef85e**.
[Mixed moments](wilson_mixed_moments_dec12.md) **3e8d2073ff18278934a85d0e9449c417afd1ec9a**.

## 1. Estimate in the actual thermal norm

Use §§1,5 of the mixed moments, in particular $8\mid N$,
$4\le\beta=4/g^2\le B_0\log N$, $m\in J\Subset(-1,\infty)$
and $\rho=T^N/Z_1$ on the physical space. Write $L=K^{1/2}$
on the full space, also tensored with any required finite static
indices. Take a product or sum $X$ from §5 there, restricted to
total path length $h\le D\log\beta$ for fixed $D$. Each term
has a bounded number of scaled faces and derivatives. Allow
a bounded number of open spin or color components. We estimate
arbitrary fixed components before any projection on the input.

For every $A>0$ there is a linear replacement $\mathcal P(X)$
by products of the same class, with constants independent of
the cutoff. For every fixed $0<\theta\le1$ and $\theta N\le a\le N$,

$$
 \boxed{\displaystyle
 E=L^{-1} X L-L\mathcal P(X)L^{-1},\qquad
            \|\rho^{a/N} E\|_{N/a}\le C_{A,D,\theta,X}\beta^{-A}.}    \tag{1}
$$

Extend the physical density by zero off the invariant subspace.
The norm is the Schatten norm, i.e. the $\ell^{N/a}$ norm of
singular values. The estimate also applies with a projection
on a static input. Use finite harmonic sums for the two formal
inverses in $E$. Only the product in the norm is claimed to
have a bounded extension. In particular on finite harmonics,

$$
        L B X K = T L\mathcal P(X)+ T E L .                            \tag{2}
$$

Here $B$ is the complete spatial multiplication. Where the
output is projected, use its neutral projection on both sides.
Taking adjoints gives the reverse use of (2) with the thermal
power on the right.

## 2. A polynomial in two sets of Casimirs

For spatial link $e$ write $l_e$ for twice the spin,
$y_e=l_e+1$, $t_e=y_e^2/\beta$. The angular derivatives $d_{e,j}$
are the three scaled left derivatives of the mixed moments.
On the Peter–Weyl summand,

$$
 \frac1\beta-4\sum_{j\ \mathrm{orthonormal\ generators}}d_{e,j}^2
      = t_e\,1,\qquad
 \lambda_{l_e}=2e^{-\beta}I_{y_e}(\beta)/\beta .                      \tag{3}
$$

The first identity uses $4(l_e/2)(l_e/2+1)=l_e(l_e+2)$.
The second is the eigenvalue of the one-link kinetic
convolution, with $I_y$ the modified Bessel function. Use
$t'_e,y'_e,l'_e$ on the output. In each term let $S$ contain
all links of paths, scaled faces and differential factors.
It has at most $C_D\log\beta$ members. A derivative preserves
every label. By the tensor product rule with a fundamental
factor, the possible shifts satisfy

$$
 |l'_e-l_e|\le b_e,\qquad
 \sum_{e\in S\ \mathrm{links}} b_e\le C_D\log\beta ,                  \tag{4}
$$

counting an adjoint hop twice and counting repeats. A scaled
face difference needs at most one fundamental per step. Use
a common list and bounds across a bounded sum if desired.

Let $\lambda$ and $\lambda'$ be the products of the corresponding
multipliers on $S$. In the block from $l$ to $l'$ the desired
polynomial multiplier on $X$ approximates $\lambda/\lambda'$.
Indeed if this polynomial is $p(t',t)$, the multiplier of the
error in (1) is

$$
                 \sqrt{\lambda'/\lambda}
                       \big(\lambda/\lambda'-p(t',t)\big).            \tag{5}
$$

Implement each $t'_e$ by left multiplication in (3), and
$t_e$ by right multiplication. No derivatives are commuted past
$X$ in this prescription.

For $1\le y\le 3\sqrt\beta\log\beta$ and each fixed $r\ge1$
there are polynomials $P_j$ of degree at most $2j$ satisfying

$$
 e^{-\beta} I_y(\beta)
 =\frac{e^{-t/2}}{\sqrt{2\pi\beta}}
 \left(1+\sum_{\substack{1\le j\le r\\\mathrm{series\ orders}}}
       \frac{P_j(t)}{\beta^j}
       + O_r(\beta^{-r-1}(1+\log\beta)^{C_r})\right),\qquad
 t=y^2/\beta .                                                       \tag{6}
$$

To see the relative error, in the Fourier integral of
[the temporal kernels, §2](wilson_temporal_products_dec12.md)
shift to $\phi=x/\sqrt\beta-i y/\beta$, with integer periodicity
canceling the side segments. Put $w=x-i y/\sqrt\beta$. On
$|x|\le(\log\beta)^2$ the exponent is

$$
 \beta(\cos\phi-1)-iy\phi
  =-\tfrac12(x^2+t)
   +\sum_{\substack{1\le j\le r\\\mathrm{cosine\ orders}}}
      \frac{(-1)^{j+1}w^{2j+2}}{(2j+2)!\,\beta^j}
   +O_r\big(\beta^{-r-1}(1+|w|)^{2r+4}\big).
$$

On the whole integration interval $|x|\le\pi\sqrt\beta$ its
real part plus $t/2$ is at most
$C(\log\beta)^4/\beta-2x^2/\pi^2$, by the hyperbolic cosine
expansion at $y/\beta$. Thus discarding the two outer parts
costs less than any inverse power after removing $e^{-t/2}$.
Expand the remaining exponential through order $r$ in
$\beta^{-1}$. Its exponent correction is bounded by
$C(1+\log\beta)^8/\beta$ on the inner interval. The coefficient
at order $j$ has degree at most $4j$ in $w$ and only even powers.
Integration against the unit Gaussian on the real line gives
$P_j(t)$ since all odd $x$ moments vanish. These replacements
give the error in (6). For example $P_1(t)=(t^2-6t+3)/24$.

Take first $\max_{e\in S} l'_e\le\sqrt\beta\log\beta$. By (4)
both sides satisfy the range of (6) for large $\beta$. Form
the polynomial

$$
 \begin{aligned}
 p(t',t)={}&
  \left(\sum_{\substack{0\le k\le 2r+1\\\mathrm{exponential\ orders}}}
            \frac{\Delta^k}{k!}\right)
  \left[
    \prod_{e\in S\ \mathrm{links}}
       \frac{1+\sum_{1\le j\le r\ \mathrm{orders}}P_j(t_e)z^j}
            {1+\sum_{1\le j\le r\ \mathrm{orders}}P_j(t'_e)z^j}
  \right]_{\le r,\ z=1/\beta},\\
 \Delta={}&\tfrac12\sum_{e\in S\ \mathrm{links}}(t'_e-t_e).
 \end{aligned}                                                       \tag{7}
$$

The bracket truncates the formal Taylor series at **total**
order $r$ before evaluation. An identical input and output
variable cancels, so adding an untouched link has no effect.
Each term marks only a bounded number of links depending on
$r$. The total number of choices after expanding (3) and (7)
is polynomial in $1+|S|$ for fixed $r$. With a termwise list
of size $O(1+h)$ the resulting differential sums retain the
length decay of the mixed moments. Even a common list is
unnecessary for linearity: on the union of two lists the
additional Casimir differences vanish on the corresponding
unchanged blocks.

On this band $|\Delta|\le C_D(1+\log\beta)^2/\sqrt\beta$,
so (5) is at most $C_{r,D}\beta^{-r-1}(1+\log\beta)^{C_r'}$.
Indeed each bracket factor in (6) is within
$C_r(1+\log\beta)^{C_r}/\beta$ of one, and the same is true
of its reciprocal. Multiplying at most $C_D\log\beta$ factors
leaves the product bounded above and away from zero. The
sum of the one-factor remainder bounds gains just this number
of factors times a bounded multiplier. For the formal product
one can take a circle $|z|=c_{r,D}(1+\log\beta)^{-b_r}$ with
$b_r$ large enough that the changes of the numerator and
denominator in each quotient are at most $1/(4(1+|S|))$.
The product is uniformly bounded there, so its Taylor tail at
$1/\beta$ satisfies the same type of estimate by the geometric
series. The exponential truncation error is $O_r(|\Delta|^{2r+2})$.
This also proves $\sqrt{\lambda'/\lambda}\le C$ on this band.

## 3. The two norm estimates

Consider one path term before summing coefficients. By (4)
each block row and column has at most
$\prod_{e\in S}(2b_e+1)\le 3^{\sum_e b_e}\le\beta^{c_D}$
entries, with the sum over the active links. In this count
an entry is a whole harmonic block including all multiplicities.
With $u=\max_{e\in S} l'_e$ its norm for $X$ is at most
$C_D\beta^b(1+u/\sqrt\beta)^b$ for some fixed $b$ independent
of $r$. Each scaled face costs at most $2\sqrt\beta$. Each
derivative acts on labels differing by at most the total degree
from the output, even at an intermediate factor. All path
rotations have norm one. Equivalently move derivatives to the
right as in §5 of the mixed moments. Empty lists need no
replacement.

Apply the block Schur bound (the geometric mean of the maximum
row and column sums of block norms). On the low output band
the resulting error operator has norm bounded by

$$
             C_{r,D}\beta^{b+c_D-r-1}(1+\log\beta)^{C_{r,D}'} .
$$

Choose $r$ sufficiently large *after* $D,b,A$. Left multiplication
by $\rho^{a/N}$ costs one in its $N/a$ norm.

On the remaining shell $u>\sqrt\beta\log\beta$ write $Q_u$
for the output projection at that maximum. The [adjacent
Bessel ratios](../wilson_physical_flux_current/screening.md)
satisfy $1\le I_y/I_{y+1}\le 1+2(y+1)/\beta$.
Consequently the square roots of either multiplier ratio in (5)
cost at most $(1+C_D(u+1+\log\beta)/\beta)^{C_D\log\beta}$
by (4). Using (7) as a polynomial, the preceding block bound gives

$$
 \|Q_u E\|\le
 C\beta^{c}(1+u/\sqrt\beta)^c
                      (1+u/\beta)^{c_D'\log\beta}.                   \tag{8}
$$

Here powers and constants can depend on the fixed choices,
including $r$. This estimate alone need not decay.

For any projection $Q$ commuting with the Gauss projector,
put $s=a/N$. If $s\le1/2$, Jensen's inequality in an eigenbasis
of the compression gives

$$
 \|\rho^s Q\|_{1/s}^{1/s}
 =\operatorname{Tr}(Q\rho^{2s} Q)^{1/(2s)}
 \le\operatorname{Tr}\rho Q .
$$

If $s\ge1/2$, remove $\rho^{s-1/2}$ by Hölder and use
$\|\rho^{1/2}Q\|_2^2=\operatorname{Tr}\rho Q$. Hence

$$
   \|\rho^s Q_u\|_{1/s}\le(\operatorname{Tr}\rho Q_u)^{\min(s,1/2)}
   \le C(1+|S|)e^{-c_\theta u\log(1+u/\beta)} .                      \tag{9}
$$

The last inequality is the union bound and the [physical
exponential moment (2)](wilson_thermal_tails_dec12.md), with
no assertion about the input sector. When $u>\sqrt\beta\log\beta$
and $\beta$ is large, the last factor of (8) is absorbed by
half the exponent of (9). Up to $u=\beta$ the remaining decay
is at least Gaussian in $u/\sqrt\beta$, starting at $\log\beta$.
Beyond $\beta$ it is at least exponential in $u$. Thus the
sum of (8) times (9) is $O_{A,D,\theta,X}(\beta^{-A})$ for
every $A$. On compact $\beta$ intervals use (8)–(9) at large
$u$ and the finitely many remaining labels directly.

This proves absolute Schatten convergence for the rows at
high output and proves (1) for each path with uniform constants.
Sum with the original absolute coefficients, keeping (9)
on the individual lists before summation. This never counts
the union of all walked links as one active set. Since both
$L$ and $K$ are smoothing at fixed volume, (2) with the
thermal power and remaining bounded slice factors follows by
finite harmonic restriction and convergence. In that passage
$L\mathcal P(X)$ extends boundedly at fixed cutoff by taking
adjoints and using smoothing. The estimate concerns a positive
fraction of a neutral thermal period on the indicated side only.
