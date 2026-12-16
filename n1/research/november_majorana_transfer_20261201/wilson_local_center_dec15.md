# Concentration of local gauge observables about a common quadratic integral

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
15 December 2026, Los Angeles. Input main
**922fc36c9d7f77184b94d47245dd294c1da19fea**.

## 1. A center independent of the volume

Use the [pure gauge laws, §1](../joint65_20261211/joint_strip_law_dec12.md)
**0463a455ae4b7f3692359626d6d3490d8b8326c0**.
On the periodic side $N$, $V=N^4$, $\beta=4/g^2$ with
$\beta/\log N$ in a fixed compact positive interval,
the fundamental gauge links are integrated against
product Haar probability with weight

$$
 e^{-\beta E}\prod_{f\ {\rm faces}}w(U_f),\qquad
 E=\tfrac12\sum_{f\ {\rm faces}}|1-U_f|^2 .
$$

Here $U_f$ is the ordered plaquette and the distance is
the fundamental quaternion chord, one orientation per face.
Wilson has $w=1$. The pure estimate also permits a fixed
central $0\le w\le1$ with $1-w(U)\le C|1-U|^2$ near
identity, such as the normalized smooth overlap collar.
Write $\mathbb P_{\rm g}$ for the resulting probability.
No comparison of fermionic laws is used in this note.

Set

$$
 J=\lfloor\beta^{1/500}\rfloor,\qquad
 L=\lfloor\beta^{1/22}\rfloor,\qquad
 \zeta=\beta^{-8/22},\qquad t=J^{-19}.
$$

Let $F_y$ be real translates of the same gauge-invariant
function of links in the cube of maximum radius $C_0J$
centered at the site $y$. The underlying rule can depend
on $\beta$ and additional parameters, but is identical
for the orders of volume being compared. Suppose $F_y(1)=0$,
$|F_y|\le C_0 J^{1/2}$ on all fields. In the link charts
of [conditional cell §2](wilson_conditional_cell_dec13.md)
**ae12745cb80c2d26aa15180f94f03dff62f90fa7**,
with fundamental generators $-\mathrm i\sigma_j/2$ for
Pauli matrices $\sigma_j$, use the maximum Euclidean
angle norm over the link list. Assume continuous derivatives
of orders $j=1,2,3$ bounded in its multilinear norm by
$C_0J^{j+1/2}$ on a fixed neighborhood of zero in that norm.
Constants below may depend on $C_0$ and this neighborhood.

There is a real $a$ independent of $N$, specified in (2),
such that for every such rule

$$
 \boxed{\displaystyle
 \mathbb P_{\rm g}\left\{
      \left|\frac{\beta}{V}\sum_{y\ {\rm sites}} F_y-a\right|
                                      > J^{-1/4}\right\}
              \le 2\exp(-c V J^{-77/4}).}                           \tag{1}
$$

The estimate is uniform in the choice of a deterministic
rule. The event need not work for all rules simultaneously.
A mass integral of local functions with a probability
weight is itself one rule if the bounds are uniform.
The center can also be used when two different volumes
are separated by a bounded number of lattice sites.

Take an open cube of $L^4$ sites with the increasing-axis
tree from the [moving cell, §3](wilson_moving_cell_dec15.md)
**3a58b80703adf9c674d98fb9234ec21567b33d32**.
Use all nontree angles $x$, assigning zero on the tree.
Let $E_L$ sum only internal faces and let
$Q(x)=\|\mathrm d x\|^2/8$ be its quadratic term, with
$\mathrm d$ the oriented face difference. Indeed
$S_W=4E$ and the linearized chord is half the curl length.
Write $I$ for the sites at distance at least
$\lceil C_0 J\rceil+2$ from the boundary, $F_I=\sum_{y\in I\ {\rm sites}}F_y$ and $F_I^{(2)}$ for its quadratic Taylor term
in this chart. Use expectation $\mathbb E_Q$ in the real
Gaussian of density proportional to $e^{-\beta Q}$ on all
nontree coordinates. Take

