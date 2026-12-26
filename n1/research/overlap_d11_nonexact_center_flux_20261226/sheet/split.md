# A signed boundary integral below the cost of one slice

Keep [the cut notation and assumptions](cuts.md) on the original cube
$n=N$. The inputs have [fixed Git pins](README.md#provenance).
Suppose $\beta$ is above an absolute constant and $\beta\le N$.
Set
$$
 \tau=\beta^{-1/8},\qquad A=N^3,\qquad H=A\tau^3,\qquad
 E=H(1+\log\beta).
$$
The following comparison is between two actual integrals. Write $C$
for the label after removing all periods incident to one axis of $B$.
Let $\rho_{C,m}$ be the normalized auxiliary density at the two cuts
in (S2) below, and $S$ the sign involution for those periods. Then
$$
 \boxed{\displaystyle
 \frac{Z_{B,m}}{Z_{C,m}}\le
  e^{-A}+e^{K E}\int\sqrt{\rho_{C,m}(\xi)\rho_{C,m}(S\xi)}\,d\xi
                      \quad(0\le m\le1).}                         \tag{S1}
$$
The error $e^{-A}$ only covers the case of a small numerator. The
affinity is at most one. It is computed with the full Pfaffian
inside the integral defining the marginal. We do not assume it is
bounded away from zero.

## 1. Moving the twist to the auxiliary variables

Take one diameter perpendicular to the chosen time axis. Use identical
internal spatial periods in both halves, with the time sheets on just
one of the two cuts. Fix the crossing links to identity by the Haar
endpoint rotations in [mixture §1](../../overlap_adjoint_20261205/overlap_frequency_mixture_dec20.md)
and reflect the second half, keeping the AP sign on the time closure.
For tangential links $U,V$ on opposite sides of a joining face, write
$\epsilon=\pm1$ for its prescribed central sign. The shifted crossing
weight is $w(U(\epsilon V)^{-1})e^{-\beta\|U-\epsilon V\|^2/2}$.
Use mixture (2) at $U,\epsilon V$. The second bump and Gaussian
are exactly the half factors at $V$ and $(\epsilon G,\epsilon y)$.
Hence $S$ multiplies **both** auxiliary coordinates by $\epsilon$
at each position. It preserves the product of probability Haar and
$(2\beta/\pi)^2\,d^4y$ at the $6A$ positions.

With the notation there, $\widehat w_X^C$ denotes the shifted internal
product. Define
$$
 g_m(\xi,\zeta)=\int F_\xi(X)F_\zeta(Y)
          \widehat w_X^C \widehat w_Y^C p_{XY,m}\,dX\,dY .
$$
Only values on the diagonal or signed graph are needed, with the
integrand set to zero off positive gauge support. The same represented
operator works for both since central signs disappear in the adjoint.
Thus
$$
 \widehat Z_{B,m}=\int g_m(\xi,S\xi)\,d\xi,\qquad
 \widehat Z_{C,m}=\int g_m(\xi,\xi)\,d\xi,\qquad
 \rho_{C,m}(\xi)=g_m(\xi,\xi)/\widehat Z_{C,m}.                     \tag{S2}
$$
There is no competing normalization at a different gauge coupling.

## 2. Restricting the two halves under the signed law

Take $m>0$ and $Z_{B,m}\ge e^{-A}Z_{C,m}$. This is enough to get
(C2) for $B$ with a larger constant. In (C4) keep the extra
$z_C-z_B\le A$. The same inequality $H_B\le K\sqrt{1+H_B}$ follows.
Consequently for each half or middle interval the unweighted trace
has expectation at most $KA$, as does each depth join loss $L(X,l)$
from trim used in (C4). The slice sum $S_X$ has expectation at most
$K N(1+\log N)$ and each layer has expected total corrected deficit
at most $KA/\beta$. These bounds are under the **full** signed-sheet
law, a positive probability by hypothesis. Gauge-fixing does not
change them. Moving the sheet to a different cut for a loss estimate
preserves the represented interval data.

Use $d=\lceil\tau^{-5}\rceil$ in
[two ends (4)](../../overlap_adjoint_20261205/overlap_terminal_ends_dec20.md).
Here $d$ is an auxiliary lattice depth and $2d+2\le N/2$ for large
$\beta$. Define $\mathcal R_\xi$ by the tests there on one half at
its own auxiliary variables. Include positive internal and half factors
and replace spatial deficits by the corrected ones. In particular the
outer chord test uses $y$ in $\mathcal R_\xi$ and $\epsilon y$ in
$\mathcal R_{S\xi}$. Use fixed common thresholds, independent of $\xi$.

We give the transfer details for the stronger tests than those in (C4).

* Two ends §1 applies with the join losses just obtained. At depth
  $l\le N$ its low-mode deletion has rank $O(l^2(1+A/l^6))=O(A/l)$
  by the same absolute heat sums as in cuts §1. Outside that rank
  the end inverse costs $e^{K l(1+\log l)}$ and the removed rank
  from the join costs $L(X,l)/(c l)$. Thus the expected trace tail
  past $K' l(1+\log l)$ is $O(A/l)$. After the $S_X$ test the weighted
  tail past $K'N(1+\log N)$ costs $O(A)$ by the full inverse bound.
  The dyadic sum for $\Lambda(v)=(1+|v|)^{3/4}$ costs
  $O(A)\sum_{l=2,4,\ldots} l^{-1/4}(1+\log l)^{3/4}$.
* For [singular bands (1)–(5)](../../overlap_adjoint_20261205/overlap_terminal_bands_dec20.md)
  the local potential is dominated by the corrected deficits because
  the central sign has trivial adjoint. Heat diagonal domination uses
  absolute shifts, including on a reflected subinterval. The polynomial
  comparison uses the same signed spatial stencil up to the distant
  end on both intervals, and depth conjugations commute with the spin
  signs. Hence the same tests $L_I$ have expected cost at most
  $A+K A\tau^{-3}(d+\tau^{-2})/\beta\le K'A$. The temporal tests in
  two ends (4) follow from the layer bounds by geometric summation.
* The conditional Gaussian has mean $(U+\epsilon V)/2$ and squared
  fluctuation mean $1/\beta$. Each of the two chord tests multiplied
  by $\beta$ therefore costs at most $6A+(\beta/4)\mathbb E_B
  \sum\|U-\epsilon V\|^2\le K A$. The last sum uses the corrected
  joining deficits.

Markov, first on the slice sum and then on the remaining costs, proves
that $\mathcal R_\xi\times\mathcal R_{S\xi}$ retains at least half the
integral for $B$. We need no assertion of retention under $C$.

## 3. The two comparisons use different pairs

All pairs in $\mathcal R_\xi^2$ have admitted $C$ crossings by
positivity of the bumps on a common neighborhood. Pairs in
$\mathcal R_\xi\times\mathcal R_{S\xi}$ have admitted $B$ crossings
by the same test at $U,\epsilon V$. In either case the bound is
$\sum\|U-\epsilon V\|^2\le K A/\beta$, using $\epsilon=1$ for the
first case. The conclusion also holds within $\mathcal R_{S\xi}$.
Thus on the union of these two sets any pair has a gapped represented
Wilson matrix. The only change in two ends §§3–4 is that after temporal
transport from an end, compare the two spatial links at each depth
with the **same** sign as at that end at that spatial position.
The interior temporal faces have no twist, so a step of the second
link costs the same squared chord with either common sign. The two
initial links have precisely the controlled signed difference. Pass
to adjoints before forming the stencil difference. The AP factors are
identical and the same Hilbert–Schmidt estimate $KA/(\beta s^3)$
holds for $s=\tau,1$. In particular this does not require a periodic
fundamental frame realizing the twist. The end restriction of the
join has trace error $O(H)$ by two ends (5), using singular bands
at $u=\tau^2$. The comparison and symbol estimates there now give
$$
 \|\Lambda W_X\|_1\le K A,\qquad
 \|W_X-W_Y\|_{\rm HS}^2\le K H,\qquad
 \sup_\theta\|P_X(\theta)-P_Y(\theta)\|_{\rm HS}^2\le K A/\beta .
$$

Apply [terminal relative (1)](../../overlap_adjoint_20261205/overlap_terminal_relative_dec20.md).
The determinant identity on an admitted pair uses the two represented
stencils with the same time crossing projections. Its proof and the
frequency minor inequality depend on no choice of fundamental signs.
In particular changing a prescribed face sign at fixed links has no
effect on a represented symbol. Write
$K_{XY}=p_{XY,m}/\sqrt{p_{XX,m}p_{YY,m}}$. The pointwise upper
$K_{XY}\le e^{K H}$ uses the mixed pair as in §1 there.
The averaged lower $\mathbb E K_{XY}\ge e^{-K E}$ is used only for
independent samples from one probability on $\mathcal R_\xi$.

Define
$$
 a_m(\xi)=\int_{\mathcal R_\xi} F_\xi(X)\widehat w_X^C
                                  \sqrt{p_{XX,m}}\,dX .
$$
For $a_m(\xi)>0$ normalize its integrand to the probability for the
averaged lower. The resulting bound
$g_m(\xi,\xi)\ge e^{-K E}a_m(\xi)^2$ also holds on empty fibers.
For the signed integral use the pointwise upper on the retained pairs.
Hence
$$
 \tfrac12\widehat Z_{B,m}\le e^{K H}\int a_m(\xi)a_m(S\xi)\,d\xi
 \le e^{K'E}\int\sqrt{g_m(\xi,\xi)g_m(S\xi,S\xi)}\,d\xi .
$$
This proves (S1) at positive mass, also in the discarded small case.
At zero use finite continuity of the partitions and monotonicity
of $p_m$ down to $p_0$. The two densities converge in $L^1$ by (S2)
and (C2), hence their square roots converge in $L^2$.

## 4. First mass coefficient and full deletions

Iterate (S1) in at most three axes by Cauchy–Schwarz. To use a
small auxiliary mass $v=\exp[-K_0 N(1+\log N)]$ we also need
$Z_{0,v}\le e^{K E} Z_{0,0}$. For this take $B=C=0$, $m=v$
in §§1–3, with $K_0$ sufficiently large after the thresholds. On
the same retained halves two ends (2) gives
$p_{XX,0}\ge e^{-1}p_{XX,v}$ and the three response bounds at zero.
Indeed the inverse bound at $S_X\le L_0 N(1+\log N)$ costs at most
$e^{C_{L_0} N(1+\log N)}$ at either mass. The determinant comparison
costs this times $O(Vv)$ and the weighted response comparison costs
at most the square of this times $O(Av)$ by the inverse identity and
exponential Fourier tails. Apply the averaged lower at zero with
the probability defined from $a_v$ and use the two square-root costs.
This gives $g_0(\xi,\xi)\ge e^{-1-K E}a_v(\xi)^2$, proving the
required comparison by integration. The same argument works for a
replicated spatial label $C$.

Since $N(1+\log N)=O(E)$ for $\beta\le N$, the argument of (C5)
using this $v$ gives the improvement
$$
 \boxed{\displaystyle Z^\natural_{B,m}\le e^{K E} Z_{0,m}
                           \qquad(0\le m\le1).}                    \tag{S3}
$$
At any mass one can also delete the $r$ smallest complex singular
slots as in [frequency sources §1](../../overlap_adjoint_20261205/overlap_frequency_sources_dec20.md).
At each supported field $p_m^{[r]}\le v^{-r/2}p_{\max(m,v)}$.
It follows that
$$
 \int p_m^{[r]}\,d\mu_{\beta,B}
 \le \exp\{K[E+r N(1+\log N)]\}\, Z_{0,m}.                         \tag{S4}
$$
In particular fixed-rank unit-row Grassmann minors, including saturated
terms at zero, have this integrated upper bound up to a constant
depending on the rank by the skew expansion there. Arbitrary external
row norms must still be paid. The denominator in (S4) is untwisted.
There is no lower bound on the overlap of the two boundary densities
here, nor would a lower bound on that affinity alone reverse the
mixed determinant estimate. At $\beta\asymp\log N$ the new cost $E$
is $o(N^3)$ but diverges.
