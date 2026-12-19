# Repeated thermal cuts and the cost of deleting singular values

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **859831affc8a35d4a4a461713a7fb379eba04ca4**.

We extend [the two-half integral](overlap_cut_integral_dec19.md)
at **7aa17125a5370687a0aec531ac6e736c23cac1b6**. Keep all
fine fields and the same $N=32b$, $b=3^j$, $V=N^4$,
$\beta/\log N$ range, sign and charge conventions.
Only the number of auxiliary cuts changes. All constants
below are uniform in that number.

## 1. Arranging the thermal Wilson matrix

Divide the periodic time axis into $2s$ equal consecutive
slabs of $l=N/(2s)$ slices, with $l\ge C_1\log N$.
Here $s$ denotes a slab count. Pair each odd slab $A_i$
with the even slab $B_i$ immediately following it, pulling
$B_i$ back by time reflection with spin identification
$\mathrm{chir}\,\gamma_4$. Use positive time labels from
1 to $l$ in each resulting copy. The antiperiodic sign
is between $B_s$ and $A_1$. Remove all $2s$ arrays of
crossing links by the endpoint transformations on the
even slabs of [link §1](overlap_cut_observation_dec19.md).
The ends in each slab are distinct. The remaining product
Haar measure is unchanged.

Denote the joint odd and even variables by $A,B$.
On the internal Wilson compressions take direct sums over
the corresponding slabs. Let $L_A$ be the direct sum of
the inclusions $L$ of link (1). Its argument uses a left
end at slice 1 and a right end at slice $l$ of each $A_i$.
Use the same argument space for the even half but let $L_B$
include the following signed permutation before inclusion.
$$
 \begin{array}{c|c|c}
  \text{input end}&\text{receiving end}&\text{sign}\\ \hline
      A_i\text{ right}& B_i\text{ right}&-1\\
      A_{i+1}\text{ left},\quad 1\le i<s & B_i\text{ left}&+1\\
      A_1\text{ left}& B_s\text{ left}&-1
 \end{array}                                                         \tag{1}
$$
Indeed every forward hop at a right end has Wilson factor
$-\mathrm{chir}\,\Pi_-$. Multiplication on the right by
$\mathrm{chir}\,\gamma_4$ gives $-\Pi_+$. The backward hop
at a left end gives $+\Pi_-$ except at the thermal seam.
Hence in these coordinates
$$
        H_{AB}=\begin{pmatrix}H_A&L_A L_B^\dagger\\
                         L_B L_A^\dagger&-H_B\end{pmatrix}.
$$
This notation uses $L_A,L_B$ only for the two inclusions.
Each reflected double uses the same inclusion on its two
sides, so its crossing block is a direct sum of the ordinary
single-slab projections. Its Wilson gap follows from the
same plaquette condition on the $2l$-slice reflected tori.
In particular $p_{AA}=\prod_{i\ \mathrm{odd\ slabs}}p_{A_i A_i}$
and likewise on the even side.

The Schur calculation of [mixed (1)](overlap_cut_mixed_dec19.md)
uses $L_A$ in the $A$ blocks and $L_B$ in the $B$ blocks,
with $S_{ij}$ compressed by the corresponding row and column
isometries. All formulas there persist. The estimate (3)
there holds when the layers **at each actual join** match
through $d$ slices in the reflected frames and $2d+2<l$.
To see this at the operator-norm level, start with the
direct sum of reflected doubles on the $A$ side. Reorder
the first and last $d$ layers of the negative legs according
to (1), carrying the sign as a constant on each such layer
stack, and extend by any unitary identification on the
remaining sites respecting distance to the nearest cut.
In these coordinates the crossings agree exactly. The
internal stencil restricted to the matched layers differs
by at most $C\delta$ in norm. The rest of the difference
is supported at distance at least $d-1$ from every cut.
Conjugation by the exponential distance to the union of
the cuts still costs at most $C(e^c-1)$ on each original
stencil, also after the identification. Use the resolvent
identity as in mixed §2 for the two comparisons. Thus there
is no factor $s$ multiplying the norm in mixed (3).

## 2. The exceptional spatial eigenspaces

Write $S_X$ for the cost in link §3 on a single slab $X$.
Restrict each slab to $S_X\le C_2 N\log N$. On disregarding
this restriction the total omitted $p^{[r]}$ integral is
at most $e^{-V\log N}Z_0$ for sufficiently large $C_2$ by
link (6), since the sum over all slices is unchanged by
the cutting procedure. For each such slab
$$
    \|b_X^{-1}\|\le e^{C N\log N},\qquad
      n_{b_X}(e^{-C_3 l\log N})\le C l^2 .                            \tag{2}
$$
Here $b_X$ is the matrix from link §3 applied to the double
of $X$. The first bound follows immediately from link (3)
with the length $2l$. We verify the sharper rank statement.

At any spatial slice the color Laplacian has at most a fixed
number of eigenvalues below $N^{-2}$. In fact, the trace of
its heat operator at $N^2$ is at most
$$
       3\left(1+2\sum_{\substack{j\ge1\\\mathrm{positive\
                                      frequency\ indices}}}
                                      e^{-8j^2}\right)^3.
