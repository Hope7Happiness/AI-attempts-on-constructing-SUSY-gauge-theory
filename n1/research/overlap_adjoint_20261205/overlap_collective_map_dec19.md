# Simultaneous real variations of the thermal overlap in all regular link axes

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **25a5c5338536ca36d70a1e318499826213f64ad5**.

Use [the gradient calculation §§1–2](overlap_collective_gradients_dec19.md)
at **1ee2de1b6b9cc652149c0272e6837e7ad71c97f7**, with its original
gauge and Majorana law, $N,\beta,V,D,G,J$, chiral spaces, raw axes
and fixed event $\mathcal A$. Take any fixed strict relaxation
$\mathcal A'$ as there. At every field in $\mathcal A$ fix $P$ for
the Schur calculation at that field, even when the image has a
different low projection. We use the actual gauge variables and
keep their Jacobian.

## 1. Coordinate choices

Take $q\ge1$. At a site $x$ let $P_x$ evaluate the twelve complex
coordinates. For each chirality use the three quaternionic basis
columns per site, in orthonormal frames with their antiunitary
partners. Take $q$ such coordinate columns in the smaller chirality,
$q+h$ in the larger, allowing repetitions. If $E_\pm$ are the two
lists as isometries on individual columns, write
$$
          H_\pm=\sqrt V\,P_\pm E_\pm .
$$
We require each chosen site to satisfy
$$
      V\|P_x P\|_{\rm HS}^2\le A_0,\qquad
      N^2\|P_x J\|_{\rm HS}^2\le A_0,                               \tag{1}
$$
and each of the two square maps onto the respective chiral spaces
to have least singular value at least $c_0$. Call such lists
admitted. The fraction of admitted lists in independent uniform
counting probability is at least a fixed $c>0$.

In fact the two site averages in (1) are bounded. Choose $A_0$
so large that fewer than $\epsilon V/2$ sites fail. For every unit
column in either space, pair it with any unit column in the other.
The co-presence condition supplies at least $\epsilon V/2$ retained
sites with rescaled norm on the first column at least
$\epsilon/\sqrt{A_0}$. At each one, some coordinate column after
projection and rescaling has the corresponding scalar product at
least $\epsilon/\sqrt{3A_0}$ in quaternion norm. Choose a unit
column orthogonal to the preceding choices at each step. The
new column has distance at least that fixed bound from the span
of its predecessors. This gives the probability claim by iteration
and a common $c_0$ by triangular inversion in the two fixed
dimensions. All columns have norm bounded by $\sqrt{A_0}$.

For a quaternionic matrix $t$ of size $(q+h)$ by $q$ with real
Frobenius norm at most one, use the real matrix inner product
$\langle A,B\rangle=\operatorname{Re}\operatorname{Tr}_{\mathbb C}(A^*B)/2$,
the sum over the quaternionic coordinates of the ordinary real
four-coordinate products. For link axis $i$ define the raw velocity
$$
   v_i(t)=\frac{\beta^{-2}}{\sqrt V}\,\xi_i^2
                    \langle A_i,H_+tH_-^*\rangle,\qquad
   A_i=V P_+D_i P_- .                                               \tag{2}
$$
Let $v_e(t)$ be the Lie element with these three coordinates on $e$.
Set $F_t(U)_e=\exp(v_e(t))U_e$. Every velocity is computed at
the input. In particular the path to the image uses $F_{rt}(U)$
at $0\le r\le1$. With a fixed coordinate list and $t$, we claim:

* $F_t$ takes the admitted part of $\mathcal A$ injectively into
  $\mathcal A'$, with unchanged index.
* For the Jacobian $\mathcal J_t$ relative to product Haar, at
  every such input of positive gauge weight there is a real
  linear functional $\ell_U(t)$, allowed to depend on the list,
  such that
  $$
    \log\frac{\mathcal J_t(U)(w p_{\rm hard})(F_t(U))}
                       {(w p_{\rm hard})(U)}
                 =\ell_U(t)+O(1).                                   \tag{3}
  $$
  The constant is uniform. No bound on that linear functional
  is assumed.

## 2. A derivative estimate on the active coordinates

Write $\mathcal I$ for all axes on the links in the support of
the relaxed velocity cutoff of the gradient calculation. Use
a fixed compact relaxation for the three tests on these links.
The same proof applies if (1) is relaxed by a fixed factor.
With $R_\zeta=(\zeta-G)^{-1}$ on the separating circle or at
$\pm\mathrm i$, define $k_{ij}$ by a constant times the sum of
$$
 e^{-c\operatorname{dist}(i,j)},\quad
 N\|B_iR_{\mathrm i}B_j\|_{\rm HS},\quad
 N\|B_iR_{-\mathrm i}B_j\|_{\rm HS},\quad
 N\int\|B_i R_\zeta B_j\|_{\rm HS}|d\zeta|
