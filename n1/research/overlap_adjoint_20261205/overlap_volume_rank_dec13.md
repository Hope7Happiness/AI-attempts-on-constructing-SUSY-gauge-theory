# Translated overlap traces at every rank bounded by a power below the volume

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root,
proof and exact diagnostics. 13 December 2026, Los Angeles.
Input main **d835acd92f2a99c03047687a6575687e7d0065c0**.

## 1. All four coordinates

Use the [polynomial rank calculation (1)–(9)](overlap_polynomial_rank_dec13.md)
**bd0fa872a77c65f6248e49812027060c6e28bc6b**,
[the rectangular word estimate (1)](overlap_rectangular_words_dec13.md)
**9414c32ae065763a6d87404ae670722b04e347a6**
and [the longitudinal run estimate (1)](overlap_longitudinal_runs_dec13.md)
**5fb089d0b67e058b4a17e62bd47aa2ac59447505**.
Keep the actual thermal adjoint half overlap with positive
Majorana exponent, periodic links and spatial spin,
antiperiodic time spin, original collar, $N=32b$,
$b=3^i$, $V=N^4$, $\eta=\beta^{-1/220}$,
$r_b=\lceil V\eta/b\rceil$ and $\beta/\log N$ in a
fixed compact positive interval. Use any of the three
laws in polynomial rank §1. They are the physical
gauge marginal at $0\le m\le1$, the homogeneous
coefficient laws through $j_{\rm f}(1/2)$ and the
massless terminal top in its own units.

For ternary width $a\le b$, $n=N/a$, take the original
full grid of transported rows $Q_{a,x}$ and set

$$
   \overline P_a=\frac1V\sum_{x\ {\rm fine\ origins}} Q_{a,x}^T Q_{a,x},
   \qquad X_a=\frac{\operatorname{Tr}_K\overline P_a}{12n^4},
   \qquad M_a=\|X_a\|_{L^{r_b}} .
$$

As in the run estimate $\operatorname{Tr}_K$ is the supremum
of $\operatorname{Tr}(F\overline P_a)$ over positive contractions
$F$ with $\operatorname{Tr}F\le K$, adding decreasing
eigenvalues with a fractional final weight if necessary.
For every fixed $0<\epsilon<4$ and all real
$1\le K\le N^{4-\epsilon}$, uniformly in $a$,

$$
                   \boxed{ M_a\le C_\epsilon\eta .}                  \tag{1}
$$

This covers every fixed power of $N$ below four. The
constant can depend on the power. The trace at all
$12V$ eigenvalues equals $12n^4$ identically.

## 2. A common segment for longitudinally shifted cells

For $n^4\ge K/\eta$ the elementary bound $X_a\le K/(12n^4)$
suffices. Otherwise $a>N^{\epsilon/4}\eta^{1/4}$.
Choose the least ternary width $w\ge aN^{-\epsilon/12}$,
so $w\ge N^{\epsilon/8}$ eventually. Use the paired
ternary digits of polynomial rank §2, with exactly the
same original paths and weights. Write
$\rho_t=(33/9^4)^t$, $J$ least with $\rho_J\le\eta$.
Then $9^Jw\le a$ eventually. For one $0\le t<J$ and
offset $Y$ supported on at least two axes put

$$
       \ell=9^t w,\qquad D=(a/(9\ell))^4,\qquad
       p=(\ell/3)^3,\qquad M=p n^4 D=V/(27\cdot9^4\ell).
$$

Each width-$a$ cell contains $D$ parents. The chosen
width-$\ell$ child in each parent retains precisely
the $33^t$ width-$w$ subcells specified by the lower
digits. Use $Q_{\ell,E_t}^{\rm cell}$ for these twelve
restricted rows at the appropriate root. The weight
of this child in the full cell is $1/(81\sqrt D)$
besides the upper transport.

Take $\mu$ the direction of the last nonzero edge
towards $Y\ell$. At a fixed base origin use all $p$
transverse shifts from polynomial rank §3. Also
use the $s=\ell/3$ longitudinal shifts $0\le z<s$
in units of the fine step along $\mu$. For each
parent and transverse shift, the last length-$\ell$
part of the chosen edge starts at longitudinal
location $(Y_\mu-1)\ell+z$ relative to the parent
before the longitudinal shift. Take the **same**
segment for all $z$ with link starts in

$$
             [(Y_\mu-1)\ell+s,\ Y_\mu\ell).
