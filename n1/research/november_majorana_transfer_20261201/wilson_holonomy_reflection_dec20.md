# Suppression of isolated Wilson charges with just one antiperiodic spatial direction

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5, D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**2723903ba33b75e43ae681bba77096e6dc7b3405**.

## 1. Choice of divisor

Use [the spin comparison (1),(2)](wilson_holonomy_spin_dec20.md)
at **a666b76950950f21768562de15d3febbe8475189**.
Keep $N^4$, periodic links and antiperiodic gluino time, any
spatial spin signs $\eta$, the negative Majorana exponent,
charge divisor, $h=1/\beta=g^2/4$, $\beta/\log N$ in a compact
positive interval and real $m\in J\Subset(-1,\infty)$.
Use $\eta^+$ for the same signs with just one chosen spatial
direction made antiperiodic, allowing $\eta^+=\eta$.
Write $Z_l^\eta$ for $Z_l^{\rm stat}$ at these signs, so
$Z_0^\eta=Z_\eta$. The labels are doubled spins, with
$|l|=\sum_{x\ {\rm sites}}l_x$ and dimension
$d_l=\prod_{x\ {\rm sites}}(l_x+1)$.

For some $c>0$, uniformly on all sufficiently large integer sides,
$$
 \boxed{\begin{aligned}
          Z_l^\eta&\le Z_{\eta^+}\exp(-4cNh|l|),\\
 \sum_{l\ne0\ {\rm lists}}d_l e^{cNh|l|} Z_l^\eta
                &\le e^{-cNh} Z_{\eta^+}.
 \end{aligned}}                                                      \tag{1}
$$
Use any already antiperiodic spatial axis to keep the input
divisor. For periodic space the right sides use one more
antiperiodic axis, so on a cube this is $Z_2$, with time included
in the subscript count. The earlier
[character bound (2)](wilson_twist_charge_dec20.md) used $Z_4$.
The argument below covers isolated fundamental pairs as well as
one isolated adjoint. No replacement of the signed integrand by
its absolute value is made.

## 2. Reflecting a list

In the original integral, $Z_l^\eta$ inserts the product of characters
of the temporal holonomies by [the character expansion (1)](wilson_twist_charge_dec20.md).
Use the chosen spatial axis as transfer direction by the proper
rotation and full canonical normalization of
[signed pressure §3](wilson_signed_pressure_dec12.md). In this
transfer a whole temporal winding lies in a single slice. Reversing
its direction preserves its real $SU(2)$ character. Write $C_j$
for multiplication by the product in slice $j$. It is bounded,
self-adjoint and invariant under all slice gauge transformations.
Use the spatially centered positive transfer $T$ on the projected
space of this axis. By [coherent gluing §3](wilson_random_reflections_dec12.md)
at **ce08a3bb55da57838fadb77aa0df11cd6af9d122**,
$$
       Z_l^\eta=\operatorname{Tr}\left(
          U\prod_{j\ {\rm cyclic\ slices}} C_j T\right),
       \qquad \operatorname{Tr}T^N=Z_{\eta^+}.
$$
Here $U$ is identity for the antiperiodic transfer sign and
fermion parity for the periodic sign, commuting with every factor.
All scalar multiplications commute through the half slice weight.
Nonnegativity of the trace on the left follows in the original
time transfer from the multiplicity formula.

Choose a gap. Reflect about it. For even $N=2q$ there is a
second gap opposite and for odd $N=2q+1$ the opposite slice
is fixed. Name the intervening lists on the two sides $A,B$.
On either side enumerate the $q$ slices from the opposite cut
toward the chosen gap. Write $A^*,B^*$ for the full lists obtained
by keeping that side and filling its mirror, leaving the fixed
slice empty. Let $d_{\rm fix}$ be the product of dimensions on
the original fixed slice, one when absent. Then
$$
                 (Z_l^\eta)^2\le
                 d_{\rm fix}^2 Z_{A^*}^{\eta^+} Z_{B^*}^{\eta^+}.   \tag{2}
$$
Indeed for the first side take
$$
         X=T^\alpha C_1 T C_2 T\cdots T C_q T^{1/2},
 \qquad
 \alpha=\begin{cases}1/2&N=2q,\\1&N=2q+1.\end{cases}
$$
Define $Y$ from the other side in the same order toward the gap.
The original trace is $\operatorname{Tr}(U C_{\rm fix} X Y^\dagger)$
with $C_{\rm fix}=1$ when absent. The squared Hilbert–Schmidt norms
of $X,Y$ are the two reflected traces since $2\alpha$ gives one
gap or two gaps with an empty central slice. Use Cauchy–Schwarz
with $\|C_{\rm fix}\|\le d_{\rm fix}$. In particular no square
root of a character is taken.

