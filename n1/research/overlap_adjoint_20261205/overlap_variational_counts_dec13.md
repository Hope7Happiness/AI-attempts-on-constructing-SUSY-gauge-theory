# A variational lower bound on all dilute physical overlap mass coefficients

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Input main **d835acd92f2a99c03047687a6575687e7d0065c0**.
13 December 2026, Los Angeles. Human operator Li Botao.
OpenAI Codex GPT-6 `/root/overlap`, proof and exact diagnostics.
This extends the one-sided estimate in [adjacent counts §4](overlap_adjacent_counts_dec13.md)
by `/root`, using the endpoint averages of `/root/wilson`,
`/root/wilson_review` and `/root/overlap_review`.

## 1. Result including the first mark

Keep exactly the [physical coefficient laws (1)–(3)](overlap_coefficient_laws_dec13.md)
`cfe0608166ac0852715f81b19fdab8077ea3b58b`. The original thermal
adjoint half overlap has the smooth gauge collar, positive Majorana
exponent, periodic gauge and spatial spin and antiperiodic time spin.
Use $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a fixed compact
positive interval. Write $v_i$ for the squared singular values of $D$
once per quartet, and use subscript $\mathrm f$ for free links.
At each field keep

$$
 \operatorname{Pf}(C[D+m(1-D)])
  =\prod_{i=1}^{3V}[v_i+m^2(1-v_i)]=\sum_{j=0}^{3V}m^{2j}p_{2j},
 \qquad P_{2j}=\int p_{2j}\,d\mu_\beta.
$$

The free mean count $j_{\rm f}(m)$ sums
$m^2(1-v_{i,\rm f})/[v_{i,\rm f}+m^2(1-v_{i,\rm f})]$
over all free quartets. Put
$\alpha_N=V^{-1}\sum_i(1-v_{i,\rm f})/v_{i,\rm f}$.
The free count gives $0<c\le\alpha_N\le C'$ independently
of the cutoff. For every integer $0\le j\le j_{\rm f}(1/2)$
and all sufficiently large $N$,

$$
 \boxed{\displaystyle
 \frac{(j+1)P_{2j+2}}{VP_{2j}}
   \ge \alpha_N-K\left[\frac{(\log\beta)^3}{\beta}
                              +\sqrt{j/V}\right].}                \tag{1}
$$

In particular this holds for $P_2/(VP_0)$ with the square root
zero. Below we also obtain the estimate with
$K_p\beta^{-2p/(2p+1)}$ replacing the logarithmic term including
its constant, at every fixed integer $p\ge3$. Neither estimate
bounds $P_2/P_0$ from above. No assumptions on the interacting
massless gap or on absolute continuity between mass coefficients
are used.

## 2. Variational test without a massless inverse

Let $B=D^\dagger D$. For every complex matrix $Y$ on the complete
fine space define
$$
     \mathcal L(Y)=2\operatorname{Re}\operatorname{Tr}Y
                        -\operatorname{Tr}Y^\dagger B Y .
$$
For every field, including exact kernels, we have
$$
 (j+1)p_{2j+2}\ge p_{2j}
   \left[\tfrac14\mathcal L(Y)-3V-2j\|Y\|\right] .                 \tag{2}
$$

To see this, take any positive monomial contribution to $p_{2j}$
with marked set $S$ of size $j$. Every unmarked $v_i$ is positive.
For a normalized eigenvector $u$ of $B$ with eigenvalue $v_i$,
the contribution of this row to $\mathcal L$ is
$2\operatorname{Re}\langle u,Yu\rangle-v_i\|Y^\dagger u\|^2$.
For $v_i>0$ it is at most $1/v_i$ by completing the square, and
at any $v_i$ it is at most $2\|Y\|$. Summing all rows and counting
four per quartet gives
$$
     \sum_{i\notin S}\frac{1-v_i}{v_i}
         \ge\tfrac14\mathcal L(Y)-2j\|Y\|-(3V-j).
$$
Multiplying by the monomial replaces one unmarked $v_i$ at a time
by $1-v_i$. Each term at the next order arises at most $j+1$
times from positive monomials. Terms produced from zero monomials
are nonnegative and (2) holds also at $p_{2j}=0$.
The matrix $Y$ will be the same for all monomials.

## 3. The symmetric part of the transported quadratic form

