# A single smooth comparison for all ordinary overlap source degrees

Li Botao (李博滔), operator. GPT-6 /root, internal AI author.
Issue #305. Adjoint overlap C14/C18. Main input
b269cb361075db617fe1ebf15dbb9d66de2fc45b. This is a reduction
under the original interacting gauge integral. The comparison is
local on a physical length and cuts off all ultraviolet mass effects.
There is no fixed terminal rank in its constants.

## 1. Exact criterion

Keep the unfluxed half overlap, the singular values $s_i$ counted
once per quartet and the undivided row norms $W_k$ of
[terminal §2](terminal.md). Write $a$ for the fine spacing and
$d\mu$ for the entire bosonic weight as in [the two-row test](occupation.md).
Thus $W_0=p(D)$ and $Z_0=\int p(D)d\mu>0$. Consider the following
strong ordinary-row estimate, allowing arbitrary measurable
gauge-dependent rows of counting norm at most $\sqrt a$ and
a bounded spectator of modulus at most one.
\[
 \exists\,A\ge1,\ L>0:\quad
 \frac{a^k\int W_k\,d\mu}{Z_0}\le A L^k
            \qquad(0\le k\le 6V).                                   \tag{1}
\]
The fineness threshold and constants are independent of degree.
This uses the [physical row normalization](band.md), with $2k$
rows. The supremum can be taken inside the integral since at each
cutoff a countable dense set of unit rows has the same supremum
by continuity. Choose the first row list within any prescribed
positive error, measurably, and then let the error decrease.
These unrestricted rows are a majorant for local physical test
families. Necessity below applies to this stronger norm.

Take a fixed nonnegative smooth real function $\varphi$ on
$[0,\infty)$, equal to one on $[0,1]$, bounded above by one and
zero on $[2,\infty)$. For $0<u\le1/4$ put
\[
 M(u)=u\varphi(|D|/u),\qquad
 F(u)=p(D_{M(u)}),\qquad n(u)=\#\{i:s_i\le2u\}.
\]
Let $\mathbb E_u$ here denote expectation under
$F(u)d\mu/\int F(u)d\mu$. The following four conditions are equivalent
on any given sequence of these finite regulators with $a\to0$.

1. Estimate (1) holds.
2. For some fixed $\lambda>0$, $\int F(a\lambda)d\mu/Z_0$ is uniformly bounded.
3. For some fixed $\lambda>0$ and $\delta>0$,
   $\mathbb E_{a\lambda} n(a\lambda)\le1-\delta$ uniformly.
4. For some fixed $\lambda>0$ and $p>0$,
   $\mathbb P_{a\lambda}\{s_1>2a\lambda\}\ge p$ uniformly.

The physical widths in the four statements may differ. For
positive $u$ the comparison has no zero determinant, even on a
charged background. It never gives the physical measure a mass.

Indeed the deformation commutes with $D$ and is scalar on each
spectral quartet. By the [circle product](../../overlap_adjoint_20261205/spectral_mass.md)
and nonnegative orientation, on **all** backgrounds
\[
 \begin{split}
 F(u)&=\prod_i [s_i^2+u^2\varphi(s_i/u)^2(1-s_i^2)],\\
 C(u)&=\prod_i\max(s_i^2,u^2)
      =\max_{0\le j\le3V}u^{2j}W_{2j},\\
 C(u)&\le F(u)\le C(\sqrt5\,u).
 \end{split}                                                        \tag{2}
\]
For $s_i\le u$ the deformed factor is $u^2+(1-u^2)s_i^2$.
For $u<s_i\le2u$ it is between $s_i^2$ and $5u^2$.
Above that interval it is $s_i^2$. No multiplicative cost is
incurred per other mode.

Assuming (1) and $5\lambda^2 L^2<1$, use the sum in place of the
maximum to get
\[
 \frac{\int F(a\lambda)d\mu}{Z_0}
 \le 1+A\frac{5\lambda^2 L^2}{1-5\lambda^2 L^2}.
\]
Conversely a bound $B$ in condition 2 gives (1) for even $k$ with
$A=B$, $L=1/\lambda$ by (2), and for odd $k$ by
$W_{2j+1}^2=W_{2j}W_{2j+2}$ and Cauchy–Schwarz. This step includes
arbitrary numbers of exact zero-mode saturations. The same proof
for any nonnegative common spectator weight keeps its integral
against $p(D)$ in the degree-zero term.

