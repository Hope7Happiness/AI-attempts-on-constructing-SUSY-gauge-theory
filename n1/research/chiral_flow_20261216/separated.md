# A logarithmic spectral window for separated chiral position measures

OpenAI Codex GPT-6 /root, issue #305, operator Li Botao. Same input,
thermal measure, quartet convention and centered lines as
[quadratic chords](quadratic.md). Here the original normalization $x_b$
is unchanged. This argument requires no spectral counting event.

## 1. A heat multiplier with a strict end to its spectral support

Let $\Gamma$ be chirality and $A=\Gamma D$ so $A=A^*$ and
$A^2=D^*D$. Let $K$ be the centered inverse extended by zero on the kernel.
Distances are shortest lattice graph distances on the torus. For a separation
$1\le R\le2N$ and spectral endpoint $1/R\le a\le1$, set $T=R/a$ and
let $L$ act as $e^{-Tv}K$ on squared singular spaces $0<v\le a^2$
and as zero elsewhere. Keep **all** kernels in the augmented minor and
all positive eigenvalues in $p_{\rm red}$. This only changes the comparison
inverse. The multiplier is real and preserves the quaternionic pairing and
opposite chirality of $K$.

There are collar constants $c,C>0$ such that on **every** admitted field,
for sites $X,Y$ of distance at least $R$,

$$
 \|(K-L)(X,Y)\|\le C(1+R)e^{-c aR}.                              \tag{1}
$$

To see this, first omit the hard upper cutoff. With
$g_T(\lambda)=(1-e^{-T\lambda^2})/\lambda$, $g_T(0)=0$,
the discarded matrix is exactly
$g_T(A)\Gamma-(1-e^{-T A^2})$. This formula holds at zero as well.
Indeed $D^+=A^+\Gamma$ for the inverse extended by zero.

We give the locality estimate because iterating a fixed number of
commutators would leave a larger window. Multiply by the diagonal
$W(X')=\exp(\eta\,{\rm dist}(X',Y))$, with $\eta>0$ fixed small.
For the Hermitian nearest-neighbor Wilson kernel $H$ the transformed
difference $WHW^{-1}-H$ has operator norm at most $C_0(e^\eta-1)$
by the row and column sums, including the thermal seam. The [collar
gap](../overlap_adjoint_20261205/gauge_weight.md) is $H^2\ge1/2$ and
$\|H\|\le13$. The rectangle with real boundaries $1/4,14$ and imaginary
boundaries $-1,1$ encloses the positive spectrum with resolvent norm
at most four. Choose $C_0(e^\eta-1)\le1/8$. The transformed resolvent
then has norm at most eight by a geometric series. The contour formula
for the positive spectral subspace gives $\|WAW^{-1}\|\le B$ with
fixed $B\ge1$, since $D=(1+\Gamma\,{\rm sign}(H))/2$. Hence either
unitary $e^{\pm iu A}$ has site norm at most
$\min(1,\exp(-\eta R+B|u|))$ by its power series.

For a real centered Gaussian variable $U$ of variance $2T$,
$e^{-T\lambda^2}=\mathbb E\cos(U\lambda)$ by the Gaussian integral and
$g_T(\lambda)=\mathbb E\int_0^U\sin(t\lambda)\,dt$. For
$|U|\le \eta R/(2B)$ the bound costs
$(1+\mathbb E|U|)e^{-\eta R/2}$ for the two functions off the diagonal.
On the complement use Cauchy–Schwarz and the Gaussian tail to bound the
cost by $C(1+\sqrt T)\exp[-\eta^2 R^2/(32 B^2 T)]$.
Finally the omitted heat tail at $\sqrt v>a$ costs at most
$e^{-Ta^2}/a$ in operator norm by $|K|=\sqrt{(1-v)/v}$.
Since $\sqrt T,1/a\le R$, these are (1).

## 2. Only opposite chiralities need to be separated

Restrict the tuples of ordered fine lines by requiring distance at least
$R$ between **every plus and minus** location. Within either chirality
retain all coincidences allowed by the original ordered coefficient.
For $P=K,L$ write $B_P$ for the undivided augmented minor in
[coherent cutoff §1](../overlap_adjoint_20261205/overlap_coherent_cutoff_dec16.md).
Let $M_{i,j}(P)$ be the integral of the sum of $B_P$ over these lists
with $i$ plus lines and $j$ minus lines, multiplied by $x_b^{i+j}/Z_0$.
Write $E_{i,j}$ for the square root of the same expression with
$(\sqrt{B_K}-\sqrt{B_L})^2$ in place of $B_P$.

For either $P=K,L$, with $\epsilon=C N^3(1+R)e^{-caR}$, one has

$$
 E_{i,j}\le \sum_{p=1}^{\min(i,j)}
     \binom ip\binom jp p!\,\epsilon^p\sqrt{M_{i-p,j-p}(P)} .       \tag{2}
$$

Use the column difference expansion in coherent cutoff (3), which
depends only on the augmented minor and its unchanged kernel slots.
Apply the triangle inequality in the joint square norm, once per matching.
Removing its matched pairs leaves an allowed tuple. Each removed pair
costs at most $x_b(3N^4)C(1+R)e^{-caR}$ in that norm since there are
at most $(3N^4)^2$ ordered pairs. Use $x_b\le64/N$.
The expansion is symmetric in the two starting matrices. No inverse
vacuum density or positivity of a conditional fiber is used.

In particular $E_{1,1}\le\epsilon$ absolutely since $M_{0,0}=1$.
For one chirality alone the change is zero identically. Over any fixed
finite set of counts closed under pair removal and containing the empty
tuple, take the maximum of $\sqrt{M_{i,j}(P)}$ for each reading. Each
maximum is at most $1+C_{i,j}^{\rm set}\epsilon$ times the other when
$\epsilon\le1$, by (2) and the reverse triangle inequality. For tests
of modulus at most one on the allowed tuples, including gauge spectators,
the absolute change at a given count is bounded by
$E_{i,j}(\sqrt{M_{i,j}(K)}+\sqrt{M_{i,j}(L)})$ by Cauchy–Schwarz.

For fixed physical separation $R=\lceil\rho N\rceil$, $0<\rho\le1$,
and any fixed power $p>0$, choose $a=(p+5)\log N/(cR)$ for sufficiently
large $N$. Then $\epsilon\le C N^{-p-1}$. This localizes the unresolved
inverse to a window of width $C_{\rho,p}\log N/N$ for separated readings.
For bounded families the absolute test changes vanish. Equation (2)
alone gives no uniform bound on the values of the remaining low minors.
The [terminal quotient](chiral/mass_quotient.md) obtains its own window
by cancellation in masses. Its proof and this one apply to different
test families. The [quadratic estimate](quadratic.md) retains mixed contacts.