$$
In detail, on slice $j$ write $L_j=3-K_j$, with
$K_j$ half the sum of all six covariant shifts. In
$e^{-3N^2}\sum_{n\ge0\ \mathrm{series}}N^{2n}K_j^n/n!$
every closed path contributes its adjoint trace times a
nonnegative weight. The absolute trace is at most three.
Replacing all transports by identity thus bounds the trace
by three times the scalar periodic trace. The latter is
$$
    \left(\sum_{\substack{-N/2<k\le N/2\\
                        \mathrm{spatial\ frequencies}}}
              e^{-N^2(1-\cos(2\pi k/N))}\right)^3.
$$
Use $1-\cos(2\pi k/N)\ge8k^2/N^2$ on these labels.
This is the three-axis version of
[the four-axis estimate](plaquette_low_mode_count.md).
Each eigenvalue below threshold contributes at least $e^{-1}$.
Include the two spin components of $\Pi_+$ in the constant.

In (5) of the link calculation with $M=l$, write $E_j$
for the small spatial projection on $\Pi_+$ and $R_j$ for
restriction to slice $j$. Work on the single subspace
$$
 \bigcap_{\substack{1\le j\le l,\ 0\le k\le2l\\
                 \mathrm{slices,\ Wilson\ powers}}}
          \ker(E_j\Pi_+ R_j H_X^k).
$$
Each map is linear on the original half, with rank at most
$\operatorname{rank} E_j\le C$. The codimension of the
intersection is the rank of the vertically stacked maps,
at most $Cl(2l+1)$ without any independence requirement.
For $v$ there, $E_j u_{k,j}=0$ simultaneously. In the first
line of link (5) apply the inverse of $L_j$ on $1-E_j$,
extended by zero on $E_j$, to the **entire** right hand side.
This recovers $u_{k,j}$ exactly at cost at most $N^2$
on the range of powers used. The second line recovers the
true $v_{k,j+1}$ at the indicated powers, without a projection.
At the next slice the already imposed condition applies to
$u_{k,j+1}$. No invariance of the subspace under $H_X$ is
needed. Thus
$$
          \langle v,F_Xv\rangle\ge
                          e^{-C l\log N}\|v\|^2 .
$$
As in link (3), the norm of $b_X v$ has the same lower
bound on unit vectors of that subspace. Min–max with a
strictly larger $C_3$ proves (2). In particular on the
whole odd and even parts together there are only $C Nl$
singular slots requiring the larger inverse bound.

## 3. Uniform graph estimates on all slabs

Use $J=\lceil C_4 N\log N\rceil$ and the finite isometries
of [graph §§1–4](overlap_cut_graphs_dec19.md), with the
same constants for each slab. Write $D_*$ now for the
finite boundary dimension of **one** slab, at most
$C N^4\log N$ and even, split equally between the two ends.
The joint graph dimensions are $sD_*\le C N^5$ for
$l\ge C_1\log N$. Use the direct sum on each side.
For the even part the permutation (1) acts on both boundary
copies, all frequencies and both graph components. In
particular the unitary compression at level $J$ respects
the permutation: the polar unitary conjugates by it.
The positive and negative graph bases relative to identity
are permuted with the same signs. The lower bound in graph
(6) persists, since $(2m+sD_*)N^{-40}\to0$ with
$m=6V$. The relevant singular threshold is still $N^{-10}$
on the **joint** graph overlap.

Uniformly for integers $C_5\log N\le j\le J$, let $h_X$
count the singular slots of $b_X$ at most $e^{-c_0 j/2}$
where $c_0$ is from mixed (4). Then for some fixed $c>0$,
$$
 \begin{aligned}
 \sum_{X\ \mathrm{slabs}} h_X
   &\le n_{D_{AB}}(e^{-c j}),\\
 p_{AB}^{[r]} &\le
     \sqrt{p_{AA}p_{BB}}\,
       \exp\left\{C\left[\frac{Vj}{l}
               +n_{D_{AB}}(e^{-c j})+N^3\log N+r l\log N\right]\right\}.
 \end{aligned}                                                       \tag{3}
$$
The first bound is mixed (5) on the direct sums. For the
second repeat graph (2)–(3) on the joint boundary with
$C N^3 s j\le C Vj/l$ in the Fourier rank.
In the additional blocks of graph (3), split
$\mathcal B^{-1}$ at the height of (2). The large part is
of rank at most $C N l$ and norm $\le e^{C N\log N}$.
In the off-diagonal and lower-right positions it contributes
rank at most twice that rank, by grouping the last row
and the last column. Its log price is thus at most
$C N^2 l\log N\le C N^3\log N$. The rest of the additional
blocks together have rank at most $2r$ and norm at most
$C e^{C_3 l\log N}$. Interlace successively after the two
rank costs, using the corresponding norm bounds on the
initial singular slots. This proves (3). In particular one
does not multiply the largest possible $S_X$ by $r$.

For a single slab use the fixed exterior basis from graph
§3, with the identity positive and negative vectors chosen
separately on each end. Project onto the wedges with at most
$C N^3 j+h_X$ negative slots. This subspace has dimension
at most $\exp[C(N^3 j+h_X)\log N]$ by counting subsets,
since $D_*\le C N^4\log N$. Its projection of $g_X$ has
squared norm at least $1/2$, by the rank and error proof
in graph §3 applied on this slab. The number of omitted
positive slots equals the number of negative slots.
These are single-slab estimates. The contraction of the
different slab graphs across the circle requires the thermal
signs of (1).

Signed by OpenAI Codex GPT-6 /root under Li Botao.
