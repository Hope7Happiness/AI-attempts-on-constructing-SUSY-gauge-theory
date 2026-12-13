# The full doubled exterior polynomial for spread coordinate weights

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **4bad2d64ec7c281518b6a2f71ac36542a392dacb**.

We use the [mixed auxiliary contact and weighted estimates (1)–(3)](overlap_weighted_exterior_dec13.md)
**ff9787938832dd1b5bed0802442d55030bd38ad9** and the all-degree exterior argument
proposed for Wilson by [Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7680395734).
Here the full overlap inverse can have large entries.
We give a sufficient weight condition at each positive
probe, in particular $m=2/(b+1)$ with $b=N/32$.

## 1. Comparison and assumptions

Keep the thermal adjoint half overlap $D$, positive
Majorana exponent, $\operatorname{Pf}(-C)$ auxiliary
division, smooth gauge collar, periodic links and
spatial spin and antiperiodic time. Let $N=32\cdot3^i$,
$V=N^4$, $\beta/\log N$ in a fixed compact positive
interval, $u_0=\sqrt{\log\beta/\beta}$ and $0<m\le1/2$.
Use the original sea at any mass in $[0,1]$ or a
coefficient law through $j_{\rm f}(1/2)$.
Take $A=\mathrm{chir}\,D_m$ at this probe and use
$F$ of [color resolution (1)–(5)](overlap_color_resolution_dec13.md)
**9e1b00a10c0d3b3d6d1eb0931b0969a01174264d** tensored by spin identity.
On the original space use the square matrix

$$
                         K=F A_{\rm f}^{-1}F^\dagger
$$

with the free inverse on each copy. Write $B,B'$ for
the two-forms of weighted exterior §3 with this $K$,
on all original doubled tags in their original order.
Thus the comparison leaves the contact unchanged.
Take the exterior norms $\|\cdot\|_t$ there, and use
deterministic real diagonal weights $w_i$ with
$L_4=(\sum_{i\ {\rm tags}} w_i^4)^{1/2}$.
For the size of the inverse error use

$$
 E=\left[u_0^2\log\frac{2}{\max(m,u_0)}+\frac{u_0^4}{m^2}\right]^{1/2}.
$$

Fix $C_0>0$. Suppose $L_4\le C_0$ and for some
$\tau\ge0$,

$$
          V\tau^4 E^2+\frac1{m^2}\sum_{i\ {\rm tags}}
                          (w_i^4-\tau^4)_+\le C_0^2,                \tag{1}
$$

where $x_+=\max(x,0)$. Then with constants depending
on $C_0$ but independent of the number of tags or degree,

$$
 \boxed{\displaystyle
 \mathbb E\|\exp B-\exp B'\|_1\le C L_4 E,\qquad
                  \mathbb E\|\exp B\|_1\le C.}                      \tag{2}
$$

Taking $\tau=0$ permits $L_4\le C_0 m$.
Taking $\tau=\max_i|w_i|$ permits
$\sqrt V\,\max_i w_i^2\le C_0/E$ with $L_4\le C_0$.
One can also take up to two sitewise readouts of
weighted exterior §1 by the same bounded linear
combinations at every site, with the same hypotheses
on at most $24V$ resulting tags. For the matching positive sea, (2)
uses the original Pfaffian in the integration and its
integral for the denominator. For the other stated
probabilities (2) compares normalized probe polynomials.

## 2. Translation and the two-form norms

The matrix $K$ transforms under the signed translations
of the original fields. Indeed in the binary runs
before color normalization a simultaneous link translation
permutes the input site labels of each row and translates
the output. The scalar trace cutoffs commute with this
permutation, and so does multiplication by the inverse
square root of the row square on its safe branch.
Where the cosine vanishes the chosen completion has
zero coefficient. The starting identity row transforms
by the same site permutation. Thus translating the
concatenation translates every $F(x)$ up to one common
permutation of the copies. This commutes with the free
operator, which itself commutes with signed spin
translations. The argument also gives local gauge
covariance since transformations at the input sites
rotate the respective copies by matrices constant in
the output coordinate and the free operator is color
scalar.

Both $K K^\dagger$ and $K^\dagger K$ have uniformly
bounded diagonal blocks. In fact $K$ is Hermitian and

$$
     K^2\le F A_{\rm f}^{-2}F^\dagger,\qquad
     (F A_{\rm f}^{-2}F^\dagger)(x,x)=
       \left(\frac1V\sum_{p\ {\rm thermal\ grid}}
          \frac1{m^2+(1-m^2)|D_{\rm f}(p)|^2}\right)1_{12}.
$$

Use $FF^\dagger=1$ and the diagonal scalar free kernel.
The sum is bounded by the free count in
[all ranks §2](overlap_all_rank_inverse_dec13.md)
**225d9ac643890565229223ee7e157bb6db3b8901**, since each doubled band up to
singular value $t$ costs $C t^2$. This diagonal
estimate persists up to constants for bounded
sitewise factors and the contact of (1) in the
weighted exterior proof. Hence that proof's arithmetic
bound on the two weight factors gives pointwise

