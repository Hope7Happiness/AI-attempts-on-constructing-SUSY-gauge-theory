# A bound for the physical Pfaffian using only centered fine insertions

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18
at D01, D02 and E11. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
15 December 2026, Los Angeles. Input main
**8609bef29759ff6a5b72832e53b27aed12bca160**.

## 1. An inequality in the original gauge integral

Use [the mixed centered minor (1)–(4)](overlap_centered_minors_dec15.md)
**33e1a6db69fe86fd13a96d53f4fb04fc8aa2226c**
at **792f0251698116775eeefdae589d4a0af403343e**,
[the local line factors](reflected_chiral_powers.md)
**d2bf399dc4abe6e977c17d17dd8ed9c8ea378ed1**
and [the terminal normalization](terminal_quadratic_response.md)
**9fc9350c7efc6f221c0be465f6d83882d2768f81**.
Keep the full massless adjoint half overlap, original
thermal seam, positive Majorana exponent, smooth collar
and all modes at $N=32b$, $b=3^j\ge3$. Put
$V=N^4$, $x_b=2/(b+1)$, and let $Z_0$ be the positive
massless vacuum integral in the gauge weight $d\mu_\beta$.

Fix $k_+$ plus and $k_-$ minus terminal quaternionic
coordinate lines, $k=k_++k_-\ge1$. Take the ordered
list of the plus lines followed by the minus lines.
Let $R_\pm$ be their fine inclusions under $Q_b^*$;
write $B(R_+,R_-)$ for the undivided centered reading
in the cited minor formula. Its factor per projection
$P_i$ is $\lambda^T C P_i\lambda/2-1$, with $C$ the
original charge matrix. The complete kernel and inverse
on its complement are included even at singular fields.

For an ordered tuple $X=(X_1,\ldots,X_k)$ of physical
grid sites put

$$
 \mu_N(\{X\})=
 \frac{x_b^k}{Z_0}\int
     \sum_{I,J\ {\rm line\ lists\ at}\ X} B(I,J)\,d\mu_\beta .        \tag{1}
$$

The fine lists use the indicated chiralities and one
of three color lines at each insertion. A repeated
identical line contributes zero. Distinct lines at one
site remain, including opposite chiralities. This is
the ordinary ordered coefficient of the product of
centered line factors with one site strength for each
chirality. Indeed polarize with a distinct label per
insertion and take each profile to be the indicator of
its prescribed site. Summing the line lists removes
the choice of local color frames. Every summand is
nonnegative. There is no spectral selection in (1).

Let $\lambda_N$ be product probability choosing each
point uniformly in its assigned terminal cell of
$b^4$ sites, independently even for repeated cells.
For the terminal reading we claim

$$
 \boxed{\displaystyle
 \left(\frac{x_b^k}{Z_0}\int B(R_+,R_-)\,d\mu_\beta\right)^{1/2}
 \le\sum_{X\ {\rm tuples}}
                \sqrt{\lambda_N(\{X\})\mu_N(\{X\})}.}                \tag{2}
$$

In the row and column expansion of the cited minor (4)
retain the actual quaternion norms of the coordinate
coefficients. At a prescribed site of its cell the three
coefficients of a single transported line have sum of
squared norms $b^{-4}$ by unitary transport. Off the cell
all vanish. For this tuple the list of products of the
coefficient norms therefore has squared norm
$\lambda_N(\{X\})$. Cauchy–Schwarz in the line lists
bounds its contribution to $\sqrt{B(R_+,R_-)}$ by

$$
 \sqrt{\lambda_N(\{X\})}
       \left(\sum_{I,J\ {\rm line\ lists\ at}\ X}B(I,J)\right)^{1/2}.
$$

Sum and take the triangle inequality in the gauge
$L^2$ norm with measure $x_b^k d\mu_\beta/Z_0$.
This proves (2) with constant one.

## 2. A weight for all multiple collisions

For $k\ge2$ let $q_{ij}$ be the squared chord
$\sum_{\ell\ {\rm axes}}(2-2\cos(2\pi(X_i-X_j)_\ell))$.
Keep an explicit mesh term and define

$$
 \begin{aligned}
 t_{ij}&=\max(N^{-1},\min(1,\sqrt{q_{ij}})),\\
 w(t)&=t^4(1+\log(1/t))^2,\quad 0<t\le1,\\
 w_N(X)&=\min_{T\ {\rm spanning\ trees}}
               \prod_{\{i,j\}\in T} w(t_{ij}).
 \end{aligned}                                                       \tag{3}
$$

A spanning tree joins the $k$ labels by $k-1$ edges
with no cycle. Use $w_N=1$ for $k=1$. The function
$w$ increases from zero to one. If $l$ positions are
exactly coincident one can include $l-1$ edges among
them. Their contribution to that product is
$[N^{-4}(1+\log N)^2]^{l-1}$. More generally each
disjoint cluster may contribute such a tree and the
clusters can then be joined. Exact contacts keep their
original values in (1).

For any subset $A$ of the tuples, Cauchy–Schwarz gives

