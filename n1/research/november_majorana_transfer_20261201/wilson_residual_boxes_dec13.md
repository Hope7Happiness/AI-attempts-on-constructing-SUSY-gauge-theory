# Exponentially rare failures of the Wilson residual test in boxes

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**e5ee1838c405d909faaca2b7bbe1d19eccd61a8a**.

## 1. Uniform conditional bound

Fix $0<c'<\alpha_*=2G_0+4I_W$ as in the
[conditional cell estimate (1)–(3)](wilson_conditional_cell_dec13.md)
**ae12745cb80c2d26aa15180f94f03dff62f90fa7**.
Use its energy $\mathcal E_B$ on a rectangular box $B$
with $n_B$ sites, using all internal edges and all
stencils centered at interior sites. Call $B$ bad when

$$
          \min_{\|v\|^2=n_B}\mathcal E_B(v)\le c' g^2 n_B .
$$

Consider the full compact measure $W e^{-S_W/g^2}dU$
conditional on every link other than internal links of
$B$. The extra positive weight satisfies the cell
log bound (2) on all internal links of $B$ with constant
$C$. It need not factor across links or boxes.

There exist $\rho>0$, $a_0>0$ depending only on $c'$
such that for every fixed $C$ there are $b>0,g_0>0$
with the following property. For $0<g<g_0$, put
$R=\lfloor a_0/g\rfloor$, $N\ge4R$, and partition
each periodic axis of the gauge torus into intervals
of lengths $R$ through $2R$ by absorbing a remainder.
For each resulting box,

$$
 \boxed{\displaystyle
        \Pr\{B\ {\rm bad}\mid{\rm exterior}\}\le e^{-b n_B} .}       \tag{1}
$$

All constants are uniform over exteriors and eligible
weights. In particular if the same weight satisfies
this bound on the log variation in each of a specified
collection of boxes, the probability all those boxes
are bad is at most $\exp(-b\sum_{B\ {\rm specified}} n_B)$.
Condition on one box at a time, since the other bad
events depend only on their own internal links.

## 2. Counting and form bounds

Take $c'<c_1<\alpha_*$ and fix $\rho$ from the cell
estimate at $c_1$. Choose $\epsilon>0$ small with
$c_1(1-\epsilon)>c'$. Tile $B$ by cubes of a fixed
large side $L$ leaving at most $4L n_B/R$ sites.
Each cube which is smooth and fails to have
$\mathcal E(v)>c_1g^2\|v\|^2$ for all nonzero $v$
is an event of conditional probability at most $p$,
where $p$ can be made arbitrarily small by taking
$L$ large and then $g$ small. This holds with the
other internal links fixed except the free links of
that cube. No such link enters another cube test.
Hence the probability of at least $\epsilon n_B/(3L^4)$
such cubes is at most

$$
                 2^{n_B/L^4}p^{\epsilon n_B/(3L^4)} .
$$

Use the union bound over subsets and successive
conditioning. Fix $p>0$ with $2p^{\epsilon/3}<1$.

The chance of more than $\epsilon n_B/(3L^4)$
nonsmooth cubes is at most $e^{-b_1 n_B}$ for some
$b_1>0$. Indeed they require that many distinct rough
internal faces of chord above $g^{1/4}$. Use
[the rough-face estimate §2](wilson_covariant_edge_dec13.md)
**be16e92015dd5c80f91023adca936f9ce0fb6647**
for unit polynomial. Its log bound with
$\delta=\epsilon/(3L^4)$ becomes

$$
       -2\delta n_B g^{-3/2}
       +C_1 n_B(1+|\log g|)+C_1 n_B/(R g^2)+8 C n_B .
$$

Here $C_1$ is fixed. The last term uses the diameter two
of each link and at most $4n_B$ links to take a ratio
of the largest and smallest values of $W$. The first
term dominates for every fixed $a_0>0$.

Outside the two events the cubes with the required lower
bound cover all but at most $\epsilon n_B$ sites for
small $g$. Suppose $B$ were bad and take a minimizing
$v$ with $\|v\|^2=n_B$. Put $h(x)=|v(x)|$ in the full
spin and color norm and $\bar h$ its average.
As in the scalar variance calculation (7) of the
rough-face proof, telescoping each of the four axes
and successively averaging gives

$$
 \begin{aligned}
 \|h-1\|^2&=2n_B(1-\bar h)\le2\|h-\bar h\|^2\\
 &\le8R^2\sum_{(x,\mu)\ {\rm internal\ edges}}
              |h(x+e_\mu)-h(x)|^2
 \le16 R^2\mathcal E_B(v)\le16 c' a_0^2 n_B .
 \end{aligned}
$$

Here $e_\mu$ is a coordinate step. The edge bound
uses unitary transport and the reverse triangle
inequality. On the omitted sites the norm of $v$
therefore costs at most
$(\sqrt\epsilon+4\sqrt{c'}a_0)\sqrt{n_B}$.
Select $a_0>0$ so small that

$$
             c_1[1-(\sqrt\epsilon+4\sqrt{c'}a_0)^2]>c'.
$$

The retained cube energies sum to at most $\mathcal E_B$
since they use disjoint subsets of its outputs. Their
lower bound now contradicts badness. This proves (1),
absorbing the sum of the two exponential errors for
sufficiently large $R$.

## 3. A uniform deterministic inequality

Let $S$ be any collection containing every bad box,
$P_S$ the site projection on their union, including
spin and color. For any unitary scalar seam phases
on the four axes and $D_0=D_W(0)$ at those phases,

$$
 \boxed{\displaystyle
 K+\rho D_0^\dagger D_0+c' g^2 P_S\ \ge\ c'g^2 1,\qquad
                           K=\operatorname{Re}D_0 .}                 \tag{2}
$$

Indeed unitary scalar phases are removed within each
box by a site frame. The total form retains at least
the good box outputs, and the projection supplies
the omitted mass of $v$. Each interior Dirac row
is the original stencil, including the skew spin
difference. There is no assertion $K\ge c'g^2 1$
by itself.

[Exact checks](check_wilson_residual_boxes_dec13.py)
test the tiling losses, variance and conditional
probability arithmetic. The signed Pfaffian of the
original operator is not an assumed positive $W$.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
