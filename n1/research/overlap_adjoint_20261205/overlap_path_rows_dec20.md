# Exact color rows with scale-dependent transport errors

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**3b406b13ce754b73f3da17b249a471f61a8f1258**.

Use the **full law** event $\mathcal E$ of
[translated tails (2)–(4)](overlap_path_law_dec20.md)
at **fb04ebcbbf71d2727bc9e987a0263b2f9fd2ff46**. In particular
$N=32\cdot3^i$, $V=N^4$, $\ell=1+\log\beta$,
$s=\ell^{33}/\beta^{3/2}$, $\epsilon=(s/\beta)^{1/4}$. Put
$\alpha=\sqrt{\ell/\beta}$ and let $R$ be the largest dyadic
integer at most $1/\epsilon$. Thus $\alpha\sqrt R\to0$.
For a site array $M$ use $|M|_p=\langle\|M\|_{\rm HS}^p\rangle^{1/p}$
with site mean and Hilbert–Schmidt block norm, and $|M|_\infty$
the maximum of the same block norms. The constants can depend
on the fixed exceptional probability exponent in translated tails.

## 1. Statement

There is a real three-row matrix $F(x)$ on a common list of
copies of adjoint color, with $F(x)F(x)^\dagger=1_3$ identically.
For straight adjoint transport $O(x,y)$ from $y$ to $x$ in any
fixed directed axis, with $y$ displaced by $h$ steps, $1\le h\le R$,
there is a splitting on $\mathcal E$,
$$
 \boxed{\begin{aligned}
 O(x,y)F(y)-F(x)&=M(x)+L(x),\\
 |M|_\infty&\le C\ell\alpha\sqrt h,\qquad
 |L|_4\le C\ell^2 h\epsilon .
 \end{aligned}}                                                      \tag{1}
$$
This concerns color alone. Spin identity and the original temporal
spin seam can be used throughout when extending $F$ to spinors.
This construction does not replace the original terminal rows.

In proving a splitting with two bounds, a scalar upper bound on
the block norm by $a+b(x)$ with $a,b\ge0$ suffices. Clip the
matrix radially at norm $a$. The remainder has norm at most
$b(x)$. For fixed nonnegative weights $w_z$ of squared sum one
and errors $L_z(x)$,
$$
 \left|\left(\sum_{z\ {\rm offsets}} w_z^2
             \|L_z(x)\|_{\rm HS}^2\right)^{1/2}\right|_4
       \le \left(\sum_{z\ {\rm offsets}}w_z^2 |L_z|_4^2\right)^{1/2}.
                                                                         \tag{2}
$$
This is the triangle inequality in the second mean. We also
use it for probability weights on pairs of paths.

## 2. Transport to many nearby vertices

For dyadic $d\le R$ and centered site displacements $z$, take
$w_d(z)$ equal to $(1-|z|_\infty/d)_+$ divided by its Euclidean
norm over displacements. The unnormalized norm is between
$c d^2$ and $C d^2$, by the inner half box and support.
The Euclidean distance between $w_d$ and its translate by $h$
along an axis is at most $C\min(1,h/d)$ by its Lipschitz
constant on the union of the two supports.

Index the block columns by terminal vertex $u$. With uniform
offsets modulo $d$ in four coordinates, go from $x$ through
the lower dyadic anchors up to side $d$ as in
[segment frames §2](overlap_path_frames_dec20.md). End by
coordinate-order runs from that last anchor to $u$, **without**
the last move to the old coarse corner. Denote the adjoint
transport on this path by $P(x,u)$ and its offset average
by $\overline P(x,u)$. Use only $u$ within distance $2d$ in
maximum norm on the short lift. Define
$$
            B_d(x)_u=w_d(u-x)\overline P(x,u).
$$
The field is periodic since changing a lift permutes offsets.
One has $B_d B_d^\dagger\le1_3$ by contraction of the average.

Here are the two bounds needed at each level. Put
$E_d(x)=\operatorname{tr}(1_3-B_d(x)B_d(x)^\dagger)$,
$b_d(x)=\|O(x,y) B_d(y)-B_d(x)\|_{\rm HS}$. Then
$$
 \begin{aligned}
 |\mathbf1_{\{E_d>1/4\}}|_4&\le C d\epsilon,\\
 b_d(x)&\le C(\min(1,h/d)+\alpha\sqrt h)+l_d(x),
                       & |l_d|_4&\le C\ell h\epsilon,\quad l_d\ge0 .
 \end{aligned}                                                       \tag{3}
