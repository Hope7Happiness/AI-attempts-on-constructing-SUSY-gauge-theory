# Localizing the free columns by successive averages along the four axes

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **4bad2d64ec7c281518b6a2f71ac36542a392dacb**.

## 1. The map into the original field space

Use [rectangle moments (1)–(4)](overlap_rectangle_moments_dec13.md)
**f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8** on its simultaneous event.
Thus $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ belongs
to a fixed compact positive interval, $H$ is the largest
power of two through $\sqrt\beta/\log\beta$ and
$u_0=\sqrt{\log\beta/\beta}$. Keep the complete thermal
adjoint half overlap, positive Majorana exponent and
original smooth gauge collar, periodic links and spatial
spin, antiperiodic time spin. We use the same direction
of comparison as [localized columns §1](overlap_localized_columns_dec13.md)
**5a98241b16507c1db99ee7a0ab65eb970a013eee**.
Here the energy estimate will sum **squares** over scales.

For $u_0\le u\le1$ there is a contraction $F$ from one
copy of the free spin-color space per site $y$ into the
original space. Each map $F_y$ is multiplication by
a real color matrix $F_y(x)$ tensored with spin identity.
Write $E=1-FF^\dagger$, and let $O(x,x')$ be the
adjoint transport from a neighbor $x'$ to $x$. With
$\|\cdot\|_{\rm HS}$ the Hilbert–Schmidt norm, we prove

$$
 \boxed{\begin{aligned}
 &0\le E\le1,\qquad V^{-1}\operatorname{Tr}E\le C(u_0/u)^2,\\
 &\frac1V\sum_{\substack{x,y\ {\rm sites}\\x'\ {\rm neighbor\ of}\ x}}
          \|O(x,x')F_y(x')-F_y(x)\|_{\rm HS}^2\le C u^2 .
 \end{aligned}}                                                      \tag{1}
$$

The trace is on the original $12V$ slots. In the second
line one can take just color, or include the factor four.
The temporal sign remains in the free spin hop. There
is no change of the physical blocking map or of the law.

## 2. Four ordered averages at each length

In constructing the real matrices only, use the covariant
unitary translations $T_i$ on **periodic color** vectors
with no spin. Put $h_j=2^{j/2}$, $0\le j\le J$, where
$\ell=h_J\le1/u<\sqrt2\ell$. Define the positive
contractions and their ordered product by

$$
 P_{i,j}=\left(\frac{2+T_i+T_i^\dagger}{4}\right)^{2^j},
 \quad D_{i,j}=1-P_{i,j},\qquad
 A_j=P_{1,j}P_{2,j}P_{3,j}P_{4,j}.
$$

No self-adjointness is assumed for $A_j$.
Use $k(x-y)$ for the scalar free kernel of
$A_0\cdots A_J$, and
$\kappa^2=\sum_{z\ {\rm sites}} k(z)^2$. Put

$$
        v_j=A_j\cdots A_J/\kappa,\qquad F_y(x)=v_0(x,y).
$$

Thus $v_j$ is a matrix on the periodic color space.
For a single axis the displacement is a sum of $2^j$
independent steps of probabilities $1/4,1/2,1/4$
at $-1,0,1$. All runs are independent in the expansion
of a product. Collinear shifts cancel exactly, so the
matrix weight for a run is just transport along its
net displacement. The free product per axis from $j$
to $J$ has $n=\sum_{a=j}^J 2^a$ steps, between $\ell^2$
and $2\ell^2$. Here and below the total run support is
inside the half period for large $N$.

The one-axis free maximum is bounded by $C/\sqrt n$:
invert the finite Laurent polynomial on the unit circle
and integrate $\cos^{2n}(\theta/2)$ against $d\theta/(2\pi)$
on $[-\pi,\pi]$, bounded there by $e^{-c n\theta^2}$
in the integrand. The second moment is $n/2$.
Consequently the four-axis maximum is at most $C\ell^{-4}$
and at least half the mass lies within distance $C\ell$
of zero by Markov's inequality. Cauchy–Schwarz gives
$c\ell^{-4}\le\kappa^2\le C\ell^{-4}$. By the triangle
inequality for the orthogonal transports,

$$
 \|F_y(x)\|\le k(x-y)/\kappa,\quad
 \sup_{j,x}\sum_{y\ {\rm sites}}\|v_j(x,y)\|_{\rm HS}^2\le C .       \tag{2}
$$

Here the first norm is the operator norm. The second
bound uses the analogous maximum for every shorter
product ending at $J$, and remains true after any ordered
prefix of averages on the left by Jensen's inequality.
The first bound proves $\sum_y F_y(x)F_y(x)^\dagger\le1$
at every site, hence the contraction assertion.

## 3. The loss from ordering paths

For a single run at level $j$ let $d$ be its absolute
net length. Then $\mathbb E d\le h_j$ and
$\mathbb E d^2\le h_j^2$. Interchanging two runs in
distinct directions of respective levels $j,a$ costs,
in root mean square over sites and all run choices, at most

$$
        \frac{C}{\sqrt\beta}
          \sqrt{h_j(1+h_j/H)\,h_a(1+h_a/H)} .                       \tag{3}
$$

Indeed fix all displacements. The path difference has
norm bounded by a rectangle chord with those sides
and a translated base. Prefixes and suffixes are
orthogonal. Apply rectangle moments (4) and then the
two independent length bounds to the square. This
argument does not use independence between different
costs for the same path.

Sort the product $A_0\cdots A_J$ into ordered coordinate
runs by adjacent interchanges. Use a fixed sorting
permutation, crossing each pair at most once. The final
orthogonal matrix depends only on the signed displacement.
Call it $P(x,y)$ for a path from $y$ to $x$.
Since the $h_j$ grow geometrically, summing (3) over
all possible pairs bounds the root mean square difference
from $P(x,y)$ by
$C\ell(1+\ell/H)/\sqrt\beta$. Indeed
$\sum_{j=0}^J\sqrt{h_j(1+h_j/H)}\le C\sqrt{\ell(1+\ell/H)}$.

For each fixed displacement of positive probability
$k(x-y)$, let $Q(x,y)$ be the conditional mean of the
whole ordered product of transports before sorting.
Then $F_y(x)=k(x-y)Q(x,y)/\kappa$. The color trace loss
$3-\operatorname{tr}Q Q^\dagger$ is its conditional
squared Hilbert–Schmidt fluctuation, bounded by the
conditional squared distance to $P(x,y)$. Multiply by
$k(x-y)^2/\kappa^2\le C k(x-y)$, sum the displacements,
average in $x$ and restore spin. This gives

$$
       V^{-1}\operatorname{Tr}E
          \le \frac{C\ell^2}{\beta}(1+\ell/H)^2
          \le C(u_0/u)^2,                                          \tag{4}
$$

since $\ell\le1/u_0$ implies $\ell^2/H^2\le C\log\beta$.

## 4. The cost of one derivative

For any color matrix $B$ on this lattice let
$|B|_2=\|B\|_{\rm HS}/\sqrt V$. For $j<J$ set

$$
 e_j=\frac{h_j}{\sqrt\beta}(1+h_j/H),\qquad
 d_j=\max_{i\ {\rm axes}}|D_{i,j}v_j|_2,\qquad
 E_j=\max_{i\ {\rm axes}}V^{-1}\operatorname{Tr}
                                  v_j^\dagger D_{i,j}v_j .
$$

Define $d_J,E_J$ by the same formulas, both bounded by
a constant by (2). For distinct axes $i,l$ the commutator
$[P_{i,j},P_{l,j}]$ applied to a product of any subset of
the other level-$j$ factors acting on $v_{j+1}$ has
$|\cdot|_2$ at most $C e_j$. In fact for two fixed net
lengths the commutator difference is a single translated
block per row times the matrix to its right. Each such
matrix has uniformly bounded row square sum by (2).
Use (3) and Jensen before taking the square root.
Earlier left factors are contractions.

Commute $D_{i,j}$ to its own $P_{i,j}$ in
$D_{i,j} A_j v_{j+1}$ and then move the **product**
$D_{i,j}P_{i,j}$ through all later factors. The latter
commutators have the same bound by expanding them into
two single commutators with bounded left factors and
with at most one more average on the right. Since
$P_{i,j+1}=P_{i,j}^2$ and $(1-p)p\le(1-p^2)/2$
on $[0,1]$, this gives

$$
                        d_j\le\tfrac12 d_{j+1}+C e_j.                \tag{5}
$$

Dividing by $h_j$ gives coefficient $1/\sqrt2$ on
$d_{j+1}/h_{j+1}$. Iterate and use the triangle
inequality in the square sum over levels, summing
the geometric coefficients. Thus

$$
 \sum_{\substack{0\le j\le J\\{\rm levels}}}\frac{d_j^2}{h_j^2}
 \le C\left[\ell^{-2}+
         \sum_{\substack{0\le j<J\\{\rm levels}}}\frac{e_j^2}{h_j^2}\right]
 \le C\left[\ell^{-2}+\frac{1+J+\ell^2/H^2}{\beta}\right]
 \le C' u^2.                                                        \tag{6}
$$

To pass from these second differences to the first
derivative, write $w$ for any suffix of the four
level-$j$ factors applied to $v_{j+1}$, including the
empty suffix. Moving $D_{i,j}$ to the right gives
$|D_{i,j} w|_2\le d_{j+1}+C e_j$ since
$1-p\le1-p^2$ on $[0,1]$. For a further factor
$P_{l,j}=1-D_{l,j}$, expand both sides of
$w^\dagger P_{l,j} D_{i,j} P_{l,j} w$ around the
identity. The absolute change in its trace divided by
$V$ is at most

$$
     2|D_{l,j}w|_2 |D_{i,j} w|_2+|D_{l,j} w|_2^2
                     \le C(d_{j+1}^2+e_j^2).
$$

Remove all four factors in this way. On $v_{j+1}$ use
$2D_{i,j}=D_{i,j+1}+D_{i,j}^2$ exactly. We obtain

$$
 E_j\le \tfrac12 E_{j+1}+C(d_{j+1}^2+e_j^2),\qquad
 E_0\le C u^2                                                       \tag{7}
$$

by iteration with weights $2^{-j}=h_j^{-2}$ and (6).
At level zero $4D_{i,0}=(T_i-1)^\dagger(T_i-1)$.
Thus (7) gives the second line of (1) on summing both
orientations and all four axes. The construction needs
no fixed gauge on the torus.

[Exact checks](check_overlap_axis_averages_dec13.py)
test the scalar kernels, ordered noncommuting averages,
loss identity and the two different recursions.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
