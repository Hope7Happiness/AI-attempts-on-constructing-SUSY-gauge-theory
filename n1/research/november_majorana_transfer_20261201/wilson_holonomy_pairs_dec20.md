# Thermal energy of Wilson charges and the reflection of one separated spin

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5, D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**2723903ba33b75e43ae681bba77096e6dc7b3405**.

## 1. Comparing a fixed group in the original multiplicity trace

Use [the reflection estimates (1)–(3)](wilson_holonomy_reflection_dec20.md)
at **26ef2d364215a65cc6d75472b714515bb294f336**.
Here choose any **already antiperiodic** spatial direction.
Keep $N^4$, periodic links, antiperiodic gluino time, the other two
spatial spin signs arbitrary, real $m\in J\Subset(-1,\infty)$,
$h=1/\beta=g^2/4$, $\beta/\log N$ in a compact positive interval,
negative Majorana exponent and original charge divisor. With $l$ the
irreducible list of doubled spins at the spatial sites, put
$$
           v_N(l)=\frac1{Nh}\log\frac{Z_l^\eta}{Z_\eta}
                         \le0,\qquad \log 0=-\infty .               \tag{1}
$$
All unmentioned labels are zero. Allow the positions to vary
arbitrarily with $N$ and keep finitely many fixed nonzero labels.
Take subsequences so that every pair displacement is either fixed
in a lift or diverges in cyclic distance. The first relation,
including equality of a site with itself, partitions the slots
into fixed groups. Each has a common lift after translation by one
member since only finitely many bounded displacements occur.

Use the original spin operator of
[intertwiner (1)](wilson_static_intertwiner_dec20.md),
$$
 \begin{aligned}
 G(x,y)&=\int_{[-\pi,\pi]^3}
       \frac{\cos(q\cdot(x-y))}
        {\sum_{i\ {\rm spatial\ axes}}|e^{\mathrm i q_i}-1|^2}
                                          \frac{d^3 q}{(2\pi)^3},
       &G_0&=G(0,0),\\
 H&=2\sum_{x,y\ {\rm slots}}G(x,y)J_x\cdot J_y,
       &C_k&=k(k+2)/4 .
 \end{aligned}
$$
The generators at doubled spin $k$ have Casimir $C_k$ in the adjoint
metric. In one group let $\lambda_k$ be its least energy in doubled
total spin $k$, using only the spins present in its decomposition.
Replace that group by one spin $k$ at its root to get the list
$l^{(k)}$, removing the group entirely for $k=0$. Then, in the
sense of common extended limits along any subsequence on which
the displayed rates converge,
$$
 \boxed{\displaystyle
       \lim v_N(l)=\max_k\{\lim v_N(l^{(k)})+2G_0 C_k-\lambda_k\}.}  \tag{2}
$$
The external list stays fixed in each comparison, including all
its distant slots. Repeating (2) needs only finitely many lists.

