# The complete Wilson forest in the signed integral with every terminal link

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Inputs on main
**5499556fc6ed37878882ba07fe82be77ec0047fc**.

## 1. The fixed outputs and the density

Use the [Wilson block (1)–(4),(9)–(10)](../stage30_20261124/wilson/exact_blocking.md),
blob **e002bf79664cbee709479407f7ae9a9728935fc1**, with
$N=nb$, $b=3^j$, $n\ge2$ and $\beta=4/g^2$ with
$\beta/\log N$ in a compact positive interval. Keep the periodic
fundamental links, one full adjoint Majorana field, negative fermion
exponent, divisor $\operatorname{Pf}(C)$ and real $m\in J$ for any
compact $J\subset(-1,\infty)$. Write $I^\eta$ for the original
unnormalized integral with signs $\eta$ and $Z_\eta=I^\eta[1]$.
In particular $Z_1$ has antiperiodic time and periodic spatial spin,
and $Z_4$ has four antiperiodic signs. The bounds below keep the
spin $\eta$ of the numerator, including the physical choice.

The full mean $b^{-1/2}Q_b\lambda$ has twelve components at each
terminal site. A component in cell $X$ is
$$
 b^{-5/2}\sum_{\substack{x\in bX+\{0,\ldots,b-1\}^4\\
                       \mathrm{fine\ sites}}}
 \big(\operatorname{Ad}(U_{\rm root\leftarrow x})\lambda_x\big)
                      _{\rm component}.                            \tag{1}
$$
The transport includes every time-first ternary digit and all seam
signs. For any ordered list $I$ of $p$ such components, write $H_I(W)$
for the density relative to product probability Haar $dW$ of **all**
$4n^4$ terminal edge products, using $I^\eta$ with this insertion
divided by $Z_4$. Write $\bar H_I=\int H_I\,dW$. Densities are
continuous by solving the last link on every edge, even at a singular
fermion matrix. We estimate the signed coefficients after the full
integration over the remaining variables.

For each fixed even $p\ge2$ there are $C_p,A_p,c_p>0$ such that for
all sufficiently large $N$, $b\ge A_p\beta$, uniformly in locations,
signs and the mass above,
$$
 \boxed{\begin{aligned}
 |\bar H_I|&\le C_p\beta^{C_p} b^{-p/2},\\
 \|H_I-\bar H_I\|_\infty
 &\le C_p\beta^{C_p}b^{-p/2}
 \left[b^{-4}+(1+C_p e^{-c_p b/\beta})^{4n^4}-1\right].
 \end{aligned}}                                                      \tag{2}
$$
If $o$ cells carry an odd number of entries, the first bound gains
$b^{-2o}$. For $p=0$, $\bar H_\emptyset=Z_\eta/Z_4$ and the
second bound holds with only $(1+C e^{-c b/\beta})^{4n^4}-1$ by
[graph densities (1)](wilson_graph_density_dec12.md), blob
**66b8900755fb43a4064e431083dc75be2421767d**.
Odd degree vanishes by parity. We give the proof including repeated
endpoints. The factor for conversion to thermal units is $Z_4/Z_1$.

## 2. Geometry before the gauge integration

Work in the lift of one cell with root zero. Read the coordinates of
$x$ in base three from the highest place down. At place $3^i$ move
by the digit times $3^i$ along each axis in order $0,1,2,3$.
These are precisely the paths in the iterated coisometry. Every prefix,
even one stopped inside a move, is the path to its endpoint. Indeed
complete digits above $i$ are unchanged. For a partial move of length
$r$ the digit is $\lfloor r/3^i\rfloor$ and its entire lower remainder
is on that same axis. The other coordinates have zero lower digits.
Thus paths meeting at a vertex have identical prefixes. Include the
four straight paths from zero to the four next roots, keeping the
last vertices as separate leaves in this cell. No other cell uses
their bonds. This convention does not separate physical variables at
a common root. It only leaves matrix indices at the ends of the paths.

In a cell with $p_X>0$ selected entries retain just the paths to their
$p_X$ sites and the four terminal paths. Mark the root, all terminal
leaves, every selected site, and all branching vertices of this tree.
Between successive marks call the path an arm. There are at most
$2(p_X+4)$ arms, since an unmarked leaf is impossible and the number
of vertices with at least two children is at most the number of
leaves minus one. Sites at the root or at branch vertices cost no
additional edges. The arms use disjoint bonds.

