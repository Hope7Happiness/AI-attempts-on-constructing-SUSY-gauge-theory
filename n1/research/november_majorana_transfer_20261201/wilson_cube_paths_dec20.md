# Transport through both kinetic half steps near static charges

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**4cc6811a73ec4b481b9fa2ce27d9e199f4e9358e**.

Use [local flatness (4)](wilson_cube_flatness_dec20.md) at
**dc49e9c9dab9c0cbcd6b82a14e43a429e8045e79** with its signed
Wilson law, same periodic spatial spin, thermal period and side
$N$, all original gauge projections, $\beta,m,S$ and $\epsilon_N$.
Let $h=1/\beta$ and $u=(h+\epsilon_N)^{1/2}$, setting
$\epsilon_N=0$ at a parity-constrained or global maximizer.
On the kinetic cut put
$$
 W(X)=K^{1/2}XK^{-1/2},\qquad V(X)=K^{-1/2}XK^{1/2},\qquad
 \|X\|_{S,k}^2=\langle X^\dagger X\rangle_{S,k}
$$
as in [static transport §1](wilson_static_transport_dec19.md).
The norms use the full output before a possible restriction.

For a simple spatial path of length $1\le L\le u^{-1/2}$ let
$P$ be its real orthogonal adjoint product. The bonds are
distinct and only the endpoints may coincide. We prove
$$
 \boxed{\displaystyle
 \sum_{\substack{i,j\\\mathrm{adjoint\ entries}}}
 \left(\|W(P_{ij})-P_{ij}\|_{S,k}^2
       +\|V(P_{ij})-P_{ij}\|_{S,k}^2\right)
                \le C(\epsilon_N+L^2 u^2).}                          \tag{1}
$$
The bound includes a path with one end at a specified static
charge. No translation invariance or near-identity assumption
on the path product is required.

## 1. Total squares

Write $w$ for the sum of the nine squares of $W(P_{ij})$
without subtraction and $v$ for the corresponding sum for $V$.
Appending $P/\sqrt3$ as a column is an isometry with one
additional adjoint at each end. It commutes through $B$.
[Static sectors (3)](wilson_static_sectors_dec20.md) gives
$$
       w\le 3\,\tau_{S+x+y}/\tau_S\le 3+C(\epsilon_N+1/N).            \tag{2}
$$
Here $x,y$ are the endpoints. Use the two adjoint additions
of local flatness §2, also if $x=y$. For a general bounded
spectator tensor the absolute log cost per added adjoint
tends to zero uniformly. At a maximizing irreducible list
the new tensor is the sum of at most nine lists in the
same parity class. We next prove
$$
                              |v-w|\le C L h .                       \tag{3}
$$

For a real entry $X$, $V(X)=W(X)^\dagger$ on the harmonic
core. In $W(P_{ij})W(P_{ij})^\dagger$ commute the two
lines bond by bond. In detail, expand their two matrix
products with separate intermediate color indices. Operators
on distinct bonds commute. At each bond the two entries are
of the form $W(X)W(Y)^\dagger$. Write this as the reversed
pair plus the commutator. The term without commutators
reassembles to $W(P_{ij})^\dagger W(P_{ij})$.

