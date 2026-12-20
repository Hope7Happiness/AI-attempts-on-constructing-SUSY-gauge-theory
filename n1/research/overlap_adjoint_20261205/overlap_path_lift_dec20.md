# A Hermitian extension with a fourth-power remainder on the physical gauge event

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**3b406b13ce754b73f3da17b249a471f61a8f1258**.

## 1. The extension

Use the site norms $|\,\cdot\,|_p$, length $R$, small parameters
$\alpha,\epsilon$ and periodic row $F$ of
[color rows (1)](overlap_path_rows_dec20.md) at
**d4312f41686e59c2fe91e03d5d6bf9fc92c88858** on the event
$\mathcal E$ of [translated tails (2)](overlap_path_law_dec20.md).
Thus $FF^\dagger=1$ on physical spinors, with spin identity
on all rows. Use $N=32\cdot3^i$, $V=N^4$, $\ell=1+\log\beta$,
$\alpha=\sqrt{\ell/\beta}$, $\epsilon=\ell^{33/4}\beta^{-5/8}$,
$1/(2\epsilon)<R\le1/\epsilon$. All operators on the copies
use periodic space and antiperiodic time for spinors.

For a straight segment $I$ from $x$ to $y$ put $P_x=F(x)^\dagger F(x)$
and on the common copy space set
$$
 K_I=F(x)^\dagger O(x,y)F(y)+(1-P_x)(1-P_y),\qquad W_I=K_I-1 .
$$
The two summands have orthogonal initial supports and orthogonal
ranges. Hence $\|K_I\|\le1$. Reversal gives the adjoint and
$K_I F(y)^\dagger=F(x)^\dagger O(x,y)$. With
$D_I=F(x)^\dagger O(x,y)-F(y)^\dagger$ one has
$$
 \begin{aligned}
 W_I&=D_I F(y)-(P_x-P_y)(1-P_y),\\
 \|P_x-P_y\|_{\rm HS}&\le2\|D_I\|_{\rm HS},\qquad
 \|W_I\|_{\rm HS}\le3\|D_I\|_{\rm HS}.
 \end{aligned}                                                       \tag{1}
$$
The middle inequality follows by comparing the two isometries
$F(x)^\dagger O(x,y)$ and $F(y)^\dagger$. The norm of $D_I$
is the transport error in color rows (1), and is always at most
$2\sqrt3$ in Hilbert–Schmidt norm. If $I$ splits at $z$ into
$J,L$ in that order, then
$$
 W_I-W_J-W_L=
       D_J\big(O(z,y)F(y)-F(z)\big)+(P_x-P_z)(P_y-P_z).              \tag{2}
$$
Thus the defect of addition is bounded by
$5\|D_J\|_{\rm HS}\|D_L\|_{\rm HS}$. No multiplicativity of
the complementary transports is used.

In one direction let $Y$ denote multiplication by $W_e$ on
its outgoing bonds. For dyadic $h\le R$, let $Y_h$ be its
forward sliding mean over $h$ bonds. On $\mathcal E$,
$$
 Y_h=G_h+L_h,\qquad
 |G_h|_\infty\le C\ell\alpha/\sqrt h,\qquad
                        |L_h|_4\le C\ell^3\epsilon .                \tag{3}
$$
Indeed the top $W_I/h$ satisfies (3) by (1). For each pair
in (2) at parent length $k$ bound the product of the clipped
parts by $C\ell^2\alpha^2 k$. All remaining terms have fourth
mean norm at most $C\ell^2 k\epsilon$ by bounding one remainder
in fourth mean and the other factor absolutely, using the radial
clipping of color rows §1. The shifts of the two starts preserve
the site means. At each depth the parent lengths sum to $h$.
There are at most $C\ell$ depths, so division by $h$ gives an
additional uniform bound $C\ell^3\alpha^2$ and a fourth mean
bound $C\ell^3\epsilon$. Since $\ell^2\alpha\sqrt R=o(1)$
this proves (3). For the single-bond array we also have
$$
                         |Y|_8^2\le C\ell^2\epsilon .              \tag{4}
$$
Use the full bound $|Y|_\infty\le C$, the $h=1$ estimate of
color rows (1) in (1) here and $|L|_8^2\le |L|_\infty |L|_4$
for its radially clipped remainder.

