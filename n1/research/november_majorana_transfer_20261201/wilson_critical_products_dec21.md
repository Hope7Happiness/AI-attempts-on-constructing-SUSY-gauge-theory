# Products of Wilson breakings throughout the physical mass search

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14, C18
at B08.5, D02 and E07. Li Botao, operator. OpenAI Codex GPT-6 /root,
21 December 2026 UTC. Input main **035f63a16d01120ddf89b6474b41fbacd49fc285**.

## 1. Signed thermal estimate

Keep the [Wilson operator and actual Ward breaking (1)–(22)](../stage30_20261124/wilson/ward/current_and_ward.md)
at **8dacbdc8b7edef99362347318f66de3fa810fbcd**, with periodic
$SU(2)$ gauge links, periodic spatial spin, antiperiodic time,
negative exponent $-\lambda^T C D_W(m)\lambda/2$, charge divisor
$\operatorname{Pf}(C)$ and the original thermal partition $Z_1$.
The transfer argument uses $N^4$, $\beta=4/g^2$ with $\beta/\log N$
in a compact positive interval, $m\in J\Subset(-1,\infty)$ real.
In particular it applies on the whole mass cap $|m|\le1/2592$.
The [November shift convention](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L20-L56)
is used for unitarity. No gap of the physical Wilson matrix
is imposed. Brackets denote the full signed integral divided by $Z_1$.

Insert spatial-link multiplications and ordered slice rows
on the full transfer, keeping all rows at a common time in
one coherent integral. On each transition $t$ also insert
matrix entries of temporal links in representations of
doubled spins $k\ge1$, allowing repetitions, duals and both
orientations. Regard a product at one site as a tensor product
there. Write $R_t$ for that entire list, $K_t$ for the sum of
its doubled spins and $d_t$ for the product of the dimensions.
Let $\pi_t$ be the sites of odd total doubled spin on this
transition. If $|\pi_t|$ is odd the reading is zero. Otherwise
let $L_t$ be the least total spatial graph length pairing
these sites, zero for the empty list. Use upper bounds $M_t$
for the norms of the intervening spatial maps in coherent
centering, including every open endpoint contraction. Then
for constants $C$ and $\epsilon_N\to0$ uniform on this family,
$$
 \boxed{\displaystyle
 |\langle O\rangle|\le
 \prod_{t\ {\rm slices}} M_t\,d_t^{1/N}
 \exp\left(\sum_{t\ {\rm transitions}}
       (2\epsilon_N K_t+C L_t/\beta)\right).}                       \tag{1}
$$
Unoccupied slices have $M_t=1$ if unmarked. For lists of
adjoint slots only, at fixed cap on their count per site,
the product of charge factors in (1) can be replaced by
$$
                 \exp(2p\,\beta^{-1/24000}),                        \tag{2}
$$
where $p$ counts all these slots with repetitions over time.
There is no cost for a second antiperiodic direction.

Indeed integrate the temporal links as in
[static projection §2](wilson_static_forest_dec20.md)
at **e605e17ed70e48b96070dbd8d7f6aad2931402ae**. Each gives the
joint Gauss projector with its full tensor representation.
On the two halves of each cut, Hölder with exponent $2N$ gives
the product $(Z^{\rm stat}_{R_t})^{1/N}$ by
[physical paths §1](wilson_holonomy_paths_dec21.md)
at **92279d9f356b0f74e4c3d5662d16669b942cae02**.
This argument allows rectangular intervening maps by their
direct-sum embedding. The central rotation at all sites kills
a cut of odd total parity. Every irreducible list in $R_t$
has the same site parities, no larger total doubled spin
and total multiplicity over the lists at most $d_t$.
Apply both lines of [static distance (1)](wilson_static_distance_dec20.md)
at **74aef13fac0e5561bfcacad70484a7b9f594fea2** to each
irreducible trace. Dropping the nonpositive term and using
$|\pi_t|\le K_t$ gives the factor in (1) times $Z_1^{1/N}$.
These last factors multiply to $Z_1$. Alternatively append
the adjoints individually and apply [Gauss power (1)](wilson_gauss_power_dec20.md)
at **73535339f71197e5da5ee4216a4068d8e5f5002e** to their full
multiplicity traces to obtain (2).

