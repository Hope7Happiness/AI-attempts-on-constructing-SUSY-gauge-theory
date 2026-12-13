# Consecutive ordered mass marks for the physical overlap coefficients

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, derivation
and diagnostics. 12 December 2026, Los Angeles.
Input main **8df77dd2545b8dd2a37a0cc63685adc439a09f75**.

## 1. An estimate in the original massless vacuum units

Keep the [full thermal overlap and mass marks (1)–(9)](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905**, including the
positive Berezin exponent, original gauge collar, transport
paths and spin seam. For $N=32\cdot3^i$, $V=N^4$, take
$\beta/\log N$ in a fixed compact positive interval and
any ternary width $b$ from one to $N/32$. Set $n=N/b$.
There are $3V$ fine quartets. Order their squared singular
values of $D$ as $v_1\le\cdots\le v_{3V}$. There are
$l=3n^4$ terminal quartets, since the original coisometry
$Q_b$ has $r=12n^4$ rows.

Use $p_0=\prod_{i\ {\rm quartets}}v_i$ and the original
vacuum $Z_0=\int p_0\,d\mu_\beta$, with $d\mu_\beta$
including the full gauge weight. For $1\le j\le l$ and
$1\le i\le3V-j+1$ let

$$
 R_{i,j}=
   \prod_{\substack{i\le k<i+j\\{\rm ordered\ quartets}}}(1-v_k)
   \prod_{\substack{k<i\ {\rm or}\ k\ge i+j\\{\rm remaining\ quartets}}}v_k .
$$

These are the terms marking $j$ **consecutive** positions
in the unrestricted mass coefficient $p_{2j}$.
They decrease weakly in $i$ by
$(1-v_i)v_{i+j}\ge v_i(1-v_{i+j})$.
Each is defined without division. In particular if
$v_1=0$, all but $R_{1,j}$ vanish.

Put
$\delta=\min(1,n^4\beta^{-1/220}(\log\beta)^4)$ and
$K=\lceil1/\delta\rceil$. For large $N$, $K\le3V-l+1$.
For $p_{2j}^{Q_b}=[x^{2j}]p(x Q_b^TQ_b)$ we prove

$$
 \boxed{\displaystyle
   \frac{\int p_{2j}^{Q_b}\,d\mu_\beta}{Z_0}
   \le C\binom lj\,\frac{\delta}{Z_0}
       \sum_{\substack{1\le i\le K\\{\rm starting\ positions}}}
                              \int R_{i,j}\,d\mu_\beta .}            \tag{1}
$$

There is a stronger bound with no binomial factor.
For a starting position $1\le i\le3V-l+1$ write

$$
 F_i(t)=
  \prod_{\substack{i\le k<i+l\\{\rm ordered\ quartets}}}
                        (v_k+t(1-v_k))
  \prod_{\substack{k<i\ {\rm or}\ k\ge i+l\\{\rm remaining\ quartets}}}v_k .
$$

Use $[t^j]$ for coefficient extraction. In (1) one can
replace $\binom lj R_{i,j}$ by $[t^j]F_i(t)$, simultaneously
for all $j$. In particular for every $t\ge0$,

$$
 \boxed{\displaystyle
 \frac1{Z_0}\int\left[p(\sqrt t\, Q_b^TQ_b)-p_0\right]d\mu_\beta
 \le \frac{C\delta}{Z_0}
       \sum_{\substack{1\le i\le K\\{\rm starting\ positions}}}
               \int (F_i(t)-p_0)\,d\mu_\beta .}                     \tag{1a}
$$

The range of $K$ also satisfies $K\le3V-l+1$, since
$K>1$ requires $l\le3\beta^{1/220}$.
At $t=x_b^2$ the left side is the physical top in
units $[(1+b^{-1})/2]^{r/2} Z_0$ minus one.
The variable $t$ here is the squared centered strength.

Here and below $C$ is independent of $j,b,N$. The bound also
applies to the absolute value of the integral with any
fine gauge spectator of modulus at most one.
For the physical terminal top multiply term $j$ by
$x_b^{2j}$ at $x_b=2/(b+1)$, add the exact constant one,
then multiply by $[(1+b^{-1})/2]^{r/2}$ as in
[the terminal polynomial (1)–(3)](terminal_quadratic_response.md)
**9fc9350c7efc6f221c0be465f6d83882d2768f81**.

We first prove a deterministic statement. At fixed links
take any finite probability mixture of the real
spin-independent coisometries $Q$ with this row count.
Denote the mixture by angle brackets, and let $a$ be
the operator norm of $\langle Q^TQ\rangle$. For every
$1\le j\le l$ there are weights $u_i$ such that

$$
 \begin{aligned}
 &0\le u_i\le a,\qquad
     \sum_{\substack{1\le i\le3V-j+1\\{\rm starting\ positions}}}u_i
                     \le1,\\
 &0\le \langle p_{2j}^Q\rangle
     \le\binom lj
       \sum_{\substack{1\le i\le3V-j+1\\{\rm starting\ positions}}}
                                    u_i R_{i,j}.                    \tag{2}
 \end{aligned}
$$

In fact the weights can be taken zero past $3V-l+1$,
with the same replacement by $[t^j]F_i(t)$ as in (1a).

No replacement of the gauge field or of an actual source
row by this mixture is assumed.

## 2. Compression on invertible fields

First take $D$ invertible. Put $K_D=D^{-1}-1$.
The original circle relation gives $K_D^\dagger=-K_D$.
It anticommutes with chirality and commutes with
$v\mapsto\mathrm{spinJ}\,\overline v$, an antiunitary
whose square is minus one. Write $T$ for its block from
negative to positive chirality. The squared singular
values of $T$ are $w_i=(1-v_i)/v_i$, twice per quartet.
In fact $K_D^\dagger K_D=(D^\dagger D)^{-1}-1$ and each
positive singular subspace of $T$ is paired by the
antiunitary. The rank equality between the two chiral
blocks and equality of their full dimensions give the
same count for the zero singular values. Choose one
orthogonal splitting into these pairs, with negative
chiral projections $\Pi_i$. Use the same splitting
for every $Q$ in the mixture.

Write $Q_\pm$ for the two chiral restrictions of $Q$.
The actual compressed block $T_Q=Q_+T Q_-^T$ satisfies

$$
 0\le T_Q^\dagger T_Q
  \le Q_- T^\dagger T Q_-^T
    =\sum_{i\ {\rm quartets}}w_i Q_-\Pi_i Q_-^T .                   \tag{3}
$$

The two sides commute with the output antiunitary.
For a positive semidefinite matrix commuting with this
antiunitary, each eigenvalue has even complex multiplicity.
The terminal residue formula (2) in the cited terminal
polynomial, or the two chiral blocks of $1+xQK_DQ^T$,
gives

$$
             p(xQ^TQ)=p_0\det(1+x^2 T_Q^\dagger T_Q)^{1/2}.
$$

The positive square root takes one factor per pair.
By the min–max principle (3) increases every ordered
eigenvalue. Thus the square root after replacement by
the right side of (3) is an upper bound **coefficient
by coefficient**, since the factors have nonnegative
coefficients.

For nonnegative real $z_i$ consider

$$
 F(z)=\det\left(\sum_{i\ {\rm quartets}}
                        z_i Q_-\Pi_i Q_-^T\right)^{1/2}.
$$

This is a multiaffine polynomial of degree $l$.
For strictly positive variables all matrices inside
the determinant are positive definite. Incrementing
one variable changes the matrix by a multiple of a
positive operator of rank at most two. Conjugate by
the inverse square root at the starting point. The
increment still commutes with the antiunitary and has
at most one nonzero eigenvalue pair. The square root
of the determinant ratio is thus affine in the increment
throughout the positive interval. Separate affinity,
by interpolation successively in each variable, gives
a polynomial. Scaling all variables fixes the degree.
Continuity includes zero arguments.

For a set $S$ of $l$ fine pair labels let $\pi_Q(S)$
be $F$ on its indicator. By homogeneity and multiaffinity
this is the coefficient of its monomial. Hence

$$
 \pi_Q(S)\ge0,\qquad
 \sum_{|S|=l\ {\rm pair\ subsets}}\pi_Q(S)=F(1)=1,\qquad
 \sum_{\substack{|S|=l,\ i\in S\\{\rm pair\ subsets}}}\pi_Q(S)
  =\partial_i F(1)=\tfrac12\operatorname{Tr}(\Pi_i Q_-^TQ_-).
                                                                         \tag{4}
$$

Here $F(1)=1$ follows from coisometry. The derivative
is the ordinary determinant derivative at the identity.

At $z_i=1+x^2 w_i$, expanding $F$ in (4) bounds
$p_{2j}^Q/p_0$ by the mean, under $\pi_Q$, of the sum
of the products of $j$ distinct $w$'s in $S$. If
$i=\min S$ every such product is at most
$w_i\cdots w_{i+j-1}$. There are $\binom lj$ terms.
After multiplying by $p_0$ the product becomes $R_{i,j}$.
More precisely the $k$th member of $S$ is at least
$i+k-1$. Replacing every member by that lower limit
only increases the sum of the products. Multiplication
by $p_0$ now gives $[t^j]F_i(t)$.
Take $u_i$ to be the mixture probability of $\min S=i$.
By (4) it is at most
$\frac12\operatorname{Tr}(\Pi_i\langle Q_-^TQ_-\rangle)\le a$
since $\Pi_i$ has rank two. This proves (2) on invertible
fields, independently of the splitting of any degeneracy.

## 3. All exact kernels

Let $\dim\ker D=4z>0$, including either sign of the index
and possible additional zero modes. If $j<z$ or $Q$ fails
to be injective on the kernel the coefficient is zero.
This is the kernel residue in the terminal formula.
For $j\ge z$ use an isometry $U$ onto the kernel and
write $H=Q\ker D$. The leading factor from its detection is

$$
      \det(U^\dagger Q^TQ U)^{1/2}
       \le\left(\frac{\operatorname{Tr}(U^\dagger Q^TQ U)}
                       {4z}\right)^{2z}
       \le\frac{\operatorname{Tr}(U^\dagger Q^TQ U)}{4z}.             \tag{5}
$$

These inequalities use the arithmetic-geometric mean
and $Q^TQ\le1$. The nonzero eigenvalues agree with
those of $QUU^\dagger Q^T$ on $H$.

The remaining factor after $x^{2z}$ and the spectator
product $\prod_{i>z\ {\rm quartets}}v_i$ is obtained
from $Q[D^+-(1-UU^\dagger)]Q^T$ on $H^\perp$,
where $D^+$ is the inverse on the positive singular
space and zero on the kernel. Its singular values occur
in quartets, including zeros by the dimension $4(l-z)$.
Indeed nonzero imaginary eigenvalues are paired by
chirality and doubled by the antiunitary composed with
chirality. The fine operator being compressed has
ordered positive singular values $\sqrt{w_i}$,
$i>z$ with $v_i<1$, four times each. By the singular
value min–max bound for contractions, the product of
any $j-z$ squared terminal frequencies counted once
per quartet is at most the product of $w_{z+1},\ldots,w_j$.
There are at most $\binom{l-z}{j-z}$ choices. This
argument does not require equal chiral kernel dimensions.

Multiplying the largest product by the spectator product
gives $R_{1,j}$. For the stronger version, use the same
singular value comparison on each ordered slot of the
whole list of $l-z$ terminal frequencies, padding with
zeros. The coefficient sum is then bounded, after the
spectator product, by $[t^j]F_1(t)$ since the first $z$
factors of $F_1$ are exactly $t$.
Averaging (5) costs at most $a$. Since
$\binom{l-z}{j-z}\le\binom lj$, this proves (2)
also on every singular field with $u_1=a$ and all other
weights zero. For $z>l$ all coefficients vanish.

## 4. Translation and the exceptional fields

Use the actual mixture over fine origins. Its norm $a$
is $\|\overline P_b\|_{\rm op}$. For the original gauge
integral the mean of $p_{2j}^{Q_b}$ agrees with the
integral after this averaging. Signed translations
conjugate the fine overlap and the paths together, and
the output root signs cancel. Each $R_{i,j}$ is
translation invariant.

On $a\le C_0\delta$, the sum in (2) is at most

$$
 C_0\delta\sum_{\substack{1\le i\le K\\{\rm starting\ positions}}}
                      R_{i,j},\qquad C_0\ge1.
$$

Indeed the decreasing list maximizes the weighted sum
by filling earlier slots to capacity first. When
$\delta=1$ this covers every field. Otherwise use
[the restricted square bound (1)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/8d9415e0e547501cbba13015790b62b40ad33232/n1/research/overlap_adjoint_20261205/overlap_translated_slices_dec13.md)
**657578a2cabe486a8636ac620ef87b9526c7b781** in the
full coefficient probability with density $p_{2j}/P_{2j}$
against $d\mu_\beta$, $P_{2j}=\int p_{2j}\,d\mu_\beta$.
Every $j\le l$ qualifies since $n^4\le\beta^{1/220}$
and $j_{\rm f}(1/2)\ge cV$ by
[the coefficient law (1)](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**.
Choosing $C_0$ at least $e$ times the constant in that
bound gives probability at most $e^{-r_b}$ for the
exceptional fields, with $r_b=\lceil V\beta^{-1/220}/b\rceil$.

On them (2) costs at most $\binom lj R_{1,j}$.
The largest term of $p_{2j}$ is $R_{1,j}$ by exchange
of a larger marked position with a smaller unmarked
one. Consequently

$$
 \int_{a>C_0\delta}R_{1,j}\,d\mu_\beta
 \le e^{-r_b}P_{2j}
 \le e^{-r_b}\binom{3V}j\int R_{1,j}\,d\mu_\beta
 \le \delta\int R_{1,j}\,d\mu_\beta .
$$

For the last inequality $\log\binom{3V}j\le3\beta^{1/220}
\log(3V)$ whereas $r_b\ge N^3\beta^{-1/220}$.
This proves (1), without supposing $P_{2j}/Z_0$ bounded.
For the stronger replacement the list $[t^j]F_i(t)$
is again decreasing. Moving one position to the right
subtracts from the polynomial a term equal to
$t(v_{i+l}-v_i)$ times the common factors with
nonnegative coefficients. Also
$R_{1,j}\le[t^j]F_1(t)\le p_{2j}$. Thus the same
exceptional-field bound applies to $[t^j]F_1(t)$
in place of $R_{1,j}$ throughout. Summing the resulting
positive-degree bounds gives (1a).
Spectators cost their supremum by nonnegativity at the
original origin, before translation averaging.

## 5. Limitation of a projection-only argument

Suppose $lK\le3V$. In the algebra of circle matrices
with the stated charge and reality identities, the
factor $\delta$ cannot in general be raised to the
$j$th power. To see this, take independent four-spin
blocks with the [November spin frame](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Cliff.lean#L31-L42),
chirality $\operatorname{diag}(1_2,-1_2)$,
$\mathrm{spinJ}=\operatorname{diag}(e,e)$ for
$e=\mathrm i\sigma_2$ and $C=-\mathrm{spinJ}\,\mathrm{chir}$.
For each ordered $0<v_i\le1$ take

$$
 D_i=\left(1+\sqrt{w_i}
              \begin{pmatrix}0&1_2\\-1_2&0\end{pmatrix}\right)^{-1}.
$$

The off-diagonal matrix squares to minus one, anticommutes
with chirality and equals its charge transpose.
Thus $D_i^\dagger D_i=v_i1$ and the circle and charge
relations hold. At $v_i=0$ take the continuous limit zero.
Choose a coordinate coisometry uniformly from the first
$K$ disjoint consecutive groups of $l$ blocks. Then
$a=1/K$. The coefficient in each group includes its
first $j$-position product. That product dominates all
$R_{i,j}$ starting anywhere in this group. Therefore

$$
 \langle p_{2j}^Q\rangle\ge
    \frac1{lK}\sum_{\substack{1\le i\le K\\{\rm starting\ positions}}}
                          R_{i,j}.
$$

This uses only that the first $K$ starts lie in those
groups. The same lower bound holds with $[t^j]F_i(t)$,
since each group realizes its entire polynomial and the
coefficient list is decreasing. Taking exactly $j$ zero quartets and all others
at one gives $\langle p_{2j}^Q\rangle=1/K$.
These are tests of (2) for general mixtures. They do
not prescribe the probabilities of any gauge fields.

The physical integrals of the first $K$ terms in (1),
with the factors $x_b^{2j}$, still require control in
vacuum units. [Exact tests](check_overlap_consecutive_marks_dec13.py)
check the pair probabilities, compression, ordered
coefficients, rank-deficient sectors and the example.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
