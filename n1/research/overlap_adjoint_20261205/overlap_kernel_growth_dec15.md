# Chiral sector growth and the physical spread of the overlap kernel

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18
at D01, D02 and E11. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
15 December 2026, Los Angeles. Input main
**8609bef29759ff6a5b72832e53b27aed12bca160**.

## 1. A necessary bound on the homogeneous coefficient

Use the original massless adjoint half overlap, gauge collar,
positive Majorana exponent and thermal seam at $N=32\cdot3^j$.
Use [the ordered measure (1) and Fourier tests (2)](overlap_chiral_collision_dec15.md)
**2707f9c1a667840613584bb2a4e78e625a6f18bc** and
[the fixed-field position law (1)–(4)](overlap_chiral_positions_dec15.md)
**c480bc750f47d20342d9b38fca2e3aedcc6e1d87**.
Fix a chirality and $d=2k\ge2$. In the following integrals
over the indicated sector only, there are exactly $4k$
complex zero modes, all of this chirality. With $Z_0$
the massless vacuum integral, $p_{\rm red}$ the product
of square roots of nonzero singular values and $d\mu_\beta$
the gauge weight,

$$
 Z_N(F)=\frac{d!}{Z_0}
    \int_{\rm sector} p_{\rm red}\,
             \mathbb E[F(X_1,\ldots,X_d)\mid U]\,d\mu_\beta .
$$

Here $U$ denotes the links, $X_i$ the ordered physical
positions on the unit torus and $F$ a test on these
positions. For each label pair let $q_{ij}$ be the
squared chord in the Fourier tests, $\delta=\min_{i<j}q_{ij}$,
$\Delta=\{\delta=0\}$, $W_d=\prod_{i<j}q_{ij}$ and
$M=\binom d2$. For $m=0$ read
$\mathbf1_{\Delta^c}\delta^{m/2}$ as the indicator alone.

At every cutoff the following inequalities hold for
integers $m\ge0$ and $r\ge1$,

$$
 \begin{aligned}
 Z_N(\mathbf1_{\Delta^c}\delta^{m/2})
   &\ge\left(\frac78\right)^d\left(\frac4N\right)^m Z_N(1),\\
 Z_N(W_d^r)
   &\ge\left(\frac78\right)^d\left(\frac4N\right)^{2rM} Z_N(1).
 \end{aligned}                                                       \tag{1}
$$

Indeed every distinct grid pair has chord at least
$2\sin(\pi/N)\ge4/N$. Use [distinct sites (1)](overlap_distinct_sites_dec15.md)
**b32234ecea10049d93de219db08070f7c940e07b**
at **93da907258df042776b5be09364ccbf1cde8d337**.
The bounds already hold with the corresponding
conditional expectations at each contributing field.

Let $\mu_N$ be $Z_N$ or any specified positive multiple
of it. If $|\mu_N(F)|\le C\|F\|_{C^m}$ for all smooth
tests supported off $\Delta$ uniformly in $N$, then
[the exact order criterion (1)](overlap_contact_order_dec15.md)
**3bd3d50b539c55505c5c7c193ddf363a65a65d8a**
at **8559b8b6f4a404d19de8111c8db56e0be763ace9**
and (1) give

$$
        \mu_N(1)\le(8/7)^d(N/4)^m
                  \sup_n\mu_n(\mathbf1_{\Delta^c}\delta^{m/2})
                  \le C_{d,m} C N^m .                               \tag{2}
$$

Even an arbitrarily large subtraction on $\Delta$ cannot
evade (2). For general positive measures one could add an
arbitrary atom on $\Delta$ without changing the hypothesis.
Here the full unaltered coefficient, including its
coincidences, obeys the bound.

## 2. A scale from covariant variation