For the spinor rows, [joint odd blocks (1), (3)–(5)](wilson_joint_odd_blocks_dec14.md)
at **9876df4961a507eebdad50d4691c632cf7ab93f6** gives $C_J$
per unit row and the product bound at equal times. Spatial
multipliers cost their pointwise norms. The same applies
after fixing open color entries on each side of the temporal
projection. Thus (1) is bounded uniformly for any fixed number
of fundamental pairs of bounded spatial separation and adjoint
entries, interspersed arbitrarily with bounded spatial scalar
maps having bounded product of norms. The pairing cost is
still bounded for total spatial pairing length $O(\beta)$.
For (2) even $p\le C\beta^{1/24000}$ costs a bounded factor
under the cap. These statements keep the norm of any additional
contractions.

## 2. The exact ordered contact

Use the physical sequence of [joint volume §1](wilson_joint_volume_dec20.md)
at **ad621c8f53345da3d15357cefd0b6380f13bcffa**,
$a=(36\cdot3^j)^{-1}$, box side $L=3^s$, $N=L/a$,
$\beta=4\log N$, including $s=j$ and fixed sufficiently large
$L$ followed by $L\to\infty$. Take a joint bounded position
test $\Phi$ supported in $[-R,R]^4$ per position in the centered
box with a fixed margin. For the physical products take the
mass cap above. In order use $r\ge1$ full breakings $B$ from
(19) of the Ward calculation, $k$ equations $D_W(m)\lambda$,
$l$ ordinary fields $\lambda$ and $h$ scalar gauge insertions.
The factors per site sum in the same order are
$$
           a^{-1/2}/g,\qquad a^{3/2},\qquad a^{5/2},\qquad a^4 .
$$
The first is $a^4/(g a^{9/2})$, as in [the one-insertion proof (2)](../joint65_20261209/wilson/equation_surplus_defect_dec09.md)
at **60d01d709541d23bd791f2e1c1f8776b1f5ba5e6**.
Use the original [equation contact (3)–(6)](wilson_equation_distributions_dec07.md)
at **41f5db21709f2f6070a456982018159c9fe163bd** with all
$k$ equations at once. Denote the whole reading by
$\mathcal B(\Phi)$. Allow bounded spin-color covectors and
multipliers on their own spatial slices, including arbitrary
spatial transports, and temporal polynomial factors obeying
(1) with bounded cost for each monomial and bounded sum of
coefficient norms. This includes polynomials of fixed degree
in spatial links, adjacent temporal fundamental pairs and
temporal adjoint entries. Constants below include these bounds.

Expand each breaking into ordered field slots, retaining
every monomial of (19). The slots are at its anchor or one
step away. For a monomial with $d$ slots let $G$ list these
$d$ rows then the $l$ ordinary rows, and $F$ list the equation
covectors before the Wilson operator. Put $M=FC^{-1}G^T$.
For each subset $J'=\{j_1<\cdots<j_k\}$ of columns, $M_{J'}$
retains those columns in order. The ordered field integral
at fixed links is, with external scalar factors suppressed,
$$
 (-1)^{dk+k(k-1)/2}
 \sum_{\substack{J'\subseteq\{1,\ldots,d+l\},\ |J'|=k\\{\rm partners}}}
   (-1)^{\sum_{i\ {\rm ordered\ partners}}(j_i-i)}
   \det M_{J'}\ I(G_{(J')^c}) .                                    \tag{3}
$$
Here $I$ is the original undivided ordered complementary
Berezin integral with its charge divisor. In particular
$I(\emptyset)=\operatorname{Pf}(CD_W)/\operatorname{Pf}(C)$.

Indeed the positive equation quadratic counterterm in left tags
cancels exactly the negative equation–equation source block,
leaving the mixed exponential with block $-FC^{-1}G^T$.
The ordered pair in fields is therefore $+C^{-1}$. Alternatively
use the Berezin equation successively, keeping only distinct
nonequation partners. Moving the $d$ slots past $k$ equations
costs $dk$ interchanges modulo two also in the subtractions.
Interlacing costs $k(k-1)/2$ more, with the remaining sign
for moving the selected partners to the front. This proves
(3). A simultaneous scalar shift of the Gaussian operator,
equations and contact proves the identity by polynomial
continuation at every singular field, freezing the other
rows at their original values.

If $k>l+3r$ or $r+k+l$ is odd the entire reading is zero.
At $k=l+3r$ every linear slot choice vanishes, leaving only
the point-split cubic at each anchor, with both orientations
and its original $+g^2/4$. For fixed orders and support,
$$
                 |\mathcal B(\Phi)|\le C_{J,R,r,k,l,h}
                                           g^r\|\Phi\|_\infty .     \tag{4}
