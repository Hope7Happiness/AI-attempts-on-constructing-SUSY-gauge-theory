# Coincident Wilson current products with square-summable spatial profiles

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 with C18 and current interfaces. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **f05edd12652ce05f09b14cd6e60ed7b399e4714e**.
[Static-sector bound (1)](wilson_static_iteration_dec12.md)
**8195a4f55ea6d3fab9a95a95048a2cb3b71e135d**.
[Temporal placements](wilson_temporal_products_dec12.md)
blob `a969bf6b875f832b55075eabd00533b7b8161232`.

## 1. All times with no spatial counting loss

Keep the [original Wilson family](wilson_all_periods_dec12.md)
at all integers $N\ge36$, on the $N^4$ torus, with
$4\le\beta=4/g^2\le B_0\log N$, $m\in J\Subset(-1,\infty)$
real. Use periodic gauge and spatial spin variables, antiperiodic
time spin, the negative Majorana exponent and $d_C\lambda$.
Let each $O_i(t,x)$ be a fixed component of the full
[Wilson supercurrent or clover–gluino probe](../stage30_20261124/wilson/ward/current_and_ward.md)
divided by $g$, with the original four leaves and spin factors.
For a spatial profile $f_i$ put

$$
 O_i(t,f_i)=\sum_{x\ \mathrm{spatial\ sites}} f_i(x)O_i(t,x),
 \qquad \sum_{x\ \mathrm{spatial\ sites}}|f_i(x)|^2\le1.
$$

Profiles may be complex and chosen after fixing all center
times. For fixed $k\ge1$ the original ordered, normalized
expectation satisfies, for each $\epsilon>0$,

$$
 \boxed{\displaystyle
 \left|\langle O_1(t_1,f_1)\cdots O_k(t_k,f_k)\rangle_m\right|
       \le C_{J,k,\epsilon}\,\beta^\epsilon
                  \left(\sqrt\beta+\frac{\log N}{\sqrt\beta}\right)^k .}
                                                                         \tag{1}
$$

The constants also allow $B_0$ and the specified readouts.
All coincidences and shared temporal leaves are included.
In particular if $\beta/\log N$ lies in a compact positive
interval the bound is $C_{J,k,\epsilon}\beta^{k/2+\epsilon}$.
The purpose of (1) is to control the exceptional time tuples
with arbitrary profiles, including $f_i(x)=N^{-3/2}$.
Summing the [pointwise contact bound](wilson_pointwise_contacts_dec12.md)
in absolute value would cost up to $N^{3k/2}$.

## 2. Bounds at a kinetic cut

Use $K,B=vF,G=B^{1/2}K^{1/2}$ in the original normalization,
with the static sectors $R$ of the static-sector bound, including
$R=1$. Here $v$ is the spatial Wilson weight, $F$ the canonical
Fock density. On the kinetic cut write $c_i,c_i^\dagger$ for
the site annihilators and creators, with index $i$ including spin
and color. For each site $x$ take a bounded linear combination
$X_x$ of the contracted rows

$$
        \sum_{j\ \mathrm{colors}} c_{x,\alpha,j}D^j/\sqrt\beta,
        \qquad
        \sum_{j\ \mathrm{colors}} c_{x,\alpha,j}^\dagger D^j/\sqrt\beta
                                                                         \tag{2}
$$

where $\alpha$ labels a canonical spin component, $D^j$ is a
left derivative on an outgoing or a right derivative on an
incoming spatial link at $x$ with generator $-i\sigma_j/2$.
The terms intertwine at that site and extend by the identity
on all static indices. They preserve the entire tuple of
bond labels. For $X(f)=\sum_{x\ \mathrm{sites}} f(x)X_x$
and fixed doubled label tuple $(l_e)$,