Use the [original low-mode forms (2)–(3) and heat bound](plaquette_low_mode_count.md)
**eabdc56e95619b72c8ac73711bea90fe9a2a365f**.
The covariant difference $L$ is the sum over the four
axes of $1-(T_i+T_i^*)/2$, with $T_i$ the unitary shifts
including the seam. Take a paired isometry $E$ onto the
entire sector kernel, $\tau=\operatorname{Tr}_{\mathbb C}/2$
on it and $H_f=E^* f E$ for site multiplication by $f$.
Use the following integer number of cells per axis,

$$
 \begin{aligned}
 L_{\rm cell}
   &=\min\!\left(N,\left\lceil
        \sqrt{32(d+N^2\tau(E^*L E))}\right\rceil\right),\\
 0\le\tau(E^*L E)&\le\tau H_W .
 \end{aligned}                                                       \tag{3}
$$

Here $W$ is the low-mode potential, thirty times the
largest adjoint face chord among faces with a vertex
within graph distance four of the site. It is distinct
from the position weight $W_d$. The second line is
the low-mode form applied to the kernel. In particular
the first line may also use this larger trace.

Partition the torus into half-open equal cubes of side
$1/L_{\rm cell}$ with **any common translated origin**.
For every such cube $A$ we claim

$$
                         \tau H_{\mathbf1_A}\le1 .                  \tag{4}
$$

For $L_{\rm cell}=N$ every cube contains precisely one
grid site. Apply [the one-site estimate (2)](overlap_site_occupation_dec15.md)
**43475010d3e27577eb832d650250ca49ed5f954b**.
Otherwise put $B=L+N^{-2}1$. For $v>0$ the heat bound
in operator norm on one site is
$\|e^{-vB}(x,x)\|\le16 v^{-2}$. Indeed the same path
bound as for the trace uses norm one for each unitary
path and removes the spin-color trace factor twelve.
Positivity of the block matrix and Cauchy–Schwarz
give the same norm bound on every block. With $|A|$
the number of grid sites, contraction and the row and
column sums give

$$
 \|\mathbf1_A B^{-1}\mathbf1_A\|
    \le\int_0^\infty\min(1,16|A|v^{-2})\,dv=8\sqrt{|A|}.
$$

For a column $z$ of $E$, apply
$\|\mathbf1_A B^{-1/2}\|^2=\|\mathbf1_A B^{-1}\mathbf1_A\|$
to $B^{1/2}z$. Sum over the complex columns and divide
by two. Since $|A|\le(2N/L_{\rm cell})^4$,

$$
 \tau H_{\mathbf1_A}
 \le 8\sqrt{|A|}\big(\tau(E^*L E)+d/N^2\big)
 \le 32\frac{N^2\tau(E^*L E)+d}{L_{\rm cell}^2}\le1 .
$$

This proves (4).

## 3. A lower bound at positive separation

For any translation of the partition, (4) and distinct
cells (2) in the cited sites proof give probability
at least $e^{-d}$ of occupying $d$ different cells.
Now average the origin uniformly over one cell,
independently of the sampled positions at this $U$.
For any given tuple choose the first pair attaining
$\delta$ in lexicographic order. Let $h$ be its shortest
coordinate displacement. The chance over the origin
that this pair lies in different cells is at most

$$
 L_{\rm cell}\sum_{\ell\ {\rm axes}}|h_\ell|
    \le2L_{\rm cell}|h|\le \tfrac12L_{\rm cell}\sqrt\delta .
$$

The first bound counts grid boundaries on the short
arcs, the second uses four dimensions, the third uses
$2|\sin(\pi h_\ell)|\ge4|h_\ell|$.
All cells being distinct requires this particular pair
to be separated. On $\sqrt\delta\le e^{-d}/L_{\rm cell}$
the last probability is at most $e^{-d}/2$. Integrating
first over positions and then over the translated
partition, or in the reverse order, gives

$$
 \boxed{\displaystyle
       \Pr(\sqrt\delta>e^{-d}/L_{\rm cell}\mid U)\ge e^{-d}/2 .}       \tag{5}