Let $H$ be the physical Hermitian Wilson kernel of
[the November stencil and gap (2)](plaquette_low_mode_count.md)
and $\Gamma$ spin chirality. On the copies form $\widetilde H$
by using $K_e$ in all forward hops and its adjoint in reverse,
retaining the spin seams. The result is Hermitian, of norm at
most seven by orthogonality of the complementary spin projections.
It satisfies $\widetilde H F^\dagger=F^\dagger H$. Let $H_{\rm f}$
be the same free kernel on all copies. Fix a real smooth compactly
supported function $f$ equal to $\operatorname{sign}$ on
$1/\sqrt2\le |x|\le7$. Put
$$
 \widetilde A=(\Gamma+f(\widetilde H))/2,\qquad
 A_{\rm f}=(\Gamma+f(H_{\rm f}))/2 .
$$
The original $A=\Gamma D$ uses the **exact** half overlap with
$D=(1+\Gamma\,\operatorname{sign}H)/2$. The physical and free
gaps give
$$
 \widetilde A F^\dagger=F^\dagger A,\qquad
                      A_{\rm f}=\Gamma D_{\rm f}.                  \tag{5}
$$
The auxiliary complement can have zero Wilson spectrum. Only its
smooth extension enters the estimates.

## 2. Two weighted comparisons

Let $\rho=\ell^5\epsilon$, $\rho\le t\le1$,
$\Lambda=|A_{\rm f}|+t1$ and $E_{2t}=\mathbf1_{\{|A_{\rm f}|\le2t\}}$
on all copies. Use $\|\cdot\|_p$ for Schatten norms on the
entire space, and unadorned norm for operator norm. Then
$$
 \boxed{\begin{aligned}
 \Lambda^{-1/2}(\widetilde A-A_{\rm f})\Lambda^{-1/2}&=G+L,\qquad
 G=G^\dagger,\quad L=L^\dagger,\\
 \|G\|&\le C\ell^2\alpha/\sqrt t,\qquad
                    \|L\|_4\le C V^{1/4}\rho ,\\
 \|\Lambda^{-1/2}(\widetilde A-A_{\rm f})E_{2t}\|_2
 &\le C\sqrt{Vt^4}\left(\ell^2\alpha+\rho/\sqrt t\right).
 \end{aligned}}                                                      \tag{6}
$$
In particular no constant depends on the number of color copies.

For a block multiplication $M$ and a free translation $S$
use the scalar symbol $q(p)=|D_{\rm f}(p)|\ge c|p|$ of the
[thermal count §2](../joint65_20261211/thermal_mass_response_dec12.md).
The diagonal of $E_{2t}$ is at most $Ct^4$ times identity.
The site diagonal of $\Lambda^{-4}$ is at most $C\ell$ times
identity by summing over dyadic bands down to $t$. Thus
$$
 \begin{aligned}
 \|M S E_{2t}\|_2&\le C\sqrt{Vt^4}\,|M|_2,\\
 \|\Lambda^{-1/2}M S\Lambda^{-1/2}\|_4
                            &\le C(V\ell)^{1/4}|M|_4 .              \tag{7}
 \end{aligned}
$$
For the second bound move the translation through the right
weight. Factor $M=U |M|^{1/2}|M|^{1/2}$ by polar decomposition
and use Schatten Hölder at exponents eight and eight. For either
positive part $B=|M|$ or $|M^\dagger|$ use
$$
 \begin{aligned}
 \|B^{1/2}\Lambda^{-1/2}\|_8^8
       &\le\operatorname{Tr}(B^4\Lambda^{-4})
                 \le C\ell V |M|_4^4.
 \end{aligned}
$$
The first inequality is the positive matrix trace inequality
$\operatorname{Tr}(Y^{1/2}XY^{1/2})^4\le\operatorname{Tr}(X^4Y^4)$
for $X,Y\ge0$. Directly,
$\operatorname{Tr}(XY)^4\le\|(XY)^2\|_2^2
 \le\|XY\|_4^4=\operatorname{Tr}(X^2Y^2)^2
 \le\|X^2Y^2\|_2^2=\operatorname{Tr}X^4Y^4$
by trace Cauchy–Schwarz and Hölder. The last site bound uses
$\operatorname{tr}B(x)^4\le\|M(x)\|_{\rm HS}^4$.

