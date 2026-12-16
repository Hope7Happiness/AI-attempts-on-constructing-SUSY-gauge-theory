# A Wilson residual estimate within a power of the one-loop coefficient

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
15 December 2026, Los Angeles. Input main
**922fc36c9d7f77184b94d47245dd294c1da19fea**.

## 1. Scales and statement

Use the positive gauge weight $W e^{-S_W/g^2}$ against
product Haar on the periodic gauge lattice, with original
fundamental chord action $2|1-U_f|^2$ per face $f$ in
$S_W$. Use the [November shift identities, lines 20–78](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L20-L78)
**db71bd3e8cf38dc64154e75552717e434acbc64d**
and [conditional cell (1)–(5)](wilson_conditional_cell_dec13.md)
**ae12745cb80c2d26aa15180f94f03dff62f90fa7**.
Here $W$ is an auxiliary positive weight. It will be used
only under the stated log variation hypothesis.
Write $\alpha_*=2G_0+4I_W$ for the magnitude of the
one-loop coefficient of [residual minimum §§1–2](wilson_residual_symbol_dec13.md)
**9651b85ba674f31e42fba0a50e92872f6205a1c5**.
For $g>0$ small use

$$
 \epsilon=g^{1/100},\qquad L=\lceil\epsilon^{-2}\rceil,\qquad
 \rho=\epsilon^{-2},\qquad R=\lfloor\epsilon/g\rfloor .
$$

Partition the axes at $N\ge4R$ into intervals of lengths
$R$ through $2R$ as in [residual boxes §§1–3](wilson_residual_boxes_dec13.md)
**ad298f044deb59396fd87f373906ca20657f378a**.
For a resulting box $B$ with $n_B$ sites and a complex spin
and adjoint color field $v$ there, use the unitary adjoint
hops $T_\mu$ and original massless Wilson operator $D_0=D_W(0)$.
As in the conditional cell, test

$$
 \mathcal E_B(v)=
 \tfrac12\sum_{(x,\mu)\ {\rm internal\ edges}}
               |(T_\mu v)(x)-v(x)|^2+
       \rho\sum_{x\ {\rm interior\ sites}}|(D_0 v)(x)|^2 .
$$

Only outputs with their entire stencil inside $B$ occur
in this test. All action terms are retained in the law.
For each box condition on all except its internal links.
When these links vary assume

$$
 |\log W(U)-\log W(V)|
            \le\epsilon^{-4}
                    \sum_{e\ {\rm internal\ edges}}|U_e-V_e| .
$$

There are fixed constants $C_*,c_*>0$ such that with
$c'=\alpha_*-C_*\epsilon$, for all sufficiently small $g$,

$$
 \boxed{\displaystyle
 \Pr\left\{\min_{\|v\|^2=n_B}\mathcal E_B(v)\le c'g^2 n_B
                          \ \middle|\ {\rm exterior}\right\}
                \le \exp(-c_*\epsilon^9 n_B).}                       \tag{1}
$$

This varies the residual penalty, cell size, exterior
weight and target simultaneously. The iterated limits
for fixed parameters in the cited results alone do not
give (1).

## 2. Uniform projected Gaussian estimate

In an auxiliary periodic cell of $n=L^4$ sites let
$B$ temporarily denote the flat output operator of
residual minimum (1), $\dot B(A)w$ its link derivative
on the constant spin and color vector $w$, and $P$
the orthogonal projection off the range of $B$.
Take the real transverse mean-zero Gaussian in the
face metric $\|\mathrm d A\|^2$, where $\mathrm d$
takes the oriented curl. We allow the same input
restriction $Q$ and smaller output projection $P'$
as in that proof, each losing at most $C_0 L^3$
dimensions, for a fixed $C_0$.

The unrestricted expected squared norm of $P\dot B(A)w$
per site, for $\|w\|=1$, differs from $\alpha_*$ by
at most $C(1/\rho+1/L)$. Indeed in residual minimum
(4), for momentum $q$ put $\hat q_\mu=2\sin(q_\mu/2)$,
$W(q)=\hat q^2/2$ and
$F(q)=W(q)^2+\sum_{\mu\ {\rm axes}}\sin^2q_\mu$.
The $W(q)$ here is the free Wilson symbol. In its
second term the ratio to the limiting term is

$$
     \frac{\rho F(q)}{W(q)+\rho F(q)},\qquad
     0\le1-\frac{\rho F(q)}{W(q)+\rho F(q)}\le\frac1{2\rho}
