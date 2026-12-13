# Polynomial rank in the translated overlap frame

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root,
proof and exact diagnostics. 13 December 2026, Los Angeles.
Input main **d835acd92f2a99c03047687a6575687e7d0065c0**.

## 1. The rank range

Keep the [actual concatenated paths §§1–3](uv20_exact_blocking.md)
**f1c9be16f985bef85869c7c86f04981537aa3ca4**,
[the laws of translated frames §1](overlap_translated_frames_dec13.md)
**b148ebff2e2eaeef515ed56939e415a8c227c4b7**
and [the rectangular estimate (1)](overlap_rectangular_words_dec13.md)
**9414c32ae065763a6d87404ae670722b04e347a6**.
Use the complete thermal adjoint half overlap with positive
Majorana exponent, periodic links and spatial spin,
antiperiodic temporal spin and the original collar.
Put $N=32b$, $b=3^i$, $V=N^4$, $\beta/\log N$ in a
compact positive interval, $\eta=\beta^{-1/220}$ and
$r_b=\lceil V\eta/b\rceil$. Use any of the following laws.

* The physical gauge marginal at $0\le m\le1$.
* The homogeneous coefficient laws through $j_{\rm f}(1/2)$.
* The original zero-mass terminal top law in its own units,
  with its origin fixed.

For ternary width $a\le b$, $n=N/a$, let $Q_{a,x}$ be the
transported coisometry on the full grid at fine origin $x$.
Use the same projection as in [growing traces (1)](overlap_growing_trace_dec13.md)
**aacb1fa9cafc54c09cba0104eb0d60d9c26d19b1**,

$$
  \overline P_a=\frac1V\sum_{x\ {\rm fine\ origins}}Q_{a,x}^T Q_{a,x}.
$$

Write $\lambda_j$ for decreasing eigenvalues including
complex multiplicities. For every fixed $0<\epsilon<3$,
uniformly in $a$ and integers $1\le K\le N^{3-\epsilon}$,

$$
 \boxed{\displaystyle
   \left\|\frac{1}{12 n^4}
       \sum_{\substack{1\le j\le K\\{\rm leading\ eigenvalues}}}
            \lambda_j(\overline P_a)\right\|_{L^{r_b}}
                 \le C_\epsilon\,\eta .}                            \tag{1}
$$

Here $L^{r_b}$ denotes the scalar moment norm.
In particular at $a=b$ the **unnormalized** sum tends
to zero at polynomial ranks. The calculation jumps
over many ternary widths in a single comparison.
It uses neither translation invariance of the law
nor a bound at a prescribed origin.

For a test $0\le F\le1$ with $\operatorname{Tr}F\le K$
put

$$
   X_a=\frac1{12n^4}\sup_F\operatorname{Tr}(F\overline P_a),
              \qquad M_a=\|X_a\|_{L^{r_b}} .
$$

Filling the largest diagonal entries in the eigenbasis
gives the sum in (1), and $X_a\le\min(1,K/(12n^4))$.
All the tests below can depend arbitrarily on the field.
The same test is used over all fine origins.

## 2. A partition of the input sites

Fix a smaller ternary width $w\ge N^{1/4}$.
Let $J$ be the least nonnegative integer with
$(33/9^4)^J\le\eta$ and assume $9^J w\le a$.
In each cell of width $a$ partition the sites by the
coordinates of their width-$w$ subcells. Read pairs of
ternary digits from the least significant upwards, thus
reading offsets in $\{0,\ldots,8\}^4$. This only groups
two successive original steps. Within every width-$9\ell$
cell the path from the root to offset $Y\ell$ first
follows the width-$3\ell$ edges of the coarser step,
then the width-$\ell$ edges of the finer step.

There are exactly $1+4\cdot8=33$ offsets supported on
at most one axis. For $0\le t<J$ group the sites for
which the first $t$ offsets all belong to these 33,
and the next offset is a particular $Y$ with at least
two nonzero coordinates. The remaining sites have the
first $J$ offsets all among the 33. There is no condition
on higher digits. Use the numbers

$$
 \ell=9^t w,\qquad \rho_t=(33/9^4)^t,\qquad D=(a/(9\ell))^4 .
$$

For one $t,Y$ each width-$a$ cell contains $D$ parents
of width $9\ell$, with exactly one width-$\ell$ child
at offset $Y$ per parent. In each chosen child the
lower restriction $E_t$ occupies fraction $\rho_t$.
The map from that child is the original twelve-row map
restricted to these columns. Denote it by $Q_{\ell,E_t}$
when the root is understood. Its product with its transpose
is $\rho_t1_{12}$ by disjoint site columns and orthogonality.
The coefficient from the chosen child to the width-$a$
root, apart from its upper orthogonal transport, is