A second consequence needed for scalar tests is
$$
        |Z_l^{\eta^+}-Z_l^\eta|
                      \le d_l (Z_{\eta^+}-Z_\eta).                  \tag{3}
$$
In the periodic case the difference inserts twice the odd parity
projector. Apply Schatten Hölder on that subspace with $N$ powers
of $T$ and all the $C_j$ in operator norm. Twice its thermal trace
is $Z_{\eta^+}-Z_\eta$. This also proves (3) when the difference
vanishes.

## 3. A maximum including the sites created by reflection

First use $\eta=\eta^+$. Write $n(l)$ for the number of occupied
sites, $b(l)$ for the number counted in spin comparison (1).
Use the potential and ratios of [static sectors (6),(7)](wilson_static_sectors_dec20.md)
at $p=1$,
$$
 q_j=1+jh/216,\qquad
 \Phi_1(l)=\sum_{x\ {\rm sites}}
       \sum_{\substack{12\le j\le l_x\\{\rm doubled\ spins}}}\log q_j .
$$
For a small fixed $\delta>0$ maximize
$$
       Z_l^{\eta^+}
        \exp\{Nh\delta[n(l)+b(l)]+N\Phi_1(l)/8\}.                  \tag{4}
$$
A positive maximum exists by static sectors (7), since both counts
are bounded at fixed cutoff. If the largest label $k$ is at least
12, some change on a bond touching it increases the trace by at
least $q_k^N/2$ by static sectors (6). It decreases the potential
by at most $2\log q_k$. The two counts together drop by at most
$2+14$. Since $\log q_k\ge h/36$ for large $\beta$, this contradicts
maximality when $16\delta<1/48$. If the largest label is at most
11 and $b(l)>0$, use spin comparison (1). The potential starts at
zero, and the two counts together can drop by at most
$2(2L+3)^3$. Impose also $2\delta(2L+3)^3<\gamma$.
Thus any maximizer has only isolated labels one.

For such a maximizer let $n_j$ be the number of occupied sites on
slice $j$. At any chosen gap between $j$ and $j+1$, let $f$ be the
number on the opposite fixed slice, zero for even $N$. We have
$$
 \begin{aligned}
 n(A^*)+n(B^*)&=2[n(l)-f],\qquad d_{\rm fix}=2^f,\\
 b(A^*)+b(B^*)&\ge 2(n_j+n_{j+1}).
 \end{aligned}
$$
Each site on either side next to the gap has an occupied mirror
neighbor in its own reflected list. Apply maximality of (4) to
both reflected lists and insert the two estimates into (2).
After canceling the positive original trace this gives
$$
           \delta Nh(n_j+n_{j+1})\le f(\log2+\delta Nh).
$$
On summing over gaps the left side is $2\delta Nh\,n(l)$.
The right side is at most $(\log2+\delta Nh)n(l)$, since on an
odd side every slice is fixed exactly once. Hence $n(l)=0$
eventually. This is the step excluding arbitrarily separated
fundamentals. No control on the distance between them was used.

The maximum in (4) is therefore $Z_{\eta^+}$. For each positive
label $k$, its exponent divided by $Nh$ contains at least
$\delta+(k-11)_+/288$, which dominates
$c_0 k$ for $c_0=\min(\delta/11,1/288)$. This proves the first
inequality of (1) with $c_0$ in place of $4c$ for the chosen
antiperiodic sign.

## 4. The input sign and the full sum

Use (2) now for arbitrary $\eta$. For odd $N$ choose a gap with
fixed slice of total doubled spin at most $|l|/N$, by averaging.
For even $N$ this fixed total is zero. Thus
$$
 \log d_{\rm fix}\le |l|/N,\qquad
         |A^*|+|B^*|\ge 2(1-1/N)|l|.
$$
This gives (1) on decreasing $4c$ to $c_0/2$.
The case $l=0$ is also immediate from (3) or the parity trace.
Finally
$$
 \frac1{Z_{\eta^+}}\sum_{l\ne0\ {\rm lists}}
                d_l e^{cNh|l|} Z_l^\eta
 \le
 \left(1+\sum_{k\ge1\ {\rm doubled\ spins}}
                          (k+1)e^{-3cNh k}\right)^{N^3}-1
 \le e^{-cNh}
$$
for all sufficiently large $N$, since $\log N=o(Nh)$.
By the same character expansion the error from fixing all
temporal holonomies instead of integrating them is at most
$e^{-cNh} Z_{\eta^+}$ uniformly in the array. For the physical
$Z_1$ this bound alone still costs $Z_2/Z_1$ in relative units.

[Exact checks](check_wilson_holonomy_reflection_dec20.py) cover both
cut parities, the maximum argument, real signed slice products,
parity projection and dimension factors.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