$$
and the reverse terms. Here the integral is on the circle, $B_i$
is the square root of the exponential weight, and $c$ is small
enough for the differentiated sign contour. A site $x$ in (1)
can serve as the first label, with $B_x$ replaced by the site
projection. For each such $i$ or $x$,
$$
                       \sum_{\substack{j\\\mathrm{axes}}} k_{ij}^2\le C .
                                                                    \tag{4}
$$
Indeed $\sum_j B_j^2\le C1$ by exponential decay and bounded
incidence, $\|B_i J\|_{\rm HS}\le C/N$, and
$|R_\zeta|=|R_\zeta^*|\le C J$. Use Cauchy–Schwarz over the
fixed contour before summing.

For $i,j\in\mathcal I$, using raw derivatives, the localized
resolvent formula gives
$$
 \begin{aligned}
 \|\partial_j P\|&\le C/\sqrt V,\qquad
 \|B_i(\partial_j P)P\|\le C k_{ij}/\sqrt V,\\
 \|B_i\partial_j R_{\mathrm i}\|_{\rm HS}&\le C k_{ij}/N,\\
 |\partial_j\xi_i|+\|\partial_j A_i\|_{\rm HS}
                                      &\le C(k_{ij}+1/\sqrt V).
 \end{aligned}                                                       \tag{5}
$$
For the first line use the Riesz formula with the rightmost
resolvent on $P$, the insertion $2N\,\mathrm{chir}\,B_j L_j B_j$
and $\|B_jP\|_{\rm HS}\le C/\sqrt V$. The second uses the same
insertion with $\|B_jR_{\mathrm i}\|_{\rm HS}\le C/N$.
The off-plane block $P(\partial_j P)(1-P)$ after left localization
costs $C/V$. Thus differentiating $V\|B_iP\|_{\rm HS}^2$ and
$N^2\|B_i R_{\mathrm i}\|_{\rm HS}^2$ gives the last bound for
the cutoff, with incident face derivatives covered by the
exponential term of (4). In $A_i$, a hit on either outer projector
uses this same localization and $C/\sqrt V$ on the opposite end.
A hit on $D_i$ uses the two localized factors and exponential
separation of [link divergence (7)](overlap_quartet_divergence_dec19.md)
after restoring raw derivatives. The Lie derivative on the same
link only changes the constant. The bounds for the projection
apply to its two chiral summands, since chirality commutes with it.
They also give
$$
        \|\partial_j H_\pm\|_{\rm HS}
             \le C\left(V^{-1/2}
                +\sum_{\substack{x\\\mathrm{chosen\ sites}}} k_{xj}\right)
$$
by the adjoint site estimate. On active links $\|A_i\|_{\rm HS}\le C$
by the two low legs. It follows from (2), (4) and (5) that
$$
  \max_e |v_e|\le C\beta^{-2}/\sqrt V,\qquad
  \sum_{\substack{i,j\in\mathcal I\\\mathrm{raw\ axes}}}
                          |\partial_j v_i|^2\le C\beta^{-4}.           \tag{6}
$$
A row of the derivative vanishes at an inactive link. No estimate
of all the other **columns** is necessary.


## 3. The image and its multiplicity

For every link displacement bounded by $C\beta^{-2}/\sqrt V$
in the maximum metric, the stencil and uniform Wilson gap give
$\|\Delta D\|\le C'\beta^{-2}/\sqrt V$. The bound follows
from the direct-sum form of each shifted hop and the sign contour.
In particular $\|\Delta G\|\le C'\beta^{-2}/N$. At any point
on the linkwise shortest segment to the image the hard and low
bounds retain their slack, the trace of $J^2$ grows by a factor
at most $1+O(\beta^{-2}/N)$ by the resolvent identity, and
$\|\Delta P\|\le C\beta^{-2}/N$. The projection pairing and
site Markov argument of gradient §3 preserve both spatial tests.
The total deficit changes by at most $C V\beta^{-2}/\sqrt V$.
All changed faces have fixed initial margin and all others
are unchanged. The gap preserves the index.

At any initially regular link or chosen site, the localized
resolvent bound stays $C/N$ along such a segment by Neumann
inversion with the original resolvent on the left. The localized
Riesz difference is at most
$$
                 C N^{-1}\|\Delta G\|
                       \le C'\beta^{-2}/\sqrt V .                   \tag{7}