$$
                          (\ell/a)^2=1/(81\sqrt D).                  \tag{2}
$$

Let $\overline P_{\ell,E_t}$ be the origin-averaged square
for the full width-$\ell$ grid with the same restriction.
It obeys the pointwise matrix inequality

$$
   \overline P_{\ell,E_t}\le \rho_t^2\,\overline P_w .               \tag{3}
$$

Indeed at each root $Q_{\ell,E_t}$ is $9^{-2t}$ times
the sum of the $33^t$ transported width-$w$ maps.
Cauchy on their values on any fine vector bounds the
square by $\rho_t$ times the sum of their squares.
After summing roots and averaging origins, each fixed
offset contributes $9^{-4t}\overline P_w$. In fact a
given fine root occurs $(N/\ell)^4$ times in the first
count and $(N/w)^4$ times in the second. The paths inside
each subcell coincide, with any output signs canceling.
This proves (3). Therefore

$$
 \frac{1}{12(N/\ell)^4}\sup_F
     \operatorname{Tr}(F\overline P_{\ell,E_t})
            \le (33/81)^{2t} X_w .                                  \tag{4}
$$

The factor $33/81<1$ is the reason for grouping two steps.

## 3. Many separated words for a single group

Fix a base origin. In the two steps to $Y\ell$ take the
axis $\mu$ of the last nonzero path edge, reading from
the parent root. Select its final $\ell$ positive links
as one fundamental word. This also applies when the
edge has length $3\ell$. In the three transverse
directions the word then has the **final** offset
$Y_\nu\ell$. At least one such coordinate is nonzero
modulo $9\ell$. In the longitudinal direction the selected
link starts occupy exactly the interval

$$
        [(Y_\mu-1)\ell,Y_\mu\ell)
              \quad\text{relative to the parent root}.
$$

Use $p=(\ell/3)^3$ shifts, with zero longitudinal
displacement and transverse components $0,3,\ldots,\ell-3$.
For every shift and every width-$9\ell$ parent select
the indicated word. This gives

$$
 M=p n^4 D=p(N/(9\ell))^4=V/(27\cdot9^4\ell)
                       \quad\text{words of length }\ell .           \tag{5}
$$

To check the common exterior, all coordinates can be
read modulo the period.

1. Different shifts differ transversely by at least
   three on the grid of period $\ell$ in some direction.
   For equal shifts different parents use either
   transverse lines separated by $9\ell$ or disjoint
   longitudinal intervals. The selected links are
   distinct and no two share a plaquette.
2. Paths down to width-$9\ell$ roots use axis-$\mu$
   links only on the transverse $9\ell$ grid of their
   shift. Even allowing different shifts this excludes
   every selected line. Indeed one transverse offset
   is a nonzero multiple of $\ell$ modulo $9\ell$, and
   changes of shift have magnitude less than $\ell$.
3. The next two levels have their axis-$\mu$ edges on
   transverse $\ell$ grids. Different shifts cannot
   meet there. At the same shift the parent interiors
   are disjoint and each uses only the one chosen
   child. Its path is monotone, using the designated
   word once.
4. Below the chosen child root all longitudinal
   displacements stay in $[Y_\mu\ell,(Y_\mu+1)\ell)$
   modulo $9\ell$. This avoids the selected links of
   **every** shift since longitudinal grids coincide.

This verifies the rectangular word hypotheses. It also
explains why taking all offsets with just one nonzero
coordinate into this argument would be invalid. Any
seam signs are orthogonal factors fixed by the paths.

## 4. A bound for the whole group at once

Stack the width-$a$ output rows over all $p$ shifts,
using one block of twelve rows per shift and width-$a$
cell. In every group expand the adjoint transport of
each selected word in its nine real entries. Each
entry $G_j$ is centered in Haar measure, since the
adjoint action has no invariant vector. For one fixed
entry, remove the common factor
$\sqrt{\rho_t}/(81\sqrt D)$ from the stacked map.
The coefficient $T_j$ of $G_j$ after this removal
is a single output block, with input map
$Q_{\ell,E_t}/\sqrt{\rho_t}$, followed by a color matrix
unit acting trivially on spin between exterior orthogonal
transports. Transposing the adjoint action only permutes
the nine entries. In particular

$$
 \|T_j\|_{\rm HS}^2\le12,\qquad
 \sum_{j\ {\rm words}}T_j T_j^\dagger\le D1,\qquad
 T_j^\dagger T_j\le \rho_t^{-1} Q_{\ell,E_t}^T Q_{\ell,E_t}
$$

using the root of word $j$ for its child map. Within
each output block the $D$ input supports are disjoint.
The stacked output has dimension $12pn^4\le12V$.

Use angle brackets for averaging over base origins.
For $H$ of the rectangular estimate, counting roots gives