$$

For the first, $E_d$ equals half the weighted mean of
$\|P(x,u)-P'(x,u)\|_{\rm HS}^2$ with weights $w_d(u-x)^2$
and independent offsets. For a fixed displacement $u-x$
and fixed offsets **relative to $x$**, all the sorting
rectangles are translates of fixed shapes. Incrementally
sort the prefix before the next four runs as in segment
frames §2. At level $k$ this costs at most a fixed number of
rectangles of longer length at most $C k$ with $k$ dyadic.
The last runs and join cost the same at $k=d$. This uses
lifted displacements, also across a periodic seam. Thus by
(4) of translated tails the norm of the path difference is
bounded by $C\alpha\sqrt d$ plus an array of fourth mean
norm at most $C d\epsilon$, by two geometric sums.
All lengths are below $\beta$ eventually. By (2) the same
bounds hold for $\sqrt{2E_d}$. The uniform term tends to zero
even at $d=R$, giving the first line of (3).

For the second, $h>d$ uses only the uniform bound $2\sqrt3$.
For $h\le d$ the change of weights costs $C h/d$ and one
may use $w_d(u-x)$ throughout the remaining comparison.
For these $u$ the second distance is at most $2d$. Couple
the same offsets on the lift at the two sites, with the same
final vertex $u$. At first meeting of the lower anchors at
side $k$, sort both prefixes and the connecting segment.
Here $h<k$ and the same bounds are $C\alpha\sqrt k$ and
$C k\epsilon$. If there is no meeting, compare through $u$
at scale $d$. The meeting and miss probabilities are bounded
by $\min(1,2h/k)$ and $h/d$ respectively. The probabilities
are used **before** the column square sum, by linearity
of the two coupled averages. For fixed $u-x$ the uniform
cost is at most $C\alpha\sqrt h$, by splitting the geometric
series at $h$. The fourth mean cost is at most
$$
          C\epsilon\left(h+\sum_{\substack{k\le d\\\rm dyadic\ levels}}
                                  \min(k,2h)\right)\le C\ell h\epsilon .
$$
Apply (2) to the block columns, proving (3).

## 3. Preserving the exact color identity

Use the recursion of [color resolution §§2–3](overlap_color_resolution_dec13.md)
at **bc75f5ff6f69ff7c1dfb01831c4994148741be84** with the new $B_d$.
Start with $F_1=B_1$, the identity at column $x$. For each
successive dyadic $d$ let $\theta$ rise linearly from zero at
$1/4$ to $\pi/2$ at $1/2$, constant outside. Put
$c_d=\cos\theta(E_d)$, $s_d=\sin\theta(E_d)$ and
$$
       F_d=[\,c_d(B_d B_d^\dagger)^{-1/2}B_d,\quad s_d F_{d/2}\,],
                 \qquad F=F_R .
$$
Use zero for the first block whenever $c_d=0$.
Otherwise every eigenvalue in the inverse square root exceeds
$1/2$. Thus $F_d F_d^\dagger=1_3$ by induction. For the
squared difference $a_d=\|O(x,y)F_d(y)-F_d(x)\|_{\rm HS}^2$
the same inverse-square-root Lipschitz bound and the identity
for the second block give
$$
               a_d\le C b_d^2+s_d(x)s_d(y)a_{d/2}.
$$
This argument uses only orthogonality of $O(x,y)$ and holds
at every displacement. Taking square roots and iterating gives
$$
 \sqrt{a_R}\le C b_R+C\sum_{\substack{d<R\\{\rm dyadic\ levels}}}
                         \mathbf1_{\{E_{2d}(x)>1/4\}}b_d .
$$
In (3) the top weight change costs $C h/R\le2C h\epsilon$.
At every lower level the fourth mean of the weight change
including its indicator costs $C\min(1,h/d)d\epsilon\le C h\epsilon$.
Sum the remaining two terms over at most $C\ell$ levels.
This proves (1) without discarding any site or requiring a
global gauge frame.

[Exact checks](check_overlap_path_rows_dec20.py) cover the terminal
weights, meetings before averaging, row deficits, normalization,
exceptional cutoffs and the dyadic sums.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
