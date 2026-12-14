# The spectral mass of the translated overlap rows and the number of terminal marks

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and exact diagnostics. 14 December 2026, Los Angeles.
Input main **6fd28f3af25777c433c325f7bbaa1538a0fc91b9**.

## 1. The two ranks

Keep the thermal adjoint half overlap $D$, positive
Majorana exponent, original smooth gauge collar,
periodic links and spatial spin, antiperiodic time spin,
$N=32b$, $b=3^i$, $V=N^4$ and $\beta/\log N$ in a
fixed compact positive interval. Use the common event of
[rectangle moments (1)](overlap_rectangle_moments_dec13.md)
**f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8**.
Its complement has probability at most
$\exp(-V\beta^{-1-1/440})$ under every original sea
mass in $[0,1]$, every homogeneous coefficient law
through the free mean quartet count $j_{\rm f}(1/2)$,
and the massless terminal top in its own units.

Let $a\le b$ be any power of three, $n=N/a$,
$r=12n^4$ and $Q_{a,x}$ the $r$ rows of the full grid
at fine origin $x$ in [exact blocking §§1–3](uv20_exact_blocking.md)
**f1c9be16f985bef85869c7c86f04981537aa3ca4**.
Use $P_{a,x}=Q_{a,x}^T Q_{a,x}$ and let $\overline P_a$
denote its mean over all $V$ origins. Write
$\Pi_t=\mathbf1_{[0,t]}(|D|)$, $u_0=\sqrt{\log\beta/\beta}$
and $\rho=u_0+1/a$. On that event simultaneously at
all widths and $0<t\le1$ we have

$$
 \boxed{\displaystyle
      \frac1r\operatorname{Tr}\big[\overline P_a(1-\Pi_t)\big]
                      \le C\min(1,\rho/t).}                           \tag{1}
$$

For a single grid on a specified field
[high row trace (1)](overlap_high_row_trace_dec13.md)
**01acb663e0ebae9e9586416a7209c520889d170a**
has $\beta^{-441/1100}$ in place of $u_0$. Here we use
the translation mean **before** estimating transports.
For a fixed origin (1) holds in expectation in each
translation-invariant law above, by signed translation
covariance and absorption of the exceptional probability.
This last argument does not use the fixed-origin top law.

As in [volume rank (1)](overlap_volume_rank_dec13.md)
**55884609990dfe3dfe62478a9a47fd568ad95941**
let $\operatorname{Tr}_K$ sum the leading $K$ eigenvalues,
using a fractional last weight. For $0<K\le12V$,

$$
 \boxed{\displaystyle
        \frac1r\operatorname{Tr}_K\overline P_a
             \ge c\min\left(1,\frac K{V\rho^4}\right).}              \tag{2}
$$

Indeed take $t=C_1\rho$ large enough in (1) to capture
at least half of the trace, or take $t=1$ when this
exceeds one. By [all rank inverse §4](overlap_all_rank_inverse_dec13.md)
**225d9ac643890565229223ee7e157bb6db3b8901**
the rank is at most $CV(t^4+u_0^4)\le C'V\rho^4$.
The sum at that rank dominates the captured trace by
the variational principle. Concavity in $K$ gives (2).

At $a=b$ the fraction is at least $c/(\log\beta)^2$
already at $K=V/\beta^2$, and at least $1/2$ at
$K=C V(\log\beta/\beta)^2$ with a suitable fixed $C$.
In particular the upper estimate $C_\epsilon\beta^{-1/220}$
for $K\le N^{4-\epsilon}$ cannot extend to the first
rank with a cutoff-independent constant, even in first
moment. Both lower bounds use the actual translated
projection and the actual small singular space.

## 2. Moving the original grid into copies of the free space

