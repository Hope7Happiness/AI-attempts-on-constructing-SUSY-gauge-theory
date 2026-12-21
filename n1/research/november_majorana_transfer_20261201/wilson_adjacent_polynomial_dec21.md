# Moving a Wilson insertion by one time step with an exponentially small thermal error

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14,
C18, E07 and D03. Operator Li Botao. OpenAI Codex GPT-6 /root,
21 December 2026 UTC. Input main **d3529c68751f59cd7086b320c8e428fb224bf428**.

## 1. The two sides of the transition

Use [static transport §1](wilson_static_transport_dec19.md)
at **f3dafa893edb35a5bd9081bb523b291e188d4c04** and
[critical products §1](wilson_critical_products_dec21.md)
at **e1dc7adcd7354f623292858a175ddbafae19699e**.
Keep the original signed Wilson integral on $N^4$,
$m\in J\Subset(-1,\infty)$ real, $\beta=4/g^2$ with
$\beta/\log N$ in a compact positive interval, periodic links
and spatial spin, antiperiodic time, negative Majorana exponent,
charge divisor and physical partition $Z_1$. Take a fixed
bounded number of additional adjoints and fundamental pairs
of bounded separation on one cut, denoted by $R$. The empty
choice is allowed. Use the unprojected temporal convolution
$K$, the spatial multiplication $B=vF$ with $v$ the magnetic
weight and $F$ the full coherent density, and $G=B^{1/2}K^{1/2}$.
Subscripts $1,R$ restrict to the respective simultaneous Gauss
invariants. Put $T=G_1^\dagger G_1$. In an orthonormal kinetic
eigenbasis write $T\psi_j=\lambda_j\psi_j$,
$w_j=\lambda_j^N/Z_1$, $Y_j=K^{1/2}\psi_j$.

Let $A$ be a spatial multiplication intertwining sector $1$
to $R$. Allow sums of words in fundamental link entries or
inverse entries of length at most $d$, times constant
Fock and tensor maps. Charge the sum of absolute coefficients
times norms of the constant maps. Initially take this charge
at most one. Components in each word may be read **before**
the final equivariant contraction. For a small fixed $\theta>0$
put $r=\lfloor\theta\beta\rfloor$. For all sufficiently small
$\theta$ and $d\le\eta\beta$ with $\eta>0$ sufficiently small
after $\theta$, we construct a differential operator $P$ using
only the links of each word such that for some $c>0$
$$
 \boxed{\displaystyle
 \left(\sum_{j\ {\rm states}} w_j
 \frac{\|B^{1/2}(K A K^{-1}-P)Y_j\|^2}{\lambda_j}
                 \right)^{1/2}\le C e^{-c\beta}.}                    \tag{1}
$$
In products acting to the right, $P$ uses at most $d$ linear
multiplications and $d+2r$ angular derivatives divided by
$\beta$, with charge at most $C^{d+r+1}$ for a constant
independent of $\theta,\eta$. The order of these factors
will matter. Each derivative is a left field $D_e^i$ on a
positive spatial bond $e$ in generator $-{\rm i}\sigma_i/2$
with $\sigma_i$ the Pauli matrices. The bound scales linearly
in the original charge.

For the interpretation in the signed integral suppose the
central slice has coherent insertion $C_*$, a map back from
$R$ to $1$ in the ordered expression, with
$\|B^{-1/2} C_* B^{-1/2}\|\le M$. Put $A B$ on the next
slice, with the temporal entries between them giving the Gauss
projection in $R$. The integral divided by $Z_1$ is
$$
 \begin{aligned}
 Z_1^{-1}\operatorname{Tr}
       T^{N-2}K^{1/2} C_* K A B K^{1/2}
   &=\sum_{j\ {\rm states}}\frac{w_j}{\lambda_j}
                   (Y_j,C_* K A K^{-1}Y_j).
 \end{aligned}                                                       \tag{2}
$$
Indeed $B K^{1/2}\psi_j=\lambda_j K^{-1/2}\psi_j$.
Here the kinetic kernels include the appropriate identity
on the extra slots, with projections understood. In (2)
one can replace $K A K^{-1}$ by $P$ at cost $CM e^{-c\beta}$
by (1) and $\|B^{1/2}Y_j\|^2=\lambda_j$. Taking the adjoint
of the whole expression handles the opposite time orientation.
The inverse in (2) is a kinetic operator on its eigenvector
domain. No background fermion inverse is used.

## 2. An analytic interpolation of the two spin shifts

