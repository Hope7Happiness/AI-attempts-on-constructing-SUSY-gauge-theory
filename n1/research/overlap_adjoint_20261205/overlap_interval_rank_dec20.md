# An intrinsic boundary rank on a translated equal-slab partition

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **e8fe5f73874964763f3fb654fa361430e2901d5f**.

Use [interval budget (1)–(5)](overlap_interval_budget_dec20.md)
at **2aa0653baf7d01e13f9de99bd12e5e69c50edf39** and
[observation (1)–(4)](overlap_interval_observation_dec20.md).
Keep the full admitted thermal field, $T=1+\log N$, total
slice cost at most $C_0 N T$, and $p^{[r]}>0$. Superscripts
$[r]$ always delete the $r$ least singular values with full
complex multiplicity. All estimates up to §3 are pointwise.

## 1. Removing the two ends of each of two subintervals

For a time slab $Y$ put $b_Y=\Gamma+K_Y+\mathrm iF_Y$ as in
budget (3), using its **own** reflected double, and define
$$
 W_Y=T_Y^\dagger b_Y^{-1} T_Y,\qquad
 k_Y=\#\{i\ {\rm singular\ slots}:\sigma_i(W_Y)>N^{-40}\}.
$$
The integer $k_Y$ depends only on the internal links.
It is measurable by the isometry of [sign §2](overlap_boundary_sign_dec20.md)
which identifies the nonzero singular values with those of
$F_Y^{1/2}b_Y^{-1}F_Y^{1/2}$. It is invariant under gauge
changes including endpoint rotations, and under moving the
seam by site signs. It is invariant also when the slab is
read in temporal reflection. In fact with the unitary time
reversal and spin change $\Gamma\gamma_4$ of link (1) one
has $H_{Y^\theta}$ identified with $-H_Y$, chirality
identified with $-\Gamma$ and $P_{Y^\theta}$ with $P_Y$.
Conjugating the doubled sign additionally by the exchange
of the two legs sends $K_Y$ to $-K_Y$ and preserves $F_Y$.
Thus $b_{Y^\theta}$ identifies with $-b_Y^\dagger$ and
the singular list is unchanged.

Take disjoint intervals $I$ inside $Y$, with at least $d$
slices omitted at either outer end of $Y$. Write $q$ for
the number of complex physical slots of $Y$ outside the
selected intervals. Denote the inclusion by $i$ and take
$\mathcal T=\bigoplus_I T_I$, $\mathcal B=\bigoplus_I B_I$,
where $B_I=M_I+\mathrm i F_I$ uses the **actual full field**,
including the links outside $Y$. For a fixed sufficiently
large $C_5$ and $d=\lceil C_5 T\rceil$ we claim
$$
 \boxed{\displaystyle k_Y\le C\left(q+
                     \sum_{I\ {\rm selected}}u_I\right),\qquad
         u_I=\|T_I^\dagger B_I^{-1}T_I\|_{\rm HS}^2 .}               \tag{1}
$$
This claim permits adjacent selected intervals. No eigenvalue
of a real compression needs to be separated from zero.

By observation (1), (3), (4) there are bounded factors $L,R$
with
$$
 i^\dagger b_Y i=\mathcal B+\mathcal T L\mathcal T^\dagger,\quad
 T_Y^\dagger i=R\mathcal T^\dagger,\quad
                 \|L\|\le C,\qquad\|R\|\le C e^{-cd}.               \tag{2}
$$
For the real part of the first identity compare $K_Y$ to the
$K_I$ and then to the diagonal compressions of the true
sign, taking the diagonal blocks of the latter middle factor.
Chirality agrees. For the imaginary part subtract
$\mathcal T\mathcal T^\dagger$ from
$\mathcal T R^\dagger R\mathcal T^\dagger$.
Use the finite ranges of $\mathcal T^\dagger$ when computing
ranks.

Put $G=\mathcal T^\dagger i^\dagger b_Y^{-1}i\mathcal T$
and $\mathcal W=\mathcal T^\dagger\mathcal B^{-1}\mathcal T$.
Multiplication of $b_Y b_Y^{-1}=1$ and compression to the
selected slots gives
$$
           (1+\mathcal W L)G=\mathcal W+E,\qquad
                            \operatorname{rank}E\le q .             \tag{3}