## 3. The hopping perturbation

Write $J=\widetilde H-H_{\rm f}$. This is a fixed sum of the
terms $YS$ from (3) times spin matrices, where $S$ is the free
shift by one step in the outgoing direction. With $S$ acting by
forward evaluation, $Y_h-Y_{2h}=(Y_h-S^hY_h S^{-h})/2$. Telescope
from one through $R$, using (3) **at each scale**. The $L_h$
terms and their translates give multiplication with fourth mean
norm at most $C\ell^4\epsilon$ before the final shift. Use (7)
on the two sides, or $\|\Lambda^{-1/2}\|\le t^{-1/2}$ on the
left and (7) on the right for the last line of (6).

For the $G_h$ terms write the difference as
$(1-S^h)G_h+S^hG_h(1-S^{-h})$. Fourier multiplication gives
$$
 \|(1-S^{\pm h})\Lambda^{-1/2}\|\le C\sqrt h,\qquad
                  \|(1-S^{\pm h})E_{2t}\|\le C\min(1,ht).
$$
Use (3) to obtain operator norm $C\ell\alpha/\sqrt t$
with both weights at each scale. With $E_{2t}$ on the right
instead, use the first line of (7) and
$\min(1,ht)/\sqrt{ht}\le1$. This costs at most
$C\sqrt{V t^4}\ell\alpha$ per scale. The unpaired $G_R$
obeys the same bounds since $Rt\ge1$ eventually.
Summing at most $C\ell$ scales proves (6) for $J$ with constants
enlarged, since $\ell^{4+1/4}\epsilon\le\rho$.

## 4. Passing to the sign on the physical subspace

Expand $\exp(\mathrm i v\widetilde H)-\exp(\mathrm i vH_{\rm f})$
once in $J$ with both exterior exponentials free. Precisely,
put $U(w)=e^{\mathrm i w H_{\rm f}}$,
$\widetilde U(w)=e^{\mathrm i w\widetilde H}$. Twice integrating
the derivative of the mixed product gives
$$
 \begin{aligned}
 \widetilde U(v)-U(v)
 &=\mathrm i\int_0^v U(v-w)J U(w)\,dw\\
 &\quad-\int_0^v\!\int_0^w
      U(v-w)J\widetilde U(w-z)J U(z)\,dz\,dw .
 \end{aligned}
$$
This formula uses oriented integrals for negative $v$.
The free exponentials commute with both weights and the free
band. The first line thus uses §3.

For the second line write $J\widetilde U(b)J$ as a sum over
its two hop directions and a centered displacement between the
intermediate sites. A block of $\widetilde U(b)$ at graph
distance $l$ is bounded in operator norm by
$$
              m_l(b)=\min\left(1,
                       \sum_{\substack{j\ge l\\\rm series\ terms}}
                                           (7|b|)^j/j!\right).
$$
This follows from nearest-neighbor propagation and unitarity.
The sum of these bounds over displacements is at most
$C(1+|b|)^4$. Indeed through $l\le 14e|b|+1$ use the volume
bound, and afterwards the tail is at most $2^{1-l}$ by the
factorial lower bound. Each fixed displacement gives one block
multiplication times a free translation, including the spin
seam in that translation and compensating by a site sign
if necessary. Its fourth mean norm is at most
$C m_l(b)\ell^2\epsilon$ by (4), Hölder on sites and the two
translated bond multiplications on either side. Apply (7)
to get a fourth Schatten norm bound after both weights of
$C(1+|b|)^4(V\ell)^{1/4}\ell^2\epsilon$. With $E_{2t}$ on the
right the Hilbert–Schmidt bound is
$C(1+|b|)^4\sqrt{Vt^4}\ell^2\epsilon/\sqrt t$ by (7).

Use Fourier inversion of $f$, writing
$f(x)=\int\widehat f(v)e^{\mathrm i v x}\,dv$.
All the resulting factors are integrable against
$|\widehat f|$ by repeated integration by parts. This proves
(6) after taking the Hermitian parts in the first line,
since the total difference is Hermitian. The last line concerns
the total difference before any decomposition.

[Exact checks](check_overlap_path_lift_dec20.py) cover the two
complementary projections, the ordered defect, shifts, fourth
traces, Duhamel coefficients and dimension factors.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
