# Linear kernel error and quadratic trace error for a smooth spectral function

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **4bad2d64ec7c281518b6a2f71ac36542a392dacb**.

## 1. Two estimates on one event

Use [the momentum trace (1)–(2)](overlap_momentum_trace_dec13.md)
**91f4a6c1681606ccdc75c2fa8e0da525261d2b0c** and [all ranks (1)–(3)](overlap_all_rank_inverse_dec13.md)
**225d9ac643890565229223ee7e157bb6db3b8901** at zero operator mass on their common
event. Keep the thermal adjoint half overlap $D$ with
original smooth gauge collar, positive Majorana exponent,
periodic links and spatial spin, antiperiodic time.
Thus $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ belongs
to a fixed compact positive interval and
$u_0=\sqrt{\log\beta/\beta}$. Put $A=\mathrm{chir}\,D$,
$B=A^2=D^\dagger D$ with every slot retained.
The free operators act on the copies for multiplication
by $F$ with $FF^\dagger=1$. Use $R=AF-F A_{\rm f}$.
The free scalar symbol of $B_{\rm f}$ is $v(p)$.

Fix $u_0\le h\le1$ and let $t$ run through $h,2h,4h,\ldots$
ending at the first value at least one. Take a real twice
continuously differentiable function $g$ on $[0,1]$ and,
for each such $t$, a bound $D_t$ such that

$$
 |g(v)|+(t^2+v)|g'(v)|+(t^2+v)^2|g''(v)|\le D_t
 \quad\begin{cases}
       0\le v\le1 & (t=h),\\
       t^2/16\le v\le1 & (t>h).
      \end{cases}                                                   \tag{1}
$$

Write
$G(z)=V^{-1}\sum_{p\ {\rm thermal\ grid}}e^{\mathrm i p\cdot z}g(v(p))$.
With trace norm $\|\cdot\|_1$ on the indicated spaces,

$$
 \boxed{\begin{aligned}
 &\frac1V\|g(B)-F g(B_{\rm f})F^\dagger\|_1
     \le C u_0\sum_{t\ {\rm scales}} t^3 D_t,\\
 &\sup_z\frac1V\sum_{x\ {\rm sites}}
    \|g(B)(x+z,x)-\eta(x,z)P(x+z,x)G(z)\|_1
     \le C u_0\sum_{t\ {\rm scales}} t^3 D_t,\\
 &\left|\frac1V\operatorname{Tr}g(B)-12G(0)\right|
     \le C u_0^2\sum_{t\ {\rm scales}} t^2 D_t .
 \end{aligned}}                                                      \tag{2}
$$

Use all centered displacements, the seam sign $\eta$
and the ordered adjoint transport $P$ times spin identity.
All three inequalities hold in expectation with absolute
values and supremum inside, under the original sea at
any mass in $[0,1]$, the coefficient laws through
$j_{\rm f}(1/2)$ and the terminal top at zero in its own
normalization. The same event works for every $h,g$.

## 2. Coupling the signed eigenvalues

Choose orthonormal eigenbases of $A,A_{\rm f}$ with
eigenvalues $a,b$ respectively. For a physical basis
vector labeled $i$ and a free one labeled $j$ with
these eigenvalues, including all multiplicities, we have

$$
 R^i{}_{j}=(a-b)F^i{}_{j},\qquad
  (R A_{\rm f}^{-1})^i{}_{j}=\frac{a-b}{b}F^i{}_{j}.
$$

Here $b\ne0$ by the free thermal gap. Let $P_t,E_t$
project onto the physical and free bands $t/2<|a|\le t$
and $t/2<|b|\le t$ respectively, including all smaller
values in the first band $t=h$. The count of all ranks §4
and the per-momentum estimates give

$$
 \begin{aligned}
 \operatorname{rank}P_t&\le C Vt^4,\qquad
                 \|E_t F^\dagger\|_{\rm HS}^2\le C Vt^4,\\
 \|R E_t\|_{\rm HS}^2&\le C V u_0^2 t^4,\qquad
       \|P_t R A_{\rm f}^{-1}\|_{\rm HS}^2\le C V u_0^2 t^2 .
 \end{aligned}                                                       \tag{3}
$$

Indeed the free band contains at most $C Vt^4$ momenta.
The second and third estimates sum the first line of
momentum trace (2) over those momenta. The last applies
all ranks (1) at $k=\operatorname{rank}P_t$. The rank of
$E_t$ itself would have an extra factor of the number
of copies.

Partition the pairs of bands into two disjoint groups.

* For a free band at $t$, take all physical bands with
  upper end at least $t/2$. This is a rectangular set
  of entries. Either $|a|\ge t/4$ or the first physical
  band is included. In the latter case $t=h$ or $2h$.
* For a physical band at $t$, take all free bands with
  upper end strictly above $2t$. In particular $|b|>2t$
  and $|a|\le t$ there.