Use [color resolution (1)](overlap_color_resolution_dec13.md)
**9e1b00a10c0d3b3d6d1eb0931b0969a01174264d**.
It gives site matrices $F(y)$ from copies of color
onto color, tensored with the spin identity.
Thus $FF^\dagger=1$ and, for neighboring sites $y,y'$
and the color transport $O(y,y')$ into $y$,

$$
 \frac1V\sum_{y\ {\rm sites}}
       \|O(y,y')F(y')-F(y)\|_{\rm HS}^2\le C u_0^2
$$

in each direction. The Hilbert–Schmidt norm is the square
root of the trace of the matrix times its adjoint.
The spin seam has the same sign on both spaces.
Write $T_i$ for the physical forward covariant shift
on axis $i$ and $S_i$ for the free shift on copies,
**both** with that seam. Put

$$
  Y_x=\frac{a^2}{\sqrt{12}}Q_{a,x}^T,\qquad W_x=F^\dagger Y_x .
$$

At each site both have Hilbert–Schmidt norm one.
In this proof write $\|B\|_2^2$ for the uniform mean
of $\|B_x(y)\|_{\rm HS}^2$ over both $x,y$.
It gives $\|Y\|_2^2=1$ since $a^4r=12V$.
For every integer $1\le l\le N/4$,

$$
               \|(S_i^l-1)W\|_2^2\le C l\rho .                       \tag{3}
$$

Here is the averaging argument. Hold the offset of
$y$ in its width-$a$ cell fixed while varying $y$.
In the double mean the offset is uniform in
$\{0,\ldots,a-1\}^4$, independently of $y$.
When $l\ge a$ use the bound four. Otherwise the two
sites are in different cells for a fraction $l/a$
of offsets, also costing at most four. In one cell
let $d$ be their smallest common ternary side.
They cross a boundary at side $d/3$, which happens
for a fraction at most $\min(1,3l/d)$.

For each such offset the paths from the common root
to that parent agree. In the two row matrices this
part is a common right orthogonal factor on the occupied
columns, which can be dropped in the difference norm.
The two remaining paths from the parent root each
have length at most $4d$ and are fixed translates as
$y$ varies. On either path compare $F^\dagger$ at
the endpoint times transport out from the parent with
$F^\dagger$ at the parent, including the free transport
of the sign. In a lift of the parent the spin sign is
trivial. On the torus the endpoint signs differ by
precisely the sign of $S_i^l$, since the two paths
and the joining segment enclose no winding. Telescope
one bond at a time. Each term, up to isometries, is
the adjoint of the hopping error displayed above,
at a fixed translate of $y$. The site root mean square
is at most $C d u_0$ by the triangle inequality, for
each offset separately. It is also bounded by two for
the endpoint difference. Hence

$$
 \|(S_i^l-1)W\|_2^2
 \le 4l/a+
     C l\sum_{\substack{3\le d\le a\\{\rm ternary\ sides}}}
                  \frac{\min(1,d^2 u_0^2)}d
 \le C' l(1/a+u_0).
$$

Split at $1/u_0$ and sum the two geometric series.
The offset argument only averages the prescribed
grids. It takes no maximum over positions of a hop
inside the cell.

## 3. A free box average and the physical polar operator

The case $t\le\rho$ in (1) follows by positivity.
For $t>\rho$ let $L=\lceil1/t\rceil$ and apply the
commuting averages on copies,

$$
 W'=\prod_{i\ {\rm axes}}
       \left(\frac1L\sum_{\substack{0\le h<L\\{\rm shifts}}}S_i^h\right)W,
           \qquad Z=F W' .
$$

All site norms of $W'$ are at most one. Since the free
shifts are isometries, (3), telescoping the product,
and cancellation of all interior shifts on axis $i$
give

$$
 \begin{aligned}
 \|Y-Z\|_2^2&\le\|W-W'\|_2^2\le C L\rho,\\
 \|(S_i-1)W'\|_2^2&\le L^{-2}\|(S_i^L-1)W\|_2^2
                                         \le C\rho/L,\\
 \|(T_i-1)Z\|_2^2&\le2\|(S_i-1)W'\|_2^2
              +2\|(T_iF-FS_i)W'\|_2^2\le C'(\rho/L+u_0^2).
 \end{aligned}                                                       \tag{4}
$$

Indeed $L\le 2/u_0<N/4$ eventually. The last term
uses the site bound before averaging the squared
hopping error.

For completeness use the November
[WilsonFrame, lines 21–51](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L51)
**db71bd3e8cf38dc64154e75552717e434acbc64d**
and [polar identities, lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
**87963f7dd352d0ef4ef29b075298251b2d95ad86** as in
[two-sided counts (2)](two_sided_low_mode_count.md)
**d99972aa42c991a3c4990bc64b7ed5df99848bba**.
The negative-mass Wilson matrix $H_0$ has
$H_0+1$ equal to the sum of the four increments
$1-(T_i+T_i^\dagger)/2+\gamma_i(T_i-T_i^\dagger)/2$
with Hermitian spin involutions $\gamma_i$. On the
two spin projections these are $1-T_i^\dagger,1-T_i$.
Thus for an ordinary fine spinor $v$, both
$\|(H_0+1)v\|$ and $\|(H_0^\dagger+1)v\|$ are bounded
by $\sum_{i\ {\rm axes}}\|(1-T_i)v\|$. On the collar,
$H_0=(2D-1)|H_0|$ with $2D-1$ unitary. Therefore

$$
 \begin{aligned}
 \|(|H_0|-1)v\|
 &\le\|(H_0^\dagger H_0-1)v\|\\
 &\le\|H_0\|\|(H_0+1)v\|+\|(H_0^\dagger+1)v\|,\\
 2\|Dv\|&\le\|(H_0+1)v\|+\|(|H_0|-1)v\|.
 \end{aligned}
$$

The first step uses $(|H_0|+1)^{-1}$ and $\|H_0\|\le9$
already follows by the triangle inequality.
Sum the squares over columns and origins. By (4),

$$
 \frac1r\operatorname{Tr}\big[\overline P_a(1-\Pi_t)\big]
  =\|(1-\Pi_t)Y\|_2^2
  \le 2\|Y-Z\|_2^2+2t^{-2}\|DZ\|_2^2
  \le C[L\rho+t^{-2}(\rho/L+u_0^2)]\le C'\rho/t .
$$

This proves (1) without taking a massless inverse.

## 4. Missing terminal marks

Use width $a=b$, $R=r/2$ and $x_b=2/(b+1)$.
Keep the full two-mass law of [mark covariance §§1–2](overlap_mark_covariance_dec13.md)
**3051cc570a56d7e46d332fb29ac1939ac7c57ec1**.
At equal masses $m=x_b t>0$ let $A$ be the terminal
monomial degree and $S$ the total degree, with
$0\le A\le R$. Write $\mathbb E_{t,t}$ for expectation
in that law. Its diagonal gauge marginal is the
physical sea at $m$. For $0<m\le1$,

$$
 \boxed{\begin{aligned}
    1-\mathbb E_{t,t} A/R&\le C\min(1,u_0/m),\\
    \mathbb E_{t,t} A/R&\ge c\,m^2/(m^2+u_0^2).
 \end{aligned}}                                                       \tag{5}
$$

For $C_0 V u_0^4\le j\le j_{\rm f}(1/2)$ with $C_0$
sufficiently large, conditional on a supported $S=2j$,

$$
 \boxed{\begin{aligned}
   1-\mathbb E_{t,t}[A\mid S=2j]/R&\le C\min(1,u_0\sqrt{V/j}),\\
   \mathbb E_{t,t}[A\mid S=2j]/R&\ge c\,j/(j+V u_0^2).
 \end{aligned}}                                                       \tag{6}
$$

The first lines bound the respective probabilities
of missing even one terminal mark after multiplication
by $R$, fixed in $N$. Thus all terminal marks are present
with probability tending to one when $m/u_0\to\infty$,
or conditionally when $j/(Vu_0^2)\to\infty$ in the given
range. By [absolute counts (1)](overlap_absolute_counts_dec13.md)
**2814d09204ee2e969a8bedd9978b0345f462bcb8**
the conditional probability of even one terminal mark
tends to zero for $j\le N^{4-\epsilon}/4$ at each fixed
$0<\epsilon<4$.

To prove (5)–(6), use the [original quartets (7)–(8)](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905**
and [coefficient probabilities (1)](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**.
For squared singular values $v_i$ once per quartet
with projections $\Pi_i$ the fieldwise mass polynomial is

$$
 p(m1)=\operatorname{Pf}(C D_m)
   =\prod_{i\ {\rm quartets}}(v_i+m^2(1-v_i)),
              \qquad D_m=D+m(1-D),
$$

where $C$ in the Pfaffian is the original charge matrix.
For (5) take $q_i=m^2(1-v_i)/(v_i+m^2(1-v_i))$.
For (6) take $q_i$ to be inclusion probability for a
size-$j$ subset with weights
$\prod_{i\in J}(1-v_i)\prod_{i\notin J}v_i$.
At fixed field the fraction of terminal marks in
expectation is $\operatorname{Tr}(P_{b,0}\sum_{i\ {\rm quartets}}
q_i\Pi_i)/r$, by the derivative in the cited formula.
In the integrated expression replace $P_{b,0}$ by
$\overline P_b$ as in absolute counts (2). Both laws
are translation invariant on fields and the matrix
with eigenvalues $q_i$ is covariant. This uses no
invariance of a law conditioned on the terminal degree.

For (6) call a quartet high if $v_i>u_0^2$.
On the common event there are at most $C V u_0^4\le j/2$
others, by all rank inverse §4. The high odds have sum
at most $C V$. Indeed in the bands
$h<\sqrt{v_i}\le2h$ with $h=u_0,2u_0,\ldots$ through
one, the count is at most $C V h^4$ and the odds
$(1-v_i)/v_i$ at most $h^{-2}$.

Fix one label $i$ and write $B_k$ for the sum of the
size-$k$ weights on all **other** labels. Each
size-$j$ subset there has at least $j/2$ high labels.
Deleting one such label gives

$$
 \frac j2 B_j\le
 \sum_{\substack{l\ne i\\{\rm high\ quartets}}}
     \frac{1-v_l}{v_l}
     \sum_{\substack{|J|=j-1,\ i,l\notin J\\{\rm quartet\ subsets}}}
       \prod_{k\in J}(1-v_k)
       \prod_{\substack{k\notin J,\ k\ne i\\{\rm quartets}}} v_k
 \le C V B_{j-1}.
$$

Thus on every field of positive coefficient weight,
for $0<v_i<1$,

$$
 q_i=\frac{(1-v_i)B_{j-1}}{(1-v_i)B_{j-1}+v_i B_j}
       \ge\frac{j(1-v_i)}{j(1-v_i)+C V v_i}.
$$

This lower bound holds also at $v_i=0,1$ by forced
inclusion and exclusion. In particular no division
by the vacuum weight occurs.

Take $z=m$ for (5) and $z=\sqrt{j/V}$ for (6).
In both cases $1-q_i\le C\min(1,v_i/z^2)$. Since
$\rho\le2u_0$ eventually, (1) gives the upper
bounds on the deficit by integrating

$$
 \frac1r\operatorname{Tr}\!\left[
   \overline P_b\min(1,|D|^2/z^2)\right]
  =\frac{2}{z^2}\int_0^z h\,
       \frac1r\operatorname{Tr}\big[\overline P_b(1-\Pi_h)\big]\,dh
  \le C\min(1,u_0/z).
$$

For $h>1$ the tail is zero. For the lower bounds on
presence choose $h=C_2 u_0$ to capture at least half
of the trace. Eventually $h^2\le1/2$ and on this band
$q_i\ge c z^2/(z^2+u_0^2)$. Integrate, using the trivial
bounds on the exceptional set. This proves (5) and (6).

[Exact diagnostics](check_overlap_translated_spectrum_dec14.py)
test common parents, free shift cancellation, the seam,
trace fractions, deletion and forced marks.
The physical terminal mass $x_b$ is below $u_0$.
Neither (5) there nor (6) controls the full terminal
polynomial divided by the massless vacuum.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