$$
In detail the term dropped from
$(i^\dagger b_Y i)(i^\dagger b_Y^{-1}i)$ is
$i^\dagger b_Y(1-ii^\dagger)b_Y^{-1} i$.
Multiply the compressed equation on the left by
$\mathcal T^\dagger\mathcal B^{-1}$ and on the right by
$\mathcal T$. Thus (3) needs no bound on $E$.

Split $\mathcal W=\mathcal W_0+\mathcal W_1$ at singular
value $1/(2+2\|L\|)$, retaining the smaller values in
$\mathcal W_0$. Then
$$
 \|(1+\mathcal W_0 L)^{-1}\|\le2,\qquad
 \operatorname{rank}\mathcal W_1
             \le C\sum_{I\ {\rm selected}}u_I .
$$
Move $\mathcal W_1 L G$ to the right in (3).
As $\|\mathcal W\|\le1$, this writes $G$ as a matrix
of norm at most two plus one of rank at most
$q+\operatorname{rank}\mathcal W_1$. In $W_Y$ inserting
$ii^\dagger$ on both sides of $b_Y^{-1}$ costs rank
at most $2q$, by expanding first on the left and then
on the right. The remaining operator is $R G R^\dagger$,
whose bounded part has norm at most $2C^2 e^{-2cd}$.
Choose $C_5$ to put this below $N^{-40}$. Min–max proves
(1). There is no inverse of $1+\mathcal W L$ in the proof.

## 2. Selecting a partition

Let $l\mid N$ with $C_6 T\le l\le N/2$, where $C_6$ is
large enough that $d\le l/20$. There exists a translate
of the partition into consecutive length-$l$ slabs with
$$
 \boxed{\displaystyle
 \sum_{Y\ {\rm slabs}} k_Y
 \le C\left[\frac{VT+\log(1/p^{[r]})}{l}
                               + r T\right].}                      \tag{4}
$$
Indeed take the partition offset uniformly among $0,\ldots,l-1$.
Independently choose an integer $m$ uniformly from
$\lceil l/3\rceil$ through $\lfloor2l/3\rfloor$. In each
slab with initial slice $x$ retain the intervals
$$
              [x+d,x+m),\qquad [x+m,x+l-d)
$$
with cyclic interpretation. These have lengths $m-d,l-m-d$
in the range of budget (5) and omit exactly $2d$ slices.
Thus the $q$ cost in (1) over all slabs is $24 V d/l$.
For either choice of side and a fixed $m$, every initial
$x$ occurs exactly once upon summing over offsets and slabs.
The center of that interval is $x$ plus a fixed integer
depending on the side and $m$, hence also counted once.
For a fixed side the successive $m$ give distinct lengths.
The two averaging denominators have product at least $c l^2$.
By budget (5) the total expected $u$ cost is at most
$$
 \frac{C}{l}\left[V+\log(1/p^{[r]})+r l T+N^3 T\right].
$$
This proves (4) by averaging since $k_Y$ itself is independent
of $m$. The offset can depend on the entire field. There are
only $l$ possible offsets.

## 3. Pointwise comparison with the selected doubles

The identity $W_Y-W_Y^\dagger=-2\mathrm i W_Y^\dagger W_Y$
gives $\|W_Y\|\le1$. Its rank is at most $12N^3l$. Thus
$\sum_Y\|W_Y\|_1\le\sum_Y k_Y+12V N^{-40}$.
In particular, on $p^{[r]}\ge e^{-C_7 V}$ the chosen partition
has, for sufficiently large $N$,
$$
 \begin{aligned}
    \sum_{Y\ {\rm slabs}} k_Y&\le C(VT/l+rT),\\
    p^{[r]}&\le
        \exp[C(VT/l+r l T+N^3 T)]
           \prod_{Y\ {\rm slabs}}\sqrt{p_{YY}} .                    \tag{5}
 \end{aligned}
$$
This uses budget (3). The estimate of the product integrals
must still respect the rank restrictions in the first line.
In particular the choice of translate does not factor under
the gauge law.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