$$

since $F\ge2W(q)$. The limiting integrand
$2/\hat q^2+4/F(q)$ is bounded by $C|q|^{-2}$ on
the centered cube and its gradient by $C|q|^{-3}$
by direct differentiation. Its grid sum omitting zero
is bounded uniformly by the shell count in that proof.
On the cells within $C/L$ of zero the grid and integral
cost $C/L^2$. On the remaining cells the variation is
bounded by $C L^{-1}|q|^{-3}$ per grid point before
normalization. The normalized sum of $|q|^{-3}$ costs
at most $C$ by shells in four dimensions. This proves
the claim, using the periodic extension at the edges.

For the real linear map $H$ from standard Gaussian
coordinates to $P\dot B(A)w$, its operator norm on
frequencies above $r$ is at most $C/r$ **uniformly in
$\rho$**. Indeed the minimized expression in residual
minimum (3) is the transverse edge square plus
$\rho W(q)\|U(q)w\|^2/(W(q)+\rho F(q))$ for the
linearized Dirac output $U(q)w$. The last multiplier
is at most $1/2$ and $\|U(q)w\|\le C|A(q)|$ by
the bounded hopping coefficients. The input norm
uses $|\hat q|\,|A(q)|$ at this momentum. Fourier
reality just pairs opposite frequencies.
The squared Hilbert–Schmidt norm on frequencies
through $r$ is at most $C n r^2$ by the same shell
count. Thus $\|H\|\le C L$, $\|H\|_{\rm HS}^2\le C n$,
and the sum of losses in squared Hilbert–Schmidt
norm from the two restrictions is at most

$$
 C\left(n r^2+L^3/r^2\right).
$$

