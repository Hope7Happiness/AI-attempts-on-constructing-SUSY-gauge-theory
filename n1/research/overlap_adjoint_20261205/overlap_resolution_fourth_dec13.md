# Fourth-moment control after the local resolution of identity

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **4bad2d64ec7c281518b6a2f71ac36542a392dacb**.

## 1. Statement

On the common event of [rectangle moments (1)](overlap_rectangle_moments_dec13.md)
**f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8**, use exactly the rows of
[color resolution §§1–3](overlap_color_resolution_dec13.md)
**9e1b00a10c0d3b3d6d1eb0931b0969a01174264d**. Thus $N=32\cdot3^i$, $V=N^4$,
$\beta/\log N$ lies in a fixed compact positive interval,
$H$ is the largest power of two through $\sqrt\beta/\log\beta$
and $u_0=\sqrt{\log\beta/\beta}$. Keep the original
thermal adjoint half overlap with positive Majorana
exponent and smooth gauge collar, periodic links and
spatial spin, antiperiodic time. Use periodic color
alone in the rows $F(x)$, with the temporal seam on
spinors as before.

For each fixed neighbor direction let $x'$ be that
neighbor of $x$, $O(x,x')$ its transport into $x$ and
$\langle\cdot\rangle$ the site mean. We prove

$$
 \boxed{\displaystyle
  F(x)F(x)^\dagger=1_3,\qquad
  \left\langle \|O(x,x')F(x')-F(x)\|_{\rm HS}^4\right\rangle
                                     \le C u_0^4.}                  \tag{1}
$$

In particular in [the momentum estimate (2), §4](overlap_momentum_trace_dec13.md)
**91f4a6c1681606ccdc75c2fa8e0da525261d2b0c**, the scalar multiplication $M$ on the
output side satisfies $\langle M^2\rangle\le C u_0^4$.
Indeed it is bounded by an exponentially summable
convolution of the sum of eight squared errors in (1).
The estimate includes the shorter averages used where a
longer average loses norm.

## 2. Separating typical and exceptional chord errors

Use $|X|_p=\langle\|X(x)\|_{\rm HS}^p\rangle^{1/p}$
for arrays of rows, or the corresponding scalar norm.
Fix $\delta=1/1760$. Use the auxiliary norm

$$
 \|X\|_*^2=\min_{X=Y+Z}\left[|Y|_8^2+\beta^{2\delta}|Z|_4^2\right].
                                                                    \tag{2}
$$

The minimum exists by finite dimension. The triangle
inequality follows from those for the two terms and for
the Euclidean norm of a pair. Multiplications on the
left by sitewise rotations and permutations of sites
are isometries.

Every translated adjoint rectangle difference with
sides $d,l$ has this norm at most

$$
                 C\sqrt{\frac{dl}{\beta}(1+d/H)(1+l/H)}.            \tag{3}
$$

To see this first take $1\le d,l\le H$, $a=dl/\beta$,
$U$ the fundamental rectangle and $Y=|1-U|^2$.
Rectangle moments (1) reads

$$
          \langle Y\mathbf1_{Y\ge t}\rangle
                 \le C[a e^{-ct/a}+a^2\beta^{-1/440}].
$$

Take $T=C_0 a\log\beta$ with $c C_0\ge 3$. Since
$1/\beta\le a\le1$ and $0\le Y\le4$, we have

$$
 \begin{aligned}
 \langle Y^2\mathbf1_{Y\ge T}\rangle&\le C a^2\beta^{-1/440},\\
 \langle Y^4\mathbf1_{Y<T}\rangle
 &\le3\int_0^T t^2\langle Y\mathbf1_{Y\ge t}\rangle\,dt\\
 &\le C\left[a^4+a^2\beta^{-1/440}T^3\right]\le C'a^4 .
 \end{aligned}
$$

Use $4\delta=1/440$ and the bound $C\sqrt Y$ for
the adjoint Hilbert–Schmidt chord. This gives (3)
from the two regions. For longer runs use the tiling
in [binary averages §2](overlap_binary_averages_dec13.md)
**2eb90057cda719ce3a56a4de5e4dcc1f8ca44e1f**, taking the triangle inequality in (2)
before summing square roots of areas. The estimates
hold with any orthogonal path factors on either side,
and zero length gives zero.

## 3. The row norm of a centered difference

In this section take any final level $J$ of binary
averages with $\ell=h_J=2^J\le1/u_0$. Write $B$ for
the row before color normalization, divided by the
free column norm $\kappa$. Put
$e_j=h_j(1+h_j/H)/\sqrt\beta$ at $h_j=2^j$. Use
$W_i(h)=1-(T_i^h+T_i^{-h})/2$ on color in direction $i$.

We retain the last term in binary averages (5)
separately. For each $0\le j\le J$ there is a
decomposition

$$
 \begin{aligned}
 h_j^{-1} W_i(h_j) B&=X_j+Y_j,\\
 \|X_j\|_*&\le r_j=
  \frac C{h_j}\sum_{\substack{j\le n\le J\\{\rm levels}}}
                              2^{-3(n-j)/2}e_n,\\
 |Y_j|_\infty&\le t_j=\frac C{h_j}2^{-3(J+1-j)/2}.
 \end{aligned}                                                       \tag{4}
$$

Here $|\cdot|_\infty$ is the maximum row norm. Indeed
in the proof of binary averages (4), for every fixed
path choice split the crossed rectangle difference
using (2)–(3). Apply the first inequality of that (4)
to each of the two resulting row arrays separately.
With $b$ removed factors, the second inequality there
holds also at exponent eight, by Jensen applied to the
fourth power of the squared norm. Thus if each path
matrix has norm (2) at most $A$, the assembled rows
have norm (2) at most $C2^{b/2}A$: their two components
have norms at most $C2^{b/2}A$ in the eighth mean and
$C2^{b/2}\beta^{-\delta}A$ in the fourth mean. One
may choose the split separately for every path, since
each expansion is finite.

In a commutator at levels $n,a$ this uses
$A=C\sqrt{e_n e_a}$. A stationary branch at the crossed
factor has zero difference and stays in its distribution.
Thus the same counting of $n-j$ removed factors and the
same $4^{-(n-j)}$ from binary averages (1) give the
first bound in (4). After the final meeting the remaining
matrices have bounded norm for every path and every site,
so the pointwise first inequality of binary averages (4)
itself gives the second bound. As in binary averages (6),
now without the terminal term in the square sum,

$$
 \sum_{\substack{0\le j\le J\\{\rm levels}}} r_j^2\le C(1+J+\ell^2/H^2)/\beta\le C' u_0^2,\qquad
                \sum_{\substack{0\le j\le J\\{\rm levels}}} t_j\le C/\ell .                        \tag{5}
$$

Both sums are over the averaging levels. For the second,
$t_j\le (C/\ell)2^{-(J-j)/2}$.

## 4. First differences with a bounded part

For $p=4,8$ and two row arrays $U,V'$ we have

$$
 \frac{|U+V'|_p^2+|U-V'|_p^2}{2}
             \le |U|_p^2+(p-1)|V'|_p^2 .
$$

Indeed with $w=U+tV'$ and $f(t)=\langle\|w\|_{\rm HS}^p\rangle$,
$f''\le p(p-1)\langle\|w\|_{\rm HS}^{p-2}\|V'\|_{\rm HS}^2\rangle$.
Twice differentiating $f^{2/p}$ drops a nonpositive
term for an upper bound. Hölder bounds its second
derivative by $2(p-1)|V'|_p^2$. At a zero of the
whole array the squared norm is a quadratic along the
line. Integrate against $1-|t|$ on $[-1,1]$.
Using the minimizing decompositions in (2) for each
array separately now gives

$$
       \frac{\|U+V'\|_*^2+\|U-V'\|_*^2}{2}
                  \le\|U\|_*^2+7\|V'\|_*^2.                        \tag{6}
$$

Write $d_j=(T_i^{h_j}-1)B/h_j$. Choose $c_{J+1}=C/\ell$
so $|d_{J+1}|_\infty\le c_{J+1}$, then
$c_j=c_{j+1}+t_j$. Set
$D_j=\min_{|L|_\infty\le c_j}\|d_j-L\|_*$.
The half sum of $d_j,T_i^{h_j}d_j$ is $d_{j+1}$.
Their half difference is $T_i^{h_j}(X_j+Y_j)$.
Take a minimizing $L$ at $j+1$ and use
$L\pm T_i^{h_j}Y_j$ for the two bounded comparisons
at $j$. Both have maximum norm at most $c_j$.
The distance of the shifted array equals $D_j$
by isometry. Applying (6) to the remaining half sum
and half difference gives

$$
               D_j^2\le D_{j+1}^2+7r_j^2 .
$$

Since $D_{J+1}=0$, (2) and (5) give the following
decomposition on each averaging length:

$$
 (T_i-1)B=L+Y+Z,\qquad
 |L|_\infty\le C/\ell,\quad |Y|_8\le C u_0,\quad
                    |Z|_4\le C u_0\beta^{-\delta}.                  \tag{7}
$$

The same holds for reversed neighbors by a signed
translation. In particular the cost $1/\ell$ can be
assigned to a pointwise bounded term.

## 5. The locally varying choice of length

Return to the maximal $J$ with $h_J\le1/u_0$. Use
$a_j,b_j,E_j$ of color resolution (2)–(4). In that
notation $a_j$ is the **squared** bond error after
concatenation, $b_j$ the bond norm at length $h_j$
before normalization, $E_j$ the trace deficit.
Let $S_j=\{E_{j+1}>1/4\}$ at $j<J$. By color resolution (2), $\langle\mathbf1_{S_j}\rangle\le C e_{j+1}^4$.
Apply (7) at length $h_j$ and Hölder to obtain

$$
   |\mathbf1_{S_j} b_j^2|_2
     \le C\left[h_j^{-2}e_{j+1}^2+
                  u_0^2 e_{j+1}+u_0^2\beta^{-2\delta}\right].
$$

For the bounded part use the square root of the site
fraction, for the eighth moment its fourth root, and
for the last part no restriction. The sum of these
bounds over $0\le j<J$ is at most $C u_0^2$ since
$\sum_{\substack{0\le j<J\\{\rm levels}}}h_j^{-2}e_{j+1}^2\le C u_0^2$ by color
resolution §3, $\sum_{\substack{0\le j<J\\{\rm levels}}} e_{j+1}\le 2e_J\le C$
and $J\beta^{-2\delta}$ is bounded.

Unroll the exact recursion of color resolution (4)
and take the site second norm. The first term costs
$C|b_J|_4^2\le C u_0^2$ by binary averages (2).
The terms below it were just bounded. The starting
row costs at most $C\langle\mathbf1_{E_0>1/4}\rangle^{1/2}
\le C e_0^2\le C' u_0^2$. Thus $|a_J|_2\le C u_0^2$.
This proves (1) without imposing any pointwise
smallness on the original links.

[Exact checks](check_overlap_resolution_fourth_dec13.py)
test the two exponents, centered-difference decomposition,
squared-norm inequalities, cutoffs and level costs.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
