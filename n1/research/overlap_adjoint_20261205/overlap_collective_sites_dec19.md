# Spatial cutoffs for word rotations without a low-mode bound on the rotating links

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **25a5c5338536ca36d70a1e318499826213f64ad5**.

Use the original law, half overlap, fixed separated window, $P,G,J$
and event $\mathcal A$ of [the collective gradient estimate §1](overlap_collective_gradients_dec19.md)
at **1ee2de1b6b9cc652149c0272e6837e7ad71c97f7**.
Allow $q=0$ with the opposite-pair condition omitted. Include the
two-plane test of [charged comparison (1)](overlap_charge_vacuum_dec19.md)
when prescribed. The index and both low ranks stay fixed. All
estimates apply on fixed separated relaxations of the window.
As in [the first rotation proof §3](overlap_quartet_rotations_dec19.md)
use the exponential endpoint multipliers $B_e=w_e^{1/2}$ on links.
For a site $x$ put $B_x=P_x$, the orthogonal projection on its
twelve coordinates. Both sites and positive links occur as labels below.

## 1. Required uniformity

Take $1\le L\le 4V$, $A\ge1$. Move at most $L$ distinct links
by left multiplication by $\exp(tY_e)$ for fixed Lie elements
of norm at most one. At the point of differentiation suppose
that each moved link satisfies
$$
                         N^2\|B_eJ\|_{\rm HS}^2\le C_1 A .           \tag{1}
$$
The constants are uniform in $L,A$ after the displayed factors
of $M$ are retained. They may depend on $C_1$, the fixed ranks,
the windows, spatial margins, contour, decay rates and order.
There is **no condition on $\|B_eP\|_{\rm HS}$ on these links**.
Use superscript $(k)$ for $k$ derivatives in this one real
parameter. Put $M=\sqrt{LA}$.

On $\operatorname{Tr}J^2\le C_0 N^2$ there is one common smooth
cutoff $0\le\chi_{\rm sp}\le1$, equal to one if the spatial tests
hold, vanishing if fixed relaxations fail. The cutoff is independent
of the choice of moving links and directions. For every fixed
integer $k\ge1$,
$$
       |\chi_{\rm sp}^{(k)}|\le C_k[M(1+\log N)^3]^k .               \tag{2}
$$
The difficulty with differentiating the old site cutoff is the
factor $\sqrt V$ on a site evaluation. We use a positive matrix
on sites and links to locate enough evaluations with controlled
derivatives, simultaneously for every such motion.

## 2. A summable bound at the evaluation sites

For a fixed circle in the spectral gap surrounding the low
eigenvalues of $G$, put $R_\zeta=(\zeta-G)^{-1}$ and use
normalized angular measure $d\alpha$ on it. Let $d(i,e)$ be
the minimum graph distance between the specified sites or link
endpoints. Choose $c>0$ smaller than the exponential rate for
the middle Wilson resolvent in [link divergence (7)](overlap_quartet_divergence_dec19.md).
For any label $i$ and a positive link $e$ set
$$
 \begin{aligned}
 r_{ie}^2
     &= e^{-2c d(i,e)}+N^{-10}
        +\int\|N B_i R_\zeta B_e\|_{\rm HS}^2\,d\alpha,\\
 D_e&=A+N^2\|B_eJ\|_{\rm HS}^2,\qquad
 K_{ie}=\frac{r_{ie}^2}{C_2 D_e},\qquad
 v_i=V\|B_iP\|_{\rm HS}^2 .
 \end{aligned}                                                       \tag{3}
$$
Complete $K$ to a square matrix indexed on both sides by the
disjoint union of sites and positive links, with zero site columns. By $\sum_{i\ \mathrm{labels}} B_i^2\le C1$
and $|R_\zeta|\le C J$, choose $C_2$ fixed so each column
sum of $K$ is at most $1/4$. The uniform remainder $N^{-10}$
costs at most $5VN^{-10}$ in a column. Put
$$
                 u=(1-K)^{-1}v=\sum_{\substack{n\ge0\\
                                    \mathrm{Neumann\ series}}}K^n v .
$$
Then $u_i\ge v_i$ and $\sum_{i\ \mathrm{labels}}u_i\le C V$
since the low rank is fixed. We claim on (1) that
$$
             |u_i^{(k)}|\le C_k [M(1+\log N)^3]^k(1+u_i).          \tag{4}
$$
The positive vector $u$ is a cutoff statistic only.

For the proof put $T=1+\log N$. We have
$$
          \sup_\zeta\|N B_iR_\zeta B_e\|_{\rm HS}
                         \le C\sqrt{T}\,r_{ie}.                      \tag{5}