Indeed apply the low and high estimates to each of
$H(1-Q)$ and $(1-P')H Q$, as in residual minimum §3.
For the high pieces the rank bound uses that the
image of $H$ is already in the range of $P$.
At $r=L^{-1/4}$ the loss per site is $C L^{-1/2}$.
The variance of the squared norm per site for the
restricted map is at most $2\|H\|^2\|H\|_{\rm HS}^2/n^2
\le C L^{-2}$ by real Gaussian diagonalization.
Apply Chebyshev at deviation $\epsilon$ to the twelve
unit basis inputs and their normalized two-coordinate
sums with phases one and $\mathrm i$. The polarization
identity and the fixed matrix dimension give a constant
$C_2$ independent of all scales such that

$$
 \Pr\left\{\min_{\|w\|=1}\|P'\dot B(A)w\|^2
                       \le(\alpha_*-C_2\epsilon)n\right\}
          \le C L^{-2}\epsilon^{-2}\le C\epsilon^2.                 \tag{2}
$$

Here $A$ in (2) has the restricted law. Enlarge $C_2$
strictly beyond the deterministic and polarization
errors to include equality in the event.

## 3. Comparison on the growing compact cell

Embed the cell as a cube with open faces, choosing
the tree whose paths from the lower corner take steps
in increasing axis order. Condition on the same links
as in conditional cell §1. The remaining free links
are internal nontree edges with every incident plaquette
internal. Call a cube smooth here when each internal
face chord is at most $\epsilon^{44}$. We claim the
conditional probability of being smooth and failing
the strict cell lower bound at coefficient
$\alpha_*-(C_2+1)\epsilon$ is at most $C\epsilon^2$.

Assume a smooth completion exists and rotate by the
fixed tree. Each rotated link in every smooth completion
has chord at most $4L\epsilon^{44}$. For a positive
edge append that step to the ordered tree path at its
start. Commuting it past later directions requires at
most $4L$ elementary interchanges inside the cube.
The reordered path is the tree path at the end.
This single-step argument also bounds a real edge
array equal to zero on the tree by $4L$ times the
maximum face curl. In particular for extension by
zero $J$ of the free array,

$$
           \|x\|\le C L^3\|\mathrm d Jx\|.                           \tag{3}
$$

Use real exponential coordinates with the same generators
$-\mathrm i\sigma_j/2$ of conditional cell §2, with
$\sigma_j$ the Pauli matrices. The norm without a subscript
on arrays is Euclidean. Fixed coordinates in the cube
have norm at most $C L^3\epsilon^{44}$. Only internal
faces depend on the free coordinates. The free Hessian
at all coordinates zero is $(\mathrm d J)^T\mathrm d J$
by conditional cell (4), with lower bound $c L^{-6}$
from (3) and upper bound $C$. In a fixed local chart
the Hessian differs from this one by at most $C$ times
the maximum link angle in norm. The full first derivative
vanishes at zero and the Hessian on all coordinates has
bounded norm there and throughout the chart. Indeed each
face has bounded derivatives through order three and
each row and column has only boundedly many terms.
Consequently the free gradient at zero free coordinates
has norm at most $C L^3\epsilon^{44}$.

Use the free ball of radius $c_0 L^{-6}$ with fixed small
$c_0>0$. All smooth completions lie inside and the
conditional action Hessian is at least $c L^{-6}$ on
it for small $g$. The minimum on the closed ball is
interior, since the positive quadratic increase on
its boundary dominates the linear cost by
$L^{15}\epsilon^{44}\to0$. Denote this stationary
point by $x_*$. The gradient lower bound from convexity gives

$$
                      \|x_*\|\le C L^9\epsilon^{44}.
$$

Put $x=x_*+g\xi$. Throughout $\|\xi\|\le L^6$ we are
inside the ball since $L^{15}\epsilon^{44}+gL^{12}\to0$.
Taylor expansion at the stationary point gives

$$
 \left|\frac{S_W(x)-S_W(x_*)}{g^2}
                 -\tfrac12\|\mathrm d J\xi\|^2\right|
 \le C(L^9\epsilon^{44}+g L^6)L^{12}
 \le C'\epsilon^2 .                                                   \tag{4}
$$

The log of the ratio of Haar Jacobians times auxiliary
weights at $x$ and $x_*$ is bounded in modulus on the
whole ball by $C g\epsilon^{-4} L^2\|\xi\|$.
Use the smooth positive Jacobian per link, the fixed
rotations, and Cauchy–Schwarz over the coordinates.
On the smaller $\xi$ ball this is at most
$C\epsilon^{80}$.

For the numerator beyond that smaller ball but inside
the free ball use strong convexity. After removing
the constant density at $x_*$ and the common Jacobian
$g^k$ with $k\le C L^4$ free real coordinates, the
integrand there is at most

$$
 \exp[-c L^{-6}\|\xi\|^2+C g\epsilon^{-4}L^2\|\xi\|]
                      \le\exp[-c' L^{-6}\|\xi\|^2].
$$

The tail integral is at most
$\exp(-c''L^6+C L^4\log L)$ by taking out half
the quadratic at $L^6$ and integrating the other
half. The comparison Gaussian normalizing integral
is at least $\exp(-C L^4)$ by the upper Hessian
bound. By (3) its own omitted tail satisfies the
same estimate. The denominator may be restricted
to $\|\xi\|\le L^6$, where (4) applies. Thus a smooth
numerator event detected there by a Gaussian event
of probability $p$ has conditional probability at
most $C p+\exp(-c L^6)$, with the full exterior fixed.

## 4. The drift and the optimized input

For a trial field of squared norm $n$ and cell energy
at most $(\alpha_*-(C_2+1)\epsilon)g^2n$, follow the
tree. Cauchy–Schwarz along paths with at most $4L$
edges gives distance from the root value at most
$C g L^{5/2}$ at each site. Its length is within
$C g L^{5/2}$ of one by normalization. For a unit
constant $w$ we can therefore write

$$
                 v=w+g\phi,\qquad \|\phi\|\le C L^5 .
$$

Use the periodic output map $B$ of §2 again, $R_0$
for retention of the internal edges and interior
Dirac rows, and $B_*$ for the retained exact map at
$x_*$ and the given fixed links. Pad discarded rows
by zero. On $\|\xi\|\le L^6$ the actual output divided
by $g$ differs from

$$
           g^{-1}B_* w + R_0 B\phi + R_0\dot B(J\xi)w
$$

by norm at most
$C(1+\sqrt\rho)(L^9\epsilon^{44}+gL^6)(L^5+L^6)
\le C'\epsilon^{13}$. For the $\phi$ term use the
maximum link change from identity. For the $w$ term
integrate the derivative from $x_*$ to $x_*+g\xi$.
Each stencil has bounded first and second link
derivatives before its row weight and a fixed number
of neighbors. The derivative on constant $w$ thus
costs an ordinary link array norm. No expansion of
the drift $B_* w/g$ about the flat field is made.

Extend $J\xi$ by zero on wraps. The full periodic
face norm equals its internal face norm because no
wrap face meets a free edge. Projection off gradients
and constant links is therefore an isometry into
the real transverse mean-zero face space by (3).
The number of free real coordinates is $9n+O(L^3)$
by conditional cell §3. The resulting Gaussian meets
the input hypothesis of (2). For the output take
$P'$ projecting off the range of $B$, all discarded
coordinate rows, the image of the twelve constant
inputs under $B_*$ and all constant arrays of each
output type. The loss after the range of $B$ has
been removed is $O(L^3)$, independent of $\rho$.
This projection depends only on the exterior.
It annihilates gradient derivatives by gauge covariance
and constant-link derivatives on $w$ by translation.
Also $P'R_0=P'$.

The trial field therefore implies the event of (2)
on the smaller ball. Indeed after division by $\sqrt n$
the error is at most $C\epsilon^{13}/\sqrt n$, smaller
than the gap of the two square roots at coefficients
differing by $\epsilon$. Applying (4) and the tail
estimate proves the cell probability claim of §3.

## 5. Returning to the physical boxes

Tile a box $B$ by $L$-cubes, leaving at most
$4 L n_B/R\le \epsilon n_B/3$ sites for small $g$.
Put $M=n_B/L^4$ and $k=\lceil\epsilon M/3\rceil$.
For any $k$ specified cubes the probability of
$k$ smooth failures is at most $(C\epsilon^2)^k$
by successive conditioning. Every other specified test
is fixed when the free links of a cube vary. The union
bound, using $k!\ge(k/e)^k$, gives

$$
       \Pr\{\text{at least }k\text{ smooth failures}\}
       \le (C e M\epsilon^2/k)^k
       \le \exp(-c\epsilon^9 n_B).
$$

The small fraction in this binomial estimate is needed
because the failure probability in (2) is polynomial.

At least $k$ nonsmooth cubes require at least $k$
distinct internal faces of chord above $\epsilon^{44}$.
Use the [rough face comparison §2](wilson_covariant_edge_dec13.md)
**be16e92015dd5c80f91023adca936f9ce0fb6647**
with the new threshold. Restrict all internal box links
to chord at most $g$ in the denominator. The Haar cost
per link is at most $C(1+|\log g|)$ in the logarithm.
All internal actions cost $C g^2 n_B$ before division,
and the touching boundary actions at most $C n_B/R$.
The ratio of the auxiliary weights costs at most
$8\epsilon^{-4}n_B$ in the logarithm. Hence the log
probability per site is at most

$$
 -c\epsilon^9\epsilon^{88}/g^2+
 C\big(1+|\log g|+1/(R g^2)+\epsilon^{-4}\big)
 \le -c_{\rm rough}\,\epsilon^{-103}.
$$

Indeed $1/(R g^2)\le2\epsilon^{-101}$. The positive constant
on the last right side is independent of the test coefficient.

Off these two events the cubes with the strict lower
bound cover all but $\epsilon n_B$ sites. If the box
test failed, take a trial field at its minimum. For
the scalar length $h(x)=|v(x)|$ and its mean $\bar h$,
the edge variance bound of residual boxes §2 gives

$$
 \|h-\bar h\|_2\le4\sqrt{c'}\,R g\sqrt{n_B}
                 \le4\sqrt{c'}\,\epsilon\sqrt{n_B},
                 \qquad \bar h\le1 .
$$

The missing fraction of squared norm is at most
$(\sqrt\epsilon+4\sqrt{c'}\epsilon)^2\le2\epsilon$
eventually. All retained cube outputs are disjoint
subsets of the box outputs. Choose $C_*>C_2+1+2\alpha_*$.
Then $(\alpha_*-(C_2+1)\epsilon)(1-2\epsilon)>c'$.
Summing the cell lower bounds contradicts failure.
This proves (1), absorbing the sum of exponential
bounds since $\epsilon^9 R^4\to\infty$.

Finally untwist any scalar seam phase inside each box.
For the union of any collection $S$ covering all failed
boxes, write $P_S$ for its site projection with all spin
and color slots. The deterministic conclusion in the
original normalization is

$$
 \boxed{\displaystyle
 \operatorname{Re}D_0+\rho D_0^\dagger D_0+c'g^2 P_S
                                               \ge c'g^2 1 .}        \tag{5}
$$

The projection supplies the missing bound on the covered
boxes. The original operator and its integrations are
unchanged. Applying (5) to the signed vacuum still
requires the auxiliary weight and its removal.

[Exact checks](check_wilson_moving_cell_dec15.py)
test incidences, projected contraction, stationarity,
scales, entropy and the two losses.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