Take a site $y$ and let $Q(x)=Q_y(x)$ be the real adjoint
transport average from the [geometric construction §2](../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md).
This is a contraction acting on color with $Q(y)=1$, extended
as a diagonal multiplier on sites. It is distinct from the physical
blocking map, which is unchanged. For the fixed-depth alternative
use $Q=F_1$ of [iterated transport §4](../november_majorana_transfer_20261201/wilson_iterated_transport_dec13.md).
Write $d$ for periodic graph distance and $r=1+d(x,y)$. For a
neighbor $z$ of $x$ let $O(x,z)$ denote the adjoint rotation from
$z$ to $x$, with the spin seam kept in the free hopping factor.
Use the eight-direction maximum
$$
 b_y(x)=\max_{z:\ d(x,z)=1}\|O(x,z)Q(z)-Q(x)\|_{\rm HS}.
$$
Here the Hilbert–Schmidt norm uses all three color components.
At every fixed displacement $x-y$ and $r\le3\sqrt\beta$ the
geometric bound (5) at threshold one gives
$$
  V^{-1}\sum_y b_y(x)^2\le K q^2,\qquad
             q=\frac{\log\beta}{\sqrt\beta}.                      \tag{3}
$$
In the fixed-depth case use instead (7) there with
$q=\beta^{-p/(2p+1)}$ and right side
$K_p(r^{1/p}/\beta+r^2q^2/\beta)$.
Each event fails in its pure gauge law with probability at most
$e^{-Vq^2}$. At larger distances the trivial bound is constant.

We need the color trace **after** both occurrences of $Q$.
Define $u(x)=\operatorname{tr}_{\rm color}Q(x)^\dagger Q(x)$,
so $0\le u\le3$ and $u(y)=3$. Below, free operators on the
right of a partial color trace denote one color copy, still
on all sites and spins. For every scalar column $f(x)$ times
the spin identity, the error obeys
$$
 \left|\operatorname{Tr}_{\rm spin}
 f^\dagger\left(\operatorname{tr}_{\rm color} Q^\dagger B Q
          -\tfrac12(u B_{\rm f}+B_{\rm f}u)\right)f\right|
 \le K\sum_x b_y(x)^2
        \left(\sum_z e^{-c d(x,z)}|f(z)|\right)^2.                \tag{4}
$$
The outer trace is on the four input spins. All constants are
uniform in the column and field. In particular there is no
separate loss here for the deviation of $u$ from three.

Use the [November Wilson stencil, lines 20–49](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L20-L49)
and [safe spectral sign and half overlap, lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63).
Write $H$ for the Hermitian Wilson kernel and $E=H Q-Q H_{\rm f}$.
For every hop, reality gives exactly
$$
 \operatorname{tr}_{\rm color}Q(x)^\dagger O(x,z)Q(z)
  =\tfrac12\left[u(x)+u(z)-\|O(x,z)Q(z)-Q(x)\|_{\rm HS}^2\right].
$$
Since the spin hopping matrices and seam signs agree with the
free ones and the diagonal term is local,
$$
 \operatorname{tr}_{\rm color} Q^\dagger E
       =\tfrac12[H_{\rm f},u]+W,\qquad
 \|W(x,z)\|\le K b_y(x)^2\mathbf1_{d(x,z)=1}.
$$
Here $[H_{\rm f},u]=H_{\rm f}u-u H_{\rm f}$. Also
$\|E(x,z)\|\le K b_y(x)\mathbf1_{d(x,z)=1}$.

On the fixed contour enclosing the positive spectral interval put
$R=(\zeta-H)^{-1}$ and $R_{\rm f}=(\zeta-H_{\rm f})^{-1}$.
The original collar gives $H^2\ge1/2$. Before chirality the
kernel is three times identity minus four unitaries, one per axis
using the two complementary spin factors on opposite shifts.
Thus $\|H\|\le7$.
Use the [uniform exponential contour bounds §3](../joint65_20261211/transported_resolvent_dec12.md)
for both resolvents. The two resolvent identities, without taking
an adjoint of the contour parameter, give
$$
 Q^\dagger R Q=Q^\dagger Q R_{\rm f}
       +R_{\rm f} Q^\dagger E R_{\rm f}
       +R_{\rm f} E^\dagger R E R_{\rm f}.