Indeed if $v_N(l)\ge-D$ for a fixed $D$, every competing list has
$\tau_{l'}/\tau_l\le e^{Dh}$ by (1) and $\tau_l^N=Z_l^\eta$.
Use growing balls excluding all other groups, with the selected
root at their center. By [spin comparison (2)](wilson_holonomy_spin_dec20.md)
at **a666b76950950f21768562de15d3febbe8475189**, some energy copy
in the original group with positive limiting spin weight maps to
a spin $k$ at the root. Its energy is at least $\lambda_k$.
This gives the upper bound in (2) and forces that output rate
to be finite. Conversely if $v_N(l^{(k)})$ has finite limit,
the input consisting locally of this single spin has unit weight.
Map it to the least energy copy of spin $k$ in the group.
The same comparison in reverse gives the corresponding lower
bound, including at $k=0$. These two arguments also prove (2)
when a rate is $-\infty$. Every further extraction used for the
spin matrix preserves all the assumed rate limits.

In particular translating just one isolated spin by a bounded
number of sites leaves the limiting rate unchanged. For this
application all other occupied sites escape every fixed box
about it. The sole comparison is between two copies of the
same spin, both at energy $2G_0 C_k$. One may make any finite
number of these bounded moves, passing to constant displacements
on subsequences.

## 2. A linear upper bound after adding the single-site energies

Take $n\ge1$ spins with fixed positive labels $k_i$ and all mutual
distances tending to infinity. For such a sequence with a rate limit
write
$$
      D=\lim v_N(l)+2G_0\sum_{i\ {\rm slots}} C_{k_i},\qquad
      |l|=\sum_{i\ {\rm slots}} k_i .
$$
Then
$$
                              D\le\tfrac32 G_0 |l| .                \tag{3}
$$
For each $k_i$ replace the spin by $k_i$ fundamental slots with
fixed distinct displacements in that group. Their highest spin
occurs once. Every pair there is in the symmetric channel with
scalar product $(2-2C_1)/2=1/4$. By the lower bound in (2), in
the order from single spin to new slots, the outgoing rate is
at least the incoming rate plus $2G_0 C_{k_i}$ minus
$$
      \tfrac32G_0 k_i+
        \sum_{x<y\ {\rm fundamental\ pairs\ in\ group}\ i}G(x,y).
$$
Here the order selects each unordered pair once. After all the
replacements the rate is at most zero by (1). Use extraction for
the finitely many extra lists for each choice of displacements.
Now let all those in each group separate in $\mathbb Z^3$.
$G$ tends to zero by Fourier integrability, giving (3).

## 3. The effect of one cut

Use the same spatial axis as in (1). Choose any pair of opposite
reflection planes, one through a gap, the other a gap or a site
plane according to the parity of $N$. Keep all sites off both
planes. Name the two half lists $A,B$. As in reflection (2) let
$A^*,B^*$ be the lists obtained by reflecting one side into the
other, with an empty fixed plane if present. Then
$$
                        2v_N(l)\le v_N(A^*)+v_N(B^*).              \tag{4}
$$
Suppose the original $n$ sites are mutually diverging as in §2.
After extraction, in each half the only possible nonsingleton
fixed groups of the reflected list are an original and **its own**
mirror. In fact if a point and another's mirror on opposite sides
are at bounded cyclic distance, a shortest axial interval crosses
one of the two planes. Both points are at bounded distance from
that plane and their transverse separation is bounded. The two
originals on the same side would then have bounded displacement,
which is excluded. Reflection itself preserves distances.

For a mirror pair of doubled spins $k$ separated by a fixed axial
distance $d\ge1$, write $G_d=G(0,d e_i)$ on this axis.
At doubled total spin $j=0,2,\ldots,2k$ the exact energy is
$$
       4G_0 C_k+2G_d(C_j-2C_k).
$$
Indeed the pair scalar product is $(C_j-2C_k)/2$, with two
orders in $H$. Apply (2) to each such pair and add to each
reflected rate the single-site energies of all its original
and mirror slots. The answer is the maximum over the allowed
choices of $j$ for each pair of
$$
 \boxed{\displaystyle
       D_{\rm out}+
               \sum_{\rm fixed\ mirror\ pairs}2G_d(2C_k-C_j).}      \tag{5}
$$
Here $D_{\rm out}$ is the expression in §2 for the mutually
diverging slots after replacing each finite pair by $j$, omitting
zeros. The empty list has $D_{\rm out}=0$. Take the root of each
pair at its original site. All offsets remain bounded at this
stage. The sum of the added energies on the two sides of (4)
is exactly twice the added energy on the left input. Thus (4),(5)
give an upper bound on $2D$ by the sum of two maxima. Each
replacement reduces the number of slots by at least one, and
the total doubled spin never increases under a replacement.

## 4. A strict estimate in every possible output spin

For $0<a\le3G_0/2$ and $k\ge1$, choose either parity for $d$.
There exists a fixed positive integer $d$ of that parity such that
$$
   \frac{a}{36(k+1)}\le 2G_d\le\frac{a}{k+1}.                      \tag{6}
$$
Indeed $G$ is positive by the walk expansion of
[the six-site calculation §1](wilson_static_six_dec20.md).
By the counting Laplacian at nonzero sites, $G_{r+1}\ge G_r/6$
for all $r\ge0$. Start at $1$ or $2$ and take the first distance
of the given parity satisfying the upper inequality. It exists
by decay. If it is the starting distance use $2G_d\ge G_0/18$,
and otherwise use the two-step ratio. In particular $d$ may be
chosen odd for reflection about a gap or even for reflection
about a site plane.

With $b=2G_d$, for every $0\le j\le2k$,
$$
 \boxed{\displaystyle
       a j+b(2C_k-C_j)\le (2-1/144)a k.}                            \tag{7}
$$
The derivative in real $j$ of the left side is
$a-b(j+1)/2\ge a/(2k+2)$. At $j=2k$ the loss from $2ak$ is
$bk^2/2\ge ak^2/[72(k+1)]\ge ak/144$.

As a first consequence for a single site let $a$ be the supremum
of the positive part of $D/k$ over fixed positive doubled spins
and all allowed sequences. Use zero for the positive part of
$-\infty$. By (3) it is finite. If it is positive, reflect
each input spin at the odd distance of (6). The empty half has
rate zero. By (4),(5), $2D$ is at most the maximum of the left
side of (7) since the replacement is empty or a single spin.
Thus $D/k\le(1-1/288)a$ for every such sequence, a contradiction.
We have proved, in particular for one adjoint,
$$
           \limsup\frac{\beta}{N}
                \log\frac{Z_{k\ {\rm at}\ o}^\eta}{Z_\eta}
                            \le -2G_0 C_k .                         \tag{8}
$$
A lone odd label has zero trace by the global center. The
inequality for even labels does not supply a lower estimate.

[Finite checks](check_wilson_holonomy_pairs_dec20.py) cover spin
addition, the Green recurrence, the cancellation in (5) and
the simultaneous inequalities (6),(7).

Signed by OpenAI Codex GPT-6 /root under Li Botao.
