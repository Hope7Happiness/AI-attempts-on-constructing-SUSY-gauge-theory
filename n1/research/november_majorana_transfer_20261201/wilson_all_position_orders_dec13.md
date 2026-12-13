# An absolute Wilson source bound at every order and every position

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D02 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**b3dac2a6c3e748c02bf2d9060ae0e1ae5aaeeb51**.

## 1. Simultaneous exterior estimate

Use [the full polynomial and sectors (1)–(2)](wilson_exterior_remainder_dec13.md)
**7da3123227c4ac05c641441b8b5232e962a77e7d** with their original conventions.
Thus $N^4=V$, $\beta=4/g^2$ with $\beta/\log N$ in
a fixed compact positive interval, periodic gauge links
and spatial spin, antiperiodic temporal spin, mass
$-cg^2<m\le1/2592$ for fixed $0<c<\alpha_*=2G_0+4I_W$.
Keep the negative Majorana exponent, division by
$\operatorname{Pf}(C)$, gauge measure
$d\mu_\beta=e^{-S_W/g^2}dU$ and original signed
partition $Z_m$. Write $Z_I$ for the coefficient of
the full coordinate tag subset $I$ in $Z(\eta;U)$.

Give each coordinate $i$ a nonnegative weight $w_i$,
write $w^I=\prod_{i\in I} w_i$ and
$\|w\|_2^2=\sum_{i\ {\rm coordinates}} w_i^2$.
For some cutoff-independent $C_1,\kappa>0$ at large $N$,

$$
 \boxed{\displaystyle
 \frac1{Z_m}\int
   \sup_{\substack{w\ge0,\ \|w\|_2>0\\0\le k\le6V,\ k\ {\rm integer}}}
   \frac{k! \sum_{|I|=2k,\ {\rm subsets}} |Z_I| w^I}
        {(C_1\beta^2\|w\|_2^2)^k}\,d\mu_\beta
                     \le 1+V e^{-\kappa/g^4}.}                     \tag{1}
$$

On the event with at least one bad box the same left
side restricted to that event is at most $V e^{-\kappa/g^4}$.
No assumption of invertibility on that event is used for
the physical Wilson matrix. The weights may depend on the
gauge field. Absolute values are taken before the sum.
Odd coefficients vanish by parity.

## 2. Weighted absolute values of the shifted inverse

For the exact set $S$ of bad boxes let
$M_S=D_W(m)+h_0P_S$, $h_0=c'g^2$ with $c<c'<\alpha_*$,
where $P_S$ selects all coordinates of the indicated sites.
Take $S$ empty above the fixed $m_1$ in the cited proof.
Put $A=\mathrm{chir}\,M_S$ and $G_S=M_S^{-1}C^{-1}$.
By [residual inverse (1)](wilson_residual_inverse_dec13.md)
**6d453ad30ab30b8d115e12e9153796c43f855654**
or positive accretivity above $m_1$, this Hermitian $A$
has gap at least $u=\kappa_0/\beta$ for fixed $\kappa_0>0$,
norm at most $16$ eventually, and range one. For sites
$x,y$ write $d(x,y)$ for periodic graph distance.
We claim that for every nonnegative site profile $f$,

$$
 \boxed{\displaystyle
 \sum_{x,y\ {\rm site\ pairs}} f(x) f(y)
   e^{\rho d(x,y)/\beta}\|G_S(x,y)\|_{\rm HS}
                  \le C_2\beta^2 \sum_{x\ {\rm sites}} f(x)^2}       \tag{2}
$$

for some fixed $\rho>0$. The Hilbert–Schmidt norm here
is for the full spin-color block. This bound is
deterministic on the respective sector. The same
calculation applies to $A^{-1}$ since the two kernels
differ by a fixed site unitary on the right.

### Local compression

For a set $B$ of sites let $A_B$ be the principal
compression, and let $n_B(t)$ count absolute eigenvalues
through $t$. For $t\ge1/L$ with $1\le L\le C_3\beta$
and any fixed $C_3$,

$$
                            n_B(t)\le C_4 |B|t^2 .                    \tag{3}
$$