$$
Now $R_{\rm f}[H_{\rm f},u]R_{\rm f}=[R_{\rm f},u]$.
Taking the partial color trace therefore gives the symmetric
free term $(u R_{\rm f}+R_{\rm f}u)/2$ plus
$R_{\rm f} W R_{\rm f}$ and the traced last term. Tested
between $f^\dagger$ and $f$, both errors obey the right side
of (4). For the first, neighboring exponential convolutions
are comparable by the triangle inequality. For the second use
the bounded norm of $R$ and Cauchy–Schwarz on $E R_{\rm f} f$
and $E R_{\rm f}^\dagger f$ with all input colors. Each squared
norm is bounded by this same sum by exponential decay.
The same bounds allow unit-norm constant spin factors on either side.

Integrating the resolvent gives the same identity with the
stated error for $\operatorname{sign}H$ since its constant
identity term has exactly the stated symmetric form. The safe
sign is a self-adjoint involution by spectral calculus, hence
$2D-1=\mathrm{chir}\operatorname{sign}H$ is unitary. Thus
$$
 B=(D+D^\dagger)/2
   =\tfrac12+\tfrac14(\mathrm{chir}\operatorname{sign}H
                          +\operatorname{sign}H\,\mathrm{chir}).
$$
This proves (4) since spin matrices commute with $Q$.

## 4. A free column with a smooth cutoff

Put $G=B_{\rm f}^{-1}$ with the same spin seam. Both free matrices
here are scalar on spin and color. Indeed the free Wilson symbol before
multiplication by chirality is $d_0+i\sum_\mu\gamma_\mu\sin k_\mu$,
where $d_0=-1+\sum_\mu(1-\cos k_\mu)$. Its squared modulus is
$d_0^2+\sum_\mu\sin^2 k_\mu\ge1$. The symbol of $B_{\rm f}$ is
$$
    \tfrac12\left(1+d_0/\sqrt{d_0^2+\sum_\mu\sin^2 k_\mu}\right).
$$
It is even, real, smooth, strictly positive off the origin and
has quadratic leading term $|k|^2/4$. The thermal grid misses the
origin. Work with the scalar kernel on integer displacements,
using its antiperiodic extension in time and periodic extension
in space. For centered displacement $a=x-y$,
$$
 |G(a)|\le K r^{-2},\qquad |G(a+e_\mu)-G(a)|\le K r^{-3}.         \tag{5}
$$

For completeness, on a smooth dyadic momentum piece at scale $h$
about the origin, derivatives of order $l$ of the localized
reciprocal cost $K_l h^{-2-l}$ by the symbol above. The multiplier
$e^{ik_\mu}-1$ improves this to $K_l h^{-1-l}$. Stop at scale
$1/N$, excising the ball of radius $\pi/(2N)$ smoothly with the
cutoff equal to one by $\pi/N$, changing no sample. Allow also a
smooth periodic outer piece. Each piece has at most $K V h^4$
samples, as does any one translate by grid steps. As in the
[shifted grid calculation §2](../joint65_20261211/transported_resolvent_dec12.md),
taking $l$ finite differences in a largest displacement coordinate
costs at most $K_l N^{-l}$ times the derivative bound per sample,
and gives the multiplier of modulus at least $c d(x,y)/N$
to power $l$. Combining with direct summation bounds each piece by
$K_l h^2(1+h d(x,y))^{-l}$, or $K_l h^3(1+h d(x,y))^{-l}$
with the extra multiplier. Sum for $l\ge 6$ to obtain (5).

Take $1\le L\le1/(8q)$ and a fixed real smooth function $\chi$
on Euclidean four-space, one on the unit ball, zero outside the
radius-two ball and between zero and one. Set
$$
       f_y(x)=\chi((x-y)/L)G(x-y),\qquad
       Y(x,y)=Q_y(x) f_y(x)
$$
using centered differences for the cutoff, and restoring the spin
sign for the original representatives in $G$. Since $Q_y(y)=1$,
$\operatorname{Tr}Y=\operatorname{Tr}G$ with full multiplicities.
By (5), every row and column sum of block norms is bounded by
$K L^2$ by dyadic counting, so $\|Y\|\le K L^2$.

We use the following bound, valid for every column and any
$0\le u(x)\le3$ with $u(y)=3$:
$$
 \left|\operatorname{Re}\operatorname{Tr}_{\rm spin}
               f_y^\dagger u B_{\rm f} f_y -12G(0)\right|
                  \le K L^{-2}.                                  \tag{6}
$$
Write $\chi_y(x)=\chi((x-y)/L)$. Then
$B_{\rm f} f_y=\mathbf1_{x=y}+[B_{\rm f},\chi_y]G(\cdot-y)$.
On the support of $f_y$, the commutator term is a sum over
centered jumps $z$ with the exponentially decaying free kernel,
multiplied by
$$
            (\chi_y(x+z)-\chi_y(x))G(x+z-y)