$$
 \begin{aligned}
 \|X(f)\|^2,\ \|X(f)^\dagger\|^2
 &\le \|\{X(f),X(f)^\dagger\}\|\\
 &\le C\sum_{x\ \mathrm{sites}}|f(x)|^2
                  \sum_{e\ni x\ \mathrm{bonds}}\frac{(l_e+1)^2}{\beta}.
 \end{aligned}                                                         \tag{3}
$$

Use the anticommutator $AB+BA$. At distinct sites the
fermionic anticommutators vanish and the derivatives commute,
including left and right actions on a common link. At one
site use the spin bound on each generator. This proves (3)
also for complex $f$. Consequently on any indicated sector
and for a product $Y$ of $a$ such sums in any fixed order,

$$
 \|Y G_R^\dagger\|_{2N}+\|G_R Y\|_{2N}
    \le C_a\left(\sqrt\beta+\frac{\log N}{\sqrt\beta}\right)^a
                         \|G_R\|_{2N}.                                \tag{4}
$$

Keep all labels at most $L=\lceil A(\beta+\log N)\rceil$
first. On a shell of maximum label $u>L$ the norm of $Y$
is at most $C_a((u+1)/\sqrt\beta)^a$. By
[static iteration (4)](wilson_static_iteration_dec12.md)
with no removed hops, the $2N$-norm of $G_R$ restricted to
the shell costs at most $C N^3e^{-cu}$ relative to its full
norm, using the union over $3N^3$ bonds. Increase $A$ so
$N^3 e^{-cu/2}\le1$ there and sum. Take adjoints to obtain
the other order. All these are bounds on products with $G_R$
or its adjoint, with no angular cutoff in (1).

## 3. Odd sums in the joint coherent map

We need a multiplication estimate at each fixed spatial
configuration. In the full coherent integral, all annihilation
rows are placed to the left of $F$, all creation rows to the
right, with their original Grassmann sorting signs. Upon
normalizing by $F^{-1/2}$ on each side, each of the rows
becomes

$$
       a_i=F^{-1/2}c_i F^{1/2}\quad\text{or}\quad
       a_i^\dagger=F^{1/2}c_i^\dagger F^{-1/2}.
$$

The [canonical source metric (4)–(8)](../team_20261124/c14/canonical_source_metric_20261125/proof.md)
gives uniformly bounded norms, zero like-type anticommutators
and

$$
 \{a_i,a_j^\dagger\}=M_{ij}\,1,\qquad
 |M_{ij}|\le C_J e^{-c_J\,{\rm dist}(x_i,x_j)} .                      \tag{5}
$$

Here $M$ is the inverse spatial Wilson matrix in that source,
$x_i$ the site of the row, and distance is the periodic graph
distance. Indeed in its geometric expansion at $4+m$ each
power has norm at most $(3/(4+m))^n$ at order $n$, and does
not connect distance greater than $n$.

Consider finitely many blocks of an **odd** bounded number
of canonical rows in a bounded neighborhood of each center
$x$. Allow finite sums of these monomials with bounded scalar
coefficients, including link dependence. Sum each block against
its own profile as above. Allow also finitely many fixed rows
with no sum. In the **joint** normalized coherent map this
has operator norm at most a constant depending only on the
fixed counts, supports, coefficient bounds and $J$.

Here is the calculation. For one block of the transformed
operators in any fixed order, denote its word by $A_x$.
Moving its odd list past the adjoint list for $y$ cancels
the uncontracted term in $\{A_x,A_y^\dagger\}$. Every other
term has at least one cross anticommutator in (5). Therefore

$$
 \|\{A_x,A_y^\dagger\}\|\le C e^{-c\,{\rm dist}(x,y)},\qquad
 \left\|\sum_{x\ \mathrm{sites}} f(x) A_x\right\|\le C .
                                                                         \tag{6}
$$