An arm of length $L>0$ consists of at most
$2+4(1+\lfloor\log_3 L\rfloor)$ straight pieces. Keep individual
digit moves with positive length, possibly truncating the first
and last, and keep a terminal straight arm in one piece. The complete
moves at a place use at most eight times the place value in total.
Consequently for any $D\ge1$ the pieces shorter than $D$ have
total length at most
$$
         2D+8\sum_{\substack{i\ge0,\ 3^i<D\\\mathrm{digit\ places}}}
                            3^i\le14D .                             \tag{3}
$$
In particular, neither the number of branching vertices nor a loss
per pair of marks depends on the depth of the forest.

## 3. Removing the common transports

Take a Fourier entry with doubled spin $l_e$ on each positive
terminal edge $e$, using the conjugate representation for a conjugated
entry. For a given tuple of fine sites first expand the component
indices of (1), leaving unit deterministic site rows at the ends.
On a single arm the product of matrices on it acts in the tensor
product of one adjoint for every selected path using the arm and
the terminal representation if present. There is at most one
terminal path on it. Use the unitary spin decomposition **once**
for that entire arm. Its matrix is then a direct sum of ordered
transports, trivial blocks being identities.

More explicitly, if $q$ selected paths use the arm and a terminal
edge of label $l$ is present (take $l=0$ otherwise), the dimension
is $3^q(l+1)$ and each output label $l'$ satisfies
$$
                         l-2q\le l'\le l+2q.                        \tag{4}
