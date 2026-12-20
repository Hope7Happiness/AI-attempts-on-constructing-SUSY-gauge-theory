# Mixed Wilson equation contacts with the full clover at both sources

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14, C18,
D02–D04, D10 and E10. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Base **5ec17423dfd5d7266368b0d05151777d0621b012**.
Inputs on this branch are [joint volume](wilson_joint_volume_dec20.md)
**ad621c8f53345da3d15357cefd0b6380f13bcffa**,
[local sheets](wilson_local_sheets_dec20.md)
**27af1d116a8101dca529ad2ed10e0a09c93fafda**, and
[clover squares](wilson_clover_squares_dec20.md)
**93146f2e39bff068e9fc9d71d1a92cac819f7648**.

## 1. Tests and answer

Keep the measure, spin structure, spacings $a=(36\cdot3^j)^{-1}$,
box sides $L=3^r$, periods $N=L/a$, $\beta=4/g^2=4\log N$ and
arbitrary real masses $m\in J\Subset(-1,\infty)$ of joint volume §1.
Take $j\to\infty$, $L\ge4R+4$ with
$a\beta^d\to0$ for each fixed $d>0$. Both the original joint
sequence $r=j$ and the iterated limit with $L$ first held
fixed satisfy these hypotheses. In the former case
$$
 a\beta^d=\frac{(4\log36+8j\log3)^d}{36\cdot3^j}\longrightarrow0 .
$$

In $I_{k,l,h}(\Phi)$ of joint volume take $k$ ordered equations
$D_W(m)\lambda$, then $l$ ordinary $\lambda$ and $h$ scalar
insertions. The respective factors per spacetime sum are
$a^{3/2}$, $a^{5/2}$ and $a^4$. Keep the full equation–equation
subtraction there at the actual links and the same smooth joint
test supported on $[-R,R]^{4(k+l+h)}$. For either fermionic
entry use one of the following covectors.

* A fixed spin covector and a fixed adjoint covector.
* A fixed spin covector and contraction in the adjoint metric
  with the full $F_{\mu\nu}/g$ at this anchor, $\mu<\nu$,
  in the original [prescription (4)–(5)](../stage30_20261124/wilson/ward/current_and_ward.md).
  Take finite linear combinations, including the spin readouts
  of $S_\mu/g,\chi/g,T_0/g$ on the ordinary leg.