$$
Indeed the circle as a function of angle extends into a fixed
complex strip with distance to the spectrum still bounded below.
Explicitly let $s<r<g'$ be the relaxed upper low height, the
circle radius and the relaxed lower high height. Choose $\eta>0$
with $s<r e^{-\eta}<r e^\eta<g'$. For $|\operatorname{Im}\alpha|
\le\eta$ the distance from $r e^{\mathrm i\alpha}$ to the spectrum
is at least $\min(r e^{-\eta}-s,g'-r e^\eta)$ by the reverse triangle
inequality. This varies only the resolvent parameter.
The Hilbert–Schmidt norm there is at most $C N$, since
$\|B_i\|_{\rm HS}\le C$. Translating the Fourier contour gives
coefficient bounds $C N e^{-c'|n|}$. Truncate at $C_3 T$ with
$C_3$ fixed large enough for an error at most $N^{-5}$. Apply
Cauchy–Schwarz to the truncated sum and Parseval. This proves
(5) with the same statistic as in (3).

## 3. Derivatives of the two inputs

Each positive derivative of $G$ of fixed order $k$ is a sum
of terms over $1\le l\le k$ ordered moving links, with repetitions
allowed. Each summand has the form
$$
     N B_{e_1} H B_{e_l},\qquad
     \|H\|\le C_k\prod_{\substack{1\le j<l\\\mathrm{successive\ links}}}
                       e^{-c d(e_j,e_{j+1})}.                        \tag{6}
$$
This follows by differentiating the fixed Wilson sign contour
as in link divergence (7). Each stencil derivative is confined
to the endpoints of one link. Each resolvent between stencils
gives the displayed decay and the two exterior resolvents
give the endpoint weights. The finite multiplicities per list
depend only on $k$. Also $\|G^{(k)}R_\zeta\|_{\rm HS}\le C_k M$
and the same holds at $\zeta=\pm\mathrm i$. This uses the last
stencil of the contour, squaring with bounded incidence as in
[the rotation estimate (5)](overlap_quartet_rotations_dec19.md),
with $C_1A/N^2$ in place of $C/N^2$ there. All earlier stencil
derivatives have bounded operator norm. Hence
$$
 \|B_i R_\zeta^{(k)}\|_{\rm HS}\le C_k M^k\|B_iJ\|_{\rm HS},
 \qquad
 |D_e^{(k)}|\le C_k M^k D_e,\qquad
 \|P^{(k)}\|\le C_k M^k .                                            \tag{7}
$$
For the middle estimate differentiate the squared norm at
$\zeta=\mathrm i$. The corresponding reciprocal estimate follows
by the product rule. The same Riesz integral with numerator
$\zeta$ gives $\|(GP)^{(k)}\|\le C_k M^k$. Both finite-rank
bounds hold in Hilbert–Schmidt norm as well, since the rank of
a derivative of order $k$ is at most $k+1$ times the original rank
by finite differences. Indeed for either matrix family $F$
of rank at most $4q+2h$, the forward difference of order $k$
divided by the step to power $k$ is a linear combination of
$k+1$ such matrices. All minors of size greater than
$(k+1)(4q+2h)$ vanish and still vanish in the limit by continuity.
This is a fixed-order rank bound.

More precisely, for $k\ge0$,
$$
 \begin{aligned}
  \frac{\displaystyle\int\|N B_i R_\zeta^{(k)} B_e\|_{\rm HS}^2
                   d\alpha}{D_e}
       &\le C_k (MT)^{2k}
            \sum_{\substack{1\le j\le k+1\\\mathrm{path\ lengths}}}(K^j)_{ie},\\
  V\|B_i P^{(k)}\|_{\rm HS}^2
       &\le C_k (MT)^{2k}
            \sum_{\substack{0\le j\le k\\\mathrm{path\ lengths}}}(K^j v)_i .
 \end{aligned}                                                       \tag{8}
$$
At $k=0$ use (3). For the first estimate at positive order
insert (6) in the differentiated inverse. A term with $l$
moving links has $l+1$ consecutive factors bounded by
$$
             C_k T^{(l+1)/2}
              r_{i e_1} r_{e_1 e_2}\cdots r_{e_l e} .
$$
In this expression the prefactor occurs once. A transition
inside (6) uses the exponential part of (3), a transition
across a resolvent uses (5). There is one $N$ for each such
resolvent including both exterior ones. Squaring the sum costs
at most $L^l$ by Cauchy–Schwarz. Replace each squared factor
by $C_2 D_f K_{\cdot f}$ with $f$ its second label. The terminal
$D_e$ cancels and each other $D_f\le(1+C_1)A$. Enlarge the
nonnegative path sum to all links. No additional constant depending on $L$ or $A$ occurs in this
count. Thus the bound is
$C_k (LA)^l T^{l+1}(K^{l+1})_{ie}$, enough since $1\le l\le k$.

For the second estimate first put $P$ on the right of the
differentiated Riesz integral, evaluated at the current point.
Then $B_{e_l}R_\zeta P=B_{e_l}P R_\zeta$ costs at most
$C\sqrt{v_{e_l}/V}$. The same calculation leaves $l$ factors
$r$ before this last norm and gives
$C_k(LA)^l T^l (K^l v)_i$ after squaring and multiplying by $V$.
For the other input differentiate $P^2=P$, multiply on the right
by $1-P$ and use the product rule. The terms have $B_iP^{(j)}$
with $j<k$ on the left, and $P^{(k-j)}(1-P)$ on the right.
Use (7) and induction. This proves (8).

By (7)–(8), Cauchy–Schwarz in the contour and the inequality
$2xy\le x^2+y^2$, for $k\ge1$ we have entrywise
$$
 \begin{aligned}
 |K^{(k)}|&\le C_k (MT)^k
                \sum_{\substack{1\le j\le k+1\\\mathrm{path\ lengths}}}K^j,\\
 |v^{(k)}|&\le C_k (MT)^k
                \sum_{\substack{0\le j\le k\\\mathrm{path\ lengths}}}K^j v .
 \end{aligned}                                                       \tag{9}
$$
In a product of two different orders divide the respective factors
first by $(MT)$ to their own orders. The constant pieces of $r^2$
are retained when the derivative falls on $1/D_e$ alone.
For a term $K^n v$ there are at most $C_k(1+n)^k$ differentiated
products, with multiplicity. Undifferentiated factors cost
exactly $K$ or $v$, and (9) increases the length by at most the
total order. Hence
$$
 |(K^n v)^{(k)}_i|\le
    C_k(MT)^k(1+n)^k
            \sum_{\substack{0\le j\le k\\\mathrm{extra\ steps}}}(K^{n+j}v)_i .
$$
The Neumann series can be differentiated termwise at fixed
cutoff by local smoothness and the strict column contraction.
Sum first through $\lceil C_4 T\rceil$ to get a bound
$C_k(MT^2)^k u_i$. Above this threshold use
$\|K^{n+j}v\|_1\le C V 4^{-n}$ and $C_4$ sufficiently large
to bound the rest by $C_k(MT)^k$. This proves (4).

## 4. The common smooth test

At a site $x$ keep the factor equal to one for $u_x\le A_0$
and zero for $u_x\ge2A_0$, with a fixed smooth interpolation
in $[0,1]$. Choose $A_0$ large enough that at most
$\epsilon V/2$ sites have $u_x>A_0$. This follows from §2
uniformly, including on the relaxed windows. On the support
of this factor $\sqrt V\,\|P_xP\|_{\rm HS}\le\sqrt{2A_0}$ and
(8) bounds $\sqrt V\,\|P_xP^{(k)}\|_{\rm HS}$ by $C_k(MT)^k$.
These bounds do not depend on where the derivative is taken
inside the word. In either chirality project an orthonormal
frame at the base point into its moving plane and multiply
by the inverse square root of the resulting Gram matrix.
At the base this matrix is identity and all derivatives of
order $k$ of the inverse square root cost $C_k M^k$ by (7).
The rescaled site estimates thus hold on these frames too.

Use this one upper factor in place of both upper site cutoffs
in [the cluster tree §2](overlap_cluster_tree_dec19.md) and
[the charged terminal estimate §1](overlap_charge_terminal_dec19.md).
In detail, for unit columns in the two chiral spaces use smooth
lower factors on their squared rescaled site norms, one above
$\epsilon^2/(2A_0)$ and zero below $\epsilon^2/(4A_0)$.
For two orthonormal quaternionic columns of the larger space
use the complex Gram determinant of their four rescaled
evaluations including partners, one above $\epsilon^8$ and
zero below $\epsilon^8/2$. In the latter case the Gram norm
is at most $2A_0$, so the least singular value is bounded
below on the retained sites by
$\epsilon^4/(\sqrt2(2A_0)^{3/2})$.
In each test the average of the product with the upper
factor over the sites is at least $\epsilon/2$ on the
corresponding input event, for every choice of test columns.

As in those two proofs the averages are uniformly Lipschitz
in the test columns by the site upper bound. Integrate a smooth
indicator equal to one for averages below $\epsilon/4$ and zero
above $3\epsilon/8$ over the invariant probability on the
product of unit spheres or on the orthonormal frame manifold.
If one average is below $\epsilon/8$, this integral is at least
a fixed positive constant by a ball about the offending columns.
Cut the integral off smoothly below half that constant, retaining
one at zero. The remaining fields pass a fixed relaxation, since
an average at least $\epsilon/8$ requires a fraction at least
$\epsilon/8$ of nonzero terms. Take the product for the required
tests, with empty factors equal to one. The construction is
frame independent. Equations (4) and (8), differentiating in
the indicated moving frames and then integrating the bounded
derivatives, give (2). The construction uses no extra hypothesis
on the distribution of $P$ along the tree.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