$$
                         a=\frac{\beta}{|I|}
                                    \mathbb E_Q F_I^{(2)} .           \tag{2}
$$

No unknown infinite-volume pressure occurs in this formula.

## 2. Bounds inside one cube

The first derivative at the identity vanishes on each
link separately. It is an invariant covector on the
adjoint representation by constant gauge conjugation.
For a small cube of radius $C_0J$ centered on a retained
site, rotate to its own increasing-axis tree. Every
link has chord bounded by $C J$ times the largest face
chord in that cube, by commuting the last step past
later axes. Whenever this upper bound is small, Taylor's
formula and the fixed chart give

$$
 |F_y|\le C J^{9/2}
                   \max_{f\ {\rm in\ this\ cube}} |1-U_f|^2 .
$$

Otherwise the global bound gives the same estimate with
a larger constant. A face belongs to at most $C J^4$
such cubes. Consequently on all links, and then by
scaling the nontree coordinates to zero,

$$
 \sum_{y\in I\ {\rm sites}}|F_y|\le C J^9 E_L,
 \qquad |F_I^{(2)}(x)|\le C J^9 Q(x),\qquad |a|\le C J^9 .           \tag{3}
$$

The last inequality uses $\beta\mathbb E_Q Q$ equal to
half the number of free real coordinates and $|I|\ge c L^4$.
On the $L$-cube the same ordered paths give

$$
       \max_e|x_e|\le 4L\|\mathrm d x\|_2,\qquad
       \|x\|_2^2\le C L^6 Q(x).
$$

In particular the Hessian of $Q$ has spectrum in
$[cL^{-6},C]$. If all internal face chords are at most
$\zeta$, the tree rotation puts all nontree angles in
$\max_e|x_e|\le C L\zeta$. On this chart, including
all configurations satisfying this angle bound with
any fixed constant, we have

$$
 \begin{aligned}
 |E_L-Q|&\le C L^7\zeta\,Q,\\
 |F_I-F_I^{(2)}|&\le C J^8 L^7\zeta\,Q .
 \end{aligned}                                                       \tag{4}
$$

For the first inequality each face remainder is bounded
by a constant times the largest angle times the sum of
the four squared angles. Each edge occurs only a bounded
number of times. For the second use the third derivative
bound and sum the largest squared angle in each small
cube by $C J^4\|x\|_2^2$. This costs $J^{7/2+4}\le J^8$.
The Haar density divided by its value at zero has log
bounded in absolute value by $C\|x\|_2^2$, by the even
smooth positive one-link Jacobian. For the collar the log
cost on this chart is at most $C E_L$.

## 3. The two integrals

Let $k$ denote the number of real nontree coordinates
in an open $L$-cube. Write $Z_L^Q$ for the integral of
$e^{-\beta Q}$ over $\mathbb R^k$ times the Haar density
at zero, once per nontree link. It is at least
$\exp(-C L^4\log\beta)$ by the upper Hessian bound.
Tree rotation is an exact product Haar change conditional
on the tree links.

For $|s|\le 2t$ insert $e^{s\beta F_I}$ in an open cube,
and write $Z_L(s)$ for this Haar integral with its internal
action and collar. Then

$$
 \log\frac{Z_L(s)}{Z_L^Q}
 \le s|I|a+C L^4\big(L^{-1}+s^2 J^{18}\big).                         \tag{5}
$$

Indeed off the smooth region some chord exceeds $\zeta$,
so (3) bounds this whole contribution by
$e^{-\beta\zeta^2/4}$ for large $\beta$.
Here $\beta\zeta^2=\beta^{6/22}$ dominates $L^4\log\beta$.
In the smooth region (4), the Jacobian estimate and
$|s|J^8\le1$ give an upper Gaussian integral on the
whole coordinate space with additional exponent

$$
          s\beta F_I^{(2)}+C\beta L^{-1} Q .
$$