$$
in the locally lifted coordinates. The scalar free kernel is real
and even on opposite jumps, and temporal wraps act on the product
with the same sign as on the tested column. Contributions from
$|z|>L/8$ are bounded by $K e^{-cL}$ pointwise. For $|z|\le L/8$
the difference vanishes on $|x-y|\le L/2$. Else, on the support
of $f_y$, (5) gives $|G(x-y)|\le K L^{-2}$ and
$|G(x+z-y)-G(x-y)|\le K |z| L^{-3}$ by a coordinate path,
since intermediate points remain at Euclidean distance at least
$3L/8$ from $y$. Here $|\cdot|$ denotes Euclidean length.
The linear part of the cutoff difference times $G(x-y)$ cancels
between $z$ and $-z$. The Taylor remainder times $G(x-y)$
and the first difference times the change in $G$ are each
bounded by $K |z|^2 L^{-4}$. Summing the kernel therefore costs
$K L^{-4}$ pointwise. The sum of $|f_y|$ is at most $K L^2$.
These bounds prove (6) without differentiating $u$.

## 5. The averaged form and the original coefficient law

In (4) apply $f=f_y$ and sum over $y$. At $r\le3\sqrt\beta$
the exponential convolution there is bounded by $K r^{-2}$
by (5) and the triangle inequality. At larger $r$ it is bounded
by $K e^{-c' r}$ since the support has graph radius at most
$4L\le1/(2q)$. Each dyadic shell $R\le r<2R$ contains at most
$K R^4$ displacements. Thus (3) bounds the total error per volume
by $K q^2(1+\log\beta)$ plus an exponentially small tail. In
the fixed-depth case the shell sum is bounded by
$$
 K_p\left[\beta^{-1+1/(2p)}+q^2\right]
$$
if summed all the way to $3\sqrt\beta$. To retain the stronger
power, sum only to $r\le 1/q$ and use the exponential tail from
the same support bound for $r>1/q$. This gives
$K_p[\beta^{-1}q^{-1/p}+1/\beta]\le K'_p q^2$.
In particular the geometric case works with error
$K(\log\beta)^3/\beta$ and the fixed-depth case with
$K_p q^2$. Denote the respective error without its constant by
$\varepsilon$.

By (4) and (6) the full test satisfies
$$
  \operatorname{Tr}Y^\dagger B Y
   \le\operatorname{Tr}G+K V(L^{-2}+\varepsilon),
  \qquad
  \frac{\mathcal L(Y)}{4V}-3
   \ge \alpha_N-K(L^{-2}+\varepsilon),
$$
since $\operatorname{Tr}G=4V(3+\alpha_N)$. For $j/V\le8^{-4}$
take
$$
      L=\tfrac18\min(q^{-1},(V/j)^{1/4}),
$$
with the second argument infinite for $j=0$.
Then $L^{-2}+(j/V)L^2\le K(q^2+\sqrt{j/V})$.
Equation (2) gives on the good event
$$
   (j+1)p_{2j+2}\ge V p_{2j}
         [\alpha_N-K(\varepsilon+\sqrt{j/V})].
$$
For $j/V>8^{-4}$ increase the constant so the bound is trivial.

On the exceptional set keep the nonnegative numerator.
By the [coefficient second moment (2)](overlap_coefficient_laws_dec13.md)
at zero shift, the exceptional probability in the law of density
$p_{2j}/P_{2j}$ against $d\mu_\beta$ is at most
$\exp[(K V\beta^{-221/220}-Vq^2)/2]\le e^{-Vq^2/3}$ eventually.
Thus integration of the last bound loses at most
$\alpha_N e^{-Vq^2/3}$ in the normalized inequality. This proves
(1) and its fixed-depth variant. The original gauge law and
all null and saturated terms stay in the coefficient integrals.
In particular we did not discard the charged contributions to
$P_2$ when using a vacuum test for its lower bound.

[Finite checks](check_overlap_variational_counts_dec13.py) test the
nonunitary color identity, resolvent cancellation, quartets and
cutoff powers. They do not evaluate the physical gauge integral.
An upper bound including the original small singular values and
a uniform terminal source ratio remain open. No grade change.

Signed by OpenAI Codex GPT-6 `/root/overlap`, under Li Botao.