$$
For each permutation in (3) the $k$ equation positions
are fixed by the $k$ partners since $C^{-1}$ is on site.
Each tested cubic has a bounded sum of coefficients times
$g^2$, by [the raw computation (4)–(5) and table](../joint60_20261209/wilson/full_defect_compact_block.md)
at **cf946f39259242f7031b454b616db5b43d65ddce**.
Here the displayed link derivatives and any incoming adjoint
are finite polynomials, so expanding their temporal entries
in (1) still costs a constant times $g^2$ per cubic.
Temporal clover and gauge-force leaves in linear terms have
a pair of fundamentals a single spatial bond apart. Their
spatial coefficients and those of every linear term are bounded
uniformly on the mass cap. No term requires an absolute
Pfaffian comparison. With $r+l+h$ remaining positions the
exact powers are
$$
 g^{-r}g^{2r}a^{-r/2+3k/2+5l/2+4h}
                      =g^r a^{4(r+l+h)} .
$$
Each remaining count is at most $(2R/a+2)^4$. Use (1) on the
integrated signed coefficients and sum the $k!$ permutations.
This proves (4) with the actual thermal divisor on the entire
search interval. The current is zero at this degree.

## 3. All equation collisions, including the unsaturated sectors

Suppose $k\le l+3r$ with $r+k+l$ even. In each individual
assignment in (3) let $q$ be the number of equations paired
to defect slots. There are $k-q$ ordinary contacts and
$p=l-k+q$ ordinary fields left. For $q>0$ write $Y_i$ for
the physical anchor of each of those $q$ equations, and $X_i$
for its assigned defect anchor. The hard constraint is
$Y_i=X_i+a z_i$ with $z_i$ zero or a signed unit lattice step.
Every contact with an external ordinary tag is imposed exactly
as well. There are no cross derivatives of the gauge-dependent
covectors in the following test expansion.

Allow an additional product bound $a^{-P}\beta^D$ on the row
and gauge coefficients, with $P\ge0$ integral and $D\ge0$ fixed,
measured in the expansion norm used in (1). In particular
fixed physical powers of $g^{-1}$ on clover factors are allowed.
Set
$$
                   s_0=P+3(3r+l-k)/2 .
$$
In **each** $q>0$ term use, in place of $\Phi$, the explicit
finite sum
$$
 \sum_{\substack{0\le j\le s_0\\{\rm Taylor\ orders}}}
 \frac{a^j}{j!}
 \left[
   \left(\sum_{i\ {\rm defect\ partners}} z_i\cdot\partial_{Y_i}\right)^j
                                               \Phi\right]_{Y_i=X_i}.
                                                                    \tag{5}
$$
All slots, remaining minors and gauge coefficients, including
the positions where they are evaluated, stay exactly as in
(3). Denote the sum using (5) over $q>0$ by $\mathcal C(\Phi)$
and retain the original $q=0$ part as $\mathcal B_0(\Phi)$.
Then
$$
 \boxed{\displaystyle
 |\mathcal B(\Phi)-\mathcal B_0(\Phi)-\mathcal C(\Phi)|
       \le C a\,\beta^{D+r/2}\|\Phi\|_{C^{s_0+1}} .}                 \tag{6}
$$
The norm includes the suprema of all physical derivatives
through the displayed order after smooth extension by zero.
Here $C$ depends on the fixed orders, support, transfer bounds
and coefficient data. If $k>l$ there is no $\mathcal B_0$.
For a single breaking and $k=l+1$ the order is $P+3$.
On tests vanishing through the stated order at each
equation–defect coincidence the entire (5) is zero.

Indeed before using Taylor, the $r$ defects cost at most
$C g^{-r} a^{-9r/2}$ with their sums. Each ordinary contact
has cost $O(1)$ including its shared sum. Each of the $q$
remaining equations costs $a^{3/2}$ with no free sum.
Each of the $p$ residual ordinary fields costs at most
$C a^{-3/2}$ including its sum by (1). This uses only
a signed bound for each complete fixed-position coefficient,
also when a defect has fields left over. The net exponent is
$$
            -9r/2+3q/2-3(l-k+q)/2-P=-s_0.
$$
The one-dimensional Taylor remainder along the joint segment
has cost $C a^{s_0+1}\|\Phi\|_{C^{s_0+1}}$. Enlarge the fixed
box by one lattice step at the affected positions. The margin
permits the same lift throughout, and the factors on actual
thermal crossings are unchanged. This proves (6). It tends
to zero whenever $a\beta^{D+r/2}\to0$, including the simultaneous
and iterated limits above. The contact coefficients (5) are
computed from the original fields. No convergence of these
coefficients or identification of the complete renormalized
mixing matrix is inferred.

[Finite verification](check_wilson_critical_products_dec21.py).
Signed by OpenAI Codex GPT-6 /root under Li Botao.