On a specified nonempty set of $k$ commutator bonds first
cut their input labels to $l_e\le A\beta$ with $A$ large fixed.
The commutators with these right projections have norm at most
$C_Ah$ by [kinetic (1)](wilson_forest_kinetic_dec19.md) with
doubled spin two. They act on bonds disjoint from the remaining
intervals, whose number is at most $k+1$. Fixing the adjacent
matrix indices costs at most $3^{4k+4}$ choices. On either
side of this middle product the surviving entries are
$W(X_1\cdots X_b)$ or its adjoint, $b\le k+1$, for specified
entries $X_i$ of the interval products. Their squared kinetic
readings in the Cauchy–Schwarz bound are at most $C^b$.
Indeed append all these adjoint matrices divided by
$\sqrt3$ by one isometry and keep just one squared component
after (2). Each vertex receives at most two additional adjoints
since the original path is simple. Even with arbitrarily many
intervals, telescoping the bounded ratios for single additions
at the enlarged cap costs at most $C^b$. Thus a given set
contributes at most $C(C'h)^k$. The sum is bounded by
$C[(1+C'h)^L-1]\le C''Lh$.

Here is the error of the right projections. Resolve the
maximum input label on the $L$ path bonds as an integer $a$.
On the corresponding block each term before summing the
indices is bounded by
$$
                [C(1+(a+4)/\beta)]^{C L} .
$$
Indeed the adjacent ratios in kinetic §1 give this bound
for two fixed-band factors per bond, also in reversed order.
Expanding the commutators and the input projections on the
other bonds preserves the bound with enlarged $C$. At most
$C^L$ terms arise including all choices of the commutator set.
For a discarded term the maximum exceeds $A\beta$.
The thermal probability of that block is at most $C L e^{-ca}$
by [static multiplicity (2)](wilson_static_multiplicity_dec14.md)
and [transport §2](wilson_static_transport_dec19.md).
Use its square root to bound the reading of the operator
times the input projection by Cauchy–Schwarz.
Since $L\le\beta^{1/4}$, the logarithm
$C L[1+\log(1+(a+4)/\beta)]$ is at most $ca/4$ uniformly
for $a>A\beta$ at large $\beta$. Summation gives an error
at most $C'e^{-c'\beta}$. The same bound justifies the
harmonic limits at fixed cutoff. This proves (3).

## 2. A centered comparison

For every real entry $X$,
$V(X)^\dagger W(X)=W(X^2)$. Hence orthogonality of the
ordinary matrix gives
$$
 \sum_{\substack{i,j\\\mathrm{adjoint\ entries}}}
       \|W(P_{ij})-V(P_{ij})\|_{S,k}^2
                     =w+v-6\le C(\epsilon_N+Lh).                   \tag{4}
$$
We give the additional argument needed to compare with ordinary
multiplication. For a single bond $e$, let $P_e$ denote the
adjoint matrix acting on a moving three-component column.
In the coupled Casimir bands of
[static transport §3](wilson_static_transport_dec19.md)
we can write
$$
        W(P_e)=P_e R_e,\qquad V(P_e)=P_e R_e^{-1}.
$$
The positive $R_e$ commutes with the input label $l_e$
and has eigenvalues $\sqrt{\lambda_{l'}/\lambda_l}$
on changes from $l$ to $l'$ with $|l'-l|\le2$.
The adjacent bounds give
$$
 \|R_e^{\pm1}\|_{l_e=l}\le e^{C h(l+1)},\qquad
 \|(R_e^{\pm1}-1)\xi\|\le C h\|(1+l_e)\xi\|
      \quad\text{for input supported on } l_e\le 2\beta .            \tag{5}
$$
The first inequality holds for every label.

Let $D,D'$ project to the sum of $l_e+1$ over path bonds
at most $\beta,2\beta$, respectively. On $D'$ telescope the
transformed product with transformed factors on the left and
ordinary factors on the right. At each remaining bond write
$$
 W(P_e)=\big(W(P_e)e^{-C h(l_e+1)}\big)e^{C h(l_e+1)}
$$
and likewise for $V$. The bracket is a contraction by (5).
The right exponential commutes with every other bond's
factors, so the remaining product has norm at most $e^{2C}$
on this input. Each bond occurs once. The ordinary factors
are unitary on the column and commute with the current label.
Hence for $X=W$ or $V$, by (5) at the current bond,
$$
 \sum_{\substack{i,j\\\mathrm{adjoint\ entries}}}
       \|[X(P_{ij})-P_{ij}]D'\|_{S,k}^2
   \le C L h^2 \sum_{e\ {\rm on\ path}}
                       \langle(1+l_e)^2\rangle_{S,k}
   \le C' L^2 u^2 .                                                  \tag{6}
$$

The omitted probability at
threshold $\beta-2L$ is bounded by $C L^2u^2$ by the
second moment of the label sum and Cauchy–Schwarz. A path
matrix entry changes the sum by at most $2L$.
Use $D$ now on the **output**. On that output the difference
of either transform and the ordinary entry costs at most
$C L^2 u^2$ in summed squared norm by (6) with $D'$.
On its complement the ordinary entry costs at most
$C L^2u^2$ in the same squared norm. To control both
transformed tails we use a lower bound for their combined
norm on $D$:
$$
 \begin{aligned}
 &\sum_{\substack{i,j\\\mathrm{adjoint\ entries}}}
       \big(\|DW(P_{ij})\|_{S,k}^2+\|DV(P_{ij})\|_{S,k}^2\big)\\
 &\hspace{15mm}\ge
 2\operatorname{Re}\sum_{\substack{i,j\\\mathrm{adjoint\ entries}}}
    \langle V(P_{ij})^\dagger D W(P_{ij})\rangle_{S,k}
             \ge 6-C L^2 u^2 .                                     \tag{7}
 \end{aligned}
$$
Indeed on input sum at most $\beta-2L$ the summed operator
in the last line acts as $3$ times identity by the exact
product in (4). On input sum above $\beta+2L$ it vanishes.
On the intervening band it and its difference from $3$
are bounded by a constant by the exponential factorization
on $D'$, using also the left output of the two factors.
The difference has input and output sums above $\beta-6L$
by the band changes, so its reading is bounded by a constant
times the probability above this last threshold, also at most
$C L^2u^2$. This proves (7) even with off-diagonal entries
in the kinetic state. Subtract (7) from the total upper
bound $w+v\le6+C(\epsilon_N+Lh)$ and use (6). Since
$Lh\le L^2 u^2$, this proves (1).

The [exact checks](check_wilson_cube_paths_dec20.py) cover
the matrix ordering, commutator expansion and projections
in a kinetic state with off-diagonal entries.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