Use $L^7\zeta+L^6/\beta\le C/L$.
In standard normal coordinates where
$\beta Q=|z|^2/2$, write $\beta F_I^{(2)}=z^T Bz/2$.
The real symmetric matrix $B$ has norm at most $C J^9$
by (3). The log of the integral ratio is bounded by

$$
 -\tfrac12\log\det(1-sB-C L^{-1}1)
 \le \tfrac s2\operatorname{Tr} B
                 +C k(L^{-1}+s^2 J^{18}).
$$

The scalar expansion follows from $|s|\|B\|+C/L<1/2$.
The displayed linear term is $s|I|a$. Even for negative
linear term the discarded rough contribution relative
to this bound is at most $e^{-c\beta\zeta^2}$, proving (5).

Tile with $M=\lfloor N/L\rfloor^4$ complete cubes, leaving
the remaining sites aside. For the **full** pure partition
$Z_{\rm g}$ we need the lower bound

$$
                    \log Z_{\rm g}\ge M\log Z_L^Q
                                  -C V L^{-1}\log\beta .             \tag{6}
$$

Fix the disjoint trees by site rotations, leaving all
other links Haar. In the resulting frames constrain all
links other than internal tree links and internal nontree
links with both endpoints strictly off the boundary, to
chord at most $\beta^{-2}$. This fixes to small balls
only $O(M L^3+V L/N)=O(V/L)$ links. Their Haar log price
fits (6). All faces not internal to any complete cube
now cost a total $O(V\beta^{-3})$ in the log of the
Boltzmann weight and at most $O(V\beta^{-4})$ for the
collar. In internal faces setting the constrained links
exactly to identity changes the log weight from the action
by at most $C V/\beta$ by bounded derivatives. For a general
allowed collar use its lower bound on the small angle
region directly, with the sum of actual deficits at most
the sum for these zero settings plus $C V\beta^{-2}$.

In each cube integrate the remaining angles over
$\max_e|x_e|\le L\zeta$. With the other coordinates zero
the restricted Hessian is a principal submatrix of the
one above. By (4) the lower Gaussian weight may be taken
as $e^{-(1+C/L)\beta Q}$ on this subspace, with the Haar
density at zero and the collar cost included. The removed
$O(L^3)$ coordinates change the log Gaussian integral by
at most $C L^3\log\beta$. Indeed the determinant ratio
is the determinant of a Schur complement whose inverse
is the compression of the inverse Hessian, with the
same spectral bounds. The change in precision costs
$C L^4/L$ more.

The angle restriction retains at least half the latter
Gaussian integral for large $\beta$. Each real coordinate
has variance at most $C L^2/\beta$ by the individual
curl bound in §2, which holds also on the subspace.
The union bound for the Gaussian tails costs
$C L^4 e^{-c\beta\zeta^2}$. Multiplication over the
cubes gives (6). In particular no surface term of
order $\beta V/L$ is paid.

## 4. Removing the boundaries of the observable

Average the tiling over all $V$ translates, including
translation of the unused sites. Every site is retained
a fraction $p=M|I|/V\ge1/2$ of the time for large $\beta$.
For either sign use Jensen's inequality on the exponential
of this translation average. Every translated numerator
is bounded above by the product of $M$ open integrals
$Z_L(\pm t/p)$, dropping all other plaquette factors since
each is at most one. Thus by (5)–(6)

$$
 \log\mathbb E_{\rm g}
 \exp\!\left[\pm t\left(\beta\sum_{y\ {\rm sites}}F_y-Va\right)\right]
              \le C V\big(L^{-1}\log\beta+t^2 J^{18}\big).
$$

The center cancels exactly since $M|I|/p=V$.
Both terms in parentheses divided by $tJ^{-1/4}$
tend to zero. Indeed $77/2000<1/22$ and
$tJ^{18+1/4}=J^{-3/4}$. Exponential Markov proves (1).

This estimate bounds fluctuations around (2). It neither
requires that (2) have a limit nor identifies a physical
mass. The [exact checks](check_wilson_local_center_dec15.py)
test the curvature normalization, Gaussian restriction,
translation average, Taylor costs and concentration powers.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