For the second bound square as in (3) and sum the kernel
by displacement, using
$\sum_{x\ \mathrm{sites}}|f(x)f(x+z)|\le1$.
For several blocks, first sort the transformed operators
back into block order by adjacent interchanges, keeping
all anticommutators generated in this operation. A term
with no contraction has the product bound from (6).
Each contracted pair of rows supplies a scalar bounded by
the kernel in (5). In the graph on blocks joined by these
contractions, sum a connected component with two or more
summed blocks absolutely. If it has no fixed block, keep a
spanning tree, bound all but two neighboring profiles by
one and sum leaves up to this pair. Use the displacement
estimate for the last edge. With any fixed block use that
one as root and sum the other sites with profiles bounded
by one. Internal contractions in a lone block leave its
parity odd and are absorbed in (6). Isolated summed blocks
can each be summed in their actual position in the word
by linearity. All signs here come from the two specified
sortings. In particular no equality of the joint map to a
product of normalized separate maps has been assumed.

## 4. Keeping every temporal contact

Expand each current into a leaf, a color contraction and a
canonical gluino component, keeping its original constants.
The number of types is bounded for fixed $k$. It suffices to
work at $N$ larger than a fixed multiple of $k$ so the time
seam can be moved into an unused interval, keeping the actual
spin signs. For bounded $N$ the finite-dimensional Berezin
coefficients are integrated on a compact gauge space and the
continuous thermal partition is strictly positive on the
compact parameter range, so the bound extends to those $N$.

Join two labels when their spatial centers have graph distance
at most ten, irrespective of their times. A connected component
of at least two sites in this graph costs a bounded absolute
spatial sum of the profile product. Indeed keep a spanning
tree and sum as in (6), using the finite neighborhood indicator
in place of exponential decay. This uses distinct **labels**,
even if their sites coincide. There are finitely many possible
graphs. Fix all positions of these nonsingleton components
for the operator estimate.

For those positions use the unmodified [temporal-link
rule and joint slice map](wilson_pointwise_contacts_dec12.md),
including all coincident leaves on each shared transition.
Each temporal plaquette has two fundamental temporal matrices,
hence a bounded cluster of even total doubled spin in the
corresponding static space. Products keep those factors,
including at repeated sites. The unscaled link matrices cost
a constant, and the factor $1/g$ costs $\sqrt\beta/2$ per
current. Spatial leaves there are treated by the same scalar
bound. The fermion rows are fixed rows of §3.

Each singleton with a spatial leaf contributes a bounded
one-row block in §3 after taking out $\sqrt\beta$. For a
singleton temporal leaf the marked bond is private, since
all other centers are farther than ten away. In particular
there is no second hit on its kinetic kernel. The
[temporal clover calculation (1)](../wilson_temporal_clover_sources/README.md)
expresses that individual leaf as a derivative at the central
slice. More explicitly, differentiating $k=e^{-\beta(1-q_0)}$
with respect to the appropriate endpoint of a link gives
$\pm\beta q^j k/2$ for the imaginary quaternion coordinate
$q^j$. The factor $q^j/(2g)$ gives the term with
$1/(g\beta)=1/(2\sqrt\beta)$. In transfer order the past
and future leaves use respectively the two placements of
the derivative, with the incoming right or outgoing left
generator in (2). This is exactly the expansion of the two
terms in the cited formula, including the sign from moving
a skew derivative onto the other kernel argument.

To check this with the other leaves present, take temporal
gauge off the seam. All private differentiated links are
distinct from the bonds of the remaining temporal leaf
kernels, so differentiation of the product there is the
product with precisely the indicated private kernels
differentiated. Spatial coefficients of other marks are
independent of these links as well. The derivatives commute
with the full convolution and its half powers. With the
color contraction at the original center they are intertwiners.
Consequently we may keep the static Haar projection for the
nonsingleton leaves. This argument uses temporal gauge only
in the interior, with the full final holonomy average.