$$
 \sum_{X\in A\ {\rm tuples}}\sqrt{\lambda_N(\{X\})\mu_N(\{X\})}
   \le\sqrt{\lambda_N(\mathbf1_A/w_N)\,\mu_N(\mathbf1_A w_N)} .
                                                                         \tag{4}
$$

The following uniform inverse bounds are the reason
for (3), with $0<\rho<1/2$ and $k\ge2$,

$$
 \lambda_N(1/w_N)\le C_k,\qquad
 \lambda_N\!\left(\mathbf1_{\{\min_{i<j}t_{ij}\le\rho\}}/w_N\right)
                 \le\frac{C_k}{1+\log(1/\rho)} .                      \tag{5}
$$

Indeed, conditional on one point, under $\lambda_N$
the second has probability at most $C u^4$ of
$t_{ij}\le u$ for $0<u<1$. It is zero for $u<N^{-1}$;
otherwise the number of grid sites is at most
$(1+Nu/2)^4$ by the circle chord inequality, and the
cell probability per site is at most $32^4/V$.
The same bound works at one after enlarging $C$.
On $2^{-j-1}<t_{ij}\le2^{-j}$ with integer $j\ge0$,
the expected inverse weight restricted to the shell
is at most $16C/(1+j\log2)^2$. Its sum is bounded,
and the sum for shells meeting $t_{ij}\le\rho$ is
at most $C'/(1+\log(1/\rho))$ by integral comparison.

Bound the maximum inverse tree product by the sum
over trees. For each tree integrate leaves first,
using the one-edge bound conditional on the parent.
For the second estimate of (5) one may restrict the
sum to trees having a short edge. Indeed a minimum
product tree can be chosen to contain a shortest edge.
Add that edge and remove another on the resulting
cycle, which cannot increase the product. Mark one
such edge in the sum, keep the restriction on it and
use the tail bound when integrating that leaf. These
arguments prove (5) with constants depending only
on $k$ and the fixed terminal side.

## 3. A sufficient condition on the actual local readings

Let $r=12\cdot32^4$ be the complex terminal rank.
Suppose at the finitely many chiral counts available
among its $r/2$ lines there are bounds

$$
           \boxed{\displaystyle \sup_N\mu_N(w_N)<\infty .}           \tag{6}
$$

The measures in (1) depend on the counts. Then every
normalized terminal word is bounded uniformly against
bounded gauge spectators at this fixed resolution.

To see the exact normalization, for
$c_b=(1-b^{-1})/2$ and charge $C$ the physical top
density is $T_b=c_b^{r/2}\operatorname{Pf}
(C[D+(bc_b)^{-1}Q_b^*Q_b])$. Use the centered factors
to expand it,

$$
 \frac{\int T_b\,d\mu_\beta}{Z_0}
   =\left(\frac{1+b^{-1}}2\right)^{r/2}
      \left[1+\sum_{\substack{S\ne\varnothing\\
                           {\rm terminal\ line\ subsets}}}
         \frac{x_b^{|S|}}{Z_0}\int B(R_+(S),R_-(S))\,d\mu_\beta
      \right].                                                       \tag{7}
$$

Indeed $(1-u)^{r/2}$ times the Pfaffian at added
strength $u/(1-u)$ on the full terminal projection
is the product expansion before the physical scalar.
At $u=x_b$, $u/(1-u)=1/(bc_b)$ and
$c_b/(1-u)=(1+b^{-1})/2$. There are no ordering
factorials in this subset sum. Each nonempty term
is bounded by $C_{|S|}\mu_N(w_N)$ by (2), (4) and (5).
The [fixed-resolution word bound](terminal_normalization_equivalence.md)
**ef6705e3d242dbf45e254e813260a56b1f1575b1**
now proves the assertion.

By (4)–(6) the part of the right side of (2) at
shortest chord at most $\rho$ tends uniformly to
zero as $\rho\downarrow0$ for $N\ge1/\rho$.
The estimate concerns a positive upper bound on
the coherent reading. It does not split the actual
terminal Pfaffian into spatial probabilities. The
criterion uses every positive singular mode, retains
mixed and like-chirality contacts with their prescribed
coefficients and does not divide by a vanishing
fixed-field vacuum.

For an indication of the borderline in this method,
at $k=2$ take both cells equal and replace $w(t)$
by $t^4$. Then $\lambda_N(t_{12}^{-4})$ is unbounded.
With probability bounded below independently of $b$
the first site is in the central half of the cell.
For powers of two $l$ with $1\le l\le b/16$, take
each of the four positive coordinate displacements
in lattice units in $[l,2l)$. The second point stays
in the cell, giving $l^4$ disjoint choices per shell,
and $t_{12}\le 8\pi l/N$. Each shell therefore contributes
at least $l^4 b^{-4}(N/(8\pi l))^4$ conditional on
that first point. This proves the divergence of the
inverse test only. It does not show that (6) fails,
or that the logarithm is necessary for actual fields.
The interacting bound (6) is open.

[Exact diagnostics](check_overlap_tree_moments_dec15.py)
test ordered versus subset coefficients, unitary color
transport, the tree minimum, shell sums and the
mesh contact factor.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