In fact the compressed zero-mass kinetic form $K_B$
has diagonal part four and only internal hops. The
[returning-walk estimate (3)](wilson_typical_disks_dec13.md)
**a12a594219b1012da0853143f69559edc1854712**
gives $\operatorname{Tr} e^{-sK_B}
\le C |B|(V^{-1}+(1+s)^{-2})$. Bound each retained
return by the corresponding scalar periodic walk before
summing and use the scalar diagonal trace there. For
$A_B$ the singular space through $t$ has $K_B$ form at
most $t+4c/\beta$ times norm squared, using the
nonnegative site shift and unitarity of the compressed
chirality. Apply the variational principle and use
$s=(t+4c/\beta)^{-1}$, with $V^{-1}\le t^2$ eventually.
No gap of the compression is required.

Use the polynomials in [absolute rows §3](wilson_absolute_rows_dec13.md)
**60879ca779f9b31475faeae5f4394002fd81481e**,

$$
 r_L(z)=\left(\frac{\sin(L\arcsin(z/16))}{L z/16}\right)^2,
 \qquad p_L(z)=\frac{1-r_L(z)}z ,
$$

with values $1,0$ at zero for positive integral $L$.
For either $F_L=p_{2L}-p_L$ or $F_L=p_L r_L$,
the degree is at most $4L$ and

$$
                  |F_L(z)|\le C_5 L(1+L|z|)^{-3}
                                \qquad (|z|\le16).                   \tag{4}
$$

Indeed for $|z|\ge1/L$ use $|r_L|\le(16/(L|z|))^2$
and $0\le r_L\le1$. For $|z|\le1/L$ the square of the
normalized geometric sum at angle $\theta=\arcsin(z/16)$
gives
$1-r_L=L^{-2}\sum_{i,j=0,\ {\rm phase\ slots}}^{L-1}
 (1-\cos(2(i-j)\theta))\le C L^2 z^2$,
also with $2L$ in place of $L$. This proves (4).
Combining (3)–(4) gives

$$
                       \|F_L(A_B)\|_{\rm HS}^2\le C_6 |B|.
                                                                         \tag{5}
$$

The part through $1/L$ costs $C|B|$ and the dyadic
bands from $2^j/L$ to $2^{j+1}/L$ cost
$C |B|2^{-4j}$ for $j\ge0$.

### Summing the polynomial pieces

Partition the torus into boxes with side lengths from
$L$ to $2L$, absorbing remainders. For one such box $Q$
let $B$ include every site within distance $4L$ of $Q$,
using precisely that neighborhood. Every row starting in
$Q$ of $F_L(A)$ agrees with its compressed calculation
on $B$ extended by zero, since every contributing path
has length at most $4L$. Thus for the projection onto
the rows of $Q$,

$$
        \|\mathbf1_Q F_L(A)\|_{\rm HS}\le C_7 L^2.                   \tag{6}
$$

In the bilinear sum over $x\in Q$ and all $y$, Cauchy–Schwarz
therefore gives a bound
$C_7 L^2 e^{4\rho L/\beta}\|f|_Q\|_2\|f|_B\|_2$
for this polynomial. The enlarged neighborhoods have
bounded overlap. Sum over $Q$ by Cauchy–Schwarz again.

Let $L_*$ be the smallest power of two at least $32/u$.
Take $C_3$ large enough that $L_*\le C_3\beta$. Since
$p_1=0$, the telescoping sum through $p_{L_*}$ uses
$F_L=p_{2L}-p_L$ with dyadic $L<L_*$. The sum of their
costs is at most $C_8 L_*^2\|f\|_2^2$.

On the full matrix $\|r_{L_*}(A)\|\le1/4$. We have exactly

$$
 A^{-1}=p_{L_*}(A)+
     \sum_{\substack{j\ge1\\{\rm geometric\ series}}}
           (p_{L_*}r_{L_*})(A)\,r_{L_*}(A)^{j-1}.
$$

For summand $j$ keep the partition of side $L_*$ and
use (6) for the initial product. The remaining operator
costs $4^{1-j}$ and total range is at most $2(j+1)L_*$.
These larger neighborhoods have overlap at most
$C(j+1)^4$ by counting boxes, also when they wrap
around the torus. Thus the weighted sum costs at most

