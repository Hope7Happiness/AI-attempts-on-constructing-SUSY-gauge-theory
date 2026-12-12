# Local integration of a shifted Majorana interaction with gauge-dependent covariance

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C15 with C14 and C18 interfaces. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **de23034a2fc588a3162b9f4f00da24f0eed106bc**.

## 1. The estimate needed after lifting

Use $s=-1$ on Wilson and $s=1$ on overlap. In the
[full second lift, §5](second_inherited_lift.md), at retained gauge
field $B$, the exact factor after the Gaussian is

$$
 \exp W=\mathbb E_{\cal C}\exp I(B,\xi+T,\eta),\qquad
 {\cal C}=-s L_2^{-1}C_1^{-1},\quad
 T=\sqrt3 L_2^{-1}Q_2^\dagger\chi_2+
       sL_2^{-1} C_1^{-1}M_1^T\eta .                                \tag{1}
$$

Here $\xi$ contains **all** integrated coordinates, $C_1$ is charge,
$L_2$ the lifted Dirac matrix, $M_1$ the left-source row,
$Q_2$ the actual coisometry, $\chi_2$ the new retained field and
$\eta$ the original tags. $\mathbb E_{\cal C}$ is normalized Wick
integration with two-point matrix $\cal C$. The same calculation
works with any complete skew covariance and odd linear translation
in (1). Neither the outside Pfaffian nor the Gaussian mixed and
contact blocks are included in $W$. They stay in the density.

The [connected Wick calculation, §1.2](second_connected_and_local_dependencies.md)
controls residual Pfaffians at fixed $B$. Here each output coefficient
will be a sum of functions of **only the links in its assigned sets**,
including the dependence of every residual contraction. The hypotheses
on the incoming interaction are explicit.

All supports are connected sets of lattice sites. Include link ends,
matrix ends, source anchors and any needed connecting paths. Work in
the complete even exterior algebra, allowing odd rows times odd fields.
For an atom supported on $X$ use the sum of the absolute coefficient
suprema on its extended compact link tuples, multiplied by the radii
of its exterior variables and by $e^{a|X|}$, $a>0$. Include the full
factorial-normalized Taylor coefficients of right-exponential real
link marks through any fixed order $k$, weighted by $\rho$ per mark.
An atom has no marks outside its links. Further scalar Taylor marks
of bounded order or commuting power series of finite absolute norm
are allowed. The rooted norm is the supremum over sites of the sum
of these costs over atoms containing the site. Products on touching
sets use their union. Matrix costs also use absolute row and column
sums with the same weights, summing individual atoms before taking
the row or column supremum. For an odd linear form the row cost
includes the radius of the output variable, with no radius charged
to the input index. All estimates use these sums, so they apply to
the exact real coefficients and also to their jets. No analyticity
of the physical bump is required.

## 2. Product evaluation of every residual contraction

For each integrated coordinate take a formal exterior pair $u_i,v_i$.
Evaluate a polynomial by putting $1,u_iv_i$ equal to one and
$u_i,v_i$ equal to zero **after** putting it in ordered monomials
in that pair. Use the product of these even linear functionals.
This is coefficient extraction against $\prod_i(1+u_iv_i)$, ordered
by pairs. With unit radii it contracts the absolute coefficient norm.
It is a calculation rule, with no extra physical determinant.

In the slots of $\xi$ substitute the column
$$
                         u-\tfrac12 {\cal C}v .                       \tag{2}
$$

The blocks of its input two-point matrix in $(u,v)$ order are
$0,1,-1,0$. Hence its output two-point matrix is

$$
 (1,-{\cal C}/2)
 \begin{pmatrix}0&1\\-1&0\end{pmatrix}
 \binom{1}{-{\cal C}^{T}/2}
       =({\cal C}-{\cal C}^T)/2={\cal C}.
$$

For any ordered set of slots, expand multilinearly. A nonzero term
uses both members of each occupied pair exactly once. Group the
terms by the matching of slots carrying partners. Moving the partners
together gives the matching sign, and the two orders of each pair
give the stated skew entry. Equivalently the exponential generating
function with odd left rows $t$ is
$\exp(-t^T{\cal C}t/2)$, by extracting the pairs separately.
This proves the full Wick identity, also for singular covariance.
External odd coordinates keep their place in this substitution.
In particular pairwise expansion in **absolute pairing weights**
is unnecessary.