$$
This also works starting from the other end. Suppose two admitted
inputs $U,U'$ give the same image. They agree off the union of
the two sets of moving links. Every link in the union is regular
with fixed relaxation from at least one end. Along their shortest
segment the tests needed in (4)–(6) hold on this union by (7)
and fixed margins. In (6) allow every column in this union
and every row in it, with zero rows when the speed and its
derivative vanish. These estimates did not require a lower
bound on $H_\pm$. Integration along the segment gives
$$
 \left(\sum_{\substack{e\\\mathrm{links}}}
            |v_e(U)-v_e(U')|^2\right)^{1/2}
                  \le C\beta^{-2}\operatorname{dist}_2(U,U'),
$$
where $\operatorname{dist}_2$ uses the product round metric.
By equality of images and bi-invariance, the left side is at
least a constant times this distance, using the uniform local
Lipschitz bound for the exponential. Thus $U=U'$ for large $N$.

## 4. The Jacobian and the full density

Use left multiplication to identify the tangent slots with
Lie coordinates. For $\delta U_e=X_e U_e$ the output variation
in the corresponding coordinates is
$$
   \operatorname{Ad}_{\exp v_e}
    \left(X_e+
       \int_0^1\operatorname{Ad}_{\exp(-r v_e)}
                      (dv_e[X])\,dr\right).
$$
Remove the orthogonal blocks of determinant one. Inactive
rows are identity rows. The remaining determinant is that
of $1+C_v\,dv$ restricted to the active square block, where
$C_v$ denotes the displayed block integrals. On this block
$\|C_v-1\|_{\rm HS}\le C\beta^{-2}$ by (6), since the number
of axes is $12V$. The derivative block has the same bound.
Consequently the Jacobian is positive and the log series gives
$$
    \log\mathcal J_t(U)
          =\sum_{\substack{i\\\mathrm{raw\ axes}}}\partial_i v_i(t)
                            +O(\beta^{-4}).                          \tag{8}
$$
Indeed the missing part of the linear trace is a product of
two Hilbert–Schmidt factors, and the series from degree two
is bounded by twice the squared Hilbert–Schmidt norm for
large $N$. The sum in (8) is linear in $t$ on the full index
set, independently of possible zero velocities.

For the remaining part of (3) apply
[link divergence (8)–(9)](overlap_quartet_divergence_dec19.md)
along the product geodesic $F_{rt}$. The hard log uses the
same separated trace function for any fixed cluster rank.
The Hessian there in raw axes costs at most
$$
 C\sum_{\substack{e\\\mathrm{moving\ links}}}
                 (\beta+N^2\|B_e J\|_{\rm HS}^2)|v_e|^2
                 \le C'\beta^{-3}.
$$
Here the Ricci term, if subtracted, is bounded by twice the raw
metric. The incident margin and the localized estimate (7) hold
all along the path. This proves (3) with $\ell_U$ the trace in
(8) plus the ordinary first derivative of the log density.
It permits either sign, including first derivatives growing
with volume. No density comparison on any individual fixed
fiber has been assumed.

## 5. What the variation does on the original low subspace

Write $S(t)$ for the fixed-$P$ Schur matrix of $D(F_t(U))$ on
the original low space, eliminating the orthogonal complement.
Use $Y(t)$ for the larger-from-smaller block of $S(t)(1-S(t))^{-1}$
in the paired frames of [cluster opening §3](overlap_cluster_opening_dec19.md).
It is quaternionic on this real parameter ball. Define the
self-adjoint positive map on rectangular quaternionic matrices
with the real inner product of §1 by
$$
         \mathcal M(W)=\frac1V
              \sum_{\substack{i\\\mathrm{raw\ axes}}}
                       \xi_i^2 A_i\langle A_i,W\rangle .
$$
Uniformly for admitted lists and $\|t\|_{\rm F}\le1$,
$$
 \boxed{\displaystyle
 \sqrt V\,[Y(t)-Y(0)]
       =\beta^{-2}\mathcal M(H_+tH_-^*)+O(N^{-1}).}                  \tag{9}
$$
In fact the second derivative of $D(F_{rt}(U))$ has operator
norm at most $C\max_e|v_e|^2$ by the twice differentiated sign
contour and bounded incidence. The inverse of the complementary
compression costs $C N$ by $\|\Delta D\|\le C\beta^{-2}/\sqrt V$.
Thus the Schur correction quadratic in the perturbation costs
at most $C N\beta^{-4}/V$. Passing from $S(t)-S(0)$ to the
Cayley increment changes it by at most
$C\|S(t)-S(0)\|/N$ by the inverse difference formula.
After multiplying by $\sqrt V$ the total error is $O(N^{-1})$.
The first derivative on the indicated block is exactly the
one in (2) contracted with $P_+ D_i P_-$. This proves (9).
There is no inverse of a low singular value.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