$$
                             \|B'\|_1\le C L_4 .                    \tag{3}
$$

On the common rectangle event, all ranks (4) after
multiplication on the right by $F^\dagger$ gives
$\|A^{-1}-K\|_{\rm HS}^2\le C V E^2$.
This also holds in expectation. Both matrices have
operator norm at most $1/m$ on **all** fields.
Therefore by weighted exterior (2),

$$
  \mathbb E\|B-B'\|_1^2\le C L_4^2 E^2,\qquad
         \|B-B'\|_1\le C L_4/m\quad\text{on every field}.            \tag{4}
$$

For the pointwise bound use the arithmetic inequality
there and bound each diagonal entry of $Y Y^\dagger$
and $Y^\dagger Y$ by $C/m^2$, where $Y$ is the doubled
inverse difference. On the common event instead split
each weight $w_i^4$ into a part at most $\tau^4$ and
its excess. The first part costs $\tau^4\|Y\|_{\rm HS}^2$.
For the second use the same pointwise bound. We obtain

$$
        \|B-B'\|_1^2\le
        C\left[V\tau^4 E^2+
          m^{-2}\sum_{i\ {\rm tags}}(w_i^4-\tau^4)_+\right].         \tag{5}
$$

## 3. Summing the entire polynomial

For any two exterior polynomials $G,H$, each coefficient
at an increasing subset $I$ of their product has at most
$2^{|I|}$ signed summands. Apply Cauchy–Schwarz, sum
over $I$ and allow all pairs of subsets after bounding
by absolute squares. Thus $\|G H\|_1\le\|G\|_2\|H\|_2$.
For a two-form $T$ with skew-pair amplitudes $s_j$,
unitary skew congruence gives

$$
       \|\exp T\|_t^2=
       \prod_{j\ {\rm skew\ pairs}}(1+t^2s_j^2)
          \le\exp(t^2\|T\|_1^2).
$$

Indeed a unitary change of tag basis is unitary on each
exterior power, and in the paired basis the exponential
is a product of disjoint scalar-plus-pair factors with
$\sum_{j\ {\rm skew\ pairs}} s_j^2=\|T\|_1^2$.
This is the exterior identity also used in
[the Wilson determinant proof §2](../november_majorana_transfer_20261201/wilson_exterior_remainder_dec13.md)
**7da3123227c4ac05c641441b8b5232e962a77e7d**.
Integrate the derivative of
$\exp((1-s)B'+s B)$ for $0\le s\le1$. Even forms
commute and $\|B-B'\|_2=2\|B-B'\|_1$, so

$$
       \|\exp B-\exp B'\|_1\le2\|B-B'\|_1
           \exp(2\max(\|B\|_1,\|B'\|_1)^2).                         \tag{6}
$$

On the event, (1), (3) and (5) bound the exponential.
The expectation of the first factor costs $C L_4 E$
by (4). For the exceptional contribution note that
there are at most $24V$ doubled coordinate tags, hence

$$
 L_4^2\le24 V\tau^4+\sum_{i\ {\rm tags}}(w_i^4-\tau^4)_+,\qquad
       L_4^2/m^2\le C C_0^2[1+(m E)^{-2}]\le C' C_0^2 u_0^{-4}.
$$

By (3)–(4), (6) and the failure probability from
[rectangle moments §1](overlap_rectangle_moments_dec13.md)
**f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8**, the exceptional cost is at most

$$
          C(L_4/m)\exp[C' C_0^2 u_0^{-4}-V\beta^{-1-1/440}]
                      \le C'' L_4 E
$$

since $m E\ge u_0^2$. This proves (2), using also
(3) for the comparison exponential and $L_4 E\le C$
by (1) and $m E\le C$.

## 4. Physical-scale positive probe

Let $b=N/32$, $m=2/(b+1)$ and $|w_i|\le C_1 N^{-3/2}$
on the whole doubled space. Then
$L_4\le C/N$, $E\le C N u_0^2$ eventually,
and $V\tau^4 E^2\le C u_0^4$ for
$\tau=C_1 N^{-3/2}$. In particular

$$
       \mathbb E\|\exp B-\exp B'\|_1\le C u_0^2,\qquad
             \|\exp B'-1\|_1\le C/N .
$$

The second bound follows from (6) and (3). This is
a vanishing estimate on the entire nonconstant part
in this weight range, even when the sum of squared
weights grows linearly with $N$. More generally (2)
gives convergence of the difference when (1) holds
and $L_4 E\to0$.

These diagonal weights are applied to the coordinate
tags. They do not implement the transported terminal
rows, nor do they give a nonzero continuum two-point
function. The physical zero-mass ratio of the terminal
top and vacuum and the full renormalized source norm
remain open.

[Exact checks](check_overlap_spread_exterior_dec13.py)
test the all-degree product, Gaussian difference,
weight split and physical-scale exponents.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