Give (2) plus $T$ its actual matrix atoms, with the constant unit
row attached to the input site. Denote their maximum row cost by
$L$ and their rooted cost over both ends by $U$. For a prescribed
output radius choose the incoming integrated radius

$$
                        h\ge \max(1,2L,U).
$$

Let $\epsilon$ be the incoming rooted norm of $I$ with this $h$
and the same external radii. For roots on the original supports,
expansion into individual substitution terms costs at most $\epsilon$.
For roots in a substituted row, distinguish that occurrence and sum
over its two ends for cost $U$. The incoming support must meet its
input site. At integrated degree $d\ge1$, the other slots and choice
of the distinguished one cost at most
$d L^{d-1}\le h^{d-1}$. Thus the substituted interaction has rooted
cost at most

$$
                       (1+U/h)\epsilon\le2\epsilon.                   \tag{3}
$$

Every assigned set now includes the actual link dependencies of
the covariance and the translation. No residual nonlocal matrix
is evaluated after (3).

## 3. A quantitative product bound

Take $0<2\delta<a$, $8\epsilon\le\min(\delta,1)$. For each
substituted even atom $A_X$ expand $e^{A_X}=1+(e^{A_X}-1)$.
Use distinct labels even when sets coincide. Each deviation costs
at most twice the atom cost since its unweighted norm is at most
$2\epsilon$. Thus the rooted deviation budget at exponent $a$ is at
most $4\epsilon$.

Group the selected labels by intersecting supports. For disjoint
unions the product evaluation factors, since the functionals are
even and the pairs used are disjoint. Using extra overlaps because
of gauge labels is exact. A connected group integrated in its pairs
is a polymer with support the union and norm at most the product
of the individual norms. For a prescribed root choose a first
label containing it, and grow a spanning tree attaching children
at sites of the parent. Replacing distinct choices by the
exponential series only increases this positive sum. For child
rooted sum at most $\delta$, a parent supported in $X$ pays at most
$e^{\delta|X|}$ since unordered children have their factorial.
Induction from zero bounds the entire rooted polymer sum at
$a-\delta$ by $4\epsilon$.

The resulting disjoint-polymer partition has logarithm given by
connected overlap graphs with a factor $-1$ per edge. This follows
by expanding the product of the disjointness indicators and
partitioning the graph into components, including repeated labels
with their factorials. Fix a total edge order. The graphs with a
given minimal spanning tree are the tree and arbitrary subsets of
those extra edges larger than every tree edge on their path.
Their signed sum has modulus at most one. A second rooted tree
iteration, now with exponent $a-2\delta$, proves

$$
 \boxed{\quad\|W\|_{a-2\delta}\le4\epsilon.\quad}                     \tag{4}
$$

The same bounds allow a factor strictly above one on the
deviations. At finite volume the connected identity near zero
activities therefore exponentiates to the exact partition at one,
with nonzero scalar body. Absolute convergence allows countable
atom limits. The real branch for a real physical body is fixed by
continuation from zero interaction, scaling the interaction by a
real number in $[0,1]$ when real throughout. The whole proof
retains scalar atoms. It applies equally to an independent product
of probability integrals and pair evaluations. If a coefficient is
obtained from an integral of a group, it suffices to have the same
multiplicative majorant **after that group is integrated**.

## 4. Constructing the covariance including its compact extensions

For clarity the [inverse argument, §3](second_marked_reweighting_and_dependency_algebra.md)
admits the following strengthened form. Suppose $A$ has the three
matrix budgets of §1 on the entire compact tuple space at some
positive exponent and mark radius. On the domain where the result is
to agree with the physical inverse suppose
$\operatorname{Re}A\ge\alpha 1$, $\|A\|_{\rm op}\le M$ with
$\alpha>0$. We give global atoms for the inverse through real order $k$.
They agree in an open physical domain where these bounds hold,
even if the **original** matrix can be singular elsewhere.

Take $t=\alpha/M^2$, $E=1-tA$ and
$\sqrt{1-\alpha^2/M^2}<\lambda<1$. For an integer $q$,

$$
 \|E^q\|_{\rm op}\le\lambda^q
