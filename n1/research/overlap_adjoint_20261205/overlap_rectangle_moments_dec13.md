# Rectangle moments at the pressure precision under the full overlap gauge law

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **4bad2d64ec7c281518b6a2f71ac36542a392dacb**.

## 1. A simultaneous event

Keep the [original probabilities (1)–(3)](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**.
Thus $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ lies
in a fixed compact positive interval and we use the
smooth gauge collar, periodic links and space spin,
antiperiodic time and the positive Majorana exponent.
Use the complete thermal adjoint half overlap $D$ with
$D_m=D+m(1-D)$. The sea mass ranges over $[0,1]$.
Keep also every original coefficient probability through
$j_{\mathrm f}(1/2)$, the free expected quartet count
at mass $1/2$, and the original massless terminal top
at block width $b=N/32$ with its own normalization.

Let $H$ be the largest power of two at most
$\sqrt\beta/\log\beta$. For the fundamental transport
$U_{d\times l}(x)$ around a coordinate rectangle with
base $x$ write $X_{d,l}(x)=\beta |1-U_{d\times l}(x)|^2/(dl)$,
using the unit quaternion norm. Denote site averaging by
$\langle f\rangle=V^{-1}\sum_{x\ {\rm sites}}f(x)$.
With $s=\beta^{-221/220}$ as in coefficient laws, put
$\sigma=\beta^{-1-1/440}$. On a **single** event of
failure probability at most $\exp(-V\sigma)$ in each
law above, for all large $N$, all $1\le d,l\le 2H$,
every orientation and each $a\ge0$,

$$
 \boxed{\displaystyle
 \big\langle |1-U_{d\times l}|^2
                    \mathbf1_{X_{d,l}\ge a}\big\rangle
 \le C\left[\frac{dl}\beta e^{-c a}
                    +\frac{(dl)^2\sigma}\beta\right].}             \tag{1}
$$

Indeed use [geometric transport §1](../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md)
**fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497** for the
**range**, with the shorter side first. For the probability
we go back before the final Markov inequality. By
[iterated transport §§2–3](../november_majorana_transfer_20261201/wilson_iterated_transport_dec13.md)
**39a4a226476f115a47c27bcb87b40091df1b7578**
and the [product and coloring argument §4](../november_majorana_transfer_20261201/wilson_wide_rectangles_dec13.md)
**2dfba55654652d65de6c681298b380dbd0a97a09**, for
some fixed $c_0>0$ the pure gauge log moment of

$$
         \frac{c_0}{dl}\sum_{x\ {\rm sites}}
                X_{d,l}(x)\mathbf1_{X_{d,l}(x)\ge a}
$$

is at most $C N^3(1+\log\beta)+C V e^{-c a}/(dl)$.
Here log moment means the logarithm of the expectation
of the exponential. In fact $\beta/d^2\ge(\log\beta)^2/4$,
$d\sqrt{\log\beta/\beta}\le2/\sqrt{\log\beta}$ and
$\sqrt{d^3l}(\log\beta)^{3/2}/\beta\le4/\sqrt{\log\beta}$,
so clipping, the reversed strips and the deterministic
tilt error in that argument have uniform constants.
None uses $\sigma$. Now $N^3(1+\log\beta)=o(V\sigma)$.
Allow $8V\sigma$ beyond the log moment and take the union
over sides, orientations and integer thresholds through
$4\beta$, rounding down. This proves (1) outside pure
probability at most $e^{-7V\sigma}$.

Cauchy–Schwarz with coefficient laws (2)–(3) transfers
this to the sea and coefficient laws at cost $e^{CVs}$
after the square root. For the terminal law use
[the exact terminal comparison §5](overlap_local_spectral_law_dec13.md)
**e027e94043b32e7aaa3c0246715e8f3a5df6ae71**.
For any event the top probability is at most its
sea probability at $x_b=2/(b+1)$ times $Z_{x_b}/Z_0$.
The logarithm of this ratio is bounded by
$C V(x_b^2+x_b/\beta+s)\le C'Vs$ for large $N$.
Since $s/\sigma\to0$, the stated exponent follows.
This is a common set of gauge fields for all laws.
It does not require a union bound over real masses.

## 2. Local chords and the large deviations that enter quadratic forms

For each dyadic $1\le h\le H$, let $R_h(x)$ sum
any bounded number of adjoint operator-norm chords
$\|1-\operatorname{Ad}U_{d\times l}(x+z)\|$
with $d,l\in\{h,2h\}$, arbitrary axes, orientations and
prescribed offsets $z$. The bound on their number is
fixed. The offsets can vary with $h$ but are independent
of $x$ and the field. There is a fixed $C_0$ such that,
putting $u_0=\sqrt{\log\beta/\beta}$ and
$R_h^{\rm bad}=R_h\mathbf1_{R_h>C_0h u_0}$, we have

$$
 \boxed{\begin{aligned}
  \langle R_h^2\rangle&\le C h^2/\beta,\qquad
  \langle R_h^4\rangle\le C h^4/\beta^2,\\
  \langle (R_h^{\rm bad})^4\rangle
                     &\le C h^4\beta^{-2-1/440}.
 \end{aligned}}                                                      \tag{2}
$$

For a single fundamental chord squared $Y$, (1) at
zero gives the first estimate since $h^2\sigma\le1$.
Integrate $\langle Y\mathbf1_{Y\ge t}\rangle$
in $0\le t\le4$ to get $C[(dl/\beta)^2+(dl)^2\sigma/\beta]$.
For $Y\ge C_1h^2u_0^2$ use $Y^2\le4Y$ and (1) at
$a\ge(C_1/4)\log\beta$. Take $C_1$ sufficiently large
that the exponential costs at most $\beta^{-2}$.
The adjoint chord is at most twice the fundamental
one. The fourth power of the sum is bounded by a fixed
constant times the maximum of the fundamental fourth
powers. When the sum exceeds the indicated threshold
that maximum also exceeds the corresponding individual
threshold, by taking $C_0$ large enough. This proves (2).

In particular for $J=1+\log_2 H$ the nonnegative
function

$$
   \frac{R_H}{H^2}+
   \sum_{\substack{1\le h\le H\\{\rm dyadic\ lengths}}}
      \frac{R_h^2+J(R_h^{\rm bad})^2}{h^2}
$$

has root mean square at most

$$
 C\left[\frac1{H\sqrt\beta}+\frac J\beta
           +\frac{J^2}{\beta^{1+1/880}}\right]\le C' u_0^2 .       \tag{3}
$$

This follows by the triangle inequality in the site
mean square. In contrast the sum of the good pointwise
bounds on the chords is at most $2 C_0 H u_0\to0$.

## 3. Longer runs

For any two positive integer lengths $d,l$ the root
mean square of an adjoint rectangle chord is at most

$$
 \boxed{\displaystyle
 C\sqrt{\frac{dl}\beta}
       \sqrt{(1+d/H)(1+l/H)}.}                                      \tag{4}
$$

Partition both runs into pieces of lengths at most $H$.
Splitting a rectangle by a line parallel to an edge
expresses its boundary product as the product of the two
smaller boundary products after a base change. The
common edge cancels in opposite orders. Iterate this
identity before taking the norm. Each small chord has
root mean square at most $C\sqrt{\text{area}/\beta}$
by (1) at zero, with base shifts preserving the mean.
Cauchy–Schwarz over the at most $(1+d/H)(1+l/H)$
pieces gives (4). The same calculation on the periodic
lift allows winding and repeated use of faces.
The chord is zero for a zero-length run. Spin seam
signs cancel around every such rectangle.

[Exact checks](check_overlap_rectangle_moments_dec13.py)
test translated tilings, noncommuting boundary products,
moment integration and the scale costs. The next estimate
uses (2) for the full kinetic form. None of these bounds
estimates an inverse singular value at zero mass.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