$$

In particular for the **original vacuum units**,

$$
 Z_N(\mathbf1_{\Delta^c}\delta^{m/2})
 \ge\frac{e^{-d(m+1)}}2\,\frac{d!}{Z_0}
        \int_{\rm sector} L_{\rm cell}^{-m}p_{\rm red}\,d\mu_\beta .  \tag{6}
$$

This tests a physical radius whenever the covariant
variation in (3) is bounded in physical units.
For example, a uniform bound on the separated tests
alone, one test at a time, bounds the sector integral
in vacuum units on $N^2\tau(E^*LE)\le K$ for every fixed
$K$. Use a fixed smooth test vanishing near the diagonals
and equal to one at shortest chord at least
$e^{-d}/\lceil\sqrt{32(d+K)}\rceil$ in (5).
No assumption on the rest of the sector is needed.

## 4. What the relative Fourier limit would force

As in the cited Fourier tests, choose disjointly
supported smooth nonnegative profiles $f,g$, each positive
on a nonempty open set. With unit torus volume in the
integrals let $A_N=Z_N(f\otimes g)/[(\int f)(\int g)]$
at order two. This is eventually positive by
[point pressure (1)](overlap_chiral_points_dec15.md)
**5c2c9c5bc4d9799a94ebcc4a0486613244929993**
in its stated regime, $\beta/\log N$ in a compact
positive interval. Here use $\mu_N=Z_N/A_N^k$ at order
$d=2k$ and fix $m=2rM$. The zero-frequency bound
$\sup_N\mu_N(W_d^r)<\infty$ on the eventual sequence
already gives (2).

Suppose in addition that the relative Fourier tests (6)
of the cited criterion hold at every fixed frequency.
Then $W_d^r\,d\mu_N$ converges weakly to $W_d^r\,dX$
for product unit Haar volume $dX$. We obtain

$$
 \begin{aligned}
 \lim_{R\to\infty}\limsup_{N\to\infty}
 \frac{d!}{Z_0 A_N^k}
 \int_{\substack{\rm sector\\ L_{\rm cell}>R}}
         L_{\rm cell}^{-m}p_{\rm red}\,d\mu_\beta &=0,\\
 \lim_{N\to\infty}\frac{Z_N(1)}{A_N^k N^m}&=0 .
 \end{aligned}                                                       \tag{7}
$$

Indeed on the event in (5), for $L_{\rm cell}>R\ge1$,

$$
 L_{\rm cell}^{-m}\le e^{dm} W_d^r
                 \min(1,(R\sqrt\delta)^{-m}) .
$$

Use $W_d^r\ge\delta^{m/2}$ and compare separately
at $R\sqrt\delta\le1$ and $R\sqrt\delta>1$. By (5)
the integral in the first line of (7) including its
prefactor is at most

$$
        2e^{d(m+1)}
         \mu_N\!\left(W_d^r\min(1,(R\sqrt\delta)^{-m})\right).
$$

The multiplier after $W_d^r$ is continuous with value
one on $\Delta$. First send $N$ to infinity by weak
convergence, then $R$ to infinity by dominated convergence.
For the second line use $N^{-m}\le L_{\rm cell}^{-m}$
on the same tail. For $L_{\rm cell}\le R$ the total
relative sector mass is bounded for fixed $R$ by (6)
and $\delta^{m/2}\le W_d^r$.
This proves (7). The argument works in the original
vacuum units as well if those weighted measures converge
to a finite measure charging no diagonal.

The odd centered coefficients are identically zero.
The bounds retain all contacts at even orders. Neither
the covariant variation of the contributing kernels
in physical units nor the relative Fourier limits are
controlled here on the full interacting sequence.

[Exact diagnostics](check_overlap_kernel_growth_dec15.py)
test the heat split, translated partitions, physical
scales and tail inequality.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
