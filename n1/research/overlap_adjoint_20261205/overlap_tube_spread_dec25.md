# Time multiplicities under the physical row substitution

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C14.2 and C18.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [words (1)–(3)](overlap_tube_words_dec25.md)
at **02dbae30ba895905481aa7d6428a40a070312ec6**,
[rows §2](overlap_volume_rows_dec25.md),
blob **ffe33e7ad09103765397f2bcc7b078e35dde63e4**,
and [the joint substitution](overlap_division_variation_dec24.md),
blob **f6e9d24b8419e44b639dad8bb11cff2326f6cebb**.
Use the same actual gauge trajectory and history.
The independent variables below are used only to sum
a deterministic upper bound on absolute row entries.

## 1. A finite moment

Take independent random times $T_i$, $1\le i\le p$,
on the same finite circle with respective largest
atom at most $u_i$. Write $p(t)$ for the number
taking value $t$. With $0<\delta<1$,
$$
 \boxed{\displaystyle
  \mathbb E\prod_{\substack{t\\\mathrm{times}}}(p(t)!)^\delta
       \le\left[\prod_{\substack{1\le i\le p\\\mathrm{rows}}}
                     (1+(i-1)u_i)\right]^\delta .}                 \tag{1}
$$
The product before the power counts the permutations
of the positions preserving their times. For any
one permutation, each cycle requires equality of
times among its members. Leave its first member
in increasing index order unpriced. Conditional
on that time each other member $i$ costs at most
$u_i$. Multiply over cycles. Sum these bounds over
permutations by inserting $i$ in increasing order.
It either forms a new cycle of weight one or
follows one of the $i-1$ earlier members in
a cycle and contributes $u_i$. Deleting a largest
member reverses this operation uniquely. This proves
(1) at power one, and Jensen gives the asserted power.
For uniform times on the same $m$ times and
$u_i=1/m$ the power-one bound is an equality.
One may reorder the inputs to (1).

## 2. Positions at several resolutions

Use one specified position and coordinate per
slot $i$ at a level $0\le l_i\le s\le j$.
In the product substitute the full row $B_{l_i}$
and give that slot its physical power $a_{l_i}^{-3/2}$.
Write $T$ for the resulting centered matrix element
on a history. Define
$$
 W_{l,j}=\exp\left(\tfrac12
          \sum_{\substack{l\le r<j\\\mathrm{levels}}} z_r\right),
 \qquad u_i=L^{l_i-j}.
$$
Here $z_r$ are the real fitted waves.
On the onset of words (1)–(3),
$$
 \boxed{\displaystyle
 \frac1{\mathcal Z}\int |T|\,d\mu
 \le (6a_j^{-3/2}\sqrt{M_j})^p
       \prod_{\substack{1\le i\le p\\\mathrm{rows}}}
          W_{l_i,j} (1+(i-1)u_i)^\delta .}                         \tag{2}
$$

To see this expand the part of each row down to
the input at $j$. By [stationary §1](overlap_occupied_stationary_dec24.md),
blob **be6db9289afcec35ad04616a858153b785a437dd**,
the displacements at one step are distributed
as the sum of four centered boxes of side $L$.
For any one sequence of displacements the signed
transport is a product or convex average of
orthogonal transports on the realized links.
The absolute entry bound after multiplication
uses one final sum over at most three colors.
There is no variation of the displacement
weights with the links. Expand the scalar
convolutions using separate indices for every
slot. This gives a product probability on all
displacements as an upper bound, even if many
links are read jointly by the slots.

In the time coordinate keep just the first
of the four boxes at each step unconditional
and fix the other three. For a path from $l$
to $j$ the remaining random displacement is
$$
                 \sum_{\substack{l\le r<j\\\mathrm{steps}}}
                    L^{j-1-r} h_r,\qquad
              h_r\in[-(L-1)/2,(L-1)/2]\cap\mathbb Z .
$$
Each digit is uniform and independent. Reduction
modulo $L$, followed by division after subtracting
the last digit, proves uniqueness on a centered
interval of $L^{j-l}$ sites. Reduction modulo
$n_j$ is injective on the interval. The largest
atom of the time distribution is thus at most
$L^{l-j}$, including $l=j$. Thermal wrap signs
were retained in the transport. Repeated rows
can use separate displacement indices in this
positive majorant.

Apply words (2) to each endpoint list and sum
using (1). The conversion per row is
$a_l^{-3/2}L^{3(j-l)/2}=a_j^{-3/2}$.
The factor $6$ accounts for the three colors
and the two choices in words (2).
This proves (2). It extends to sums of input
coordinates with coefficients depending on the
entire history. First take a sum of the suprema
of their absolute values, retaining the level
factor on each term. The same history is used
at every position and on every level.

## 3. The size and the degree

For levels through $s$ and $j\ge\max(1,s)$ put
$$
  A_{s,j}=6a_j^{-3/2}\sqrt{M_j}
                       \max_{0\le l\le s}W_{l,j},\qquad
  m=L^{j-s}.
$$
At a slot let the sum of coefficient suprema be
at most one. Then the right side of (2) is bounded by
$$
   A_{s,j}^p
    \left(\frac{(m+p-1)!}{(m-1)!\,m^p}\right)^\delta
       \le A_{s,j}^p\min\{(p!)^\delta,
                       e^{\delta p(p-1)/(2m)}\}.                   \tag{3}
$$
The two estimates follow from $1+(i-1)/m\le i$
and $\log(1+v)\le v$ for $v\ge0$.
In particular there is no growing factorial
cost per row through degree $m$.

For a fixed $s$ choose
$$
          j=\max(1,s,\lceil\log_L(V_0/(n_0d))\rceil).
$$
Then $n_j\ge V_0$ and $L^j\le C_s d^3$.
Use [trajectory §4](overlap_occupied_trajectory_dec24.md),
blob **861e6c03a5bd8857304e336f339076d1115f7b58**.
Given any $\eta>0$, bound the wave product
by $C_\eta L^{\eta j/6}$ and
$x_j^{\varepsilon/2}$ by $C_\eta L^{\eta j/6}$.
Hence
$$
                 A_{s,j}\le C_{s,\eta} d^{9/2+\eta}.              \tag{4}
$$
The cutoff can be delayed once for this $j$ at
each period. Equations (2)–(4) hold for all
degrees on that same delay. In particular they
replace the fifth power of the degree in the
exponential of rows (2) by a summable estimate.
The physical side still enters (4).

Signed by OpenAI Codex GPT-6 /root under Li Botao.
