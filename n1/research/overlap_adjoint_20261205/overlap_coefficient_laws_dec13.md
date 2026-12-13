# Full overlap mass coefficients at positive density and the many-line estimate

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, derivation
and diagnostics. 12 December 2026, Los Angeles.
Input main **8841cf324f9c797b953dd56893a973d2abd99705**.
The [coefficient-law proposal](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7662927466)
of Li Botao and ChatGPT GPT-6.2 treats degrees through
$K V\beta^{-221/220}/\log\beta$ for fixed $K$. We extend the
range to a positive fraction of $V$ by matching to a real
mass, controlling the probability of the **exact count** and
using the loss at complex mass phase in the contour estimate.

## 1. Exact count and normalization

Keep $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a fixed
compact positive interval and $s=\beta^{-221/220}$,
$u=\beta^{-1}$. Use the original compact collar, periodic
gauge and spatial spin boundaries, antiperiodic time spin,
and the [thermal adjoint half-overlap (1), (8)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/e82a41ee2117dd4a37def5814efdef1d079b082d/n1/research/overlap_adjoint_20261205/overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905**.
At real links let $p(m1)=\operatorname{Pf}(C D_m)$ with
$D_m=D+m(1-D)$, $Z_m=\int p(m1)d\mu_\beta$ with the original
gauge weight, and $p_{2j},P_{2j}$ their respective coefficients
of $m^{2j}$. In particular $P_0=Z_0$. Write $\mathbb P_m$
for the probability with density $p(m1)/Z_m$ against
$d\mu_\beta$, and $\mathbb P^{(j)}$ for $p_{2j}/P_{2j}$.
The pure gauge law $\mathbb P_{\rm g}$ uses density $1/Z_{\rm g}$.

For a quartet of squared singular value $v$ put

$$
 r_m(v)=\frac{m^2(1-v)}{v+m^2(1-v)},\qquad m>0.
$$

Under $\mathbb P_m$ mark quartets independently given the
field with these probabilities and write $J$ for their
count. A zero quartet is always marked. The full product
gives $\Pr_m(J=j)=m^{2j}P_{2j}/Z_m$ and the conditional
field law is $\mathbb P^{(j)}$. For the free thermal
quartets $v_{i,\rm f}$ set

$$
     j_{\rm f}(m)=
        \sum_{\substack{1\le i\le3V\\{\rm free\ quartets}}}
              r_m(v_{i,\rm f}),\qquad j_{\rm f}(0)=0.
$$

For each integer $1\le j\le j_{\rm f}(1/2)$ let $m$
solve $j_{\rm f}(m)=j$. At all sufficiently large $N$,

$$
 \boxed{\displaystyle
     e^{-C V s}\le \frac{m^{2j}P_{2j}}{Z_m}\le1,
       \qquad c V m^2\le j\le C V m^2 .}                            \tag{1}
$$

For $j=0$ use $m=0$ and ratio one. Moreover with the same
imaginary shifts $U_e(i\tau)=e^{i\tau X_e}U_e$ as
[the simultaneous comparison (1)–(3)](imaginary_link_shifts_dec12.md)
**5c3175c168087316b53a02cdf7a004dcecfd6865**,
where the fundamental generators are traceless
anti-Hermitian of norm at most one and $|\tau|\le u$,

$$
 \boxed{\displaystyle
  \mathbb E_{\rm g}\left[
       \left(\frac{Z_{\rm g}}{P_{2j}}
             \sup_{X,|\tau|\le u}|p_{2j}(U(i\tau))|\right)^2
                    \right]\le e^{C V s}.}                          \tag{2}
$$

All constants here and below are independent of $j$ in
this range. Equation (1) still allows an extensive logarithmic
error for the susceptibility. Neither (1) nor (2) replaces
the massless vacuum by a different denominator in a
physical source ratio.

## 2. A uniform supply of intermediate singular values

Use the overlap case of [the pressure estimates (1), (2), (6)](../joint65_20261211/joint_pressure_integral_dec12.md)
**06912f0508a715ed4c2645317eab7a615b5f79be**.
For $0\le m\le1$ and free Pfaffian $p_{m,\rm f}$ these give

$$
 \log(Z_m/Z_{\rm g})=\log p_{m,\rm f}
                  +V a(m)/\beta+O(Vs),\qquad
 |a(m)-a(m')|\le C|m-m'|,\qquad
 \mathbb E_{\rm g}\left[(Z_{\rm g}p(m1)/Z_m)^2\right]\le e^{C V s}.
                                                                         \tag{3}
$$

The last estimate uses domination by the clipped product.
The [free symbol](free_anchor.md)
**a6630ce6ec7a0ac0f3a639699374b2165152c787**
is continuous in modulus, vanishes at zero and takes values
strictly between zero and one on an open set. Fix $d>0$
small enough that at least $2dV$ free quartets have
$v_{i,\rm f}\in[2d,1-2d]$ eventually. By the
[thermal grid bound §2](../joint65_20261211/thermal_mass_response_dec12.md)
**8ce6b397e8c87036f9fdb1c252c96a0a04980f4c**,
the sum of the free inverse squared singular values and
the sum of their absolute logarithms are $O(V)$.
Thus $j_{\rm f}$ is strictly increasing on $[0,1]$ and
$cVm^2\le j_{\rm f}(m)\le CVm^2$, proving existence,
uniqueness and the last bounds in (1). Also
$Z_m/Z_{\rm g}\ge e^{-CV}$.

Write $X_f=\beta(1-\operatorname{tr}_{\mathbf2}U_f/2)$
for each original face $f$. The
[pure exponential bound (3)–(4)](../joint65_20261211/overlap_physical_tails_dec12.md)
**92039632f5cde84b7544a7acff655c59e5091c05**
gives $\mathbb P_{\rm g}(\sum_{f\ {\rm faces}}X_f>A V)
\le\exp[(\frac92\log2-A/4)V]$. On its complement
the [full sorted comparison (1)](running_overlap_spectral_density.md)
**1ba6edf96a2c77fac662c568c6366e9a144f21bf**
at the largest ternary width at most $\beta^{1/3}$ gives
mean squared distance at most $C_A\beta^{-1/3}$ between
the interacting and free singular lists. The squared
singular values have at most four times that mean squared
distance. Hence at least $d V$ quartets have
$v_i\in[d,1-d]$ for large $N$. Call this event $E$.
We can therefore take $\mathbb P_{\rm g}(E^c)\le e^{-B V}$
for any fixed $B$ by fixing $A$ sufficiently large and
then increasing $N$. Under every $\mathbb P_m$, $E$ has
probability at least $3/4$ eventually by (3). Explicitly,

$$
 \mathbb P_m(E^c)\le
   \left(\mathbb E_{\rm g}(Z_{\rm g}p(m1)/Z_m)^2\right)^{1/2}
      \mathbb P_{\rm g}(E^c)^{1/2}
       \le e^{(C V s-BV)/2}.
$$

This includes $m=0$ with density $p_0/Z_0$ against the
original gauge weight. Neither the clipping estimate nor
this use of Cauchy–Schwarz divides by $p_0$.

## 3. Hitting an individual integer

First suppose $1\le j\le K V s$ with $K$ a fixed large
constant chosen below. At vacuum-positive fields the ratio
$p_{2j}/p_0$ is the elementary symmetric sum of order $j$
of $(1-v_i)/v_i$. On $E$ the $d V$ intermediate quartets
each give odds at least $d$ and there remain at least
$dV/2$ choices at every draw, since $K s\to0$. Count
ordered choices and divide by $j!$, using
$\mathbb P_0(E)\ge1/2$, to obtain

$$
          P_{2j}/P_0\ge\tfrac12(cV)^j/j! .
$$

This lower bound ignores no negative term, since all other
contributions are nonnegative. The free grid and (3) give
$\log(Z_m/Z_0)\le C V(m^2+m/\beta+s)$.
Use $Vm^2$ between constant multiples of $j$,
$j!\le j^j$ and $m/\beta\le(m^2+u^2)/2$. This proves (1)
in the first range.

For $j>K V s$, vary $m$ to $m e^{t/2}$,
$|t|\le1$. The logarithmic generating function of $J$
is $\log(Z_{m e^{t/2}}/Z_m)$. For the free log Pfaffian
its first derivative at zero is $j$ and throughout the
interval the second derivative is the sum of
$r_{m e^{t/2}}(1-r_{m e^{t/2}})$ over free quartets.
The latter is at most $Cj$. Together with (3) and
$V m |t|/\beta\le C(jt^2+Vu^2)$ this yields

$$
               \log\mathbb E_m e^{t(J-j)}\le C(jt^2+Vs).             \tag{4}
$$

Here the expectation includes conditional marks. Let
$\mu(U)=\mathbb E[J\mid U]$. Jensen gives the same bound
for $\mu-j$. Taking $t=\pm\sqrt{Vs/j}$ in the two tails
shows that $|\mu-j|\le C_1\sqrt{jVs}$ with probability
at least $3/4$ eventually, with $C_1$ independent of $K$.

On this event intersected with $E$, let
$L(t)=\log\mathbb E[e^{tJ}\mid U]$. The conditional
tilt weights each success by $e^t$, so the marks stay
independent with probabilities $r_{m e^{t/2}}(v_i)$.
For $|t|\le1$, $m^2 e^t\le e/4<1$. Hence every
$v_i\in[d,1-d]$ gives

$$
 r_{m e^{t/2}}(v_i)\ge d e^{-1}m^2,\qquad
 1-r_{m e^{t/2}}(v_i)\ge d,\qquad
 L''(t)=\sum_{i\ {\rm quartets}}
   r_{m e^{t/2}}(v_i)(1-r_{m e^{t/2}}(v_i))
                 \ge d^3 e^{-1}V m^2\ge c'j .
$$

Take $K$ so large that $C_1/\sqrt K<c'$. Then
$|L'(0)-j|/j\le C_1\sqrt{Vs/j}< c'$.
Integrating $L''$ on either side of zero yields
$L'(-1)< j<L'(1)$, so $L'(t_*)=j$ for some
$|t_*|\le|\mu-j|/(c'j)<1$.

For clarity, at **any** volume the mass at the integer
mean $j$ under the tilted law is at least $1/(36V^2)$.
The probability polynomial is a product of $3V$ factors
$1-r+r x$. A deterministic failure contributes one
and a deterministic success shifts support by one.
Each other factor preserves consecutive support and
log concavity by the two-term convolution calculation
in (4) of the exterior note. Write $a_i$ for these
tilted probabilities. If $a_j<1/2$, one strict side
has probability at least $1/4$. Since

$$
 \sum_{i<j\ {\rm counts}}(j-i)a_i
      =\sum_{i>j\ {\rm counts}}(i-j)a_i ,
$$

the opposite side has probability at least $1/(12V)$.
There are at most $3V$ atoms per side, so there exist
$i<j<l$ with both $a_i,a_l\ge1/(36V^2)$. Consecutive
log concavity gives
$a_j^{l-i}\ge a_i^{l-j}a_l^{j-i}$. This proves the bound,
also immediate when $a_j\ge1/2$.

Undo the tilt. Convexity gives
$L(t_*)-t_*j\ge -|t_*||\mu-j|\ge-C Vs$.
The intersection has probability at least $1/2$ and
$\log V=o(Vs)$. This proves (1) without imposing any
gap on the remaining quartets.

## 4. A circle of complex masses with one real comparison

For $j>0$ take the matching mass $m$ of (1) and
$w=m e^{i\theta}$. Write $D_\pm=D(U(\pm i\tau))$ and

$$
  Y_+=D_++w(1-D_+),\qquad
  Y_-=D_-+\overline w(1-D_-),\qquad
  B_m=D^\dagger D+m^2(1-D^\dagger D).
$$

The [common holomorphic neighborhood §§1–2](marked_locality.md)
**0b5c0f5b8866befacdf4454b1467a008cdf697c7**
uses inverse backward links. As in the simultaneous comparison,
$\|D_\pm-D\|\le C u$ and
$\|D_++D_--2D\|\le C u^2$ by the same fixed disc.
The fundamental generator costs at most two in the adjoint.
Reality on real links extends as
$D_-=\mathrm{spinJ}\,\overline{D_+}\,\mathrm{spinJ}^{-1}$.
Hence the two $Y$ matrices have the same singular list.
The Pfaffian modulus to the fourth power is
$\det(Y_+^\dagger Y_+)$.

Set $R_\pm=D_\pm-D$, and
$Y(w)=D+w(1-D)$. At real links

$$
 Y(w)^\dagger Y(w)=B_m+i m\sin\theta(D^\dagger-D).
$$

The change at $+$ is the cross term of $Y(w)$ with
$(1-w)R_+$ and its adjoint, plus a square of norm
$O(u^2)$. In the other cross term replacing $\overline w$
by $w$ costs $C u m|\sin\theta|$. The residual linear
terms use $R_++R_-$. Consequently

$$
 \left\|\tfrac12(Y_+^\dagger Y_++Y_-^\dagger Y_-)-B_m\right\|
           \le C(u^2+u m|\sin\theta|).                              \tag{5}
$$

For $m\le\beta^{-1/220}$, let $h=C(u^2+um)$ dominate (5).
It is at most $C' s$. Log determinant concavity, or
continuity at singular matrices, gives

$$
 |\operatorname{Pf}(C Y_+)|^4
 \le\det(B_m+h1)
 =(1+h)^{12V}p(m'1)^4,\qquad m'^2=(m^2+h)/(1+h).
$$

The free log ratio is at most $C V h$ by the inverse-square
grid bound. With $|m'-m|\le\sqrt h$ and (3),
$\log(Z_{m'}/Z_m)\le C V(h+\sqrt h/\beta+s)\le C'Vs$.
The integrated square of the supremum of the Pfaffian
in units $Z_m/Z_{\rm g}$ is therefore at most $e^{CVs}$.

For $m>\beta^{-1/220}$ use
$T_\pm=B_m^{-1/2}Y_\pm^\dagger Y_\pm B_m^{-1/2}$.
These are uniformly bounded. In fact $B_m\ge m^2 1$,
the real-link normalized squares have sum $2\,1$,
and the change in the normalized factors has norm at
most $C u/m$. Thus

$$
 T_\pm=1\ \pm B_m^{-1/2} i m\sin\theta(D^\dagger-D)B_m^{-1/2}
                         +O(u/m)
$$

in operator norm. Since $2D-1$ is unitary, $D$ is
normal. In its orthonormal eigenbasis $B_m^{-1/2}$
acts on the eigenvalue $z$ by $[v+m^2(1-v)]^{-1/2}$
with $v=|z|^2$. The middle term has squared
Hilbert–Schmidt norm

$$
 m^2\sin^2\theta
   \sum_{\substack{1\le i\le3V\\{\rm quartets}}}
     \frac{16 v_i(1-v_i)}{[v_i+m^2(1-v_i)]^2}
        \ge 16 d^3 V m^2\sin^2\theta\qquad\text{on }E .
$$

Indeed $|z-\bar z|^2=4v(1-v)$ on **each** of the four
slots, the denominator is at most one and at least
$dV$ quartets qualify. The remainder has squared
Hilbert–Schmidt norm at most $12V(Cu/m)^2$.
Using $(a-b)^2\ge a^2/2-b^2$ for the two norms gives
$\|T_\pm-1\|_{\rm HS}^2\ge c' V m^2\sin^2\theta-C V u^2/m^2$.
Apply $\log x\le x-1-c(x-1)^2$ on the bounded positive
interval by the negative second derivative, treating
a singular determinant directly as zero. Average the two
log determinants and use (5) for their linear parts:

$$
 \begin{aligned}
 4\log\frac{|\operatorname{Pf}(C Y_+)|}{p(m1)}
 &\le C V\left(\frac{u^2}{m^2}
                      +\frac{u|\sin\theta|}{m}\right)
                      -c V m^2\sin^2\theta\\
 &\le C' V u^2/m^4\le C'' V s .
 \end{aligned}                                                        \tag{6}
$$

The second line completes the square. On $E^c$, the
Pfaffian is at most $e^{CV}$ by the uniform operator bound.
Use $Z_{\rm g}/Z_m\le e^{CV}$ and take $B$ large in §2.
This contribution to the pure second moment is at most
one. Equation (3) controls $E$. This proves the same
integrated supremum bound as at small $m$, simultaneously
over the circle and link deformations. In particular
$E$ tests the real $D$ alone and every majorant above
is independent of the choices of $X,\tau,\theta$ after
the square is completed. The estimate before extraction is

$$
 \mathbb E_{\rm g}\!\left[
   \left(\frac{Z_{\rm g}}{Z_m}
     \sup_X\sup_{|\tau|\le u}\sup_{|w|=m}
               |\operatorname{Pf}(CY_+)|\right)^2\right]\le e^{CVs}.
$$

Finally apply Cauchy on $|w|=m$ to the original polynomial
$\operatorname{Pf}(C[D_++w(1-D_+)])$. Division by
$m^{2j}P_{2j}$ costs at most $e^{CVs}/Z_m$ by (1).
This proves (2). For $j=0$ the original simultaneous
comparison at zero mass suffices.

## 5. Consequences for the actual coefficient laws

For $q$ products of fundamental links with $L$ selected
links per product, impose the exact disjointness, exterior
measurability and separate Haar centering conditions of
[many-line cancellation (1)–(2)](many_line_cancellation_dec12.md)
**9d13ac721afe9b4e173afa9430683a304a91c39b**.
The coefficient is holomorphic on the same deformations
by polynomial extraction. Thus (2) gives for complex tests
$F$ of modulus at most one, $L\ge C\beta$,

$$
           |\mathbb E^{(j)} F|\le e^{C Vs-c qL/\beta}.               \tag{7}
$$

In particular the [packing and even polynomial (3)–(7)](full_terminal_haar_dec12.md)
**e3c12f78d3b3c29bb815af8a47605907b6b4899a**
apply verbatim. Their only law input before translating
the final bound is the centered-product estimate with
the same constants in (7). The full Pfaffian polynomial
is invariant under translations: moving the thermal seam
back uses site signs on twelve coordinates, and the
permutation acts on whole even-dimensional blocks.
Consequently for $b\mid N$, $b\ge C\beta$, $n=N/b\ge2$,
the expected conditional total variation distance of
$a$ distinct positive length-$b$ edges in one direction
given all other directions from product Haar is bounded
at **each** origin by

$$
       C\left(\min(a,n^2)\beta^{-1/440}+a e^{-c b/\beta}\right).
$$

Here total variation is the supremum over events.
Telescoping the directions costs their sum for the joint
law. At fixed period this gives $C_n\beta^{-1/440}$.

For $H_h=\sum_{f\ {\rm faces}}X_f\mathbf1_{\{X_f\ge h\}}$,
the pure exponential bound (4), (2) at zero shift and
Cauchy–Schwarz give
$\mathbb E^{(j)}e^{H_h/16}\le e^{C V(s+e^{-h/8})}$.
Jensen and translation consequently give
$\mathbb E^{(j)}X_f\mathbf1_{\{X_f\ge h\}}\le C(s+e^{-h/8})$
for every fixed face. This last argument does not
select a face correlated with a differentiated mass site.
The global normalizer $P_{2j}$ includes every allowed
vacuum-null sector. Its use does not pay $P_{2j}/P_0$.

[Finite checks](check_overlap_coefficient_laws_dec13.py)
test conditional counts, the integer-mean estimate and
the complex-mass comparison.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
