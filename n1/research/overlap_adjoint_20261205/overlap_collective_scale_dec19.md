# The inverse-square-root volume scale for each paired thermal singular value

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **25a5c5338536ca36d70a1e318499826213f64ad5**.

Use the events $\mathcal A\subset\mathcal A'$ of
[gradient §§1–2](overlap_collective_gradients_dec19.md) and
the [full real variation (1)–(9)](overlap_collective_map_dec19.md)
at **6ad03a560a8b8402d98357ed5368934ffbbd710e**.
Retain the original half overlap, thermal time seam and one power
of the gauge law. For fixed smaller and larger quaternionic ranks
$q,q+h$ let $\sigma_j$ count a paired singular value of $D$ once
per quartet in the low cluster. In the following products the
$2h$ forced complex zeros are omitted and every accidental zero is
retained. On the indicated index sector $p_{\rm red}$ is the product
of square roots of the singular values after deleting just the
forced zeros. Write $Z_0$ for the original massless partition.

## 1. The integrated inequality

For fixed separated heights, total deficit, trace and co-presence
tests as in gradient §1, including the optional two-plane test
if present, we prove for all sufficiently large $N$
$$
 \boxed{\displaystyle
   \int_{\mathcal A}p_{\rm hard}
       \prod_{\substack{1\le j\le q\\\mathrm{paired\ quartets}}}
                (\sigma_j^2+V^{-1})\,d\mu_\beta
     \le C\beta^C \int_{\mathcal A'}p_{\rm red}\,d\mu_\beta
          +C_m N^{-m}\int_{\mathcal A'}p_{\rm hard}\,d\mu_\beta .}   \tag{1}
$$
Here $m>0$ is arbitrary and fixed. In particular the left side
is at most
$$
 \boxed{\displaystyle
  C\beta^C Z_0 \quad(h=0),\qquad
  C\beta^C N^{(10-\delta)k} Z_0
       \quad(h=2k>0\ \text{under the charged tests}).}              \tag{2}
$$
For the second bound impose the two-plane test and the coupling
and strict saving of [charged comparison (1)–(2)](overlap_charge_vacuum_dec19.md).
All constants may depend on the fixed ranks. At $q=0$ this is
immediate. The previous lift in [cluster opening (2)](overlap_cluster_opening_dec19.md)
was $V^{-2}$ in each **squared** value. The new singular-value
scale is $V^{-1/2}=N^{-2}$. No denominator on a charged field
or lower bound on any internal spacing is used.

## 2. A quantitative matrix calculation

Use the real linear map in (9) of the variation, at an admitted
list and a field in $\mathcal A\setminus\mathcal B$. Put
$$
       F(t)=\beta^{-2}\mathcal M(H_+tH_-^*) .
$$
Its norm is bounded by a fixed $C$. For every pair of quaternionic
unit columns $u,w'$ in the smaller and larger space there is
a direction $\|t\|_{\rm F}\le1$ with
$$
                        |(w')^* F(t)u|_{\mathbb H}\ge c\beta^{-26}.
                                                                    \tag{3}
$$
Indeed use the four rank-one matrices $w' e u^*$, with $e$
the four unit quaternion basis elements. The sum of their
quadratic forms for $\mathcal M$ is the left side defining the
bad event in gradient §1. Thus one form is at least
$\beta^{-24}/4$. Solve $H_+tH_-^*=w'eu^*$ at bounded cost
by (1) and the admission test of the variation, then rescale
by this fixed bound. This uses only tests on rank-one matrices.

Take
$$
    R=(1+VY(0)^*Y(0))^{-1/2},\qquad
    T=\sqrt V\,Y(0)R,\qquad A(t)=T+F(t)R .
$$
The rectangular quaternionic block $Y$ is the one in variation §5.
$T^*T+R^2=1$. We show that some $\|t\|_{\rm F}\le1/2$ gives
$$
                 \sigma_{\min}(A(t))\ge c\beta^{-C}.                \tag{4}
$$

Here are details of the finite induction. Put $d=c_1\beta^{-26}$
with $c_1$ small. If $A(t)$ has a unit right singular vector
$v$ of singular value at most $1/4$, then
$1\le\|Tv\|+\|Rv\|\le1/4+(1+C)\|Rv\|$. Hence for any left
unit column $w'$ some unit-ball direction $s$ gives
$|(w')^*F(s)Rv|_{\mathbb H}\ge d$ by (3).
Keep the $j$ largest singular values at least $a$ with
$0<a\le1/4$, starting at $t=0,j=0,a=1/4$.
Set $\rho=c_2 a d$ with $c_2$ sufficiently small in terms of
$C,q$. If the next value is already at least $\rho d/4$, keep
the same parameter. Otherwise take the next singular pair in a
quaternionic singular basis, extending the left basis in the
null space when necessary. Take $s$ as above for this pair and
use $t+\rho s$. In the compression to the first $j+1$ singular
pairs the upper $j$ by $j$ block has inverse norm at most $2/a$,
the two off-diagonal blocks have norm at most $C\rho$, and the
last scalar has modulus at least $3\rho d/4$. Thus its Schur
complement has modulus at least
$$
          3\rho d/4-2 C^2\rho^2/a\ \ge\ \rho d/2 .
$$
For $j=0$ use just the last scalar. The eliminating triangular
factors and inverses have norm at most $1+2C\rho/a\le2$.
Consequently the first $j+1$ singular values of the uncompressed
matrix are at least $\rho d/8$ by the min–max principle. Replace
$a$ by $\rho d/8$ in either case. All increments together cost
at most $1/2$ by choosing $c_2$ once. After the fixed $q$ steps
this gives (4). The quaternionic singular basis here follows
by taking orthonormal antiunitary pairs for the Hermitian
squared modulus and transporting the positive pairs by the
matrix divided by their singular values.

For any real linear functional $\ell$ on the parameter space
consider the half ball $\|t\|_{\rm F}\le1,\ \ell(t)\ge0$.
Select one full-column complex minor of $A(t)$ whose modulus
at the point of (4) is at least $c\beta^{-C}$ by Cauchy–Binet.
It is a polynomial of real total degree at most $2q$.
Its first absolute moment on **any** such half ball with
respect to full-ball probability is at least $c'\beta^{-C}$.
Indeed on polynomials of this degree the first absolute
integral on a fixed half ball is a norm, since vanishing
on an open set forces the polynomial to vanish identically.
It controls the supremum on the full ball by finite-dimensional
norm equivalence. Rotate parameters orthogonally for a different
half ball. If $\ell=0$ use the entire ball. By variation (9),
$\sqrt V\,Y(t)R$ differs from $A(t)$ by at most $C/N$ uniformly.
The same error applies to its minor by bounded dimensions and
norms. As $\beta$ is of logarithmic order, the integral lower
bound persists with a smaller constant.


## 3. The outgoing singular values and the area integral

Let $s_j(t)$ be the singular values of $Y(t)$ counted over the
quaternions in increasing order. The circle and chiral identities
of [the real Schur calculation §2](overlap_quartet_masks_dec19.md)
give low Schur singular values $s_j(t)/\sqrt{1+s_j(t)^2}$,
each four times, and $2h$ further zeros. They hold on the real
parameter ball by the graph compression there, in all ranks.
In particular $s_j(0)^2=\sigma_j^2/(1-\sigma_j^2)$, and all
$s_j(t)\le C/N$. In complex coordinates,
$$
 \det\nolimits_{\mathbb C}
     ((\sqrt V\,Y(t)R)^*(\sqrt V\,Y(t)R))^{1/2}
       =\prod_{\substack{1\le j\le q\\\mathrm{paired\ quartets}}}
                 \frac{s_j(t)^2}{s_j(0)^2+V^{-1}} .                 \tag{5}
$$
Each side counts both complex partners of each quaternionic
column before taking the square root. Cauchy–Binet bounds
the left side below by the absolute minor in §2 for the
perturbed matrix.

Write $\sigma_j(F_t(U))$ for the actual outgoing paired values.
In the fixed-$P$ elimination the two triangular maps and inverses
have norm at most $1+C N\|\Delta D\|\le2$, by the complementary
gap. Thus by ordered singular-value comparison with the block
diagonal matrix, each full singular value is at least one
quarter of the corresponding diagonal-list value. The invertible
complement has minimum at least $g/(4N)$ while the Schur
singular values are bounded above by $C/N$. In the increasing
list, merging in the complement can therefore reduce each of
the bottom $4q+2h$ Schur entries by at most a fixed factor.
It follows that $\sigma_j(F_t(U))\ge c s_j(t)$, also at zero.

Use the actual $\ell_U$ in (3) of the variation. On its nonnegative
half ball, the full density there, **including** the Jacobian,
is at least $c(w p_{\rm hard})(U)$. Applying (5) and the last
paragraph of §2 gives at each admitted input outside $\mathcal B$,
in uniform full-ball probability $dt$,
$$
 \begin{aligned}
 &\int \mathcal J_t(U)(w p_{\rm red})(F_t(U))\,dt\\
 &\quad\ge c\beta^{-C}(w p_{\rm hard})(U)
            \prod_{\substack{1\le j\le q\\\mathrm{paired\ quartets}}}
                       (\sigma_j^2+V^{-1}).
 \end{aligned}                                                       \tag{6}
$$
The integration does not require measurable selection of
the successful minor or direction, since it uses the whole
ball on the left. For a fixed coordinate list and parameter,
integrate (6)'s left integrand in Haar over the admitted inputs
of $\mathcal A\setminus\mathcal B$. The area bound is at most
the integral of $p_{\rm red}$ on $\mathcal A'$ by injectivity
and (8) of the variation. More explicitly the formula is smooth
in a neighborhood of each input with the separated cluster,
so a countable atlas of inverse neighborhoods and a disjoint
measurable refinement suffice. The images do not overlap for
that list and parameter. Average over the fixed uniform law
of lists, using the admission fraction of variation §1.
The integrands are nonnegative. On $\mathcal B$ use gradient
(2), since all $q$ lifted factors are bounded. This proves (1).

For (2), take a further fixed relaxation with positive height
gap if needed. On $\mathcal A'$ the old lifted density
$p_{\rm hard}\prod_j(\sigma_j^2+V^{-2})$ dominates both
$p_{\rm red}$ and $V^{-2q}p_{\rm hard}$. At $h=0$ the
integrated first term is at most $Z_0$, and the old lift
costs $C\beta^C Z_0$ by cluster opening (2). At $h=2k>0$
the charged comparison bounds the old lift on this relaxation
by $C N^{(10-\delta)k} Z_0$. Use $m>8q$ in (1).
This proves both statements, including configurations at
which every vacuum factor in the low cluster vanishes.

## 4. A direct consequence for the neutral thermal spectrum

At $h=0$, in the original massless probability, for distinct
specified paired labels $j_1,\ldots,j_l$ in the low cluster and
$0\le a_i\le1$,
$$
 \boxed{\displaystyle
 \Pr_0\{\mathcal A,\ \sqrt V\,\sigma_{j_i}\le a_i
                      \text{ for all }i\}
      \le C\beta^C
         \prod_{\substack{1\le i\le l\\\mathrm{tested\ labels}}}a_i^2 .}
                                                                    \tag{7}
$$
Indeed each tested unlifted factor is bounded by its lifted
one times $a_i^2$ on this event. This estimate uses the
massless density only once. Formula (2) is stronger for source
insertions because (7) alone would lose the residues on a
vacuum-null set. The estimates leave unrestricted control of
large clusters, hard spectral crowding and the spatial tests
open.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
