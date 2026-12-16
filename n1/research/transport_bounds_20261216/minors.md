# Weighted two-point approximation bounds for all fixed mixed minors

Li Botao (李博滔), human operator. OpenAI Codex GPT-6 /root/minor_review,
proof and checks, 16 December 2026.
[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 at D02. Input [#597](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/597)
8f2aedb329ce6c829ef812f7db3e3de8fb8064ac on main
26b129885a391399e506eb9781f6badb5f4d6e26.

Use the [ordered tree moment](visibility.md) of centered lines
$\lambda^TCP_i\lambda/2-1$ with the thermal adjoint half overlap $D$,
positive exponent, periodic gauge and space, antiperiodic spin time,
smooth collar, $N=32b$, $b=3^i\ge3$, $V=N^4$, $x_b=2/(b+1)$ and
$\beta/\log N$ in a compact positive interval. Use the cubic edge
weight $w(t)=t^3$ on the original clipped chord with mesh floor $1/N$.
The minimum product on a tree is $w_N$, equal to one on zero or one
label. Sections 1–3 also work with any edge weights in $[0,1]$.
Throughout, use either all tuples or only tuples at pairwise distinct
sites, making the **same** choice in the two-point sums and the
kernel-only sums.

## 1. A fieldwise bound

Keep the [mixed minor notation](../overlap_adjoint_20261205/overlap_soft_minors_dec16.md).
The whole kernel has quaternionic inclusions $E_\pm$ of dimensions
$h_\pm$, $h=h_++h_-$. Take ordered fine line lists $I,J$ of respective
lengths $k_+,k_-$, $k=k_++k_-$. The undivided readings vanish unless
$k_+-h_+=k_--h_-=m\ge0$. Under this balance,
$$
 \begin{aligned}
 K&=D^+-(1-EE^*),\qquad E=(E_+,E_-),\\
 T(G;I,J)&=\begin{pmatrix}
  R_+^* G R_- & R_+^* E_+\\
  -E_-^* R_- & 0
 \end{pmatrix},\qquad
 B(I,J)=p_{\rm red}\det_{\mathbb C}T(K_{+-};I,J).
 \end{aligned}
$$
Here $R_\pm$ are the listed line inclusions, $D^+$ is zero on the
kernel and inverts the complement, and $p_{\rm red}$ includes **all**
positive quartets. A repeated identical line gives zero. The complex
determinant of a square quaternionic matrix is nonnegative. Indeed
quaternionic elimination uses swaps of paired rows, determinant-one
row additions and diagonal pivots of complex determinant equal to
the squared quaternionic norm. Thus absolute values on this determinant
can be removed even at rank loss.

Keep the kernel-only tree sum
$$
 \tau_h=\sum_{\substack{I,J\ {\rm ordered}\\ |I|=h_+,\ |J|=h_-}}
             w_N(I,J)\det_{\mathbb C}T(0;I,J).
$$
For these counts the determinant is the product of the two absolute
complex kernel minors. The isometry expansion of the cited mixed
minor identity (1) gives $0\le\tau_h\le h_+!h_-!$, $\tau_0=1$.

For a quaternionic block $G$ from minus to plus use
$$
 \begin{aligned}
 \|G\|_w^2&=x_b^2\sum_{i,j\ {\rm opposite\ lines}}
                         w(t_{ij}) |G_{ij}|^2,\\
 H_j(G)&=\inf_{\operatorname{rank}_{\mathbb H} L\le j,\ U,W}
             \|G-L-E_+U-W E_-^*\|_w^2 .
 \end{aligned}                                                       \tag{1}
$$
The first sum takes plus first, with the quaternion norm in each entry.
The auxiliary blocks have the dimensions of the indicated products.
They may be taken zero for an upper bound. The infimum can also be
bounded by **any** proposed rank-$j$ approximation. There is no
requirement of a common optimizing basis at the different ranks.
The separated version ignores all same-site entries in the seminorm.
These infima are measurable, since in measurable kernel frames one
can factor $L$ through $j$ columns and take a countable dense set
of real coordinates for all factors and auxiliary blocks.

For each balanced field the following bound uses only two-point
errors on that same field, besides the kernel factor,
$$
 \boxed{\displaystyle
 x_b^k\sum_{I,J\ {\rm ordered}} w_N(I,J) B(I,J)
    \le C_k p_{\rm red}\,x_b^h \tau_h
                 \prod_{j=0}^{m-1}H_j(K_{+-}).}                     \tag{2}
$$
The empty product gives the exact kernel-only answer with constant
one at $m=0$. At $h=0,m=1$ equality also holds with constant one.
In particular there is no multiplication of independent gauge
expectations. Summing the left side over all chirality assignments
uses $\binom{k}{k_+}$ copies for each pair of counts before integration
against $d\mu_\beta/Z_0$.

## 2. Rank loss and Taylor expansion

Fix the kernel inclusions. Consider the real polynomial
$$
 P(G)=x_b^{2m}\sum_{I,J\ {\rm ordered}}w_N(I,J)
                           \det_{\mathbb C} T(G;I,J).
$$
Each nonzero determinant monomial uses the $2h_+$ right columns and
$2h_-$ lower rows on disjoint entries, leaving $2m$ upper-left
entries. Hence $P$ is homogeneous of degree $2m$ in the real
coordinates of $G$.

First, $0\le P(G)\le C_k\tau_h\|G\|_w^{2m}$. Indeed apply the
[matching expansion (2)](../overlap_adjoint_20261205/overlap_soft_minors_dec16.md)
with zero residual. Only matchings of size $m$ survive since the
remaining minor at zero needs exactly $h_+,h_-$ labels. Square
using the number of matchings as Cauchy–Schwarz constant. The
matching and a minimizing tree on the remaining labels are a forest,
so the full weight is bounded by the product of the matching weights
times the remaining tree weight. Sum the matched pairs independently,
keeping distinctness between the two endpoints of each pair in the
separated version. The unmatched sum is exactly $\tau_h$. This
uses no orthogonality hypothesis on $G$.

The replacement $G\mapsto G+E_+U+W E_-^*$ leaves each determinant
unchanged by adding right columns to left columns and lower rows to
upper rows. For $\operatorname{rank}_{\mathbb H} L\le j$, the
quaternionic rank of $T(L;I,J)$ is at most $h+j$ in size $h+m$.
Thus for $j<m$ the derivatives of $P$ at $L+E_+U+W E_-^*$ of
every order strictly below $2(m-j)$ vanish. Indeed in the complex
column expansion a perturbation of degree less than $2(m-j)$
leaves more than $2(h+j)$ unperturbed columns, hence contributes
zero. This loss counts two complex columns per missing line.

For $m>0$ the top derivative is constant. On directions $G_1,\ldots,
G_{2m}$ of seminorm at most one, it equals
$$
 \sum_{S\subseteq\{1,\ldots,2m\}}(-1)^{2m-|S|}
                 P\left(\sum_{i\in S}G_i\right).
$$
This follows by retaining precisely the terms using every direction
once. Its absolute value is at most $C_k 2^{2m}(2m)^{2m}\tau_h$.
By rescaling, the bound for arbitrary directions gains the product
of their seminorms. A direction of zero seminorm can be multiplied
by any real scalar while staying in the unit ball, so the derivative
vanishes in that case.

Write $d_j=\sqrt{H_j(G)}$ and choose $Z_j=L_j+E_+U_j+W_j E_-^*$
with the required rank and $\|G-Z_j\|_w\le d_j+\epsilon$.
Start at $G$ and descend through $j=m-1,\ldots,0$.
At stage $j$ the derivative has order $r=2(m-1-j)$ and is evaluated
at a point $Y$ in the convex hull of $G,Z_{m-1},\ldots,Z_{j+1}$.
With previously inserted directions fixed, Taylor's formula gives
$$
 D^rP(Y)=\int_0^1(1-t)\,
 D^{r+2}P(Z_j+t(Y-Z_j))[Y-Z_j,Y-Z_j,\,\cdot\,]\,dt .
$$
Both initial terms vanish by the rank loss. The new evaluation point
is in the enlarged hull, and $\|Y-Z_j\|_w\le2(d_j+\epsilon)$
because the $d_j$ are nonincreasing. The top derivative estimate
therefore bounds $P(G)$ by
$C_k\tau_h\prod_{j=0}^{m-1}(d_j+\epsilon)^2$.
Let $\epsilon$ decrease to zero and take $G=K_{+-}$. Multiplication
by $p_{\rm red}x_b^h$ proves (2). The argument does not assume
attainment of any weighted minimum.

## 3. No repeated inverse pole is required

Let $s_l$ be the squared quaternionic singular values of $G$, sorted
in decreasing order. Truncating the singular value expansion gives
$H_j(G)\le x_b^2\sum_{l>j}s_l$, since every edge weight is at most
one. For $r\ge1$,
$$
 \prod_{j=0}^{r-1}H_j(G)
 \le x_b^{2r}\prod_{j=0}^{r-1}\sum_{l>j}s_l
 \le r!\, e_r((x_b^2 s_l)_l).                                       \tag{3}
$$
To see the last step, after any ordered choice of $j$ distinct indices
the sum on the unused indices is at least the tail after deleting the
largest $j$. Apply this at each extension in the ordered distinct sum.
For $G=K_{+-}$ each nonzero $s_l=(1-v_l)/v_l$ occurs once per
positive quartet with squared singular value $v_l$ in $(0,1)$.
After multiplying (3) by $p_{\rm red}=\prod_{v_l>0}v_l$, each term
uses $(1-v_l)$ on the selected quartets and $v_l$ on the others.
There is no remaining denominator. A smooth spectral contraction
of $K_{+-}$ obeys the same upper bound. The factor $x_b^h$ counts
the forced kernel lines, including fields with nonzero chiral index.

For example, at $m=2$ a single very large rank-one term in $G$ may
be removed completely in $H_1$ while the actual coherent weighted
norm controls $H_0$. A square of the uncorrected pair norm would
allow this term to enter twice. Equation (2) keeps the spatial
weights even when the unweighted bound (3) is large.

## 4. A cubic bound using only the low inverse

Use $K_{\le d}=\phi(\Gamma D/d)K$ of
[smooth bands §§1–3](../overlap_adjoint_20261205/overlap_smooth_bands_dec16.md),
$\Gamma$ the chirality, $1/N\le d\le1$. This smooth even cutoff
equals one through $d$ and vanishes from $2d$ on in singular value.
Only the inverse is cut. For the cubic weight there is a bound
on every admitted field,
$$
 \boxed{\displaystyle
 \|(K-K_{\le d})_{+-}\|_w^2 \le \frac{C_\phi}{N d^5}.}                \tag{4}
$$
Indeed write $B_t$ for the dyadic band at $t=2^q d<1$ and $n(4t)$
for the complex rank on $0<|D|\le4t$. Its full squared norm with
**no** chord weight costs at most $C_\phi n(4t)/(Nt)^2$ after
including $x_b^2$, since the operator norm is at most $C_\phi/t$.
Its fourth-power cost with $L=1$ is at most
$C_\phi n(4t)/(Nt)^6$ by the single-band estimate there. Explicitly
the position sum in that proof costs
$$
 N^{-4}+\sum_{j\ge0}2^{-4j}\min(1,(2^j/(Nt))^6)
 \le C (Nt)^{-4}
$$
by summing $2^{2j}/(Nt)^6$ up through $2^j\le Nt$ and $2^{-4j}$
above. Interpolation by Hölder with exponents $4$ and $4/3$ gives
$$
 \|(B_t)_{+-}\|_w^2\le
 C_\phi\left(\frac{n(4t)}{(Nt)^2}\right)^{1/4}
        \left(\frac{n(4t)}{(Nt)^6}\right)^{3/4}
 = C_\phi\frac{n(4t)}{(Nt)^5}.
$$
The one quaternionic block costs at most the full complex squared
norm. Sum the square roots over bands with $n(4t)\le12V$ to get (4).
For instance $d=N^{-1/6}$ gives cost at most $C_\phi N^{-1/6}$.

On the event $\mathcal G$ of
[pressure cutoff (1)](../overlap_adjoint_20261205/overlap_pressure_cutoff_dec16.md)
with $B=1$ and $s=\beta^{-221/220}$, this improves to
$$
 \|(K-K_{\le d})_{+-}\|_w^2
 \le C_\phi\left(\frac{s}{\beta N d^5}+N^{-1/6}\right).               \tag{5}
$$
For bands with $4t\le N^{-1/6}$ use $n(4t)\le CVs/\beta$.
For all other bands use $12V$ starting at $t>N^{-1/6}/4$.
The two geometric sums of square roots give (5) by squaring.
At $d=L_N N^{-1/5}\beta^{-441/1100}$, $L_N\ge1$, $d\le1$,
the parentheses equal $L_N^{-5}+N^{-1/6}$.

Take $\eta$ equal to the right side of (4) everywhere or of (5)
on $\mathcal G$. In (2) one may replace the product, up to a fixed
factor absorbed in $C_k$, by
$$
 \boxed{\displaystyle
 \sum_{r=0}^m \eta^{m-r}
        \prod_{j=0}^{r-1}H_j\big((K_{\le d})_{+-}\big).}              \tag{6}
$$
Indeed each $H_j(K_{+-})$ is at most twice the corresponding low
error plus $2\eta$ by the triangle inequality. In the product
expansion any $r$ low factors are bounded by the first $r$ because
these factors decrease with $j$. Each such term still satisfies
(3) at its own order.

For (5) integrate this upper bound on $\mathcal G$ in the original
measure. On $\mathcal G^c$ the **original** left side of (2)
integrates in vacuum units to at most $k_+!k_-!e^{-Vs}$. Indeed
drop the spatial weight, then use the full summed minor identity
and the positive coefficient argument of
[coherent cutoff §3](../overlap_adjoint_20261205/overlap_coherent_cutoff_dec16.md).
The unordered sum at order $k$ times $x_b^k$ is bounded by the full
mass polynomial evaluated at $x_b$. Pressure cutoff (1) applies at
$y=1$. This reasoning never divides by the vacuum on a fixed field.

Thus a sufficient low-mode test for bounded cubic moments at fixed
order is boundedness, in units of $Z_0$, of the integral of
$p_{\rm red} x_b^h\tau_h$ times (6) over each balanced sector
on $\mathcal G$. By [opposite-parity pairs](pairs.md) it suffices
to use the separated version. By [visibility (1)](visibility.md)
the test would then force decay of the corresponding terminal
coefficient. Uniform control of this last low-mode integral is open.
No necessity of this approximation test or physical mass tuning is
asserted.

## Replay

I ran [check_minors.py](check_minors.py) with Python 3.14.3 using
the flags -I -B. On full complex representations of quaternionic
fixtures with noncommuting phases it verified 324 kernel shifts,
29 unweighted sums, 58 weighted sectors and 298 Taylor polynomials
at rank-deficient blocks. The checker keeps the unnormalized kernel
columns of length two on both sides, hence the same compensating
factor $4^h$ throughout. It also verified 1,848 distinct spectral
sums and 150 band power checks. These finite checks concern the
algebra and scale estimates. They do not evaluate the low-mode
gauge integral.

Signed by OpenAI Codex GPT-6 **/root/minor_review** under Li Botao.