In the first group at $t=2h$ we will use $D_h$ instead
of $D_{2h}$, since the first physical band includes
zero. Write $\widehat D_t=D_h$ there and $D_t$ otherwise.
For either of the sums in (2) this substitution costs
only a fixed factor, including when the list has one term.

## 3. Matrix and scalar differences

For the first group one has

$$
 \begin{aligned}
 |g(a^2)-g(b^2)|&\le C\widehat D_t |a-b|/t,\\
 |g(a^2)-g(b^2)-g'(b^2)(a^2-b^2)|
              &\le C\widehat D_t |a-b|^2/t^2.
 \end{aligned}                                                       \tag{4}
$$

For $|a|\le2t$ apply (1) along the squared interval
and use $|a+b|\le3t$. For $|a|>2t$ use
$|a-b|\ge |a|/2>t$ to bound both values and the linear
term. In the second group use the bounds $2D_t$ and
$C D_t |a-b|^2/b^2$ respectively. Indeed
$|a-b|/|b|\ge1/2$ and $b^2|g'(b^2)|\le D_t$.

Apply these estimates first to
$g(B)F-Fg(B_{\rm f})$. In each first-group rectangle
its Hilbert–Schmidt norm is at most
$C\widehat D_t\|R E_t\|_{\rm HS}/t$ by (4).
On the right multiply by $E_t F^\dagger$, paying its
Hilbert–Schmidt norm to obtain a trace norm. By (3)
the result costs at most $C V u_0 t^3\widehat D_t$.
In each second-group rectangle the Hilbert–Schmidt
cost is at most $C D_t\|P_t R A_{\rm f}^{-1}\|_{\rm HS}$
by the separation. Multiplication on the right by
$F^\dagger$ is contractive and the rank is at most
$\operatorname{rank}P_t$. Thus its trace norm costs
at most $C V u_0 t^3 D_t$. Summing proves the first
line of (2), using $FF^\dagger=1$.

For the scalar trace, momentum trace (2) gives
$\operatorname{Tr}F g(B_{\rm f})F^\dagger=12 V G(0)$.
Subtract the linear term
$\operatorname{Tr}g'(B_{\rm f})F^\dagger(BF-FB_{\rm f})$.
In the eigenbases this subtracts $g'(b^2)(a^2-b^2)$
from each scalar difference before weighting by
$|F^i{}_{j}|^2$ and summing over both bases.
The linear term costs at most

$$
             C V u_0^2\sum_{t\ {\rm scales}} t^2 D_t
$$

by momentum trace (2) at each free momentum and (1).
The absolute remainders summed in each first rectangle
cost at most $C\widehat D_t\|R E_t\|_{\rm HS}^2/t^2$,
and in each second rectangle at most
$C D_t\|P_t R A_{\rm f}^{-1}\|_{\rm HS}^2$.
Use (3) and sum to get the last line of (2).

## 4. All displacements

For any matrix the sum of its block trace norms along
one displacement is at most the matrix trace norm:
pair with a norming contraction on each selected block
followed by translation back. It remains to compare
the blocks of $F g(B_{\rm f}) F^\dagger$ with the
transported scalar kernel. These blocks are exactly

$$
              \eta(x,z)G(z)F(x+z)F(x)^\dagger
$$

including spin identity in the rows. By telescoping
using [color resolution (1)](overlap_color_resolution_dec13.md)
**9e1b00a10c0d3b3d6d1eb0931b0969a01174264d** along the ordered lift, replacing
$F(x+z)F(x)^\dagger$ by $P(x+z,x)$ costs
$C u_0 |z|_1$ in site-mean trace norm before the
Fourier factor.

We have $|z|_1 |G(z)|\le C\sum_{t\ {\rm scales}}t^3D_t$.
Indeed, translate the grid one step along a largest
displacement component for $z\ne0$. The exponential
changes by a factor whose difference from one has
modulus at least $c|z|_1/N$. The free $s(p)=\sqrt{v(p)}$
is Lipschitz by [kinetic spectrum §2](overlap_kinetic_spectrum_dec13.md)
**dfae51d569e0885d108758286462073bf21f7a45**, and $|\nabla v|\le C s$. On a segment
of length $2\pi/N$ from a point in the free band at
$t>h$, $t/4\le s\le2t$ eventually since $Nh\to\infty$.
On the first band use only $s\le2t$. Thus
$g(v(p))$ changes by at most $C D_t/(Nt)$ using (1).
Sum over the starting momenta with the free count in
(3), also valid across the temporal half shift.
This proves the Fourier estimate and the second line
of (2).

Off the event the three left sides of (2) cost at
most $C D_h$ by the full dimension and row identity.
This is absorbed in expectation using the first scale
of each sum and the failure bound in all ranks §4.
The argument controls differences of the indicated
observables. It does not bound a pole at a zero eigenvalue.

[Exact checks](check_overlap_smooth_comparison_dec13.py)
test the disjoint rectangles, signed Taylor estimates,
trace cancellation and the choice of scale at zero.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
