# Convergence of the centered fine position readings in the holonomy tube

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18
at D01, D02 and E11. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
16 December 2026, UTC. Input main
**9cb19ba623008afe624e87358c7712ce1859dd82**.

## 1. A comparison before summation over positions

Use [the noncommuting tube (1)–(4)](overlap_tube_marks_dec16.md)
**f0f9c9e48a9099aee83dfe73be4a3d8619059643** at
**84d119c56e99b4cd1dd36f763ce656d77cce1364** and
[the centered minor (1)–(3)](overlap_centered_minors_dec15.md)
**33e1a6db69fe86fd13a96d53f4fb04fc8aa2226c**.
Take the massless adjoint half overlap $D$ on
$N=32b$, $b=3^i\ge3$, periodic space and gauge
links, antiperiodic time, smooth collar, positive
Majorana exponent with charge $C$, $\beta/\log N$
in a fixed compact positive interval. Use the original
coordinates $\exp(\mathrm i H_\mu/N)\exp Y_e$,
$|H|\le A$, $\|Y_e\|\le M/N^2$, with $Y_e=0$ at
one marked bond per direction. Use the original
Haar, action and collar $d\mu_\beta(H\mid Y)$ and
the integral $Z_0(Y)$ of the original vacuum $p_0$
on the full marked ball at fixed $Y$.

Fix counts $k_+,k_-$ with $k=k_++k_-$.
Use ordered fine coordinate line lists $I,J$ of
these chiralities with one of three color lines
per position in the original frame. Write $B_U(I,J)$
for their undivided centered coefficient at links $U$,
with factor $\lambda^TCP_i\lambda/2-1$ for line
projection $P_i$. A repeated identical line gives
zero. Let $B_{\rm f}$ be the same coefficient at
identity links, $p(1)$ the free vacuum. Put $x_b=2/(b+1)$.
Use the minimum spanning tree product $w_N$ with
edge weight $w(t)=t^4(1+\log(1/t))^2$ at clipped
physical chord $t$, including $1/N$ at coincidence,
as in [tree moments (1)–(3)](overlap_tree_moments_dec15.md)
**7fd558e7fbb2558c5ee66525e2478a86408f71f9**.
Use one on fewer than two labels. Then

$$
 \boxed{\displaystyle
 \sup_Y\frac{x_b^k}{Z_0(Y)}
 \int\sum_{I,J\ {\rm lists}} w_N
 \left|B_U(I,J)-\frac{p_0(U)}{p(1)}B_{\rm f}(I,J)\right|
      d\mu_\beta(H\mid Y)
       \le \frac{C_{A,M,k}}{\log\log N}.}                            \tag{1}
$$

The estimate holds for all sufficiently large $N$.
It controls arbitrary tests of positions, lines
and links with modulus at most $w_N$ and keeps
the entire polarized contact. The frame on the
free side uses the same coordinate labels. The
sum over all colors at fixed positions removes
the frame choice in each reading.

## 2. Stability of a weighted paired determinant

For an $m$ by $m$ array $T$ of quaternions use
$d(T)=|\det_{\mathbb C}T|^{1/2}$. Let the entries
be $T(i,j)$ evaluated on two lists of $m$ labels,
one plus and one minus. Use product measure, with
the same measure for every label within each list.
For an edge weight $w(i,j)$ in $[0,1]$ and the minimum
product $W$ over spanning trees on all $2m$ labels put

$$
           h(T)^2=\int w(i,j)|T(i,j)|^2\,di\,dj.
$$

The entry norm is the quaternion norm. The notation
$di,dj$ allows counting measure and continuous
positions with a finite color sum. The tree uses
weights also between labels of like chirality.
For $m\ge1$, writing $\|\cdot\|_2$ for the norm in
the full product measure, we have

$$
 \begin{aligned}
 \|\sqrt W d(T)\|_2
     &\le m!\, h(T)^m,\\
 \|\sqrt W (d(T)-d(S))\|_2
     &\le m!\,h(T-S)
           \sum_{\substack{0\le l<m\\{\rm column\ steps}}}
                     h(T)^l h(S)^{m-1-l}.
 \end{aligned}                                                       \tag{2}
$$

Indeed expand each column along single entries by
the norm inequality of [mixed minors (2)](overlap_soft_minors_dec16.md)
**c014c05ed04e5cba4fb18c4f936c62149c9d189c**.
Only permutations of the row slots remain. For
the difference telescope one column at a time.
The reverse triangle inequality bounds each change
by the determinant root with one difference column.
Use the same expansion for it. For each permutation
the matching extends to a tree, so $W$ is bounded
by the product of matching weights. After squaring
each individual product, all its pairs integrate
independently. The triangle inequality gives (2).
Repeated labels may be integrated over the full
product since the final determinants already vanish
on identical rows or columns.

## 3. A difference estimate for the actual inverse