$$
 \frac{\langle H\rangle}{M}
        \le\frac{\overline P_{\ell,E_t}}{\rho_t(N/\ell)^4}.
                                                                         \tag{6}
$$

Indeed shifts just permute the base average. Each single
child map at a fixed position has its root uniformly
distributed over the fine torus, and the full finer
projection sums $(N/\ell)^4$ such maps. This is a
fieldwise assertion, with no change to the gauge law.

Write $B(G)=\sum_{j\ {\rm words}} G_j T_j$ for that entry.
Take $q=2r_b$ and $h=D$ in rectangular estimate (1).
Here $q\le V$, $M\le V\eta/\beta$, $\ell\ge C\beta$
and $(k_0+q)/M\le C\eta$ eventually, by (5),
$k_0=\lceil A V\eta/\ell\rceil$ and $\ell\le b$.
Thus for every permitted $F$,

$$
 \frac{\|B(G)F^{1/2}\|_{\rm HS}}{\sqrt M}
       \le C\sqrt{\frac{\operatorname{Tr}(F H)}{M}}+Z,\qquad
 \|Z\|_{L^{2r_b}}\le
      C\left(\sqrt\eta+
                \frac{\sqrt K\log(2V)}{n^2\ell^{3/2}}\right).
                                                                         \tag{7}
$$

The nonnegative error $Z$ depends on the base origin and
entry but is uniform in $F$. Take the root mean square
over base origins in (7). The corresponding error has
the same bound by triangle inequality in $L^{r_b}$
on its square. For the first term use (6) and (4)
with the **same** $F$ across all origins.

Specifically, write $Q_{a,x;t,Y}$ for the original map
with columns outside this group set to zero. Its average
squared test over fine origins equals the base average
of the stacked squared test divided by $p$. Thus (2)
and $M=pn^4D$ give the factor $\sqrt{\rho_t}/(81\sqrt{12})$
multiplying (7) after dividing the squared test by
$12n^4$. Sum the nine entries by triangle inequality
in the space of matrices over origins, then take the
supremum and the probability norm. We obtain

$$
 \begin{aligned}
 &\left\|\sup_F
   \left(\frac1{12n^4 V}\sum_{x\ {\rm fine\ origins}}
            \|Q_{a,x;t,Y}F^{1/2}\|_{\rm HS}^2\right)^{1/2}
                                             \right\|_{L^{2r_b}}\\
 &\quad\le C(33/81)^t\sqrt{M_w}
     +C\sqrt{\rho_t}
          \left(\sqrt\eta+\frac{\sqrt K\log(2V)}{n^2 w^{3/2}}\right).
 \end{aligned}                                                       \tag{8}
$$

In the first term $\rho_t^{-1}$ of (6) has canceled.
No supremum over subspaces was taken separately at
the individual origins.

## 5. Full map and iteration

Sum (8) over the fewer than $9^4$ choices of $Y$
per level and over $t<J$. Both geometric series are
bounded absolutely. The remaining sites give at most
$\sqrt{\rho_J}\le\sqrt\eta$ in the same norm, since
the restricted square has trace $12n^4\rho_J$ at
every origin. Restoring every column by triangle
inequality therefore gives

$$
  \boxed{\displaystyle
       \sqrt{M_a}\le C\left(\sqrt{M_w}+\sqrt\eta+
                  \frac{\sqrt K\log(2V)}{n^2 w^{3/2}}\right).}       \tag{9}
$$

If $n^4\ge K/\eta$ use the elementary trace bound.
Otherwise $a>N^{(1+\epsilon)/4}\eta^{1/4}$. Choose
the least ternary power $w\ge a N^{-\epsilon/6}$.
Then $w\ge N^{1/4}$ eventually, and $9^Jw\le a$ since
$J=O(\log\beta)$ and $w<3aN^{-\epsilon/6}$. Moreover

$$
     n^4 w^3\ge (N^4/a) N^{-\epsilon/2}
          \ge N^{3-\epsilon/2},\qquad
     \frac{K\log^2(2V)}{n^4 w^3}\le N^{-\epsilon/2}\log^2(2V)
                                  \le\eta .
$$

Every application of (9) reduces the width by at least
$N^{\epsilon/7}$ for all sufficiently large $N$. Thus
after at most $\lceil7/\epsilon\rceil$ such comparisons
the elementary case must apply. Substitution gives (1)
with constants depending on $\epsilon$, independent of
the cutoff and rank.

[Exact checks](check_overlap_polynomial_rank_dec13.py)
test the grouped paths, grid exclusions, the two
geometric factors, the trace normalization and the
width choices. This argument controls the projection
averaged over fine origins. It does not divide a tilted
coefficient by the massless vacuum.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