$$
These follow by $q$ applications of the spin product with the
triplet. Expanding the two change-of-basis matrices and the endpoint
indices at marks costs at most a fixed power of $3^p(l+1)$ per arm
by counting indices, since every unitary entry has modulus at most
one. Use a tensor product basis at each arm end, and sum the shared
indices at the marks. This costs at most two original basis indices
and two decomposed basis indices per arm, besides the fixed site
and outer indices. A nontrivial output contributes one ordered
matrix entry. Expanding it at its straight pieces costs
$(l'+1)^{k-1}$ for $k$ pieces. A trivial output has **no** such cost.

Retain the invariant contractions at marks until the labels have
been chosen. At an internal mark the outgoing tensor factors and
any ending triplets give exactly the incoming tensor product, up to
permutation. The change of basis is therefore an intertwiner. A
nonzero term cannot have just one incident nontrivial representation
there, counting also each site triplet. Indeed a nontrivial irreducible
has no invariant vector. This assertion does not constrain the open
indices at the root or at a terminal leaf. Taking absolute values of
individual changes of basis before this selection would lose the
assertion. Below we estimate only the surviving label assignments.

## 4. The length estimate, including arbitrarily large Fourier labels

Call an arm active if $l'>0$. For the cells with sources let $\Lambda$
be the sum of active lengths. Before summing positions the following
estimate holds for each surviving choice, with the number of choices
included in the bound. Products on the right use the original terminal
labels. Take
$$
 {\cal E}=\{e:\ p_X=0\ \text{at its starting cell},\ l_e>0\}
 \ \cup\
 \{e:\ p_X>0\ \text{at its starting cell},\ l_e>4p\}.
$$
In $Z_4$ units the cost, before the factor $b^{-5p/2}$, is at most
$$
 C_p\beta^{C_p} e^{-c_p\Lambda/\beta}
 \prod_{\substack{e\in{\cal E}\\\mathrm{terminal\ edges}}}
                 (l_e+1)^{C_p}e^{-c_p b l_e/\beta}.                 \tag{5}
$$
Here one can sum over the bounded-label choices using the largest
bound, or keep them separately.

To prove (5) apply [graph densities (3)](wilson_graph_density_dec12.md)
to all active straight pieces together with nontrivial edges in the
untouched cells. These pieces are bond-disjoint. Put
$s=\beta^{-221/220}$ and $D=A\beta$ at that estimate's threshold.
For label $l'>0$ on a piece of length $d$, in addition to the common
row cost $(C\sqrt\beta)^p$, the log price is
$$
   Cs d+
   \begin{cases}
      (d/N)\log(l'+1),&d<D,\\
      -c d l'/\beta,&d\ge D .
   \end{cases}                                                       \tag{6}
$$
The $Csh$ term for $h$ rows of the underlying
[reflection bound](wilson_straight_reflections_dec12.md) is included
in $C^p$. No trivial arm enters the length cost.
For bounded terminal labels $l\le4p$ all labels are at most $6p$.
By (3) the log price of each active arm, including the expansions
at its turns, is at most
$$
 C_p+C_p\log(1+L)+CsL-cL/\beta
 \le C'_p(1+\log\beta)-cL/(2\beta)
$$
for large $\beta$. Here $\beta s\to0$ and
$\log(1+L)\le\log\beta+\log(1+L/\beta)$.
There are at most $10p$ arms in the touched cells.

For $l>4p$ in a touched cell, every arm on its straight terminal
edge has $l'\ge l/2$ by (4). At most $10p$ short pieces can occur
on it and their total length is at most $10pD$. Take
$b\ge20pD$. The long pieces give at most $-c b l/(4\beta)$
in (6) before paying $Csb$. The short-dimensional cost and
the changes of basis use at most $C_p\log(l+1)+C_p$. Pay a fixed
fraction of the gain for the $b$ units in $\Lambda$. In untouched
cells every nontrivial terminal product is a single long piece.
This proves (5), decreasing $c_p$ once for all.

For the uniform density, Fourier inversion costs at most
$(l_e+1)^3$ per edge, including matrix entries and dimension.
The sum for a large label in a touched cell is bounded by
$C_p e^{-c_p' b/\beta}$ by summing a polynomial against the
geometric series, as $b/\beta\ge A_p$. The same bound holds for
any nontrivial label in an untouched cell. The bounded labels
in the at most $4p$ touched edges cost only a constant depending
on $p$. All these estimates are absolutely summable, so the series
represents the continuous Haar density everywhere, by uniqueness
of Fourier coefficients on the finite compact product.

## 5. Counting the mobile positions

For a choice in a touched cell erase the inactive arms. Include
isolated marks. A component of what remains with exactly one
selected site occurrence must contain the root or a terminal leaf.
Indeed, away from these fixed vertices a tree of at least one edge
needs at least two leaves. Each leaf would need a site occurrence
by §3. An isolated vertex with just one site occurrence is itself
forbidden by the same intertwining rule. Multiple occurrences at
the same vertex are counted separately. Thus each component
containing occurrences and no fixed vertex has at least two.
Every vertex in a component with a fixed vertex is within path
length $\Lambda$ of a fixed vertex, and all sites in any one
component lie within distance $\Lambda$ of its first occurrence.

For total length at most $T\ge0$, partition the $p$ ordered
occurrences into those components and designate one fixed vertex
when appropriate. This has at most $C_p$ choices. Each component
without a fixed vertex has at most $b^4$ choices of first position.
For each remaining position, or every position in an anchored
component, the number is at most $(2\lfloor T\rfloor+1)^4$.
The count is therefore bounded by
$$
 C_p(1+T)^{4p} b^{4u},\qquad
 u\le\sum_{\substack{X:\,p_X>0\\\mathrm{cells}}}
        \lfloor p_X/2\rfloor=(p-o)/2 ,                              \tag{7}
$$
where $u$ is the number of unanchored components containing sites.
This counts possible tuples by a union bound. The tree and its
marks are determined by a tuple. Multiplicities of the surviving
representation expansions were paid in (5).

If a terminal label in a touched cell is nonzero, the last bond
of that edge is active, since it carries only the terminal
representation. Follow its component towards the root. If the
root is reached then $\Lambda\ge b$. Otherwise there is a site
occurrence in this component. In fact another terminal leaf in
the same cell is accessible only through the root, and an
unmarked end without a site is forbidden. For $\Lambda<b$ at
least one occurrence is therefore anchored. For even $p$,
$u\le\lfloor(p-1)/2\rfloor=p/2-1$ in this case. This is the
source of the additional $b^{-4}$ in (2).

Sum (5) on the intervals $q\beta\le\Lambda<(q+1)\beta$ for
integers $q\ge0$, using (7) with $T=(q+1)\beta$. The series
$\sum_{q\ge0\ {\rm intervals}}(q+2)^{4p}e^{-c_p q}$ is finite.
For $\Lambda\ge b$ reserve half the exponential as
$e^{-c_p b/(2\beta)}$. With zero terminal labels the remaining
power including (1) is
$$
          b^{-5p/2} b^{2(p-o)}=b^{-p/2-2o}.
$$
A nonempty set of labels in untouched cells instead costs the
product bound of §4 minus its empty term. If all labels in
untouched cells vanish, a nonconstant term has the anchored
gain or the reserved exponential. Enlarging the constants
gives (2).

The estimates sum signed coefficients of the original polynomial.
The row bound used in (6) is an undivided complementary minor
estimate after reflection. The argument has no inverse of the
fine Dirac matrix and retains saturation at a zero of the vacuum.
It gives no bound on the variation of the original signed integrand
before integration over the fine links.

[Exact checks](check_wilson_forest_graph_dec19.py) test the prefix
and arm assertions, singlet selection, anchored counts and Fourier
tails.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