On the inner ball $|H|\le\delta$ of tube marks §3,
write $D_0$ for the free operator, $K=D^{-1}-1$,
$K_0=D_0^{-1}-1$ and $\eta=|H|+1/N$.
Both gaps are at least $c/N$.
Use $H_L$ of [smooth bands (1)–(4)](overlap_smooth_bands_dec16.md)
**20b7ed7acf19129e967b35f7363a7f9819d4df56**
with $L(s)=1+s$, so $H_L(T)$ is $x_b^2$ times the
weighted squared Hilbert–Schmidt sum of site entries.
We claim

$$
     \sqrt{H_L(K)}+\sqrt{H_L(K_0)}\le C,\qquad
     \sqrt{H_L(K-K_0)}\le C\eta .                                    \tag{3}
$$

With chirality $\Gamma$, denote the Hermitian
operators by $A_U=\Gamma D$, $A_0=\Gamma D_0$.
For a dyadic phase and commutator $\partial$ of
smooth bands §2, $m_j=2^j/N$, the estimates there
have the difference version

$$
      \|\partial^a(A_U-A_0)\|\le C(\eta/N)m_j^a,
                         \qquad 0\le a\le3 .
$$

Indeed each Wilson hop differs by at most $C\eta/N$
including at the seam. Each commutation supplies its
phase difference. On the common sign contour apply
the resolvent identity first, obtaining a product
with one Wilson difference. Apply the product rule
through order three as in
[the screened pair (4)](overlap_screened_pair_dec16.md)
**3bbc73f30fe14bd68c73f4147922c7fe9e826f87**.
Every term keeps the small factor.

Choose $0<c_0<\min(c/2,1)$ fixed and use bands
$t=2^q c_0/N<1$ starting at $q=0$. For $F=f,g$
of smooth bands §2, the same Fourier proof gives

$$
 \|\partial^a(F(A_U/t)-F(A_0/t))\|
       \le C_\phi\frac{\eta}{Nt}\left(\frac{m_j}t\right)^a ,
                     \qquad a=0,3.
$$

In detail take the difference of
$\exp(\mathrm i u A_U/t)$ and
$\exp(\mathrm i u A_0/t)$ by integrating the
derivative of their product at time fractions
$s$ and $1-s$. This inserts
$\mathrm i(u/t)(A_U-A_0)$. Of the $a$ further
commutations, those on the insertion use the
previous bound. The others differentiate the
unitaries as in smooth bands. The total number
of insertions is at most $a+1$, so the integral
uses only absolute Fourier moments through four.
Since $t\le1$, the displayed estimate follows.

The band difference, taken for
$t^{-1}g(A/t)\Gamma-f(A/t)$, has rank at most
$C(Nt)^4$ by the two counts of tube marks §2,
using $Nt\ge c_0$. Its third commutator has at
most four times this rank. The operator norm of
the difference is at most $C\eta/(Nt^2)$, with
additional factor $C\min(1,(m_j/t)^3)$ for the
third commutator. Thus the position bound (4)
of smooth bands gives for the band difference
$\Delta B_t$,

$$
    \sqrt{H_L(\Delta B_t)}
          \le C\eta\frac{1+\log^+(Nt)}{(Nt)^2},                     \tag{4}
$$

where $\log^+ z=\max(0,\log z)$. For $Nt\ge1$
this is the bound there with square root of rank
$C(Nt)^2$ and extra operator factor $\eta/(Nt)$.
For $c_0\le Nt<1$ use $w\le1$ and the direct
Hilbert–Schmidt bound. Each separate band has
the same estimate with $\eta/(Nt)$ removed.
The sums converge geometrically with a linear
factor in $q$. Both low parts at $c_0/N$ vanish
by the gap, proving (3).

## 4. The tube integral

If $k=0$ the result is exact. On the inner ball
$B_U$ and $B_{\rm f}$ vanish for unequal counts.
For $k_+=k_-=m\ge1$ use (2) in counting measure
with entries of $T=x_b K_{+-}$ and $S=x_b(K_0)_{+-}$.
The centered minor formula gives

$$
     x_b^k B_U=p_0 d(T)^2,\qquad
     x_b^k B_{\rm f}=p(1)d(S)^2.
$$

The norm $h(T)$ is at most $\sqrt{H_L(K)}$ since
a quaternion has complex squared Hilbert–Schmidt
norm twice its squared norm. The same applies to
the other two norms. By (2), (3) and Cauchy–Schwarz
on the difference of squares, the inner sum in
(1) times $x_b^k$ is at most $C_{A,M,k}\eta p_0$.

On the outer part $|H|>\delta$ use positivity and
the sum of both readings. The full interacting
term there costs $C_{A,M,k,\delta}/\log\log N$ in
vacuum units by tube marks §4. The free term uses
the same outer vacuum estimate and the uniform
bound on its tree sum from (2)–(3). Finally the
inner integral of $\eta p_0$ costs the same rate
by tube marks §4. This proves (1), including
the kernel fields on the outer part.

[Exact diagnostics](check_overlap_tube_positions_dec16.py)
test the entrywise stability inequalities, the
difference commutators and the two band sums.
The conclusion still requires integrating the
entire twelve-dimensional marked ball. It gives
no estimate on the unrestricted complementary
gauge fields.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
