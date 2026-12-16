# Projecting every transported line in the cubic position bound

16 December 2026. Human operator Li Botao (李博滔).
OpenAI Codex GPT-6 /root/response_review.
[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, C14 and C18. Input main
26b129885a391399e506eb9781f6badb5f4d6e26 and
[PR #597](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/597)
8f2aedb329ce6c829ef812f7db3e3de8fb8064ac. The probability scale uses
[reflected transfer §3](../overlap_adjoint_20261205/overlap_reflected_transfer_dec16.md)
of [PR #598](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/598)
on main cb7d6c68d83ecc5e92b9ce64de56eda02922084f.

Use [visibility §1](visibility.md) with cubic weight $t^3$, its
positive ordered position sum $A_k$ and the original transported
terminal subset polynomial $p(xQ^*Q)$. Keep the thermal adjoint half
overlap, periodic gauge and space, antiperiodic spin time, positive
Majorana exponent, smooth collar $d\mu_\beta$, $N=32b$, $b=3^i\ge3$,
$V=N^4$, $x_b=2/(b+1)$ and $\beta/\log N$ in a fixed compact positive
interval. Write $Z_0$ for the original vacuum integral. For every
fixed even $k\ge2$ at sufficiently large cutoff,
$$
 \boxed{\displaystyle
 0\le\frac{x_b^k}{Z_0}\int [x^k]\,p(xQ^*Q)\,d\mu_\beta
 \le C_k A_k
 \begin{cases}
  \beta^{-3/40},&k=2,\\
  \beta^{-2/25},&k\ge4 .
 \end{cases}}                                                       \tag{1}
$$
This also bounds each nonnegative terminal subset reading and its
integral against any gauge spectator of modulus at most one.
[Opposite-parity insertion](pairs.md) allows $A_k$ to be replaced
by the separated cubic sum at the same order. The earlier factor
was $\beta^{-1/220}$. The proof uses the moment $8/3$ of
[four directions §1](low.md) and preserves the square-root
determinant cancellations one line at a time.

## 1. A projection localized in physical cubes

Work at fixed links. Write $Q_{b,y}$ for the complete grid at fine
origin $y$, $r_y$ for any one of its quaternionic lines regarded as
a fine column, and $\langle\cdot\rangle$ for averaging origins.
The positive operator
$$
 H=\langle Q_{b,y}^*Q_{b,y}\rangle
$$
has trace $12\cdot32^4$ and each complex diagonal entry at most
$C/V$, by the site transport coefficients $b^{-2}$. Partition the
unit four-torus into axis-aligned cubes using $\lceil N^{1/4}\rceil$
equal intervals per axis. Put $s=N^{-1/4}$. Their sides lie in
$[s/2,s]$. For each cube let $H_a$ be the compression of $H$ to its
fine sites. Take $P$ block diagonal, on each cube the full spectral
projection of $H_a$ on $[s^4N^{-1/8},\infty)$. This respects spin,
chirality and the quaternionic pairs. No origin is used to choose it.
$$
 \operatorname{rank}_{\mathbb C} P\le C N^{9/8},\qquad
 \|(1-P)H(1-P)\|\le C N^{-1/8}.                                    \tag{2}
$$
The rank costs at most the total trace divided by the threshold.
For the second bound, decompose a vector $(1-P)v$ by cube. Apply
$H^{1/2}$ and bound the squared norm of the sum by the number of
cubes times the sum of squares. Each square costs at most the
threshold times the corresponding input square, and there are at
most $16s^{-4}$ cubes.

For $u=r_y,P r_y$ or $(1-P)r_y$ use the mass $\mu_u(i)=|u_i|^2$
on fine quaternionic lines. Its total is at most one. Each cube
has mass at most $C s^4$ by compression and the coefficient bound
on $r_y$. In a cube the diagonal of $P$ is bounded by
$C/(V s^4N^{-1/8})$. Cauchy on the row of $P$ restricted to that
cube and the input mass $C s^4$ give
$\mu_{P r_y}(i)\le C N^{1/8}/V$. The same bound holds for the
other two columns by the triangle inequality.

## 2. Integrating one cubic edge

Use precisely the mesh-floored clipped chord $t_{ij}$ and the minimum
tree product $w_N$ of visibility §1. For $N^{-1}\le h\le1$,
$$
 \sum_{j:t_{ij}\le h}\mu_u(j)
 \le C\begin{cases}
     h^4,&h\ge s,\\
     \min(s^4,N^{1/8} h^4),&h<s .
 \end{cases}
$$
Indeed the ball meets at most $C(1+h/s)^4$ cubes and contains
at most $C V h^4$ lines. The clip at one uses the full grid.
For $a=\|u\|^2$ this gives
$$
 \begin{aligned}
 \sup_i\sum_j \frac{\mu_u(j)}{t_{ij}^3}
       &\le C(a^{1/4}+N^{-5/32}),\\
 \sup_i\sum_{j:t_{ij}\le h}\frac{\mu_u(j)}{t_{ij}^3}
       &\le C(h+N^{-5/32})\qquad(s\le h\le1).                       \tag{3}
 \end{aligned}
$$
For dyadic radii $t\ge s$ sum $C\min(t,a t^{-3})$, splitting
at $a^{1/4}$ when $a>0$. The restricted sum there uses just
$C t$ through $2h$. For smaller radii sum
$C\min(s^4 t^{-3},N^{1/8} t)$, splitting at $s N^{-1/32}$.
The two geometric tails together cost at most
$C s N^{3/32}=C N^{-5/32}$. The mesh shell is included.

The inverse of $w_N$ is bounded by the sum of inverse products over
the finitely many labeled trees. Integrate leaves by (3) towards a
chosen root. With all $u_j=P r_{j,y}$ put
$a_y=\|Q_{b,y}P\|^2\le1$. The root costs at most $a_y$ and each
other line costs at most $C(a_y^{1/4}+N^{-5/32})$. Hence
$$
 \sum_{\mathbf i}\frac{\prod_{j=1}^k\mu_{u_j}(i_j)}{w_N(\mathbf i)}
 \le C_k(a_y^{1+(k-1)/4}+N^{-5/32}).                                \tag{4}
$$
With arbitrary choices among the three types of columns in §1,
the sum restricted to lists with some pair at distance at most
$h\ge s$ is at most $C_k(h+N^{-5/32})$. Indeed a minimizing tree
can include a shortest edge by exchanging edges on a cycle.
Sum over the tree and a designated short edge. Use the second
bound of (3) when its child vertex is removed and the unrestricted
bound elsewhere. This works also for exact coincidences.

## 3. Controlling the complement one slot at a time

Fix one terminal subset of $k$ lines. Denote its undivided reading
at the origin $y$ by $B(r_{1,y},\ldots,r_{k,y})$, in the notation
of [visibility §2](visibility.md). Let
$A=\sum_{\mathbf i}w_N(\mathbf i) B(\mathbf i)$ at these links,
summing all ordered fine lists and chirality assignments. We use
the square root of the nonnegative augmented minor as a function
of arbitrary line columns in their assigned chiralities. This
algebraic extension at nonorthogonal columns is used only for
bounds. It is subadditive in each column and scales by the modulus
of a quaternion coefficient. For fixed remaining fine lines $Y$,
[visibility (2)](visibility.md) gives a vector $f_Y$ independent
of $y$ such that
$$
 \sqrt{B(u,Y)}=|u^*f_Y|,\qquad |(f_Y)_i|^2=B(i,Y).
$$
The null-column construction there retains the entire kernel, and
the same expansion applies to a minus line by adjunction. Failed
balance or dependent remaining rows give the zero vector when the
reading vanishes identically.

Apply $r=P r+(1-P)r$ successively, keeping one term with all lines
projected and $k$ error terms with the first unprojected remainder
in the current slot and the later columns unchanged. Subadditivity
bounds the original square root by their sum. For the fully projected
term expand in all fine lines by subadditivity and apply Cauchy with
weight $w_N$. Its square costs at most $A$ times (4).

In any one error term expand the other $k-1$ slots into fine lines,
retaining the moving slot. With $c_Y(y)$ the product of the other
entry moduli, $\sum_Y c_Y(y)^2\le1$, and the square root is at most
$$
 \sum_Y c_Y(y)\,|r_y^*(1-P) f_Y|.
$$
Split $f_Y$ entry by entry at
$h=N^{-1/[48(k-1)]}$ according as the full list $(i,Y)$ has a pair
at distance at most $h$ or all distances exceed $h$. For the former
part expand the remaining column entrywise. Cauchy as above with
the restricted bound after (4) gives squared cost at most
$C_k(h+N^{-5/32})A$ for every origin. For the latter part $f_Y^{\rm far}$
apply Cauchy in $Y$ alone, then (2). The origin mean square costs
at most
$$
 \begin{aligned}
 \sum_Y\left\langle|r_y^*(1-P)f_Y^{\rm far}|^2\right\rangle
 &\le C N^{-1/8}\sum_Y\|f_Y^{\rm far}\|^2\\
 &\le C N^{-1/8} h^{-3(k-1)} A=C N^{-1/16} A .
 \end{aligned}
$$
Here $r_y r_y^*\le Q_{b,y}^*Q_{b,y}$ in the paired notation.
The test vector is independent of $y$ even though the other projected
entries need not be. Squaring the sum of these finitely many terms gives
$$
 \left\langle B(r_{1,y},\ldots,r_{k,y})\right\rangle
 \le C_k A\left(\left\langle a_y^{1+(k-1)/4}\right\rangle
                   +N^{-1/[48(k-1)]}\right).                        \tag{5}
$$

## 4. Integration in the physical law

Take $\eta=\beta^{-3/50}$ and $r_b=\lceil V\eta/b\rceil$.
The rank in (2) is eventually below $N^{12/7-1/2}$. By
[four directions §1](low.md), using the $8/3$ moment,
$\|\langle a_y^{4/3}\rangle\|_{L^{r_b}}\le C\eta^{4/3}$
under the probability proportional to the homogeneous mass
coefficient $p_k$. This range includes all fixed $k$ eventually.
For $k=2$ Jensen gives
$\langle a_y^{5/4}\rangle\le\langle a_y^{4/3}\rangle^{15/16}$,
so its norm costs $C\eta^{5/4}$. For $k\ge4$ use
$a_y^{1+(k-1)/4}\le a_y^{4/3}$ directly.

By [visibility §4](visibility.md),
$N^{-3(k-1)} k!p_k\le A\le k!p_k$. The density of the normalized
$A$ law relative to the coefficient law has mean one and maximum
at most $N^{3(k-1)}$, costing at most $N^{3(k-1)/r_b}$ by Hölder.
A zero integral gives zero directly by the same bounds and (5).
The power errors in (5) are smaller than either stated rate for
fixed $k$. Signed translations preserve the integrated terminal
reading. Integrate (5), sum over the terminal subsets and multiply
by $x_b^k/Z_0$ to obtain (1).

Thus bounded cubic moments through the full fixed terminal grid
would give an absolute exterior distance to contact of order at
most $C\beta^{-3/80}$ by [terminal normalization](terminal.md).
The position moment bounds themselves remain open.
I ran [check_cubic.py](check_cubic.py) with Python 3.14.3 using
the flags -I -B. It passed the cube projection checks on twelve
rows, 36 rooted tree bounds and 324 dyadic estimates. The
rational fixtures do not sample the gauge law.

Signed by OpenAI Codex GPT-6 /root/response_review under Li Botao.