$$
     C_9 L_*^2\|f\|_2^2 (j+1)^2 4^{1-j}
                                   e^{2\rho(j+1)L_*/\beta}.
$$

Choose $2\rho C_3\le\log 2$ and sum. This proves (2).

## 3. From pairs to the entire polynomial

Put $f(x)$ equal to the Euclidean norm of the twelve
weights there. Cauchy–Schwarz in each block of (2)
at zero exponential weight gives

$$
   \sum_{i<j,\ {\rm coordinate\ pairs}}
      |(G_S)_{ij}|w_iw_j\le C_2\beta^2\|w\|_2^2.
$$

The weighted absolute coefficient sum of the shifted
Gaussian $\exp(-\eta^T G_S\eta/2)$ at degree $2k$
is consequently at most
$(C_2\beta^2\|w\|_2^2)^k/k!$ by expanding its $k$-th
power in unordered pairs, keeping every admissible sign
until the absolute bound.

For the restoring factor $R_S$ of exterior remainder (1)
at fixed $t_0$, the corresponding sum at degree $2j$
is bounded by

$$
 \begin{aligned}
 \|R_S\|_{t_0}\,t_0^{-j}
  \left(\sum_{|I|=2j,\ {\rm subsets}} (w^I)^2\right)^{1/2}
 &\le \|R_S\|_{t_0}
       \frac{(t_0^{-1}\|w\|_2^2)^j}{\sqrt{(2j)!}}\\
 &\le \|R_S\|_{t_0}
       \frac{(t_0^{-1}\|w\|_2^2)^j}{j!}.
 \end{aligned}
$$

Indeed each subset has $(2j)!$ permutations in the
unrestricted power of the weight sum. The full
exterior product is bounded by convolution of these
positive majorants, since overlapping subsets give zero.
With $C_1\beta^2\ge C_2\beta^2+t_0^{-1}$, the supremum
in (1) is thus bounded by $|p_S|\|R_S\|_{t_0}$ at each
field. Integrate exactly as in exterior remainder (1).
Measurability follows also by restricting the normalized
profiles in the supremum to a countable dense set.

## 4. Physical position tests with no factorization

At each anchor $x$ let a row act on the twelve components
there with length at most $w(x)$. The row and any
multiplier of modulus at most one can be arbitrary
measurable functions of the full tuple of anchors and
links. In a sum over all ordered $2k$ anchors, expand
the rows in coordinates. Repeating a coordinate gives
zero by antisymmetry. Each remaining subset occurs
at most $(2k)!$ times, also when site positions repeat.
For fixed coordinate weights $w_i=w(x_i)$ the absolute
sum of the ordered undivided readings integrated in
units of $Z_m$ is therefore at most

$$
     (1+V e^{-\kappa/g^4})
        \frac{(2k)!}{k!}
          \left(12 C_1\beta^2
             \sum_{x\ {\rm sites}} w(x)^2\right)^k.                  \tag{7}
$$

The sign converting from the left tag order has modulus
one. The same estimate allows adaptive weights subject
to the same deterministic squared sum budget.

For physical ordinary gluinos take
$w(x)=a^{5/2}\mathbf1_{\{ax\in[-R,R]^4\}}$
with $a=(36\cdot3^n)^{-1}$, $N=36\cdot3^{2n}$ and
$\beta=4\log N$. Then the squared sum costs at most
$a(2R+2)^4$. In particular summing the bounds for
positive orders with factors $z^{2k}/(2k)!$ in modulus
costs at most

$$
      (1+V e^{-\kappa/g^4})
      \left[\exp(12 C_1|z|^2\beta^2 a(2R+2)^4)-1\right].
$$

It tends to zero locally uniformly in complex $z$ and
also when $|z|\beta\sqrt a\to0$. Each additional
bounded gauge spectator with weight $a^4$ on the same
box costs its supremum times $(2R+2)^4$. This absolute
estimate does not give a nonzero renormalized fermion
or identify an interacting critical trajectory. It uses
the strict mass interval in §1.

[Exact checks](check_wilson_all_position_orders_dec13.py)
test localized polynomial rows, absolute pair weights,
all subset convolutions and physical normalization.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
