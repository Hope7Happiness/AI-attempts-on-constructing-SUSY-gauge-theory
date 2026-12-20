# Rectangular face costs at zero mass without a count penalty

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14, C18 and E07.
Li Botao, operator. OpenAI Codex GPT-6 /root, 20 December 2026 UTC.
Input main **83483ea3ca07b499f83b1ec59b0d5e41b7857a74**.

Use [normalized descent (1)–(3)](overlap_mask_descent_dec20.md)
at **c3851b08634a31efcbf7a563fddd265ceae1799a** and
[the period schedule and deletion comparison](overlap_unrestricted_masks_dec20.md)
at **5f42542c52c186ea5feb0143417b1f9e3174bb5b**.
Keep $N=32\cdot3^i$, $V=N^4$, $0\le\beta\le N$ and
$0\le m\le1$ on the original one-Majorana thermal torus.
Write $T_u=1+\log(2+\beta+u)$.

## 1. All face positions in a rectangle

For any four cyclic intervals with site counts
$1\le r_1,r_2,r_3,r_4\le N$ let $\mathcal Q$ be their product,
with time last. Let $F$ consist of the six positive faces
based at each site in $\mathcal Q$. Include every face even
when other vertices leave $\mathcal Q$. Write
$S(\mathcal Q)=\sum_{f\in F\ {\rm faces}}(\beta E_f+s_f^{-1})$
for the original cost on the open gauge support. Use the
same tilt $c>0$ as in the period estimate. For each deletion
of the least $r$ complex slots, $0\le r\le12V$,
$$
 \boxed{\displaystyle
 \log\frac{\int p_m^{[r]}e^{cS(\mathcal Q)}d\mu_\beta}{Z_m}
   \le C\big[|\mathcal Q|+N^3T_N^3+
                r_4 N^{5/2} T_N^2+\sqrt{Vr}\,T_N^{3/2}\big] .}     \tag{1}
$$
The integral uses zero density off the open support.
Consequently, for $z\ge0$, the event that **some** rectangle violates
$$
 S(\mathcal Q)\le C'\big[|\mathcal Q|+N^3T_N^3+
          r_4 N^{5/2}T_N^2+\sqrt{Vr}\,T_N^{3/2}+z\big]              \tag{2}
$$
has
$p_m^{[r]}d\mu_\beta$ integral at most $e^{-z}Z_m$.
Indeed there are at most $N^8$ rectangles. The new term
$\sqrt{Vr}\,T_N^{3/2}$ vanishes at $r=0$. For equal sides
this removes the small-mode count penalty in
[box collar (1)–(2)](overlap_box_collar_dec20.md) also
for the massless law and the fixed saturated coefficients.

## 2. Restricting the offsets

In descent (1) we can maximize over any prescribed subset
of at least half the $l$ offsets, at the same order of cost.
The subset may depend on the current torus, mass and face
positions. It must be chosen before integrating its links.

Indeed in [thermal masks §2](overlap_thermal_masks_dec20.md)
on the indicated determinant and slice restrictions, the
mean of $\sum_X\|W_{X,m}\|_1$ over **all** offsets is at
most $C q A$, where $q$ is the slab count and $A$ the
spatial volume. At zero mass this follows by the same
finite-offset limit there. At least three quarters of
offsets have cost at most $4C q A$. This set intersects
the prescribed half. More explicitly, let $X$ be the
prescribed set and $G(U)$ the offsets with this trace bound
on a retained field $U$. For that field
$$
 |X\cap G(U)|\ge |X|+|G(U)|-l\ge l/4>0,\qquad
 1\le\sum_{\substack{x\in X\\\mathrm{offsets}}}
                             \mathbf1_{\{x\in G(U)\}} .
$$
Insert the sum into the retained integral. Each summand
is bounded by the product of the intrinsically restricted
slab integrals at its own offset, times the original crossing
price with the increased trace constant. The sum costs at
most $l$ times the largest such product over $X$. This uses
one good summand per field and never applies a second
selection to $X\cap G(U)$. Increase the common trace
threshold in both comparisons. For a spatial cut the mean bound is
$C q B$ by descent §2 with $B$ the transverse volume and
the positive comparison mass. The same argument applies.
The lower comparisons hold for every fixed increased
threshold. No restriction on children's fields results.

## 3. Keeping track of the reflected intervals

Cover the vertices of the selected faces initially by one
rectangle with coordinate lengths $a_j=\min(N,r_j+1)$,
including the wrap. Throughout the descent keep a list of
rectangles on each active torus. Each selected face has
all its vertices in one of them. A rectangle may overlap
others. Assign it the coefficient of its torus, initially one.

