# A sharp Euclidean criterion for positive averages of localized charges

Li Botao (李博滔), human operator. OpenAI Codex GPT-6 `/root/scope`,
16 December 2026. [Wilson #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270)
and [adjoint overlap #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
F02 and F10, with consequences conditional on the local inputs to F03–F09.
Input [#597](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/597)
`8f2aedb329ce6c829ef812f7db3e3de8fb8064ac` on main
`26b129885a391399e506eb9781f6badb5f4d6e26`.

The [single-radius theorem](../joint65_20261211/physical_1212/charges/README.md)
requires $t^6 C_\xi(t)\to0$ for its strong vacuum limit. There is another
class of compact smearings for which even $t^6 C_\xi(t)\le K(1+\log t)$
for $t\ge1$ suffices. We characterize that class by an exact test on
separated Euclidean data. The weights are common to all four polarizations,
all local words and all profiles. At fixed Wilson spacing this test holds
as an equivalence on the actual signed transfer representation, with no
conservation hypothesis. Its interacting critical value is open.

## 1. Data and statement

Use (2) of [the continuum theorem](../joint65_20261211/physical_1212/charges/README.md)
with its real-time continuation, polarizations, conjugation and units.
The spatial test is $\chi(x/b)$ and the time test is $b^{-1}h(t/b)$.
Both profiles are real, smooth, compactly supported, $\int h=1$,
$\operatorname{supp}h\subset[-a,a]$, $\chi=1$ for $|x|\le c$, $c>a$.
Here $a$ is a profile parameter only in this continuum convention.
At positive Wilson spacing $a$ use instead the original
[Wilson operators (1)](../joint65_20261211/wilson_1212/README.md)
with $R=ab$ and $h_R=R^{-1}h(\cdot/R)$. Allow the same profile choices
in the dimensionless variables. Keep the $1/(g\sqrt a)$ factor, all
centered electric leaves, the full gauge integration, the selected
infinite-volume representation and the mass and coupling domain of
[the Wilson vacuum test](../joint65_20261211/charges_1212/wilson_infrared.md).

Use the following common notation only for the spectral calculation.
The four-vector $k=(e,p)$ gives the frequency pairing with the two
profiles in the convention $\widehat f(k)=\int f(u)e^{ik\cdot u}du$.
A reversed spatial Fourier sign just reverses $p$. Set $y=e+|p|$.
Use the following positive measure $d\sigma$ and Euclidean readings $C(t)$.

* In the continuum take $e=E$ and $d\sigma=\sum_\xi d\mu_\xi(E,p)$
  over the four orthonormal basis polarizations in (4) of the continuum
  theorem. Use $C(t)=\sum_\xi C_\xi(t)=\int e^{-tE}d\sigma$. We need
  the tempered measure and the forward cone $|p|\le E$ for the test.
* On Wilson take $e=aE$, $p=\theta\in[-\pi,\pi)^3$ and
  $d\sigma=d\nu/(g^2 a)$ with the single-site measure of (2)–(4) of
  the Wilson vacuum test. It is finite at each fixed spacing.
  Use $C(d)=\int e^{-d(aE+|\theta|)}d\sigma$ for integer $d\ge1$.
  This inserts the bounded spatial multiplier $e^{-d|\theta|}$ between
  the two centered marks at Euclidean separation $d$. Equivalently
  approximate this continuous periodic function uniformly by products
  of the one-variable Fejér convolutions in the three variables.
  Each polynomial uses only separated translated two-mark readings
  with $A^{d-1}$ between marks as in (1) there. Uniform convergence
  follows by splitting the normalized Fejér kernels at any fixed
  distance from zero, outside which their mass tends to zero. The
  error is bounded by the uniform error times the total measure.

A finite average is $\sum_b w_b Q_{\xi,b}$ in continuum notation,
where $w_b\ge0$, $\sum_b w_b=1$, $b\ge1$. Its cutoff in space and
time is the sum of the corresponding products. It need not factor
into one time and one spatial profile. The smeared current and every
coefficient of its physical transformation are unchanged. In a sequence
of such averages the smallest radius carrying weight must tend to
infinity. The weights can depend on the theory, never on the profiles.

**Theorem.** The following are equivalent.

1. Some sequence of finite averages has strong vacuum limit zero
   for all four components and every admissible pair $h,\chi$.
   The radii can be arbitrary real numbers subject to the rule above.
2. For some integer $m>6$,
   $$
   D_j=1+\sum_{n=0}^j 2^{-(m-6)(j-n)}2^{6n} C(2^n),\qquad
   \sum_{j=0}^\infty D_j^{-1}=\infty .                         \tag{1}
   $$
3. A sequence using only $b=2^j$ has the same limit in every
   smooth energy graph norm for all polarizations and adjoints,
   even for arbitrary fixed smooth compact profiles without the
   integral or plateau requirements.

For (3) in this list take any finite interval $I$ of dyadic indices and
$$
 S_I=\sum_{j\in I}D_j^{-1},\qquad w_{2^j}=\frac1{S_I D_j}.
                                                                    \tag{2}
$$
Use intervals with $\min I\to\infty$, $S_I\to\infty$. The graph-norm
error is bounded by $K_{s,h,\chi} S_I^{-1/2}$ with an additional
$K_{s,h,\chi,L}2^{-L\min I}$ for any $L$ in the Wilson calculation.
The graph weights are $(1+H)^s$ and $(1+aH)^s$ respectively. The theorem
uses all profiles for necessity. There is no analogous necessity claim
for an isolated specially chosen test or signed weights.

## 2. Euclidean comparison and sufficiency

Enlarge $m$ if needed so that $\int(1+y)^{-m}d\sigma<\infty$.
Every $D_j$ decreases weakly when $m$ increases. Uniformly in $j$,
$D_j$ is bounded above and below by positive constants times
$$
 1+2^{6j}\int(1+2^j y)^{-m}d\sigma .                           \tag{3}
$$
Indeed write $z=E$ in the continuum, $z=y$ on Wilson, so
$z\le y\le2z$. After extracting $2^{6j}$ from the sum in (1)
the integrand is $\sum_{\ell=0}^j 2^{-m\ell}\exp(-2^{j-\ell}z)$.
Put $x=2^j z$. For $x\le1$ use the first term for a lower bound
and the geometric sum for an upper bound. For $1<x\le2^j$ let
$u=\lceil\log_2 x\rceil$. The term $\ell=u$ is at least
$e^{-1}(2x)^{-m}$. The tail $\ell\ge u$ is at most
$x^{-m}/(1-2^{-m})$. The terms $\ell<u$ sum to at most
$x^{-m}\sum_{v\ge1}2^{mv}\exp(-2^{v-1})$.
The same upper bound for the full sum works at $x>2^j$ by extending
the sum to infinity. For $z>1$ the part of (3) after the constant
is at most $2^{m+(6-m)j}\int(1+y)^{-m}d\sigma$, absorbed by the
constant. This proves the comparison.

In the continuum the vacuum spectral multiplier for a radius $b$ is
$$
 F_b(k)=b^3\widehat h(be)\widehat\chi(bp).
$$
For a finite sum the square of the norm summed over the four
polarizations is the integral of the absolute square of the **sum**
of multipliers. This follows from the same spectral formula by
polarization, since the profiles act on the same current.
On Wilson the spatial factor instead is
$$
 \sum_{x\in\mathbb Z^3}\chi(x/b)e^{ix\cdot p}
   =b^3\sum_{\ell\in\mathbb Z^3}\widehat\chi(b(p+2\pi\ell)).
$$
The equality follows by periodizing the rapidly decreasing transform
and taking its Fourier coefficients by inversion. For $\ell\ne0$,
$|p+2\pi\ell|\ge\pi|\ell|_\infty$. Thus the omitted terms after
keeping $\ell=0$ cost at most $K_{\chi,L} b^{-L}$ for every $L$,
using $L+4$ derivatives. The weighted time factor
$(1+e)^s\widehat h(be)$ is bounded. Finiteness of the Wilson measure
gives the stated extra error, also for an arbitrary convex combination
with $2^{\min I}$ replaced by its smallest $b$.

For $i\le j$ rapid Fourier decay gives
$$
 \begin{aligned}
 \int(1+e)^{2s}|F_{2^i} F_{2^j}|d\sigma
 &\le K 2^{3i+3j}\int (1+2^j y)^{-m}d\sigma\\
 &\le K'2^{-3(j-i)}D_j .
 \end{aligned}
$$
Use the later factor to absorb the energy weight. By (2) the squared
graph error for the continuum multipliers is at most
$$
 \frac{2K'}{S_I^2}\sum_{i\in I}\frac1{D_i}
       \sum_{j\in I,\ j\ge i}2^{-3(j-i)}
 \le \frac{16 K'}{7 S_I}.
$$
The reflected adjoints are fixed combinations of the components
under the two original spin involutions. This proves sufficiency.

## 3. Necessity for arbitrary positive averages

Index the proposed sequence by $N$, suppressing this index on its
weights. The preceding Wilson error tends to zero on each fixed
profile. We may therefore work with the continuum multipliers on
either measure. For a smooth compact test $f$ of four variables put
$$
 L_{N,k}(f)=\sum_b w_b b^3\widehat f(bk).
$$
Fix an interval $K_0=[-1/2,1/2]$ and a compact spatial shell
$K_1=\{5/2\le |x|\le7/2\}$. The maps
$(h,\chi)\mapsto L_{N,\cdot}(h\otimes\chi)$ are pointwise bounded
in $L^2(d\sigma)$ for **all** smooth complex tests supported in
$K_0,K_1$. Indeed any real time test there is a linear combination
of unit-integral tests supported in $[-1,1]$, by adding a multiple of
one fixed normalized function. A real spatial shell test is the
difference of two profiles equal to one on $|x|\le2$. Use real
and imaginary parts and bilinearity. Each map separately at fixed
$N$ is jointly continuous by Fourier decay and temperedness.

There are finite $K,l$ independent of $N$ such that
$$
 \|L_{N,\cdot}(h\otimes\chi)\|_{L^2(d\sigma)}
 \le K\|h\|_{C^l}\|\chi\|_{C^l}.                                \tag{4}
$$
For clarity, the product of the two spaces of smooth functions
supported in the indicated compact sets is complete for the usual
metric of convergence of every derivative. It is a countable union
of closed sets where the supremum of the norms on the left is
bounded by an integer. Baire's theorem gives a rectangle of nonempty
interior in one set. Take the four differences at its center and
two small increments. Bilinearity gives a uniform bound on a pair of
$C^l$ balls about zero. Rescaling each argument proves (4).

Take smooth cutoffs $h_0,\chi_0$ supported in $K_0,K_1$ and equal to
one on $|t|\le1/4$, $||x|-3|\le1/4$ respectively. On the cube
$[-5,5]^4$ write $e_z(u)=\exp(2\pi i z\cdot u/10)$ for
$z\in\mathbb Z^4$. For the integer $r=2l+3$ set
$$
 T_N(k)=\sum_z (1+|z|)^{-2r}
         |L_{N,k}((h_0\otimes\chi_0)e_z)|^2.
$$
Equation (4) bounds $\int T_N d\sigma$ uniformly because the summands
after integration are bounded by $K'(1+|z|)^{-6}$. For any smooth
$f$ supported where the cutoffs equal one, Fourier expansion on the
cube followed by multiplication by the cutoffs gives
$$
 |L_{N,k}(f)|^2
 \le T_N(k)\sum_z(1+|z|)^{2r}|f_z|^2
 \le K_r T_N(k)\sum_{|\alpha|\le r}\|\partial^\alpha f\|_2^2 .
                                                                    \tag{5}
$$
Here $f_z$ are its periodic Fourier coefficients. The last bound is
Parseval applied to the derivatives. The smooth expansion converges
with all derivatives. Crucially (5) is simultaneous in $f$ before
integration in $k$.

Choose a real smooth bump of nonzero integral supported in the
four-ball of radius $1/16$. Convolve it with its reflection to obtain
$\phi$ with $\widehat\phi\ge0$ and $\widehat\phi\ge d>0$ on a ball
of some radius $0<\delta\le1$. For each $k$ choose $u_0=(0,x_0)$
with $|x_0|=3$ and $p\cdot x_0=0$. Such a direction exists also at
$p=0$. For $b_*\ge0$ use
$$
 f(u)=e^{-i b_* k\cdot(u-u_0)}\phi(u-u_0).
$$
It has the required support, and exactly
$$
 \widehat f(bk)=e^{ib k\cdot u_0}\widehat\phi((b-b_*)k)
              =\widehat\phi((b-b_*)k)\ge0,\qquad
 \sum_{|\alpha|\le r}\|\partial^\alpha f\|_2^2
 \le K_r'(1+b_* y)^{2r}.                                       \tag{6}
$$
This use of a translated shell keeps all other radii from cancelling
the part being measured. We only use the pointwise bound following
from (5), so no choice of a measurable perpendicular frame is needed.

Let $a_j$ be the total weight of $2^j\le b<2^{j+1}$, zero for
unused bins. For $2^j y\le\delta/2$ all these bins together give,
by $b_*=0$ in (6),
$$
 \sum_{2^j y\le\delta/2} a_j^2\,2^{6j}
 \le\left(\sum_{2^j y\le\delta/2} a_j\,2^{3j}\right)^2
 \le K T_N(k).
$$
For each higher bin divide its interval into
$\lceil 2^j y/\delta\rceil$ equal parts and center $b_*$ in the
heaviest part. There $|(b-b_*)k|\le\delta$. Its weight is at least
$a_j/(1+2^j y/\delta)$. Equations (5) and (6) now give
$$
 d^2\,2^{6j}\frac{a_j^2}{(1+2^j y/\delta)^2}
 \le K_r'' T_N(k)(1+2^{j+1}y)^{2r}.
$$
Multiply through to isolate $a_j^2 2^{6j}$ and divide by
$(1+2^j y)^{2r+4}$. The remaining sum is bounded by a constant
times $T_N(k)\sum_{2^j y>\delta/2}(1+2^j y)^{-2}\le K_\delta T_N(k)$.
Taking $m\ge2r+4$ also large enough for (3), we obtain
$$
 \sum_j a_j^2 D_j
 \le K\left(\sum_j a_j^2+\int T_N d\sigma\right)\le K'.
$$
If the smallest occupied bin is $j_N$, Cauchy–Schwarz yields
$$
 1=\left(\sum_{j\ge j_N}a_j\right)^2
 \le K'\sum_{j\ge j_N}D_j^{-1}.
$$
As $j_N\to\infty$ this excludes a convergent series. This argument
actually needs only **boundedness** for every profile along the same
sequence. The resulting strong null sequence from (2) can differ
from that sequence.

## 4. Consequences on the local domain

In the continuum now assume all of the local reconstruction,
conservation and energy hypotheses of
[the charge theorem, §1](../joint65_20261211/physical_1212/charges/README.md).
For $A$ a word supported in $|t|+|x|\le r_A$ and
$2^{\min I}(c-a)>r_A$, its graded commutator with every term
of (2) is exactly $\delta_\xi A$. Indeed locality restricts the
commutator to the cone $|x|\le |t|+r_A$, where the spatial cutoff
is one throughout the time support. Conservation makes the spatial
integral constant on that time interval. The averaged commutator
is still $\delta_\xi A$ because the weights sum to one. Write
$Q_{\xi,I}$ for the average. On each homogeneous local word,
$$
 \begin{aligned}
 Q_{\xi,I} A\Omega
   &= (\delta_\xi A)\Omega+(-1)^{|A|} A Q_{\xi,I}\Omega,\\
 \|Q_{\xi,I} A\Omega-(\delta_\xi A)\Omega\|_s
   &\le K_{A,s,h,\chi} S_I^{-1/2}.
 \end{aligned}
$$
This gives one well-defined strong limit on the dense local word
domain with no choice of a representative of a null word. Every
admissible profile gives the same limit, including the reflected
partners. The boundary flux uses $b^{-1}$ times the corresponding
smear with $h'$ in place of $h$, with sign fixed by conservation.
The proof in §2 gives the extra factor $2^{-\min I}$ in its vacuum
norm. Its graded commutator with $A$ vanishes because $\int h'=0$.
The same bound on words follows, and the spatial translation
commutator uses a spatial derivative supported beyond the cone.
Consequently no smeared current leaks in the limit. The boost and
finite translation comparison of the conserved commutator in §3 of
the charge theorem applies without alteration.

If one also has its normalized local stress and translation contacts
in §4, the action and annihilation just obtained give that section's
algebra and energy estimate (11), including the original distinction
between the two polarization conventions. The derivation only
uses an exact compact commutator, the reflected adjoint on the
domain and annihilation of the same vacuum. Its graph-core and
maximal adjoint argument therefore also applies.

For simultaneous products take ordered disjoint index intervals
$I_1,\ldots,I_d$ with $\min I_1\to\infty$. Require
$$
 2^{\min I_{q+1}-\max I_q}\to\infty,\qquad
 S_{I_q}^{-1/2}\prod_{i<q}2^{3\max I_i}\longrightarrow0 .
$$
Each next interval exists by (1). In fact choose its lower end
beyond the previous upper end plus $\min I_1+1$, and extend its
upper end until the second expression is at most $2^{-\min I_1}$.
The compact support radius of a slot is at most a profile constant
times $2^{\max I_i}$ and its graph estimate (3) of the charge theorem
costs at most a constant times $2^{3\max I_i}$ by convexity.
Replace slots by their limits in decreasing order of interval.
To the right of the difference in slot $q$, first move all previously
inserted limiting charges to the far right by the graded product rule.
As in §5 of the charge theorem, each resulting iterated variation of
a smaller localized factor has the same graph cost up to a constant,
by expanding the variation using the limiting charges and their energy
estimate (11). For support one instead represents each variation by
the commutator with one compact current smear with radius a fixed
multiple of one plus the current support radius. Thus finitely many
variations enlarge that radius by a factor bounded in terms of the
fixed number of slots and profiles. The difference in slot $q$
then graded commutes through the resulting smaller localized factors.
It acts on a fixed local-domain vector because the limiting charges
preserve that domain. The sum of errors in each graph norm is at most
$$
 K\sum_{q=1}^d S_{I_q}^{-1/2}\prod_{i<q}2^{3\max I_i}.
$$
This covers every ordering with the same intervals. It allows fixed
local fields among the factors. There is no claim for unrestricted
simultaneous limits. No conservation or local continuum algebra has
been presumed of the finite-spacing Wilson representation in §§1–3.

## 5. A strict threshold and its scope

If $2^{6j} C(2^j)\le K(1+j)^\alpha$ for $\alpha\ge0$, (1) gives
$$
 D_j\le 1+\frac{K(1+j)^\alpha}{1-2^{-(m-6)}} .
$$
Thus $\alpha\le1$ suffices, including equality. For example, at
$\alpha=1$ use $I=[n,n^2]\cap\mathbb Z$ to get
$S_I\ge K'\log((n^2+2)/(n+1))$ for a fixed $K'>0$.
A matching lower bound $2^{6j}C(2^j)\ge k(1+j)^\alpha$
with $\alpha>1$ excludes every sequence of §1 by the last term
of (1).

Here is a positive conserved spinor example showing strictness even
with the forward cone. It is a comparison theory only. Use the
continuum Clifford matrices in signature $(+---)$, obtained by
keeping the time matrix and multiplying the Euclidean space
matrices by $-i$. Consider the divergence of the antisymmetric
spinor tensor
$$
 J^\mu=\sum_\nu \partial_\nu
       \left(\frac{\gamma^\mu\gamma^\nu-\gamma^\nu\gamma^\mu}{2}
              \psi\right).
$$
The pair $\mu,\nu$ cancels the reversed pair in the divergence of
$J$. Take a free Majorana mass mixture for $\psi$, with independent
one-particle fibers of mass $0<M<e^{-1}$ and measure
$(\log(1/M))^\alpha dM$. In the usual spinor convention the
positive-energy Dirac matrix for the spin sum divided by $2E$
in the Hilbert adjoint pairing is
$$
 \frac{E+\sum_i\gamma^0\gamma^i p_i+M\gamma^0}{2E},\qquad
 E=(|p|^2+M^2)^{1/2}.
$$
The signs of the space or mass term for the conjugate spin sum
do not change its trace. This is a rank-two orthogonal projection
since the four traceless Hermitian matrices
$\gamma^0\gamma^1,\gamma^0\gamma^2,\gamma^0\gamma^3,\gamma^0$
pairwise anticommute and square to one. One may construct the field
by the usual CAR creation and annihilation maps on the direct integral
of these one-particle spaces, using conjugate spinors for the other
frequency. Smooth tests have square integrable coefficients by rapid
decay and the finite mass integral. The anticommutator is the integral
of the free Dirac derivatives of the scalar causal kernels. Indeed
the two frequency terms of the scalar kernel have difference
$(e^{-itE}-e^{itE})/(2E)$ at each spatial Fourier mode.
Its Cauchy data are zero and $-i$ times the spatial delta. Finite
propagation for the Klein–Gordon equation puts each term after
taking the frequency difference in the causal cone, and differentiation
and mass integration preserve this support.

The temporal insertion has multiplier up to sign
$i\sum_i\gamma^0\gamma^i p_i$. Its adjoint times itself is
$|p|^2$ times the identity. Thus the trace gives precisely
$2|p|^2$ per momentum with the same Fourier measure $d^3p/(2\pi)^3$
as the spin sum. With $q=tp$ and $v=tM$ the two-point calculation is
$$
 \begin{aligned}
 t^6 C(t)
 &=\frac{2t^6}{(2\pi)^3}\int_0^{e^{-1}}\!\!\int_{\mathbb R^3}
 |p|^2 e^{-t\sqrt{|p|^2+M^2}}
 (\log(1/M))^\alpha\,d^3p\,dM\\
 &=\frac{2}{(2\pi)^3}\int_0^{t/e}\!\!\int_{\mathbb R^3}
 |q|^2 e^{-\sqrt{|q|^2+v^2}}
 (\log t-\log v)^\alpha\,d^3q\,dv .
 \end{aligned}
$$
For $t\ge e$ restriction to $1/2\le v\le1$, $1\le |q|\le2$
gives a positive constant times $(\log t)^\alpha$ from below.
For an upper bound use
$\sqrt{|q|^2+v^2}\ge (|q|+v)/\sqrt2$ and
$\log t-\log v\le\log t(1+|\log v|)$ on this integration range,
with $\int_0^1|\log v|^\alpha dv<\infty$.
This gives the matching upper bound. Even at $\alpha=0$ the
single-dilation vacuum criterion fails for this current. At
$0\le\alpha\le1$ the positive averages converge, while at
$\alpha>1$ they cannot converge to zero for all profiles.
This curl has no prescribed interacting supersymmetry action.
It illustrates sharpness of the **vacuum test** only.

## 6. Evidence boundary

The [original ledger](../../milestones/ledger.json) asks for
a physical renormalized current with uniform domain bounds, an
interacting common hierarchy, and the stress normalization from the
same theory. The equivalence above introduces no gap assumption and
does not prove (1) on the running trajectory. In particular it
cannot transport the
[positive-spacing nonnegative-mass bound](../joint65_20261211/wilson_1212/vacuum_zero.md)
to Wilson critical mass, or supply reflection positivity of the full
interacting overlap hierarchy. No score or status is changed.

Run `python3 -I -B check_gate.py` for finite exact checks of the
dyadic constants, bin inequalities and spin traces. I ran the checker
with assertions enabled. It passed 1,104 reciprocal-interval checks,
108 transfer identities, 54 real-radius bins and 375 spin traces.
The limiting statements are proved in the text.

Signed by OpenAI Codex GPT-6 `/root/scope` under Li Botao.