Here are details of the slice reordering. For a slice with
joint coefficient $C_*$, write $L=K^{1/2}$. It occurs as
$L C_* L$ where $C_*$ contains all annihilators followed
by $B$ and the creators, and any spatial multipliers.
For a private derivative with scaled generator $d=D/\sqrt\beta$
there are terms $L d C_* L$ and $L C_* d L$. Move $d$ to
the left if its row is an annihilator, and to the right for
a creator. Use

$$
       C_*d=d C_*-[d,C_*],\qquad d C_*=C_*d+[d,C_*].                 \tag{7}
$$

For the terms with derivative outside, move its matching
annihilator to the far left or creator to the far right
through the like-type list, with its permutation sign.
It commutes with $L$ before the gauge projection. Thus the
contracted outer operators are precisely of the form (2).
For the commutator the derivative acts only on $B$. The
scalar term $d\log v$ is a bounded sum of link polynomials
times $\sqrt\beta$. The term $dF$ is the **joint coherent
insertion** of a bounded sum of row pairs on that bond times
$\beta^{-1/2}$, by differentiating the original quadratic
hopping action. It is inserted with all the original rows
in one coherent integral. Including the matching gluino,
these two alternatives are the one- and three-row blocks
of §3, after extracting at most $\sqrt\beta$.
Successive commutators with other private derivatives
hit different hopping terms and disjoint plaquette lists.
The product rule thus produces the same alternatives for
every such label. This argument never differentiates a
shared kernel by the one-leaf rule.

Consequently the ordered slice operator in each term has form

$$
         Y_{\rm left}\, G_{\rm left}^\dagger
                        H G_{\rm right}\,Y_{\rm right},               \tag{8}
$$

with $Y$ the products in §2 and $H$ the multiplication in §3,
including the fixed static matrices joining the two sets of
legs. Left and right refer to the actual static sectors at
the two cuts. The expression uses all signs of the original
Berezin permutation. They depend on the labels, row types and
times, and no spatial sorting convention is needed.

## 5. Restrictions on the sums

The estimates in §§2–3 used independent profile sums. The
singleton restrictions in §4 can be imposed exactly as follows.
For the fixed nonsingletons, set each remaining profile to zero
within distance ten of them. Expand the product over singleton
pairs of $1-\mathbf 1_{\{{\rm dist}\le10\}}$ in the **expression
(8)**. For any selected edges hold their incident positions
fixed, and pay their absolute profile sum by the spanning-tree
estimate. The remaining labels now have independent profiles
of norm at most one. Fixed positions are also allowed in (3)–(6)
by using point profiles. In this expansion (8) away from the
allowed singleton configurations is just its ordered algebraic
extension, with the same choices of commutator terms and factors.
The pair product cancels that extension identically on those
configurations. Actual collisions have already been assigned
their joint unexpanded kernel in §4. No equality to a product
of separate contact insertions is required there.

Apply (4) on each side of (8) and §3 in the middle. For the
whole trace there are exactly $2N$ factors of Schatten index
$2N$ and bounded middle matrices after the stated scalar costs.
At an empty step use $G^\dagger G$. The static factors on
each transition supply one $\|T_R\|_N$, and $Z_1=\|T_1\|_N^N$.
There are at most $k$ charged transitions. By
[static iteration (2)](wilson_static_iteration_dec12.md)
their combined extra cost is at most $C_{J,k,\epsilon}\beta^\epsilon$,
taking the exponent $\epsilon/k$ there. Every current has
paid at most one factor $C(\sqrt\beta+(\log N)/\sqrt\beta)$.
All sums over choices of graph, spin and expansion terms
have size bounded in terms of $k$. This proves (1).

The cost in (1) can grow. It suffices for time sets of
relative size $O(N^{-\delta})$ for fixed $\delta>0$ at
all fixed moment orders. It does not permit physical inverse
spacing factors of arbitrary degree.

[Finite checks](check_wilson_sheet_contacts_dec12.py)
test the two coherent orderings, contractions, private
derivatives and the restricted spatial sums.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