Starting from condition 2 at $v=a\lambda$, choose
$u=v\sqrt{\eta/5}$ with $0<\eta\le1/2$. Every one of the
$n(u)$ low factors in $F(u)$ costs at most $\eta v^2$.
All other factors are at most their counterparts in $C(v)$.
Thus $n(u) F(u)\le \eta F(v)$ since $j\eta^j\le\eta$ for
$j\ge1$. Also $\int F(u)d\mu\ge Z_0$. Taking $\eta\le1/(2B)$
proves condition 3 with margin $1/2$. Condition 3 implies
condition 4 by the elementary bound on the probability of at
least one low quartet. On the good event $F(u)=p(D)$ exactly,
so condition 4 gives condition 2 with $B=1/p$ at that very
width. This proves all implications with no factor depending
on $V$ or the number of retained directions. In particular a
uniform good event under the *original massless* probability
alone would not justify the last implication.

## 2. Spatial decay of the comparison

The sharp count in the diagnostic is not used inside the mass.
For every fixed nonnegative integer $p$ there exists $C_p$ such
that the comparison operator obeys
\[
 \|1_X M(u)1_Y\|\le C_p u(1+u d)^{-p},\qquad d=\operatorname{dist}(X,Y).
                                                                    \tag{3}
\]
If two admitted fields agree on all links within distance $d$ of
$X$, including incident edges in its interior, their mass operators
differ after left restriction to $X$ by at most the same expression
with a changed constant. This is at the wavelength $1/u$, with
no sum over lattice sites in the stated norm.

To prove this, use $V_D=1-2D$ and the Fourier series of
$f_u(\theta)=\varphi(|\sin(\theta/2)|/u)$ on $[-\pi,\pi]$.
It is constant near zero and supported in $|\theta|\le2\pi u$
since $|\sin(\theta/2)|\ge|\theta|/\pi$. A derivative of order $m$
is bounded by $C_m u^{-m}$ by the chain rule on the two half
intervals. The support bound and integration by parts give its
Fourier coefficients
$|f_{u,j}|\le C_m u(1+u|j|)^{-m}$.
In particular their absolute sum is uniformly bounded and their
tail past $|j|>h$ is at most $C_p(1+uh)^{-p}$ using $m=p+2$.
On the spectrum $|D|=|1-V_D|/2$, so $M(u)=u\sum_j f_{u,j} V_D^j$.

Use $\alpha,B$ from [band (4)](band.md). That bound also holds
for negative powers by adjunction, with $|j|$ in the exponent.
For $|j|\le\alpha d/(4\log B)$ the restricted norm between the
sets is at most $e^{-3\alpha d/4}$. For larger powers use unitarity.
This proves (3). For the exterior-field bound, first restrict
$V_D-V_D'$ or its adjoint on the left to the $d/2$ neighborhood
of $X$. The hopping polynomial used in band §3 with truncation
order $\lfloor d/8\rfloor$ has identical such rows on both fields
for $d\ge16$. Its adjoint has the same property since every reversed
path obeys the same length bound. The operator norm error is at
most $C e^{-c d}$ with fixed $c>0$. In the telescoping difference
of powers up to the same threshold, the factor before the difference
restricted from outside this neighborhood to $X$ costs at most
$e^{-\alpha d/4}$ by (4). Thus each power difference on $X$
is bounded by $C |j| (e^{-cd}+e^{-\alpha d/4})$.
Use the absolute Fourier sum for the short powers and the tail
estimate for the long ones. For bounded $d$ the direct bound
$2u$ suffices. This proves the exterior-field assertion.

This reduces the all-degree bound to the gauge statistics of a
positive comparison changing only a fixed physical interval, with
physical spatial decay of arbitrary algebraic order. The missing
step is a uniform positive probability in condition 4, or the
equivalent mean bound in condition 3, under this comparison on
the running family. A separate bound is needed for unbounded
curvature spectators and for renormalized composite sources.
No mass gap of the physical theory is assumed or deduced.