$$

Its length is $L=2\ell/3$. There are still just $M$
words, one per transverse shift and parent.

The transverse exclusions for coarser paths and for
distinct transverse shifts are unchanged by displacement
on $\mu$. Within one transverse shift all designated
segments are disjoint and the selected links have no
shared plaquette, by the transverse spacing and the
common direction. For every $z$ the segment lies
inside the designated edge of that parent and inside
its shifted parent cell. Thus no other parent uses it
at this level. Below the edge, all longitudinal
positions lie in $[Y_\mu\ell,Y_\mu\ell+\ell+s)$ modulo
$9\ell$ relative to the unshifted grid, disjoint from
the selected intervals even across the seam. This
checks the exterior conditions jointly in $z$. A word
may appear in many rows of its **one** coefficient
matrix. There is only one Haar-centered variable for
that word and chosen rotation entry.

## 3. Removing large output directions

Stack outputs in $p n^4$ blocks, one for each transverse
shift and width-$a$ cell. A block now has $12s$ rows.
Use one of the nine real entries $G_j$ of the adjoint
of each selected word, as in polynomial rank §4.
After extracting the common scalar
$\sqrt{s\rho_t}/(81\sqrt D)$ write its stacked matrix as
$\sum_{j\ {\rm words}}G_j T_j$. In its block each
$T_j$ consists of the vertical stack over $z$ of

$$
             \frac{ U_{j,z} Q_{\ell,E_t}^{\rm cell}}{\sqrt{s\rho_t}},
$$

where the child root moves by $z\hat\mu$ and
$\|U_{j,z}\|\le1$. The latter is the exterior part of
the upper transport with a color matrix unit and all
spin signs included. Thus $\|T_j\|_{\rm HS}^2\le12$.
The $D$ different words in each block have disjoint
input supports even after the longitudinal shifts.
Indeed their child grids have spacing $9\ell$ and
their support along $\mu$ has length at most $\ell+s$.
The full output dimension is $12s p n^4\le12V$.

Both positive squares

$$
          H=\sum_{j\ {\rm words}}T_j^\dagger T_j,\qquad
          H'=\sum_{j\ {\rm words}}T_j T_j^\dagger
$$

are exterior. To apply the rectangular estimate take