Take a cut on axis $j$ of current period $d$ with slab
length $l=d/q$. Until the first step with $a_j>l$, use
intervals of lengths at most $a_j$ in this coordinate.
If there are $k$ rectangles on the current torus, the
mean number split over the offsets is at most $k a_j/l$.
An interval of $u\le l$ sites is split exactly at the
$u-1$ residues of its internal edges. The assertion holds
across the seam as well. Require at most $2 k a_j/l$ splits,
which keeps at least half the offsets. **Take $X$ of §2 to
be exactly this set**. There is no other prescribed set.
The list of covering rectangles depends only on masks and
earlier offsets. Thus this choice precedes all current
field integrations. For each resulting
piece take its two images in the doubled slab. Each image
covers the corresponding internal faces, including the
change of base under reversal. Each has half the original
coefficient. The total rectangle weight therefore grows
by at most $1+2a_j/l$ at this step.

From the first step with $a_j>l$ onwards, replace that
coordinate by the entire circle. One rectangle gives at
most $q$ rectangles, one per child with the entire doubled
coordinate, at half coefficient each. There is no condition
on offsets in this case. Other coordinates are unchanged.
Empty tori and unneeded rectangles may always be discarded.

Along each axis the successive slab lengths decrease by at
least a factor of three. Thus the product of the first
growth factors is at most
$\exp(2\sum_{l\ge a_j\ {\rm lengths}} a_j/l)\le e^3$.
The product of the later factors $q/2$ is the ratio
of the period before the first such step to the present
period $d_j$. That first period is at most $18 a_j$.
Since $a_j\le2r_j$, the total coefficient of active tori
at any level of common periods $d_j$ is at most
$$
                   C\prod_{\substack{1\le j\le4\\\mathrm{axes}}}
                                      (1+r_j/d_j).                  \tag{3}
$$
This uses the number of rectangles as an upper bound on
the number of active tori before summing the coefficients.
All offsets used in the maximum of §2 obey the bound.

## 4. Summing the costs

First set $r=0$. Use the time cuts down to
$L_0=32\cdot3^{\lfloor i/2\rfloor}$ of the period schedule.
Here $32/3\le L_0^2/N\le32$. With current time $n$ the
cost per torus is at most $C N^3 T_N^2$. Thus (3) costs
in total at most
$$
 C N^3 T_N^2
   \sum_{\substack{n=N,N/3,\ldots\\n>L_0}}(1+r_4/n)
             \le C'(N^3 T_N^3+r_4 N^{5/2} T_N^2).                  \tag{4}
$$
Next take time lengths $L=L_0,L_0/3,\ldots$ and spatial
periods $d=N(L/L_0)^2$. Keep the three spatial steps
$q=18$ followed by the time step $q=6$ while
$L>32$ and $L\ge C_8 T_L^2$. This larger stopping threshold
ensures the original hypotheses and holds at $L_0$ for
large $N$. In a stage all spatial periods lie between
$L^2/(9\cdot32)$ and $3L^2/32$. Every step on an active torus
costs at most $C L^6 T_L^2$ by the period schedule §4.
This also bounds the final unrestricted tilted integral
in log vacuum units, since there $L\le C T_L^2$ and
[thermal masks (1)](overlap_thermal_masks_dec20.md)
costs at most $C(L^7+L^6\log(1+\beta))$.
At this last length $L_{\rm end}$ we have
$3L_{\rm end}\ge C_8 T_{3L_{\rm end}}^2$, from the previous
step for large $N$.

By (3) the remaining total is at most
$$
 C\sum_{\substack{L=L_{\rm end},3L_{\rm end},\ldots\\L\le L_0}}
      L^6 T_L^2(1+r_4/L)
              \prod_{\substack{1\le j\le3\\\mathrm{spatial\ axes}}}
                           (1+r_j/L^2).                              \tag{5}
$$
A term with $j\le2$ spatial lengths and time power
$h=0,1$ costs at most
$C N^j r_4^h L_0^{6-2j-h} T_N^2$
by geometric summation, since $6-2j-h>0$.
This is bounded by (4). The three spatial factors without
time cost $C N^3 T_N^3$. For the last term use
$$
 \sum_{\substack{L=L_{\rm end},3L_{\rm end},\ldots\\ L\le L_0}}
                 T_L^2/L
 \le \frac1{L_{\rm end}}
       \sum_{\substack{k\ge0\\\mathrm{scales}}}
           3^{-k}(T_{L_{\rm end}}+k\log3)^2\le C.
$$
The last term thus costs $C|\mathcal Q|$. This proves (1)
without deletion. Apply it at the lifted mass of the period
estimate §5 and use its unmarked comparison. The additional
$C N^3 T_N^2$ is absorbed in (4), giving (1) at every rank.

[Finite checks](check_overlap_mask_rectangles_dec20.py) test the
offset counts, orientation reversal, cover weights and scale sums.
The local bounds retain a spatial surface term and do not by
themselves imply a cutoff-uniform normalized fermion minor.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