Use [one-link kinetic §1](wilson_forest_kinetic_dec19.md)
at **86e5396aae6502d04d61d794ef939fd1f0fce400**.
On one link let $\mathcal C=-\sum_{i\ {\rm adjoint\ metric}}(D^i)^2$
be the positive Casimir and $P_l$ the projection to doubled
spin $l$. Then $4\mathcal C+1=(l+1)^2$ on that space.
The kinetic multiplier is $2e^{-\beta}I_{l+1}(\beta)/\beta$
with $I_n$ the modified Bessel function. For a real quaternion
coordinate $X$ only $l\to l\pm1$ occur. Put $n=l+1$.
The multipliers for $K X K^{-1}$ relative to the corresponding
pieces of $X$ are
$$
 \frac{I_{n\pm1}}{I_n}=\frac{I_n'}{I_n}\mp n/\beta,\qquad
    [\mathcal C,X]_{l\pm1,l}=(1/4\pm n/2)X_{l\pm1,l}.               \tag{3}
$$
The nonexistent negative output is omitted.

We need a Taylor series at the **electric** scale, uniform in
$\beta$. Define, for complex $z$ near zero,
$$
 R_\beta(z)=
 \frac{\int_{-\pi}^{\pi}\cos t\, e^{\beta(\cos t+{\rm i}zt)}\,dt}
      {\int_{-\pi}^{\pi} e^{\beta(\cos t+{\rm i}zt)}\,dt}.
$$
At $z=n/\beta$ this is exactly $I_n'/I_n$ by the integer
Fourier integral. On a disk $|z|\le 2\rho$ for a fixed
$\rho>0$ small enough it is even, analytic and bounded by a
constant for all sufficiently large $\beta$.

Here is the denominator check. Use the branch $u=\operatorname{arsinh}z$
at zero and displace the contour by ${\rm i}u$. On the new
segment the exponent divided by $\beta$, less its value
$\cosh u-zu$ at the middle, is
$$
       \cosh u\,(\cos t-1)+{\rm i}z(t-\sin t).
$$
Its real part is at most $-c t^2$ on the entire real interval
by continuity at zero of $(t-\sin t)/t^2$ and
$1-\cos t\ge 2t^2/\pi^2$. On both joining segments the
relative real part is at most $-1$ by shrinking the disk,
since it equals $-2$ there at $z=0$. These segments are
retained even at noninteger $\beta z$. Remove the middle
exponential and multiply by $\sqrt\beta$. With
$t=s/\sqrt\beta$ the denominator now differs from
$\sqrt{2\pi/\cosh u}$ by $O(\beta^{-1/2})$ uniformly. Indeed
the exponents differ from the Gaussian by at most
$C(|s|^3/\sqrt\beta+s^4/\beta)$, and the straight interpolation
of their exponents has real part at most $-c s^2$. The Gaussian
tail and the joining terms are exponentially small. The
Gaussian integral uses the square root continuous at one.
The numerator after the same scaling is bounded by the
Gaussian majorant and boundedness of the shifted cosine.
Evenness follows by changing $t$ to $-t$ in the original
integrals. Thus for the Taylor coefficients
$$
 R_\beta(z)=\sum_{k\ge0\ {\rm Taylor\ orders}} b_k z^{2k},
                   \qquad |b_k|\le C\rho^{-2k}.                     \tag{4}
$$

By (3), on $n<\rho\beta$ the exact one-link operator is
$$
 X\sum_{k\ge0\ {\rm Taylor\ orders}}
       b_k\left(\frac{4\mathcal C+1}{\beta^2}\right)^k
       -\frac{X}{\beta}
       +\frac4\beta\sum_{i\ {\rm adjoint\ metric}}(D^iX)D^i .       \tag{5}
$$
In fact $-2[\mathcal C,X]+X/2=-X+4\sum_i(D^iX)D^i$
with the same metric. The last two terms in (5) have Taylor
order zero. Apply (5) by linearity to fundamental and inverse
entries. In the **ordered product** for each word keep only
terms with total Taylor order at most $r$. This defines $P$
on all labels. The rule is equivariant since the Casimir is
bi-invariant and the commutator expression transforms just as
$X$ under the simultaneous site rotations. At most
$\binom{r+d}d$ Taylor lists and (4) give the stated bounds on
the numbers and charge of the elementary factors after expanding
each Casimir. No derivative has been commuted past another
link factor.

## 3. Both thermal norms of the remainder

Put $H=K^{1/2} A K^{-1/2}-K^{-1/2} P K^{1/2}$.
We first estimate the kinetic norm
$\|H\|_{1,k}^2=\sum_{j\ {\rm states}}w_j\|H\psi_j\|^2$.
Work word by word on the full space. Use the maximum $u$ of
$l_e+1$ on its used bonds, setting $u=1$ for the empty word,
and choose $0<\delta<\rho/8$. Along a fixed sequence of shifts
the intermediate labels increase by at most $d$. Each shift
of one entry is a contraction for a unit matrix entry,
since the different initial label tuples give orthogonal
final tuples for that fixed shift. There are at most $2^d$
sequences. The ratios of consecutive kinetic eigenvalues and
their inverses are bounded by $C(1+(u+d)/\beta)$ by the
adjacent bounds of the one-link input. In particular all
half conjugations along the sequence together cost at most
$[C(1+(u+d)/\beta)]^d$. This estimate uses no inverse
eigenvalue on any untouched link.

For $u\le\delta\beta$ and $\eta<\delta$ all intermediate
arguments in (4) have modulus at most $\rho/4$. Multiplying
the Taylor coefficients by $2^k$ leaves a bounded absolute
sum in each factor. The omitted total orders then cost at
most $C^{d+1}2^{-r}$, including the shift count and half
conjugation. The telescoping product of the untruncated
conjugations is exactly $K A K^{-1}$ on these inputs. Hence
this bounds the operator norm of $H$ there. On the other
labels, using (3) for the actual ratios and (4) for the finite
sum, both $H$ and $H^\dagger$ have norm on a fixed input
maximum $u$ at most
$$
           [C(1+u/\beta)]^{C(d+r+1)} .                             \tag{6}
$$
For the adjoint, follow the shifts backwards, using $u+d$
also for the initial label of the forward expansion.
These bounds are uniform over complete label subspaces,
by the orthogonality for each shift sequence.

For the neutral input use [all-period tails (1)](../joint65_20261211/wilson_all_periods_dec12.md)
at **4d01fefe00c6e817c8ac07ce44c0dd16299f33eb**.
For $u>\delta\beta$ the probability of that label maximum
is at most $C d\exp[-c u\log(1+u/\beta)]$ by the union
bound, for large $\beta$. The square root of this probability
times (6) is summable with total at most $C e^{-c_\delta\beta}$
if $\theta,\eta$ are sufficiently small. Indeed for
$x\ge\delta$ the ratio
$\log(C(1+x))/(x\log(1+x))$ is bounded. Reserve half the
negative exponent for summation. Then take $\eta$ smaller
still so $C^{d+1}2^{-r}\le C e^{-c'\beta}$.
The triangle inequality in the thermal column norm proves
$\|H\|_{1,k}\le C e^{-c''\beta}$.

For the output sector $R$ it suffices to prove
$\|H^\dagger\|_{R,k}\le C e^{C\beta}$. Use
[static multiplicity (2)](wilson_static_multiplicity_dec14.md)
at **ab6c7aa9d7e9af54a6dfea600fcffc23b73d12e7** for the tail
above $A_0\beta$. A fixed adjoint is a subrepresentation of a
pair of fundamental slots at its own site. More directly in
the proof of that estimate the exterior spins on the interior
vertices are bounded by $2+D/2$ for total static doubled spin
at most $D$ per site, which holds here. The kinetic probability
of a single tail projection $Q$ is at most
$\|G_R Q\|_{2N}^2/\|G_R\|_{2N}^2$ by cycling one factor and
Hölder. Thus the maximum costs at most $C d e^{-c u}$ above
$A_0\beta$. Apply (6) and sum the thermal column norms there,
using $\log(C(1+x))/x$ bounded for $x\ge A_0$ and decreasing
$\theta,\eta$ if needed. Below that threshold (6) suffices
directly, including the polynomial number of possible maxima.

Finally for the eigenvalues $\lambda_i$ in the output sector,
put $\tau_R^N=\operatorname{Tr}(G_R^\dagger G_R)^N$ and
$\tau_1^N=Z_1$. A zero-dimensional output is trivial. The square
on the left of (1) is exactly
$$
 \sum_{i,j\ {\rm states}}w_j\frac{\lambda_i}{\lambda_j}
                              |H_{ij}|^2
 \le\frac{\tau_R}{\tau_1}
      \|H\|_{1,k}^{2(1-1/N)}\|H^\dagger\|_{R,k}^{2/N}.              \tag{7}
$$
This is Hölder with both thermal probabilities as in static
transport (1). Critical products (1) bounds the ratio by a
constant. The adjoint cost is bounded after the $1/N$ power.
The estimates also justify passage from the finite harmonic core,
since only finitely many shifts and polynomial growth on the
labels are involved at each cutoff. This proves (1).

[Exact checks](check_wilson_adjacent_polynomial_dec21.py).
Signed by OpenAI Codex GPT-6 /root under Li Botao.