$$

on that domain. Let $M_1\ge1$ bound the weighted row and column
sums of $E$ at exponent $a$. The matrix product estimates follow
by joining at the repeated endpoint. A root in a product lies in
one of its factors, and the sums on either side of that factor
are column and row sums. Thus the rooted sum of a fixed power is
finite too. In $E^q$ split the **product atoms** at cardinality
$R=\lceil c q\rceil$, where $M_1 e^{-ac/2}<\lambda$.
The long part at $a/2$ has row and column costs at most
$M_1^q e^{-aR/2}\le\lambda^q$. Each scalar short entry, grouped in
one ball of radius $R$ about its row site, has modulus at most
$2\lambda^q$ on the domain. Only endpoints within distance $R$
can occur. On arbitrary compact tuples multiply this short entry
$z$ by a smooth function of $|z|^2/(4\lambda^{2q})$ equal to one
through 2 and zero from 4 on. Its modulus is then at most
$4\lambda^q$. This preserves all jets on the domain. With extra formal or analytic marks use the
cutoff on the entry at zero extra marks, multiplying the entire marked
entry by that scalar cutoff. Take the ordinary real link jets of the
product. Shrink all extra mark radii in the marked estimate below.
All finite derivatives required of the guarded entry are uniformly bounded
for fixed $q$ by the chain rule and the incoming jet sums.
The long part stays unchanged.

If there are $d$ coordinates per site, choose $q$ so large that
$8d(2R+1)^4\lambda^q+\lambda^q<1/4$. Reduce the exponent below
$a/2$ so the ball weight is at most two. The guarded power now
has unmarked row and column costs below $1/4$ globally. Reduce
the positive real mark radii to make both through order $k$
at most $1/2$. Its rooted cost is finite by the two endpoint
counts in the ball and the original long-part estimate.
In particular the series

$$
 A^{-1}=t\left(\sum_{\substack{0\le j<q\\\mathrm{residues}}} E^j\right)
               \sum_{\substack{\ell\ge0\\\mathrm{chunks}}}(E^q)^\ell
                                                                         \tag{5}
$$

on the physical domain has global compact extensions term by term,
using the guarded power on the right. Here $j$ counts the remaining
factors and $\ell$ counts complete groups of $q$ factors. The rooted
cost of the latter series is bounded by the rooted cost of identity
plus four times that of the grouped power, since the terms with
$\ell\ge1$ use the derivative of the geometric majorant.
The same grouping works for bounded scalar coefficients of the
original powers. It gives $\log A$ by the trace-log series before
taking a trace, and $A^{-1/2}$ for positive $A$ by the binomial series.
The constants are $-(\log t)1$ in the logarithm and $\sqrt t$ in the
inverse square root. For the charge-compatible lift the logarithm
of the Pfaffian relative to the charge orientation is half the
trace of $\log A$, by differentiation on the accretive segment from
identity. The constants of the actual normalized kernel remain.

Consequently, given the genuine compact estimates on the input of
(1), accretivity on its physical domain suffices for (2)–(4).
There is no assumption on an inverse at a forbidden hybrid.
Skew symmetry is needed on the domain of the identity only, and
one can skew-symmetrize the extended covariance without increasing
the larger of its row and column costs. Taking a supremum of a
fixed-background spatial estimate would not give the input of §1.

## 5. Evidence and scope

At the input main the Git blobs used here are
`b199fbe45a9bffa833a9e6792d5f55a25a75681c` (second lift),
`77e023eeb1f5292c28d37514e65b7a998f8475f4` (Wick argument) and
`bad732d6a9f4b04e3e14935d3ba75dbc389d39aa` (inverse argument).
This calculation concerns the full generated-density estimate needed
before [Bank.Stated and planetary, lines 15–32](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Reservoir/Norm.lean#L15-L32)
could be applied. That theorem assumes a normalized integral budget,
continuity, healing and support restrictions. No such transfer is
presumed. In particular (4) gives a conditional logarithm. It does
not normalize by the physical partition.

[Exact checks](check_product_wick_dec12.py) test the exterior
identities, finite connected expansion and the noncommuting series
split. Smallness of the actual incoming interaction, the remaining
gauge integral and the physical source ratios require their own proofs.