$$
  K'=\frac{K\log^2(2V)}{\eta},\qquad h=12M/K',\qquad
                P=\mathbf1_{(h,\infty)}(H').
$$

This projection respects the output blocks. Since
$\operatorname{Tr}H'\le12M$, $\operatorname{rank}P\le K'$.
The terms $P T_j$ are orthogonal in the Hilbert–Schmidt
product, by disjoint inputs inside a block and orthogonal
outputs across blocks. Pointwise for every permitted $F$,

$$
   \left\|\sum_{j\ {\rm words}}G_j P T_j F^{1/2}\right\|_{\rm HS}^2
        \le\left\|\sum_{j\ {\rm words}}G_j P T_j\right\|_{\rm HS}^2
        \le\operatorname{Tr}(P H').                                 \tag{2}
$$

For $(1-P)T_j$ the same block hypotheses hold.
The output square sum is at most $h1$ and the input
one at most $H$. Use rectangular estimate (1) with
$q=2r_b$, dividing by $\sqrt M$. The squared error
in the moment bound is at most

$$
          C\left(\frac{K h\log^2(2V)}M+\frac{k_0+2r_b}{M}\right)
                       \le C'\eta ,                                 \tag{3}
$$

since $k_0=\lceil A V\eta/L\rceil$ and $\ell\le b$.
Here $M\le V\eta/\beta$ and $L\ge C\beta$ eventually
by the growth of $w$.

## 4. The cost of the removed directions

Let angle brackets denote the uniform average over the
base origin. We show

$$
 \boxed{\displaystyle
      \left\|\frac{\rho_t}{M}
              \langle\operatorname{Tr}(P H')\rangle\right\|_{L^{r_b}}
           \le C_\epsilon\eta\left[(33/81)^{2t}+\rho_t\right].}       \tag{4}
$$

Use $k=w N^{-\epsilon/4}>0$. Call a block large if
the trace of $P$ on it exceeds $k$. Their number is
at most $K'/k$. Each has $D$ words, each of squared
Hilbert–Schmidt norm at most twelve. In (4) their
pointwise cost is at most

$$
     \frac{12\rho_t K'}{k p n^4}
       \le C\rho_t\,\frac{K\log^2(2V)N^{\epsilon/4}}
                               {\eta\, w^4 n^4}
       \le C\rho_t\eta .                                             \tag{5}
$$

Indeed $n^4w^4\ge V N^{-\epsilon/3}$ and
$1-1/4-1/3=5/12>0$.

On every other block use for its word $j$

$$
 \begin{aligned}
 \rho_t\operatorname{Tr}(P T_j T_j^\dagger)
     &\le \rho_t\operatorname{Tr}_k(T_j^\dagger T_j)\\
     &\le\operatorname{Tr}_k\left(
            \frac1s\sum_{\substack{0\le z<s\\{\rm longitudinal\ shifts}}}
                 (Q_{\ell,E_t}^{\rm cell})^T Q_{\ell,E_t}^{\rm cell}
                              \right).
 \end{aligned}                                                       \tag{6}
$$

For the first inequality the two products in opposite
order have the same positive eigenvalues. The second
uses the contraction of each $U_{j,z}$ separately.
The right side is defined at every block, so sum its
bound over all of them. The restricted child square
is at most $\rho_t$ times the sum of its $33^t$
width-$w$ squares, by Cauchy as in polynomial rank (3).
The functional $\operatorname{Tr}_k$ is subadditive
by the variational formula. For $t\ge1$ the number
$s=9^t w/3$ is a multiple of $w$. Split the longitudinal
average into runs of length $w$. At $t=0$ use three
times the full length-$w$ average by positivity.

For every fixed word position, lower subcell and run,
averaging the base origin makes its starting site uniform
over all fine roots. Hence (6), averaged over the base,
costs at most

$$
          36\rho_t\,33^t Y_{w,k}
                      =36(33/81)^{2t} Y_{w,k},
$$

with $Y_{w,k}$ the longitudinal run quantity on axis
$\mu$. Its $L^{r_b}$ norm is at most $C_\epsilon\eta$
by run estimate (1) with exponent $\epsilon/4<1$.
Together with (5) this proves (4). In particular the
large eigenvalues of the output square are charged to
actual shorter runs of the same hierarchy.

## 5. Returning every column to the projection

For the input square, the normalized stack over $z$
only introduces the average of $s$ translates of
the same child bound. Thus polynomial rank (6) and
(4) there still give

$$
   \frac{\rho_t}{M}\sup_F\operatorname{Tr}(F\langle H\rangle)
            \le12(33/81)^{2t} X_w .                                 \tag{7}
$$

For clarity, write $Q_{a,x;t,Y}$ for the whole grid
restricted to this group. Its mean squared test divided
by $12 n^4$ is obtained from the stacked test by averaging
over base origins and dividing by $12s p n^4$.
Thus the common factor from §3 after division of the
linear word sum by $\sqrt M$ is exactly
$\sqrt{\rho_t}/(81\sqrt{12})$. Use triangle inequality
over origins and rows for (2) and the retained part
in (3). Keep one $F$ over all origins when applying
(7), and take the error uniform in $F$ before averaging.
As in polynomial rank (7)–(8), triangle inequality in
$L^{r_b}$ bounds the average of the squared errors.
Adding the nine entries and using (4) yields

$$
 \begin{aligned}
 &\left\|\sup_F\left(
     \frac1{12n^4 V}\sum_{x\ {\rm fine\ origins}}
               \|Q_{a,x;t,Y}F^{1/2}\|_{\rm HS}^2
                                \right)^{1/2}\right\|_{L^{2r_b}}\\
 &\quad\le C_\epsilon\left[
    (33/81)^t(\sqrt{M_w}+\sqrt\eta)+\sqrt{\rho_t\eta}\right].
 \end{aligned}
$$

Both geometric series converge. Add every offset group
and the remaining relative trace $\rho_J\le\eta$ as
in polynomial rank §5. This proves

$$
               \sqrt{M_a}\le C_\epsilon(\sqrt{M_w}+\sqrt\eta).
$$

Every step decreases $a$ by at least $N^{\epsilon/13}$
eventually. There are at most $\lceil13/\epsilon\rceil$
steps to the elementary case. This proves (1).

[Exact checks](check_overlap_volume_rank_dec13.py)
test longitudinal segment reuse, output truncation,
block counts, run splitting and the two powers of
the cutoff. A fixed power saving in the rank is used.
The estimate alone gives no bound on a massless inverse
or on the number of physical low modes.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