For each scalar take one $P$ of clover squares §1, a metric
contraction of two specified clovers divided by $g$ each.
Call its value in clover squares (3) $\mathcal H_i$ for scalar
$i$. For one equation $i$ and ordinary row $j'$ take the spin
contraction with $C^{-1}$ in that order. To form $\overline c_{ij'}$
multiply it by the following color coefficient.
$$
\begin{array}{c|c}
\text{color slots}&\text{coefficient}\\ \hline
\text{two fixed covectors}&\text{their pairing by the inverse adjoint metric}\\
\text{one clover}&0\\
\text{two clovers}&\text{the value of clover squares (3) for these planes}
\end{array}
$$
These are bilinear contacts, without conjugation. With $\Phi_\pi$
setting ordinary anchor $\pi(i)$ equal to equation anchor $i$,
$$
 \boxed{\displaystyle
 \lim I_{k,l,h}(\Phi)=
 \begin{cases}
 (-1)^{k(k-1)/2}\left(\prod_{i=1}^h\mathcal H_i\right)
 \displaystyle\sum_{\substack{\pi\in S_k\\\mathrm{permutations}}}
 \operatorname{sgn}(\pi)
 \left(\prod_{i=1}^k\overline c_{i\pi(i)}\right)
                \int\Phi_\pi,&k=l,\\[1mm]
 0,&k\ne l .
 \end{cases}}                                                       \tag{1}
$$
The integral uses physical four-volume for each independent anchor.
The error is $o(1)\mathcal S(\Phi)$ with the seminorm of joint
volume §1, uniformly in the mass, at fixed orders, support and
bounded spin and color data. In particular the ordered mixed
contact with equal planes has the **positive** three-color
factor of clover squares (3) times the spin contraction.

## 2. The independent positions

At fixed links apply the left-tag identity
$$
 e^{\xi^T D_W C^{-1}\xi/2}Z(\eta,\xi;U)
                      =e^{-\xi^T C^{-1}\eta}Z(\eta;U)
$$
of [equation distributions (3)–(6)](wilson_equation_distributions_dec07.md),
blob **3e30c28545f76b2563ca8681e35fe39fafca7275**.
Both sets of covectors depend on links alone. Pull back the
quadratic subtraction by the same covectors before coefficient
extraction. For $k>l$ the coefficient vanishes. Otherwise pair
equation $i$ with ordinary label $j_i$ over all injections.
Move $j_1,\ldots,j_k$ to the front in that order, preserving
the remaining order. Multiply the sign by $(-1)^{k(k-1)/2}$.
Each pair gives $a^4$ and a single site with the spin
contraction above, times the **actual** color contraction.
In particular two clovers give the original quadratic $P$.
The $p=l-k$ unpaired ordinary rows retain the full polynomial
complementary minor. Odd $p$ vanishes. The identity uses no
inverse at a singular link.

For each injection there are $n=k+p+h$ independent anchors.
The case $n=0$ is the normalized unit. At fixed times use
the spatial Fourier expansion after restriction of joint
volume §3. Its absolute coefficient sum is bounded by
$C_{n,R}\mathcal S(\Phi)$ since the sum of
$(1+4\pi^2|\nu|^2/(2R+4)^2)^{-2}$ over $\nu\in\mathbb Z^3$
is finite. This seminorm takes the sup norms after up to one
$(1-\Delta_{\mathbf x})^2$ per surviving spatial variable
**on** each restriction, and includes the original gradient
sup norm. Restrict the spatial sums to the given cube.
Reserve one factor $a$ per time. The scalar profiles $w$
have $|w|\le a^3$, the ordinary profiles $f$ have $|f|\le a^{3/2}$.
Consequently $\|w\|_1,\|f\|_2\le C_R$ in counting norms.
Both $\sqrt{|w|}$ and $f$ satisfy local sheets (1) up to
a fixed multiple by its box count, since $a\beta\to0$.

## 3. Bound including all time coincidences

For every time tuple and Fourier term the spatially summed
reading before the time factors has absolute value at most
$$
                            C_{n,R}\beta^{2n}.                       \tag{2}
$$
Here and below constants also allow the fixed data and $J$.
We detail the order of the estimates since an absolute sum
of the ordinary profiles would lose a power of the spacing.

First rotate independently at every spacetime site in the
original Haar–Berezin integral. A mixed fixed-color and clover
contact leaves a single adjoint vector at that site, as does
an unpaired fixed-color gluino. The remaining insertions are
invariant. The rotations include both ends of every link,
including temporal ones. Integrate the product of the exposed
adjoint slots against site probability Haar. At each occupied
site this is the norm-one projection on invariants, or zero
for a singleton. Group these exposed labels according to
their common sites. Keep their projected tensors intact.

Sum scalar positions absolutely with their $\ell^1$ costs.
For groups touching a mixed scalar the unpaired fixed-color
positions there are prescribed. In every other nonzero group
of exposed labels at least two ordinary positions coincide.
For these two sum the absolute product of the two profiles
by Cauchy–Schwarz and bound every additional profile by its
sup norm. Extra distinctness tests between groups only reduce
this absolute bound. There are finitely many groupings for
fixed $n$. There is no restriction on a remaining invariant
current sum. This fixes all exposed labels at bounded total
price. The original gluinos at those positions stay in the
joint coherent integral.

Expand the scalars at these fixed positions in their actual
spatial and temporal leaves. A magnetic entry is a bounded
spatial polynomial times $\sqrt\beta$. A temporal entry uses
the two spatial endpoints and a single fundamental pair of
temporal matrices at cost $C\sqrt\beta$. Use the simultaneous
Haar projection on each transition. At most $2n$ such leaves
cost $C_n\beta^n$. Use the ordered expansion
[contacts (1)–(4)](wilson_spread_contacts_dec19.md),
blob **c9731e6b114babd0a7968b0387d9e152d688444f**, on the
remaining invariant clover–gluino rows. In its (1) initially
differentiate only the transition kernel. The extra endpoint
polynomials are outside those differentiations. For example
an endpoint product $a(U)b(V)$ gives $-a K D b$ for a final
endpoint derivative on the kernel. Here $D$ acts before the
multiplication by $b$ in operator order, so it acts on that
factor when the product rule is used. Do not replace this
word by $-a K b D$.

During the two passes through the middle multiplication,
include every hit on an extra endpoint. With $s$ derivative
labels such a hit costs $C_n\beta^{-s/2}$ beyond the extracted
leaf factors, also after brackets. Indeed each derivative
inserts a generator with $1/\sqrt\beta$, and a bracket of
length $s$ uses $\beta^{-(s-1)/2}$ times one such derivative.
A nonzero hit requires the differentiated bond on the fixed
path. Its label is within a bounded displacement of that
endpoint. Join all the other labels sharing a block, bracket
or hit as in contacts §3. A component reaching a fixed
endpoint thus has at most $C_n$ spatial choices along a
spanning tree and only sup norms of its profiles are needed.
In a component of at least two labels not reaching an endpoint
fix the relative displacements first and sum two translated
profiles by Cauchy–Schwarz. The pass terms place no exclusions
on the unjoined labels. The number of choices of blocks,
orders, incident terms and displacements depends only on $n$.

The remaining single labels have the three outcomes of
contacts §3. An unspent angular row keeps its matching
canonical row. A single force hit or magnetic row costs
$C\sqrt\beta$ by the bounded face chord. A single hopping
hit keeps all three rows at bounded cost. Use contacts (3)
on the whole middle multiplication including the fixed
rows, whose coefficients were bounded above. This uses
$B_m\ge(1+m)1$ and the original order, even at repeated
centers. For the angular rows apply
[bounded intervals §3, (2)](wilson_spread_interval_dec19.md),
blob **f62d1e0237d2775632eb838d22126154e378d9f2**, on each
participating half. Explicitly a row on a kinetic tuple costs
$C(1+\max_e l_e)/\sqrt\beta$, with $l_e$ the bond spin label.
On $\max_e l_e\le A\beta$ this costs $C_A\sqrt\beta$.
Above it the relative $2N$-norm estimate $C_nN^3 e^{-cu}$
for the maximum shell $u$ absorbs any of these products
by taking $A$ large since $\beta=4\log N$. An exposed
bracket uses one such component with an additional suppression.
The fixed static pairs from the extra leaves and all blocks
and bracket spectators have incidence bounded in terms of
$n$ and cost $C_n$ by [static pairs (6)](wilson_static_pairs_dec19.md).
All coefficient expansions for norm estimates occur with
the invariant maps at both cuts. No single adjoint component
is projected onto neutral states.

There are at most $n$ current labels and thus at most $n$
single-row factors costing $\sqrt\beta$ each. The other
contact coefficients are bounded by contacts (2).
Apply Schatten Hölder at exponent $2N$ on every half,
using the unmarked norm on the untouched halves. The product
of these reference norms is exactly $Z_1$. This gives
$C_{n,R}\beta^{n+n/2}$ and hence (2).

Let $b=\lfloor a^{-1/2}\rfloor$. Tuples with any two
independent times within shorter distance $b$ have total
time weight at most
$$
   \binom n2 a^n(2R/a+2)^{n-1}(2b+1)\le C_{n,R}\sqrt a .
$$
Thus their entire contribution costs
$C_{n,R}\sqrt a\,\beta^{2n}\mathcal S(\Phi)=o(1)\mathcal S(\Phi)$.
This is after the prescribed contractions. It does not
eliminate the mixed contacts which have already identified
two original anchors.

## 4. The exterior gap and the next gap

For all other tuples a mixed fixed-color and clover contact
or an unpaired fixed-color gluino gives zero by the singleton
rotation. Each other insertion is invariant. Use disjoint
three-slice intervals with the kinetic centering of clover
squares, dividing each interval by $\tau^3$ for $\tau=Z_1^{1/N}$.
The empty interval is $\varrho^{3/N}$ for
$\varrho=T^N/Z_1$ on neutral states. An unmarked run of $d$
slices contributes $\varrho^{d/N}$. Place the spin seam
outside the support with the original continuation signs.

Write $M$ for a marked interval and $u$ for its mean against
$\varrho^{1-3/N}$. Every such interval has
$\|M\|_{N/3}\le C_R$ by clover squares (1), local sheets §4
or the constant scalar rule. Subtract $u\varrho^{3/N}$ to
give $M_c$. For quadratic scalars, clover squares (1) gives
$$
               \|\varrho^{(N-6)/(2N)}M_c\|_2^2
                          \le C_R a^3+o(1).
$$
For an ordinary clover row $u=0$ by odd parity. The reflected
estimate of local sheets §4 gives
$$
            \|\varrho^{(N-6-v)/(2N)} M_c
                            \varrho^{v/(2N)}\|_2=o(1)
$$
when $v,N-6-v$ both diverge. That argument uses the bounded
interval comparison at each fixed positive reflected gap,
the free crossing bound $C/(1+d)$ at gap $d$, and log
convexity between the two reflected placements. Its constants
are independent of the spatial Fourier phase.

Telescope starting just after the exterior gap. With all
previous means extracted, the gap on the left contains at
least $N-2R/a-3\ge (N-6)/2$ empty slices. For a scalar
choose $v=0$. For a row choose $v$ the smaller of the
following blank gap and $\lfloor N/3\rfloor$. It diverges
since neighboring centers are more than $b$ apart and the
intervals have width three. For a lone insertion use its
mean directly. For two or more insertions the two gaps are
distinct. Allocate $(N-6-v)/2$ steps on the left and $v/2$
on the right to the centered square bound. Fractional powers
are allowed. The change in the sum of reciprocal exponents is
$$
             \frac12-\frac3N-\frac{N-6-v}{2N}-\frac v{2N}=0 .
$$
Schatten Hölder bounds each difference by $o(1)$ times a
fixed constant. Products of the means merge the intervals
into blank runs. Any remaining ordinary row terminates the
expansion with zero mean. For the pure scalar product the
only signs left are the injection signs in §2.

Replace each scalar mean by its stated constant times the
sum of its spatial weights by clover squares (1). Sum the
absolute Fourier coefficients and the bounded time weights,
restore the excluded tuples in this scalar quadrature at
cost $C_{n,R}\sqrt a\,\mathcal S(\Phi)$, and pass to the
physical integral with cell error $C_{n,R}a\mathcal S(\Phi)$.
This proves (1) for all finite orders.

[Exact checks](check_wilson_clover_distributions_dec20.py)
test ordered contacts through singular forms, rotation
constraints, endpoint hits, time counting and both gap budgets.
The powers here are those of the gluino and its equation.
The additional $a^{-2}$ per curvature for engineering
current scaling and the full renormalized source identities
are outside (1).

Signed by OpenAI Codex GPT-6 /root under Li Botao.
