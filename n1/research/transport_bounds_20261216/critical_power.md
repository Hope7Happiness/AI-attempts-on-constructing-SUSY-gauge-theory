# The separated quadratic test fails at every positive even order

16 December 2026. Human operator Li Botao. OpenAI Codex GPT-6 /root,
with parallel suggestions by /root/scope and /root/minor_review.
[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, C14 and C18 at D02.
Input main 26b129885a391399e506eb9781f6badb5f4d6e26.

Keep precisely [the position test](visibility.md), now using
$w(t)=t^2$ as in [pair insertion (1)](pairs.md). In particular
$A_k^{\rm sep}$ sums over **ordered** line lists, both chiralities,
all colors and pairwise distinct sites. The positive thermal adjoint
Majorana measure uses the full smooth gauge collar, $V=N^4$, $N=32b$,
$b=3^i\ge3$, $x_b=2/(b+1)$, $\beta/\log N$ in a fixed compact positive
interval and the original massless vacuum division. We obtain

$$
 \boxed{\displaystyle
 \liminf_{N\to\infty}\frac{A_2^{\rm sep}}{\log\beta}
       \ge 24\cdot64^2=98304 ,
 \qquad
 \liminf_{N\to\infty}\frac{A_k^{\rm sep}}{\log\beta}>0
             \quad(k\ge2\ {\rm fixed\ even}).}                       \tag{1}
$$

Thus the uniform separated $C^2$ test with a single constant for
arbitrarily small support gaps is impossible at **each** such order.
Indeed the [order criterion (1)](../overlap_adjoint_20261205/overlap_contact_order_dec15.md)
would bound the shortest squared chord moment off all diagonals, which
dominates the quadratic tree weight there. The obstruction does not
exclude the separated cubic tree test or prove divergence of any transported
word. It concerns the positive physical position readings themselves,
independently of the quotient comparison in [the smooth split](overlap/README.md).

## 1. A lower bound without diagonal contributions

Let $U_j$ multiply by $\exp(8\pi i X_j)$ for the physical site coordinate
$X_j$ in direction $j$ and put $\delta=8\pi/N$. Write
$\nabla_j B=[U_j,B]/\delta$, acting also between copies with the same
site characters. For every pair of sites
$$
 \frac1{16}\sum_{j=1}^4|U_j(X)-U_j(Y)|^2\le t_{XY}^2 .
$$
For unclipped squared chord below one use
$|a^4-b^4|\le4|a-b|$ on the unit circle. Otherwise use the bound
four per direction. The left side is zero on the exact diagonal.

On invertible fields write $K=D^{-1}-1$ and let
$D_m=D+m(1-D)$ at a positive comparison mass $m<1/2$. Set
$$
 K_m=\frac{D_m^{-1}-(D_m^{-1})^*}{2(1-m)}
       =K(1-m^2 K^2)^{-1}.
$$
Indeed $D_m^{-1}=(1+K)(1+mK)^{-1}$ and $K^*=-K$ by the overlap
circle. The first definition applies everywhere.
The derivative of $s/(1+m^2s^2)$ on the real axis has absolute
value at most one. In an eigenbasis of $-iK$ each commutator entry
is the character matrix entry multiplied by the difference of the
two eigenvalues, or of their images under this function. Thus
$\|\nabla_j K\|_{\rm HS}\ge\|\nabla_j K_m\|_{\rm HS}$.

By [chord differences (1)](../overlap_adjoint_20261205/overlap_chord_differences_dec16.md)
the two opposite-chirality assignments together cost one half the full
complex squared Hilbert–Schmidt sum of the off-diagonal chiral blocks,
with the site weight inside. Singular fields contribute nonnegative
additional terms to the undivided readings. The probability $E_0$ with
density $p_0/Z_0$ is supported on the invertible set. It follows that
$$
 A_2^{\rm sep}\ge
 \frac{x_b^2}{2}\left(\frac{2\pi}{N}\right)^2
       E_0\sum_{j=1}^4\|\nabla_j K_m\|_{\rm HS}^2 .                    \tag{2}
$$
The strength on the left has not been divided by a running soft factor.

## 2. A commutator comparison through a shrinking mass

On the [common rectangle event (1)](../overlap_adjoint_20261205/overlap_rectangle_moments_dec13.md)
use the sitewise [color resolution (1)](../overlap_adjoint_20261205/overlap_color_resolution_dec13.md)
$F$ from free copies into the original space. It preserves spin, commutes
with all $U_j$ and has $FF^*=1$. Its bond errors have squared
Hilbert–Schmidt sum at most $C V u_0^2$ with
$u_0=\sqrt{\log\beta/\beta}$. The probability of this event tends
to one under $E_0$. Subscript $\mathrm f$ denotes the free operator
on the copies, with the same antiperiodic time seam and periodic space.
Put $A=\mathrm{chir}\, D_m$, $R=AF-FA_{\rm f}$ and use $P_p$ for
the free projection onto momentum $p$ on all copies. Take
$u_0\le m<1/2$ and suppress the direction on $\nabla$.

We need the following bounds with constants independent of the number
of copies,
$$
 \|\nabla A\|+\|\nabla A_{\rm f}\|\le C,\qquad
 \|R P_p\|_{\rm HS}+\|(\nabla R) P_p\|_{\rm HS}\le C u_0 .          \tag{3}
$$
Here is a direct verification including the differentiated error.
For the Hermitian Wilson kernel $H$ of [the adjoint extension](../november_majorana_transfer_20261201/adjoint_full_operator_audit.md)
the difference $H F-F H_{\rm f}$ is a sum of eight shifts with bond
error coefficients. The derivative adds at most a unit-modulus bound
per coefficient because the jump of the character on each edge is
at most $\delta$. The squared Hilbert–Schmidt norm after $P_p$ of
a single such shifted multiplication equals $1/V$ times the sum of
the squared block norms, by the normalized Fourier basis on each copy.
Both estimates in (3) therefore hold for $H$ in place of $A$.

Take fixed disjoint contours enclosing the two real spectral intervals
$[-13,-1/\sqrt2]$ and $[1/\sqrt2,13]$ at positive distance from them.
For $G=(z-H)^{-1}$ we have
$$
 GF-FG_{\rm f}=G(HF-FH_{\rm f})G_{\rm f},\qquad
 \nabla G=G(\nabla H)G .
$$
Differentiate the first product. The three terms contain respectively
$\nabla G$, the derivative of the bond error, or $\nabla G_{\rm f}$.
Physical factors at the left are uniformly bounded. On the right
$G_{\rm f}$ preserves $p$ and $\nabla G_{\rm f}$ sends $p$ to
$p+\delta e_j$ with bounded norm. Hence the same two estimates
hold for the resolvent. Integrate with weights $+1,-1$ on the two
contours and use
$A=(1+m)\mathrm{chir}/2+(1-m)\mathrm{sign}(H)/2$ from
[November overlap, lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63).
This proves (3). The contours use the fixed Wilson-kernel gap at every
field, independently of the comparison mass.

Now put $B=A^{-1}$, $B_{\rm f}=A_{\rm f}^{-1}$ and
$S=BF-FB_{\rm f}=-B R B_{\rm f}$. We first claim
$$
 V^{-1/2}\|S\|_{\rm HS}\le C u_0\sqrt{\log(2/m)} .
$$
Partition the absolute spectrum of $A$ into the first band through
$2m$ and subsequent doubling bands with upper ends $t$ until one
is reached. On each band $\|B\|\le 2/t$. The spectral projection
has rank at most $CVt^4$ by
[the count in §4](../overlap_adjoint_20261205/overlap_all_rank_inverse_dec13.md)
and $A^2=m^2+(1-m^2)D^*D\ge D^*D$. That note's equation (1) bounds
the squared Hilbert–Schmidt norm of the projection times $R B_{\rm f}$
by $Cu_0^2 Vt^2$. Summing the squared bounds after multiplication by
$B$ gives the claim.

Differentiating $-B R B_{\rm f}$ now gives
$$
 \nabla S=-B(\nabla A)S-B(\nabla R)B_{\rm f}
                         -S(\nabla A_{\rm f})B_{\rm f}.
$$
The middle product without the leftmost $B$ has squared norm at most
$C u_0^2\sum_p(m^2+|p|^2)^{-1}\le C'V u_0^2$ by (3), the
[free symbol](../overlap_adjoint_20261205/free_anchor.md) and the
four-dimensional grid count. The symbol has a unique zero with
quadratic squared modulus at the origin on the centered Brillouin torus.
Thus using $\|B\|,\|B_{\rm f}\|\le1/m$,
$$
 V^{-1/2}\|\nabla K_m F-F\nabla K_{m,\rm f}\|_{\rm HS}
 \le C V^{-1/2}\|\nabla S\|_{\rm HS}
 \le C (u_0/m)\sqrt{\log(2/m)} .                                    \tag{4}
$$
For the first inequality use
$K_m=(B\,\mathrm{chir}-\mathrm{chir}\,B)/(2(1-m))$.
The physical norm of $\nabla K_m$ equals that of $\nabla K_m F$.
Moreover $\|F\nabla K_{m,\rm f}\|_{\rm HS}$ equals the free norm on
**one** copy. Indeed each momentum maps to just its translate, the
spin multiplier is independent of color and copies, and the trace of
$P_p F^*F P_p$ on each spin is three by the site coisometry.

## 3. The free logarithm

For centered momentum $p$ let $a=-1+\sum_j(1-\cos p_j)$,
$\omega^2=a^2+\sum_j\sin^2p_j$ and $v=(1+a/\omega)/2$.
Direct inversion gives
$$
 K_{m,\rm f}(p)=
 \frac{-i\sum_j\gamma_j\sin p_j}{2\omega[v+m^2(1-v)]}.
$$
Near zero, $a=-1+|p|^2/2+O(|p|^4)$, $\omega=1+O(|p|^4)$ and
$v=|p|^2/4+O(|p|^4)$. Thus the leading term is
$-2i\sum_j\gamma_j p_j/(|p|^2+4m^2)$. Its difference from the symbol
has bounded first derivatives uniformly in $m$. Indeed the numerator
error and derivative are bounded by $C|p|^3,C|p|^2$, and the denominator
error and derivative after the common scalar adjustment are bounded
by $C |p|^2(|p|^2+m^2),C|p|(|p|^2+m^2)$ with both denominators
bounded below by $c(|p|^2+m^2)$. Away from the origin derivatives
are bounded uniformly.

Write $s=|p|^2+4m^2$. Using the four spin and three color coordinates,
the sum of squared derivative norms of the leading term is
$$
 48\sum_{j,l}(\delta_{jl}/s-2p_jp_l/s^2)^2
 =48(4/s^2-4|p|^2/s^3+4|p|^4/s^4).
$$
For $|p|\ge m$ in a fixed small ball this differs from $192/|p|^4$
by at most $Cm^2/|p|^6$. Its integral on the smaller ball of radius $m$
is bounded. The cross term with the bounded derivative error costs
at most $C/s$ in the integrand. Consequently the normalized integral
is $192\cdot2\pi^2(2\pi)^{-4}\log(1/m)+O(1)$.
First and second derivatives of the full smooth symbol are bounded
globally by $C/m^2$ and $C/m^3$. The difference quotient of step
$\delta$ and the thermal-grid cell quadrature thus cost at most
$C/(Nm^5)$ for the squared norm per site. In particular
$$
 \frac1V\sum_j\|\nabla_j K_{m,\rm f}\|_{\rm HS}^2
 =\frac{24}{\pi^2}\log(1/m)+O(1)+O(1/(Nm^5)).
$$

Choose $m=u_0\log\beta$. In (4) the norm error per square root volume
is $O(1/\sqrt{\log\beta})$. The cross error in the squared norm per
volume is bounded. Also
$\log(1/m)=\tfrac12\log\beta-\tfrac32\log\log\beta$ and $Nm^5\to\infty$.
Use only the common event in (2), dropping its nonnegative complement.
Since $Nx_b\to64$, (2) gives the lower coefficient
$\tfrac12(2\pi)^2\,64^2\cdot12/\pi^2=98304$.
Finally [pair insertion (1)](pairs.md) at power two has
$x_b^2 V a_N=(N x_b)^2\ge1$, so induction proves (1).
The result is a lower bound. Low modes could increase it. No subtraction
or estimate of a renormalized interacting continuum limit is asserted.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
